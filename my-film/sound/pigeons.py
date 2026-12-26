"""Score for PIGEONS: a walking bass, finger snaps, and organised crime. Run: python sound/pigeons.py"""
from kit import *

song(690); say("pigeons")
def noir(a, b, vol=1.0):
    W_ = (38, 41, 43, 44, 45, 43, 41, 40, 43, 46, 48, 49, 50, 48, 45, 41)
    for i, at in enumerate(np.arange(a, b, 15)): put(at, pluck(W_[i % 16], .6, .45), .9 * vol); put(at + 7.5, snap(), .34 * vol, .3); put(at + 10, tick(.03), .2 * vol, -.3)
def mute(n, d): return low(brass(n, d, 0, .3), 1500)
def coo(at, vol=.5, pan=0.0):
    x = t(.45); f = 330 + 60 * np.sin(2 * np.pi * 2.2 * x); put(at, np.sin(2 * np.pi * np.cumsum(f) / SR) * (.6 + .4 * np.sin(2 * np.pi * 24 * x)) * np.sin(np.pi * x / .45) * .3, vol, pan)
def flap(at, n=6, vol=.4):
    for i in range(n): put(at + i * 2.4, low(swish(.07), 1800), vol, np.sin(i) * .5)
noir(0, 480); play(4, [(None, 1), (74, .75), (72, .25), (69, 1.5), (None, 1.5), (68, .5), (69, 1.5)], mute, .55); coo(70, .5, -.5); coo(130, .5, .5)
put(84, thump(120, 60, .1), .7)
flap(174, 8); flap(186, 8); put(196, bubble(700, 240, .2), .5); play(210, [(62, .25), (62, .75)], mute, .5)
flap(226, 5); coo(246, .4, .4); put(266, thump(130, 60, .1), .8); play(284, [(62, .25), (62, .75)], mute, .5)
for i, n in enumerate((62, 66, 69, 74, 78)): put(352 + i * 4, pluck(n, 1.0, .8), .34, (-1) ** i * .4)
put(390, reedy(50, .7), .4); put(390, reedy(56, .7), .3)
for i in range(6): put(402 + i * 13, thump(70, 45, .15), .6); put(406 + i * 13, thump(60, 40, .15), .4)
put(434, whistle(86, .35, 76), .12)
put(480, crash(), 1.0); put(481, thump(150, 35, .5), 1.2)
for i in range(22): flap(482 + i * 3.2, 2, .55)
for i in range(9): put(484 + i * 7.5, brass((62, 65, 68, 71)[i % 4] + 12 * (i % 2), .16, 0, .1), .32); put(484 + i * 7.5, snare(), .35)
for i in range(5): coo(486 + i * 13, .6, (-1) ** i * .6)
put(556, tick(), .4); noir(570, 660, .8); play(585, [(69, 1), (68, .5), (69, .5), (74, 1.5)], mute, .5); put(569, snap(), .7)
put(660, pluck(38, 1.2, .5), .9); put(660, mute(62, .7), .3); put(660, mute(65, .7), .25); put(672, snap(), .7); coo(674, .4, .3)
save("pigeons")
