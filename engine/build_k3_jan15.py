"""Kat 3.0, Jan 15-18, 2027. Test: python3 build_k3_jan15.py --novoice [slug ...]"""
from kat3_lib import *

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


# 1 ------------------------------------------------------------ payday rich
R = dict(set="street", bg="#fff0b8")
BP = [(170, 1760), (910, 1760), (330, 1850), (750, 1850), (540, 1880), (90, 1600), (990, 1600), (200, 1460), (880, 1460), (70, 1320), (1010, 1320)]
BG = [P("gift" if i % 3 == 2 else "bag", x, y, 1.45 if i % 3 == 2 else 1.25, color=COL[i % 6], gift=True) for i, (x, y) in enumerate(BP)]
bags = lambda n: [BG[i] for i in sorted(range(n), key=lambda i: BP[i][1])]
usd = lambda t, c: [(t, 0, 9, 540, 570, c, 150, -3)]
build("payday_rich", ("tag the one", "who's only rich on", "PAYDAY"), [
    opening(K(eyes="happy", mouth="open", blush="big", bounce=.6, extras=["sparkles"]), "[excited] i'm RICH!", **R),
    *[cut(R, K(**s), .5, props=bags(n), stickers=usd(t, c)) for n, t, c, s in [
        (1, "$900", "#7ad67a", dict(eyes="happy", mouth="open", bounce=.5)), (3, "$540", "#ffffff", dict(eyes="happy", mouth="smirk", look=1)),
        (5, "$210", "#ffd23f", dict(eyes="open", mouth="open", look=-1, extras=["sparkles"])), (8, "$38", "#ff9f6b", dict(eyes="happy", mouth="open", bounce=.6)),
        (11, "$2", "#ff6b6b", dict(eyes="open", mouth="w"))]],
    boom(R, "[gasps] where did it GO?!", K(eyes="open", mouth="o", shake=.8, extras=["sweat_big"]), props=bags(11), cam=crash(z=1.3)),
    end(R, K(eyes="teary", mouth="wobble"), "see you in 2 weeks", d=1.7, size=95, props_back=bags(11), props=[P("fries", 540, 1800, 1.1, n=[[0, 1]])]),
])

# 2 ------------------------------------------------------------ hears cheese
R = dict(set="kitchen", bg="#cad8f3", fg="counter", night=True)
ch = [P("cheese", 330, 1440, 1.25)]
build("hears_cheese", ("POV:", "your cat hears", "CHEESE"), [
    opening([[0, K(eyes="closed", mouth="w", extras=["zzz"])], [.3, K(eyes="open", mouth="w")]], "[whispers] was that... cheese?", set="kitchen", bg="#cad8f3", night=True),
    cut(R, 0, .5, actors=[kat(K(eyes="open", mouth="w"), x=930, y=1960, size=950)], props=ch),
    cut(R, 0, .5, "boing", actors=[kat(K(eyes="open", mouth="w", look=-1), x=860, y=1700, size=950)], props=ch),
    cut(R, 0, .5, "boing", actors=[kat(K(eyes="open", mouth="w", look=-1), x=650, y=1480, size=950)], props=ch),
    cut(R, 0, .55, "boing", actors=[kat(K(eyes="open", mouth="w"), x=750, y=1740, size=1650)], props=ch),
    boom(R, "[shouting] i haven't eaten in YEARS!", 0, actors=[kat(K(eyes="cry", mouth="open", shake=.8), x=600, y=1470)], props=ch, cam=crash(y=1130, z=1.35)),
    end(R, 0, "what cheese?", d=1.7, sfx="crunch", size=130, actors=[kat(K(pose="loaf", eyes="open", mouth="w", look=1, blush="big"), x=600, y=1470)], props=[P("crumbs", 330, 1425)]),
])

