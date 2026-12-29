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
    - (Jan 1-7: all 14 swapped on Dec 25, removed from this list)
    - 01-08 12:00 | -381615693983497051 | when he tries to act nonchalant 😎
    - 01-08 19:30 | 4253680649682570306 | when she says "do whatever you want" 🙂
    - 01-09 12:00 | -7087191689280598583 | when she's mad at you for a dream 😤
    - 01-09 19:30 | -8478903651409377706 | when he texts "come outside" 📱
    - 01-10 12:00 | 3143283148152851589 | when she asks "what are you thinking about?" 
    - 01-10 19:30 | 3330332963639544621 | when she says "i'm not tired" 😴
    - 01-11 12:00 | -8940755479874943756 | when she says "we need to save money" 💸
    - 01-11 19:30 | 3739899206582422670 | my girl at bedtime 🌙
    - 01-12 12:00 | -4101675772224844788 | when he says "calm down" 😬
    - 01-12 19:30 | 8677400991732025666 | when she says "never mind" 🙃
    - 01-13 12:00 | -6781610287547266060 | when you ask him how he feels 💬
    - 01-13 19:30 | -1016583415067750459 | when he uses your full name 😳
    - 01-14 12:00 | 7691507694237141251 | when she says "be honest" 🎀
    - 01-14 19:30 | 6423921146337905634 | when she's wrong but won't admit it 🐧
  - The topics of swapped-out videos were never posted: they are free to reuse with a fresh 3.0 idea (never the same script).
  - Write "SWAP DONE Jan 1-7" / "SWAP DONE Jan 8-14" in the run log. After that, normal work: 7 per run from the next empty slot (Jan 15).
- In the SCRIPT report, start the table with "Kat 3.0" and give for each video: slot | hook (small / mid / KEY) | who people will tag | Kat's emotion | the gag in one line.

## Pending review
**KAT 3.0 · January swap batch 2 (14 videos, Jan 8 12:00 → Jan 14 19:30).** These REPLACE the old posts in the same slots (uuid list above); nothing is added or deleted. Written 2026-12-28. All: 7-11 s, opening close-up → gag → crash() → loop. Build file: `engine/build_k3_jan8.py`, mp4 `2027-01/k3_<slug>.mp4`. New prop this batch: `box` (open cardboard box).

### 1. Fri Jan 8 12:00 · cat_5am
- Plays: your cat · Emotion: fake sweet, then outraged
- Hook: POV: / your cat at / **5AM**
- Room: kitchen (counter) night · bg #cad8f3 blue
- 1 Opening, Kat: "[whispers] are you awake?"
- 2 Gag: 4 cuts of .5 s, clock on screen 5:00 → 5:03; each cut Kat slides one thing off the counter while staring at us: phone → cookie → plate → jar
- 3 Crash zoom, Kat: "[shouting] breakfast is LATE!"
- 4 Punchline: same kitchen in daylight, clock 7:00, Kat asleep in a loaf, sticker "goodnight" → one eye opens, loops
- Props and sfx: clock, phone, cookie, plate, jar · sfx boing x4, sting, purr
- Post: POV: your cat at 5am · she waited a whole three minutes. ⏰ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #catlife #catsoftiktok
- Why: 'POV: your cat' = best YouTube format; something falls every cut

### 2. Fri Jan 8 19:30 · nothing_to_wear
- Plays: best friend · Emotion: tragic despair
- Hook: tag the friend / who has nothing to / **WEAR**
- Room: bedroom · bg #f9d9e6 pink
- 1 Opening, Kat: "[crying] i have NOTHING!"
- 2 Gag: 5 cuts of .45 s: tees, dresses and shirts in all colours pile up around her (2 → 5 → 9 → 14 → 20) until only her face shows
- 3 Crash zoom, Kat: "[gasps] wait... this is cute!"
- 4 Punchline: she wears the same pink bow as in the opening, proud, mountain behind her, sticker "same outfit. again."
- Props and sfx: tee, dress, shirt x20 (many colours) · sfx pop x5, sting, tada
- Post: tag the friend who has nothing to wear · twenty outfits later: the first one. 👗 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #bestfriend #outfit
- Why: posted on Friday night, when it is true; visible pile gag

