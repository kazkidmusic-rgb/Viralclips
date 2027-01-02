"""makes one upload ZIP per video, with exactly the file the owner approved. No render.
usage: python3 -I build.py <input folder> <output folder>     per video: video, srt, thumbnail, description, credits; end-screen.png beside them.
sha = the approved file; es = first whole second with all three end-screen places complete; fl = calm wording for the flash note"""
import sys,re,hashlib,zipfile,html,subprocess
from pathlib import Path
SRC,OUT=Path(sys.argv[1]),Path(sys.argv[2]);OUT.mkdir(parents=True,exist_ok=True)
V=dict(
 survival=dict(z='1-survival-v2',s='S-595',ver=7,v='video-v7',es='9:57,5',t='thumbnail-v4',ap='29 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8180876328',sha='9d7d93c4260fc4d497f3fca71e45e66d94d657bc3434c4f8ec5d1812450ae96f',
  tags='survival stories,true survival stories,survival,rescue stories,true stories,shackleton,elephant island,douglas mawson,antarctica,denali,mount rainier,yosemite,zion national park,big bend,joshua tree,olympic national park,national parks,top 10,top10flipbook',cat='Onderwijs'),
 myths=dict(z='2-myths-v2',s='S-596',ver=9,v='video-v9',es='10:59',t='thumbnail-v1',ap='28 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8165221221',sha='e2dfedd0db0b1be409882aae15c1bf68f60313a0c60a5531a92f96dc30f6409a',
  tags='myths,hoaxes,conspiracy theories explained,famous hoaxes,moon landing,area 51,loch ness monster,bermuda triangle,face on mars,piltdown man,cardiff giant,great moon hoax,donation of constantine,fact check,history,science,top 10,top10flipbook',cat='Onderwijs'),
 post=dict(z='3-post-office-v2',s='S-599',ver=6,v='video-v6',es='10:35',t='thumbnail-v1',ap='29 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8183197494',sha='caec4631050333b27188f16c4f5346f31c0a289297be2da49c2fede9ce5743d6',
  tags='post office history,postal inspectors,postal inspection service,true stories,mail fraud,rondout train robbery,callahan gang,black hand gang,smart corpse,strange cases,detective stories,american history,history,top 10,top10flipbook',cat='Onderwijs'),
 patents=dict(z='4-patents-v2',s='S-600',ver=6,v='video-v6',es='10:01',t='thumbnail-v1',ap='29 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8183685664',sha='b722be8b6ea8dd9a6d4f6b2d6bdc89df135e7ab4051953fc3eef8065b731ea4c',
  tags='strange patents,weird patents,weird inventions,real patents,crazy inventions,inventions,guess the invention,square wheel tricycle,patent history,funny inventions,strange inventions,design,technology,top 10,top10flipbook',cat='Wetenschap en technologie'),
 history=dict(z='5-history-v2',s='S-606',ver=3,v='video-v3',es='10:49',t='thumbnail-v2',ap='29 december 2026',ok='https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8185615895',sha='0d9cc526e2a0725c81acc06d25d79e3bfbd68f08ceb0e52c50c5f6aaeea52f6f',
  tags='historical events,strange history,history facts,true stories,great emu war,boston molasses flood,pig war,mona lisa theft,year without a summer,carrington event,skylab,frost fair,mammoth cheese,weird history,history,top 10,top10flipbook',cat='Onderwijs'))
