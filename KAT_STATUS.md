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
    - 01-01 12:00 | -7777634303360872605 | a random day in each month of us 🗓️
    - 01-01 19:30 | 4493235212028102366 | when she breaks her resolution on jan 1st 🍪
    - 01-02 12:00 | -945988897596028122 | when he says "new year new me" 💪
    - 01-02 19:30 | 2064225236285212373 | tag the one who changes your contact name 📱
    - 01-03 12:00 | -8428096018980713461 | when he leaves the door open in january 🥶
    - 01-03 19:30 | -1541183903814890979 | when she says "i'm not jealous" 🙂
    - 01-04 12:00 | 7803744773147804579 | when he says "i'll cook tonight" 🍳
    - 01-04 19:30 | 5587118590009296294 | when he finds your old photos 📸
    - 01-05 12:00 | 5843718604378294406 | when she makes you do a 30 day challenge 💪
    - 01-05 19:30 | -5537039610097481138 | when she cuts her own bangs ✂️
    - 01-06 12:00 | 312119158970074704 | when he brings flowers for no reason 💐
    - 01-06 19:30 | 6323076653033606512 | when she "cleans" before guests come 🧹
    - 01-07 12:00 | -484186951198946633 | when he uses all the hot water 🚿
    - 01-07 19:30 | -4278284043513674431 | send this to your person for 2027 💕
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
**KAT 3.0 · January swap batch 1 (14 videos, Jan 1 12:00 → Jan 7 19:30).** These REPLACE the old posts in the same slots (uuid list above); nothing is added or deleted. Written 2026-12-24. All: 7-11 s, opening close-up → gag → crash() → loop. Build file: `engine/build_k3_jan1.py`, mp4 `2027-01/k3_<slug>.mp4`. New prop this batch: `pillow`.

### 1. Fri Jan 1 12:00 · my_year
- Plays: type: the optimist · Emotion: huge hope, then instant heartbreak
- Hook: tag the one / who says this is / **MY YEAR**
- Room: street night · bg #e4d5f6 lilac
- 1 Opening, Kat: "[excited] this is MY year!"
- 2 Gag: 4 cuts of .5 s, clock prop on screen all the time: 12:00 party bow, sparkles → 12:01 phone falls and lands → 12:02 cookie snaps to half_cookie → 12:03 rain on her head
- 3 Crash zoom, Kat: "[crying] it's been THREE minutes!"
- 4 Punchline: happy again, sticker "ok 2028 is my year" → loops
- Props and sfx: clock, phone, cookie, half_cookie · sfx pop, crunch, sting, ding
- Post: tag the one who says this is my year · 2027 lasted three minutes. ✨ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #newyear #2027
- Why: quote hook + one true habit

### 2. Fri Jan 1 19:30 · cat_diet
- Plays: your cat · Emotion: betrayed
- Hook: POV: / your cat when you start a / **DIET**
- Room: kitchen (counter) · bg #d5e9cf green
- 1 Opening, Kat: "[gasps] what do you mean, WE?"
- 2 Gag: 4 cuts: full cookie_tray → plate with one cookie → half_cookie → crumbs; her eyes get bigger, ears drop each cut
- 3 Crash zoom, Kat: "[crying] but i was BORN round!"
- 4 Punchline: hugs the cookie jar, sticker "your diet. not mine."
- Props and sfx: cookie_tray, plate, cookie, half_cookie, crumbs, jar · sfx pop x4, sting, purr
- Post: POV: your cat when you start a diet · nobody asked the cat. 🥗 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #newyearsresolution #catsoftiktok
- Why: 'POV: your cat' = best YouTube format

### 3. Sat Jan 2 12:00 · plans_cancelled
- Plays: best friend · Emotion: fake sad, badly hiding joy
- Hook: tag the friend / who's happy when plans get / **CANCELLED**
- Room: bedroom · bg #cad8f3 blue
- 1 Opening, Kat: "[sniffles] oh nooo... so sad..."
- 2 Gag: phone buzzes in; 3 fast cuts: party bow flies off → blanket up → chips bag lands; mouth goes sad → smirk → giant smile
- 3 Crash zoom, Kat: "[shouting] FREEDOM!"
- 4 Punchline: loaf under blanket, happy, sticker "maybe next year"
- Props and sfx: phone, chips, fg blanket · sfx ding, whoosh, pop, tada
- Post: tag the friend who's happy when plans get cancelled · she was dressed for four minutes. 🛌 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #introvert #bestfriend
- Why: trait hook, fake-sad opening face

