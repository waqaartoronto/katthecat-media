"""Kat 2.0 batch 4: 14 skits (Dec 18 12:00 - Dec 24 19:30). Usage: python3 build_dec18.py [slug ...]"""
import json, os, subprocess, sys, urllib.request

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("kat2/audio", exist_ok=True)
KEY = (os.environ.get("ELEVENLABS_API_KEY") or open(os.path.expanduser("~/.kat/key")).read()).strip()
VOICE = {"kat": "g4hzXZZhL5vwjYdqQDDM", "bf": "bIHbv24MWmeRgasZH58o"}
KAT = {"color": "#ffffff", "inner": "#ffb7c5"}
BF = {"male": True, "color": "#f3e2c4", "inner": "#d6bf98", "brow_col": "#8a6a40", "eye_style": "sleepy",
      "nose_col": "#8a6a40", "big_nose": True}
K = lambda **kw: dict(pose="sit", **kw)


def voice(tag, who, text):
    mp3 = f"kat2/audio/{tag}.mp3"; wav = mp3[:-4] + ".wav"
    if not os.path.exists(mp3):
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE[who]}?output_format=mp3_44100_128",
                                     data=json.dumps({"text": text, "model_id": "eleven_v4"}).encode(),
                                     headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        open(mp3, "wb").write(urllib.request.urlopen(req, timeout=120).read())
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-af",
                        "silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse",
                        "-ac", "1", "-ar", "44100", wav], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                             capture_output=True, text=True).stdout)
    return wav, d


def build(slug, caption, shots, mood="sweet"):
    """shots: dict(dur_min, lines=[(who,text)], pre, post, + render keys; stickers/sfx with times relative to shot)."""
    out, voices, stickers, sfx, t = [], [], [], [], 0.0
    for i, sh in enumerate(shots):
        sh = dict(sh)
        lt, cursor = [], sh.pop("pre", 0.3)
        for j, (who, text) in enumerate(sh.pop("lines", [])):
            wav, d = voice(f"{slug}_{i}{j}", who, text)
            voices.append(dict(file=wav, t=round(t + cursor, 2), who=who))
            lt.append(cursor); cursor += d + 0.25
        dur = max(sh.pop("dur_min", 1.5), cursor + sh.pop("post", 0.4))
        for st in sh.pop("stickers", []):
            txt, a, b, x, y, col = st[:6]
            stickers.append(dict(text=txt, t0=round(t + a, 2), t1=round(t + min(b, dur), 2), x=x, y=y,
                                 size=st[6] if len(st) > 6 else 110, color=col, rot=st[7] if len(st) > 7 else -6))
        for a, kind, vol in sh.pop("sfx", []):
            sfx.append(dict(t=round(t + a, 2), kind=kind, vol=vol))
        sh["dur"] = round(dur, 2)
        out.append(sh); t += dur
    sk = {"caption": caption, "mood": mood, "music_level": 0.28, "shots": out, "voices": voices,
          "stickers": stickers, "sfx": sfx}
    for ov in shots[0].get("_overlays", []):
        pass
    json.dump(sk, open(f"kat2/{slug}.json", "w"), indent=1)
    print(slug, round(t, 1), "s")
    return sk


def cam(z0, z1, x, y, dur=20, shake=None):
    c = {"zoom": [[0, z0], [dur, z1]], "x": [[0, x]], "y": [[0, y]]}
    if shake:
        c["shake"] = shake
    return c


def kat(states, x=330, y=1450, size=1000, **kw):
    return dict(char=KAT, who="kat", x=[[0, x]] if isinstance(x, (int, float)) else x,
                y=[[0, y]] if isinstance(y, (int, float)) else y, size=size, states=states, **kw)


def bf(states, x=780, y=1440, size=1150, **kw):
    return dict(char=BF, who="bf", x=[[0, x]] if isinstance(x, (int, float)) else x,
                y=[[0, y]] if isinstance(y, (int, float)) else y, size=size, states=states, **kw)


ONLY = set(sys.argv[1:])
_build = build


def build(slug, caption, shots, mood="sweet"):
    if ONLY and slug not in ONLY:
        return None
    return _build(slug, caption, shots, mood)


def crash(x, y, z=2.4, shake=None, dur=20):
    c = {"zoom": [[0, 1.0], [0.25, z], [dur, z + 0.1]], "x": [[0, x]], "y": [[0, y]]}
    if shake:
        c["shake"] = shake
    return c


