"""Which waiting short goes up next, learned from our own views. Used by queue_state.film(); by hand: python studio/adapt.py

Every short has a "family" in queue.json. A family's score is how its published shorts did against all our shorts of any
age, pulled towards the middle while there are few of them, plus a small bonus for families tried seldom, so that new
kinds keep getting a chance. Silent or spoken and short or long count a little too. The order of queue.json (the editor's
own judgement) breaks near ties. Whatever wins, the last ten never hold more than four of one family, nor two in a row, nor (while wordless ones are
waiting) more than two long spoken ones, unless a long spoken one of that family has leapt.
"""
import json, math, pathlib, time

HERE = pathlib.Path(__file__).parent
FAMILIES = ("history", "facts", "blocks", "epic", "loop", "puzzle", "love", "myth", "comedy", "mind", "aura")
MOST, OF = 4, 10
HOT = 5  # of any ten, for a family that takes off often: at least two leaps, and one video in four (1 January 2027: small heroes and hearts 4 of 10, loops 2 of 9, everything else 0 of 26)
PRIME = 4  # index in queue_state.SLOTS of 18:05 UTC. A hot family gets 18:05 and 20:35 (early afternoon in New York): in the first week 5 of 7 small heroes shown between 18 and 21 UTC leapt, 1 of 10 at other hours
TALK = 2  # long spoken shorts in any ten: half of their viewers leave before the middle, wordless ones are watched to the end and again


def seconds(e):
    return e["frames"] / 30 / e.get("speed", 1)


def talks(e):
    return not e.get("silent") and seconds(e) >= 20


def traits(e):
    return [e.get("family"), "silent" if e.get("silent") else "spoken", "under 20 s" if seconds(e) < 20 else "over 20 s"]


def results(queue, state, stats, now):
    """[(entry, views as they would be once the first day is over)] for shorts public at least three hours."""
    from queue_state import when
    out = []
    for e in queue:
        v, r = state.get(e["slug"], {}), stats.get(e["slug"], {})
        if e["kind"] != "short" or r.get("privacy") != "public" or not v.get("at") or not r.get("days"): continue
        age = (r.get("seen", now) - when(v.get("goes") or v["at"])) / 3600
        if age >= 3: out.append((e, r["days"][max(r["days"])][0] / (1 - math.exp(-age / 6))))
    return out


def learn(res):
    """{trait: (score, how many)}: above 0 is better than our usual short, 0.7 is about twice as many views."""
    if not res: return {}
    logs = [(e, math.log(v + 15)) for e, v in res]; mid = sum(x for _, x in logs) / len(logs); by = {}
    for e, x in logs:
        for t in traits(e): by.setdefault(t, []).append(x - mid)
    return {t: (sum(x) / (len(x) + 1.5), len(x)) for t, x in by.items()}


GOAL, SUBS, BY, REAL = 20_000_000, 1000, "2027-02-28", 0.41  # the owner's goal: ads. REAL: the share of public views that counts (engaged views, read in Analytics)


def goal(stats, channel, now):
    """How far the ads are, in public views: (views a day now, views a day needed, subscribers, subscribers a day needed)."""
    day = lambda n: time.strftime("%Y-%m-%d", time.gmtime(now - n * 86400))
    def total(d): return sum(v["days"][max(x for x in v["days"] if x <= d)][0] for v in stats.values() if isinstance(v, dict) and any(x <= d for x in v.get("days", {})))
    left = max(1, (time.mktime(time.strptime(BY, "%Y-%m-%d")) - now) / 86400); subs = channel[max(channel)]["subscriberCount"] if channel else 0
    return (total(day(0)) - total(day(3))) / 3, (GOAL / REAL - total(day(0))) / left, subs, (SUBS - subs) / left


def score(e, known, place):
    fam, voice, size = (known.get(t, (0, 0)) for t in traits(e))
    return fam[0] + 0.5 / math.sqrt(fam[1] + 1) + 0.4 * voice[0] + 0.4 * size[0] - 0.02 * place + 9 * int(e.get("rush") or 0)  # "rush": true: the follow-up of a leap goes first, still never two of a family in a row. 2: the owner wants this one next, whatever came before it


