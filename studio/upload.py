"""Upload a finished video to YouTube.

    python studio/upload.py check          is the channel connection alive?
    python studio/upload.py <out_dir>      upload video.mp4 + thumb.jpg
    python studio/upload.py thumbs         set thumbnails that were refused earlier

Secrets: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Setting: PRIVACY.
"""
import re, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import queue_state as q

API = "https://www.googleapis.com"
CHUNK = 16 * 1024 * 1024


FILM = "1"  # Film & Animation: what these are. Of 280 shorts that outran their channel only 4 were filed under Education

def call(method, url, body=None, headers=None, ok=(200, 201)):
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        text = e.read()
        if e.code in ok:
            return e.code, dict(e.headers), text
        raise RuntimeError(f"HTTP {e.code} from {urllib.parse.urlsplit(url).path}: {text[:600].decode(errors='replace')}") from None


def token():
    form = {"client_id": os.environ["YT_CLIENT_ID"].strip(), "client_secret": os.environ["YT_CLIENT_SECRET"].strip(),
            "refresh_token": os.environ["YT_REFRESH_TOKEN"].strip(), "grant_type": "refresh_token"}
    return json.loads(call("POST", "https://oauth2.googleapis.com/token", urllib.parse.urlencode(form).encode())[2])["access_token"]


def send(session, path, auth):
    """Resumable upload. After any failure, ask YouTube what it holds and continue from there."""
    size, sent, failures = path.stat().st_size, 0, 0
    with path.open("rb") as f:
        while True:
            f.seek(sent)
            data = f.read(CHUNK)
            try:
                rng = f"bytes {sent}-{sent + len(data) - 1}/{size}" if data else f"bytes */{size}"
                code, head, body = call("PUT", session, data, {**auth, "Content-Range": rng}, ok=(308,))
            except (RuntimeError, OSError) as exc:
                failures += 1
                if failures > 8:
                    raise
                print("upload interrupted, resuming:", exc)
                time.sleep(min(5 * 2 ** failures, 120))
                try:
                    code, head, body = call("PUT", session, b"", {**auth, "Content-Range": f"bytes */{size}"}, ok=(308,))
                except (RuntimeError, OSError):
                    continue
            if code != 308:
                return json.loads(body)
            head = {k.lower(): v for k, v in head.items()}
            sent = int(head["range"].split("-")[1]) + 1 if "range" in head else 0


def more():
    """Links to the newest public films, for the end of a film's description."""
    try: films = {e["slug"] for e in json.loads((q.HERE.parent / "my-film/films/queue.json").read_text()) if e["kind"] == "film"}
    except FileNotFoundError: return ""
    old = [v for k, v in q.state().items() if k in films and v.get("status") == "done" and v.get("privacy") == "public"][-4:]
    return "\n\nMore tiny paper wars:\n" + "\n".join(f"{v['title']}: https://youtu.be/{v['id']}" for v in reversed(old)) if old else ""


def local(e):
    """Titles in other languages for shorts without words, which anybody can follow. YouTube shows each viewer their own."""
    try: d = json.loads((q.HERE.parent / "my-film/films/titles.json").read_text())
    except FileNotFoundError: return {}
    tags = re.search(r"(\s#\w+)*$", e["title"]).group(); last = e["description"].strip().split("\n")[-1]
    return {l: {"title": t + tags, "description": "\n\n".join([*d["description"][l], *([d["egg"][l]] if e.get("egg") else []), *([last] if last.startswith("#") else [])])} for l, t in d["titles"].get(e["slug"], {}).items()}


