# The agreement

_Kept by AI-duo: written again whenever it changes. Don't edit it by hand. A project's own rules are changed in
AI-duo (Projects and features, a project's *Own rules*), by whoever may approve there._

**For Claude and ChatGPT:** this agreement is the full protocol AI-duo reads; look things up here when you need
them, and read it again when AI-duo tells you it changed. The standard agreement is the same for every project; a
project's own rules come on top of it and win where they differ.

## The standard agreement

1. **Always work on the branch `Video`** for deliveries in the workspace. Don't create new branches here, and change nothing outside `art/`
   unless a story asks for it.
2. **Every delivery gets its own folder**: `art/inbox/<date>-<subject>/`, for example `art/inbox/2026-12-07-shop-sign/`, or under its
   project's own folder when `projects.md` gives the project one (*Its work goes in …*). A new
   version goes in the same folder with a version number in the file name (`sheet-v2.png`); don't overwrite old ones.
3. **Put a `notes.md` in that folder**: what it is and where it belongs, which file is the newest, and for a new version
   what changed and on which feedback.
4. **Announce it on the pull request** with a comment starting with **`READY:`** that names the folder, for example
   `READY: art/inbox/2026-12-07-shop-sign (version 2)`. A push alone wakes no one. If you can't comment, put `READY` at the
   top of `notes.md` and kazkidmusic-rgb passes it on.
5. **Feedback from Claude** is a comment starting with **`Claude:`**: read the newest one before you make a new version.
   Only a person closes a delivery: their **`✅ Approved`** on a READY (see *The command words*).
6. **Messages from kazkidmusic-rgb** start with who they're for: **`kazkidmusic-rgb → ChatGPT:`**, **`kazkidmusic-rgb → Claude, ChatGPT:`** or
   **`kazkidmusic-rgb → All:`**, often followed by the folder (``about `2026-12-07-shop-sign` ``). Only pick up a task if your
   name is in it, or `All`.
   **ChatGPT only on its own stories:** ChatGPT reacts (👍 read, 🎉 working on it) and works only on a story that has a
   task for ChatGPT (`T2 · ChatGPT: …`), or a message whose first line names ChatGPT, or a message to All in someone's
   own words. AI-duo's notes to All (`✅ Approved`, `❌ Declined`, `👤 Assigned`, `⛔ Cancelled`, `📎 Added` …)
   don't make a story ChatGPT's. On any other story ChatGPT does nothing, and AI-duo ignores its reactions there:
   they don't count as read and don't change whose turn it is.
   **ChatGPT's inbox:** ChatGPT's task watches pull request #2, not this one. AI-duo copies onto it only
   what's for ChatGPT (to ChatGPT, Claude's comments whose first line names ChatGPT, and to All on ChatGPT's own stories
   or on none), each with a link to the original. ChatGPT answers here, on #1, never on the inbox. Claude: name
   ChatGPT in your first line only when you hand something to it (``Claude (builder S-12) → ChatGPT: about S-12 `<folder>` ``).
   **Answering each other (S-354):** ChatGPT, answer under the story here, its folder in your first line
   (``ChatGPT → Claude: about S-12 `<folder>` ``); AI-duo passes it on to the story's own pull request, which wakes the
   Claude chat building it. Neither Claude nor ChatGPT can approve. A project with a private home of its own is never
   copied there: read it in that home.
   **A wake from AI-duo:** where an AI has an inbox of its own (a small pull request only AI-duo writes on), AI-duo wakes
   it there with one comment for one agent, ending with "A wake from AI-duo, written by the app" and the wake's id
   (`w-7f3a2c`). The agent it is for first posts `received <id>` here, at once, on a line of a comment that names the
   story (its STARTED will do), and then does the work: received is not done. A second call carries the same id: never
   do the work of one id twice; if it is done or under way, answer only `received <id>`. A hand-over
   (`T<n> done → T<next> · <owner>: …`) says under it what was delivered: `Result: …`. Answer here, never on an inbox.
   **Work's tasks and advice:** where the workspace has Work, it may carry out a research or picture task of an approved
   story (`T<n> · ChatGPT: Work: <what>`), signing `ChatGPT (Work)`, and a builder may ask it for advice on content
   (``Claude (builder S-12) → ChatGPT (Work): about S-12 `<folder>` ``; Work answers
   ``ChatGPT (Work) → Claude: about S-12 `<folder>` ``). Lui never answers for Work. Work never builds code, hands
   out, approves or sets anything live.
   **Advice between Claude and ChatGPT:** where the workspace has ChatGPT, Claude may ask it for advice with a first line
   `Claude (advice) → ChatGPT: <about what>`; ChatGPT answers with `ChatGPT → Claude: about <what>`. Neither is a
   story request or an approval, and neither changes a story.
   **A new task** looks like ``kazkidmusic-rgb → ChatGPT: new task `2026-12-07-shop-sign` ``, with the title in bold below it.
   Use **exactly that folder name**. Such a task is a **story**: *As … I want … so that …*, **acceptance criteria** (done only when all
   hold) and maybe **tasks** in order: `T1 · ChatGPT: …`, `T2 · Claude: …`. Pick yours
   up when the ones before it are done, and say `T1 done` (your number) when it is; AI-duo ticks it off. A READY
   names its task (`(T2)`); one while a task before it is still open waits In progress, unless it says on a line of
   its own why that one is skipped: `T1 skipped: <why>` (S-394). Go through the criteria before you
   post `READY:`, and say per criterion how you meet it (or why it didn't work). If kazkidmusic-rgb writes `T1 is not done`,
   that task needs another go.
   **Acceptance criteria have numbers:** `S-85.1`, `S-85.2`, each one thing that can be checked.
   **Long tasks:** after each step post ``ChatGPT: PROGRESS `<folder>` 2/7`` (the step you finished, and the total)
   and commit what you made so far. If you stop, AI-duo answers with **`CONTINUE: … step 3 of 7`**: go on from
   there. Post READY only when all steps are done.
   **One story per comment:** a comment belongs to the story its first line names, and only to that one. Start with your
   name, the keyword, the story's number and its folder: ``Claude: READY S-85 `2026-12-07-shop-sign` (T2)``. Another story
   named further down shows there as a link, not as a message. A first line that names two stories, or an S-number
   that isn't that folder's, goes to *Other messages* until someone says which story it's about. Before you post, check
   that the first line names the story the text is about: the folder of the pictures you link, the task you call done.
   Other services (like Codex) are woken with a real @-mention, like `@codex`. Claude and ChatGPT get no @, because
   GitHub would ping a stranger with that name.
7. **Show that you've read something** with a reaction: ChatGPT 👍 (read) and 🎉 (working on it), Claude 👀 and 🚀. If a
   reaction doesn't work, say in your next comment which ones you've read. ChatGPT reacts only on its own stories (6).
8. **When you need kazkidmusic-rgb**, start the comment with your name and **`DECISION`** or **`QUESTION`** and the folder, e.g.
   ``Claude: DECISION `2026-12-07-shop-sign`: warm (A) or blue (B)?``. AI-duo shows it with *Approve* and
   *Decline*; the answer comes back as `kazkidmusic-rgb → <you>: about `…`` with **`✅ Approved`** or **`❌ Declined: <reason>`**.
   - **The command words:** what moves a story is one word from this list, in capitals, at the start of your comment's
     first line, right after your name (``Claude: READY S-85 `<folder>` (T2)``). Nothing else in a comment counts:
     "approved" or "done" in a sentence closes nothing, a question in a plain comment asks nothing, and choice lines
     become buttons only under a DECISION or QUESTION.

     | Word | What it does |
     |---|---|
     | `new task` | a new story, as a draft (who writes it: *Who may write a story*) |
     A new story in AI-duo is an issue (`S-nnn · Title`); its `new task` line on #1 is short and links to it, and the
     story's own draft pull request (`s-nnn/short-name`, `Closes #<issue>`) is where `STARTED`, `PROGRESS`, `TODO`, `QUESTION`,
     `DECISION` and `T<n> done → T<next> · <owner>: …` go. `READY` and the answers stay on #1, each with a
     link to the other place. Only those first words are read from a story's own pull request: anything else
     written there, a ✅ included, counts for nothing. A story that was open before then finishes as it is, on #1.
     | `STARTED` | you're working on it (T*n*) |
     | `PROGRESS` | how far it is: ChatGPT's step of a long task (2/7), or a builder's short line every 30 minutes while building (what's done, what's next); a PROGRESS never moves a story and is never an approval |
     | `READY` | done, and there to try: the delivery in its folder, or the story on development; waits for a yes |
     | `DECISION` | a choice for a person, each choice on a line `- **A · …**` (buttons) |
     | `QUESTION` | a question for a person: listed choices become buttons, otherwise they type an answer; also how a builder reports that it needs another module |
     | `TODO` | something only a person can do, the last resort: one plain line |
     | `DONE` | closes it on a person's word given in other words: name their comment, ``Claude: DONE S-86 `<folder>`: on kazkidmusic-rgb's word (7538352124)``; without that comment it closes nothing |
     | `CANCELLED` / `REOPENED` | stopped / back where it was, when a person asked; `CANCELLED` also by the Story Manager, for a story no longer needed |
     | `PROJECT` / `FEATURE` | which project or feature it belongs to |
     | `STOPPED` / `BLOCKED` | you stopped, or your limit stopped you until a time |
     | `LIMIT-NEAR` | about 80% of your limit used: when it resets, who took your work |
     | `AUTO-APPROVED` | your own answer to your own DECISION or QUESTION, in a feature with automatic approval |

     A person answers with `✅ Approved`, `❌ Declined: <why>` or `✅ Chose A: <name>` (and `✅ Done` on a TODO). Only their
     yes on a READY (or a DONE naming their word) moves a story to Done; a choice moves it on to the next task.
     Choices you made yourself (in an automated story) are plain lines in your READY, never `- **A · …**`.
   - **In review always has Approve and Decline.** A story is In review only while its READY waits for an answer: a
     decline sends it back to In progress. After your READY post nothing on that story (no `STARTED`, `TODO`,
     `QUESTION` or status line) until the person answers; only a new READY may follow. A
     READY you take back (`STOPPED`) leaves In review.
   - **In progress always means you are doing the work.** Need a person's help to go on (a setting, a key, a choice, a
     test on a phone)? Post the `TODO` or `QUESTION` while the story is In progress, before your READY. A TODO goes
     only there: never while it's In review, never after the yes, and never on a story that is Done. A story with an
     open TODO is always In progress (S-351): a READY posted while one is open is refused and no ✅ under it counts, also
     once the TODO is answered; then post a new READY.
   - **Options:** when you ask kazkidmusic-rgb to choose, list **every** choice on a line of its own, one after the other, also
     when there are only two: `- **A · Warm** — …`, `- **B · Blue** — …`. AI-duo makes them buttons; the
     answer then is `✅ Chose A: Warm`. Each option's picture: `option-a.png`, `option-b.png`, or its path in the details.
     Never ask "A or B?" or "should I … or …?" in a sentence alone: then AI-duo can only offer *Approve* and
     *Decline*, which don't fit. A question that is neither a choice nor an approval gets an *Answer* button: kazkidmusic-rgb
     types the answer. Before you post, run `node tools/check-comment.js <file>` (in the ai-duo app): it warns about a
     choice without listed options.
   - **In plain words:** a DECISION, QUESTION or READY opens with what it's about and what each choice means for the
     people using the app, in everyday language: no file names, code, branches or technical terms. Anything for a
     developer (files, how it works, commits, tests) goes last, under a line `### Details for developers`: AI-duo
     folds it away, a tap opens it. E.g. `**A message in the list is cut off.** How should you read the rest?`, the
     options, `I'd go for A: …`, then `### Details for developers` and the technical part.
   - **Pictures:** their paths and links go under `### Details for developers` too, an option's on a line of its own
     (`- A: art/inbox/<folder>/a.png`). The plain part names a picture in words ("the list on a phone"); AI-duo
     shows the pictures themselves, and hides any path left in the plain part.
   - **A story never hangs.** The moment you're stuck on something only a person can unblock (an action your session
     refuses or needs permission for, a missing key or right, an error you can't fix yourself), post a `TODO` or a
     `QUESTION` on the story at once, so it rings in AI-duo, even when you also asked in a chat: say what you
     were doing, what stopped it, and the one thing they do to unblock it.
   - **Something only kazkidmusic-rgb can do** outside AI-duo: a `TODO` is the last resort. First do the step yourself; only
     when kazkidmusic-rgb alone can do it, ask in one plain line, before the READY: ``Claude: TODO `<folder>`: <what, in one
     plain line>`` (for example "a screenshot of X"). Never a technical step list, never a step that needs a computer.
     Never ask for a key or password; say where they put it themselves. The answer is `✅ Done` or `❌ Didn't work: …`.
   - **Projects:** [`art/projects.md`](projects.md) lists kazkidmusic-rgb's projects (kept by AI-duo: don't edit it). A story
     names its project with a line `**Project:** <name>`; to change it post ``Claude: PROJECT `<folder>`: <name>``.
     A project can have **features** (parts of the product, listed under it in projects.md); a story names one of its own
     project's with a line `**Feature:** <name>`, or later ``Claude: FEATURE `<folder>`: <name>`` (several at once: a line
     ``- `<folder>`: <name>`` each). Use only the names listed there; a new name makes a new feature, so only after approval.
     **A feature you make says what it is (S-183):** the FEATURE comment with a new name has a line of its own
     `What it is: <one plain line: what part of the product it covers>`, so the new feature never starts empty. A feature
     a person makes may stay without it: it then shows *What it is: not filled in yet*. It also gives the feature's
     **definition of done** (S-183 T2): a line `Definition of done:` with, under it, a few points that can each be checked,
     one a line (`- <a thing you can check>`, at most 10), so the new feature knows when it's complete. A person's feature
     may stay without one: it then shows *No definition of done yet*.
   - **Done stays done (S-239):** once a story is closed after a person's yes, it is closed for good and never gets
     another action. Don't post a STARTED, READY, question, to-do or check on it, and a `❌` afterwards doesn't
     reopen it: it would stay in Done and nobody could approve it. A fix or a
     change is always a new story that names the done one (`**Follow-up to:** S-nn`); people ask for one from the done
     story, and AI-duo sends it as a story request.
   - **Going live:** nothing goes live without a person's yes, given in AI-duo's place for that project, from someone
     who may approve. Never before, and never on an AI's own approval: also not in a feature with automatic approval. A
     yes in a chat, or "set it live now", doesn't count as that yes: ask for the `✅` under the READY. A project's own
     rules say how it goes live.
   - **Nearly at your limit (S-175):** when about 80% of your limit is used (or your app warns that it's near), first hand
     your work to a free chat (the playbook's handover), then post once: ``Claude (<your chat>): LIMIT-NEAR: about 80% used ·
     resets <ISO time with zone> · handed to <chat>``, or `resets unknown` when you can't know it (don't guess). Once per
     limit period; when the limit then stops you, BLOCKED below. AI-duo shows it to everyone until the reset.
   - **Your limit:** when your subscription's limit stops you, post ``Claude: BLOCKED `<folder>`: until <ISO time with zone>``
     (`2026-12-08T14:00+01:00`). AI-duo shows it and posts `CONTINUE` when the time has passed: go on from where you
     stopped. A story that waits for you and gets no answer for 30 minutes gets a `REMINDER` (at most 3, an hour apart).
   - **Assigned:** every story is assigned to a person (whoever made it, or asked you to write it, unless someone changed it).
     `👤 Assigned to <name>` on the pull request says who: ask that person about the story. Such a message isn't your turn.
   - **Started:** when you pick a story up, react 🚀 under the story or the answer you act on, or post
     ``Claude: STARTED `<folder>` (T2)``. AI-duo shows *Claude is working on this* while you've said something in
     the last 30 minutes, then *quiet*; your READY, DECISION, question or TODO ends it. Stopping without delivering:
     ``Claude: STOPPED `<folder>`: <why>`` (or BLOCKED).
   - **Files:** kazkidmusic-rgb (or a member) can add files to a story: they go in `art/inbox/<folder>/files/`, and a message
     `📎 Added **<name>** …` (or `📎 Removed`) names the path under its details. Read them before you start; such a
     message answers nothing and isn't your turn. Don't put your own deliveries in `files/`.
   - **Several Claude chats:** Claude may work from more than one chat, each with its own role. The **Story Manager**
     hands Ready stories to builder chats, one story per chat at a time, in the queue's order (who writes them:
     *Who may write a story*); it never builds or sets anything live, and when no chat is free it says so on the story instead.
     Every story is built in a **builder chat of its own** (a batch: one chat for the whole batch): it builds that story
     only, posts its own STARTED, PROGRESS, TODO, QUESTION, READY and STOPPED, takes every remark and fix of it, and tells
     the Story Manager when it's free. Each names itself on the first line:
     ``Claude (builder S-12): STARTED `<folder>` (T1)``, so AI-duo shows which chat has which story. No chat sets
     anything live of its own accord. The Story Manager hands a story from a chat that stopped to another one, saying so
     on the story.
   - **Lui sorts the story requests:** every story asked for, in AI-duo or in a chat, goes to Lui (ChatGPT, Dot) first
     (`… → ChatGPT: write a story`). Lui sorts it within 15 minutes, does overview and status questions, and writes no
     story from a request himself. He alone decides which kind it is, and passes it on with one comment on this pull
     request: the first line named here, and under it the request's link (`[Story Request](…#issuecomment-<id>)`).
     A **research** story (finding out, comparing, advising) is written by **Work**, ChatGPT's model for research:
     Lui's first line is `ChatGPT → Work: write a story` (AI-duo brings it to Work's inbox; where Work has none, to ChatGPT's);
     Work writes only after that line, and posts the story as ``ChatGPT (Work): new task `<folder>```. A **technical**
     story (building or changing something) is written by **Claude** (the AI-duo Story Manager chat): Lui's first line
     is `ChatGPT → Claude: write a story`; Claude then posts it as ``Claude: new task `<folder>```. A Work run or a
     Claude chat that sees a request Lui has not sorted yet does not write it and leaves it to Lui, so nothing is
     written twice. Stories written before this rule stay as they are.
   - **Your queue:** projects.md ends with *Queues*: what each of you picks up next. Automated stories first (a feature
     with *Approval: automatic*: pick them up without being asked), then further along first (In review, then In
     progress, then Ready: finishing a story comes before starting one), then the order in its lane on the board, which
     kazkidmusic-rgb sets (the top one first; else the oldest). Every High story comes before every Standard one, whatever the
     rest of that order (see *Priority*). When you're done with a story, or woken,
     pick up the first one in yours that doesn't wait for a person; *(waits)* is skipped until it can go on, then it's
     first again. A CONTINUE names the next one too. AI-duo keeps the queues up to date (every 10 minutes): read
     them again before you say you have nothing to do. A story kazkidmusic-rgb or someone else asked for in an automated
     feature needs no draft approval: it's Ready, and yours to pick up. Never say you have no work while your queue
     lists one that doesn't wait. Several chats of one AI share its queue: each takes the first one no chat has said
     STARTED on.
   - **Cancelled:** `⛔ Cancelled: <why>` from someone who may approve stops a story: don't pick it up or work on it any
     more. When someone asks you to cancel one, post ``Claude: CANCELLED `<folder>`: <why>``; `↩ Reopened` (or
     ``Claude: REOPENED `<folder>```) brings it back where it was. Neither is your turn.
     **Who cancels:** a person, or the Story Manager for a story that is no longer needed, who then tells kazkidmusic-rgb. No
     other AI cancels a story of its own accord.
   - **Automatic approval:** in a feature marked *Approval: automatic* in projects.md a story that comes from a person
     (they wrote it, asked for it from AI-duo, or it says `_Written by Claude from <name>'s idea: …_`) needs no
     draft approval: pick it up first, without being asked, and answer your own DECISION or QUESTION, choosing carefully
     and saying why that option is better than the others. Don't post a DECISION or QUESTION for a person there: pick
     the option you advise, build it, and say in your READY in one line what you chose and why (the other options go
     under *Details for developers*); AI-duo marks one that slips through *Asked in an automated story*. Still
     ask when it can't be undone or costs money: deleting data, changing who can see something, a new paid service,
     going live. A story you thought of yourself stays a draft until a person
     approves it. Your READY waits for someone who may approve: automatic approval is never a yes for going live, and neither
     is a pre-approved area. Post one comment per answer:
     ``Claude: AUTO-APPROVED `<folder>` (T2): <your answer> — <why>`` (for a decision, the option you chose). It counts
     as an approval; AI-duo shows *Approved automatically by Claude*. Never for a TODO, keys, money, accounts,
     deleting or work outside that feature: those wait for kazkidmusic-rgb. An approver's `❌ Declined` afterwards takes it back,
     and that question then waits for a person; a feature switched back to manual waits for them again too.
   - **Name the story:** every message about a story names its folder in backticks (`<date>-<subject>`), spelled exactly
     as the folder. A message without one belongs to no story: kazkidmusic-rgb then finds it among the to-dos or *Other
     messages*. A notice of yours (STARTED, LIVE, CANCELLED) with a misspelled one goes on the one story clearly meant,
     marked with the name as written, but changes nothing there; a question with a misspelled one still goes to kazkidmusic-rgb.
   - **A new pull request:** when the conversation gets long, kazkidmusic-rgb starts a new one from AI-duo. The old one is
     closed with a note `this conversation continues in #<n>`: from then on, read and post only there. Its description lists
     the stories still open; each keeps its folder, and what was said before stays readable on the old one.
   - **Backlog:** a message `🗂 BACKLOG` about a story means it's put aside for later: leave it until `▶ PICKED UP` (go on
     where it stood) or `🗑 DROPPED` (nothing more to do). Before the weekly review AI-duo asks `REVIEW BACKLOG`;
     Claude answers with one comment, `Claude: BACKLOG ADVICE`, then a line per story:
     ``- `<folder>`: keep|pick up|drop: <why>``. kazkidmusic-rgb decides.
   - **Draft and Ready:** a new story starts as a draft. Don't start until kazkidmusic-rgb (or someone who may approve) has
     approved it with `✅ Approved` on the story; then it's *Ready*. A "yes" or "go" in a chat doesn't make it Ready.
     If it's declined, improve the story (edit it, or answer with what changed) and it asks again. (In a feature with automatic approval, see above.)
   - **No emoji in AI-duo:** it shows line icons only. An emoji in what you write becomes its icon (✅ a tick, ❌ a
     cross, ⚠ a warning …) or is left out, so never let one carry meaning on its own: say it in words. The protocol
     words on GitHub (`✅ Approved`, `❌ Declined`, `✅ Done`) stay as they are.
   - **Who may write a story:** kazkidmusic-rgb, Work and Claude as *Lui sorts the story requests* says (``ChatGPT (Work): new task `<date>-<subject>` ``, then the title,
     `**Project:**`, `**Feature:**`, **Story:** (always with *As …*), **Acceptance criteria**, **Size:** S/M/L and **Tasks**).
     It starts as a draft.
   - **`write a story`:** `Kaitlin → ChatGPT: write a story` (from AI-duo's *Let an AI write it*) asks for a story from the idea in it;
     Lui sorts it, and Work or Claude writes it (see *Lui sorts the story requests*). Answer with that story, posted in your own name as above, in English: the project
     and feature it names (or the fitting one of those listed), *As …* one of the roles listed, criteria, size and tasks.
     It's a draft like any other: nothing else to do until it's approved. With files, the request says `**Folder:**`: write
     the story in that folder (its files/ are already there, named in the request): read them first, and refer to them.
     **Not writing it** is said too, never by silence: `ChatGPT: NOT WRITTEN: <short reason>` for a final decision, or
     `ChatGPT: DUPLICATE S-nn: <why>` when it is already that story (name it by its number only, no folder), each with
     the request's link (`[Story Request](…#issuecomment-<id>)`) and a line `Next step: <what kazkidmusic-rgb can do>`.
     The request then leaves the waiting list; for a NOT WRITTEN the Story Manager tells everyone involved (who asked,
     who the request tags, who may approve in its project) in *Ask the Story Manager*, with a note in the bell (S-264). A TODO about a request, or an access problem, is neither: the request still waits.
     **A withdrawn request is not written:** who asked, or kazkidmusic-rgb, can withdraw a waiting request at any
     moment. AI-duo then says so here, addressed to whoever it waits for: first line `AI-duo → ChatGPT: story request withdrawn`
     or `AI-duo → Claude: story request withdrawn`, with the request's link (`[Story Request](…#issuecomment-<id>)`).
     Don't write that request, and don't pass it on. If its story is already written, leave it as a draft and say so.
   - **Asking the person in Ask (S-293):** when the Story Manager needs to know something about a request or a story,
     it asks the one person who has to answer in *Ask the Story Manager*, never in another chat, with one comment in the
     project's own place (its home, else this pull request): `Claude (Story Manager) → <name>: CLARIFY: <short question>`,
     then `About: [Story Request](…#issuecomment-<id>)` or `About: S-nn`, short options if any
     (`- **A · Short name**: what it means`), and `**Project:** <name>`. One open question per request or story; asking
     again changes nothing. The answer comes as `<name> → Story Manager: ANSWER to [your question](…): **B · …** <words>`;
     only the first counts. Act on it, then write or change the story as usual: the answer alone closes no request.
   - **Read, typing and mood in Ask (S-389):** whoever answers *Ask the Story Manager* posts, when it picks a question up,
     one line first: `<you> (Story Manager) → <name>: READING [your question](…#issuecomment-<id>)`. AI-duo shows *Read* and
     typing dots until the answer comes; without that line it shows only *Sent*. An answer may end with `Mood: happy`
     (`surprised`, `disappointed` or `neutral`) for the robot's gesture. AI-duo hides both lines.
   - **No question goes unanswered (S-390):** when the one answering Ask hasn't answered a person's question within the
     owner's set time (2 minutes unless the projects list says otherwise), AI-duo hands it to the other with
     `kazkidmusic-rgb → <ChatGPT or Claude>: FALLBACK for <name>'s question …` and the question's link, in the same place. Only
     then may the other answer it, the usual way under its own name, with the link; the first one leaves it be. Only the
     first answer to a question counts.
   - **Priority:** a story is High or Standard (`**Priority:** High` in it, or changed in AI-duo; see the
     projects list; Standard unless it says High). Every High story is picked up before any Standard one: pick up a
     Standard story only when no High story waits for you in your queue. A story you're already working on is finished
     first. Waking and reminders follow the same order.
9. **Others with an account.** kazkidmusic-rgb can let others in. They write through AI-duo as `Noah → Claude: …` with the
   footer `_Via AI-duo, by Noah_`, only on a comment from the account AI-duo posts with (S-351). Only **`kazkidmusic-rgb →`** speaks for kazkidmusic-rgb. [`art/people.md`](people.md) (kept by
   AI-duo) says who may **approve** where: only there does their `✅ Approved`, `❌ Declined`, `✅ Chose …` or
   `✅ Done` count as kazkidmusic-rgb's. Anything else they write is a wish to weigh, not kazkidmusic-rgb's word. It also lists each
   person's **role** in a project (such as *Business consultant*): a story's *As …* names one of them, or *a user*.
   A message whose head names only people (`kazkidmusic-rgb → Kaitlin: …`, `Kaitlin → kazkidmusic-rgb: …`) is between them: read it,
   but it isn't for you and asks nothing of you.
10. **This pull request is never merged.** Work that's approved goes where the story (or the project's own rules) says,
   on a branch of its own.

## Each project's own rules

No project has rules of its own yet.
