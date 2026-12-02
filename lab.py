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
}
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


def _ts(iso):
    return calendar.timegm(time.strptime(iso, "%Y-%m-%dT%H:%M:%SZ"))


def load_ticks(d):
    coins = collections.defaultdict(dict)
    newest = 0
    for f in glob.glob(os.path.join(d, "*", "*.jsonl")):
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
    return {m: sorted(v.values(), key=lambda r: r[0]) for m, v in coins.items()}, newest


def _first_at(rows, t, i0=0):
    for i in range(i0, len(rows)):
        if rows[i][0] >= t:
            return i
    return None


def entry_of(rows):
    i = _first_at(rows, rows[0][0] + 15)
    if i is None or rows[i][0] > rows[0][0] + 180:  # paper.py gives up after 3 min without a trade
        return None, None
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
        if fire:
            x = _first_at(rows, ts + 10, j)
            return (rows[x][1] if x is not None else rows[-1][1]) / entry - 1 - COST
    return rows[-1][1] / entry - 1 - COST


def score_coin(rows):
    i, f = entry_of(rows)
    if i is None:
        return None
    res = {}
    for fid, (_, fn) in FILTERS.items():
        if fn(f):
            for eid, (_, p) in EXITS.items():
                res[f"{fid}+{eid}"] = round(simulate(rows, i, p), 4)
    return {"t": rows[0][0], "f": {k: (round(v, 3) if isinstance(v, float) else v) for k, v in f.items()}, "r": res}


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


def main(d):
    os.makedirs(OUT, exist_ok=True)
    R = json.load(open(RES, encoding="utf-8")) if os.path.exists(RES) else {"coins": {}, "newborn": {}}
    ticks, newest = load_ticks(d)
    oldest_run_start = min((r[0][0] for r in ticks.values()), default=0)
    added = 0
    for m, rows in ticks.items():
        if m in R["coins"] or newest - rows[0][0] < COMPLETE_AFTER:
            continue
        if rows[0][0] < oldest_run_start + 600 and R["coins"]:
            continue  # checked before this download window: its start may be cut (an earlier lab run had it)
        sc = score_coin(rows)
        R["coins"][m] = sc or {"t": rows[0][0], "dead": 1, "r": {}}
        added += 1
    nb_added = 0
    for f in glob.glob(os.path.join(d, "*", "newborn", "_births.jsonl")):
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
    json.dump(R, open(RES, "w", encoding="utf-8"), separators=(",", ":"))
    board = leaderboard(R)
    write_md(board, R)
    json.dump(board, open(os.path.join(HERE, "docs", "lab.json"), "w", encoding="utf-8"), separators=(",", ":"))
    print(f"lab: {added} new coins scored ({len(R['coins'])} kept), {nb_added} new launches ({len(R['newborn'])} kept)")


def leaderboard(R):
    t_add = _ts(RULES_ADDED)
    rows = []
    for fid, (fd, _) in FILTERS.items():
        for eid, (ed, _) in EXITS.items():
            k = f"{fid}+{eid}"
            allx = [c["r"][k] for c in R["coins"].values() if k in c["r"]]
            fwd = [c["r"][k] for c in R["coins"].values() if k in c["r"] and c["t"] >= t_add]
            rows.append({"id": k, "entry": fd, "exit": ed, "forward": stats(fwd), "all": stats(allx)})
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
            "rules": rows, "newborn": nb, "launches": len(R["newborn"])}


def _p(x):
    return "-" if x is None else f"{x:+.1%}"


def write_md(b, R):
    L = ["# Strategy lab", "",
         f"Updated {b['updated']}. Paper only: nothing is bought. Rules frozen since {b['rules_added']}; "
         f"\"forward\" = coins checked after that (the rule never saw them). {b['coins_traded']} checked coins scored "
         f"({b['coins_forward']} forward), {b['launches']} brand-new launches.", "",
         "Read it with care: with 42 rules, the best one beats the rest by luck alone. A rule is worth real money only "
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
    L += ["", "Made by lab.py (.github/workflows/lab.yml, every 2 hours)."]
    open(os.path.join(OUT, "LAB.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dl")
