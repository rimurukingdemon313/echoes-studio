"""Score for PAIR: a wash day tune, a lonely clothes line, a theft, and dancing slippers. Run: python sound/pair.py"""
from loop import *
N = 450; put = ring(N); B = 13
SHUT, SLIP, DING, LANDS, LINE, NIGHT, K1, K2, TOE, PULL, JUMP, FREE, HUG, COLD, IDEA, GO, BACK, WEAR, IN, LEAP = 14, 50, 64, 76, 104, 154, 170, 180, 190, 202, 224, 272, 288, 312, 328, 336, 350, 364, 408, 441
CH = [(41, 57, 60, 65), (46, 58, 62, 65), (43, 58, 62, 67), (48, 58, 60, 64)]
TUNE = [[(0, 77), (.5, 81), (1, 84), (1.5, 81)], [(0, 82), (.5, 79), (1, 77)], [(0, 79), (.5, 82), (1, 86), (1.5, 82)], [(0, 84), (.5, 82), (1, 79), (1.5, 76)]]
def wash(at, beats, vol=1.0, tune=True):
    for i in range(beats):
        b, *up = CH[(i // 2) % 4]; a = at + i * B
        put(a, tuba(b + (7 if i % 2 else 0), .3), .6 * vol); put(a, thump(130, 52, .14), .55 * vol); [put(a + B / 2, pluck(n, .18, .5), .3 * vol, (j - 1) * .4) for j, n in enumerate(up)]; put(a + B / 2, snare(), .13 * vol); put(a + B / 4, tick(), .1 * vol, .4); put(a + 3 * B / 4, tick(), .1 * vol, -.4)
        if tune and i % 2 == 0:
            for q, n in TUNE[(i // 2) % 4]: put(a + q * B, xylo(n, .3), .42 * vol, -.15); put(a + q * B, whistle(n, .16), .1 * vol, .2)
wash(0, 8, 1.0)
for i in range(SHUT + 2, DING - 2, 5): put(i, low(swish(.2), 900), .55, .5 if i % 2 else -.5); put(i + 2, bubble(260 + (i * 37) % 300, 700, .08), .28)
put(SHUT, thump(210, 70, .16), .8); put(SHUT, clank(), .25); put(SLIP, whistle(88, .45, 70), .4); put(SLIP + 4, bubble(800, 160, .4), .7)
put(DING, bell(88, 1.0), .5); put(DING + 3, boing(.35), .4); put(LANDS, thump(160, 48, .2), .8); put(92, bell(75, .5), .3); put(95, bell(74, .6), .3)
for i, n in enumerate((79, 77, 76, 74)): put(80 + i * 5, whistle(n, .17), .2, .6)                         # nothing to see here
# the line: everybody has somebody
for i, (b, a1, a2) in enumerate(((50, 65, 69), (46, 65, 70), (43, 62, 67), (45, 61, 67))): put(LINE + i * 12.5, pluck(b, .9, .4), .6); put(LINE + i * 12.5 + 4, pluck(a1, .5, .4), .28, -.3); put(LINE + i * 12.5 + 8, pluck(a2, .5, .4), .28, .3)
for q, n, d in ((0, 74, .5), (12, 77, .35), (20, 76, .3), (26, 74, .35), (34, 69, .4)): put(LINE + q, whistle(n, d, n - .4), .3)
for i, n in enumerate((69, 74, 79)): put(LINE + 40 + i * 3, brass(n - 12, .14), .36)
# the night visit
for i in range(5): put(NIGHT + i * 4, tick(), .5); put(NIGHT + i * 8, pluck(38 + (i % 2) * 3, .25, .5), .5)
for i in (0, 10): put(NIGHT + 2 + i, low(whistle(48, .25, 43), 500), .5)
for a in (K1, K2): put(a, clank(), .55); put(a, thump(200, 60, .18), .9)
for i, n in enumerate((62, 65, 68)): put(TOE + i * 3.5, pluck(n + 12, .2, .6), .5)
for i in range(7): put(PULL + i * 3, reedy(50 + i * 1.5, .13), .32 + i * .03)
put(JUMP, boing(.5), .6); put(JUMP + 1, crash(.5), .42); put(JUMP + 2, thump(170, 40, .4), 1.0)
for i, n in enumerate((41, 53, 56, 59)): put(JUMP + 4, brass(n, .7, -1, .3), .36, (i - 1.5) * .3)
for i in range(6): put(JUMP + 28 + i * 3, square(70 + (i % 2) * 3, .07) * .5, .22)                          # she tells him what she thinks
put(JUMP + 30, tuba(45, .5), .5); put(JUMP + 40, tuba(42, .7), .5)
put(FREE, bubble(300, 900, .2), .6); put(FREE + 2, swish(.3), .4)
for i, n in enumerate((65, 69, 72, 77, 81)): put(HUG - 4 + i * 3, xylo(n, .6), .5); put(HUG - 4 + i * 3, bell(n + 12, .5), .1)
for n in (53, 57, 60, 65): put(HUG, pluck(n, .9, .4), .4)
for i in range(16): put(COLD - 4 + i * 1.5, tick(), .34 if i % 2 else .2, .3)                                     # teeth, or toes
put(COLD, whistle(76, .6, 71), .3); put(IDEA, bell(84, .5), .5); put(IDEA + 3, bell(88, .6), .5)
for i in range(9): put(GO + i * 3, pluck(60 + i, .1, .7), .42, -.5 if i < 4 else .1); put(GO + i * 3, tick(), .4)
for i in range(4): put(WEAR + i * 2, bubble(500 + i * 120, 1100 + i * 120, .09), .6)
put(WEAR, crash(.6), .36); put(WEAR, thump(160, 44, .3), .8); [put(WEAR, brass(n, .3), .34) for n in (53, 60, 65, 69)]
wash(N - 6 * B, 6, 1.0)
for i in range(3): put(IN + i * 7, boing(.2), .4); put(IN + i * 7 + 12, bubble(300, 800, .1), .5)
put(LEAP, boing(.3), .42); save("pair", .01)
