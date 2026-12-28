# Upload packages with the new end screen: NOT approved yet

Made after S-607 was approved and closed. The approved packages, without the new ending, are in [`2026-12-28-youtube-upload-packages`](../../2026-12-28-youtube-upload-packages/). These four wait here for a follow-up story to S-607, Lui's review and the owner's approval.

One ZIP per approved Top10Flipbook video. Only the owner uploads and publishes.

**28 December 2026:** the owner asked for the new end screen (S-608, version 2) in these four videos too ([8162110003](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8162110003)).

| ZIP | Story | Approved version | New ending starts at | All three places complete |
|---|---|---|---|---|
| `1-real-places-another-planet.zip` | S-591 | `2026-12-27-alien-places-repair/video-v4.mp4` | frame 15,898 (11:02.4) | 11:06.3–11:13.3 |
| `2-animals-real-life-superpowers.zip` | S-590 | `2026-12-27-animal-superpowers-repair/video-v4.mp4` | frame 15,899 (11:02.5) | 11:07.3–11:14.7 |
| `3-real-places-in-america-nightmare.zip` | S-592 | `2026-12-27-real-places-nightmares-video/video-v3.mp4` | frame 15,544 (10:47.7) | 10:52.6–10:59.3 |
| `4-mind-tricks.zip` | S-593 | `2026-12-27-mind-tricks-video/video-v6.mp4` (thumbnail v3) | frame 17,113 (11:53.0) | 11:58.0–12:04.7 |

The approved files in the closed stories were not changed; the new videos exist only in the ZIPs.

Each ZIP holds: Dutch guide, example picture of the end screen, video, thumbnail, English subtitles, title, description, tags, rights and sources, and SHA-256 of every file. `checksums.txt` has the SHA-256 of each ZIP.

## How a new package is made

1. Wait for the owner's approval of the exact version.
2. Put `<video>.mp4`, `<video>.srt`, the thumbnail, `description.md` and `credits.md` in one folder per video.
3. Add the video to `V` in `source/build.py`, with its approved SHA-256, tags and approval link.
   Videos made before S-608 first get the new ending with `source/newend.py`. It needs `ending.py` from S-608, and `land.py` and its helpers from a video source folder.
4. Run `python3 -I build.py <input folder> <output folder>`. It stops when the checksum, chapters, lengths or ZIP size are wrong.

## Checked

- **Only the ending differs from the approved videos.** Every decoded frame before it is identical (all frames compared), the sound data is identical, and frame count and length are the same. The four new files decode without messages.
- In S-591 the old last scene (explorer with "YOUR #1?" and "COMMENT!") was replaced as a whole, because that video never had video boxes. The voice still asks for comments.
- Flashes, measured from about 5 seconds before each new ending to the end: at most 3 in one second (limit 3; the old endings had 1 or 2). Not a safety certificate.
- Titles, descriptions and subtitles are unchanged.
- Chapters start at 0:00 and each lasts at least 10 seconds. Titles are under 100 characters, descriptions under 5,000, tags under 480. Subtitles end before the video does.
- Every ZIP was unpacked and its files compared with the list. Chapters and subtitles still fit, because the length did not change. The guide was opened at phone and computer width, and the copy button was used.

## Reviewed by Lui (ChatGPT), 28 December 2026: the S-607 packages, not these

- Compared the first build with the approved files on `Video` and opened YouTube Help. The second build changes only the guide, tags and rights text; video, subtitles and thumbnail are the same bytes.
- Limits confirmed by Lui: title 100, description 5,000, tags 500 in total, chapters from 0:00, at least three, each at least 10 seconds. Chapters are not guaranteed to appear.
- S-591: all eleven photo pages opened; makers and licences match.

## Not certain

- Lui has not reviewed these packages yet.
- The end-screen places were measured, but not tested with real video buttons in the owner's YouTube Studio. The owner chose not to wait for that test. The guide says so.
- YouTube Help has no clear rule for a generic computer voice with drawings. The guide advises "yes" and leaves the choice to the owner.
- The approved descriptions of S-590, S-591 and S-592 don't mention the computer voice. The guide offers a sentence; the approved text was not changed.
- Voice, music and drawing origins come from the makers' notes and source code. Nobody but the owner can listen to the result.
- `description.md` of S-590 still lists version 3 under "Files". The package holds the approved version 4. That story is closed, so the file was left alone.
- S-593 uses only the voice `am_michael`. Two other voices appear in the source of an early version, not in the approved one.
