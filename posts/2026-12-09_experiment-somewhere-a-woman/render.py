"""Render the W50 experiment: one aesthetic line over one approved photo (TikTok photo post, 1080x1920)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
PHOTO = os.path.join(ROOT, "photos/library/horse-rug/rug-N89g-ljbiPA.jpg")
LINES = ["Somewhere there's a woman", "breaking the ice on a water", "bucket at 6am, in the dark,", "then going to work", "like nothing happened."]
serif = ImageFont.truetype(os.path.join(ROOT, "tools/fonts/newsreader-latin-400-normal.ttf"), 64)
sans = ImageFont.truetype(os.path.join(ROOT, "tools/fonts/karla-latin-500-normal.ttf"), 34)
im = Image.open(PHOTO).convert("RGB")
k = max(W / im.width, H / im.height); im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
x = int((im.width - W) * 0.55); y = int((im.height - H) * 0.5)
im = im.crop((x, y, x + W, y + H))
shade = Image.new("RGB", (W, H), (10, 22, 18))
im = Image.blend(im, shade, 0.45)
d = ImageDraw.Draw(im)
lh = 86; y0 = 330
for i, l in enumerate(LINES):
    tw = d.textlength(l, font=serif)
    for dx, dy in ((2, 2), (3, 3)): d.text(((W - tw) / 2 + dx, y0 + i * lh + dy), l, font=serif, fill=(0, 0, 0))
    d.text(((W - tw) / 2, y0 + i * lh), l, font=serif, fill=(250, 247, 240))
foot = "mygroom"
tw = d.textlength(foot, font=sans); d.text(((W - tw) / 2, H - 470), foot, font=sans, fill=(220, 225, 215))
im.save(os.path.join(HERE, "01.png")); im.save(os.path.join(HERE, "01.jpg"), quality=92)
print("ok")
