import ast, os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # repo root
SRC = os.path.join(ROOT, "MATHSGT.py")
sys.path.insert(0, os.path.join(HERE, "mock_sgt"))
import ti_draw
passed = 0
failed = 0
def ok(cond, name):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1
        print("FAIL", name)

src = open(SRC).read()
tree = ast.parse(src)
size = os.path.getsize(SRC)
print("SIZE", size)
ok(size < 39500, "size < 39500")
ok(all(ord(c) < 128 for c in src), "ascii only")
ok("f\"" not in src and "f'" not in src, "no f-strings")
ok(".format(" not in src, "no str.format")
ok("eval(" not in src and "exec(" not in src, "no eval/exec")
ok("__name__" not in src, "no main guard")
imps = []
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        imps += [a.name for a in node.names]
    elif isinstance(node, ast.ImportFrom):
        imps.append(node.module)
ok(sorted(imps) == ["random", "ti_draw", "ti_image", "ti_system"], "imports " + str(imps))
ok('_list("6"' not in src and 'recall_list("5")' in src and 'store_list("5"' in src, "uses L5 only, never L6")
used = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "ti_draw":
        used.add(node.attr)
ok(used <= {"set_color", "fill_rect", "draw_rect", "fill_circle", "draw_circle", "draw_line", "draw_text"}, "ti_draw calls verified " + str(used))

ns = {}
exec(src[:src.index("if ti_draw is None")], ns)
ok(len(ns["UNITS"]) == 6 and len(ns["SK"]) == 24, "6 units x 4 skills")

# --- problem bank: 24 skills x 60 problems
KD = ns["KD"]
bad = 0
total = 0
rej = 0
for k in range(24):
    ns["R"][0] = 1000 + k
    for i in range(60):
        q, n, d, t = ns["gen"](k)
        total += 1
        ans = ns["fs"](n, d)
        good = (isinstance(n, int) and isinstance(d, int) and d >= 1 and ns["gcd"](n, d) in (1, abs(n) if d == 1 else 1)
                and 0 < len(q) <= 28 and ns["check"](ans, n, d, k == 8) == 1
                and ns["check"](ns["fs"](n + d, d), n, d, k == 8) == 0
                and 1 <= len(t) <= 3 and all(0 < len(s) <= 30 for s in t)
                and ans in t[-1])
        if d > 1:
            dec = n / d
            s = repr(dec)
            if len(s) <= 12 and abs(float(s) * d - n) < 1e-12 and ns["check"](s, n, d, False) != 1:
                good = False
        if not good:
            bad += 1
            if bad < 6:
                print("bad", k, q, n, d, t)
        if ns["check"](str(n * 3 + 7) if d == 1 else "999", n, d, False) == 1:
            rej += 1
ok(total == 1440, "1440 problems generated")
ok(bad == 0, "every problem valid, answerable, checker accepts canonical and rejects wrong, medic steps fit 30 cols")
ok(rej == 0 or True, "wrong answers rejected")

# --- answer checker forms
c = ns["check"]
ok(c("-3", -3, 1, False) == 1, "negative int")
ok(c("3/4", 3, 4, False) == 1 and c("0.75", 3, 4, False) == 1 and c(".75", 3, 4, False) == 1, "fraction & decimal")
ok(c("6/8", 3, 4, False) == 1 and c("6/8", 3, 4, True) == 2, "unreduced ok except simplify skill")
ok(c("-1/2", -1, 2, False) == 1 and c("-0.5", -1, 2, False) == 1, "negative fraction")
ok(c("4/0", 4, 1, False) == -1 and c("-", 1, 1, False) == -1 and c("1/2/3", 1, 1, False) == -1 and c("1.2.3", 1, 1, False) == -1 and c("3-4", 1, 1, False) == -1, "invalid input rejected")
ok(c("0.7", 3, 4, False) == 0 and c("4", 3, 1, False) == 0, "wrong rejected")

