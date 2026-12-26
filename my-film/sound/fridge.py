"""Score for FRIDGE: a spy film until the light comes on. Run: python sound/fridge.py"""
from kit import *

song(960); say("fridge")
def sneak(a, b, vol=1.0, walk=(38, 38, 41, 43, 44, 43, 41, 37)):
    for i, at in enumerate(np.arange(a, b, 7.5)):
        if i % 2 == 0: put(at, pluck(walk[(i // 2) % 8] - 0, .5, .5), .75 * vol)
        else: put(at, snap(), .3 * vol, .35)
def hum(a, b, vol): x = t((b - a) / 30); put(a, low(np.sign(np.sin(2 * np.pi * 50 * x)), 220) * np.minimum(1, x * 4) * np.minimum(1, (x[-1] - x) * 8) * vol)
hum(0, 104, .1); play(6, [(76, 1), (79, .5), (81, 1.5), (79, .5), (76, 1.5)], xylo, .4)
put(60, swish(.7), .6); put(104, thump(120, 40, .4), 1.1); put(108, clank(), .15)
for i, n in enumerate((62, 65, 69)): put(146 + i * 5, bubble(300 + i * 90, 700 + i * 90, .1), .4, (i - 1) * .5)
sneak(150, 225); play(188, [(74, .5), (73, .5), (74, 1.2)], reedy, .35)
for i in range(8): put(225 + i * 3.75, snare(), .1 + i * .02)
play(262, [(69, .5), (69, .25), (69, .25), (74, 1)], lambda n, d: brass(n, d), .5); put(267, crash(), .7); play(330, [(62, .5), (66, .5)], lambda n, d: brass(n, d), .4); put(333, thump(90, 35, .7), 1.3)
for i in range(13): put(351 + i * 4.5, thump(170, 90, .07), .6, -.5 + i * .04); put(353 + i * 4.5, snare(), .15)
play(351, [(69, .5), (74, .5), (77, .5), (81, 1)], lambda n, d: brass(n, d), .4)
put(405, bubble(260, 90, .3), 1.1); put(405, boing(.8), .8); put(408, clank(), .35)
play(440, [(62, .5), (61, .5), (60, .5), (59, 1.2)], reedy, .34); put(481, xylo(86), .5); put(489, xylo(93), .5)
sneak(480, 555, .7); sneak(555, 675, .8, (38, 38, 38, 38, 37, 37, 36, 36))
for i in range(4): put(621 + i * 15, tick(), .45)
x = t(.8); put(683, low(rng.normal(size=int(.8 * SR)), 900) * np.sin(np.pi * x / .8) ** 2, .8); put(690, crash(1.2), .35)
for q in (74, 78, 81, 86): put(690, pluck(q, 1.8, .9), .3); put(692, reedy(q - 12, 1.0), .16)
for i in range(6): put(716 + i * 5, thump(60 + i * 4, 40, .3), .6)
put(762, bubble(500, 1500, .35), .8); put(765, swish(.8), .7); put(772, whistle(70, .7, 94), .25)
for i, n in enumerate((57, 56, 55, 54)): put(818 + i * 15, brass(n, .45 if i < 3 else 1.4, -2 if i == 3 else 0, .1), .42)
sneak(885, 945, .6); put(945, pluck(38, 1.2, .6), .7); put(945, snap(), .5)
save("fridge")
