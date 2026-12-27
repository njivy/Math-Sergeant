import json, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # repo root
data = json.load(open(os.path.join(ROOT, "tests", "mathsgt_screens.json")))
LOG = data["log"]
font = ImageFont.truetype("DejaVuSansMono-Bold.ttf", 15) if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf") else ImageFont.load_default(15)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 15)
except Exception:
    pass
import sys
sys.path.insert(0, HERE)
import make_im8c
IMG = {}
for nm in ("SGT", "MEDIC"):
    p = os.path.join(ROOT, nm + ".8xv2")
    if os.path.exists(p):
        IMG[nm] = make_im8c.to_image(make_im8c.decode_file(p))
def render(n):
    im = Image.new("RGB", (320, 210), (0, 0, 0))
    dr = ImageDraw.Draw(im)
    c = (0, 0, 0)
    for e in LOG[:n]:
        t = e[0]
        if t == "color":
            c = tuple(e[1:])
        elif t == "fill":
            x, y, w, h = e[1:]
            dr.rectangle([x + 1, y + 1, x + w - 1, y + h - 1], fill=c)
        elif t == "drect":
            x, y, w, h = e[1:]
            dr.rectangle([x, y, x + w, y + h], outline=c)
        elif t == "circ":
            x, y, r = e[1:]
            dr.ellipse([x - r, y - r, x + r, y + r], fill=c)
        elif t == "dcirc":
            x, y, r = e[1:]
            dr.ellipse([x - r, y - r, x + r, y + r], outline=c)
        elif t == "img":
            im.paste(IMG[e[1]], (e[2], e[3]))
        elif t == "line":
            dr.line(e[1:], fill=c)
        elif t == "text":
            x, y, s = e[1:]
            for i, ch in enumerate(s):
                dr.text((x + 10 * i, y - 17), ch, fill=c, font=font)
    return im
sc = 2
cols, rows = 3, 2
sheet = Image.new("RGB", (cols * (320 * sc + 20) + 20, rows * (210 * sc + 50) + 20), (235, 235, 235))
sd = ImageDraw.Draw(sheet)
lf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22) if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else ImageFont.load_default(22)
for i, (name, n) in enumerate(data["screens"]):
    im = render(n).resize((320 * sc, 210 * sc), Image.NEAREST)
    x = 20 + (i % cols) * (320 * sc + 20)
    y = 20 + (i // cols) * (210 * sc + 50)
    sd.text((x, y), name, fill=(20, 20, 20), font=lf)
    sheet.paste(im, (x, y + 34))
sheet.save(os.path.join(ROOT, "docs", "preview_mathsgt.png"))
print("saved", sheet.size)