### 4. Sat Jan 2 19:30 · good_gift_bag
- Plays: mom · Emotion: pure panic over paper
- Hook: POV: / your mom sees a good / **GIFT BAG**
- Room: living · bg #ffe3bf peach
- 1 Opening, Kat: "[gasps] don't RIP it!"
- 2 Gag: 5 cuts of .45 s: bags pile up around her (3 → 6 → 10 → 15 → 20, all colours), day turns to night
- 3 Crash zoom, Kat: "[softly] this one is from 2009..."
- 4 Punchline: hugs a bag, sparkles, sticker "we can reuse it"
- Props and sfx: bag x20 (many colours) · sfx pop each cut, ding
- Post: POV: your mom sees a good gift bag · the bag has been to 9 birthdays. 🛍️ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #momsoftiktok #momlife
- Why: mom worked twice on YouTube (27K, 13K)

### 5. Sun Jan 3 12:00 · thermostat
- Plays: dad · Emotion: suspicious, can FEEL it
- Hook: tag the dad / who guards the / **THERMOSTAT**
- Room: kitchen · bg #fff0b8 yellow
- 1 Opening, Kat: "[gasps] who touched it?!"
- 2 Gag: clock prop is the thermostat: 19° → 20° → 23°; each step her head snaps look -1 / 1 / centre and she slides closer
- 3 Crash zoom, Kat: "[shouting] put on a SWEATER!"
- 4 Punchline: arms-crossed flat face beside 19°, sticker "back to 19. forever."; she shivers
- Props and sfx: clock (text 19°, 23°), bowtie blue · sfx ding x3, sting, boing
- Post: tag the dad who guards the thermostat · he felt it from the garage. 🌡️ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #dadsoftiktok #winter
- Why: one tiny true January habit

### 6. Sun Jan 3 19:30 · too_many_pillows
- Plays: girlfriend (couple) · Emotion: proud, not sorry
- Hook: tag the girlfriend / with way too many / **PILLOWS**
- Room: bedroom night · bg #f9d9e6 pink
- 1 Opening, Kat: "[excited] just one more!"
- 2 Gag: 5 cuts: pillows stack up, Biscuit gets pushed further to the edge each cut until only ears and eyes show. Biscuit: "where do i sleep?"
- 3 Crash zoom, Kat: "[giggles] on the floor, silly!"
- 4 Punchline: Kat asleep on a mountain, sticker "he has 4 cm", one more pillow drops
- Props and sfx: NEW PROP pillow (colour, rot), bf · sfx pop x5, boing, purr
- Post: tag the girlfriend with way too many pillows · he sleeps on 4 cm of bed. 🛏️ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #couplegoals #girlfriend
- Why: couple slot 1 of 7; visible pile gag

### 7. Mon Jan 4 12:00 · still_on_vacation
- Plays: coworker · Emotion: empty stare, fake smile
- Hook: tag the coworker / who's mentally still on / **VACATION**
- Room: office (desk) · bg #c9ece4 mint
- 1 Opening, Kat: "[nervous laugh] good morning..."
- 2 Gag: laptop open, sticker email counter 12 → 240 → 847 in fast cuts; santa hat still on, sweat grows
- 3 Crash zoom, Kat: "[crying] eight hundred EMAILS?!"
- 4 Punchline: laptop gone, face on desk asleep, sticker "back in july"
- Props and sfx: laptop, mug, hat santa · sfx ding x3, sting, whoosh
- Post: tag the coworker who's mentally still on vacation · first monday back. pray for her. 💻 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #mondaymood #worklife
- Why: posted on the real first Monday back

