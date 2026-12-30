"""Kat 3.0, January swap batch 2 (Jan 8-14, 2027). Test: python3 build_k3_jan8.py --novoice [slug ...]"""
from kat3_lib import *
import random

random.seed(7)
COL = ["#ff8fab", "#9ec5ff", "#ffd23f", "#b9a2ec", "#7fd6b0", "#ff9f6b"]


def P(kind, x, y, s=1.0, **kw):
    f = lambda v: v if isinstance(v, list) else [[0, v]]
    if "rot" in kw: kw["rot"] = f(kw["rot"])
    return dict(kind=kind, x=f(x), y=f(y), s=f(s), **kw)


def cut(R, state, d=.5, sfx="pop", **kw):
    """One fast gag cut."""
    a = kw.pop("actors", None) or [kat(state)]
    return dict(R, dur_min=d, pre=0, post=0, cam=kw.pop("cam", cam(1.0, 1.05, dur=1)), actors=a, sfx=[(0, sfx, .4)], **kw)


def boom(R, line, state, who="kat", **kw):
    """The big reaction."""
    a = kw.pop("actors", None) or [kat(state)]
    return dict(R, cam=kw.pop("cam", crash()), pre=.15, post=.25, lines=[(who, line)], actors=a, sfx=[(0, kw.pop("snd", "sting"), .3)], **kw)


def end(R, state, text, d=1.5, sfx="ding", y=560, size=100, **kw):
    a = kw.pop("actors", None) or [kat(state)]
    return dict(R, dur_min=d, actors=a, cam=kw.pop("cam", cam(1.0, 1.06, dur=2)), stickers=[(text, .1, 9, 540, y, "#ffffff", size, -4)], sfx=[(.1, sfx, .35)], **kw)


# 1 ------------------------------------------------------------ cat 5am
R = dict(set="kitchen", bg="#cad8f3", fg="counter", night=True)
ck = lambda t: P("clock", 540, 530, .8, text=t)
off = lambda k, y, s=1.0: P(k, [[0, 820], [.12, 820], [.35, 1010]], [[0, y], [.35, y], [.6, 2050]], s)
kc = lambda **s: [kat(K(**s), x=470, y=1470)]
build("cat_5am", ("POV:", "your cat at", "5AM"), [
    opening(K(eyes="open", mouth="w", blush="big"), "[whispers] are you awake?", set="kitchen", bg="#cad8f3", night=True),
    *[cut(R, 0, .6, "boing", actors=kc(eyes=e, mouth="smirk" if i % 2 else "w"), props=[ck(f"5:0{i}"), off(k, y, s)]) for i, (k, y, s, e) in enumerate([
        ("phone", 1320, 1.0, "open"), ("cookie", 1375, 1.2, "flat"), ("plate", 1430, 1.0, "open"), ("jar", 1445, .9, "flat")])],
    boom(R, "[shouting] breakfast is LATE!", 0, actors=[kat(K(eyes="squeeze", mouth="open", shake=.8), y=1470)], cam=crash(y=1130)),
    end(dict(R, night=False), 0, "goodnight", d=1.8, sfx="purr", y=790, props=[ck("7:00")], actors=[kat([[0, K(pose="loaf", eyes="closed", mouth="w", blush="big", extras=["zzz"])], [1.4, K(pose="loaf", eyes="open", mouth="w", blush="big")]], y=1470)]),
])

