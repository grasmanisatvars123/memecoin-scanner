"""Free live data from Solana's public websocket: no API key, no account, no wallet.

Three feeds, each a `logsSubscribe` on the public RPC (tested 2026-12-01, about 2 s behind the chain):
  - launches:   logs that mention pump.fun's mint authority (it signs every new pump.fun coin)
  - migrations: logs that mention pump.fun's migration wallet (every move from the curve to PumpSwap)
  - trades:     logs that mention one coin's mint, for the coins the paper bot holds (pump.fun and PumpSwap)

Newborns (newborn.py): fresh launches are followed from birth on a second free endpoint (publicnode), because
the Solana public RPC drops connections when one IP opens more than ~5 (tested 2026-12-02: 11 connections ->
hundreds of drops; publicnode held 6 connections x 10 coins with 2 drops and ~1 s lag).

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
URL2 = "wss://solana-rpc.publicnode.com"  # second free endpoint: newborn feeds, and the core feed's fallback
MINT_AUTH = "TSLvdd1pWpHVjahSpsvCXUbgwsL3JAcvokwaKt1eokM"   # pump.fun mint authority: in every launch tx
MIGRATION = "39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg"  # pump.fun migration wallet: in every migration tx
WSOL = "So11111111111111111111111111111111111111112"
PER_CONN = 8   # coins per trade connection (25 on one connection got it dropped)
MAX_CONN = 4   # trade connections (32 coins: every checked coin is followed for 60 min)
NEW_PER_CONN = 10  # newborn coins per publicnode connection
NEW_CONN = 6       # newborn connections (60 fresh launches followed at once)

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
                uri, o = _str(b, o)
                out.append({"k": "create", "name": nm, "symbol": sym, "uri": uri, "mint": b58(b[o:o + 32]),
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
WANTED_NEW = []                              # newborn mints (newborn.py), on the URL2 connections
NEWBORN = collections.deque(maxlen=3000)     # every launch for newborn.py: {"mint","symbol","name","ts","slot","creator"}
CREATE_TRADES = collections.OrderedDict()    # mint -> trades inside the launch transaction itself (the dev's buy)
SUBBED = {}                                  # mint -> local time its trade subscription was confirmed
STATS = {"births": collections.deque(maxlen=5000), "migrations": 0, "trades": 0, "drops": 0,
         "lag": collections.deque(maxlen=300), "started": 0.0}
URIS = collections.OrderedDict()             # mint -> metadata uri of launches seen live (saves a Solana call)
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


def _on_core(v, slot=None):
    evs = decode(v.get("logs"))
    now = time.time()
    with LOCK:
        mig = {e["mint"] for e in evs if e["k"] == "migrated"}
        for e in evs:
            if e["k"] == "create":
                BIRTHS.append({k: e[k] for k in ("mint", "symbol", "name", "ts", "creator")})
                NEWBORN.append({**{k: e[k] for k in ("mint", "symbol", "name", "ts", "creator")}, "slot": slot, "rx": now})
                ct = [{**t, "slot": slot, "rx": now} for t in evs if t["k"] == "trade" and t.get("mint") == e["mint"]]
                CREATE_TRADES[e["mint"]] = ct
                while len(CREATE_TRADES) > 5000:
                    CREATE_TRADES.popitem(last=False)
                URIS[e["mint"]] = e["uri"]
                while len(URIS) > 20000:
                    URIS.popitem(last=False)
                STATS["births"].append(now)
                STATS["lag"].append(now - e["ts"])
            elif e["k"] == "pool" and e["quote"] == WSOL and (e["base"] in mig or not mig):
                MIGRATIONS.append({"mint": e["base"], "pool": e["pool"], "ts": e["ts"]})
                STATS["migrations"] += 1
                mig.discard(e["base"])
        for m in mig:  # migration seen but no pool event decoded: still useful
            MIGRATIONS.append({"mint": m, "pool": None, "ts": int(now)})
            STATS["migrations"] += 1


def _on_trade(mint, v, slot=None):
    now = time.time()
    with LOCK:
        q = TICKS.setdefault(mint, collections.deque(maxlen=4000))
        for e in decode(v.get("logs")):
            if e["k"] != "trade" or e["mc_sol"] <= 0:
                continue
            if e["dex"] == "pump-fun" and e["mint"] != mint:
                continue  # another coin in the same transaction (multi-hop swap)
            e["rx"] = now
            e["slot"] = slot
            q.append(e)
            STATS["trades"] += 1
            STATS["lag"].append(now - e["ts"])


async def _core():
    """Launches and migrations on one connection; reconnects forever (switching endpoint after 3 drops in a row)."""
    fails = 0
    while True:
        try:
            async with websockets.connect(URL if (fails // 3) % 2 == 0 else URL2, max_size=2 ** 23, ping_interval=None, open_timeout=15) as ws:
                for i, acc in enumerate((MINT_AUTH, MIGRATION)):
                    await ws.send(json.dumps({"jsonrpc": "2.0", "id": i + 1, "method": "logsSubscribe",
                                              "params": [{"mentions": [acc]}, {"commitment": "processed"}]}))
                async for raw in ws:
                    m = json.loads(raw)
                    res = (m.get("params") or {}).get("result", {})
                    v = res.get("value")
                    if v and v.get("err") is None and _new(v.get("signature"), "core"):
                        fails = 0
                        _on_core(v, (res.get("context") or {}).get("slot"))
        except Exception:
            STATS["drops"] += 1
            fails += 1
        await asyncio.sleep(1)


async def _trades(slot, new=False):
    """One connection for WANTED[slot*PER_CONN : (slot+1)*PER_CONN] (or WANTED_NEW on URL2 when new);
    follows changes; reconnects forever."""
    lst, per = (WANTED_NEW, NEW_PER_CONN) if new else (WANTED, PER_CONN)
    while True:
        try:
            async with websockets.connect(URL2 if new else URL, max_size=2 ** 23, ping_interval=None, open_timeout=15) as ws:
                subs, pending, rid = {}, {}, 100  # sub id -> mint, request id -> mint
                active = {}                        # mint -> sub id
                while True:
                    with LOCK:
                        want = set(lst[slot * per:(slot + 1) * per])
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
                            with LOCK:
                                SUBBED.setdefault(mint, time.time())
                        continue
                    p = m.get("params") or {}
                    mint = subs.get(p.get("subscription"))
                    v = (p.get("result") or {}).get("value")
                    if mint and v and v.get("err") is None and _new(v.get("signature"), mint):
                        _on_trade(mint, v, ((p.get("result") or {}).get("context") or {}).get("slot"))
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
        tasks = [_core()] + [_trades(i) for i in range(MAX_CONN)] + [_trades(i, True) for i in range(NEW_CONN)]
        _loop.run_until_complete(asyncio.gather(*tasks))

    STATS["started"] = time.time()
    threading.Thread(target=run, daemon=True, name="live-feed").start()
    return True


# ---------- coin metadata (the links a dev puts on pump.fun)
META_PROG = "metaqbxxUerdq28cj1RbAWkYQm3ybzjb6a8bt518x1s"
_P = 2 ** 255 - 19
_D = (-121665 * pow(121666, _P - 2, _P)) % _P


def b58d(s):
    n = 0
    for ch in s:
        n = n * 58 + B58.index(ch)
    return n.to_bytes(32, "big")


def _on_curve(b):
    y = int.from_bytes(b, "little") & ((1 << 255) - 1)
    if y >= _P:
        return False
    x2 = (y * y - 1) * pow(_D * y * y + 1, _P - 2, _P) % _P
    return x2 == 0 or pow(x2, (_P - 1) // 2, _P) == 1


def metadata_pda(mint):
    """Metaplex metadata account of an older (non Token-2022) pump.fun coin."""
    seeds = b"metadata" + b58d(META_PROG) + b58d(mint)
    for bump in range(255, -1, -1):
        h = hashlib.sha256(seeds + bytes([bump]) + b58d(META_PROG) + b"ProgramDerivedAddress").digest()
        if not _on_curve(h):
            return b58(h)


def metaplex_uri(data):
    o = 1 + 32 + 32
    out = []
    for _ in range(3):
        n = struct.unpack_from("<I", data, o)[0]
        out.append(data[o + 4:o + 4 + n].rstrip(b"\x00").decode("utf-8", "replace"))
        o += 4 + n
    return out[2]


def uri_for(mint):
    with LOCK:
        return URIS.get(mint)


# ---------- calls for the main thread
def want(mints):
    """The coins whose trades to follow, most important first (only the first PER_CONN*MAX_CONN are followed)."""
    with LOCK:
        WANTED[:] = list(dict.fromkeys(mints))[:PER_CONN * MAX_CONN]
        for m in [m for m in TICKS if m not in WANTED and m not in WANTED_NEW]:
            if not TICKS[m] or time.time() - TICKS[m][-1]["rx"] > 1800:
                del TICKS[m]


def want_new(mints):
    """The newborn coins to follow (newborn.py), at most NEW_PER_CONN*NEW_CONN."""
    with LOCK:
        WANTED_NEW[:] = list(dict.fromkeys(mints))[:NEW_PER_CONN * NEW_CONN]
        keep = set(WANTED) | set(WANTED_NEW)
        for m in [m for m in SUBBED if m not in keep]:
            del SUBBED[m]


def following():
    with LOCK:
        return list(WANTED)


def drain(q):
    with LOCK:
        out = list(q)
        q.clear()
    return out


def trades_after_rx(mint, rx):
    """Trades of a followed coin received after rx (local time), oldest first: for recording without gaps or repeats."""
    with LOCK:
        return [e for e in TICKS.get(mint, ()) if e["rx"] > rx]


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
                "drops": STATS["drops"], "following": len(WANTED), "newborns": len(WANTED_NEW),
                "lag_s": round(lag[len(lag) // 2], 1) if lag else None}