### 8. Mon Jan 4 19:30 · telling_mom
- Plays: sibling · Emotion: shocked, a little too happy
- Hook: tag the sibling / who always says / **TELLING MOM**
- Room: kitchen · bg #ffe3bf peach
- 1 Opening, Kat: "[gasps] i'm telling MOM!"
- 2 Gag: Biscuit caught with one cookie; whip to Kat; 3 cuts reveal: crumbs on the counter → empty jar behind HER → half_cookie in her paw. Biscuit: "you ate nine."
- 3 Crash zoom, Kat: "[whispers] okay... nobody tells mom."
- 4 Punchline: both sit very straight, innocent, sticker "we saw nothing"
- Props and sfx: jar (empty), half_cookie, crumbs, bf (brother) · sfx crunch, sting, gulp
- Post: tag the sibling who always says telling mom · case closed. nobody saw anything. 🍪 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #siblings #brothersandsisters
- Why: blame twist, solo Kat is the culprit

### 9. Tue Jan 5 12:00 · bathroom_guard
- Plays: your cat · Emotion: very serious bodyguard
- Hook: POV: / your cat when you go to the / **BATHROOM**
- Room: bathroom, then living night (door closed) · bg #cad8f3 blue
- 1 Opening, Kat: "[whispers] i'm here to protect you."
- 2 Gag: 3 cuts, each time she is closer to the camera, never blinking; then cut to the dark room, sticker "door: closed"
- 3 Crash zoom, Kat: "[crying] let me IN!"
- 4 Punchline: back in the bathroom, bored loaf, voice "okay. i want out."
- Props and sfx: sfx pop, boing x3, sting
- Post: POV: your cat when you go to the bathroom · privacy? never heard of her. 🚪 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #catlife #catsoftiktok
- Why: 'POV: your cat' + true cat logic

### 10. Tue Jan 5 19:30 · sorry_to_everything
- Plays: best friend · Emotion: guilty and very sweet
- Hook: tag the friend / who says sorry to / **EVERYTHING**
- Room: cafe · bg #f9d9e6 pink
- 1 Opening, Kat: "[gasps] oh no, sorry!"
- 2 Gag: 3 bumps, one per cut: phone tips over → bag falls → cookie rolls off the plate; she bows to each, sweat, bounce
- 3 Crash zoom, Kat: "[crying] i'm so sorry, little cookie!"
- 4 Punchline: half_cookie in paw, blush, sticker "sorry (yum)"
- Props and sfx: phone, bag, cookie, half_cookie, plate · sfx boing x3, crunch, ding
- Post: tag the friend who says sorry to everything · she said sorry to the door too. 🥺 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #bestfriend #bestie
- Why: personality trait, tag-a-friend

### 11. Wed Jan 6 12:00 · dishes_soaking
- Plays: roommate · Emotion: calm, lying
- Hook: tag the roommate / whose dishes are / **SOAKING**
- Room: kitchen (counter) · bg #d5e9cf green
- 1 Opening, Kat: "[softly] they're soaking."
- 2 Gag: plates stack higher: day 1 → day 3 → day 6 → day 9 (sticker), room flips day / night each cut, tower starts to wobble
- 3 Crash zoom, Kat: "[shouting] the plate MOVED!"
- 4 Punchline: tower gone, one clean plate, sparkles, sticker "now the pan is soaking"
- Props and sfx: plate x12 · sfx pop x4, sting, boing
- Post: tag the roommate whose dishes are soaking · day nine. the plates have names now. 🍽️ send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #roommates #cleaning
- Why: time-passes gag, visible pile

### 12. Wed Jan 6 19:30 · cant_find_anything
- Plays: boyfriend (couple) · Emotion: tired love, flat eyes
- Hook: tag the boyfriend / who can't find / **ANYTHING**
- Room: living (sofa) · bg #fff0b8 yellow
- 1 Opening, Kat: "[sighs] it's right there."
- 2 Gag: Biscuit looks left, right, up; the chips bag next to him gets bigger every cut (s 1 → 1.6 → 2.4). Biscuit: "babe, we're out of chips!"
- 3 Crash zoom, Kat: "[shouting] LOOK DOWN!"
- 4 Punchline: he hugs the chips, amazed, Kat flat, sticker "it wasn't there before"
- Props and sfx: chips (s keyframes), bf · sfx boing x3, sting, tada
- Post: tag the boyfriend who can't find anything · it was never lost. 👀 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #couplegoals #boyfriend
- Why: couple slot; object grows = gag works muted

