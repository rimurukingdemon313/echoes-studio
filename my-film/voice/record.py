"""Record a film's narration and find out when every word is said.

    python record.py <film>

Reads <film>.json: {"at": [frame each line starts], "hide": [lines without captions, because a speech bubble
or the title shows them], "lines": [[words, feeling], ...]}. Writes <film>.m4a and <film>.times.json:
{"seconds": length, "lines": [[start, end], ...], "words": [[word, start, end, line], ...]}.
When every Gemini model is used up for the day, imitate.py records it with a free voice that copies the approved one.
An existing .m4a is kept and only timed; delete it to record again. Needs GEMINI_API_KEY to record.
Feelings go in their own field: written into the words, they get read out loud.
"""
import base64, difflib, json, os, pathlib, re, subprocess, sys, time, urllib.error, urllib.request
import numpy as np

HERE = pathlib.Path(__file__).parent
# The same voice in several models. Each has its own free daily allowance; the approved one comes first.
MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
film = sys.argv[1]
SCRIPT = json.loads((HERE / f"{film}.json").read_text()); LINES = SCRIPT["lines"]; SOUND = HERE / f"{film}.m4a"
VOICE = SCRIPT.get("speaker", "Puck")  # Puck is the channel's narrator; epic stories may name another of Gemini's voices
TONE = SCRIPT.get("tone", "Read this like a lively young man telling his best friend a crazy true story. Whisper, laugh, get excited, and change your tone with every sentence")
shown = [(w, n) for n, (t, _) in enumerate(LINES) for w in re.sub(r"<.*?>", " ", t).split() if re.search(r"\w", w)]


def plain(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower()); return dict(zip("0 1 2 3 4 5 6 7 8 9 10 11 12 100".split(), "zero one two three four five six seven eight nine ten eleven twelve hundred".split())).get(w, w)


class Spent(Exception): pass


def ask(model, lines):
    parts = [{"text": t, "speechMetadata": {"style": s}} for t, s in lines]
    if "3.8" not in model:  # older models take one instruction in front of the words
        parts = [{"text": TONE + ":\n\n" + "\n".join(re.sub(r"\s*<.*?>\s*", " ", t).strip() for t, _ in lines)}]
    body = {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", json.dumps(body).encode(),
                               {"x-goog-api-key": os.environ["GEMINI_API_KEY"].strip(), "Content-Type": "application/json"})
    for wait in (20, 65, 0):
        try:
            with urllib.request.urlopen(r, timeout=300) as x: a = json.load(x)
            pcm = b""
            for p in a["candidates"][0]["content"]["parts"]:
                if "inlineData" in p:
                    raw = base64.b64decode(p["inlineData"]["data"]); src = ["-i", "-"] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-"]
                    pcm += subprocess.run(["ffmpeg", "-loglevel", "error", *src, "-ar", "48000", "-ac", "1", "-f", "s16le", "-"], input=raw, capture_output=True, check=True).stdout
            if pcm: return pcm
            print("no audio:", str(a)[:300])
        except urllib.error.HTTPError as e:
            text = " ".join(e.read().decode(errors="replace").split()); print(model, "HTTP", e.code, text[:420])
            if e.code in (400, 403, 404) or (e.code == 429 and ("per day" in text or "limit: 0" in text)): raise Spent(model)
            if e.code not in (429, 500, 503): sys.exit(1)
        except (KeyError, IndexError): print("no audio:", str(a)[:300])
        time.sleep(wait)
    raise Spent(model)


def record():
    n = -(-len(LINES) // 14); size = -(-len(LINES) // n)  # long scripts in even pieces, so the voice does not drift
    while MODELS:
        try:
            pcm = b"".join(ask(MODELS[0], LINES[i:i + size]) for i in range(0, len(LINES), size)); print("recorded with", MODELS[0]); return pcm
        except Spent as e: print("::notice::no recording from", e); MODELS.pop(0)
    if VOICE != "Puck": print("::warning::Gemini is used up for today; the free voice cannot do this speaker, so it waits for tomorrow"); sys.exit(0)
    print("::warning::Gemini is used up for today, so the free voice records this one", flush=True)
    subprocess.run([sys.executable, HERE / "imitate.py", HERE / f"{film}.json", "/tmp/imitation.wav"], check=True)
    return subprocess.run(["ffmpeg", "-loglevel", "error", "-i", "/tmp/imitation.wav", "-ar", "48000", "-ac", "1", "-f", "s16le", "-"], capture_output=True, check=True).stdout


from faster_whisper import WhisperModel
ear = WhisperModel("small.en", compute_type="int8")


def listen():
    """Listen without a hint first. Whisper can take a hint for words already said and skip them, so it is only the second try."""
    a = hear(None)
    if a[0]: return a
    b = hear(" ".join(w for w, _ in shown)[:600]); return b if b[0] else a


def hear(hint):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", SOUND, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    said = [(plain(q), w.start, w.end) for s in ear.transcribe(x, word_timestamps=True, initial_prompt=hint, condition_on_previous_text=False)[0] for w in s.words for q in w.word.split()]
    said = [z for w in said for z in ([("twenty", w[1], (w[1] + w[2]) / 2), ("thousand", (w[1] + w[2]) / 2, w[2])] if w[0] == "20000" else [("1100", w[1], w[2])] if w[0] == "elevenhundred" else [w]) if z[0]]
    want = [plain(w) for w, _ in shown]; m = difflib.SequenceMatcher(None, want, [w for w, _, _ in said], autojunk=False)
    at = [None] * len(want)
    for a, b, k in m.get_matching_blocks():
        for i in range(k): at[a + i] = said[b + i][1:]
    print("missed:", [w for w, t in zip(want, at) if t is None])
    print(f"{len(x) / 16000:.1f}s, {sum(t is not None for t in at)}/{len(want)} words matched, {len(said)} heard:", " ".join(w for w, _, _ in said))
    ok = sum(t is not None for t in at) / len(want) > .9 and len(said) - len(want) <= max(3, len(want) * .04)
    for i, t in enumerate(at):  # a word it missed sits between its neighbours
        if t is None:
            j = next((j for j in range(i, len(at)) if at[j]), None); p = at[i - 1][1] if i else 0.0; q = at[j][0] if j is not None else len(x) / 16000
            at[i] = (p, p + max(.05, (q - p) / ((j if j is not None else len(at)) - i + 1)))
    return ok, len(x) / 16000, at


for attempt in range(3):
    fresh = not SOUND.exists()
    if fresh:
        pcm = record()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "highpass=f=70,loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", SOUND], input=pcm, check=True)
    ok, seconds, at = listen()
    if ok: break
    if not fresh: sys.exit("the recording does not match the script")
    SOUND.unlink()
else: sys.exit("three recordings in a row did not match the script")
r = lambda v: round(float(v), 3)
lines = [[r(min(t[0] for t, (_, k) in zip(at, shown) if k == n)), r(max(t[1] for t, (_, k) in zip(at, shown) if k == n))] for n in range(len(LINES))]
(HERE / f"{film}.times.json").write_text(json.dumps({"seconds": r(seconds), "lines": lines, "words": [[w, r(t[0]), r(t[1]), n] for (w, n), t in zip(shown, at)]}, ensure_ascii=False) + "\n")
print("lines:", lines)
