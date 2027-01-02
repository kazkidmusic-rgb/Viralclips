"""makes one upload ZIP per video: the approved version with the new end screen of S-608 (made by newend.py).
usage: python3 -I build.py <input folder> <output folder>     per video: new video, approved srt, thumbnail, description, credits; end-screen.png beside them.
ver/v/ap/ok = the approved version; nv/sha = the same video with the new ending; es = when YouTube's own buttons start; they run to the end"""
import sys,re,hashlib,zipfile,html,subprocess
from pathlib import Path
SRC,OUT=Path(sys.argv[1]),Path(sys.argv[2]);OUT.mkdir(parents=True,exist_ok=True)
V=dict(
 alien=dict(z='1-real-places-another-planet',s='S-591',ver=4,v='video-v4',nv='video-v5',es='11:07',t='thumbnail-v1',ap='27 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8119122781',sha='dc903af0e5ccff03edc9e5e9676a683e3da956cb7f8b7bf0c87e3eff332a0058',
  tags='real places like another planet,places that look like another planet,alien landscapes,strange places on earth,geography facts,salar de uyuni,socotra,deadvlei,pamukkale,grand prismatic spring,wadi rum,landmannalaugar,lencois maranhenses,wulingyuan,bisti badlands,top 10,top 10 places,top10flipbook',
  voice='',voicesay=0,cat='Reizen en evenementen'),
 animal=dict(z='2-animals-real-life-superpowers',s='S-590',ver=4,v='video-v4',nv='video-v5',es='11:08',t='thumbnail-v1',ap='27 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8118896631',sha='c672a04e761cf968eb56ae7bf6dac24539c05e3ba94c8e42d697e61660a438dc',
  tags='animals with superpowers,amazing animals,animal facts,wood frog,immortal jellyfish,axolotl,pistol shrimp,electric eel,tokay gecko,bombardier beetle,bar-tailed godwit,octopus camouflage,top 10 animals,science facts,nature facts,top10flipbook',
  voice='',voicesay=0,cat='Huisdieren en dieren'),
 places=dict(z='3-real-places-in-america-nightmare',s='S-592',ver=3,v='video-v3',nv='video-v4',es='10:53',t='thumbnail-v1',ap='27 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8124503129',sha='580ce619d4d3494cdec1d65e5782f0d9c444884501bb11d0fb62b964bb57f40c',
  tags='creepy places in america,eerie places,strange places usa,real places nightmare,alcatraz,kennecott alaska,carlsbad cavern,bodie ghost town,racetrack playa,mammoth cave,nahuku hawaii lava tube,norris geyser basin,bumpass hell,fort jefferson,national parks,top 10 places,top 10,top10flipbook',
  voice='',voicesay=0,cat='Reizen en evenementen'),
 mind=dict(z='4-mind-tricks',s='S-593',ver=6,v='video-v6',nv='video-v7',es='11:59',t='thumbnail-v3',ap='28 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8153955193',sha='028b7f6f772b6f14c03efdc17e7c6067c16cfeb935a47a8eeadb997d404e35c2',
  tags='mind tricks,optical illusions,brain tricks,brain test,visual illusions,stroop effect,ebbinghaus illusion,checker shadow illusion,afterimage,blind spot test,motion aftereffect,change blindness,selective attention test,psychology facts,top 10,top10flipbook',
  voice='',voicesay=1,cat='Onderwijs'))
