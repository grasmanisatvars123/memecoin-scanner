"""Overnight PAPER trader. Fake money only: nothing is ever bought, no wallet, no keys.

Three fake accounts (EUR 100 of SOL each, 10% of balance per trade) trade the same signals with different
rules, to find what raises the WIN RATE (owner's goal 2026-11-29: from ~10% wins to 50%):
  A Baseline     : stop -20%, half at +50% then break-even, rest at 2x, 60-min time stop
  B Quick scalp  : stop -20%, everything out at +25%, 30-min time stop (Setuh's quick flips)
  C Confirmed    : only fully-checked coins, entry needs 2 green candles with rising volume,
                   out at +30% (break-even stop after +15%), 30-min time stop
Goal EUR 500 (ok if not). The coins come from the scanner (passed live-price + RugCheck checks).
Entries: Setuh's DIP40 and FLOOR on 1-minute candles. Exits: stop -20%, half at +50% then break-even,
rest at 2x, 60-minute time stop. Each account learns from its own mistakes (see learn()).

Fills are simulated on GeckoTerminal 1-minute candles with fees + slippage; a stop that is gapped through
fills at the candle open (rugs don't respect stops); stop and target in the same candle -> stop first.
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
    "stop": 0.20, "tp1": 0.50, "tp2": 1.00, "time_stop_min": 60, "watch_min": 90,
    "fee_curve": 0.0125, "fee_amm": 0.003, "slip": 0.015, "prio_sol": 0.0001, "min_vol_3m": 150,
    "stop_slip": 0.03,  # a stop is a market sell into a falling 1-min candle: fill ~3% under the stop line
}
EXITS = {"stop": 0.20, "tp1": 0.50, "tp1_part": 0.5, "tp2": 1.00, "be_after": 0.10, "time_stop_min": 60}
STOPPED_2026_12_02 = {  # 2026-11-30: owner wants MANY trades to learn which coins are good (fake money)
    "A All checks, buy now": {"size_pct": 0.05, "max_open": 10, "mode": "now", "strict": True, "confirm": False, **EXITS},
    "B RugCheck only, buy now": {"size_pct": 0.05, "max_open": 10, "mode": "now", "strict": False, "confirm": False, **EXITS},
    "C Dip entries": {"size_pct": 0.05, "max_open": 10, "mode": "dip", "strict": False, "confirm": False, **EXITS},
    # owner, 2026-11-30: "an account with more on the line each trade", like Setuh's 0.5-1 SOL buys.
    # 2026-12-01: the fixed 0.5 SOL version lost EUR 121 -> 40 on two rugs that gapped through the stop,
    # so the bigger size is now 15% of the balance (two -75% gaps cost ~22%, not ~50%). Still no hard flags.
    "D Bigger size, safe coins (15%)": {"size_pct": 0.15, "max_open": 3, "mode": "now",
                                        "strict": False, "no_hard": True, "confirm": False, **EXITS},
    # owner, 2026-11-30: "see the meta, see what's trading": coins with no hard flag whose name fits today's meta
    "E Meta riders": {"size_pct": 0.05, "max_open": 10, "mode": "now", "strict": False, "no_hard": True,
                      "need_meta": True, "confirm": False, **EXITS},
    # 2026-12-01 backtest on 134 coins' saved candles: buying at the check averaged -11% per trade. These two entries
    # lost the least (-4%..+5%, not yet a proven edge), with a tight exit: stop -12%, trail 10% once +10%.
    # Forward test with fake money to see if it holds on new coins.
    "F Breakout entries": {"size_pct": 0.05, "max_open": 10, "mode": "confirm", "entry": "BREAKOUT", "strict": False,
                           "confirm": False, **EXITS, "stop": 0.12, "tp1": None, "tp2": None, "be_after": None,
                           "trail": 0.10, "trail_arm": 0.10},
    # 2026-12-01 grid search on 305 coins' 1-min candles (picked on the earlier 60%, judged on the later 40%):
    # coins still on the bonding curve lost with EVERY entry/exit tried (median -5% to -15% per trade), while coins
    # already on PumpSwap (migrated) made money with most of them: buy at the check, stop -20%, trail 10% once +10%:
    # +12% / +18% per trade in the two halves (n=77/40), median +1%. Most of those coins FAILED our RugCheck checks,
    # so these accounts trade migrated coins whatever the checks say. Not proven yet: 2 days of data.
    "H Migrated, buy at check": {"size_pct": 0.05, "max_open": 10, "mode": "now", "strict": False, "confirm": False,
                                 "need_swap": True, "any_check": True, "no_learn": True, **EXITS,
                                 "stop": 0.20, "tp1": None, "tp2": None, "be_after": None, "trail": 0.10,
                                 "trail_arm": 0.10, "time_stop_min": 90},
    "I Migrated, wait 10 min": {"size_pct": 0.05, "max_open": 10, "mode": "confirm", "entry": "WAIT10", "strict": False,
                                "confirm": False, "need_swap": True, "any_check": True, "no_learn": True, **EXITS,
                                "stop": 0.20, "tp1": None, "tp2": None, "be_after": None, "trail": 0.10,
                                "trail_arm": 0.10, "time_stop_min": 60},
    # 2026-12-02 pump.fun socials test (248 coins): on PumpSwap, coins whose metadata links their OWN X profile made
    # +14.8% per trade (n=27; +11% earlier coins, +25% later ones), coins linking only a tweet +0.7% (n=54). Small
    # sample: J tests H's rule on those coins only.
    "J Migrated + own X profile": {"size_pct": 0.05, "max_open": 10, "mode": "now", "strict": False, "confirm": False,
                                   "need_swap": True, "any_check": True, "no_learn": True, "need_x_profile": True,
                                   **EXITS, "stop": 0.20, "tp1": None, "tp2": None, "be_after": None, "trail": 0.10,
                                   "trail_arm": 0.10, "time_stop_min": 90},
    "G Wait 10 min entries": {"size_pct": 0.05, "max_open": 10, "mode": "confirm", "entry": "WAIT10", "strict": False,
                              "confirm": False, **EXITS, "stop": 0.12, "tp1": None, "tp2": None, "be_after": None,
                              "trail": 0.10, "trail_arm": 0.10},
}

# 2026-12-02: ALL paper accounts stopped (owner: "rethink"). Every one lost money. Base rates of 655 checked coins:
# 1 h after the check the median coin is -67%, only 16% are up, 6% are 2x+, 33% are -80% or worse, and no check or
# feature (stage, MC, holders, socials, meta) picked the risers. The checks only cut rugs (dead 10% vs 49%).
# load() moves the old accounts to the archive. New tests start here once there is a new idea worth testing.
# 2026-12-18: S and T stopped (owner: "yes, stop them"). Rescored without the look-ahead error (lab v6), every
# lab rule with a stop or target loses (smart -11.5%, trend coins -9.0%, all coins -15.0% per trade), and 692
# stop / take-profit exits tested on 10,192 coins found none that makes money. S ended at ~EUR 6 (265 trades),
# T after 3 trades. No paper account trades now; the scanner still checks coins and records ticks.
ACCOUNTS = {}
STOPPED_2026_12_18 = {  # moved to the archive by load()
    # S (2026-12-06, owner: "go" on a new, frozen test). Smart wallets are learned walk-forward by the lab: wallets
    # with 2+ early buys (before the entry), 2/3+ of them in coins that later went 2x, learned only from coins whose
    # hour had ended. The lab's rule "a smart wallet bought in the 15 s before entry" was frozen 2026-12-02 22:30 UTC
    # and has only forward coins: with stop -50% / all out at 2x, +7.5% per trade (n=482), +5.6% without the top 3,
    # low -0.3% (2026-12-06 11:03 UTC). The best of 7 exits on that filter, so expect some luck. M2 stays as control.
    "S Smart wallet bought": {"size_pct": 0.05, "max_open": 10, "mode": "live15", "strict": False,
                              "confirm": False, "any_check": True, "all_coins": True, "no_learn": True, **EXITS,
                              "stop": 0.50, "tp1": None, "tp2": 1.00, "be_after": None, "time_stop_min": 55,
                              "flow_filter": {"net_sol_min": -1e9, "buyers_min": 0, "smart_min": 1}},
    # T (2026-12-14, owner: "yes, test it" after studying Orangie's course: memecoins = attention). Buys a checked
    # coin whose name matches something trending OUTSIDE crypto right now (Google Trends daily RSS US/GB/CA/AU or
    # Wikipedia's most-read English articles, last 48 h; see trends.py), 15 s after its first live trade, like S.
    # Frozen before any result: stop -50%, all out at 2x, 55 min. Expect few trades (~5-15 a day), so it needs weeks.
    # The lab scores the same idea on every exit (filters "attn" and "attn1" = the first checked coin for a word).
    "T Trending outside crypto": {"size_pct": 0.05, "max_open": 10, "mode": "live15", "strict": False,
                                  "confirm": False, "any_check": True, "all_coins": True, "no_learn": True,
                                  "need_attn": True, **EXITS, "stop": 0.50, "tp1": None, "tp2": 1.00,
                                  "be_after": None, "time_stop_min": 55},
}
STOPPED_2026_12_03 = {  # moved to the archive by load()
    # M2 stopped 2026-12-06 ~19:40 UTC (owner: "focus only on S"): 372 trades, -5.9% per trade, ~EUR 28.
    # M2 (owner 2026-12-03: "delete K, put everything that works into M"). K and M stopped 2026-12-03 ~20:10 UTC:
    #   K (every coin): 438 trades, -12.7% per trade (after voiding the thin-pool trades), ~EUR 5 left of 100.
    #   M (net SOL in + 5+ buyers): 107 trades, about -1% per trade, ~EUR 92.
    # What held up in all three views (study coins before 2026-12-02 22:00, forward coins after, K's real paper fills):
    #   15+ different buyers AND net SOL in (and the price not down 10%+) in the 15 s before entry, K's exit:
    #   study +6.3% (n=41), forward +4.4% (n=78), real paper fills +9.5% (n=63). Few buyers is the worst group:
    #   K's trades with <5 buyers lost 18% per trade. Exits tried on the same coins: stop -50% / out at +60% stays best
    #   (tighter stops, trailing and holding all did worse). Thin PumpSwap pools (<20 SOL market cap) are skipped.
    # Picked after seeing the data, and the lower bounds are still below 0: only M2's own forward trades count.
    "M2 15+ buyers + money in": {"size_pct": 0.05, "max_open": 10, "mode": "live15", "strict": False,
                                 "confirm": False, "any_check": True, "all_coins": True, "no_learn": True, **EXITS,
                                 "stop": 0.50, "tp1": None, "tp2": 0.60, "be_after": None, "time_stop_min": 55,
                                 "flow_filter": {"net_sol_min": 0.0, "buyers_min": 15, "trend_min": 0.9}},
    # 2026-12-02 tick study (107 checked coins, every trade recorded, ~3 h): entry = first trade 15 s after the check
    # (click delay), exit 10 s after the signal, 3% costs. Holding 55 min: -2% mean, median -44%. Two exits did best
    # among 46 tried (so expect some luck in these numbers):
    #  K: stop -50%, all out at +60%: +4.7% per trade, median +3%, 51% wins, still +0.2% without the 5 best coins,
    #     5 of 6 runs not negative. Steady small wins.
    #  L: out when fewer than 8 different wallets bought in the last 60 s (momentum gone), stop -50%: +14.8% per
    #     trade but -5% without the 3 best coins, median -4%: lives on rare runners.
    # Forward test on new coins with fake money. Every checked coin, whatever the checks say. Paper fees here
    # (curve fee + 1.5% slippage each way) are higher than the study's 3%, so a real edge has to beat that too.
    "K Stop -50%, out at +60%": {"size_pct": 0.05, "max_open": 10, "mode": "live15", "strict": False,
                                 "confirm": False, "any_check": True, "all_coins": True, "no_learn": True, **EXITS,
                                 "stop": 0.50, "tp1": None, "tp2": 0.60, "be_after": None, "time_stop_min": 55},
    # L stopped 2026-12-02 21:50 UTC after 60 live trades: -20% per trade, 15% wins (the buyers exit fired before
    # any pump). Its test slot goes to M.
    # M (2026-12-02 night study, 177 checked coins with every trade): K's exit, but only buy when the first 15 s
    # after the check show net SOL flowing IN and 5+ different buyers. K itself did +8% on the study coins but -16%
    # on the 42 newer ones (and -20% live): its edge was luck. With this filter: +10% (n=41) on the study coins and
    # +5% (n=16) on the newer ones while unfiltered lost 16%. Chosen after seeing both halves, so only a forward
    # test on new coins counts. K stays as the unfiltered control (same exit, same coins).
    "M K + money flowing in": {"size_pct": 0.05, "max_open": 10, "mode": "live15", "strict": False,
                               "confirm": False, "any_check": True, "all_coins": True, "no_learn": True, **EXITS,
                               "stop": 0.50, "tp1": None, "tp2": 0.60, "be_after": None, "time_stop_min": 55,
                               "flow_filter": {"net_sol_min": 0.0, "buyers_min": 5}},
}
ALL_COINS = any(R.get("all_coins") for R in ACCOUNTS.values())  # scanner sends every checked coin, not only passes


def now():
    return datetime.now(timezone.utc)


def new_account():
    return {"cash_sol": None, "open": [], "closed": [], "equity_log": [],
            "learn": {"disabled_until": {}, "require_deep_checks": False, "paused_until": 0,
                      "loss_streak": 0, "lessons": []}}


# 2026-12-02: PumpSwap pools quoted in another token (RUGRIOT, PUMP, GMEx, AMZNx). The live feed read their reserves
# as SOL (GTECH "+9349%" in H and J). These paper trades are voided once: money back, not counted in any result.
VOID_CAS = {"71CoU7PbaTVvgznGCdyN7CBmneM6JUVoVodpehMUc1QD", "6EvkkC3nhgq2ncb784X8n7nNvgZZh81ovhcMcjm3pump",
            "BTbP7QckBbsEqnkynYF4BcmAz8CQAnxYsuPHbtXYpump", "EnvgNkJwKFY2FGXsQmyA9RHYdUynAseJRRqnBT3Mpump"}


# 2026-12-03: PumpSwap pools with almost no SOL in them (coins launched straight onto PumpSwap, "bonded in 0 min").
# The live feed priced them from the pool reserves at ~1-13 SOL market cap, GeckoTerminal's candles at 10-20x more.
# K bought at the live price and sold at the candle price: QTARD +1145%, STARKNET +1730%, GROKIA +1322%, 17 trades and
# +1.6 SOL that never existed. A real migrated coin has ~85 SOL in its pool and starts near 410 SOL market cap.
MIN_SWAP_MC_SOL = 20
SMART_FILE = os.path.join(HERE, "lab", "smart_wallets.json")  # written by lab.py every ~2 h (walk-forward)
SMART = set()
WAKE_MAX = 3600  # a checked coin with no trade yet stays pending this long (the recorder follows it 60 min too)
VOID_FIXES = [
    ("void_fix_1", lambda t: t["ca"] in VOID_CAS, "PumpSwap pool not quoted in SOL: the live prices were wrong",
     "2026-12-02: sizes replayed after voiding the non-SOL pool trades"),
    ("void_fix_2", lambda t: t.get("dex") == "pumpswap" and t["entry_mc"] < 1500,
     "PumpSwap pool with almost no SOL in it: live price and candles disagreed 10-20x",
     "2026-12-03: sizes replayed after voiding the thin PumpSwap pool trades"),
]


def void_bad_trades(s):
    for flag, bad, why, note in VOID_FIXES:
        if s.get(flag):
            continue
        hit = set()
        for name, a in list(s.get("accounts", {}).items()) + list(s.get("archive", {}).items()):
            for lst in ("open", "closed"):
                for t in [t for t in a[lst] if bad(t)]:
                    a[lst].remove(t)
                    if a.get("cash_sol") is not None:
                        a["cash_sol"] += t["cost"] - t["proceeds"]
                    t["void"] = why
                    a.setdefault("void", []).append(t)
                    hit.add(name)
        # The fake wins also inflated the balance, so later trades were sized on money that never existed. Replay
        # every trade of the hit accounts in entry order at its real size (size_pct of the real balance), same % result.
        for name, a in s.get("accounts", {}).items():
            R = ACCOUNTS.get(name) or STOPPED_2026_12_18.get(name) or STOPPED_2026_12_03.get(name) or STOPPED_2026_12_02.get(name) or {}
            if name not in hit or not R.get("size_pct") or s.get("start_sol") is None:
                continue
            eq = s["start_sol"]
            for t in sorted(a["closed"], key=lambda t: t["entry_ts"]):
                k = eq * R["size_pct"] / t["cost"] if t["cost"] else 0
                t["cost"], t["qty"], t["proceeds"] = t["cost"] * k, t["qty"] * k, t["proceeds"] * k
                t["pnl_sol"] = t["proceeds"] - t["cost"]
                eq += t["pnl_sol"]
            for t in a["open"]:
                k = eq * R["size_pct"] / t["cost"] if t["cost"] else 0
                t["cost"], t["qty"], t["proceeds"] = t["cost"] * k, t["qty"] * k, t["proceeds"] * k
            a["cash_sol"] = eq - sum(t["cost"] - t["proceeds"] for t in a["open"])
            a["equity_log"] = []
            a["replayed"] = note
        s[flag] = True


def load():
    s = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    if "accounts" not in s:  # first version had one account: it becomes "A Baseline"
        old = {k: s[k] for k in ("cash_sol", "open", "closed", "equity_log", "learn") if k in s}
        s = {"sol_eur": s.get("sol_eur"), "start_sol": s.get("start_sol"), "watch": s.get("watch", {}),
             "accounts": {}, "summary_sent": False}
        if old.get("cash_sol") is not None:
            s["accounts"]["A Baseline"] = {**new_account(), **old}
    if "A 10%" in s["accounts"] and "A Baseline" not in s["accounts"]:
        s["accounts"]["A Baseline"] = s["accounts"].pop("A 10%")
    try:
        SMART.clear()
        SMART.update(json.load(open(SMART_FILE, encoding="utf-8"))["wallets"])
    except Exception:
        pass
    void_bad_trades(s)  # before stopped accounts move to the archive
    for ca, p in list((s.get("pending") or {}).items()):
        if p.get("t1"):  # its 15 s window started in the last run; the restarted feed missed part of it
            del s["pending"][ca]
    for name in [n for n in s["accounts"] if n not in ACCOUNTS]:
        old = s["accounts"].pop(name)  # earlier tests are kept in "archive" (shown at the bottom of PAPER.md)
        for t in list(old["open"]):  # close what was still open at the last known price, so the archive balance is real
            sell(old, t, t["left"], t.get("now_mc") or t["entry_mc"], "account archived", f"{now():%H:%M}")
            old["open"].remove(t)
            t["pnl_sol"] = t["proceeds"] - t["cost"]
            t["pnl_pct"] = t["pnl_sol"] / t["cost"]
            t.pop("w", None)
            old["closed"].append(t)
        if old["open"] or old["closed"]:
            s.setdefault("archive", {})[name] = old
    for name in ACCOUNTS:
        s["accounts"].setdefault(name, new_account())
    if night_over_ts():
        print(f"paper: WARNING, PAPER_END {P['night_end_utc']} has passed: no account can open a trade", flush=True)
    for a in s["accounts"].values():  # trades saved by the first version
        for t in a["open"] + a["closed"]:
            t.setdefault("qty", t.get("qty_sol_at_entry", 0))
            t.setdefault("dex", (t.get("w") or {}).get("dex"))
    return s


def save(s):
    os.makedirs(DIR, exist_ok=True)
    json.dump(s, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def night_over_ts():
    return time.time() > night_end_ts()


def night_end_ts():
    return datetime.fromisoformat(P["night_end_utc"]).replace(tzinfo=timezone.utc).timestamp()


def open_trade(s, n, ca, w, setup, px, entry_ts, last_mc=None):
    a = s["accounts"][n]
    R = ACCOUNTS[n]
    if len(a["open"]) >= R["max_open"] or time.time() < a["learn"]["paused_until"] or a["cash_sol"] is None:
        return None
    if any(t["ca"] == ca for t in a["open"] + a["closed"]):
        return None
    size = R.get("size_sol") or eq_sol(a, last_mc or {}) * R["size_pct"]
    size = min(size, a["cash_sol"] - P["prio_sol"])
    if size <= 0.005:
        return None
    entry = px * (1 + P["slip"])
    a["cash_sol"] -= size + P["prio_sol"]
    t = {"ca": ca, "name": w["name"], "setup": setup, "deep_ok": w["deep_ok"], "deep_fails": w["deep_fails"],
         "entry_ts": entry_ts, "last_ts": entry_ts, "entry_mc": entry, "entry_t": f"{now():%H:%M}",
         "qty": size * (1 - fee(w)), "cost": size + P["prio_sol"], "dex": w.get("dex"),
         "stop_mc": entry * (1 - R["stop"]), "tp1_done": False, "left": 1.0, "proceeds": 0.0, "exits": [],
         "w": {k: w[k] for k in ("name", "pool", "dex", "pool_t") if k in w}}
    a["open"].append(t)
    return t


def allowed(R, deep_fails, hard_fails, c):
    """strict = no hard flag and at most 1 soft flag; no_hard = no hard flag; need_meta = name fits today's meta."""
    if R["strict"] and deep_fails:
        return False
    if R.get("no_hard") and hard_fails:
        return False
    if R.get("need_meta") and not c.get("in_meta"):
        return False
    if R.get("need_attn") and not c.get("attn"):
        return False
    if R.get("need_attn_first") and not c.get("attn_first"):
        return False
    return True


