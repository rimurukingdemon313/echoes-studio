"""Score for PLUS ONE: a brass band on a very relaxed mountain. Run: python sound/plusone.py"""
from kit import *

song(990); say("plusone")
br = lambda n, d: brass(n, d)
def yodel(at, notes, vol=.3):
    for n, b in notes:
        x = t(b * .5 * .92); jump = np.where(x < .09, -5, 0); p = 2 * np.pi * np.cumsum(hz(n + jump) * (1 + .008 * np.sin(2 * np.pi * 5.5 * x))) / SR
        put(at, (np.sin(p) + .35 * np.sin(2 * p) + .12 * np.sin(3 * p)) * np.minimum(1, x * 40) * np.minimum(1, (x[-1] - x) * 25) * .5, vol); at += b * 15
def bell(at, pan=0.0, vol=.3): put(at, low(clank(), 1600), vol, pan)
def band(a, b, vol=1.0): oompah(a, b, [(C, 4), (G - 12, 4), (F - 12, 4), (C, 4)], vol)
band(0, 90, 1.1); play(0, [(72, .5), (72, .5), (76, .5), (79, .5), (79, 1), (76, .5), (79, 1.5)], br, .5); put(0, crash(), .5)
for i in range(24): put(i * 3.75, snare(), .1 + .1 * (i % 4 == 0))
put(98, thump(140, 60, .1), .8)
for i, at in enumerate(np.arange(90, 238, 15)): put(at, pluck((60, 67, 64, 67)[i % 4], .8, .5), .45); put(at + 7.5, tick(.03), .15)
put(163, bubble(300, 900, .15), .8); put(165, xylo(84, .8), .5); put(208, xylo(96, .4), .4); put(209, bubble(900, 1500, .08), .4)
put(240, crash(), .6); band(240, 300, 1.0)
for i, n in enumerate((60, 64, 67, 72, 76)): put(240, brass(n, 1.2), .2, (i - 2) * .3)
for i in range(8): put(300 + i * 8, snare(), .14)
put(346, tuba(43, .3), .8); put(354, tuba(36, .4), .9)
for i in range(3): put(385 + i * 4, thump(150, 60, .12), .8, (i - 1) * .4)
yodel(388, [(67, .5), (72, .5), (76, .5), (72, .5), (79, 1.2)]); bell(400, -.6); bell(431, .6); bell(447, -.3)
for i in range(5): put(462 + i * 7, high(low(rng.normal(size=int(.06 * SR)), 3000), 800) * np.exp(-t(.06) * 50), .5, (i % 3 - 1) * .5)
bell(505, .5); put(498, whistle(66, 1.2, 67), .07); bell(526, -.5)
band(540, 612, .9); play(540, [(79, .5), (76, .5), (72, .5), (76, .5), (79, .5), (84, 1)], br, .4)
for at, n in ((621, 72), (655, 74), (689, 76)):
    put(at, thump(170, 70, .1), 1.0); put(at, xylo(n, .5), .6)
    for i in range(4): put(at - 15 + i * 4, thump(140, 90, .05), .35)
put(735, brass(77, .5, 3), .5); put(738, boing(.5), .5); put(738, bubble(300, 1200, .3), .5)
put(768, xylo(79, .3), .3); put(776, xylo(83, .3), .3)
band(795, 885, 1.15); yodel(797, [(72, .5), (76, .5), (79, .5), (84, 1), (79, .5), (84, 1.5)], .3); put(795, crash(), .8); play(795, [(72, .5), (76, .5), (79, .5), (76, .5), (84, 1), (79, 1)], br, .34)
for i in range(3): put(856 + i * 6, bubble(600 + i * 150, 1100 + i * 150, .1), .5)
band(885, 945, 1.1); play(885, [(79, .5), (79, .5), (81, .5), (83, .5), (84, 2)], br, .45); put(921, xylo(96, .5), .4)
put(947, high(rng.normal(size=int(.12 * SR)), 2500) * np.exp(-t(.12) * 30), .7); put(947, clank(), .3)
for i, n in enumerate((48, 60, 64, 67, 72)): put(960, brass(n, .7), .3, (i - 2) * .3)
put(960, crash(), .5); bell(972, .5)
save("plusone")
