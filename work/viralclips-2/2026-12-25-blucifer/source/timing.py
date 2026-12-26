import json
q=json.load(open('out/t.json'));s=lambda i,o=.2:round(q[i]['start']-o,3)
hit=round(q[-1]['end']+1.15,3);end=round(hit+1.25,3);dur=round(end+2.7,2)
cuts=[('open',0)]+[(n,s(i+1)) for i,n in enumerate('exists called behind theory then tall artist accident died installed cursed midnight'.split())]+[('end',end)]
open('src/hit.js','w').write('const HIT=%s;\n'%hit);open('out/hit.txt','w').write(str(hit))
sp=["Imagine arriving|at an airport|and being greeted|by a giant blue horse|with glowing red eyes.","At Denver|International Airport,|this statue|actually exists.","Locals call it|Blucifer.","But the story|behind it|is even stranger.","Conspiracy theorists believe|the airport hides|secret underground facilities|and messages about|a mysterious|new world order.","And then|there's the horse.","Standing 32 feet tall,|it looks like something|straight out of|a nightmare.","But the most|disturbing detail|involves the artist|who created it.","In 2006,|while he was working|on the sculpture,|a massive piece|broke loose|and severed an artery|in his leg.","He died|from his injuries.","The sculpture|was eventually completed|and installed|at the airport.","And that's why|some people believe|the horse is cursed.","Would you walk past it|alone at midnight?"]
exec(open('src/chunks.py').read())