VOICELINE='The narration uses a synthetic voice; the illustrations are original.'
sec=lambda s:sum(int(x)*60**i for i,x in enumerate(reversed(s.split(':'))))
def one(k,c):
    d=SRC/k;vid=(d/f"{c['nv']}.mp4").read_bytes();sha=hashlib.sha256(vid).hexdigest();assert sha==c['sha'],k
    md=(d/'description.md').read_text();title=re.search(r'## Title\s+(.+)',md)[1].strip();body=md.split('## Description')[1].split('## Files')[0].replace('```text','').replace('```','').strip()
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(d/f"{c['nv']}.mp4")]))
    ch=[(sec(a),b) for a,b in re.findall(r'^(\d+:\d\d(?::\d\d)?) (.+)$',body,re.M)];T=[a for a,_ in ch]+[dur]
    assert T[0]==0 and len(ch)>=3 and all(b-a>=10 for a,b in zip(T,T[1:])),(k,T)
    assert len(title)<=100 and len(body)<=5000 and len(c['tags'])<=480 and not re.search('[<>]',title+body),(k,len(title),len(body),len(c['tags']))
    thumb=(d/f"{c['t']}.jpg").read_bytes();assert len(thumb)<2_000_000
    srt=(d/f"{c['v']}.srt").read_text('utf-8-sig');n=len(re.findall(r'-->',srt));last=re.findall(r'--> (\d+):(\d+):(\d+)',srt)[-1];assert int(last[0])*3600+int(last[1])*60+int(last[2])<=dur
    print(k,title,'| title',len(title),'| description',len(body),'| tags',len(c['tags']),'| chapters',len(ch),'| subtitles',n,'|',round(dur,1),'s')
    cred=(d/'credits.md').read_text().split('# Photo credits')[1].strip()
    if k=='alien':cred=re.sub(r'^Ten photos come.*?(?=\n\n)',ALIEN,cred,flags=re.S)
    extra='''- Lui heeft op 28 december 2026 de elf fotopagina's geopend. De makers en licenties op die pagina's komen overeen met de lijst hieronder. Een maker kan een foto later wel anders aanbieden.
- De bronfoto van Wulingyuan (nummer 4) was op Wikimedia Commons al iets lichter gemaakt. Dat hebben wij niet gedaan.
''' if k=='alien' else ''
    mm=f'{int(dur//60)} minuten en {int(dur%60)} seconden'
    rights=f"""RECHTEN EN BRONNEN
{title}

VIDEO
Story {c['s']}, versie {c['ver']}. Goedgekeurd op {c['ap']}: {c['ok']}
Daarna is alleen het eindscherm vervangen (S-608 en S-611). Deze nieuwe versie telt pas als goedgekeurd na jouw akkoord op S-611. Het beeld daarvoor, de stem en de muziek zijn gelijk aan de goedgekeurde versie.

TEKENINGEN
Gemaakt met eigen programma's voor deze video. Geen videogenerator gebruikt.

MUZIEK EN GELUIDEN
Gemaakt met eigen programma's. Geen opnames of samples van anderen, volgens de maker van de video.

STEM
Computerstem: Kokoro 82M v1.0, stem am_michael.{c['voice']}
Licentie van het model: Apache 2.0 (https://huggingface.co/hexgrad/Kokoro-82M).
Wij hebben voor deze video geen stem van een echt persoon nagemaakt.

LETTERTYPE
Barlow Condensed, SIL Open Font License.

FOTO'S
De makers en licenties staan ook in beschrijving.txt. Laat ze daar staan: bij foto's met een CC BY-licentie is naamsvermelding verplicht.
Bij foto's met CC BY-SA geldt voor de bijgesneden foto dezelfde licentie als voor het origineel.
"Public domain" en CC0 betekent dat naamsvermelding niet verplicht is.

BRONNEN VAN DE FEITEN
Die staan in beschrijving.txt onder SOURCES.

WAT NIET ZEKER IS
{extra}- Dit is een overzicht van wat bij het maken is vastgelegd. Het is geen juridisch advies.
- YouTube kan toch automatisch een claim op muziek of beeld zetten. Gebruik dan dit bestand om te laten zien waar alles vandaan komt.

OORSPRONKELIJKE FOTOLIJST (Engels)

{cred}
"""
    warn='';wguide=''
    if k=='mind':
        w=re.search(r'Sensitive to flashes.*',body)[0]
        warn=f'<div class="w"><b>Let op: deze video bevat flitsen en beweging.</b> Nummer 7 flitst één keer per seconde, bij nummer 4 draait een spiraal en bij nummer 3 knippert het beeld. Laat de waarschuwing hieronder altijd in de beschrijving staan. Ben je hier zelf gevoelig voor? Laat dan iemand anders de video controleren.<p lang="en"><i>{html.escape(w)}</i></p></div>'
        wguide='<li>Staat de waarschuwing voor flitsen en beweging nog in de beschrijving?</li>'
    voice='De beschrijving vermeldt al dat de stem door een computer is gemaakt.' if c['voicesay'] else f'De goedgekeurde beschrijving vermeldt niet dat de stem door een computer is gemaakt. Wil je dat er wel bij? Zet dan boven #Top10 deze zin: <b lang="en">{VOICELINE}</b>'
    box=lambda i,l,t:f'<h3>{l}</h3><textarea id="{i}" lang="en" readonly rows="{min(14,max(2,t.count(chr(10))+1+len(t)//90))}">{html.escape(t)}</textarea><button onclick="k(\'{i}\',this)">Kopieer</button>'
    guide=f"""<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Uploaden: {html.escape(title)}</title>
<style>body{{font:17px/1.55 system-ui,sans-serif;max-width:46rem;margin:0 auto;padding:1.2rem;color:#14213d;background:#fff}}h1{{font-size:1.6rem;line-height:1.25}}h2{{margin-top:2.2rem;border-top:2px solid #dde3ee;padding-top:1.2rem;font-size:1.25rem}}h3{{margin-bottom:.3rem;font-size:1rem}}textarea{{width:100%;box-sizing:border-box;font:15px/1.45 ui-monospace,monospace;padding:.6rem;border:1px solid #8a97b1;border-radius:6px;color:inherit;background:#f6f8fc}}button{{font:inherit;padding:.45rem 1rem;margin:.3rem 0;border:0;border-radius:6px;background:#1d4f91;color:#fff;cursor:pointer}}li{{margin:.4rem 0}}.w{{background:#fff3cd;border-left:6px solid #b7791f;padding:.8rem 1rem;margin:1rem 0}}.j{{background:#e8f1fd;border-left:6px solid #1d4f91;padding:.8rem 1rem;margin:1rem 0}}img{{max-width:100%;border-radius:8px}}code{{background:#eef1f7;padding:.1rem .3rem;border-radius:4px;overflow-wrap:anywhere}}</style></head><body>
<h1>Zo zet je deze video op YouTube</h1><p><b lang="en">{html.escape(title)}</b><br>{mm} · gemaakt van jouw goedgekeurde versie {c['ver']}, met het nieuwe eindscherm (S-611)<br><b>Upload deze versie pas als je S-611 in AI-duo hebt goedgekeurd.</b></p><img src="thumbnail.jpg" alt="Thumbnail van de video">
{warn}
<p>Pak de ZIP eerst helemaal uit. Doe dit het liefst op een computer. De namen van knoppen in YouTube kunnen iets anders zijn dan hier.</p>
<h2>1. Video kiezen</h2><ol><li>Ga naar <b>studio.youtube.com</b> en log in op je kanaal.</li><li>Klik op <b>Maken</b> en dan op <b>Video's uploaden</b>.</li><li>Kies <code>video.mp4</code>.</li></ol>
<h2>2. Titel, beschrijving en thumbnail</h2>{box('t','Titel',title)}{box('b','Beschrijving, met hoofdstukken, fotomakers en bronnen',body)}<ul><li>Laat de makers van de foto's en de bronnen staan. Bij foto's met een CC BY-licentie is naamsvermelding verplicht.</li><li>YouTube maakt meestal vanzelf hoofdstukken van de tijden in de beschrijving.</li><li>{voice}</li><li>Kies bij <b>Thumbnail</b> het bestand <code>thumbnail.jpg</code>. Lukt dat niet, dan moet je waarschijnlijk eerst je kanaal met je telefoonnummer verifiëren.</li></ul>
<h2>3. Publiek</h2><div class="j"><b>Jouw keuze.</b> Advies: <b>Nee, deze video is niet gemaakt voor kinderen</b>. De video is bedoeld voor iedereen en niet speciaal voor kinderen. Dat hij getekend is, maakt het nog geen kindervideo. Is de video ook speciaal voor kinderen bedoeld, kies dan Ja. Jij bent als maker verantwoordelijk voor een eerlijk antwoord. <a href="https://support.google.com/youtube/answer/9528076">Uitleg van YouTube</a></div><p>Een leeftijdsgrens van 18 jaar is voor deze video niet nodig.</p>
<h2>4. Meer opties</h2><p>Klik op <b>Meer tonen</b>.</p><div class="j"><b>Jouw keuze: gewijzigde of met AI gemaakte content.</b> Advies: <b>Ja</b>. De tekeningen zijn duidelijk niet echt, en daarvoor hoef je dit meestal niet te melden. Maar de stem is door een computer gemaakt en klinkt als een mens. YouTube zegt niet duidelijk dat zo’n stem een uitzondering is. Met Ja ben je open naar je kijkers. Volgens YouTube zorgt deze melding op zichzelf niet voor minder kijkers of inkomsten. Lees de vraag op je scherm en kies zelf. <a href="https://support.google.com/youtube/answer/14328491">Uitleg van YouTube</a></div>{box('g','Tags',c['tags'])}<ul><li><b>Taal van de video:</b> Engels.</li><li><b>Taal van titel en beschrijving:</b> Engels.</li><li><b>Licentie:</b> Standaard YouTube-licentie.</li><li><b>Categorie:</b> {c['cat']}. Dit is een advies.</li><li><b>Reacties:</b> aan, want de video vraagt kijkers om te reageren. Laat YouTube mogelijk ongepaste reacties eerst vasthouden.</li></ul>
<h2>5. Ondertitels</h2><ol><li>Klik bij <b>Ondertitels</b> op <b>Toevoegen</b>. Zie je dat niet, sla de video dan eerst op en open links het menu <b>Ondertitels</b>.</li><li>Kies <b>Engels</b> en dan <b>Bestand uploaden</b>.</li><li>Kies <b>Met tijdcodes</b> en neem <code>ondertitels-engels.srt</code>.</li><li>Klik op <b>Publiceren</b> of <b>Gereed</b>. Hiermee zet je alleen de ondertitels klaar.</li></ol>
<h2>6. Eindscherm</h2><p>De vakken aan het einde van de video zijn getekend. Kijkers kunnen er niet op klikken. De echte knoppen zet je er zelf op, precies op de lege plekken:</p><img src="eindscherm-voorbeeld.png" alt="Eindscherm met twee vakken voor video's onderin en een ronde plek voor de abonneerknop rechtsboven"><p>De groene vlakken laten zien waar de knoppen komen. Ze staan niet in de video.</p><ol><li>Klik bij <b>Eindscherm toevoegen</b> op <b>Toevoegen</b>.</li><li>Voeg twee keer een <b>Video</b> toe. Zet er één links onderin en één rechts onderin, zo klein als kan.</li><li>Voeg <b>Abonneren</b> toe en zet die op de ronde plek rechtsboven.</li><li>Laat alle drie beginnen op <b>{c['es']}</b> en doorlopen tot het <b>echte einde</b> van de video.</li><li>Bekijk het voorbeeld. Passen de knoppen in de vakken? Sla het dan op.</li></ol><p><b>Let op:</b> we hebben de maten zo goed mogelijk gemeten, maar nog niet met echte videoknoppen in jouw YouTube Studio getest. Past het niet? Sla het eindscherm dan niet op en stuur een schermafbeelding. Je mag het eindscherm ook later toevoegen.</p>
<h2>7. Controle van YouTube</h2><p>Wacht tot YouTube klaar is met de controle op auteursrecht. Komt er een melding? Publiceer dan nog niet, en kijk in <code>rechten-en-bronnen.txt</code> waar alles vandaan komt. Geen melding is geen garantie dat er later niets komt.</p><p>Verdien je geld met je kanaal? Dan vraagt YouTube ook of de video geschikt is voor advertenties. Die vragen beantwoord je zelf.</p>
<h2>8. Zichtbaarheid</h2><p>Kies eerst <b>Privé</b>. Dan kan alleen jij de video zien, en kun je alles rustig nakijken.</p><ul><li><b>Verborgen:</b> alleen mensen met de link kunnen kijken.</li><li><b>Openbaar:</b> iedereen kan hem zien.</li><li><b>Plannen:</b> je kiest een dag en tijd waarop hij openbaar wordt.</li></ul>
<h2>9. Laatste controle</h2><p>Bekijk de privévideo een keer op je telefoon en op een groot scherm.</p><ul><li>Hoor je de stem en de muziek goed? Claude en Lui kunnen niet luisteren, dus dit kan alleen een mens beoordelen.</li><li>Lopen de ondertitels gelijk met de stem?</li><li>Werken de hoofdstukken als je op de tijden klikt?</li><li>Klopt de thumbnail, en kun je hem ook klein goed lezen?</li>{wguide}<li>Is de kwaliteit 1080p? Na het uploaden kan dat even duren.</li></ul><p><b>Alles goed?</b> Zet de zichtbaarheid dan op <b>Openbaar</b> of plan een dag.</p>
<script>function k(i,b){{var e=document.getElementById(i);e.focus();e.select();e.setSelectionRange(0,99999);var d=function(){{b.textContent='Gekopieerd';setTimeout(function(){{b.textContent='Kopieer'}},1500)}};if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(e.value).then(d,function(){{document.execCommand('copy');d()}});else{{document.execCommand('copy');d()}}}}</script></body></html>"""
    F={'LEES-EERST-uploadhandleiding.html':guide.encode(),'video.mp4':vid,'thumbnail.jpg':thumb,'eindscherm-voorbeeld.png':(SRC/'end-screen.png').read_bytes(),'ondertitels-engels.srt':(d/f"{c['v']}.srt").read_bytes(),'titel.txt':title.encode(),'beschrijving.txt':body.encode(),'tags.txt':c['tags'].encode(),'rechten-en-bronnen.txt':rights.encode()}
    F['inhoud-en-controle.txt']=(f"{title}\nStory {c['s']}, S-611: gemaakt van goedgekeurde versie {c['ver']}, met nieuw eindscherm\nDeze versie telt pas als goedgekeurd na het akkoord van de eigenaar op S-611.\n\nSHA-256 van elk bestand (om te controleren dat het klopt):\n"+''.join(f'{hashlib.sha256(b).hexdigest()}  {n}\n' for n,b in F.items())).encode()
    p=OUT/f"{c['z']}.zip"
    with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,b in F.items():
            i=zipfile.ZipInfo(n,(2026,12,28,12,0,0));i.external_attr=0o644<<16;i.compress_type=zipfile.ZIP_STORED if n.endswith(('.mp4','.jpg','.png')) else zipfile.ZIP_DEFLATED;z.writestr(i,b)
    s=p.stat().st_size;assert s<104_857_600,s
    return p.name,s,hashlib.sha256(p.read_bytes()).hexdigest()
ALIEN=Path(__file__).with_name('alien-note.txt').read_text().strip()
R=[one(k,c) for k,c in V.items()]
(OUT/'checksums.txt').write_text(''.join(f'{h}  {n}\n' for n,s,h in R));[print(n,s,h) for n,s,h in R]
