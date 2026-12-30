"""What the wordless loops share: every sound wraps round the end, so the last note runs into the first."""
import sys, kit
from mini import *
def bell(q, sec=1.0):
    """A small clear bell. q is the note."""
    x = t(sec); h = 440 * 2 ** ((q - 69) / 12); return (np.sin(2 * np.pi * h * x) + .45 * np.sin(2 * np.pi * h * 2.76 * x) * np.exp(-x * 9) + .22 * np.sin(2 * np.pi * h * 5.4 * x) * np.exp(-x * 18)) * np.exp(-x * 4.2 / max(sec, .3)) * np.minimum(1, x * 400) * .4
def ring(n, late=0):
    """Start a loop of n frames: anything that runs past the end comes back at the beginning. late: the picture starts this many frames in."""
    song(n); size = int(kit.SR * n / kit.FPS); flat = kit.put
    def put(at, x, vol=1.0, pan=0.0):
        a = int(((at - late) % n) * kit.SR / kit.FPS)
        while len(x):
            part, x = x[:size - a], x[size - a:]
            flat(a * kit.FPS / kit.SR, part, vol, pan); a = 0
    for m in (kit, sys.modules["mini"]): m.put = put
    return put
