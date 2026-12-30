"""How long people watch our videos (YouTube Analytics, about two days behind). These numbers are the owner's, and this
repository and its logs are public, so they are printed encrypted for the certificate in READER (base64)."""
import base64, datetime as dt, json, os, pathlib, subprocess, urllib.parse
import queue_state as q, upload as u

AUTH = {"Authorization": "Bearer " + u.token()}
today = dt.date.today()


def report(**p):
    p = dict(ids="channel==MINE", startDate="2026-12-20", endDate=str(today), **p)
    try: return json.loads(u.call("GET", "https://youtubeanalytics.googleapis.com/v2/reports?" + urllib.parse.urlencode(p), headers=AUTH)[2]).get("rows", [])
    except RuntimeError as e: return "ERROR " + " ".join(str(e).split())[:500]


names = {v["id"]: k for k, v in q.state().items() if v.get("id")}
out = {"names": names, "days": report(metrics="views,estimatedMinutesWatched,subscribersGained", dimensions="day"),
       "videos": report(metrics="views,engagedViews,averageViewDuration,averageViewPercentage,likes,shares,subscribersGained", dimensions="video", sort="-views", maxResults=200),
       "sources": report(metrics="views", dimensions="insightTrafficSourceType", sort="-views"), "countries": report(metrics="views", dimensions="country", sort="-views", maxResults=15)}
if isinstance(out["videos"], list):
    out["curves"] = {names.get(r[0], r[0]): report(metrics="audienceWatchRatio", dimensions="elapsedVideoTimeRatio", filters="video==" + r[0]) for r in out["videos"][:25]}
print("answered:", {k: (v[:200] if isinstance(v, str) else len(v)) for k, v in out.items()})
pathlib.Path("r.crt").write_bytes(base64.b64decode(os.environ["READER"]))
print("SEALED", base64.b64encode(subprocess.run(["openssl", "cms", "-encrypt", "-aes256", "-binary", "-outform", "DER", "r.crt"], input=json.dumps(out).encode(), capture_output=True, check=True).stdout).decode())
