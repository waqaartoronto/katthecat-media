"""Draws the Kat 3.0 rooms + foregrounds as transparent PNGs (engine/rooms/). Only needed to ADD or CHANGE a room:
pip install cairocffi, then python3 make_rooms.py. Normal video rendering just loads the PNGs.
The wall is left transparent: skit.py fills it with the shot's `bg` colour, so one room works in every colour."""
import math, os, random, sys
import cairocffi as C

W, H, FL = 1080, 1920, 1300
INK = (43 / 255, 38 / 255, 41 / 255)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rooms")


def rgb(h, a=1.0):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


class R:
    def __init__(s, n):
        s.n = n; s.s = C.ImageSurface(C.FORMAT_ARGB32, W, H); s.c = C.Context(s.s); s.c.set_line_join(C.LINE_JOIN_ROUND); s.c.set_line_cap(C.LINE_CAP_ROUND)

    def m(s, a, b=None, al=1.0):
        A = rgb(a); B = rgb(b) if b else tuple(x * k for x, k in zip(A, (.56, .50, .78))) + (1,)
        return tuple(x + (y - x) * s.n for x, y in zip(A[:3], B[:3])) + (al,)

    def f(s, col, w=0):
        c = s.c; c.set_source(col) if not isinstance(col, tuple) else c.set_source_rgba(*col)
        if w: c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(w); c.stroke()
        else: c.fill()

    def g(s, x0, y0, x1, y1, a, b):
        q = C.LinearGradient(x0, y0, x1, y1); q.add_color_stop_rgba(0, *a); q.add_color_stop_rgba(1, *b); return q

    def rg(s, x, y, r, a, b):
        q = C.RadialGradient(x, y, 0, x, y, r); q.add_color_stop_rgba(0, *a); q.add_color_stop_rgba(1, *b); return q

    def rr(s, x, y, w, h, r):
        c = s.c; c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

    def el(s, x, y, a, b=None):
        c = s.c; c.save(); c.translate(x, y); c.scale(a, b or a); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

    def pl(s, *p):
        s.c.move_to(*p[0]); [s.c.line_to(*q) for q in p[1:]]; s.c.close_path()

    def ln(s, col, w, *p):
        s.c.move_to(*p[0]); [s.c.line_to(*q) for q in p[1:]]; s.c.set_source_rgba(*col); s.c.set_line_width(w); s.c.stroke()

    def save(s, name): s.s.write_to_png(os.path.join(OUT, name + ".png"))

    # ---- shared pieces
    def pattern(s, kind):
        for j in range(10):
            for i in range(8):
                x, y = i * 165 + (82 if j % 2 else 0), 60 + j * 135
                if kind == "heart":
                    for d in (-7, 7): s.el(x + d, y, 9); s.f((1, 1, 1, .24))
                    s.pl((x - 15, y + 3), (x + 15, y + 3), (x, y + 21)); s.f((1, 1, 1, .24))
                elif kind == "dot": s.el(x, y, 10); s.f((1, 1, 1, .24))
                elif kind == "star": s.pl(*[(x + (15 if k % 2 == 0 else 7) * math.sin(k * math.pi / 5), y - (15 if k % 2 == 0 else 7) * math.cos(k * math.pi / 5)) for k in range(10)]); s.f((1, 1, 1, .24))
        if kind == "stripe":
            for x in range(0, W, 120): s.c.rectangle(x, 0, 60, FL); s.f((1, 1, 1, .15))

    def floor(s, a, b, tile=False, rug=None):
        c = s.c; c.rectangle(0, FL, W, H - FL); s.f(s.g(0, FL, 0, H, s.m(a), s.m(b)))
        for y in (1380, 1480, 1610, 1770): s.ln(INK + (.12,), 5, (0, y), (W, y))
        if tile:
            for i in range(-8, 18): s.ln(INK + (.12,), 5, (540 + (i - 5) * 110, FL), (540 + (i - 5) * 250, H))
        c.rectangle(0, FL - 24, W, 28); s.f(s.m("#fffaf3")); c.rectangle(0, FL + 4, W, 12); s.f(INK + (.14,))
        if rug: s.el(540, 1620, 520, 150); s.f(s.m(rug[0])); s.el(540, 1620, 468, 128); s.f(s.m(rug[1]))

    def window(s, x, y, w, h, view="hill"):
        c, n = s.c, s.n; s.rr(x, y, w, h, 26); s.f(rgb("#fffaf3"), 7); c.save(); s.rr(x + 28, y + 28, w - 56, h - 56, 12); c.clip()
        c.rectangle(x, y, w, h); s.f(s.g(0, y, 0, y + h, s.m("#8fd3f7", "#1e2552"), s.m("#ffe6b5", "#5a4f96")))
        if n < .5: s.el(x + w * .3, y + h * .3, 42); s.f(rgb("#fff1a8"))
        else:
            s.el(x + w * .7, y + h * .28, 36); s.f(rgb("#fff6cf")); s.el(x + w * .65, y + h * .26, 31); s.f(rgb("#262d5e"))
            for k in range(7): s.el(x + 50 + (k * 83) % (w - 90), y + 60 + (k * 57) % (h * .5), 4); s.f((1, 1, 1, .9))
        if view == "hill":
            for k, r in ((.15, .28), (.55, .36), (.95, .26)): s.el(x + w * k, y + h * .98, w * r, w * r * .7); s.f(s.m("#8fcf8a", "#38507a"))
        else:
            random.seed(5)
            for k in range(6):
                bx, bh = x + 20 + k * w / 6, random.uniform(.25, .6) * h; c.rectangle(bx, y + h - bh, w / 6 - 6, bh); s.f(s.m(["#a9b8dc", "#c3b2dd", "#b7cfe4"][k % 3], "#2f3568"))
                for a in range(3):
                    for b in range(5): c.rectangle(bx + 8 + a * 16, y + h - bh + 16 + b * 34, 9, 14); s.f(rgb("#ffe08a", .9) if n > .5 and (a + b + k) % 3 else (1, 1, 1, .4))
        c.restore(); s.ln(rgb("#fffaf3"), 14, (x + w / 2, y + 28), (x + w / 2, y + h - 28)); s.ln(rgb("#fffaf3"), 14, (x + 28, y + h / 2), (x + w - 28, y + h / 2))

    def curtains(s, x, y, w, h, col):
        for sx, d in ((x - 26, 1), (x + w + 26, -1)):
            c = s.c; c.move_to(sx, y - 30); c.curve_to(sx + d * 120, y, sx + d * 110, y + h * .5, sx + d * 34, y + h + 30); c.line_to(sx - d * 20, y + h + 30); c.line_to(sx - d * 20, y - 30); c.close_path(); s.f(s.m(col), 6)
        s.rr(x - 60, y - 48, w + 120, 22, 11); s.f(s.m("#a8694f"), 5)

    def beam(s, x):
        if s.n < .5: s.pl((x, 500), (x + 270, 500), (x + 820, 1720), (x + 250, 1780)); s.f(s.g(x + 130, 500, x + 520, 1740, rgb("#fff3c4", .32), rgb("#fff3c4", 0)))

    def glow(s, x, y, r, a=.55):
        if s.n > .5: s.c.rectangle(0, 0, W, H); s.f(s.rg(x, y, r, rgb("#ffcf8a", a), rgb("#ffcf8a", 0)))

    def pic(s, x, y, w, h, kind, col):
        s.rr(x, y, w, h, 10); s.f(s.m("#a8694f"), 6); s.rr(x + 15, y + 15, w - 30, h - 30, 6); s.f(s.m(col)); X, Y = x + w / 2, y + h / 2
        if kind == "fish": s.el(X - 6, Y, w * .22, h * .17); s.f(s.m("#ff9f6b")); s.pl((X + w * .14, Y), (X + w * .3, Y - 22), (X + w * .3, Y + 22)); s.f(s.m("#ff9f6b")); s.el(X - w * .13, Y - 5, 5); s.f(INK + (1,))
        elif kind == "paw":
            s.el(X, Y + 12, 24, 20); s.f(s.m("#ff8fab"))
            for dx, dy in ((-26, -10), (-9, -25), (9, -25), (26, -10)): s.el(X + dx, Y + dy, 9); s.f(s.m("#ff8fab"))
        else:
            for d in (-13, 13): s.el(X + d, Y - 8, 17); s.f(s.m("#ff6f7d"))
            s.pl((X - 28, Y - 1), (X + 28, Y - 1), (X, Y + 32)); s.f(s.m("#ff6f7d"))

    def plant(s, x, y, k=1.0):
        c = s.c
        for i in range(7):
            c.save(); c.translate(x, y - 96 * k); c.rotate((i - 3) * .36); s.el(0, -88 * k, 25 * k, 90 * k); s.f(s.m(["#7bbf7a", "#5fa866"][i % 2]), 5); c.restore()
        s.pl((x - 60 * k, y - 110 * k), (x + 60 * k, y - 110 * k), (x + 44 * k, y), (x - 44 * k, y)); s.f(s.m("#e8795f"), 6)

    def lamp(s, x, y, h=520):
        s.ln(INK + (1,), 16, (x, y), (x, y - h)); s.el(x, y, 62, 16); s.f(s.m("#6b4a52"), 6); s.pl((x - 52, y - h - 110), (x + 52, y - h - 110), (x + 92, y - h + 20), (x - 92, y - h + 20)); s.f(s.m("#ffe6a8", "#ffe9a8"), 7)

    def vig(s):
        s.c.rectangle(0, 0, W, H); q = C.RadialGradient(540, 1060, 620, 540, 1060, 1280); q.add_color_stop_rgba(0, 0, 0, 0, 0); q.add_color_stop_rgba(1, *rgb("#2a2358" if s.n > .5 else "#7a3a50", .34 if s.n > .5 else .20)); s.f(q)


