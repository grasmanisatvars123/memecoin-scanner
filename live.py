"""Free live data from Solana's public websocket: no API key, no account, no wallet.

Three feeds, each a `logsSubscribe` on the public RPC (tested 2026-12-01, about 2 s behind the chain):
  - launches:   logs that mention pump.fun's mint authority (it signs every new pump.fun coin)
  - migrations: logs that mention pump.fun's migration wallet (every move from the curve to PumpSwap)
  - trades:     logs that mention one coin's mint, for the coins the paper bot holds (pump.fun and PumpSwap)

Why not one big "all pump.fun trades" feed: that is ~150 tx/s and the public RPC falls behind (lag grew from
2 s to 50 s in one minute). Per-coin feeds stay at ~2 s. The public RPC also closes connections every
20-60 s, so every feed reconnects on its own. Read-only: this never signs or sends a transaction.
"""
import asyncio, base64, collections, hashlib, json, struct, threading, time

try:
    import websockets
except ImportError:  # the scanner keeps working without live data
    websockets = None

URL = "wss://api.mainnet-beta.solana.com"
MINT_AUTH = "TSLvdd1pWpHVjahSpsvCXUbgwsL3JAcvokwaKt1eokM"   # pump.fun mint authority: in every launch tx
MIGRATION = "39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg"  # pump.fun migration wallet: in every migration tx
WSOL = "So11111111111111111111111111111111111111112"
PER_CONN = 8   # coins per trade connection (25 on one connection got it dropped)
MAX_CONN = 2   # trade connections

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58(b):
    n = int.from_bytes(b, "big")
    s = ""
    while n:
        n, r = divmod(n, 58)
        s = B58[r] + s
    return "1" * (len(b) - len(b.lstrip(b"\0"))) + s


def _disc(name):
    return hashlib.sha256(f"event:{name}".encode()).digest()[:8]


EV = {_disc(n): n for n in ("TradeEvent", "CreateEvent", "BuyEvent", "SellEvent", "CreatePoolEvent",
                            "CompletePumpAmmMigrationEvent")}


def _str(b, o):
    n = struct.unpack_from("<I", b, o)[0]
    return b[o + 4:o + 4 + n].decode("utf-8", "replace"), o + 4 + n


def decode(logs):
    """Anchor events in a transaction's logs -> list of dicts. Market cap is in SOL (1B supply)."""
    out = []
    for line in logs or []:
        if not line.startswith("Program data: "):
            continue
        try:
            b = base64.b64decode(line[14:])
            name = EV.get(b[:8])
            if name == "TradeEvent":  # pump.fun curve trade; reserves are after the trade
                sol, _tok = struct.unpack_from("<QQ", b, 40)
                ts, vs, vt = struct.unpack_from("<qQQ", b, 89)
                out.append({"k": "trade", "dex": "pump-fun", "mint": b58(b[8:40]), "pool": None, "sol": sol / 1e9,
                            "buy": b[56] == 1, "user": b58(b[57:89]), "ts": ts, "mc_sol": vs / vt * 1e6 if vt else 0})
            elif name in ("BuyEvent", "SellEvent"):  # PumpSwap trade; base = the coin, quote = SOL on pump pools
                v = struct.unpack_from("<q" + "Q" * 13, b, 8)
                base_r, quote_r = v[5], v[6]
                out.append({"k": "trade", "dex": "pumpswap", "mint": None, "pool": b58(b[120:152]), "sol": v[7] / 1e9,
                            "buy": name == "BuyEvent", "user": b58(b[152:184]), "ts": v[0],
                            "mc_sol": quote_r / base_r * 1e6 if base_r else 0})
            elif name == "CreateEvent":
                o = 8
                nm, o = _str(b, o)
                sym, o = _str(b, o)
                _uri, o = _str(b, o)
                out.append({"k": "create", "name": nm, "symbol": sym, "mint": b58(b[o:o + 32]),
                            "user": b58(b[o + 64:o + 96]), "creator": b58(b[o + 96:o + 128]),
                            "ts": struct.unpack_from("<q", b, o + 128)[0]})
            elif name == "CompletePumpAmmMigrationEvent":
                out.append({"k": "migrated", "mint": b58(b[40:72])})
            elif name == "CreatePoolEvent":
                out.append({"k": "pool", "ts": struct.unpack_from("<q", b, 8)[0], "base": b58(b[50:82]),
                            "quote": b58(b[82:114]), "pool": b58(b[173:205])})
        except Exception:
            continue
    return out


# ---------- shared state (read by the scanner's main thread)
LOCK = threading.Lock()
BIRTHS = collections.deque(maxlen=3000)      # {"mint", "symbol", "name", "ts", "creator"}
MIGRATIONS = collections.deque(maxlen=500)   # {"mint", "pool", "ts"}
TICKS = {}                                   # mint -> deque of trade dicts (newest last)
WANTED = []                                  # mints whose trades we want, most important first
STATS = {"births": collections.deque(maxlen=5000), "migrations": 0, "trades": 0, "drops": 0,
         "lag": collections.deque(maxlen=300), "started": 0.0}
_SEEN = collections.OrderedDict()            # recent tx signatures per feed (the RPC sometimes repeats one)
_loop = None


def _new(sig, feed):
    key = (feed, sig)
    with LOCK:
        if key in _SEEN:
            return False
        _SEEN[key] = 1
        while len(_SEEN) > 20000:
            _SEEN.popitem(last=False)
    return True


