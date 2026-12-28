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

## Not certain

- YouTube Help could not be opened from here on 28 December 2026. The rules come from search results. The 5,000 and 10-second limits come from other guides, and no source was found for the tag limit of 500.
- S-591: the photo pages could not be opened when the video was made, and Wikimedia refused automated requests now (429). Makers and licences come from two dataset lists.
- The approved descriptions of S-590, S-591 and S-592 don't mention the computer voice. The guide offers a sentence; the approved text was not changed.
- Voice, music and drawing origins come from the chat that built the videos.
- `description.md` of S-590 still lists version 3 under "Files". The package holds the approved version 4.
