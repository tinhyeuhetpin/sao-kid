from PIL import Image
for w in [390,1366]:
 x,y=(238,1030) if w==390 else (510,500)
 sheet=Image.new('RGB',(4*x,2*y),'#ddd')
 for i,n in enumerate(['home','B01','B08','B12','map','lab','teacher','parents']):
  im=Image.open(f'../Anh/{w}-{n}.png')
  im=im.resize((x,round(im.height*x/im.width)))
  sheet.paste(im.crop((0,0,x,min(y,im.height))),(i%4*x,i//4*y))
 sheet.save(f'../sheet{w}.png')
for w,h in [(390,844),(1366,768)]:
 old=Image.open(f'ui{w}.png')
 old.save(f'../Anh/{w}-truoc.png')
 new=Image.open(f'../Anh/{w}-home.png')
 compare=Image.new('RGB',(w*2+16,h),'#123460')
 compare.paste(old,(0,0))
 compare.paste(new.crop((0,0,w,h)),(w+16,0))
 compare.save(f'../Anh/{w}-truoc-sau.png')
