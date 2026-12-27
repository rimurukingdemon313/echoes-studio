"""Score for AURA: cowbells and a growling bass, silence for Grandma, then everything at once. Run: python sound/aura.py"""
from mini import *

z = Story("aura"); s, w = z.s, z.w
def bell(note, sec=.22): x = t(sec); q = hz(note); return np.tanh((np.sign(np.sin(2 * np.pi * q * x)) + np.sign(np.sin(2 * np.pi * q * 1.48 * x))) * 1.2) * np.exp(-x * 13) * .3
def growl(note, sec=.34): x = t(sec); return np.tanh(np.sin(2 * np.pi * hz(note) * x + 1.5 * np.exp(-x * 20)) * 4) * np.exp(-x * 3.2) * .6
RIFF = (0, 0, 12, 0, 10, 0, 7, 3)
def phonk(a, b, roots=(52, 52, 48, 50), v=1.0):
    for n, at in enumerate(np.arange(a, b - 1, 7.5)):
        r = roots[int((at - a) // 60) % len(roots)]; put(at, bell(r + 12 + RIFF[n % 8]), .62 * v, .15)
        if n % 8 in (0, 3, 6): put(at, growl(r - 24), .95 * v); put(at, thump(170, 42, .25), 1.0 * v)
        if n % 8 == 4: put(at, snare(.2), .9 * v); put(at, snap(), .8 * v)
        put(at, tick(), .3 * v, -.3)
def blast(g): put(g - 5, high(low(rng.normal(size=int(.6 * SR)), 1800), 120) * np.exp(-t(.6) * 5), 1.4); drop(g + 1, 1.5); put(g + 1, brass(40, .6, -4, .9), .7)
m = w(0, "million") - 5; phonk(0, s[4]); drop(m, 1.4); put(m, brass(52, .9, 0, .5), .7); put(m, brass(59, .9, 0, .5), .5)
for i in (1, 2, 3): put(s[i], high(swish(.3), 900), .6); blast(w(i, "gone") - 3)
put(s[2] + 6, thump(90, 30, .5), 1.4); put(w(3, "pose") - 6, xylo(88, .6), .5); play(w(3, "pose") - 6, [(76, .3), (79, .3), (83, .3), (88, 1)], xylo, .5)
for i in range(6): put(w(1, "nine") - 4 + i * 3, xylo(76 + i * 2, .1), .3); put(w(2, "half") - 4 + i * 3, xylo(76 + i * 2, .1), .3); put(w(3, "nine") - 4 + i * 3, xylo(76 + i * 2, .1), .3)
d = w(4, "door") - 4; x = t(1.0); put(d, np.sin(2 * np.pi * np.cumsum(170 + 60 * np.sin(2 * np.pi * 3 * x) + 40 * x) / SR) * np.abs(np.sin(2 * np.pi * 19 * x)) * .3, .5); put(s[4], tuba(28, 1.3), .7)
def box(a, b, v=.45): bars(a, b, (72, 77, 72, 79), 15, lambda at, r, n: put(at, xylo(r + (0, 7, 12, 16)[n % 4], .5), v))
box(s[5], s[7]); put(w(5, "zero") - 3, whistle(70, .6, 62), .2); ding(s[6] + 2, .4)
box(s[7], s[8], .4); walk(s[7], s[8], (48, 53, 48, 55), lambda n: pluck(n, .5, .3), .45); e = w(7, "eats")
for i in range(3): put(e + 12 + i * 20, bubble(900, 260, .22), .45)
i_ = w(8, "infinite") - 4; put(s[8], high(swish(max(.4, (i_ - s[8]) / 30)), 300), .5); drop(i_, 1.7); phonk(i_, s[-1], (52, 52), 1.15); play(i_, [(64, .5), (67, .5), (71, .5), (76, 2)], lambda n, q: brass(n, q, 0, .4), .7); cheer(i_, 2.2, .35); z.end(.4)
