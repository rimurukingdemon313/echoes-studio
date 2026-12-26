"""Score for ALARM: a lullaby against a boxing match. Run: python sound/alarm.py"""
from kit import *

song(795); say("alarm")
def bells(at, n=1, vol=.9):
    for i in range(int(n * 14)): put(at + i * 2.1, clank(), .22 * vol, (-1) ** i * .4); put(at + i * 2.1, xylo(96 + (i % 2) * 4, .1), .4 * vol, (-1) ** i * .4)
def lull(a, b, vol=.36):
    for i, at in enumerate(np.arange(a, b, 7.5)): put(at, xylo((72, 79, 76, 79, 77, 81, 79, 76)[i % 8], .6), vol, np.sin(i) * .4)
def fight(a, b, r=40, vol=1.0):
    for i, at in enumerate(np.arange(a, b, 7.5)):
        put(at, pluck(r + (0, 0, 3, 0, 5, 0, 3, -2)[i % 8], .22, .95), .6 * vol); put(at, pluck(r + 7 + (0, 0, 3, 0, 5, 0, 3, -2)[i % 8], .22, .95), .35 * vol, .3)
        if i % 4 == 0: put(at, thump(130, 42, .2), .9 * vol)
        if i % 4 == 2: put(at, snare(), .4 * vol)
        put(at, tick(.02), .2 * vol, -.3)
def gong(at): put(at, clank(), .7); put(at, xylo(84, 1.2), .9); put(at + 8, xylo(84, 1.2), .6)
lull(0, 100); put(105, crash(), .9); gong(106); fight(108, 165)
put(168, bells(168, .9, .5) or tick(), .1); put(196, swish(.2), .7); put(210, thump(170, 35, .4), 1.4); put(210, bubble(500, 90, .25), .9); lull(222, 330, .3)
put(255, swish(.3), .4)
for i in range(4): put(262 + i * 11, tick(), .4)
put(313, bubble(300, 900, .12), .6); put(320, reedy(52, .5), .4)
put(367, crash(), .9); bells(367, 1.2, 1.1); fight(369, 405, 41)
fight(405, 453, 43); put(425, swish(.25), .8); put(438, swish(.2), .8); put(453, thump(140, 40, .4), 1.5); put(453, crash(), .6); put(456, boing(.6), .6); play(456, [(64, .5), (69, 1)], lambda n, d: brass(n, d), .4)
gong(479); fight(480, 522, 45); put(520, swish(.3), .9); put(524, whistle(96, .9, 60), .3); put(549, xylo(98, .5), .5, .5)
for i, n in enumerate((72, 76, 79, 84, 79, 76)): put(552 + i * 3, pluck(n, .8, .5), .3)
lull(570, 675, .34)
for i in range(5): put(578 + i * 19, whistle(98 + (i * 5) % 7, .12, 101), .1, (-1) ** i * .6); put(582 + i * 19, whistle(101, .1, 97), .1, (-1) ** i * .6)
put(676, swish(.3), .6); put(687, thump(110, 50, .2), .9)
for i, n in enumerate((60, 59, 58, 57)): put(703 + i * 13, brass(n, .4 if i < 3 else 1.3, -2 if i == 3 else 0, .1), .4)
put(780, xylo(60, .8), .4); put(745, tick(), .5)
save("alarm")
