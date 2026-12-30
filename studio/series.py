"""Playlists: whoever likes one short finds the rest of its kind in a row.

    python studio/series.py          make the lists of series.json and add every public video that belongs in them

"slugs" are named one by one, "families" take everything of that family (queue.json) which no other list names.
YouTube itself is asked what is there already, so nothing is made or added twice, even if a run is cut off half way.
"""
import json, os, pathlib, sys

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
        if l["title"] not in have:
            body = {"snippet": {"title": l["title"], "description": l["description"], "defaultLanguage": "en"}, "status": {"privacyStatus": "public"}}
            have[l["title"]] = json.loads(u.call("POST", f"{u.API}/youtube/v3/playlists?part=snippet,status", json.dumps(body).encode(), auth)[2])["id"]; left -= 1; there = set()
        else: there = {i["contentDetails"]["videoId"] for i in everything(auth, "playlistItems", part="contentDetails", playlistId=have[l["title"]])}
        new = [k for k in want if s[k]["id"] not in there][:max(0, left)]
        for k in new:
            u.call("POST", f"{u.API}/youtube/v3/playlistItems?part=snippet", json.dumps({"snippet": {"playlistId": have[l["title"]], "resourceId": {"kind": "youtube#video", "videoId": s[k]["id"]}}}).encode(), auth); left -= 1
        print(f"{l['title']}: {len(there) + len(new)} of {len(want)} videos, new: {', '.join(new) or 'none'}  https://www.youtube.com/playlist?list={have[l['title']]}")


if __name__ == "__main__": main()
