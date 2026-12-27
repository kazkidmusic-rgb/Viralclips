from PIL import Image
im=Image.open('../us/thumb.png').convert('RGB');im.save('../us/o/thumbnail-after.jpg',quality=93)
b=Image.open('../sp/out/thumbnail-v1.jpg').convert('RGB');b.save('../us/o/thumbnail-before.jpg',quality=93)
S=Image.new('RGB',(1300,860),'white');S.paste(b.resize((640,360)),(0,0));S.paste(im.resize((640,360)),(660,0));S.paste(b.resize((168,94),1),(0,380));S.paste(im.resize((168,94),1),(660,380))
S.paste(Image.open('../us/b.png').convert('RGB').resize((640,360)),(0,490));S.paste(Image.open('../us/a.png').convert('RGB').resize((640,360)),(660,490));S.save('../us/o/compare.jpg',quality=92)
