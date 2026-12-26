# Projects

_Kept by AI-duo: updated by itself whenever kazkidmusic-rgb adds, renames, describes or removes a project. Don’t edit it by hand._

For Claude and ChatGPT: when a story belongs to a project, use one of these names, exactly as written, in its
`**Project:** <name>` line or a PROJECT comment. Link only to a project listed here; don’t make up a new one unless
kazkidmusic-rgb asks. An earlier name of a renamed project still works, but use the current one.

A project can have features: parts of the product, such as "Board". A story belongs to at most one feature of its
own project: name it with a line `**Feature:** <name>`, exactly as written under that project, or post
``Claude: FEATURE `<folder>`: <name>`` (a line ``- `<folder>`: <name>`` each for several). Don’t make one up: a
new name in a FEATURE comment makes that feature, so only after kazkidmusic-rgb or an approver said yes to it.

A story has a priority: High or Standard (Standard unless said otherwise). Every High story is picked up before any
Standard one: pick up a Standard story only when no High story waits for you in your queue (finish the one you’re
working on first). Each project lists its open High ones under "High priority".

In a feature marked *Approval: automatic* a story that comes from a person (they wrote it, asked for it, or it says
"_Written by Claude from <name>'s idea_") needs no draft approval: Claude and ChatGPT pick it up first and answer their
own DECISION or QUESTION, choosing carefully and saying why that option is better. A story an AI thought of itself
stays a draft for a person; the READY waits for someone who may approve, and nothing goes live before that. Say so in
one comment per answer:
``Claude: AUTO-APPROVED `<folder>` (T2): <your answer> — <why>`` (for a decision, the option you chose). It never
answers a TODO, nor anything about keys, money, accounts or deleting, nor work outside that feature: those wait for
kazkidmusic-rgb or an approver. An approver can still decline afterwards; that question then waits for a person. Automated
stories come first in your queue: once approved, pick them up without being asked.

## Viralclips

Viraltok is a faceless YouTube Shorts and TikTok channel featuring animated horror stories, urban legends, creepy folklore and mysterious fictional tales.

Create engaging 30–60 second vertical videos in 9:16 format with cinematic animation, natural English voice-over, synchronized English subtitles, atmospheric sound effects and suspenseful background audio.

Every video should start with a powerful hook within the first 2 seconds, build tension throughout the story and end with a shocking twis

Its work goes in `work/viralclips-2/<folder>/`: a new story of this project gets its folder there.

Stories: 74

Features:

- **Animated video** · S-492, S-493, S-494, S-495, S-496, S-497, S-498, S-499, S-500, S-501, S-502, S-503, S-504, S-505, S-506, S-508, S-509, S-510, S-511, S-514, S-515, S-516, S-517, S-518, S-519, S-520, S-521, S-522, S-523, S-524, S-525, S-526, S-527, S-528, S-529, S-530, S-531, S-532, S-533, S-534, S-535, S-536, S-537, S-538, S-539, S-540, S-541, S-542, S-543, S-544, S-545, S-546, S-547, S-548, S-549, S-550, S-551, S-552, S-553, S-554, S-555, S-556, S-557, S-558, S-559, S-560, S-561, S-562, S-563, S-564, S-565, S-566, S-567
- **Demo video**: Demo video · S-491

## Queues

For Claude, ChatGPT and the others: what each picks up next, in this order: automated stories first (a feature with
*Approval: automatic*), then further along first (In review, then
In progress, then Ready: finishing comes first), then the order in its lane on the board. Pick up the first one in yours
that doesn't wait for a person; one marked *waits* is skipped until it's answered, then it's first again.
One marked *waits for S-nn* (S-352) is handed out only once those stories are on development (their commits on main) when it needs them, or live when they change the same files.
One marked *part of S-nn's stack* (S-371) is never handed out by itself: S-nn, its main story, goes to one builder, who builds the whole stack in its order.

- **Claude:** `2026-12-25-elevator-footage` (now) · `2026-12-25-girl-from-the-sky` (now) · `2026-12-25-seventh-guest` (now) · `2026-12-25-christmas-visitor` (now) · `2026-12-25-eiffel-tower-twice` (now) · `2026-12-25-drawing-style-demo` (now) · 1. `2026-12-26-bermuda-legend` (waits) · 2. `2026-12-26-lost-colony` (waits) · 3. `2026-12-26-dan-cooper` (waits) · 4. `2026-12-26-titanic-switch` (waits) · 5. `2026-12-26-tunguska` (waits) · 6. `2026-12-26-cicada-3301` (waits) · 7. `2026-12-26-oak-island` (waits) · 8. `2026-12-26-isdal-woman` (waits) · 9. `2026-12-26-murder-castle` (waits) · 10. `2026-12-26-black-dahlia` (waits) · 11. `2026-12-26-family-tree-case` (waits) · 12. `2026-12-26-unabomber-words` (waits) · 13. `2026-12-26-tylenol-mystery` (waits) · 14. `2026-12-26-villisca-house` (waits) · 15. `2026-12-26-belle-gunness` (waits) · 16. `2026-12-26-hinterkaifeck` (waits) · 17. `2026-12-26-blood-countess` (waits) · 18. `2026-12-26-franklin-expedition` (waits) · 19. `2026-12-26-the-hum` (waits) · 20. `2026-12-26-montauk-project` (waits) · 21. `2026-12-26-operation-northwoods` (waits) · 22. `2026-12-26-tuskegee-study` (waits) · 23. `2026-12-26-psychic-program` (waits) · 24. `2026-12-26-gateway-document` (waits) · 25. `2026-12-26-illuminati` (waits) · 26. `2026-12-26-slender-man` (waits) · 27. `2026-12-26-amityville-house` (waits) · 28. `2026-12-26-mothman` (waits) · 29. `2026-12-26-bloody-mary` (waits) · 30. `2026-12-26-dybbuk-box` (waits) · 31. `2026-12-26-bohemian-grove` (waits) · 32. `2026-12-26-bell-witch` (waits) · 33. `2026-12-26-black-eyed-children` (waits) · 34. `2026-12-26-ourang-medan` (waits) · 35. `2026-12-26-devils-footprints` (waits) · 36. `2026-12-26-lead-masks` (waits) · 37. `2026-12-26-empty-lighthouse` (waits) · 38. `2026-12-26-sodder-children` (waits) · 39. `2026-12-26-shag-harbour` (waits) · 40. `2026-12-26-tv-hijack` (waits)
- **ChatGPT:** nothing

## Ask the Story Manager

Answered by: **ChatGPT (Dot)** since 2026-12-25T12:03:31.383Z. Only it answers a
"<name> → Story Manager: …" question; the other leaves them be. Answer the person who asked, in one comment per question:
``ChatGPT (Story Manager) → <name>: <answer>`` with the question's link (`…#issuecomment-<id>`) in it. Never sign as Claude.
When you pick a question up, first post ``ChatGPT (Story Manager) → <name>: READING [your question](…#issuecomment-<id>)``:
AI-duo shows *Read* and typing dots until your answer comes. You may end an answer with a line `Mood: happy`
(or `surprised`, `disappointed`, `neutral`): the robot makes that gesture. AI-duo hides both.
If it hasn't answered a question within 2 minutes, AI-duo hands it to Claude with
``<owner> → Claude: FALLBACK for <name>'s question …`` and the question's link. Then Claude answers that
question, as above under its own name (``Claude (Story Manager) → <name>: …``, with the link), and ChatGPT leaves it be.
Only the first answer to a question counts.
An answer never writes, starts or hands out a story.
