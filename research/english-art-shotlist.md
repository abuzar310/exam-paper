# English videos: pictures to generate (for Codex)

These pictures are the "worlds" for (1) the remade 6 English lesson videos and (2) the one long video that explains all
58 predicted questions (`papers/english-predicted-questions/answers.md`). Claude animates them afterwards (camera moves,
parallax, characters sliding in, objects lighting up, snow, lamplight), so every picture is a separate layer.

## Style for every picture

- Warm, bright illustrated storybook style (screen-print / gouache, like the thumbnails in `tools/youtube/thumbs/art/`).
- **No text, letters, numbers or logos anywhere in the image** (image models garble text; the text is added in code).
- No photo-real faces; no likeness of real people. Dr B. R. Ambedkar appears only as a child, respectfully.
- One look per story (keep it the same in every picture of that story):
  - The Overcoat: 19th-century St Petersburg, snowy, blue-grey with warm lamp-orange light.
  - Kirubunkal: an Indian (Karnataka) village, earthy greens and ochres; night scenes lit by lanterns.
  - On the Way to Goregaon: rural Maharashtra in 1901, dusty ochre road, bright sun, bullock carts.
  - Letters and commercial terms: a clean, modern Indian shop and office look, navy and orange.

## File rules

- Backgrounds: `tools/english-art/<story>/bg-<name>.png`, 1920×1080, no characters in them (empty stage).
- Characters: `tools/english-art/<story>/char-<name>.png`, transparent background, full body, about 900 px tall,
  facing three-quarters to the right. Same face, clothes and colours in every pose of the same character.
- Objects (memory icons): `tools/english-art/icons/<name>.png`, transparent background, 512×512, one object each,
  bold simple shape (it must read at 120 px).
- Make the character sheet of each story first and reuse it as the reference for that story's poses.

## The Overcoat (`overcoat/`)

Backgrounds:
1. `bg-office` — a dull government department office: long desks, piles of papers, ink pots, a wall clock, tall windows, grey light.
2. `bg-akaki-room` — Akaki's tiny, poor rented room at night: one candle, a small table with papers, a bare bed.
3. `bg-tailor-room` — Petrovitch's dark tailor room up a back staircase: a big table, cloth, thread, a sewing lamp.
4. `bg-street-night` — a wide, empty, snowy St Petersburg square at night, one lonely street lamp, a watchman's hut far off.
5. `bg-party` — a bright, warm party in a richer clerk's flat: lamps, a table with food and glasses, coats on hooks.
6. `bg-official-room` — the Important Person's grand office: a big desk, a high chair, portraits, heavy curtains.
7. `bg-bridge-ghost` — Kalinkin Bridge at night in a snowstorm, foggy, eerie blue light.

Characters:
8. `char-akaki-old-coat` — Akaki Akakievich: short, balding, middle-aged poor clerk, worn thin patched overcoat ("dressing gown"), meek face.
9. `char-akaki-writing` — the same Akaki seated, copying with a quill, a small happy smile.
10. `char-akaki-new-coat` — the same Akaki proud in a new thick overcoat with a cat-fur collar.
11. `char-akaki-cold` — the same Akaki shivering in the snow, no coat, arms wrapped round himself.
12. `char-petrovitch` — Petrovitch the tailor: a gruff tailor with a thimble and measuring tape, sitting cross-legged.
13. `char-colleagues` — a group of 3–4 young clerks laughing and pointing (no one in particular).
14. `char-important-person` — the Important Person: stout, stern high official in a uniform, shouting, finger raised.
15. `char-thieves` — two big shadowy men with moustaches in long coats (not frightening for children, just menacing).
16. `char-ghost` — a pale, see-through ghost version of Akaki, reaching for an overcoat.

## Kirubunkal (`kirubunkal/`)

