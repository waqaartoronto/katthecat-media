# Kat autopilot status

## ⭐ KAT 3.0 IS THE STANDARD (owner approved, Dec 24, 2026)
- Every video must follow the guide. A daily check looks for mistakes; if you can't meet a rule, say so in the report instead of quietly going back to the old style.
- From the next SCRIPT run on, every new script is **Kat 3.0**. Read `engine/KAT2_GUIDE.md` in full first: it was rewritten on Dec 24 and overrides older style rules, also those in the task prompt.
- No more old-style couple skits. The test for each script: "oh my gosh, that's SO her / him / us".
- The owner can't easily edit the task prompt, so where it still says "Kat 2.0 = couple skits only", "KAT2 couple recipe" or "copy build_example.py", follow this file and the guide. Use `--novoice` first and look at every check picture.
- Tools: `engine/kat3_lib.py`, `engine/build_k3_example.py`. Old builders (`build_dec*`, `build_jan*`, `build_example.py`) are history: don't copy them.
- **JANUARY SWAP (owner said yes on Dec 24): new Kat 3.0 videos replace the 28 old videos booked Jan 1 12:00 → Jan 14 19:30.**
  - Batch 1: SCRIPT Thu Dec 24, PRODUCTION Fri Dec 25: **14 videos** for Jan 1 12:00 → Jan 7 19:30. Jan 1 opens the year: strongest idea first, New Year feeling on Jan 1-2, then everyday people.
  - Batch 2: SCRIPT Mon Dec 28, PRODUCTION Tue Dec 29: **14 videos** for Jan 8 12:00 → Jan 14 19:30.
  - How: never delete. After a new mp4 is pushed and its raw URL returns 200, use getScheduledPosts, find the post in that slot, and call updateScheduledPost with its id + uuid: same date, time, providers and settings, only `media`, `text`, `youtubeData.title` and `tiktokData.title` change. One at a time, then read it back. If a new video isn't ready, the old one simply stays, so no slot is ever empty.
  - Which posts are old: Metricool renames files, so do NOT go by file name. The 28 old posts are these uuids (uuid stays the same after an update, id changes). A post whose text has "send this to them" is already swapped: skip it. Leave Dec 24-31 alone.
    - (Jan 1-7: all 14 swapped on Dec 25; Jan 8-14: all 14 swapped on Dec 29. List empty, swap finished.)
  - The topics of swapped-out videos were never posted: they are free to reuse with a fresh 3.0 idea (never the same script).
  - Write "SWAP DONE Jan 1-7" / "SWAP DONE Jan 8-14" in the run log. After that, normal work: 7 per run from the next empty slot (Jan 15).
- In the SCRIPT report, start the table with "Kat 3.0" and give for each video: slot | hook (small / mid / KEY) | who people will tag | Kat's emotion | the gag in one line.

## Pending review
**KAT 3.0 · 7 new videos (Fri Jan 15 12:00 → Mon Jan 18 12:00).** Written 2026-12-31. These are NEW posts in empty slots (createScheduledPost), no swap. All: 7-11 s, opening close-up → gag → crash() → loop. Build file: `engine/build_k3_jan15.py`, mp4 `2027-01/k3_<slug>.mp4`. New prop this batch: `cheese` (yellow wedge with holes). No negative `ears` values.

### 1. Fri Jan 15 12:00 · payday_rich
- Plays: type: big spender · Emotion: rich and glamorous, then shocked
- Hook: tag the one / who's only rich on / **PAYDAY**
- Room: street · bg #fff0b8 yellow
- 1 Opening, Kat: "[excited] i'm RICH!"
- 2 Gag: 5 cuts of .5 s: bags and gifts pile up around her (1 → 3 → 5 → 8 → 11) while the sticker drops: "$900" → "$540" → "$210" → "$38" → "$2"
- 3 Crash zoom, Kat: "[gasps] where did it GO?!"
- 4 Punchline: bags behind her, she holds up one single fry, sticker "see you in 2 weeks"
- Props and sfx: bag, gift, fries n=1 · sfx pop x5, sting, ding
- Post: tag the one who's only rich on payday · it was a beautiful four hours. 💸 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #payday #friday
- Why: lesson: solo Kat as someone you know; posted on a real payday Friday; money falls every cut

