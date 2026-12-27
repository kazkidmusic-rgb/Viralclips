# Visuele controle met Playwright

Gevraagd door de eigenaar op 27 december 2026. Dit is een extra controle. De tekenstijl, de renderer, FFmpeg, de stem, unslop en de goedkeuringen blijven zoals ze zijn.

## Wat het controleert

- **Thumbnail:** het juiste formaat, en hoe hij eruitziet op een telefoon, groot en klein. Of hij goed leesbaar is, beoordelen we zelf op die foto's.
- **Tekst:** elke tekst in de video blijft weg van het logo en binnen de veilige rand (2,5% van het beeld).
- **Illusies:** of cirkels precies even groot zijn en kleuren precies gelijk. Dat meten we ook in de gemaakte video, want die ziet de kijker.
- **Timing:** of de vraag lang genoeg blijft staan voordat het antwoord komt.

## Eerste resultaten, 27 december 2026

- **Eigen testpagina:** 8 van de 8 tests geslaagd. Met opzet gemaakte fouten in grootte, kleur, timing en logo werden allemaal gevonden.
- **S-590 (dieren):** 245 teksten bekeken, niets gevonden.
- **S-591 (plekken):** 122 teksten bekeken, 9 aandachtspunten. Eén daarvan is belangrijk: "SAND FROM THE COAST" (6:23) komt bijna tegen het logo. De andere 8 staan te dicht bij de rand, maar zijn helemaal te lezen. [Bekijk de beelden](evidence/2026-12-27/s591-text-findings.jpg).

De video's zelf zijn niet veranderd.

### Details for developers

- Playwright 1.63.0 (Microsoft, Apache-2.0) was already in the workspace, with the test runner in `playwright/test`; nothing was installed. `playwright` is byte-identical to the npm release. `playwright-core` (three files) and Chromium 159.0.8154.112 are builds modified by the workspace provider, which says so in `MODIFIED-BY-ANTHROPIC.txt`. The MCP agent plugin is not needed and not installed. No security setting was changed; tests run with `offline: true`.
- Own demo: `PW_OUT=<tmp> playwright test -c . demo.spec.js`. Put `demo.html` next to `../logo/logo.png`.
- A finished video: run `label_boxes.py <first>:<last frame> <out.json>` from the video's source folder (split over 4 processes), then `QA_DIR=… QA_BOXES=a.json,b.json QA_EVID=… playwright test -c . media.spec.js`.
- Text positions come from the drawing code, every 12th frame. Text that is sliding in or out is skipped, and so is text inside photos.
- The logo test uses the outer boxes, so it also reports text that comes very close without covering the logo.
- For Mind Tricks: measure the frames of the final encode with `measure.js`. Limits used in the demo: width within 1 px, colour within 1 of 255, reveal on the exact frame.
