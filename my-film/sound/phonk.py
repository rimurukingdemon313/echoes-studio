"""What the aura shorts share: cowbell, a sliding bass and hard claps. All of it is made here."""
from loop import *
def bell(m, sec=.22): x = t(sec); h = 440 * 2 ** ((m - 69) / 12); y = np.sign(np.sin(2 * np.pi * h * x)) + np.sign(np.sin(2 * np.pi * h * 1.504 * x)); return np.tanh(high(low(y, 5200), 500) * 1.4) * np.exp(-x * 15) * .42
def slide(m, sec=.45, to=-5): x = t(sec); h = 440 * 2 ** ((m + to * (x / sec) ** 2 - 69) / 12); return np.tanh(3.2 * np.sin(2 * np.pi * np.cumsum(h) / SR)) * np.clip((sec - x) * 14, 0, 1) * .55
def clap(): x = t(.16); n = high(low(rng.normal(size=len(x)), 5000), 900); return n * (np.exp(-x * 34) + .7 * np.exp(-abs(x - .018) * 260) + .7 * np.exp(-abs(x - .034) * 260)) * .55
TUNE = (0, None, 0, 3, None, 0, 7, 6, 0, None, 0, 3, 10, 7, 6, 3)
def ride(put, a, b, root=57, v=1.0, st=6.0):
    """The groove from frame a to b; st is a sixteenth in frames."""
    i = 0
    while a + i * st < b - .5:
        q = a + i * st; m = TUNE[i % 16]
        if m is not None: put(q, bell(root + 12 + m), .8 * v, .15 if i % 2 else -.15)
        if i % 8 in (0, 3, 6): put(q, thump(150, 40, .22), 1.5 * v)
        if i % 8 == 0: put(q, slide(root - 24, .5, -3 if i % 16 else 0), 1.0 * v)
        if i % 8 == 5: put(q, slide(root - 21, .3, -5), .7 * v)
        if i % 8 == 4: put(q, clap(), 1.0 * v)
        put(q, tick(), .45 * v); i += 1
def boom(put, q, v=1.0): put(q, thump(130, 22, 1.0), 2.2 * v); put(q, crash(1.2), .55 * v); put(q, slide(33, .8, -9), .9 * v)
