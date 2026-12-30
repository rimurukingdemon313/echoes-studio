"""python studio/test_series.py: a pretend YouTube. Lists are made once, filled once, in order, and never with private or unfinished videos."""
import json, pathlib, sys, tempfile, urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import queue_state as q, series, upload as u

d = pathlib.Path(tempfile.mkdtemp()); (d / "studio").mkdir(); (d / "my-film/films").mkdir(parents=True)
q.HERE = d / "studio"; q.STATE = q.HERE / "published.json"; u.token = lambda: "t"
F = {"a": "love", "b": "love", "c": "love", "d": "loop", "e": "loop", "f": "love", "g": "loop"}
(d / "my-film/films/queue.json").write_text(json.dumps([{"slug": k, "family": v} for k, v in F.items()]))
(q.HERE / "series.json").write_text(json.dumps([{"title": "Halves", "description": "x", "slugs": ["a", "b"]}, {"title": "Love", "description": "x", "families": ["love"]}, {"title": "Loops", "description": "x", "families": ["loop"]}]))
q.STATE.write_text(json.dumps({k: {"status": "done", "id": "v" + k, "privacy": "scheduled" if k == "g" else "public", "goes": f"2026-12-{30 - i}T10:00Z"} for i, k in enumerate(F)}))
names, items, posts, busy = {}, {}, 0, {"ve": "refused", "vc": "went in, but the answer was an error"}  # each once
series.time.sleep = lambda x: 0


def call(method, url, body=None, headers=None, ok=(200, 201)):
    global posts
    p = urllib.parse.urlsplit(url); a = dict(urllib.parse.parse_qsl(p.query)); n = p.path.rsplit("/", 1)[1]
    if method == "GET":
        full = [{"id": i, "snippet": {"title": t}} for t, i in names.items()] if n == "playlists" else [{"contentDetails": {"videoId": v}} for v in items[a["playlistId"]]]
        at = int(a.get("pageToken", 0)); r = {"items": full[at:at + 1], **({"nextPageToken": str(at + 1)} if at + 1 < len(full) else {})}  # one to a page, so paging is tried too
    else:
        posts += 1; b = json.loads(body)["snippet"]
        if n == "playlists" and method == "PUT": i = json.loads(body)["id"]; [names.pop(t) for t, x in list(names.items()) if x == i]; names[b["title"]] = i; r = {}
        elif n == "playlists": names[b["title"]] = r_id = f"PL{len(names)}"; items[r_id] = []; r = {"id": r_id}
        else:
            v = b["resourceId"]["videoId"]; how = busy.pop(v, "")
            if how != "refused": items[b["playlistId"]].append(v)
            if how: raise RuntimeError("HTTP 409 from /youtube/v3/playlistItems: aborted")
            r = {}
    return 200, {}, json.dumps(r).encode()


u.call = call; series.MOST = 4; series.main(); assert posts <= 6, posts
series.MOST = 25; series.main(); before = posts; series.main(); assert posts == before, "the third run changed something"
got = {t: items[i] for t, i in names.items()}; print(got); assert not busy and all(len(x) == len(set(x)) for x in items.values())
assert sorted(got["Halves"]) == ["va", "vb"] and sorted(got["Love"]) == ["vc", "vf"] and got["Loops"] == ["ve", "vd"]
J = json.loads((q.HERE / "series.json").read_text()); J[0].update(title="Lub & Dub", was="Halves"); (q.HERE / "series.json").write_text(json.dumps(J)); same = names["Halves"]
series.main(); series.main(); assert names["Lub & Dub"] == same and "Halves" not in names and len(names) == 3 and posts == before + 1, (names, posts); print("OK")