def dart(n=8, step=0.32, sweat="sweat_big", **kw):
    return [[i * step, K(eyes="open", mouth="wobble", look=(1 if i % 2 else -1), extras=[sweat], **kw)] for i in range(n)]


SH = [[0, 0.3], [0.4, 0.8], [3, 0.6]]
# floor / counter / sofa head points
KF, BFF = (330, 1240), (780, 1190)
KC, BC = (330, 1090), (780, 1030)
KS, BS = (380, 1225), (720, 1165)
WF, WC = (555, 1180), (555, 1100)
cookie_k = dict(kind="cookie", x=[[0, 330]], y=[[0, 1600]], s=[[0, 1]])
FL = dict(y=1600)
kF = dict(y=1600, size=950)
bF = dict(y=1600, size=1100)
k20 = dict(x=380, y=1570, size=950)
b20 = dict(x=720, y=1560, size=1100)
kk = dict(x=330, y=1600, size=900)
bb = dict(x=780, y=1600, size=1050)
KN, BN = (330, 1270), (780, 1220)
G = lambda x, y, s=1.0, **kw: dict(kind="gift", x=[[0, x]], y=[[0, y]], s=[[0, s]], **kw)


def loading(sk, label, pcts):
    d = [s["dur"] for s in sk["shots"]]
    st = [sum(d[:i]) for i in range(len(d))]
    keys = [[0, pcts[0]]]
    for i in range(1, len(pcts)):
        keys += [[st[i] - 0.1, pcts[i - 1]], [st[i] + 0.4, pcts[i]]]
    sk["overlays"] = [dict(kind="loading", label=label, t0=0, t1=sum(d), keys=keys)]
    json.dump(sk, open(f"kat2/{sk['_slug']}.json", "w"), indent=1)