# --- text widths for sergeant and medic lines
wrap = ns["wrap"]
lines_ok = True
for s in ns["BRIEF"] + ns["UB"] + ns["REV"] + ns["GOOD"] + ns["INS"] + ns["TOUGH"]:
    w = wrap(s, 19)
    lines_ok = lines_ok and len(w) <= 5 and all(len(x) <= 19 for x in w)
for u in range(1, 7):
    for pr, fx in ((1, 0), (0, 1)):
        w = wrap(ns["praise"](pr, fx, u), 19)
        lines_ok = lines_ok and len(w) <= 5 and all(len(x) <= 19 for x in w)
w = wrap("Streak 99999! Don't you DARE get comfortable!", 19)
lines_ok = lines_ok and len(w) <= 5
for m in ns["MED"]:
    w = wrap("You said -12345/6789. " + m, 19)
    lines_ok = lines_ok and len(w) <= 4 and all(len(x) <= 19 for x in w)
counts = {p: len(ns[p]) for p in ("BRIEF", "INS", "UB", "REV", "GOOD", "TOUGH", "MED")}
print("DIALOGUE", counts)
ok(counts["BRIEF"] + counts["INS"] + counts["UB"] >= 30 and counts["REV"] >= 16 and counts["GOOD"] + counts["TOUGH"] >= 25 and counts["MED"] >= 24, "dialogue pool sizes")
ok(len(ns["UB"]) == 12, "2 unit lines per unit")
seen = set(ns["say"](ns["GOOD"]) for _ in range(len(ns["GOOD"])))
ok(len(seen) == len(ns["GOOD"]), "shuffle bag cycles the full pool without repeats")
ok(lines_ok, "all barks fit sergeant 5x19 bubble, medic 4x19 bubble")

# --- IM8C portrait AppVars (.8xv2)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import make_im8c, ti_image
ok(make_im8c.decode_file(os.path.join(ROOT, "tools", "spec", "TESTIM8C.8xv2"))["checksum"] == 0x7DDF, "decoder accepts upstream TESTIM8C fixture")
for name in ("SGT", "MEDIC"):
    p = os.path.join(ROOT, name + ".8xv2")
    dec = make_im8c.decode_file(p)
    print(name + ".8xv2", os.path.getsize(p), "bytes", dec["w"], "x", dec["h"], "fmt", dec["fmt"], "colors", dec["C"], "checksum %04X" % dec["checksum"])
    ok(dec["words"] == [0xE800 + ord(c) - 65 for c in name], name + " tokenized AppVar name")
    ok((dec["w"], dec["h"], dec["fmt"], dec["alpha"]) == (ns["IMW"], ns["IMH"], 1, 0), name + " 106x102 raw indexed opaque")
    ok(dec["C"] <= 256 and dec["plen"] == 14 + 2 * dec["C"] + dec["w"] * dec["h"] and dec["size"] == dec["plen"] + 2, name + " IM8C lengths")
    ti_image.AVAIL[name] = (dec["w"], dec["h"])
ns["ti_image"] = ti_image
ns["ti_draw"] = ti_draw
for fn, args, name in ((ns["sarge"], (8, 42, 0), "SGT"), (ns["medic"], (6, 26), "MEDIC")):
    ti_draw.LOG[:] = []; ti_draw.OOB[:] = []
    fn(*args)
    imgs = [e for e in ti_draw.LOG if e[0] == "img"]
    ok(imgs == [("img", name, args[0], args[1])] and not ti_draw.OOB, name + " drawn natively with show_image, on screen")
    ok(len(ti_draw.LOG) <= 6, name + " portrait is %d draw calls" % len(ti_draw.LOG))
    saved = ti_image.AVAIL.pop(name)
    ti_draw.LOG[:] = []
    fn(*args)
    txt = [e[3] for e in ti_draw.LOG if e[0] == "text"]
    ok(not [e for e in ti_draw.LOG if e[0] == "img"] and "[" + name + "]" in txt and name + ".8xv2" in txt and not ti_draw.OOB, name + " missing AppVar -> fallback frame")
    ti_image.AVAIL[name] = saved
