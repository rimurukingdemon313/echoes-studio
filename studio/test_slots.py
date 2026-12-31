"""python studio/test_slots.py: does every video go public in the American afternoon or evening, never two at once?"""
import time
import queue_state as q

real = q.state
def day(start, count, gap, taken=()):
    """count uploads, gap seconds apart: the minutes they are given."""
    s = {f"old{i}": {"at": g, "goes": g} for i, g in enumerate(taken)}; q.state = lambda: s; out = []
    for i in range(count):
        now = q.when(start) + i * gap; t = q.slot(now); assert t is not None and t >= now + 900, i
        g = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(t)); s[f"new{i}"] = {"at": g, "goes": g}; out.append(g)
    assert len(set(out)) == count
    for g in out: assert 14 <= (int(g[11:13]) + int(g[14:16]) / 60 - 5) % 24 < 20, g  # New York, winter time
    return out

a = day("2026-12-31T18:24Z", 10, 420)
assert a[0] == "2026-12-31T19:10Z" and a[-1] == "2026-12-31T23:40Z", a  # ten uploads in the evening: all of them the same night
b = day("2027-01-01T18:24Z", 20, 240)
assert all(g < "2027-01-02T01:00Z" for g in b), b  # YouTube allows more one day: still the same night, 15 minutes apart
c = day("2027-01-02T08:00Z", 10, 300)
assert c[0] == "2027-01-02T19:10Z", c  # uploaded in the morning: it waits for the evening
d = day("2027-01-02T00:35Z", 3, 60)
assert d[0] == "2027-01-02T00:55Z" and d[1] == "2027-01-02T19:10Z", d  # after the last place: the next evening
e = day("2026-12-31T18:24Z", 2, 60, ["2026-12-31T19:10Z"])
assert e == ["2026-12-31T19:40Z", "2026-12-31T20:10Z"], e  # a taken place is never given twice
q.state = real
print("slots OK")
