"""Instruments and effects made from nothing but maths: no licence to get wrong.

Every time is in frames (30 a second). 120 beats a minute, so one beat is 15 frames.
Start a film with `song(length_in_frames)`, place sounds with `put`, end with `save("name")`.
"""
import json, pathlib, subprocess, wave
import numpy as np

SR, FPS = 44100, 30
rng = np.random.default_rng(7)
mix, talk, LEN = None, None, 0


def song(frames):
    global mix, talk, LEN
    LEN = frames; mix = np.zeros((int(SR * LEN / FPS) + SR * 3, 2)); talk = None


def put(at, x, vol=1.0, pan=0.0):
    i = int(at / FPS * SR)
    x = x[: len(mix) - i] * vol
    mix[i:i + len(x), 0] += x * np.sqrt((1 - pan) / 2) * 1.414
    mix[i:i + len(x), 1] += x * np.sqrt((1 + pan) / 2) * 1.414


def t(sec): return np.arange(int(sec * SR)) / SR
def hz(note): return 440 * 2 ** ((note - 69) / 12)


def low(x, cut):
    """Gentle low pass."""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (f / cut) ** 4), len(x))


def high(x, cut): return x - low(x, cut)


def pluck(note, sec=0.7, bright=0.5):
    """Karplus-Strong string."""
    n = int(SR / hz(note)); total = int(sec * SR)
    buf = low(rng.uniform(-1, 1, n), 1500 + 6000 * bright)
    out = np.zeros(total)
    for i in range(0, total, n):
        m = min(n, total - i); out[i:i + m] = buf[:m]
        buf = 0.996 * (0.5 * buf + 0.5 * np.roll(buf, 1))
    return out / (abs(out).max() + 1e-9) * np.exp(-t(sec)[:total] * 3.2)


def tuba(note, sec=0.34):
    x = t(sec); w = 2 * np.pi * hz(note) * x
    return (np.sin(w) + .5 * np.sin(2 * w) + .22 * np.sin(3 * w)) * np.minimum(1, x * 60) * np.exp(-x * 6) * .7


def brass(note, sec, bend=0.0, wob=0.0):
    x = t(sec); f = hz(note) * 2 ** ((bend * (x / sec) ** 2 + wob * np.sin(2 * np.pi * 5.5 * x) * np.minimum(1, x * 3)) / 12)
    p = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * p) / k ** 1.15 for k in range(1, 9))
    return low(y, 2300) * np.minimum(1, x * 28) * np.minimum(1, (sec - x) * 14) * .4


def whistle(note, sec, frm=None):
    x = t(sec); g = np.minimum(1, x * 9); n = (frm or note) + (note - (frm or note)) * g + .22 * np.sin(2 * np.pi * 5.6 * x)
    y = np.sin(2 * np.pi * np.cumsum(hz(n)) / SR) + .03 * high(rng.normal(size=len(x)), 2500)
    return y * np.minimum(1, x * 20) * np.minimum(1, (sec - x) * 9) * .5


def thump(f0=120, f1=45, sec=.3): x = t(sec); return np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-x * 28)) / SR) * np.exp(-x * 11)
def snare(sec=.13): x = t(sec); return high(rng.normal(size=len(x)), 1400) * np.exp(-x * 32) * .33 + np.sin(2 * np.pi * 190 * x) * np.exp(-x * 40) * .4
def tick(sec=.05): x = t(sec); return high(rng.normal(size=len(x)), 5500) * np.exp(-x * 90) * .4
def bubble(f0=420, f1=1100, sec=.11): x = t(sec); return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (x / sec) ** .6) / SR) * np.sin(np.pi * x / sec) ** .6
def shot(): x = t(.13); return (low(rng.normal(size=len(x)), 3800) * np.exp(-x * 42) * 1.0 + np.sin(2 * np.pi * 95 * x) * np.exp(-x * 30))
def boing(sec=.9): x = t(sec); return np.sin(2 * np.pi * np.cumsum(230 + 130 * np.sin(2 * np.pi * (11 - 5 * x) * x) * np.exp(-x * 1.4)) / SR) * np.exp(-x * 3.6)
def swish(sec=.3): x = t(sec); n = rng.normal(size=len(x)); return high(low(n, 5200), 900) * np.sin(np.pi * x / sec) ** 2 * .6
def clank(): x = t(.4); return sum(np.sin(2 * np.pi * f * x) * np.exp(-x * d) for f, d in ((523, 14), (1340, 20), (2210, 26), (3170, 34))) * .3
def boom():
    """The low drumming note a real emu makes in its throat."""
    x = t(.42); return (np.sin(2 * np.pi * 88 * x) + .35 * np.sin(2 * np.pi * 176 * x)) * np.minimum(1, x * 40) * np.exp(-x * 7) * (1 + .3 * np.sin(2 * np.pi * 19 * x))


