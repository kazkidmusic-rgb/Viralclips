# Final check · S-617, video-v1

**File:** `video-v1.mp4`, 607.9 s (10:08), 14,589 frames, 24 per second, 54238766 bytes
**SHA-256:** `d9f6cea1a959f51d8a04a7bf93f175f1a0719029010b156de0dc7171542a13ec`
**Checked by:** the builder (Claude), 1 January 2027. The spoken words are exactly [narration v4](narration-v4.md), chosen by the owner.

**Nobody has listened to this video.** Everything about sound below is measured.

## The owner's four points of S-614, checked here too

| Point | Outcome | How it was checked |
|---|---|---|
| A tool goes into something, not through it | good | The robot's grip on the orb (8:57) was measured: it touches the orb at every tested moment. The cotton stick (5:30) ends on the painting, and the glove (2:52) carries the dust to the pot. Those two were checked by eye |
| No guitar-like tune | good, measured in code | No plucked sound in `source/score.py` |
| Seated people have legs and a chair | good | Only the man in the painting sits. He has a chair and legs, also in the version with the desk |
| People walk, they don't jump | good | [people-places.txt](review-v1/people-places.txt) gives the start, end and biggest step of each person per scene. Pictures: [walks.jpg](review-v1/walks.jpg) |

**Where a person stands somewhere else after a cut, and why that is meant**

| Time | Join | Why |
|---|---|---|
| 0:47 to 0:52 | Beach helpers | The picture slides to another decade each time, with the decade written in it |
| 1:12 to 1:14 | Volunteer: outside, then inside the cave | Another place |
| 3:53 to 4:03 | Codebreaker: office, then bookshelves | Another place |
| 4:33 | Scientist on the beach | The picture says MARCH 1962 |
| 7:56 to 8:14 | Officers: wood, chamber, wood, press room | Another place each time |

At 8:18 and 8:30 dark figures fade in. That is on purpose: they stand for two men nobody has described.

## Lui's points on S-616, checked here too

| Point | Outcome |
|---|---|
| Nobody and no animal appears in an unchanged picture | Repaired before delivery: the geologist at 2:10 now walks in |
| Animals and things stand on something | The whales at 5:08 hung in the air. They are now three pictures in round frames |
| Enlarged things say so | ENLARGED or SCHEMATIC on the tooth, pot, stone, minerals, capsule, paint, can, metal piece and orb |

## The S-605 list

| Point | Outcome | Evidence |
|---|---|---|
| 1. Sizes | good, with a limit | People and things use one scale per scene. Enlarged pictures say so. The cans at 6:37 say DIFFERENT SIZES, DRAWN ALIKE |
| 2. Depth and overlap | good | Overview sheets with one picture every 2 seconds, and larger stills of all scenes |
| 3. Movement | good, with a limit | 5 rules measured every 0.042 s: 0 failed, 0 not tested ([output](review-v1/scene-check-v1.txt)). The other scenes were checked by eye only. In five scenes little of the picture moves for 2.6 to 3.2 seconds: 2:37, 3:06, 4:07, 6:55 and 8:30. People or clouds do move there |
| 4. Music | measured | -16.3 LUFS, LRA 2.9, peak -3.5 dB |
| 5. Voice and pauses | measured | Speech recognition on the final mix, all 99 sentences: [asr-final-mix.json](review-v1/asr-final-mix.json). 73 are equal word for word. The other 26 are below. One pause between sentences is 1.6 s, at 1:11, where the story goes from the memory to the walk. The others over 1.5 s are at the number cards and before the ending |
| 6. Picture and story | good | Each scene compared with its sentence |
| 7. Text and logo | good | Playwright: 438 texts, none on the logo or outside the margins. Thumbnail tested at phone size |
| 8. Subtitles and story | good | 139 subtitles, exactly narration v4, at most two lines |

## The 26 sentences that speech recognition wrote differently

- 13 are only numbers, spelling or a sound-alike, such as 30, 1400, "code book", "ann" and "wail" for *whale*.
- 6 have a name or science word: René (0:58), desmostylian (1:52), Pyenson (2:04), Mahon (5:29), Okeanos (8:38) and Relicanthus (9:20).
- 7 have another word: "foams" for *phones* (1:04), an unknown word for *handwritten* (1:59), "the" for *these* (2:22), "and" for *in* (4:40), "they" for *they'd* (8:28), and "then" heard at the end of one sentence instead of the start of the next (9:01 and 9:09).

That is no proof of a mistake, and equal words are no proof that it sounds right.

## Limits

- **Flashes** at 1920 x 1080, every frame: at most 3 in any second, only in seconds 1, 3 and 4. That is the fixed, approved opening. After it the most is 2. No red flashes. This is our own measurement and no guarantee.
- **Names** aren't confirmed by a person or recording. See [pronunciation v1](pronunciation-v1.md).
- **The end screen** has three places that are complete for about 7.5 s. The fit wasn't checked in the owner's Studio.

Measurements and overviews: [review-v1](review-v1).
