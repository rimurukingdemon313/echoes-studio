"""Which script is next. State lives in studio/published.json, committed by the workflow.

A script is claimed (status "uploading") in a pushed commit BEFORE its upload starts,
so a run that dies halfway can never cause the same video to be posted twice.
"""
import calendar, json, pathlib, sys, time

HERE = pathlib.Path(__file__).parent
STATE = HERE / "published.json"


def state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save(s):
    STATE.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n")


def pending():
    """Scripts not yet claimed, in topics.json order."""
    done = state()
    order = [t["slug"] for t in json.loads((HERE / "topics.json").read_text())]
    return [s for s in order if s not in done and (HERE / "scripts" / f"{s}.json").exists()]


def voiced(e):
    """Nothing goes out without its narrator, before somebody looked at it ("ok" in its entry), or while it has a "hold" reason."""
    return bool(e.get("ok")) and not e.get("hold") and bool(e.get("silent") or (HERE.parent / "my-film/voice" / f"{e.get('voice')}.times.json").exists())


FILM_GAP = 84.0  # hours between two films
# When videos go public, UTC minutes after midnight: ten times from 13:10 to 00:25, 4:10 pm to 3:25 am in Baghdad,
# morning to evening in America. The owner's wish of 27 December 2026. YouTube itself publishes at that minute,
# because GitHub starts its timers hours late or not at all.
SLOTS = [13 * 60 + 10 + 75 * i for i in range(10)]
AHEAD = 36.0  # hours: how far ahead videos may wait on YouTube
DAILY = 10  # YouTube refused the eleventh video within 24 hours on 27 December 2026 (uploadLimitExceeded)
PAUSE = HERE / "pause.json"  # written when YouTube says "enough for today"


def when(text):
    return calendar.timegm(time.strptime(text, "%Y-%m-%dT%H:%MZ"))


def slot(now=None):
    """The next free publishing time, or None when everything up to AHEAD is taken."""
    now = time.time() if now is None else now
    taken = {when(v["goes"]) for v in state().values() if v.get("goes")}
    day = int(now // 86400 - 1) * 86400
    free = (day + d * 86400 + m * 60 for d in range(4) for m in SLOTS)
    return next((t for t in free if now + 900 <= t <= now + AHEAD * 3600 and t not in taken), None)


def rested(now=None):
    """May another video be uploaded now?"""
    now = time.time() if now is None else now
    if PAUSE.exists() and now < json.loads(PAUSE.read_text())["until"]: return False
    if sum(now - when(v["at"]) < 86400 for v in state().values() if v.get("at")) >= DAILY: return False
    return slot(now) is not None


def auto(now=None):
    """What goes up next without anybody asking: a film twice a week, otherwise a short."""
    now = time.time() if now is None else now
    if not rested(now): return None
    kinds = {e["slug"]: e["kind"] for e in json.loads((HERE.parent / "my-film/films/queue.json").read_text())}
    last = max((when(v.get("goes") or v["at"]) for k, v in state().items() if v.get("at") and kinds.get(k) == "film"), default=0)
    return (film("film") if slot(now) - last >= FILM_GAP * 3600 else None) or film("short")


def release(slug, why):
    """Give a claim back. Only for an upload YouTube refused before it took a single byte."""
    s = state()
    if s.get(slug) == {"status": "uploading"}:
        del s[slug]
        save(s)
    if "xceeded" in why or "HTTP 429" in why:
        PAUSE.write_text(json.dumps({"until": int(time.time()) + 3 * 3600, "why": " ".join(why.split())[:300]}) + "\n")


def film(kind):
    """The next animated film or short, whole entry."""
    done = state()
    return next((e for e in json.loads((HERE.parent / "my-film/films/queue.json").read_text()) if e["kind"] == kind and e["slug"] not in done and voiced(e)), None)


if __name__ == "__main__":
    if sys.argv[1] == "film":
        print(json.dumps((auto() if sys.argv[2] == "auto" else film(sys.argv[2])) or {}))
    elif sys.argv[1] == "next":
        print(next(iter(pending()), ""))
    elif sys.argv[1] == "count":
        print(len(pending()))
    elif sys.argv[1] == "claim":
        s = state()
        if sys.argv[2] in s:
            sys.exit(f"{sys.argv[2]} was already claimed: {s[sys.argv[2]]}")
        s[sys.argv[2]] = {"status": "uploading"}
        save(s)
