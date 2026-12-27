"""Helpers for the mini stories laid out by films/layout.py. Every score picks its own instruments and beds."""
import json, pathlib, re
from kit import *
V = pathlib.Path(__file__).parent.parent / "voice"
plain = lambda w: re.sub(r"[^a-z0-9]", "", str(w).lower())


class Story:
    """s[i] is the first frame of picture i; w(i, "word") the frame that word is said on."""
    def __init__(self, name):
        self.j, self.t, self.name = json.loads((V / f"{name}.json").read_text()), json.loads((V / f"{name}.times.json").read_text()), name
        self.s = [sum(self.j["len"][:i]) for i in range(len(self.j["len"]) + 1)]; song(self.s[-1]); say(name)
    def w(self, i, word, nth=0):
        q = [z for z in self.t["words"] if z[3] == i and plain(z[0]) == word][nth]; return self.j["at"][i] + (q[1] - self.t["lines"][i][0]) * 30
    def end(self, tail=1.0): save(self.name, tail)


def bars(a, b, chords, step, f):
    """f(frame, chord, n) every `step` frames from a to b; the chord changes every 60 frames."""
    for n, at in enumerate(np.arange(a, b - 1, step)): f(at, chords[int((at - a) // 60) % len(chords)], n)


def walk(a, b, roots, how, vol=.6, pat=(0, 7, 12, 7), step=15): bars(a, b, roots, step, lambda at, r, n: put(at, how(r + pat[n % len(pat)]), vol))
def chop(a, b, roots, how, vol=.2, minor=False, step=30, off=15, pan=.25):
    for q in (0, 3 if minor else 4, 7): bars(a + off, b, roots, step, lambda at, r, n: put(at, how(r + 12 + q), vol, pan))
def run(at, notes, how, vol=.4, step=3):
    for i, n in enumerate(notes): put(at + i * step, how(n), vol, (i - len(notes) / 2) * .08)
def ding(at, vol=.5): put(at, xylo(88, .5), vol); put(at + 4, xylo(93, .7), vol)
def sad(at, vol=.45): [put(at + i * 8, brass(n, .3 if i < 2 else .8, -1.5, .3), vol) for i, n in enumerate((62, 61, 60))]
def drop(at, vol=1.0): put(at, thump(170, 38, .5), vol); put(at, crash(.6), .35 * vol)
def cheer(at, sec=1.4, vol=.3): x = t(sec); n = high(low(rng.normal(size=len(x)), 2600), 500); put(at, n * np.clip(x * 6, 0, 1) * np.exp(-x * 1.4) * (1 + .3 * np.sin(2 * np.pi * 7 * x)), vol)
