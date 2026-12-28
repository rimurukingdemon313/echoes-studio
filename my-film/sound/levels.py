"""Score for LEVELS: nine bosses, each one shorter and higher than the last, then a kitten. Run: python sound/levels.py"""
from loop import *
N = 456; put = ring(N); DUR = (44, 38, 34, 30, 26, 22, 20, 18, 26); a = 0
for n, D in enumerate(DUR):
    hit = round(D * .52); r = 38 + n; st = D / 8
    for i in range(8):
        q = a + i * st; put(q, tuba(r + (0, 12, 0, 7, 0, 12, 3, 7)[i], .12), .8); put(q, tick(), .5)
        if i % 2 == 0: put(q, thump(150, 44, .12), 1.0)
        elif i != 5: put(q, snare(.05), .4)
        put(q, pluck(r + 24 + (0, 7, 12, 7, 3, 7, 10, 12)[i], .1, .7), .45)
    put(a, xylo(72 + n, .2), .7); put(a, swish(.2), .5); put(a + hit - 4, swish(.18), 1.1); put(a + hit, high(clank(), 1500), .9); put(a + hit, thump(210 - n * 8, 38, .2 + n * .03), 1.6 + n * .05); put(a + hit, crash(.3 + n * .05), .3); put(a + hit + 2, brass(60 + n, .15), .5); a += D
L = a; DROP = L + 66; GO = N - 34
put(L, thump(120, 24, .7), 1.8); [put(L + 6 + i * 9, thump(70, 34, .2), 1.2) for i in range(4)]
put(L + 20, xylo(84, .5), .7); put(L + 30, xylo(88, .5), .7); x = t(.45); put(L + 46, np.tanh(2 * np.sin(2 * np.pi * np.cumsum(620 + 260 * np.sin(np.pi * x / .45)) / SR)) * np.sin(np.pi * x / .45), .4)
play(L + 54, [(72, .3), (76, .3), (79, .3), (84, .5)], xylo, .8); put(DROP, whistle(80, .3, 60), .3); put(DROP + 10, clank(), 1.0); put(DROP + 10, thump(200, 60, .12), 1.0); put(DROP + 26, swish(.3), .8); put(DROP + 38, high(clank(), 1500), .6)
play(DROP + 44, [(79, .1), (79, .1), (84, .5)], brass, .9); cheer(DROP + 44, 1.0, .35)
put(GO - 10, brass(39, .4), .9); put(GO, swish(.3), 1.2); put(GO + 5, high(clank(), 1500), 1.0); put(GO + 5, thump(180, 30, .4), 2.0); put(GO + 5, crash(.8), .5)
save("levels", .01)
