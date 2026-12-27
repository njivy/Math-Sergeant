import json, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_mathsgt.py")).read().split("sc = 2")[0])
from PIL import Image
scr = dict(data["screens"])
a = render(scr["Sergeant after correct"]).crop((0, 22, 118, 136)).resize((354, 342), Image.NEAREST)
b = render(scr["Medic remedial"]).crop((0, 20, 118, 134)).resize((354, 342), Image.NEAREST)
t = render(scr["Title"]).crop((2, 36, 120, 150)).resize((354, 342), Image.NEAREST)
s = Image.new("RGB", (354 * 3 + 20, 342), (235, 235, 235))
s.paste(t, (0, 0)); s.paste(a, (364, 0)); s.paste(b, (728, 0))
s.save(os.path.join(ROOT, "docs", "preview_zoom.png"))
print("zoom saved")
