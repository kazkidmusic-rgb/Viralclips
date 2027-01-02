import sys,card,skia
mode=sys.argv[4];sys.argv[4]='.35' if len(sys.argv)<6 else sys.argv[5]
src=open('card.py').read()
if mode in('digit','both'):src=src.replace('k=back((t-.15)/.35)','k=1.')
if mode in('photo','both'):src=src.replace('e=sm((t-.2)/.4)','e=1.')
if mode=='late':src=src.replace('e=sm((t-.2)/.4)','e=sm((t-.65)/.6)').replace('k=back((t-.15)/.35)','k=1.')
exec(compile(src,'card.py','exec'),vars(card))
exec(open('ftest.py').read())
