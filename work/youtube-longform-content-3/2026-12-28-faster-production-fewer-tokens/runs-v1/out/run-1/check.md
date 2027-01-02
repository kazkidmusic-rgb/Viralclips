# Final check: out/video.mp4 (version 3, after the correction request)

- File: `video.mp4`, SHA-256 `57bde964cbd2fee7ae2e8ad9d0adc144b8062570f1726ee35c67e9fab97c4f34`
- 79.21 s, 1901 frames, 24 fps, 1920x1080
- Checked by Claude with `qa.sh` on this exact file, and by looking at stills. **Nobody has listened to it.** Lui has not checked it yet.

## Measured (qa.sh)

| Check | Result | Verdict |
|---|---|---|
| Decode errors | 0 | good |
| Thumbnail size and phone picture | passed | good |
| Text off the logo and inside the margins | 64 texts, 0 to look at | good |
| Texts that cover each other | none in 137 moments | good |
| Loudness (limit -17 to -15 LUFS) | -16.3 LUFS, range 4.2 LU | good |
| Peak (limit -2 dBFS) | -3.0 dBFS | good |
| Black picture | none | good |
| Frozen picture | 0:37.5, 5.1 s: the newspapers, approved in the brief | good |
| Pauses over 1.5 s | one: 4.5 s at the start, logo and number card | good |
| Nearly empty picture | none in 317 pictures | good |
| Flashes (limit 3 in any second) | 3 at most, no red flashes | good |

## Correction request

| Request | Result |
|---|---|
| First line of the summary sheet becomes "Carved from gypsum" | good, seen in stills from 0:27 to 0:33 |
| Red frame around "DECEMBER 1869" half a second later | good: starts at 0:37.3, was 0:36.8 |
| Nothing else changes | good: every picture outside these two scenes and the whole sound track are identical to v2 |

## The checklist, point by point

| Point | Verdict | Evidence |
|---|---|---|
| 1. Sizes and depth | good | Stills: people fit through the tent opening; the statue lies on the bench and on the pit floor; both spades are in a hand; the statue is about 1.9 times a man's length in every scene. That ratio was compared between scenes, not with a source |
| 1. Real text on paper | good | Newspapers and summary sheet are readable; own examples are marked "drawn example(s)" |
| 2. Movement | good | Whole video every 0.5 s. v1: every scene and transition in steps of 0.2 to 0.35 s. v2: the changed scenes and their transitions every 0.25 s. v3: the changed parts and their transitions every 0.08 to 0.2 s |
| 2. Actions have consequences | not applicable | nobody falls or is outside for long |
| 3. Music: no sudden jumps | good, measured | The 8 dB drop at 0:18.4 is gone; see faults.md |
| 3. Music: origin and rights | not checked | the folder says nothing about where bed.flac comes from |
| 4. Voice, pictures and timing | good, partly checked | Titles, dates and names compared with vo.json; sentence times agree with the level of the voice track. No speech recognition was run |
| 4. Subtitles | not checked | there is no subtitle file in this test |
| 5. Story | good | script was fixed; the item says who, what and how it ended |
| 6. Honest about sound | good | all sound was measured only |
| 7. End screen | good | 0.8 s soft change; all three places complete from about 1:11.7 to the end, 7.5 s |
