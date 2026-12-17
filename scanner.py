"""Memecoin scanner: keeps checking new pump.fun coins against our checklist and sends a phone
notification (ntfy) when one passes. Runs in GitHub Actions (cloud) or on the PC.
Paper / learning only: it never buys anything and holds no keys or wallets.

Every cycle (~2 min):
  1. GeckoTerminal: pump.fun coins in the "final stretch" (MC $8k-$70k, < 45 min old)
     and freshly migrated PumpSwap coins (MC >= $30k, < 3 h old).
  2. RugCheck report for each candidate: mint/freeze, dev holding, top holders, insiders,
     the dev's earlier coins.
  3. Coins that pass step 2 get the slow check: when were the top-15 holders' wallets first used?
     (Many wallets first used in the same 10 minutes = one person's wallet farm. This caught "House".)
  4. Pass -> Windows pop-up (click it to open the coin in Terminal), a row in
     06 Memecoins/Scanner Alerts.md, and the coin is added to the overnight Coin Tracker.

What it can NOT see (check these yourself in Terminal before believing an alert):
  Terminal's "Bundles %", reused image count, "Bundler" tags in live trades, the community/narrative.

Usage: python -I scanner.py [hours=12]
"""
import json, os, subprocess, sys, threading, time, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, wait
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paper  # noqa: E402
import live  # noqa: E402  free Solana websocket feeds: launches, migrations, trades of held coins
import trends  # noqa: E402  outside attention (Google Trends, Wikipedia) for the attention test
import newborn  # noqa: E402  newborn study: every launch's curve over 60 min + a sample followed trade by trade
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
CLOUD = os.environ.get("GITHUB_ACTIONS") == "true" or os.environ.get("SCANNER_CLOUD") == "1"
if CLOUD:  # inside the memecoin-scanner repo
    NOTE = os.path.join(HERE, "ALERTS.md")
    SEEN = os.path.join(HERE, "state", "seen.json")
    WATCH_FILE = os.path.join(HERE, "state", "watch.json")
    TRACK = None
else:      # inside the Obsidian vault (05 Bot/memecoin_bt)
    VAULT = os.path.abspath(os.path.join(HERE, "..", ".."))
    NOTE = os.path.join(VAULT, "06 Memecoins", "Scanner Alerts.md")
    SEEN = os.path.join(HERE, "scanner_seen.json")
    WATCH_FILE = os.path.join(HERE, "scanner_watch.json")
    TRACK = os.path.join(HERE, "tracker_coins.json")
NTFY_TOPIC = os.environ.get("NTFY_TOPIC", "")
HOURS = float(os.environ.get("RUN_MINUTES", 0)) / 60 or (float(sys.argv[1]) if len(sys.argv) > 1 else 12)
CYCLE = 60
WORKERS = 4  # coins checked in parallel

RULES = {
    "final_mc_min": 5_000, "final_mc_max": 150_000, "final_age_max_min": 120,   # widened 2026-11-30
    "mig_mc_min": 20_000, "mig_age_max_min": 360,
    "dev_max_pct": 5.0,            # Setuh: dev holding <= 5%
    "holder_max_pct": 4.0,         # Setuh Day 2: no single holder > 4% (pools excluded)
    "top10_max_pct": 30.0,         # our rule: top 10 <= 30%
    "insider_max_pct": 10.0,       # insider-flagged top holders together
    "insider_graph_max": 5,        # RugCheck insider-network wallets
    "holders_min": 100,
    "dev_coins_max": 25,           # serial launcher (BEACHHOUSE dev had 708)
    "funding_cluster_n": 4,        # >= 4 of top 15 first used inside one 10-minute window -> farm
    "funding_window_s": 600,
    "fresh_max": 6,                # > 6 of top 15 wallets first used in the last 24 h -> farm
    "launch_bundle_max": 4,
    "early_buyers_max_pct": 20,
    "bundle_held_max_pct": 10,     # first/launch buyers still holding > 10% = live bundle (Setuh 100x video: ~10% ok at high MC)
    "bundle_held_max_pct_low": 5,  # ... > 5% when the coin is under $20k    # first ~60 txs: other wallets buying > 20% of supply = snipe/bundle (COALMAS: 42.6%)
    "dumped_max_pct": 50,          # price already 50%+ below its 15-min high = a rug just happened (COALMAS)
    "fast_bond_mc": 25_000,        # reaching ~bonding MC ...
    "fast_bond_min": 3,            # ... within 3 minutes of launch = one-candle bundle launch (COALMAS: 1 min)        # >= 4 other wallets buying in the launch block = bundle (8=D had 5)
}


# Minimum seconds between two calls to the same free API (all threads together), so we don't get blocked.
LIMITS = {"solana-rpc.publicnode.com": 0.15, "api.geckoterminal.com": 6.2, "api.rugcheck.xyz": 1.0, "api.dexscreener.com": 0.22,
          "api.mainnet-beta.solana.com": 0.11, "api.coingecko.com": 3.0,
          "gateway.pinata.cloud": 0.3}
_last_call, _lim_lock = {}, threading.Lock()


API_STATS = {}  # host -> [calls, seconds waited in the queue, errors] since the last cycle print


def throttle(url):
    host = urllib.parse.urlparse(url).netloc
    gap = LIMITS.get(host, 0)
    st = API_STATS.setdefault(host.split(".")[-2] if host.count(".") else host, [0, 0.0, 0])
    st[0] += 1
    if not gap:
        return
    with _lim_lock:
        t = max(time.time(), _last_call.get(host, 0) + gap)
        _last_call[host] = t
    st[1] += max(0, t - time.time())
    time.sleep(max(0, t - time.time()))


def api_report():
    out = " | ".join(f"{h} {v[0]} calls, wait {v[1] / max(1, v[0]):.0f}s avg, {v[2]} errors" for h, v in sorted(API_STATS.items()))
    if RPC_ERR:
        out += " || solana errors: " + ", ".join(f"{k} x{n}" for k, n in sorted(RPC_ERR.items(), key=lambda kv: -kv[1]))
    API_STATS.clear()
    RPC_ERR.clear()
    return out


def get(url, tries=4):
    for k in range(tries):
        throttle(url)
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            h = urllib.parse.urlparse(url).netloc
            API_STATS.setdefault(h.split(".")[-2], [0, 0.0, 0])[2] += 1
            if e.code == 404 or (e.code == 400 and k >= 1):
                return None  # RugCheck sometimes answers 400 once, then works
            if e.code == 429:  # rate limited: back off, and don't burn more of the budget on retries
                time.sleep(20)
                if k >= 1:
                    return None
                continue
            time.sleep(8 * (k + 1))
        except Exception:
            time.sleep(5 * (k + 1))
    return None


RPCS = ["https://api.mainnet-beta.solana.com", "https://solana-rpc.publicnode.com"]  # both free, no key
RPC_ERR = {}  # "method code" -> count since the last cycle print (to learn which calls get blocked)


