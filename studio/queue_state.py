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
    """Nothing goes out without its narrator, before somebody looked at it ("ok" in its entry), while it has a "hold" reason, or before the day in "from"."""
    return bool(e.get("ok")) and not e.get("hold") and time.strftime("%Y-%m-%d", time.gmtime()) >= e.get("from", "") and bool(e.get("silent") or (HERE.parent / "my-film/voice" / f"{e.get('voice')}.times.json").exists())


FILM_GAP = 84.0  # hours between two films
# When videos go public, UTC minutes after midnight: every 75 minutes from 13:05 to 00:20. That is 8:05 am to 7:20 pm in New York (the whole
# American day) and 4:05 pm to 3:20 am in Baghdad. Spread out on 1 January 2027: of the shorts with five or more others in the four hours
# before them 6 of 17 were never shown to anybody (under 100 views), of all the others 2 of 38.
# YouTube itself publishes at that minute, because GitHub starts its timers hours late or not at all.
SLOTS = [13 * 60 + 5 + 75 * i for i in range(10)]
BETWEEN = [m + 37 for m in SLOTS]  # used only when every place up to AHEAD is gone, so a higher limit at YouTube still fits in
LEAD = 100 * 60  # an evening video is uploaded at most this many seconds before its place. The five of the American morning go up the night before.
GAP = 25 * 60  # and never two uploads closer than this: on 31 December ten went up in 21 minutes, which is what a spam robot looks like
AHEAD = 36.0  # hours: how far ahead videos may wait on YouTube
DAILY = 24  # our own ceiling. YouTube's is lower for a young channel (ten on 27 December 2026) and grows: see held()
DAY = 86400 + 120  # YouTube counts a rolling day; two minutes for rounding
PAUSE = HERE / "pause.json"  # written when YouTube says "enough for today"


def when(text):
    return calendar.timegm(time.strptime(text, "%Y-%m-%dT%H:%MZ"))


def slot(now=None):
    """The next free publishing time, or None when everything up to AHEAD is taken."""
    now = time.time() if now is None else now
    taken = {when(v["goes"]) for v in state().values() if v.get("goes")}
    day = int(now // 86400 - 1) * 86400
    free = (day + d * 86400 + m * 60 for row in (SLOTS, BETWEEN) for d in range(4) for m in row)
    return next((t for t in free if now + 900 <= t <= now + AHEAD * 3600 and t not in taken), None)


def recent(now):
    """When the uploads of the last 24 hours happened, oldest first."""
    return sorted(when(v["at"]) for v in state().values() if v.get("at") and now - when(v["at"]) < DAY)


def paused():
    return json.loads(PAUSE.read_text()) if PAUSE.exists() else {}


def held(now):
    """How many uploads a day: what YouTube allowed when it last refused, for 20 hours; then try for more."""
    p = paused()
    return p["held"] if p.get("held") and now - p["at"] < 20 * 3600 else DAILY


def ready(now):
    """The first moment from now on that suits the next upload: GAP after the last one, and for an evening place not before LEAD. None: no place free."""
    last = max((when(v["at"]) for v in state().values() if v.get("at")), default=0); t = now
    for _ in range(5):
        g = slot(t)
        if g is None: return None
        morning = 12 * 60 <= g % 86400 // 60 < 18 * 60 + 45
        n = max(t, last + GAP, 0 if morning else g - LEAD)
        if n == t: return t
        t = n
    return t


def rested(now=None):
    """May another video be uploaded now?"""
    now = time.time() if now is None else now
    return now >= paused().get("until", 0) and len(recent(now)) < held(now) and ready(now) == now


def again(now=None):
    """Seconds until the next upload is allowed, if that is soon enough for a run to wait for it. Otherwise None."""
    now = time.time() if now is None else now
    if not film("short"): return None
    r, h = recent(now), held(now)
    t = max(now, paused().get("until", 0), r[len(r) - h] + DAY if len(r) >= h else 0)
    t = ready(t)
    return int(t - now) + 30 if t is not None and t - now <= 90 * 60 else None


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
        now = int(time.time()); full = "uploadLimitExceeded" in why
        PAUSE.write_text(json.dumps({"until": now + (900 if full else 3 * 3600), **({"held": max(1, len(recent(now))), "at": now} if full else {}), "why": " ".join(why.split())[:300]}) + "\n")


def film(kind):
    """The next animated film or short, whole entry. Shorts are picked by what people watch: see adapt.py."""
    done = state(); queue = json.loads((HERE.parent / "my-film/films/queue.json").read_text())
    ready = [e for e in queue if e["kind"] == kind and e["slug"] not in done and voiced(e)]
    if kind == "short" and ready:
        try:
            import adapt
            return adapt.order([e for e in queue if e["slug"] in done or e in ready], done, json.loads((HERE / "stats.json").read_text()), place=slot())[0]
        except Exception as x: # never stop publishing over a wrong number
            print("adapt.py failed, using the queue's own order:", repr(x), file=sys.stderr)
    return ready[0] if ready else None


if __name__ == "__main__":
    if sys.argv[1] == "film":
        print(json.dumps((auto() if sys.argv[2] == "auto" else film(sys.argv[2])) or {}))
    elif sys.argv[1] == "next":
        print(next(iter(pending()), ""))
    elif sys.argv[1] == "again":
        print(again() or "")
    elif sys.argv[1] == "count":
        print(len(pending()))
    elif sys.argv[1] == "claim":
        s = state()
        if sys.argv[2] in s:
            sys.exit(f"{sys.argv[2]} was already claimed: {s[sys.argv[2]]}")
        s[sys.argv[2]] = {"status": "uploading"}
        save(s)
