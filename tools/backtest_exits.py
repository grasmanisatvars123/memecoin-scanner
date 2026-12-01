import sys, statistics as st
sys.argv = [sys.argv[0], sys.argv[1]]
exec(open(__file__.replace("backtest_exits", "backtest_entries")).read().split("RULES = {")[0])  # reuse loaders + entry rules

def exit_trail(post, i, stop=0.20, arm=0.20, trail=0.15, tmax=60, tp_all=None):
    e = post[i][1] * (1 + SLIP); sp = e * (1 - stop); hi = e
    for j in range(i, len(post)):
        ts, o, h, l, c, v = post[j]
        if j > i and ts - post[i][0] > tmax * 60:
            return c / e * (1 - FEE - SLIP) - 1 - FEE
        if l <= sp:
            px = min(o, sp) if j > i else sp
            return px / e * (1 - FEE - SLIP) - 1 - FEE
        if tp_all and h >= e * (1 + tp_all):
            return (1 + tp_all) * (1 - FEE - SLIP) - 1 - FEE
        hi = max(hi, h)
        if hi >= e * (1 + arm):
            sp = max(sp, hi * (1 - trail), e)
    return post[-1][4] / e * (1 - FEE - SLIP) - 1 - FEE

EXITS = {
  "current (-20%, half +50%, 2x)": lambda p, i: exit_sim(p, i)[0],
  "scalp: all out +25%, stop -15%, 30m": lambda p, i: exit_trail(p, i, stop=0.15, tp_all=0.25, arm=9, tmax=30),
  "scalp: all out +40%, stop -20%": lambda p, i: exit_trail(p, i, stop=0.20, tp_all=0.40, arm=9),
  "trail 15% after +20%": lambda p, i: exit_trail(p, i, 0.20, 0.20, 0.15),
  "trail 25% after +30%": lambda p, i: exit_trail(p, i, 0.20, 0.30, 0.25),
  "trail 10% after +10%, stop -12%": lambda p, i: exit_trail(p, i, 0.12, 0.10, 0.10),
}
ENTRIES = {"buy at check": r_now, "wait 10 min >= check": r_wait10, "breakout + 2x vol": r_breakout,
           "reclaim after -30%": r_reclaim, "higher low + break": r_higher_low}
data = load(); data.sort(key=lambda x: x[1]["ts"]); half = len(data) // 2
print(f"{'entry':22} {'exit':38} {'n':>3} {'win%':>5} {'avg':>6} | {'1st':>6} {'2nd':>6}")
for en, ef in ENTRIES.items():
    for xn, xf in EXITS.items():
        r = []
        for k, (ca, coin, pre, post) in enumerate(data):
            i = ef(pre, post, coin)
            if i is None or i >= len(post): continue
            r.append((k < half, xf(post, i)))
        p = [x[1] for x in r]; a = [x[1] for x in r if x[0]]; b = [x[1] for x in r if not x[0]]
        print(f"{en:22} {xn:38} {len(p):3} {sum(x>0 for x in p)/len(p):5.0%} {st.mean(p):+6.1%} | {st.mean(a) if a else 0:+6.1%} {st.mean(b) if b else 0:+6.1%}")
    print()