def rpc(method, params, tries=4):
    """Solana JSON-RPC. A failed call is retried on the other free endpoint, so one rate limit doesn't stall a check."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for k in range(tries):
        url = RPCS[k % len(RPCS)]
        throttle(url)
        try:
            req = urllib.request.Request(url, data=body,
                                         headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r).get("result")
        except Exception as e:
            API_STATS.setdefault("solana", [0, 0.0, 0])[2] += 1
            key = f"{method} {getattr(e, 'code', type(e).__name__)}"
            RPC_ERR[key] = RPC_ERR.get(key, 0) + 1
            if k + 1 < tries:
                time.sleep(2 * (k + 1))
    return None


def now():
    return datetime.now(timezone.utc)


def age_min(iso):
    return (now() - datetime.fromisoformat(iso.replace("Z", "+00:00"))).total_seconds() / 60


WATCH = {}  # every new pump.fun coin seen in the last 45 min: ca -> (created_iso, name)
MIGRATED = {}  # coins the live feed saw move to PumpSwap: ca -> unix time (kept 60 min)
SOL_USD = [0.0]  # from DexScreener pairs (priceUsd / priceNative): turns live market caps in SOL into USD
LIVE = [False]
OBSERVE = {}  # ca -> {"t": check time, "pools": SOL PumpSwap pools, "rx": last recorded}: every checked coin, 60 min
TICKS_DIR = os.path.join(HERE, "ticks")  # uploaded as a run artifact (not committed: too big for git)
LAST_FIND = 0.0
LAST_TREND = [0.0]


def load_watch():
    try:
        WATCH.update({k: tuple(v) for k, v in json.load(open(WATCH_FILE, encoding="utf-8")).items()})
    except Exception:
        pass


def save_watch():
    os.makedirs(os.path.dirname(WATCH_FILE), exist_ok=True)
    json.dump(WATCH, open(WATCH_FILE, "w", encoding="utf-8"))


def ds_mc(cas):
    """Market cap per coin from DexScreener, 30 coins per call. Prefers the PumpSwap pair after migration
    (the old bonding-curve pair keeps its last price and once showed $29.6k for a coin at $1.4k)."""
    out = {}
    cas = list(dict.fromkeys(cas))
    for i in range(0, len(cas), 30):
        for p in get("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(cas[i:i + 30])) or []:
            ca = p["baseToken"]["address"]
            mc = float(p.get("marketCap") or p.get("fdv") or 0)
            if not mc:
                continue
            rank = (p.get("dexId") == "pumpswap", float((p.get("liquidity") or {}).get("usd") or 0))
            if ca not in out or rank > out[ca][1]:
                out[ca] = (mc, rank)
    return {ca: v[0] for ca, v in out.items()}


def followups(state):
    """What happened to each passed coin 15 min / 1 h / 4 h / 24 h after the alert (paper result)."""
    due = []
    for a in state["alerts"]:
        ts = a.get("ts")
        if not ts:
            continue
        a.setdefault("after", {})
        for label, mins in (("15m", 15), ("1h", 60), ("4h", 240), ("24h", 1440)):
            if label in a["after"] or time.time() - ts < mins * 60 or time.time() - ts > mins * 60 + 7200:
                continue
            due.append((a, label))
    mcs = ds_mc([a["ca"] for a, _ in due]) if due else {}
    for a, label in due:
        if mcs.get(a["ca"]):
            a["after"][label] = mcs[a["ca"]]


def candidates():
    out = {}
    # 1) record every new pump.fun launch (~38 per minute; 6 pages cover ~2.5 minutes)
    global LAST_FIND
    pages = max(1, min(3, int((time.time() - LAST_FIND) / 40) + 1))
    if LIVE[0]:
        for b in live.drain(live.BIRTHS):  # launches straight from the chain, ~2 s after they happen
            WATCH.setdefault(b["mint"], (datetime.fromtimestamp(b["ts"], timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                         b["symbol"] or b["name"]))
        for m in live.drain(live.MIGRATIONS):
            MIGRATED.setdefault(m["mint"], m["ts"])
        for ca in [k for k, ts in MIGRATED.items() if time.time() - ts > 3600]:
            del MIGRATED[ca]
        if live.healthy():
            pages = 1  # the live feed has the launches; 1 GeckoTerminal page only catches what a reconnect missed
    LAST_FIND = time.time()
    for page in range(1, pages + 1):
        d = get(f"https://api.geckoterminal.com/api/v2/networks/solana/new_pools?page={page}")
        for p in (d or {}).get("data", []):
            if p["relationships"]["dex"]["data"]["id"] != "pump-fun":
                continue
            ca = p["relationships"]["base_token"]["data"]["id"].split("_", 1)[1]
            WATCH.setdefault(ca, (p["attributes"]["pool_created_at"], p["attributes"]["name"].split(" / ")[0]))
    for ca in [k for k, (created, _) in WATCH.items() if age_min(created) > RULES["final_age_max_min"]]:
        del WATCH[ca]
    # 2) market cap of all watched coins via DexScreener (30 per request)
    cas = list(WATCH) + [ca for ca in MIGRATED if ca not in WATCH]
    pairs = {}
    for i in range(0, len(cas), 30):
        data = get("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(cas[i:i + 30])) or []
        for p in data:
            ca = p["baseToken"]["address"]
            if p.get("dexId") == "pumpswap" and (p.get("quoteToken") or {}).get("symbol") != "SOL":
                continue  # PumpSwap pool priced in another token (RUGRIOT, PUMP...): not a normal migration (2026-12-02)
            pairs.setdefault(ca, []).append((p.get("dexId"), p.get("pairAddress")))
            mc = float(p.get("marketCap") or p.get("fdv") or 0)
            if (p.get("quoteToken") or {}).get("symbol") == "SOL" and float(p.get("priceNative") or 0) > 0:
                SOL_USD[0] = float(p.get("priceUsd") or 0) / float(p["priceNative"])
            if ca in MIGRATED and p.get("dexId") == "pumpswap" and mc >= RULES["mig_mc_min"]:
                # just moved to PumpSwap (live feed): the group that made money in the 2026-12-01 grid search
                out[ca] = {"ca": ca, "name": p["baseToken"].get("symbol") or "", "mc": mc,
                           "fullname": p["baseToken"].get("name") or "", "stage": "migrated",
                           "age": age_min(WATCH[ca][0]) if ca in WATCH else (time.time() - MIGRATED[ca]) / 60,
                           "fresh_mig": True, "pools": [("pumpswap", p.get("pairAddress"))]}
                continue
            if mc >= 30_000:
                RUNNERS[ca] = {"name": p["baseToken"].get("name") or "", "sym": p["baseToken"].get("symbol") or "",
                               "mc": mc, "t": time.time()}
            if ca in WATCH and RULES["final_mc_min"] <= mc <= RULES["final_mc_max"] and not (
                    ca in MIGRATED and p.get("dexId") != "pumpswap"):  # migrated: wait for DexScreener's PumpSwap pair
                created, name = WATCH[ca]
                stage = "migrated" if p.get("dexId") == "pumpswap" else "final stretch"
                if ca not in out or (stage == "migrated" and not out[ca].get("fresh_mig")):
                    out[ca] = {"ca": ca, "name": p["baseToken"].get("symbol") or name, "mc": mc,
                               "fullname": p["baseToken"].get("name") or "", "age": age_min(created), "stage": stage}
    for ca, c in out.items():
        c["pools"] = pairs.get(ca, [])  # pool addresses: the price check then needs only 1-2 GeckoTerminal calls
    # 3) freshly migrated coins that are trending
    trending = []
    for page in ((1,) if time.time() - LAST_TREND[0] > 300 else ()):
        LAST_TREND[0] = time.time()
        d = get(f"https://api.geckoterminal.com/api/v2/networks/solana/trending_pools?page={page}")
        trending += [x for x in (d or {}).get("data", []) if x["relationships"]["dex"]["data"]["id"] in ("pumpswap", "pump-fun")]
        for p in (d or {}).get("data", []):
            if p["relationships"]["dex"]["data"]["id"] not in ("pumpswap", "pump-fun"):
                continue
            a = p["attributes"]
            mc = float(a.get("market_cap_usd") or a.get("fdv_usd") or 0)
            age = age_min(a["pool_created_at"])
            ca = p["relationships"]["base_token"]["data"]["id"].split("_", 1)[1]
            if mc >= RULES["mig_mc_min"] and age <= RULES["mig_age_max_min"] and a["name"].endswith(" / SOL"):
                out[ca] = {"ca": ca, "name": a["name"].split(" / ")[0], "mc": mc, "age": age, "stage": "migrated (trending)",
                           "pools": [("pumpswap", a["address"])]}
    for p in trending:
        a = p["attributes"]
        mc = float(a.get("market_cap_usd") or a.get("fdv_usd") or 0)
        if mc >= 30_000:
            nm = a["name"].split(" / ")[0]
            RUNNERS[p["relationships"]["base_token"]["data"]["id"].split("_", 1)[1]] = {"name": nm, "sym": nm, "mc": mc, "t": time.time()}
    update_meta()
    try:
        trends.save(trends.update(TRENDS))
    except Exception as e:  # noqa: BLE001  attention feeds are optional
        print(f"trends update failed: {e}", flush=True)
    print(f"{now():%H:%M:%S} watching {len(WATCH)} new coins, {len(out)} in range, meta: {', '.join(list(META)[:6]) or '-'}",
          flush=True)
    return list(out.values())


RUNNERS = {}  # ca -> {"name", "sym", "mc", "t"}: coins that are running right now ($30k+), for the meta
META = {}     # word -> list of runner names
TRENDS = trends.load()  # outside attention terms + which coin claimed each word first
STOP = {"the", "coin", "token", "sol", "solana", "pump", "fun", "inu", "official", "and", "for", "you", "this", "with",
        "new", "meme", "dog", "cat", "ai", "of", "on", "in", "my", "is", "it", "to", "a"}


def words(text):
    import re
    return {w for w in re.findall(r"[a-z]{3,}", (text or "").lower()) if w not in STOP}


def update_meta():
    """Today's meta = words shared by several coins that are running ($30k+) in the last 2 hours."""
    for ca in [k for k, v in RUNNERS.items() if time.time() - v["t"] > 7200]:
        del RUNNERS[ca]
    # a meta word = (a) a word that is inside the names of 2+ different running coins ("grok" in GROK and
    # GROKTIMUS), or (b) the name of a coin running at $1M+ right now (copycats of a big runner ride its meta)
    runners = list(RUNNERS.values())
    names = {v["sym"]: (v["name"] + " " + v["sym"]).lower() for v in runners}
    META.clear()
    for v in runners:
        for w in words(v["name"] + " " + v["sym"]):
            if len(w) < 4:
                continue
            syms = sorted({sym for sym, nm in names.items() if w in nm})
            if len(syms) >= 2 or v["mc"] >= 1_000_000:
                META[w] = syms
    lines = ["# Meta right now (pump.fun)", "",
             f"Updated {now():%Y-%m-%d %H:%M} UTC · from {len(RUNNERS)} coins running at $30k+ in the last 2 hours. "
             "A meta word = inside the names of 2+ of those coins, or the name of a $1M+ runner. New coins whose name contains a meta word get the META tag.", "",
             "| Meta word | Running coins |", "|---|---|"]
    for w, syms in sorted(META.items(), key=lambda kv: -len(kv[1]))[:25]:
        lines.append(f"| **{w}** | {', '.join(syms[:8])} |")
    if not META:
        lines.append("| – | no shared theme right now |")
    lines += ["", "## Biggest runners", "", "| Coin | Name | MC |", "|---|---|---|"]
    for v in sorted(RUNNERS.values(), key=lambda v: -v["mc"])[:15]:
        lines.append(f"| {v['sym']} | {v['name'][:40]} | {fmt(v['mc'])} |")
    with open(os.path.join(HERE, "META.md") if CLOUD else os.path.join(os.path.dirname(NOTE), "Meta Now.md"),
              "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def meta_words_for(c):
    nm = ((c.get("fullname") or "") + " " + (c.get("name") or "")).lower()
    return sorted(w for w in list(META) if w in nm)


DASH = os.path.join(HERE, "docs", "dashboard.json")
LAST_PUSH = [0.0]


def write_dashboard(state, pstate):
    """Everything the phone dashboard shows, in one small JSON file (docs/dashboard.json).
    In the cloud it is pushed to GitHub every ~5 min; the page reads it from raw.githubusercontent.com."""
    eur = (pstate or {}).get("sol_eur") or 0
    accounts = []
    for n, a in ((pstate or {}).get("accounts") or {}).items():
        R = paper.ACCOUNTS.get(n, {})
        now_mcs = {t["ca"]: t.get("now_mc", t["entry_mc"]) for t in a["open"]}
        e = paper.eq_sol(a, now_mcs) if a["cash_sol"] is not None else (pstate.get("start_sol") or 0)
        closed = a["closed"]
        accounts.append({
            "name": n, "eur": round(e * eur, 2), "sol": round(e, 4),
            "rules": (f"{R['size_sol']} SOL" if R.get("size_sol") else f"{R.get('size_pct') or 0:.0%}") + " · "
                     + ("migrated only, any checks · " if R.get("need_swap") else "")
                     + ("own X profile · " if R.get("need_x_profile") else "") + (
                "dip entries" if R.get("mode") == "dip" else
                {"BREAKOUT": "volume breakout, trail", "WAIT10": "still up after 10 min, trail"}.get(R.get("entry"), "")
                if R.get("mode") == "confirm" else "no hard flag, max 1 soft" if R.get("strict")
                else "no hard flag + meta" if R.get("need_meta") else "no hard flag" if R.get("no_hard")
                else "basic checks"),
            "trades": len(closed), "wins": sum(1 for t in closed if t["pnl_sol"] > 0),
            "pnl_sol": round(sum(t["pnl_sol"] for t in closed), 4),
            "open": [{"name": t["name"], "ca": t["ca"], "entry_t": t["entry_t"], "entry_mc": t["entry_mc"],
                      "now_mc": t.get("now_mc", t["entry_mc"]), "left": t["left"], "tp1_done": t["tp1_done"],
                      "stop_mc": t["stop_mc"]} for t in a["open"]],
        })
    trades = []
    for n, a in ((pstate or {}).get("accounts") or {}).items():
        for t in a["closed"]:
            trades.append({"acct": n.split(" ")[0], "name": t["name"], "ca": t["ca"], "entry_t": t["entry_t"],
                           "ts": t.get("last_ts") or t["entry_ts"], "entry_mc": t["entry_mc"],
                           "pct": round(t["pnl_pct"] * 100, 1), "sol": round(t["pnl_sol"], 4),
                           "why": " / ".join(e["why"] for e in t["exits"]),
                           "flags": "; ".join(t.get("deep_fails") or [])[:90]})
    trades.sort(key=lambda x: -x["ts"])
    alerts = [{"t": a.get("t"), "name": a.get("name"), "ca": a.get("ca"), "mc": a.get("mc"), "stage": a.get("stage"),
               "soft": a.get("soft") or [], "after": a.get("after") or {}} for a in state.get("alerts", [])[-15:]][::-1]
    reasons = sorted((state.get("stats") or {}).get("reasons", {}).items(), key=lambda kv: -kv[1])[:8]
    d = {"updated": time.time(), "sol_eur": eur, "start_eur": 100,
         "stats": {"checked": (state.get("stats") or {}).get("checked", 0), "alerts": len(state.get("alerts", [])),
                   "watching": len(WATCH), "reasons": reasons},
         "live": live.status() if LIVE[0] else None,
         "newborn": newborn.status() if LIVE[0] else None,
         "accounts": accounts, "trades": trades[:40], "feed": state.get("feed", [])[-60:][::-1], "alerts": alerts,
         "meta": [{"word": w, "coins": syms[:6]} for w, syms in sorted(META.items(), key=lambda kv: -len(kv[1]))[:12]],
         "runners": [{"sym": v["sym"], "mc": v["mc"]} for v in sorted(RUNNERS.values(), key=lambda v: -v["mc"])[:10]]}
    os.makedirs(os.path.dirname(DASH), exist_ok=True)
    with open(DASH, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(d, fh, ensure_ascii=False, separators=(",", ":"))
    if os.environ.get("GITHUB_ACTIONS") == "true" and time.time() - LAST_PUSH[0] > 290:
        LAST_PUSH[0] = time.time()
        push_dashboard()


def push_dashboard():
    """Mid-run push of docs/dashboard.json only (the full save still happens at the end of the run)."""
    import subprocess

    def git(*a):
        return subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True, timeout=60)
    try:
        git("config", "user.name", "memecoin-scanner")
        git("config", "user.email", "memecoin-scanner@users.noreply.github.com")
        git("add", "docs/dashboard.json")
        if git("diff", "--cached", "--quiet").returncode == 0:
            return
        git("commit", "-q", "-m", f"live {now():%H:%M}", "--", "docs/dashboard.json")
        if git("push", "-q").returncode != 0:
            git("pull", "-q", "--rebase", "--autostash", "-X", "theirs")
            git("push", "-q")
    except Exception as e:
        print("dashboard push error", repr(e), flush=True)


def price_check(c):
    """Live price from GeckoTerminal 1-minute candles (DexScreener can lag minutes behind a rug).
    Fails a coin that already dumped, or that went from launch to the bonding curve in a few minutes."""
    addrs = [a for d, a in c.get("pools") or [] if d in ("pumpfun", "pumpswap", "pump-fun") and a][:2]
    if not addrs:  # unknown pools: ask GeckoTerminal (1 extra call)
        pools = get(f"https://api.geckoterminal.com/api/v2/networks/solana/tokens/{c['ca']}/pools")
        addrs = [p["attributes"]["address"] for p in (pools or {}).get("data", [])[:3]
                 if p["relationships"]["dex"]["data"]["id"] in ("pump-fun", "pumpswap")][:2]
    candles = []
    for addr in addrs:
        o = get(f"https://api.geckoterminal.com/api/v2/networks/solana/pools/{addr}"
                f"/ohlcv/minute?aggregate=1&limit=60&currency=usd")
        candles += (o or {}).get("data", {}).get("attributes", {}).get("ohlcv_list", [])
    if not candles:
        return ds_price_check(c)
    candles.sort()
    t_last, close = candles[-1][0], candles[-1][4] * 1e9
    recent = [x for x in candles if x[0] >= t_last - 15 * 60]
    hi = max(x[2] for x in recent) * 1e9
    fails = []
    if close < hi * (1 - RULES["dumped_max_pct"] / 100):
        fails.append(f"already dumped {1 - close / hi:.0%} from its high in the last 15 min")
    first = candles[0][0]
    over = [x[0] for x in candles if x[2] * 1e9 >= RULES["fast_bond_mc"]]
    if c["stage"].startswith("migrated") and over and over[0] - first < RULES["fast_bond_min"] * 60:
        fails.append(f"bonded in {(over[0] - first) / 60:.0f} min (one-candle bundle launch)")
    return {"live_mc": close, "high_15m": hi}, fails


def ds_price_check(c):
    """Fallback price check from DexScreener when GeckoTerminal has no candles (rate limit or brand-new pool)."""
    pairs = [p for p in get("https://api.dexscreener.com/tokens/v1/solana/" + c["ca"]) or []
             if p.get("baseToken", {}).get("address") == c["ca"]]
    pairs = [p for p in pairs if p.get("dexId") in ("pumpfun", "pumpswap")] or pairs
    if not pairs:
        return {}, ["no live price yet"]
    best = max(pairs, key=lambda p: (p.get("dexId") == "pumpswap", float((p.get("liquidity") or {}).get("usd") or 0)))
    mc = float(best.get("marketCap") or best.get("fdv") or 0)
    if not mc:
        return {}, ["no live price yet"]
    ch = best.get("priceChange") or {}
    worst = min(float(ch.get("m5") or 0), float(ch.get("h1") or 0))
    fails = []
    if worst <= -RULES["dumped_max_pct"]:  # % change, e.g. -55 = down 55% vs 5 min / 1 h ago
        fails.append(f"already dumped {-worst / 100:.0%} from its high in the last 60 min (DexScreener)")
    made = {p.get("dexId"): (p.get("pairCreatedAt") or 0) / 1000 for p in pairs}
    if c["stage"].startswith("migrated") and made.get("pumpswap") and made.get("pumpfun"):
        mins = (made["pumpswap"] - made["pumpfun"]) / 60
        if 0 <= mins < RULES["fast_bond_min"]:
            fails.append(f"bonded in {mins:.0f} min (one-candle bundle launch)")
    hi = mc / (1 + worst / 100) if worst < 0 else mc  # rough high from the bigger drop
    return {"live_mc": mc, "high_15m": hi, "price_src": "dexscreener"}, fails


def rpc_holder_checks(c):
    """Fallback when RugCheck has no data yet: read mint/freeze authority and the top 20 holders straight
    from Solana. (No insider data and no holder count this way.)"""
    acc = rpc("getAccountInfo", [c["ca"], {"encoding": "jsonParsed"}]) or {}
    parsed = (((acc.get("value") or {}).get("data") or {}).get("parsed") or {}).get("info") or {}
    if not parsed:
        return None, ["no RugCheck report"]
    supply = float(parsed.get("supply") or 0) / 10 ** int(parsed.get("decimals") or 6) or 1e9
    fails, info = [], {"source": "solana rpc", "dev": 0.0, "insiders": 0.0, "graph": 0, "holders": None,
                       "dev_coins": 0, "dev_best": 0}
    if parsed.get("mintAuthority"):
        fails.append("mint authority not revoked")
    if parsed.get("freezeAuthority"):
        fails.append("freeze authority not revoked")
    # both free RPCs block this method most of the time (2026-11-30: ~all 429/403): one try, no retry storm
    big = (rpc("getTokenLargestAccounts", [c["ca"]], tries=2) or {}).get("value") or []
    if len(big) < 5:
        return None, ["no RugCheck report"]
    accs = (rpc("getMultipleAccounts", [[b["address"] for b in big], {"encoding": "jsonParsed"}]) or {}).get("value") or []
    owners = [(((a or {}).get("data") or {}).get("parsed") or {}).get("info", {}).get("owner") for a in accs]
    pools = {addr for _, addr in c.get("pools") or []}
    rows = [(o, float(b.get("uiAmount") or 0) / supply * 100) for o, b in zip(owners, big)]
    rows = [r for r in rows if r[0] not in pools]
    if rows and rows[0][1] > 15 and not pools & set(owners):
        rows = rows[1:]  # the biggest account of a young coin is the bonding curve / pool itself
    pcts = [p for _, p in rows]
    info.update(top10=sum(pcts[:10]), biggest=max(pcts or [0]), owners=[o for o, _ in rows[:15]],
                holder_pcts=[round(p, 2) for p in pcts[:10]])
    if info["biggest"] > RULES["holder_max_pct"]:
        fails.append(f"a holder has {info['biggest']:.1f}%")
    if info["top10"] > RULES["top10_max_pct"]:
        fails.append(f"top 10 hold {info['top10']:.0f}%")
    return info, fails


def rug_checks(c):
    r = get(f"https://api.rugcheck.xyz/v1/tokens/{c['ca']}/report")
    if not r or len(r.get("topHolders") or []) < 5 or (r.get("totalHolders") or 0) < 20:
        return rpc_holder_checks(c)  # RugCheck has no data yet for a brand-new coin: read Solana directly
    fails, info = [], {}
    supply = float((r.get("token") or {}).get("supply") or 0) or 1
    if r.get("mintAuthority") or (r.get("token") or {}).get("mintAuthority"):
        fails.append("mint authority not revoked")
    if r.get("freezeAuthority") or (r.get("token") or {}).get("freezeAuthority"):
        fails.append("freeze authority not revoked")
    if r.get("rugged"):
        fails.append("RugCheck: rugged")
    for rk in r.get("risks") or []:
        if rk.get("level") == "danger":
            fails.append(f"RugCheck danger: {rk.get('name')}")
    dev = float(r.get("creatorBalance") or 0) / supply * 100
    info["dev"] = dev
    if dev > RULES["dev_max_pct"]:
        fails.append(f"dev holds {dev:.1f}%")
    pools = set((r.get("knownAccounts") or {}).keys())
    for m in r.get("markets") or []:
        pools |= {m.get("pubkey"), m.get("liquidityA"), m.get("liquidityB")}
    holders = [h for h in (r.get("topHolders") or []) if h.get("owner") not in pools and h.get("address") not in pools]
    top10 = sum(h.get("pct", 0) for h in holders[:10])
    biggest = max([h.get("pct", 0) for h in holders] or [0])
    insiders = sum(h.get("pct", 0) for h in holders if h.get("insider"))
    info.update(top10=top10, biggest=biggest, insiders=insiders, holders=r.get("totalHolders") or 0,
                graph=r.get("graphInsidersDetected") or 0, owners=[h.get("owner") for h in holders[:15]],
                holder_pcts=[round(h.get("pct", 0), 2) for h in holders[:10]])
    if biggest > RULES["holder_max_pct"]:
        fails.append(f"a holder has {biggest:.1f}%")
    if top10 > RULES["top10_max_pct"]:
        fails.append(f"top 10 hold {top10:.0f}%")
    if insiders > RULES["insider_max_pct"]:
        fails.append(f"insiders {insiders:.0f}%")
    if info["graph"] > RULES["insider_graph_max"]:
        fails.append(f"{info['graph']} insider-network wallets")
    if info["holders"] < RULES["holders_min"]:
        fails.append(f"only {info['holders']} holders")
    dev_coins = r.get("creatorTokens") or []
    info["dev_coins"] = len(dev_coins)
    info["dev_best"] = max([float(t.get("marketCap") or 0) for t in dev_coins] or [0])
    if len(dev_coins) > RULES["dev_coins_max"]:
        fails.append(f"serial dev ({len(dev_coins)} coins)")
    return info, fails


def funding_check(owners):
    firsts, first_sig = [], {}
    for o in owners:
        if not o:
            continue
        sigs = rpc("getSignaturesForAddress", [o, {"limit": 1000}]) or []
        if sigs and len(sigs) < 1000 and sigs[-1].get("blockTime"):
            firsts.append(sigs[-1]["blockTime"])  # first ever activity = when the wallet was funded
            first_sig[o] = sigs[-1]["signature"]
        time.sleep(0.4)
    t = time.time()
    fresh = sum(1 for f in firsts if t - f < 86400)
    firsts.sort()
    cluster = 0
    for i in range(len(firsts)):
        j = i
        while j < len(firsts) and firsts[j] - firsts[i] <= RULES["funding_window_s"]:
            j += 1
        cluster = max(cluster, j - i)
    fails = []
    if cluster >= RULES["funding_cluster_n"]:
        fails.append(f"{cluster} top wallets first used in the same 10 min (wallet farm)")
    if fresh > RULES["fresh_max"]:
        fails.append(f"{fresh} of top 15 wallets are < 24h old")
    return {"cluster": cluster, "fresh": fresh, "checked": len(firsts), "first_sig": first_sig}, fails


def launch_check(mint, mc=0):
    """Read the coin's first transactions straight from Solana:
    - who launched it (the real dev wallet) and how busy that wallet is (serial launcher?)
    - how many different wallets bought in the launch block or the next one (a launch bundle)."""
    sigs, before = [], None
    for _ in range(40):  # COALMAS had 20,000+ txs in its first 2 minutes: read far enough back to reach the launch
        p = {"limit": 1000}
        if before:
            p["before"] = before
        r = rpc("getSignaturesForAddress", [mint, p]) or []
        sigs += r
        if len(r) < 1000:
            break
        before = r[-1]["signature"]
        time.sleep(0.3)
    else:  # big migrated coin: 40k+ trades, the launch is out of reach of the free RPC
        return {"launch": "not checked (too many trades)"}, ["bundle not checked (too many trades)"]
    if not sigs:
        return {"launch": "not checked"}, ["bundle check could not run (Solana RPC busy): retry later"]
    oldest = [x for x in sorted(sigs, key=lambda x: x["slot"]) if not x.get("err")][:60]
    s0 = oldest[0]["slot"]
    signers, bought = [], {}
    for x in oldest:
        tx = rpc("getTransaction", [x["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}])
        time.sleep(0.25)
        if not tx:
            continue
        signer = tx["transaction"]["message"]["accountKeys"][0]["pubkey"]
        if x["slot"] <= s0 + 1:
            signers.append(signer)
        pre = sum(float(b["uiTokenAmount"]["uiAmount"] or 0) for b in tx["meta"].get("preTokenBalances") or []
                  if b.get("mint") == mint and b.get("owner") == signer)
        post = sum(float(b["uiTokenAmount"]["uiAmount"] or 0) for b in tx["meta"].get("postTokenBalances") or []
                   if b.get("mint") == mint and b.get("owner") == signer)
        if post > pre:
            bought[signer] = bought.get(signer, 0) + (post - pre)
    if not signers:
        return {"launch": "not checked"}, ["bundle check could not run (Solana RPC busy): retry later"]
    dev = signers[0]
    bundle = len(set(signers[1:]) - {dev})
    early_pct = sum(v for k, v in bought.items() if k != dev) / 1e9 * 100  # pump.fun supply = 1B
    dev_txs = len(rpc("getSignaturesForAddress", [dev, {"limit": 1000}]) or [])
    # How much do the launch/first buyers (and the dev) STILL hold right now? = Terminal's "Bundles %".
    # A bundle that already sold is history; a bundle still sitting on supply can dump on you any second.
    held, dev_now = 0.0, 0.0
    for w in sorted(bought, key=lambda k: -bought[k])[:15] + ([dev] if dev not in bought else []):
        r = rpc("getTokenAccountsByOwner", [w, {"mint": mint}, {"encoding": "jsonParsed"}]) or {}
        amt = sum(float(((a.get("account") or {}).get("data") or {}).get("parsed", {}).get("info", {})
                        .get("tokenAmount", {}).get("uiAmount") or 0) for a in r.get("value") or [])
        if w == dev:
            dev_now = amt / 1e9 * 100
        else:
            held += amt / 1e9 * 100
    info = {"launch": f"{bundle} wallets in launch block, first buyers took {early_pct:.0f}% and still hold "
                      f"{held:.1f}%, dev holds {dev_now:.1f}%, dev wallet {dev_txs}{'+' if dev_txs >= 1000 else ''} txs",
            "bundle_wallets": bundle, "early_pct": early_pct, "bundle_held_pct": held, "dev_now_pct": dev_now,
            "dev_txs": dev_txs, "early_buyers": list(bought)}
    fails = []
    held_max = RULES["bundle_held_max_pct_low"] if 0 < mc < 20_000 else RULES["bundle_held_max_pct"]
    if held > held_max:
        fails.append(f"bundle/first-buyer wallets still hold {held:.0f}% (Terminal 'Bundles %')")
    if dev_now > RULES["dev_max_pct"]:
        fails.append(f"dev wallet still holds {dev_now:.1f}%")
    if bundle >= RULES["launch_bundle_max"]:
        fails.append(f"{bundle} wallets bought in the launch block (bundle)")
    if early_pct > RULES["early_buyers_max_pct"]:
        fails.append(f"first buyers took {early_pct:.0f}% of supply (snipe/bundle)")
    if dev_txs >= 1000:
        fails.append("dev wallet has 1000+ transactions (serial launcher)")
    return info, fails


def notify(title, text, url, low=False):
    """Phone push via ntfy (if NTFY_TOPIC is set) + a Windows pop-up when running on the PC.
    low=True: quiet notification (paper trades at night), no Windows pop-up."""
    if NTFY_TOPIC:
        try:
            req = urllib.request.Request(f"https://ntfy.sh/{NTFY_TOPIC}", data=text.encode("utf-8"),
                                         headers={"Title": title.encode("ascii", "ignore").decode(), "Click": url,
                                                  "Tags": {"trade": "moneybag", True: "chart_with_upwards_trend"}.get(low, "rotating_light,coin"),
                                                  "Priority": {"trade": "default", True: "low"}.get(low, "high")})
            urllib.request.urlopen(req, timeout=20).read()
        except Exception as e:
            print("ntfy error", e, flush=True)
    if os.name == "nt" and low is False:
        toast(title, text, url)


KOL = {}
try:
    KOL = json.load(open(os.path.join(HERE, "kol_wallets.json"), encoding="utf-8"))  # the owner's 55 Kolscan wallets
except Exception:
    pass
DEX_PAID_HISTORY = {}


def setuh_checks(c, info):
    """More of Setuh's checks (Blueprint Day 2/3, Everything guide) that can be read from public data.
    Returns (features, fails)."""
    f, fails = {}, []
    owners = [o for o in info.get("owners", [])[:10] if o]
    # 1) several top holders holding exactly the same % (Day 2: 2.5, 2.5, 2.5, 2.5 = bundle)
    pcts = [x for x in info.get("holder_pcts", []) if x >= 0.3]
    same_pct = max([pcts.count(x) for x in pcts] or [0])
    f["same_pct"] = same_pct
    if same_pct >= 3:
        fails.append(f"{same_pct} top holders hold exactly the same %")
    # 2) top holders with (almost) the same SOL balance (Day 2: 0.1, 0.1, 0.1 = bundle)
    if owners:
        r = rpc("getMultipleAccounts", [owners, {"encoding": "base64"}]) or {}
        bals = [(a or {}).get("lamports", 0) / 1e9 for a in (r.get("value") or [])]
        bals = [b for b in bals if b > 0.05]
        same_sol = 0
        for b in bals:
            same_sol = max(same_sol, sum(1 for x in bals if abs(x - b) <= 0.03 * b))
        f["same_sol"] = same_sol
        if same_sol >= 4:
            fails.append(f"{same_sol} top holders have the same SOL balance")
    # 3) same funder = Setuh's bubble-map cluster (several top wallets got their first SOL from one wallet)
    funders = {}
    for o, sig in list((info.get("first_sig") or {}).items())[:10]:
        tx = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 0}])
        time.sleep(0.25)
        if tx:
            fd = tx["transaction"]["message"]["accountKeys"][0]
            if fd != o:
                funders.setdefault(fd, []).append(o)
    same_funder = 0
    for fd, ws in funders.items():
        if len(ws) >= 3:
            busy = len(rpc("getSignaturesForAddress", [fd, {"limit": 1000}]) or [])
            if busy < 1000:  # a busy wallet (1000+ txs) is usually an exchange paying out many people
                same_funder = max(same_funder, len(ws))
    f["same_funder"] = same_funder
    if same_funder >= 3:
        fails.append(f"{same_funder} top holders funded by the same wallet (cluster)")
    # 4) the owner's tracked Kolscan wallets in the coin (Day 3: 2-3+ tracked wallets = skip)
    kols = sorted({KOL[w] for w in set(info.get("owners", [])) | set(info.get("early_buyers", [])) if w in KOL})
    f["kols"] = kols
    if len(kols) >= 3:
        fails.append(f"{len(kols)} tracked KOL wallets in it ({', '.join(kols[:3])})")
    # 5) DEX paid at a low market cap (Everything guide: paid at $15-30k = someone holds a lot)
    o = get(f"https://api.dexscreener.com/orders/v1/solana/{c['ca']}") or {}
    paid = [x for x in o.get("orders") or [] if x.get("type") == "tokenProfile" and x.get("status") == "approved"]
    f["dex_paid"] = bool(paid)
    if paid:
        launch_ts = time.time() - float(c.get("age") or 0) * 60
        paid_after = (paid[0].get("paymentTimestamp", 0) / 1000 - launch_ts) / 60
        f["dex_paid_after_min"] = round(paid_after, 1)
        DEX_PAID_HISTORY.setdefault(c["ca"], c["mc"])
        if DEX_PAID_HISTORY[c["ca"]] < 30_000 or (c.get("age") and paid_after < 10):
            fails.append("DEX paid early / at a low market cap")
    # 6) ticker already ran before = not OG (Day 3 / Full Course)
    sym = (c.get("name") or "").strip()
    reruns = 0
    if sym:
        d = get(f"https://api.dexscreener.com/latest/dex/search?q={urllib.parse.quote(sym)}") or {}
        for p in d.get("pairs") or []:
            if (p.get("chainId") == "solana" and p["baseToken"]["symbol"].lower() == sym.lower()
                    and p["baseToken"]["address"] != c["ca"] and float(p.get("fdv") or 0) >= 50_000
                    and (p.get("pairCreatedAt") or 0) / 1000 < time.time() - 7200):
                reruns += 1
    f["reruns"] = reruns
    if reruns >= 2:
        fails.append(f"ticker already ran {reruns}x before (not OG)")
    # 7) has X / community / website links (Setuh trades community coins) - recorded, not a fail
    t = get(f"https://api.dexscreener.com/tokens/v1/solana/{c['ca']}") or []
    inf = (t[0] if t else {}).get("info") or {}
    f["socials"] = len(inf.get("socials") or []) + len(inf.get("websites") or [])
    return f, fails


def toast(title, text, url):
    xml = (f'<toast launch="{url}" activationType="protocol"><visual><binding template="ToastGeneric">'
           f'<text>{title}</text><text>{text}</text></binding></visual>'
           f'<audio src="ms-winsoundevent:Notification.Looping.Alarm2"/></toast>').replace("'", "")
    ps = ("[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null;"
          "[Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null;"
          "$d = New-Object Windows.Data.Xml.Dom.XmlDocument; $d.LoadXml('" + xml + "');"
          "[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("
          "'{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\\WindowsPowerShell\\v1.0\\powershell.exe')"
          ".Show([Windows.UI.Notifications.ToastNotification]::new($d))")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, timeout=30)