### 3. Sat Jan 9 12:00 · mom_video_call
- Plays: mom · Emotion: sweet, very confused
- Hook: POV: / your mom on a / **VIDEO CALL**
- Room: living · bg #ffe3bf peach
- 1 Opening, Kat: "[excited] hi baby! can you see me?"
- 2 Gag: 4 cuts of .6 s, she is framed wrong every time: only two ears at the bottom → one giant eye → empty room → ears again; stickers "mom" and "4 minutes"
- 3 Crash zoom, Kat: "[shouting] is this thing ON?!"
- 4 Punchline: finally centred, blows a kiss (heart), sticker "call ended" lands before she is done
- Props and sfx: phone, hold heart · sfx ding, pop x3, sting, boing
- Post: POV: your mom on a video call · we know her ceiling very well. 📱 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #momsoftiktok #momlife
- Why: mom worked twice on YouTube (27K, 13K); clear with the sound off

### 4. Sat Jan 9 19:30 · tiny_spider
- Plays: type: scaredy-cat · Emotion: total terror
- Hook: tag the one / who's scared of / **SPIDERS**
- Room: bathroom · bg #d5e9cf green
- 1 Opening, Kat: "[gasps] nobody MOVE."
- 2 Gag: 4 cuts: tiny dark speck on the floor → Kat jumps back → Kat hides, only eyes → speck again, she leans in shaking
- 3 Crash zoom, Kat: "[shouting] it LOOKED at me!"
- 4 Punchline: speck close-up with sticker "it was fluff", Kat stands very straight: sticker "i knew that"
- Props and sfx: crumbs (one tiny speck) · sfx gulp, boing x3, sting, ding
- Post: tag the one who's scared of spiders · she's moving out. because of fluff. 🕷️ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #scaredycat #dramatic
- Why: personality type everybody knows; big face

### 5. Sun Jan 10 12:00 · no_instructions
- Plays: dad · Emotion: proud, zero doubt
- Hook: tag the dad / who never reads the / **INSTRUCTIONS**
- Room: living · bg #fff0b8 yellow
- 1 Opening, Kat: "[softly] i don't need those."
- 2 Gag: 5 cuts of .5 s: throws the paper away → stacks box on box → tower leans → sticker counter "parts left: 3" → "parts left: 27"
- 3 Crash zoom, Kat: "[nervous laugh] those are EXTRA parts!"
- 4 Punchline: tower falls in one frame, he leans on it anyway, sticker "good as new"
- Props and sfx: NEW PROP box, bowtie blue · sfx pop x3, boing, sting, whoosh
- Post: tag the dad who never reads the instructions · 27 screws left. it's fine. 🔧 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #dadsoftiktok #diy
- Why: one tiny true habit; tower wobble = movement

### 6. Sun Jan 10 19:30 · says_what
- Plays: boyfriend / girlfriend (couple) · Emotion: blank, then instantly awake
- Hook: tag the one / who heard you but says / **WHAT?**
- Room: cafe · bg #e4d5f6 lilac
- 1 Opening, Kat: "what?"
- 2 Gag: Biscuit: "want some fries?" · Kat blank stare, dots, .5 s cuts closer and closer; Biscuit breathes in to repeat it
- 3 Crash zoom, Kat: "[excited] YES! extra large!"
- 4 Punchline: Kat behind a big box of fries, mouth full, sticker "what?" → loops to the first frame
- Props and sfx: fries, bf · sfx pop, ding, sting, crunch
- Post: tag the one who heard you but says what? · the answer was loading. 🍟 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #couplegoals #boyfriend
- Why: rapid question/answer = our top YouTube shape; couple 1 of 7

### 7. Mon Jan 11 12:00 · office_freezing
- Plays: coworker · Emotion: suffering heroically
- Hook: tag the coworker / who's always / **FREEZING**
- Room: office (desk) · bg #c9ece4 mint
- 1 Opening, Kat: "[whispers] is a window open?"
- 2 Gag: 4 cuts of .5 s, clock prop is the thermometer 21° → 23° → 26° → 30°; each cut adds a layer: bow → shirts → one pillow → pillow pile, only eyes left
- 3 Crash zoom, Kat: "[crying] i can't feel my TAIL!"
- 4 Punchline: mug in both paws, happy, sticker "everyone else is melting"
- Props and sfx: clock (text °), shirt, pillow, hold mug · sfx pop x4, sting, purr
- Post: tag the coworker who's always freezing · it's 30 degrees in there. ❄️ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #worklife #mondaymood
- Why: Monday + January; layers pile up