# 3 ------------------------------------------------------------ mom wrong name
R = dict(set="living", bg="#ffe3bf")
build("mom_wrong_name", ("POV:", "your mom forgot your", "NAME"), [
    opening(K(eyes="open", mouth="open", shake=.3), "[shouting] Anna! Max! no... Ben!", **R),
    *[cut(R, K(**s), .45, stickers=[(t, 0, 9, 540, 570, c, z, -3)]) for t, c, z, s in [
        ("your sister", "#ff9fb5", 120, dict(eyes="happy", mouth="open")), ("your cousin", "#7fd6ff", 120, dict(eyes="open", mouth="wobble", look=1)),
        ("your aunt", "#ffd23f", 120, dict(eyes="squeeze", mouth="sad", shake=.4)), ("the dog", "#ffffff", 130, dict(eyes="open", mouth="o", look=-1)),
        ("the neighbor's dog", "#ff9f6b", 95, dict(eyes="flat", mouth="wobble", extras=["sweat_big"]))]],
    boom(R, "[sighs] YOU! whoever you are!", K(eyes="squeeze", mouth="open", shake=.7)),
    dict(R, pre=.2, post=.5, dur_min=2.0, lines=[("kat", "[softly] dinner's ready, Max.")], cam=cam(1.0, 1.06, dur=2), actors=[kat(K(eyes="happy", mouth="w", blush="big", hold="heart", extras=["hearts"]))],
         stickers=[("max is the dog", 1.0, 9, 540, 570, "#ffffff", 115, -4)], sfx=[(1.0, "ding", .4)]),
])

# 4 ------------------------------------------------------------ can't whisper
R = dict(set="cafe", bg="#e4d5f6")
def table(k): return [P("plate", [[i * .06, 540 + (-1) ** i * k] for i in range(12)], 1850, 1.3), P("cookie", [[i * .06, 540 - (-1) ** i * k] for i in range(12)], [[i * .06, 1795 - (i % 2) * k * 2] for i in range(12)], 1.2)]
build("cant_whisper", ("tag the friend", "who can't", "WHISPER"), [
    opening(K(eyes="open", mouth="o", look=1), "[whispers] okay, don't look, but...", **R),
    *[cut(R, 0, .5, actors=[kat(K(eyes=e, mouth=m, shake=i * .3), size=z, y=y)], props=table(3 + i * 9), stickers=[(f"volume {v}", 0, 9, 540, 570, c, 110 + i * 14, -3)]) for i, (v, e, m, z, y, c) in enumerate([
        (1, "open", "w", 900, 1620, "#ffffff"), (20, "open", "o", 1000, 1660, "#7fd6ff"), (60, "happy", "open", 1120, 1710, "#ffd23f"), (100, "squeeze", "open", 1240, 1760, "#ff6b6b")])],
    boom(R, "[shouting] he's RIGHT THERE!", K(eyes="squeeze", mouth="open", shake=1.1), cam=crash(z=1.5)),
    end(R, 0, "everyone heard", d=1.8, sfx="gulp", size=120, actors=[bf(K(eyes="open", mouth="flat", look=-1), x=[[0, 1300], [.3, 900]], y=1600, size=900), kat(K(eyes="open", mouth="w", blush="big", hold="mug", extras=["sweat_big"]), x=360, size=980)]),
])

# 5 ------------------------------------------------------------ dad lights
R = dict(set="bedroom", bg="#d5e9cf")
N = dict(R, night=True)
D = dict(bowtie="#4c8bf5")
build("dad_lights", ("tag the dad", "who turns off every", "LIGHT"), [
    opening(K(eyes="flat", mouth="w", **D), "[sighs] who left this on?", **R),
    *[cut(N if i % 2 == 0 else R, K(shake=.15 * i, look=(-1, 1)[i % 2], **s, **D), .5, stickers=[("click", 0, 9, x, y, "#ffd23f" if i % 2 else "#ffffff", 130, r)]) for i, (x, y, r, s) in enumerate([
        (270, 600, -8, dict(eyes="flat", mouth="smirk")), (800, 640, 8, dict(eyes="open", mouth="o")), (300, 700, 6, dict(eyes="flat", mouth="flat")), (790, 590, -6, dict(eyes="open", mouth="wobble")), (540, 570, 4, dict(eyes="squeeze", mouth="sad"))])],
    boom(R, "[shouting] we don't own the power company!", K(eyes="squeeze", mouth="open", shake=.9, **D)),
    end(N, 0, "saved: 2 cents", d=1.9, sfx="pop", size=115, actors=[kat([[0, K(eyes="closed", mouth="smirk", **D)], [.75, K(eyes="squeeze", mouth="o", shake=1.2, **D)], [1.3, K(eyes="flat", mouth="w", **D)]], x=[[0, 420], [.75, 760], [.9, 690]], size=980, walk=[[0, 1], [.74, 1], [.75, 0]])],
        cam=dict(cam(1.0, 1.04, dur=2), shake=[[0, 0], [.74, 0], [.76, 1.3], [1.2, 0]])),
])

