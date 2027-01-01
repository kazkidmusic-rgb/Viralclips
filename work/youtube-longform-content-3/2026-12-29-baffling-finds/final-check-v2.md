# Final check · S-617, video-v2

**File:** `video-v2.mp4`, 607.9 s (10:08), 14,589 frames, 24 per second, 54816770 bytes
**SHA-256:** `3735c1354bdd7d48f6cd6a7efd09bf109747ba1d80d627ed2dbe1eb90a0dfc87`
**Checked by:** the builder (Claude), 1 January 2027. The spoken words are exactly [narration v4](narration-v4.md), chosen by the owner.

**Nobody has listened to this video.** Everything about sound below is measured.

## What changed since version 1

21 scenes are new. All other scenes are copied from version 1 without drawing them again. The narration, subtitles, timing and thumbnail are the same. The sound file is new: three hammer taps at 2:10 moved with the new drawing. The voice and music weren't changed.

| Lui's point | Repair | Where |
|---|---|---|
| 1. Orb as big as the robot | The robot is drawn at its real 3.2 m, with the 10 cm orb at the same scale. Then a cut to ENLARGED CAMERA VIEW | 0:03 to 0:20, 8:36 to 8:38, 9:33 to 9:45 |
| 1. Claw instead of suction | A see-through suction hose takes the orb, labelled ENLARGED, SUCTION HOSE, SIMPLIFIED | 8:57 to 9:01 |
| 2. Tooth too big | On the table it has its real size, with a separate ENLARGED round picture | 2:04 to 2:10, 2:28 to 2:33 |
| 2. Exact spot invented | No tooth or boulder in the rock. The geologist taps the marked layer itself. Label: ILLUSTRATION, EXACT SPOT NOT SHOWN | 2:10 to 2:17 |
| 3. Phone label | SIMPLIFIED ILLUSTRATION, NOT THE REAL SHAPE on the first phone and on the memory views, in larger letters | 0:26 to 0:30, 0:41 to 0:45, 1:04 to 1:12, 1:24 to 1:30 |
| 4. Piece in front of the pot | The pot is see-through and says so. The piece falls behind the front glass | 2:52 to 2:57 |
| 4. Invented graph | Two drops with a "roughly equal" sign: SIMILAR, NOT IDENTICAL, and IDEA ONLY, NO MEASUREMENTS | 3:13 to 3:17 |
| 5. Made-up letters, codebook | LETTERS MADE UP BY US on the GCHQ board too. The title says PROBABLY A CODEBOOK | 3:53 to 4:10 |
| 6. Coins | 1,400+ stays in the picture | 6:43 to 6:50 |
| 7. Keep | Not touched | |

**Also repaired, found by the builder:** the phones on the beach and in the cave now have a real size, and so does the orb in the jar at 0:16. Pictures: [repairs.jpg](review-v2/repairs.jpg).

**One fault the automatic test found:** in the first version-2 file a label at 2:52 stuck 17 pixels outside the safe margin. It was moved, and the whole check was done again on this file.

## The owner's four points of S-614, checked here too

| Point | Outcome | How it was checked |
|---|---|---|
| A tool goes into something, not through it | good | The suction hose and the orb (8:57) were measured: they touch at every tested moment. The cotton stick (5:30) ends on the painting, and the glove (2:52) carries the dust to the pot. Those two were checked by eye |
| No guitar-like tune | good, measured in code | No plucked sound in `source/score.py` |
| Seated people have legs and a chair | good | Only the man in the painting sits. He has a chair and legs, also in the version with the desk |
| People walk, they don't jump | good | [people-places.txt](review-v2/people-places.txt) gives the start, end and biggest step of each person per scene. Pictures: [walks.jpg](review-v2/walks.jpg) |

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
| 3. Movement | good, with a limit | 5 rules measured every 0.042 s: 0 failed, 0 not tested ([output](review-v2/scene-check-v2.txt)). The other scenes were checked by eye only. In five scenes little of the picture moves for 2.6 to 3.2 seconds: 2:37, 3:06, 4:07, 6:55 and 8:30. People or clouds do move there |
| 4. Music | measured | -16.3 LUFS, LRA 2.9, peak -3.5 dB |
| 5. Voice and pauses | measured | Speech recognition on the final mix, all 99 sentences: [asr-final-mix.json](review-v2/asr-final-mix.json). 73 are equal word for word. The other 26 are below. One pause between sentences is 1.6 s, at 1:11, where the story goes from the memory to the walk. The others over 1.5 s are at the number cards and before the ending |
| 6. Picture and story | good | Each scene compared with its sentence |
| 7. Text and logo | good | Playwright: 449 texts, none on the logo or outside the margins. Thumbnail tested at phone size |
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

Measurements and overviews: [review-v2](review-v2).
