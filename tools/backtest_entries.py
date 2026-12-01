"""Backtest entry rules on the 1-min candles the paper bot saved (paper/candles/<ca>.json), starting at the check time."""
import json, glob, os, sys, statistics as st

ROOT = sys.argv[1]
FEE, SLIP = 0.0125, 0.015
seen = json.load(open(os.path.join(ROOT, "state/seen.json")))["coins"]


def load():
    out = []
    for f in glob.glob(os.path.join(ROOT, "paper/candles/*.json")):
        ca = os.path.basename(f)[:-5]
        if ca not in seen:
            continue
        d = json.load(open(f))
        cs = sorted((int(k), *v) for k, v in d.items())
        t0 = seen[ca]["ts"]
        pre = [c for c in cs if c[0] < t0 - 60]
        post = [c for c in cs if c[0] >= t0 - 60]
        if len(post) >= 5:
            out.append((ca, seen[ca], pre, post))
    return out


def exit_sim(post, i, stop=0.20, tp1=0.50, tp2=1.00, be=0.10, tmax=60):
    """Enter at the open of candle i. Returns (pnl fraction, gap?, minutes held)."""
    e = post[i][1] * (1 + SLIP)
    stop_px, left, got, tp1_done, gap = e * (1 - stop), 1.0, 0.0, False, False
    for j in range(i, len(post)):
        ts, o, h, l, c, v = post[j]
        if j > i and ts - post[i][0] > tmax * 60:
            got += left * c / e; left = 0; break
        if l <= stop_px:
            px = min(o, stop_px) if j > i else stop_px
            gap = gap or (px < stop_px * 0.9)
            got += left * px / e; left = 0; break
        if not tp1_done and h >= e * (1 + tp1):
            got += left * 0.5 * (1 + tp1); left *= 0.5; tp1_done = True; stop_px = e
        elif tp2 and h >= e * (1 + tp2):
            got += left * (1 + tp2); left = 0; break
        elif be and h >= e * (1 + be) and stop_px < e:
            stop_px = e
    if left:
        got += left * post[-1][4] / e
    return got * (1 - FEE - SLIP) - 1 - FEE, gap, (post[min(j, len(post) - 1)][0] - post[i][0]) / 60


# ---- entry rules: return index of the candle whose OPEN we buy (signal on the candle before), or None
def r_now(pre, post, coin):
    return 1


def r_wait10(pre, post, coin):
    ref = post[0][4]
    for i in range(1, len(post) - 1):
        if post[i][0] - post[0][0] >= 600:
            return i + 1 if post[i][4] >= ref else None
    return None


def r_breakout(pre, post, coin):
    for i in range(5, len(post) - 1):
        hi = max(c[2] for c in post[:i])
        vavg = st.mean(c[5] for c in post[i - 5:i]) or 1
        if post[i][4] > hi and post[i][5] >= 2 * vavg:
            return i + 1
    return None


def r_reclaim(pre, post, coin, dd=0.30):
    hi = post[0][2]
    for i in range(1, len(post) - 1):
        hi = max(hi, post[i - 1][2])
        low_since = min(c[3] for c in post[:i + 1])
        if low_since <= hi * (1 - dd) and i >= 3 and post[i][4] > max(c[2] for c in post[i - 3:i]) and post[i][4] > post[i][1]:
            return i + 1
    return None


def r_higher_low(pre, post, coin):
    """swing low L1, then a higher low L2 (>= +5%), then a close above the high between them."""
    for i in range(4, len(post) - 1):
        lows = [c[3] for c in post[:i]]
        k1 = lows.index(min(lows))
        if k1 >= i - 2:
            continue
        mid_hi = max(c[2] for c in post[k1:i])
        l2 = min(c[3] for c in post[k1 + 1:i + 1])
        if l2 >= lows[k1] * 1.05 and post[i][4] > mid_hi * 0.999 and post[i][4] > post[i][1]:
            return i + 1
    return None


def r_survive15_hl(pre, post, coin):
    """wait 15 min; the coin must not have made a new low in the last 5 min and must close above its 15-min mid."""
    for i in range(1, len(post) - 1):
        if post[i][0] - post[0][0] >= 900:
            w = post[:i + 1]
            lo, hi = min(c[3] for c in w), max(c[2] for c in w)
            recent_lo = min(c[3] for c in w[-5:])
            if recent_lo > lo * 1.03 and post[i][4] > (lo + hi) / 2:
                return i + 1
            return None
    return None


RULES = {"buy at check": r_now, "wait 10 min, still >= check price": r_wait10, "breakout + 2x volume": r_breakout,
         "reclaim after -30% dip": r_reclaim, "higher low + break": r_higher_low, "15 min survive + higher low": r_survive15_hl}

data = load()
data.sort(key=lambda x: x[1]["ts"])
half = len(data) // 2
print(f"coins with candles after the check: {len(data)} (split: first {half} / last {len(data) - half} by time)")
for stop in (0.20, 0.35):
    print(f"\n=== stop -{stop:.0%} ===")
    print(f"{'rule':38} {'n':>3} {'win%':>5} {'avg':>6} {'sum':>7} {'gaps':>4} | {'1st half avg':>12} {'2nd half avg':>12}")
    for name, fn in RULES.items():
        res = []
        for k, (ca, coin, pre, post) in enumerate(data):
            i = fn(pre, post, coin)
            if i is None or i >= len(post):
                continue
            pnl, gap, held = exit_sim(post, i, stop=stop)
            res.append((k < half, pnl, gap))
        if not res:
            print(f"{name:38} no trades"); continue
        p = [r[1] for r in res]
        a1 = [r[1] for r in res if r[0]]; a2 = [r[1] for r in res if not r[0]]
        print(f"{name:38} {len(p):3} {sum(x > 0 for x in p) / len(p):5.0%} {st.mean(p):+6.1%} {sum(p):+7.2f} {sum(r[2] for r in res):4} | "
              f"{(st.mean(a1) if a1 else 0):+12.1%} {(st.mean(a2) if a2 else 0):+12.1%}")
