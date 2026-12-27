"""Build TI-84 Evo IM8C image AppVars (.8xv2) for Math Sergeant and verify them.

Spec: adriweb/tivars_lib_cpp (evo branch) evo-doc/8xv2-im8c-image.md,
8xv2-appvar.md, common-container.md.
"""
import os, sys, struct, hashlib
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H = 106, 102

# ---------- container ----------
def name_units(name):
    out = b""
    for ch in name:
        if "A" <= ch <= "Z":
            out += struct.pack("<H", 0xE800 + ord(ch) - 65)
        else:
            raise ValueError("uppercase letters only: " + name)
    return out + b"\x00\x00"

def cbor_uint(v):
    if v < 24: return bytes([v])
    if v < 256: return bytes([0x18, v])
    if v < 65536: return bytes([0x19]) + struct.pack(">H", v)
    raise ValueError(v)

def cbor_bytes(b):
    n = len(b)
    if n < 24: return bytes([0x40 + n]) + b
    if n < 256: return bytes([0x58, n]) + b
    if n < 65536: return bytes([0x59]) + struct.pack(">H", n) + b
    raise ValueError(n)

def text_key(s):
    return bytes([0x60 + len(s)]) + s.encode()

def evo_checksum(body):
    n = ((len(body) - 3) >> 1) - ((len(body) - 3) & 1)
    c = 0
    for i in range(n):
        c ^= body[2 * i] | (body[2 * i + 1] << 8)
    return c & 0xFFFF

def appvar_file(name, data, flags=0):
    meta = b"\xbf" + text_key("type") + cbor_uint(8) + text_key("version") + cbor_uint(1) + text_key("flags") + cbor_uint(flags) + text_key("name") + cbor_bytes(name_units(name)) + b"\xff"
    body = b"\xbf" + text_key("metaData") + meta + text_key("version") + cbor_uint(1) + text_key("size") + cbor_uint(len(data)) + text_key("data") + cbor_bytes(data) + b"\xff"
    return body + struct.pack(">H", evo_checksum(body))

def rgb565(c):
    r, g, b = c
    return ((r >> 3) << 11) | ((g >> 2) << 5) | (b >> 3)

def im8c_raw(pal, idx, w, h):
    assert 1 <= len(pal) <= 256 and len(idx) == w * h and max(idx) < len(pal)
    body = b"IM8C" + struct.pack("<HHHBBH", 1, w, h, 0, 0, len(pal)) + b"".join(struct.pack("<H", rgb565(c)) for c in pal) + bytes(idx)
    assert len(body) < 65536
    return struct.pack("<H", len(body)) + body

# ---------- strict decoder ----------
class R:
    def __init__(s, b): s.b = b; s.i = 0
    def u8(s):
        v = s.b[s.i]; s.i += 1; return v
    def head(s):
        ib = s.u8(); mt = ib >> 5; ai = ib & 31
        if ai < 24: v = ai
        elif ai == 24: v = s.u8()
        elif ai == 25: v = struct.unpack(">H", s.b[s.i:s.i + 2])[0]; s.i += 2
        elif ai == 31: v = None
        else: raise ValueError("unsupported cbor arg")
        return mt, v, ib
    def item(s):
        mt, v, ib = s.head()
        if mt == 0: return v
        if mt == 2:
            r = s.b[s.i:s.i + v]; s.i += v; return r
        if mt == 3:
            r = s.b[s.i:s.i + v].decode(); s.i += v; return r
        if mt == 5 and v is None:
            m = {}
            while s.b[s.i] != 0xFF:
                k = s.item(); m[k] = s.item()
            s.i += 1
            return m
        raise ValueError("unexpected cbor 0x%02x" % ib)

