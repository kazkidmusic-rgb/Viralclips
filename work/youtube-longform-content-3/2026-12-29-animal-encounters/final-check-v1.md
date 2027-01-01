# Final check · S-616, video-v1

**File:** `video-v1.mp4`, 619.0 s (10:19), 14,856 frames, 24 per second, 61785228 bytes
**SHA-256:** `a3af96bf37807f9a3feeadca2e2f07a8e5b7069acff66e5f58b9eb431e627c7e`
**Checked by:** the builder (Claude), 1 January 2027. The spoken words are exactly [narration v3](narration-v3.md), chosen by the owner.

**Nobody has listened to this video.** Everything about sound below is measured.

## The owner's four points of S-614, checked here too

| Point | Outcome | How it was checked |
|---|---|---|
| A tool goes into something, not through it | Doesn't occur | There is no stirring or pouring by hand in this video. The plank at 9:11 was measured: it rests on the ledge and on the street |
| No guitar-like tune | good, measured in code | No plucked sound in `source/score.py`: reed, flute, small bells, low strings, soft pulse |
| Seated people have legs and a chair | Doesn't occur | No person sits at a table |
| People walk, they don't jump | good | Every person has a fixed role. [people-places.txt](review-v1/people-places.txt) gives the start, end and biggest step of each one in every scene. Two joins were repaired: the officer at the zoo (182 px) and the penguins behind them (140 to 190 px). Pictures: [walks.jpg](review-v1/walks.jpg) |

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
| 2. Depth and overlap | good | Overview sheets, one picture every 2 seconds, and larger stills of all scenes. The three newspapers at 7:28 overlap on purpose |
| 3. Movement | good, with a limit | 12 rules measured every 0.042 s, about one frame: 0 failed, 0 not tested ([output](review-v1/scene-check-v1.txt)). They cover 11 scenes. The other scenes were checked by eye only. One moment stays nearly still for more than 2.5 seconds: 9:27 (2.6 s), the raccoon resting on the 23rd floor |
| 4. Music | measured | -16.2 LUFS, LRA 2.8, peak -3.2 dB, about 14 dB below the voice. Largest change of the background: 0.9 dB in about 2 seconds |
| 5. Voice and pauses | measured | Speech recognition on the mix of this file, all 106 sentences: [asr-final-mix.json](review-v1/asr-final-mix.json). 82 are equal word for word. The other 24 are listed below. Pauses over 1.5 s are only at the number cards and before the ending |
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

Measurements and overviews: [review-v1](review-v1).
