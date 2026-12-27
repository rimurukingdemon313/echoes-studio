"""What do short animations that reach many people have in common? Reads public numbers only and keeps nothing in the
repository: the result is a one-day artifact. Looks for outliers, shorts with far more views than their channel has subscribers."""
import datetime as dt, json, pathlib, re, sys, urllib.parse
import upload as u

QUERIES = (__import__("os").environ.get("QUERIES") or "").split(";") if __import__("os").environ.get("QUERIES") else ["paper animation funny", "paper cut out animation story", "stop motion animation funny", "funny animated short story", "2d animation comedy",
           "animated history funny", "weird history animation", "history facts animated", "napoleon animation funny", "cat animation funny story",
           "cartoon cat short", "storytime animation funny", "stickman animation story", "animated food characters funny", "animated objects talking funny",
           "ghost animation cute", "animated what if story", "wholesome animation short", "dinosaur animation funny", "war history animation short"]


def get(path, **p):
    return json.loads(u.call("GET", "https://www.googleapis.com/youtube/v3/" + path + "?" + urllib.parse.urlencode(p), headers=AUTH)[2])


def secs(iso):
    h, m, s = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso).groups(); return int(h or 0) * 3600 + int(m or 0) * 60 + int(s or 0)


AUTH = {"Authorization": "Bearer " + u.token()}
since = lambda d: (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=d)).strftime("%Y-%m-%dT00:00:00Z")
found = {}
for query in QUERIES:
    for days in ((60,) if __import__("os").environ.get("QUERIES") else (90, 400)):
        try: r = get("search", part="id", q=query, type="video", videoDuration="short", order="viewCount", maxResults=50, publishedAfter=since(days), relevanceLanguage="en")
        except RuntimeError as e: print("search stopped:", str(e)[:200]); break
        for i in r["items"]: found.setdefault(i["id"]["videoId"], set()).add(query)
ids, vids = list(found), []
for i in range(0, len(ids), 50): vids += get("videos", part="snippet,contentDetails,statistics", id=",".join(ids[i:i + 50]))["items"]
chan = {}
cs = sorted({v["snippet"]["channelId"] for v in vids})
for i in range(0, len(cs), 50):
    for c in get("channels", part="statistics,snippet", id=",".join(cs[i:i + 50]))["items"]: chan[c["id"]] = c
rows = []
for v in vids:
    s, st, c = v["snippet"], v["statistics"], chan.get(v["snippet"]["channelId"], {}).get("statistics", {})
    rows.append(dict(id=v["id"], title=s["title"], sec=secs(v["contentDetails"]["duration"]), views=int(st.get("viewCount", 0)), likes=int(st.get("likeCount", 0)), comments=int(st.get("commentCount", 0)),
                     at=s["publishedAt"], category=s.get("categoryId"), tags=len(s.get("tags", [])), channel=s["channelTitle"], subs=int(c.get("subscriberCount", 0)), videos=int(c.get("videoCount", 0)), lang=s.get("defaultAudioLanguage"), description=s["description"][:300], q=sorted(found[v["id"]])))
rows.sort(key=lambda r: -r["views"])
# what people say under the ones a small channel managed to make big
small = [r for r in rows if r["views"] > 500_000 and r["views"] > 5 * r["subs"] and r["sec"] <= 180][:60]
for r in small:
    try: r["said"] = [c["snippet"]["topLevelComment"]["snippet"]["textOriginal"][:200] for c in get("commentThreads", part="snippet", videoId=r["id"], order="relevance", maxResults=12, textFormat="plainText")["items"]]
    except RuntimeError: pass
out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True)
(out / "learn.json").write_text(json.dumps(rows, ensure_ascii=False))
print(len(rows), "shorts,", sum(r["views"] > 1e6 for r in rows), "over a million,", len(small), "outliers")
# may this login also see how long people watch our own videos? Only the answer yes or no is printed
try:
    u.call("GET", "https://youtubeanalytics.googleapis.com/v2/reports?" + urllib.parse.urlencode(dict(ids="channel==MINE", startDate="2026-12-20", endDate="2026-12-27", metrics="averageViewPercentage", dimensions="video", maxResults=5, sort="-averageViewPercentage")), headers=AUTH); print("analytics: yes")
except RuntimeError as e: print("analytics: no,", re.sub(r"\s+", " ", str(e))[:260])
