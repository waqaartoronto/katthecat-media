# Kat autopilot status
## Pending review
(none)
## Scheduled
Booked through Thu Dec 17, 19:30. Next empty slot: Fri Dec 18, 12:00 (Waqar travels Dec 18 - Jan 15).
- Nov 30 19:30 advent · Dec 1 on_read, shake_gift · Dec 2 forgot, cookie_dough · Dec 3 not_cold, xmas_movie · Dec 4 one_more_game, group_chat · Dec 5 wrapping_nap, matching_sweaters · Dec 6 lost_gift, text_from_couch · Dec 7 my_moon, we_need_to_talk · Dec 8 double_text, first_snow · Dec 9 same_order, im_fine · Dec 10 every_story, too_many_lights (12:00 then 19:30 each day). Builders: engine/build_dec1.py, engine/build_dec7.py.
- Dec 11 three_am, still_mad · Dec 12 pick_the_tree, peeks_phone · Dec 13 warmest_hands, burnt_cookies · Dec 14 wishlist, fake_surprised · Dec 15 day_off, cant_tease_back · Dec 16 ugly_ornament, xmas_songs · Dec 17 gift_shopping, xmas_spirit_loading (12:00 then 19:30). Builder: engine/build_dec11.py.
## Used topics (never repeat)
always late, hangry, falls asleep in movies, steals your food, one more hug, overthinker/text back, waiting all day for you, blanket stealer, always on phone, 100 reels a day, "i'm not hungry" fries, snooze 10 times, sings in the car, "i don't mind" dinner, fixes your bad days, "almost ready", "we have food at home", "i'll be quick" store, steals the remote, gym buddy, laughing at the worst time, memes at 3am, ice cold feet, cat when you sit on the floor, "just one episode", steals your hoodie, never lets you pay, mom says "we'll see", replies "k", takes 100 photos of you, always wants dessert, loses their keys, dad's shortcut, cat when you're on a call, dances in the kitchen, daily packages, talks to plants, mom "clean your room", plans every trip, cat on a rainy day, can't keep secrets, talks during movies, types for 10 minutes, long voice notes, "i missed you", brings snacks, bad at goodbyes, cat when you're sick, worst jokes, 50 tabs open, bubble wrap, cat when you vacuum, always on 1%, mom finds your hiding spot, reads the ending first, names every dog, steals your spot, dad naps on the couch, loudest sneeze, black friday "just looking", while they're out partying, wizard laptop fix, send this to your person (cocoa/snow/boop), piggyback star on the tree, loading date night, 11:59pm nov 30 christmas, advent calendar early, leaves you on read, shakes every gift, pretends he forgot, eats the cookie dough, "not cold", cries at christmas movies, "one more game", screenshots your texts, asleep wrapping gifts, matching sweaters, hides your gift too well, texts from the next room, my moon montage, "we need to talk", double texts, first snowball, same order, "i'm fine", posts you on every story, 1000 christmas lights, worm question at 3am, still mad (gifts fail, hug wins), can't pick a christmas tree, peeks at your phone, warmest hands, burnt christmas cookies, 10 foot wishlist, already saw their gift, real day off, can't tease back, hides your homemade ornament, xmas songs since nov 1st, gift shopping for himself, christmas spirit loading
Unused old topics (ok to reuse as couple skits): full name.
## Notes
- Production setup (one time): environment Network access allows api.elevenlabs.io (done Nov 26); ElevenLabs key goes in the environment variable ELEVENLABS_API_KEY. engine/preflight.py checks both. The key has no user_read permission (fine: TTS works). Render with /usr/local/bin/python3; if PIL import fails, pip install --ignore-installed pillow.
- Nov 23-30: top IG = "always on 1%" (1318), "out partying" (1279); bottom = "black friday" (129), "dad naps" (142). TikTok top = "mom hiding spot" (675), "wizard laptop" (527). Lean: couple skits, loading/send-this formats.
Stats lean: "tag the..." hooks beat "POV:"; texting and sweet-relationship topics win. Halloween saved for Oct 2027.
- Nov 16-23: top = "types for 10 minutes" (1826), "bad at goodbyes" (1534), "i missed you" (1502); bottom = "bubble wrap", "50 tabs", "POV: cat when sick". Lean: texting + sweet payoffs, "tag the one who…".
- Nov 19-26: top IG = "types for 10 min" (1827), "bad at goodbyes" (1537), "i missed you" (1503), "always on 1%" (1317); bottom = "mom finds hiding spot" (143), "cat when sick" (135). TikTok all low (53-545). Lean: texting + sweet payoffs, keep "tag the one who…".
## Lessons
- 2026-11-30: couple skits beat solo-cat posts on IG ~6x (evidence: out_partying 1279, send_this 1214, date_night 1126 vs solo dad_naps 142, names_dog 194; YouTube per-post not pulled, baseline median 3.4K).
## Hook bank
- "my girl at 3am:" → Kat wakes him with a dramatic question
- "still mad. (gift fails) ...hug wins" → grumpy Kat, he tries everything
- "relationship be like:" → one silent visual gag, no lines
- "when she can tease you but you can't tease back" → double standard
- "when she takes a real day off" → rapid yes/no questions
## Run log
- 2026-11-23: moved autopilot to this GitHub task (old chat task had no repo/project access).
- 2026-11-23 (Mon): SCRIPT step: KAT_STATUS.md seeded; 14 skits written to Pending review (Nov 30 19:30 → Dec 7 12:00).
- 2026-11-24 (Tue): PRODUCTION blocked: api.elevenlabs.io refused by the cloud environment's network policy (HTTP 403 at proxy). No videos made, nothing scheduled. Builder for the 14 pending skits saved as engine/build_dec1.py (ready to run once ElevenLabs is allowed). Pending review unchanged.
- 2026-11-26 (Thu): SCRIPT step: 7 more skits (15-21, Dec 7 19:30 → Dec 10 19:30) added to Pending review. ElevenLabs still blocked at the proxy (403), so production will fail again until the environment allows api.elevenlabs.io. Booked through Nov 30 12:00.
- 2026-11-27 (Fri): PRODUCTION blocked: api.elevenlabs.io is now reachable, but the ElevenLabs key in the task prompt is truncated (only "sk_…") and ELEVENLABS_API_KEY is not set. No videos made, nothing scheduled. Pending review unchanged (21 skits, Nov 30 19:30 → Dec 10 19:30).
- 2026-11-27 (Fri, rerun 10:20 pm): PRODUCTION done: key in ELEVENLABS_API_KEY works for TTS. Rendered + checked all 21 pending skits, scheduled Nov 30 19:30 → Dec 10 19:30 (one Metricool 502, retried once after 4 min, ok). Booked through Dec 10.
- 2026-11-30 (Mon): SCRIPT step: 14 skits (Dec 11 12:00 → Dec 17 19:30) in Pending review. 1 lesson, 5 hooks added.
- 2026-12-01 (Tue): PRODUCTION done: rendered + checked 14 skits (re-framed 2 close-ups where the caption covered Kat's eyes), scheduled Dec 11 12:00 → Dec 17 19:30. Booked through Dec 17.
