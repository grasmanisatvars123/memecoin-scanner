"""Overnight PAPER trader. Fake money only: nothing is ever bought, no wallet, no keys.

Start: EUR 100 worth of SOL. Goal: EUR 500 (ok if not reached). It trades the coins the scanner
finds (passed live-price + RugCheck checks) with Setuh's setups, our risk rules, and learns
from its own mistakes during the night (see LEARN below). Everything is logged to paper/PAPER.md.

Fills are simulated on GeckoTerminal 1-minute candles: buys/sells pay a fee + slippage, a stop that
is gapped through fills at the candle's open (rugs don't respect stops), and if a candle touches both
stop and target the stop counts first.
"""
import json, os, time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "paper")
STATE = os.path.join(DIR, "state.json")
NOTE = os.path.join(DIR, "PAPER.md")

P = {
    "start_eur": 100.0,
    "goal_eur": 500.0,
    "night_end_utc": os.environ.get("PAPER_END", "2026-11-30T05:00:00"),  # 07:00 Riga
    "size_pct": 0.10,          # 10% of equity per trade (Memecoin Risk Rules)
    "max_open": 3,
    "stop": 0.20,              # -20% (Setuh, Blueprint Day 4)
    "tp1": 0.50,               # sell half at +50%, then stop -> break-even
    "tp2": 1.00,               # rest at 2x
    "time_stop_min": 60,
    "watch_min": 90,           # watch a coin for entries this long after discovery
    "fee_curve": 0.0125,       # pump.fun bonding curve fee per side
    "fee_amm": 0.003,          # PumpSwap fee per side
    "slip": 0.015,             # slippage per side
    "prio_sol": 0.0001,        # priority + tip per transaction (our P1 preset)
    "min_vol_3m": 150,         # $ volume in the last 3 candles, else the pool is too dead to trade
}


def now():
    return datetime.now(timezone.utc)


def load():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    return {"cash_sol": None, "start_sol": None, "sol_eur": None, "watch": {}, "open": [], "closed": [],
            "learn": {"disabled_until": {}, "require_deep_checks": False, "paused_until": 0,
                      "loss_streak": 0, "lessons": []},
            "equity_log": []}