### 8. Mon Jan 11 19:30 · bigger_half
- Plays: sibling · Emotion: deeply offended, very fair
- Hook: tag the sibling / who wants the / **BIGGER HALF**
- Room: kitchen · bg #ffe3bf peach
- 1 Opening, Kat: "[gasps] yours is BIGGER!"
- 2 Gag: 5 cuts of .45 s: she bites Biscuit's half to make it even → now hers is bigger → bites hers → bites his → only crumbs. Biscuit: "there's none left."
- 3 Crash zoom, Kat: "[softly] see? now it's fair."
- 4 Punchline: crumbs on both sides, she smiles with full cheeks, blush, sticker "perfectly even"
- Props and sfx: cookie, half_cookie x2, crumbs, bf (brother) · sfx crunch x4, sting, ding
- Post: tag the sibling who wants the bigger half · fair is fair. nobody got any. 🍪 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #siblings #brothersandsisters
- Why: Kat is the culprit; the cookie disappears

### 9. Tue Jan 12 12:00 · new_cat_bed
- Plays: your cat · Emotion: polite, then in love with trash
- Hook: POV: / you bought your cat a / **NEW BED**
- Room: living · bg #cad8f3 blue
- 1 Opening, Kat: "[softly] oh. how nice."
- 2 Gag: 4 cuts: fluffy pillow bed with sparkles and price sticker "$89" → Kat walks past it → sniffs the box it came in → sits in the box
- 3 Crash zoom, Kat: "[excited] i LOVE it!"
- 4 Punchline: asleep in the box, new bed empty next to it, sticker "the box was free"
- Props and sfx: NEW PROP box, pillow · sfx tada, pop x2, sting, purr
- Post: POV: you bought your cat a new bed · best $89 box ever. 📦 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #catlife #catsoftiktok
- Why: 'POV: your cat' + the most famous cat truth

### 10. Tue Jan 12 19:30 · cries_at_ads
- Plays: best friend · Emotion: crying from second one
- Hook: tag the friend / who cries at / **ADS**
- Room: bedroom night · bg #e4d5f6 lilac
- 1 Opening, Kat: "[sniffles] it's so beautiful..."
- 2 Gag: 4 cuts of .5 s: phone glows, eyes teary → cry → rain; sticker counter "tissues: 1" → 6 → 23
- 3 Crash zoom, Kat: "[crying] it's about SOUP!"
- 4 Punchline: calm for half a second, phone dings, sticker "next ad" → face crumbles, loops
- Props and sfx: phone, extras rain · sfx ding x2, sting, pop
- Post: tag the friend who cries at ads · the soup found its family. 😭 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #bestfriend #crybaby
- Why: approved hook from the guide; emotion is the star

### 11. Wed Jan 13 12:00 · mom_were_leaving
- Plays: mom · Emotion: cheerful, unstoppable
- Hook: POV: / your mom says we're / **LEAVING**
- Room: street (day → night) · bg #d5e9cf green
- 1 Opening, Kat: "[excited] okay, bye bye!"
- 2 Gag: 5 cuts of .45 s, same spot at the door, clock 6:00 → 6:40 → 7:30 → 8:20 → 9:15, sky turns dark, her mouth never stops
- 3 Crash zoom, Kat: "[gasps] oh! one more thing!"
- 4 Punchline: dark street, Kat still chatting, sticker "we live here now"
- Props and sfx: clock, bag · sfx pop x5, sting, ding
- Post: POV: your mom says we're leaving · coat on since 6:00. 🧥 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #momsoftiktok #momlife
- Why: mom + time passing you can see

### 12. Wed Jan 13 19:30 · cleans_when_angry
- Plays: type: cleans when angry · Emotion: scary calm
- Hook: tag the one / who cleans when they're / **ANGRY**
- Room: bathroom · bg #f9d9e6 pink
- 1 Opening, Kat: "i'm NOT mad."
- 2 Gag: 5 cuts of .4 s: mess (bag, plates, shirt) vanishes one by one, sparkles grow, her eyes stay flat, she shakes a bit more each cut
- 3 Crash zoom, Kat: "[shouting] WHO left this crumb?!"
- 4 Punchline: room shines, Kat calm and happy, sticker "okay. i feel better."
- Props and sfx: bag, plate, shirt, crumbs · sfx whoosh x4, sting, ding
- Post: tag the one who cleans when they're angry · the house has never looked better. run. 🧽 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #cleantok #mood
- Why: personality type from the guide; her moods do best on YouTube

