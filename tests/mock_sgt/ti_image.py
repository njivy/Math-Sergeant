import ti_draw
AVAIL = {}
CUR = [None]
def load_image(name):
    if name not in AVAIL:
        raise ValueError("missing image appvar")
    CUR[0] = name
def show_image(x, y):
    if CUR[0] is None:
        raise Exception("Image name not specified")
    w, h = AVAIL[CUR[0]]
    ti_draw._chk(x, y, "img")
    ti_draw._chk(x + w - 1, y + h - 1, "img2")
    ti_draw.LOG.append(("img", CUR[0], x, y))
