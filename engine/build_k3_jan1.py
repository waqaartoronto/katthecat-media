"""Kat 3.0, January swap batch 1 (Jan 1-7, 2027). Test: python3 build_k3_jan1.py --novoice [slug ...]"""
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


# 1 ------------------------------------------------------------ my year
R = dict(set="street", bg="#e4d5f6", night=True)
ck = lambda t: P("clock", 540, 500, .8, text=t)
build("my_year", ("tag the one", "who says this is", "MY YEAR"), [
    opening(K(eyes="happy", mouth="open", bowtie="#ff8fab", blush="big", bounce=.8, extras=["sparkles"]), "[excited] this is MY year!", **R),
    cut(R, K(eyes="happy", mouth="open", bowtie="#ff8fab", bounce=1.2, extras=["sparkles"]), .55, props=[ck("12:00")]),
    cut(R, K(eyes="open", mouth="o", look=1, bowtie="#ff8fab"), .6, "boing", props=[ck("12:01"), P("phone", 890, [[0, 900], [.25, 1620]], 1.1)]),
    cut(R, K(eyes="open", mouth="wobble", look=-1, bowtie="#ff8fab"), .6, "crunch", props=[ck("12:02"), P("half_cookie", 190, 1570, 1.5), P("crumbs", 210, 1690)]),
    cut(R, K(eyes="teary", mouth="wobble", ears=-1, extras=["rain"]), .7, "whoosh", props=[ck("12:03")]),
    boom(R, "[crying] it's been THREE minutes!", K(eyes="cry", mouth="open", ears=-1, shake=.6, extras=["sweat_big"])),
    end(R, K(eyes="happy", mouth="open", bowtie="#ff8fab", blush="big", bounce=.8, extras=["sparkles"]), "ok 2028 is my year"),
])

# 2 ------------------------------------------------------------ cat diet
R = dict(set="kitchen", bg="#d5e9cf", fg="counter")
c = lambda **k: [kat(K(**k), y=1470)]
build("cat_diet", ("POV:", "your cat when you start a", "DIET"), [
    opening(K(eyes="open", mouth="o", ears=-.4), "[gasps] what do you mean, WE?", set="kitchen", bg="#d5e9cf"),
    cut(R, 0, .55, actors=c(eyes="happy", mouth="w"), props=[P("cookie_tray", 540, 1425, 1.05)]),
    cut(R, 0, .5, actors=c(eyes="open", mouth="o"), props=[P("plate", 540, 1430, 1.3), P("cookie", 540, 1385, 1.2)]),
    cut(R, 0, .5, actors=c(eyes="open", mouth="wobble", ears=-.5), props=[P("plate", 540, 1430, 1.3), P("half_cookie", 540, 1385, 1.2)]),
    cut(R, 0, .7, actors=c(eyes="teary", mouth="wobble", ears=-1), props=[P("plate", 540, 1430, 1.3), P("crumbs", 540, 1422)]),
    boom(R, "[crying] but i was BORN round!", 0, actors=c(eyes="cry", mouth="open", ears=-1, shake=.6), props=[P("plate", 540, 1430, 1.3), P("crumbs", 540, 1422)], cam=crash(y=1130)),
    end(R, 0, "your diet. not mine.", sfx="purr", actors=[kat(K(eyes="happy", mouth="w", blush="big", extras=["hearts"]), y=1470)], props=[P("jar", 540, 1445, .9)]),
])

