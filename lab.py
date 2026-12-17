"""Strategy lab: scores many fixed paper rules on every NEW checked coin, automatically (fake money, nothing is bought).

Why: picking the best of 46 rules on one evening's coins found "K" (+8% per trade). On the next 42 coins K lost 16%,
and live it lost 20%: the edge was luck. The only honest score is on coins the rule never saw. So the rules here are
frozen with the date they were added, every coin is scored once when its hour of trades is complete, and the
leaderboard shows the result on coins checked AFTER each rule was added ("forward").

Input: the tick artifacts of recent scan runs (every trade of every checked coin for ~65 min after its check, see
scanner.py record_ticks), downloaded by .github/workflows/lab.yml into one folder: <dir>/<run_id>/<mint>.jsonl.
Rows: [chain ts, market cap in SOL, SOL amount, buy 1/0, wallet, dex, pool]. A coin spans 2-3 runs: rows are merged.
Also scores brand-new launches from the newborn study (<dir>/<run_id>/newborn/_births.jsonl).

Output: lab/results.json (kept in the Actions cache, too big for git: one result per coin per rule; "dead" = no trade to enter on), lab/LAB.md (leaderboard), docs/lab.json (dashboard).

Simulation (same as the 2026-12-02 study): entry = first trade >= 15 s after the first recorded trade (the owner's
click delay), at that trade's market cap. Exit = the first trade >= 10 s after the rule fires (reaction). Costs 5%
round trip (pump fee + slippage both ways, close to paper.py). Max hold 55 min.
"""
import calendar, collections, glob, json, os, statistics as st, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "lab")
RES = os.path.join(OUT, "results.json")
COST = 0.05
COMPLETE_AFTER = 4200  # score a coin once its first trade is 70 min older than the newest trade in the data

# ---- rules: entry filter x exit. Never edit a rule in place: add a new one (new id, new date). ----
FILTERS = {
    "all": ("every checked coin", lambda f: True),
    "flow": ("net SOL in and 5+ buyers in the 15 s before entry", lambda f: f["net"] >= 0 and f["buyers"] >= 5),
    "busy": ("15+ different buyers in the 15 s before entry", lambda f: f["buyers"] >= 15),
    "swap": ("already migrated (PumpSwap)", lambda f: f["dex"] == "pumpswap"),
    "swapflow": ("PumpSwap + net SOL in", lambda f: f["dex"] == "pumpswap" and f["net"] >= 0),
    "notdump": ("price not down 10%+ in the 15 s before entry", lambda f: f["trend"] >= 0.9),
    # added 2026-12-02 22:30 UTC. Smart wallets are learned walk-forward: only from coins whose hour ended before
    # this coin's check (2+ early buys, 2/3 of them in coins that went on to 2x). First look (165 coins, tiny
    # samples): coins with such a buyer reached 2x 60% of the time vs 29%.
    "smart": ("a smart wallet bought in the 15 s before entry", lambda f: f.get("smart", 0) >= 1),
    # added 2026-12-03 20:15 UTC = paper account M2's entry: positive on the study coins, the forward coins and K's
    # real paper fills (+6% / +4% / +10%), but picked after seeing all three. Forward from here only.
    "m2": ("M2: 15+ buyers, net SOL in, price not down 10%+", lambda f: f["buyers"] >= 15 and f["net"] >= 0
           and f["trend"] >= 0.9),
    # added 2026-12-14 16:40 UTC (Orangie's course: memecoins = attention). The coin's name matches a term trending
    # OUTSIDE crypto (Google Trends daily RSS US/GB/CA/AU, Wikipedia most-read, last 48 h; trends.py), recorded by
    # the scanner at the check. attn1 = and no other checked coin used that word in the last 48 h. Same as paper T.
    "attn": ("name matches an outside trend (Google Trends / Wikipedia)", lambda f: f.get("attn", 0) >= 1),
    "attn1": ("first checked coin named after an outside trend", lambda f: f.get("attn", 0) >= 1
              and f.get("attn_first")),
}
FILTER_ADDED = {"smart": "2026-12-02T22:30:00Z", "m2": "2026-12-03T20:15:00Z", "attn": "2026-12-14T16:40:00Z",
                "attn1": "2026-12-14T16:40:00Z"}
