# Final check · S-614, video-v4

**File:** `video-v4.mp4`, 615.667 s (10:16), 14,776 frames, 24 per second, 63,819,207 bytes
**SHA-256:** `4fcc9945b8a5cc192416f09dc8dad989128e470b73a668a307c81707c7927aad`
**Checked by:** the builder (Claude), 29 December 2026.
**Why there is a version 4:** the owner declined version 3 with four points ([soup and music](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8197887965), [legs at the table](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8197921968), [walking](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8197941443)). The narration, its timing, the subtitles and the thumbnail are the same as in version 3.

**Nobody has listened to this video.** Everything about sound below is measured.

## The owner's four points

| Point | Now | How it was checked |
|---|---|---|
| The stick went through the pot (4:06) | The stick goes into the liquid. The front rim covers its end | Measured from the drawing code, 200 moments: the low end is always inside the rim. Looked at 12 pictures of the export: [soap6.jpg](review-v4/walking/soap6.jpg) |
| The guitar-like tune | No plucked sound is left in the music program. New low bowed strings, a slow deep pulse, and a trembling high string before a reveal | Read back in `source/score.py`. The fixed logo sound is unchanged. Whether it feels tense is for a person to hear |
| People at the table had no legs (7:41, 8:31) | Each one sits on a chair with bent knees and feet on the floor | Measured: 155 moments at 7:41 and 146 at 8:31, every seated person has legs down to the floor. [fam2.jpg](review-v4/walking/fam2.jpg) |
| People jumped to another place | Within the same view they now walk there. Where a place still changes, it is a cut to another view, or LATER is in the picture | All scenes compared by a new script, `source/jumps.py`: who stands somewhere else at the start of a scene than at the end of the one before. Then looked at |

## Where same-view jumps were repaired

| Time | Now | Pictures |
|---|---|---|
| 0:12 to 0:17 | Everybody stays in place. One crew member walks past the camera to the figure, and only then the filming stops | [stop1.jpg](review-v4/walking/stop1.jpg) |
| 3:19 to 3:30 | The man at the coop stays. The man with the book walks in | [why7.jpg](review-v4/walking/why7.jpg) |
| 4:17 to 4:22 | The tasting is shown from the other side of the yard: a clear cut | overview2 |
| 5:12 to 5:24 | Researcher, table and microscope stay in place | overview2 |
| 7:04 to 7:11 | A LITTLE LATER is in the picture, and the man on the ice walks to the crate | [aboard3.jpg](review-v4/walking/aboard3.jpg) |
| 7:47 to 7:52 | Edwin steps into the train, and then walks to the window inside | [train2.jpg](review-v4/walking/train2.jpg) |
| 7:59 to 8:07 | Edwin comes in through the door | overview4 |
| 8:01 and 8:20 | Shown from the other side of the room: a clear cut | overview4 |
| 9:17 to 9:26 | The man at the table stays. The visitors walk in | [five1.jpg](review-v4/walking/five1.jpg) |
| 9:27 to 9:34 | Both men walk in. They also got other clothes: one looked exactly like the man of the scene before | [two1.jpg](review-v4/walking/two1.jpg) |
| 9:34 to 9:42 | Three visitors walk in, one after another | [tour1.jpg](review-v4/walking/tour1.jpg) |

## The S-605 list

| Point | Outcome | Evidence |
|---|---|---|
| 1. Sizes | good, with a limit | Unchanged since version 3. Maps and the ship in the background are not to scale |
| 2. Depth and overlap | good | Overview sheets, one picture every 2 seconds, and larger stills of all 15 changed scenes. The only texts that overlap are the five posters at 9:34, which is meant |
| 3. Movement | good, with a limit | 11 rules measured every 0.042 s, about one frame: 0 failed, 0 not tested ([output](review-v4/scene-check-v4.txt)). They cover 7 scenes. The other scenes were checked by eye only. One moment stays nearly still for more than 2.5 seconds: 4:33 (3.0 s) |
| 4. Music | measured | -16.3 LUFS, LRA 2.7, peak -3.5 dB, about 14 dB below the voice |
| 5. Voice and pauses | measured | Speech recognition on this exact file, all 106 sentences: [asr-final-mix.json](review-v4/asr-final-mix.json). 87 are equal word for word. The other 19 are listed below |
| 6. Picture and story | good | Each changed scene compared with its sentence |
| 7. Text and logo | good | Playwright: 372 texts, none on the logo or outside the margins. Thumbnail tested at phone size |
| 8. Subtitles and story | good | Exactly narration v6, the same file as version 3 |

## What differs from version 3

Compared picture by picture, at 480 pixels wide: 2,809 of the 14,776 pictures differ, only in the scenes above and at 8:20 to 8:40. All other pictures are the same. The voice is the same recording; the music and a few footstep sounds are new.

## The 19 sentences that speech recognition wrote differently

- 11 are only spelling, such as 15,000, 33 and 25th.
- 5 have a name: Bovee and Kusian, Changanasserry, Trentepohlia, Mattoon, Baychimo (6:31, again with an extra "will").
- 7:01 has Baychimo too, and "eyes" for *ice*.
- 1 has "called" for *caught* (6:17). In 0:58 it wrote "lines" for *lots*, which it had right in version 3, on the same recording. So this program also guesses. It is no proof of a mistake, and no proof that all is right.

## Limits

- **Flashes** at 1920 x 1080, every frame: at most 3 in any second, only in seconds 1, 3 and 4. That is the fixed, approved opening. After it the most is 2. Red at most 1 (second 33). This is our own measurement and no guarantee.
- **Names:** no source found for Bovee, Kusian and McCurdy. Changanasserry and Trentepohlia are approximations.
- **The end screen** has three places that are complete for about 7.5 s. The fit wasn't checked in the owner's Studio.

Measurements and overviews: [review-v4](review-v4).