def order(queue, state, stats, now=None, place=None):
    """The waiting entries given in `queue` that are not in `state`, best first, kept mixed. `place`: when the first of them goes public."""
    from queue_state import when, SLOTS
    m = None if place is None else int(place % 86400 // 60); spot = next((i for i, x in enumerate(SLOTS) if x % 1440 == m), None)  # the last place is after midnight
    now = time.time() if now is None else now
    fam = {e["slug"]: e.get("family") for e in queue if e["kind"] == "short"}
    talk = {e["slug"]: talks(e) for e in queue}
    past = [k for k, v in sorted(((k, v) for k, v in state.items() if k in fam and v.get("at")), key=lambda kv: when(kv[1].get("goes") or kv[1]["at"]))]
    gone, said = [fam[k] for k in past], [talk[k] for k in past]
    res = results(queue, state, stats, now); known = learn(res); mid = sorted(v for _, v in res)[len(res) // 2] if res else 0
    loud = {e.get("family") for e, v in res if talks(e) and v >= 3 * max(mid, 30)}  # a long spoken one leapt: its family may talk as much as people like
    tries = [e.get("family") for e, _ in res]; wins = [e.get("family") for e, v in res if v >= 3 * max(mid, 30)]; hot = {f for f in wins if wins.count(f) >= 2 and wins.count(f) * 4 >= tries.count(f)}
    left = sorted(((score(e, known, i), e) for i, e in enumerate([e for e in queue if e["kind"] == "short" and e["slug"] not in state])), key=lambda x: -x[0]); out = []
    while left:
        here = None if spot is None else (spot + len(out)) % len(SLOTS)
        def free(e): f = e.get("family"); return gone[-1:] != [f] and not (f in hot and here == PRIME - 1) and gone[-(OF - 1):].count(f) < (HOT if f in hot else MOST) and not (talks(e) and f not in loud and sum(said[-(OF - 1):]) >= TALK)
        n = (left[0] if int(left[0][1].get("rush") or 0) > 1 else None) or (next((x for x in left if x[1].get("family") in hot and free(x[1])), None) if here == PRIME else None) or next((x for x in left if free(x[1])), None) or next((x for x in left if gone[-1:] != [x[1].get("family")]), left[0])
        left.remove(n); out.append(n[1]); gone.append(n[1].get("family")); said.append(talks(n[1]))
    return out


if __name__ == "__main__":
    import queue_state as q
    Q = json.loads((HERE.parent / "my-film/films/queue.json").read_text()); S = q.state(); T = json.loads((HERE / "stats.json").read_text())
    res = results(Q, S, T, time.time()); known = learn(res)
    print("WHAT PEOPLE WATCH (0 = our usual, 0.7 = about double)")
    for t, (x, n) in sorted(known.items(), key=lambda kv: -kv[1][0]): print(f"  {t:12} {x:+.2f}  from {n}")
    mid = sorted(v for _, v in res)[len(res) // 2] if res else 0
    for e, v in sorted(res, key=lambda r: -r[1]):
        if len(res) >= 5 and v >= 3 * max(mid, 30): print(f"LEAP: {e['slug']} ({e.get('family')}), about {v:.0f} a day against {mid:.0f}: make three more of its kind")
    a, b, c, d = goal(T, json.loads((HERE / "channel.json").read_text()), time.time())
    print(f"GOAL by {BY}: {a:,.0f} public views a day of the {b:,.0f} needed ({b / max(a, 1):.0f} times more); {c} of {SUBS} subscribers, {max(d, 0):.0f} a day needed")
    for k, v in T.items():
        if isinstance(v, dict) and v.get("trouble"): print("TROUBLE:", k, v["trouble"], "- see 'Ready for the Partner Program review' in CLAUDE.md")
    print("NEXT:", ", ".join(f"{e['slug'][:-6]} ({e.get('family')})" for e in order([e for e in Q if e["slug"] in S or q.voiced(e)], S, T, place=q.slot()))[:900])