def save(s):
    os.makedirs(DIR, exist_ok=True)
    json.dump(s, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def sol_eur(get):
    d = get("https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=eur,usd")
    if d and "solana" in d:
        return float(d["solana"]["eur"]), float(d["solana"]["usd"])
    return None, None


def night_over():
    return now() >= datetime.fromisoformat(P["night_end_utc"]).replace(tzinfo=timezone.utc)


def add_candidate(s, c, info, deep_fails):
    """Called by the scanner for every coin that passed the live-price and RugCheck checks."""
    if c["ca"] in s["watch"] or any(t["ca"] == c["ca"] for t in s["open"] + s["closed"]):
        return
    s["watch"][c["ca"]] = {"name": c["name"], "stage": c["stage"], "since": time.time(), "mc0": c["mc"],
                           "deep_ok": not deep_fails, "deep_fails": deep_fails,
                           "holders": info.get("holders"), "top10": info.get("top10"), "pool": None}


def candles(get, w, ca):
    """1-minute candles of the coin's most liquid pump.fun / PumpSwap pool, in market cap ($, supply 1B)."""
    if not w.get("pool") or time.time() - w.get("pool_t", 0) > 600:
        pools = get(f"https://api.geckoterminal.com/api/v2/networks/solana/tokens/{ca}/pools")
        time.sleep(2.2)
        best = None
        for p in (pools or {}).get("data", []):
            dex = p["relationships"]["dex"]["data"]["id"]
            if dex in ("pump-fun", "pumpswap"):
                liq = float(p["attributes"].get("reserve_in_usd") or 0)
                if best is None or liq > best[1]:
                    best = (p["attributes"]["address"], liq, dex)
        if best:
            w["pool"], w["dex"], w["pool_t"] = best[0], best[2], time.time()
    if not w.get("pool"):
        return []
    o = get(f"https://api.geckoterminal.com/api/v2/networks/solana/pools/{w['pool']}/ohlcv/minute?aggregate=1&limit=60&currency=usd")
    time.sleep(2.2)
    rows = (o or {}).get("data", {}).get("attributes", {}).get("ohlcv_list", [])
    return sorted([(r[0], r[1] * 1e9, r[2] * 1e9, r[3] * 1e9, r[4] * 1e9, r[5]) for r in rows])


def equity_sol(s, last_mc):
    eq = s["cash_sol"]
    for t in s["open"]:
        eq += t["qty_sol_at_entry"] * t["left"] * (last_mc.get(t["ca"], t["entry_mc"]) / t["entry_mc"])
    return eq


def fee(w):
    return P["fee_amm"] if w.get("dex") == "pumpswap" else P["fee_curve"]


def setup_signal(cs, w):
    """Setuh's entries on closed 1-minute candles. Returns (setup, entry_mc) or (None, reason)."""
    if len(cs) < 6:
        return None, "too few candles"
    closed = cs[:-1]  # the last candle is still forming
    hi = max(c[2] for c in closed)
    last, prev = closed[-1], closed[-2]
    close = last[4]
    if sum(c[5] for c in closed[-3:]) < P["min_vol_3m"]:
        return None, "dead pool"
    d = 1 - close / hi
    green = close > last[1] and close > prev[4]
    # B: 40-55% pullback from the high on a coin that reached >= $15k, enter on the first green candle
    if hi >= 15_000 and 0.35 <= d <= 0.55 and green:
        return "DIP40", close
    # A/E: floor after a 55-80% nuke that has held for 6 candles (Day 4 final-stretch floor / migrated consolidation)
    if hi >= 20_000 and 0.55 < d <= 0.80:
        lows = [c[3] for c in closed[-6:]]
        if min(lows) >= min(c[3] for c in closed) * 0.98 and max(c[2] for c in closed[-6:]) <= min(lows) * 1.45 and green:
            return "FLOOR", close
    return None, f"waiting (drawdown {d:.0%})"


def step(s, get, notify, fmt):
    """One trading step: manage open trades, then look for new entries. Called every scanner cycle."""
    if s["cash_sol"] is None:
        eur, usd = sol_eur(get)
        if not eur:
            return
        s["sol_eur"] = eur
        s["cash_sol"] = s["start_sol"] = P["start_eur"] / eur
        notify("Paper night started", f"Fake EUR 100 = {s['cash_sol']:.3f} SOL. Goal EUR 500. Nothing real is traded.", "https://github.com", low=True)
    L = s["learn"]
    last_mc = {}

    # 1) manage open trades
    for t in list(s["open"]):
        w = t["w"]
        cs = candles(get, w, t["ca"])
        if not cs:
            continue
        last_mc[t["ca"]] = cs[-1][4]
        for ts, o, h, l, c, v in cs:
            if ts <= t["last_ts"]:
                continue
            t["last_ts"] = ts
            exit_px, why, part = None, None, 0
            if l <= t["stop_mc"]:
                exit_px, why, part = min(o, t["stop_mc"]), ("gap through stop" if o < t["stop_mc"] * 0.9 else "stop"), t["left"]
            elif not t["tp1_done"] and h >= t["entry_mc"] * (1 + P["tp1"]):
                exit_px, why, part = t["entry_mc"] * (1 + P["tp1"]), "take 50% at +50%", t["left"] / 2
            elif h >= t["entry_mc"] * (1 + P["tp2"]):
                exit_px, why, part = t["entry_mc"] * (1 + P["tp2"]), "target 2x", t["left"]
            elif ts - t["entry_ts"] >= P["time_stop_min"] * 60:
                exit_px, why, part = c, "time stop 60 min", t["left"]
            if exit_px is None:
                continue
            gross = t["qty_sol_at_entry"] * part * (exit_px / t["entry_mc"])
            net = gross * (1 - fee(w) - P["slip"]) - P["prio_sol"]
            s["cash_sol"] += net
            t["proceeds"] += net
            t["left"] -= part
            t["exits"].append({"t": f"{datetime.fromtimestamp(ts, timezone.utc):%H:%M}", "mc": exit_px, "why": why, "part": part})
            if why.startswith("take 50%"):
                t["tp1_done"] = True
                t["stop_mc"] = t["entry_mc"]  # stop to break-even
            if t["left"] <= 1e-9:
                close_trade(s, t, notify, fmt)
                break
        if t in s["open"] and time.time() > datetime.fromisoformat(P["night_end_utc"]).replace(tzinfo=timezone.utc).timestamp():
            px = last_mc.get(t["ca"], t["entry_mc"])
            net = t["qty_sol_at_entry"] * t["left"] * (px / t["entry_mc"]) * (1 - fee(w) - P["slip"]) - P["prio_sol"]
            s["cash_sol"] += net
            t["proceeds"] += net
            t["exits"].append({"t": f"{now():%H:%M}", "mc": px, "why": "night over", "part": t["left"]})
            t["left"] = 0
            close_trade(s, t, notify, fmt)

    # 2) new entries
    eq = equity_sol(s, last_mc)
    if night_over() and not s["open"] and not s.get("summary_sent"):
        s["summary_sent"] = True
        closed = s["closed"]
        wins = sum(1 for x in closed if x["pnl_sol"] > 0)
        notify(f"Paper night done: EUR {eq * (s['sol_eur'] or 0):.0f}",
               f"Start EUR 100 -> EUR {eq * (s['sol_eur'] or 0):.0f}. {len(closed)} trades, {wins} wins. "
               f"Lessons: {len(s['learn']['lessons'])}. Details in paper/PAPER.md.",
               "https://github.com/grasmanisatvars123/memecoin-scanner/blob/main/paper/PAPER.md")
    s["equity_log"].append([f"{now():%H:%M}", round(eq, 4)])
    blocked = night_over() or time.time() < L["paused_until"] or len(s["open"]) >= P["max_open"]
    for ca, w in list(s["watch"].items()):
        if time.time() - w["since"] > P["watch_min"] * 60:
            del s["watch"][ca]
            continue
        if blocked or len(s["open"]) >= P["max_open"]:
            continue
        if L["require_deep_checks"] and not w["deep_ok"]:
            continue
        cs = candles(get, w, ca)
        if not cs:
            continue
        setup, px = setup_signal(cs, w)
        if not setup or time.time() < L["disabled_until"].get(setup, 0):
            continue
        size = eq * P["size_pct"]
        if size > s["cash_sol"]:
            continue
        entry = px * (1 + P["slip"])
        s["cash_sol"] -= size + P["prio_sol"]
        t = {"ca": ca, "name": w["name"], "setup": setup, "stage": w["stage"], "deep_ok": w["deep_ok"],
             "deep_fails": w["deep_fails"], "entry_ts": cs[-2][0], "last_ts": cs[-2][0], "entry_mc": entry,
             "entry_t": f"{now():%H:%M}", "qty_sol_at_entry": size * (1 - fee(w)), "cost": size + P["prio_sol"],
             "stop_mc": entry * (1 - P["stop"]), "tp1_done": False, "left": 1.0, "proceeds": 0.0, "exits": [], "w": w}
        s["open"].append(t)
        del s["watch"][ca]
        notify(f"Paper BUY {w['name']} ({setup})", f"{size:.3f} SOL at {fmt(entry)} MC. Stop {fmt(t['stop_mc'])}. "
               f"Deep checks: {'ok' if w['deep_ok'] else '; '.join(w['deep_fails'])[:80]}",
               f"https://trade.padre.gg/trade/solana/{ca}", low=True)


def close_trade(s, t, notify, fmt):
    s["open"].remove(t)
    pnl = t["proceeds"] - t["cost"]
    t["pnl_sol"] = pnl
    t["pnl_pct"] = pnl / t["cost"]
    t.pop("w", None)
    s["closed"].append(t)
    learn(s, t)
    eur = s["sol_eur"] or 0
    eq = s["cash_sol"] + sum(x["cost"] for x in s["open"])
    notify(f"Paper SELL {t['name']} {t['pnl_pct']:+.0%}", f"{t['setup']}: {' / '.join(e['why'] for e in t['exits'])}. "
           f"Balance ~EUR {eq * eur:.0f}", f"https://trade.padre.gg/trade/solana/{t['ca']}", low=True)


def learn(s, t):
    """Rules the bot gives itself after mistakes, so it doesn't repeat them tonight."""
    L = s["learn"]
    closed = s["closed"]
    if t["pnl_sol"] < 0:
        L["loss_streak"] += 1
    else:
        L["loss_streak"] = 0
    same = [x for x in closed if x["setup"] == t["setup"]][-3:]
    if len(same) == 3 and all(x["pnl_sol"] < 0 for x in same) and time.time() > L["disabled_until"].get(t["setup"], 0):
        L["disabled_until"][t["setup"]] = time.time() + 2 * 3600
        L["lessons"].append(f"{now():%H:%M} {t['setup']} lost 3 in a row → setup switched off for 2 hours")
    rugs_unchecked = [x for x in closed if any(e["why"] == "gap through stop" for e in x["exits"]) and not x["deep_ok"]]
    if len(rugs_unchecked) >= 2 and not L["require_deep_checks"]:
        L["require_deep_checks"] = True
        L["lessons"].append(f"{now():%H:%M} 2 rug gaps on coins that failed the funding/launch check → only trade coins that pass ALL checks from now on")
    if L["loss_streak"] >= 5:
        L["paused_until"] = time.time() + 3600
        L["loss_streak"] = 0
        L["lessons"].append(f"{now():%H:%M} 5 losses in a row → paused 1 hour (Setuh psychology rule)")
    start = s["start_sol"]
    eq = s["cash_sol"] + sum(x["cost"] for x in s["open"])
    if eq < start * 0.8 and time.time() > L["paused_until"]:
        L["paused_until"] = time.time() + 2 * 3600
        L["lessons"].append(f"{now():%H:%M} balance down 20% → 2-hour cool-off (daily loss limit), then continue")


def write_note(s, fmt):
    eur = s["sol_eur"] or 0
    start = s["start_sol"] or 1
    eq = s["cash_sol"] + sum(x["cost"] for x in s["open"]) if s["cash_sol"] is not None else start
    closed = s["closed"]
    wins = [x for x in closed if x["pnl_sol"] > 0]
    L = s["learn"]
    lines = ["# Paper night: EUR 100 → EUR 500? (fake money)", "",
             f"Updated {now():%Y-%m-%d %H:%M} UTC · night ends {P['night_end_utc'][11:16]} UTC", "",
             f"**Balance: {eq:.3f} SOL ≈ EUR {eq * eur:.2f}** (start EUR 100 = {start:.3f} SOL) · "
             f"trades {len(closed)} closed, {len(s['open'])} open · wins {len(wins)}/{len(closed) or 1}", "",
             "Rules: 10% of balance per trade, max 3 open, stop −20%, half off at +50% then break-even stop, rest at 2x, "
             "60-min time stop. Fees + slippage included. Entries: DIP40 (35–55% pullback, first green candle) and FLOOR "
             "(holding floor after a 55–80% nuke).", "",
             "## Trades", "", "| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |", "|---|---|---|---|---|---|---|"]
    for t in reversed(closed + s["open"]):
        res = f"{t['pnl_pct']:+.0%} ({t['pnl_sol']:+.4f} SOL)" if "pnl_sol" in t else "open"
        ex = "; ".join(f"{e['t']} {e['why']} @ {fmt(e['mc'])}" for e in t["exits"]) or "–"
        deep = "ok" if t["deep_ok"] else "failed: " + "; ".join(t["deep_fails"])[:60]
        lines.append(f"| {t['entry_t']} | [{t['name']}](https://trade.padre.gg/trade/solana/{t['ca']}) | {t['setup']} | {deep} | {fmt(t['entry_mc'])} | {ex} | {res} |")
    lines += ["", "## What the bot taught itself tonight", ""] + [f"- {x}" for x in L["lessons"]] + (["- nothing yet"] if not L["lessons"] else [])
    by = {}
    for x in closed:
        b = by.setdefault(x["setup"], [0, 0, 0.0])
        b[0] += 1
        b[1] += x["pnl_sol"] > 0
        b[2] += x["pnl_sol"]
    lines += ["", "## By setup", "", "| Setup | Trades | Wins | P&L SOL |", "|---|---|---|---|"]
    lines += [f"| {k} | {v[0]} | {v[1]} | {v[2]:+.4f} |" for k, v in by.items()] or ["| – | 0 | 0 | 0 |"]
    dk = {True: [0, 0.0], False: [0, 0.0]}
    for x in closed:
        dk[x["deep_ok"]][0] += 1
        dk[x["deep_ok"]][1] += x["pnl_sol"]
    lines += ["", "## Did the funding/launch checks matter?", "",
              f"- Coins that passed them: {dk[True][0]} trades, {dk[True][1]:+.4f} SOL",
              f"- Coins that failed them: {dk[False][0]} trades, {dk[False][1]:+.4f} SOL", ""]
    os.makedirs(DIR, exist_ok=True)
    open(NOTE, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
