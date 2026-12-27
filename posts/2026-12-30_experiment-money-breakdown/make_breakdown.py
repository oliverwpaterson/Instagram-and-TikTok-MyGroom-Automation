"""One-off experiment image: 'Horse Math: where my money actually goes' (W53 re-run, same photo and layout, new topic) (1080x1350, JPEG for TikTok)."""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = os.path.join(R, "tools", "fonts")
W, H = 1080, 1350
FOREST, CREAM, CORAL, SAGE = (18, 58, 49), (250, 247, 240), (242, 154, 115), (157, 195, 171)
serif = lambda s: ImageFont.truetype(os.path.join(F, "newsreader-latin-400-normal.ttf"), s)
sans = lambda s: ImageFont.truetype(os.path.join(F, "karla-latin-500-normal.ttf"), s)
sansb = lambda s: ImageFont.truetype(os.path.join(F, "karla-latin-700-normal.ttf"), s)
photo = Image.open(os.path.join(R, "photos/library/horse-portrait/28719819-5eb9-4c6e-be43-9598c2f7c445.jpg")).convert("RGB")
ph = 560
k = max(W / photo.width, ph / photo.height); photo = photo.resize((int(photo.width * k) + 1, int(photo.height * k) + 1))
y0 = int((photo.height - ph) * 0.25); photo = photo.crop((0, y0, W, y0 + ph))
im = Image.new("RGB", (W, H), FOREST); im.paste(photo, (0, 0))
d = ImageDraw.Draw(im)
for y in range(ph - 160, ph):  # fade photo into green
    a = (y - (ph - 160)) / 160
    for x in range(0, W, 1): pass
fade = Image.new("L", (W, 160)); fd = ImageDraw.Draw(fade)
for y in range(160): fd.line([(0, y), (W, y)], fill=int(255 * y / 160))
im.paste(Image.new("RGB", (W, 160), FOREST), (0, ph - 160), fade)
icon = Image.open(os.path.join(R, "tools/brand/icon.jpg")).convert("RGB").resize((76, 76))
m = Image.new("L", (76, 76), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 75, 75], radius=18, fill=255)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle([44, 38, 350, 138], radius=30, fill=(18, 58, 49, 215)); im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
im.paste(icon, (60, 50), m); d.text((152, 66), "MyGroom", font=sansb(36), fill=CREAM)
pill = "HORSE MATH"; tw = d.textlength(pill, font=sansb(28))
d.rounded_rectangle([72, 520, 72 + tw + 40, 566], radius=23, fill=CORAL); d.text((92, 526), pill, font=sansb(28), fill=FOREST)
d.text((72, 585), "Where my money actually goes", font=serif(64), fill=CREAM)
rows = [("Me", 5), ("Hay and bedding", 30), ("Rugs he refuses to wear", 20), ("The farrier", 15),
        ("\u201cJust looking\u201d at the tack shop", 15), ("Treats \u201cfor training\u201d", 15)]
y = 690; barx = 72; barw = W - 144
for i, (lab, p) in enumerate(rows):
    d.text((barx, y), lab, font=sans(38), fill=CREAM)
    ps = f"{p}%"; d.text((W - 72 - d.textlength(ps, font=sansb(40)), y - 2), ps, font=sansb(40), fill=CORAL if i == 0 else CREAM)
    d.rounded_rectangle([barx, y + 52, barx + barw, y + 66], radius=7, fill=(40, 84, 72))
    d.rounded_rectangle([barx, y + 52, barx + max(14, int(barw * p / 30 * 0.98)), y + 66], radius=7, fill=CORAL if i == 0 else SAGE)
    y += 86
d.text((72, y + 10), "Very scientific. Send this to your sharer.", font=sans(34), fill=SAGE)
d.text((72, H - 78), "Free app: link in bio", font=sansb(32), fill=CORAL)
out = os.path.dirname(os.path.abspath(__file__))
im.save(os.path.join(out, "01.png")); im.save(os.path.join(out, "01.jpg"), quality=92)
print("ok")