COL = ["#ff8fab", "#9ec5ff", "#ffd23f", "#b9a2ec", "#7fd6b0", "#ff9f6b"]


def bedroom(r):
    r.pattern("heart"); r.window(60, 560, 330, 420)
    r.rr(730, 520, 420, FL - 500, 18); r.f(r.m("#dfa277"), 7); r.rr(766, 560, 360, FL - 590, 8); r.f(r.m("#8a5a48")); r.c.rectangle(766, 604, 330, 10); r.f(rgb("#ffe3b8"))
    for i in range(6):
        x, y, k = 806 + i * 50, 718, .95; r.ln(rgb("#ffe3b8"), 5, (x, 606), (x, 640)); q = lambda P: [(x + a * k, y + b * k) for a, b in P]
        r.pl(*q([(-34, -84), (-22, -20), (-88, 80), (88, 80), (22, -20), (34, -84), (0, -66)] if i % 2 == 0 else [(-40, -70), (-96, -38), (-74, 6), (-52, -6), (-52, 76), (52, 76), (52, -6), (74, 6), (96, -38), (40, -70), (0, -52)])); r.f(r.m(COL[i]), 6)
    r.pic(470, 600, 180, 160, "heart", "#fff3e0"); r.floor("#d9a47c", "#efc49c", rug=("#ff9fb5", "#ffd0da")); r.beam(90); r.glow(560, 1000, 900, .28)


