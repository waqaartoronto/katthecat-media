"""Kat 2.0 batch 5: 14 skits (Dec 25 12:00 - Dec 31 19:30). Usage: python3 build_dec25.py [slug ...]"""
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
    lo = {"resolution_lists": 860}.get(slug, 860 if len(caption) > 40 else 750)
    for sh in shots:
        sh["stickers"] = [tuple(st[:4]) + (max(st[4], lo) if st[4] < 1000 else st[4],) + tuple(st[5:]) for st in sh.get("stickers", [])]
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


CL = lambda text, text2="12:00", switch=99, x=780, y=620: dict(kind="clock", x=[[0, x]], y=[[0, y]], s=[[0, 0.55]], text=text, text2=text2, switch=switch)

# ---------------------------------------------------------------- 1. hinted 3 months (Kat guilty)
S = dict(set="xmas", bg="#f7cddc")
build("hinted_3_months", "when she hinted for 3 months 🎁", [
    dict(S, dur_min=3.4, cam=cam(2.0, 2.2, *KF), lines=[("kat", "[whispers] i really love that locket...")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)],
         stickers=[("*october*", 0.2, 1.2, 330, 700, "#ffd23f", 110), ("*november*", 1.2, 2.2, 330, 700, "#ffd23f", 110),
                   ("*december*", 2.2, 3.4, 330, 700, "#ffd23f", 110), ("*hint #47*", 0.4, 3.4, 330, 1700, "#ffffff", 100, 0)],
         sfx=[(0.2, "ding", 0.35), (1.2, "ding", 0.35), (2.2, "ding", 0.35)]),
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[sleepy] what locket?")],
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)]),
    dict(S, dur_min=1.8, cam=crash(*KF, shake=[[0, 1.0], [1.8, 0.7]]),
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]], **kF), bf([[0, K(eyes="open", mouth="smirk")]], **bF)],
         stickers=[("NOOOO", 0.1, 1.8, 330, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.6, cam=cam(1.05, 1.15, *WF), lights_on=0.3, props=[G(555, 1700, 0.9, t1=1.4)],
         lines=[("kat", "[gasps] it's the locket!"), ("bf", "[softly] heard you the first time.")], pre=1.4,
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [1.4, K(eyes="cry", mouth="open", hold="heart", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1)], [1.4, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("swoon", 2.6, 4.6, 555, 680, "#ff9fb5", 130)], sfx=[(0.3, "pop", 0.4), (1.4, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 2. dinner loading (him guilty)
S = dict(set="kitchen", bg="#ffe3bf", fg="counter")
PL = lambda n: [dict(kind="plate", x=[[0, 780]], y=[[0, 1400 - i * 40]], s=[[0, 0.9]]) for i in range(n)]
sk = build("dinner_loading", "him after christmas dinner ⏳", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *BC), props=PL(1), lines=[("bf", "[confident] i'm not even full.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", hat="santa", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", look=-1)]])]),
    dict(S, dur_min=2.8, cam=cam(2.1, 2.4, *BC, shake=SH), props=PL(5), lines=[("bf", "[sighs] okay. one more plate.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hat="santa", look=1)]]), bf(dart(sweat="sweat"))],
         stickers=[("*evidence*", 0.3, 2.8, 780, 680, "#ffd23f", 120)], sfx=[(0.2, "pop", 0.4), (0.6, "boing", 0.4)]),
    dict(set="living", bg="#ffe3bf", fg="sofa", dur_min=2.6, cam=crash(720, 1200, shake=[[0, 0.8], [2.6, 0.5]]), lines=[("bf", "[sleepy] never eating again.")], pre=0.5,
         actors=[bf([[0, dict(pose="lie", eyes="closed", mouth="o", extras=["zzz"])]], x=720, y=1480, size=1100)],
         stickers=[("*120%*", 0.2, 2.6, 720, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(set="living", bg="#ffe3bf", fg="sofa", dur_min=4.4, cam=cam(1.05, 1.15, 550, 1150),
         props=[dict(kind="cookie_tray", x=[[0, 555]], y=[[0, 1480]], s=[[0, 0.55]])],
         lines=[("kat", "[softly] i made your favorite..."), ("bf", "[excited] dessert has a different stomach.")], pre=0.4,
         actors=[kat([[0, K(eyes="happy", mouth="w", hat="santa", look=1)], [2.6, K(eyes="happy", mouth="open", hat="santa", blush="big", look=1, extras=["hearts"])]], **k20),
                 bf([[0, dict(pose="lie", eyes="closed", mouth="w")], [1.6, K(eyes="happy", mouth="open", look=-1, bounce=1.0, extras=["hearts"])]], **b20)],
         stickers=[("ta-da!", 1.8, 4.4, 550, 680, "#ffd23f", 140)], sfx=[(1.6, "boing", 0.45), (2.6, "tada", 0.4)]),
])
if sk:
    sk["_slug"] = "dinner_loading"; loading(sk, "full...", [0, 60, 120, 120])

# ---------------------------------------------------------------- 3. soft launch (Kat guilty)
S = dict(set="living", bg="#e4d5f6", fg="sofa")
build("soft_launch", "when she soft launches him 📸", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[giggles] posted you!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", hold="phone", bounce=0.8, look=1)]], **k20), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **b20)],
         stickers=[("*new post: just a paw*", 0.2, 2.4, 540, 700, "#ffffff", 90, 0)], sfx=[(0.2, "ding", 0.4)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.3, *BS), lines=[("bf", "that's my elbow, babe.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", hold="phone", look=1)]], **k20), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **b20)]),
    dict(S, dur_min=2.2, cam=crash(*BS, shake=[[0, 0.9], [2.2, 0.6]]), lines=[("bf", "[gasps] am i a secret?!")],
         actors=[kat([[0, K(eyes="open", mouth="o", hold="phone", look=1)]], **k20), bf([[0, K(eyes="teary", mouth="open", look=-1, shake=0.8)]], **b20)],
         sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *KS, shake=SH), lines=[("kat", "[nervous laugh] it's called a soft launch!")],
         actors=[kat(dart(hold="phone"), **k20), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **b20)],
         stickers=[("*sweating*", 0.2, 2.6, 380, 700, "#9fd8ff", 120)], sfx=[(0.3, "gulp", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, 550, 1150), lines=[("bf", "[softly] ...hard launch.")], pre=1.4,
         actors=[kat([[0, K(eyes="happy", mouth="w", hold="phone", look=1)], [1.2, K(eyes="happy", mouth="open", blush="big", look=1, extras=["hearts"])]], **k20),
                 bf([[0, K(eyes="open", mouth="o", look=-1)], [1.2, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **b20)],
         stickers=[("mine <3", 0.3, 3.8, 550, 680, "#ff9fb5", 140)], sfx=[(0.3, "ding", 0.4), (1.2, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 4. man cold (him guilty)
S = dict(set="bedroom", bg="#cad8f3", fg="blanket")
build("man_cold", "him with a cold vs me with a cold 🤧", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[sniffles] i'm fine. going to work.")],
         actors=[kat([[0, K(eyes="squeeze", mouth="o")], [0.6, K(eyes="open", mouth="w", look=1)]])],
         stickers=[("*me with a cold*", 0.1, 2.6, 540, 680, "#ffffff", 110, 0)], sfx=[(0.1, "boing", 0.35)]),
    dict(S, dur_min=2.8, cam=crash(*BC, shake=[[0, 0.9], [2.8, 0.6]]), lines=[("bf", "[crying] tell my mom... i loved her.")],
         actors=[bf([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1, hold="mug")]])],
         stickers=[("*him with a cold*", 0.1, 2.8, 540, 680, "#ffffff", 110, 0), ("*DYING*", 0.6, 2.8, 540, 1720, "#ff6b6b", 130)],
         sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.0, cam=crash(*KC), lines=[("kat", "it's a sniffle.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="cry", mouth="o", hold="mug", look=-1)]])],
         stickers=[("*0.1°*", 0.3, 2.0, 330, 680, "#ffd23f", 130)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *BC, shake=SH), lines=[("bf", "[nervous laugh] ...a big sniffle?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf(dart(hold="mug"))], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WC), lines=[("kat", "[softly] fine. soup's coming.")], pre=0.4,
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1, extras=["hearts"])]], x=[[0, 330], [0.6, 420]]),
                 bf([[0, K(eyes="teary", mouth="o", hold="mug", look=-1)], [1.8, K(eyes="happy", mouth="smirk", hold="mug", look=-1, extras=["hearts"])]])],
         stickers=[("swoon", 1.8, 3.6, 555, 680, "#ff9fb5", 130)], sfx=[(1.8, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 5. still love me call (Kat guilty)
lapw = dict(kind="laptop", x=[[0, 640]], y=[[0, 1380]], s=[[0, 0.7]], screen="#e8f3ff")
build("still_love_me_call", "when she calls just to ask if you still love her 📞", [
    dict(set="night", bg="#f9d9e6", fg="blanket", dur_min=2.4, cam=cam(1.8, 2.0, 540, 1030), lines=[("kat", "[softly] i know you're busy...")],
         actors=[kat([[0, K(eyes="teary", mouth="w", hold="phone")]], x=540)], sfx=[(0.1, "ding", 0.4)]),
    dict(set="kitchen", bg="#cad8f3", fg="counter", dur_min=2.4, cam=cam(1.6, 1.8, 540, 1100), props=[lapw], lines=[("bf", "[sighs] babe, it's been four minutes.")],
         actors=[bf([[0, K(eyes="flat", mouth="w", hold="phone", look=1)]], x=420)],
         stickers=[("*meeting*", 0.2, 2.4, 760, 700, "#ffd23f", 110)]),
    dict(set="night", bg="#f9d9e6", fg="blanket", dur_min=2.4, cam=crash(540, 1030, z=2.0, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[crying] but do you STILL love me?")],
         actors=[kat([[0, K(eyes="cry", mouth="open", hold="phone", shake=1.0, ears=-1)]], x=540)],
         stickers=[("NOOOO", 0.2, 2.4, 540, 680, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(set="kitchen", bg="#cad8f3", fg="counter", dur_min=2.4, cam=cam(2.0, 2.3, 420, 1030, shake=SH), props=[lapw], lines=[("bf", "[whispers] ...yes. obviously.")],
         actors=[bf(dart(hold="phone", sweat="sweat"), x=420)], sfx=[(0.2, "gulp", 0.4)]),
    dict(set="night", bg="#f9d9e6", fg="blanket", dur_min=3.0, cam=cam(1.3, 1.4, 540, 1150), lines=[("kat", "[excited] say it louder!")], pre=0.3,
         actors=[kat([[0, K(eyes="happy", mouth="open", hold="phone", blush="big", bounce=1.2, extras=["hearts", "sparkles"])]], x=540)],
         stickers=[("*on speaker*", 0.3, 3.0, 540, 1750, "#ff9fb5", 130)], sfx=[(0.3, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 6. what day is it (him guilty)
S = dict(set="living", bg="#d5e9cf", fg="sofa")
c6 = dict(kind="clock", x=[[0, 300]], y=[[0, 600]], s=[[0, 0.5]], text="???", switch=99)
c6b = dict(c6, text="mon?", text2="fri?", switch=0.6)
build("what_day_is_it", "him between christmas and new year 🛋️", [
    dict(S, dur_min=2.6, cam=cam(1.5, 1.6, 650, 1200), stickers=[("*what day?*", 0.3, 2.6, 650, 850, "#ffd23f", 110), ("*day 3 in pajamas*", 0.2, 2.6, 650, 1760, "#ffffff", 100, 0)], props=[dict(kind="half_cookie", x=[[0, 560]], y=[[0, 1420]], s=[[0, 0.8]])],
         lines=[("bf", "[sleepy] babe... what day is it?")],
         actors=[bf([[0, dict(pose="lie", eyes="flat", mouth="w")]], **b20)]),
    dict(S, dur_min=1.8, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[giggles] saturday.")],
         actors=[kat([[0, K(eyes="happy", mouth="smirk", look=1)]], **k20), bf([[0, dict(pose="lie", eyes="flat", mouth="w")]], **b20)]),
    dict(S, dur_min=2.4, cam=crash(650, 1250, z=1.8, shake=[[0, 0.9], [2.4, 0.6]]), lines=[("bf", "[gasps] what's a saturday?")],
         actors=[bf([[0, K(eyes="open", mouth="open", look=-1, shake=0.8)]], **b20)],
         stickers=[("*mon?*", 0.3, 2.4, 300, 850, "#ffd23f", 110), ("*fri?*", 0.8, 2.4, 800, 850, "#ffd23f", 110), ("*crumbs*", 0.4, 2.4, 650, 1760, "#ff6b6b", 110)], sfx=[(0.05, "sting", 0.45), (0.6, "boing", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, 550, 1150), lines=[("kat", "[yawns] ...who cares.")], pre=0.6,
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)], [0.6, K(eyes="closed", mouth="w", look=1, extras=["hearts", "zzz"])]], x=[[0, 380], [0.6, 470]], y=1570, size=950),
                 bf([[0, dict(pose="lie", eyes="closed", mouth="w", extras=["hearts", "zzz"])]], **b20)],
         stickers=[("swoon", 1.6, 3.6, 550, 680, "#ff9fb5", 130)], sfx=[(1.2, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 7. resolution lists (him guilty)
S = dict(set="bedroom", bg="#ffe3bf")
LST = [("1. gym 2. read 3. yoga", 0.3, 3.2, 555, 860, "#ffffff", 75, 0), ("... 47. glow up", 0.6, 3.2, 555, 950, "#ffffff", 80, 0)]
build("resolution_lists", "his new year's resolutions vs mine 📝", [
    dict(S, dur_min=3.2, cam=cam(1.0, 1.06, *WF), lines=[("kat", "[confident] forty seven goals. you?")],
         actors=[kat([[0, K(eyes="open", mouth="smirk", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)],
         stickers=LST, sfx=[(0.2, "ding", 0.35)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[sleepy] just one.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="smirk", look=-1)]], **bF)],
         stickers=[("1.", 0.2, 2.0, 780, 700, "#ffffff", 140, 0)]),
    dict(S, dur_min=2.2, cam=crash(*KF, shake=[[0, 0.9], [2.2, 0.6]]), lines=[("kat", "[gasps] ONE?! is it nap?")],
         actors=[kat([[0, K(eyes="flat", mouth="open", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk")]], **bF)],
         sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BFF, shake=SH), lines=[("bf", "[nervous laugh] ...it might be nap.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf(dart(), **bF)],
         stickers=[("*guilty*", 0.2, 2.4, 780, 700, "#ff6b6b", 120)], sfx=[(0.3, "gulp", 0.4)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lines=[("kat", "[crying] that's cheating!")], pre=1.2,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.0, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("1. love her more", 0.2, 3.8, 555, 680, "#ff9fb5", 95, 0)], sfx=[(0.2, "pop", 0.4), (1.0, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 8. nye outfit loading (Kat guilty)
S = dict(set="bedroom", bg="#e4d5f6")
BG8 = lambda n: [dict(kind="bag", x=[[0, 120 + (i % 4) * 110]], y=[[0, 1720 - (i // 4) * 120]], s=[[0, 0.7]], color=c)
                 for i, c in enumerate((["#ff8fab", "#9ec5ff", "#cdb4db"] * 3)[:n])]
sk = build("nye_outfit_loading", "her picking a new year's eve outfit ⏳", [
    dict(S, dur_min=2.4, cam=cam(1.0, 1.06, *WF), props=BG8(1), lines=[("kat", "[excited] five minutes, babe!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=0.9, look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", bowtie=True, look=-1)]], **bF)],
         sfx=[(0.2, "pop", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(1.0, 1.06, *WF), props=BG8(5), lines=[("bf", "[sleepy] you said that at six.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **kF), bf([[0, K(eyes="closed", mouth="w", bowtie=True, extras=["zzz"])]], **bF)],
         stickers=[("*outfit #23*", 0.2, 2.6, 330, 700, "#ffd23f", 110)], sfx=[(0.1, "pop", 0.4), (0.4, "pop", 0.4)]),
    dict(S, dur_min=2.2, cam=crash(*KF, shake=[[0, 1.0], [2.2, 0.7]]), props=BG8(9), lines=[("kat", "[crying] i have NOTHING to wear!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1, extras=["sweat"])]], **kF), bf([[0, K(eyes="open", mouth="o", bowtie=True)]], **bF)],
         stickers=[("*sweating*", 0.2, 2.2, 330, 700, "#9fd8ff", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), props=BG8(9), lines=[("bf", "[softly] the first one. like always.")], pre=0.4,
         actors=[kat([[0, K(eyes="teary", mouth="o", bowtie=True, look=1)], [2.2, K(eyes="happy", mouth="w", bowtie=True, blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", bowtie=True, look=-1, extras=["hearts"])]], **bF)],
         stickers=[("ta-da!", 2.2, 3.8, 555, 680, "#ffd23f", 140)], sfx=[(2.2, "tada", 0.4)]),
])
if sk:
    sk["_slug"] = "nye_outfit_loading"; loading(sk, "outfit...", [0, 38, 77, 100])

# ---------------------------------------------------------------- 9. shrunk sweater (him guilty)
S = dict(set="kitchen", bg="#cad8f3", fg="counter")
build("shrunk_sweater", "when he washes your favorite sweater 🧺", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[confident] did all the laundry!")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]]), bf([[0, K(eyes="happy", mouth="smirk", bounce=0.6, look=-1)]])], sfx=[(0.1, "whoosh", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[gasps] where's my sweater?")],
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", look=-1)]])]),
    dict(S, dur_min=2.6, cam=crash(*KC, shake=[[0, 1.0], [2.6, 0.7]]), lines=[("kat", "[crying] it's a KITTEN sweater now!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]]), bf([[0, K(eyes="open", mouth="wobble")]])],
         stickers=[("*tiny sweater*", 0.1, 2.6, 330, 1700, "#ffd23f", 120), ("NOOOO", 0.2, 2.6, 330, 780, "#ff6b6b", 150)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BC, shake=SH), lines=[("bf", "[nervous laugh] ...for your ornament?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf(dart())],
         stickers=[("*evidence*", 0.2, 2.4, 780, 680, "#ffd23f", 120)], sfx=[(0.3, "gulp", 0.4)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] ordered two. just in case.")], pre=0.6,
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [2.2, K(eyes="happy", mouth="open", blush="big", look=1, extras=["hearts", "sparkles"])]]),
                 bf([[0, K(eyes="open", mouth="smirk", hold="gift", look=-1)], [2.2, K(eyes="happy", mouth="smirk", hold="gift", look=-1, extras=["hearts"])]])],
         stickers=[("ta-da!", 2.2, 4.0, 555, 680, "#ffd23f", 140)], sfx=[(0.4, "pop", 0.4), (2.2, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 10. snowman of her (him guilty)
S = dict(set="snowy", bg="#d5e9cf", snow=True)
SNM = lambda s=1.0, t0=0: dict(kind="snowman", x=[[0, 555]], y=[[0, 1720]], s=[[0, s]], t0=t0)
build("snowman_of_her", "when he builds a snowman of you ⛄", [
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BN), lines=[("bf", "[excited] babe! come see!")],
         actors=[kat([[0, K(eyes="open", mouth="w", hat="santa", look=1)]], **kk), bf([[0, K(eyes="happy", mouth="open", bounce=0.8, look=-1)]], **bb)],
         sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.4, cam=cam(1.0, 1.06, 555, 1180), lines=[("kat", "[gasps] is that... me?")],
         actors=[kat([[0, K(eyes="open", mouth="o", hat="santa", look=1)]], x=200, y=1600, size=850), bf([[0, K(eyes="happy", mouth="smirk", look=-1)]], x=900, y=1600, size=1000)],
         props_back=[SNM(0.9)], stickers=[("*pink ears*", 0.4, 2.4, 555, 1150, "#ff9fb5", 90)]),
    dict(S, dur_min=2.2, cam=cam(1.0, 1.06, 555, 1180, shake=[[0, 0.8], [2.2, 0.4]]), lines=[("kat", "why is it so round?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hat="santa", look=1)]], x=200, y=1600, size=850), bf([[0, K(eyes="open", mouth="wobble", look=-1)]], x=900, y=1600, size=1000)],
         props_back=[SNM(1.15)], stickers=[("*very round*", 0.3, 2.2, 555, 700, "#ffd23f", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *BN, shake=SH), lines=[("bf", "[nervous laugh] ...snow is round!")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hat="santa", look=1)]], **kk), bf(dart(), **bb)], sfx=[(0.3, "gulp", 0.4)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, 555, 1180), lines=[("bf", "[softly] most beautiful one i've built.")], pre=0.5,
         actors=[kat([[0, K(eyes="teary", mouth="o", hat="santa", look=1)], [2.4, K(eyes="happy", mouth="w", hat="santa", blush="big", look=1, extras=["hearts"])]], **kk),
                 bf([[0, K(eyes="happy", mouth="smirk", hold="heart", look=-1, extras=["hearts"])]], **bb)],
         stickers=[("my favorite <3", 0.4, 4.0, 555, 680, "#ff9fb5", 130, 0)], sfx=[(2.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 11. countdown practice (Kat guilty)
S = dict(set="living", bg="#f7cddc")
build("countdown_practice", "when she practices the new year's countdown all day 🎆", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *KF), stickers=[("*2:14 pm*", 0.1, 2.6, 330, 760, "#ff6b6b", 120, 0)], lines=[("kat", "[shouting] ten! nine! eight!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)],
         sfx=[(0.3, "ding", 0.35), (0.9, "ding", 0.35), (1.5, "ding", 0.35)]),
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[sleepy] babe, it's two pm.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)]),
    dict(set="kitchen", bg="#f7cddc", fg="counter", dur_min=2.6, cam=cam(2.0, 2.2, 540, 1090), lines=[("kat", "[excited] three! two! ONE!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.2, extras=["sparkles"])]], x=540)],
         stickers=[("*practice #12*", 0.2, 2.6, 540, 700, "#ffd23f", 120)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=[[0, 0.8], [2.4, 0.5]]), lines=[("bf", "[sighs] you know it happens once?")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.2, cam=cam(1.05, 1.15, *WF), lines=[("kat", "[nervous laugh] i need the kiss timing perfect."), ("bf", "[softly] practice.")],
         actors=[kat([[0, K(eyes="open", mouth="wobble", look=1, extras=["sweat"])], [2.8, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="open", mouth="smirk", look=-1)], [2.6, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [2.6, 600]], y=1600, size=1100)],
         stickers=[("*smooch*", 2.8, 4.2, 555, 680, "#ff9fb5", 130)], sfx=[(0.3, "gulp", 0.35), (2.8, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 12. innocent me (Kat guilty)
S = dict(set="night", bg="#cdb4db", fg="blanket")
build("innocent_me", "poor innocent me 😇", [
    dict(S, dur_min=3.0, cam=cam(1.6, 1.7, 540, 1100), lines=[("kat", "[sniffles] he's so mean to me.")],
         actors=[kat([[0, K(eyes="teary", mouth="wobble")]], x=540)],
         stickers=[("my bf teasing me", 0.2, 3.0, 540, 1500, "#ffffff", 80, 0), ("my bf hiding snacks", 0.7, 3.0, 540, 1590, "#ffffff", 80, 0),
                   ("my bf being busy", 1.2, 3.0, 540, 1680, "#ffffff", 80, 0)],
         sfx=[(0.2, "pop", 0.35), (0.7, "pop", 0.35), (1.2, "pop", 0.35)]),
    dict(S, dur_min=1.6, cam=crash(540, 1090, z=2.2, shake=[[0, 0.6], [1.6, 0.3]]),
         actors=[kat([[0, K(eyes="happy", mouth="w", extras=["sparkles"])]], x=540)],
         stickers=[("*poor innocent me*", 0.1, 1.6, 540, 700, "#ffd23f", 110, 0)], sfx=[(0.05, "sting", 0.4)]),
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, *BC), props=[dict(kind="jar", empty=True, x=[[0, 960]], y=[[0, 1400]], s=[[0, 0.8]])],
         lines=[("bf", "[sighs] you ate my cookies. and my fries.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]]), bf([[0, K(eyes="flat", mouth="w", look=-1)]])],
         stickers=[("*evidence*", 0.3, 2.8, 780, 680, "#ffd23f", 120)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *KC, shake=SH), lines=[("kat", "[nervous laugh] ...innocent!")],
         actors=[kat(dart()), bf([[0, K(eyes="flat", mouth="w", look=-1)]])], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] guilty. still mine.")], pre=0.4,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.6, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [0.6, 600]])],
         stickers=[("swoon", 1.6, 3.6, 555, 680, "#ff9fb5", 130)], sfx=[(1.6, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 13. stay up till midnight (him guilty)
S = dict(set="night", bg="#cad8f3")
build("stay_up_midnight", "when he says he'll stay up till midnight 😴", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BFF), stickers=[("*9:00 pm*", 0.2, 2.4, 555, 1720, "#ff6b6b", 110, 0)], lines=[("bf", "[confident] wide awake. all night.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", hold="mug", look=-1)]], **bF)]),
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BFF), stickers=[("*11:30 pm*", 0.1, 2.4, 555, 1720, "#ff6b6b", 110, 0)], lines=[("bf", "[yawns] still... awake.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="o", hold="mug", extras=["zzz"])]], **bF)],
         sfx=[(0.1, "ding", 0.35)]),
    dict(S, dur_min=2.2, cam=cam(1.0, 1.06, *WF, shake=SH), lines=[("kat", "[crying] you PROMISED!")], pre=0.6,
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]], **kF), bf([[0, dict(pose="lie", eyes="closed", mouth="o", extras=["zzz"])]], **bF)],
         stickers=[("*11:58 pm*", 0.1, 2.2, 555, 1720, "#ff6b6b", 110, 0), ("NOOOO", 0.3, 2.2, 330, 900, "#ff6b6b", 130)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=[[0, 0.8], [2.4, 0.5]]), stickers=[("*11:59 pm*", 0.1, 2.4, 555, 1720, "#ff6b6b", 110, 0)], lines=[("bf", "[nervous laugh] i was resting my eyes!")],
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)]], **kF), bf(dart(n=8, sweat="sweat"), **bF)], sfx=[(0.05, "boing", 0.45)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WF), lines=[("kat", "[giggles] you made it.")], pre=1.4,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.2, K(eyes="happy", mouth="open", blush="big", look=1, extras=["hearts", "sparkles"])]], **kF),
                 bf([[0, K(eyes="open", mouth="smirk", look=-1)], [1.2, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("*12:00*", 1.2, 3.6, 555, 1720, "#7ad67a", 120, 0), ("ta-da!", 1.2, 3.6, 555, 880, "#ffd23f", 120)], sfx=[(1.2, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 14. nye 11:59 (Kat guilty)
S = dict(set="night", bg="#cad8f3")
build("nye_1159", "me at 11:59pm on new year's eve 🎆", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KF), stickers=[("*11:59 pm*", 0.1, 2.4, 555, 1720, "#ff6b6b", 110, 0)], lines=[("kat", "[excited] last kiss of 2026!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.0, look=1)]], **kF), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **bF)],
         sfx=[(0.1, "ding", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(1.3, 1.4, *WF), stickers=[("*11:59 pm*", 0.0, 2.0, 555, 1720, "#ff6b6b", 110, 0)], lines=[("bf", "[smirk] okay.")], pre=0.7,
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1, extras=["hearts"])]], x=[[0, 330], [0.4, 450]], y=1600, size=950),
                 bf([[0, K(eyes="happy", mouth="smirk", blush="big", look=-1, extras=["hearts"])]], **bF)], sfx=[(0.4, "pop", 0.4)]),
    dict(set="xmas", bg="#cad8f3", lights_on=0.2, dur_min=2.4, cam=crash(*KF, shake=[[0, 0.8], [2.4, 0.5]]), stickers=[("*12:00*", 0.15, 2.4, 555, 1720, "#7ad67a", 120, 0)],
         lines=[("kat", "[shouting] first kiss of 2027!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.2, extras=["sparkles"])]], **kF), bf([[0, K(eyes="open", mouth="o", look=-1)]], **bF)],
         sfx=[(0.1, "whoosh", 0.4), (0.2, "sting", 0.4)]),
    dict(set="xmas", bg="#cad8f3", lights_on=0, dur_min=2.2, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[sleepy] ...that's two kisses.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)]),
    dict(set="xmas", bg="#f7cddc", lights_on=0, star_at=0, dur_min=4.6, cam=cam(1.05, 1.15, *WF),
         lines=[("kat", "[crying] and one for every day!"), ("bf", "[softly] happy new year, my moon.")], pre=0.3,
         actors=[kat([[0, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **bF)],
         stickers=[("happy new year <3", 0.3, 4.6, 555, 760, "#ffd23f", 95, 0)], sfx=[(0.3, "tada", 0.4)]),
])