def _on_core(v):
    evs = decode(v.get("logs"))
    now = time.time()
    with LOCK:
        mig = {e["mint"] for e in evs if e["k"] == "migrated"}
        for e in evs:
            if e["k"] == "create":
                BIRTHS.append({k: e[k] for k in ("mint", "symbol", "name", "ts", "creator")})
                STATS["births"].append(now)
                STATS["lag"].append(now - e["ts"])
            elif e["k"] == "pool" and e["quote"] == WSOL and (e["base"] in mig or not mig):
                MIGRATIONS.append({"mint": e["base"], "pool": e["pool"], "ts": e["ts"]})
                STATS["migrations"] += 1
                mig.discard(e["base"])
        for m in mig:  # migration seen but no pool event decoded: still useful
            MIGRATIONS.append({"mint": m, "pool": None, "ts": int(now)})
            STATS["migrations"] += 1


def _on_trade(mint, v):
    now = time.time()
    with LOCK:
        q = TICKS.setdefault(mint, collections.deque(maxlen=4000))
        for e in decode(v.get("logs")):
            if e["k"] != "trade" or e["mc_sol"] <= 0:
                continue
            if e["dex"] == "pump-fun" and e["mint"] != mint:
                continue  # another coin in the same transaction (multi-hop swap)
            e["rx"] = now
            q.append(e)
            STATS["trades"] += 1
            STATS["lag"].append(now - e["ts"])


async def _core():
    """Launches and migrations on one connection; reconnects forever."""
    while True:
        try:
            async with websockets.connect(URL, max_size=2 ** 23, ping_interval=None, open_timeout=15) as ws:
                for i, acc in enumerate((MINT_AUTH, MIGRATION)):
                    await ws.send(json.dumps({"jsonrpc": "2.0", "id": i + 1, "method": "logsSubscribe",
                                              "params": [{"mentions": [acc]}, {"commitment": "processed"}]}))
                async for raw in ws:
                    m = json.loads(raw)
                    v = (m.get("params") or {}).get("result", {}).get("value")
                    if v and v.get("err") is None and _new(v.get("signature"), "core"):
                        _on_core(v)
        except Exception:
            STATS["drops"] += 1
        await asyncio.sleep(1)


async def _trades(slot):
    """One connection for WANTED[slot*PER_CONN : (slot+1)*PER_CONN]; follows changes; reconnects forever."""
    while True:
        try:
            async with websockets.connect(URL, max_size=2 ** 23, ping_interval=None, open_timeout=15) as ws:
                subs, pending, rid = {}, {}, 100  # sub id -> mint, request id -> mint
                active = {}                        # mint -> sub id
                while True:
                    with LOCK:
                        want = set(WANTED[slot * PER_CONN:(slot + 1) * PER_CONN])
                    for mint in want - set(active) - set(pending.values()):
                        rid += 1
                        pending[rid] = mint
                        await ws.send(json.dumps({"jsonrpc": "2.0", "id": rid, "method": "logsSubscribe",
                                                  "params": [{"mentions": [mint]}, {"commitment": "processed"}]}))
                    for mint in set(active) - want:
                        sid = active.pop(mint)
                        subs.pop(sid, None)
                        rid += 1
                        await ws.send(json.dumps({"jsonrpc": "2.0", "id": rid, "method": "logsUnsubscribe", "params": [sid]}))
                    try:
                        raw = await asyncio.wait_for(ws.recv(), 1.0)
                    except asyncio.TimeoutError:
                        continue
                    m = json.loads(raw)
                    if "id" in m:
                        mint = pending.pop(m["id"], None)
                        if mint and isinstance(m.get("result"), int):
                            subs[m["result"]] = mint
                            active[mint] = m["result"]
                        continue
                    p = m.get("params") or {}
                    mint = subs.get(p.get("subscription"))
                    v = (p.get("result") or {}).get("value")
                    if mint and v and v.get("err") is None and _new(v.get("signature"), mint):
                        _on_trade(mint, v)
        except Exception:
            STATS["drops"] += 1
        await asyncio.sleep(1)


def start():
    """Start the feeds in a background thread. Returns False when the websockets package is missing."""
    global _loop
    if websockets is None:
        return False
    if _loop:
        return True
    _loop = asyncio.new_event_loop()

    def run():
        asyncio.set_event_loop(_loop)
        tasks = [_core()] + [_trades(i) for i in range(MAX_CONN)]
        _loop.run_until_complete(asyncio.gather(*tasks))

    STATS["started"] = time.time()
    threading.Thread(target=run, daemon=True, name="live-feed").start()
    return True


# ---------- calls for the main thread
def want(mints):
    """The coins whose trades to follow, most important first (only the first PER_CONN*MAX_CONN are followed)."""
    with LOCK:
        WANTED[:] = list(dict.fromkeys(mints))[:PER_CONN * MAX_CONN]
        for m in [m for m in TICKS if m not in WANTED]:
            if not TICKS[m] or time.time() - TICKS[m][-1]["rx"] > 1800:
                del TICKS[m]


def following():
    with LOCK:
        return list(WANTED)


def drain(q):
    with LOCK:
        out = list(q)
        q.clear()
    return out


def trades_since(mint, ts):
    """Trades of a followed coin with chain time > ts (seconds), oldest first."""
    with LOCK:
        return [e for e in TICKS.get(mint, ()) if e["ts"] > ts]


def healthy():
    """True when launches are flowing (pump.fun has ~40-60 per minute)."""
    with LOCK:
        return sum(1 for t in STATS["births"] if time.time() - t < 180) >= 20


def status():
    with LOCK:
        lag = sorted(STATS["lag"])
        births_min = sum(1 for t in STATS["births"] if time.time() - t < 300) / 5
        return {"launches_per_min": round(births_min, 1), "migrations": STATS["migrations"], "trades": STATS["trades"],
                "drops": STATS["drops"], "following": len(WANTED),
                "lag_s": round(lag[len(lag) // 2], 1) if lag else None}
