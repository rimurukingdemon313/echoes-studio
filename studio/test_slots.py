"""python studio/test_slots.py: does every video go public during the American day, never two at once and never in a crowd?"""
import time
import queue_state as q

real = q.state
def day(start, count, gap, taken=(), apart=75):
    """count uploads, gap seconds apart: the minutes they are given."""
    s = {f"old{i}": {"at": g, "goes": g} for i, g in enumerate(taken)}; q.state = lambda: s; out = []
    for i in range(count):
        now = q.when(start) + i * gap; t = q.slot(now); assert t is not None and t >= now + 900, i
        g = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(t)); s[f"new{i}"] = {"at": g, "goes": g}; out.append(g)
    assert len(set(out)) == count
    for g in out: assert 8 <= (int(g[11:13]) + int(g[14:16]) / 60 - 5) % 24 < 20.1, g  # New York, winter time
    every = sorted(q.when(g) for g in out + list(taken)); assert all(b - a >= apart * 60 for a, b in zip(every, every[1:])), out
    assert all(sum(0 <= t - u < 4 * 3600 for u in every) <= (4 if apart == 75 else 7) for t in every), out  # no crowd in any four hours
    return out

a = day("2027-01-01T18:12Z", 10, 420)
assert a[0] == "2027-01-01T19:20Z" and a[4] == "2027-01-02T00:20Z" and a[5] == "2027-01-02T13:05Z" and a[-1] == "2027-01-02T18:05Z", a  # ten uploads in one go: five tonight, five tomorrow
b = day("2027-01-02T18:13Z", 10, 420, a)
assert b[0] == "2027-01-02T19:20Z" and b[-1] == "2027-01-03T18:05Z", b  # the next day goes on where the first one ended
c = day("2027-01-01T18:12Z", 22, 240, apart=37)
assert c[14] == "2027-01-03T00:20Z" and c[15] == "2027-01-01T19:57Z", c  # YouTube allows more one day: first every place of its own, then the ones in between
d = day("2027-01-02T00:10Z", 2, 60)
assert d == ["2027-01-02T13:05Z", "2027-01-02T14:20Z"], d  # too late for the last place: the next American morning
e = day("2027-01-01T18:12Z", 2, 60, ["2027-01-01T19:20Z"])
assert e == ["2027-01-01T20:35Z", "2027-01-01T21:50Z"], e  # a taken place is never given twice
# three days as they really run: every upload starts the next run, a run waits up to 90 minutes, GitHub's own timer comes about five times a day
s = {}; q.state = lambda: s; q.paused = lambda: {"held": 10, "at": now}; q.film = lambda kind: {"slug": "x"}
now = q.when("2027-01-01T18:09Z"); end = now + 3 * 86400; wake = [9 * 3600 + 600, 2 * 3600 + 720, 7 * 3600, 15 * 3600 + 780, 18 * 3600 + 540, 21 * 3600 + 1680]
while now < end:
    if q.rested(now):
        now += 150; f = lambda t: time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(t)); s[f"v{len(s)}"] = {"at": f(now), "goes": f(q.slot(now))}
    elif q.again(now): assert q.again(now) <= 90 * 60 + 30; now += q.again(now)
    else: now = min(d * 86400 + w for d in (now // 86400, now // 86400 + 1) for w in wake if d * 86400 + w > now)
up = sorted(q.when(v["at"]) for v in s.values()); out = sorted(q.when(v["goes"]) for v in s.values())
assert len(s) == 30, len(s)  # ten a day, none lost
assert all(b - a >= 24 * 60 for a, b in zip(up, up[1:])), up  # never a burst
assert all(b - a >= 75 * 60 for a, b in zip(out, out[1:])), out  # never a crowd
for v in s.values():
    w = (q.when(v["goes"]) - q.when(v["at"])) / 60; assert 15 <= w <= 101 or v["goes"][11:13] in ("13", "14", "15", "16", "18"), v
q.state = real
print("slots OK")
