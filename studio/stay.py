"""python studio/stay.py <key.json from watched.sh>: how many people stay after the first second, for spoken shorts, wordless ones that open with a line, and wordless ones without.

Runs only on a private machine: the numbers are the owner's and are never committed. Shorts with fewer than 200 views are left out.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).parent.parent


def groups(d, queue, lined):
    """{group: [(share of engaged views, average part watched in %, views, slug)]}, best first."""
    Q, out = {e["slug"]: e for e in queue}, {"spoken": [], "wordless + line": [], "wordless": []}
    for r in d["videos"]:
        e = Q.get(d["names"].get(r[0]))
        if not e or e["kind"] != "short" or r[1] < 200: continue
        out["spoken" if not e.get("silent") else "wordless + line" if e["slug"] in lined else "wordless"].append((r[2] / r[1], r[4], r[1], e["slug"]))
    return {k: sorted(v, reverse=True) for k, v in out.items()}


if __name__ == "__main__":
    d = json.loads(pathlib.Path(sys.argv[1]).read_text()); lined = set(json.loads((ROOT / "my-film/voice/openers.json").read_text())["slugs"])
    print("days covered:", d["days"][0][0], "to", d["days"][-1][0])
    for k, v in groups(d, json.loads((ROOT / "my-film/films/queue.json").read_text()), lined).items():
        if not v: print(f"{k}: nothing yet"); continue
        mid = lambda i: sorted(x[i] for x in v)[len(v) // 2]; print(f"{k}: {len(v)} shorts, {100 * sum(x[0] * x[2] for x in v) / sum(x[2] for x in v):.0f}% stay, middle one watched {mid(1):.0f}%")
        for x in v: print(f"   {100 * x[0]:3.0f}%  {x[2]:6} views  watched {x[1]:4.0f}%  {x[3]}")
