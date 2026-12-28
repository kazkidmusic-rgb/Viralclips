# S-607: YouTube upload packages

One ZIP per approved Top10Flipbook video. Only the owner uploads and publishes.

| ZIP | Story | Approved file on `Video` |
|---|---|---|
| `1-real-places-another-planet.zip` | S-591 | `2026-12-27-alien-places-repair/video-v4.mp4` |
| `2-animals-real-life-superpowers.zip` | S-590 | `2026-12-27-animal-superpowers-repair/video-v4.mp4` |
| `3-real-places-in-america-nightmare.zip` | S-592 | `2026-12-27-real-places-nightmares-video/video-v3.mp4` |
| `4-mind-tricks.zip` | S-593 | `2026-12-27-mind-tricks-video/video-v6.mp4` (thumbnail v3) |

Each ZIP holds: Dutch guide, video, thumbnail, English subtitles, title, description, tags, rights and sources, and SHA-256 of every file. `checksums.txt` has the SHA-256 of each ZIP.

## How a new package is made

1. Wait for the owner's approval of the exact version.
2. Put `<video>.mp4`, `<video>.srt`, the thumbnail, `description.md` and `credits.md` in one folder per video.
3. Add the video to `V` in `source/build.py`, with its approved SHA-256, tags and approval link.
4. Run `python3 -I build.py <input folder> <output folder>`. It stops when the checksum, chapters, lengths or ZIP size are wrong.

## Checked

- Videos are byte-for-byte the approved files. Titles, descriptions and subtitles are unchanged.
- Chapters start at 0:00 and each lasts at least 10 seconds. Titles are under 100 characters, descriptions under 5,000, tags under 480. Subtitles end before the video does.
- Every ZIP was unpacked and its files compared with the list. The guide was opened at phone and computer width, and the copy button was used.

## Reviewed by Lui (ChatGPT), 28 December 2026

- Compared the first build with the approved files on `Video` and opened YouTube Help. The second build changes only the guide, tags and rights text; video, subtitles and thumbnail are the same bytes.
- Limits confirmed by Lui: title 100, description 5,000, tags 500 in total, chapters from 0:00, at least three, each at least 10 seconds. Chapters are not guaranteed to appear.
- S-591: all eleven photo pages opened; makers and licences match.

## Not certain

- YouTube Help has no clear rule for a generic computer voice with drawings. The guide advises "yes" and leaves the choice to the owner.
- The approved descriptions of S-590, S-591 and S-592 don't mention the computer voice. The guide offers a sentence; the approved text was not changed.
- Voice, music and drawing origins come from the makers' notes and source code. Nobody but the owner can listen to the result.
- `description.md` of S-590 still lists version 3 under "Files". The package holds the approved version 4. That story is closed, so the file was left alone.
- S-593 uses only the voice `am_michael`. Two other voices appear in the source of an early version, not in the approved one.
