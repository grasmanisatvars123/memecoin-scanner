"""Newborn study (data only, nothing is bought): what really happens to brand-new pump.fun coins.

Question (owner, 2026-12-02): we buy late, after the checks, and the coins are already fading. Would buying
brand-new coins (10 s - 5 min after launch, with the owner's real click delay and fees) do better? And which live
signals (dev sells, how much the first block bought, unique buyers, buy/sell flow) pick out the few runners?

Two records, both saved under ticks/newborn/ and uploaded with the run's tick artifact:
1. EVERY launch: its bonding-curve state at 10 s, 30 s, 1, 2, 5, 10, 20, 30 and 60 min after birth (one
   getMultipleAccounts call covers 100 coins) -> _births.jsonl, one row per coin once its last snapshot is in.
   Snapshot = [seconds after birth, market cap in SOL, SOL in the curve, 1 if the curve completed (migrated)].
2. A SAMPLE followed trade by trade from birth: the newest launches get a 90 s trial; the ones still alive
   (5+ different buyers, a trade in the last 30 s) are followed up to 30 min -> <mint>.jsonl, one row per trade:
   [chain ts, slot, market cap in SOL, SOL amount, buy 1/0, wallet, received at (local time)]. The launch
   transaction's own trades (the dev's buy) come first.

First local test (2026-12-02, 101 launches): most launches get no trade at all after their first seconds (bundled
spam), 2 of 101 were still alive at 90 s, and some curves use other parameters (start market cap not ~28 SOL, or
huge numbers when the curve is not SOL-quoted): analyse ratios to the 10 s snapshot and drop odd curves.

Coins still waiting for snapshots when a run ends are carried to the next run in cache/ (actions/cache).
"""
import base64, concurrent.futures, hashlib, json, os, struct, threading, time, urllib.request

import live

PUMP = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"     # pump.fun bonding-curve program
SNAPS = [10, 30, 60, 120, 300, 600, 1200, 1800, 3600]    # seconds after birth (10 s = the start, for ratios)
TRIAL, KEEP_FOR, KEEP_MAX, IDLE = 90, 1800, 20, 300      # trial length, max follow, kept at once, stop after idle
RPC = ["https://solana-rpc.publicnode.com", "https://api.mainnet-beta.solana.com"]  # free, no key
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "ticks", "newborn")
PENDING = os.path.join(HERE, "cache", "newborn_pending.json")

BORN = {}      # mint -> {"sym","name","ts","slot","creator","rx","dev_sol","snaps":{sec:[...]}, "fol": [...]}
FOL = {}       # mint -> {"since","kept","rx","buyers":set,"last","n"}
DONE = set()   # mints whose follow ended (never followed twice)
STATS = {"births": 0, "followed": 0, "kept": 0, "rows": 0, "snaps": 0, "snap_calls": 0, "snap_err": 0, "written": 0}
NB_LOCK = threading.RLock()  # newborn runs in its own thread (the scanner's main loop pauses for many seconds)


def _pda(seeds, prog):
    for bump in range(255, -1, -1):
        h = hashlib.sha256(b"".join(seeds) + bytes([bump]) + live.b58d(prog) + b"ProgramDerivedAddress").digest()
        if not live._on_curve(h):
            return live.b58(h)


def curve_pda(mint):
    return _pda([b"bonding-curve", live.b58d(mint)], PUMP)


def _rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for url in RPC:
        try:
            req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json",
                                                                  "User-Agent": "memecoin-scanner/1.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                d = json.load(r)
            if "result" in d:
                return d["result"]
        except Exception:
            pass
    STATS["snap_err"] += 1
    return None


def decode_curve(b64):
    """[market cap in SOL, SOL in the curve, completed 1/0] from a bonding-curve account."""
    b = base64.b64decode(b64)
    vt, vs, _rt, rs, _sup = struct.unpack_from("<QQQQQ", b, 8)
    return [round(vs / vt * 1e6, 3) if vt else 0, round(rs / 1e9, 3), int(b[48] == 1)]


def load():
    try:
        d = json.load(open(PENDING, encoding="utf-8"))
        BORN.update({m: v for m, v in d.items() if time.time() - v["ts"] < SNAPS[-1] + 600})
    except Exception:
        pass


def _intake(now):
    for b in live.drain(live.NEWBORN):
        with live.LOCK:
            ct = list(live.CREATE_TRADES.get(b["mint"], ()))
        BORN[b["mint"]] = {"sym": b["symbol"], "name": b["name"][:40], "ts": b["ts"], "slot": b["slot"],
                           "creator": b["creator"], "rx": b["rx"], "snaps": {},
                           "dev_sol": round(sum(t["sol"] for t in ct if t["buy"]), 4)}
        STATS["births"] += 1


def _end(m, why, now):
    f = FOL.pop(m)
    if m in BORN:
        b = BORN[m]
        b["fol"] = [round(f["since"] - b["rx"], 1), round(now - b["rx"], 1), why, f["n"], len(f["buyers"])]
    DONE.add(m)