def kitchen(r):
    r.pattern("dot"); c = r.c; c.rectangle(0, 1000, W, FL - 1000); r.f(r.m("#fff0dd"))
    for x in range(-20, W, 118): r.rr(x + 14, 1035, 90, FL - 1080, 10); r.f((1, 1, 1, .35)); r.rr(x + 14, 1035, 90, FL - 1080, 10); c.set_source_rgba(*INK, .18); c.set_line_width(4); c.stroke()
    r.rr(-20, 984, W + 40, 26, 8); r.f(r.m("#fffaf0"), 5); r.window(90, 480, 350, 430); r.curtains(90, 480, 350, 430, "#ff9f9b")
    r.rr(845, 520, 330, FL - 500, 40); r.f(r.g(845, 0, 1090, 0, r.m("#c9ece4"), r.m("#93cdc3")), 7); r.ln(INK + (.6,), 6, (848, 820), (W, 820))
    for y in (680, 870): r.rr(872, y, 22, 110, 11); r.f(rgb("#fffaf0"), 4)
    r.pic(530, 560, 190, 180, "fish", "#ffe08a"); r.floor("#c98a63", "#e2ab7d", True, ("#7fb7be", "#c5e4e0")); r.beam(130); r.glow(540, 900, 900, .30)


def living(r):
    r.pattern("stripe"); r.window(110, 470, 340, 400); r.curtains(110, 470, 340, 400, "#9ec5ff"); r.pic(560, 520, 170, 170, "paw", "#fff3e0"); r.pic(760, 580, 200, 160, "fish", "#ffe08a")
    c = r.c; r.rr(200, 960, 640, 260, 60); r.f(r.m("#7fb0de"), 8); r.rr(150, 1080, 740, 190, 50); r.f(r.m("#8fbfe8"), 8); r.ln(INK + (.35,), 6, (520, 1090), (520, 1250))
    for x, k in ((290, "#ffd23f"), (740, "#ff9fb5")): c.save(); c.translate(x, 1050); c.rotate(.2 if x < 500 else -.25); r.rr(-62, -62, 124, 124, 24); r.f(r.m(k), 7); c.restore()
    r.floor("#cf9a74", "#ebbf98", rug=("#ffd98a", "#fff0c4")); r.lamp(970, 1330); r.plant(70, 1370, 1.15); r.beam(140); r.glow(970, 760, 760, .60)