def add_candidate(s, c, info, deep_fails, notify=None, fmt=None, hard_fails=None, rug_ok=True):
    """Called by the scanner for every coin that passed the live-price and RugCheck checks.
    'buy now' accounts enter right away; dip accounts put the coin on the watchlist."""
    if c["ca"] in s["watch"]:
        return
    w = {"name": c["name"], "stage": c["stage"], "since": time.time(), "mc0": c["mc"],
         "deep_ok": not deep_fails, "deep_fails": deep_fails, "pool": None, "rug_ok": rug_ok,
         "dex": "pumpswap" if c["stage"].startswith("migrated") else "pump-fun"}
    if w["dex"] == "pumpswap":  # DexScreener's PumpSwap pair = the pool the live feed should price from
        w["pool"] = next((a for d, a in c.get("pools") or [] if d == "pumpswap" and a), None)
        if w["pool"]:
            w["pool_t"] = time.time()
    bought = []
    for n, R in ACCOUNTS.items():
        if not rug_ok and not R.get("any_check"):
            continue
        if R.get("need_swap") and not c["stage"].startswith("migrated"):
            continue
        if R.get("need_x_profile") and c.get("x_kind") != "profile":
            continue
        if R["mode"] == "now" and allowed(R, deep_fails, hard_fails or [], c) and not night_over_ts():
            if open_trade(s, n, c["ca"], w, "BUY NOW", c["mc"], int(time.time())):
                bought.append(n)
        elif R["mode"] == "live15" and allowed(R, deep_fails, hard_fails or [], c) and not night_over_ts():
            pend = s.setdefault("pending", {}).setdefault(c["ca"], {"t0": int(time.time()), "w": w, "accts": []})
            pend["accts"].append(n)
    if bought and notify:
        notify(f"Paper BUY {c['name']} (at check)", f"{fmt(c['mc'])} MC. Accounts: {', '.join(bought)}. "
               f"Checks: {'all passed' if not deep_fails else '; '.join(deep_fails)[:70]}"
               + (f". META: {', '.join(c['in_meta'][:3])}" if c.get("in_meta") else ""),
               f"https://trade.padre.gg/trade/solana/{c['ca']}", low="trade")
    s["watch"][c["ca"]] = w