def decode_file(path):
    f = open(path, "rb").read()
    body, ck = f[:-2], struct.unpack(">H", f[-2:])[0]
    assert evo_checksum(body) == ck, "checksum"
    r = R(body)
    top = r.item()
    assert r.i == len(body), "trailing bytes"
    assert list(top.keys()) == ["metaData", "version", "size", "data"], list(top.keys())
    md = top["metaData"]
    assert list(md.keys()) == ["type", "version", "flags", "name"]
    assert md["type"] == 8 and md["version"] == 1 and md["flags"] in (0, 1)
    nm = md["name"]
    assert len(nm) % 2 == 0 and nm[-2:] == b"\x00\x00"
    words = [struct.unpack("<H", nm[i:i + 2])[0] for i in range(0, len(nm) - 2, 2)]
    assert top["version"] == 1 and top["size"] == len(top["data"])
    d = top["data"]
    plen = struct.unpack("<H", d[:2])[0]
    assert plen == len(d) - 2, "payloadLength"
    assert d[2:6] == b"IM8C"
    fmt, w, h, alpha, tidx, C = struct.unpack("<HHHBBH", d[6:16])
    assert fmt in (1, 2) and 1 <= C <= 256 and w > 0 and h > 0
    pal = []
    for i in range(C):
        v = struct.unpack("<H", d[16 + 2 * i:18 + 2 * i])[0]
        r5, g6, b5 = v >> 11, (v >> 5) & 63, v & 31
        pal.append((r5 * 255 // 31, g6 * 255 // 63, b5 * 255 // 31))
    img = d[16 + 2 * C:]
    assert plen == 14 + 2 * C + len(img)
    if fmt == 1:
        assert len(img) == w * h
        idx = list(img)
    else:
        idx = []; i = 0
        while len(idx) < w * h:
            c = img[i]; i += 1
            if c < 128:
                idx += list(img[i:i + c + 1]); i += c + 1
            else:
                idx += [img[i]] * ((c & 127) + 2); i += 1
        assert len(idx) == w * h and i == len(img)
    assert max(idx) < C
    return {"words": words, "flags": md["flags"], "fmt": fmt, "w": w, "h": h, "alpha": alpha, "tidx": tidx, "C": C,
            "pal": pal, "idx": idx, "size": top["size"], "plen": plen, "filebytes": len(f), "checksum": ck}

def to_image(dec):
    im = Image.new("RGB", (dec["w"], dec["h"]))
    im.putdata([dec["pal"][i] for i in dec["idx"]])
    return im

# ---------- art ----------
def prep(src, box, con, bri, sat, sharp):
    im = Image.open(os.path.join(HERE, src)).convert("RGB").crop(box)
    im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bri)
    im = ImageEnhance.Color(im).enhance(sat)
    im = im.resize((W, H), Image.LANCZOS)
    if sharp:
        im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=sharp, threshold=1))
    # snap to RGB565 precision before choosing the palette
    im = im.point(lambda v: v)
    px = [((r >> 3) << 3 | r >> 5, (g >> 2) << 2 | g >> 6, (b >> 3) << 3 | b >> 5) for r, g, b in im.getdata()]
    im.putdata(px)
    return im

def quant(im, dither):
    q = im.quantize(colors=255, method=Image.Quantize.MEDIANCUT, kmeans=4,
                    dither=Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE)
    pal = q.getpalette()[:768]
    idx = list(q.getdata())
    used = sorted(set(idx))
    remap = {v: i for i, v in enumerate(used)}
    P = [tuple(pal[3 * v:3 * v + 3]) for v in used]
    return P, [remap[v] for v in idx]

ART = {
    "SGT": ("sgt_src.jpg", (22, 0, 1003, 944), 1.15, 1.10, 1.10, 40),
    "MEDIC": ("medic_src.jpg", (136, 0, 895, 730), 1.05, 1.06, 1.08, 40),
}

if __name__ == "__main__":
    dither = "--dither" in sys.argv
    # 1) decoder must accept the upstream fixture exactly as documented
    fx = os.path.join(HERE, "spec", "TESTIM8C.8xv2")
    if os.path.exists(fx):
        assert hashlib.sha256(open(fx, "rb").read()).hexdigest() == "c8e0ca7aecec01604593dc34f6f2347147629eff52ee563a009cbbdc16dc2b90"
        t = decode_file(fx)
        assert (t["filebytes"], t["size"], t["plen"], t["fmt"], t["w"], t["h"], t["C"], t["checksum"], t["flags"]) == (6962, 6876, 6874, 1, 154, 42, 196, 0x7DDF, 0)
        assert t["words"] == [0xE813, 0xE804, 0xE812, 0xE813, 0xE808, 0xE80C, 0xE409, 0xE802]
        print("fixture TESTIM8C.8xv2 OK (checksum 7DDF, 154x42, 196 colors)")
    # doc byte-exact example (4x2 green raw) through our encoder
    ex = im8c_raw([(0, 255, 0)], [0] * 8, 4, 2)
    assert ex.hex() == "1800494d384301000400020000000100e0070000000000000000", ex.hex()
    print("doc 4x2 raw example byte-exact OK")
    for name, (src, box, con, bri, sat, sharp) in ART.items():
        im = prep(src, box, con, bri, sat, sharp)
        P, idx = quant(im, dither)
        data = im8c_raw(P, idx, W, H)
        f = appvar_file(name, data)
        out = os.path.join(ROOT, name + ".8xv2")
        open(out, "wb").write(f)
        dec = decode_file(out)
        assert dec["w"] == W and dec["h"] == H and dec["fmt"] == 1 and dec["alpha"] == 0
        assert dec["words"] == [0xE800 + ord(c) - 65 for c in name]
        assert dec["idx"] == idx
        exp = [tuple(((rgb565(c) >> 11) * 255 // 31, ((rgb565(c) >> 5) & 63) * 255 // 63, (rgb565(c) & 31) * 255 // 31)) for c in P]
        assert dec["pal"] == exp
        print(name, "file", len(f), "bytes; size", dec["size"], "payload", dec["plen"], "; %dx%d raw indexed, %d colors, checksum %04X" % (W, H, dec["C"], dec["checksum"]))
    a = to_image(decode_file(os.path.join(ROOT, "SGT.8xv2"))).resize((W * 2, H * 2), Image.NEAREST)
    b = to_image(decode_file(os.path.join(ROOT, "MEDIC.8xv2"))).resize((W * 2, H * 2), Image.NEAREST)
    s = Image.new("RGB", (W * 4 + 30, H * 2 + 20), (235, 235, 235))
    s.paste(a, (10, 10)); s.paste(b, (W * 2 + 20, 10))
    s.save(sys.argv[-1] if sys.argv[-1].endswith(".png") else os.path.join(ROOT, "docs", "preview_im8c.png"))