### 2. Fri Jan 15 19:30 · hears_cheese
- Plays: your cat · Emotion: asleep, then laser focus
- Hook: POV: / your cat hears / **CHEESE**
- Room: kitchen (counter) night · bg #cad8f3 blue
- 1 Opening, Kat: "[whispers] was that... cheese?"
- 2 Gag: 4 cuts of .5 s, cheese on the counter stays still, Kat is closer every cut without ever moving: only ears at the far edge → half a face → next to it → face filling the screen
- 3 Crash zoom, Kat: "[shouting] i haven't eaten in YEARS!"
- 4 Punchline: cheese gone, crumbs, Kat in an innocent loaf, sticker "what cheese?"
- Props and sfx: NEW PROP cheese, crumbs · sfx pop, boing x3, sting, crunch
- Post: POV: your cat hears cheese · she was asleep two floors away. 🧀 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #catlife #catsoftiktok
- Why: lesson: "POV: your cat" = best YouTube format (32K twice)

### 3. Sat Jan 16 12:00 · mom_wrong_name
- Plays: mom · Emotion: confident, then totally lost
- Hook: POV: / your mom forgot your / **NAME**
- Room: living · bg #ffe3bf peach
- 1 Opening, Kat: "[shouting] Anna! Max! no... Ben!"
- 2 Gag: 5 cuts of .45 s, a new face and a name sticker each time: "your sister" → "your cousin" → "your aunt" → "the dog" → "the neighbor's dog"
- 3 Crash zoom, Kat: "[sighs] YOU! whoever you are!"
- 4 Punchline: Kat sweet, holds a heart, voice "[softly] dinner's ready, Max.", sticker "max is the dog"
- Props and sfx: hold heart · sfx pop x5, sting, ding
- Post: POV: your mom forgot your name · she made you. she picked it. 💛 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #momsoftiktok #momlife
- Why: mom works on YouTube (27K, 13K); readable with the sound off

### 4. Sat Jan 16 19:30 · cant_whisper
- Plays: best friend: the loud one · Emotion: sneaky, then LOUD
- Hook: tag the friend / who can't / **WHISPER**
- Room: cafe · bg #e4d5f6 lilac
- 1 Opening, Kat: "[whispers] okay, don't look, but..."
- 2 Gag: 4 cuts of .5 s, Kat leans in closer and her mouth gets bigger, sticker "volume 1" → "volume 20" → "volume 60" → "volume 100", cookie and plate shake harder each time
- 3 Crash zoom, Kat: "[shouting] he's RIGHT THERE!"
- 4 Punchline: Biscuit pops in at the edge, staring, no line; Kat hides behind her mug, sticker "everyone heard"
- Props and sfx: plate, cookie, hold mug · Biscuit silent · sfx pop x4, sting, gulp
- Post: tag the friend who can't whisper · the next table knows everything now. 🤫 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #bestfriend #bestie
- Why: lesson: one tiny true habit; big emotion flip

### 5. Sun Jan 17 12:00 · dad_lights
- Plays: dad · Emotion: tired, then outraged
- Hook: tag the dad / who turns off every / **LIGHT**
- Room: bedroom (day look = light on, night=True = light off) · bg #d5e9cf green
- 1 Opening, Kat: "[sighs] who left this on?"
- 2 Gag: 5 cuts of .45 s, same spot: off → on → off → on → off, Kat angrier each time, sticker "click" jumps around
- 3 Crash zoom, Kat: "[shouting] we don't own the power company!"
- 4 Punchline: dark room, Kat walks off proud and bumps (boing, shake), sticker "saved: 2 cents"
- Props and sfx: bowtie blue · sfx pop x5, sting, boing
- Post: tag the dad who turns off every light · you were still in the room. 💡 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #dadsoftiktok #dadlife
- Why: dad habit everybody knows; the whole screen changes every cut

