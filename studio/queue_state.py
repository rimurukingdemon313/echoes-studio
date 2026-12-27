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


GAP = {"film": 84.0, "short": 1.25}  # hours
WINDOW = range(13, 25)  # UTC hours, 24 is midnight: 4 pm to 4 am in Baghdad, morning to evening in America. The owner's wish of 27 December 2026
DAILY = 10  # YouTube refused the eleventh video within 24 hours on 27 December 2026 (uploadLimitExceeded)
PAUSE = HERE / "pause.json"  # written when YouTube says "enough for today"


def rested(kind):
    """Scheduled uploads keep their distance, so that new videos do not take each other's viewers."""
    if time.gmtime().tm_hour not in WINDOW and time.gmtime().tm_hour + 24 not in WINDOW: return False
    if PAUSE.exists() and time.time() < json.loads(PAUSE.read_text())["until"]: return False
    kinds = {e["slug"]: e["kind"] for e in json.loads((HERE.parent / "my-film/films/queue.json").read_text())}
    times = [(calendar.timegm(time.strptime(v["at"], "%Y-%m-%dT%H:%MZ")), kinds.get(k)) for k, v in state().items() if v.get("at")]
    if sum(time.time() - t < 86400 for t, _ in times) >= DAILY: return False
    last = max((t for t, k in times if k == kind), default=0)
    return time.time() - last >= GAP[kind] * 3600


def release(slug, why):
    """Give a claim back. Only for an upload YouTube refused before it took a single byte."""
    s = state()
    if s.get(slug) == {"status": "uploading"}:
        del s[slug]
        save(s)
    if "xceeded" in why or "HTTP 429" in why:
        PAUSE.write_text(json.dumps({"until": int(time.time()) + 6 * 3600, "why": " ".join(why.split())[:300]}) + "\n")


def film(kind):
    """The next animated film or short, whole entry."""
    done = state()
    return next((e for e in json.loads((HERE.parent / "my-film/films/queue.json").read_text()) if e["kind"] == kind and e["slug"] not in done and voiced(e)), None)


if __name__ == "__main__":
    if sys.argv[1] == "film":
        spaced = len(sys.argv) > 3 and not rested(sys.argv[2])
        print(json.dumps({} if spaced else film(sys.argv[2]) or {}))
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