# ---------------------------------------------------------------- 1. packs too much (Kat guilty)
S = dict(set="bedroom", bg="#f9d9e6")
b1 = lambda s, n: [dict(kind="bag", x=[[0, 560 + i * 120]], y=[[0, 1640]], s=[[0, s]], color=c) for i, c in enumerate(["#ff8fab", "#ffb7c5", "#ff6b9a"][:n])]
build("packs_too_much", "when she packs for a 3 day trip 🧳", [
    dict(S, dur_min=3.2, cam=cam(1.0, 1.06, *WF), props=b1(0.8, 1),
         lines=[("kat", "[excited] okay! all packed!"), ("bf", "[sleepy] it's three days, babe.")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=0.9, look=1)]], **kF), bf([[0, K(eyes="flat", mouth="smirk", look=-1)]], **bF)],
         stickers=[("*3 DAYS*", 0.3, 3.2, 555, 700, "#ffd23f", 130)], sfx=[(0.3, "boing", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *KF, shake=SH), props=b1(1.0, 3), lines=[("kat", "[nervous laugh] six sweaters is normal.")],
         actors=[kat(dart(), **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         stickers=[("*sweating*", 0.2, 2.6, 330, 700, "#9fd8ff", 120)], sfx=[(0.1, "whoosh", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=[[0, 0.8], [2, 0.5]]), props=b1(1.0, 3), lines=[("bf", "[sighs] ...is that MY hoodie in there?")],
         actors=[kat([[0, K(eyes="open", mouth="wobble", look=1, extras=["sweat"])]], **kF), bf([[0, K(eyes="open", mouth="o", look=-1)]], **bF)],
         stickers=[("*evidence*", 0.3, 2.4, 780, 680, "#ffd23f", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.2, cam=crash(*KF, shake=[[0, 0.9], [2, 0.6]]), lines=[("kat", "[crying] it smells like you!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]], **kF), bf([[0, K(eyes="open", mouth="o")]], **bF)],
         stickers=[("NOOOO", 0.2, 2.2, 330, 680, "#ff6b6b", 150)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WF), props=b1(1.0, 2), lines=[("bf", "[softly] fine. take two.")], pre=0.7,
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [1.6, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [0.6, 620]], y=1600, size=1100)],
         stickers=[("swoon", 1.8, 3.6, 555, 680, "#ff9fb5", 130)], sfx=[(1.6, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 2. wrapping loading (him guilty)
S = dict(set="living", bg="#ffe3bf")
gL = G(560, 1640, 0.9)
sk = build("wrapping_loading", "him wrapping your gift ⏳", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *BFF), props=[gL], lines=[("bf", "[confident] i got this.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *BFF, shake=SH), props=[gL], lines=[("bf", "[nervous laugh] tape is... sticky.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf(dart(n=8, sweat="sweat"), **bF)],
         stickers=[("*3 rolls of tape*", 0.2, 2.6, 780, 680, "#ffd23f", 100)], sfx=[(0.3, "crunch", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(2.0, 2.3, *KF), props=[dict(gL, s=[[0, 1.2]], rot=[[0, -12]])], lines=[("kat", "[gasps] is that a gift or a potato?")],
         actors=[kat([[0, K(eyes="squeeze", mouth="open", look=1)]], **kF), bf([[0, K(eyes="open", mouth="wobble", look=-1)]], **bF)],
         sfx=[(0.1, "sting", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), props=[dict(gL, s=[[0, 1.2]], rot=[[0, -12]])], lines=[("kat", "[crying] it's perfect. i love it.")], pre=0.6,
         actors=[kat([[0, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("ta-da!", 0.3, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(0.3, "tada", 0.4)]),
])
if sk:
    sk["_slug"] = "wrapping_loading"; loading(sk, "wrapping...", [0, 31, 72, 100])

# ---------------------------------------------------------------- 3. stole santa hat (him guilty)
S = dict(set="snowy", bg="#cad8f3", snow=True)
build("stole_santa_hat", "tag the one who steals your santa hat 🎅", [
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, *KN), lines=[("kat", "[sniffles] babe, have you seen my santa hat?")],
         actors=[kat([[0, K(eyes="teary", mouth="wobble", look=1)]], **kk), bf([[0, K(eyes="open", mouth="smirk", hat="santa", look=-1)]], **bb)]),
    dict(S, dur_min=2.2, cam=cam(1.15, 1.2, 760, 780), lines=[("bf", "[nervous laugh] what hat?")],
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)]], **kk), bf([[0, K(eyes="open", mouth="smirk", hat="santa", look=1)]], **bb)],
         sfx=[(0.1, "whoosh", 0.4)]),
    dict(S, dur_min=2.6, cam={"zoom": [[0, 1.0], [0.25, 1.25], [20, 1.3]], "x": [[0, 780]], "y": [[0, 790]], "shake": [[0, 0.9], [2.6, 0.6]]}, lines=[("kat", "[gasps] it's ON your HEAD!")],
         actors=[kat([[0, K(eyes="open", mouth="open", look=1)]], **kk), bf(dart(hat="santa"), **bb)],
         stickers=[("*evidence*", 0.2, 2.6, 330, 900, "#ffd23f", 120)], sfx=[(0.05, "sting", 0.45), (0.8, "gulp", 0.4)]),
    dict(S, dur_min=1.6, cam=crash(*KN, shake=[[0, 0.9], [1.6, 0.6]]),
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]], **kk), bf([[0, K(eyes="open", mouth="wobble", hat="santa")]], **bb)],
         stickers=[("NOOOO", 0.1, 1.6, 330, 680, "#ff6b6b", 150)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, 555, 1180), lines=[("bf", "[softly] got you a bigger one.")], pre=0.5,
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [1.8, K(eyes="happy", mouth="open", hat="santa", blush="big", look=1, extras=["hearts", "sparkles"])]], **kk),
                 bf([[0, K(eyes="happy", mouth="smirk", hat="santa", look=-1)], [1.8, K(eyes="happy", mouth="smirk", hat="santa", look=-1, extras=["hearts"])]], **bb)],
         stickers=[("ta-da!", 1.8, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(1.8, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 4. while she's out (him guilty, caught)
S = dict(set="xmas", bg="#d5e9cf")
c4 = dict(kind="clock", x=[[0, 300]], y=[[0, 620]], s=[[0, 0.55]], text="4:58", switch=99)
build("while_shes_out", "while she's out shopping btw 🛋️", [
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, 555, 1190), lines=[("bf", "[whispers] okay. operation christmas.")],
         actors=[bf([[0, K(eyes="open", mouth="smirk", hold="star", look=-1)]], x=555, y=1600, size=1100)]),
    dict(S, dur_min=2.6, cam=cam(1.6, 1.8, 555, 1150, shake=SH), props_back=[c4], lines=[("bf", "[nervous laugh] she's back at five.")],
         actors=[bf([[0, K(eyes="open", mouth="wobble", hold="star", extras=["sweat_big"])]], x=[[0, 400], [1.2, 720], [2.4, 450]], walk=[[0, 1]], y=1600, size=1100)],
         stickers=[("*sweating*", 0.3, 2.6, 760, 700, "#9fd8ff", 120)], sfx=[(0.2, "whoosh", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=[[0, 0.9], [2.4, 0.6]]), lines=[("kat", "[gasps] what did you DO?")], pre=0.5,
         actors=[kat([[0, K(eyes="open", mouth="open", look=1)]], **kF), bf([[0, K(eyes="open", mouth="o", hold="star", look=-1)]], **bF)],
         sfx=[(0.05, "ding", 0.4), (0.4, "sting", 0.45)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lights_on=0.5, star_at=0.5, lines=[("kat", "[crying] you decorated everything!")], pre=1.0,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [0.5, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("ta-da!", 0.5, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(0.5, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 5. mistletoe everywhere (Kat guilty)
S = dict(set="kitchen", bg="#f7cddc", fg="counter")
MT = lambda a, b, x=555, y=830: ("*mistletoe*", a, b, x, y, "#7ad67a", 120, 0)
build("mistletoe_everywhere", "tag the one who hangs mistletoe everywhere 🌿", [
    dict(S, dur_min=3.2, cam=cam(1.0, 1.06, *WC), lines=[("bf", "[sighs] babe... another one?"), ("kat", "[giggles] rules are rules.")],
         actors=[kat([[0, K(eyes="happy", mouth="smirk", look=1)]]), bf([[0, K(eyes="flat", mouth="w", look=-1)]])],
         stickers=[MT(0.2, 9)], sfx=[(0.2, "pop", 0.4)]),
    dict(set="bedroom", bg="#f9d9e6", dur_min=1.6, cam=cam(1.0, 1.06, *WF),
         actors=[kat([[0, K(eyes="happy", mouth="smirk", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         stickers=[MT(0.2, 9)], sfx=[(0.2, "pop", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*BC, shake=[[0, 0.9], [2.4, 0.6]]), lines=[("bf", "[shouting] in my COCOA?")],
         actors=[kat([[0, K(eyes="happy", mouth="smirk", look=1)]]), bf([[0, K(eyes="open", mouth="open", hold="mug", look=-1)]])],
         stickers=[MT(0.1, 2.4, 540, 1700)], sfx=[(0.05, "pop", 0.4), (0.15, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *KC, shake=SH), lines=[("kat", "[nervous laugh] it's festive?")],
         actors=[kat(dart()), bf([[0, K(eyes="flat", mouth="w", hold="mug", look=-1)]])],
         stickers=[("*guilty*", 0.2, 2.4, 540, 1700, "#ff6b6b", 120)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] ...rules are rules.")], pre=0.4,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.6, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [1.4, 560]])],
         stickers=[MT(0.2, 3.8, 555, 830), ("*smooch*", 1.6, 3.8, 555, 1650, "#ff9fb5", 120)], sfx=[(1.6, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 6. meet her family (him guilty, nervous)
S = dict(set="living", bg="#e4d5f6", fg="sofa")
build("meet_her_family", "when he meets her family for christmas 😅", [
    dict(S, dur_min=3.2, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[nervous laugh] hello, mrs. kat. lovely... house.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **k20), bf([[0, K(eyes="open", mouth="smirk", bowtie=True, look=-1, extras=["sweat"])]], **b20)],
         stickers=[("*practicing*", 0.3, 3.2, 720, 680, "#ffd23f", 110)], sfx=[(0.2, "boing", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *BS, shake=SH), lines=[("bf", "[nervous] what if your dad hates me?")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **k20), bf(dart(bowtie=True), **b20)]),
    dict(S, dur_min=1.8, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[giggles] he will.")],
         actors=[kat([[0, K(eyes="happy", mouth="smirk", look=1)]], **k20), bf([[0, K(eyes="open", mouth="o", bowtie=True, look=-1)]], **b20)]),
    dict(S, dur_min=1.8, cam=crash(*BS, shake=[[0, 1.0], [1.8, 0.7]]),
         actors=[kat([[0, K(eyes="happy", mouth="smirk", look=1)]], **k20), bf([[0, K(eyes="squeeze", mouth="open", bowtie=True, shake=1.0, extras=["sweat_big"])]], **b20)],
         stickers=[("NOOOO", 0.1, 1.8, 720, 660, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45), (0.9, "gulp", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.15, 1.25, 550, 1150), lines=[("kat", "[softly] kidding. they'll love you. i do.")], pre=0.4,
         actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], x=[[0, 380], [0.5, 470]], y=1570, size=950),
                 bf([[0, K(eyes="teary", mouth="o", bowtie=True, look=-1)], [2.4, K(eyes="happy", mouth="smirk", bowtie=True, look=-1, extras=["hearts"])]], **b20)],
         stickers=[("phew", 2.4, 3.8, 550, 680, "#ff9fb5", 130)], sfx=[(2.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 7. no gifts this year (Kat guilty)
S = dict(set="xmas", bg="#f9d9e6")
pile = [G(120 + (i % 3) * 120, 1700 - (i // 3) * 120, 0.7) for i in range(9)]
build("no_gifts_this_year", "when she says \"no gifts this year\" 🎁", [
    dict(S, dur_min=3.0, cam=cam(1.0, 1.06, *WF), lines=[("kat", "[confident] no gifts this year. okay?"), ("bf", "[sleepy] okay.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)],
         stickers=[("*no gifts*", 0.3, 3.0, 555, 830, "#ffffff", 120)]),
    dict(S, dur_min=2.2, cam=crash(*BFF, shake=[[0, 0.8], [2.2, 0.5]]), lights_on=0, props=pile, lines=[("bf", "[gasps] babe?!")], pre=0.5,
         actors=[kat([[0, K(eyes="happy", mouth="w", hat="santa", look=1)]], x=470, y=1600, size=950), bf([[0, K(eyes="open", mouth="open", look=-1)]], **bF)],
         stickers=[("*christmas morning*", 0.1, 2.2, 540, 1700, "#ffd23f", 100)], sfx=[(0.05, "ding", 0.4), (0.3, "sting", 0.45)]),
    dict(S, dur_min=2.6, cam=cam(1.9, 2.2, 470, 1240, shake=SH), lights_on=0, props=pile, lines=[("kat", "[nervous laugh] those are... for the tree.")],
         actors=[kat(dart(hat="santa"), x=470, y=1600, size=950), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         stickers=[("*liar*", 0.3, 2.6, 470, 680, "#ff6b6b", 130)], sfx=[(0.3, "gulp", 0.4)]),
    dict(S, dur_min=4.4, cam=cam(1.05, 1.15, 600, 1180), lights_on=0, props=pile,
         lines=[("kat", "[crying] you said no gifts!"), ("bf", "[softly] you said that.")], pre=0.5,
         actors=[kat([[0, K(eyes="cry", mouth="open", hat="santa", look=1, extras=["sparkles"])], [2.4, K(eyes="happy", mouth="w", hat="santa", blush="big", look=1, extras=["hearts"])]], x=470, y=1600, size=950),
                 bf([[0, K(eyes="happy", mouth="smirk", hold="gift", look=-1)], [2.4, K(eyes="happy", mouth="smirk", hold="gift", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("swoon", 2.6, 4.4, 600, 680, "#ff9fb5", 130)], sfx=[(0.2, "pop", 0.4), (2.4, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 8. regift (him guilty)
S = dict(set="living", bg="#ffe3bf")
build("regift", "when he regifts your gift 🎁", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *KF), lines=[("kat", "[excited] a mug! wait...")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hold="mug", bounce=0.8, look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)]),
    dict(S, dur_min=2.4, cam=cam(2.2, 2.4, *KF), lines=[("kat", "i gave you this mug.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hold="mug", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)],
         stickers=[("*regift?*", 0.3, 2.4, 330, 700, "#ffd23f", 120)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=[[0, 0.9], [2.4, 0.6]]), lines=[("bf", "[nervous laugh] ...great taste?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hold="mug", look=1)]], **kF), bf(dart(), **bF)],
         stickers=[("*evidence*", 0.2, 2.4, 780, 680, "#ffd23f", 120)], sfx=[(0.05, "whoosh", 0.4), (0.5, "gulp", 0.4)]),
    dict(S, dur_min=1.6, cam=crash(*KF, shake=[[0, 0.9], [1.6, 0.6]]),
         actors=[kat([[0, K(eyes="cry", mouth="open", hold="mug", shake=1.0, ears=-1)]], **kF), bf([[0, K(eyes="open", mouth="wobble")]], **bF)],
         stickers=[("NOOOO", 0.1, 1.6, 330, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] look inside."), ("kat", "[gasps] date night?!")], pre=0.4,
         actors=[kat([[0, K(eyes="teary", mouth="o", hold="mug", look=1)], [2.0, K(eyes="happy", mouth="open", hold="mug", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="open", mouth="smirk", look=-1)], [2.0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("2 tickets <3", 2.0, 4.0, 555, 830, "#ff9fb5", 130)], sfx=[(2.0, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 9. paragraph text (Kat guilty)
S = dict(set="night", bg="#cad8f3", fg="blanket")
build("paragraph_text", "his \"merry xmas\" vs my paragraph 📱", [
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[softly] babe, about this year...")],
         actors=[kat([[0, K(eyes="teary", mouth="w", hold="phone")]]), bf([[0, K(eyes="closed", mouth="w", extras=["zzz"])]])],
         stickers=[("*typing...*", 0.3, 2.8, 330, 700, "#ffffff", 110)]),
    dict(S, dur_min=2.8, cam=cam(1.0, 1.06, *WC),
         actors=[kat([[0, K(eyes="open", mouth="w", hold="phone")]]), bf([[0, K(eyes="closed", mouth="w", extras=["zzz"])]])],
         stickers=[(f"message {i + 1}/9", 0.2 + i * 0.28, 2.8, 540, 1480 + (i % 3) * 95, "#ffffff", 90, (-4 if i % 2 else 4)) for i in range(9)],
         sfx=[(0.2 + i * 0.28, "pop", 0.25) for i in range(9)]),
    dict(S, dur_min=2.4, cam=crash(*BC, shake=[[0, 0.8], [2.4, 0.5]]), lines=[("bf", "[sleepy] ...that's an essay.")], pre=0.5,
         actors=[kat([[0, K(eyes="open", mouth="w", hold="phone", look=1)]]), bf([[0, K(eyes="open", mouth="o", hold="phone", look=-1)]])],
         sfx=[(0.05, "ding", 0.45), (0.3, "sting", 0.4)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *KC, shake=SH), lines=[("kat", "[nervous laugh] it's only nine screens.")],
         actors=[kat(dart(hold="phone", sweat="sweat")), bf([[0, K(eyes="flat", mouth="w", hold="phone", look=-1)]])],
         stickers=[("*sweating*", 0.2, 2.4, 330, 680, "#9fd8ff", 120)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] read every word.")], pre=0.9,
         actors=[kat([[0, K(eyes="open", mouth="o", hold="phone", look=1)], [1.4, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="happy", mouth="smirk", hold="phone", look=-1)], [1.4, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]])],
         stickers=[("me too <3 (all 9)", 0.2, 4.0, 555, 1650, "#ff9fb5", 110, 0)], sfx=[(0.2, "ding", 0.4), (1.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 10. naughty or nice (him guilty)
S = dict(set="xmas", bg="#f7cddc")
lap = dict(kind="laptop", x=[[0, 330]], y=[[0, 1700]], s=[[0, 0.6]], screen="#e8f3ff")
sk = build("naughty_or_nice", "is he naughty or nice? ⏳", [
    dict(S, dur_min=2.8, cam=cam(1.0, 1.06, *WF), props=[lap], lines=[("kat", "[confident] blanket stealing. naughty.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hat="santa", look=1)]], **kF), bf([[0, K(eyes="open", mouth="wobble", look=-1, extras=["sweat"])]], **bF)],
         stickers=[("*naughty*", 1.6, 2.8, 555, 700, "#ff6b6b", 130)], sfx=[(1.6, "ding", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=[[0, 0.9], [2.4, 0.6]]), props=[lap, dict(kind="crumbs", x=[[0, 780]], y=[[0, 1610]])], lines=[("kat", "[gasps] ate my cookies?!")],
         actors=[kat([[0, K(eyes="open", mouth="open", hat="santa", look=1)]], **kF), bf(dart(n=7), **bF)],
         sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *BFF, shake=SH), props=[lap], lines=[("bf", "[nervous laugh] i can explain.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hat="santa", look=1)]], **kF), bf([[0, K(eyes="open", mouth="wobble", look=-1, extras=["sweat_big"])]], **bF)],
         sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lights_on=1.4, props=[lap], lines=[("kat", "[softly] ...warms my paws every night.")], pre=0.4,
         actors=[kat([[0, K(eyes="teary", mouth="w", hat="santa", look=1)], [1.6, K(eyes="happy", mouth="open", hat="santa", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="open", mouth="o", look=-1)], [1.6, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("NICE", 2.2, 3.8, 555, 680, "#7ad67a", 160)], sfx=[(2.2, "tada", 0.45)]),
])
if sk:
    sk["_slug"] = "naughty_or_nice"; loading(sk, "checking him...", [10, 45, 80, 100])

# ---------------------------------------------------------------- 11. i'm your gift (Kat guilty, sneaky)
S = dict(set="living", bg="#e4d5f6")
big = dict(kind="gift", x=[[0, 330]], y=[[0, 1640]], s=[[0, 3.2]], rot=[[0, 0], [0.3, -6], [0.6, 6], [0.9, -6], [1.2, 6], [1.5, 0]])
build("im_your_gift", "when she says she's your gift 🎀", [
    dict(S, dur_min=2.4, cam=cam(1.0, 1.06, *WF), props=[dict(big, rot=[[0, 0]])], lines=[("bf", "[sleepy] babe? where are you?")],
         actors=[bf([[0, K(eyes="open", mouth="w", look=-1)]], **bF)]),
    dict(S, dur_min=2.2, cam=cam(1.3, 1.4, 555, 1300), props=[big], lines=[("bf", "[gasps] it's moving.")],
         actors=[bf([[0, K(eyes="open", mouth="o", look=-1, extras=["sweat"])]], **bF)],
         stickers=[("*wiggle*", 0.1, 2.2, 330, 900, "#ffd23f", 120)], sfx=[(0.1, "boing", 0.45)]),
    dict(S, dur_min=2.6, cam=crash(*KF, shake=[[0, 0.6], [2.6, 0.3]]), lines=[("kat", "[excited] surprise! i'm your gift!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bowtie=True, bounce=1.2, extras=["sparkles"])]], **kF), bf([[0, K(eyes="open", mouth="o", look=-1)]], **bF)],
         stickers=[("ta-da!", 0.1, 2.6, 330, 680, "#ffd23f", 140)], sfx=[(0.05, "pop", 0.5)]),
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BFF), props=[dict(kind="crumbs", x=[[0, 330]], y=[[0, 1610]])], lines=[("bf", "you ate my gift, didn't you.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", bowtie=True, look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         stickers=[("*crumbs*", 0.4, 2.4, 780, 680, "#ff6b6b", 120)], sfx=[(0.3, "sting", 0.4)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *KF, shake=SH), props=[dict(kind="crumbs", x=[[0, 330]], y=[[0, 1610]])], lines=[("kat", "[nervous laugh] ...i'm still a gift?")],
         actors=[kat(dart(bowtie=True), **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.4, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] best one.")], pre=0.6,
         actors=[kat([[0, K(eyes="open", mouth="o", bowtie=True, look=1)], [1.2, K(eyes="happy", mouth="w", bowtie=True, blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [0.6, 620]], y=1600, size=1100)],
         stickers=[("swoon", 1.2, 3.4, 555, 680, "#ff9fb5", 130)], sfx=[(1.2, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 12. dec 23 shopper (him guilty)
S = dict(set="snowy", bg="#d5e9cf", snow=True)
c12 = dict(kind="clock", x=[[0, 760]], y=[[0, 640]], s=[[0, 0.55]], text="dec 23", text2="11:58", switch=0.5)
build("dec23_shopper", "tag the one who shops on dec 23rd 😅", [
    dict(S, dur_min=3.0, cam=cam(1.0, 1.08, 555, 1180), lines=[("kat", "[excited] you got my gift, right?"), ("bf", "[confident] obviously.")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hat="santa", bounce=0.8, look=1)]], **kk), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bb)],
         sfx=[(0.2, "ding", 0.35)]),
    dict(S, dur_min=2.8, cam=cam(1.6, 1.8, 555, 1200, shake=SH), props_back=[c12], lines=[("bf", "[whispers] stores close in two minutes.")], pre=0.6,
         actors=[bf(dart(n=9), x=555, y=1600, size=1050)],
         stickers=[("*sweating*", 0.6, 2.8, 330, 700, "#9fd8ff", 120)], sfx=[(0.4, "whoosh", 0.4)]),
    dict(S, dur_min=1.8, cam=crash(555, 1220, shake=[[0, 1.0], [1.8, 0.7]]), props=[dict(kind="bag", x=[[0, 760]], y=[[0, 1640]], s=[[0, 0.9]], color="#cfd4dc")],
         actors=[bf([[0, K(eyes="squeeze", mouth="open", shake=1.0, ears=-1, extras=["sweat_big"])]], x=555, y=1600, size=1050)],
         stickers=[("NOOOO", 0.1, 1.8, 555, 660, "#ff6b6b", 150), ("*empty*", 0.4, 1.8, 800, 1620, "#ffffff", 100)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.2, cam=cam(1.05, 1.15, 555, 1180), lines=[("bf", "[softly] i made it."), ("kat", "[crying] better than any store.")], pre=0.4,
         actors=[kat([[0, K(eyes="teary", mouth="o", hat="santa", look=1)], [1.4, K(eyes="cry", mouth="open", hat="santa", blush="big", look=1, extras=["hearts", "sparkles"])]], **kk),
                 bf([[0, K(eyes="open", mouth="smirk", hold="star", look=-1)], [1.4, K(eyes="happy", mouth="smirk", hold="star", look=-1, extras=["hearts"])]], **bb)],
         stickers=[("*homemade*", 0.3, 4.2, 780, 680, "#ffd23f", 120)], sfx=[(1.4, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 13. tracking santa (Kat guilty)
S = dict(set="night", bg="#cad8f3")
c13 = dict(kind="clock", x=[[0, 780]], y=[[0, 620]], s=[[0, 0.55]], text="9:00", text2="12:00", switch=0.5)
build("tracking_santa", "tag the one tracking santa all day 🎅", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KF), lines=[("kat", "[excited] he's in paris!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hold="phone", bounce=0.9)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)],
         stickers=[("*santa tracker*", 0.2, 2.4, 330, 700, "#ffd23f", 110)], sfx=[(0.1, "ding", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(1.0, 1.06, *WF, shake=SH), props_back=[c13], lines=[("kat", "[gasps] he's in greenland now!")], pre=0.6,
         actors=[kat(dart(hold="phone", sweat="sweat"), **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         sfx=[(0.4, "whoosh", 0.4), (0.7, "ding", 0.4)]),
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[sleepy] babe, it's noon.")],
         actors=[kat([[0, K(eyes="open", mouth="o", hold="phone", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1, extras=["zzz"])]], **bF)]),
    dict(S, dur_min=2.4, cam=crash(*KF, shake=[[0, 0.9], [2.4, 0.6]]), lines=[("kat", "[crying] what if he skips us?!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", hold="phone", shake=1.0, ears=-1)]], **kF), bf([[0, K(eyes="open", mouth="o")]], **bF)],
         stickers=[("NOOOO", 0.2, 2.4, 330, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] ho ho... he didn't.")], pre=0.8,
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [1.8, K(eyes="happy", mouth="open", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", hat="santa", look=-1)], [1.8, K(eyes="happy", mouth="smirk", hat="santa", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("ta-da!", 0.6, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(0.5, "ding", 0.4), (1.8, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 14. christmas eve 11:59 (Kat guilty)
c14 = dict(kind="clock", x=[[0, 780]], y=[[0, 620]], s=[[0, 0.55]], text="11:59", text2="12:00", switch=0.3)
build("christmas_eve_1159", "me at 11:59pm on christmas eve 🎄", [
    dict(set="night", bg="#cad8f3", fg="blanket", dur_min=3.0, cam=cam(1.0, 1.06, *WC), props_back=[dict(c14, switch=99)],
         lines=[("kat", "[whispers] babe. babe. one minute.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]]), bf([[0, K(eyes="closed", mouth="w", extras=["zzz"])]])]),
    dict(set="night", bg="#cad8f3", fg="blanket", dur_min=2.4, cam=crash(*KC, shake=[[0, 0.8], [2.4, 0.5]]), props_back=[c14],
         lines=[("kat", "[shouting] it's christmas!")], pre=0.5,
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.3, extras=["sparkles"])]]), bf([[0, K(eyes="closed", mouth="w", extras=["zzz"])]])],
         sfx=[(0.3, "ding", 0.45), (0.5, "whoosh", 0.4)]),
    dict(set="night", bg="#cad8f3", fg="blanket", dur_min=2.2, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[sleepy] ...it's still dark.")],
         actors=[kat([[0, K(eyes="happy", mouth="open", look=1)]]), bf([[0, K(eyes="flat", mouth="w", look=-1)]])]),
    dict(set="night", bg="#cad8f3", fg="blanket", dur_min=2.4, cam=crash(*KC, shake=[[0, 0.9], [2.4, 0.6]]), lines=[("kat", "[crying] presents don't open themselves!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]]), bf([[0, K(eyes="flat", mouth="w")]])],
         stickers=[("NOOOO", 0.2, 2.4, 330, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(set="xmas", bg="#f7cddc", lights_on=0.3, star_at=0.3, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] merry christmas, my moon.")], pre=0.6,
         actors=[kat([[0, K(eyes="happy", mouth="open", hat="santa", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", hat="santa", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("ta-da!", 0.4, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(0.3, "tada", 0.4)]),
])
