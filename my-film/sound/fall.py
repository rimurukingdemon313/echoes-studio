"""Score for FALL: one tune that changes its clothes on every floor. No words. Run: python sound/fall.py"""
from mini import *

REST, STEP, FLOORS = 45, 45, 12; N = REST + STEP * FLOORS; song(N)
def zz(at): put(at, low(rng.normal(size=int(.6 * SR)), 500) * np.sin(np.pi * t(.6) / .6), .35)
zz(2); put(REST - 16, high(clank(), 1500), .5); put(REST - 8, high(clank(), 1500), .6); [put(REST - 40 + i * 12, xylo(n, .5), .3) for i, n in enumerate((84, 79, 76))]
CH = (60, 65, 67, 62, 57, 58, 64, 53, 65, 67, 69, 60); TUNE = (0, 4, 7, 12, 7, 4)
chip = lambda n: square(n, .12) * .5
HOW = [lambda n: xylo(n, .3), lambda n: reedy(n, .2), chip, lambda n: bubble(hz(n), hz(n) * 1.3, .14), lambda n: tuba(n - 12, .2), lambda n: whistle(n, .22, n - 2) * .6, lambda n: pluck(n, .4, .8), lambda n: brass(n - 12, .18, 0, .3), lambda n: xylo(n + 12, .4), lambda n: pluck(n, .3, .4), lambda n: whistle(n + 5, .2) * .6, lambda n: xylo(n, .5)]
for i in range(FLOORS):
    a = REST + STEP * i; r = CH[i] + (3 if i in (4, 5, 7) else 0)
    put(a + 6, thump(170, 42, .35), 1.5); put(a + 6, low(high(rng.normal(size=int(.3 * SR)), 500), 4200) * np.exp(-t(.3) * 14), 1.0); put(a, whistle(88 - i, .5, 96 - i), .1)
    for k, q in enumerate(TUNE): put(a + 6 + k * 6.5, HOW[i](r + q), .55)
    for k in range(3): put(a + 6 + k * 13, tuba(r - 24 + (0, 7, 0)[k], .22), .6); put(a + 12.5 + k * 13, snare(), .32); put(a + 6 + k * 13, thump(130, 48, .18), .6)
    if i in (2, 9): cheer(a + 8, 1.0, .3)
    if i == 4: put(a + 22, brass(38, .8, -4, 1.0), .9)
    if i == 5: put(a + 22, whistle(70, .8, 84), .2)
    if i == 7: put(a + 22, low(rng.normal(size=int(.8 * SR)), 900) * np.exp(-t(.8) * 3), 1.0)
put(N - 12, boing(.5), .5); save("fall", 0.05)
