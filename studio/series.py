"""Playlists: whoever likes one short finds the rest of its kind in a row.

    python studio/series.py          make the lists of series.json and add every public video that belongs in them

"slugs" are named one by one, "families" take everything of that family (queue.json) which no other list names. "was" is the name a list had before.
YouTube itself is asked what is there already, so nothing is made or added twice, even if a run is cut off half way.
"""
import json, pathlib, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import queue_state as q
import upload as u

MOST = 25  # changes in one run: each costs 50 of the 10,000 points a day that the uploads need too


def everything(auth, what, **ask):
    out, page = [], ""
    while True:
        r = json.loads(u.call("GET", f"{u.API}/youtube/v3/{what}?maxResults=50&" + "&".join(f"{k}={v}" for k, v in ask.items()) + (f"&pageToken={page}" if page else ""), headers=auth)[2])
        out += r.get("items", []); page = r.get("nextPageToken")
        if not page: return out


def videos(auth, id): return {i["contentDetails"]["videoId"] for i in everything(auth, "playlistItems", part="contentDetails", playlistId=id)}


def add(auth, id, video):
    """One video into one list. YouTube sometimes answers 409 "already exists" to the second of two quick additions: wait, look whether it went in after all, and only then ask again."""
    body = json.dumps({"snippet": {"playlistId": id, "resourceId": {"kind": "youtube#video", "videoId": video}}}).encode()
    for wait in (4, 8, 16, 0):
        time.sleep(1.5)
        try: return u.call("POST", f"{u.API}/youtube/v3/playlistItems?part=snippet", body, auth)
        except RuntimeError as e:
            if not wait or not str(e).startswith(("HTTP 409", "HTTP 404", "HTTP 5")): raise
            time.sleep(wait)
            try:
                if video in videos(auth, id): return
            except RuntimeError as e: print("not there yet:", str(e)[:60])


def members(lists, s, family):
    """Which published, public videos belong in each list, oldest first."""
    named = {k for l in lists for k in l.get("slugs", [])}
    done = sorted((k for k, v in s.items() if v.get("id") and v.get("privacy") == "public"), key=lambda k: s[k].get("goes") or s[k].get("at") or "")
    return [[k for k in done if k in l.get("slugs", []) or (k not in named and family.get(k) in l.get("families", []))] for l in lists]


def main():
    lists, s = json.loads((q.HERE / "series.json").read_text()), q.state()
    family = {e["slug"]: e.get("family") for e in json.loads((q.HERE.parent / "my-film/films/queue.json").read_text())}
    auth = {"Authorization": "Bearer " + u.token(), "Content-Type": "application/json"}; left = MOST
    have = {p["snippet"]["title"]: p["id"] for p in everything(auth, "playlists", part="snippet", mine="true")}
    for l, want in zip(lists, members(lists, s, family)):
        if len(want) < 2 or left < 1: continue
        if l["title"] not in have and l.get("was") in have:  # a list that got a new name stays the same list
            id = have[l["title"]] = have.pop(l["was"]); left -= 1
            u.call("PUT", f"{u.API}/youtube/v3/playlists?part=snippet", json.dumps({"id": id, "snippet": {"title": l["title"], "description": l["description"], "defaultLanguage": "en"}}).encode(), auth)
            print("renamed:", l["was"], "->", l["title"])
        if l["title"] not in have:
            body = {"snippet": {"title": l["title"], "description": l["description"], "defaultLanguage": "en"}, "status": {"privacyStatus": "public"}}
            have[l["title"]] = json.loads(u.call("POST", f"{u.API}/youtube/v3/playlists?part=snippet,status", json.dumps(body).encode(), auth)[2])["id"]; left -= 1; there = set()
        else: there = videos(auth, have[l["title"]])
        new = [k for k in want if s[k]["id"] not in there][:max(0, left)]
        for k in new: add(auth, have[l["title"]], s[k]["id"]); left -= 1
        print(f"{l['title']}: {len(there) + len(new)} of {len(want)} videos, new: {', '.join(new) or 'none'}  https://www.youtube.com/playlist?list={have[l['title']]}")


if __name__ == "__main__": main()
