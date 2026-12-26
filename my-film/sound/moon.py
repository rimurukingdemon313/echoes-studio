"""Score for MOON: a music box waltz, a singing saw for the Moon, and a very small war. Run: python sound/moon.py"""
from kit import *

song(2295); say("moon")
box = lambda n, d: xylo(n + 12, max(.5, d)) * .8
CH = {"Dm": (50, 57, 62, 65), "Gm": (43, 58, 62, 67), "A": (45, 57, 61, 64), "F": (53, 60, 65, 69), "C": (48, 60, 64, 67), "Bb": (46, 58, 62, 65)}
def waltz(a, b, chords, vol=1.0, low_=True):
    for i, at in enumerate(np.arange(a, b, 15)):
        c = CH[chords[(i // 3) % len(chords)]]
        if i % 3 == 0:
            if low_: put(at, pluck(c[0], .8, .35), .7 * vol)
        else:
            for n in c[1:3 + i % 2]: put(at, pluck(n, .4, .55), .26 * vol, .3 * (-1) ** i)
def saw(at, notes, vol=.2, pan=.25):
    """The Moon sings: one long line that slides from note to note."""
    prev = None
    for n, b in notes:
        x = t(b * .5); f0 = hz(prev or n - 3); f = hz(n) + (f0 - hz(n)) * np.exp(-x * 9); f = f * (1 + .012 * np.sin(2 * np.pi * 5.4 * x))
        put(at, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, x * 14) * np.minimum(1, (x[-1] - x) * 14) * .7, vol, pan); prev = n; at += b * 15
def drum(a, b, vol=1.0):
    for i, at in enumerate(np.arange(a, b, 3.75)):
        put(at, snare(), (.3 if i % 4 == 0 else .12) * vol)
        if i % 4 == 0: put(at, thump(110, 45, .2), .8 * vol)
def step(at, vol=.35): put(at, thump(170, 80, .06), vol)
T = 0
waltz(0, 105, ("Dm", "Gm")); play(0, [(74, 1), (77, .5), (76, .5), (74, 1), (69, 2), (70, 1), (69, 1)], box, .5); put(82, bubble(400, 900, .12), .5)
waltz(105, 195, ("Dm", "A"), .7); saw(120, [(69, 1.5), (74, 1.5), (73, 2)])
for i in range(8): step(108 + i * 8)
put(171, thump(80, 50, .2), .8)
waltz(195, 375, ("Dm", "Gm", "A", "Dm"), .9)
for a, n, up in ((205, 62, 1), (261, 69, 1), (319, 65, 0)):
    for i in range(4): put(a + i * 6, pluck(n + (i if up else -i), .25, .9), .5); step(a + i * 6)
for a, b, c in ((237, 74, 69), (291, 69, 76), (346, 76, 74)): put(a, whistle(c, .55, b), .24, .3)
put(337, swish(.2), .6)
put(381, xylo(98, .8), .5); saw(382, [(81, 2.6)], .2); put(384, xylo(93, .8), .4)
for i in range(6): put(422 + i * 4, thump(70 + i * 5, 45, .12), .5)
put(473, boom(), 1.0); put(473, crash(), 1.0); put(473, brass(50, .7, -1), .5); put(473, brass(56, .7, -1), .4); put(473, thump(100, 35, .5), 1.0)
drum(495, 585, .9); play(497, [(62, .5), (62, .5), (65, .5), (69, 1), (65, .5), (74, 1)], lambda n, d: brass(n, d), .38)
for i in range(14): put(515 + i * 2.6, swish(.16), .5, np.sin(i * 2) * .7); put(515 + i * 2.6, pluck(74 + i % 3, .12, .9), .22, np.sin(i * 2) * .7)
put(584, whistle(62, 1.6, 98), .22); put(589, tick(), .5)
for i in range(30): put(647 + i * 2.1, tick(.04), .6, np.sin(i * 1.7) * .8); put(648 + i * 2.1, thump(300, 120, .04), .35, np.sin(i * 1.7) * .8)
drum(645, 705, .6); play(645, [(74, .25), (73, .25)] * 7, lambda n, d: reedy(n, d), .32); put(706, clank(), .5)
for i in range(8): put(722 + i * 7.5, (clank(), thump(260, 130, .06))[i % 2], (.22, .8)[i % 2], (-1) ** i * .3)
for i, a in enumerate((784, 793, 805, 820)): put(a, whistle(67 + i * 4, .28, 60 + i * 4), .3); put(a, xylo(72 + i * 5, .5), .6); put(a + 2, bubble(300 + 150 * i, 700 + 200 * i, .12), .5)
waltz(855, 945, ("F", "C"), 1.0); play(860, [(65, .5), (69, .5), (72, 1), (77, 1), (76, .5), (74, .5), (72, 1.5)], lambda n, d: brass(n, d), .36)
for i in range(12): step(858 + i * 7, .3)
for a in (901, 907, 917): put(a, xylo(84, .3), .4)
put(955, boing(.4), .3); put(979, xylo(89, .7), .5); put(983, xylo(93, .7), .5)
for i, n in enumerate((62, 61, 60, 58)): put(1008 + i * 6, brass(n, .25 if i < 3 else .8, -2 if i == 3 else 0, .15), .4)
saw(1035, [(74, 1.2), (72, 1.2), (69, 1.3), (65, 1.5)], .22); put(1035, pluck(38, 1.5, .3), .6); put(1080, pluck(37, 1.5, .3), .6)
play(1130, [(69, .5), (74, .5), (77, .5), (81, 1.5)], lambda n, d: brass(n, d), .42); drum(1130, 1190, .4)
for i, a in enumerate((1204, 1218)): put(a, whistle(77 - i * 5, .35, 84 - i * 5), .22)
put(1239, xylo(103, .8), .5); put(1239, bubble(1600, 200, .12), .8)
oompah(1260, 1410, [(F - 12, 4), (C, 4), (F - 12, 4), (C, 4)], 1.1); play(1260, [(77, .5), (77, .5), (79, .5), (81, 1), (77, .5), (81, .5), (82, .5), (84, 1), (81, .5), (77, 1), (79, .5), (76, .5), (77, 2)], lambda n, d: brass(n, d), .4); put(1260, crash(), .8)
for a in (1314, 1319, 1324): put(a, xylo(91, .5), .6)
put(1382, xylo(96, .7), .7); put(1382, boing(.5), .5)
put(1410, thump(90, 30, .8), .8)
for i in range(3): put(1420 + i * 22, pluck(38 - i, 1.0, .2), .5)
for i in range(6): step(1488 + i * 7, .5)
put(1529, thump(240, 60, .2), 1.5); put(1529, xylo(60, .4), .6)
for i in range(3): step(1552 + i * 7, .5)
put(1572, thump(200, 60, .2), 1.3); put(1575, brass(46, .8, 2, .3), .8)
for i in range(3): step(1594 + i * 6, .5)
x = t(1.0); put(1616, low(rng.normal(size=len(x)), 1500) * np.exp(-x * 4) * np.minimum(1, x * 60), 1.6)
for i in range(5): put(1624 + i * 4, bubble(300 + i * 130, 700 + i * 150, .1), .5, np.sin(i) * .5)
x = t(8.5); put(1635, low(rng.normal(size=len(x)), 500) * (.4 + .6 * np.sin(2 * np.pi * .15 * x) ** 2) * np.minimum(1, x) * np.minimum(1, (x[-1] - x)), .35)
play(1645, [(69, 2), (None, 2.2), (65, 1), (62, 1.6)], box, .36)
for i, n in enumerate((62, 65, 69, 74, 77, 81, 86)): put(1836 + i * 8, xylo(n + 12, 1.6), .2 + i * .02, np.sin(i) * .4); put(1836 + i * 8, pluck(n, 1.5, .3), .16)
saw(1842, [(74, 1), (77, 1), (81, 2.1)], .2)
waltz(1905, 2055, ("F", "C", "Bb", "F"), 1.0); play(1905, [(77, 1), (76, .5), (74, .5), (72, 1), (69, 2), (70, 1), (72, 1), (74, 1), (77, 2)], box, .5); saw(1950, [(81, 2), (79, 1), (77, 3)], .16)
for i in range(10): step(1908 + i * 13, .25)
put(2055, crash(1.5), .25)
for i, n in enumerate((65, 69, 72, 77)): put(2055 + i * 3, brass(n, .9), .26, (i - 1.5) * .3)
for i in range(4): put(2088 + i * 6, thump(70, 45, .15), .6)
put(2115, boom(), .9); put(2115, brass(50, 1.2, -1), .5); put(2115, brass(56, 1.2, -1), .4); drum(2130, 2175, .7); put(2175, crash(), .5)
play(2180, [(74, .5), (77, .5), (81, .5), (86, 1)], box, .5); waltz(2180, 2250, ("Dm",), .7); put(2270, xylo(98, .8), .4); put(2270, pluck(38, 1, .3), .5)
save("moon")
