"""Lay a mini story out around its recording: one picture per spoken line.

    python films/layout.py <name> ...

Reads voice/<name>.json ("pad": {"line number": [frames before, frames after]} where a line needs more room) and
voice/<name>.times.json. Writes "at" (first frame of each line) and "len" (length of each picture, in half beats).
"""
import json, math, pathlib, sys
V = pathlib.Path(__file__).parent.parent / "voice"
for n in sys.argv[1:]:
    p = V / f"{n}.json"; s = json.loads(p.read_text()); t = json.loads((V / f"{n}.times.json").read_text()); at, ln, now, last = [], [], 0, len(s["lines"]) - 1
    for i, (a, b) in enumerate(t["lines"]):
        pre, post = s.get("pad", {}).get(str(i), [3 if i == 0 else 5, 36 if i == last else 8])
        at.append(now + pre); ln.append(math.ceil((pre + (b - a) * 30 + post) / 15) * 15); now += ln[-1]
    head = {"at": at, "len": ln, **{k: s[k] for k in ("speaker", "tone", "pad") if k in s}, "hide": s.get("hide", [])}
    p.write_text("{" + ",\n ".join(f'"{k}": {json.dumps(v)}' for k, v in head.items()) + ',\n "lines": [\n' + ",\n".join("  " + json.dumps(l, ensure_ascii=False) for l in s["lines"]) + "\n]}\n")
    print(n, now, "frames,", round(now / 30, 1), "s, pictures start at", [sum(ln[:i]) for i in range(len(ln))])
