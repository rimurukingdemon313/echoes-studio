"""Prints what the shorts collected by learn.py have in common. python studio/learned.py learned/learn.json"""
import collections, json, re, statistics as st, sys

rows = [x for x in json.load(open(sys.argv[1])) if 3 < x["sec"] <= 180]
quart = lambda v: [round(z) for z in st.quantiles(v, n=4)] if len(v) > 3 else v
clean = lambda t: re.sub(r"#\w+", "", t).strip()
big, out = [x for x in rows if x["views"] > 1e6], [x for x in rows if x["views"] > 3e5 and x["views"] > 5 * x["subs"]]
for name, g in (("over a million", big), ("outliers", out)):
    print(f"== {name}: {len(g)}; seconds {quart([x['sec'] for x in g])}; title letters {quart([len(clean(x['title'])) for x in g])}; words {quart([len(clean(x['title']).split()) for x in g])}; "
          f"likes per 100 views {100 * st.median(x['likes'] / x['views'] for x in g):.2f}; hashtag in title {sum('#' in x['title'] for x in g) / len(g):.0%}; videos on channel {quart([x['videos'] for x in g])}")
print("== views by length")
for a, b in ((3, 12), (12, 20), (20, 30), (30, 45), (45, 60), (60, 180)):
    g = [x["views"] for x in rows if a <= x["sec"] < b]; print(f"{a}-{b}s: {len(g)} shorts, median {st.median(g) / 1e6 if g else 0:.2f}M")
CAT = {"1": "Film", "10": "Music", "20": "Gaming", "22": "People", "23": "Comedy", "24": "Entertainment", "27": "Education", "28": "Science"}
if any(x.get("category") for x in rows):
    print("== category: all / outliers", [collections.Counter(CAT.get(x.get("category"), x.get("category")) for x in g).most_common(8) for g in (rows, out)])
    print("== UTC hour of the outliers", sorted(collections.Counter(int(x["at"][11:13]) for x in out).items()))
    print("== median views by search", sorted(((round(st.median(x["views"] for x in rows if q in x["q"]) / 1e6, 2), sum(q in x["q"] for x in out), q) for q in {q for x in rows for q in x["q"]}), reverse=True))
print("== words in titles of outliers", collections.Counter(w for x in out for w in set(re.findall(r"[a-z']{3,}", clean(x["title"]).lower()))).most_common(60))
print("== hashtags", collections.Counter(h.lower() for x in out for h in set(re.findall(r"#\w+", x["title"] + " " + x["description"]))).most_common(30))
print("== channels with several over a million", [(c, n) for c, n in collections.Counter(x["channel"] for x in big).most_common(30) if n > 2])
print("== outliers, strongest first")
for x in sorted(out, key=lambda x: -x["views"] / (x["subs"] + 2000))[:90]:
    print(f"{x['views'] / 1e6:.1f}M | {x['subs'] // 1000}k subs {x['videos']} videos | {x['sec']}s | {x['at'][:10]} | {x['lang']} | {x['title'][:90]} | {x['channel'][:20]} | {x['q'][0]}")
print("== what people say")
for x in [x for x in rows if x.get("said") and x["lang"] in (None, "en", "en-US", "en-GB")][:28]: print("*", x["title"][:60], "||", " / ".join(re.sub(r"\s+", " ", s)[:85] for s in x["said"][:6]))
