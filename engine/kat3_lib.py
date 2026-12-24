"""Kat 3.0 helpers. Every batch builder starts with:  from kat3_lib import *
Test the look without spending voice credits:  python3 build_xxx.py --novoice [slug ...]"""
import json, os, subprocess, sys, urllib.request

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for _d in ("kat2/audio", "out"): os.makedirs(_d, exist_ok=True)
VOICE = {"kat": "g4hzXZZhL5vwjYdqQDDM", "bf": "bIHbv24MWmeRgasZH58o"}
KAT = {"color": "#ffffff", "inner": "#ffb7c5"}
BF = {"male": True, "color": "#f3e2c4", "inner": "#d6bf98", "brow_col": "#8a6a40", "eye_style": "sleepy", "nose_col": "#8a6a40", "big_nose": True}
NOVOICE = "--novoice" in sys.argv
ONLY = {a for a in sys.argv[1:] if not a.startswith("--")}
K = lambda **kw: dict(dict(pose="sit"), **kw)


def _key():
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    return k or open(os.path.expanduser("~/.kat/key")).read().strip()


def voice(tag, who, text):
    """Returns (wav, seconds). `text` may also be a path to an existing .wav."""
    if text.endswith(".wav"):
        wav = text
    else:
        wav = f"kat2/audio/{tag}.wav"
        if NOVOICE:
            wav = f"kat2/audio/{tag}_silent.wav"; n = max(.8, .075 * len(text.split("]")[-1]))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(n), wav], check=True)
        elif not os.path.exists(wav):
            req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE[who]}?output_format=mp3_44100_128",
                                         data=json.dumps({"text": text, "model_id": "eleven_v4"}).encode(), headers={"xi-api-key": _key(), "Content-Type": "application/json"})
            mp3 = wav[:-4] + ".mp3"; open(mp3, "wb").write(urllib.request.urlopen(req, timeout=120).read())
            cut = "silenceremove=start_periods=1:start_threshold=-40dB,areverse"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-af", f"{cut},{cut}", "-ac", "1", "-ar", "44100", wav], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav], capture_output=True, text=True).stdout)
    return wav, d


def cam(z0=1.0, z1=1.05, x=540, y=1130, dur=6, shake=None):
    c = {"zoom": [[0, z0], [dur, z1]], "x": [[0, x]], "y": [[0, y]]}
    return dict(c, shake=shake) if shake else c


def crash(x=540, y=1250, z=1.45, shake=((0, .9), (.5, .5), (4, .3))):
    """Fast zoom-in for the big reaction."""
    return {"zoom": [[0, 1.0], [.2, z], [6, z + .05]], "x": [[0, x]], "y": [[0, y]], "shake": [list(k) for k in shake]}


def _kf(v): return [[0, v]] if isinstance(v, (int, float)) else v


def kat(states, x=540, y=1620, size=1080, **kw):
    states = states if isinstance(states, list) else [[0, states]]
    return dict(char=KAT, who="kat", x=_kf(x), y=_kf(y), size=size, states=states, **kw)


def bf(states, x=790, y=1600, size=1120, **kw):
    states = states if isinstance(states, list) else [[0, states]]
    return dict(char=BF, who="bf", x=_kf(x), y=_kf(y), size=size, states=states, **kw)


def opening(state, line=None, set="living", bg="#f9d9e6", who="kat", dur_min=1.7, **kw):
    """ALWAYS the first shot: big close-up, the emotion is the star, hook text stacked above it. Voice starts at 0.12 s."""
    a = (kat if who == "kat" else bf)(state, x=540, y=1740, size=1540)
    return dict(dict(set=set, bg=bg, dur_min=dur_min, pre=.12, post=.25, lines=[(who, line)] if line else [], actors=[a], sfx=[(0.0, "pop", .35)]), **kw)


def build(slug, hook, shots, mood="sweet", caption=None, hook_color="#ffd23f", music=.28):
    """hook=(small, mid, KEY). Shots: dur_min, pre, post, lines=[(who,text)], stickers=[(text,t0,t1,x,y,color,size,rot)], sfx=[(t,kind,vol)] + render keys."""
    if ONLY and slug not in ONLY: return None
    out, voices, stickers, sfx, t = [], [], [], [], 0.0
    for i, sh in enumerate(shots):
        sh = dict(sh); cur = sh.pop("pre", .25)
        for j, (who, text) in enumerate(sh.pop("lines", [])):
            wav, d = voice(f"{slug}_{i}{j}", who, text); voices.append(dict(file=wav, t=round(t + cur, 2), who=who)); cur += d + .2
        dur = max(sh.pop("dur_min", 1.2), cur + sh.pop("post", .3))
        for s in sh.pop("stickers", []):
            s = tuple(s) + (540, 760, "#ffffff", 110, -5)[len(s) - 3:]
            stickers.append(dict(text=s[0], t0=round(t + s[1], 2), t1=round(t + min(s[2], dur), 2), x=s[3], y=s[4], color=s[5], size=s[6], rot=s[7]))
        sfx += [dict(t=round(t + a, 2), kind=k, vol=v) for a, k, v in sh.pop("sfx", [])]
        out.append(dict(sh, dur=round(dur, 2))); t += dur
    sk = dict(caption=caption or " ".join(x for x in hook if x), hook=list(hook), hook_color=hook_color, mood=mood, music_level=music, shots=out, voices=voices, stickers=stickers, sfx=sfx)
    json.dump(sk, open(f"kat2/{slug}.json", "w"), indent=1)
    import skit
    mp4 = f"out/k3_{slug}.mp4"; skit.render(sk, mp4)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vf", f"fps={10 / t:.4f},scale=270:-1,tile=5x2", "-frames:v", "1", f"out/k3_{slug}_check.png"])
    print(f"{slug}: {t:.1f} s -> {mp4}  (look at out/k3_{slug}_check.png)" + ("  ** over 12 s, cut it **" if t > 12 else "")); return sk
