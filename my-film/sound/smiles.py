"""Score for SMILES: a machine polka, a stamp, a happy note, one wrong one. Run: python sound/smiles.py"""
from loop import *
N = 300; put = ring(N)
for i in range(5):
    a, r = i * 60, (60, 65, 67, 60, 67)[i]; no = i == 3 - 0 and False or (-i) % 5 == 3
    for q in range(4): put(a + q * 15, tuba(r - 24 + (0, 7, 0, 7)[q], .28), .8); put(a + 7.5 + q * 15, reedy(r + (4 if q % 2 else 0), .1), .3); put(a + 7.5 + q * 15, snare(.08), .25)
    put(a + 2, high(swish(.5), 700), .5); put(a + 44, thump(150, 32, .4), 1.7); put(a + 44, high(clank(), 900), .8); put(a + 40, swish(.15), .7)
    if no: put(a + 49, brass(50, .4, -3, 1), .8); put(a + 52, boing(.35), .5)
    else: [put(a + 48 + k * 3, xylo(r + 12 + n, .4), .6) for k, n in enumerate((0, 4, 7, 12))]
save("smiles", .01)
