# Vaste stijl voor elke YouTube-video van Top 10 Flipbook

Gevraagd door de eigenaar op 26 december 2026: gebruik dit bij elke nieuwe YouTube-video.

## 1. De intro

- Duurt 4 seconden. Bladzijden slaan om, het logo bouwt zich op, en de camera duikt door de afspeelknop in de "10" de eerste scène in.
- De video zelf begint al onder de duik (na 3,25 seconden), dus er zit geen harde overgang tussen.
- Altijd hetzelfde beeld en geluid, zodat kijkers het kanaal gaan herkennen.

## 2. Geluidseffecten

- Kort en zacht, en altijd bij iets wat je ziet bewegen.
- Bij elke video hetzelfde: een plopje bij tekst in beeld, een stempel bij het nummer, een cameraklik bij de echte foto en een bladzijde bij een nieuw nummer.
- Daarnaast eigen geluiden per scène, zoals een druppel, vallend zand of een penseelstreek.
- Ongeveer 15 momenten per minuut, met af en toe 10 seconden rust.
- Altijd zachter dan de stem. Geen harde klappen, geen meme-geluiden.

## 3. Wat al vaststond

- Rustige achtergrond: zachte klanken, een beetje piano, stille natuur. Geen drums.
- Rustige mannenstem, het logo klein in de hoek, neon alleen op een paar momenten.
- Bij elk nummer een echte foto die gratis gebruikt mag worden, met de maker in beeld.
- Een thumbnail in tekenstijl met logo en een pakkende titel.

## 4. Rustig tempo

Gevraagd door de eigenaar op 27 december 2026: niets mag te snel gaan, want dat voelt niet menselijk.

- Elke tekst, elk beeld en elke onthulling blijft lang genoeg staan om te begrijpen: tekst minstens ongeveer 2 seconden, een keuze of grap ongeveer 3 seconden.
- Na een vraag of een belangrijk moment komt een korte denkpauze, met beweging in beeld.
- De stem wordt nooit sneller gemaakt om een lengte te halen. Liever een paar seconden langer.
- Figuren in langere scènes bewegen echt: ze lopen, kijken of zwaaien.

### Details for developers

- `intro.py <own frames> <out frames>` writes the 96 opening frames; the video's own frame n becomes n + 78. `OFF` = 78 frames = 3.25 s: shift subtitles and chapters by it.
- `sfx.py`: 53 synthesised effects (no samples, so no licences). `auto()` finds labels, number cards and photos by itself. Per video, write a `cues.py` with the scene-specific moments; `cues.INTRO` is the fixed opening sound.
- `snd3.py` shows the whole mix. Level: `SFX_DB = -4.5` (an effect of gain 1, peak against the average voice level), everything low-passed at 7 kHz.
- `label_times.py <first>:<last frame>` lists how long every text is on screen (writes `aud_*.json`); run it from the video's own source folder. `gaps.py` in the source of `2026-12-27-animal-superpowers-video` shows how pauses are added between sentences.

## 5. Checklist uit unslop (voor nieuwe video's)

Gekozen door de eigenaar na de [test](unslop-test/README.md). De stijl van het kanaal blijft; dit is een controlelijst, geen nieuwe stijl.

- **Eén middelpunt per scène.** De rest van het beeld is rustiger.
- **Een plek die bij het onderwerp past**, geen algemene achtergrond. Het licht wisselt per onderwerp: niet elke scène donker.
- **Beweging legt iets uit.** Geen lichaamsdelen die zomaar blijven bewegen. Poten, vingers en scharnieren blijven vastzitten.
- **Weinig tekst in beeld**, kort, met veel contrast en leesbaar op een telefoon.
- **De echte foto met het nummer** blijft vóór elk onderwerp staan.
- **Thumbnail:** de ontdekker en het vergrootglas blijven, met één groot onderwerp en een korte, concrete tekst.
- **Getallen niet groter maken dan ze zijn.** Zeg erbij waar een getal over gaat en of het een schatting is.
- **Geluid opnieuw controleren** als een beweging verandert.

Gebaseerd op [unslop](https://github.com/heydamir/unslop) van Damir Sokolovsky (@heydamir), CC BY 4.0, aangepast voor tekenfilmvideo's.

## 6. Extra controles (vanaf 27 december 2026)

Gevraagd door de eigenaar.

- **Playwright, bij elke video:** thumbnail op telefoonformaat, tekst weg van het logo, veilige randen, en bij illusies de echte maten, kleuren en timing. De resultaten gaan naar Lui. Zie [playwright-qa](playwright-qa/README.md). Werkt Playwright een keer niet, dan gebruiken we de bestaande controles en wacht de video niet.
- **Teksten in drie stappen, vóór de stem wordt opgenomen:** Work gebruikt Westons unslop, Claude laat Humanizer verbeteringen voorstellen, en Lui controleert elke zin die verandert. Humanizer voegt nooit feiten toe. Zie de [eerste voorstellen](humanizer/suggestions-2026-12-27.md).
- **Uitspraak:** Engelse woorden met twee uitspraken (zoals "lives", "use" en "record") worden nagekeken vóór de stem in de video gaat.

## 7. Vaste onderdelen en losse scènes (vanaf 27 december 2026)

- Het logo-begin, het logo-einde en de nummerkaart zijn vaste onderdelen. Zie [production-kit](production-kit/README.md).
- Elke scène wordt apart bewaard. Bij een verbetering wordt alleen die scène opnieuw gemaakt.
- Alle controles blijven gelden voor de hele, samengevoegde video.