def fmt(x):
    return f"${x/1e6:.2f}M" if x >= 1e6 else f"${x/1e3:.1f}k"


def after(a):
    out = []
    for label in ("15m", "1h", "4h", "24h"):
        v = (a.get("after") or {}).get(label)
        out.append(f"{v / a['mc'] - 1:+.0%}" if v else "…")
    return " / ".join(out)


def write_note(state):
    alerts = state["alerts"]
    stats = state["stats"]
    lines = ["---", "tags: [memecoin, scanner, paper]", f"updated: {now():%Y-%m-%d %H:%M} UTC", "---",
             "# Scanner Alerts (paper: nothing is bought)", "",
             "Coins that passed every automatic check. **An alert is not a buy signal.** Open the coin in Terminal and check what the "
             "scanner can't see: **Bundles %**, reused image count, \"Bundler\" tags in the live trades, and the community/narrative "
             "([[Memecoin Research Template]]). Then write a plan with a −20% stop *before* any (paper) entry.", "",
             f"Last scan: **{now():%Y-%m-%d %H:%M} UTC** · checked so far: {stats['checked']} coins · passed: {len(alerts)}", "",
             "| Time (UTC) | Coin | Stage | MC | Holders | Dev | Biggest holder | Top 10 | Insiders | Launch check | Funding check | After 15m / 1h / 4h / 24h | Open |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in reversed(alerts):
        lines.append(f"| {a['t']} | {a['name']} | {a['stage']} | {fmt(a['mc'])} | {a['holders']} | {a['dev']:.1f}% | {a['biggest']:.1f}% | "
                     f"{a['top10']:.0f}% | {a['insiders']:.0f}% | {a.get('launch','–')} | "
                     f"cluster {a['cluster']}, fresh {a['fresh']}/{a['checked']} | {after(a)} | [Terminal](https://trade.padre.gg/trade/solana/{a['ca']}) |")
    if not alerts:
        lines.append("| – | nothing has passed yet | | | | | | | | | | | |")
    lines += ["", "## Why coins failed (all scans so far)", "", "| Reason | Coins |", "|---|---|"]
    for reason, n in sorted(stats["reasons"].items(), key=lambda x: -x[1])[:15]:
        lines.append(f"| {reason} | {n} |")
    lines += ["", "Passed coins are also followed in [[Coin Tracker]]. Script: `05 Bot/memecoin_bt/scanner.py`.",
              "", "Back to [[Memecoin Home]]", ""]
    with open(NOTE, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


def reason_key(r):
    import re
    return re.sub(r"[\d.]+", "N", r)


# Soft flags = warning signs that cost points but don't block a coin on their own (today's data: WIC +68% and
# ANIMAL +20% both had a "serial launcher" dev). Everything else is a HARD flag (bundles, insiders, rugs).
SOFT = ("serial launcher", "serial dev", "ticker already ran", "DEX paid", "same SOL balance", "tracked KOL wallets",
        "bundle not checked (too many trades)", "Creator history of rugged tokens")


def is_soft(f):
    if f.startswith("a holder has ") and f.endswith("%"):
        try:
            return float(f[13:-1]) <= 8
        except ValueError:
            return False
    return any(k in f for k in SOFT) or (f.startswith("only ") and f.endswith(" holders"))


def pump_socials(ca):
    """The links the dev put in the coin's pump.fun metadata (X / Telegram / website). Free: the metadata link is
    on Solana (or seen live at the launch), the file itself on pump.fun's public IPFS gateway. Recorded for learning."""
    import base64
    uri = live.uri_for(ca)
    if not uri:
        r = rpc("getAccountInfo", [ca, {"encoding": "jsonParsed"}], tries=2) or {}
        try:
            for ext in r["value"]["data"]["parsed"]["info"].get("extensions") or []:
                if ext["extension"] == "tokenMetadata":
                    uri = ext["state"]["uri"]
        except Exception:
            pass
    if not uri:  # older coins: Metaplex metadata account
        r = rpc("getAccountInfo", [live.metadata_pda(ca), {"encoding": "base64"}], tries=2) or {}
        try:
            uri = live.metaplex_uri(base64.b64decode(r["value"]["data"][0]))
        except Exception:
            return {}
    url = "https://gateway.pinata.cloud/ipfs/" + uri.split("/ipfs/", 1)[1] if "/ipfs/" in uri else uri
    m = None
    for k in range(2 if url.startswith("https://") else 0):
        throttle(url)
        try:  # honest client name (no browser User-Agent)
            req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "memecoin-scanner/1.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                m = json.load(r)
            break
        except Exception:
            time.sleep(3)
    if not isinstance(m, dict):
        return {}
    x = str(m.get("twitter") or "")
    return {"x_link": bool(x), "tg_link": bool(m.get("telegram")), "web_link": bool(m.get("website")),
            "x_kind": "" if not x else "community" if "/communities/" in x else "post" if "/status/" in x else "profile"}


def check_coin(c, PAPER):
    t0 = time.time()
    r = _check_coin(c, PAPER)
    if not r.get("skip"):
        try:
            r["feats"] = {**(r.get("feats") or {}), **pump_socials(c["ca"])}
        except Exception as e:
            print("socials error", repr(e), flush=True)
    r["secs"] = round(time.time() - t0)
    return r


def _check_coin(c, PAPER):
    """All checks for one coin (runs in a worker thread; touches no shared state except API limits).
    Order = cheapest / most common fails first, so GeckoTerminal (the scarcest free API) is used only when needed."""
    info, fails = rug_checks(c)  # RugCheck, or Solana directly when RugCheck has no data yet
    if info is None:  # RugCheck has no report yet (brand-new coin, < 20 holders) and Solana RPC blocks the fallback
        return {"c": c, "skip": True, "why": "no RugCheck data yet"}
    if any(not is_soft(f) for f in fails):  # HARD fail on holders / insiders / authorities: skip GeckoTerminal
        return {"c": c, "info": info, "fails": fails, "rug_ok": False, "deep": [], "feats": {}}
    p_info, p_fails = price_check(c)
    if p_fails == ["no live price yet"]:
        return {"c": c, "skip": True, "why": "no live price yet"}
    if p_info.get("live_mc"):
        c["mc"] = p_info["live_mc"]
    # For alerts a coin that already dumped fails. For paper trading a 35-80% pullback IS the setup,
    # so those still count as safe candidates (a -90%+ rug like COALMAS does not).
    dd = 1 - p_info["live_mc"] / p_info["high_15m"] if p_info.get("high_15m") else 0
    paper_dip = PAPER and p_fails and all(f.startswith("already dumped") for f in p_fails) and dd <= 0.80
    if p_fails and not paper_dip:
        return {"c": c, "info": info, "fails": p_fails, "rug_ok": False, "deep": [], "feats": {}}
    deep, feats = list(fails), {}  # soft flags from RugCheck (few holders, serial dev) carry on
    f_info, f_fails = funding_check(info["owners"])  # deep checks, cheapest first; stop at the first HARD flag
    info.update(f_info)
    deep += f_fails
    if not any(not is_soft(x) for x in deep):
        feats, s_fails = setuh_checks(c, info)
        deep += s_fails
    if not any(not is_soft(x) for x in deep):
        l_info, l_fails = launch_check(c["ca"], c["mc"])
        info.update(l_info)
        deep += l_fails
    if not any(not is_soft(x) for x in deep):
        # Toffee 2026-11-30: price check at $5.0k, deep checks took 4 min, real price at the buy was $3.3k
        # (-66% from its high). The paper trade "bought" at $5.0k and was stopped out at once.
        mc_start = c["mc"]
        fresh = ds_mc([c["ca"]]).get(c["ca"])
        if fresh:
            c["mc"] = fresh
            info["mc_at_start"] = mc_start
            if fresh < mc_start * 0.8:
                deep.append(f"fell {1 - fresh / mc_start:.0%} while being checked")
            hi = p_info.get("high_15m") or 0
            if hi and fresh < hi * (1 - RULES["dumped_max_pct"] / 100) and not p_fails:
                deep.append(f"already dumped {1 - fresh / hi:.0%} from its high in the last 15 min")
    fails = (p_fails if paper_dip else []) + deep
    hard = [x for x in fails if not is_soft(x)]
    soft = [x for x in fails if is_soft(x)]
    return {"c": c, "info": info, "fails": fails, "rug_ok": True, "deep": deep, "feats": feats,
            "hard": hard, "soft": soft}


LEARN_NOTE = os.path.join(HERE, "LEARN.md") if CLOUD else os.path.join(os.path.dirname(NOTE), "Scanner Learning.md")


def record_coin(state, c, info, feats, fails, rug_ok):
    """Remember every checked coin with its check results, so we can later see which checks predicted a rug."""
    coins = state.setdefault("coins", {})
    if c["ca"] in coins:
        return
    keep = {k: info.get(k) for k in ("dev", "top10", "biggest", "insiders", "holders", "cluster", "fresh",
                                      "bundle_wallets", "early_pct", "dev_txs") if info.get(k) is not None}
    coins[c["ca"]] = {"name": c["name"], "ts": time.time(), "mc": c["mc"], "stage": c["stage"], "rug_ok": rug_ok,
                      "fails": [reason_key(f) for f in fails], **keep, **feats, "after": {}}


def track_outcomes(state, budget=None):
    """What EVERY checked coin did 15 min / 1 h / 4 h after we checked it (DexScreener, 30 coins per call).
    Before 2026-11-30 this used 3 GeckoTerminal calls per cycle, so most coins missed their window."""
    coins = state.get("coins", {})
    for ca in [k for k, v in coins.items() if time.time() - v["ts"] > 3 * 86400]:
        del coins[ca]
    due = []
    for ca, v in coins.items():
        for label, mins in (("15m", 15), ("1h", 60), ("4h", 240)):
            if label in v["after"] or time.time() - v["ts"] < mins * 60:
                continue
            if time.time() - v["ts"] > mins * 60 + 5400:
                v["after"][label] = None  # missed the window
                continue
            due.append((ca, label))
            break
    mcs = ds_mc([ca for ca, _ in due]) if due else {}
    for ca, label in due:
        coins[ca]["after"][label] = mcs.get(ca)


def write_learn(state):
    """Which checks actually predicted a rug? Rug = market cap 1 h after the check is < 30% of the check MC."""
    rows = [v for v in state.get("coins", {}).values() if v["after"].get("1h") is not None]
    for v in rows:
        r = v["after"]["1h"] / v["mc"] if v["mc"] else 1
        v["_rug"] = r < 0.30
        v["_up"] = r > 1.20
    L = ["# Scanner learning: which checks predict a rug?", "",
         f"Updated {now():%Y-%m-%d %H:%M} UTC · coins with a 1-hour result: **{len(rows)}** · "
         "rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h", ""]
    if rows:
        n_rug = sum(v["_rug"] for v in rows)
        L.append(f"Overall: **{n_rug}/{len(rows)} rugged ({n_rug / len(rows):.0%})**, {sum(v['_up'] for v in rows)} went up > 20%.")
        clean = [v for v in rows if not v["fails"]]
        if clean:
            L.append(f"Coins that passed **every** check: {len(clean)}, rugged {sum(v['_rug'] for v in clean)}, "
                     f"up > 20%: {sum(v['_up'] for v in clean)}.")
        L += ["", "| Failed check | Coins | Rugged | Up > 20% |", "|---|---|---|---|"]
        reasons = {}
        for v in rows:
            for f in set(v["fails"]):
                reasons.setdefault(f, []).append(v)
        for f, vs in sorted(reasons.items(), key=lambda kv: -len(kv[1])):
            L.append(f"| {f} | {len(vs)} | {sum(x['_rug'] for x in vs)} ({sum(x['_rug'] for x in vs) / len(vs):.0%}) | "
                     f"{sum(x['_up'] for x in vs)} |")
        L += ["", "A check is useful when coins that FAIL it rug much more often than coins that pass everything."]
    with open(LEARN_NOTE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L) + "\n")


def main():
    os.makedirs(os.path.dirname(SEEN), exist_ok=True)
    load_watch()
    state = json.load(open(SEEN, encoding="utf-8")) if os.path.exists(SEEN) else \
        {"checked_at": {}, "alerts": [], "stats": {"checked": 0, "reasons": {}}}
    end = time.time() + HOURS * 3600
    PAPER = os.environ.get("PAPER") == "1"
    pstate = paper.load() if PAPER else None
    last_p = [0.0]
    LIVE[0] = os.environ.get("LIVE", "1") == "1" and live.start()
    OBSERVE.update({k: {**v, "rx": 0.0} for k, v in (state.get("observe") or {}).items() if time.time() - v["t"] < 3600})
    if LIVE[0]:
        newborn.load()
        newborn.start()
    print(f"{now():%H:%M:%S} live feed: {'on' if LIVE[0] else 'off (pip install websockets)'}", flush=True)
    last_live = [0.0]

    def live_step():
        """Follow open paper trades first, then every coin checked in the last 60 min (newest first); paper exits run
        on every live trade (~2-10 s behind the chain) instead of 1-min candles every 150 s."""
        if not LIVE[0] or time.time() - last_live[0] < 2:
            return
        last_live[0] = time.time()
        try:
            obs = [ca for ca, o in sorted(OBSERVE.items(), key=lambda kv: -kv[1]["t"]) if time.time() - o["t"] < 3600]
            live.want((paper.live_mints(pstate) if PAPER else []) + obs)
            if PAPER and paper.live_step(pstate, live.trades_since, SOL_USD[0], notify):
                paper.save(pstate)
        except Exception as e:
            print("live paper error", repr(e), flush=True)

    def pstep(force=False):
        """Manage paper trades every ~75 s, also in the middle of a long scan cycle."""
        if not PAPER or (not force and time.time() - last_p[0] < 150):  # stops replay every 1-min candle, so 150 s loses nothing
            return
        last_p[0] = time.time()
        try:
            paper.step(pstate, get, notify, fmt, between=live_step)
        except Exception as e:
            print("paper error", repr(e), flush=True)
        paper.save(pstate)
        paper.write_note(pstate, fmt)
        print(f"{now():%H:%M:%S} paper: " + " | ".join(
            f"{n} {a['cash_sol'] or 0:.3f} SOL cash, {len(a['open'])} open, {len(a['closed'])} closed"
            for n, a in pstate["accounts"].items()) + f" | watching {len(pstate['watch'])}", flush=True)
    def handle(r):
        """Process one finished coin check (main thread only: touches state, paper, notifications)."""
        c = r["c"]
        rpc_busy = [x for x in r.get("hard") or [] if x.startswith("bundle check could not run")]
        if r.get("skip") or r["fails"] == ["no RugCheck report"] or (rpc_busy and rpc_busy == r.get("hard")):
            why = r.get("why") or ("no live price yet" if r.get("skip") and "info" not in r else (
                "no holder data yet" if r.get("skip") or r["fails"] == ["no RugCheck report"] else "bundle check RPC busy"))
            skips[why] = skips.get(why, 0) + 1
            state["checked_at"][c["ca"]] = time.time() - 480  # data not ready yet: try again in ~2 min
            return
        info, fails, rug_ok, deep, feats = r["info"], r["fails"], r["rug_ok"], r["deep"], r["feats"]
        hard = r.get("hard", [x for x in fails if not is_soft(x)])
        soft = r.get("soft", [x for x in fails if is_soft(x)])
        c["in_meta"] = meta_words_for(c)
        c["attn"], c["attn_first"] = trends.match(TRENDS, c["ca"], c.get("name") or "", c.get("fullname") or "")
        feats = {**feats, "in_meta": bool(c["in_meta"]), "soft_n": len(soft), "attn": c["attn"],
                 "attn_first": c["attn_first"]}
        # "good enough" tier: no hard flag and at most 1 soft flag
        tier_fails = hard + (soft if len(soft) > 1 else [])
        # migrated coins go to the paper bot even when checks fail: accounts H/I test them (grid search 2026-12-01)
        if PAPER and (rug_ok or c["stage"].startswith("migrated") or paper.ALL_COINS):
            pc = {**c, "x_kind": feats.get("x_kind", "")}  # account J: own X profile in the metadata
            if not (info or {}).get("mc_at_start"):
                fresh = ds_mc([c["ca"]]).get(c["ca"])
                if fresh:
                    pc = {**pc, "mc": fresh}
            paper.add_candidate(pstate, pc, info, tier_fails if rug_ok else fails, notify, fmt, hard_fails=hard,
                                rug_ok=rug_ok)
        record_coin(state, c, info or {}, feats, fails, rug_ok)
        OBSERVE.setdefault(c["ca"], {"t": time.time(), "rx": 0.0,
                                     "pools": [a for d, a in c.get("pools") or [] if d == "pumpswap" and a]})
        counter[0] += 1
        state["stats"]["checked"] += 1
        for fr in fails:
            k = reason_key(fr)
            state["stats"]["reasons"][k] = state["stats"]["reasons"].get(k, 0) + 1
        print(f"{now():%H:%M:%S} {c['name'][:18]:18s} {c['stage']:13s} {fmt(c['mc']):>8s} {r.get('secs', '?'):>4}s -> "
              f"{('PASS' + (' (1 soft: ' + soft[0] + ')' if soft else '')) if rug_ok and not tier_fails else 'fail: ' + '; '.join(fails[:3])}"
              f"{' META ' + ','.join(c['in_meta']) if c['in_meta'] else ''}", flush=True)
        feed = state.setdefault("feed", [])
        feed.append({"ts": time.time(), "ca": c["ca"], "name": c["name"], "stage": c["stage"], "mc": c["mc"],
                     "secs": r.get("secs"),
                     "verdict": "pass" if rug_ok and not tier_fails else "fail",
                     "hard": hard[:3], "soft": soft[:3], "meta": c["in_meta"][:3]})
        del feed[:-150]
        if rug_ok and not tier_fails:
            a = {**{k: v for k, v in info.items() if k not in ("owners", "first_sig", "early_buyers", "holder_pcts")},
                 **c, "t": f"{now():%m-%d %H:%M}", "ts": time.time(), "soft": soft}
            state["alerts"].append(a)
            notify(f"Coin passed: {c['name']} ({fmt(c['mc'])}){' META' if c['in_meta'] else ''}",
                   f"{c['stage']} - no bundle/rug flags"
                   + (f", 1 warning: {soft[0]}" if soft else "")
                   + (f", meta: {', '.join(c['in_meta'][:3])}" if c["in_meta"] else "")
                   + f". {info.get('launch', '')}. Click to open in Terminal and check the community.",
                   f"https://trade.padre.gg/trade/solana/{c['ca']}")

    def record_ticks():
        """Every trade (with its wallet) of every followed coin -> ticks/<ca>.jsonl, one row per trade:
        [chain ts, market cap in SOL, SOL amount, buy 1/0, wallet, dex, pool]. Honest data for backtests (1-min candles
        missed the rug wicks) and for finding wallets that buy early into coins that run."""
        if not LIVE[0]:
            return
        os.makedirs(TICKS_DIR, exist_ok=True)
        with open(os.path.join(TICKS_DIR, "_sol_usd.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(json.dumps([round(time.time()), round(SOL_USD[0], 3)]) + "\n")
        for ca, o in list(OBSERVE.items()):
            evs = live.trades_after_rx(ca, o["rx"])
            if evs:
                o["rx"] = evs[-1]["rx"]
                rows = [[e["ts"], round(e["mc_sol"], 4), round(e["sol"], 4), int(e["buy"]), e["user"], e["dex"], e["pool"]]
                        for e in evs if (e["dex"] == "pump-fun" or not o["pools"] or e["pool"] in o["pools"])
                        # nothing from before the check: the newborn study may have followed the coin since birth, and
                        # entering there = buying coins because they pumped LATER (fake +75% per trade, 2026-12-17)
                        and e["ts"] >= o["t"] - 1]
                if rows:
                    with open(os.path.join(TICKS_DIR, f"{ca}.jsonl"), "a", encoding="utf-8") as fh:
                        fh.write("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows))
            if time.time() - o["t"] > 3900:
                del OBSERVE[ca]
        state["observe"] = OBSERVE

    def save_all(final=False):
        record_ticks()
        if LIVE[0]:
            try:
                newborn.save(final)
            except Exception as e:
                print("newborn save error", repr(e), flush=True)
        try:
            write_dashboard(state, pstate if PAPER else None)
        except Exception as e:
            print("dashboard error", repr(e), flush=True)
        state["checked_at"] = {k: v for k, v in state["checked_at"].items() if time.time() - v < 86400}
        json.dump(state, open(SEEN, "w", encoding="utf-8"), ensure_ascii=False)
        save_watch()
        write_note(state)

    # A non-stop pipeline: new coins are looked for every CYCLE seconds while WORKERS threads check coins;
    # each result is handled the moment it is ready, so one slow coin never holds up the others.
    ex = ThreadPoolExecutor(max_workers=WORKERS)
    in_flight, counter, next_find, queue, skips = {}, [0], 0.0, [], {}

    def top_up():
        """Give free workers the next coins right away (most checks end in 1-2 s on a hard flag)."""
        while queue and len(in_flight) < WORKERS * 2:
            c = queue.pop(0)
            if c["ca"] in in_flight.values() or time.time() - state["checked_at"].get(c["ca"], 0) < 600:
                continue
            state["checked_at"][c["ca"]] = time.time()
            in_flight[ex.submit(check_coin, c, PAPER)] = c["ca"]
    while time.time() < end:
        if time.time() >= next_find:
            next_find = time.time() + CYCLE
            try:
                cands = candidates()
            except Exception as e:
                print("candidates error", e, flush=True)
                cands = []
            alerted = {a["ca"] for a in state["alerts"]}
            busy = set(in_flight.values())
            todo = sorted([c for c in cands if c["ca"] not in alerted and c["ca"] not in busy
                           and time.time() - state["checked_at"].get(c["ca"], 0) >= 600],
                          key=lambda c: (not c.get("fresh_mig"), (c.get("age") or 0) < 5, c.get("age") or 0))
            # just-migrated coins first, then 5+ min old ones (data ready)
            queue[:] = todo
            top_up()
            followups(state)
            track_outcomes(state)
            write_learn(state)
            save_all()
            print(f"{now():%H:%M:%S} cycle: {len(cands)} in range, {len(in_flight)} being checked, "
                  f"{counter[0]} checked this run, {len(state['alerts'])} alerts total", flush=True)
            print(f"{now():%H:%M:%S} api: {api_report()}", flush=True)
            if LIVE[0]:
                print(f"{now():%H:%M:%S} live: {live.status()} | SOL ${SOL_USD[0]:.0f} | migrated (live) {len(MIGRATED)}",
                      flush=True)
                print(f"{now():%H:%M:%S} newborn: {newborn.status()}", flush=True)
            if skips:
                print(f"{now():%H:%M:%S} not ready yet (retry in 2 min): " + ", ".join(f"{k} x{n}" for k, n in skips.items()), flush=True)
                skips.clear()
        if LIVE[0] and live.MIGRATIONS and time.time() < next_find - 20:
            next_find = time.time() + 20  # a coin just migrated: look it up soon (DexScreener needs a moment)
        if in_flight:
            done, _ = wait(list(in_flight), timeout=2 if LIVE[0] else 10)
            for fu in done:
                in_flight.pop(fu, None)
                try:
                    handle(fu.result())
                except Exception as e:
                    print("check error", repr(e), flush=True)
            top_up()
        else:
            time.sleep(2 if LIVE[0] else 5)
        live_step()
        pstep()
    ex.shutdown(wait=False, cancel_futures=True)
    pstep(force=True)
    save_all(final=True)
    print(f"{now():%H:%M:%S} run done: {counter[0]} coins checked", flush=True)
    # Don't wait for still-running coin checks (a launch trace can take minutes): everything is saved already,
    # so exit now and let the next run start on time.
    os._exit(0)

if __name__ == "__main__":
    main()
