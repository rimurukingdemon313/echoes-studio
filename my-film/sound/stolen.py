"""Score for STOLEN: one gallop through five worlds, each in its own key and with its own instrument. Run: python sound/stolen.py"""
from loop import *
N = 270; put = ring(N); B = 6.75
KEYS = (0, 3, 5, 7, 10); TUNE = ((69, 0), (69, 1), (72, 2), (76, 3), (75, 4), (76, 5), (72, 6), (69, 7))
def water(q, d): return bubble(440 * 2 ** ((q - 69) / 12) * .96, 440 * 2 ** ((q - 69) / 12) * 1.06, d + .08) * 1.1
V = (lambda q, d: xylo(q, d + .15), water, lambda q, d: bell(q + 12, d + .35), lambda q, d: square(q, d) * .5, lambda q, d: brass(q - 12, d + .08))
for w in range(5):
    a, up = w * 54, KEYS[w]
    for j in range(8): b = a + j * B; put(b, tuba((33, 40)[j % 2] + up % 7, .13), .75); put(b, thump(112, 48, .09), .75 if j % 2 == 0 else .4); put(b + B / 2, tick(), .3); put(b + B * .75, tick(), .22); j % 2 and put(b, snare(.05), .34)
    for q, j in TUNE: put(a + j * B, V[w](q + up - (12 if up > 6 and w != 3 else 0), .14), .62, (-.25, .25)[j % 2])
    # he lands, swipes and misses; she is carried off; the camera dives
    put(a, thump(230, 80, .14), 1.3); put(a + 1, bubble(300, 520, .08), .6); put(a + 13, boing(.28), .8); put(a + 17, swish(.18), .9); put(a + 18, whistle(76, .26, 92), .28, .3); put(a + 24, thump(260, 100, .1), 1.0); put(a + 24, reedy(52, .12), .35)
    put(a + 34, whistle(64, .3, 86), .3); x = t(.62); put(a + 36, low(rng.normal(size=len(x)), 2400) * np.sin(np.pi * x / .62) ** 2, 1.2); put(a + 51, bell(93, .4), .22)
put(54 + 2, bubble(200, 900, .3), .5); put(108 + 4, whistle(96, .5, 90), .12); put(216 + 2, thump(90, 40, .3), .8)
for w in range(5): put(w * 54 + 4, whistle(78 + w, .1, 84 + w), .22, .3); put(w * 54 + 8, whistle(82 + w, .1, 76 + w), .22, .3)
save("stolen", .01)