Backgrounds:
17. `bg-village` — a Karnataka village by day: tiled-roof houses, a dusty lane, fields, and at its centre a huge ancient sacred tree (the Kirubunkal tree) with a stone platform around its trunk.
18. `bg-tree-night` — the same sacred tree at night, a lantern on the platform, stars; the place where tales are told.
19. `bg-eeri-hut` — a poor widow's hut: a mud stove, a few pots, a small window.
20. `bg-chandranna-house` — a wealthy village moneylender's house: a big verandah, pillars, a swing, sacks of grain.
21. `bg-tales-map` — a stylised map of many small villages joined by winding paths (for "how tales travel"), no labels.

Characters:
22. `char-hirikateyajji` — Hirikateyajji: a very old village grandmother storyteller, white sari, kind wise face, hand raised as she tells a tale.
23. `char-eeri` — Eeri: a young village widow, plain sari, tired but loving.
24. `char-seena` — Seena: a village youth trying to look modern: styled hair, sunglasses, bright shirt, a mobile phone.
25. `char-mudli` — Mudli: a simple village man (Eeri's husband), dhoti and shirt.
26. `char-chandranna` — Sahukar Chandranna: a stout rich moneylender, gold chain, account book.
27. `char-villagers` — a group of villagers and children sitting and listening.

## On the Way to Goregaon (`goregaon/`)

Backgrounds:
28. `bg-satara-home` — a simple home in Satara in 1901 where an aunt looks after young children; new clothes laid out for a journey.
29. `bg-train` — inside an old 1900s train compartment, children at the window, countryside outside.
30. `bg-masur-station` — a tiny rural railway station (Masur) in 1901: a platform, a bench, a station master's room, empty fields.
31. `bg-cart-road-day` — a dusty country road with a bullock cart, bright sun.
32. `bg-cart-road-night` — the same road at night, dark, a lantern on the cart.
33. `bg-toll-hut` — a toll collector's hut at night by the roadside, a stream nearby with muddy water.

Characters (all children are about 9–11 years old, neatly dressed for the journey in 1901):
34. `char-children` — young Bhim (Ambedkar as a boy), his elder brother and two cousins, standing together with their luggage.
35. `char-aunt` — their kind elderly aunt, saying goodbye.
36. `char-station-master` — the station master in a 1901 railway uniform, first polite, then turning away.
37. `char-cartman` — a village cart driver with a turban, arms folded, reluctant.
38. `char-father` — the children's father (a cashier at Goregaon), in a long coat and turban, worried, waiting.

## Letters and commercial terms (`letters/`)

39. `bg-letter-house` — a big letter drawn as a house: a roof, a window, a door, rooms, a foundation (shapes only, NO writing). Claude labels each part (roof = sender's address, window = date, door = subject …).
40. `bg-shop-cosmetics` — a cosmetics shop counter.
41. `bg-bookstore` — a book store.
42. `bg-medical-wholesale` — a medical wholesale store with boxes of medicines.
43. `bg-exhibition-stall` — a stall at a trade exhibition.
44. `bg-office-desk` — a business owner's desk: letterhead paper, a pen, an envelope, a stamp.

## Memory icons (`icons/`), one object each

ink-pot-quill, pile-of-papers, wall-clock-gears, rank-ladder, door-plate, candle, patched-coat, new-coat-fur-collar,
cat-fur, coins-saved, tea-cup-skipped, thimble-tape, snowflake, street-lamp, thief-hand, megaphone-shout, ghost,
gravestone, banyan-tree, lantern, open-mouth-storyteller, footprints-path, fort-of-tales (a castle made of books),
mobile-phone, sunglasses, money-bag, account-book, broken-heart, train, railway-signal, bullock-cart, double-coins,
water-pot, dirty-stream, closed-door, tears, sun-and-moon (a long day), envelope, price-tag, shopping-list,
warning-sign, megaphone-announce, stall-flag, handshake, calendar, box-delivery, receipt.

## When done

Put everything in `tools/english-art/`, plus `tools/english-art/contact-sheet.jpg` showing all of them small.
Open a pull request into main titled "English video art". Do not change any other file.
