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
