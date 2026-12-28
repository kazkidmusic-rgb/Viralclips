# Vaste controle voor elke Top 10 Flipbook-video

Gevraagd en goedgekeurd door de eigenaar op 28 december 2026 (S-605). Elke video krijgt een eigen ingevulde lijst in zijn eigen map: `final-check-v….md`. Lui kijkt de gemaakte video met dezelfde lijst na. Pas daarna gaat hij naar de eigenaar.

## 1. Maten en diepte

- **Mensen zijn de maat.** Een deur is iets hoger dan een mens, een auto komt ongeveer tot de borst of schouder, een huis is veel groter.
- **Papier in de hand is klein:** een brief of vel is ongeveer zo groot als een gezicht. Moet je de tekst kunnen lezen, dan komt er een apart groot beeld naast.
- **Iedereen staat op dezelfde grond.** Wie verder weg is, staat hoger in beeld en is kleiner.
- **Wat vooraan staat, bedekt wat erachter staat.** Niet andersom.
- Is een maat belangrijk voor het verhaal, dan komt hij uit een bron. Anders staat er "not to scale" bij.

## 2. Beweging

- Bekijk de hele gemaakte video, met minstens elke 2 seconden een beeld, ook tijdens overgangen.
- Niets loopt door elkaar: geen handen door voorwerpen, geen tekst over gezichten, handen of voeten.
- Wat iemand vasthoudt, blijft in de hand. Wat op de grond hoort, raakt de grond.
- Lichamen kloppen, en niets springt.
- Het beeld is nergens zomaar leeg of stil.
- Tekst is goed te lezen op een telefoon en blijft weg van het logo.

## 3. Muziek

- De muziek past bij het onderwerp en klinkt anders dan bij de andere video's.
- Ze kost niets extra. In de lijst staat waar ze vandaan komt en dat we haar mogen gebruiken.

## 4. Stem, ondertitels en beeld

- De stem wordt per alinea opgenomen, zodat zinnen in elkaar overlopen.
- Elke pauze langer dan 1,5 seconde heeft een reden: een nummerkaart, raadtijd of een spannend moment.
- Per scène: klopt het beeld met wat je hoort, op het goede moment? Kloppen de getallen en namen?
- Ondertitels zijn gelijk aan de gesproken tekst.

## 5. Verhaal

- Bij elk nummer weet je na één keer luisteren over wie het gaat, wat er misgaat en hoe het afloopt.
- Gezichten en houding passen bij het moment (zie hoofdstuk 8 van de [stijlgids](../style/README.md)).

## 6. Eerlijk over geluid

- In de lijst staat apart wat alleen gemeten is en wat een mens echt beluisterd heeft.
- Heeft nog niemand geluisterd, dan staat dat ook in het bericht aan de eigenaar.

## De ingevulde lijst

| Tijd | Wat was er mis | Wat is veranderd | Nagekeken in versie |
|---|---|---|---|
| 2:03 | Voorbeeld: het wiel zweeft boven de weg | Het wiel raakt nu de weg | v2, door Claude en Lui |

Lui noemt de exacte versie die is bekeken. Een nieuwe versie wordt op de veranderde plekken opnieuw bekeken.

Afgeronde video's blijven zoals ze zijn, en goede delen veranderen we niet alleen om de lijst vol te krijgen.

### Details for developers

- `tools/dense.py <video> <seconds> <out>`: contact sheets of the finished video with the time on each picture. Look at them at full size.
- `tools/check_video.py <video> <vo.json> <boxes.json,…>`: lists every pause over 1.5 s with a reason or `CHECK`, texts that cover each other, and moments when the picture is nearly empty. The boxes come from `style/playwright-qa/label_boxes.py`.
- Existing checks stay: Playwright for text, margins and the thumbnail; loudness; frozen and black pictures; flashes; speech recognition against the script; the two-way word check.
- What the tools can't see: sizes, depth, bodies, hands and whether an overlap is intended. Those need someone to look.
- Work looks up real sizes when a scene depends on them.