### 13. Thu Jan 7 12:00 · googles_symptoms
- Plays: type: overthinker · Emotion: worried, teary
- Hook: tag the one / who googles their / **SYMPTOMS**
- Room: bedroom night · bg #e4d5f6 lilac
- 1 Opening, Kat: "[sniffles] i sneezed once..."
- 2 Gag: laptop in front, screen colour flips blue → yellow → red in fast cuts; her eyes grow, blanket climbs up, sweat_big
- 3 Crash zoom, Kat: "[crying] i have THREE days left!"
- 4 Punchline: happy, holding a flower, tiny sneeze shake, sticker "it was the flower"
- Props and sfx: laptop (screen), hold flower, fg blanket · sfx pop x3, sting, boing, ding
- Post: tag the one who googles their symptoms · one sneeze, forty tabs. 🤧 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #overthinker #dramatic
- Why: personality trait + dramatic Kat

### 14. Thu Jan 7 19:30 · proud_of_you
- Plays: anyone you love · Emotion: soft, eyes shining
- Hook: send this to / someone you're so / **PROUD OF**
- Room: park, day to night · bg #c9ece4 mint
- 1 Opening, Kat: "[softly] hey. come here."
- 2 Gag: one gift per cut, she steps closer each time: flower → star → heart, sky turns to night, hearts pop
- 3 Crash zoom, Kat: "[sniffles] i'm so proud of you!"
- 4 Punchline: soft zoom, big blush hug face, sticker "yes, you."
- Props and sfx: hold flower / star / heart, extras hearts, sparkles · sfx pop x3, purr, tada
- Post: send this to someone you're so proud of · they need to hear it today. 💛 send this to them 💌 #katthecat #catcartoon #relatable #tagafriend #fyp #proudofyou #bekind
- Why: 'send this to' had the most YouTube shares (3) in Dec

## Scheduled
Booked through Thu Jan 14, 19:30. Next empty slot: Fri Jan 15, 12:00 (Waqar travels Dec 18 - Jan 15).
- Nov 30 19:30 advent · Dec 1 on_read, shake_gift · Dec 2 forgot, cookie_dough · Dec 3 not_cold, xmas_movie · Dec 4 one_more_game, group_chat · Dec 5 wrapping_nap, matching_sweaters · Dec 6 lost_gift, text_from_couch · Dec 7 my_moon, we_need_to_talk · Dec 8 double_text, first_snow · Dec 9 same_order, im_fine · Dec 10 every_story, too_many_lights (12:00 then 19:30 each day). Builders: engine/build_dec1.py, engine/build_dec7.py.
- Dec 11 three_am, still_mad · Dec 12 pick_the_tree, peeks_phone · Dec 13 warmest_hands, burnt_cookies · Dec 14 wishlist, fake_surprised · Dec 15 day_off, cant_tease_back · Dec 16 ugly_ornament, xmas_songs · Dec 17 gift_shopping, xmas_spirit_loading (12:00 then 19:30). Builder: engine/build_dec11.py.
- Dec 18 packs_too_much, wrapping_loading · Dec 19 stole_santa_hat, while_shes_out · Dec 20 mistletoe_everywhere, meet_her_family · Dec 21 no_gifts_this_year, regift · Dec 22 paragraph_text, naughty_or_nice · Dec 23 im_your_gift, dec23_shopper · Dec 24 tracking_santa, christmas_eve_1159 (12:00 then 19:30). Builder: engine/build_dec18.py.
- Dec 25 hinted_3_months, dinner_loading · Dec 26 soft_launch, man_cold · Dec 27 still_love_me_call, what_day_is_it · Dec 28 resolution_lists, nye_outfit_loading · Dec 29 shrunk_sweater, snowman_of_her · Dec 30 countdown_practice, innocent_me · Dec 31 stay_up_midnight, nye_1159 (12:00 then 19:30). Builder: engine/build_dec25.py.
- Jan 1 our_2026_recap, resolution_broken · Jan 2 new_year_new_me, contact_name · Jan 3 door_open_january, im_not_jealous · Jan 4 cooks_tonight, old_photos · Jan 5 plank_challenge, cut_bangs · Jan 6 flowers_no_reason, closet_clean · Jan 7 hot_water, send_this_2027 (12:00 then 19:30). Builder: engine/build_jan1.py.
- Jan 8 nonchalant, do_whatever · Jan 9 dream_fight, come_outside · Jan 10 thinking_about, not_tired · Jan 11 12:00 save_money. Builder: engine/build_jan8.py.
- Jan 11 19:30 bedtime_questions · Jan 12 calm_down, never_mind · Jan 13 how_he_feels, full_name · Jan 14 be_honest, wrong_wont_admit (12:00 then 19:30). Builder: engine/build_jan11.py.

