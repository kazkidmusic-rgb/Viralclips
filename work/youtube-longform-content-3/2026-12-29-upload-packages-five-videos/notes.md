# S-613: five upload packages

One ZIP per approved video, with exactly the approved file. No render, no change to a video, subtitles or thumbnail. Nothing is uploaded or published.

| ZIP | Story | Approved file | Owner's approval | Thumbnail | YouTube's buttons start |
|---|---|---|---|---|---|
| `1-true-survival-stories.zip` | S-595 | `video-v7.mp4` | [8180876328](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8180876328) | `thumbnail-v4.jpg` | 9:56 of 10:02 |
| `2-myths-hoaxes-conspiracy-theories.zip` | S-596 | `video-v9.mp4` | [8165221221](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8165221221) | `thumbnail-v1.jpg` | 10:57 of 11:04 |
| `3-post-office-cases.zip` | S-599 | `video-v6.mp4` | [8183197494](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8183197494) | `thumbnail-v1.jpg` | 10:35 of 10:41 |
| `4-strange-patents.zip` | S-600 | `video-v6.mp4` | [8183685664](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8183685664) | `thumbnail-v1.jpg` | 10:01 of 10:08 |
| `5-historical-events.zip` | S-606 | `video-v3.mp4` | [8185615895](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8185615895) | `thumbnail-v2.jpg` | 10:49 of 10:55 |

Each ZIP holds ten files: Dutch guide, example picture of the end screen, video, thumbnail, English subtitles, title, description, tags, rights and sources, and a list with the approval link and the SHA-256 of the other nine. `checksums.txt` has the SHA-256 of each ZIP.

## The one new line in each description

Criterion 6 asks for a clear note about flashes in the description. The approved descriptions had none, so this line stands above the chapters: "Sensitive to flashes? This video has quick flashes and fast cuts, in several places up to three in one second." The build script stops if anything else differs from the approved description. The owner sees this line before approving the packages.

## Checked

- The SHA-256 of each video equals the approved file. Every ZIP was unpacked and all files match its list.
- Each video decodes from start to end without messages. All five end with the S-608 end screen. The places are complete for the last 7.5 seconds.
- A frame 1.2 seconds after each of the 60 chapter times shows the right number card, opening or closing scene.
- Titles are under 100 characters, descriptions under 5,000, tags under 480. Chapters start at 0:00 and each lasts at least 10 seconds. Subtitles end before the video does.
- The guide was opened at phone and computer width; pictures load and the copy buttons work.

## Not certain

- The end-screen places were not tested with real buttons in the owner's YouTube Studio. The guide says so.
- The photo licences come from each video's own checked `credits.md`. A fresh automatic check on Wikimedia Commons on 29 December was refused (too many requests), so it was not repeated here.
- The flash figures are our own measurement, not a certificate.
- Nobody but the owner can listen to the sound.

Made with `source/build.py`, adapted from S-611. The packages of S-607 and S-611 were only read.