def get_candles(get, w, ca):
    """1-minute candles (as market cap, 1B supply) of the coin's most liquid pump.fun / PumpSwap pool."""
    if not w.get("pool") or time.time() - w.get("pool_t", 0) > 600:
        pools = get(f"https://api.geckoterminal.com/api/v2/networks/solana/tokens/{ca}/pools")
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
    rows = (o or {}).get("data", {}).get("attributes", {}).get("ohlcv_list", [])
    out = sorted([(r[0], r[1] * 1e9, r[2] * 1e9, r[3] * 1e9, r[4] * 1e9, r[5]) for r in rows])
    if out:  # keep every candle we saw, so stop-loss variants can be replayed on tonight's real data
        try:
            os.makedirs(os.path.join(DIR, "candles"), exist_ok=True)
            fn = os.path.join(DIR, "candles", f"{ca}.json")
            old = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
            old.update({str(r[0]): [round(x, 2) for x in r[1:]] for r in out})
            json.dump(old, open(fn, "w", encoding="utf-8"))
        except Exception as e:
            print("candle save error", e, flush=True)
    return out


def fee(w):
    return P["fee_amm"] if w.get("dex") == "pumpswap" else P["fee_curve"]


def setup_signal(cs, confirm=False):
    """Setuh's entries on closed 1-minute candles -> (setup, entry_mc) or (None, reason).
    confirm=True also needs the two last candles green with rising volume (fewer knife-catches)."""
    if len(cs) < 6:
        return None, "too few candles"
    closed = cs[:-1]
    hi = max(c[2] for c in closed)
    last, prev = closed[-1], closed[-2]
    close = last[4]
    if sum(c[5] for c in closed[-3:]) < P["min_vol_3m"]:
        return None, "dead pool"
    d = 1 - close / hi
    green = close > last[1] and close > prev[4]
    if confirm:
        green = green and prev[4] > prev[1] and last[5] > prev[5]
    if hi >= 15_000 and 0.35 <= d <= 0.55 and green:
        return "DIP40", close
    if hi >= 20_000 and 0.55 < d <= 0.80:
        lows = [c[3] for c in closed[-6:]]
        if min(lows) >= min(c[3] for c in closed) * 0.98 and max(c[2] for c in closed[-6:]) <= min(lows) * 1.45 and green:
            return "FLOOR", close
    return None, f"waiting (drawdown {d:.0%})"


