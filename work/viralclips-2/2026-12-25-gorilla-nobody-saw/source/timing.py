import json
q=json.load(open('out/t.json'));s=lambda i,o=.2:round(q[i]['start']-o,3)
end=round(q[-1]['end']+1.3,3);dur=round(end+2.7,2)
cuts=[('open',0)]+[(n,s(i+1)) for i,n in enumerate('brain screen task count bizarre walk stop pound away never staring term beam unset look without'.split())]+[('end',end)]
sp=["What if something|terrifying happened|right in front of you,","and your brain|simply didn't|notice it?","In a famous|psychology experiment,|participants watched people|passing basketballs.","Their task was simple.","Count how many times|the players in white|passed the ball.","But halfway|through the video,|something bizarre|happened.","A person wearing|a gorilla suit|walked into the scene.","The gorilla stopped.","Pounded its chest.","And walked away.","Yet many participants|never noticed it.","They were staring|at the screen|the entire time.","This phenomenon|is called|inattentional blindness.","When your attention|is focused on one task,|you can miss something|surprisingly obvious.","And that's|the unsettling part.","You can be|looking directly|at something,","without consciously|noticing it|at all."]
exec(open('src/chunks.py').read())
