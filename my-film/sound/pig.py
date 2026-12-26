"""Score for PIG. A lazy banjo, two marching bands and a lot of potatoes. Times match src/Pig.tsx. Run: python sound/pig.py"""
from kit import *

song(3810); say("pig")
SHIP = [(D, 4), (A - 12, 4), (G - 12, 4), (A - 12, 4)]


def oink(at, vol=.5, up=0):
    x = t(.2); put(at, low(np.sign(np.sin(2 * np.pi * np.cumsum(95 + up + 70 * np.sin(np.pi * x / .2)) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 31 * x)), 1100) * np.sin(np.pi * x / .2) ** .7, vol * .6)
def chomp(at, vol=.4): put(at, high(low(rng.normal(size=int(.07 * SR)), 2600), 500) * np.exp(-t(.07) * 45), vol); put(at + 2.5, thump(190, 90, .08), vol * .6)
def jig(a, b, seed, up=0, vol=.36, bars=((D, 4), (G, 4), (A, 4), (D, 4))):
    """Quick broken chords, a different little pattern for each scene."""
    r = np.random.default_rng(seed); pat = r.permutation(8) % 5
    for i, at in enumerate(np.arange(a, b, 7.5)):
        root, th = bars[(i // 8) % len(bars)]; n = (0, th, 7, 12, 12 + th)[pat[i % 8]]
        put(at, pluck(root + n + up, .4, .9), vol * (1.15 if i % 4 == 0 else .8), -.2 + .1 * (i % 3))
def drums(a, b, vol=.4):
    for i, at in enumerate(np.arange(a, b, 7.5)): put(at, snare(), vol * (1 if i % 4 == 0 else .5))
    for at in np.arange(a, b, 15): put(at, thump(95, 48), vol)
def fan(at, notes, vol=.4):
    for n, b in notes: put(at, brass(n, b * .5), vol); put(at, brass(n - 12, b * .5), vol * .5); at += b * 15


# 0 the face
for at in np.arange(2, 48, 7.5): chomp(at, .45)
oompah(0, 45, [(D, 4)], .6); oink(8, .4)
put(48, tick(), .6); put(72, tick(), .5); put(74, tick(), .4)
for at in np.arange(98, 135, 7.5): chomp(at, .45)
oompah(105, 135, [(A, 4)], .6)
# 135 down the row
oompah(135, 255, [(D, 4), (G, 4), (A, 4), (D, 4)], .8); jig(135, 253, 3)
for i in range(7): at = 135 + (330 + i * 180 - 215) / 11.6; put(at, bubble(280 + i * 60, 900 + i * 120), .55, (i - 3) / 5); chomp(at + 6, .35)
put(267, brass(38, .75, -3, .8), .8); put(268, tuba(30, .6), .5)
# 300 the farmer sees it
tune(300, [(D, .5), (F + 1, .5), (A, .5), (D + 12, .5), (A, .5), (F + 1, .5), (A, .8)], .4); oompah(300, 352, [(D, 4)], .7)
put(358, tick(), .7); put(366, whistle(72, .7, 86), .35); put(386, thump(160, 60), .7); put(387, clank(), .25)
for at in (390, 402, 414): chomp(at, .55)
put(420, brass(45, .5, -2), .5); put(436, thump(90, 40, .5), .8)
# 465 round and round the cabin, and back
drums(465, 555, .3); oompah(465, 555, [(E, 3), (E, 3), (B - 12, 4), (E, 3)], 1.0); jig(465, 555, 8, 2, .42, ((E, 3), (A, 3), (B - 12, 4)))
put(557, swish(.25), .7); put(560, clank(), .5); oink(562, .8, 30)
drums(570, 630, .34); oompah(570, 630, [(F, 3), (C, 4)], 1.0); jig(570, 630, 9, 8, .44, ((F - 12, 3), (C, 4)))
# 630 the night
for i, n in enumerate((50, 53, 57, 53, 50, 53)): put(632 + i * 6.5, pluck(n, .3, .3), .5)
put(666, tick(), .6); put(673, tick(), .4)
for i, n in enumerate((51, 54, 58, 54, 51)): put(677 + i * 6.5, pluck(n, .3, .3), .5)
put(714, bubble(300, 1500, .1), .6); put(715, brass(50, .5, 1), .5)
put(738, shot(), 1.3); put(738, thump(170, 32, .9), 1.4)
for i in range(12): put(742 + i * 3, swish(.12), .32, (i % 5 - 2) / 3)
for i in range(5): put(746 + i * 8, thump(180, 100, .1), .4 - i * .06, (i - 2) / 4)
# 795 the bill
oompah(795, 885, [(G, 4), (C, 4), (D, 4)], .7); jig(795, 870, 12, 0, .32, ((G - 12, 4), (C, 4), (D, 4)))
put(807, clank(), .3); put(812, clank(), .25); put(821, bubble(900, 1700), .5)
for i in range(10): put(887 + i * 3, tick(), .35 + i * .02)
put(913, boing(.9), .6); put(914, brass(47, .8, -4), .5)
for n in (43, 46, 50): put(945, brass(n, .7, 0, .4), .22)
# 990 the shouting
for at in np.arange(990, 1155, 15): put(at, thump(85, 45), .55)
for i, at in enumerate(range(1000, 1048, 6)): put(at, brass(62 + (i * 5) % 7, .14, 1), .5, -.5)
for i, at in enumerate(range(1060, 1130, 6)): put(at, brass(45 + (i * 3) % 5, .16, -1), .6, .5)
oink(1140, .7)
# 1155 flags
fl = [16, 36, 56, 76, 96, 114]
for i, a in enumerate(fl): put(1155 + a, thump(150, 45, .3), .9); put(1155 + a, brass((60, 62, 64, 65, 67, 71)[i], .3), .5, -.4 if i % 2 == 0 else .4); put(1155 + a + 7.5, snare(), .4)
for i in range(6): put(1288 + i * 7, bubble(700 - i * 60, 300 - i * 20, .14), .45)
put(1290, whistle(60, 1.0, 79), .3)
# 1335 sixty-six soldiers
drums(1335, 1425, .5); fan(1335, [(67, .5), (67, .5), (72, 1), (67, .5), (64, .5), (67, 1), (72, .5), (76, 1.4)], .42)
put(1426, thump(130, 60), .5); put(1431, thump(130, 60), .4); put(1436, thump(130, 60), .35); put(1441, clank(), .3)
put(1449, thump(150, 40, .5), .9); fan(1455, [(72, .5), (76, .5), (79, 1.6)], .42)
# 1500 the ship behind you
oompah(1500, 1560, [(C, 4), (G - 12, 4)], .5); tune(1500, [(G, .5), (E, .5), (G, .5), (C + 12, 1), (A, .5), (G, 1)], .34)
x = t(4.6); put(1506, low(np.sign(np.sin(2 * np.pi * np.cumsum(46 + 3 * x) / SR)), 260) * np.minimum(1, x / 2.6) * np.minimum(1, (4.6 - x) * 3), .15)
put(1556, whistle(74, .3, 86), .3)
for i in range(5): put(1566 + i * 10, tick(), .5)
put(1618, tick(), .7); put(1626, clank(), .6); put(1632, clank(), .5); put(1640, brass(50, 1.1, -6, .6), .6)
# 1680 more and more
drums(1680, 1920, .42)
for i in range(12): put(1686 + i * 7.4, bubble(380 + 30 * i, 900 + 50 * i), .35, -.6 + i * .06)
fan(1680, [(60, .5), (64, .5), (67, .5), (64, .5), (67, .5), (72, .5), (67, 1)], .3)
for i, a in enumerate((122, 140, 158, 178, 196)): put(1680 + a, brass(43 + i * 2, .5), .6, .4); put(1680 + a, thump(110, 40, .4), .7); put(1680 + a, bubble(300, 700, .2), .4, .5)
put(1894, thump(150, 36, .7), 1.1); put(1896, brass(86, .4, -1), .25)
# 1920 nobody breathes
for i in range(8): put(1922 + i * 15, thump(78, 44, .3), .5); put(1928 + i * 15, thump(70, 40, .3), .3)
for a, n in ((22, 88), (30, 91), (38, 88), (46, 93), (58, 95), (92, 91), (100, 93), (108, 96)): put(1920 + a, pluck(n, .4, 1), .3)
for i in range(3): put(2030 + i * 7, whistle(70 + i * 4, .2, 66 + i * 4), .35)
x = t(.45); put(2051, high(rng.normal(size=len(x)), 1200) * np.exp(-x * 9), .8); put(2051, brass(64, .4, -9), .7)
for i in range(6): put(2056 + i * 2, bubble(500 + i * 90, 1500), .3, (i - 2.5) / 3)
put(2074, thump(150, 32, .7), 1.2); put(2075, clank(), .5); put(2100, swish(.7), .35)
# 2115 the admiral reads
for i, n in enumerate((55, 59, 62, 59, 57, 60, 64, 60)): put(2118 + i * 7.5, pluck(n, .5, .4), .4)
put(2186, tick(), .7)
for i in range(4): put(2205 + i * 7, brass((55, 53, 58, 62)[i], .18), .4)
put(2222, brass(60, .3, 4), .4)
put(2265, thump(150, 30, .9), 1.4); put(2265, brass(38, .9), .9); put(2265, brass(45, .9), .6)
for i in range(5): put(2285 + i * 4, high(rng.normal(size=int(.1 * SR)), 2500) * np.exp(-t(.1) * 30), .5, (i - 2) / 3)
# 2340 twelve years
oompah(2340, 2580, [(G, 4), (C, 4), (G, 4), (D, 4)], .75)
tune(2340, [(D, .5), (G, .5), (B, 1), (A, .5), (G, .5), (E, 1), (G, .5), (E, .5), (D, 1), (D, .5), (G, .5), (B, .5), (D + 12, .5), (B, 1), (A, 2), (B, .5), (D + 12, .5), (E + 12, 1), (D + 12, .5), (B, .5), (G, 1)], .44)
for i in range(13): put(2340 + i * 18, tick(), .45, -.6)
# 2580 heave
drums(2580, 2700, .4); oompah(2580, 2700, [(A, 3), (E, 4), (A, 3), (E, 4)], 1.0); jig(2580, 2700, 21, 0, .4, ((A - 12, 3), (E, 4)))
for i, at in enumerate(range(2591, 2700, 22)): put(at, brass(45 if i % 2 else 50, .3, 1), .45, -.6 if i % 2 else .6)
put(2706, shot(), .9); put(2706, boing(.8), .7); put(2726, thump(140, 34, .6), 1.1); put(2731, thump(120, 40, .5), .8)
# 2760 dinner
oompah(2760, 2850, [(C, 4), (F, 4), (G, 4)], .7); tune(2760, [(E, .5), (G, .5), (C + 12, .5), (G, .5), (A, .5), (C + 12, .5), (A, 1), (G, .5), (F, .5), (E, .5), (D, .5)], .42)
for at in (2768, 2790, 2812, 2834): put(at, clank(), .16)
put(2856, tick(), .7); oink(2862, .45, 40); put(2882, bubble(400, 1500, .12), .6); put(2884, brass(70, .35, 3), .4)
for at in (2888, 2895.5, 2903, 2910.5): chomp(at, .5)
put(2920, swish(.3), .4)
# 2940 the emperor
for i in range(7): put(2940 + i * 15, tuba((36, 43)[i % 2], .5), .45)
for a, n in ((16, 55), (40, 53), (62, 57), (84, 53), (100, 59)): put(2940 + a, brass(n, .25), .4)
put(3052, thump(160, 32, .7), 1.4); put(3052, clank(), .4); fan(3067, [(67, .5), (67, .25), (67, .25), (72, 1.8)], .5); drums(3067, 3110, .3)
# 3120 goodbye
for i, (n, b) in enumerate(((G, 1), (E, 1), (F, .5), (E, .5), (D, 1), (E, 1), (C, 1), (D, .5), (E, .5), (C, 2))): put(3120 + sum((1, 1, .5, .5, 1, 1, 1, .5, .5, 2)[:i]) * 15, whistle(n + 12, b * .5), .3)
oompah(3120, 3285, [(C, 4), (F, 4), (G, 4), (C, 4)], .4); put(3200, brass(64, .5, -2, .9), .3); put(3250, brass(62, .6, -3, .9), .3)
# 3300 peace, almost
oompah(3300, 3365, [(D, 4), (G, 4)], .5); tune(3300, [(A, 1), (F + 1, .5), (D, .5), (E, 1), (D, 1)], .36)
put(3370, bubble(300, 1100, .14), .6, -.5); oink(3372, .45, 20); put(3386, bubble(340, 1250, .14), .6, .5); oink(3390, .45, 50)
put(3408, bubble(380, 1500, .14), .7); put(3414, boing(.7), .5); oink(3424, .6)
# 3450 the title
for i in range(4): put(3465 + i * 9, bubble(420 + i * 90, 900 + i * 200), .5); put(3465 + i * 9, pluck((62, 66, 69, 74)[i], .6, .8), .5)
put(3528, swish(.8), .3); oompah(3540, 3750, SHIP, .85); jig(3540, 3750, 3, 0, .4)
put(3570, thump(), .5); put(3630, bubble(), .5); put(3656, bubble(260, 900, .16), .5)
for at in np.arange(3664, 3710, 7.5): chomp(at, .35)
put(3712, tick(), .5); oink(3728, .6)
for n in (50, 62, 66, 69, 74): put(3750, pluck(n, 1.4, .8), .4)
put(3750, tuba(38, .6), .5); oink(3768, .35)

save("pig")