SMART_MIN, SMART_RATE = 2, 0.66
EXITS = {
    "hold": ("hold 55 min", {"kind": "hold"}),
    "K": ("stop -50%, out at +60%", {"kind": "stop_tp", "sl": 0.5, "tp": 0.6}),
    "s35t30": ("stop -35%, out at +30%", {"kind": "stop_tp", "sl": 0.35, "tp": 0.3}),
    "s20t30": ("stop -20%, out at +30%", {"kind": "stop_tp", "sl": 0.2, "tp": 0.3}),
    "s50t100": ("stop -50%, out at 2x", {"kind": "stop_tp", "sl": 0.5, "tp": 1.0}),
    "trail25": ("trail 25% from the top, stop -50%", {"kind": "trail", "tr": 0.25, "sl": 0.5}),
    "buyers8": ("out when <8 buyers in 60 s, stop -50%", {"kind": "buyers", "w": 60, "k": 8, "sl": 0.5}),
}
RULES_ADDED = "2026-12-02T22:00:00Z"
NEWBORN = {  # brand-new launches: bought at 60 s after birth, curve snapshots only (coarse), K-like exit
    "nb_all": ("every launch, buy at 60 s", lambda s: True),
    "nb_1_15": ("launch with 1-15 SOL in the curve at 60 s", lambda s: 1 <= s < 15),
    "nb_15_85": ("launch with 15-85 SOL in the curve at 60 s (big early buys)", lambda s: 15 <= s < 85),
}
START_MC, MIG_MC = 27.959, 410.0
# speed test (2026-12-14, owner: would a faster terminal like Axiom help?): the same coins and exits, entered
# 2 / 5 / 10 / 15 / 30 s after the first recorded trade after our check instead of 15 s. Not a rule: a measurement.
SPEEDS, SPEED_EXITS = (2, 5, 10, 15, 30), ("K", "s50t100", "hold")


def _ts(iso):
    return calendar.timegm(time.strptime(iso, "%Y-%m-%dT%H:%M:%SZ"))


