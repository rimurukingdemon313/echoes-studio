"""Score for COPY: every press doubles the band, until the hen presses. Run: python sound/clones.py"""
from loop import *
N, H, ASK, HEN = 450, (40, 88, 130, 166, 196), 236, 352; put = ring(N)
for i in range(30):
    a = i * 12
    if a >= HEN - 6: break
    lv = sum(a >= h for h in H); q = (57, 60, 64, 67, 69, 67, 64, 60)[i % 8]
    put(a, pluck(q - 12, .3, .6), .8); put(a, thump(120, 44, .2), .5 + .1 * lv)
    if lv > 0: put(a + 6, tick(), .5)
    if lv > 1: put(a, xylo(q + 12, .25), .5)
    if lv > 2: put(a + 6, snap(), .6)
    if lv > 3: put(a, brass(q - 12, .3), .4)
    if lv > 4: put(a + 6, snare(.06), .45); put(a, square(q + 12, .15), .22)
for j, h in enumerate(H): put(h, thump(200, 60, .12), 1.3); put(h, square(64 + j * 3, .1), .35); put(h + 3, bubble(300 + j * 80, 900 + j * 160, .16), .9); put(h, crash(.4), .15 + j * .05)
play(ASK, [(69, .12), (72, .12), (76, .3)], brass, .6)
for i in range(9): put(ASK + 18 + i * 7, bubble(400 + (i * 137) % 500, 800 + (i * 211) % 600, .1), .5, (-.6, 0, .6)[i % 3])
[put(314 + i * 5, tick(), .8) for i in range(6)]; put(HEN, thump(170, 30, .6), 2.0); put(HEN, crash(1.0), .7); put(HEN + 2, whistle(90, .7, 60), .4)
for i in range(20): x = t(.13); put(HEN + 16 + i * 4, np.tanh(4 * np.sin(2 * np.pi * np.cumsum(520 + 300 * np.sin(np.pi * x / .13) + (i * 71) % 200) / SR)) * np.sin(np.pi * x / .13) * .5, .55, ((i * 37) % 11 - 5) / 7)
[put(HEN + 16 + i * 12, tuba((33, 36, 33, 31, 33, 36, 38)[i], .3), 1.0) for i in range(7)]; save("clones", .01)