### 6. Sun Jan 17 19:30 · picks_a_movie
- Plays: girlfriend / boyfriend (couple) · Emotion: very serious about it
- Hook: tag the one / who picks a movie for / **2 HOURS**
- Room: living (sofa) night · bg #f9d9e6 pink
- 1 Opening, Kat: "[softly] hmm... not this one."
- 2 Gag: 4 cuts of .5 s, clock 8:00 → 8:40 → 9:20 → 10:00; fries n = 8 → 5 → 2 → 0; Biscuit goes from happy to flat to fast asleep, Kat never looks away
- 3 Crash zoom, Kat: "[excited] found it!"
- 4 Punchline: Biscuit asleep with zzz, Kat glowing, voice "[whispers] we've seen it 12 times.", sticker "movie night"
- Props and sfx: clock, fries · Biscuit silent · sfx pop x4, tada, purr
- Post: tag the one who picks a movie for 2 hours · the snacks never had a chance. 🍿 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #couplegoals #movienight
- Why: the only couple video of the 7; time passes on screen; Sunday night

### 7. Mon Jan 18 12:00 · before_coffee
- Plays: coworker · Emotion: dead inside, then pure sunshine
- Hook: tag the coworker / don't talk to them before / **COFFEE**
- Room: office (desk) · bg #c9ece4 mint
- 1 Opening, Kat: "[sighs] not yet."
- 2 Gag: 4 cuts of .5 s: phone rings, flat stare → laptop opens, flat stare → mug appears, one sip, eyes half awake → second sip, sparkles
- 3 Crash zoom, Kat: "[excited] GOOD MORNING!"
- 4 Punchline: no mug, flat face again, same frame as the opening, sticker "cup empty"
- Props and sfx: phone, laptop, hold mug · sfx ding, pop, gulp x2, tada, boing
- Post: tag the coworker you can't talk to before coffee · she loves you. after 10 am. ☕ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #coworkers #monday
- Why: Monday noon; perfect loop back to the first frame

## Scheduled
Booked through Thu Jan 14, 19:30. Next empty slot: Fri Jan 15, 12:00 (Waqar travels Dec 18 - Jan 15).
- Nov 30 19:30 advent · Dec 1 on_read, shake_gift · Dec 2 forgot, cookie_dough · Dec 3 not_cold, xmas_movie · Dec 4 one_more_game, group_chat · Dec 5 wrapping_nap, matching_sweaters · Dec 6 lost_gift, text_from_couch · Dec 7 my_moon, we_need_to_talk · Dec 8 double_text, first_snow · Dec 9 same_order, im_fine · Dec 10 every_story, too_many_lights (12:00 then 19:30 each day). Builders: engine/build_dec1.py, engine/build_dec7.py.
- Dec 11 three_am, still_mad · Dec 12 pick_the_tree, peeks_phone · Dec 13 warmest_hands, burnt_cookies · Dec 14 wishlist, fake_surprised · Dec 15 day_off, cant_tease_back · Dec 16 ugly_ornament, xmas_songs · Dec 17 gift_shopping, xmas_spirit_loading (12:00 then 19:30). Builder: engine/build_dec11.py.
- Dec 18 packs_too_much, wrapping_loading · Dec 19 stole_santa_hat, while_shes_out · Dec 20 mistletoe_everywhere, meet_her_family · Dec 21 no_gifts_this_year, regift · Dec 22 paragraph_text, naughty_or_nice · Dec 23 im_your_gift, dec23_shopper · Dec 24 tracking_santa, christmas_eve_1159 (12:00 then 19:30). Builder: engine/build_dec18.py.
- Dec 25 hinted_3_months, dinner_loading · Dec 26 soft_launch, man_cold · Dec 27 still_love_me_call, what_day_is_it · Dec 28 resolution_lists, nye_outfit_loading · Dec 29 shrunk_sweater, snowman_of_her · Dec 30 countdown_practice, innocent_me · Dec 31 stay_up_midnight, nye_1159 (12:00 then 19:30). Builder: engine/build_dec25.py.
- Kat 3.0 (swapped in Dec 25): Jan 1 my_year [type], cat_diet [cat] · Jan 2 plans_cancelled [friend], good_gift_bag [mom] · Jan 3 thermostat [dad], too_many_pillows [gf] · Jan 4 still_on_vacation [coworker], telling_mom [sibling] · Jan 5 bathroom_guard [cat], sorry_to_everything [friend] · Jan 6 dishes_soaking [roommate], cant_find_anything [bf] · Jan 7 googles_symptoms [type], proud_of_you [anyone] (12:00 then 19:30). Builder: engine/build_k3_jan1.py.
- Kat 3.0 (swapped in Dec 29): Jan 8 cat_5am [cat], nothing_to_wear [friend] · Jan 9 mom_video_call [mom], tiny_spider [type] · Jan 10 no_instructions [dad], says_what [couple] · Jan 11 office_freezing [coworker], bigger_half [sibling] · Jan 12 new_cat_bed [cat], cries_at_ads [friend] · Jan 13 mom_were_leaving [mom], cleans_when_angry [type] · Jan 14 baby_voice [gf], needs_a_nap [anyone] (12:00 then 19:30). Builder: engine/build_k3_jan8.py.

