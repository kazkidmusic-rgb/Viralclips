# Final check · S-617, video-v3

**File:** `video-v3.mp4`, 607.9 s (10:08), 14,589 frames, 24 per second, 54818895 bytes
**SHA-256:** `45cc900514c8eaf9a758304e28f2e0ffbe5fb041b3c7d6f162d122683e62c5e4`
**Checked by:** the builder (Claude), 2 January 2027. The spoken words are exactly [narration v4](narration-v4.md), chosen by the owner.

**Nobody has listened to this video.** Everything about sound below is measured.

## What changed since version 2

**Correction.** The report on version 2 said its sound was new, with three hammer taps moved. That was wrong. Our tool for replacing scenes always copied the sound of the old file, so version 2 had exactly the sound of version 1. Lui found it. The tool now uses the sound file it is given.

| Repair | Check |
|---|---|
| The sound of the 21 redrawn scenes now belongs to the new pictures | Before saving, the sound outside those scenes is identical, sample for sample, to version 1. The whole track was then saved again as AAC, with the same quality setting. The voice was not recorded again and the music was not changed |
| Three hammer taps | In the exported file they start at 2:13.55, 2:14.45 and 2:15.45, where the hammer comes down ([measurement](review-v3/sound-v3.txt)) |
| The hammer stopped just above the marked layer, found by the builder | It now lands on the dark spot in that layer at all three taps ([pictures](review-v3/hammer-contacts.jpg)) |

Only the scene from 2:04 to 2:17 was drawn again. All other pictures are copied from version 2 without drawing them again.

## What changed between version 1 and version 2

21 scenes were drawn again. The narration, subtitles, timing and thumbnail stayed the same.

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

**Also repaired, found by the builder:** the phones on the beach and in the cave now have a real size, and so does the orb in the jar at 0:16. Pictures: [repairs.jpg](review-v3/repairs.jpg).

The automatic test also found a label at 2:52 that stuck 17 pixels outside the safe margin. It was moved before version 2 was delivered.

## The owner's four points of S-614, checked here too

| Point | Outcome | How it was checked |
|---|---|---|
| A tool goes into something, not through it | good | The suction hose and the orb (8:57) were measured: they touch at every tested moment. The cotton stick (5:30) ends on the painting, and the glove (2:52) carries the dust to the pot. Those two were checked by eye |
| No guitar-like tune | good, measured in code | No plucked sound in `source/score.py` |
| Seated people have legs and a chair | good | Only the man in the painting sits. He has a chair and legs, also in the version with the desk |
| People walk, they don't jump | good | [people-places.txt](review-v3/people-places.txt) gives the start, end and biggest step of each person per scene. Pictures: [walks.jpg](review-v3/walks.jpg) |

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
| 3. Movement | good, with a limit | 5 rules measured every 0.042 s: 0 failed, 0 not tested ([output](review-v3/scene-check-v3.txt)). The other scenes were checked by eye only. In five scenes little of the picture moves for 2.6 to 3.2 seconds: 2:37, 3:06, 4:07, 6:55 and 8:30. People or clouds do move there |
| 4. Music | measured | -16.3 LUFS, LRA 2.9, peak -3.5 dB |
| 5. Voice and pauses | measured | Speech recognition on the final mix, all 99 sentences: [asr-final-mix.json](review-v3/asr-final-mix.json). 72 are equal word for word. The other 27 are below. One pause between sentences is 1.6 s, at 1:11, where the story goes from the memory to the walk. The others over 1.5 s are at the number cards and before the ending |
| 6. Picture and story | good | Each scene compared with its sentence |
| 7. Text and logo | good | Playwright: 449 texts, none on the logo or outside the margins. Thumbnail tested at phone size |
| 8. Subtitles and story | good | 139 subtitles, exactly narration v4, at most two lines |

## The 27 sentences that speech recognition wrote differently

- 12 are only numbers, spelling or a sound-alike, such as 30, 1400, "code book" and "wail" for *whale*.
- 6 have a name or science word: René (0:58), desmostylian (1:52), Pyenson (2:04), Mahon (5:29), Okeanos (8:38) and Relicanthus (9:20).
- 9 have another word: "foams" for *phones* (1:04), an unknown word for *handwritten* (1:59), "the" for *these* (2:22), "and" for *in* (4:40), a garbled *1788* (5:15), "you" for *she* (5:38), "they" for *they'd* (8:28), and "then" heard at the end of one sentence instead of the start of the next (9:01 and 9:09).

The ones at 5:15 and 5:38 were heard correctly in version 1. The sound there is the same before saving.

That is no proof of a mistake, and equal words are no proof that it sounds right.

## Limits

- **Flashes** at 1920 x 1080, every frame: at most 3 in any second, only in seconds 1, 3 and 4. That is the fixed, approved opening. After it the most is 2. No red flashes. This is our own measurement and no guarantee.
- **Names** aren't confirmed by a person or recording. See [pronunciation v1](pronunciation-v1.md).
- **The end screen** has three places that are complete for about 7.5 s. The fit wasn't checked in the owner's Studio.

Measurements and overviews: [review-v3](review-v3).