C, D, E, F, G, A, B = 60, 62, 64, 65, 67, 69, 71
def oompah(a, b, chords, vol=1.0):
    """Bass on the beat, two plucked notes off it."""
    for i, at in enumerate(np.arange(a, b, 15)):
        r, th = chords[(i // 2) % len(chords)]
        put(at, tuba(r - 24 + (7 if i % 2 else 0)), .42 * vol)
        for d in (0, th, 7): put(at + 7.5, pluck(r + d, .25, .4), .16 * vol, .25)
def tune(at, notes, vol=.42, up=0, pan=-.2):
    """(note, beats) pairs; None is a rest."""
    for n, b in notes:
        if n: put(at, pluck(n + up, min(1.1, .35 + b * .4), .8), vol, pan)
        at += b * 15


def say(film):
    """Put the narrator in: every line of voice/<film>.json starts at its frame in `at`."""
    global talk
    here = pathlib.Path(__file__).resolve().parents[1] / "voice"
    at, times = json.loads((here / f"{film}.json").read_text())["at"], json.loads((here / f"{film}.times.json").read_text())["lines"]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", here / f"{film}.m4a", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float); talk, busy = np.zeros(len(mix)), 0
    for n, (a, b) in enumerate(times):
        a0, b0 = max(0, a - .06), min(b + .5, times[n + 1][0] - .08 if n + 1 < len(times) else len(x) / SR)
        y = x[int(a0 * SR):int(b0 * SR)].copy(); e = min(400, len(y) // 4); y[:e] *= np.linspace(0, 1, e); y[-e:] *= np.linspace(1, 0, e)
        i = max(0, int((at[n] / FPS - (a - a0)) * SR)); assert at[n] / FPS >= busy, f"line {n} starts while line {n - 1} is still talking (free from frame {busy * FPS:.0f})"
        busy = at[n] / FPS + b - a; assert busy <= LEN / FPS, f"line {n} runs past the end"
        y = y[:len(talk) - i]; talk[i:i + len(y)] += y


def save(name, tail=1.0):
    """A small room, an even level, the music under the narrator, then public/<name>.wav."""
    room = np.zeros_like(mix)
    for ms, g in ((23, .16), (37, .13), (61, .09), (89, .06)): n = int(SR * ms / 1000); room[n:] += mix[:-n, ::-1] * g
    n = int(SR * LEN / FPS); out = (mix + room)[:n]
    out = np.tanh(out / np.percentile(abs(out), 99.7) * .95) * .84
    if talk is not None:
        y = talk[:n] / np.percentile(abs(talk[abs(talk) > 1e-3]), 99.5) * .8; w = SR // 4
        near = np.convolve((abs(y) > .03).astype(float)[::21], np.ones(w // 21) / (w // 21), "same"); near = np.interp(np.arange(n), np.arange(len(near)) * 21, np.minimum(1, near * 3))
        out = np.tanh(out * (.62 - .44 * near)[:, None] + y[:, None]) * .93
    q = int(SR * tail)  # seconds of fade at the end; short when the last sound is the joke
    if q: out[-q:] *= np.linspace(1, 0, q)[:, None]
    path = pathlib.Path(__file__).resolve().parents[1] / "public" / f"{name}.wav"
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes())
    print(path, round(len(out) / SR, 1), "s")


# ---------- players shared by the mini stories
def xylo(note, sec=.35):
    x = t(sec); return (np.sin(2 * np.pi * hz(note) * x) + .4 * np.sin(2 * np.pi * hz(note) * 3.93 * x) * np.exp(-x * 40)) * np.exp(-x * 13) * .5
def reedy(note, sec):
    """A clarinet."""
    x = t(sec); p = 2 * np.pi * np.cumsum(hz(note) * (1 + .006 * np.sin(2 * np.pi * 5 * x))) / SR
    return low(sum(np.sin(h * p) / h ** 1.15 for h in (1, 3, 5, 7, 9)), 2600) * np.minimum(1, x * 45) * np.minimum(1, (sec - x) * 26) * .3
def square(note, sec, duty=.5):
    """A toy computer from 1985."""
    x = t(sec); y = np.where((hz(note) * x) % 1 < duty, 1.0, -1.0); return low(y, 6500) * np.minimum(1, (sec - x) * 60) * np.exp(-x * 2.5) * .16
def play(at, notes, how, vol, pan=0.0):
    """Like tune, on any instrument: how(note, seconds). None is a rest."""
    for n, b in notes:
        if n: put(at, how(n, max(.08, b * .5 * .88)), vol, pan)
        at += b * 15
def crash(sec=.9): return high(rng.normal(size=int(sec * SR)), 3000) * np.exp(-t(sec) * 5) * .3
def snap(): return high(low(rng.normal(size=int(.05 * SR)), 3800), 1200) * np.exp(-t(.05) * 80)
