"""Outside attention: what people search and read about right now, from free public feeds (no login, honest UA).

Idea (Orangie's course, 2026-12-14): a memecoin is attention with a price. Coins named after something that is getting
attention OUTSIDE crypto, and the first coin for it, might do better than the rest. Paper / lab test only.

Sources: Google Trends daily-trending RSS (US, GB, CA, AU) and Wikipedia's most-read English articles (yesterday).
Reddit was tried: it answers 403 to scripts, so it is not used.

State: state/trends.json = {"fetched": ts, "terms": {term: {"src": "gt"|"wiki", "first": ts, "last": ts}},
"claimed": {word: [mint, ts]}}. A term is kept while it was seen in the last 48 h.
"""
import json, os, re, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "state", "trends.json")
UA = {"User-Agent": "memecoin-scanner/1.0"}
KEEP = 48 * 3600
EVERY = 1800
GEOS = ("US", "GB", "CA", "AU")
# words too common to mean "this coin is about that trend"
COMMON = set("""
that this with from what when where which while will have been were they them their there these those about after
before again also back best better bigger big black blue body book boys call city cold come cool could daily dark
dead death deaths dream earth easy even ever every face fall family fast feel fire first food free friday from full
fund funny game games girl girls give going gold good great green guys happy hard have head heart help here high
holiday home hope hour house just keep kids kill killing king know land last late left life light like line list
little live long look lord lost love made make making mama many mark market match meme memes mind moon more most
mother move movie music name news next nice night none ohio only open over papa party people pepe play player
plus point power pray present prime pump queen real ready rich right road rock rocket room rule rules safe sale
same says school season series shit show side sign since small snow some soon space star start state still stock
stop story street summer super sure take talk team test than that thing think time today told tomorrow tonight
trade trading trend true turn under until upon very wait walk want watch water week weekend weather well were
what when white wife wild will win winner winter with without woman women word work world year years yesterday
young your christmas xmas santa thanksgiving halloween easter monday tuesday wednesday thursday saturday sunday
january february march april june july august september october november december official coin token solana
united states america american national county news update updates election president league championship
""".split())


def _get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20).read().decode("utf-8", "replace")


def words(text):
    return {w for w in re.findall(r"[a-z]{4,}", (text or "").lower()) if w not in COMMON}


def load():
    try:
        return json.load(open(FILE, encoding="utf-8"))
    except (OSError, ValueError):
        return {"fetched": 0, "terms": {}, "claimed": {}}


def save(T):
    os.makedirs(os.path.dirname(FILE), exist_ok=True)
    json.dump(T, open(FILE, "w", encoding="utf-8"), separators=(",", ":"))


def fetch():
    """[(term, src)] right now. Each source fails on its own without stopping the others."""
    out = []
    for g in GEOS:
        try:
            xml = _get(f"https://trends.google.com/trending/rss?geo={g}")
            out += [(t.strip().lower(), "gt") for t in re.findall(r"<item>\s*<title>([^<]+)</title>", xml)]
        except Exception as e:  # noqa: BLE001
            print(f"trends: google {g} failed: {e}", flush=True)
    try:
        d = time.strftime("%Y/%m/%d", time.gmtime(time.time() - 86400))
        j = json.loads(_get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top/en.wikipedia/all-access/{d}"))
        for a in j["items"][0]["articles"][:80]:
            n = a["article"]
            if ":" in n or n == "Main_Page":
                continue
            out.append((re.sub(r"_\(.*\)", "", n).replace("_", " ").lower(), "wiki"))
    except Exception as e:  # noqa: BLE001
        print(f"trends: wikipedia failed: {e}", flush=True)
    return out


def update(T, force=False):
    now = time.time()
    if not force and now - T.get("fetched", 0) < EVERY:
        return T
    got = fetch()
    if got:
        T["fetched"] = now
    for term, src in got:
        t = T["terms"].setdefault(term, {"src": src, "first": now, "last": now})
        t["last"] = now
    T["terms"] = {k: v for k, v in T["terms"].items() if now - v["last"] < KEEP}
    T["claimed"] = {k: v for k, v in T.get("claimed", {}).items() if now - v[1] < KEEP}
    return T


def trend_words(T):
    w = set()
    for term in T["terms"]:
        w |= words(term)
    return w


def match(T, mint, name, fullname=""):
    """(matched words, first) for a coin being checked now. first = no other checked coin used that word in the
    last 48 h (the coin claims it). Only "first checked by us", not first launched: the scanner sees coins late."""
    hit = sorted(words(f"{fullname} {name}") & trend_words(T))
    first = False
    for w in hit:
        c = T["claimed"].get(w)
        if c is None:
            T["claimed"][w] = [mint, time.time()]
            first = True
        elif c[0] == mint:
            first = True
    return hit, first


if __name__ == "__main__":
    T = update(load(), force=True)
    print(len(T["terms"]), "terms;", len(trend_words(T)), "words")
    print(sorted(trend_words(T))[:80])
