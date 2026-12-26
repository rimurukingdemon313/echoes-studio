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


# what is said, and how. The "how" goes in its own field, or it gets read out loud.
LINES = [("Okay, so, in 1932, Australia went to war... with birds.", "young guy telling his best friend a secret, amused, slowing down before the last word"),
         ("Yeah. BIRDS! <laugh> Big, angry, six foot tall birds!", "cracking up, delighted, pitch jumping up"),
         ("Twenty thousand emus walked in, and started eating all the wheat.", "casual, quick, playful"),
         ("So what does the army do? They bring MACHINE GUNS! For birds!", "amazed, voice climbing higher and higher"),
         ("And the emus? Oh, they just ran! In every direction!", "laughing while talking, excited, fast"),
         ("Then the gun jams. <sigh> Of course it does.", "deadpan, low and slow"),
         ("So they stick it on a truck, and guess what? The birds are faster than the truck!", "speeding up with excitement, thrilled at the end"),
         ("So in December, the army just... went home.", "mock serious, quiet"),
         ("Final score? Emus: one. Australia... zero!", "sports announcer joke, big happy finish")]
WHOLE = "funny man in his early twenties telling his best friend an unbelievable true story, having a great time, lively changing melody, laughs for real, never an announcer"
SAID = " ".join(re.sub(r"<.*?>", "", t) for t, _ in LINES)
words = lambda t: re.findall(r"[a-z0-9]+", t.lower().replace("20,000", "twenty thousand").replace("6 foot", "six foot").replace("6-foot", "six foot"))


def shapes():
    yield "a style for every line", [{"text": t, "speechMetadata": {"style": st}} for t, st in LINES]
    yield "one style", [{"text": " ".join(t for t, _ in LINES), "speechMetadata": {"style": WHOLE}}]


from faster_whisper import WhisperModel
import numpy as np
ear = WhisperModel("small.en", compute_type="int8")
good = None
for voice in ("Puck", "Fenrir", "Sadachbia"):
    for name, parts in shapes():
        if good and name != good: continue
        a = call("models/gemini-3.8-flash-tts:generateContent", {"contents": [{"role": "user", "parts": parts}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}})
        try: got = [p["inlineData"] for p in a["candidates"][0]["content"]["parts"] if "inlineData" in p]; got[0]
        except (TypeError, KeyError, IndexError): print(voice, name, "gave no audio:", str(a)[:300]); continue
        pcm = b""
        for g in got:
            raw = base64.b64decode(g["data"]); src = ["-i", "-"] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-"]
            pcm += subprocess.run(["ffmpeg", "-loglevel", "error", *src, "-ar", "48000", "-ac", "1", "-f", "s16le", "-"], input=raw, capture_output=True, check=True).stdout
        x = np.frombuffer(pcm, np.int16).astype(np.float32)[::3] / 32768
        heard = " ".join(z.text.strip() for z in ear.transcribe(x)[0]); extra = len(words(heard)) - len(words(SAID))
        print(f"{voice}, {name}: {len(pcm) / 96000:.1f}s, {extra:+d} words. HEARD: {heard}")
        if abs(extra) > 8: continue
        good = name
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "highpass=f=70,loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", out / f"g-{voice}.m4a"], input=pcm, check=True)
        break
