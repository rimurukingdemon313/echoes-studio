"""The understudy: records a script with Chatterbox (free, open source), copying the approved narrator.

    python imitate.py <film>.json <out.wav>

Runs only when Gemini has nothing left for the day. For every line it looks through all our earlier recordings of the same
narrator for the lines spoken with the most similar feeling ("whisper", "shouted", "deadpan") and copies how THOSE sound.
Every line is recorded a few times and the liveliest take that says the right words stays.
"""
import json, os, pathlib, re, subprocess, sys, tempfile, time
HERE, ENV = pathlib.Path(__file__).parent, pathlib.Path(tempfile.gettempdir()) / "understudy"
if "UNDERSTUDY" not in os.environ:
    py = ENV / "bin/python"
    if not py.exists():
        subprocess.run([sys.executable, "-m", "venv", ENV], check=True)
        subprocess.run([py, "-m", "pip", "install", "-q", "torch==2.6.0", "torchaudio==2.6.0", "--index-url", "https://download.pytorch.org/whl/cpu"], check=True)
        subprocess.run([py, "-m", "pip", "install", "-q", "setuptools<81", "chatterbox-tts==0.1.7", "faster-whisper", "soundfile"], check=True)
    sys.exit(subprocess.run([py, *sys.argv], env={**os.environ, "UNDERSTUDY": "1"}).returncode)

import librosa, numpy as np, soundfile as sf, torch
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
script = json.loads(pathlib.Path(sys.argv[1]).read_text()); lines, speaker = script["lines"], script.get("speaker", "Puck")
SR = 24000; library = []  # every line this narrator has spoken: (words of its feeling, sound)
for t in sorted(HERE.glob("*.times.json")):
    n = t.name[:-11]; times = json.loads(t.read_text()); old = json.loads((HERE / f"{n}.json").read_text())
    if old.get("speaker", "Puck") != speaker or times.get("by") or not (HERE / f"{n}.m4a").exists(): continue  # never copy a copy
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", HERE / f"{n}.m4a", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    for (_, feel), (a, b) in zip(old["lines"], times["lines"]):
        if b - a > 0.6: library.append((set(re.findall(r"[a-z]{4,}", feel.lower())), x[max(0, int((a - 0.05) * SR)):int((b + 0.08) * SR)]))
if sum(len(x) for _, x in library) < 12 * SR: sys.exit(f"too few recordings of {speaker} to copy")
rare = {w: 1 / sum(w in f for f, _ in library) ** 0.5 for f, _ in library for w in f}


def like(feel, path):
    """A reference of about ten seconds: the earlier lines that feel most like this one."""
    want = set(re.findall(r"[a-z]{4,}", feel.lower())); got = []
    for f, x in sorted(library, key=lambda l: -sum(rare[w] for w in want & l[0])):
        got += [x, np.zeros(int(0.18 * SR), np.float32)]
        if sum(map(len, got)) > 9 * SR: break
    sf.write(path, np.concatenate(got)[:14 * SR], SR); return path


m = ChatterboxTurboTTS.from_pretrained(device="cpu"); ear = WhisperModel("small.en", compute_type="int8")
words = lambda t: re.findall(r"[a-z0-9]+", re.sub(r"\[.*?\]|<.*?>|['\u2019,]", "", t.lower()))


def wrong(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / max(1, len(a))


out = []
for n, (text, feel) in enumerate(lines):
    m.prepare_conditionals(like(feel, tempfile.gettempdir() + "/narrator.wav"))
    say, best = re.sub(r"<(\w+)>", r"[\1]", text), None
    for take in range(3):
        torch.manual_seed(100 * n + take); x = m.generate(say, temperature=0.8 + 0.06 * take).squeeze().numpy()
        on = np.flatnonzero(np.abs(x) > 0.01)
        if not len(on): continue
        x = x[max(0, on[0] - 400):on[-1] + 2400]; y = librosa.resample(x, orig_sr=m.sr, target_sr=16000).astype(np.float32)
        bad = wrong(words(text), words(" ".join(s.text for s in ear.transcribe(y)[0])))
        f, v, _ = librosa.pyin(y, fmin=70, fmax=420, sr=16000); f = f[v & ~np.isnan(f)]; life = (12 * np.log2(f / np.median(f))).std() if len(f) > 10 else 0
        score = min(life, 6) - 12 * bad; print(f"line {n} take {take}: wrong {bad:.0%}, pitch spread {life:.1f}", flush=True)
        if best is None or score > best[0]: best = (score, x)
    x = best[1]; out += [x * (0.09 / np.sqrt((x ** 2).mean())), np.zeros(int(m.sr * 0.35))]
sf.write(sys.argv[2], np.concatenate(out), m.sr)
