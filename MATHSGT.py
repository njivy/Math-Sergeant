# MATH SERGEANT - TI-84 Evo
try:
  import ti_system
except ImportError:
  ti_system = None
try:
  import ti_draw
except ImportError:
  ti_draw = None
try:
  import ti_image
except ImportError:
  ti_image = None
try:
  import random
except ImportError:
  random = None
R = [12345]
def rn(n):
  R[0] = (1103515245 * R[0] + 12345) & 0x7fffffff
  return (R[0] >> 8) % n
def ri(a, b):
  return a + rn(b - a + 1)
def sg():
  return 1 - 2 * rn(2)
def nz(a, b):
  v = 0
  while v == 0:
    v = ri(a, b)
  return v
def gcd(a, b):
  a = abs(a)
  b = abs(b)
  while b:
    a, b = b, a % b
  return a
def red(n, d):
  if d < 0:
    n, d = -n, -d
  g = gcd(n, d) or 1
  return (n // g, d // g)
def fs(n, d):
  n, d = red(n, d)
  if d == 1:
    return str(n)
  return str(n) + "/" + str(d)
def S(v):
  return str(v)
def P(v):
  if v < 0:
    return "(" + str(v) + ")"
  return str(v)
def poly(ts):
  s = ""
  for c, v in ts:
    if c == 0:
      continue
    if s == "":
      if c < 0:
        s = "-"
    elif c < 0:
      s += "-"
    else:
      s += "+"
    if abs(c) != 1 or v == "":
      s += str(abs(c))
    s += v
  return s or "0"
def fac(r):
  if r > 0:
    return "(x-" + S(r) + ")"
  if r < 0:
    return "(x+" + S(-r) + ")"
  return "(x)"
UNITS = ("BOOT CAMP", "INFANTRY", "ARTILLERY", "ENGINEERS", "SIGNALS+RECON", "FORCE RECON")
RANKS = ("RECRUIT", "PRIVATE", "LANCE CPL", "CORPORAL", "SERGEANT", "GUNNY", "LEGEND")
SK = ("ADD", "SUBTRACT", "MULTIPLY", "DIVIDE", "SIGNED +-", "SIGNED */", "PEMDAS", "PARENS", "SIMPLIFY", "FRAC OPS", "PERCENT", "PROPORTION", "TWO-STEP", "BOTH SIDES", "SLOPE", "F(X)", "POWERS", "ROOTS", "QUADRATIC", "EXP RULES", "LOGS", "TRIG", "SEQUENCES", "SYSTEMS")
PC = (5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 150)
TR = ((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25))
SP = (("sin 30", 1, 2, "30-60-90: short/hyp"), ("cos 60", 1, 2, "30-60-90: short/hyp"), ("tan 45", 1, 1, "45-45-90: legs equal"), ("sin 90", 1, 1, "Unit circle top (0,1)"), ("cos 0", 1, 1, "Unit circle right (1,0)"), ("sin 0", 0, 1, "Unit circle right (1,0)"), ("cos 90", 0, 1, "Unit circle top (0,1)"))
LB = (2, 3, 5, 10)
LK = (6, 4, 3, 4)
def gen(k):
  d = 1
  if k == 0:
    a = ri(25, 499)
    b = ri(12, 499)
    h = b - b % 10
    o = b % 10
    n = a + b
    q = S(a) + " + " + S(b)
    t = ["Break " + S(b) + " = " + S(h) + " + " + S(o), S(a) + " + " + S(h) + " = " + S(a + h), S(a + h) + " + " + S(o) + " = " + S(n)]
  elif k == 1:
    a = ri(120, 999)
    b = ri(12, a - 10)
    h = b - b % 10
    o = b % 10
    n = a - b
    q = S(a) + " - " + S(b)
    t = ["Break " + S(b) + " = " + S(h) + " + " + S(o), S(a) + " - " + S(h) + " = " + S(a - h), S(a - h) + " - " + S(o) + " = " + S(n)]
  elif k == 2:
    if rn(2):
      a = ri(3, 12)
      b = ri(3, 12)
      n = a * b
      t = ["Use a fact you know:", S(a - 1) + " * " + S(b) + " = " + S((a - 1) * b), "Add one more " + S(b) + ": " + S(n)]
    else:
      h = ri(1, 9) * 10
      o = ri(1, 9)
      a = h + o
      b = ri(3, 9)
      n = a * b
      t = [S(h) + " * " + S(b) + " = " + S(h * b), S(o) + " * " + S(b) + " = " + S(o * b), S(h * b) + " + " + S(o * b) + " = " + S(n)]
    q = S(a) + " * " + S(b)
  elif k == 3:
    b = ri(3, 12)
    n = ri(3, 25)
    a = b * n
    q = S(a) + " / " + S(b)
    t = ["Ask: " + S(b) + " * ? = " + S(a), S(b) + " * " + S(n) + " = " + S(a), "So " + S(a) + " / " + S(b) + " = " + S(n)]
  elif k == 4:
    a = ri(2, 30)
    b = ri(2, 30)
    f = rn(3)
    if f == 0:
      q = "-" + S(a) + " + " + S(b)
      n = b - a
      t = ["Signs differ: subtract.", S(max(a, b)) + " - " + S(min(a, b)) + " = " + S(abs(n)), "Bigger size wins sign: " + S(n)]
    elif f == 1:
      q = "-" + S(a) + " - " + S(b)
      n = -a - b
      t = ["Going down twice.", S(a) + " + " + S(b) + " = " + S(a + b), "Stay negative: " + S(n)]
    else:
      q = S(a) + " - (-" + S(b) + ")"
      n = a + b
      t = ["Minus a negative = plus", S(a) + " + " + S(b) + " = " + S(n), "Answer: " + S(n)]
  elif k == 5:
    a = ri(2, 12) * sg()
    b = ri(2, 12) * sg()
    if rn(2):
      q = P(a) + " * " + P(b)
      n = a * b
      t = [S(abs(a)) + " * " + S(abs(b)) + " = " + S(abs(n))]
    else:
      q = P(a * b) + " / " + P(b)
      n = a
      t = [S(abs(a * b)) + " / " + S(abs(b)) + " = " + S(abs(n))]
    t += ["Same signs: +  Mixed: -", "Answer: " + S(n)]
  elif k == 6:
    a = ri(2, 12)
    b = ri(2, 9)
    c = ri(2, 9)
    e = ri(1, 20)
    f = rn(3)
    if f == 0:
      n = a + b * c
      q = S(a) + " + " + S(b) + " * " + S(c)
      t = ["Multiply before adding.", S(b) + " * " + S(c) + " = " + S(b * c), S(a) + " + " + S(b * c) + " = " + S(n)]
    elif f == 1:
      e = ri(2, 9)
      n = a * b - c * e
      q = S(a) + " * " + S(b) + " - " + S(c) + " * " + S(e)
      t = [S(a) + " * " + S(b) + " = " + S(a * b), S(c) + " * " + S(e) + " = " + S(c * e), S(a * b) + " - " + S(c * e) + " = " + S(n)]
    else:
      c = ri(2, 6)
      n = (a + b) * c - e
      q = "(" + S(a) + " + " + S(b) + ") * " + S(c) + " - " + S(e)
      t = ["Parens: " + S(a) + " + " + S(b) + " = " + S(a + b), S(a + b) + " * " + S(c) + " = " + S((a + b) * c), S((a + b) * c) + " - " + S(e) + " = " + S(n)]
  elif k == 7:
    a = ri(1, 15)
    b = ri(2, 6)
    c = ri(1, 9)
    e = ri(1, 12)
    f = c - e
    g = b * f
    n = g - a
    q = "-" + S(a) + " + " + S(b) + "(" + S(c) + " - " + S(e) + ")"
    t = ["Parens: " + S(c) + " - " + S(e) + " = " + S(f), S(b) + " * " + P(f) + " = " + S(g), "-" + S(a) + " + " + P(g) + " = " + S(n)]
  elif k == 8:
    d = ri(2, 12)
    n = ri(1, d - 1)
    while gcd(n, d) != 1:
      n = ri(1, d - 1)
    g = ri(2, 9)
    a = n * g
    b = d * g
    q = "Simplify " + S(a) + "/" + S(b)
    t = ["GCF of " + S(a) + " and " + S(b) + " is " + S(g), S(a) + " / " + S(g) + " = " + S(n), S(b) + " / " + S(g) + " = " + S(d) + "  -> " + S(n) + "/" + S(d)]
  elif k == 9:
    b = ri(2, 9)
    e = ri(2, 9)
    a = ri(1, b - 1)
    c = ri(1, e - 1)
    if rn(2):
      m = b * e
      g = a * e + c * b
      q = S(a) + "/" + S(b) + " + " + S(c) + "/" + S(e)
      t = ["Common bottom: " + S(b) + "*" + S(e) + " = " + S(m), S(a * e) + "/" + S(m) + " + " + S(c * b) + "/" + S(m) + " = " + S(g) + "/" + S(m), "Simplify: " + fs(g, m)]
    else:
      g = a * c
      m = b * e
      q = S(a) + "/" + S(b) + " * " + S(c) + "/" + S(e)
      t = ["Tops: " + S(a) + " * " + S(c) + " = " + S(g), "Bottoms: " + S(b) + " * " + S(e) + " = " + S(m), "Simplify: " + fs(g, m)]
    n, d = red(g, m)
  elif k == 10:
    p = PC[rn(len(PC))]
    m = ri(1, 20) * 20
    n = m * p // 100
    q = S(p) + "% of " + S(m)
    t = [S(p) + "% means " + S(p) + "/100", S(m) + " * " + S(p) + " = " + S(m * p), S(m * p) + " / 100 = " + S(n)]
  elif k == 11:
    b = ri(2, 9)
    a = ri(1, 12)
    m = ri(2, 9)
    n = a * m
    q = S(a) + "/" + S(b) + " = x/" + S(b * m) + ". x=?"
    t = ["Scale: " + S(b * m) + " / " + S(b) + " = " + S(m), "x = " + S(a) + " * " + S(m), "x = " + S(n)]
  elif k == 12:
    a = ri(2, 9) * sg()
    n = ri(-9, 12)
    b = nz(-15, 15)
    c = a * n + b
    q = poly([(a, "x"), (b, "")]) + " = " + S(c) + ". x=?"
    t = [S(a) + "x = " + S(c) + " - " + P(b) + " = " + S(c - b), "x = " + S(c - b) + " / " + P(a), "x = " + S(n)]
  elif k == 13:
    a = ri(3, 9)
    c = ri(1, a - 1)
    n = ri(-9, 9)
    b = nz(-12, 12)
    e = (a - c) * n + b
    q = poly([(a, "x"), (b, "")]) + " = " + poly([(c, "x"), (e, "")]) + ". x=?"
    t = ["Subtract " + poly([(c, "x")]) + " both sides", poly([(a - c, "x")]) + " = " + S(e) + " - " + P(b) + " = " + S(e - b), "x = " + S(e - b) + " / " + S(a - c) + " = " + S(n)]
  elif k == 14:
    a = ri(-9, 9)
    b = ri(-9, 9)
    c = ri(-9, 9)
    while c == a:
      c = ri(-9, 9)
    e = ri(-9, 9)
    q = "Slope (" + S(a) + "," + S(b) + ") (" + S(c) + "," + S(e) + ")"
    n, d = red(e - b, c - a)
    t = ["rise " + S(e) + " - " + P(b) + " = " + S(e - b), "run " + S(c) + " - " + P(a) + " = " + S(c - a), "m = " + S(e - b) + "/" + S(c - a) + " = " + fs(n, d)]
  elif k == 15:
    a = ri(0, 3) * sg()
    b = nz(-9, 9)
    c = ri(-9, 9)
    x = ri(-5, 5)
    n = a * x * x + b * x + c
    q = "f(x)=" + poly([(a, "x^2"), (b, "x"), (c, "")]) + ", f(" + S(x) + ")=?"
    s = P(b * x) + " + " + P(c)
    if a:
      s = P(a * x * x) + " + " + s
    t = ["Plug in x = " + S(x), "= " + s, "= " + S(n)]
  elif k == 16:
    b = ri(2, 9)
    e = ri(2, 3)
    if b <= 3:
      e = ri(2, 5)
    if rn(3) == 0:
      b = -b
    n = b ** e
    q = P(b) + "^" + S(e)
    t = ["*".join([P(b)] * e), "Multiply left to right", "= " + S(n)]
  elif k == 17:
    if rn(3):
      n = ri(2, 20)
      q = "sqrt(" + S(n * n) + ")"
      t = ["What times itself = " + S(n * n) + "?", S(n) + " * " + S(n) + " = " + S(n * n), "So sqrt = " + S(n)]
    else:
      n = ri(2, 6)
      q = "cube root of " + S(n ** 3)
      t = ["What cubed = " + S(n ** 3) + "?", S(n) + "*" + S(n) + "*" + S(n) + " = " + S(n ** 3), "So the root = " + S(n)]
  elif k == 18:
    a = ri(-9, 9)
    c = ri(-9, 9)
    b = -(a + c)
    e = a * c
    f = rn(3)
    q = poly([(1, "x^2"), (b, "x"), (e, "")]) + "=0 "
    if f == 0:
      q += "big root?"
      n = max(a, c)
    elif f == 1:
      q += "root sum?"
      n = a + c
    else:
      q += "root product?"
      n = e
    t = ["Find p*q=" + S(e) + ", p+q=" + S(b), fac(a) + fac(c) + " = 0", "Roots " + S(a) + ", " + S(c) + " -> " + S(n)]
  elif k == 19:
    a = ri(2, 9)
    b = ri(2, 9)
    f = rn(3)
    if f == 0:
      n = a + b
      q = "x^" + S(a) + " * x^" + S(b)
      t = ["Same base, multiply: add", S(a) + " + " + S(b) + " = " + S(n)]
    elif f == 1:
      n = a * b
      q = "(x^" + S(a) + ")^" + S(b)
      t = ["Power of power: multiply", S(a) + " * " + S(b) + " = " + S(n)]
    else:
      a = ri(b + 1, 12)
      n = a - b
      q = "x^" + S(a) + " / x^" + S(b)
      t = ["Same base, divide: subtract", S(a) + " - " + S(b) + " = " + S(n)]
    q += " = x^?"
    t += ["Answer: x^" + S(n)]
  elif k == 20:
    i = rn(4)
    b = LB[i]
    e = ri(0, LK[i])
    v = S(b ** e)
    n = e
    if e > 0 and rn(4) == 0:
      v = "1/" + v
      n = -e
    q = "log_" + S(b) + "(" + v + ")"
    t = ["Ask: " + S(b) + "^? = " + v, S(b) + "^" + S(n) + " = " + v, "So the log = " + S(n)]
  elif k == 21:
    if rn(4) == 0:
      s = SP[rn(len(SP))]
      n = s[1]
      d = s[2]
      q = s[0] + " deg"
      t = ["Special angle, no calc!", s[3], "Answer: " + fs(n, d)]
    else:
      s = TR[rn(4)]
      m = ri(1, 2)
      o = s[0] * m
      a = s[1] * m
      h = s[2] * m
      f = rn(3)
      fn = ("sin", "cos", "tan")[f]
      u = (o, a, o)[f]
      v = (h, h, a)[f]
      q = "opp " + S(o) + " adj " + S(a) + " hyp " + S(h) + ": " + fn + "?"
      t = ["SOH CAH TOA", fn + " = " + ("opp/hyp", "adj/hyp", "opp/adj")[f] + " = " + S(u) + "/" + S(v), "Simplify: " + fs(u, v)]
      n, d = red(u, v)
  elif k == 22:
    if rn(3):
      a = ri(-10, 20)
      e = nz(-6, 9)
      m = ri(6, 15)
      n = a + (m - 1) * e
      q = S(a) + "," + S(a + e) + "," + S(a + 2 * e) + ",... term " + S(m) + "?"
      t = ["Common diff d = " + S(e), "a_n = a1 + (n-1)*d", "= " + S(a) + " + " + S(m - 1) + "*" + P(e) + " = " + S(n)]
    else:
      a = ri(1, 5)
      e = ri(2, 3)
      m = ri(5, 7)
      n = a * e ** (m - 1)
      q = S(a) + "," + S(a * e) + "," + S(a * e * e) + ",... term " + S(m) + "?"
      t = ["Common ratio r = " + S(e), "a_n = a1 * r^(n-1)", "= " + S(a) + " * " + S(e) + "^" + S(m - 1) + " = " + S(n)]
  else:
    x = ri(-9, 9)
    y = ri(-9, 9)
    a = ri(1, 4)
    c = a * x + y
    e = x - y
    f = rn(2)
    q = poly([(a, "x"), (1, "y")]) + "=" + S(c) + ", x-y=" + S(e) + ". " + ("x", "y")[f] + "=?"
    n = (x, y)[f]
    t = ["Add them: " + poly([(a + 1, "x")]) + " = " + S(c + e) + " -> x = " + S(x), "y = x - " + P(e) + " = " + S(y), "Answer: " + ("x", "y")[f] + " = " + S(n)]
  if "?" not in q:
    q += " = ?"
  return q, n, d, t
def dig(s):
  if s == "":
    return False
  for ch in s:
    if ch < "0" or ch > "9":
      return False
  return True
def parse(s):
  neg = s[:1] == "-"
  if neg:
    s = s[1:]
  if s == "" or "-" in s:
    return None
  if "/" in s:
    p = s.split("/")
    if len(p) != 2 or not dig(p[0]) or not dig(p[1]):
      return None
    n = int(p[0])
    d = int(p[1])
    if d == 0:
      return None
  elif "." in s:
    p = s.split(".")
    if len(p) != 2 or p[0] + p[1] == "" or (p[0] and not dig(p[0])) or (p[1] and not dig(p[1])):
      return None
    d = 10 ** len(p[1])
    n = int(p[0] or "0") * d + int(p[1] or "0")
  else:
    if not dig(s):
      return None
    n = int(s)
    d = 1
  if neg:
    n = -n
  return (n, d)
def check(s, n, d, low):
  p = parse(s)
  if p is None:
    return -1
  if p[0] * d != n * p[1]:
    return 0
  if low and "/" in s and gcd(p[0], p[1]) != 1:
    return 2
  return 1
IV = (1, 2, 4, 7, 12)
def fresh():
  return [1, 1, 0, 0, 0] + [0] * 24
def load():
  if ti_system is None:
    return fresh()
  try:
    v = [int(round(x)) for x in ti_system.recall_list("5")]
  except:
    return fresh()
  if len(v) != 29 or v[0] != 1 or v[1] < 1 or v[1] > 7:
    return fresh()
  return v
def save(st):
  if ti_system is None:
    return
  try:
    ti_system.store_list("5", st)
  except:
    pass
def bx(st, k):
  return st[5 + k] % 8
def du(st, k):
  return st[5 + k] // 8
def mastered(st, u):
  for j in range(4):
    if bx(st, (u - 1) * 4 + j) < 3:
      return False
  return True
def pick(st, u):
  best = -1
  bk = (u - 1) * 4
  for k in range(24):
    ku = k // 4 + 1
    if ku == u or (ku < u and bx(st, k) >= 1 and du(st, k) <= st[4]):
      sc = du(st, k) * 64 + bx(st, k) * 8 + rn(8)
      if best < 0 or sc < best:
        best = sc
        bk = k
  return bk
def grade(st, k, u, ok):
  c = st[4]
  if not ok:
    st[5 + k] = (c + 1) * 8
    st[2] = 0
    save(st)
    return False
  b = min(bx(st, k) + 1, 4)
  st[5 + k] = (c + 1 + IV[b]) * 8 + b
  st[4] = c + 1
  st[2] += 1
  if st[2] > st[3]:
    st[3] = st[2]
  pr = False
  if st[1] <= u and st[1] < 7 and mastered(st, u):
    st[1] = u + 1
    pr = True
  save(st)
  return pr
BRIEF = ("LISTEN UP! Your family is counting on you. Literally. COUNT!", "Numbers are ammo for the brain. LOCK AND LOAD, RECRUIT!", "Irrelevance is hiding behind this problem. HUNT IT DOWN!", "Poverty fears ONE thing: a kid who can do math!", "The nation did not send me a calculator. It sent me YOU!", "I ate a protractor for breakfast. Now YOU eat this problem!", "Sloppy math costs the economy a TRILLION bucks! Probably!", "Your ancestors crossed oceans for this moment. FOCUS!", "Eyes on the numbers! They will NOT solve themselves!", "I've seen sharper minds on a rubber duck. PROVE ME WRONG!", "Your future paycheck is watching. Do NOT disappoint it!", "Somewhere a bank account is crying. Go cheer it up!", "Math is a weapon. Today you are ARMED!", "I don't want excuses. I want ANSWERS. MOVE!", "Your mother did not raise a quitter. SHOW HER!", "Every right answer is a brick in your future house!", "One problem between you and GREATNESS. Crush it!", "Hear that? It's your potential. Make it LOUDER!", "Wake up, recruit! Neurons, FALL IN!", "The enemy is ignorance. The weapon is YOU. ENGAGE!", "Drink water. Sit up straight. Do the MATH!", "History is watching. Also me. Mostly ME!", "Success is a long streak of right answers. START ONE!", "Leaders drill today so they lead tomorrow. PROVE IT!", "You snooze, the national GDP loses! WAKE UP!", "This problem insulted your family. Handle it!", "I've got a good feeling about you. Don't RUIN it!", "Brains are muscles. Today is LEG DAY for your brain!", "Chin up! Shoulders back! Brain ON! GO GO GO!", "Your little sister is watching. Be a HERO, not a cautionary tale!")
INS = ("That brain's smoother than a bowling ball, recruit!", "My grandma divides faster in her SLEEP! MOVE!", "Is that math or a cry for help? LOCK IN!", "Soft mind, empty wallet! Quit embarrassing us!", "You're one wrong sign from digging ditches! FOCUS!", "Even a toaster does arithmetic faster! Prove me WRONG!", "Your family deserves a TITAN, not a human potato!", "Mediocrity is a disease! SWEAT IT OUT right now!", "You call that thinking? I've seen smarter houseplants!", "A goldfish has a longer attention span! FOCUS!", "Your brain is on airplane mode. TURN IT ON!", "I've met doorknobs with more drive. Show me MORE!")
UB = ("Arithmetic is the boot you stand in. LACE IT UP!", "Add, subtract, multiply, divide. The four food groups of POWER!", "Negatives do NOT scare Marines. Neither does PEMDAS!", "Parentheses FIRST! Like breakfast! NO EXCEPTIONS!", "Fractions are just tiny numbers with BIG attitude!", "Percents mean money. Money means FREEDOM. Calculate!", "Solve for x like x owes you MONEY!", "Slope is rise over run. You will RISE. You will NOT run!", "Exponents grow FAST. So will YOU!", "Square roots don't bite. I DO. Get it right!", "Logs, trig, systems. This is SPECIAL OPS, recruit!", "Force Recon does trig in the dark. Can YOU?")
REV = ("This skill bit you before. Today YOU bite BACK!", "Spaced review! Your brain forgets. I DO NOT FORGET!", "THIS again? We've met. Don't make it a reunion!", "Same mistake twice is a hobby. Pick a NEW hobby!", "I wrote your last miss on my wall. In RED!", "Your weak spot is calling. Answer it with FURY!", "Review time! Memory is a muscle. FLEX IT!", "Back again, recruit? So is this problem. Settle it!", "You dropped this skill. Pick it UP and carry it!", "My grandma remembers this one. She is NINETY!", "Round two! The problem thinks it won. PROVE IT WRONG!", "Forgetting is for goldfish. Are you a goldfish?!", "I see that box-zero look in your eye. FIX IT!", "This is why we drill. Again. And AGAIN!", "The medic patched this last time. Don't make me call her!", "Repetition builds legends. Repeat after me: CORRECT!")
GOOD = ("OUTSTANDING! Do it again before I blink!", "Correct! Grandma just felt a disturbance of PRIDE!", "That answer SALUTED me! Next!", "Acceptable. That is my HIGHEST compliment!", "The economy thanks you. Now MARCH!", "Your future boss just got NERVOUS. Good!", "OORAH! The nation breathes easier!", "Clean hit! Reload and go AGAIN!", "Your family's stock just went UP!", "Textbook! Literally. Put THAT in a textbook!", "Correct. I felt a tear. It was SWEAT. Next!", "Now THAT is how Marines do math!", "Right on target! Artillery would be PROUD!", "Boom! Another brick in your empire!", "Good. Don't get cocky. Get BETTER!")
TOUGH = ("Correct. I almost filed a missing-brain report!", "Right answer. Don't smile, it's unbecoming. NEXT!", "Finally! My grandma was about to take your spot!", "Even a stopped clock is right twice a day. AGAIN!", "Correct. Took you long enough. I aged a YEAR!", "Fine. FINE. You got it. Don't let it go to your head!", "Huh. Your brain DOES work. Keep it running!", "Lucky shot or skill? Prove it's skill. NEXT!", "Correct. Don't celebrate yet. Next target!", "One right answer does not make a Marine. AGAIN!", "You got it. I'm shocked. Pleasantly. Barely!", "Not bad for a rookie. Not GOOD. Not bad!")
MED = ("You're okay. Mistakes help us learn.", "Deep breath. Let's do it together.", "Sarge is loud, but I believe in you.", "You've got this. One small step at a time.", "Hey there, hero. Let me show you a trick.", "No shame here. Let's patch this up.", "Easy now. We'll walk it slowly.", "Everyone slips. You'll get it!", "Little mistakes are just clues. Let's look.", "Sit with me a sec. This part is tricky.", "Don't mind Sarge. You're doing great.", "Let's fix it gently, step by step.", "So close! Here's the missing bit.", "I'm proud of you for trying. Look here.", "Brains heal fast. Let's try it this way.", "No yelling here. Just us and math.", "It's okay to ask. That's what I'm here for.", "Your heart's in it. Let's aim it.", "Here's a bandage for that math boo-boo.", "One step at a time, friend.", "Let's slow it down. Speed comes later.", "You're braver than you think. Watch this.", "Mistakes mean you're growing!", "When you're ready, we'll try again together.")
BAG = {}
def say(p):
  b = BAG.get(p[0])
  if not b:
    b = list(range(len(p)))
    BAG[p[0]] = b
  return p[b.pop(rn(len(b)))]
def wrap(s, w):
  out = []
  line = ""
  for wd in s.split(" "):
    if line and len(line) + 1 + len(wd) > w:
      out.append(line)
      line = wd
    elif line:
      line += " " + wd
    else:
      line = wd
  if line:
    out.append(line)
  return out
def bark(st, u, k):
  if k // 4 + 1 < u or (bx(st, k) == 0 and du(st, k) > 0):
    return say(REV) if rn(3) else say(INS)
  if st[2] >= 3 and rn(2):
    return "Streak " + S(st[2]) + "! Don't you DARE get comfortable!"
  if rn(3) == 0:
    return say(INS)
  if rn(3) == 0:
    return UB[2 * u - 2 + rn(2)]
  return say(BRIEF)
def praise(pr, fixed, u):
  if pr:
    if u >= 6:
      return "LEGEND! Every unit mastered. The nation salutes you!"
    return "PROMOTED! Report to " + UNITS[u] + ". Do NOT let it go to your head!"
  if fixed:
    return "The medic patched you up. Now MARCH!"
  if rn(5) < 2:
    return say(TOUGH)
  return say(GOOD)
BG = (22, 30, 20)
OD = (76, 92, 52)
GOLD = (242, 186, 72)
INK = (236, 240, 228)
DIM = (150, 160, 138)
DARK = (28, 22, 14)
SHAD = (10, 14, 8)
RED = (200, 44, 36)
GREEN = (70, 196, 110)
CORAL = (240, 120, 110)
TEAL = (56, 160, 156)
CREAM = (252, 242, 222)
WHITE = (255, 255, 255)
def col(c):
  ti_draw.set_color(c[0], c[1], c[2])
def rect(x, y, w, h, c):
  col(c)
  ti_draw.fill_rect(x, y, w, h)
def box(x, y, w, h, c):
  col(c)
  ti_draw.draw_rect(x, y, w, h)
def ln(x, y, a, b, c):
  col(c)
  ti_draw.draw_line(x, y, a, b)
def cir(x, y, r, c):
  col(c)
  ti_draw.fill_circle(x, y, r)
def text(x, y, s, c):
  col(c)
  ti_draw.draw_text(x, y, s)
def center(y, s, c):
  text(160 - 5 * len(s), y, s, c)
def frame():
  rect(0, 0, 319, 209, BG)
def header(s, c, ink):
  rect(0, 0, 319, 24, c)
  text(6, 20, s, ink)
def footer(s):
  rect(0, 184, 319, 25, SHAD)
  center(203, s, GOLD)
def flame(x, n):
  cir(x, 12, 6, (220, 70, 30))
  cir(x, 14, 3, (255, 210, 80))
  text(x + 10, 20, S(n), DARK)
def mbar(x, y, st, u):
  for j in range(4):
    b = bx(st, (u - 1) * 4 + j)
    for i in range(4):
      c = (48, 60, 40)
      if i < b:
        c = (GREEN, GREEN, GREEN, GOLD)[i]
      rect(x + (j * 4 + i) * 12, y, 11, 14, c)
def bubble(x, y, w, h, s, n, fill, ink):
  rect(x, y, w, h, fill)
  rect(x - 7, y + 22, 9, 10, fill)
  i = 0
  for line in wrap(s, 19)[:n]:
    text(x + 5, y + 20 + 18 * i, line, ink)
    i += 1
IMW = 106
IMH = 102
def portrait(x, y, name, edge):
  try:
    ti_image.load_image(name)
    ti_image.show_image(x, y)
  except:
    rect(x - 1, y - 1, IMW + 1, IMH + 1, (20, 26, 40))
    text(x + 8, y + 40, "[" + name + "]", edge)
    text(x + 8, y + 64, "Send", DIM)
    text(x + 3, y + 84, name + ".8xv2", DIM)
  box(x - 1, y - 1, IMW + 1, IMH + 1, edge)
  box(x - 2, y - 2, IMW + 3, IMH + 3, edge)
def sarge(x, y, mood):
  portrait(x, y, "SGT", (RED, GOLD)[mood])
def medic(x, y):
  portrait(x, y, "MEDIC", CORAL)
def wait():
  if ti_system is None:
    return 45
  return ti_system.wait_key()
KD = {102: "0", 92: "1", 93: "2", 94: "3", 82: "4", 83: "5", 84: "6", 72: "7", 73: "8", 74: "9", 103: ".", 55: "/"}
def draw_units(st, u):
  rect(120, 68, 198, 62, BG)
  text(124, 88, "< UNIT " + S(u) + " >", INK)
  text(124, 108, UNITS[u - 1], GREEN)
  mbar(124, 114, st, u)
def draw_title(st, u):
  frame()
  rect(0, 0, 319, 34, OD)
  text(96, 27, "MATH SERGEANT", SHAD)
  text(95, 26, "MATH SERGEANT", GOLD)
  rect(0, 34, 319, 4, GOLD)
  sarge(8, 42, 0)
  r = st[1] - 1
  text(124, 62, "RANK " + RANKS[r], GOLD)
  for i in range(min(r, 6)):
    ln(282, 70 + 5 * i, 292, 64 + 5 * i, GOLD)
    ln(292, 64 + 5 * i, 302, 70 + 5 * i, GOLD)
  draw_units(st, u)
  cir(130, 144, 6, (220, 70, 30))
  cir(130, 146, 3, (255, 210, 80))
  text(142, 152, "STREAK " + S(st[2]) + " BEST " + S(st[3]), INK)
  rect(0, 162, 319, 47, SHAD)
  center(182, "LEFT/RIGHT pick unit", INK)
  center(203, "ENTER deploy  CLEAR quit", GOLD)
def title(st, u):
  draw_title(st, u)
  while True:
    k = wait()
    if k == 45:
      return 0
    if k == 105:
      return u
    if k == 24:
      u = u - 1 if u > 1 else 6
    if k == 26:
      u = u + 1 if u < 6 else 1
    if k == 24 or k == 26:
      draw_units(st, u)
def draw_brief(st, u, k, msg):
  frame()
  header("UNIT " + S(u) + " " + UNITS[u - 1], OD, GOLD)
  sarge(6, 28, 0)
  bubble(120, 30, 196, 102, msg, 5, CREAM, DARK)
  text(8, 156, "DRILL: " + SK[k], INK)
  text(8, 176, "BOX " + S(bx(st, k)) + " of 4", DIM)
  if k // 4 + 1 < u or (bx(st, k) == 0 and du(st, k) > 0):
    rect(200, 140, 110, 22, CORAL)
    text(215, 158, "REVIEW!", DARK)
  footer("ENTER drill  N menu")
def brief(st, u, k):
  draw_brief(st, u, k, bark(st, u, k))
  k = wait()
  return k != 45 and k != 71
def draw_drill(st, u, k, q, s, msg):
  frame()
  header("U" + S(u) + " " + SK[k], GOLD, DARK)
  rect(170, 2, 60, 20, DARK)
  text(176, 19, "BOX " + S(bx(st, k)), GOLD)
  flame(256, st[2])
  rect(6, 32, 307, 64, (34, 46, 30))
  box(6, 32, 307, 64, OD)
  center(72, q, INK)
  text(20, 122, "YOUR ANSWER", DIM)
  rect(20, 128, 279, 30, SHAD)
  box(20, 128, 279, 30, GOLD)
  text(30, 151, s + "_", INK)
  if msg:
    center(178, msg, CORAL)
  footer("ENT ok  <> medic  N menu")
def drill(st, u, k, q, n, d):
  s = ""
  msg = ""
  while True:
    draw_drill(st, u, k, q, s, msg)
    msg = ""
    c = wait()
    if c == 105:
      if s == "":
        msg = "Type an answer, recruit!"
        continue
      r = check(s, n, d, k == 8)
      if r == 1:
        return 1, s
      if r == 0:
        return 0, s
      msg = "Simplify it, recruit!" if r == 2 else "That is not a number!"
    elif c == 95:
      return 2, ""
    elif c == 71:
      return 3, ""
    elif c == 45:
      if s == "":
        return 3, ""
      s = ""
    elif c == 23:
      s = s[:-1]
    elif c == 75 or c == 104:
      if s == "":
        s = "-"
    elif c in KD and len(s) < 12:
      s += KD[c]
def draw_after(st, u, k, pr, fixed):
  frame()
  if pr:
    header("PROMOTED: " + RANKS[st[1] - 1], GOLD, DARK)
  else:
    header("CORRECT!  " + SK[k], GREEN, DARK)
  sarge(6, 28, 1)
  bubble(120, 30, 196, 102, praise(pr, fixed, u), 5, CREAM, DARK)
  text(8, 156, "STREAK " + S(st[2]) + "  BEST " + S(st[3]), INK)
  text(8, 178, "MASTERY", DIM)
  mbar(100, 163, st, u)
  footer("ENT next  N menu")
def after(st, u, k, pr, fixed):
  draw_after(st, u, k, pr, fixed)
  return wait()
def draw_medic(q, t, s):
  frame()
  header(q, TEAL, WHITE)
  medic(6, 26)
  m = say(MED)
  if s:
    m = "You said " + s + ". " + m
  bubble(120, 26, 196, 88, m, 4, CREAM, DARK)
  rect(4, 130, 311, 54, CREAM)
  i = 0
  for line in t[:3]:
    text(12, 148 + 18 * i, line, (30, 70, 72))
    i += 1
  footer("ENT retry  S next  N menu")
def main():
  st = load()
  if random:
    try:
      R[0] = random.randint(1, 30000)
    except:
      pass
  R[0] += st[4] * 7919 + st[2]
  u = min(st[1], 6)
  while True:
    u = title(st, u)
    if u == 0:
      save(st)
      return
    while True:
      k = pick(st, u)
      q, n, d, t = gen(k)
      if not brief(st, u, k):
        break
      retry = False
      go = 1
      while True:
        r, s = drill(st, u, k, q, n, d)
        if r == 3:
          go = 0
          break
        if r == 1:
          pr = False
          if retry:
            st[4] += 1
            save(st)
          else:
            pr = grade(st, k, u, True)
          c = after(st, u, k, pr, retry)
          if pr:
            u = min(st[1], 6)
          if c == 71 or c == 45:
            go = 0
          break
        if not retry:
          grade(st, k, u, False)
          retry = True
        draw_medic(q, t, s)
        c = wait()
        if c == 71 or c == 45:
          go = 0
          break
        if c == 81:
          break
      if go == 0:
        break
if ti_draw is None:
  print("MATHSGT needs ti_draw")
else:
  main()