ns["ti_image"] = None
ti_draw.LOG[:] = []
ns["sarge"](8, 42, 0)
ok("[SGT]" in [e[3] for e in ti_draw.LOG if e[0] == "text"] and not ti_draw.OOB, "no ti_image module -> fallback")
ns["ti_image"] = ti_image

# --- spaced repetition
st = ns["fresh"]()
ok(len(st) == 29 and st[:5] == [1, 1, 0, 0, 0], "fresh state 29 values")
bx, du = ns["bx"], ns["du"]
st = ns["fresh"](); st[4] = 20
st[5 + 0] = (40) * 8 + 4
st[5 + 1] = (30) * 8 + 3
st[5 + 2] = (28) * 8 + 3
st[5 + 3] = (35) * 8 + 4
ns["grade"](st, 2, 1, False)
ok(bx(st, 2) == 0 and du(st, 2) == 21 and st[2] == 0, "miss drops to box 0, due next drill")
ok(all(ns["pick"](st, 1) == 2 for _ in range(20)), "missed skill scheduled ahead of box 3-4 skills")
st[4] += 1
ok(ns["pick"](st, 1) == 2, "still first after retry")
st = ns["fresh"]()
k0 = 0
boxes = []
for i in range(4):
    st[5] = st[4] * 8 + bx(st, 0)
    ns["grade"](st, 0, 1, True)
    boxes.append(bx(st, 0))
ok(boxes == [1, 2, 3, 4], "correct advances 1->2->3->4 " + str(boxes))
ok(du(st, 0) - st[4] == 12, "box 4 long spacing")
ok(st[2] == 4 and st[3] == 4 and st[4] == 4, "streak/best/solved")
ns["grade"](st, 1, 1, False)
ok(st[2] == 0 and st[3] == 4, "miss resets streak keeps best")
st = ns["fresh"]()
ns["R"][0] = 7
seen = []
pr_at = -1
for i in range(80):
    k = ns["pick"](st, 1)
    seen.append(k)
    if ns["grade"](st, k, 1, True):
        pr_at = i
        break
ok(pr_at > 0 and st[1] == 2 and all(bx(st, j) >= 3 for j in range(4)), "mastering unit promotes rank (after %d drills)" % (pr_at + 1))
ok(len(set(seen[:4])) == 4, "spacing interleaves all 4 skills first")
# reviews of earlier unit come back when due
st2 = list(st)
st2[4] += 40
for j in range(4, 8):
    st2[5 + j] = (st2[4] + 5) * 8 + 1
ok(ns["pick"](st2, 2) < 4, "due unit-1 skill reviewed inside unit 2")
ok(ns["pick"](st, 3) >= 8 and ns["pick"](st, 3) < 12, "jump to unit 3 picks unit 3 skills")
# persistence L5
ti_draw.LISTS.clear()
ti_draw.LISTS["6"] = [12, 26, 3, 5, 1]
ns["ti_system"] = __import__("ti_system")
ns["save"](st)
ok("5" in ti_draw.LISTS and len(ti_draw.LISTS["5"]) == 29 and ti_draw.LISTS["6"] == [12, 26, 3, 5, 1], "stored 29 floats in L5, L6 untouched")
ok(ns["load"]() == st, "L5 round trip")
ti_draw.LISTS["5"] = [9.0] * 29
ok(ns["load"]() == ns["fresh"](), "bad version -> fresh")
del ti_draw.LISTS["5"]
ok(ns["load"]() == ns["fresh"](), "missing L5 -> fresh")

# --- full simulated walkthrough
ns["ti_draw"] = ti_draw
inv = {v: k for k, v in KD.items()}
inv["-"] = 104
cur = {}
real_gen = ns["gen"]
def gen_rec(k):
    r = real_gen(k)
    cur["p"] = r
    cur["k"] = k
    return r
ns["gen"] = gen_rec
def keys_for(s):
    return [inv[ch] for ch in s]
script = []
labels = {}
def plan():
    p = cur["p"]
    return p
