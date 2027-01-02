"""python studio/test_adapt.py: does the picker follow the views, stay mixed, and survive broken numbers?"""
import collections, json, pathlib, shutil, sys, tempfile, time
ROOT = pathlib.Path(__file__).parent.parent; sys.path.insert(0, str(ROOT / "studio"))
import adapt, queue_state as q
now = time.time(); Q = [{k: v for k, v in e.items() if k != "rush"} for e in json.loads((ROOT / "my-film/films/queue.json").read_text())];  # what is rushed today has its own test below
fam = {e["slug"]: e.get("family") for e in Q}
iso = lambda t: time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(t))
for hot, names in (("puzzle", ("cats", "cups", "spy")), ("history", ("emus", "pig-potato", "rabbits"))):
    v = {n: 90000 for n in names} | {n: 400 for n in ("door", "deep", "wheel", "chip", "plane", "midas", "swords", "eclipse")}; S, T = {}, {}
    for i, (n, x) in enumerate(v.items()):
        S[n + "-short"] = {"status": "done", "id": n, "at": iso(now - 86400 * 2 + i * 60)}
        T[n + "-short"] = {"privacy": "public", "seen": int(now), "days": {"2026-12-27": [x, 0, 0]}}
    g = [e["family"] for e in adapt.order(Q, S, T)][:20]; full = list(v and [fam[k] for k in S]) + g
    assert g[0] == hot, g
    for i in range(len(full) - 9): assert i < 3 or collections.Counter(full[i:i + 10]).most_common(1)[0][1] <= (5 if full[i:i + 10].count(hot) == 5 else 4), full[i:i + 10]
    assert all(a != b for a, b in zip(g, g[1:])), g
    print(hot, g[:10])
d = pathlib.Path(tempfile.mkdtemp()); (d / "studio").mkdir()
for n in ("films", "voice"): shutil.copytree(ROOT / "my-film" / n, d / "my-film" / n)
(d / "studio/published.json").write_text("{}"); (d / "studio/stats.json").write_text("{broken")
q.HERE = d / "studio"; q.STATE = q.HERE / "published.json"; assert q.film("short"); assert adapt.learn([]) == {}; # while wordless shorts are waiting, any ten hold at most TALK long spoken ones
W = [{"slug": f"w{i}", "kind": "short", "family": F, "frames": 400, "silent": True} for i, F in enumerate(["love", "loop", "mind", "puzzle"] * 6)]
L = [{"slug": f"l{i}", "kind": "short", "family": F, "frames": 1200} for i, F in enumerate(["epic", "history", "comedy"] * 4)]
o = [adapt.talks(e) for e in adapt.order(L + W, {}, {})]; n = max(i for i, x in enumerate(o) if not x) - 9
assert len(o) == 36 and all(sum(o[i:i + 10]) <= adapt.TALK for i in range(min(n, 18))), o
R = [dict(e) for e in W]; R[-1]["rush"] = R[-5]["rush"] = True; o = adapt.order(R, {}, {})
assert o[0].get("rush") and [i for i, e in enumerate(o) if e.get("rush")][1] == 2, [e["slug"] for e in o][:5]
P = [dict(e) for e in W]; P[-1]["rush"] = 2; P[-2]["rush"] = True; done = {"w0": {"status": "done", "at": "2026-12-31T18:00Z", "goes": "2026-12-31T19:10Z"}}
for e in P: e["family"] = "love" if e["slug"] in ("w0", P[-1]["slug"]) else e["family"]
assert adapt.order(P, done, {})[0]["slug"] == P[-1]["slug"], "the owner's own choice goes first, even after one of its own family"
# a family that leaps gets 18:05 and 20:35 UTC, never the place just before, and the mix stays
S, T = {}, {}
for i, (n, x) in enumerate([("a", 9000), ("b", 400), ("c", 9000), ("d", 400), ("e", 400), ("g", 400)]):
    S[n] = {"status": "done", "at": iso(now - 86400 * 2 + i * 60)}; T[n] = {"privacy": "public", "seen": int(now), "days": {"2026-12-27": [x, 0, 0]}}
A = [{"slug": n, "kind": "short", "family": "love" if n in "ac" else "loop", "frames": 400, "silent": True} for n in S]
for first in range(10):
    o = [e["family"] for e in adapt.order(A + W, S, T, place=86400 * 20000 + q.SLOTS[first] * 60)]; at = lambda i: o[(i - first) % 10]
    assert at(4) == "love" and at(3) != "love", (first, o[:10])
    assert all(a != b for a, b in zip(o[:12], o[1:12])) and o[:10].count("love") <= 5, (first, o[:12])
    if first < 5: assert at(6) == "love", (first, o[:10])
assert adapt.order(A + W, S, T, place=86400 * 20000 + 7 * 60), "a place between the usual ones changes nothing"
import calendar
now = calendar.timegm((2027, 1, 29, 12, 0, 0)); g = adapt.goal({"x": {"days": {"2027-01-20": [100, 0, 0], "2027-01-29": [3100, 0, 0]}}, "new": {"days": {"2027-01-28": [600, 0, 0]}}}, {"2027-01-29": {"subscriberCount": 400}}, now)
assert round(g[0]) == 1200 and g[2] == 400 and 19 < g[3] < 22 and g[1] > 1_000_000, g
print("OK")