## Used topics (never repeat)
"ready in 5 minutes" (Kat 3.0 sample), always late, hangry, falls asleep in movies, steals your food, one more hug, overthinker/text back, waiting all day for you, blanket stealer, always on phone, 100 reels a day, "i'm not hungry" fries, snooze 10 times, sings in the car, "i don't mind" dinner, fixes your bad days, "almost ready", "we have food at home", "i'll be quick" store, steals the remote, gym buddy, laughing at the worst time, memes at 3am, ice cold feet, cat when you sit on the floor, "just one episode", steals your hoodie, never lets you pay, mom says "we'll see", replies "k", takes 100 photos of you, always wants dessert, loses their keys, dad's shortcut, cat when you're on a call, dances in the kitchen, daily packages, talks to plants, mom "clean your room", plans every trip, cat on a rainy day, can't keep secrets, talks during movies, types for 10 minutes, long voice notes, "i missed you", brings snacks, bad at goodbyes, cat when you're sick, worst jokes, 50 tabs open, bubble wrap, cat when you vacuum, always on 1%, mom finds your hiding spot, reads the ending first, names every dog, steals your spot, dad naps on the couch, loudest sneeze, black friday "just looking", while they're out partying, wizard laptop fix, send this to your person (cocoa/snow/boop), piggyback star on the tree, loading date night, 11:59pm nov 30 christmas, advent calendar early, leaves you on read, shakes every gift, pretends he forgot, eats the cookie dough, "not cold", cries at christmas movies, "one more game", screenshots your texts, asleep wrapping gifts, matching sweaters, hides your gift too well, texts from the next room, my moon montage, "we need to talk", double texts, first snowball, same order, "i'm fine", posts you on every story, 1000 christmas lights, worm question at 3am, still mad (gifts fail, hug wins), can't pick a christmas tree, peeks at your phone, warmest hands, burnt christmas cookies, 10 foot wishlist, already saw their gift, real day off, can't tease back, hides your homemade ornament, xmas songs since nov 1st, gift shopping for himself, christmas spirit loading, packs too much, wrapping gift loading, steals santa hat, decorates while she's out, mistletoe everywhere, meets her family, "no gifts this year", regift, paragraph text, naughty or nice loading, "i'm your gift", dec 23 shopper, tracking santa, 11:59pm christmas eve, hinted for 3 months, christmas dinner loading, soft launch, man cold, "do you still love me" call, what day is it, resolution lists, nye outfit loading, shrunk sweater, snowman of her, countdown practice, poor innocent me, stay up till midnight, 11:59pm new year's eve, random day each month recap, resolution broken jan 1, new year new me 5am, contact name, door open in january, "i'm not jealous", "i'll cook tonight", old baby photos, 30 day challenge, cut own bangs, flowers for no reason, closet clean before guests, used all the hot water, send this 2027 goals, tries to act nonchalant, "do whatever you want", mad at you for a dream, "come outside" text, "what are you thinking about?", "i'm not tired", "we need to save money", bedtime questions, "calm down", "never mind", ask him how he feels, full name, "be honest" (same bow), wrong but won't admit it (penguins), "this is my year", cat when you start a diet, happy when plans get cancelled, mom saves gift bags, dad guards the thermostat, too many pillows, still on vacation at work, "telling mom", cat when you go to the bathroom, says sorry to everything, dishes are soaking, can't find anything, googles symptoms, someone you're proud of, cat at 5am, nothing to wear, mom on a video call, scared of spiders, dad never reads instructions, heard you but says "what?", always freezing at work, wants the bigger half, cat's new bed (box), cries at ads, mom says we're leaving, cleans when angry, secret baby voice, needs a nap
Unused old topics (ok to reuse as couple skits): (none left).
## Notes
- Dec 24-31: top IG = "man cold" (1374), "hinted 3 months" (1348); bottom = "tracking santa" (144), "nye outfit" (148). TikTok top = "what day is it" (611), "nye outfit" (561); bottom = "hinted" (32), "innocent me" (319, only hours old). YouTube Dec 10-28 (all old couple style): median 1040, top = "3am" (3036), "day off" (2597); 6 shares in total over 38 videos. First Kat 3.0 stats come with the next SCRIPT run.
- Dec 21-28: top IG = "no gifts this year" (1540), "man cold" (1372); bottom = "tracking santa" (143), "naughty or nice" (155). TikTok top = "meets her family" (862), "no gifts" (588); bottom = "hinted 3 months" (32), "what day is it" (182, only hours old). YouTube Dec 7-25 (all old couple style): median about 1.07K, top = "3am" (3035), "day off" (2597), "no gifts" (2297); almost no shares. First Kat 3.0 posts go out Jan 1, so no 3.0 stats yet.
- Production setup (one time): environment Network access allows api.elevenlabs.io (done Nov 26); ElevenLabs key goes in the environment variable ELEVENLABS_API_KEY. engine/preflight.py checks both. The key has no user_read permission (fine: TTS works). Render with /usr/local/bin/python3; if PIL import fails, pip install --ignore-installed pillow.
- Nov 26-Dec 3: top IG = "11:59pm nov 30" (1338), "date night loading" (1315); bottom = "shakes every gift" (124), "black friday" (129). TikTok top = "date night" (829), "wizard" (537); bottom = "sneeze" (118), "send this" (145). Lean: trend formats + sweet payoffs.
- Nov 23-30: top IG = "always on 1%" (1318), "out partying" (1279); bottom = "black friday" (129), "dad naps" (142). TikTok top = "mom hiding spot" (675), "wizard laptop" (527). Lean: couple skits, loading/send-this formats.
- Nov 30-Dec 7: top IG = "matching sweaters" (1372), "11:59pm nov 30" (1340), "date night loading" (1317), "pretends he forgot" (1213); bottom = "shakes every gift" (126), "advent" (150). TikTok top = "date night" (834), "advent" (710); bottom = "xmas movie" (235), "next room" (301). Lean: "when he/she…" + sweet reveal.
- Dec 3-10: top IG = "matching sweaters" (1374), "we need to talk" (1349), "i'm fine" (1311); bottom = "same order" (173), "not cold" (205). TikTok top = "sweaters" (817), "send this to your moon" (518); bottom = "xmas movie" (235), "same order" (329). Lean: quote hooks + twist, texting.
- Dec 10-17: top IG = "can't tease back" (1357), "i'm fine" (1334), "warmest hands" (1293); bottom = "ornament" (114), "every story" (120), "pick a tree" (122). TikTok top = "day off" (579), "tease back" (552); bottom = "burnt cookies" (422), "saw gift" (437). Lean: couple moods + quote hooks.
- Dec 14-21: top IG = "can't tease back" (1364), "gift shopping" (1172); bottom = "christmas spirit loading" (26), "ornament" (114). TikTok top = "saw gift" (651), "packs too much" (596); bottom = "meets her family" (162, only hours old), "burnt cookies" (423). YouTube Nov 30-Dec 18: median 1092 vs 3.4K baseline; top = "3am" (3030), "day off" (2580). Lean: her moods, rapid questions, quote hooks.
- Dec 17-24: top IG = "no gifts this year" (1539), "paragraph text" (1309); bottom = "christmas spirit loading" (28), "xmas songs" (153). TikTok top = "meets her family" (860), "santa hat" (619); bottom = "dec 23rd" (322, new), "i'm your gift" (504). YouTube Dec 3-21: top = "3am" (3031), "day off" (2596); bottom = "sweaters" (214), "cookie dough" (262).
Stats lean (Dec 24, YouTube): "POV: your cat" and mom/dad get the most views, "tag the…" gets the most shares; use both. Halloween saved for Oct 2027.
- Nov 16-23: top = "types for 10 minutes" (1826), "bad at goodbyes" (1534), "i missed you" (1502); bottom = "bubble wrap", "50 tabs", "POV: cat when sick". Lean: texting + sweet payoffs, "tag the one who…".
- Nov 19-26: top IG = "types for 10 min" (1827), "bad at goodbyes" (1537), "i missed you" (1503), "always on 1%" (1317); bottom = "mom finds hiding spot" (143), "cat when sick" (135). TikTok all low (53-545). Lean: texting + sweet payoffs, keep "tag the one who…".
## Lessons
- 2026-12-24: on YouTube, where almost all followers are, solo Kat as someone you know beats couple skits by ~3x (evidence: 58 videos to Nov 26 median 3.7K, 11 over 10K; 48 couple-era videos Nov 27-Dec 20 median 1.1K, none over 3.2K). The older lessons below came from Instagram (about 20 followers): use them only for topic ideas.
- 2026-11-30: couple skits beat solo-cat posts on IG ~6x (evidence: out_partying 1279, send_this 1214, date_night 1126 vs solo dad_naps 142, names_dog 194; YouTube per-post not pulled, baseline median 3.4K).
- 2026-12-03: trend formats ("me at 11:59pm", loading bar, "while they're out", "send this") and sweet payoffs hit ~3x; christmas-object "tag the one who" skits flop (evidence: nov30_1159 1338, date_night 1315, out_partying 1279 vs shake_gift 124, advent 148, piggyback 181; IG median 376).
- 2026-12-07: "when he/she…" hooks beat "tag the one who…" ~3x on IG, except texting topics (evidence: sweaters 1372, forgot 1213, one_more_game 827 vs not_cold 205, cookie_dough 240, xmas_movie 277; IG median ~450).
- 2026-12-10: "when she says <quote>" hooks with a misunderstanding twist hit ~2.3x; non-texting "tag the one who" keeps flopping (evidence: we_need_to_talk 1349, im_fine 1311 vs same_order 173, not_cold 205; IG median ~600).
- 2026-12-17: relationship-mood topics (her moods, double standards, 3am questions) hit ~3x whatever the hook; christmas-object topics flop even with "when he" (evidence: cant_tease_back 1357, im_fine 1334, still_mad 1289 vs ornament 114, tree 122, wishlist 161; IG median 399).
- 2026-12-21: rapid question/answer skits about her mood are the top 2 on YouTube, ~2.5x (evidence: three_am 3030, day_off 2580 vs median 1092 for Nov 30-Dec 18).
- 2026-12-24: an Instagram hit is not a YouTube hit; pick topics by YouTube (evidence: sweaters 1372 on IG but 214 on YouTube, cant_tease_back 1364 vs 1031, we_need_to_talk 1349 vs 1192; YouTube median 1092 for Dec 3-21).
- 2026-12-31: "his X vs mine" side-by-side comparisons flop on YouTube (evidence: resolution_lists 269 [3 days old], paragraph_text 472, man_cold 936 vs median 1040 for Dec 10-28).
## Hook bank
- "ways we are complete opposites" → two fast matching shots, Kat wild, the other one asleep
- "if you want to understand her, look at her cat" → Kat shows her owner's habits one by one
- "you moved ONE leg" → Kat was cuddling, now she leaves forever, dramatic
- "girls are like..." → Kat explains with a silly object, one line, very serious face
- "you start changing the sheets" → a Kat-shaped lump appears under them
- "my girl at 3am:" → Kat wakes him with a dramatic question
- "still mad. (gift fails) ...hug wins" → grumpy Kat, he tries everything
- "relationship be like:" → one silent visual gag, no lines
- "when she can tease you but you can't tease back" → double standard
- "when she takes a real day off" → rapid yes/no questions
- "when she calls just to ask if you still love her" → Kat calls him at work, 4 min apart
- "him with a cold vs me with a cold" → side-by-side dramatic comparison
- "poor innocent me 😇" → sticker list of his crimes, then reveal Kat's crimes
- "mad at each other but still cuddling" → back-to-back, then paw sneaks over
- "when you roast your girl" → quick roast ping-pong that ends in a hug
- "three whole days without a fight. watch this." → peace lasts four seconds
- "go on. tell her what you did." → he shows Kat the evidence on his phone
- "i asked him to do ONE thing" → a tiny chore becomes a disaster
- "me, explaining why i'm right" vs "him, already agreeing" → two-cat argument, he folds fast
- "this is what he sees when i just woke up" → messy Kat, then his sparkly version
## Run log
- 2026-12-24: engine upgraded to Kat 3.0 from a Cartoons chat (rooms, light, stacked hook, helpers, guide). No posts changed.
- 2026-11-23: moved autopilot to this GitHub task (old chat task had no repo/project access).
- 2026-11-23 (Mon): SCRIPT step: KAT_STATUS.md seeded; 14 skits written to Pending review (Nov 30 19:30 → Dec 7 12:00).
- 2026-11-24 (Tue): PRODUCTION blocked: api.elevenlabs.io refused by the cloud environment's network policy (HTTP 403 at proxy). No videos made, nothing scheduled. Builder for the 14 pending skits saved as engine/build_dec1.py (ready to run once ElevenLabs is allowed). Pending review unchanged.
- 2026-11-26 (Thu): SCRIPT step: 7 more skits (15-21, Dec 7 19:30 → Dec 10 19:30) added to Pending review. ElevenLabs still blocked at the proxy (403), so production will fail again until the environment allows api.elevenlabs.io. Booked through Nov 30 12:00.
- 2026-11-27 (Fri): PRODUCTION blocked: api.elevenlabs.io is now reachable, but the ElevenLabs key in the task prompt is truncated (only "sk_…") and ELEVENLABS_API_KEY is not set. No videos made, nothing scheduled. Pending review unchanged (21 skits, Nov 30 19:30 → Dec 10 19:30).
- 2026-11-27 (Fri, rerun 10:20 pm): PRODUCTION done: key in ELEVENLABS_API_KEY works for TTS. Rendered + checked all 21 pending skits, scheduled Nov 30 19:30 → Dec 10 19:30 (one Metricool 502, retried once after 4 min, ok). Booked through Dec 10.
- 2026-11-30 (Mon): SCRIPT step: 14 skits (Dec 11 12:00 → Dec 17 19:30) in Pending review. 1 lesson, 5 hooks added.
- 2026-12-01 (Tue): PRODUCTION done: rendered + checked 14 skits (re-framed 2 close-ups where the caption covered Kat's eyes), scheduled Dec 11 12:00 → Dec 17 19:30. Booked through Dec 17.
- 2026-12-03 (Thu): SCRIPT step: 14 skits (Dec 18 12:00 → Dec 24 19:30) in Pending review. 1 lesson added. Booked through Dec 17.
- 2026-12-04 (Fri): PRODUCTION done: rendered + checked 14 skits (moved stickers hidden behind the caption in 5, reframed the santa-hat reveal), scheduled Dec 18 12:00 → Dec 24 19:30. Booked through Dec 24.
- 2026-12-07 (Mon): SCRIPT step: 14 skits (Dec 25 12:00 → Dec 31 19:30) in Pending review. 1 lesson, 5 hooks added. Booked through Dec 24.
- 2026-12-08 (Tue): PRODUCTION done: rendered + checked 14 skits (moved clock/time gags to stickers so they stay on screen, moved stickers out from under the caption, tray off Kat's face, new snowman prop), scheduled Dec 25 12:00 → Dec 31 19:30. Booked through Dec 31.
- 2026-12-10 (Thu): SCRIPT step: 14 skits (Jan 1 12:00 → Jan 7 19:30) in Pending review. 1 lesson added. Booked through Dec 31.
- 2026-12-11 (Fri): PRODUCTION done: rendered + checked 14 skits (shrank long text stickers that ran off screen, moved the 2027 goals list off the faces, closet sticker out from under the caption), scheduled Jan 1 12:00 → Jan 7 19:30. Booked through Jan 7.
- 2026-12-17 (Thu): SCRIPT step: 7 skits (Jan 8 12:00 → Jan 11 12:00) in Pending review. 1 lesson added. Booked through Jan 7.
- 2026-12-18 (Fri): PRODUCTION done: rendered + checked 7 skits (moved top stickers to the bottom strip so nothing covers faces or hides under the caption; centred long stickers), scheduled Jan 8 12:00 → Jan 11 12:00. Booked through Jan 11 12:00.
- 2026-12-21 (Mon): SCRIPT step: 7 skits (Jan 11 19:30 → Jan 14 19:30) in Pending review. 1 lesson, 5 hooks added (claimed the free daily vidIQ credits for the hook search). Trend search had nothing newer than November. Booked through Jan 11 12:00.
- 2026-12-22 (Tue): PRODUCTION done: rendered + checked 7 skits (moved him off Kat's face in the sofa/bed two-shots, gave Kat a visible bow, new pink shirt prop instead of the bag, shrank the penguin sticker), scheduled Jan 11 19:30 → Jan 14 19:30. Booked through Jan 14.
- 2026-12-24 (Thu): SCRIPT step: 14 Kat 3.0 scripts for the January swap, batch 1 (Jan 1 12:00 → Jan 7 19:30) in Pending review. 1 lesson added. Trend search: nothing new from this week. No posts changed. Still booked through Jan 14 with the old videos.
- 2026-12-25 (Fri): PRODUCTION done, SWAP DONE Jan 1-7: rendered + checked 14 Kat 3.0 videos (7.7-10.7 s, voice from ELEVENLABS_API_KEY) and swapped them into the 14 booked posts Jan 1 12:00 → Jan 7 19:30 (same slots, nothing added or deleted). Fixes: props moved onto the counter, clipped stickers shrunk, half cookie now looks half; new pillow prop, bags take gift=True (heart instead of %). Still booked through Jan 14 19:30; Jan 8-14 are still the old videos (batch 2: script Dec 28, production Dec 29).
- 2026-12-28 (Mon): SCRIPT step: 14 Kat 3.0 scripts for the January swap, batch 2 (Jan 8 12:00 → Jan 14 19:30) in Pending review. 5 hooks added, no new lesson. Trend search: nothing new from this week. Checked: all 14 swapped Kat 3.0 posts for Jan 1-7 are in place. No posts changed. Still booked through Jan 14.
- 2026-12-28 (daily check): corrected 2 pending scripts to fit the guide: #7 office_freezing (winter hat is not in the engine and box is already the one new prop: now shirts and pillows), #14 needs_a_nap (four rooms → one room, park day to night). No posts changed.
- 2026-12-29 (Tue): PRODUCTION done, SWAP DONE Jan 8-14: rendered + checked 14 Kat 3.0 videos (8.0-10.8 s) and swapped them into the 14 booked posts Jan 8 12:00 → Jan 14 19:30 (same slots, nothing added or deleted). Fixes: no droopy ears in this batch (any negative `ears` value hides the ears and makes Kat look bald in close-ups; Jan 1-7 still has some), tower and boxes kept on screen, double "instructions" text removed, new box prop. Booked through Jan 14 19:30. Next SCRIPT run: 7 from Jan 15 12:00.
- 2026-12-31 (Thu): SCRIPT step: 7 Kat 3.0 scripts (Jan 15 12:00 → Jan 18 12:00) in Pending review. 1 lesson added. Trend search: nothing dated this week. No posts changed. Booked through Jan 14 19:30.