### 13. Thu Jan 14 12:00 · baby_voice
- Plays: girlfriend (couple) · Emotion: mushy, then mortified
- Hook: tag the girlfriend / with a secret / **BABY VOICE**
- Room: office (desk) · bg #fff0b8 yellow
- 1 Opening, Kat: "[softly] who's my tiny meatball?"
- 2 Gag: cuts: Kat melts into the phone, hearts → Biscuit: "babe, you're on speaker." → hearts pop, silence, dots, sweat
- 3 Crash zoom, Kat: "[nervous laugh] good morning, TEAM!"
- 4 Punchline: very straight, business face, sticker "meatball, 9:02 am" sticks to the screen
- Props and sfx: phone, laptop, bf · sfx pop x2, gulp, sting, ding
- Post: tag the girlfriend with a secret baby voice · the whole office knows meatball now. 💕 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #couplegoals #girlfriend
- Why: couple 1 of 7; quick twist

### 14. Thu Jan 14 19:30 · needs_a_nap
- Plays: send this (always sleepy) · Emotion: sleepy and sweet
- Hook: send this to / someone who needs a / **NAP**
- Room: park only (day → night) · bg #c9ece4 mint
- 1 Opening, Kat: "[yawns] i'm not sleepy..."
- 2 Gag: 4 cuts of .5 s, same spot in the park, asleep in a new way each time: sitting up → holding a mug → loaf → flat with her face in a pillow; daylight turns to night, zzz cloud grows
- 3 Crash zoom, Kat: "[gasps] i'm AWAKE!"
- 4 Punchline: curled up on the pillow under the night sky, voice "[whispers] okay... you too.", sticker "nap time"
- Props and sfx: zzz_cloud, pillow, hold mug · sfx purr, boing x3, sting
- Post: send this to someone who needs a nap · permission granted. 😴 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #sleepy #selfcare
- Why: 0-1 'send this' per 7; sweet payoff

## Scheduled
Booked through Thu Jan 14, 19:30. Next empty slot: Fri Jan 15, 12:00 (Waqar travels Dec 18 - Jan 15).
- Nov 30 19:30 advent · Dec 1 on_read, shake_gift · Dec 2 forgot, cookie_dough · Dec 3 not_cold, xmas_movie · Dec 4 one_more_game, group_chat · Dec 5 wrapping_nap, matching_sweaters · Dec 6 lost_gift, text_from_couch · Dec 7 my_moon, we_need_to_talk · Dec 8 double_text, first_snow · Dec 9 same_order, im_fine · Dec 10 every_story, too_many_lights (12:00 then 19:30 each day). Builders: engine/build_dec1.py, engine/build_dec7.py.
- Dec 11 three_am, still_mad · Dec 12 pick_the_tree, peeks_phone · Dec 13 warmest_hands, burnt_cookies · Dec 14 wishlist, fake_surprised · Dec 15 day_off, cant_tease_back · Dec 16 ugly_ornament, xmas_songs · Dec 17 gift_shopping, xmas_spirit_loading (12:00 then 19:30). Builder: engine/build_dec11.py.
- Dec 18 packs_too_much, wrapping_loading · Dec 19 stole_santa_hat, while_shes_out · Dec 20 mistletoe_everywhere, meet_her_family · Dec 21 no_gifts_this_year, regift · Dec 22 paragraph_text, naughty_or_nice · Dec 23 im_your_gift, dec23_shopper · Dec 24 tracking_santa, christmas_eve_1159 (12:00 then 19:30). Builder: engine/build_dec18.py.
- Dec 25 hinted_3_months, dinner_loading · Dec 26 soft_launch, man_cold · Dec 27 still_love_me_call, what_day_is_it · Dec 28 resolution_lists, nye_outfit_loading · Dec 29 shrunk_sweater, snowman_of_her · Dec 30 countdown_practice, innocent_me · Dec 31 stay_up_midnight, nye_1159 (12:00 then 19:30). Builder: engine/build_dec25.py.
- Kat 3.0 (swapped in Dec 25): Jan 1 my_year [type], cat_diet [cat] · Jan 2 plans_cancelled [friend], good_gift_bag [mom] · Jan 3 thermostat [dad], too_many_pillows [gf] · Jan 4 still_on_vacation [coworker], telling_mom [sibling] · Jan 5 bathroom_guard [cat], sorry_to_everything [friend] · Jan 6 dishes_soaking [roommate], cant_find_anything [bf] · Jan 7 googles_symptoms [type], proud_of_you [anyone] (12:00 then 19:30). Builder: engine/build_k3_jan1.py.
- Jan 8 nonchalant, do_whatever · Jan 9 dream_fight, come_outside · Jan 10 thinking_about, not_tired · Jan 11 12:00 save_money. Builder: engine/build_jan8.py.
- Jan 11 19:30 bedtime_questions · Jan 12 calm_down, never_mind · Jan 13 how_he_feels, full_name · Jan 14 be_honest, wrong_wont_admit (12:00 then 19:30). Builder: engine/build_jan11.py.

