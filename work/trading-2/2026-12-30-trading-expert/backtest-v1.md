# S-618 · Eerste test met nepgeld, v1

1 januari 2027. Gemaakt met `backtest.py` in deze map. Geen account, geen broker en geen echte orders. Lui heeft dit nog niet gecontroleerd.

## Wat is er getest?

Drie bekende patronen, op vier valutaparen, met 28 jaar dagkoersen van de Europese Centrale Bank (4 januari 1999 tot en met 31 december 2026).

- **Voortschrijdende gemiddelden 20/100:** meegaan met de trend.
- **Uitbraak 55/20:** kopen bij een nieuwe top, verkopen bij een nieuw dieptepunt.
- **Terug naar het gemiddelde:** ervan uitgaan dat een uitschieter weer terugzakt.

De regels en kosten stonden vooraf vast. Er is niets bijgesteld om een mooiere uitkomst te krijgen. Elke beslissing gebruikt alleen koersen die op dat moment bekend waren.

## Wat blijft er over van €100, zonder hefboom?

| Patroon | Paar | 1999 t/m 2015 | 2016 t/m 2026 | Diepste daling sinds 2016 |
|---|---|---:|---:|---:|
| Gemiddelden | EUR/USD | €169,80 | €100,80 | 18% |
| Gemiddelden | EUR/JPY | €133,80 | €77,10 | 48% |
| Gemiddelden | EUR/GBP | €99,10 | €69,50 | 42% |
| Gemiddelden | EUR/CHF | €100,70 | €89,50 | 14% |
| Uitbraak | EUR/USD | €138,80 | €92,50 | 22% |
| Uitbraak | EUR/JPY | €89,20 | €83,80 | 26% |
| Uitbraak | EUR/GBP | €89,70 | €66,10 | 39% |
| Uitbraak | EUR/CHF | €80,70 | €82,00 | 23% |
| Terug naar gemiddelde | EUR/USD | €57,30 | €105,20 | 13% |
| Terug naar gemiddelde | EUR/JPY | €69,30 | €140,60 | 10% |
| Terug naar gemiddelde | EUR/GBP | €105,50 | €111,40 | 15% |
| Terug naar gemiddelde | EUR/CHF | €98,60 | €100,30 | 14% |

Sinds 2016 verloren 7 van de 12 combinaties geld. "Terug naar het gemiddelde" lijkt goed sinds 2016, maar verloor op 3 van de 4 paren in de jaren ervoor. Daar kun je dus niet op bouwen.

## Met 30 keer hefboom

Dat is de hoogste hefboom die Europese regels particulieren toestaan op grote valutaparen.

- **Alle 12 combinaties** hielden sinds 2016 minder dan €1 over van €100.
- **1.584 losse maanden,** elke keer opnieuw met €100: geen enkele haalde €10.000. In 51 maanden verdubbelde het geld (3%). In 214 maanden was op het eind minstens de helft weg (14%).
- **Elke dag goed gokken, zonder kosten:** dan eindigt een gewone maand op EUR/USD rond €1.058. Zelfs dan haalden maar 8 van de 336 maanden €10.000.

## Wat deze test niet zegt

- Dit zijn dagkoersen. Handelen binnen één dag is niet getest, en daarbij tellen de kosten zwaarder mee.
- De ECB-koers is een referentie en geen prijs waarvoor je echt kunt handelen.
- Rente voor het aanhouden van posities zit er niet in.
- Kosten zijn een aanname: 0,02% per keer openen of sluiten.
- Bij 30 keer hefboom is niet nagebootst dat een broker je positie eerder sluit.
- Drie patronen zijn niet alle patronen. En een goede uitkomst van vroeger is geen belofte.