def office(r):
    r.pattern("none"); r.window(60, 460, 460, 460, "city"); c = r.c
    r.rr(620, 480, 400, 270, 14); r.f(rgb("#ffffff") if r.n < .5 else r.m("#ffffff", "#b9b4dc"), 8)
    for i, k in enumerate(("#ff6f7d", "#4c8bf5", "#5fb98a")): r.ln(r.m(k), 9, (670, 550 + i * 60), (670 + [250, 180, 290][i], 550 + i * 60))
    r.rr(600, 850, 440, 24, 8); r.f(r.m("#c98a63"), 6)
    for i in range(6): r.rr(630 + i * 52, 740 + (i % 3) * 8, 44, 110 - (i % 3) * 8, 6); r.f(r.m(COL[i]), 6)
    r.plant(980, 850, .62); r.floor("#9fb0c8", "#c3cfe0"); r.beam(150); r.glow(540, 760, 900, .22)
    r.rr(60, 1000, 300, 300, 14); r.f(r.m("#b7c0d4"), 7)
    for y in (1090, 1190): r.ln(INK + (.5,), 6, (64, y), (356, y)); r.rr(180, y - 60, 60, 18, 8); r.f(rgb("#fffaf3"), 4)


def bathroom(r):
    c = r.c
    for x in range(0, W, 108): r.ln((1, 1, 1, .5), 5, (x, 640), (x, FL))
    for y in range(640, FL, 108): r.ln((1, 1, 1, .5), 5, (0, y), (W, y))
    r.rr(-20, 616, W + 40, 26, 8); r.f(r.m("#fffaf3"), 5); r.el(280, 480, 170, 190); r.f(r.m("#e8b184"), 7); r.el(280, 480, 142, 162); r.f(r.g(160, 320, 400, 640, r.m("#e3f6ff"), r.m("#aedcf2")), 5); r.ln((1, 1, 1, .8), 16, (210, 460), (280, 380))
    c.rectangle(600, 250, 480, 900); r.f(r.m("#ffd0da"), 7)
    for x in range(650, 1080, 70): r.ln(r.m("#ff9fb5"), 12, (x, 262), (x - 8, 1130))
    r.rr(560, 222, 560, 24, 12); r.f(rgb("#fffaf3"), 6); r.floor("#a9d6d5", "#d3eeec", True, ("#ffd23f", "#fff0b8"))
    r.rr(520, 1080, 640, 260, 90); r.f(r.m("#ffffff"), 8)
    for i in range(12): r.el(580 + i * 46, 1076 - (i % 3) * 16, 40 + (i % 2) * 12); r.f((1, 1, 1, .96), 5)
    r.rr(120, 760, 320, 40, 14); r.f(r.m("#fffaf3"), 7)
    for x, k in ((180, "#ff8fab"), (250, "#7fd6b0"), (330, "#ffd23f")): r.rr(x, 680, 46, 80, 12); r.f(r.m(k), 6)
    r.glow(280, 480, 800, .32)


