"""Score for CHAIR: a national anthem with nowhere to sit. Run: python sound/chair.py"""
from kit import *

song(780); say("chair")
br = lambda n, d: brass(n, d)
def march(a, b, r=50, vol=1.0):
    for i, at in enumerate(np.arange(a, b, 7.5)):
        if i % 2 == 0: put(at, tuba(r - 12 + (0, 7)[(i // 2) % 2], .3), .7 * vol)
        else: put(at, snare(), .28 * vol)
play(0, [(62, 1), (62, .5), (66, .5), (69, 2)], br, .5); march(0, 60); put(0, crash(), .5)
put(58, whistle(74, .25, 90), .3); put(63, thump(150, 45, .3), 1.1)
for i, n in enumerate((74, 78, 81, 86)): put(66 + i * 3, xylo(n, .9), .45)
march(120, 210, 50, 1.1); play(120, [(69, .5), (69, .5), (71, .5), (69, .5), (66, 1), (69, .5), (74, 1.5)], br, .42)
for i in range(5): put(120 + i * 16, xylo(79 + i, .2), .5); put(126 + i * 16, swish(.2), .3, (-1) ** i * .5)
put(215, clank(), .9); put(217, high(clank(), 1500), .6); put(232, boom(), 1.0, -.4); put(244, boom(), 1.0, .4)
for i in range(12): put(210 + i * 4.5, snare(), .22)
for i in range(3): put(288 + i * 8, brass(58 + i % 2, .2, 5, .4), 1.0); put(288 + i * 8, reedy(70 + i % 2, .18), .6)
put(330, whistle(64, .8, 66), .1); put(345, tick(), .3); put(360, tick(), .3)
for i, (n, w) in enumerate(((78, 0), (81, 15), (83, 30), (86, 45), (83, 60), (81, 75))): put(383 + w, xylo(n, 1.0), .34); put(383 + w, pluck(n - 12, 1.2, .5), .26)
for i in range(7): put(425 + i * 10, thump(170, 110, .06), .4, .5 - i * .06)
for i in range(6): put(495 + i * 4, snare(), .06 + i * .03)
put(526, swish(.3), .7); put(527, crash(), .5)
for i, n in enumerate((62, 66, 69, 74, 78)): put(528, brass(n, 1.4), .22, (i - 2) * .3)
put(600, xylo(60, .3), .5); put(631, tick(), .5); put(633, tick(), .5)
march(660, 765, 50, 1.1); play(660, [(69, .5), (69, .5), (71, .5), (69, .5), (66, 1), (69, .5), (74, 1.5)], br, .36)
for i in range(16): put(662 + i * 6.4, (thump(190, 70, .1), clank(), bubble(400, 150, .1), swish(.12))[i % 4], (.9, .25, .7, .5)[i % 4], np.sin(i) * .6)
put(765, tuba(38, .5), 1.0); put(765, crash(), .4)
save("chair")