# 3 ------------------------------------------------------------ plans cancelled
R = dict(set="bedroom", bg="#cad8f3")
B = dict(R, fg="blanket")
build("plans_cancelled", ("tag the friend", "who's happy when plans get", "CANCELLED"), [
    opening(K(eyes="teary", mouth="sad", ears=-1, bowtie="#ff8fab"), "[sniffles] oh nooo... so sad...", **R),
    cut(R, K(eyes="teary", mouth="sad", ears=-1, look=1, bowtie="#ff8fab", hold="phone"), .75, "ding", stickers=[("can't make it tonight", 0, 9, 540, 570, "#9ec5ff", 88, -3)]),
    cut(R, K(eyes="open", mouth="smirk", look=1), .5, "whoosh"),
    cut(B, 0, .5, actors=[kat(K(eyes="open", mouth="smirk"), y=1500)]),
    cut(B, 0, .55, actors=[kat(K(eyes="happy", mouth="open", bounce=.8), y=1500)], props=[P("chips", 880, [[0, 1000], [.2, 1560]], 1.0)]),
    boom(B, "[shouting] FREEDOM!", 0, snd="tada", actors=[kat(K(eyes="happy", mouth="open", blush="big", bounce=1.3, extras=["sparkles"]), y=1500)], props=[P("chips", 880, 1560)], cam=crash(y=1130, z=1.3)),
    end(B, 0, "maybe next year", d=1.7, actors=[kat(K(eyes="closed", mouth="w", blush="big", extras=["hearts"]), y=1500)], props=[P("chips", 880, 1560)]),
])

# 4 ------------------------------------------------------------ good gift bag
R = dict(set="living", bg="#ffe3bf")
pos = [(130, 1500), (950, 1500), (300, 1760), (780, 1760), (90, 1700), (990, 1700), (540, 1800), (170, 1330), (920, 1330), (420, 1790),
       (660, 1790), (60, 1540), (1020, 1540), (110, 1180), (980, 1180), (230, 1640), (850, 1640), (60, 1370), (1030, 1370), (540, 1850)]
