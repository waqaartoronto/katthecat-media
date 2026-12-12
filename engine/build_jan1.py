"""Kat 2.0 batch 6: 14 skits (Jan 1 12:00 - Jan 7 19:30). Usage: python3 build_jan1.py [slug ...]"""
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
T = lambda txt, a, b, col="#ff6b6b", size=110: (txt, a, b, 555, 1720, col, size, 0)
HAP = lambda t, **kw: [t, K(eyes="happy", mouth="smirk", extras=["hearts"], **kw)]

# ---------------------------------------------------------------- 1. our 2026 recap (him guilty)
MON = [("*jan*", "living", "#f7cddc", "sofa"), ("*mar*", "snowy", "#cad8f3", None), ("*jun*", "kitchen", "#d5e9cf", "counter"),
       ("*aug*", "night", "#cdb4db", None), ("*oct*", "bedroom", "#ffe3bf", "blanket"), ("*dec*", "xmas", "#f9d9e6", None)]
shots = []
for i, (m, st, bg, fg) in enumerate(MON):
    d = dict(set=st, bg=bg, dur_min=1.1, cam=cam(1.0, 1.08, 555, 1180), sfx=[(0.05, "pop", 0.4)],
             stickers=[(m, 0.05, 1.1, 555, 800, "#ffd23f", 140), ("zzz", 0.2, 1.1, 820, 1000, "#ffffff", 90)])
    if fg: d["fg"] = fg
    if st == "snowy": d["snow"] = True
    if fg == "counter":
        d["actors"] = [kat([[0, K(eyes="happy", mouth="open", bounce=1.0, look=1)]]), bf([[0, K(eyes="closed", mouth="o", extras=["zzz"])]])]
    else:
        d["actors"] = [kat([[0, K(eyes="happy", mouth="open", bounce=1.0, look=1)]], **kF), bf([[0, dict(pose="lie", eyes="closed", mouth="o", extras=["zzz"])]], **bF)]
    shots.append(d)
S = dict(set="living", bg="#f7cddc", fg="sofa")
shots += [
    dict(S, dur_min=2.2, cam=crash(*KS, shake=[[0, 1.0], [2.2, 0.7]]), lines=[("kat", "[gasps] you slept the WHOLE year!")],
         actors=[kat([[0, K(eyes="flat", mouth="open", look=1, shake=0.8)]], **k20), bf([[0, dict(pose="lie", eyes="closed", mouth="o", extras=["zzz"])]], **b20)],
         stickers=[("*evidence*", 0.2, 2.2, 380, 800, "#ffd23f", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BS, shake=SH), lines=[("bf", "[nervous laugh] ...dreaming about you?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **k20), bf(dart(), **b20)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, 550, 1150), lines=[("bf", "[softly] best year."), ("kat", "[giggles] same.")], pre=0.5,
         actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], x=[[0, 380], [0.4, 450]], y=1570, size=950),
                 bf([HAP(0, look=-1)], **b20)],
         stickers=[("swoon", 1.4, 3.6, 550, 800, "#ff9fb5", 130)], sfx=[(0.4, "purr", 0.45)]),
]
build("our_2026_recap", "a random day in each month of us 🗓️", shots)

