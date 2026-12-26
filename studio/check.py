"""Check scripts against their research packs. Needs only Python.

    python studio/check.py [slug ...]
"""
import json, pathlib, re, sys


def check(script, pack):
    """Refuse a script that is too thin or that names images we cannot credit."""
    known = {i["file"] for i in pack["images"]}
    paras = [p for c in script["chapters"] for p in c["paragraphs"]]
    words = sum(len(p["text"].split()) for p in paras)
    bad = sorted({i for p in paras for i in p["images"]} - known)
    errors = []
    if script["thumbnail"]["image"] not in known:
        bad.append(script["thumbnail"]["image"])
    if bad:
        errors.append(f"images not in the research pack: {bad}")
    if any(not p["images"] for p in paras):
        errors.append("a paragraph has no image")
    if words < 1000:
        errors.append(f"only {words} words")
    if len(script["chapters"]) < 3:
        errors.append("fewer than 3 chapters")
    if words > 1900:
        errors.append(f"{words} words is over 15 minutes, which needs a phone-verified channel")
    if re.search(r"[\u2014\u2013*#_]|https?:", " ".join(p["text"] for p in paras)):
        errors.append("dashes, markup or links in the narration; write plain sentences for the voice")
    if len(script["title"]) > 95 or re.search("[<>]", script["title"] + script["summary"]):
        errors.append("title too long, or < > in the text")
    if errors:
        sys.exit("SCRIPT REJECTED: " + "; ".join(errors))
    return words


if __name__ == "__main__":
    here = pathlib.Path(__file__).parent
    for slug in sys.argv[1:] or [p.stem for p in sorted((here / "scripts").glob("*.json"))]:
        script, pack = (json.loads((here / d / f"{slug}.json").read_text()) for d in ("scripts", "research"))
        used = {i for c in script["chapters"] for p in c["paragraphs"] for i in p["images"]}
        print(f"{slug}: ok, {check(script, pack)} words, {len(used)} different images")
