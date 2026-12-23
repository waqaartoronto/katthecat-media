"""Kat 2.0 batch 8: 7 skits (Jan 11 19:30 - Jan 14 19:30). Usage: python3 build_jan11.py [slug ...]"""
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
KS, BS = (320, 1225), (790, 1165)
WF, WC = (555, 1180), (555, 1100)
cookie_k = dict(kind="cookie", x=[[0, 330]], y=[[0, 1600]], s=[[0, 1]])
FL = dict(y=1600)
kF = dict(y=1600, size=950)
bF = dict(y=1600, size=1100)
k20 = dict(x=320, y=1570, size=950)
b20 = dict(x=790, y=1560, size=1100)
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

T = lambda txt, a, b, col="#ff6b6b", size=110: (txt, a, b, 555, 1720, col, size, 0)
HAP = lambda t, **kw: [t, K(eyes="happy", mouth="smirk", extras=["hearts"], **kw)]
ST = lambda txt, a, b, col="#ff6b6b", size=110: (txt, a, b, 540, 800, col, size)

# ---------------------------------------------------------------- 1. bedtime questions (Kat guilty)
S = dict(set="bedroom", bg="#cdb4db", fg="blanket")
SLP = K(eyes="closed", mouth="w", extras=["zzz"])
build("bedtime_questions", "my girl at bedtime", [
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[sleepy] night, babe.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]]), bf([[0, SLP]])], stickers=[T("*11:30 pm*", 0, 2.0, "#ffd23f")]),
    dict(S, dur_min=3.0, cam=cam(1.05, 1.2, *WC), lines=[("kat", "[whispers] did you lock the door?"), ("bf", "[sleepy] yes.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]]), bf([[0, SLP]])],
         stickers=[ST("*question #1*", 0.2, 9, "#ffffff")], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.8, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[whispers] do fish sleep?"), ("bf", "[sleepy] eyes open.")],
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)]])],
         stickers=[ST("*question #46*", 0.2, 9, "#9fd8ff")], sfx=[(0.1, "ding", 0.4)]),
    dict(S, dur_min=2.6, cam=crash(*KC, shake=[[0, 1.1], [2.6, 0.8]]), lines=[("kat", "[gasps] what if i forget how to SLEEP?!")],
         actors=[kat([[0, K(eyes="teary", mouth="open", shake=1.1, ears=-1, look=1, extras=["sweat_big"])]])],
         stickers=[T("*1:47 am*", 0.1, 9)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.2, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] then i'll stay up too.")], pre=0.4, post=1.8,
         actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])], [2.2, K(eyes="closed", mouth="w", blush="big", extras=["zzz"])]], x=[[0, 330], [0.4, 345]]),
                 bf([HAP(0, look=-1), [2.6, K(eyes="open", mouth="wobble", look=0)]], x=[[0, 780], [0.4, 775]])],
         stickers=[ST("*asleep instantly*", 2.4, 9, "#ff9fb5", 100)], sfx=[(0.5, "purr", 0.45), (2.4, "pop", 0.4)]),
])

