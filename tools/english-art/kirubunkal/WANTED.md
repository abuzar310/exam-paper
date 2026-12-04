# Kirubunkal: pictures still wanted (4 Dec 2026)

The full-story video has 44 scenes but only 5 backgrounds: the night tree 20 times, the village 15 times, the tales map
7 times, Eeri's hut 6 times, Chandranna's house once. These pictures would give each part its own place.

Style for all of them: the same warm painted storybook look as the existing pictures (`bg-*.png`, `char-*.png`), a
Karnataka village, no text or letters in the picture.

- **Backgrounds:** 1920 × 1080, landscape. Keep the top 120 px and the bottom 70 px plain (sky, ground), because the title bar
  and the subtitles cover them. Keep the middle-right fairly empty for the cards.
- **Characters:** full body, standing, facing the viewer, on a plain cream background (it is cut out), about 900 px tall.

## Backgrounds (most needed first)

| # | File name | Scene it is for | What to show |
|---|---|---|---|
| 1 | `bg-kirubunkal-rock.png` | Parts 2, 5, 9 (Mudli's search, the lovers, the attack, Kirubunkal speaks) | Kirubunkal itself: a huge ancient rock outcrop outside the village at night, cracks and holes in the ground where a water channel has eaten the soil, an old tree growing from the rock, dark fields around |
| 2 | `bg-jagtikatte-night.png` | Parts 4 and 6 (the meeting of tales) | The Jagtikatte: a stone platform round a big peepal tree in the village centre at night, glowing scrolls of paper floating around it like little spirits, small lamps |
| 3 | `bg-chandranna-farm-pit.png` | Part 2 morning, Part 7 | Early morning, misty field outside a rich man's farm, a fresh pit in the earth near the fence, a dropped towel on the ground |
| 4 | `bg-eeri-hut-night.png` | Seena at night with his phone, Mudli wakes | Inside the poor hut at night: two sleeping mats on a mud floor, a blanket glowing blue from a phone under it, a small oil lamp |
| 5 | `bg-village-sickness.png` | Part 7 (the sickness spreads) | The village street empty and frightened, doors shut, an ambulance with its light on, a man in a mask, a TV in a shop showing an ambulance |
| 6 | `bg-burial-excavator.png` | The secret burial | A deep pit dug by a yellow excavator at dusk, a body wrapped in colourful sarees on a stretcher, a few men, one young man (Seena) looking lost |
| 7 | `bg-village-gossip.png` | Part 8 (rumours) | Villagers sitting in groups in the street, men on one side laughing and whispering, women on the other side by a water tap, looking angry |
| 8 | `bg-kirubunkal-factories.png` | The fall of Kirubunkal | The same rock as no. 1, now surrounded by concrete buildings, factory chimneys and a quarry blast, dust in the air, the rock cracked |
| 9 | `bg-front-yard-sunrise.png` | Part 2 (Eeri sweeping at sunrise) | The front yard of the hut at sunrise, a broom and a pot of water, a rangoli on the ground |
| 10 | `bg-brahmin-house.png` | The Puranapunya tales | A traditional agrahara house with a raised verandah, a tulsi plant, closed wooden doors, at night |

## Characters

| # | File name | Who | What to show |
|---|---|---|---|
| 1 | `char-vimli.png` | Vimli, Chandranna's daughter, about 16 | A young village girl in a half-saree (langa davani), jasmine in her hair, shy |
| 2 | `char-shalini.png` | Shalini, Seena's wife | A young dark-skinned village woman in a simple cotton saree, sad face |
| 3 | `char-henchmen.png` | Chandranna's men | Three or four rough men with sticks and towels on their heads, at night |
| 4 | `char-puranapunya.png` | The Puranapunya tales | Two or three tales shown as old scrolls with faces, wearing white dhotis and a nama on the forehead, standing apart |
| 5 | `char-three-night-tale.png` | The Three Night Tale | A small, quick scroll-spirit with three moons on it, running |
| 6 | `char-kirubunkal-face.png` | Kirubunkal speaking | The rock with a wise, sad old woman's face in its stone (cut out like the characters) |

Once a picture is in this folder, its scene in `tools/hindi-course/plays/eng_kirubunkal_full.py` is pointed at it and the
video is rendered again. The voice is saved, so only the pictures are redone, with no voice keys used.
