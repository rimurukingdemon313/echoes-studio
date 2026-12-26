"""Music and effects for the emu film, made from nothing but maths: no licence to get wrong.

    python sound/emu.py      writes public/emu.wav

120 beats a minute, so one beat is 15 frames. Times below are in frames, to match src/Emu.tsx.
"""
import pathlib, wave
import numpy as np

SR, FPS, LEN = 44100, 30, 1290
rng = np.random.default_rng(7)
mix = np.zeros((int(SR * LEN / FPS) + SR * 3, 2))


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


# 0: a quiet farm, then one head
tune(0, [(E, .5), (G, .5), (C + 12, 1), (A, .5), (G, .5), (E, 1), (None, 1), ], .4); oompah(0, 60, [(C, 4), (F, 4)], .6)
put(62, bubble(), .5); put(66, swish(.25), .25); put(80, tick(), .5); put(84, tick(), .5); put(94, boom(), .5); put(106, boom(), .4)
# 120: everybody else
for i in range(15):
    if i != 7: put(124 + ((i * 7) % 15) * 4.6, bubble(330 + 30 * i, 800 + 70 * i), .34, (i - 7) / 9)
tune(120, [(G, .5), (A, .5), (G, .5), (E, .5), (F, .5), (G, .5), (E, 1), (D, .5), (E, .5), (F, .5), (D, .5)], .4); oompah(120, 210, [(C, 4), (F, 4), (G, 4)], .8)
put(200, brass(50, .3, 3), .35)
# 225: the army, very sure of itself
for i in range(16): put(225 + i * 7.5, snare(), .3 if i % 4 else .55); 
for i in range(8): put(225 + i * 15, thump(100, 50), .5)
for at, n, b in ((225, 60, .75), (236.25, 60, .25), (240, 64, .5), (247.5, 67, .5), (255, 72, 1), (270, 67, .5), (277.5, 72, .9)): put(at, brass(n, b * .5), .5); put(at, brass(n - 12, b * .5), .25)
put(285, swish(.4), .4); put(297, thump(150, 38, .6), 1.0); put(297, clank(), .7); put(310, brass(72, .25), .4); put(317.5, brass(76, .25), .4); put(325, brass(79, .55), .45)
# 345: the stare
for i in range(6): put(345 + i * 15, thump(80, 42, .4), .7)
put(345, swish(), .5, -.6); put(363, swish(), .5, .6)
for at, n, s, fr in ((372, 76, .22, None), (378, 81, .22, None), (384, 76, .22, None), (390, 81, .22, None), (397, 76, 1.0, 81)): put(at, whistle(n, s, fr), .3)
put(405, tick(), .6); put(420, tick(), .6)
# 435: rat-tat-tat, nothing hit
for at in np.arange(441, 527, 4): put(at, shot(), .55, -.3)
oompah(435, 525, [(A - 12, 3), (E, 3)], .9)
tune(435, [(A, .5), (C + 12, .5), (B, .5), (A, .5), (E + 12, .5), (D + 12, .5), (C + 12, .5), (B, .5), (A, .5), (C + 12, .5), (E + 12, .5), (A + 12, .5)], .4)
for at in np.arange(441, 527, 5): put(at, thump(170, 80, .1), .28, .5)
put(532, clank(), .8); put(536, boing(), .55); put(556, boom(), .45, -.7); put(568, boom(), .5, -.6)
# 585: the truck
x = t(5.0); put(585, low(np.sign(np.sin(2 * np.pi * np.cumsum(27 + 4 * np.sin(2 * np.pi * 1.0 * x)) / SR)) * (.6 + .4 * rng.random(len(x))), 420) * np.minimum(1, (5 - x) * 5), .28)
oompah(585, 735, [(G, 4), (G, 4), (D, 4), (G, 4)], 1.0)
tune(585, [(G, .5), (B, .5), (D + 12, .5), (B, .5), (G, .5), (B, .5), (D + 12, 1), (A, .5), (C + 12, .5), (D + 12, .5), (C + 12, .5), (B, .5), (D + 12, .5), (G + 12, 1), (G + 12, .25), (E + 12, .25), (D + 12, .5), (B, .5), (G, .5)], .46)
for at in np.arange(607, 735, 5.5): put(at, thump(170, 80, .1), .3, .3)
for at in (585, 622, 659, 696): put(at + 3, clank(), .22, -.2)
put(659, swish(.3), .6); put(663, bubble(700, 1700), .5); put(670, brass(74, .35, -5), .35)
# 735: so smug
for at, n in ((735, 50), (742.5, 53), (750, 55)): put(at, pluck(n, .8, .5), .7); put(at, tuba(n - 12), .4)
put(775, bubble(1500, 2300, .09), .35); put(780, pluck(86, .8, 1), .4); put(795, boom(), .5)
# 810: the walk home
for i, (n, b) in enumerate(((65, 0), (64, 0), (63, 0), (62, -2.5))): put(815 + i * 20, brass(n - 5, .58 if i < 3 else 1.5, b, .0 if i < 3 else .9), .55)
for i in range(8): put(810 + i * 15, thump(90, 45, .2), .45); put(817 + i * 15, tick(), .25)
put(889, boom(), .5, .4); put(900, boom(), .4, .5)
# 930: the title
for i in range(5): put(945 + i * 9, bubble(420 + i * 70, 900 + i * 160), .5); put(945 + i * 9, pluck((60, 64, 67, 72, 76)[i], .6, .8), .5)
put(1008, swish(.8), .3); oompah(1020, 1230, [(C, 4), (F, 4), (G, 4), (C, 4)], .9)
tune(1020, [(E, .5), (G, .5), (C + 12, 1), (A, .5), (C + 12, .5), (A, 1), (G, .5), (B, .5), (D + 12, .5), (B, .5), (C + 12, 1), (G, 1), (E, .5), (G, .5), (C + 12, 1), (A, .5), (C + 12, .5), (F + 12, 1), (E + 12, .5), (D + 12, .5), (B, .5), (D + 12, .5)], .46)
put(1110, thump(), .6); put(1142, bubble(), .4); put(1196, bubble(1500, 2300, .09), .3)
for n in (48, 60, 64, 67, 72): put(1230, pluck(n, 1.4, .8), .4)
put(1245, boom(), .55); put(1230, tuba(36, .6), .5)

# a small room, then an even level
room = np.zeros_like(mix)
for ms, g in ((23, .16), (37, .13), (61, .09), (89, .06)): n = int(SR * ms / 1000); room[n:] += mix[:-n, ::-1] * g
out = (mix + room)[: int(SR * LEN / FPS)]
out = np.tanh(out / np.percentile(abs(out), 99.7) * .95) * .84
out[-SR:] *= np.linspace(1, 0, SR)[:, None]
path = pathlib.Path(__file__).resolve().parents[1] / "public" / "emu.wav"
with wave.open(str(path), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes())
print(path, round(len(out) / SR, 1), "s")
