LOG = []
KEYS = []
LISTS = {}
OOB = []
SNAPS = []
def _chk(x, y, tag):
    if x < 0 or y < 0 or x > 319 or y > 209:
        OOB.append((tag, x, y))
def set_color(r, g, b):
    for v in (r, g, b):
        if not (0 <= v <= 255):
            OOB.append(("color", r, g, b))
    LOG.append(("color", r, g, b))
def fill_rect(x, y, w, h):
    _chk(x, y, "fill"); _chk(x + w, y + h, "fill2")
    if w < 2 or h < 2:
        raise Exception("thin rect")
    LOG.append(("fill", x, y, w, h))
def draw_rect(x, y, w, h):
    _chk(x, y, "drect"); _chk(x + w, y + h, "drect2")
    LOG.append(("drect", x, y, w, h))
def fill_circle(x, y, r):
    _chk(x - r, y - r, "circ"); _chk(x + r, y + r, "circ2")
    LOG.append(("circ", x, y, r))
def draw_circle(x, y, r):
    _chk(x - r, y - r, "dcirc"); _chk(x + r, y + r, "dcirc2")
    LOG.append(("dcirc", x, y, r))
def draw_line(x1, y1, x2, y2):
    _chk(x1, y1, "line"); _chk(x2, y2, "line2")
    LOG.append(("line", x1, y1, x2, y2))
def draw_text(x, y, s):
    if not isinstance(s, str):
        raise TypeError("text must be str")
    _chk(x, y - 17, "text"); _chk(x + 10 * len(s), y, "text2")
    if x + 10 * len(s) > 320:
        OOB.append(("textwide", x, s))
    LOG.append(("text", x, y, s))
def wait_key():
    SNAPS.append(len(LOG))
    if not KEYS:
        return 45
    return KEYS.pop(0)
def recall_list(name):
    if name not in LISTS:
        raise ValueError("missing")
    return [float(v) for v in LISTS[name]]
def store_list(name, vals):
    LISTS[name] = [float(v) for v in vals]
