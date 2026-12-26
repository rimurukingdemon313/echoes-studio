"""Auditions with Gemini text to speech. Needs GEMINI_API_KEY. Writes <out>/g-<voice>.m4a"""
import base64, json, os, pathlib, re, subprocess, sys, urllib.error, urllib.request

KEY = os.environ.get("GEMINI_API_KEY", "").strip()
if not KEY: sys.exit("NO KEY: the GEMINI_API_KEY secret is not saved yet")
out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True)
API = "https://generativelanguage.googleapis.com/v1beta/"


def call(path, body=None):
    r = urllib.request.Request(API + path, json.dumps(body).encode() if body else None, {"x-goog-api-key": KEY, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=180) as x: return json.load(x)
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, path.split("?")[0], e.read()[:700].decode(errors="replace")); return None


models = [m["name"] for m in (call("models?pageSize=200") or {"models": []})["models"] if "tts" in m["name"]]
print("speech models:", models)
order = sorted(models, key=lambda m: ("lite" in m, "pro" in m, [-float(x) for x in re.findall(r"\d+\.\d+", m)]))
PROMPT = """Read this out loud as a funny young man in his early twenties telling his best friend an unbelievable true story. He is having a great time: his pitch jumps up when he is amazed, drops low for the punchline, he speeds up when it gets exciting, slows down before a joke, and laughs for real. Never an announcer, never flat, no two sentences with the same melody.

(leaning in, like a secret) Okay, so, in 1932, Australia went to war... with birds.
(cracking up) Yeah. BIRDS! Big, angry, six foot tall birds!
(casual, quick) Twenty thousand emus walked in, and started eating all the wheat.
(amazed, voice climbing) So what does the army do? They bring MACHINE GUNS! For birds!
(laughing) And the emus? Oh, they just ran! In every direction!
(deadpan, slow) Then the gun jams. Of course it does. (speeding up) So they stick it on a truck, and guess what? (delighted) The birds are faster than the truck!
(mock serious) So in December, the army just... went home. (big finish) Final score? Emus: one. Australia... zero!"""
for voice in ("Puck", "Fenrir", "Sadachbia"):
    for model in order[:4]:
        a = call(f"{model}:generateContent", {"contents": [{"parts": [{"text": PROMPT}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}})
        try: part = next(p["inlineData"] for p in a["candidates"][0]["content"]["parts"] if "inlineData" in p)
        except (TypeError, KeyError, IndexError, StopIteration): print(voice, model, "gave no audio:", str(a)[:300]); continue
        rate = (re.search(r"rate=(\d+)", part["mimeType"]) or [0, "24000"])[1]; raw = base64.b64decode(part["data"])
        src = ["-i", "-"] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", rate, "-ac", "1", "-i", "-"]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src, "-af", "highpass=f=70,loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", out / f"g-{voice}.m4a"], input=raw, check=True)
        print("OK", voice, model, part["mimeType"], len(raw)); break