def confirm_signals(cs, w):
    """BREAKOUT: a closed candle since the check closes above every high since the check on 2x the average volume of
    the 5 candles before it (and the price is still within 5% of that close). WAIT10: 10+ min after the check the
    price is still at or above the check price (decided once)."""
    out = {}
    post = [c for c in cs[:-1] if c[0] >= w["since"] - 60]
    for i in range(max(5, len(post) - 5), len(post)):
        hi = max(c[2] for c in post[:i])
        vavg = sum(c[5] for c in post[i - 5:i]) / 5 or 1
        if post[i][4] > hi and post[i][5] >= 2 * vavg and cs[-1][4] >= post[i][4] * 0.95:
            out["BREAKOUT"] = cs[-1][4]
    if time.time() - w["since"] >= 600 and not w.get("w10_done") and cs:
        w["w10_done"] = True
        if cs[-1][4] >= w["mc0"]:
            out["WAIT10"] = cs[-1][4]
    return out


def eq_sol(a, last_mc):
    e = a["cash_sol"] or 0
    for t in a["open"]:
        e += t["qty"] * t["left"] * (last_mc.get(t["ca"], t["entry_mc"]) / t["entry_mc"])
    return e


def sell(a, t, part, px, why, ts_label):
    net = t["qty"] * part * (px / t["entry_mc"]) * (1 - (P["fee_amm"] if t["dex"] == "pumpswap" else P["fee_curve"]) - P["slip"]) - P["prio_sol"]
    a["cash_sol"] += net
    t["proceeds"] += net
    t["left"] -= part
    t["exits"].append({"t": ts_label, "mc": px, "why": why, "part": part})


