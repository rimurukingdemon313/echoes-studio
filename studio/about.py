"""What a public video says about itself: title, description, length, views. IDS: ids with spaces between them."""
import json, os, urllib.parse
import upload as u
A = {"Authorization": "Bearer " + u.token()}
q = lambda p, **k: json.loads(u.call("GET", f"https://www.googleapis.com/youtube/v3/{p}?" + urllib.parse.urlencode(k), headers=A)[2]).get("items", [])
for v in q("videos", part="snippet,statistics,contentDetails", id=",".join(os.environ["IDS"].split())):
    s = v["snippet"]; print("VIDEO", json.dumps({"id": v["id"], "title": s["title"], "channel": s["channelTitle"], "at": s["publishedAt"], "language": s.get("defaultAudioLanguage"), "tags": s.get("tags"), "text": s["description"][:4000], "length": v["contentDetails"]["duration"], **v["statistics"]}, ensure_ascii=False))
    up = "UU" + s["channelId"][2:]; n = [i["contentDetails"]["videoId"] for i in q("playlistItems", part="contentDetails", playlistId=up, maxResults=50)]
    for w in sorted(q("videos", part="snippet,statistics,contentDetails", id=",".join(n)), key=lambda w: -int(w["statistics"].get("viewCount", 0)))[:14]: print("  ALSO", w["statistics"].get("viewCount"), w["contentDetails"]["duration"], w["snippet"]["title"])
