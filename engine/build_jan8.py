"""Kat 2.0 batch 7: 7 skits (Jan 8 12:00 - Jan 11 12:00). Usage: python3 build_jan8.py [slug ...]"""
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
    lo = {"our_2026_recap": 860}.get(slug, 860 if len(caption) > 40 else 750)
    for sh in shots:  # batch 7: top stickers covered faces/caption -> move to the empty bottom strip
        sts = sh.get("stickers", [])
        low = 1580 if any(st[4] >= 1000 for st in sts) else 1700
        sts = [(st[0], st[1], st[2], 540 if len(st[0]) > 10 else st[3]) + tuple(st[4:]) for st in sts]
        sh["stickers"] = [tuple(st[:4]) + ((low if st[4] < 1000 else st[4]),) + tuple(st[5:]) for st in sts]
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
T = lambda txt, a, b, col="#ff6b6b", size=110: (txt, a, b, 555, 1720, col, size, 0)
HAP = lambda t, **kw: [t, K(eyes="happy", mouth="smirk", extras=["hearts"], **kw)]

# ---------------------------------------------------------------- 1. nonchalant (him guilty)
S = dict(set="living", bg="#cad8f3", fg="sofa")
build("nonchalant", "when he tries to act nonchalant 😎", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[excited] babe! notice anything?")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.0, look=1, extras=["sparkles"])]], **k20), bf([[0, K(eyes="open", mouth="w", hold="phone")]], **b20)],
         stickers=[("*new bow*", 0.2, 2.4, 380, 800, "#ff9fb5", 120)], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[confident] oh. hey. cool.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **k20), bf([[0, K(eyes="flat", mouth="smirk", hold="phone")]], **b20)],
         stickers=[("*nonchalant*", 0.2, 2.0, 700, 800, "#ffffff", 100, 0)]),
    dict(S, dur_min=2.0, cam=cam(2.2, 2.4, *KS), lines=[("kat", "[sniffles] ...cool?")],
         actors=[kat([[0, K(eyes="teary", mouth="wobble", ears=-1, look=1)]], **k20)], sfx=[(0.1, "boing", 0.35)]),
    dict(S, dur_min=2.4, cam=crash(*BS, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("bf", "[whispers] she's SO pretty.")],
         actors=[kat([[0, K(eyes="teary", mouth="sad", ears=-1, look=-1)]], **k20), bf([[0, K(eyes="open", mouth="open", shake=1.0, hold="phone", extras=["hearts", "sweat_big"])]], **b20)],
         stickers=[("*nonchalant: 0%*", 0.2, 2.4, 700, 800, "#ff6b6b", 110)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.0, cam=cam(1.05, 1.15, 550, 1150), lines=[("kat", "[giggles] i heard that.")], pre=0.4,
         actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], x=[[0, 380], [0.4, 450]], y=1570, size=950),
                 bf([[0, K(eyes="flat", mouth="smirk", hold="phone", extras=["sweat"])], [1.4, K(eyes="happy", mouth="smirk", hold="phone", look=-1, extras=["hearts"])]], **b20)],
         stickers=[("swoon", 1.4, 3.0, 550, 800, "#ff9fb5", 130)], sfx=[(0.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 2. do whatever you want (him guilty)
S = dict(set="kitchen", bg="#ffe3bf", fg="counter")
BAG = [dict(kind="bag", x=[[0, 640]], y=[[0, 1400]], s=[[0, 0.8]], color="#ff6b6b")]
build("do_whatever", "when she says \"do whatever you want\" 🙂", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[softly] fine. do whatever you want.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="w", look=-1)]])]),
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[excited] pizza and games then!")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="happy", mouth="open", hold="phone", bounce=0.8)]])],
         stickers=[("*ordering pizza*", 0.2, 2.4, 700, 800, "#ffd23f", 100)], sfx=[(0.2, "ding", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*KC, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[gasps] you're actually DOING it?!")],
         actors=[kat([[0, K(eyes="flat", mouth="open", shake=1.0, ears=-1, look=1)]])],
         stickers=[("*test*", 0.2, 2.4, 330, 800, "#ff6b6b", 130)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BC, shake=SH), lines=[("bf", "[nervous laugh] ...that was a test?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf(dart(hold="phone"))],
         stickers=[("*failed?*", 0.2, 2.4, 700, 800, "#9fd8ff", 110)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WC), props=BAG, lines=[("bf", "[confident] i ordered both.")], pre=0.4,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.6, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts"])]]),
                 bf([HAP(0, look=-1)])],
         stickers=[("her favourite sushi", 0.4, 3.6, 555, 1720, "#ffffff", 80, 0), ("ta-da!", 1.6, 3.6, 555, 800, "#ffd23f", 130)], sfx=[(0.4, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 3. dream fight (Kat guilty, unfair)
S = dict(set="bedroom", bg="#e4d5f6", fg="blanket")
build("dream_fight", "when she's mad at you for a dream 😤", [
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[yawns] morning, babe.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="closed", mouth="open", look=-1)]])],
         stickers=[T("*7:00 am*", 0.0, 2.0, "#ffd23f")]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[softly] don't talk to me.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", ears=-1)]])]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *BC, shake=SH), lines=[("bf", "[nervous laugh] what did i do?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf(dart())],
         stickers=[("*guilty?*", 0.2, 2.2, 700, 800, "#9fd8ff", 110)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=2.8, cam=crash(*KC, shake=[[0, 1.1], [2.8, 0.8]]), lines=[("kat", "[crying] you left me for a PIGEON!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.1, ears=-1, look=1)]])],
         stickers=[("*in my dream*", 0.3, 2.8, 330, 800, "#ff6b6b", 110)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] dream me is an idiot. sorry."), ("kat", "[sniffles] ...forgiven.")], pre=0.4,
         actors=[kat([[0, K(eyes="teary", mouth="wobble", look=1)], [2.2, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], x=[[0, 330], [0.4, 440]]),
                 bf([HAP(0, look=-1)], x=[[0, 780], [0.4, 660]])],
         stickers=[("swoon", 2.2, 3.8, 555, 800, "#ff9fb5", 130)], sfx=[(2.2, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 4. come outside (Kat guilty, panics)
S = dict(set="bedroom", bg="#cdb4db")
N = dict(set="snowy", bg="#cad8f3", snow=True)
build("come_outside", "when he texts \"come outside\" 📱", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *KF), lines=[("kat", "[gasps] who texts \"come outside\"?!")],
         actors=[kat([[0, K(eyes="open", mouth="o", hold="phone")]], **kF)],
         stickers=[("him: come outside", 0.1, 2.6, 540, 860, "#ffffff", 70, 0)], sfx=[(0.05, "ding", 0.5)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *KF, shake=[[0, 0.8], [2.6, 0.8]]), lines=[("kat", "[nervous laugh] is he breaking up OUTSIDE?!")],
         actors=[kat(dart(hold="phone"), **kF)], stickers=[("*overthinking*", 0.2, 2.6, 330, 800, "#9fd8ff", 110)], sfx=[(0.2, "gulp", 0.4)]),
    dict(N, dur_min=2.2, cam=crash(*KN, shake=[[0, 1.0], [2.2, 0.8]]), lines=[("kat", "[crying] just say it!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.1, ears=-1, look=1)]], **kk)],
         stickers=[("*-18°*", 0.2, 2.2, 330, 800, "#9fd8ff", 140)], sfx=[(0.0, "whoosh", 0.45), (0.1, "sting", 0.45)]),
    dict(N, dur_min=2.8, cam=cam(2.0, 2.2, *BN), lines=[("bf", "[softly] your car's warm. and cocoa.")],
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)]], **kk), bf([[0, K(eyes="happy", mouth="smirk", hold="mug", look=-1)]], **bb)],
         stickers=[("car scraped + warm", 0.3, 2.8, 540, 860, "#ffffff", 70, 0)], sfx=[(0.3, "pop", 0.4)]),
    dict(N, dur_min=3.2, cam=cam(1.05, 1.15, 555, 1250), lines=[("kat", "[whispers] ...i overreacted.")], pre=0.4,
         actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", hold="mug", look=1, extras=["hearts"])]], x=[[0, 330], [0.4, 430]], y=1600, size=900),
                 bf([HAP(0, look=-1)], **bb)],
         stickers=[("swoon", 1.2, 3.2, 555, 800, "#ff9fb5", 130)], sfx=[(0.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 5. thinking about (him guilty)
S = dict(set="living", bg="#d5e9cf", fg="sofa")
build("thinking_about", "when she asks \"what are you thinking about?\" 💭", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[softly] what are you thinking about?")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], x=[[0, 380], [0.4, 440]], y=1570, size=950), bf([[0, K(eyes="open", mouth="w")]], **b20)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[sleepy] ...nothing.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **k20), bf([[0, K(eyes="flat", mouth="w", extras=["dots"])]], **b20)],
         stickers=[("*nothing*", 0.2, 2.0, 700, 800, "#ffffff", 110, 0)]),
    dict(S, dur_min=2.8, cam=crash(*KS, shake=[[0, 1.1], [2.8, 0.8]]), lines=[("kat", "[shouting] NOTHING?! is it another girl?!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.1, ears=-1, look=1, extras=["sweat_big"])]], **k20)],
         stickers=[("NOOOO", 0.3, 2.8, 380, 800, "#ff6b6b", 140)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BS, shake=SH), lines=[("bf", "[nervous laugh] it was a sandwich.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **k20), bf(dart())],
         stickers=[("*evidence: sandwich*", 0.3, 2.4, 650, 800, "#ffd23f", 90)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.2, cam=cam(1.05, 1.15, 550, 1150), lines=[("bf", "[softly] sharing it with you.")], pre=0.3,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.4, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **k20),
                 bf([HAP(0, look=-1, hold="heart")], **b20)],
         stickers=[("sandwich + you", 0.3, 3.2, 550, 1720, "#ff9fb5", 90, 0), ("hehe", 1.4, 3.2, 550, 800, "#ff9fb5", 130)], sfx=[(1.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 6. i'm not tired (Kat guilty)
S = dict(set="night", bg="#f9d9e6", fg="sofa")
build("not_tired", "when she says \"i'm not tired\" 😴", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[confident] i'm not tired. at all.")],
         actors=[kat([[0, K(eyes="open", mouth="smirk", bounce=0.8)]], **k20), bf([[0, K(eyes="open", mouth="w", look=-1)]], **b20)],
         stickers=[("*movie night*", 0.2, 2.4, 550, 800, "#ffd23f", 110), T("*9:00 pm*", 0.0, 2.4, "#ffffff")]),
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[sleepy] i'm totally... awake...")],
         actors=[kat([[0, K(eyes="squeeze", mouth="w")], [1.2, K(eyes="closed", mouth="o", ears=-1, extras=["zzz"])]], **k20)],
         stickers=[T("*9:04 pm*", 0.0, 2.6, "#ffffff")], sfx=[(1.2, "boing", 0.35)]),
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[whispers] four minutes. new record.")],
         actors=[kat([[0, K(eyes="closed", mouth="o", extras=["zzz"])]], **k20), bf([[0, K(eyes="flat", mouth="smirk", look=-1)]], **b20)]),
    dict(S, dur_min=2.4, cam=crash(*KS, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[gasps] i was resting my EYES!")],
         actors=[kat([[0, K(eyes="open", mouth="open", shake=1.0, look=1, extras=["sweat_big"])]], **k20)],
         stickers=[("*caught*", 0.2, 2.4, 380, 800, "#ff6b6b", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.2, cam=cam(1.05, 1.15, 550, 1150), lines=[("bf", "[softly] night, babe.")], pre=0.6,
         actors=[kat([[0, K(eyes="closed", mouth="w", blush="big", extras=["zzz", "hearts"])]], x=[[0, 380], [0.5, 480]], y=1570, size=950),
                 bf([HAP(0, look=-1)], x=[[0, 720], [0.5, 660]], y=1560, size=1100)],
         stickers=[("swoon", 1.2, 3.2, 550, 800, "#ff9fb5", 130)], sfx=[(0.6, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 7. save money (Kat guilty)
S = dict(set="kitchen", bg="#f9d9e6", fg="counter")
build("save_money", "when she says \"we need to save money\" 💸", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[confident] babe. no more fancy coffee.")],
         actors=[kat([[0, K(eyes="open", mouth="smirk")]]), bf([[0, K(eyes="open", mouth="w", hold="mug", look=-1)]])],
         stickers=[("*2027 budget*", 0.2, 2.4, 380, 800, "#ffd23f", 110)]),
    dict(S, dur_min=1.8, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[sighs] ...okay.")],
         actors=[bf([[0, K(eyes="teary", mouth="sad", hold="mug", ears=-1)]])]),
    dict(S, dur_min=2.4, cam=crash(*KC, shake=[[0, 1.0], [2.4, 0.7]]), props=[G(555, 1400, 0.8)], lines=[("kat", "[nervous laugh] that's... not mine.")],
         actors=[kat(dart())], stickers=[("*her 3rd blanket*", 0.1, 2.4, 540, 800, "#ff6b6b", 100)],
         sfx=[(0.0, "ding", 0.45), (0.25, "ding", 0.45), (0.6, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BC), props=[G(555, 1400, 0.8)], lines=[("bf", "[smirk] it has your name on it.")],
         actors=[kat([[0, K(eyes="open", mouth="wobble", look=1, extras=["sweat"])]]), bf([[0, K(eyes="flat", mouth="smirk", hold="mug", look=-1)]])],
         stickers=[("*evidence*", 0.3, 2.4, 700, 800, "#ffd23f", 120)], sfx=[(0.3, "gulp", 0.4)]),
    dict(set="living", bg="#f9d9e6", fg="blanket", dur_min=3.4, cam=cam(1.05, 1.15, *WC), lines=[("kat", "[giggles] it's for US. budget cuddles!")], pre=0.3,
         actors=[kat([[0, K(eyes="happy", mouth="open", blush="big", look=1, extras=["hearts"])]], x=[[0, 330], [0.4, 440]]),
                 bf([HAP(0, look=-1)], x=[[0, 780], [0.4, 660]])],
         stickers=[("ta-da!", 1.2, 3.4, 555, 800, "#ffd23f", 130)], sfx=[(1.2, "purr", 0.45)]),
])
