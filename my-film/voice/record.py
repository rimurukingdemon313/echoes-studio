"""Record a film's narration and find out when every word is said.

    python record.py <film>

Reads <film>.json: {"at": [frame each line starts], "hide": [lines without captions, because a speech bubble
or the title shows them], "lines": [[words, feeling], ...]}. Writes <film>.m4a and <film>.times.json:
{"seconds": length, "lines": [[start, end], ...], "words": [[word, start, end, line], ...]}.
An existing .m4a is kept and only timed; delete it to record again. Needs GEMINI_API_KEY to record.
Feelings go in their own field: written into the words, they get read out loud.
"""
import base64, difflib, json, os, pathlib, re, subprocess, sys, time, urllib.error, urllib.request
import numpy as np

HERE, VOICE, MODEL = pathlib.Path(__file__).parent, "Puck", "models/gemini-3.8-flash-tts"
film = sys.argv[1]
LINES = json.loads((HERE / f"{film}.json").read_text())["lines"]; SOUND = HERE / f"{film}.m4a"
shown = [(w, n) for n, (t, _) in enumerate(LINES) for w in re.sub(r"<.*?>", " ", t).split() if re.search(r"\w", w)]


def plain(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower()); return dict(zip("0 1 2 3 4 5 6 7 8 9 10 11 12 100".split(), "zero one two three four five six seven eight nine ten eleven twelve hundred".split())).get(w, w)


def ask(lines):
    body = {"contents": [{"role": "user", "parts": [{"text": t, "speechMetadata": {"style": s}} for t, s in lines]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/{MODEL}:generateContent", json.dumps(body).encode(),
                               {"x-goog-api-key": os.environ["GEMINI_API_KEY"].strip(), "Content-Type": "application/json"})
    for wait in (30, 65, 0):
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
            print("HTTP", e.code, " ".join(e.read().decode(errors="replace").split())[:1500])
            if e.code not in (429, 500, 503): sys.exit(1)
        except (KeyError, IndexError): print("no audio:", str(a)[:300])
        time.sleep(wait)
    sys.exit("Gemini gave no audio")


from faster_whisper import WhisperModel
ear = WhisperModel("small.en", compute_type="int8")


def listen():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", SOUND, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    said = [(plain(q), w.start, w.end) for s in ear.transcribe(x, word_timestamps=True, initial_prompt=" ".join(w for w, _ in shown)[:600])[0] for w in s.words for q in w.word.split()]
    said = [z for w in said for z in ([("twenty", w[1], (w[1] + w[2]) / 2), ("thousand", (w[1] + w[2]) / 2, w[2])] if w[0] == "20000" else [w]) if z[0]]
    want = [plain(w) for w, _ in shown]; m = difflib.SequenceMatcher(None, want, [w for w, _, _ in said], autojunk=False)
    at = [None] * len(want)
    for a, b, k in m.get_matching_blocks():
        for i in range(k): at[a + i] = said[b + i][1:]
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
        # long scripts in pieces, so the voice does not drift
        pcm = b"".join(ask(LINES[i:i + 14]) for i in range(0, len(LINES), 14))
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
