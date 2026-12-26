# KAT 3.0 GUIDE (binding, from Dec 24, 2026)

Approved by the owner (Waqar) on Dec 24, 2026. **This replaces the older style rules, including any line in the task prompt that says "Kat 2.0 = couple skits only", "Kat 1.0 is retired", the old "guilty" recipe, or "copy build_example.py".** Schedule, slots, review step, posting steps, safety rules and the learning loop in the task prompt stay the same.
(The file keeps its old name because the task prompt looks for it.)

## The one test for every script
The viewer must think **"oh my gosh, that's SO her / him / us / my mom"** and tag or send it. If you can't name the exact person someone would tag, throw the idea away.
Kat IS that person. She is a personality everybody knows, drawn as a cute white cat.

## Who we play (rotate; never the same group twice in a row; max 3 couple videos per 7)
- girlfriend / boyfriend · best friend · siblings · mom · dad · coworker · roommate · "your cat" (POV)
- personality types: always hungry, always sleepy, cries at everything, scaredy-cat, dramatic, jealous, always late, overthinker, never texts back, cleans when angry, can't keep a secret, the planner, the loud one, always cold
- celebrations: birthdays, weddings, payday, Friday, exams, holidays and festivals of all kinds. Look up the real date first. Early 2027: New Year, Lunar New Year, Valentine's, Ramadan and Eid, Holi, Easter, Mother's Day. Keep religious ones warm and respectful (food, family, waiting for the sunset); never joke about the faith.
Mix per 7 videos: 4-5 "tag the …", 1-2 "POV: your cat / your mom …", 0-1 "send this to …".

## What already worked (learn the shape, never repeat the topic)
YouTube, up to Nov 26: "POV: your cat when you're sick" 32K · "POV: your cat when you vacuum" 32K · "tag the one who reads the ending first" 27K · "when mom says clean your room" 27K · "tag the person who fixes your bad days" 25K and 110 shares · "tag the one who steals your food" 17K · "tag the friend who brings snacks" 14K · "when your mom says we'll see" 13K.
Why: one tiny true habit, instantly understood, cute, a little teasing or very sweet.
Couple skits from Nov 27 on: median 1.1K on YouTube, none over 3.2K. Talky two-cat scenes on a plain wall do not work.

## Shape of every video: 7-11 seconds, hard limit 12
1. **OPENING (0-1.7 s), use `opening(...)`:** big close-up of Kat, HER EMOTION IS THE STAR and fits the joke. Hook text stacked above her. Her voice starts in the first second.
2. **ONE gag you can see:** something moves, breaks, piles up, disappears, or time passes. Fast cuts (0.4-1.5 s). No scene where nothing happens for more than 1.5 s.
3. **Big reaction** (`crash()` zoom) with her voice.
4. **Punchline** (1-1.5 s) that loops back to the first frame.

## Hook text: hook=(small, mid, KEY)
- small = "tag the one" / "tag the friend" / "send this to" / "POV:". Always small.
- mid = the middle words. KEY = the 1-2 words that carry the joke, max about 12 letters, shown huge in yellow.
- Good: ("tag the one", "who's ready in", "5 minutes") · ("tag the one", "who's scared of", "everything") · ("tag the friend", "who cries at", "ads") · ("POV:", "your cat hears", "cheese")
- "tag" is never the big word. The engine stacks it, then shrinks it to the top. Keep faces below y 640 in the opening.

## Voice: keep it, people love how Kat talks
- Every video has Kat's voice: 1-3 short lines, max about 7 words each, max 130 characters in total per video (stay under 11K ElevenLabs credits a month; stop and report if a run would pass that).
- Kat: `g4hzXZZhL5vwjYdqQDDM`, model `eleven_v4`. Emotional, dramatic, sweet. Tags: [gasps] [giggles] [sniffles] [crying] [sighs] [whispers] [excited] [nervous laugh] [sleepy] [softly] [shouting] [yawns].
- Biscuit (boyfriend, also plays "him", dad or brother): voice Will `bIHbv24MWmeRgasZH58o`. A guest, in at most 3 of 7 videos, max 1 line each.

## Characters: never redesign them
Kat = original white cat, Biscuit = original cream tomcat (`KAT` and `BF` in kat3_lib.py). `look3.py` only adds soft light. Don't add new outlines, fur or eyes.

## Look
- **Never the same room twice in a row; at least 5 different rooms per 7 videos; change `bg` (wall colour) every time.**
- `set`: bedroom, kitchen, living, office, bathroom, park, street, cafe. Add `night=True` for night. Older sets still work: xmas (`lights_on`, `star_at`), snowy (`snow=True`).
- `bg`: #f9d9e6 pink · #ffe3bf peach · #d5e9cf green · #cad8f3 blue · #e4d5f6 lilac · #fff0b8 yellow · #c9ece4 mint.
- `fg` (front furniture): counter, blanket, sofa, desk. With one, put cats at y about 1450-1500; without, y about 1620.
- props: tee, dress (`color`, `rot`), chips, fries (`n` = how many are left), cookie, half_cookie, crumbs, plate, jar (`empty`), cookie_tray, bag, laptop, clock (`text`,`text2`,`switch`), gift, phone, shirt, snowman, zzz_cloud, pillow (`color`, `rot`); bag takes `gift=True` (heart instead of %). On a counter, props sit at y about 1430. All take x/y/s keyframes and t0/t1. You may add ONE simple new prop per batch to `prop()` in skit.py (flat colour, INK outline 8 px).
- Don't overkill: one room and one idea per video.

## How to build
- Copy `engine/build_k3_example.py` to `build_<mon><day>.py`. It uses `kat3_lib.py`: `opening`, `kat`, `bf`, `cam`, `crash`, `build`, `K`.
- First run `python3 build_<x>.py --novoice` (free) and LOOK at every `out/k3_<slug>_check.png`. Fix, then run without the flag to make the voices. Fonts are in `engine/assets/`; Gaegu is optional. Needs pillow, numpy, soundfile, ffmpeg.
- states: pose sit|loaf|lie · eyes open|happy|closed|teary|cry|flat|squeeze · mouth w|open|o|sad|wobble|smirk · look -1..1 · ears -1 (droop) · shake/bounce/wiggle 0-1.5 · blush "big" · hat santa|wizard · bowtie true or a colour · hold heart|flower|cookie|phone|mug|star|gift · extras [sweat, sweat_big, sparkles, hearts, zzz, dots, rain].
- stickers: (text, t0, t1, x, y, colour, size, rot). sfx: (t, kind, volume), kinds pop, boing, crunch, purr, ding, whoosh, sting, gulp, tada.
- Check every video: emotion clear with the sound off; hook readable in 1 second; nothing covers a face; something moves every 1.5 s; the ending loops; under 12 s.

## Quantity and posting
- Stay at 14 a week: 7 per SCRIPT run (Mon and Thu), both daily slots. (Exception: the January swap in KAT_STATUS.md, 14 per run for two batches.) If usage or quality slips, make fewer good ones and say so in the report.
- mp4 path: `YYYY-MM/k3_<slug>.mp4`.
- Post text: the hook as one sentence + emoji + one fun line + **"send this to them 💌"** + #katthecat #catcartoon #relatable #tagafriend #fyp + 1-2 fitting tags. Use #couplegoals only on couple videos.

## Learning loop: YouTube first
YouTube has almost all the followers, so judge hits and flops by YouTube views and shares, then Instagram shares. Compare Kat 3.0 videos with 3.7K (the old median). Tag each post in the log with who it plays (gf, bf, friend, sibling, mom, dad, coworker, cat, type, festival) and lean toward the winners, max 3 of one kind per 7.
