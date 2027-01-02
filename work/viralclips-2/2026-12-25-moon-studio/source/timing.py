import json
q=json.load(open('out/t.json'));s=lambda i,o=.2:round(q[i]['start']-o,3)
end=round(q[-1]['end']+1.5,3);dur=round(end+2.7,2)
cuts=[('open',0)]+[(n,s(i+1)) for i,n in enumerate('tv notice flag stars shadows staged twist hand camera terrain laser photos evidence'.split())]+[('end',end)]
sp=["What if the most famous|moment in human history|was filmed|inside a studio?","In 1969,|millions watched|astronauts walk|on the Moon.","But conspiracy theorists|noticed something strange.","The American flag|appeared to wave.","The sky|had no stars.","And some shadows|seemed to point|in different directions.","Some believed NASA|had secretly staged|the entire mission.","But here's the twist.","The flag moved|because the astronauts|handled it.","The camera settings|were too short to capture|the faint stars.","And uneven terrain|can make shadows|appear to point|in different directions.","Scientists still|bounce lasers off reflectors|left on the Moon|by Apollo astronauts.","The conspiracy|became famous|because of what|the photos didn't show.","But the evidence|tells a very|different story."]
exec(open('src/chunks.py').read())