# 6 ------------------------------------------------------------ picks a movie
R = dict(set="living", bg="#f9d9e6", fg="sofa", night=True)
hm = lambda **s: bf(K(**s), x=790, y=1500, size=950)
hr = lambda **s: kat(K(**s), x=310, y=1500, size=930)
mv = lambda t, n: [P("clock", 540, 540, .75, text=t), P("fries", 550, 1690, 1.15, n=[[0, n]])]
build("picks_a_movie", ("tag the one", "who picks a movie for", "2 HOURS"), [
    opening(K(eyes="flat", mouth="w", look=1), "[softly] hmm... not this one.", set="living", bg="#f9d9e6", night=True),
    *[cut(R, 0, .55, actors=[hm(**b), hr(eyes=e, mouth="w", look=l)], props=mv(t, n)) for t, n, e, l, b in [
        ("8:00", 8, "open", 0, dict(eyes="happy", mouth="smirk")), ("8:40", 5, "flat", 0, dict(eyes="open", mouth="w", look=-1)),
        ("9:20", 2, "open", 0, dict(eyes="flat", mouth="flat")), ("10:00", 0, "flat", 0, dict(eyes="closed", mouth="w", extras=["zzz"]))]],
    boom(R, "[excited] found it!", 0, snd="tada", actors=[kat(K(eyes="happy", mouth="open", blush="big", bounce=.8, extras=["sparkles"]), y=1500)], cam=crash(y=1150, z=1.35)),
    dict(R, pre=.25, post=.4, dur_min=2.0, lines=[("kat", "[whispers] we've seen it 12 times.")], cam=cam(1.0, 1.06, dur=3), actors=[hm(eyes="closed", mouth="w", extras=["zzz"]), hr(eyes="happy", mouth="w", blush="big", extras=["hearts"])],
         stickers=[("movie night", .1, 9, 540, 570, "#ffffff", 125, -4)], sfx=[(.1, "purr", .4)]),
])

# 7 ------------------------------------------------------------ before coffee
R = dict(set="office", bg="#c9ece4", fg="desk")
O = dict(set="office", bg="#c9ece4")
kc = lambda **s: [kat(K(**s), x=440, y=1480, size=1000)]
build("before_coffee", ("tag the coworker", "who can't talk before", "COFFEE"), [
    opening(K(eyes="flat", mouth="flat"), "[sighs] not yet.", **O),
    cut(R, 0, .55, "ding", actors=kc(eyes="flat", mouth="flat"), props=[P("phone", [[i * .05, 870 + (-1) ** i * 9] for i in range(12)], 1370, 1.0)], stickers=[("ring ring", 0, 9, 540, 570, "#7fd6ff", 125, 5)]),
    cut(R, 0, .55, actors=kc(eyes="flat", mouth="flat", look=1), props=[P("laptop", 860, 1435, .85, screen="#7fd6ff")], stickers=[("47 emails", 0, 9, 540, 570, "#ffffff", 125, -4)]),
    cut(O, K(eyes="closed", mouth="o", hold="mug"), .6, "gulp", stickers=[("sip 1", 0, 9, 540, 570, "#ffffff", 130, 4)]),
    cut(O, K(eyes="open", mouth="w", hold="mug", blush="big", extras=["sparkles"]), .6, "gulp", stickers=[("sip 2", 0, 9, 540, 570, "#ffd23f", 145, -4)]),
    boom(O, "[excited] GOOD MORNING!", K(eyes="happy", mouth="open", blush="big", bounce=1, hold="mug", extras=["sparkles"]), snd="tada", cam=crash(z=1.35)),
    end(O, 0, "cup empty", d=1.6, sfx="boing", size=130, y=570, actors=[kat(K(eyes="flat", mouth="flat"), y=1740, size=1540)]),
])