def step(s, get, notify, fmt, between=None):
    """between: called before every candle fetch (each can wait ~6 s on GeckoTerminal), so live exits keep running."""
    if s.get("sol_eur") is None:
        d = get("https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=eur")
        if not d or "solana" not in d:
            return
        s["sol_eur"] = float(d["solana"]["eur"])
        s["start_sol"] = P["start_eur"] / s["sol_eur"]
    for name, a in s["accounts"].items():
        if a["cash_sol"] is None:
            a["cash_sol"] = s["start_sol"]
    if not s.get("started_msg"):
        s["started_msg"] = True
        notify("Paper night: 3 accounts", f"Win-rate test: A Baseline / B Quick scalp / C Confirmed, each fake EUR 100 = {s['start_sol']:.3f} SOL.",
               "https://github.com/grasmanisatvars123/memecoin-scanner/blob/main/paper/PAPER.md", low=True)

    cache = {}

    def cs_for(ca, w):
        if ca not in cache:
            if between:
                between()
            cache[ca] = get_candles(get, w, ca)
        return cache[ca]

    last_mc = {}
    # 1) manage open trades of every account
    for name, a in s["accounts"].items():
        for t in list(a["open"]):
            if t not in a["open"]:
                continue  # closed by the live feed during an earlier candle fetch
            cs = cs_for(t["ca"], t["w"])
            if t not in a["open"]:
                continue  # closed by the live feed while the candles loaded
            if cs:  # no candles = nobody traded (dead pool) or the API was busy: the time stop below still applies
                last_mc[t["ca"]] = cs[-1][4]
                t["now_mc"] = cs[-1][4]
            for ts, o, h, l, c, v in cs:
                if ts <= t["last_ts"]:
                    continue
                t["last_ts"] = ts
                lab = f"{datetime.fromtimestamp(ts, timezone.utc):%H:%M}"
                R = ACCOUNTS.get(name, {**EXITS})
                if l <= t["stop_mc"]:
                    px = min(o, t["stop_mc"] * (1 - P["stop_slip"]))
                    why = "gap through stop" if o < t["stop_mc"] * 0.9 else (
                        "trailing stop" if R.get("trail") and t["stop_mc"] > t["entry_mc"] else
                        "break-even stop" if t["stop_mc"] >= t["entry_mc"] else "stop")
                    sell(a, t, t["left"], px, why, lab)
                elif R["tp1"] and not t["tp1_done"] and h >= t["entry_mc"] * (1 + R["tp1"]):
                    part = t["left"] * R["tp1_part"]
                    sell(a, t, part, t["entry_mc"] * (1 + R["tp1"]), f"{R['tp1_part']:.0%} out at +{R['tp1']:.0%}", lab)
                    t["tp1_done"], t["stop_mc"] = True, t["entry_mc"]
                elif R["tp2"] and h >= t["entry_mc"] * (1 + R["tp2"]):
                    sell(a, t, t["left"], t["entry_mc"] * (1 + R["tp2"]), f"target +{R['tp2']:.0%}", lab)
                elif ts - t["entry_ts"] >= R["time_stop_min"] * 60:
                    sell(a, t, t["left"], c, f"time stop {R['time_stop_min']} min", lab)
                elif R["be_after"] and h >= t["entry_mc"] * (1 + R["be_after"]) and t["stop_mc"] < t["entry_mc"]:
                    t["stop_mc"] = t["entry_mc"]  # protect: stop to break-even after +15%
                if R.get("trail") and t["left"] > 1e-9:  # trail the stop under the highest high once armed
                    t["hi"] = max(t.get("hi", t["entry_mc"]), h)
                    if t["hi"] >= t["entry_mc"] * (1 + R["trail_arm"]):
                        t["stop_mc"] = max(t["stop_mc"], t["hi"] * (1 - R["trail"]), t["entry_mc"])
                if t["left"] <= 1e-9:
                    close_trade(s, name, a, t, notify)
                    break
            R = ACCOUNTS.get(name, {**EXITS})
            if t in a["open"] and time.time() - t["entry_ts"] >= R["time_stop_min"] * 60 + 300:
                px = t.get("now_mc") or t["entry_mc"]
                sell(a, t, t["left"], px, f"time stop {R['time_stop_min']} min (no trades since)", f"{now():%H:%M}")
                close_trade(s, name, a, t, notify)
            if t in a["open"] and time.time() > night_end_ts():
                sell(a, t, t["left"], last_mc.get(t["ca"], t["entry_mc"]), "night over", f"{now():%H:%M}")
                close_trade(s, name, a, t, notify)

    # 2) new entries (signals computed once, every account decides with its own rules)
    night = time.time() > night_end_ts()
    for ca, w in list(s["watch"].items()):
        if time.time() - w["since"] > P["watch_min"] * 60:
            del s["watch"][ca]
            continue
        if night:
            continue
        wanting = [n for n, a in s["accounts"].items()
                   if ACCOUNTS[n]["mode"] in ("dip", "confirm") and len(a["open"]) < ACCOUNTS[n]["max_open"] and time.time() >= a["learn"]["paused_until"]
                   and not ((ACCOUNTS[n]["strict"] or a["learn"]["require_deep_checks"]) and not w["deep_ok"])
                   and not any(t["ca"] == ca for t in a["open"] + a["closed"])
                   and (w.get("rug_ok", True) or ACCOUNTS[n].get("any_check"))
                   and (not ACCOUNTS[n].get("need_swap") or w["stage"].startswith("migrated"))]
        if not wanting or time.time() - w.get("cs_t", 0) < 300:
            continue
        w["cs_t"] = time.time()
        cs = cs_for(ca, w)
        if not cs:
            continue
        sig = {False: setup_signal(cs, False), True: setup_signal(cs, True)}
        csig = confirm_signals(cs, w)
        w["last_check"] = sig[False][0] or sig[False][1]
        bought = []
        for n in wanting:
            if ACCOUNTS[n]["mode"] == "confirm":
                setup, px = ACCOUNTS[n]["entry"], csig.get(ACCOUNTS[n]["entry"])
                if px is None:
                    continue
            else:
                setup, px = sig[ACCOUNTS[n]["confirm"]]
            if not setup:
                continue
            entry = px * (1 + P["slip"])
            a = s["accounts"][n]
            if time.time() < a["learn"]["disabled_until"].get(setup, 0):
                continue
            size = ACCOUNTS[n].get("size_sol") or eq_sol(a, last_mc) * ACCOUNTS[n]["size_pct"]
            if size + P["prio_sol"] > a["cash_sol"]:
                size = a["cash_sol"] - P["prio_sol"]
            if size <= 0.01:
                continue
            a["cash_sol"] -= size + P["prio_sol"]
            t = {"ca": ca, "name": w["name"], "setup": setup, "deep_ok": w["deep_ok"], "deep_fails": w["deep_fails"],
                 "entry_ts": cs[-2][0], "last_ts": cs[-2][0], "entry_mc": entry, "entry_t": f"{now():%H:%M}",
                 "qty": size * (1 - fee(w)), "cost": size + P["prio_sol"], "dex": w.get("dex"),
                 "stop_mc": entry * (1 - ACCOUNTS[n]["stop"]), "tp1_done": False, "left": 1.0, "proceeds": 0.0, "exits": [],
                 "w": {k: w[k] for k in ("name", "pool", "dex", "pool_t") if k in w}}
            a["open"].append(t)
            bought.append((n, setup, entry))
        if bought:
            n0, setup, entry = bought[0]
            notify(f"Paper BUY {w['name']} ({setup})", f"{fmt(entry)} MC. Accounts: {', '.join(b[0] for b in bought)}. "
                   f"Deep checks: {'ok' if w['deep_ok'] else '; '.join(w['deep_fails'])[:70]}",
                   f"https://trade.padre.gg/trade/solana/{ca}", low="trade")

    for name, a in s["accounts"].items():
        a["equity_log"].append([f"{now():%H:%M}", round(eq_sol(a, last_mc), 4)])
        a["equity_log"] = a["equity_log"][-400:]

    if night and not s.get("summary_sent") and all(not a["open"] for a in s["accounts"].values()):
        s["summary_sent"] = True
        eur = s["sol_eur"]
        parts = [f"{n}: EUR {eq_sol(a, {}) * eur:.0f} ({len(a['closed'])} trades)" for n, a in s["accounts"].items()]
        notify("Paper night done", " | ".join(parts), "https://github.com/grasmanisatvars123/memecoin-scanner/blob/main/paper/PAPER.md")