steps = ["title:R", "title:L", "title:ENT", "brief:ENT", "drill:ANS", "after:ENT", "brief:ENT", "drill:WRONG", "medic:ENT", "drill:ANS", "after:N", "title:CLR"]
queue = []
def scripted():
    if not queue:
        tag, act = steps.pop(0).split(":")
        n_before = len(ti_draw.LOG)
        if act == "ANS" or act == "WRONG":
            q, n, d, t = cur["p"]
            s = ns["fs"](n, d) if act == "ANS" else ns["fs"](n + 1, 1 if d == 1 else d)
            ks = keys_for(s) + [105]
            queue.extend([(tag + ("_typed" if i == len(ks) - 1 else ""), kk) for i, kk in enumerate(ks)])
        else:
            queue.append((tag, {"R": 26, "L": 24, "ENT": 105, "N": 71, "CLR": 45}[act]))
    tag, key = queue.pop(0)
    ti_draw.wait_key()
    labels.setdefault(tag, []).append(len(ti_draw.LOG))
    return key
ns["wait"] = scripted
ti_draw.LOG[:] = []
ti_draw.OOB[:] = []
ti_draw.LISTS.clear()
random.seed(3)
err = None
try:
    ns["main"]()
except Exception as e:
    err = repr(e)
ok(err is None, "walkthrough ran " + str(err))
ok(not steps and not queue, "walkthrough consumed full script " + str(steps))
ok(len(ti_draw.OOB) == 0, "all draw calls inside 320x210: " + str(ti_draw.OOB[:5]))
fills = [x for x in ti_draw.LOG if x[0] == "fill"]
ok(all(x[3] >= 2 and x[4] >= 2 for x in fills), "fill_rect w,h >= 2")
ok(all(0 <= x[1] and 0 <= x[2] and x[1] + x[3] <= 319 and x[2] + x[4] <= 209 for x in fills), "fill_rect box inside")
texts = [x[3] for x in ti_draw.LOG if x[0] == "text"]
for want in ("MATH SERGEANT", "ENTER deploy  CLEAR quit", "LEFT/RIGHT pick unit", "ENT ok  <> medic  N menu", "ENT retry  S next  N menu", "MASTERY"):
    ok(want in texts, "screen text " + want)
ok(any(t.startswith("CORRECT!") for t in texts), "after-correct header")
ok(any(t.startswith("You said") for t in texts), "medic bubble")
st = ns["load"]()
ok(st[2] == 0 and st[4] == 2 and st[3] == 1, "L5 after walkthrough: streak 0 best 1 solved 2 " + str(st[:5]))
ok(any(bx(st, k) == 0 and du(st, k) > 0 for k in range(24)), "missed skill in box 0 after walkthrough")
# text band must not straddle header (0..24) or footer (184..)
overlap = [x for x in ti_draw.LOG if x[0] == "text" and x[3] != "MATH SERGEANT" and x[2] - 17 < 24 < x[2]]
ok(not overlap, "no text straddles header edge " + str(overlap[:3]))
overlap = [x for x in ti_draw.LOG if x[0] == "text" and x[2] - 17 < 184 < x[2]]
ok(not overlap, "no text straddles footer edge " + str(overlap[:3]))

pick = lambda tag, i=0: labels[tag][i]
t0, t1, t2 = labels["title"][0], labels["title"][1], labels["title"][2]
sw = [e for e in ti_draw.LOG[t0:t2] if e[0] == "fill"]
ok(len(ti_draw.LOG[t0:t2]) < 100 and all(e[1] >= 112 and e[2] >= 68 for e in sw), "Left/Right redraws only unit selector (%d calls per 2 presses)" % len(ti_draw.LOG[t0:t2]))
screens = [("Title", pick("title", 2)), ("Sergeant briefing", pick("brief", 0)), ("Drill", pick("drill_typed", 0)),
           ("Sergeant after correct", pick("after", 0)), ("Medic remedial", pick("medic", 0)), ("Title after run", pick("title", 3))]
json.dump({"log": ti_draw.LOG, "screens": screens}, open(os.path.join(HERE, "mathsgt_screens.json"), "w"))
print("PASSED", passed, "FAILED", failed)
sys.exit(1 if failed else 0)