# ---------------------------------------------------------------- 2. resolution broken (Kat guilty)
S = dict(set="kitchen", bg="#ffe3bf", fg="counter")
TR = [dict(kind="cookie_tray", x=[[0, 555]], y=[[0, 1400]], s=[[0, 0.55]])]
build("resolution_broken", "when she breaks her resolution on jan 1st 🍪", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *KC), props=TR, lines=[("kat", "[confident] new year. no more cookies.")],
         actors=[kat([[0, K(eyes="open", mouth="smirk")]])], stickers=[("*2027: no sweets*", 0.2, 2.6, 540, 800, "#ffffff", 66, 0), T("*12:00 am*", 0.1, 2.6)]),
    dict(S, dur_min=1.8, cam=cam(2.0, 2.2, *KC), props=TR + [dict(kind="crumbs", x=[[0, 330]], y=[[0, 1380]], s=[[0, 1]])],
         actors=[kat([[0, K(eyes="happy", mouth="o", hold="cookie")]])], stickers=[T("*12:05 am*", 0.0, 1.8)], sfx=[(0.2, "crunch", 0.5), (0.9, "crunch", 0.5)]),
    dict(S, dur_min=2.2, cam=crash(*KC, shake=[[0, 0.9], [2.2, 0.6]]), lines=[("bf", "[sighs] five minutes, babe.")],
         actors=[kat([[0, K(eyes="open", mouth="o", hold="cookie", look=1)]]), bf([[0, K(eyes="flat", mouth="w", look=-1)]])],
         stickers=[("*guilty*", 0.2, 2.2, 330, 800, "#ff6b6b", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *KC, shake=SH), lines=[("kat", "[nervous laugh] it's still 2026 in hawaii!")],
         actors=[kat(dart(hold="cookie")), bf([[0, K(eyes="flat", mouth="w", look=-1)]])], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WC), props=TR, lines=[("bf", "[softly] then happy new year, hawaii.")], pre=0.4,
         actors=[kat([[0, K(eyes="open", mouth="o", hold="cookie", look=1)], [2.0, K(eyes="happy", mouth="w", hold="cookie", blush="big", look=1, extras=["hearts"])]]),
                 bf([HAP(0, look=-1, hold="cookie")])],
         stickers=[("hehe", 2.0, 3.6, 555, 800, "#ff9fb5", 130)], sfx=[(0.3, "crunch", 0.4), (2.0, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 3. new year new me (him guilty)
S = dict(set="bedroom", bg="#cad8f3", fg="blanket")
build("new_year_new_me", "when he says \"new year new me\" 💪", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[confident] new year. new me. 5am!")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", bounce=0.6, look=-1)]])],
         stickers=[("*5am club*", 0.2, 2.4, 620, 800, "#ffd23f", 100)]),
    dict(S, dur_min=1.8, cam=cam(2.0, 2.2, *BC), stickers=[T("*5:00 am*", 0.0, 1.8)],
         actors=[bf([[0, K(eyes="squeeze", mouth="sad", ears=-1)], [1.0, K(eyes="closed", mouth="o", extras=["zzz"])]])],
         sfx=[(0.1, "ding", 0.45), (0.4, "ding", 0.45), (1.0, "boing", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*KC, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[shouting] babe! it's almost NOON!")],
         actors=[kat([[0, K(eyes="flat", mouth="open", shake=0.8, look=1)]]), bf([[0, dict(pose="lie", eyes="closed", mouth="o", extras=["zzz"])]])],
         stickers=[T("*11:40 am*", 0.0, 2.4), ("NOOOO", 0.3, 2.4, 330, 800, "#ff6b6b", 140)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BC, shake=SH), lines=[("bf", "[sleepy] ...new me sleeps more.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf(dart(sweat="sweat"))],
         stickers=[("*day 1*", 0.2, 2.4, 700, 800, "#ffd23f", 120)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.4, cam=cam(1.05, 1.15, *WC), lines=[("kat", "[giggles] i like the new you.")], pre=0.6,
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)], [0.6, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts", "zzz"])]], x=[[0, 330], [0.6, 450]]),
                 bf([[0, K(eyes="closed", mouth="smirk", extras=["hearts", "zzz"])]])],
         stickers=[("swoon", 1.4, 3.4, 555, 800, "#ff9fb5", 130)], sfx=[(0.5, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 4. contact name (Kat guilty)
S = dict(set="living", bg="#e4d5f6", fg="sofa")
build("contact_name", "tag the one who changes your contact name 📱", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[gasps] who is \"my snack\"?")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **k20), bf([[0, K(eyes="open", mouth="o", hold="phone", look=-1)]], **b20)],
         stickers=[("calling: my snack <3", 0.1, 2.4, 540, 860, "#ffffff", 62, 0)], sfx=[(0.1, "ding", 0.45)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *KS, shake=SH), lines=[("kat", "[nervous laugh] ...autocorrect?")],
         actors=[kat(dart(sweat="sweat"), **k20), bf([[0, K(eyes="flat", mouth="w", hold="phone", look=-1)]], **b20)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=2.8, cam=crash(*KS, shake=[[0, 1.0], [2.8, 0.7]]), lines=[("kat", "[crying] i changed it back already!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1, look=1)]], **k20), bf([[0, K(eyes="flat", mouth="smirk", hold="phone", look=-1)]], **b20)],
         stickers=[("her phone: him", 0.1, 2.8, 540, 860, "#ffffff", 70, 0), ("*evidence*", 0.4, 2.8, 380, 1720, "#ffd23f", 110)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[softly] mine says this.")],
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)]], **k20), bf([[0, K(eyes="happy", mouth="smirk", hold="phone", look=-1)]], **b20)],
         stickers=[("my whole world <3", 0.3, 2.4, 540, 860, "#ff9fb5", 66, 0)], sfx=[(0.3, "ding", 0.4)]),
    dict(S, dur_min=3.4, cam=cam(1.05, 1.15, 550, 1150), lines=[("kat", "[crying] now i look bad!")], pre=0.4,
         actors=[kat([[0, K(eyes="cry", mouth="open", blush="big", shake=0.6, look=1, extras=["hearts"])]], **k20), bf([HAP(0, look=-1, hold="phone")], **b20)],
         stickers=[("swoon", 1.4, 3.4, 550, 800, "#ff9fb5", 130)], sfx=[(0.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 5. door open in january (him guilty)
S = dict(set="snowy", bg="#cad8f3", snow=True)
build("door_open_january", "when he leaves the door open in january 🥶", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BN), lines=[("bf", "[confident] just one more box!")],
         actors=[kat([[0, K(eyes="happy", mouth="w", hold="mug", look=1)]], **kk), bf([[0, K(eyes="happy", mouth="open", hold="gift", look=-1)]], **bb)],
         stickers=[("*door: OPEN*", 0.2, 2.4, 540, 800, "#ffffff", 72, 0)], sfx=[(0.1, "whoosh", 0.45)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *KN, shake=[[0, 0.6], [2.2, 0.6]]), lines=[("kat", "[shouting] babe! the DOOR!")],
         actors=[kat([[0, K(eyes="squeeze", mouth="open", hold="mug", shake=1.2, extras=["sweat"])]], **kk)],
         stickers=[("*-20°*", 0.2, 2.2, 330, 800, "#9fd8ff", 140)], sfx=[(0.1, "whoosh", 0.5)]),
    dict(S, dur_min=2.4, cam=crash(*KN, shake=[[0, 1.0], [2.4, 0.8]]), lines=[("kat", "[crying] i can't feel my tail!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", hold="mug", shake=1.2, ears=-1)]], **kk)],
         stickers=[("*freezing*", 0.2, 2.4, 330, 800, "#9fd8ff", 130), ("*brrr*", 0.3, 2.4, 330, 1720, "#9fd8ff", 120, 0)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BN, shake=SH), lines=[("bf", "[nervous laugh] ...it's only minus twenty?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", hold="mug", look=1)]], **kk), bf(dart(hold="gift"), **bb)], sfx=[(0.2, "gulp", 0.4)]),
    dict(set="living", bg="#cad8f3", fg="blanket", dur_min=3.8, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] better?"), ("kat", "[softly] warmer.")], pre=0.5,
         actors=[kat([[0, K(eyes="teary", mouth="o", hold="mug", look=1)], [1.6, K(eyes="happy", mouth="w", hold="mug", blush="big", look=1, extras=["hearts"])]]),
                 bf([HAP(0, look=-1)], x=[[0, 780], [0.5, 640]])],
         stickers=[("ta-da!", 1.6, 3.8, 555, 800, "#ffd23f", 130)], sfx=[(1.6, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 6. i'm not jealous (Kat guilty)
S = dict(set="living", bg="#f7cddc", fg="sofa")
build("im_not_jealous", "when she says \"i'm not jealous\" 🙂", [
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[giggles] she's so cute.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **k20), bf([[0, K(eyes="happy", mouth="open", hold="phone")]], **b20)], sfx=[(0.1, "ding", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(2.1, 2.3, *KS), lines=[("kat", "[softly] who's cute?")],
         actors=[kat([[0, K(eyes="flat", mouth="wobble", look=1)]], **k20), bf([[0, K(eyes="happy", mouth="w", hold="phone")]], **b20)]),
    dict(S, dur_min=2.4, cam=crash(*KS, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[shouting] i'm NOT jealous!")],
         actors=[kat([[0, K(eyes="flat", mouth="open", shake=1.0, ears=-1, look=1, extras=["sweat_big"])]], **k20), bf([[0, K(eyes="open", mouth="o", hold="phone", look=-1)]], **b20)],
         stickers=[("*not jealous*", 0.2, 2.4, 540, 800, "#ff6b6b", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[smirk] you. sleeping.")],
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)]], **k20), bf([[0, K(eyes="happy", mouth="smirk", hold="phone", look=-1)]], **b20)],
         stickers=[("*evidence*", 0.3, 2.4, 680, 800, "#ffd23f", 120), ("photo: kat, tongue out", 0.3, 2.4, 540, 1720, "#ffffff", 58, 0)], sfx=[(0.3, "pop", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, 550, 1150), lines=[("kat", "[gasps] delete that! ...send it to me.")], pre=0.3,
         actors=[kat([[0, K(eyes="open", mouth="open", blush="big", look=1)], [1.8, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **k20),
                 bf([HAP(0, look=-1, hold="phone")], **b20)],
         stickers=[("hehe", 1.8, 3.6, 550, 800, "#ff9fb5", 130)], sfx=[(1.8, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 7. i'll cook tonight (him guilty)
S = dict(set="kitchen", bg="#d5e9cf", fg="counter")
PLT = lambda: [dict(kind="plate", x=[[0, 640]], y=[[0, 1400]], s=[[0, 0.9]]), dict(kind="crumbs", x=[[0, 640]], y=[[0, 1380]], s=[[0, 1.2]])]
build("cooks_tonight", "when he says \"i'll cook tonight\" 🍳", [
    dict(S, dur_min=2.6, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[confident] relax. i'm cooking tonight.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", bounce=0.6, look=-1)]])]),
    dict(S, dur_min=2.2, cam=crash(*KC, shake=[[0, 1.0], [2.2, 0.7]]), lines=[("kat", "[gasps] is that SMOKE?!")],
         actors=[kat([[0, K(eyes="open", mouth="open", shake=0.9, ears=-1)]])],
         stickers=[("*smoke*", 0.1, 2.2, 555, 800, "#9a9a9a", 140)], sfx=[(0.05, "ding", 0.5), (0.35, "ding", 0.5), (0.6, "sting", 0.45)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *BC, shake=SH), props=PLT(), lines=[("bf", "[nervous laugh] it's... crispy pasta.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf(dart())],
         stickers=[("*crispy*", 0.2, 2.6, 680, 800, "#ff6b6b", 120)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.0, cam=cam(1.05, 1.15, *WC), props=[dict(kind="plate", x=[[0, 555]], y=[[0, 1400]], s=[[0, 0.9]])],
         lines=[("bf", "[softly] okay. i made toast. heart shaped.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="smirk", hold="heart", look=-1)]])],
         stickers=[("toast <3", 0.4, 3.0, 555, 1720, "#ffffff", 110, 0)], sfx=[(0.4, "pop", 0.4)]),
    dict(S, dur_min=3.0, cam=cam(1.05, 1.15, *WC), lines=[("kat", "[crying] best chef ever.")], pre=0.3,
         actors=[kat([[0, K(eyes="cry", mouth="open", blush="big", look=1, extras=["hearts", "sparkles"])]]), bf([HAP(0, look=-1, hold="heart")])],
         stickers=[("ta-da!", 0.3, 3.0, 555, 800, "#ffd23f", 130)], sfx=[(0.3, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 8. old photos (Kat guilty)
S = dict(set="bedroom", bg="#f9d9e6")
build("old_photos", "when he finds your old photos 📸", [
    dict(S, dur_min=2.6, cam=cam(1.0, 1.06, *WF), props=[G(555, 1700, 0.8)], lines=[("bf", "[giggles] babe... is this baby you?")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **kF), bf([[0, K(eyes="happy", mouth="open", hold="phone", look=-1)]], **bF)]),
    dict(S, dur_min=2.2, cam=crash(*KF, shake=[[0, 1.0], [2.2, 0.7]]), lines=[("kat", "[shouting] NOOOO! give it!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.0, ears=-1)]], **kF)],
         stickers=[("photo: tiny kitten + huge bow", 0.1, 2.2, 540, 1560, "#ffffff", 50, 0), ("NOOOO", 0.3, 2.2, 330, 1720, "#ff6b6b", 130)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=1.8, cam=cam(1.0, 1.0, 555, 1180),
         actors=[kat([[0, K(eyes="squeeze", mouth="open", bounce=1.2)]], x=[[0, 100], [1.8, 700]], y=1600, size=900),
                 bf([[0, K(eyes="happy", mouth="open", hold="phone", bounce=1.2)]], x=[[0, 450], [1.8, 1000]], y=1600, size=1000)],
         stickers=[("*chase*", 0.2, 1.8, 555, 800, "#ffd23f", 130)], sfx=[(0.1, "whoosh", 0.45), (0.9, "boing", 0.4)]),
    dict(S, dur_min=2.2, cam=cam(2.1, 2.4, *KF, shake=SH), lines=[("kat", "[nervous laugh] that's my cousin!")],
         actors=[kat(dart(sweat="sweat"), **kF), bf([[0, K(eyes="flat", mouth="smirk", hold="phone", look=-1)]], **bF)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] my new wallpaper.")], pre=0.4,
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)], [1.6, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kF), bf([HAP(0, look=-1, hold="phone")], **bF)],
         stickers=[("lock screen <3", 0.4, 3.6, 540, 860, "#ff9fb5", 70, 0), ("swoon", 1.6, 3.6, 555, 1720, "#ff9fb5", 120)], sfx=[(1.6, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 9. 30 day challenge (him guilty)
S = dict(set="living", bg="#ffe3bf")
build("plank_challenge", "when she makes you do a 30 day challenge 💪", [
    dict(S, dur_min=2.4, cam=cam(1.0, 1.06, *WF), lines=[("kat", "[excited] thirty days! together!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.0, look=1)]], **kF), bf([[0, K(eyes="open", mouth="wobble", look=-1)]], **bF)],
         stickers=[("*day 1*", 0.2, 2.4, 555, 800, "#ffd23f", 130)], sfx=[(0.2, "ding", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(1.0, 1.06, *WF), lines=[("kat", "[gasps] you're LYING down!")], pre=0.6,
         actors=[kat([[0, dict(pose="loaf", eyes="squeeze", mouth="w", bounce=0.8)], [0.6, dict(pose="loaf", eyes="flat", mouth="open", look=1)]], **kF),
                 bf([[0, dict(pose="lie", eyes="closed", mouth="o", extras=["zzz"])]], **bF)],
         stickers=[("*day 2 of 30*", 0.1, 2.6, 555, 800, "#ffd23f", 120)], sfx=[(0.6, "boing", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*BFF, shake=[[0, 0.9], [2.4, 0.6]]), lines=[("bf", "[sleepy] it's a horizontal plank.")],
         actors=[bf([[0, dict(pose="lie", eyes="flat", mouth="w", extras=["sweat_big"])]], **bF)],
         stickers=[("*sweating*", 0.2, 2.4, 780, 800, "#9fd8ff", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=2.6, cam=cam(1.0, 1.06, *WF), lines=[("kat", "[giggles] weighted plank then.")], pre=0.2,
         actors=[kat([[0, K(eyes="flat", mouth="smirk", look=1)], [1.6, dict(pose="loaf", eyes="happy", mouth="w")]], x=[[0, 330], [1.6, 760]], y=[[0, 1600], [1.6, 1420]], size=900),
                 bf([[0, dict(pose="lie", eyes="open", mouth="o")]], **bF)], sfx=[(1.6, "boing", 0.45)]),
    dict(S, dur_min=3.2, cam=cam(1.2, 1.3, 700, 1250), lines=[("bf", "[sighs] ...best workout.")], pre=0.4,
         actors=[bf([[0, dict(pose="lie", eyes="happy", mouth="wobble", extras=["hearts"])]], **bF),
                 kat([[0, dict(pose="loaf", eyes="happy", mouth="w", blush="big", extras=["hearts"])]], x=760, y=1420, size=900)],
         stickers=[("hehe", 1.2, 3.2, 700, 800, "#ff9fb5", 130)], sfx=[(1.2, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 10. cut bangs (Kat guilty)
S = dict(set="bedroom", bg="#e4d5f6")
build("cut_bangs", "when she cuts her own bangs ✂️", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *KF), lines=[("kat", "[confident] new year. new bangs.")],
         actors=[kat([[0, K(eyes="open", mouth="smirk")]], **kF)], stickers=[("*snip snip*", 0.2, 2.4, 480, 800, "#ffffff", 140, 0)], sfx=[(0.6, "whoosh", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(1.0, 1.06, *WF),
         actors=[kat(dart(n=6, hat="santa"), **kF), bf([[0, K(eyes="open", mouth="w", look=-1)]], **bF)],
         stickers=[("*2 minutes later*", 0.0, 2.0, 540, 800, "#ffffff", 70, 0)], sfx=[(0.2, "pop", 0.4)]),
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[smirk] it's january... why the hat?")],
         actors=[kat([[0, K(eyes="open", mouth="wobble", hat="santa", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="smirk", look=-1)]], **bF)]),
    dict(S, dur_min=2.4, cam=crash(*KF, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[crying] i cut TOO much!")],
         actors=[kat([[0, K(eyes="cry", mouth="open", hat="santa", shake=1.0, ears=-1)]], **kF)],
         stickers=[("NOOOO", 0.2, 2.4, 330, 800, "#ff6b6b", 140)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.8, cam=cam(1.05, 1.15, *WF), lines=[("bf", "[softly] ...cutest thing i've ever seen.")], pre=0.6,
         actors=[kat([[0, K(eyes="squeeze", mouth="o", look=1)], [1.6, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([[0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [0.5, 640]], y=1600, size=1100)],
         stickers=[("swoon", 1.8, 3.8, 555, 800, "#ff9fb5", 130)], sfx=[(0.4, "whoosh", 0.4), (1.6, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 11. flowers for no reason (him, interrogated)
S = dict(set="kitchen", bg="#f7cddc", fg="counter")
build("flowers_no_reason", "when he brings flowers for no reason 💐", [
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BC), lines=[("bf", "[softly] got you these.")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]]), bf([[0, K(eyes="happy", mouth="smirk", hold="flower", look=-1)]])]),
    dict(S, dur_min=2.2, cam=crash(*KC, shake=[[0, 0.9], [2.2, 0.6]]), lines=[("kat", "[gasps] what did you DO?")],
         actors=[kat([[0, K(eyes="flat", mouth="open", look=1)]]), bf([[0, K(eyes="open", mouth="o", hold="flower")]])],
         stickers=[("*interrogation*", 0.2, 2.2, 330, 800, "#ffd23f", 110)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.0, cam=cam(2.1, 2.4, *BC, shake=[[0, 0.8], [3, 0.8]]), lines=[("kat", "[shouting] the car? my sweater? the cookies?!")],
         actors=[kat([[0, K(eyes="flat", mouth="open", look=1)]]), bf(dart(n=10, hold="flower"))],
         stickers=[("*sweating*", 0.3, 3.0, 680, 800, "#9fd8ff", 120)], sfx=[(0.3, "ding", 0.4), (1.0, "ding", 0.4), (1.7, "ding", 0.4)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.3, *BC), lines=[("bf", "[nervous laugh] ...nothing! i just love you.")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]]), bf([[0, K(eyes="open", mouth="wobble", hold="flower", look=-1, extras=["sweat"])]])], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.4, cam=cam(1.05, 1.15, *WC), lines=[("kat", "[crying] that's even scarier!")], pre=0.4,
         actors=[kat([[0, K(eyes="cry", mouth="open", blush="big", hold="flower", look=1, extras=["hearts"])]], x=[[0, 330], [0.4, 440]]), bf([HAP(0, look=-1)])],
         stickers=[("swoon", 1.4, 3.4, 555, 800, "#ff9fb5", 130)], sfx=[(0.4, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 12. "cleans" before guests (Kat guilty)
S = dict(set="living", bg="#d5e9cf")
PILE = lambda: [dict(kind="bag", x=[[0, 640 + (i % 3) * 120]], y=[[0, 1720 - (i // 3) * 110]], s=[[0, 0.75]], color=c)
                for i, c in enumerate(["#ff8fab", "#9ec5ff", "#ff8fab", "#9ec5ff"])] + [G(700, 1500, 0.7), G(880, 1520, 0.6)]
build("closet_clean", "when she \"cleans\" before guests come 🧹", [
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *KF), lines=[("kat", "[excited] house is spotless!")],
         actors=[kat([[0, K(eyes="happy", mouth="open", bounce=1.0)]], **kF)], stickers=[("*spotless*", 0.2, 2.2, 330, 800, "#ffd23f", 120)],
         sfx=[(0.2, "pop", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[sleepy] in ten minutes?")],
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], **kF), bf([[0, K(eyes="flat", mouth="w", look=-1)]], **bF)]),
    dict(S, dur_min=2.0, cam=crash(*BFF, shake=[[0, 1.2], [2.0, 0.8]]), props=PILE(),
         actors=[kat([[0, K(eyes="open", mouth="o", look=1)]], **kF), bf([[0, K(eyes="squeeze", mouth="open", shake=1.0, ears=-1)]], **bF)],
         stickers=[("*closet: opened*", 0.0, 2.0, 540, 1560, "#ffffff", 66, 0)], sfx=[(0.05, "boing", 0.45), (0.3, "boing", 0.45), (0.55, "boing", 0.45), (0.8, "sting", 0.45)]),
    dict(S, dur_min=2.6, cam=cam(2.1, 2.4, *KF, shake=SH), lines=[("kat", "[nervous laugh] that closet is decoration!")],
         actors=[kat(dart(), **kF)], stickers=[("*evidence*", 0.2, 2.6, 330, 800, "#ffd23f", 120)], sfx=[(0.2, "gulp", 0.4)]),
    dict(S, dur_min=3.6, cam=cam(1.05, 1.15, *WF), props=PILE(), lines=[("bf", "[sighs] found your missing sock.")], pre=0.4,
         actors=[kat([[0, K(eyes="open", mouth="wobble", look=1)], [2.0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], **kF),
                 bf([HAP(0, look=-1, hold="heart")], **bF)],
         stickers=[("ta-da!", 2.0, 3.6, 555, 800, "#ffd23f", 130)], sfx=[(2.0, "tada", 0.4)]),
])

# ---------------------------------------------------------------- 13. hot water (him guilty)
S = dict(set="bedroom", bg="#cad8f3")
build("hot_water", "when he uses all the hot water 🚿", [
    dict(S, dur_min=2.4, cam=cam(2.0, 2.2, *BFF), lines=[("bf", "[sighs] best shower ever.")],
         actors=[bf([[0, K(eyes="happy", mouth="smirk", extras=["sparkles"])]], **bF)], stickers=[("*40 min*", 0.2, 2.4, 680, 800, "#ffd23f", 120)],
         sfx=[(0.1, "whoosh", 0.4)]),
    dict(S, dur_min=2.4, cam=crash(*KF, shake=[[0, 1.2], [2.4, 0.9]]), lines=[("kat", "[shouting] it's ICE COLD!")], pre=0.4,
         actors=[kat([[0, K(eyes="cry", mouth="open", shake=1.2, ears=-1)]], **kF)],
         stickers=[("*brrr*", 0.0, 2.4, 330, 800, "#9fd8ff", 130, 0), ("NOOOO", 0.4, 2.4, 330, 1720, "#ff6b6b", 120)], sfx=[(0.0, "whoosh", 0.5), (0.4, "sting", 0.45)]),
    dict(S, dur_min=2.4, cam=cam(2.1, 2.4, *BFF, shake=SH), lines=[("bf", "[nervous laugh] ...forty minutes?")],
         actors=[kat([[0, K(eyes="flat", mouth="w", look=1)]], **kF), bf(dart(), **bF)], sfx=[(0.2, "gulp", 0.4)]),
    dict(set="bedroom", bg="#cad8f3", fg="blanket", dur_min=2.4, cam=cam(2.0, 2.2, *KC), lines=[("kat", "[sniffles] i'm a popsicle now.")],
         actors=[kat([[0, K(eyes="teary", mouth="wobble", shake=0.5)]])], stickers=[("*frozen*", 0.2, 2.4, 330, 800, "#9fd8ff", 120)]),
    dict(set="bedroom", bg="#cad8f3", fg="blanket", dur_min=3.8, cam=cam(1.05, 1.15, *WC), lines=[("bf", "[softly] cocoa. and my blanket.")], pre=0.4,
         actors=[kat([[0, K(eyes="teary", mouth="o", look=1)], [1.8, K(eyes="happy", mouth="w", hold="mug", blush="big", look=1, extras=["hearts"])]]),
                 bf([[0, K(eyes="happy", mouth="smirk", hold="mug", look=-1)], [1.8, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], x=[[0, 780], [0.5, 650]])],
         stickers=[("ta-da!", 1.8, 3.8, 555, 800, "#ffd23f", 130)], sfx=[(1.8, "purr", 0.45)]),
])

# ---------------------------------------------------------------- 14. send this 2027 (sweet)
S = dict(set="night", bg="#cdb4db", fg="sofa")
build("send_this_2027", "send this to your person for 2027 💕", [
    dict(S, dur_min=2.2, cam=cam(2.0, 2.2, *KS), lines=[("kat", "[softly] our 2027 goals.")],
         actors=[kat([[0, K(eyes="happy", mouth="w", hold="phone", look=1)]], **k20), bf([[0, K(eyes="open", mouth="w", look=-1)]], **b20)]),
    dict(S, dur_min=3.0, cam=cam(1.05, 1.1, 550, 1150),
         actors=[kat([[0, K(eyes="happy", mouth="w", look=1)]], x=[[0, 380], [2.0, 460]], y=1570, size=950),
                 bf([[0, dict(pose="lie", eyes="closed", mouth="o", extras=["zzz"])], [2.0, K(eyes="happy", mouth="smirk", look=-1, extras=["hearts"])]], **b20)],
         stickers=[("1. more naps", 0.1, 3.0, 540, 1520, "#ffffff", 70, 0), ("2. more snacks", 0.9, 3.0, 540, 1610, "#ffffff", 70, 0),
                   ("3. more cuddles", 1.8, 3.0, 540, 1700, "#ff9fb5", 70, 0)], sfx=[(0.1, "pop", 0.4), (0.9, "pop", 0.4), (1.8, "pop", 0.4)]),
    dict(S, dur_min=2.0, cam=cam(2.0, 2.2, *BS), lines=[("bf", "[smirk] what about gym?")],
         actors=[kat([[0, K(eyes="open", mouth="w", look=1)]], **k20), bf([[0, K(eyes="open", mouth="smirk", look=-1)]], **b20)]),
    dict(S, dur_min=2.4, cam=crash(*KS, shake=[[0, 1.0], [2.4, 0.7]]), lines=[("kat", "[gasps] we don't say that word!")],
         actors=[kat([[0, K(eyes="open", mouth="open", shake=1.0, ears=-1, look=1)]], **k20)],
         stickers=[("*gym?!*", 0.2, 2.4, 380, 800, "#ff6b6b", 120)], sfx=[(0.05, "sting", 0.45)]),
    dict(S, dur_min=3.4, cam=cam(1.05, 1.15, 550, 1150), lines=[("kat", "[whispers] send it to them.")], pre=0.5,
         actors=[kat([[0, K(eyes="happy", mouth="w", blush="big", look=1, extras=["hearts"])]], x=[[0, 380], [0.4, 460]], y=1570, size=950), bf([HAP(0, look=-1)], **b20)],
         stickers=[("swoon", 1.2, 3.4, 550, 800, "#ff9fb5", 130)], sfx=[(0.4, "purr", 0.45)]),
])
