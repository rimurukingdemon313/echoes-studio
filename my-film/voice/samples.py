"""Voice auditions: python samples.py <turbo|expressive> <out dir>"""
import json, pathlib, subprocess, sys, time
import numpy as np, soundfile as sf, torch

HERE = pathlib.Path(__file__).parent
kind, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
LINES = ["In 1932, Australia went to war... with birds.",
         "Yes. Birds!",
         "Twenty thousand emus walked in, and ate all the wheat.",
         "So the army showed up, with machine guns.",
         "And the emus had a plan too. Run!",
         "Then the gun jammed. Of course it did.",
         "So they put it on a truck! And the birds, were faster than the truck.",
         "In December, the army went home.",
         "The final score? Emus, one. Australia, zero."]
if kind == "turbo":
    from chatterbox.tts_turbo import ChatterboxTurboTTS as M
    LINES[1] = "[chuckle] Yes. Birds!"; LINES[5] = "Then the gun jammed. [sigh] Of course it did."
    takes = {"default": (None, {}), "puck": ("am_puck", {}), "fenrir": ("am_fenrir", {})}
else:
    from chatterbox.tts import ChatterboxTTS as M
    hot = {"exaggeration": 0.75, "cfg_weight": 0.35, "temperature": 0.8}
    takes = {"default": (None, hot), "puck": ("am_puck", hot), "fenrir": ("am_fenrir", hot)}
torch.manual_seed(7); m = M.from_pretrained(device="cpu"); start = m.conds
for name, (ref, kw) in takes.items():
    m.conds = start
    if ref: m.prepare_conditionals(str(HERE / f"{ref}.wav"), exaggeration=kw.get("exaggeration", 0.5))
    t0, parts = time.time(), []
    for line in LINES:
        x = m.generate(line, **kw).squeeze().numpy()
        loud = np.flatnonzero(np.abs(x) > 0.01); x = x[max(0, loud[0] - 600):loud[-1] + 2400]
        parts += [x, np.zeros(int(m.sr * 0.16))]
    x = np.concatenate(parts); f = out / f"{kind}-{name}.wav"; sf.write(f, x, m.sr)
    print(f"{f.name}: {len(x) / m.sr:.1f}s of speech in {time.time() - t0:.0f}s")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-af", "highpass=f=75,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=3,loudnorm=I=-15:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", f.with_suffix(".m4a")], check=True)
from faster_whisper import WhisperModel
w = WhisperModel("base.en", compute_type="int8")
for f in sorted(out.glob("*.wav")):
    print(f.name, "HEARD:", " ".join(s.text.strip() for s in w.transcribe(str(f))[0])); f.unlink()
