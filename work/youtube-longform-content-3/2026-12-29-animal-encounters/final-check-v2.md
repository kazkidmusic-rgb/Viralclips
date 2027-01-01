# Final check · S-616, video-v2

**File:** `video-v2.mp4`, 619.0 s (10:19), 14,856 frames, 24 per second, 61488842 bytes
**SHA-256:** `2637347a0a7d2ea23cfc489932f675b4b24b355bfc6f66a1414a5380d39bec90`
**Checked by:** the builder (Claude), 1 January 2027. The spoken words are exactly [narration v3](narration-v3.md), chosen by the owner.

**Nobody has listened to this video.** Everything about sound below is measured. The sound is the same, bit for bit, as in version 1 (MD5 of the audio stream `974286746f6b193307fe40488f982336` in both files).

## Lui's eight points on version 1

| Point | Outcome in version 2 | Where |
|---|---|---|
| 1. The penguin appeared on the deck | Repaired. It now stands on the deck before the slide scene's line starts, beside the same two people | 3:08 to 3:16 |
| 2. Rakus | Repaired. The branch grows out of a trunk. The hand touches the leaves, then goes to the mouth, then to the cheek. No wound detail was made up | 3:28 to 4:12, and the picture on number card 7 |
| 3. Crows | Repaired. The close-up now has its own low camera on the grass. Parent and young sit on a branch of a tree, with the walker small in the distance. The 2x and 1.2 km pictures say AT THE STUDIED SITE | 6:20, 6:39 to 6:55 |
| 4. Plank and raccoon | Repaired. Both hands hold the plank until it rests on ledge and street. The raccoon turns in steps when it climbs over a ledge, with the same body. The floor number stays in the picture | 9:08 to 9:36 |
| 5. Words that speech recognition heard differently | **Open.** Only a person can settle it. The times go to the owner in the READY message | see below |
| 6. Flashes, sound, end screen | Measured again on this file | see below |
| 7. Originality, moment 3 | [originality-v2.md](originality-v2.md), for Lui to close | |
| 8. Animals in the check | Done. [animals-places.txt](review-v2/animals-places.txt) gives start, end and biggest step of every drawn animal per scene | |

**What the new animal list found besides that:** at 8:28 the leopard seal changed direction at once and a penguin appeared. Now she swims out of the picture and comes back with the penguin. Biggest steps that are left in the list are second animals that come into the picture, or a change of view.

Pictures of all repairs: [repairs.jpg](review-v2/repairs.jpg).

## The owner's four points of S-614, checked here too

| Point | Outcome | How it was checked |
|---|---|---|
| A tool goes into something, not through it | Doesn't occur | There is no stirring or pouring by hand in this video. The plank at 9:11 was measured: it rests on the ledge and on the street |
| No guitar-like tune | good, measured in code | No plucked sound in `source/score.py`: reed, flute, small bells, low strings, soft pulse |
| Seated people have legs and a chair | Doesn't occur | No person sits at a table |
| People walk, they don't jump | good | Every person has a fixed role. [people-places.txt](review-v2/people-places.txt) gives the start, end and biggest step of each one in every scene. Two joins were repaired: the officer at the zoo (182 px) and the penguins behind them (140 to 190 px). Pictures: [walks.jpg](review-v2/walks.jpg) |

**Joins where a role stands somewhere else, and why that is meant**

| Time | Join | Why |
|---|---|---|
| 0:32 to 0:51 | Heter: office, lake, storeroom, office | Each one is another place |
| 1:30 to 2:17 | Aquarium worker | 1:39 says ABOUT TWO YEARS LATER; 1:47 and 2:09 are other views and another tank |
| 2:55 | Vet: zoo to loading bay | Another place |
| 4:07 | Researcher: notes, then the forest with the camera | Another view |
| 5:35 | The officer, 63 px | 1972 is in the picture, eleven years later |
| 6:33 to 6:55 | The mask | Each cut shows the park from the other side, or another walk |
| 9:03 | Radio host: studio, then the street | Another place |

## The S-605 list

| Point | Outcome | Evidence |
|---|---|---|
| 1. Sizes | good, with a limit | People and animals use one scale per scene. The pipe and the hand (1:51) are marked ENLARGED, the map with penguins NOT TO SCALE. Maps are simplified |
| 2. Depth and overlap | good | Overview sheets, one picture every 2 seconds, and larger stills of the changed scenes. The three newspapers at 7:28 overlap on purpose |
| 3. Movement | good, with a limit | 12 rules measured every 0.042 s, about one frame: 0 failed, 0 not tested ([output](review-v2/scene-check-v2.txt)). They cover 11 scenes. The other scenes were checked by eye only. No moment stays nearly still for 2.5 seconds or more |
| 4. Music | measured | -16.2 LUFS, LRA 2.8, peak -3.2 dB, about 14 dB below the voice. Largest change of the background: 0.9 dB in about 2 seconds |
| 5. Voice and pauses | measured | Speech recognition on the mix, all 106 sentences: [asr-final-mix.json](review-v2/asr-final-mix.json). 82 are equal word for word. The other 24 are listed below. That was done on version 1, which has the same sound. Pauses over 1.5 s are only at the number cards and before the ending |
| 6. Picture and story | good | Each scene compared with its sentence |
| 7. Text and logo | good | Playwright: no text on the logo or outside the margins. Thumbnail tested at phone size |
| 8. Subtitles and story | good | 146 subtitles, exactly narration v3, at most two lines |

## The 24 sentences that speech recognition wrote differently

- 10 are only numbers or spelling, such as 76, 133 and "underwater".
- 7 have a name: Heter (0:32), Nils (5:29, 5:41, 5:55), Hvaldimir (7:36) and Nicklen (8:08, 8:38).
- 7 have another word: "pond" for *pot* (1:31), "heat" for *he'd* and "eyes" for *ice* (2:43), "in" for *and* (4:26), "observation" for *observations* (4:56), an unknown word for *noise* (6:35), "away" for *a way* (9:08), "explain" for *explained* (9:58).

That is no proof of a mistake, and equal words are no proof that it sounds right.

## Limits

- **Flashes** at 1920 x 1080, every frame: at most 3 in any second, only in seconds 1, 3 and 4. That is the fixed, approved opening. After it the most is 2. Red at most 1 (seconds 423 and 424). This is our own measurement and no guarantee.
- **Names:** not confirmed by a person or recording: McCall, Heter, Napier, Rakus, Nils Olav, Hvaldimir, Nicklen. See [pronunciation v1](pronunciation-v1.md).
- **The end screen** has three places that are complete for about 7.5 s. The fit wasn't checked in the owner's Studio.

Measurements and overviews: [review-v2](review-v2).
