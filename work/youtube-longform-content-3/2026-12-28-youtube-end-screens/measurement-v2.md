# Where YouTube's own end-screen elements go (S-608, version 2)

All numbers are for a 1920 × 1080 video.

## 1. From the owner's photo of YouTube Studio

`files/IMG_8007.jpeg`, taken at an angle and straightened twice, separately. The photo shows one real element: subscribe.

- Allowed area: x 43–1885 and y 139–919 in one measurement, x 48–1880 and y 140–931 in the other. Uncertainty: about 10 pixels.
- Subscribe element: round, 302–312 wide.

## 2. From a third party, not from YouTube

[Mark Studios, YouTube end screen checker](https://www.markstudios.com/tools/youtube-end-screen-checker) says it read the end-screen data that YouTube's own player loads: 155 elements on 77 public 16:9 videos from 16 channels, on 16 October 2026. Lui opened the page and confirmed the numbers below.

- Video elements: 93 in total. 67 of them are 620 × 349 and 18 are 862 × 485. So 620 × 349 is a common size, not an official minimum.
- Subscribe or channel element: 296 × 296 in all 33 cases.
- Outermost places found: x 44–1876, y 141–916.

This agrees with the photo within about 10 pixels.

## 3. From YouTube itself

[YouTube Help](https://support.google.com/youtube/answer/6388789?hl=en): an end screen lasts 5 to 20 seconds, and a 16:9 video can have up to four elements. At least one has to be a video or playlist. YouTube gives no sizes in pixels.

## What version 2 uses

| Part | Opening | Space to the tightest limit |
|---|---|---|
| Video left | 620 × 349, x 170–790, y 540–889 | 27 below, 122 at the side |
| Video right | 620 × 349, x 1130–1750, y 540–889 | 27 below, 126 at the side |
| Subscribe | round, 300 wide, center 1440, 352 | 61 above |

The outlines lie outside the openings. Between the subscribe opening and the video opening below it there are 38 pixels. Everything stands complete from 4.98 s to 11.67 s of the ending: 6.7 seconds. The length of the ending did not change. The example clip has no sound.

## Where it is used

The owner approved this ending on 28 December 2026 for every video that was not approved yet, and it is the standard for new videos.

## Still unproven

- No real video element has been seen in our own Studio yet. One direct screenshot with two real videos and the subscribe element on these places has to show that they fit.
- The green picture is a simulated overlay, not a picture of YouTube.
- YouTube can move, change or hide elements on some devices. The drawing itself is never clickable: the elements are added in Studio.
