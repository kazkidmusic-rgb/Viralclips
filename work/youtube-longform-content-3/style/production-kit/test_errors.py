"""each planted mistake has to stop the program"""
import json,os,shutil,subprocess,card,copy
D=json.load(open('photos/cards.json'));V=D['video'];ok=0
def t(name,f):
    global ok;d=copy.deepcopy(D);f(d);json.dump(d,open('/tmp/c.json','w'))
    try:card.check(V,'/tmp/c.json');print('NOT CAUGHT',name)
    except SystemExit as e:ok+=1;print('caught:',name,'->',str(e).split('\n')[1])
card.check(V);print('good file passes')
t('card 7 missing',lambda d:d['cards'].pop('7'))
t('no photo maker',lambda d:d['cards']['3'].update(maker=''))
t('no licence',lambda d:d['cards']['3'].pop('licence'))
t('photo file does not exist',lambda d:d['cards']['5'].update(photo='nope.jpg'))
t('photo changed after checking',lambda d:d['cards']['5'].update(sha256='0'*64))
t('same photo twice',lambda d:d['cards']['5'].update({k:d['cards']['6'][k] for k in('photo','sha256')}))
t('cards of another video',lambda d:d.update(video='other-video'))
t('crop not complete',lambda d:d['cards']['2'].update(crop={'cx':.5}))
t('photo outside the folder',lambda d:d['cards']['2'].update(photo='../other/card2.jpg'))
t('crop value not possible',lambda d:d['cards']['2']['crop'].update(cx=1.4))
t('card number 11',lambda d:d['cards'].update({'11':d['cards']['2']}))
print(ok,'of 11');assert ok==11,'a planted mistake was not caught'
