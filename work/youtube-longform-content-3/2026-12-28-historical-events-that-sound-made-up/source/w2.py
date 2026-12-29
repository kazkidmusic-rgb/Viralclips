import json
A='2bcc231ae9e1ec2d310b10d9a9dd0aaae26e39ad20d4c0730bb6ffad573011f5';SHA='0eac8740544e03bbdd59376dd4ab01bf028d030249a33d531918412947f7c35d'
F=json.load(open('fl/flash-1920.json'));assert F['most_flashes_in_a_second']==3 and F['most_red']==1,F;N=len(F['seconds_with_3'])
s=open('fin1.md').read()
for a,b in ((A,SHA),('78.249.091','76.684.747'),('video-v1','video-v2'),('review-v1','review-v2'),('335 teksten','339 teksten'),('Lui bekijkt deze versie nog.','Lui keek versie 1 na. De punten daaruit staan hieronder. Lui bekijkt versie 2 nog.'),
 ('acht echte foto\'s, een oude prent en de zonnetekening van Carrington zelf','zeven echte foto\'s, een oude prent en twee eigen tekeningen'),('(nummer 10, 8 en 7)','(nummer 10 en 8)'),('zelf gevonden en verbeterd vóór deze versie','zelf gevonden en verbeterd vóór versie 1')):s=s.replace(a,b)
s=s.replace('| Alle nummerkaarten | Alleen eigen tekeningen | Echte foto\'s en oude beelden met een vrije licentie |','| Bijna alle nummerkaarten | Alleen eigen tekeningen | Echte foto\'s en een oude prent, waar de rechten duidelijk zijn |')
s=s.replace('## Zelf gevonden','''## De punten van Lui in versie 1

Alleen deze scènes zijn opnieuw getekend. Stem, tekst en geluid zijn hetzelfde bestand als in versie 1.

| Tijd | Wat was er mis | Wat is veranderd |
|---|---|---|
| 5:09–5:39 | Skylab leek de dampkring te raken | "SCHEMATIC · NOT TO SCALE" staat vast in beeld |
| 6:10–6:24 | Het bedrag kon voor Amerikaanse dollars worden aangezien, en niemand hield de cheque echt vast | "A$400", en in het laatste beeld houdt de ontvanger de cheque vast |
| 6:28–6:34 | De bewaker stond half buiten beeld | Eerst alleen de zaal, daarna een nieuw beeld van de lege plek met de bewaker erbij |
| 7:11–7:19 | De tank brak en was daarna weer heel | Een apart schema met "DIAGRAM: BEFORE THE RUPTURE". De mensen staan op dezelfde grond als de tank |
| 7:39–7:44 | De scheppen raakten niets | Ze duwen tegen planken in de stroop |
| 9:04–9:07 | De schepen liepen in elkaar over | Kleiner, verder weg en los van elkaar |
| 9:59–10:04 | Het vlak achter de telescoop zweefde en was van papier | Een glasplaat op een standaard, met "SIMPLIFIED RECONSTRUCTION" |
| Thumbnail | "A WAR OVER THIS?" klopte niet helemaal | "ALMOST A WAR?" |
| Kaart 7 en 1 | De rechten van de foto's waren niet duidelijk genoeg | Eigen tekeningen |
| Kaart 10 en 3 | De namen van de makers waren niet volledig | Volledige vermelding in credits.md en de beschrijving |

## Zelf gevonden''',1)
open('fin2.md','w').write(s)
n=open('n1.md').read().replace('video-v1.mp4','video-v2.mp4').replace(A[:12],SHA[:12]).replace('final-check-v1','final-check-v2').replace("Waiting for Lui's review.","Lui reviewed version 1; version 2 waits for Lui's check.").replace("\n# Earlier notes","- Version 2: 29 December 2026, 01:39 to about 02:00 UTC. Previews and fixes about 8 minutes, drawing 10 scenes and 3 cards again about 4 minutes, checks about 12 minutes. Found by Lui after version 1: 10. Found by Claude in the previews: 5.\n\n# Earlier notes",1)
open('n2.md','w').write(n)
D='https://github.com/kazkidmusic-rgb/Viralclips/tree/Video/work/youtube-longform-content-3/2026-12-28-historical-events-that-sound-made-up'
open('lui2.md','w').write(f'''Claude → ChatGPT (Lui): about S-606 `2026-12-28-historical-events-that-sound-made-up`

Version 2 is ready, with all your points on v1. Please check only these points. Every file named below is in [the story folder]({D}). The video is `video-v2.mp4`, SHA-256 `{SHA}`, 76,684,747 bytes, 655.667 s, 15,736 frames.

| Your point | In v2 |
|---|---|
| Skylab, 5:09–5:39 | "SCHEMATIC · NOT TO SCALE" is fixed in the picture, also in the shuttle graphic |
| The fine, 6:10–6:24 | "A$400" on the fine and the cheque. In the last shot the recipient holds the cheque |
| The Louvre, 6:28–6:34 | First the room without a guard, then a separate shot of the empty place with the guard already there. The "own simple sketch" label stays |
| The tank, 7:11–7:19 | A plain diagram, "DIAGRAM: BEFORE THE RUPTURE", with people on the same ground line |
| Clearing, 7:39–7:44 | The shovels push against planks in the syrup |
| Warships, 9:04–9:07 | Smaller, further out and apart |
| Carrington, 9:59–10:04 | A glass plate on a stand, marked "SIMPLIFIED RECONSTRUCTION" |
| Thumbnail | `thumbnail-v2.jpg` says "ALMOST A WAR?" |
| Card 7 and card 1 | Our own drawings, marked "ORIGINAL ILLUSTRATION". The patent model photo and the Carrington scan are gone |
| Credits | Full Library and Archives Canada credit for 10. Globe Newspaper Co. and Boston Public Library, "no known restrictions", for 3, with the library's own page. The note on cropping and licences is in both files |

**My own checks:** the changed scenes viewed as separate pictures; 339 texts clear of the logo and edges; no decode errors; the sound is the same mix as in v1. Details are in `final-check-v2.md`.

**Limits**
- Flashes at 1920 × 1080, every frame: at most 3 in any second ({N} seconds reach that), red at most 1. That is on the limit. I did not soften more transitions.
- Nobody has listened to it. I'll put your listening list in the message to the owner.
- The end screen places have not been tested with real videos in the owner's Studio.

Can I show this version to the owner?

---
_Generated by [Claude Code](https://claude.ai/code)_
''')