def sky(r, a, b):
    r.c.rectangle(0, 0, W, FL + 40); r.f(r.g(0, 0, 0, FL, r.m(a, "#1a2150"), r.m(b, "#6a5aa0")))
    if r.n < .5:
        r.c.rectangle(0, 0, W, H); r.f(r.rg(860, 420, 420, rgb("#fff6c8", .9), rgb("#fff6c8", 0))); r.el(860, 420, 90); r.f(rgb("#fff1a8"))
        for x, y, k in ((200, 460, 1.1), (560, 620, .8), (980, 700, .9)):
            for dx, d in ((-70, 46), (0, 66), (74, 50)): r.el(x + dx * k, y - (d - 46) * .6 * k, d * k, d * .82 * k); r.f((1, 1, 1, .92))
    else:
        r.el(850, 430, 84); r.f(rgb("#fff6cf")); r.el(818, 408, 74); r.f(rgb("#2a2f66")); random.seed(3)
        for _ in range(60): r.el(random.uniform(0, W), random.uniform(60, 1000), random.uniform(2, 5)); r.f((1, 1, 1, .85))


def park(r):
    sky(r, "#7ecbf5", "#ffe9c4"); c = r.c
    for x, y, a, b, k in ((180, 1290, 520, 260, "#a8dba0"), (850, 1300, 560, 300, "#93cf90"), (500, 1360, 620, 190, "#7fc383")): r.el(x, y, a, b); r.f(r.m(k))
    c.rectangle(0, 1330, W, H); r.f(r.g(0, 1330, 0, H, r.m("#8fd08a"), r.m("#6fb873"))); c.move_to(420, 1330); c.curve_to(520, 1500, 180, 1640, 140, H); c.line_to(940, H); c.curve_to(880, 1660, 680, 1500, 600, 1330); c.close_path(); r.f(r.m("#f3dcae"))
    r.rr(120, 860, 70, 480, 20); r.f(r.m("#a8694f"), 8)
    for x, y, d in ((150, 740, 190), (20, 830, 140), (290, 840, 140)): r.el(x, y, d, d * .86); r.f(r.m("#6fbf78"), 8)
    for x, y, d in ((150, 750, 180), (40, 835, 125), (270, 842, 125)): r.el(x, y, d, d * .84); r.f(r.m("#7fcb86"))
    r.rr(690, 1120, 330, 40, 10); r.f(r.m("#d9925c"), 7); r.rr(690, 1180, 330, 40, 10); r.f(r.m("#d9925c"), 7); r.rr(670, 1260, 370, 34, 10); r.f(r.m("#c97f4c"), 7)
    for x in (720, 980): r.rr(x, 1290, 22, 80, 6); r.f(r.m("#6b4a52"), 5)
    for i in range(14): x, y = (i * 157) % W, 1420 + (i * 83) % 440; r.el(x, y, 13); r.f(r.m(["#ffffff", "#ffd23f", "#ff9fb5"][i % 3]), 3)


def street(r):
    sky(r, "#8fd0f5", "#ffd9b8"); c = r.c
    for i, (x, w, h, k) in enumerate(((-30, 330, 760, "#ffb59c"), (290, 360, 900, "#b9a2ec"), (640, 470, 700, "#8fd3c8"))):
        c.rectangle(x, 1330 - h, w, h); r.f(r.m(k), 8); r.rr(x - 12, 1312 - h, w + 24, 30, 8); r.f(r.m("#fffaf3"), 6)
        for a in range(2 if w < 400 else 3):
            for b in range(2 if h < 800 else 3): r.rr(x + 60 + a * 136, 1380 - h + b * 150, 84, 104, 10); r.f(rgb("#ffe08a") if r.n > .5 and (a + b + i) % 3 else r.m("#d8efff", "#4a4f8a"), 6)
        r.rr(x + 40, 1130, w - 80, 200, 10); r.f(rgb("#ffe9ae") if r.n > .5 else r.m("#e6f6ff"), 7)
        for q in range(int((w - 40) / 48)): c.rectangle(x + 22 + q * 48, 1070, 48, 62); r.f(r.m(["#ff6f7d", "#fffaf3"][q % 2]), 5)
    c.rectangle(0, 1330, W, H); r.f(r.g(0, 1330, 0, H, r.m("#d3cbd6"), r.m("#b9b1c4"))); c.rectangle(0, 1326, W, 18); r.f(INK + (.25,))
    for y in (1430, 1570, 1740): r.ln(INK + (.13,), 5, (0, y), (W, y))
    r.ln(INK + (1,), 22, (985, 1390), (985, 860)); r.el(985, 830, 50); r.f(rgb("#fff0b0"), 7); r.glow(985, 830, 620, .75); r.glow(460, 1240, 560, .35)