## Used topics (never repeat)
"ready in 5 minutes" (Kat 3.0 sample), always late, hangry, falls asleep in movies, steals your food, one more hug, overthinker/text back, waiting all day for you, blanket stealer, always on phone, 100 reels a day, "i'm not hungry" fries, snooze 10 times, sings in the car, "i don't mind" dinner, fixes your bad days, "almost ready", "we have food at home", "i'll be quick" store, steals the remote, gym buddy, laughing at the worst time, memes at 3am, ice cold feet, cat when you sit on the floor, "just one episode", steals your hoodie, never lets you pay, mom says "we'll see", replies "k", takes 100 photos of you, always wants dessert, loses their keys, dad's shortcut, cat when you're on a call, dances in the kitchen, daily packages, talks to plants, mom "clean your room", plans every trip, cat on a rainy day, can't keep secrets, talks during movies, types for 10 minutes, long voice notes, "i missed you", brings snacks, bad at goodbyes, cat when you're sick, worst jokes, 50 tabs open, bubble wrap, cat when you vacuum, always on 1%, mom finds your hiding spot, reads the ending first, names every dog, steals your spot, dad naps on the couch, loudest sneeze, black friday "just looking", while they're out partying, wizard laptop fix, send this to your person (cocoa/snow/boop), piggyback star on the tree, loading date night, 11:59pm nov 30 christmas, advent calendar early, leaves you on read, shakes every gift, pretends he forgot, eats the cookie dough, "not cold", cries at christmas movies, "one more game", screenshots your texts, asleep wrapping gifts, matching sweaters, hides your gift too well, texts from the next room, my moon montage, "we need to talk", double texts, first snowball, same order, "i'm fine", posts you on every story, 1000 christmas lights, worm question at 3am, still mad (gifts fail, hug wins), can't pick a christmas tree, peeks at your phone, warmest hands, burnt christmas cookies, 10 foot wishlist, already saw their gift, real day off, can't tease back, hides your homemade ornament, xmas songs since nov 1st, gift shopping for himself, christmas spirit loading, packs too much, wrapping gift loading, steals santa hat, decorates while she's out, mistletoe everywhere, meets her family, "no gifts this year", regift, paragraph text, naughty or nice loading, "i'm your gift", dec 23 shopper, tracking santa, 11:59pm christmas eve, hinted for 3 months, christmas dinner loading, soft launch, man cold, "do you still love me" call, what day is it, resolution lists, nye outfit loading, shrunk sweater, snowman of her, countdown practice, poor innocent me, stay up till midnight, 11:59pm new year's eve, random day each month recap, resolution broken jan 1, new year new me 5am, contact name, door open in january, "i'm not jealous", "i'll cook tonight", old baby photos, 30 day challenge, cut own bangs, flowers for no reason, closet clean before guests, used all the hot water, send this 2027 goals, tries to act nonchalant, "do whatever you want", mad at you for a dream, "come outside" text, "what are you thinking about?", "i'm not tired", "we need to save money", bedtime questions, "calm down", "never mind", ask him how he feels, full name, "be honest" (same bow), wrong but won't admit it (penguins), "this is my year", cat when you start a diet, happy when plans get cancelled, mom saves gift bags, dad guards the thermostat, too many pillows, still on vacation at work, "telling mom", cat when you go to the bathroom, says sorry to everything, dishes are soaking, can't find anything, googles symptoms, someone you're proud of
Unused old topics (ok to reuse as couple skits): (none left).
## Notes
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