def main(out):
    out = pathlib.Path(out)
    meta = json.loads((out / "meta.json").read_text())
    privacy = os.environ.get("PRIVACY") or "private"
    if privacy not in ("private", "unlisted", "public"):
        sys.exit("PRIVACY must be private, unlisted or public")
    auth = {"Authorization": "Bearer " + token()}
    body = json.dumps({
        "snippet": {"title": meta["title"], "description": meta["description"] + (more() if meta.get("kind") == "film" else ""), "tags": meta["tags"], "categoryId": meta.get("category", FILM if meta.get("kind") else "27"),
                    "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "license": "youtube"}, "localizations": local(meta)}).encode()
    video = out / "video.mp4"
    goes = q.slot() if privacy == "public" else None  # YouTube makes it public at that minute
    if goes:
        goes = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(goes))
        body = json.loads(body); body["status"].update(privacyStatus="private", publishAt=goes.replace("Z", ":00Z")); body = json.dumps(body).encode()
    try:
        head = call("POST", f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status,localizations", body,
                    {**auth, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4",
                     "X-Upload-Content-Length": str(video.stat().st_size)})[1]
    except RuntimeError as exc:  # refused at the door: nothing was sent, so it can go out later
        q.release(meta["slug"], str(exc))
        print(f"YouTube refused {meta['slug']}: {exc}")
        sys.exit(3 if "xceeded" in str(exc) or "HTTP 429" in str(exc) else 1)  # 3: enough for today, nothing is broken
    done = send({k.lower(): v for k, v in head.items()}["location"], video, auth)
    s = q.state()
    s[meta["slug"]] = {"status": "done", "id": done["id"], "privacy": "scheduled" if goes else done["status"]["privacyStatus"], "title": meta["title"],
                       "at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())}
    if goes: s[meta["slug"]]["goes"] = goes
    q.save(s)
    print("UPLOADED https://youtu.be/" + done["id"], "as", done["status"]["privacyStatus"], "public at", done["status"].get("publishAt"))
    if (out / "thumb.jpg").exists():
        set_thumb(meta["slug"], (out / "thumb.jpg").read_bytes(), auth)
    else:  # shorts have no custom thumbnail
        s[meta["slug"]]["thumb"] = None
        q.save(s)


def set_thumb(slug, jpeg, auth):
    """Needs a phone-verified channel. A refusal is recorded and retried by `thumbs` every day."""
    s = q.state()
    try:
        call("POST", f"{API}/upload/youtube/v3/thumbnails/set?videoId={s[slug]['id']}", jpeg, {**auth, "Content-Type": "image/jpeg"})
        s[slug]["thumb"] = True
        print("thumbnail set on", slug)
    except (RuntimeError, OSError) as exc:
        s[slug]["thumb"] = False
        print("::warning::thumbnail not set:", " ".join(str(exc).split())[:300])
    q.save(s)


def thumbs():
    """Report the channel's state and give every uploaded video that lacks one its thumbnail."""
    auth = {"Authorization": "Bearer " + token()}
    for c in json.loads(call("GET", f"{API}/youtube/v3/channels?part=snippet,status&mine=true", headers=auth)[2]).get("items", []):
        print("CHANNEL", c["snippet"]["title"], "| phone verified (long uploads):", c["status"].get("longUploadsStatus"))
    todo = [k for k, v in q.state().items() if v["status"] == "done" and v.get("thumb", False) is False]
    print("without a thumbnail:", todo)
    if todo:
        import make
        for slug in todo:
            if not (make.HERE / "scripts" / f"{slug}.json").exists():
                print("::warning::set this one by hand in YouTube Studio:", slug)
                continue
            set_thumb(slug, make.only_thumbnail(slug), auth)


def sync():
    """Bring the titles and descriptions of published films in line with queue.json."""
    auth, s = {"Authorization": "Bearer " + token(), "Content-Type": "application/json"}, q.state()
    want = {s[e["slug"]]["id"]: e for e in json.loads((q.HERE.parent / "my-film/films/queue.json").read_text()) if s.get(e["slug"], {}).get("id")}
    if not want: return
    ids = list(want); found = []
    for i in range(0, len(ids), 50): found += json.loads(call("GET", f"{API}/youtube/v3/videos?part=snippet,localizations&id={','.join(ids[i:i + 50])}", headers=auth)[2])["items"]
    for v in found:
        e, n = want[v["id"]], v["snippet"]
        # links to other films are only added at upload time, so they are kept as they are
        links = n["description"].partition("\n\nMore tiny paper wars:")
        text = e["description"] + links[1] + links[2]
        if (n["title"], n["description"], n["categoryId"]) == (e["title"], text, e.get("category", FILM)) and all(v.get("localizations", {}).get(l) == t for l, t in local(e).items()): continue
        new = {"title": e["title"], "description": text, "tags": e["tags"], "categoryId": e.get("category", FILM), "defaultLanguage": "en", "defaultAudioLanguage": "en"}
        call("PUT", f"{API}/youtube/v3/videos?part=snippet,localizations", json.dumps({"id": v["id"], "snippet": new, "localizations": {**v.get("localizations", {}), **local(e)}}).encode(), auth)
        s[e["slug"]]["title"] = e["title"]; print("updated:", e["title"], sorted(local(e)))
    q.save(s)


def brand():
    """Channel banner, description, keywords and the film new visitors see. The round picture and the name can only be changed by hand."""
    here, auth, s = q.HERE.parent / "my-film/brand", {"Authorization": "Bearer " + token()}, q.state()
    c = json.loads(call("GET", f"{API}/youtube/v3/channels?part=brandingSettings&mine=true", headers=auth)[2])["items"][0]
    print("before:", json.dumps(c["brandingSettings"], ensure_ascii=False)[:1500])
    want = json.loads((here / "channel.json").read_text())
    url = json.loads(call("POST", f"{API}/upload/youtube/v3/channelBanners/insert?uploadType=media", (here / "banner.jpg").read_bytes(), {**auth, "Content-Type": "image/jpeg"})[2])["url"]
    ch = {**c["brandingSettings"].get("channel", {}), "description": want["description"], "keywords": want["keywords"], "defaultLanguage": "en"}
    if s.get(want["trailer"], {}).get("privacy") == "public": ch["unsubscribedTrailer"] = s[want["trailer"]]["id"]
    body = {"id": c["id"], "brandingSettings": {"channel": ch, "image": {"bannerExternalUrl": url}}}
    call("PUT", f"{API}/youtube/v3/channels?part=brandingSettings", json.dumps(body).encode(), {**auth, "Content-Type": "application/json"})
    now = json.loads(call("GET", f"{API}/youtube/v3/channels?part=brandingSettings&mine=true", headers=auth)[2])["items"][0]["brandingSettings"]
    print("after:", json.dumps(now, ensure_ascii=False)[:1500])


def trouble(v):
    """What YouTube holds against one of our videos, as far as the API tells: anything here can cost us the Partner Program."""
    s, c = v["status"], v.get("contentDetails", {}); out = []
    if s.get("uploadStatus") in ("rejected", "failed", "deleted"): out.append(s["uploadStatus"] + " " + s.get("rejectionReason", s.get("failureReason", "")))
    if s.get("madeForKids"): out.append("YouTube calls it made for kids: no personal ads, no comments")
    if c.get("contentRating", {}).get("ytRating") == "ytAgeRestricted": out.append("age restricted")
    if c.get("regionRestriction", {}).get("blocked"): out.append("blocked in %d countries" % len(c["regionRestriction"]["blocked"]))
    return out


def stats():
    """Views of everything published, kept in stats.json: what works decides which stories come next."""
    auth, s = {"Authorization": "Bearer " + token()}, q.state()
    ids = {v["id"]: k for k, v in s.items() if v.get("id")}; path = q.HERE / "stats.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    day = time.strftime("%Y-%m-%d", time.gmtime())
    for i in range(0, len(ids), 50):
        got = json.loads(call("GET", f"{API}/youtube/v3/videos?part=statistics,status,contentDetails&id={','.join(list(ids)[i:i + 50])}", headers=auth)[2])["items"]
        for v in got:
            k, n = ids[v["id"]], v["statistics"]
            r = old.setdefault(k, {"title": s[k]["title"], "days": {}}); r["privacy"] = v["status"]["privacyStatus"]; r["upload"] = v["status"]["uploadStatus"] + (" " + v["status"]["rejectionReason"] if "rejectionReason" in v["status"] else "")
            r.pop("trouble", None); bad = trouble(v)
            if bad: r["trouble"] = bad; print("::warning::this could cost us the Partner Program:", k, bad)
            if s[k].get("privacy") == "scheduled" and r["privacy"] == "public": s[k]["privacy"] = "public"
            r["seen"] = int(time.time())
            r["days"][day] = [int(n.get("viewCount", 0)), int(n.get("likeCount", 0)), int(n.get("commentCount", 0))]
            print(f"{r['privacy']:8} {r['upload']:10} views {r['days'][day][0]:>7} likes {r['days'][day][1]:>5}  {k}")
        for gone in set(list(ids)[i:i + 50]) - {v["id"] for v in got}: print("::warning::no longer on YouTube:", ids[gone])
    path.write_text(json.dumps(old, ensure_ascii=False, indent=1) + "\n"); q.save(s)
    # subscribers, views and videos of the whole channel, day by day: shows when the owner can apply for the Partner Program
    n = json.loads(call("GET", f"{API}/youtube/v3/channels?part=statistics&mine=true", headers=auth)[2])["items"][0]["statistics"]; path = q.HERE / "channel.json"
    c = json.loads(path.read_text()) if path.exists() else {}; c[day] = {k: int(n.get(k, 0)) for k in ("subscriberCount", "viewCount", "videoCount")}
    path.write_text(json.dumps(c, indent=1) + "\n"); print("CHANNEL TODAY", c[day])


if __name__ == "__main__":
    if sys.argv[1] == "check":
        token()
        print("YouTube connection is alive")
    elif sys.argv[1] == "sync":
        sync()
    elif sys.argv[1] == "brand":
        brand()
    elif sys.argv[1] == "stats":
        stats()
    elif sys.argv[1] == "thumbs":
        thumbs()
    else:
        main(sys.argv[1])
