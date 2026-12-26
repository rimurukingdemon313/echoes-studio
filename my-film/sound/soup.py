"""Score for SOUP. A street organ waltzing along in two, a harpsichord for the emperor, one very lonely cannon. Times match src/Soup.tsx. Run: python sound/soup.py"""
from kit import *

song(4125); say("soup")
S1, S2 = 1395, 2760


def pipe(note, sec):
    """A small wooden organ pipe: the sound of a Dutch street."""
    x = t(sec); w = 2 * np.pi * hz(note) * x + .12 * np.sin(2 * np.pi * 6 * x)
    y = np.sin(w) + .32 * np.sin(2 * w) + .16 * np.sin(3 * w) + .1 * np.sin(4 * w) + .05 * high(rng.normal(size=len(x)), 3000) * np.exp(-x * 30)
    return y * np.minimum(1, x * 70) * np.minimum(1, (sec - x) * 26) * .34
def organ(at, notes, vol=.4, up=12, pan=-.15):
    for n, b in notes:
        if n: put(at, pipe(n + up, b * .5 * .86), vol, pan); put(at, pipe(n + up - 12, b * .5 * .7), vol * .4, -pan)
        at += b * 15
def pump(a, b, chords, vol=1.0):
    """Organ chords off the beat, bass on it."""
    for i, at in enumerate(np.arange(a, b, 15)):
        r, th = chords[(i // 2) % len(chords)]; put(at, tuba(r - 24 + (7 if i % 2 else 0), .3), .4 * vol)
        for d in (0, th, 7): put(at + 7.5, pipe(r + d, .13), .17 * vol, .25)
def harpsi(at, notes, vol=.34, up=12):
    for n, b in notes:
        if n: put(at, pluck(n + up, .5, 1.0), vol, -.1); put(at + .4, pluck(n + up + 12, .3, 1.0), vol * .5, .15)
        at += b * 15
def quack(at, vol=.5, up=0):
    x = t(.15); f = 330 + up - 700 * x; w = np.cumsum(f) / SR; put(at, (low(high(np.sign(np.sin(2 * np.pi * w)) * (.7 + .3 * np.sin(2 * np.pi * 62 * x)), 500), 2400)) * np.sin(np.pi * x / .15) ** .6, vol * .7)
def moo(at, vol=.4, sec=1.1, n=43): put(at, low(brass(n, sec, -3, .15), 620), vol * 1.7)
def simmer(a, b, vol=.18):
    for at in np.arange(a, b, 5): put(at + rng.uniform(0, 3), bubble(180 + rng.uniform(0, 160), 420 + rng.uniform(0, 260), .07), vol, rng.uniform(-.3, .3))
def drums(a, b, vol=.4):
    for i, at in enumerate(np.arange(a, b, 7.5)): put(at, snare(), vol * (1 if i % 4 == 0 else .5))
    for at in np.arange(a, b, 15): put(at, thump(95, 48), vol)
def fuse(a, b, vol=.16):
    x = t((b - a) / 30); put(a, high(rng.normal(size=len(x)), 4000) * (.6 + .4 * np.sin(2 * np.pi * 23 * x)) * np.minimum(1, x * 9), vol)
def hush(at, sec=1.0, n=88, vol=.14): x = t(sec); put(at, np.sin(2 * np.pi * hz(n) * x) * np.minimum(1, x * 3) * np.minimum(1, (sec - x) * 5), vol)
GAY = [(C, 4), (G - 12, 4), (F, 4), (G - 12, 4)]
THEME = [(G, .5), (C + 12, .5), (B, .5), (A, .5), (G, 1), (E, 1), (F, .5), (A, .5), (G, .5), (F, .5), (E, 1), (D, 1)]


def clang(at):
    put(at, clank(), 1.0); x = t(1.7); put(at, sum(np.sin(2 * np.pi * f * x) * np.exp(-x * d) for f, d in ((392, 2.2), (988, 3.6), (1571, 5), (2350, 8))) * .3, .9); put(at, thump(170, 40, .5), 1.1)


# 0 the last calm second
organ(0, THEME[:7], .42); pump(0, 54, GAY, .8); simmer(0, 54)
put(55, tick(), .8); hush(60, 2.2); put(84, tick(), .4); put(99, tick(), .4); put(114, tick(), .4); put(128, swish(.7), .6)
# 150 the tiles
organ(150, [(E, .5), (G, .5), (C + 12, 1), (B, .5), (A, .5), (G, 1)], .36); put(158, bubble(), .5); put(168, bubble(500, 1300), .5); pump(150, 238, GAY, .75)
put(242, thump(160, 38, .5), 1.3); put(242, clank(), .5); put(247, bubble(700, 260, .16), .5); put(268, tick(), .5); put(280, boing(.6), .3)
# 315 the ducks may pass
pump(315, 420, [(F, 4), (C, 4), (F, 4), (G - 12, 4)], .8); organ(315, [(A, .5), (F, .5), (A, .5), (C + 12, .5), (A, 1), (F, 1), (G, .5), (E, .5), (G, .5), (C + 12, .5), (G, 1)], .36)
put(343, whistle(79, .3, 67), .3); quack(362, .5); [quack(372 + i * 8, .28, 260 + i * 30) for i in range(5)]
put(431, thump(140, 50), 1.0); put(432, clank(), .45); put(436, thump(100, 60, .1), .5); put(461, brass(46, .6, -3), .55)
# 495 the bath
harpsi(495, [(D, .5), (F + 1, .25), (A, .25), (D + 12, .5), (A, .5), (B, .5), (G, .5), (A, .5), (F + 1, .5), (G, .5), (E, .5)], .36); [put(495 + i * 15, tuba((38, 45)[i % 2], .25), .3) for i in range(5)]
[put(570 + i * 7, brass((57, 55, 60, 57, 53, 50)[i], .17), .4) for i in range(6)]
quack(600, .35); quack(632, .6); put(637, thump(200, 90, .12), .6); [put(640 + i * 6, bubble(620 - i * 60, 260 - i * 18, .13), .5) for i in range(7)]; put(662, brass(52, .6, -5), .45); put(685, bubble(400, 1500, .12), .6); harpsi(690, [(A, .25), (D + 12, .75)], .4)
# 720 the flag
drums(720, 810, .3); [put(720 + a, brass(n, b), .42) for a, n, b in ((0, 60, .2), (8, 60, .2), (15, 65, .4), (30, 69, .6), (60, 72, .6), (90, 77, .9))]
for i, a in enumerate((36, 66, 96)): put(720 + a, thump(130 - i * 20, 40, .4), .7 + i * .15); put(720 + a, swish(.4), .4 + i * .15)
put(822, low(np.sign(np.sin(2 * np.pi * np.cumsum(70 + 26 * np.sin(2 * np.pi * 1.1 * t(1.3))) / SR)), 700) * np.exp(-t(1.3) * 1.6), .22); put(850, whistle(60, .7, 74), .3)
# 885 the galley
organ(885, [(C, .5), (E, .5), (G, .5), (E, .5), (A, .5), (G, .5), (E, 1), (F, .5), (D, .5), (E, .5), (C, .5)], .36, 12); pump(885, 1020, [(C, 4), (F, 4), (C, 4), (G - 12, 4)], .7); simmer(885, 1060, .16)
for i, a in enumerate((12, 34, 56, 78)): put(885 + a, swish(.3), .3); put(885 + a + 17, bubble(260 + 60 * i, 700 + 90 * i, .15), .7)
for i in range(3): put(971 + i * 9, thump(180, 90, .1), .5, .4)
put(1026, high(rng.normal(size=int(.06 * SR)), 1500) * np.exp(-t(.06) * 50), .9); put(1027, clank(), .4); put(1030, whistle(80, .25, 72), .35)
# 1065 the cows
pump(1065, 1170, [(G, 4), (D, 4), (C, 4), (G, 4)], .55); organ(1065, [(B, 1), (G, 1), (A, 1), (D, 1), (E, 1), (C, 1), (D, 1)], .28)
[put(1070 + i * 13, high(low(rng.normal(size=int(.08 * SR)), 2200), 400) * np.exp(-t(.08) * 40), .35) for i in range(3)]; moo(1112, .36); put(1180, swish(.4), .3); moo(1196, .5, .8, 46)
# 1230 the other ship
organ(1230, [(E, .5), (G, .5), (E, .5), (C, .5)], .3); [put(1260 + i * 15, thump(80, 42, .35), .55 + i * .05) for i in range(6)]
for i, n in enumerate((38, 41, 44)): put(1262 + i * 26, brass(n, .85), .5)
[put(1342 + i * 1.6, clank(), .3, .1 + i * .06) for i in range(6)]; put(1358, brass(35, 1.0, -1), .55); quack(1378, .4)
# 1395 stop / soup
put(S1 + 3, brass(50, .5, 2), .9); put(S1 + 3, thump(), .7); put(S1 + 3, snare(), .5)
put(S1 + 54, brass(62, .22, 5), .42); put(S1 + 62, brass(64, .25, 6), .42); put(S1 + 80, tick(), .4)
put(S1 + 96, brass(46, .9, 2), 1.0); put(S1 + 96, brass(53, .9, 2), .7); put(S1 + 96, thump(150, 38, .6), 1.1)
put(S1 + 146, bubble(500, 1500), .6); organ(S1 + 150, [(G, .5), (C + 12, .5), (E + 12, .5), (C + 12, .5), (G, .5)], .42); pump(S1 + 150, S1 + 198, [(C, 4)], .8); put(S1 + 176, bubble(300, 1300, .13), .6)
put(S1 + 204, tick(), .7); put(S1 + 212, brass(43, .7, -2), .55)
# 1635 loading
L = S1 + 240
drums(L, L + 60, .26); put(L + 36, swish(.3), .5); put(L + 50, thump(150, 55), .9); put(L + 50, clank(), .4); put(L + 67, tick(), .8); fuse(L + 70, L + 195)
for i in range(8): put(L + 75 + i * 15, tick(), .35 + .04 * i); put(L + 75 + i * 15, pluck(45 + i, .3, .3), .35 + .03 * i)
put(L + 74, thump(180, 100, .1), .5); quack(L + 84, .4); quack(L + 134, .5, 80); [put(L + 160 + i * 5, swish(.12), .4) for i in range(6)]; quack(L + 164, .6, 150)
put(L + 195, shot(), 1.5); put(L + 195, thump(120, 26, 1.5), 1.7); put(L + 195, low(rng.normal(size=int(1.2 * SR)), 500) * np.exp(-t(1.2) * 4), 1.1)
# 1845 the flight
Y = L + 210
x = t(6.3); put(Y, high(low(rng.normal(size=len(x)), 2600), 700) * (.6 + .4 * np.sin(2 * np.pi * 7 * x)) * np.minimum(1, (6.3 - x) * 6), .16)
for i, at in enumerate(np.arange(Y + 15, Y + 180, 7.5)): put(at, pluck((57, 64, 69, 64, 60, 65, 69, 65)[i % 8], .3, .9), .3 + .1 * (i % 2 == 0)); put(at, tick(), .2)
[put(at, tuba(33 + 5 * (i % 4 > 1), .3), .5) for i, at in enumerate(np.arange(Y + 15, Y + 180, 15))]
quack(Y + 46, .7, 100); put(Y + 100, whistle(86, .3, 70), .35); put(Y + 108, swish(.4), .5); put(Y + 152, high(rng.normal(size=int(.09 * SR)), 2500) * np.exp(-t(.09) * 35), .9); put(Y + 162, whistle(66, .8, 82), .3)
# 2040 the hit
H = Y + 195
hush(H, 1.2); put(H + 14, tick(), .5); put(H + 29, tick(), .5); clang(H + 48); put(H + 50, swish(1.0), 1.0); put(H + 52, bubble(140, 900, .5), .9)
[put(H + 70 + i * 2.4, bubble(500 + rng.uniform(0, 700), 200, .05), .22, rng.uniform(-.5, .5)) for i in range(38)]; put(H + 152, thump(200, 110, .1), .7); put(H + 153, bubble(900, 300, .12), .6); put(H + 172, tick(), .5)
# 2235 the leak
K = H + 195
x = t(1.25); put(K, high(low(rng.normal(size=len(x)), 1500), 300) * np.minimum(1, (1.25 - x) * 20), .4); put(K + 38, bubble(700, 300, .1), .8); put(K + 48, whistle(76, .25, 72), .25)
put(K + 68, bubble(200, 1200, .14), .9); x = t(3.1); put(K + 68, high(low(rng.normal(size=len(x)), 1700), 350) * np.minimum(1, (3.1 - x) * 9), .22); put(K + 70, brass(56, .5, -5), .5)
organ(K + 105, [(C, .5), (E, .5), (G, .5), (A, .5), (G, .5), (E, .5), (C, .5)], .36); pump(K + 105, K + 157, [(C, 4), (F, 4)], .5); put(K + 128, bubble(300, 500, .12), .4); put(K + 148, bubble(300, 500, .12), .4)
# 2400 the white flag
V = K + 165
[put(V + 10 + i * 9, brass(60 - i * 2, .32, -1), .42) for i in range(5)]; put(V + 57, thump(110, 50), .5); [put(V + 78 + i * 6, clank(), .1) for i in range(7)]
organ(V + 80, [(G, .5), (F, .5), (E, .5), (D, .5), (C, 1.5)], .3); put(V + 140, brass(52, .2), .4); put(V + 147, brass(56, .3, 4), .42)
# 2580 the spoons
O = V + 180
drums(O, O + 60, .42); [put(O + a, brass(n, .3), .4) for a, n in ((0, 45), (15, 45), (30, 48), (45, 45))]; put(O + 62, thump(130, 50), .6)
[put(O + 78 + i * 4, clank(), .3, i * .25) for i in range(3)]; organ(O + 80, [(C, .5), (E, .5), (G, .5), (C + 12, .5)], .42)
put(O + 112, whistle(62, .5, 78), .25); put(O + 142, bubble(1100, 400, .09), .8); put(O + 150, brass(50, .3), .42); put(O + 160, brass(46, .8, -4), .5)
# 2760 the letter
harpsi(S2, [(D, .5), (F, .25), (A, .25), (D + 12, .5), (A, .5), (A + 1, .5), (G, .5), (A, .5), (F, .5), (E, .5)], .36); [put(S2 + i * 15, tuba((38, 45)[i % 2], .25), .3) for i in range(5)]; put(S2 + 38, swish(.2), .3)
put(S2 + 92, tick(), .7); [put(S2 + 97 + i * 8, brass((62, 65, 69, 74)[i], .2, 2), .5) for i in range(4)]
simmer(S2 + 106, S2 + 190, .3); x = t(1.5); put(S2 + 106, brass(45, 1.45, 12), .35); put(S2 + 128, whistle(88, .8, 70), .25)
put(S2 + 150, thump(150, 28, 1.0), 1.5); [put(S2 + 150, brass(n, 1.1), .6) for n in (38, 45, 50)]; quack(S2 + 178, .5)
# 2955 the war
A0 = S2 + 195
drums(A0, A0 + 66, .5); [put(A0 + a, brass(n, b), .5) for a, n, b in ((0, 50, .3), (15, 50, .2), (23, 53, .2), (30, 57, .45), (45, 50, .4))]
pump(A0 + 75, A0 + 195, [(F, 4), (C, 4), (G - 12, 4), (C, 4)], .55); organ(A0 + 75, [(A, .5), (F, .5), (A, .5), (C + 12, .5), (G, 1), (E, 1), (D, .5), (G, .5), (F, .5), (D, .5), (C, 1)], .32)
quack(A0 + 72, .5); [quack(A0 + 86 + i * 24 + j * 4, .2, 260 + j * 40) for i in range(4) for j in range(3)]; quack(A0 + 192, .5)
# 3165 the talking
T = A0 + 210
harpsi(T, [(G, .25), (B, .25), (D + 12, .25), (B, .25), (C + 12, .25), (A, .25), (B, .25), (G, .25)] * 5, .24)
for i in range(9): put(T + 6 + i * 16, brass(52 + (i * 5) % 7, .16, 1), .38, -.6); put(T + 14 + i * 16, brass(45 + (i * 3) % 6, .16, -1), .4, .6)
[put(T + 18 + i * 7, swish(.12), .3) for i in range(22)]; put(T + 100, clank(), .4); hush(T + 172, .4, 84, .1)
put(T + 184, thump(140, 34, .7), 1.1); [put(T + 186 + i * 2.5, high(low(rng.normal(size=int(.07 * SR)), 5000), 900) * np.exp(-t(.07) * 40), .5, rng.uniform(-.6, .6)) for i in range(14)]
# 3390 the money
M = T + 225
pump(M, M + 105, GAY, .75); organ(M, THEME[:9], .34)
for a in (14, 34, 54, 74, 94): put(M + a + 13, thump(130, 60), .7); [put(M + a + 13 + j * 1.5, clank(), .16) for j in range(3)]
[put(M + 120 + i * 7, brass((55, 58, 62)[i], .18, 1), .42) for i in range(3)]; put(M + 146, bubble(300, 1300, .12), .6); put(M + 148, thump(150, 38, .5), 1.0); put(M + 154, brass(48, 1.0, -6, .5), .6)
# 3585 the picnic
N = M + 195
organ(N, [(E, .5), (G, .5), (C + 12, 1), (B, .5), (G, .5), (A, 1), (G, .5), (E, .5)], .36); pump(N, N + 90, [(C, 4), (G - 12, 4), (F, 4)], .65); simmer(N, N + 104)
put(N + 98, whistle(64, 1.5, 96), .3); put(N + 105, swish(.3), .6); put(N + 146, thump(170, 60), .9); put(N + 146, clank(), .4); quack(N + 162, .7)
# 3765 the title
Z = N + 180
[(put(Z + 15 + i * 9, bubble(420 + i * 90, 900 + i * 200), .5), put(Z + 15 + i * 9, pipe((72, 76, 79, 84)[i], .3), .4)) for i in range(4)]; quack(Z + 51, .4)
put(Z + 78, swish(.8), .3); pump(Z + 90, Z + 300, GAY, .8); organ(Z + 90, THEME + [(E, .5), (G, .5), (C + 12, 1), (B, .5), (D + 12, .5), (C + 12, 2)], .4)
put(Z + 120, thump(), .5); put(Z + 180, bubble(), .5); put(Z + 204, bubble(260, 900, .16), .5); put(Z + 250, bubble(200, 700, .2), .7); quack(Z + 256, .6)
for n in (48, 60, 64, 67, 72): put(Z + 300, pipe(n, 1.2), .3)
put(Z + 300, tuba(36, .6), .5); quack(Z + 322, .35)

save("soup")
