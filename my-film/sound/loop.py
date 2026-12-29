"""What the wordless loops share: every sound wraps round the end, so the last note runs into the first."""
import sys, kit
from mini import *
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
