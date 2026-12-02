"""Kat 2.0 batch 3: 14 skits (Dec 11 12:00 - Dec 17 19:30). Usage: python3 build_dec11.py [slug ...]"""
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

# ---------------------------------------------------------------- 1. three am (Kat guilty)
S = dict(set="night", bg="#cad8f3", fg="blanket")
c3 = dict(kind="clock", x=[[0, 820]], y=[[0, 640]], s=[[0, 0.55]], text="3:00", switch=99)
build("three_am", "my girl at 3am 🌙", [
    dict(S, dur_min=3.4, cam=cam(1.0, 1.06, *WC), props_back=[c3],
         lines=[("kat", "[whispers] babe. babe. are you awake?"), ("bf", "[sleepy] ...no.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]]), bf([[0, K(eyes="closed", mouth="w", extras=["zzz"])]])]),
    dict(S, dur_min=2.8, cam=cam(2.1, 2.3, *KC), lines=[("kat", "[softly] would you still love me if i was a worm?")],
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)]]), bf([[0, K(eyes="closed", mouth="w")]])],
         stickers=[("3:00 AM", 0.2, 2.8, 330, 700, "#ffffff", 120)], sfx=[(0.2, "boing", 0.4)]),
    dict(S, dur_min=1.4, cam=cam(2.1, 2.3, *BC),
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)]]), bf([[0, K(eyes="open", mouth="wobble", look=-1, extras=["sweat"])]])],
         stickers=[("*gulp*", 0.3, 1.4, 780, 680, "#9fd8ff", 120)], sfx=[(0.3, "gulp", 0.4)]),
    dict(S, dur_min=2.0, cam=crash(*KC, shake=[[0, 0.9], [2, 0.6]]), lines=[("kat", "[crying] you hesitated!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]]), bf([[0, K(eyes="open", mouth="wobble")]])],
         stickers=[("NOOOO", 0.2, 2.0, 330, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] i'd build you a tiny cozy dirt house.")],
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [2.2, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="open", mouth="smirk", look=-1)], [2.2, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]])],
         stickers=[("swoon", 2.3, 3.8, 555, 680, "#ff9fb5", 130)], sfx=[(2.2, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 2. still mad (him guilty)
S = dict(set="kitchen", bg="#f9d9e6", fg="counter")
pl = [dict(kind="plate", x=[[0, 560]], y=[[0, 1400]], s=[[0, 0.6]]), dict(kind="crumbs", x=[[0, 560]], y=[[0, 1385]], s=[[0, 1]])]
build("still_mad", "when she's still mad at you 😤", [
    dict(S, dur_min=3.2, cam=cam(1.0, 1.06, *WC), props=pl,
         lines=[("kat", "you ate my last cookie."), ("bf", "[nervous laugh] allegedly.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", look=-1, extras=["sweat"])]])]),
    dict(S, dur_min=3.3, cam=cam(1.15, 1.2, *WC), props=pl,
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)], [0.4, K(eyes="flat", mouth="w", look=-1)]]),
                 bf([[0, K(eyes="open", mouth="smirk", hold="cookie", look=-1)], [1.1, K(eyes="open", mouth="smirk", hold="flower", look=-1)],
                     [2.2, K(eyes="open", mouth="smirk", hold="gift", look=-1)]])],
         stickers=[("nope", 0.4, 1.1, 330, 700, "#ff6b6b", 130), ("nope", 1.5, 2.2, 330, 700, "#ff6b6b", 130, 6), ("hmph", 2.6, 3.3, 330, 700, "#ff6b6b", 140)],
         sfx=[(0.4, "pop", 0.4), (1.5, "pop", 0.4), (2.6, "pop", 0.4)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *BC, shake=SH), props=pl, lines=[("bf", "[sighs] okay... hug?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=-1)]]), bf(dart(n=6))]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WC), props=pl, lines=[("kat", "[giggles] ...fine. still mad.")], pre=0.9,
         actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [0.7, 600]])],
         stickers=[("still mad <3", 1.0, 3.8, 555, 680, "#ff9fb5", 130)], sfx=[(0.7, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 3. pick the tree (Kat guilty)
S = dict(set="snowy", bg="#d5e9cf", snow=True)
kk = dict(x=330, y=1600, size=900)
bb = dict(x=780, y=1600, size=1050)
KN, BN = (330, 1270), (780, 1220)
ck = dict(kind="clock", x=[[0, 760]], y=[[0, 640]], s=[[0, 0.55]], text="1:00", text2="4:00", switch=0.6)
build("pick_the_tree", "tag the one who can't pick a christmas tree 🎄", [
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, *KN), lines=[("kat", "[excited] that one! no wait. that one!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hat="santa", look=-1, bounce=0.9)], [1.3, K(eyes="happy", mouth="open", hat="santa", look=1, bounce=0.9)]], **kk),
                 bf([[0, K(eyes="open", mouth="smirk", hat="santa", look=-1)]], **bb)],
         stickers=[("tree #1", 0.3, 2.8, 330, 700, "#7ad67a", 120)]),
    dict(S, dur_min=2.8, cam=cam(1.0, 1.08, 555, 1180), props_back=[ck], lines=[("bf", "[yawns] it's been three hours.")], pre=0.8,
         actors=[kat([[0, K(eyes="happy", mouth="w", hat="santa", look=-1)]], **kk), bf([[0, K(eyes="flat", mouth="w", hat="santa", look=-1, extras=["zzz"])]], **bb)],
         sfx=[(0.6, "whoosh", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *KN, shake=SH), lines=[("kat", "[nervous laugh] they're all so pretty...")],
         actors=[kat(dart(hat="santa", sweat="sweat"), **kk), bf([[0, K(eyes="flat", mouth="w", hat="santa", look=-1)]], **bb)],
         stickers=[("tree #47", 0.2, 2.6, 330, 700, "#ff6b6b", 130)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, 555, 1180), lines=[("bf", "[softly] this one looked lonely.")],
         actors=[kat([[0, K(eyes="open", mouth="o", hat="santa", look=1)], [2.0, K(eyes="happy", mouth="open", hat="santa", blush="big", look=1, extras=["hearts"])]], **kk),
                 bf([[0, K(eyes="open", mouth="smirk", hat="santa", hold="star", look=-1)], [2.0, K(eyes="happy", mouth="smirk", hat="santa", hold="star", look=-1, extras=["hearts"])]], **bb)],
         stickers=[("ta-da!", 2.0, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(2.0, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 4. peeks phone (Kat guilty)
S = dict(set="living", bg="#e4d5f6", fg="sofa")
build("peeks_phone", "tag the one who peeks at your phone 👀", [
    dict(S, dur_min=2.8, cam=cam(1.15, 1.25, 550, 1150), lines=[("kat", "[whispers] who are you texting?")], pre=0.8,
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], x=[[0, 300], [0.7, 450]], y=1570, size=950),
                 bf([[0, K(eyes="open", mouth="smirk", hold="phone", look=-1)]], **b20)],
         stickers=[("*suspicious*", 0.4, 2.8, 380, 700, "#ffd23f", 110)]),
    dict(S, dur_min=2.2, cam=crash(*KS, shake=SH), lines=[("kat", "[gasps] is that... my mom?!")],
         actors=[kat([[0, K(eyes="open", mouth="open", shake=1.0)]], **k20), bf([[0, K(eyes="open", mouth="smirk", hold="phone", look=1)]], **b20)],
         sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BS, shake=SH), lines=[("bf", "[nervous laugh] it's a surprise!")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **k20), bf(dart(hold="phone"), **b20)],
         stickers=[("*busted*", 0.2, 2.4, 720, 680, "#ff6b6b", 120)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=4.0, cam=cam(1.15, 1.25, 550, 1150), lines=[("kat", "[crying] you're the best!")], pre=1.2,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.2, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts"])]], **k20),
                 bf([[0, K(eyes="happy", mouth="smirk", hold="phone", look=-1)], [1.2, K(eyes="happy", mouth="smirk", hold="phone", look=-1, extras=["hearts"])]], **b20)],
         stickers=[("flight booked:", 0.2, 4.0, 550, 640, "#ffffff", 100, 0), ("xmas at mom's!", 0.2, 4.0, 550, 750, "#7fd6ff", 100, 0)],
         sfx=[(0.2, "ding", 0.4), (1.2, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 5. warmest hands (Kat guilty)
S = dict(set="snowy", bg="#cad8f3", snow=True)
build("warmest_hands", "tag the one with the warmest hands 🧤", [
    dict(S, dur_min=3.0, cam=cam(1.0, 1.08, 555, 1180),
         lines=[("bf", "where are your mittens?"), ("kat", "[sniffles] fashion.")],
         actors=[kat([[0, K(eyes="squeeze", mouth="wobble", shake=0.6)]], **kk), bf([[0, K(eyes="flat", mouth="smirk", look=-1)]], **bb)],
         stickers=[("*shiver*", 0.3, 3.0, 330, 700, "#9fd8ff", 120)]),
    dict(S, dur_min=1.8, cam=cam(1.6, 1.7, 555, 1200),
         actors=[kat([[0, K(eyes="open", mouth="smirk", look=1)], [0.4, K(eyes="open", mouth="smirk", look=-1)], [0.8, K(eyes="open", mouth="smirk", look=1)]], x=[[0, 330], [1.6, 470]], y=1600, size=900),
                 bf([[0, K(eyes="closed", mouth="smirk", look=-1)]], **bb)],
         stickers=[("*sneaky*", 0.2, 1.8, 400, 700, "#ffd23f", 120)], sfx=[(0.2, "whoosh", 0.4)]),
    dict(S, dur_min=2.2, cam=crash(*BN, shake=[[0, 1.0], [2, 0.6]]), lines=[("bf", "[gasps] your paws are snow!")],
         actors=[kat([[0, K(eyes="happy", mouth="smirk", look=1)]], x=470, y=1600, size=900), bf([[0, K(eyes="open", mouth="open", bounce=1.2, extras=["sweat"])]], **bb)],
         stickers=[("ICE!", 0.1, 2.2, 780, 680, "#9fd8ff", 150)], sfx=[(0.05, "boing", 0.5)]),
    dict(S, dur_min=3.8, cam=cam(1.1, 1.2, 600, 1180), lines=[("bf", "[softly] keep them. they're yours now.")],
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [2.0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], x=470, y=1600, size=900),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bb)],
         stickers=[("swoon", 2.0, 3.8, 600, 680, "#ff9fb5", 130)], sfx=[(2.0, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 6. burnt cookies (him guilty)
S = dict(set="kitchen", bg="#ffe3bf", fg="counter")
tray = dict(kind="cookie_tray", x=[[0, 560]], y=[[0, 1400]], s=[[0, 0.55]])
burnt = dict(tray, color="#4a2e1c")
ck6 = dict(kind="clock", x=[[0, 760]], y=[[0, 600]], s=[[0, 0.6]], text="12 min", text2="45 min", switch=0.6)
build("burnt_cookies", "when he bakes christmas cookies 🍪", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BC), props=[tray], lines=[("bf", "[confident] i got this. sit back.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", hat="santa", look=-1)]])]),
    dict(S, dur_min=2.8, cam=cam(1.0, 1.06, *WC), props_back=[ck6], lines=[("kat", "[gasps] do you smell smoke?!")], pre=0.9,
         actors=[kat([[0, K(eyes="open", mouth="open", look=1)]]), bf([[0, K(eyes="closed", mouth="w", hat="santa", hold="phone", extras=["zzz"])]])],
         sfx=[(0.6, "whoosh", 0.3), (0.9, "sting", 0.45)]),
    dict(S, dur_min=2.8, cam=cam(2.1, 2.4, *BC, shake=SH), props=[burnt], lines=[("bf", "[nervous laugh] they're... extra crunchy.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf(dart(hat="santa"))],
         stickers=[("*crispy*", 0.2, 2.8, 780, 680, "#ff6b6b", 130)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WC), props=[burnt], lines=[("kat", "[giggles] best worst cookies ever.")], pre=1.0,
         actors=[kat([[0, K(eyes="squeeze", mouth="w", hold="cookie")], [0.9, K(eyes="happy", mouth="open", hold="cookie", blush="big", extras=["hearts"])]]),
                 bf([[0, K(eyes="open", mouth="wobble", hat="santa", look=-1)], [0.9, K(eyes="happy", mouth="smirk", hat="santa", look=-1, extras=["hearts"])]])],
         stickers=[("*crunch*", 0.2, 1.0, 330, 700, "#ffd23f", 130)], sfx=[(0.2, "crunch", 0.5), (0.9, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 7. wishlist (Kat guilty)
S = dict(set="living", bg="#f7cddc")
items = ["1. socks", "2. cookies", "3. pony", "4. pony #2", "5. a castle", "6. snow"]
build("wishlist", "tag the one with a 10 foot wishlist 📜", [
    dict(S, dur_min=3.0, cam=cam(1.0, 1.06, *WF),
         lines=[("kat", "[excited] i made my christmas list!"), ("bf", "aw, how long?")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hat="santa", bounce=0.9, look=1)]], **kF), bf([[0, K(eyes="happy", mouth="smirk", look=-1)]], **bF)]),
    dict(S, dur_min=2.8, cam=cam(1.0, 1.06, *WF),
         actors=[kat([[0, K(eyes="happy", mouth="w", hat="santa", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         stickers=[(it, 0.2 + i * 0.4, 2.8, 540, 640 + i * 95, "#ffffff", 90, (-4 if i % 2 else 4)) for i, it in enumerate(items)],
         sfx=[(0.2 + i * 0.4, "pop", 0.3) for i in range(6)]),
    dict(S, dur_min=2.8, cam=cam(2.1, 2.4, *BFF, shake=SH), lines=[("bf", "[sighs] is there a pony on here?"), ("kat", "[nervous laugh] two.")],
         actors=[kat([[0, K(eyes="open", mouth="wobble", hat="santa", look=1, extras=["sweat"])]], **kF), bf(dart(n=10), **bF)],
         stickers=[("#284...", 0.2, 3.0, 780, 680, "#ff6b6b", 130)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lines=[("kat", "[softly] the last one is the important one.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", hat="santa", blush="big", look=1)]], **kF),
                 bf([[0, K(eyes="open", mouth="o", look=-1)], [2.0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("last: you <3", 0.3, 3.8, 555, 680, "#ff9fb5", 130)], sfx=[(2.0, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 8. fake surprised (him guilty)
S = dict(set="xmas", bg="#e4d5f6", lights_on=0.5)
build("fake_surprised", "tag the one who already saw their gift 🎁", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KF), lines=[("kat", "[excited] open it! open it!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hold="gift", bounce=1.0, look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)]),
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[shouting] wow! a watch! how did you know!")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="squeeze", mouth="open", hold="gift", bounce=1.2)]], **bF)]),
    dict(S, dur_min=2.6, cam=cam(2.0, 2.4, *KF), lines=[("kat", "...it's still in the box.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf([[0, K(eyes="open", mouth="wobble", hold="gift", extras=["sweat"])]], **bF)],
         stickers=[("*sus*", 0.3, 2.6, 330, 700, "#ffd23f", 130)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=SH), lines=[("bf", "[nervous laugh] i peeked... in october.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf(dart(hold="gift"), **bF)],
         stickers=[("*guilty*", 0.2, 2.4, 780, 680, "#ff6b6b", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lines=[("kat", "[giggles] good thing i got two.")], pre=0.9,
         actors=[bf([[0, K(eyes="open", mouth="o", look=-1)], [1.8, K(eyes="happy", mouth="smirk", hold="gift", look=-1, extras=["hearts"])]], **bF),
                 kat([[0, K(eyes="happy", mouth="smirk", hold="gift", look=1, extras=["hearts"])]], x=[[0, 330], [0.8, 500]], **kF)],
         stickers=[("ta-da!", 1.8, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(1.8, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 9. day off (Kat guilty)
S = dict(set="living", bg="#d5e9cf", fg="blanket")
kl = lambda **kw: dict(pose="lie", **kw)
build("day_off", "when she takes a real day off 🛋️", [
    dict(S, dur_min=2.8, cam=cam(1.0, 1.06, *WC), props=[dict(kind="crumbs", x=[[0, 330]], y=[[0, 1420]])],
         lines=[("bf", "did you go outside today?"), ("kat", "no.")],
         actors=[kat([[0, kl(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", look=-1)]])]),
    dict(S, dur_min=2.0, cam=cam(2.1, 2.2, *BC), lines=[("bf", "laundry?"), ("kat", "no.")],
         actors=[kat([[0, kl(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", look=-1)]])],
         stickers=[("0/1", 0.3, 2.0, 540, 1650, "#ffffff", 110, 0)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.2, *KC), lines=[("bf", "emails?"), ("kat", "[giggles] no.")],
         actors=[kat([[0, kl(eyes="happy", mouth="w", look=1)]]), bf([[0, K(eyes="flat", mouth="smirk", look=-1)]])],
         stickers=[("0/3", 0.3, 2.2, 540, 1650, "#ff6b6b", 110, 0)]),
    dict(S, dur_min=3.4, cam=cam(2.1, 2.4, *KC, shake=SH), lines=[("bf", "so what did you do?"), ("kat", "[nervous laugh] ...four naps?")],
         actors=[kat(dart(n=10, sweat="sweat") if False else [[i * 0.32, kl(eyes="open", mouth="wobble", look=(1 if i % 2 else -1), extras=["sweat"])] for i in range(10)]),
                 bf([[0, K(eyes="flat", mouth="smirk", look=-1)]])],
         stickers=[("*guilty*", 1.4, 3.4, 330, 700, "#ff6b6b", 120)], sfx=[(1.4, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[sleepy] teach me your ways.")], pre=0.9,
         actors=[kat([[0, kl(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1)], [0.8, kl(eyes="closed", mouth="smirk", extras=["zzz", "hearts"])]], x=[[0, 780], [0.8, 640]])],
         stickers=[("*nap squad*", 1.0, 3.6, 555, 680, "#ffd23f", 130)], sfx=[(0.8, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 10. can't tease back (him guilty)
S = dict(set="bedroom", bg="#f9d9e6")
build("cant_tease_back", "when she can tease you but you can't tease back 😤", [
    dict(S, dur_min=3.4, cam=cam(1.0, 1.06, *WF),
         lines=[("kat", "[giggles] your nose looks like a jellybean."), ("bf", "[sighs] okay. rude.")],
         actors=[kat([[0, K(eyes="happy", mouth="open", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)]),
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "your ears look like two tiny pizzas.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)]),
    dict(S, dur_min=1.4, cam=cam(2.0, 2.1, *KF),
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk")]], **bF)],
         stickers=[("uh oh", 0.2, 1.4, 330, 700, "#ffd23f", 140)], sfx=[(0.2, "sting", 0.45)]),
    dict(S, dur_min=2.2, cam=crash(*KF, shake=[[0, 0.9], [2, 0.6]]), lines=[("kat", "[crying] how could you!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", ears=-1, shake=1.0)]], **kF), bf(dart(n=7), **bF)],
         stickers=[("NOOOO", 0.2, 2.2, 330, 680, "#ff6b6b", 150)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] best pizzas in the world.")], pre=0.9,
         actors=[bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [0.7, 600]], y=1600, size=1100),
                 kat([[0, K(eyes="teary", mouth="o", look=1)], [1.6, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kF)],
         stickers=[("ta-da!", 1.8, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(1.6, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 11. ugly ornament (him guilty)
S = dict(set="xmas", bg="#cdb4db")
build("ugly_ornament", "when he hides your homemade ornament 🎄", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, 330, 1160), lines=[("kat", "[excited] i made us an ornament!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hold="star", bounce=0.9, look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)],
         stickers=[("*handmade*", 0.3, 2.6, 330, 700, "#ffd23f", 120)]),
    dict(S, dur_min=1.4, cam=cam(1.0, 1.06, *WF),
         actors=[kat([[0, K(eyes="happy", mouth="w", look=-1)]], **kF), bf([[0, K(eyes="open", mouth="o", look=1)]], **bF)],
         stickers=[("*next day*", 0.2, 1.4, 555, 700, "#ffffff", 120)], sfx=[(0.2, "whoosh", 0.4)]),
    dict(S, dur_min=2.2, cam=crash(*KF, shake=[[0, 0.9], [2, 0.6]]), lines=[("kat", "[gasps] where is my baby?!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0)]], **kF), bf([[0, K(eyes="open", mouth="o", look=1)]], **bF)],
         stickers=[("NOOOO", 0.2, 2.2, 330, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *BFF, shake=SH), lines=[("bf", "[nervous laugh] i was... saving it.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf(dart(hold="star"), **bF)],
         stickers=[("*evidence*", 0.2, 2.6, 780, 680, "#ffd23f", 120)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WF), lights_on=1.6, star_at=1.6, lines=[("bf", "[softly] it goes at the very top.")],
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [1.6, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="open", mouth="smirk", hold="star", look=-1)], [1.6, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("ta-da!", 1.8, 4.0, 555, 680, "#ffd23f", 140)], sfx=[(1.6, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 12. xmas songs (Kat guilty)
S = dict(set="kitchen", bg="#ffe3bf", fg="counter")
build("xmas_songs", "tag the one singing xmas songs since nov 1st 🎶", [
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, 330, 990), lines=[("kat", "[excited] jingle jingle all the day!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hat="santa", bounce=1.0)]]), bf([[0, K(eyes="flat", mouth="w", look=-1)]])],
         stickers=[("~la la la~", 0.3, 2.8, 330, 700, "#ffd23f", 120)]),
    dict(S, dur_min=3.4, cam=cam(1.0, 1.06, *WC), lines=[("bf", "[sighs] it's been six weeks."), ("kat", "[nervous laugh] five and a half.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", hat="santa", look=1)], [1.8, K(eyes="open", mouth="wobble", hat="santa", look=1, extras=["sweat"])]]),
                 bf([[0, K(eyes="flat", mouth="w", ears=-1, look=-1)]])]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.5, 330, 990), lines=[("kat", "[sniffles] you don't like my singing?")],
         actors=[kat([[0, K(eyes="teary", mouth="wobble", hat="santa", ears=-1, look=1)]]), bf([[0, K(eyes="open", mouth="wobble", look=-1, extras=["sweat"])]])],
         sfx=[(0.1, "sting", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[sleepy] jingle jingle... all the way.")], pre=0.6,
         actors=[kat([[0, K(eyes="teary", mouth="o", hat="santa", look=1)], [1.4, K(eyes="happy", mouth="open", hat="santa", blush="big", look=1, bounce=1.0, extras=["hearts"])]]),
                 bf([[0, K(eyes="closed", mouth="smirk", hat="santa", look=-1, extras=["hearts"])]])],
         stickers=[("duet!", 1.4, 3.8, 555, 680, "#ff9fb5", 140)], sfx=[(1.4, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 13. gift shopping (him guilty)
S = dict(set="living", bg="#cad8f3")
bags = [dict(kind="bag", x=[[0, 560]], y=[[0, 1620]], s=[[0, 0.9]], color="#ff8fab"),
        dict(kind="bag", x=[[0, 1010]], y=[[0, 1620]], s=[[0, 0.9]], color="#7fd6ff"),
        dict(kind="bag", x=[[0, 640]], y=[[0, 1640]], s=[[0, 0.5]], color="#ffd23f")]
build("gift_shopping", "when he goes shopping for your gift 🛍️", [
    dict(S, dur_min=3.2, cam=cam(1.0, 1.06, *WF), props=bags,
         lines=[("kat", "[excited] did you get my present?"), ("bf", "[confident] of course.")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=0.9, look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)]),
    dict(S, dur_min=2.6, cam=cam(1.0, 1.06, *WF), props=bags,
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", hold="phone")], [1.3, K(eyes="happy", mouth="smirk", hold="gift")]], **bF)],
         stickers=[("game: for him", 0.3, 1.3, 555, 680, "#ffffff", 110), ("hoodie: for him", 1.3, 2.6, 555, 680, "#ffffff", 110, 4)],
         sfx=[(0.3, "pop", 0.4), (1.3, "pop", 0.4)]),
    dict(S, dur_min=2.2, cam=crash(*KF, shake=[[0, 0.9], [2, 0.6]]), lines=[("kat", "[gasps] where's mine?!")],
         actors=[kat([[0, K(eyes="open", mouth="open", shake=1.0)]], **kF), bf([[0, K(eyes="open", mouth="wobble")]], **bF)],
         sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=1.6, cam=cam(2.1, 2.3, *BFF, shake=SH), props=bags,
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf(dart(n=5), **bF)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WF), props=bags, lines=[("bf", "[softly] smallest bag. biggest gift.")],
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [2.0, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="open", mouth="smirk", hold="gift", look=-1)], [2.0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("*necklace*", 2.0, 4.0, 555, 680, "#ffd23f", 140)], sfx=[(2.0, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 14. xmas spirit loading (no one guilty)
sk = build("xmas_spirit_loading", "her christmas spirit loading ⏳", [
    dict(set="night", bg="#cdb4db", dur_min=2.8, cam=cam(1.8, 1.9, 540, 1180), lines=[("kat", "[sighs] it doesn't feel like christmas.")],
         actors=[kat([[0, K(eyes="flat", mouth="sad", ears=-1, extras=["rain"])]], x=540, y=1600, size=1000)]),
    dict(set="living", bg="#ffe3bf", dur_min=2.6, cam=cam(1.0, 1.06, *WF), pre=1.0, lines=[("bf", "cocoa?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)], [1.6, K(eyes="happy", mouth="w", hold="mug", look=1)]], **kF),
                 bf([[0, K(eyes="open", mouth="smirk", hold="mug", look=-1)]], x=[[0, 1250], [0.9, 780]], walk=[[0, 1], [0.9, 0]], y=1600, size=1100)],
         sfx=[(1.6, "ding", 0.4)]),
    dict(set="snowy", bg="#cad8f3", snow=True, dur_min=2.4, cam=cam(1.0, 1.08, 555, 1180), lines=[("kat", "[gasps] snow!")],
         actors=[kat([[0, K(eyes="open", mouth="open", look=1, bounce=1.0)]], **kk), bf([[0, K(eyes="happy", mouth="smirk", look=-1)]], **bb)]),
    dict(set="xmas", bg="#f7cddc", dur_min=3.8, cam=cam(1.05, 1.15, *WF), lights_on=0.2, star_at=0.2, lines=[("bf", "[softly] merry christmas, babe.")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hat="santa", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", hat="santa", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("ta-da!", 1.0, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(0.2, "tada", 0.4)]),
])
if sk:
    d = [s["dur"] for s in sk["shots"]]
    a, b, c = d[0], d[0] + d[1], d[0] + d[1] + d[2]
    sk["overlays"] = [dict(kind="loading", label="christmas spirit", t0=0, t1=sum(d),
                           keys=[[0, 0], [a, 12], [b - 0.3, 47], [c - 0.3, 83], [c + 0.4, 100]])]
    json.dump(sk, open("kat2/xmas_spirit_loading.json", "w"), indent=1)
