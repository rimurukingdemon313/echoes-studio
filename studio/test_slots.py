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
q.state = real
print("slots OK")