def cafe(r):
    r.pattern("star"); c = r.c; r.rr(90, 440, 400, 460, 16); r.f(r.m("#c98a63"), 8); r.rr(116, 466, 348, 408, 8); r.f(r.m("#3d5a55"))
    for i in range(6): r.ln((1, 1, 1, .85), 8, (160, 560 + i * 48), (160 + [180, 130, 210, 150, 190, 120][i], 560 + i * 48)); r.el(420, 560 + i * 48, 7); r.f(rgb("#ffd23f"))
    for j in range(2):
        y = 650 + j * 230; r.rr(580, y, 450, 24, 8); r.f(r.m("#a8694f"), 6)
        for i in range(5):
            x = 612 + i * 84; r.rr(x, y - 78, 58, 76, 14); r.f(r.m(COL[(i + j * 2) % 6]), 6)
    r.floor("#b98a70", "#dcb596", True); r.rr(-30, 1010, W + 60, 300, 20); r.f(r.m("#e0a978"), 8); r.rr(-30, 980, W + 60, 52, 16); r.f(r.m("#fff3e0"), 8)
    r.rr(120, 860, 200, 122, 18); r.f(r.m("#ff9f9b"), 7); r.rr(150, 890, 80, 50, 8); r.f(r.m("#fffaf3"), 5)
    for x in (250, 540, 830): r.ln(INK + (1,), 7, (x, 0), (x, 236)); r.pl((x - 34, 236), (x + 34, 236), (x + 76, 320), (x - 76, 320)); r.f(r.m("#ff6f7d"), 7); r.el(x, 326, 26); r.f(rgb("#fff0b0"), 5); r.glow(x, 330, 460, .30)


def fg(name):
    r = R(0); c = r.c
    if name == "counter":
        r.rr(-30, 1455, W + 60, 600, 0); r.f(r.g(0, 1455, 0, H, rgb("#fff0dd"), rgb("#e6c6a4")), 8)
        for x in (270, 540, 810): r.ln(INK + (.8,), 7, (x, 1480), (x, H))
        for x in (225, 495, 765): r.el(x + 13, 1573, 14); r.f(rgb("#c98a63"), 5)
        r.rr(-30, 1390, W + 60, 74, 18); r.f(r.g(0, 1390, 0, 1464, rgb("#f3cf9d"), rgb("#d6a26c")), 8); r.rr(20, 1402, W - 40, 12, 6); r.f((1, 1, 1, .4)); c.rectangle(0, 1468, W, 18); r.f(INK + (.16,))
    elif name == "blanket":
        c.move_to(-30, 1420); c.curve_to(200, 1360, 380, 1400, 540, 1384); c.curve_to(760, 1364, 900, 1410, W + 30, 1386); c.line_to(W + 30, H + 40); c.line_to(-30, H + 40); c.close_path(); r.f(r.g(0, 1380, 0, H, rgb("#ffc2d2"), rgb("#f08fae")), 9)
        for i in range(24): x, y = 60 + (i * 197) % 1000, 1500 + (i * 89) % 400; r.el(x, y, 16); r.f((1, 1, 1, .5))
        r.ln((1, 1, 1, .55), 16, (0, 1450), (540, 1424), (W, 1430))
    elif name == "sofa":
        r.rr(-30, 1400, W + 60, 700, 60); r.f(r.g(0, 1400, 0, H, rgb("#a3cdf0"), rgb("#6d9fd2")), 9); r.rr(30, 1420, W - 60, 22, 11); r.f((1, 1, 1, .38)); r.ln(INK + (.35,), 8, (540, 1480), (540, H))
    else:
        r.rr(-30, 1400, W + 60, 60, 14); r.f(r.g(0, 1400, 0, 1460, rgb("#e8b98a"), rgb("#c98f5f")), 8); r.rr(-30, 1456, W + 60, 600, 0); r.f(r.g(0, 1456, 0, H, rgb("#d9a273"), rgb("#b57a50")), 8); r.rr(20, 1410, W - 40, 11, 5); r.f((1, 1, 1, .4))
    r.save("fg_" + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for fn in (bedroom, kitchen, living, office, bathroom, park, street, cafe):
        for n, tag in ((0, "day"), (1, "night")): r = R(n); fn(r); r.vig(); r.save(f"{fn.__name__}_{tag}")
    for k in ("counter", "blanket", "sofa", "desk"): fg(k)