## Used topics (never repeat)
"ready in 5 minutes" (Kat 3.0 sample), always late, hangry, falls asleep in movies, steals your food, one more hug, overthinker/text back, waiting all day for you, blanket stealer, always on phone, 100 reels a day, "i'm not hungry" fries, snooze 10 times, sings in the car, "i don't mind" dinner, fixes your bad days, "almost ready", "we have food at home", "i'll be quick" store, steals the remote, gym buddy, laughing at the worst time, memes at 3am, ice cold feet, cat when you sit on the floor, "just one episode", steals your hoodie, never lets you pay, mom says "we'll see", replies "k", takes 100 photos of you, always wants dessert, loses their keys, dad's shortcut, cat when you're on a call, dances in the kitchen, daily packages, talks to plants, mom "clean your room", plans every trip, cat on a rainy day, can't keep secrets, talks during movies, types for 10 minutes, long voice notes, "i missed you", brings snacks, bad at goodbyes, cat when you're sick, worst jokes, 50 tabs open, bubble wrap, cat when you vacuum, always on 1%, mom finds your hiding spot, reads the ending first, names every dog, steals your spot, dad naps on the couch, loudest sneeze, black friday "just looking", while they're out partying, wizard laptop fix, send this to your person (cocoa/snow/boop), piggyback star on the tree, loading date night, 11:59pm nov 30 christmas, advent calendar early, leaves you on read, shakes every gift, pretends he forgot, eats the cookie dough, "not cold", cries at christmas movies, "one more game", screenshots your texts, asleep wrapping gifts, matching sweaters, hides your gift too well, texts from the next room, my moon montage, "we need to talk", double texts, first snowball, same order, "i'm fine", posts you on every story, 1000 christmas lights, worm question at 3am, still mad (gifts fail, hug wins), can't pick a christmas tree, peeks at your phone, warmest hands, burnt christmas cookies, 10 foot wishlist, already saw their gift, real day off, can't tease back, hides your homemade ornament, xmas songs since nov 1st, gift shopping for himself, christmas spirit loading, packs too much, wrapping gift loading, steals santa hat, decorates while she's out, mistletoe everywhere, meets her family, "no gifts this year", regift, paragraph text, naughty or nice loading, "i'm your gift", dec 23 shopper, tracking santa, 11:59pm christmas eve, hinted for 3 months, christmas dinner loading, soft launch, man cold, "do you still love me" call, what day is it, resolution lists, nye outfit loading, shrunk sweater, snowman of her, countdown practice, poor innocent me, stay up till midnight, 11:59pm new year's eve, random day each month recap, resolution broken jan 1, new year new me 5am, contact name, door open in january, "i'm not jealous", "i'll cook tonight", old baby photos, 30 day challenge, cut own bangs, flowers for no reason, closet clean before guests, used all the hot water, send this 2027 goals, tries to act nonchalant, "do whatever you want", mad at you for a dream, "come outside" text, "what are you thinking about?", "i'm not tired", "we need to save money", bedtime questions, "calm down", "never mind", ask him how he feels, full name, "be honest" (same bow), wrong but won't admit it (penguins)
Unused old topics (ok to reuse as couple skits): (none left).
## Notes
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