# ---------------------------------------------------------------- 2. calm down (him guilty)
S = dict(set="kitchen", bg="#ffe3bf", fg="counter")
build("calm_down", "when he says \"calm down\"", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[excited] and THEN she said \"k\"!")],
         actors=[kat([[0, K(eyes="open", mouth="open", bounce=1.0, hold="phone", look=1)]])], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[sleepy] babe. calm down.")],
         actors=[bf([[0, K(eyes="flat", mouth="smirk", hold="mug", look=-1)]])], stickers=[ST("*uh oh*", 1.2, 9, "#ffd23f", 130)]),
    dict(S, dur_min=2.8, cam=crash(*KC), lines=[("kat", "[whispers] ...what did you say?")], pre=0.8,
         actors=[kat([[0, K(eyes="flat", mouth="w", ears=-1, look=1)]])], sfx=[(0.05, "sting", 0.5)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *BC, shake=SH), lines=[("bf", "[nervous laugh] i was talking to the MUG.")],
         actors=[bf(dart(12, hold="mug"))], stickers=[ST("*guilty*", 0.2, 9, "#9fd8ff", 130)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] she said \"k\"?! tell me everything."), ("kat", "[excited] RIGHT?!")], pre=0.4, post=0.8,
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)], [1.2, K(eyes="happy", mouth="w", blush="big", bounce=0.8, look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="open", mouth="smirk", hold="cookie", look=-1)], HAP(1.6, hold="cookie", look=-1)])],
         stickers=[ST("*correct answer*", 1.4, 9, "#7ad67a")], sfx=[(1.4, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 3. never mind (Kat guilty)
S = dict(set="living", bg="#e4d5f6", fg="sofa")
build("never_mind", "when she says \"never mind\"", [
    dict(S, dur_min=2.4, cam=cam(1.05, 1.2, 550, 1150), lines=[("kat", "[softly] babe?"), ("bf", "[sleepy] yeah?")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **k20), bf([[0, K(eyes="open", mouth="w", look=-1)]], **b20)],
         stickers=[T("*7:00 pm*", 0, 9, "#ffd23f")], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[sighs] never mind.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=-1)]], **k20)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.3, *BS), lines=[("bf", "[nervous laugh] was it the dishes?")],
         actors=[bf([[0, K(eyes="open", mouth="wobble", look=-1, extras=["sweat", "dots"])]], **b20)],
         stickers=[T("*2 hours later*", 0, 9, "#ffffff")], sfx=[(0.1, "ding", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*BS, shake=[[0, 1.1], [2.4, 0.8]]), lines=[("bf", "[shouting] WHAT was it?!")],
         actors=[bf([[0, K(eyes="teary", mouth="open", shake=1.1, ears=-1, look=-1, extras=["sweat_big"])]], **b20)],
         stickers=[T("*11:58 pm*", 0.1, 9)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.2, cam=cam(1.05, 1.15, 550, 1150), lines=[("kat", "[giggles] oh. i was gonna say i love you.")], pre=0.4, post=1.5,
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)], [1.2, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **k20),
                 bf([[0, K(eyes="teary", mouth="wobble", look=-1)], [2.6, K(eyes="happy", mouth="smirk", ears=-1, look=-1, extras=["hearts"])]], **b20)],
         stickers=[ST("swoon", 2.6, 9, "#ff9fb5", 130)], sfx=[(2.6, "boing", 0.35), (2.8, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 4. how he feels (him guilty)
S = dict(set="living", bg="#d5e9cf", fg="sofa")
build("how_he_feels", "when you ask him how he feels", [
    dict(S, dur_min=2.6, cam=cam(1.05, 1.25, 550, 1150), lines=[("kat", "[softly] how do you feel about us?")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], x=[[0, 280], [0.5, 325]], y=1570, size=950), bf([[0, K(eyes="open", mouth="w", look=-1)]], **b20)], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=1.8, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[sleepy] good.")],
         actors=[bf([[0, K(eyes="flat", mouth="w")]], **b20)], stickers=[ST("*words: 1*", 0.4, 9, "#ffffff")]),
    dict(S, dur_min=3.2, cam=cam(1.05, 1.2, 550, 1150), lines=[("kat", "[sighs] use more words."), ("bf", "[nervous laugh] ...good good good.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **k20), bf([[0, K(eyes="open", mouth="wobble", look=-1, extras=["sweat"])]], **b20)],
         stickers=[ST("*words: 3*", 1.9, 9, "#ffd23f")], sfx=[(1.6, "gulp", 0.4)]),
    dict(S, dur_min=2.6, cam=crash(*KS, shake=[[0, 1.1], [2.6, 0.8]]), lines=[("kat", "[crying] i'm dating a THUMBS UP!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.1, ears=-1, look=1)]], **k20)],
         stickers=[ST("NOOOO", 0.2, 9, "#ff6b6b", 140)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.2, cam=cam(1.05, 1.15, 550, 1150), lines=[("bf", "[softly] i wrote it down. it's nine pages."), ("kat", "[sniffles] NINE?!")], pre=0.4, post=1.0,
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [2.6, K(eyes="teary", mouth="w", blush="big", look=1, extras=["hearts"])]], **k20),
                 bf([[0, K(eyes="open", mouth="smirk", ears=-1, hold="phone", look=-1)], HAP(2.8, hold="phone", look=-1)], **b20)],
         stickers=[ST("*page 1 of 9*", 1.2, 9, "#ff9fb5")], sfx=[(1.2, "tada", 0.4), (2.8, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 5. full name (Kat guilty)
S = dict(set="kitchen", bg="#f7cddc", fg="counter")
SHIRT = [dict(kind="shirt", x=[[0, 555]], y=[[0, 1400]], s=[[0, 1.0]])]
build("full_name", "when he uses your full name", [
    dict(S, dur_min=2.0, cam=cam(1.7, 1.9, *KC), lines=[("bf", "[confident] katherine.")], pre=0.5,
         actors=[kat([[0, K(eyes="happy", mouth="w", hold="cookie")], [0.7, K(eyes="open", mouth="o", hold="cookie", look=1)]])]),
    dict(S, dur_min=2.4, cam=crash(*KC, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[gasps] my FULL name?!")],
         props=[dict(kind="cookie", x=[[0, 330]], y=[[0, 1330], [0.5, 1960]], s=[[0, 1]])],
         actors=[kat([[0, K(eyes="open", mouth="open", shake=1.0, ears=-1, look=1)]])],
         stickers=[ST("*full name!!*", 0.2, 9)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.8, cam=cam(2.1, 2.4, *KC, shake=SH), lines=[("kat", "[nervous laugh] is this about your white shirts?")],
         actors=[kat(dart(12))], stickers=[ST("*guilty*", 0.2, 9, "#9fd8ff", 130)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.0, cam=cam(1.05, 1.2, *WC), props=SHIRT, lines=[("bf", "[sighs] ...what about my shirts?")], pre=0.6, post=0.6,
         actors=[kat([[0, K(eyes="open", mouth="wobble", look=1, ears=-1, extras=["sweat_big"])]]),
                 bf([[0, K(eyes="flat", mouth="w", look=-1)]], x=[[0, 1300], [0.5, 780]])],
         stickers=[ST("*all pink now*", 0.6, 9, "#ff9fb5")], sfx=[(0.0, "whoosh", 0.35), (0.6, "boing", 0.35)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[confident] i was calling you for dinner. pink's my colour.")], pre=0.4, post=0.9,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [2.0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="flat", mouth="smirk", bowtie="#ff8fab", look=-1)], HAP(2.0, bowtie="#ff8fab", look=-1)])],
         stickers=[ST("ta-da!", 2.0, 9, "#ffd23f", 130)], sfx=[(2.0, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 6. be honest (him guilty)
S = dict(set="bedroom", bg="#f9d9e6")
build("be_honest", "when she says \"be honest\"", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.1, *KF), lines=[("kat", "[excited] be honest. this one...")],
         actors=[kat([[0, K(bowtie="#ff6b9d", eyes="happy", mouth="w", look=1, extras=["sparkles"])]], **kF)],
         stickers=[ST("*bow A*", 0.1, 9, "#ff9fb5", 130)], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.1, *KF), lines=[("kat", "[excited] or THIS one?")],
         actors=[kat([[0, K(bowtie="#ff6b9d", eyes="happy", mouth="w", look=1, extras=["sparkles"])]], **kF)],
         stickers=[ST("*bow B*", 0.1, 9, "#ff9fb5", 130)], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BFF, shake=SH), lines=[("bf", "[whispers] they're the same bow.")],
         actors=[bf(dart(12), **bF)], stickers=[ST("*it's a trap*", 0.2, 9, "#ffd23f")], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*KF, shake=[[0, 1.1], [2.4, 0.8]]), lines=[("kat", "[gasps] you can't tell?!")],
         actors=[kat([[0, K(bowtie="#ff6b9d", eyes="teary", mouth="open", shake=1.1, ears=-1, look=1)]], **kF)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=4.0, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] i was looking at you. not the bow."), ("kat", "[whispers] ...correct.")], pre=0.4, post=0.9,
         actors=[kat([[0, K(bowtie="#ff6b9d", eyes="teary", mouth="w", look=1)], [1.8, K(bowtie="#ff6b9d", eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="open", mouth="smirk", look=-1)], HAP(1.8, look=-1)], **bF)],
         stickers=[ST("swoon", 2.2, 9, "#ff9fb5", 130)], sfx=[(1.8, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 7. wrong, won't admit (Kat guilty)
S = dict(set="snowy", bg="#cad8f3", snow=True)
build("wrong_wont_admit", "when she's wrong but won't admit it", [
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *KN), lines=[("kat", "[confident] penguins can fly.")],
         actors=[kat([[0, K(eyes="open", mouth="smirk", look=1)]], **kk)], sfx=[(0.1, "pop", 0.4)]),
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BN), lines=[("bf", "[sleepy] babe. they can't.")],
         actors=[bf([[0, K(eyes="flat", mouth="smirk", hold="phone", look=-1)]], **bb)],
         stickers=[ST("*fact check*", 0.2, 9, "#ffffff")], sfx=[(0.2, "ding", 0.4)]),
    dict(S, dur_min=2.6, cam=crash(*KN, shake=SH), lines=[("kat", "[nervous laugh] that one's just shy.")],
         actors=[kat(dart(12), **kk)], stickers=[ST("*penguins: 0 flights*", 0.2, 9, "#ffd23f", 80)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.8, cam=cam(2.2, 2.5, *KN, shake=[[0, 1.1], [2.8, 0.8]]), lines=[("kat", "[crying] he didn't BELIEVE in himself!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.1, ears=-1, look=1)]], **kk)], sfx=[(0.1, "boing", 0.35)]),
    dict(S, dur_min=4.2, cam=cam(1.05, 1.15, 555, 1200), lines=[("bf", "[softly] you're right. he can fly."), ("kat", "[whispers] ...i know they can't.")], pre=0.4, post=0.9,
         actors=[kat([[0, K(eyes="teary", mouth="w", look=1)], [2.4, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kk),
                 bf([HAP(0, look=-1)], **bb)],
         stickers=[ST("hehe", 3.0, 9, "#ff9fb5", 130)], sfx=[(2.4, "purr", 0.45)]),
])
