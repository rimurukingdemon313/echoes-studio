"""Record one line several times and keep the liveliest take that says the right words.

    python direct.py <variant> <line number> <out dir>      one line
    python direct.py join <dir of takes> <out dir>          put the lines together
"""
import json, pathlib, re, subprocess, sys, time
import numpy as np, soundfile as sf

HERE = pathlib.Path(__file__).parent
# words, feeling (0.3 calm .. 1.1 wild), pause after in seconds
LINES = [("Okay, so, in 1932, Australia went to war, with birds!", 0.8, .25),
         ("Yeah. Birds! Big, angry, six foot tall, birds!", 1.0, .3),
         ("Twenty thousand emus walked in, and started eating all the wheat.", 0.6, .2),
         ("So what does the army do? They bring machine guns! For birds!", 0.95, .3),
         ("And the emus? Oh, they just ran! In every direction!", 1.0, .3),
         ("Then the gun jams. Of course it does. So they stick it on a truck, and guess what? The birds are faster than the truck!", 0.85, .4),
         ("So in December, the army just, went home. Final score? Emus, one. Australia, zero!", 0.7, .1)]
TAGS = {1: "[laugh] Yeah. Birds! Big, angry, six foot tall, birds!", 5: "Then the gun jams. [sigh] Of course it does. So they stick it on a truck, and guess what? The birds are faster than the truck! [laugh]"}
VARIANTS = {"a": ("turbo", "am_fenrir"), "b": ("turbo", "fenrir_wide"), "c": ("expressive", "fenrir_wide")}


def pitch(x, sr):
    import librosa
    f, voiced, _ = librosa.pyin(x, fmin=70, fmax=420, sr=sr, frame_length=2048)
    f = f[voiced & ~np.isnan(f)]
    return 12 * np.log2(f / np.median(f)) if len(f) > 10 else np.zeros(1)


def words(t):
    t = t.lower().replace("20,000", "twenty thousand").replace("6 foot", "six foot").replace("6-foot", "six foot").replace("six-foot", "six foot")
    t = re.sub(r"\b1\b", "one", re.sub(r"\b0\b", "zero", t))
    return re.findall(r"[a-z0-9]+", re.sub(r"\[.*?\]", "", t).replace("'", ""))


def errors(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / len(a)


if sys.argv[1] == "join":
    src, out = pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]); out.mkdir(exist_ok=True)
    for v in VARIANTS:
        parts = []
        for n, (_, _, gap) in enumerate(LINES):
            x, sr = sf.read(src / f"{v}-{n}.wav"); x = x * (0.09 / np.sqrt((x ** 2).mean())) * (1.12 if LINES[n][1] > 0.9 else 1.0)
            parts += [x, np.zeros(int(sr * gap))]
        sf.write("t.wav", np.concatenate(parts), sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "t.wav", "-af", "highpass=f=75,acompressor=threshold=-16dB:ratio=2:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", out / f"{v}.m4a"], check=True)
        print(v, f"{sum(map(len, parts)) / sr:.1f}s", " ".join(json.loads((src / f'{v}-{n}.json').read_text())["note"] for n in range(len(LINES))))
    sys.exit()

import torch
from faster_whisper import WhisperModel
variant, n, out = sys.argv[1], int(sys.argv[2]), pathlib.Path(sys.argv[3]); out.mkdir(exist_ok=True)
kind, ref = VARIANTS[variant]; text, feel, _ = LINES[n]
if kind == "turbo":
    from chatterbox.tts_turbo import ChatterboxTurboTTS as M
else:
    from chatterbox.tts import ChatterboxTTS as M
m = M.from_pretrained(device="cpu"); m.prepare_conditionals(str(HERE / f"{ref}.wav"), exaggeration=feel)
ear, best, t0 = WhisperModel("small.en", compute_type="int8"), None, time.time()
for take in range(8):
    if take >= 3 and time.time() - t0 > 260: break
    torch.manual_seed(100 * n + take)
    if kind == "turbo": x = m.generate(TAGS.get(n, text), temperature=0.8 + 0.05 * (take % 4))
    else: x = m.generate(text, exaggeration=feel + 0.05 * (take % 3), cfg_weight=0.3, temperature=0.8 + 0.05 * (take % 3))
    x = x.squeeze().numpy(); on = np.flatnonzero(np.abs(x) > 0.01); x = x[max(0, on[0] - 500):on[-1] + 2400]
    sf.write("take.wav", x, m.sr); wrong = errors(words(text), words(" ".join(s.text for s in ear.transcribe("take.wav")[0])))
    p = pitch(x, m.sr); pace = len(words(text)) / (len(x) / m.sr)
    score = min(p.std(), 6) - 12 * wrong - 2 * max(0, 2.0 - pace) - 2 * max(0, pace - 4.6)
    print(f"take {take}: pitch spread {p.std():.1f} semitones, wrong {wrong:.0%}, {pace:.1f} words/s, score {score:.1f}", flush=True)
    if best is None or score > best[0]: best = (score, x, f"[{p.std():.1f}st {wrong:.0%}]")
sf.write(out / f"{variant}-{n}.wav", best[1], m.sr); (out / f"{variant}-{n}.json").write_text(json.dumps({"note": best[2]}))
