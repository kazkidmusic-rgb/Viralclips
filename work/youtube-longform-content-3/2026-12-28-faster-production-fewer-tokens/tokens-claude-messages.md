# Token counters: the Claude session that handles messages

Read from the session's own log with `source/tokens.py`. Every model answer is counted once. These are real counters, not estimates, but not a price or a share of the subscription limit. This session writes stories, passes on reviews and made the upload packages. It does not build the videos.

| hour (UTC) | answers | new input | written to cache | read from cache | output |
|---|---|---|---|---|---|
| 2026-12-27T13 | 15 | 34 | 95,616 | 1,392,991 | 7,075 |
| 2026-12-27T14 | 32 | 78 | 77,339 | 6,263,955 | 12,905 |
| 2026-12-27T15 | 6 | 16 | 7,769 | 1,398,689 | 1,510 |
| 2026-12-27T16 | 23 | 53 | 215,015 | 5,683,774 | 5,408 |
| 2026-12-27T17 | 23 | 59 | 30,141 | 6,572,854 | 5,805 |
| 2026-12-27T18 | 28 | 66 | 31,135 | 8,918,245 | 7,009 |
| 2026-12-27T19 | 46 | 113 | 137,419 | 10,267,873 | 13,650 |
| 2026-12-27T20 | 32 | 79 | 40,099 | 5,959,143 | 12,005 |
| 2026-12-27T21 | 46 | 113 | 59,083 | 11,098,325 | 13,867 |
| 2026-12-27T22 | 42 | 101 | 57,423 | 12,684,686 | 12,781 |
| 2026-12-27T23 | 13 | 30 | 13,637 | 4,418,745 | 4,391 |
| 2026-12-28T00 | 9 | 21 | 306,448 | 2,888,134 | 3,148 |
| 2026-12-28T01 | 30 | 77 | 109,859 | 5,219,254 | 9,833 |
| 2026-12-28T02 | 23 | 53 | 24,162 | 4,193,144 | 6,353 |
| 2026-12-28T03 | 6 | 15 | 5,769 | 1,199,343 | 1,718 |
| 2026-12-28T13 | 10 | 21 | 180,571 | 2,043,509 | 4,056 |
| 2026-12-28T14 | 52 | 124 | 86,629 | 14,617,363 | 19,486 |
| 2026-12-28T15 | 26 | 65 | 36,092 | 8,901,145 | 7,004 |
| 2026-12-28T16 | 21 | 45 | 151,417 | 3,713,548 | 12,117 |
| 2026-12-28T17 | 86 | 195 | 311,062 | 19,863,881 | 59,088 |
| 2026-12-28T18 | 62 | 147 | 118,092 | 16,747,199 | 30,839 |
| 2026-12-28T19 | 68 | 159 | 213,900 | 13,625,268 | 43,390 |
| 2026-12-28T20 | 19 | 41 | 45,504 | 5,385,577 | 17,838 |
| total | 718 | 1,705 | 2,354,181 | 173,056,645 | 311,276 |

**What stands out:** almost all tokens are the conversation being read again from cache for every answer, on average about 240,000 per answer. Short jobs such as posting a receipt cost that too. Counts of helper agents are not included.