def live_mints(s):
    """Coins the live trade feed should follow: coins waiting for a live entry, then every open paper trade, newest first."""
    ts = sorted(((t["entry_ts"], t["ca"]) for a in s["accounts"].values() for t in a["open"]), reverse=True)
    return list(s.get("pending") or {}) + [ca for _, ca in ts]


def _live_entries(s, trades_since, sol_usd, notify):
    """live15 accounts: the 15 s window starts at the coin's first live trade after the check; buy at the first live
    trade 15+ s later (also the owner's click delay), at that trade's price, if it comes within 3 min.
    2026-12-05: the window used to start at the check itself, so a coin that was quiet at the check and woke up a
    minute later showed 0 buyers and was skipped. The lab measures from the first trade, and those skipped coins were
    its best M2 coins (+21% per trade, n=15, against +2% for the coins both picked). Now both measure the same way."""
    for ca, p in list((s.get("pending") or {}).items()):
        w = p["w"]
        pool = w.get("pool") if w.get("dex") == "pumpswap" else None
        ok = lambda e: e["dex"] == "pump-fun" or (pool and e["pool"] == pool)
        if not p.get("t1"):
            first = next((e for e in trades_since(ca, p["t0"] - 1) if ok(e)), None)
            if first is None:
                if time.time() - p["t0"] > WAKE_MAX:
                    del s["pending"][ca]
                continue
            p["t1"] = first["ts"]
        ev = next((e for e in trades_since(ca, p["t1"] + 14) if ok(e)), None)
        if ev is None:
            if time.time() - p["t1"] > 240:
                del s["pending"][ca]
            continue
        del s["pending"][ca]
        if ev["ts"] > p["t1"] + 180:
            continue  # no trade between 15 s and 3 min after the first one: no entry (the lab's rule too)
        if ev["dex"] == "pumpswap" and ev["mc_sol"] < MIN_SWAP_MC_SOL:
            print(f"paper: skip {w['name']}: PumpSwap pool at {ev['mc_sol']:.1f} SOL market cap (too thin)", flush=True)
            continue
        # money flow from the first trade to the entry (what a watcher sees in those 15 s)
        pre = [e for e in trades_since(ca, p["t1"] - 1) if e["ts"] < ev["ts"] and ok(e)]
        flow = {"net_sol": round(sum(e["sol"] if e["buy"] else -e["sol"] for e in pre), 3),
                "buyers": len({e["user"] for e in pre if e["buy"]}), "trades": len(pre),
                "trend": round(ev["mc_sol"] / pre[0]["mc_sol"], 3) if pre and pre[0]["mc_sol"] else 1.0,
                "smart": len({e["user"] for e in pre if e["buy"]} & SMART)}
        bought = []
        for n in p["accts"]:
            F = ACCOUNTS.get(n, {}).get("flow_filter")
            if F and (flow["net_sol"] < F["net_sol_min"] or flow["buyers"] < F["buyers_min"]
                      or flow["trend"] < F.get("trend_min", 0) or flow["smart"] < F.get("smart_min", 0)):
                continue
            if n in ACCOUNTS and n in s["accounts"]:
                t = open_trade(s, n, ca, w, "LIVE +15s", ev["mc_sol"] * sol_usd, ev["ts"])
                if t:
                    t["live_ts"] = ev["ts"]
                    t["flow15"] = flow
                    bought.append(n)
        if bought:
            notify(f"Paper BUY {w['name']} (15 s after check)", f"Accounts: {', '.join(bought)}",
                   f"https://trade.padre.gg/trade/solana/{ca}", low="trade")


