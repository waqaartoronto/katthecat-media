"""Example Kat 3.0 video. Copy this file for each batch: build_<mon><day>.py. (This topic is used: write your own.)"""
from kat3_lib import *
import random

random.seed(4)
COL = ["#ff8fab", "#9ec5ff", "#ffd23f", "#b9a2ec", "#7fd6b0", "#ff9f6b"]
PILE = [dict(kind=random.choice(["tee", "dress"]), x=[[0, 540 + (-1 if i % 2 else 1) * random.uniform(270, 480)]], y=[[0, 1650 - (i // 6) * 95 + random.uniform(-25, 25)]],
             s=[[0, 1.35]], rot=[[0, random.uniform(-.9, .9)]], color=random.choice(COL)) for i in range(24)]
R = dict(set="bedroom", bg="#f9d9e6")
t1 = "[excited] five minutes, babe!" if "--reuse" not in sys.argv else "kat2/audio/t1.wav"
t2 = "[crying] i have NOTHING to wear!" if "--reuse" not in sys.argv else "kat2/audio/t2.wav"

build("example_five_minutes", ("tag the one", "who's ready in", "5 minutes"), [
    # 1. OPENING: emotion close-up + hook + voice in the first second
    opening(K(eyes="open", mouth="wobble", look=.9, blush="big", extras=["sweat"]), t1, **R),
    # 2. ONE gag, fast: outfit changes, clothes pile up, day turns to night
    *[dict(R, night=i > 1, dur_min=.42, pre=0, post=0, cam=cam(1.0, 1.02), props=PILE[: 6 * (i + 1)], sfx=[(0, "pop", .4)],
           actors=[kat(K(**o))]) for i, o in enumerate([dict(eyes="open", mouth="smirk", hat="wizard"), dict(eyes="flat", mouth="w", bowtie=True),
                                                       dict(eyes="open", mouth="o", hat="santa"), dict(eyes="flat", mouth="sad", bowtie="#4c8bf5")])],
    # 3. BIG reaction with her voice
    dict(R, night=True, cam=crash(), props=PILE, lines=[("kat", t2)], pre=.15, actors=[kat(K(eyes="cry", mouth="open", ears=-1, shake=.6, extras=["sweat_big"]))], sfx=[(0, "sting", .3)]),
    # 4. Punchline that loops back to the start
    dict(R, night=True, dur_min=1.5, props=PILE, actors=[kat(K(pose="loaf", eyes="happy", mouth="w", blush="big"))], stickers=[("ok NOW 5 minutes", .1, 9, 540, 900, "#ffffff", 104, -4)], sfx=[(.1, "ding", .35)]),
])
