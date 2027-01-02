import json
q=json.load(open('out/t.json'));s=lambda i,o=.2:round(q[i]['start']-o,3)
end=round(q[-1]['end']+1.3,3);dur=round(end+2.7,2)
cuts=[('open',0)]+[(n,s(i+1)) for i,n in enumerate('strange really stories sky docs spy high ground half secrets aliens none'.split())]+[('end',end)]
sp=["For decades,|people believed|the US government|was hiding aliens|in the Nevada desert.","And the|strangest part?","The government|really was|hiding something there.","Area 51 became the center|of countless stories|about crashed UFOs,|alien bodies,|and secret|underground laboratories.","People reported|mysterious objects|flying across the sky.","But in 2013,|declassified CIA documents|revealed what the site|had been used for.","Secret spy aircraft.","During the 1950s and 60s,|experimental planes|flew at altitudes|that ordinary aircraft|rarely reached.","People on the ground|saw unusual lights|and couldn't|explain them.","According to the CIA,|these flights accounted for|more than half|of UFO reports|during that period.","The secrets|were real.","The aliens?","There's no verified|public evidence|of them."]
exec(open('src/chunks.py').read())
