"""Score for GYM: a workout song that runs out of breath on January 2nd, and comes back at night, heavier every month. Run: python sound/gym.py"""
from loop import *
N = 450; put = ring(N)
D2, D3, D4, HEAP, NIGHT, LEAP, ON, LIGHT, BAND, YEAR, GO = 52, 88, 122, 146, 206, 214, 226, 306, 348, 366, 378
BUFF = (240, 258, 276, 294)
def kick(a, v=1.0): put(a, thump(150, 42, .16), 1.3 * v)
def clap(a, v=.6): put(a, snap(), v); put(a, snare(.07), .5 * v)
def bass(a, q, v=.8, sec=.12): put(a, tuba(q, sec), v)
def lead(a, q, v=.34, sec=.14): put(a, brass(q, sec), v); put(a, bell(q + 12, .4), .3)
def gym(a, b, roots, tune, v=1.0, hard=0):
    j = 0
    while a + j * 3.5 < b - 1:
        x = a + j * 3.5; q = roots[(j // 8) % len(roots)]
        j % 4 == 0 and kick(x, v); j % 4 == 2 and (put(x, tick(), .5 * v), bass(x, q + 12, .6 * v)); j % 8 == 4 and clap(x, .7 * v); bass(x, q, .5 * v + .25 * v * (j % 2 == 0), .09)
        j % 2 == 0 and tune[(j // 2) % len(tune)] and lead(x, tune[(j // 2) % len(tune)], .3 * v); hard and j % 2 and put(x, pluck(q + 24, .08, .4), .3 * v); j += 1
put(0, crash(1.0), .55); gym(0, D2, (45, 48), (69, 0, 72, 74, 76, 74, 72, 0))
# January 2nd: out of breath. January 3rd: a snack
for j, (q, sl) in enumerate(((69, -.5), (67, -.8), (64, -1), (60, -1.6))): put(D2 + 3 + j * 8, brass(q, .24, sl, .3), .42); kick(D2 + 3 + j * 8, .6); put(D2 + 7 + j * 8, high(rng.normal(size=int(SR * .16)), 1500) * np.sin(np.pi * np.linspace(0, 1, int(SR * .16))), .22)
for j in range(8): put(D3 + 2 + j * 4, bubble(180 + 30 * (j % 3), 320, .05), .7); j % 2 or bass(D3 + 2 + j * 4, (45, 40)[j // 2 % 2], .6)
put(D3, boing(.25), .5); put(118, whistle(66, .35, 88), .3); put(128, thump(140, 50, .14), 1.0); put(D4 + 2, whistle(80, .2, 60), .2)
# what lands on him
LANDS = (128, HEAP, HEAP + 7, HEAP + 14, HEAP + 21, HEAP + 28, HEAP + 35, HEAP + 42, HEAP + 48)
for i, a in enumerate(LANDS): put(a - 5, swish(.16), .4, (-.4, .4)[i % 2]); put(a, thump(190 - 8 * i, 70, .1), 1.0); put(a, pluck(64 - 2 * i, .3, .5), .6); put(a + 3, reedy(64 - 2 * i, .16), .26)
for i in range(6): put(HEAP + i * 9, snap(), .35); put(HEAP + i * 9, tick(), .5)
# night
for j, q in enumerate((57, 60, 64, 63)): put(NIGHT - 12 + j * 7, bell(q, 1.2), .4)
put(NIGHT, low(rng.normal(size=int(SR * .7)), 300) * np.sin(np.pi * np.linspace(0, 1, int(SR * .7))), .5); put(NIGHT + 2, bell(93, .5), .3); put(NIGHT + 4, bell(96, .5), .3); put(LEAP - 2, whistle(60, .36, 88), .34)
put(ON, thump(150, 40, .24), 1.6); put(ON, crash(1.0), .5); put(ON, boing(.3), .5)
gym(ON, LIGHT - 3, (45, 45, 48, 50), (69, 72, 76, 72, 74, 0, 76, 79), 1.05, 1)
for i, a in enumerate(BUFF): put(a, thump(120, 34, .3), 1.5); put(a, brass(45 + 3 * i, .3), .5); put(a, brass(52 + 3 * i, .3), .4); put(a, clank(), .4); put(a, crash(.5), .3)
# the light
put(LIGHT - 3, snap(), .9); put(LIGHT, crash(1.8), .6); [put(LIGHT, brass(q, 1.1), .24) for q in (45, 57, 61, 64, 69)]; [put(LIGHT + 2 + j * 3, bell(q, 1.4), .34) for j, q in enumerate((81, 85, 88, 93, 97))]
put(LIGHT + 10, boing(.4), .8); [put(LIGHT + 11 + j * 2, bubble(500 + 90 * (j % 4), 900, .04), .5) for j in range(9)]; put(LIGHT + 24, thump(80, 40, .3), .9); put(LIGHT + 34, thump(80, 40, .3), .9)
put(BAND, whistle(70, .3, 90), .32); put(BAND + 10, snap(), 1.4); put(BAND + 10, boing(.3), .7); put(BAND + 14, thump(90, 40, .2), 1.0)
put(YEAR, bell(72, 1.2), .6); put(YEAR, crash(.8), .4); [put(YEAR + j * 3, bell(q, .7), .4) for j, q in enumerate((76, 79, 84, 88))]; put(YEAR + 2, whistle(62, .36, 86), .24)
gym(GO, N - 11, (45, 48, 50, 48), (81, 0, 84, 86, 88, 86, 84, 81), 1.05, 1); put(GO, crash(.9), .5)
for a in (GO + 6, GO + 20, GO + 34, GO + 48): x = t(.2); put(a, (np.sin(2 * np.pi * 2350 * x) + np.sin(2 * np.pi * 2470 * x)) * (1 + .6 * np.sin(2 * np.pi * 36 * x)) * np.sin(np.pi * x / x[-1]) * .13, .6, -.4)
put(N - 11, swish(.3), .6)
save("gym", .01)
