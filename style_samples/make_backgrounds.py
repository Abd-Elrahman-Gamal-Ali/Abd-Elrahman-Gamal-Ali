"""Generate 1920x1080 background textures for the style samples."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
OUT = Path(__file__).parent / "assets"
rng = np.random.default_rng(3)


def blur_noise(scale, sigma):
    n = rng.standard_normal((H // scale + 2, W // scale + 2))
    img = Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8))
    img = img.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(sigma))
    return np.asarray(img, dtype=np.float32) / 255.0


# chalkboard: dark green slate + smudges + fine grain + vignette
base = np.array([36, 52, 46], dtype=np.float32)
smudge = blur_noise(8, 30) - 0.5
grain = rng.standard_normal((H, W)) * 0.035
yy, xx = np.mgrid[0:H, 0:W]
vig = 1 - 0.35 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
lum = (1 + 0.18 * smudge + grain) * vig
img = np.clip(base[None, None, :] * lum[..., None], 0, 255).astype(np.uint8)
Image.fromarray(img).save(OUT / "chalkboard.png")

# notebook: cream paper, light-blue grid, red margin line, faint paper grain
paper = Image.new("RGB", (W, H), (251, 248, 239))
d = ImageDraw.Draw(paper)
step = 40
for x in range(0, W, step):
    d.line([(x, 0), (x, H)], fill=(214, 228, 240), width=1)
for y in range(0, H, step):
    d.line([(0, y), (W, y)], fill=(214, 228, 240), width=1)
d.line([(100, 0), (100, H)], fill=(236, 150, 150), width=2)
arr = np.asarray(paper, dtype=np.float32) * (1 + rng.standard_normal((H, W, 1)) * 0.012)
Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(OUT / "notebook.png")

# modern: deep navy gradient with a soft glow
top, bot = np.array([15, 23, 42], np.float32), np.array([30, 27, 75], np.float32)
t = (yy / H)[..., None]
grad = top * (1 - t) + bot * t
glow = np.exp(-(((xx - W * 0.72) / (W * 0.35)) ** 2 + ((yy - H * 0.25) / (H * 0.45)) ** 2))[..., None]
img = np.clip(grad + glow * np.array([40, 30, 90], np.float32) * 0.6, 0, 255).astype(np.uint8)
Image.fromarray(img).save(OUT / "modern.png")
print("ok")