FLASH='This video contains quick flashes and fast cuts. If you are sensitive to flashing images, please avoid watching.'
# the only other changes to approved descriptions: two photo lines of S-596, asked by Lui (S-613 T2), shown to the owner
CREDIT=dict(myths=[('#5 Doc Searls, CC BY 2.0:','#5 Doc Searls, CC BY 2.0 (already colour-corrected on Wikimedia Commons in 2017 by Ralf Roletschek):'),('#3 Bain News Service, public domain:','#3 Bain News Service / Library of Congress, no known restrictions:')])
sec=lambda s:sum(int(x)*60**i for i,x in enumerate(reversed(s.split(':'))))
EXTRA=dict(
 myths='''- De foto van Groom Lake (nummer 5) had op Wikimedia Commons al een kleurcorrectie van Ralf Roletschek. Dat hebben wij niet gedaan.
- Bij de foto van de Cardiff Giant (nummer 3) kent de Library of Congress geen beperkingen. Dat is geen garantie voor elk land.
''',
 post='''- Bij de afbeelding van Denver (nummer 8) kent de Library of Congress geen beperkingen. Dat is geen garantie voor elk land.
''',
 patents='''- Bij de afbeelding van het schip (nummer 5) kent de Library of Congress geen beperkingen. Dat is geen garantie voor elk land.
- De video zegt niet of een patent nu nog geldt. Hij laat eigen, eenvoudige tekeningen van de uitvindingen zien.
''',
 history='''- Van de kaasfoto (nummer 10) en de foto van de lege plek in het Louvre (nummer 4) is de maker onbekend.
- Bij de foto van de melasseramp (nummer 3) kent de Boston Public Library geen beperkingen. Dat is geen garantie voor elk land.
''')
def one(k,c):
    d=SRC/k;vid=(d/f"{c['v']}.mp4").read_bytes();sha=hashlib.sha256(vid).hexdigest();assert sha==c['sha'],k
    md=(d/'description.md').read_text();title=re.search(r'## Title\s+(.+)',md)[1].strip();body=md.split('## Description')[1].split('## Files')[0].replace('```text','').replace('```','').strip()
    approved=body
    for x,y in CREDIT.get(k,[]):assert body.count(x)==1;body=body.replace(x,y)
    changed=body;a,b=body.split('\n\nCHAPTERS\n');body=f'{a}\n\n{FLASH}\n\nCHAPTERS\n{b}';assert body.replace(FLASH+'\n\n','')==changed and (k in CREDIT or changed==approved) and 'computer-made' in body
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(d/f"{c['v']}.mp4")]))
    ch=[(sec(a),b) for a,b in re.findall(r'^(\d+:\d\d(?::\d\d)?) (.+)$',body,re.M)];T=[a for a,_ in ch]+[dur]
    assert T[0]==0 and len(ch)>=3 and all(b-a>=10 for a,b in zip(T,T[1:])),(k,T)
    assert len(title)<=100 and len(body)<=5000 and len(c['tags'])<=480 and not re.search('[<>]',title+body),(k,len(title),len(body),len(c['tags']))
    thumb=(d/f"{c['t']}.jpg").read_bytes();assert len(thumb)<2_000_000
    srt=(d/f"{c['v']}.srt").read_text('utf-8-sig');n=len(re.findall(r'-->',srt));last=re.findall(r'--> (\d+):(\d+):(\d+)',srt)[-1];assert int(last[0])*3600+int(last[1])*60+int(last[2])<=dur
    print(k,title,'| title',len(title),'| description',len(body),'| tags',len(c['tags']),'| chapters',len(ch),'| subtitles',n,'|',round(dur,1),'s')
    cred=(d/'credits.md').read_text().split('redits\n',1)[1].strip()
    extra=EXTRA.get(k,'')
    mm=f'{int(dur//60)} minuten en {int(dur%60)} seconden'
    rights=f"""RECHTEN EN BRONNEN
{title}

VIDEO
Story {c['s']}, versie {c['ver']}. Goedgekeurd op {c['ap']}: {c['ok']}
Dit is precies het goedgekeurde bestand. Er is niets aan veranderd.
SHA-256: {sha}

TEKENINGEN
Gemaakt met eigen programma's voor deze video. Geen videogenerator gebruikt.

MUZIEK EN GELUIDEN
Gemaakt met eigen programma's. Geen opnames of samples van anderen, volgens de maker van de video.

STEM
Computerstem: Kokoro 82M v1.0, stem am_michael.
Licentie van het model: Apache 2.0 (https://huggingface.co/hexgrad/Kokoro-82M).
Dit is een standaardstem uit dat model. Wij hebben zelf geen stem van een persoon opgenomen of nagemaakt.

LETTERTYPE
Barlow Condensed, SIL Open Font License.

FOTO'S EN OUDE AFBEELDINGEN
De makers en licenties staan ook in beschrijving.txt. Laat ze daar staan: bij foto's met een CC BY-licentie is naamsvermelding verplicht.
Bij foto's met CC BY-SA geldt voor de bijgesneden foto dezelfde licentie als voor het origineel.
De foto's zijn bijgesneden en kleiner gemaakt. Ze houden hun eigen licentie, ook als je de video met de standaardlicentie van YouTube plaatst.
CC0: de maker heeft zelf afstand gedaan van de rechten, voor zover de wet dat toelaat.
"Public domain": zo staat het op de bronpagina. Dat is geen garantie voor elk land.
"No known restrictions": het archief kent geen beperkingen. Dat is iets anders dan CC0 en ook geen garantie.

BRONNEN VAN DE FEITEN
Die staan in beschrijving.txt onder SOURCES.

WAT NIET ZEKER IS
{extra}- Lui heeft op 29 december 2026 een deel van de fotopagina's opnieuw geopend. Die klopten. Niet alle pagina's zijn die dag opnieuw bekeken.
- Dit is een overzicht van wat bij het maken is vastgelegd. Het is geen juridisch advies.
- YouTube kan toch automatisch een claim op muziek of beeld zetten. Gebruik dan dit bestand om te laten zien waar alles vandaan komt.

OORSPRONKELIJKE FOTOLIJST (Engels)
Zo is de lijst vastgelegd toen de video werd gemaakt. Zinnen als "may be used for free" zijn onze samenvatting van toen, geen juridische garantie. De licentie per foto telt.

{cred}
"""
    warn=f'<div class="w"><b>Let op: deze video bevat snelle flitsen en wisselingen van beeld.</b> Ook het logo aan het begin flitst. Ben je hier gevoelig voor? <b>Bekijk de video dan niet zelf</b>, ook niet het voorbeeld in YouTube. Vraag iemand die er niet gevoelig voor is om alles te controleren. In onze eigen meting waren het er op de drukste plekken drie in één seconde. Dat is geen garantie en geen veiligheidskeurmerk. Laat deze zin in de beschrijving staan:<p lang="en"><i>{html.escape(FLASH)}</i></p></div>'
    wguide='<li>Staat de zin over flitsen nog in de beschrijving?</li>'
    note='<li>Kun je geen halve seconde kiezen? Begin dan op 9:57. Het eindscherm moet minstens 5 seconden duren.</li>' if k=='survival' else ''
    voice='De beschrijving vermeldt al dat de stem door een computer is gemaakt.'
    box=lambda i,l,t:f'<h3>{l}</h3><textarea id="{i}" lang="en" readonly rows="{min(14,max(2,t.count(chr(10))+1+len(t)//90))}">{html.escape(t)}</textarea><button onclick="k(\'{i}\',this)">Kopieer</button>'
    guide=f"""<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Uploaden: {html.escape(title)}</title>
<style>body{{font:17px/1.55 system-ui,sans-serif;max-width:46rem;margin:0 auto;padding:1.2rem;color:#14213d;background:#fff}}h1{{font-size:1.6rem;line-height:1.25}}h2{{margin-top:2.2rem;border-top:2px solid #dde3ee;padding-top:1.2rem;font-size:1.25rem}}h3{{margin-bottom:.3rem;font-size:1rem}}textarea{{width:100%;box-sizing:border-box;font:15px/1.45 ui-monospace,monospace;padding:.6rem;border:1px solid #8a97b1;border-radius:6px;color:inherit;background:#f6f8fc}}button{{font:inherit;padding:.45rem 1rem;margin:.3rem 0;border:0;border-radius:6px;background:#1d4f91;color:#fff;cursor:pointer}}li{{margin:.4rem 0}}.w{{background:#fff3cd;border-left:6px solid #b7791f;padding:.8rem 1rem;margin:1rem 0}}.j{{background:#e8f1fd;border-left:6px solid #1d4f91;padding:.8rem 1rem;margin:1rem 0}}img{{max-width:100%;border-radius:8px}}code{{background:#eef1f7;padding:.1rem .3rem;border-radius:4px;overflow-wrap:anywhere}}</style></head><body>
<h1>Zo zet je deze video op YouTube</h1><p><b lang="en">{html.escape(title)}</b><br>{mm} · story {c['s']}, versie {c['ver']} · door jou goedgekeurd op {c['ap']}</p><img src="thumbnail.jpg" alt="Thumbnail van de video">
{warn}
<p>Pak de ZIP eerst helemaal uit. Doe dit het liefst op een computer. De namen van knoppen in YouTube kunnen iets anders zijn dan hier.</p>
<h2>1. Video kiezen</h2><ol><li>Ga naar <b>studio.youtube.com</b> en log in op je kanaal.</li><li>Klik op <b>Maken</b> en dan op <b>Video's uploaden</b>.</li><li>Kies <code>video.mp4</code>.</li></ol>
<h2>2. Titel, beschrijving en thumbnail</h2>{box('t','Titel',title)}{box('b','Beschrijving, met hoofdstukken, fotomakers en bronnen',body)}<ul><li>Laat de makers van de foto's en de bronnen staan. Bij foto's met een CC BY-licentie is naamsvermelding verplicht.</li><li>YouTube maakt meestal vanzelf hoofdstukken van de tijden in de beschrijving.</li><li>{voice}</li><li>Kies bij <b>Thumbnail</b> het bestand <code>thumbnail.jpg</code>. Lukt dat niet, dan moet je waarschijnlijk eerst je kanaal met je telefoonnummer verifiëren.</li></ul>
<h2>3. Publiek</h2><div class="j"><b>Jouw keuze.</b> Advies: <b>Nee, deze video is niet gemaakt voor kinderen</b>. De video is bedoeld voor iedereen en niet speciaal voor kinderen. Dat hij getekend is, maakt het nog geen kindervideo. Is de video ook speciaal voor kinderen bedoeld, kies dan Ja. Jij bent als maker verantwoordelijk voor een eerlijk antwoord. <a href="https://support.google.com/youtube/answer/9528076">Uitleg van YouTube</a></div><p>Een leeftijdsgrens van 18 jaar is voor deze video niet nodig.</p>
<h2>4. Meer opties</h2><p>Klik op <b>Meer tonen</b>.</p><div class="j"><b>Jouw keuze: gewijzigde of met AI gemaakte content.</b> Advies: <b>Ja</b>. De tekeningen zijn duidelijk niet echt, en daarvoor hoef je dit meestal niet te melden. Maar de stem is door een computer gemaakt en klinkt als een mens. YouTube zegt niet duidelijk dat zo’n stem een uitzondering is. Met Ja ben je open naar je kijkers. Volgens YouTube zorgt deze melding op zichzelf niet voor minder kijkers of inkomsten. Lees de vraag op je scherm en kies zelf. <a href="https://support.google.com/youtube/answer/14328491">Uitleg van YouTube</a></div>{box('g','Tags',c['tags'])}<ul><li><b>Taal van de video:</b> Engels.</li><li><b>Taal van titel en beschrijving:</b> Engels.</li><li><b>Licentie:</b> Standaard YouTube-licentie.</li><li><b>Categorie:</b> {c['cat']}. Dit is een advies.</li><li><b>Reacties:</b> aan, want de video vraagt kijkers om te reageren. Laat YouTube mogelijk ongepaste reacties eerst vasthouden.</li></ul>
<h2>5. Ondertitels</h2><ol><li>Klik bij <b>Ondertitels</b> op <b>Toevoegen</b>. Zie je dat niet, sla de video dan eerst op en open links het menu <b>Ondertitels</b>.</li><li>Kies <b>Engels</b> en dan <b>Bestand uploaden</b>.</li><li>Kies <b>Met tijdcodes</b> en neem <code>ondertitels-engels.srt</code>.</li><li>Klik op <b>Publiceren</b> of <b>Gereed</b>. Hiermee zet je alleen de ondertitels klaar.</li></ol>
<h2>6. Eindscherm</h2><p>De vakken aan het einde van de video zijn getekend. Kijkers kunnen er niet op klikken. De echte knoppen zet je er zelf op, precies op de lege plekken:</p><img src="eindscherm-voorbeeld.png" alt="Eindscherm met twee vakken voor video's onderin en een ronde plek voor de abonneerknop rechtsboven"><p>De groene vlakken laten zien waar de knoppen komen. Ze staan niet in de video.</p><ol><li>Klik bij <b>Eindscherm toevoegen</b> op <b>Toevoegen</b>.</li><li>Voeg twee keer een <b>Video</b> toe. Zet er één links onderin en één rechts onderin, zo klein als kan.</li><li>Voeg <b>Abonneren</b> toe en zet die op de ronde plek rechtsboven.</li><li>Laat alle drie beginnen op <b>{c['es']}</b> en doorlopen tot het <b>echte einde</b> van de video.</li><li>Bekijk het voorbeeld met de ondertitels aan. Passen de knoppen in de vakken en staan ze niet over de tekst? Controleer ook of je de goede video's hebt gekozen. Sla het dan op.</li>{note}</ol><p><b>Let op:</b> we hebben de maten zo goed mogelijk gemeten, maar nog niet met echte videoknoppen in jouw YouTube Studio getest. Past het niet? Sla het eindscherm dan niet op en stuur een schermafbeelding. Je mag het eindscherm ook later toevoegen.</p>
<h2>7. Controle van YouTube</h2><p>Wacht tot YouTube klaar is met de controle op auteursrecht. Komt er een melding? Publiceer dan nog niet, en kijk in <code>rechten-en-bronnen.txt</code> waar alles vandaan komt. Geen melding is geen garantie dat er later niets komt.</p><p>Verdien je geld met je kanaal? Dan vraagt YouTube ook of de video geschikt is voor advertenties. Die vragen beantwoord je zelf.</p>
<h2>8. Zichtbaarheid</h2><p>Kies eerst <b>Privé</b>. Dan kan alleen jij de video zien, en kun je alles rustig nakijken.</p><ul><li><b>Verborgen:</b> alleen mensen met de link kunnen kijken.</li><li><b>Openbaar:</b> iedereen kan hem zien.</li><li><b>Plannen:</b> je kiest een dag en tijd waarop hij openbaar wordt.</li></ul>
<h2>9. Laatste controle</h2><p>Bekijk de privévideo een keer op je telefoon en op een groot scherm. Ben je gevoelig voor flitsen? Laat dit dan iemand anders doen.</p><ul><li>Hoor je de stem en de muziek goed? Claude en Lui kunnen niet luisteren, dus dit kan alleen een mens beoordelen.</li><li>Lopen de ondertitels gelijk met de stem?</li><li>Werken de hoofdstukken als je op de tijden klikt?</li><li>Klopt de thumbnail, en kun je hem ook klein goed lezen?</li>{wguide}<li>Is de kwaliteit 1080p? Na het uploaden kan dat even duren.</li></ul><p><b>Alles goed?</b> Zet de zichtbaarheid dan op <b>Openbaar</b> of plan een dag.</p>
<script>function k(i,b){{var e=document.getElementById(i);e.focus();e.select();e.setSelectionRange(0,99999);var d=function(){{b.textContent='Gekopieerd';setTimeout(function(){{b.textContent='Kopieer'}},1500)}};if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(e.value).then(d,function(){{document.execCommand('copy');d()}});else{{document.execCommand('copy');d()}}}}</script></body></html>"""
    F={'LEES-EERST-uploadhandleiding.html':guide.encode(),'video.mp4':vid,'thumbnail.jpg':thumb,'eindscherm-voorbeeld.png':(SRC/'end-screen.png').read_bytes(),'ondertitels-engels.srt':(d/f"{c['v']}.srt").read_bytes(),'titel.txt':title.encode(),'beschrijving.txt':body.encode(),'tags.txt':c['tags'].encode(),'rechten-en-bronnen.txt':rights.encode()}
    F['inhoud-en-controle.txt']=(f"{title}\nStory {c['s']}, versie {c['ver']}: het goedgekeurde videobestand, niet veranderd\nGoedgekeurd op {c['ap']}: {c['ok']}\nPakket versie 2. Nieuw in de beschrijving: {'de zin over flitsen, en de fotoregels van nummer 5 en 3' if k in CREDIT else 'alleen de zin over flitsen'}.\n\nSHA-256 van elk bestand (om te controleren dat het klopt):\n"+''.join(f'{hashlib.sha256(b).hexdigest()}  {n}\n' for n,b in F.items())).encode()
    p=OUT/f"{c['z']}.zip"
    with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,b in F.items():
            i=zipfile.ZipInfo(n,(2026,12,29,12,0,0));i.external_attr=0o644<<16;i.compress_type=zipfile.ZIP_STORED if n.endswith(('.mp4','.jpg','.png')) else zipfile.ZIP_DEFLATED;z.writestr(i,b)
    s=p.stat().st_size;assert s<104_857_600,s
    return p.name,s,hashlib.sha256(p.read_bytes()).hexdigest()
R=[one(k,c) for k,c in V.items()]
(OUT/'checksums.txt').write_text(''.join(f'{h}  {n}\n' for n,s,h in R));[print(n,s,h) for n,s,h in R]
