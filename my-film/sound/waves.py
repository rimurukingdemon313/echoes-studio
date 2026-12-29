"""Score for WAVES: a duck's lullaby, something large under it, and one hat too few. Run: python sound/waves.py"""
from loop import *
N = 390; put = ring(N)
def sea(d): x = t(d); return low(rng.normal(size=len(x)), 700) * np.sin(np.pi * x / d) ** 2
def quack(q, d=.13): x = t(d); return low(np.sign(np.sin(2 * np.pi * q * x)) * np.exp(-x * 14), 1700)
for i in range(4): put(i * 97.5, sea(4.4), .7, (-1) ** i * .4)
# the lullaby, slower and thinner as the fin comes near
for i, (r0, m) in enumerate(((48, 4), (45, 3), (41, 4))):
    for q in range(4): put(i * 46 + q * 11.5, pluck(r0 + (0, 7, 12, 12 + m)[q], 1.0, .35), .6 - i * .1)
for a, n in ((0, 76), (23, 79), (46, 72), (69, 76), (92, 69), (104, 68)): put(a, xylo(n, .9), .55)
a, gap = 4.0, 30.0
while a < 128: put(a, thump(88, 38, .26), .9 + a / 128); put(a + 6, thump(76, 34, .2), .5 + a / 200); a += gap; gap = max(9, gap * .82)
for j, a in enumerate((20, 62, 96)): put(a, brass((29, 35, 30)[j], .9), .22 + j * .08)
put(8, quack(330), .22); put(14, quack(300), .2); put(124, bubble(380, 160, .3), .9)
# up it comes
put(140, whistle(40, .3, 72), .5); put(146, low(rng.normal(size=int(1.0 * SR)), 2600) * np.exp(-t(1.0) * 4), 1.9); put(146, crash(.8), .7); put(146, thump(140, 32, .6), 2.0)
for q in (36, 42, 47, 53): put(148, brass(q, 1.1), .36)
[put(152 + j * 7.5, tuba(30 + j % 2 * 6, .16), 1.0) for j in range(5)]
# he turns round
put(186, quack(420, .3), .5); put(186, whistle(70, .35, 92), .4); [put(192 + j * 5, quack(400 + (j % 2) * 60, .08), .3) for j in range(4)]
put(204, whistle(76, .4, 62), .3); put(216, xylo(79, .2), .5); put(221, xylo(84, .25), .5); put(226, swish(.35), .7)
put(238, bubble(500, 1300, .14), 1.0); put(240, crash(.6), .35)
# two hats
for i, (r0, m) in enumerate(((48, 4), (53, 4), (55, 4), (48, 4))):
    o = 240 + i * 26; put(o, tuba(r0 - 12, .24), .85); put(o + 13, tuba(r0 - 5, .24), .7)
    for q in range(4): put(o + q * 6.5, pluck(r0 + (0, 4, 7, 12)[q], .4, .6), .6, (-.3, .3)[q % 2]); put(o + q * 6.5, tick(), .3)
    [put(o + j * 6.5, xylo(n, .3), .55) for j, n in enumerate(((84, 88, 91, 88), (89, 93, 89, 84), (91, 86, 83, 86), (84, 91, 88, 84))[i])]
for a in (262, 288, 314): put(a, quack(440), .28); put(a + 6, quack(500), .28)
put(340, bubble(700, 200, .5), .9); put(344, whistle(84, .7, 64), .25); put(372, bubble(200, 420, .3), .6); save("waves", .01)
