"""Is every entry in queue.json fit to publish?   python my-film/films/check.py"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent; bad = []
sys.path.insert(0, str(ROOT.parent / "studio")); from adapt import FAMILIES
root = "".join(p.read_text() for p in (ROOT / "src").glob("*.tsx")); seen = set(); out = json.loads((ROOT.parent / "studio/published.json").read_text())
for e in json.loads((HERE / "queue.json").read_text()):
    def no(why): bad.append(f"{e.get('slug')}: {why}")
    miss = {"slug", "comp", "kind", "frames", "audio", "title", "description", "tags"} - set(e)
    if miss: no(f"missing {sorted(miss)}"); continue
    if not re.fullmatch(r"[a-z0-9-]{3,60}", e["slug"]) or e["slug"] in seen: no("bad or repeated slug")
    seen.add(e["slug"])
    for f in ("comp", "audio", "thumb", "voice"):
        if f in e and not re.fullmatch(r"[A-Za-z0-9_-]+", e[f]): no(f"bad {f}")
    if e["kind"] not in ("film", "short"): no("kind must be film or short")
    if e["kind"] == "film" and "thumb" not in e: no("a film needs a thumb")
    if e["kind"] == "short" and e.get("family") not in FAMILIES: no(f"family must be one of {FAMILIES}")
    if e["kind"] == "short" and e["frames"] > 1770: no("a short must be under 59 seconds")
    if e["kind"] == "short" and not 1 <= len(e.get("hook", "ok")) <= 24: no("the hook, the words on screen at the start, must be 1 to 24 letters")
    if e["kind"] == "short" and e["slug"] not in out and "egg" not in e: no('a short needs "egg", the frame at which the golden egg looks in (0 for none)')
    if e.get("egg") and not (90 <= e["egg"] <= e["frames"] - 60 and "golden egg" in e["description"]): no("the egg must come after frame 90, end before the last second, and be in the description")
    if "timer" in e and abs(e["frames"] / 30 / e.get("speed", 1) - e["timer"]) > 0.35: no("the countdown must match the length")
    if not 1 <= e.get("speed", 1) <= 1.25: no("speed must be 1 to 1.25")
    if not (ROOT / "sound" / f"{e['audio']}.py").exists(): no("its sound file is missing")
    if not e.get("silent") and ("voice" not in e or not (ROOT / "voice" / f"{e['voice']}.times.json").exists()): print(f"{e['slug']}: waits, its narration is not recorded")
    if e["comp"] not in root: no("its composition is not in src/")
    if len(e["title"]) > 95 or "<" in e["title"] + e["description"]: no("title too long, or < in the text")
    if len(e["description"].encode()) > 4900 or not ("http" in e["description"] or e["description"].startswith("Not a true story.")): no("description too long, or neither sourced nor marked as invented")
    if re.search(r"[\u0600-\u06ff]", e["title"] + e["description"] + "".join(e["tags"])): no("public text must be English")
    if sum(len(t) + 3 for t in e["tags"]) > 480: no("too many tags")
    if m := re.search(r"\b(kids?|children|toddlers?|nursery|toys?|preschool|roblox|minecraft|disney|pixar|marvel|pok[eé]mon|lego|gojo|sukuna|naruto|mrbeast)\b", " ".join([e["title"], e.get("hook", ""), *e["tags"]]), re.I): no(f"{m[0]!r} in the title, hook or tags: not for children, no famous names")
loc = json.loads((HERE / "titles.json").read_text())
for s, t in loc["titles"].items():
    if s not in seen: bad.append(f"titles.json: {s} is not in the queue")
    for l, x in t.items():
        if l not in loc["description"] or not 1 <= len(x) <= 70 or "<" in x or "#" in x: bad.append(f"titles.json: {s} {l}")
print("\n".join(bad) or f"{len(seen)} entries OK"); sys.exit(bool(bad))
