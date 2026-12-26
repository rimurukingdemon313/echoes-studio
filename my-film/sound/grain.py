"""Paper you could touch: writes public/paper.jpg (fibres and dents, lit from the top left) and public/grain.png."""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

r = np.random.default_rng(3); OUT = pathlib.Path(__file__).resolve().parents[1] / "public"; W, H = 2048, 1152


def blur(a, s):
    """Gaussian blur."""
    f = np.fft.fftfreq(H)[:, None] ** 2 + np.fft.fftfreq(W)[None] ** 2
    return np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * (np.pi * s) ** 2 * f)).real


def norm(a): return (a - a.mean()) / a.std()


fib = Image.new("L", (W, H), 0); d = ImageDraw.Draw(fib)
for _ in range(11500):
    x, y, a, c = r.uniform(0, W), r.uniform(0, H), r.uniform(0, 6.28), r.uniform(-.12, .12); pts = []
    for _ in range(int(r.uniform(5, 15))): pts.append((x, y)); x += 5 * np.cos(a); y += 5 * np.sin(a); a += c
    d.line(pts, fill=int(r.uniform(70, 255)))
height = .55 * norm(blur(np.asarray(fib, float), .8)) + .8 * norm(blur(r.normal(size=(H, W)), 1.3)) + 1.5 * norm(blur(r.normal(size=(H, W)), 5)) + 16 * norm(blur(r.normal(size=(H, W)), 60))
light = norm(np.roll(height, 1, 0) + np.roll(height, 1, 1) - 2 * height)
tone = norm(blur(r.normal(size=(H, W)), 24))
v = 226 - light * 11 + tone * 3.2 + r.normal(size=(H, W)) * 2.2
Image.fromarray(np.clip(v, 0, 255).astype("uint8")).save(OUT / "paper.jpg", quality=88)
g = 128 + norm(r.normal(size=(1080, 1920))) * 17
Image.fromarray(np.clip(g, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.7)).save(OUT / "grain.png")
print("ok")
