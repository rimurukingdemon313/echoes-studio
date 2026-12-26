"""The understudy: records a script with Chatterbox (free, open source), copying the approved narrator.

    python imitate.py <film>.json <out.wav>

Runs only when Gemini has nothing left for the day. Every line is recorded a few times and the liveliest take that says
the right words stays. Slow: about ten times the length of the narration.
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
lines = json.loads(pathlib.Path(sys.argv[1]).read_text())["lines"]
ref = tempfile.gettempdir() + "/narrator.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-t", "14", "-i", HERE / "emu.m4a", "-ar", "24000", "-ac", "1", ref], check=True)
m = ChatterboxTurboTTS.from_pretrained(device="cpu"); m.prepare_conditionals(ref); ear = WhisperModel("small.en", compute_type="int8")
words = lambda t: re.findall(r"[a-z0-9]+", re.sub(r"\[.*?\]|<.*?>|['\u2019,]", "", t.lower()))


def wrong(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / max(1, len(a))


out = []
for n, (text, _) in enumerate(lines):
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
