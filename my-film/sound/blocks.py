"""Score for BLOCKS: a small square computer plays everything. Run: python sound/blocks.py"""
from kit import *

song(900); say("blocks")
lead = lambda n, d: square(n, d, .25)
def chip(a, b, ch, vol=1.0, drums=True):
    for i, at in enumerate(np.arange(a, b, 3.75)):
        r, th = ch[(i // 16) % len(ch)]; put(at, square(r + (0, th, 7, 12)[i % 4], .1), .3 * vol, .35 * (-1) ** i)
        if i % 4 == 0: put(at, square(r - 24 + (0, 12)[(i // 4) % 2], .2), 1.1 * vol)
        if drums and i % 8 == 0: put(at, thump(150, 45, .12), .7 * vol)
        if drums and i % 8 == 4: put(at, snare(), .3 * vol)
def zap(at, a, b, sec=.2, vol=.6):
    x = t(sec); f = a * (b / a) ** (x / sec); put(at, np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .16 * np.minimum(1, (sec - x) * 40), vol)
HAPPY, ALERT = [(C, 4), (G - 12, 4), (A - 12, 3), (F - 12, 4)], [(D, 3), (D, 3), (A + 1 - 12, 4), (A - 12, 4)]
chip(0, 210, HAPPY); play(0, [(76, .5), (79, .5), (84, 1), (83, .5), (79, .5), (81, 1), (79, .5), (76, .5), (77, .5), (74, .5), (76, 1)], lead, 1.0)
for at, n in ((107, 79), (142, 84), (178, 88)): put(at, square(n, .3), .9); zap(at, 400, 1200, .12)
chip(210, 252, [(C, 4)], .6, False); zap(270, 1800, 200, .6, .5); put(288, thump(170, 30, .6), 1.4); put(290, boing(.6), .6); put(298, thump(150, 50, .2), .7)
for i in range(3): put(306 + i * 8, square(62 - i, .15), .8)
zap(337, 700, 900, .06); put(345, square(58, .2), .7); zap(374, 300, 520, .9, .3)
put(410, square(86, .3), .8); chip(412, 480, ALERT, 1.2); play(412, [(86, .25), (84, .25), (82, .25), (81, .25), (86, .25), (84, .25), (82, .25), (81, .25), (79, .5), (81, 1)], lead, 1.0)
for at in np.arange(480, 540, 7.5): put(at, snare(), .3); put(at, thump(110, 60, .08), .5)
play(480, [(62, .75), (62, .25), (69, 1), (65, .5), (62, .5), (69, 1)], lead, 1.1); zap(546, 200, 340, 1.1, .4)
for i in range(6): put(546 + i * 6, reedy(44 + i, .12), .4)
zap(586, 340, 90, 1.4, .5)
for i in range(3): put(604 + i * 11, bubble(420, 110, .15), 1.0, .4 - i * .4); put(604 + i * 11, square(74 - i * 5, .15), .9)
put(650, square(50, .5), .9)
for i in range(3): put(664 + i * 15, square((67, 71, 74)[i], .2), .7)
put(713, thump(190, 40, .25), 1.5); zap(713, 300, 2400, .5, .7); put(714, crash(.6), .4)
chip(735, 885, HAPPY, 1.15); play(735, [(79, .5), (84, .5), (88, 1), (86, .5), (84, .5), (86, 1), (84, .5), (81, .5), (84, 1), (83, .5), (79, .5), (84, 2)], lead, 1.1)
put(783, crash(), .8)
for i in range(9): put(735 + i * 15, thump(180, 60, .1), .4, (-1) ** (i // 4) * .5)
for n in (60, 72, 76, 79, 84): put(885, square(n, .45), .5)
save("blocks")