def load_ticks(d, only=None):
    coins = collections.defaultdict(dict)
    newest = 0
    for f in glob.glob(os.path.join(d, "*", "*.jsonl")):
        if only is not None and os.path.basename(os.path.dirname(f)) not in only:
            continue
        m = os.path.basename(f)[:-6]
        if m.startswith("_"):
            continue
        for line in open(f, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r[1] <= 0:
                continue
            coins[m][(r[0], r[3], round(r[1], 4), r[2], r[4])] = r
            newest = max(newest, r[0])
    return {m: _main_pool(sorted(v.values(), key=lambda r: r[0])) for m, v in coins.items()}, newest


def _main_pool(rows):
    """Keep the curve trades and the PumpSwap trades of the coin's busiest pool only. The live feed records every
    PumpSwap pool a coin trades in, some quoted in other tokens; mixed together they gave a fake +925,764% mean for
    all+K (2026-12-05: one coin's ticks jumped 2,500 -> 16,000,000 -> 14 SOL market cap between pools).
    PumpSwap trades before the coin's last curve trade are dropped too: the coin had not migrated yet, so that pool
    was someone's side pool at a made-up price (2026-12-05: a curve coin at 65 SOL showed one 13,444 SOL trade)."""
    last_curve = max((r[0] for r in rows if not (len(r) > 5 and r[5] == "pumpswap")), default=0)
    rows = [r for r in rows if not (len(r) > 5 and r[5] == "pumpswap" and r[0] < last_curve)]
    pools = collections.Counter(r[6] for r in rows if len(r) > 6 and r[5] == "pumpswap")
    if len(pools) < 2:
        return rows
    main = pools.most_common(1)[0][0]
    return [r for r in rows if not (len(r) > 6 and r[5] == "pumpswap" and r[6] != main)]


def after_check(ticks, chk):
    """Keep only trades from the scanner's check on. Until 2026-12-17 the recorder also wrote trades from BEFORE the
    check for coins the newborn study had followed since birth (~14% of coins). The scanner checks a coin because it
    went up, so entering there bought the past: +75% per trade, all fake, and every lab rule looked better than it
    was. lab/check_times.json = check times of older coins, recovered from the git history of state/seen.json.
    Coins with no known check time are dropped. Adds the attention tag of older coins to chk too."""
    try:
        old = json.load(open(os.path.join(OUT, "check_times.json"), encoding="utf-8"))
    except (OSError, ValueError):
        old = {"ts": {}, "attn": {}}
    for m, (words, first) in old["attn"].items():
        chk.setdefault(m, {"ts": old["ts"][m], "attn": words, "attn_first": first})
    out = {}
    for m, rows in ticks.items():
        t = (chk.get(m) or {}).get("ts") or old["ts"].get(m)
        if t:
            rows = [r for r in rows if r[0] >= t - 1]
            if rows:
                out[m] = rows
    return out


def _first_at(rows, t, i0=0):
    for i in range(i0, len(rows)):
        if rows[i][0] >= t:
            return i
    return None


def entry_of(rows):
    i = _first_at(rows, rows[0][0] + 15)
    if i is None or rows[i][0] > rows[0][0] + 180:  # paper.py gives up after 3 min without a trade
        return None, None
    if len(rows[i]) > 5 and rows[i][5] == "pumpswap" and rows[i][1] < 20:
        return None, None  # thin or non-SOL PumpSwap pool: paper skips these too (MIN_SWAP_MC_SOL)
    pre = rows[:i]
    f = {"net": sum(r[2] if r[3] else -r[2] for r in pre), "buyers": len({r[4] for r in pre if r[3]}),
         "trend": rows[i][1] / rows[0][1], "dex": rows[i][5] if len(rows[i]) > 5 else "pump-fun"}
    return i, f


def simulate(rows, i, p):
    entry, te = rows[i][1], rows[i][0]
    peak = entry
    win = collections.deque()
    for j in range(i + 1, len(rows)):
        ts, mc = rows[j][0], rows[j][1]
        if ts - te > 3300:
            return mc / entry - 1 - COST
        peak = max(peak, mc)
        win.append(rows[j])
        while win and ts - win[0][0] > p.get("w", 60):
            win.popleft()
        k = p["kind"]
        if k == "hold":
            fire = False
        elif k == "stop_tp":
            fire = mc <= entry * (1 - p["sl"]) or mc >= entry * (1 + p["tp"])
        elif k == "trail":
            fire = mc <= peak * (1 - p["tr"]) or mc <= entry * (1 - p["sl"])
        else:  # buyers
            fire = ts - te > p["w"] and (len({r[4] for r in win if r[3]}) < p["k"] or mc <= entry * (1 - p["sl"]))
        if k == "stop_tp" and mc >= entry * (1 + p["tp"]):
            # a take-profit is a limit sell: it fills AT the target. Selling "10 s later" sometimes landed far above
            # it (+500%) and made every K rule look ~13% per trade better than paper ever got (2026-12-05).
            return p["tp"] - COST
        if fire:
            x = _first_at(rows, ts + 10, j)
            return (rows[x][1] if x is not None else rows[-1][1]) / entry - 1 - COST
    return rows[-1][1] / entry - 1 - COST


def speed_test(rows):
    out = {}
    for d in SPEEDS:
        i = _first_at(rows, rows[0][0] + d)
        if i is None or rows[i][0] > rows[0][0] + 180:
            continue
        if len(rows[i]) > 5 and rows[i][5] == "pumpswap" and rows[i][1] < 20:
            continue
        for eid in SPEED_EXITS:
            out[f"{d}:{eid}"] = round(simulate(rows, i, EXITS[eid][1]), 4)
    return out


def speed_board(R):
    """Only coins scored at every delay, so each row compares the same coins."""
    cs = [c["sp"] for c in R["coins"].values() if c.get("sp") and all(f"{d}:K" in c["sp"] for d in SPEEDS)]
    return {"coins": len(cs), "rows": [{"delay": d, **{e: stats([c[f"{d}:{e}"] for c in cs]) for e in SPEED_EXITS}}
                                        for d in SPEEDS]}


def early_buyers(rows):
    i, _ = entry_of(rows)
    return sorted({r[4] for r in rows[:i] if r[3]}) if i is not None else []


def ran_2x(rows):
    i, _ = entry_of(rows)
    return i is not None and max(r[1] for r in rows[i:]) >= 2 * rows[i][1]


def score_coin(rows, smart=0, attn=None):
    i, f = entry_of(rows)
    if i is None:
        return None
    f["smart"] = smart
    if attn and attn.get("attn"):
        f["attn"], f["attn_first"] = len(attn["attn"]), bool(attn.get("attn_first"))
    res = {}
    for fid, (_, fn) in FILTERS.items():
        if fn(f):
            for eid, (_, p) in EXITS.items():
                res[f"{fid}+{eid}"] = round(simulate(rows, i, p), 4)
    return {"t": rows[0][0], "te": rows[i][0], "f": {k: (round(v, 3) if isinstance(v, float) else v) for k, v in f.items()}, "r": res}


def _mc(b, s):
    v = b["snaps"].get(str(s))
    if not v or v[1] is None:
        return None
    return MIG_MC if v[3] == 1 else v[1]


def score_newborn(b):
    """Buy at the 60 s snapshot, K-like exit on the later snapshots (misses peaks between them: conservative)."""
    entry = _mc(b, 60)
    vals = [v[1] for v in b["snaps"].values() if v and v[1] is not None and v[3] != 1]
    if not entry or not vals or min(vals) < START_MC - 0.05 or max(vals) > 20000:
        return None  # not a standard SOL curve
    path = [_mc(b, s) for s in (120, 300, 600, 1200, 1800, 3600)]
    if any(p is None for p in path):
        return None
    r = path[-1] / entry - 1 - COST
    for p in path:
        if p >= entry * 1.6:
            r = 0.6 - COST
            break
        if p <= entry * 0.5:
            r = p / entry - 1 - COST
            break
    sol = b["snaps"]["60"][2] or 0
    return {"t": b["ts"], "sol60": sol, "r": {k: round(r, 4) for k, (_, fn) in NEWBORN.items() if fn(sol)}}


def stats(xs):
    if not xs:
        return {"n": 0}
    top = sorted(xs, reverse=True)
    sd = st.pstdev(xs) if len(xs) > 1 else 0
    return {"n": len(xs), "mean": round(st.mean(xs), 4), "median": round(st.median(xs), 4),
            "win": round(sum(x > 0 for x in xs) / len(xs), 3),
            "no_top3": round(st.mean(top[3:]), 4) if len(top) > 6 else None,
            "lo": round(st.mean(xs) - 2 * sd / len(xs) ** 0.5, 4)}  # rough lower bound of the mean (2 standard errors)


def main(d, only=None):
    os.makedirs(OUT, exist_ok=True)
    R = json.load(open(RES, encoding="utf-8")) if os.path.exists(RES) else {}
    if R.get("version") != 6:  # v6 (2026-12-17): only trades after the scanner's check (look-ahead fix): rescore
        R = {"version": 6, "coins": {}, "newborn": R.get("newborn", {}), "wallets": {}, "pending_w": [],
             "pinged": R.get("pinged")}
    ticks, newest = load_ticks(d, only)
    try:  # the scanner's check record of each coin (attention match); the repo checkout has the latest state
        CHK = json.load(open(os.path.join(HERE, "state", "seen.json"), encoding="utf-8")).get("coins", {})
    except (OSError, ValueError):
        CHK = {}
    ticks = after_check(ticks, CHK)
    oldest_run_start = min((r[0][0] for r in ticks.values()), default=0)
    added = 0
    W = R["wallets"]  # wallet -> [early buys in coins that went 2x, early buys]
    todo = sorted((rows[0][0], m) for m, rows in ticks.items()
                  if m not in R["coins"] and newest - rows[0][0] >= COMPLETE_AFTER
                  and not (rows[0][0] < oldest_run_start + 600 and R["coins"]))  # start may be cut: had it before
    for t, m in todo:
        # learn from coins whose hour ended before this coin's check (what a live bot would know)
        ready = [p for p in R["pending_w"] if p[0] <= t]
        R["pending_w"] = [p for p in R["pending_w"] if p[0] > t]
        for _, ws, won in ready:
            for u in ws:
                w = W.setdefault(u, [0, 0])
                w[0] += won
                w[1] += 1
        rows = ticks[m]
        eb = early_buyers(rows)
        smart = sum(1 for u in eb if u in W and W[u][1] >= SMART_MIN and W[u][0] / W[u][1] >= SMART_RATE)
        sc = score_coin(rows, smart, CHK.get(m))
        R["coins"][m] = sc or {"t": t, "dead": 1, "r": {}}
        R["coins"][m]["sp"] = speed_test(rows)
        if eb:
            R["pending_w"].append([t + 3600, eb, int(ran_2x(rows))])
        added += 1
    for m, rows in ticks.items():  # speed test for coins scored before it existed (backfill fills history)
        c = R["coins"].get(m)
        if c is not None and "sp" not in c and newest - rows[0][0] >= COMPLETE_AFTER \
                and not rows[0][0] < oldest_run_start + 600:
            c["sp"] = speed_test(rows)
    R["pending_w"].sort()
    if len(W) > 50000:  # keeps the cache small: forget wallets seen early only once
        R["wallets"] = {u: w for u, w in W.items() if w[1] >= 2}
    nb_added = 0
    for f in glob.glob(os.path.join(d, "*", "newborn", "_births.jsonl")):
        if only is not None and os.path.basename(os.path.dirname(os.path.dirname(f))) not in only:
            continue
        for line in open(f, encoding="utf-8"):
            try:
                b = json.loads(line)
            except ValueError:
                continue
            if b["mint"] in R["newborn"]:
                continue
            sc = score_newborn(b)
            if sc:
                R["newborn"][b["mint"]] = sc
                nb_added += 1
    R["coins"] = {m: v for m, v in R["coins"].items() if v["t"] > time.time() - 30 * 86400}  # ~400 a day
    R["newborn"] = {m: v for m, v in R["newborn"].items() if v["t"] > time.time() - 7 * 86400}  # ~14,000 a day
    R["updated"] = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    # one morning ping a day: the first run at or after 04 UTC (GitHub starts scheduled runs late, often by hours:
    # 2026-12-03 the "04:17" run never came, the runs were 02:35 and 06:34, so "hour == 4" sent nothing)
    today = time.strftime("%Y-%m-%d", time.gmtime())
    ping = os.environ.get("NTFY_TOPIC") and not os.environ.get("NO_PING") and (os.environ.get("FORCE_PING") or
                                             (time.gmtime().tm_hour >= 4 and R.get("pinged") != today))
    if ping:
        R["pinged"] = today
    json.dump(R, open(RES, "w", encoding="utf-8"), separators=(",", ":"))
    board = leaderboard(R)
    # the smart wallets as of now, for paper account S (scan runs read it at start; public on-chain addresses)
    smart = sorted(u for u, w in R["wallets"].items() if w[1] >= SMART_MIN and w[0] / w[1] >= SMART_RATE)
    json.dump({"updated": R["updated"], "min_buys": SMART_MIN, "min_rate": SMART_RATE, "wallets": smart},
              open(os.path.join(OUT, "smart_wallets.json"), "w", encoding="utf-8"), separators=(",", ":"))
    write_md(board, R)
    json.dump(board, open(os.path.join(HERE, "docs", "lab.json"), "w", encoding="utf-8"), separators=(",", ":"))
    if ping:
        morning_ping(board)
    print(f"lab: {added} new coins scored ({len(R['coins'])} kept), {nb_added} new launches ({len(R['newborn'])} kept)")


def leaderboard(R):
    rows = []
    for fid, (fd, _) in FILTERS.items():
        t_add = _ts(max(RULES_ADDED, FILTER_ADDED.get(fid, "")))
        for eid, (ed, _) in EXITS.items():
            k = f"{fid}+{eid}"
            allx = [c["r"][k] for c in R["coins"].values() if k in c["r"]]
            fwd = [c["r"][k] for c in R["coins"].values() if k in c["r"] and c["t"] >= t_add]
            rows.append({"id": k, "entry": fd, "exit": ed, "forward": stats(fwd), "all": stats(allx),
                         "since": max(RULES_ADDED, FILTER_ADDED.get(fid, ""))})
    t_add = _ts(RULES_ADDED)
    nb = []
    for k, (desc, _) in NEWBORN.items():
        allx = [c["r"][k] for c in R["newborn"].values() if k in c["r"]]
        fwd = [c["r"][k] for c in R["newborn"].values() if k in c["r"] and c["t"] >= t_add]
        nb.append({"id": k, "entry": desc, "exit": "stop -50% / out at +60% on curve snapshots", "forward": stats(fwd),
                   "all": stats(allx)})
    rows.sort(key=lambda r: -(r["forward"].get("mean") if r["forward"]["n"] >= 10 else -9))
    scored = [c for c in R["coins"].values() if not c.get("dead")]
    return {"updated": R["updated"], "rules_added": RULES_ADDED, "coins": len(R["coins"]),
            "coins_traded": len(scored), "coins_forward": sum(c["t"] >= t_add for c in scored),
            "smart_wallets": sum(1 for w in R["wallets"].values() if w[1] >= SMART_MIN and w[0] / w[1] >= SMART_RATE),
            "rules": rows, "newborn": nb, "launches": len(R["newborn"]), "reality": reality(R),
            "speed": speed_board(R)}


def reality(R):
    """Check the simulation against the paper accounts' real fills (live prices, real stop gaps). On the same coin
    and the same entry (within 30 s), is the lab's K result close to what paper K got? And which entry filters
    pick better trades by the paper outcome itself? First check (2026-12-03, 85 matched K trades): lab -17.4%,
    paper -11.5% per trade, so the simulation is not rosier than live paper."""
    try:
        S = json.load(open(os.path.join(HERE, "paper", "state.json"), encoding="utf-8"))
    except Exception:
        return {}
    out = {}
    for name, a in S["accounts"].items():
        pairs, by = [], {}
        for t in a["closed"]:
            c = R["coins"].get(t["ca"])
            if not c or c.get("dead") or "all+K" not in c["r"]:
                continue
            if abs(t["entry_ts"] - c.get("te", c["t"] + 15)) > 30:  # paper entered on a later check of the coin
                continue
            pairs.append((t["pnl_pct"], c["r"]["all+K"]))
            for fid, (_, fn) in FILTERS.items():
                if fn(c["f"]):
                    by.setdefault(fid, []).append(t["pnl_pct"])
        if pairs:
            out[name.split()[0]] = {"n": len(pairs), "paper": round(st.mean(p for p, _ in pairs), 4),
                                    "lab": round(st.mean(x for _, x in pairs), 4),
                                    "filters": {f: stats(v) for f, v in by.items()}}
    return out


def morning_ping(b):
    """One phone message a day (first lab run after 04 UTC, ~06:00+ Riga): the lab's best forward rules and the paper accounts."""
    import urllib.request
    fw = [r for r in b["rules"] if r["forward"]["n"] >= 10]
    lines = []
    for r in fw[:3]:
        f = r["forward"]
        ok = f["n"] >= 100 and f["lo"] > 0 and (f["no_top3"] or 0) > 0
        lines.append(f"{'PROVEN ' if ok else 'not proven yet: '}{r['entry']} -> {r['exit']}: {f['mean']:+.1%}/trade, {f['n']} coins, "
                     f"wins {f['win']:.0%}, low {f['lo']:+.1%}")
    base = next((r for r in b["rules"] if r["id"] == "all+hold"), None)
    if base and base["forward"]["n"]:
        lines.append(f"Buy everything and hold: {base['forward']['mean']:+.1%}")
    try:
        S = json.load(open(os.path.join(HERE, "paper", "state.json"), encoding="utf-8"))
        for n, a in S["accounts"].items():
            c = a["closed"]
            if c:
                lines.append(f"Paper {n.split()[0]}: {len(c)} trades, {st.mean(t['pnl_pct'] for t in c):+.1%}/trade, "
                             f"{sum(t['pnl_sol'] for t in c):+.3f} SOL")
    except Exception as e:
        print("paper summary error", repr(e))
    k = b.get("reality", {}).get("K")
    if k and k["n"] >= 10:
        lines.append(f"Reality check ({k['n']} paper K trades): paper {k['paper']:+.1%}, lab {k['lab']:+.1%}/trade")
    if not fw:
        lines.insert(0, f"Not enough new coins yet ({b['coins_forward']} since the rules froze).")
    lines.append("Nothing is proven until a rule stays positive over 100+ new coins. Paper only.")
    try:
        req = urllib.request.Request(f"https://ntfy.sh/{os.environ['NTFY_TOPIC']}", data="\n".join(lines).encode("utf-8"),
                                     headers={"Title": "Morning lab report", "Tags": "test_tube", "Priority": "default",
                                              "Click": "https://grasmanisatvars123.github.io/memecoin-scanner/#lab"})
        urllib.request.urlopen(req, timeout=20).read()
    except Exception as e:
        print("ntfy error", repr(e))


def _p(x):
    return "-" if x is None else f"{x:+.1%}"


def write_md(b, R):
    L = ["# Strategy lab", "",
         f"Updated {b['updated']}. Paper only: nothing is bought. Rules frozen since {b['rules_added']}; "
         f"\"forward\" = coins checked after that (the rule never saw them). {b['coins_traded']} checked coins scored "
         f"({b['coins_forward']} forward), {b['launches']} brand-new launches. Smart wallets known: {b['smart_wallets']}.", "",
         f"Read it with care: with {len(b['rules'])} rules, the best one beats the rest by luck alone. A rule is worth real money only "
         "if its forward mean stays above zero over 100+ coins AND its \"low\" (mean minus 2 standard errors) is above "
         "zero AND it still wins without its 3 best coins.", "",
         "| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in b["rules"]:
        f, a = r["forward"], r["all"]
        L.append(f"| {r['id']} | {r['entry']} | {r['exit']} | {f['n']} | {_p(f.get('mean'))} | {_p(f.get('median'))} | "
                 f"{'-' if not f['n'] else format(f['win'], '.0%')} | {_p(f.get('no_top3'))} | {_p(f.get('lo'))} | "
                 f"{a['n']} | {_p(a.get('mean'))} |")
    L += ["", "## Brand-new launches (bought 60 s after birth)", "",
          "| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |", "|---|---|---|---|---|---|---|---|"]
    for r in b["newborn"]:
        f, a = r["forward"], r["all"]
        L.append(f"| {r['id']} | {r['entry']} | {f['n']} | {_p(f.get('mean'))} | {_p(f.get('median'))} | "
                 f"{'-' if not f['n'] else format(f['win'], '.0%')} | {a['n']} | {_p(a.get('mean'))} |")
    for acc, x in b.get("reality", {}).items():
        L += ["", f"## Reality check: paper {acc} vs the lab", "",
              f"{x['n']} paper {acc} trades on coins the lab also scored, same entry (within 30 s): paper got "
              f"{_p(x['paper'])} per trade, the lab's K simulation {_p(x['lab'])}. The lab is too rosy if its number "
              "is much higher. Below: the paper trades' real results, split by the lab's entry filters.", "",
              "| Filter | Paper trades | Mean | Median | Wins |", "|---|---|---|---|---|"]
        for fid, f in x["filters"].items():
            L.append(f"| {fid} | {f['n']} | {_p(f.get('mean'))} | {_p(f.get('median'))} | "
                     f"{'-' if not f['n'] else format(f['win'], '.0%')} |")
    sp = b.get("speed") or {}
    if sp.get("coins"):
        L += ["", "## Speed test: does a faster click help?", "",
              f"The same {sp['coins']} coins, entered N seconds after the first trade we recorded after the check "
              "(the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).", "",
              "| Entry delay | " + " | ".join(EXITS[e][0] for e in SPEED_EXITS) + " |",
              "|---|" + "---|" * len(SPEED_EXITS)]
        for r in sp["rows"]:
            L.append(f"| {r['delay']} s | " + " | ".join(
                f"{_p(r[e].get('mean'))} ({format(r[e]['win'], '.0%')})" for e in SPEED_EXITS) + " |")
    L += ["", "Made by lab.py (.github/workflows/lab.yml, every 2 hours)."]
    open(os.path.join(OUT, "LAB.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def backfill(d, runs_file, hours=14, step=12):
    """Rescore a long history (e.g. 72 h after a scoring fix) in 14 h windows stepping 12 h, oldest first, just as
    the 2-hourly runs saw it, so the walk-forward smart-wallet table is learned in time order."""
    runs = sorted((_ts(c), i) for i, c in (line.split() for line in open(runs_file) if line.strip()))
    if not runs:
        return
    end, last = runs[0][0] + hours * 3600, runs[-1][0]
    while True:
        end = min(end, last)
        w = {i for t, i in runs if end - hours * 3600 <= t <= end and os.path.isdir(os.path.join(d, i))}
        print(f"window up to {time.strftime('%Y-%m-%d %H:%M', time.gmtime(end))}: {len(w)} runs", flush=True)
        if end >= last:
            main(d, w)
            return
        os.environ["NO_PING"] = "1"
        main(d, w)
        os.environ.pop("NO_PING")
        end += step * 3600


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--backfill":
        backfill(sys.argv[2], sys.argv[3])
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else "dl")
