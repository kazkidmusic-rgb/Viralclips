# S-613: five upload packages

**Current: version 2 (`…-v2.zip`).** Version 1 stays in `v1/` for comparison only.

**29 December 2026: the owner approved version 2** ([comment](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8187333138)), with the new lines in the descriptions. These packages stay as they are.

One ZIP per approved video, with exactly the approved file. No render, no change to a video, subtitles or thumbnail. Nothing is uploaded or published.

| ZIP | Story | Approved file | Owner's approval | Thumbnail | YouTube's buttons start |
|---|---|---|---|---|---|
| `1-survival-v2.zip` | S-595 | `video-v7.mp4` | [8180876328](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8180876328) | `thumbnail-v4.jpg` | 9:57.5 of 10:02 |
| `2-myths-v2.zip` | S-596 | `video-v9.mp4` | [8165221221](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8165221221) | `thumbnail-v1.jpg` | 10:59 of 11:04 |
| `3-post-office-v2.zip` | S-599 | `video-v6.mp4` | [8183197494](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8183197494) | `thumbnail-v1.jpg` | 10:35 of 10:41 |
| `4-patents-v2.zip` | S-600 | `video-v6.mp4` | [8183685664](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8183685664) | `thumbnail-v1.jpg` | 10:01 of 10:08 |
| `5-history-v2.zip` | S-606 | `video-v3.mp4` | [8185615895](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8185615895) | `thumbnail-v2.jpg` | 10:49 of 10:55 |

Each ZIP holds ten files: Dutch guide, example picture of the end screen, video, thumbnail, English subtitles, title, description, tags, rights and sources, and a list with the approval link and the SHA-256 of the other nine. `checksums.txt` has the SHA-256 of each ZIP.

## What differs from the approved descriptions

- All five: one line above the chapters, which criterion 6 asks for: "This video contains quick flashes and fast cuts. If you are sensitive to flashing images, please avoid watching."
- S-596 only, two photo lines: #5 now says that the photo was already colour-corrected on Wikimedia Commons in 2017 by Ralf Roletschek; #3 now says "Bain News Service / Library of Congress, no known restrictions" instead of "public domain".

The build script stops if anything else differs. The owner sees these lines before approving the packages.

## Lui's check of version 1 ([comment](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8186414542))

Lui downloaded the five ZIPs and matched videos, thumbnails, subtitles, approvals and all 60 chapters. Changes made in version 2: a clearer flash warning, and the guide tells people who are sensitive not to check the video themselves; the rights file separates CC0, public domain and "no known restrictions"; YouTube's buttons start after the last subtitle in S-595 and S-596. Video, thumbnail, subtitles, title and tags are the same bytes as in version 1.

## Checked

- The SHA-256 of each video equals the approved file. Every ZIP was unpacked and all files match its list.
- Each video decodes from start to end without messages. All five end with the S-608 end screen. The places are complete for the last 7.5 seconds.
- A frame 1.2 seconds after each of the 60 chapter times shows the right number card, opening or closing scene.
- Titles are under 100 characters, descriptions under 5,000, tags under 480. Chapters start at 0:00 and each lasts at least 10 seconds. Subtitles end before the video does.
- The guide was opened at phone and computer width; pictures load and the copy buttons work.

## Not certain

- The end-screen places were not tested with real buttons in the owner's YouTube Studio. The guide says so.
- The photo licences come from each video's own checked `credits.md`. On 29 December Lui opened a sample of the pages again and they matched. Not all 45 were opened again.
- The flash figures are our own measurement, not a certificate.
- Nobody but the owner can listen to the sound.

Made with `source/build.py`, adapted from S-611. The packages of S-607 and S-611 were only read.