def _follow(now):
    for m, f in list(FOL.items()):
        age = now - BORN[m]["rx"] if m in BORN else 1e9
        if not f["kept"] and age > TRIAL:
            if len(f["buyers"]) >= 5 and now - f["last"] < 30 and sum(g["kept"] for g in FOL.values()) < KEEP_MAX:
                f["kept"] = True
                STATS["kept"] += 1
            else:
                _end(m, "trial", now)
        elif f["kept"] and (age > KEEP_FOR or now - f["last"] > IDLE):
            _end(m, "time" if age > KEEP_FOR else "idle", now)
    room = live.NEW_PER_CONN * live.NEW_CONN - len(FOL)
    fresh = sorted([m for m, b in BORN.items() if m not in FOL and m not in DONE and now - b["rx"] < 30],
                   key=lambda m: -BORN[m]["rx"])[:max(0, room)]
    for m in fresh:
        FOL[m] = {"since": now, "kept": False, "rx": 0.0, "buyers": set(), "last": now, "n": 0}
        STATS["followed"] += 1
        with live.LOCK:
            ct = list(live.CREATE_TRADES.get(m, ()))
        _write(m, ct)
    live.want_new(sorted(FOL, key=lambda m: (not FOL[m]["kept"], -FOL[m]["since"])))
    for m, f in FOL.items():
        evs = live.trades_after_rx(m, f["rx"])
        if evs:
            f["rx"] = evs[-1]["rx"]
            evs = [e for e in evs if e["dex"] == "pump-fun"]  # a newborn trades on its curve only
            for e in evs:
                if e["buy"] and e["user"] != BORN.get(m, {}).get("creator"):
                    f["buyers"].add(e["user"])
            if evs:
                f["last"], f["n"] = now, f["n"] + len(evs)
                _write(m, evs)


def _write(m, evs):
    if not evs:
        return
    os.makedirs(OUT, exist_ok=True)
    rows = [[e["ts"], e.get("slot"), round(e["mc_sol"], 4), round(e["sol"], 4), int(e["buy"]), e["user"],
             round(e["rx"], 1)] for e in evs]
    with open(os.path.join(OUT, f"{m}.jsonl"), "a", encoding="utf-8") as fh:
        fh.write("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows))
    STATS["rows"] += len(rows)


def _due(now):
    """Coins with a snapshot due, the earliest snapshots first (a 10 s snapshot cannot wait, a 60 min one can)."""
    due = []
    for m, b in BORN.items():
        age = now - b["ts"]
        for s in SNAPS:
            if str(s) in b["snaps"] or age < s:
                continue
            if age > s + 240:  # too late to count as this snapshot (run gap)
                b["snaps"][str(s)] = None
                continue
            due.append((s, m))
            break
    due.sort()
    due = [m for _, m in due[:300]]
    for m in due:
        BORN[m].setdefault("pda", curve_pda(m))
    return due


def _snapshots():
    """One pass: read the due curves (up to 3 parallel calls of 100, about 3 s each) outside the lock."""
    with NB_LOCK:
        due = _due(time.time())
        pdas = [BORN[m]["pda"] for m in due]
    batches = [(due[i:i + 100], pdas[i:i + 100]) for i in range(0, len(due), 100)]
    if not batches:
        return

    def call(bp):
        r = _rpc("getMultipleAccounts", [bp[1], {"encoding": "base64"}])
        return bp[0], r, time.time()
    with concurrent.futures.ThreadPoolExecutor(3) as ex:
        res = list(ex.map(call, batches))
    with NB_LOCK:
        STATS["snap_calls"] += len(batches)
        for batch, r, t in res:
            if r:
                _assign(batch, r, t)


def _assign(batch, r, t):
    for m, acc in zip(batch, r.get("value") or []):
        b = BORN.get(m)
        if b is None:
            continue
        age = t - b["ts"]
        # the earliest missing snapshot if we are still close to its time, else the latest one reached
        s = next((x for x in SNAPS if str(x) not in b["snaps"] and x <= age <= x + max(15, 0.3 * x)),
                 max(x for x in SNAPS if x <= age))
        try:
            b["snaps"][str(s)] = [round(age)] + decode_curve(acc["data"][0]) if acc else [round(age), None, None, None]
            STATS["snaps"] += 1
        except Exception:
            b["snaps"][str(s)] = [round(age), None, None, None]
        for x in SNAPS:  # snapshots skipped in between (late call) stay empty
            if x < s and str(x) not in b["snaps"]:
                b["snaps"][str(x)] = None


def _flush(now, final=False):
    done = [m for m, b in BORN.items() if m not in FOL and (len(b["snaps"]) >= len(SNAPS)
                                                            or now - b["ts"] > SNAPS[-1] + 600)]
    if not done:
        return
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "_births.jsonl"), "a", encoding="utf-8") as fh:
        for m in done:
            b = BORN.pop(m)
            b.pop("pda", None)
            fh.write(json.dumps({"mint": m, **b}, separators=(",", ":")) + "\n")
            STATS["written"] += 1


def step():
    now = time.time()
    with NB_LOCK:
        _intake(now)
        _follow(now)
        _flush(now)


def start():
    """Two background threads: following (every 0.5 s) and curve snapshots (every 2 s). First cloud run: called from
    the main loop, it missed half of the launches. Second: one thread, the 3 s snapshot calls held the follow loop,
    so following started ~6 s after birth and the 10 s snapshot landed at 15-55 s."""
    def loop(fn, pause, name):
        def run():
            while True:
                try:
                    fn()
                except Exception as e:
                    print(f"newborn {name} error", repr(e), flush=True)
                time.sleep(pause)
        threading.Thread(target=run, daemon=True, name=f"newborn-{name}").start()
    loop(step, 0.5, "follow")
    loop(_snapshots, 2, "snaps")


def save(final=False):
    with NB_LOCK:
        _save(final)


def _save(final):
    now = time.time()
    if final:
        for m in list(FOL):
            _end(m, "run end", now)
    _flush(now)
    os.makedirs(os.path.dirname(PENDING), exist_ok=True)
    json.dump({m: {k: v for k, v in b.items() if k != "pda"} for m, b in BORN.items()},
              open(PENDING, "w", encoding="utf-8"), separators=(",", ":"))


def status():
    with NB_LOCK:
        return {**STATS, "pending": len(BORN), "following": len(FOL), "kept_now": sum(f["kept"] for f in FOL.values())}