pos_ = sorted(range(20), key=lambda i: pos[i][1])
BG = [P("bag", *pos[i], 1.05, gift=True, color=COL[(i * 5 + i // 6) % 6]) for i in range(20)]
bags = lambda n: [BG[i] for i in pos_ if i < n]
G = [(3, dict(eyes="open", mouth="o", look=-1)), (6, dict(eyes="open", mouth="smirk", look=1)), (10, dict(eyes="happy", mouth="w")), (15, dict(eyes="open", mouth="smirk", look=-1)), (20, dict(eyes="happy", mouth="open", extras=["sparkles"]))]
build("good_gift_bag", ("POV:", "your mom sees a good", "GIFT BAG"), [
    opening(K(eyes="open", mouth="o", shake=.4, extras=["sweat"]), "[gasps] don't RIP it!", **R),
    *[cut(dict(R, night=i > 2), K(**s), .45, props=bags(n)) for i, (n, s) in enumerate(G)],
    boom(dict(R, night=True), "[softly] this one is from 2009...", K(eyes="teary", mouth="w", blush="big", extras=["hearts"]), snd="ding", props=bags(20), cam=crash(z=1.35, shake=((0, .5), (.4, 0)))),
    end(dict(R, night=True), K(eyes="happy", mouth="w", blush="big", extras=["sparkles"]), "we can reuse it", props=bags(20) + [P("bag", 540, 1730, 1.4, gift=True, color="#ff8fab")]),
])

# 5 ------------------------------------------------------------ thermostat
R = dict(set="kitchen", bg="#fff0b8")
th = lambda t: P("clock", 540, 580, .85, text=t)
D = dict(bowtie="#4c8bf5")
build("thermostat", ("tag the dad", "who guards the", "THERMOSTAT"), [
    opening(K(eyes="open", mouth="o", look=.8, shake=.5, **D), "[gasps] who touched it?!", **R),
    cut(R, K(eyes="flat", mouth="w", look=-1, **D), .6, "ding", props=[th("19°")]),
    cut(R, K(eyes="open", mouth="o", look=1, **D), .6, "ding", actors=[kat(K(eyes="open", mouth="o", look=1, **D), size=1130, y=1650)], props=[th("20°")]),
    cut(R, 0, .7, "ding", actors=[kat(K(eyes="open", mouth="wobble", shake=.5, extras=["sweat_big"], **D), size=1180, y=1680)], props=[th("23°")]),
    boom(R, "[shouting] put on a SWEATER!", K(eyes="squeeze", mouth="open", shake=.6, **D)),
    end(R, K(eyes="flat", mouth="wobble", shake=.7, **D), "back to 19. forever.", d=1.7, sfx="boing", y=1700, size=90, props=[th("19°")]),
])

# 6 ------------------------------------------------------------ too many pillows
R = dict(set="bedroom", bg="#f9d9e6", night=True)
pp = [(860, 1740), (620, 1760), (980, 1640), (740, 1640), (560, 1660), (900, 1550), (690, 1540), (1010, 1450), (800, 1445), (610, 1440), (930, 1350), (740, 1345)]
PL = [P("pillow", x, y, 1.0, color=COL[i % 6], rot=random.uniform(-.25, .25)) for i, (x, y) in enumerate(pp)]
him = lambda x, **s: bf(K(**s), x=x, y=1580, size=980)
her = lambda **s: kat(K(**s), x=310, y=1620, size=920)
build("too_many_pillows", ("tag the girlfriend", "with way too many", "PILLOWS"), [
    opening(K(eyes="happy", mouth="open", blush="big", bounce=.6, extras=["sparkles"]), "[excited] just one more!", **R),
    *[cut(R, 0, .42, props=PL[:n], actors=[him(x, eyes="open", mouth="w", look=-1), her(eyes="happy", mouth="w" if i % 2 else "open")]) for i, (n, x) in enumerate([(2, 740), (4, 770), (7, 800), (10, 830)])],
    dict(R, pre=.1, post=.1, dur_min=1.2, cam=cam(1.0, 1.06, 700), lines=[("bf", "[confused] where do i sleep?")], props=PL, actors=[him(850, eyes="open", mouth="wobble", look=-1), her(eyes="open", mouth="w", look=1)], sfx=[(0, "boing", .35)]),
    boom(R, "[giggles] on the floor, silly!", 0, snd="pop", props=PL, actors=[him(850, eyes="flat", mouth="flat"), her(eyes="happy", mouth="open", blush="big")], cam=crash(x=360, y=1270)),
    end(R, 0, "he has 4 cm", d=1.8, sfx="purr", actors=[bf(K(eyes="flat", mouth="w"), x=900, y=1580, size=980), kat(K(pose="loaf", eyes="closed", mouth="w", blush="big", extras=["zzz"]), x=430, y=1330, size=900)],
        props=[P("pillow", x, y, 1.05, color=COL[i % 6], rot=.1 * (-1) ** i) for i, (x, y) in enumerate([(160, 1720), (450, 1740), (740, 1730), (1000, 1740), (250, 1590), (540, 1600), (820, 1600), (180, 1460), (440, 1450), (690, 1465)])] + [P("pillow", 920, [[0, 700], [.7, 700], [1.0, 1450]], color="#ff8fab", t0=.7)]),
])

# 7 ------------------------------------------------------------ still on vacation
R = dict(set="office", bg="#c9ece4", fg="desk")
S = dict(hat="santa")
lp = P("laptop", 830, 1435, .95, screen="#7fd6ff")
kk = lambda **s: [kat(K(**S, **s), x=470, y=1480)]
em = lambda t, c: [(t, .15, 9, 540, 570, c, 130, -3)]
build("still_on_vacation", ("tag the coworker", "who's mentally still on", "VACATION"), [
    opening(K(eyes="flat", mouth="smirk", **S), "[nervous laugh] good morning...", set="office", bg="#c9ece4"),
    cut(R, 0, .55, "ding", actors=kk(eyes="open", mouth="w", look=1), props=[lp], stickers=em("12 emails", "#ffffff")),
    cut(R, 0, .55, "ding", actors=kk(eyes="open", mouth="wobble", look=1, extras=["sweat"]), props=[lp], stickers=em("240 emails", "#ffd23f")),
    cut(R, 0, .7, "ding", actors=kk(eyes="open", mouth="o", look=1, shake=.4, extras=["sweat_big"]), props=[lp], stickers=em("847 emails", "#ff6b6b")),
    boom(R, "[crying] eight hundred EMAILS?!", 0, actors=kk(eyes="cry", mouth="open", shake=.6, extras=["sweat_big"]), props=[lp], cam=crash(x=480, y=1130)),
    end(R, 0, "back in july", d=1.7, sfx="whoosh", actors=[kat(K(pose="loaf", eyes="closed", mouth="w", extras=["zzz"], **S), y=1470)]),
])

# 8 ------------------------------------------------------------ telling mom
R = dict(set="kitchen", bg="#ffe3bf", fg="counter")
bro = lambda **s: bf(K(**s), x=790, y=1480, size=1000)
sis = lambda **s: kat(K(**s), x=300, y=1480, size=950)
build("telling_mom", ("tag the sibling", "who always says", "TELLING MOM"), [
    opening(K(eyes="open", mouth="o", blush="big", look=.8), "[gasps] i'm telling MOM!", set="kitchen", bg="#ffe3bf"),
    cut(R, 0, .7, "sting", actors=[bro(eyes="open", mouth="o", hold="cookie", extras=["sweat"]), sis(eyes="open", mouth="smirk", look=1)]),
    cut(R, 0, .5, "crunch", actors=[bro(eyes="flat", mouth="w", look=-1), sis(eyes="open", mouth="w", look=1)], props=[P("crumbs", 300, 1420, 1.3), P("crumbs", 420, 1430)]),
    dict(R, pre=.15, post=.15, dur_min=1.1, lines=[("bf", "[deadpan] you ate nine.")], cam=cam(1.0, 1.08, dur=2), sfx=[(0, "pop", .4)], actors=[bro(eyes="flat", mouth="w", look=-1), sis(eyes="open", mouth="wobble", look=1, extras=["sweat_big"])],
         props=[P("jar", 545, 1445, .9, empty=True), P("crumbs", 300, 1420), P("crumbs", 420, 1430), P("half_cookie", 170, 1390, 1.1)]),
    boom(R, "[whispers] okay... nobody tells mom.", 0, snd="gulp", actors=[bro(eyes="flat", mouth="smirk", look=-1), sis(eyes="open", mouth="wobble", look=1, extras=["sweat_big"])], props=[P("jar", 545, 1445, .9, empty=True), P("crumbs", 300, 1420)], cam=crash(x=380, y=1130, z=1.35, shake=((0, .5), (.5, .1)))),
    end(R, 0, "we saw nothing", actors=[bro(eyes="open", mouth="w"), sis(eyes="open", mouth="w", extras=["sparkles"])]),
])

# 9 ------------------------------------------------------------ bathroom guard
R = dict(set="bathroom", bg="#cad8f3")
N = dict(set="living", bg="#cad8f3", night=True)
g = K(eyes="open", mouth="w")
build("bathroom_guard", ("POV:", "your cat when you go to the", "BATHROOM"), [
    opening(K(eyes="open", mouth="w", ears=.2), "[whispers] i'm here to protect you.", **R),
    *[cut(R, 0, .55, "boing", actors=[kat(g, size=s, y=y)]) for s, y in ((640, 1480), (1000, 1620), (1500, 1800))],
    cut(N, K(eyes="open", mouth="o"), .8, "whoosh", stickers=[("door: closed", 0, 9, 540, 570, "#ff6b6b", 120, -3)]),
    boom(N, "[crying] let me IN!", K(eyes="cry", mouth="open", ears=-1, shake=.8)),
    dict(R, pre=.2, post=.4, dur_min=1.6, lines=[("kat", "[bored] okay. i want out.")], actors=[kat(K(pose="loaf", eyes="flat", mouth="w"))], cam=cam(1.0, 1.1, 540, 1300, dur=2), stickers=[("4 seconds later", 0, 9, 540, 570, "#ffffff", 105, -3)], sfx=[(0, "pop", .35)]),
])

# 10 ----------------------------------------------------------- sorry to everything
R = dict(set="cafe", bg="#f9d9e6")
build("sorry_to_everything", ("tag the friend", "who says sorry to", "EVERYTHING"), [
    opening(K(eyes="teary", mouth="o", blush="big", ears=-1, extras=["sweat"]), "[gasps] oh no, sorry!", **R),
    cut(R, K(eyes="open", mouth="o", look=1, bounce=1, extras=["sweat"]), .65, "boing", props=[P("phone", 900, [[0, 1000], [.25, 1630]], 1.3)], stickers=[("sorry phone!", 0, 9, 540, 570, "#ffffff", 110, -4)]),
    cut(R, K(eyes="teary", mouth="wobble", look=-1, bounce=1, extras=["sweat"]), .65, "boing", props=[P("bag", 190, [[0, 1200], [.25, 1720]], 1.4, gift=True, color="#7fd6b0")], stickers=[("sorry bag!", 0, 9, 540, 570, "#ffd23f", 110, 4)]),
    cut(R, K(eyes="teary", mouth="o", look=1, bounce=1, ears=-1, extras=["sweat_big"]), .75, "boing", props=[P("plate", 540, 1740, 1.3), P("cookie", [[0, 540], [.6, 930]], [[0, 1690], [.2, 1600], [.6, 1720]], 1.3, rot=[[0, 0], [.6, 6]])], stickers=[("sorry cookie!", 0, 9, 540, 570, "#ff9fb5", 110, -4)]),
    boom(R, "[crying] i'm so sorry, little cookie!", K(eyes="cry", mouth="open", ears=-1, shake=.5, hold="cookie")),
    end(R, K(eyes="happy", mouth="w", blush="big"), "sorry (yum)", sfx="crunch", props=[P("half_cookie", 540, 1540, 1.5), P("crumbs", 540, 1700)]),
])

# 11 ----------------------------------------------------------- dishes soaking
R = dict(set="kitchen", bg="#d5e9cf", fg="counter")
def tower(n, wob=0): return [P("plate", [[t / 10, 830 + wob * i * 5 * (-1) ** t] for t in range(0, 40)] if wob else 830 + 10 * (-1) ** i, 1432 - i * 46, .95) for i in range(n)]
rk = lambda **s: [kat(K(**s), x=370, y=1480, size=1000)]
build("dishes_soaking", ("tag the roommate", "whose dishes are", "SOAKING"), [
    opening(K(eyes="closed", mouth="smirk", look=.5), "[softly] they're soaking.", set="kitchen", bg="#d5e9cf"),
    *[cut(dict(R, night=i % 2 == 1), 0, .55, actors=rk(**s), props=tower(n, w), stickers=[(f"day {dd}", .1, 9, 540, 570, "#ffffff", 130, -3)]) for i, (dd, n, s, w) in enumerate([
        (1, 2, dict(eyes="happy", mouth="w"), 0), (3, 5, dict(eyes="open", mouth="smirk"), 0), (6, 8, dict(eyes="open", mouth="w", look=1), 0), (9, 12, dict(eyes="open", mouth="wobble", look=1, extras=["sweat"]), 1)])],
    boom(dict(R, night=True), "[shouting] the plate MOVED!", 0, actors=rk(eyes="open", mouth="open", look=1, ears=-1, shake=.8, extras=["sweat_big"]), props=tower(12, 1), cam=crash(x=560, y=1130, z=1.25)),
    end(R, 0, "now the pan is soaking", size=84, d=1.7, actors=rk(eyes="happy", mouth="smirk", blush="big", extras=["sparkles"]), props=tower(1)),
])

# 12 ----------------------------------------------------------- can't find anything
R = dict(set="living", bg="#fff0b8", fg="sofa")
bo = lambda **s: bf(K(**s), x=330, y=1500, size=1020)
ka = lambda **s: kat(K(**s), x=800, y=1500, size=930)
ch = lambda s: P("chips", 560, 1760, s)
build("cant_find_anything", ("tag the boyfriend", "who can't find", "ANYTHING"), [
    opening(K(eyes="flat", mouth="w", look=-.6), "[sighs] it's right there.", set="living", bg="#fff0b8"),
    cut(R, 0, .5, "boing", actors=[bo(eyes="open", mouth="w", look=-1), ka(eyes="flat", mouth="w", look=-1)], props=[ch(.8)]),
    cut(R, 0, .5, "boing", actors=[bo(eyes="open", mouth="o", look=1), ka(eyes="flat", mouth="w", look=-1)], props=[ch(1.15)]),
    dict(R, pre=.1, post=.15, dur_min=1.2, cam=cam(1.0, 1.06, dur=2), lines=[("bf", "[calling out] babe, we're out of chips!")], sfx=[(0, "boing", .4)], actors=[bo(eyes="open", mouth="w", look=-1), ka(eyes="flat", mouth="flat", look=-1)], props=[ch([[0, 1.15], [.25, 1.55]])]),
    boom(R, "[shouting] LOOK DOWN!", 0, actors=[bo(eyes="open", mouth="o", look=1), ka(eyes="squeeze", mouth="open", shake=.8)], props=[ch(1.55)], cam=crash(x=720, y=1170, z=1.35)),
    end(R, 0, "it wasn't there before", size=86, d=1.8, sfx="tada", actors=[bo(eyes="happy", mouth="open", bounce=.8, extras=["sparkles"]), ka(eyes="flat", mouth="w", look=-1)], props=[P("chips", 330, 1720, 1.2)]),
])

# 13 ----------------------------------------------------------- googles symptoms
R = dict(set="bedroom", bg="#e4d5f6", night=True, fg="blanket")
lt = lambda col: P("laptop", 540, 1740, 1.15, screen=col)
gs = lambda y=1480, **s: [kat(K(**s), y=y)]
build("googles_symptoms", ("tag the one", "who googles their", "SYMPTOMS"), [
    opening(K(eyes="teary", mouth="wobble", ears=-.6), "[sniffles] i sneezed once...", set="bedroom", bg="#e4d5f6", night=True),
    cut(R, 0, .55, actors=gs(eyes="open", mouth="w"), props=[lt("#7fd6ff")], stickers=[("a cold?", .2, 9, 540, 570, "#7fd6ff", 125, -3)]),
    cut(R, 0, .55, actors=gs(1510, eyes="open", mouth="wobble", extras=["sweat"]), props=[lt("#ffd23f")], stickers=[("a rare cold?", 0, 9, 540, 570, "#ffd23f", 125, 3)]),
    cut(R, 0, .7, actors=gs(1540, eyes="teary", mouth="o", ears=-1, shake=.4, extras=["sweat_big"]), props=[lt("#ff4d4d")], stickers=[("VERY rare?!", 0, 9, 540, 570, "#ff6b6b", 135, -3)]),
    boom(R, "[crying] i have THREE days left!", 0, actors=gs(1500, eyes="cry", mouth="open", ears=-1, shake=.6, extras=["sweat_big"]), props=[lt("#ff4d4d")], cam=crash(y=1130)),
    end(dict(set="bedroom", bg="#e4d5f6"), K(eyes="happy", mouth="w", blush="big", hold="flower", shake=.3), "it was the flower", d=1.7, sfx="boing"),
])

# 14 ----------------------------------------------------------- proud of you
R = dict(set="park", bg="#c9ece4")
N = dict(R, night=True)
build("proud_of_you", ("send this to", "someone you're so", "PROUD OF"), [
    opening(K(eyes="happy", mouth="w", blush="big"), "[softly] hey. come here.", **R),
    cut(R, 0, .7, actors=[kat(K(eyes="open", mouth="w", hold="flower", blush="big"), size=860, y=1560)]),
    cut(R, 0, .7, actors=[kat(K(eyes="happy", mouth="w", hold="star", blush="big", extras=["sparkles"]), size=1020, y=1620)]),
    cut(N, 0, .8, actors=[kat(K(eyes="teary", mouth="w", hold="heart", blush="big", extras=["hearts"]), size=1180, y=1680)]),
    boom(N, "[sniffles] i'm so proud of you!", K(eyes="teary", mouth="open", blush="big", extras=["hearts"]), snd="tada", cam=crash(z=1.35, shake=((0, .3), (.3, 0)))),
    end(N, K(eyes="happy", mouth="w", blush="big", hold="heart", extras=["hearts", "sparkles"]), "yes, you.", d=1.8, sfx="purr", size=140),
])
