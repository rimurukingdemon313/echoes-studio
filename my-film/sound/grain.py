"""The paper texture: writes public/grain.png."""
import pathlib
import numpy as np
from PIL import Image, ImageFilter

r = np.random.default_rng(3); W, H = 1920, 1080
def field(w, h, blur): return np.asarray(Image.fromarray((r.random((h, w)) * 255).astype("uint8")).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur)), float) / 255
g = .5 + (field(W // 10, H, .6) - .5) * .34 + (r.random((H, W)) - .5) * .34 + (field(48, 27, 30) - .5) * .25
Image.fromarray((np.clip(g, 0, 1) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.6)).save(pathlib.Path(__file__).resolve().parents[1] / "public" / "grain.png")