def live_step(s, trades_since, sol_usd, notify):
    """Manage open trades on every live trade (chain time, ~2-10 s late) with the same rules as the candle loop.
    Candle minutes the live feed already covered are skipped by step(). Returns how many trades were closed."""
    if not sol_usd:
        return 0
    _live_entries(s, trades_since, sol_usd, notify)
    closed = 0
    for name, a in s["accounts"].items():
        R = ACCOUNTS.get(name, {**EXITS})
        for t in list(a["open"]):
            pool = t.get("live_pool") or ((t.get("w") or {}).get("pool") if (t.get("w") or {}).get("dex") == "pumpswap" else None)
            for e in trades_since(t["ca"], max(t.get("live_ts", 0), t["entry_ts"])):
                mc = e["mc_sol"] * sol_usd
                if e["dex"] == "pumpswap" and (not pool or e["pool"] != pool):
                    # only DexScreener's SOL-quoted PumpSwap pair. Never guess: GTECH's pool was quoted in RUGRIOT,
                    # its reserves read as SOL gave a fake +9349% (2026-12-02). Without a known pool: candles only.
                    continue
                t["live_ts"], t["now_mc"] = e["ts"], mc
                lab = f"{datetime.fromtimestamp(e['ts'], timezone.utc):%H:%M:%S}"
                if mc <= t["stop_mc"]:
                    px = min(mc, t["stop_mc"] * (1 - P["stop_slip"]))
                    why = "gap through stop" if mc < t["stop_mc"] * 0.9 else (
                        "trailing stop" if R.get("trail") and t["stop_mc"] > t["entry_mc"] else
                        "break-even stop" if t["stop_mc"] >= t["entry_mc"] else "stop")
                    sell(a, t, t["left"], px, why + " (live)", lab)
                elif R["tp1"] and not t["tp1_done"] and mc >= t["entry_mc"] * (1 + R["tp1"]):
                    part = t["left"] * R["tp1_part"]
                    sell(a, t, part, t["entry_mc"] * (1 + R["tp1"]), f"{R['tp1_part']:.0%} out at +{R['tp1']:.0%} (live)", lab)
                    t["tp1_done"], t["stop_mc"] = True, t["entry_mc"]
                elif R["tp2"] and mc >= t["entry_mc"] * (1 + R["tp2"]):
                    sell(a, t, t["left"], t["entry_mc"] * (1 + R["tp2"]), f"target +{R['tp2']:.0%} (live)", lab)
                elif R.get("buyers_exit") and _buyers_gone(t, e, R["buyers_exit"]):
                    sell(a, t, t["left"], mc * (1 - P["slip"]), f"buyers dried up (<{R['buyers_exit']['k']} in "
                         f"{R['buyers_exit']['w']} s, live)", lab)
                elif e["ts"] - t["entry_ts"] >= R["time_stop_min"] * 60:
                    sell(a, t, t["left"], mc * (1 - P["slip"]), f"time stop {R['time_stop_min']} min (live)", lab)
                elif R["be_after"] and mc >= t["entry_mc"] * (1 + R["be_after"]) and t["stop_mc"] < t["entry_mc"]:
                    t["stop_mc"] = t["entry_mc"]
                if R.get("trail") and t["left"] > 1e-9:
                    t["hi"] = max(t.get("hi", t["entry_mc"]), mc)
                    if t["hi"] >= t["entry_mc"] * (1 + R["trail_arm"]):
                        t["stop_mc"] = max(t["stop_mc"], t["hi"] * (1 - R["trail"]), t["entry_mc"])
                if t["left"] <= 1e-9:
                    close_trade(s, name, a, t, notify)
                    closed += 1
                    break
            if t in a["open"] and t.get("live_ts"):
                t["live"] = True
                t["last_ts"] = max(t["last_ts"], int(t["live_ts"]) // 60 * 60)  # candles up to here: already handled live
    return closed


def _buyers_gone(t, e, B):
    """True once the trade is older than the window and fewer than k different wallets bought in the last w seconds."""
    bw = t.setdefault("bw", [])
    if e["buy"]:
        bw.append([e["ts"], e["user"]])
    bw[:] = [x for x in bw if e["ts"] - x[0] <= B["w"]]
    return e["ts"] - t["entry_ts"] > B["w"] and len({x[1] for x in bw}) < B["k"]


def close_trade(s, name, a, t, notify):
    a["open"].remove(t)
    t["pnl_sol"] = t["proceeds"] - t["cost"]
    t["pnl_pct"] = t["pnl_sol"] / t["cost"]
    t.pop("w", None)
    t.pop("bw", None)
    a["closed"].append(t)
    if not ACCOUNTS.get(name, {}).get("no_learn"):  # H/I test one fixed rule: no auto-pauses
        learn(s, a, t)
    notify(f"Paper SELL {t['name']} {t['pnl_pct']:+.0%} [{name}]",
           f"{t['setup']}: {' / '.join(e['why'] for e in t['exits'])}. {name} balance ~EUR {eq_sol(a, {}) * s['sol_eur']:.0f}",
           f"https://trade.padre.gg/trade/solana/{t['ca']}", low="trade")


def learn(s, a, t):
    """Rules an account gives itself after mistakes, so it doesn't repeat them tonight."""
    L = a["learn"]
    if t["pnl_sol"] < 0:
        L["loss_streak"] += 1
    else:
        L["loss_streak"] = 0
    same = [x for x in a["closed"] if x["setup"] == t["setup"]][-3:]
    if len(same) == 3 and all(x["pnl_sol"] < 0 for x in same) and time.time() > L["disabled_until"].get(t["setup"], 0):
        L["disabled_until"][t["setup"]] = time.time() + 2 * 3600
        L["lessons"].append(f"{now():%H:%M} {t['setup']} lost 3 in a row → switched off for 2 hours")
    rugs = [x for x in a["closed"] if any(e["why"] == "gap through stop" for e in x["exits"]) and not x["deep_ok"]]
    if len(rugs) >= 2 and not L["require_deep_checks"]:
        L["require_deep_checks"] = True
        L["lessons"].append(f"{now():%H:%M} 2 rug gaps on coins that failed the funding/launch check → only fully-checked coins from now on")
    if L["loss_streak"] >= 5:
        L["paused_until"] = time.time() + 3600
        L["loss_streak"] = 0
        L["lessons"].append(f"{now():%H:%M} 5 losses in a row → 1-hour pause")
    if eq_sol(a, {}) < s["start_sol"] * 0.8 and time.time() > L["paused_until"] and not L.get("cooled"):
        L["cooled"] = True
        L["paused_until"] = time.time() + 2 * 3600
        L["lessons"].append(f"{now():%H:%M} balance down 20% → 2-hour cool-off, then continue")


def write_note(s, fmt):
    eur = s.get("sol_eur") or 0
    start = s.get("start_sol") or 1
    L = ["# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)", "",
         "Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, "
         "up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.", "",
         f"Updated {now():%Y-%m-%d %H:%M} UTC · paper test runs until {P['night_end_utc'][:16].replace('T', ' ')} UTC · start EUR 100 = {start:.3f} SOL each", "",
         "| Account | Rules | Balance | Trades | Win rate | Open |", "|---|---|---|---|---|---|"]
    for n, a in s["accounts"].items():
        e = eq_sol(a, {}) if a["cash_sol"] is not None else start
        w = sum(1 for x in a["closed"] if x["pnl_sol"] > 0)
        R = ACCOUNTS.get(n, {})
        rules = ((f"{R['size_sol']} SOL per trade, " if R.get("size_sol") else f"{R.get('size_pct', 0):.0%} per trade, ")
                 + {"now": "buys at the check", "dip": "waits for DIP40 / FLOOR",
                    "confirm": {"BREAKOUT": "waits for a volume breakout", "WAIT10": "buys only if still up 10 min after the check"}
                    .get(R.get("entry"), "")}.get(R.get("mode"), "")
                 + (f", stop -{R['stop']:.0%} then trail {R['trail']:.0%} once +{R['trail_arm']:.0%}" if R.get("trail") else "")
                 + (", only coins whose pump.fun metadata links their own X profile" if R.get("need_x_profile") else "")
                 + (", migrated (PumpSwap) coins only, whatever the checks say" if R.get("need_swap") else
                    ", only coins with no hard flag and max 1 soft flag" if R.get("strict")
                    else ", only coins with no hard flag" + (" that fit the meta" if R.get("need_meta") else "")
                    if R.get("no_hard") else ", basic checks only"))
        wr = f"{w}/{len(a['closed'])} = {w / len(a['closed']):.0%}" if a["closed"] else "–"
        L.append(f"| **{n}** | {rules} | **EUR {e * eur:.2f}** ({e:.3f} SOL) | {len(a['closed'])} | {wr} | {len(a['open'])} |")
    L += ["", "A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). "
          "Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL "
          "balance, KOL wallets, few holders. "
          "Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).", ""]
    for n, a in s["accounts"].items():
        L += [f"## {n}", "", "| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |", "|---|---|---|---|---|---|---|"]
        rows = list(reversed(a["closed"] + a["open"]))
        for t in rows:
            res = f"{t['pnl_pct']:+.0%} ({t['pnl_sol']:+.4f} SOL)" if "pnl_sol" in t else "open"
            ex = "; ".join(f"{e['t']} {e['why']} @ {fmt(e['mc'])}" for e in t["exits"]) or "–"
            deep = "ok" if t["deep_ok"] else "failed: " + "; ".join(t["deep_fails"])[:50]
            L.append(f"| {t['entry_t']} | [{t['name']}](https://trade.padre.gg/trade/solana/{t['ca']}) | {t['setup']} | {deep} | {fmt(t['entry_mc'])} | {ex} | {res} |")
        if not rows:
            L.append("| – | no trades yet | | | | | |")
        L += ["", "Lessons: " + ("; ".join(a["learn"]["lessons"]) if a["learn"]["lessons"] else "none yet"), ""]
    for n, a in (s.get("archive") or {}).items():
        w = sum(1 for x in a["closed"] if x["pnl_sol"] > 0)
        L.append(f"- Earlier test **{n}**: {len(a['closed'])} trades, {w} wins, balance {eq_sol(a, {}):.3f} SOL")
    L += ["", "## Watching for entries", ""]
    L += [f"- {w['name']} ({w['stage']}, deep checks {'ok' if w['deep_ok'] else 'failed'}) – {w.get('last_check', 'not checked yet')}"
          for w in s["watch"].values()] or ["- nothing right now"]
    os.makedirs(DIR, exist_ok=True)
    open(NOTE, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
