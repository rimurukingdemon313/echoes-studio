"""Which waiting short goes up next, learned from our own views. Used by queue_state.film(); by hand: python studio/adapt.py

Every short has a "family" in queue.json. A family's score is how its published shorts did against all our shorts of any
age, pulled towards the middle while there are few of them, plus a small bonus for families tried seldom, so that new
kinds keep getting a chance. Silent or spoken and short or long count a little too. The order of queue.json (the editor's
own judgement) breaks near ties. Whatever wins, the last ten never hold more than four of one family, nor two in a row, nor (while wordless ones are
waiting) more than two long spoken ones.
"""
import json, math, pathlib, time

HERE = pathlib.Path(__file__).parent
FAMILIES = ("history", "facts", "blocks", "epic", "loop", "puzzle", "love", "myth", "comedy", "mind", "aura")
MOST, OF = 4, 10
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


def score(e, known, place):
    fam, voice, size = (known.get(t, (0, 0)) for t in traits(e))
    return fam[0] + 0.5 / math.sqrt(fam[1] + 1) + 0.4 * voice[0] + 0.4 * size[0] - 0.02 * place


def order(queue, state, stats, now=None):
    """The waiting entries given in `queue` that are not in `state`, best first, kept mixed."""
    from queue_state import when
    now = time.time() if now is None else now
    fam = {e["slug"]: e.get("family") for e in queue if e["kind"] == "short"}
    talk = {e["slug"]: talks(e) for e in queue}
    past = [k for k, v in sorted(((k, v) for k, v in state.items() if k in fam and v.get("at")), key=lambda kv: when(kv[1].get("goes") or kv[1]["at"]))]
    gone, said = [fam[k] for k in past], [talk[k] for k in past]
    known = learn(results(queue, state, stats, now))
    left = sorted(((score(e, known, i), e) for i, e in enumerate([e for e in queue if e["kind"] == "short" and e["slug"] not in state])), key=lambda x: -x[0]); out = []
    while left:
        def free(e): f = e.get("family"); return gone[-1:] != [f] and gone[-(OF - 1):].count(f) < MOST and not (talks(e) and sum(said[-(OF - 1):]) >= TALK)
        n = next((x for x in left if free(x[1])), None) or next((x for x in left if gone[-1:] != [x[1].get("family")]), left[0])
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
    for k, v in T.items():
        if isinstance(v, dict) and v.get("trouble"): print("TROUBLE:", k, v["trouble"], "- see 'Ready for the Partner Program review' in CLAUDE.md")
    print("NEXT:", ", ".join(f"{e['slug'][:-6]} ({e.get('family')})" for e in order(Q, S, T) if q.voiced(e))[:900])