# 2 ------------------------------------------------------------ nothing to wear
R = dict(set="bedroom", bg="#f9d9e6")
B = dict(bowtie="#ff8fab")
cp = [(130, 1700), (950, 1700), (340, 1790), (740, 1790), (540, 1840), (90, 1540), (990, 1540), (250, 1660), (830, 1660), (540, 1740), (140, 1400), (940, 1400), (400, 1680), (680, 1680), (70, 1270), (1010, 1270), (230, 1500), (850, 1500), (400, 1590), (680, 1590)]
KN = ["tee", "dress", "shirt"]
CL = [P(KN[i % 3], x, y + (90 if i % 3 == 2 else 0), 1.0 if i % 3 == 2 else 1.6, color=COL[(i * 5 + i // 6) % 6], rot=random.uniform(-.4, .4)) for i, (x, y) in enumerate(cp)]
wear = lambda n: [CL[i] for i in sorted(range(n), key=lambda i: cp[i][1])]
build("nothing_to_wear", ("tag the friend", "who has nothing to", "WEAR"), [
    opening(K(eyes="cry", mouth="open", **B), "[crying] i have NOTHING!", **R),
    *[cut(R, K(**s, **B), .47, props=wear(n)) for n, s in [(2, dict(eyes="flat", mouth="w", look=-1)), (5, dict(eyes="open", mouth="sad", look=1)), (9, dict(eyes="teary", mouth="wobble", look=-1)), (14, dict(eyes="squeeze", mouth="sad")), (20, dict(eyes="teary", mouth="wobble"))]],
    boom(R, "[gasps] wait... this is cute!", K(eyes="open", mouth="o", blush="big", extras=["sparkles"], **B), props=wear(20), cam=crash(z=1.3)),
    end(R, K(eyes="happy", mouth="open", blush="big", bounce=.7, extras=["sparkles"], **B), "same outfit. again.", d=1.8, sfx="tada", size=92, props_back=[dict(c, y=[[0, c["y"][0][1] - 230]]) for c in wear(20)]),
])

# 3 ------------------------------------------------------------ mom video call
R = dict(set="living", bg="#ffe3bf")
lab = lambda a, b="", c="#ffffff": [(a, 0, 9, 540, 570, c, 110, -3)]
build("mom_video_call", ("POV:", "your mom on a", "VIDEO CALL"), [
    opening(K(eyes="happy", mouth="open", blush="big", bounce=.5), "[excited] hi baby! can you see me?", **R),
    cut(R, 0, .65, "ding", actors=[kat(K(eyes="open", mouth="w"), y=[[0, 2370], [.6, 2310]])], stickers=lab("mom")),
    cut(R, 0, .65, actors=[kat(K(eyes="open", mouth="o"), size=1080)], cam=cam(4.2, 4.6, 435, 1200, dur=1)),
    cut(R, 0, .65, actors=[kat(K(eyes="open", mouth="w"), y=3400)], stickers=lab("mom?")),
    cut(R, 0, .65, actors=[kat(K(eyes="open", mouth="w"), x=850, y=[[0, 2370], [.6, 2290]])], stickers=lab("4 minutes later", c="#ffd23f")),
    boom(R, "[shouting] is this thing ON?!", 0, actors=[kat(K(eyes="open", mouth="open", look=.6, shake=.5), size=1300, y=1700)], cam=crash(z=1.35)),
    dict(R, dur_min=1.7, actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", hold="heart", extras=["hearts"])], [.8, K(eyes="open", mouth="o", hold="heart")]])], cam=cam(1.0, 1.06, dur=2), stickers=[("call ended", .8, 9, 540, 570, "#ff6b6b", 130, -4)], sfx=[(.1, "pop", .3), (.8, "boing", .4)]),
])

# 4 ------------------------------------------------------------ tiny spider
R = dict(set="bathroom", bg="#d5e9cf")
sp = lambda x=540, y=1760, s=.13: P("zzz_cloud", x, y, s, color="#8d8d99")
build("tiny_spider", ("tag the one", "who's scared of", "SPIDERS"), [
    opening(K(eyes="open", mouth="o", shake=.7, extras=["sweat"]), "[gasps] nobody MOVE.", **R),
    cut(R, 0, .6, "gulp", actors=[kat(K(eyes="open", mouth="wobble", look=1), x=330, size=900)], props=[sp(870, 1700)], cam=cam(1.0, 1.35, 800, 1650, dur=.6)),
    cut(R, 0, .55, "boing", actors=[kat(K(eyes="squeeze", mouth="open", shake=.8, extras=["sweat_big"]), x=[[0, 480], [.25, 260]], y=[[0, 1600], [.12, 1400], [.25, 1620]], size=900)], props=[sp(870, 1700)]),
    cut(R, 0, .6, "boing", actors=[kat(K(eyes="open", mouth="o", shake=.5), y=2000)], props=[sp(870, 1700)]),
    cut(R, 0, .65, "gulp", actors=[kat(K(eyes="open", mouth="wobble", look=1, shake=.6, extras=["sweat"]), x=[[0, 340], [.6, 460]], size=1000)], props=[sp(870, 1700)]),
    boom(R, "[shouting] it LOOKED at me!", K(eyes="cry", mouth="open", shake=.9, extras=["sweat_big"])),
    dict(R, dur_min=.95, pre=0, actors=[kat(K(eyes="open", mouth="w"), y=3400)], props=[sp(x, y, [[0, .2], [.2, z]]) for x, y, z in ((400, 1230, .9), (690, 1220, .85), (450, 1140, .8), (630, 1130, .8), (540, 1200, 1.1))], cam=cam(1.0, 1.05, dur=1), stickers=[("it was fluff", .1, 9, 540, 700, "#ffffff", 125, -4)], sfx=[(0, "pop", .4)]),
    end(R, K(eyes="closed", mouth="smirk", blush="big"), "i knew that", d=1.3, props=[sp(870, 1700, .3)]),
])

# 5 ------------------------------------------------------------ no instructions
R = dict(set="living", bg="#fff0b8")
D = dict(bowtie="#4c8bf5")
dk = lambda x=350, **s: [kat(K(**s, **D), x=x, size=930)]
def boxes(n, lean=0.0): return [P("box", 800 + lean * i * i * 14, 1700 - i * 192, .92, rot=[[0, lean * i * .05], [.25, -lean * i * .04], [.5, lean * i * .06]]) for i in range(n)]
left = lambda n, c: [(f"parts left: {n}", 0, 9, 540, 570, c, 105, -3)]
build("no_instructions", ("tag the dad", "who never reads the", "INSTRUCTIONS"), [
    opening(K(eyes="closed", mouth="smirk", **D), "[softly] i don't need those.", **R),
    cut(R, 0, .65, "whoosh", actors=dk(eyes="happy", mouth="smirk", look=1), props=[P("pillow", [[0, 560], [.55, 1200]], [[0, 1450], [.3, 1050], [.55, 1000]], .8, color="#fffdf5", rot=[[0, 0], [.55, 5]])]),
    cut(R, 0, .5, actors=dk(eyes="open", mouth="w", look=1), props=boxes(1)),
    cut(R, 0, .5, actors=dk(eyes="happy", mouth="smirk", look=1), props=boxes(3, .3), stickers=left(3, "#ffffff")),
    cut(R, 0, .7, "boing", actors=dk(eyes="open", mouth="wobble", look=1, extras=["sweat"]), props=boxes(4, 1), stickers=left(27, "#ff6b6b")),
    boom(R, "[nervous laugh] those are EXTRA parts!", 0, actors=dk(x=380, eyes="open", mouth="open", extras=["sweat_big"]), props=boxes(4, 1), cam=crash(x=560, y=1230, z=1.12)),
    end(R, 0, "good as new", d=1.7, sfx="whoosh", actors=dk(x=[[0, 350], [.4, 350], [.6, 450]], eyes="closed", mouth="smirk", blush="big"),
        props=[P("box", 860, [[0, 1300], [.2, 1600]], .8, rot=.4), P("box", 700, [[0, 1100], [.25, 1790]], .9, rot=-.25), P("box", 910, [[0, 1000], [.3, 1830]], .8, rot=.15)]),
])

# 6 ------------------------------------------------------------ says what
R = dict(set="cafe", bg="#e4d5f6")
hr = lambda **s: kat(K(**s), x=310, y=1620, size=950)
hm = lambda **s: bf(K(**s), x=800, y=1600, size=1000)
build("says_what", ("tag the one", "who heard you but says", "WHAT?"), [
    opening(K(eyes="open", mouth="o"), "what?", **R),
    dict(R, pre=.1, post=.1, dur_min=1.0, cam=cam(1.0, 1.05, dur=2), lines=[("bf", "want some fries?")], actors=[hr(eyes="flat", mouth="w"), hm(eyes="open", mouth="w", look=-1)], sfx=[(0, "pop", .35)]),
    cut(R, 0, .55, actors=[hr(eyes="open", mouth="w", extras=["dots"]), hm(eyes="open", mouth="w", look=-1)], cam=cam(1.2, 1.3, 330, 1250, dur=1)),
    cut(R, 0, .55, actors=[hr(eyes="open", mouth="w", extras=["dots"])], cam=cam(1.7, 1.85, 320, 1250, dur=1)),
    cut(R, 0, .55, "gulp", actors=[hr(eyes="flat", mouth="w"), hm(eyes="open", mouth="o", look=-1, bounce=.5)]),
    boom(R, "[excited] YES! extra large!", K(eyes="happy", mouth="open", blush="big", bounce=1, extras=["sparkles"]), snd="ding"),
    end(R, K(eyes="open", mouth="o", blush="big"), "what?", d=1.6, sfx="crunch", size=150, props=[P("fries", 540, 1850, 1.7, n=[[0, 7], [.6, 6], [.7, 5], [1.2, 4]]), P("crumbs", 540, 1870)]),
])

# 7 ------------------------------------------------------------ office freezing
R = dict(set="office", bg="#c9ece4")
th = lambda t: P("clock", 540, 560, .8, text=t)
SH = [P("shirt", 540, 1800, 1.75, color="#9ec5ff"), P("shirt", 540, 1830, 1.95, color="#ff8fab")]
PW = [P("pillow", x, y, 1.25, color=COL[i % 6], rot=r) for i, (x, y, r) in enumerate([(540, 1700, 0), (200, 1720, .2), (880, 1720, -.2), (130, 1540, -.3), (950, 1540, .3), (330, 1590, .1), (750, 1590, -.1), (540, 1560, 0), (90, 1360, .2), (990, 1360, -.2)])]
build("office_freezing", ("tag the coworker", "who's always", "FREEZING"), [
    opening(K(eyes="teary", mouth="wobble", shake=.7, bowtie="#ff8fab"), "[whispers] is a window open?", **R),
    cut(R, K(eyes="open", mouth="wobble", shake=.5, bowtie="#ff8fab"), .55, props=[th("21°")]),
    cut(R, K(eyes="flat", mouth="wobble", look=1, shake=.6), .55, props=[th("23°")] + SH),
    cut(R, K(eyes="teary", mouth="wobble", look=-1, shake=.6), .55, props=[th("26°")] + SH + PW[:1]),
    cut(R, K(eyes="open", mouth="w", shake=.7), .7, props=[th("30°")] + PW),
    boom(R, "[crying] i can't feel my TAIL!", K(eyes="cry", mouth="open", shake=.8), props=PW, cam=crash(z=1.3)),
    end(R, K(eyes="happy", mouth="w", blush="big", hold="mug"), "everyone else is melting", d=1.7, sfx="purr", size=70, y=780, props=[th("30°")]),
])

# 8 ------------------------------------------------------------ bigger half
R = dict(set="kitchen", bg="#ffe3bf", fg="counter")
bro = lambda **s: bf(K(**s), x=790, y=1480, size=1000)
sis = lambda **s: kat(K(**s), x=300, y=1480, size=950)
hc = lambda a, b: ([P("half_cookie", 300, 1395, a)] if a else [P("crumbs", 300, 1420)]) + ([P("half_cookie", 790, 1395, b)] if b else [P("crumbs", 790, 1420)])
build("bigger_half", ("tag the sibling", "who wants the", "BIGGER HALF"), [
    opening(K(eyes="open", mouth="o", look=.7), "[gasps] yours is BIGGER!", set="kitchen", bg="#ffe3bf"),
    cut(R, 0, .55, actors=[bro(eyes="open", mouth="w", look=-1), sis(eyes="flat", mouth="w", look=1)], props=hc(1.25, 1.6)),
    cut(R, 0, .47, "crunch", actors=[bro(eyes="open", mouth="o", look=-1), sis(eyes="happy", mouth="o", look=1)], props=hc(1.25, 1.0)),
    cut(R, 0, .47, "crunch", actors=[bro(eyes="flat", mouth="w", look=-1), sis(eyes="open", mouth="o", look=-1)], props=hc(.7, 1.0)),
    cut(R, 0, .47, "crunch", actors=[bro(eyes="flat", mouth="flat", look=-1), sis(eyes="happy", mouth="o", look=1)], props=hc(.7, .45)),
    dict(R, pre=.15, post=.1, dur_min=1.1, cam=cam(1.0, 1.06, dur=2), lines=[("bf", "[deadpan] there's none left.")], actors=[bro(eyes="flat", mouth="w", look=-1), sis(eyes="open", mouth="w", blush="big", look=1)], props=hc(0, 0), sfx=[(0, "crunch", .4)]),
    boom(R, "[softly] see? now it's fair.", 0, actors=[bro(eyes="flat", mouth="w", look=-1), sis(eyes="happy", mouth="w", blush="big")], props=hc(0, 0), cam=crash(x=380, y=1130, z=1.35, shake=((0, .4), (.4, 0)))),
    end(R, 0, "perfectly even", actors=[bro(eyes="flat", mouth="flat"), sis(eyes="happy", mouth="smirk", blush="big", extras=["sparkles"])], props=hc(0, 0)),
])

# 9 ------------------------------------------------------------ new cat bed
R = dict(set="living", bg="#cad8f3")
bed = lambda x=760, y=1700, s=1.5: [P("pillow", x, y, s, color="#b9a2ec"), P("pillow", x, y - 95 * s, s * .75, color="#ff8fab")]
build("new_cat_bed", ("POV:", "you bought your cat a", "NEW BED"), [
    opening(K(eyes="open", mouth="w"), "[softly] oh. how nice.", **R),
    cut(R, 0, .7, "tada", actors=[kat(K(eyes="flat", mouth="w", look=1, extras=["sparkles"]), x=300, size=850)], props=bed(), stickers=[("$89", 0, 9, 780, 1180, "#ffd23f", 150, 6)]),
    cut(R, 0, .65, actors=[kat(K(eyes="flat", mouth="w", look=-1), x=[[0, 760], [.65, 380]], size=850, walk=[[0, 1]])], props=bed(850, 1780, 1.2)),
    cut(R, 0, .6, actors=[kat(K(eyes="open", mouth="o", look=-1), x=650, size=900)], props=[P("box", 260, 1720, 1.3)]),
    cut(R, 0, .6, "boing", actors=[kat(K(eyes="happy", mouth="w", blush="big"), y=[[0, 1300], [.2, 1600]], size=900)], props=[P("box", 540, 1800, 1.9)]),
    boom(R, "[excited] i LOVE it!", 0, snd="tada", actors=[kat(K(eyes="happy", mouth="open", blush="big", bounce=.4, extras=["hearts"]), y=1600, size=900)], props=[P("box", 540, 1800, 1.9)], cam=crash(z=1.3)),
    end(R, 0, "the box was free", d=1.7, sfx="purr", actors=[kat(K(eyes="closed", mouth="w", blush="big", extras=["zzz"]), x=330, y=1590, size=800)], props=[P("box", 330, 1770, 1.65)] + bed(850, 1740, 1.15)),
])

# 10 ----------------------------------------------------------- cries at ads
R = dict(set="bedroom", bg="#e4d5f6", night=True)
ti = lambda n, c: [(f"tissues: {n}", 0, 9, 540, 570, c, 125, -3)]
build("cries_at_ads", ("tag the friend", "who cries at", "ADS"), [
    opening(K(eyes="teary", mouth="wobble", blush="big"), "[sniffles] it's so beautiful...", **R),
    cut(R, K(eyes="teary", mouth="w", hold="phone"), .6, "ding", stickers=ti(1, "#ffffff")),
    cut(R, 0, .6, actors=[kat(K(eyes="cry", mouth="wobble", hold="phone"), size=1160, y=1660)], stickers=ti(6, "#7fd6ff")),
    cut(R, 0, .75, actors=[kat(K(eyes="cry", mouth="open", shake=.5, hold="phone", extras=["rain"]), size=1240, y=1700)], stickers=ti(23, "#ffd23f")),
    boom(R, "[crying] it's about SOUP!", K(eyes="cry", mouth="open", shake=.7)),
    dict(R, dur_min=1.9, cam=cam(1.0, 1.08, dur=2), actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", hold="phone")], [.75, K(eyes="open", mouth="o", hold="phone")], [1.2, K(eyes="teary", mouth="wobble", hold="phone")]])], stickers=[("next ad", .75, 9, 540, 570, "#ffffff", 130, -4)], sfx=[(.75, "ding", .45)]),
])

# 11 ----------------------------------------------------------- mom we're leaving
R = dict(set="street", bg="#d5e9cf")
ck = lambda t: P("clock", 540, 560, .8, text=t)
bg_ = P("bag", 900, 1740, 1.2, gift=True, color="#ff8fab")
M = [("6:00", False, dict(eyes="happy", mouth="open")), ("6:40", False, dict(eyes="open", mouth="o", look=1)), ("7:30", False, dict(eyes="happy", mouth="open", look=-1)), ("8:20", True, dict(eyes="open", mouth="open", look=1)), ("9:15", True, dict(eyes="happy", mouth="o"))]
build("mom_were_leaving", ("POV:", "your mom says we're", "LEAVING"), [
    opening(K(eyes="happy", mouth="open", blush="big", bounce=.5), "[excited] okay, bye bye!", **R),
    *[cut(dict(R, night=n), 0, .5, actors=[kat(K(bounce=.6, **s), x=470)], props=[ck(t), bg_]) for t, n, s in M],
    boom(dict(R, night=True), "[gasps] oh! one more thing!", K(eyes="open", mouth="open", blush="big"), cam=crash(z=1.4, shake=((0, .5), (.4, 0)))),
    end(dict(R, night=True), 0, "we live here now", d=1.7, y=790, actors=[kat([[i * .2, K(eyes="happy", mouth=("open", "o")[i % 2], blush="big", bounce=.5)] for i in range(9)], x=470)], props=[ck("11:48"), bg_]),
])

# 12 ----------------------------------------------------------- cleans when angry
R = dict(set="bathroom", bg="#f9d9e6")
MS = [P("bag", 160, 1760, 1.3, gift=True, color="#7fd6b0"), P("shirt", 900, 1790, 1.1, color="#9ec5ff"), P("plate", 540, 1800, 1.1), P("shirt", 330, 1850, 1.0, color="#ffd23f")]
fly = lambda p: dict(p, x=[[0, p["x"][0][1]], [.1, p["x"][0][1]], [.35, 1400 if p["x"][0][1] >= 540 else -400]])
build("cleans_when_angry", ("tag the one", "who cleans when they're", "ANGRY"), [
    opening(K(eyes="flat", mouth="flat"), "i'm NOT mad.", **R),
    *[cut(R, K(eyes="flat", mouth="flat", look=(-1, 1)[i % 2], shake=.2 + .25 * i, extras=["sparkles"] if i > 1 else []), .5, "whoosh", props=MS[i + 1:] + [fly(MS[i])]) for i in range(4)],
    cut(R, 0, .6, "ding", actors=[kat(K(eyes="flat", mouth="flat", look=1, extras=["sparkles"]), x=420)], props=[P("cookie", 890, 1760, .3)]),
    boom(R, "[shouting] WHO left this crumb?!", K(eyes="squeeze", mouth="open", shake=1.0)),
    end(R, K(eyes="happy", mouth="w", blush="big", extras=["sparkles"]), "okay. i feel better.", d=1.7, size=92),
])

# 13 ----------------------------------------------------------- baby voice
R = dict(set="office", bg="#fff0b8", fg="desk")
O = dict(set="office", bg="#fff0b8")
build("baby_voice", ("tag the girlfriend", "with a secret", "BABY VOICE"), [
    opening(K(eyes="happy", mouth="w", blush="big", extras=["hearts"]), "[softly] who's my tiny meatball?", **O),
    cut(O, K(eyes="happy", mouth="open", blush="big", hold="phone", bounce=.6, extras=["hearts"]), .7),
    dict(O, pre=.15, post=.1, dur_min=1.2, cam=cam(1.0, 1.06, dur=2), lines=[("bf", "[whispers] babe, you're on speaker.")], actors=[bf(K(eyes="open", mouth="w", hold="phone", extras=["sweat"]), x=540, y=1620, size=1080)], sfx=[(0, "ding", .35)]),
    cut(O, K(eyes="open", mouth="w", blush="big", hold="phone", extras=["dots"]), .6, "gulp"),
    cut(O, 0, .55, "pop", actors=[kat(K(eyes="open", mouth="wobble", blush="big", extras=["sweat_big"]), size=1250, y=1700)]),
    boom(O, "[nervous laugh] good morning, TEAM!", K(eyes="open", mouth="open", blush="big", extras=["sweat_big"])),
    end(R, 0, "meatball, 9:02 am", d=1.7, size=95, actors=[kat(K(eyes="closed", mouth="smirk", blush="big"), x=440, y=1480)], props=[P("laptop", 850, 1435, .9, screen="#7fd6ff")]),
])

# 14 ----------------------------------------------------------- needs a nap
R = dict(set="park", bg="#c9ece4")
N = dict(R, night=True)
Z = dict(eyes="closed", mouth="w", extras=["zzz"])
build("needs_a_nap", ("send this to", "someone who needs a", "NAP"), [
    opening(K(eyes="flat", mouth="o", blush="big"), "[yawns] i'm not sleepy...", **R),
    cut(R, K(**Z), .6, "boing"),
    cut(R, K(hold="mug", **Z), .6, "boing"),
    cut(N, K(pose="loaf", **Z), .6, "boing"),
    cut(N, 0, .7, "purr", actors=[kat(K(pose="lie", **Z), y=1600)], props=[P("pillow", 540, 1690, 1.9, color="#ff8fab")]),
    boom(N, "[gasps] i'm AWAKE!", K(eyes="open", mouth="open", shake=.6), snd="sting"),
    dict(N, pre=.2, post=.4, dur_min=2.0, lines=[("kat", "[whispers] okay... you too.")], cam=cam(1.0, 1.08, dur=3), actors=[kat(K(pose="loaf", blush="big", **Z), y=1560)], props=[P("pillow", 540, 1690, 2.2, color="#ff8fab")], stickers=[("nap time", .2, 9, 540, 570, "#ffffff", 130, -4)], sfx=[(.1, "purr", .4)]),
])
