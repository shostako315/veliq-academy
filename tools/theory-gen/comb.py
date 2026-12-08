import sys,glob
from PIL import Image
d=sys.argv[1]
for pre in sys.argv[2:]:
  fs=sorted(glob.glob(f'{d}/{pre}-*.png'));ims=[Image.open(f) for f in fs]
  chunks=[[]];h=0
  for i in ims:
    if h+i.height>3200 and chunks[-1]: chunks.append([]);h=0
    chunks[-1].append(i);h+=i.height+10
  for k,ch in enumerate(chunks):
    W=max(i.width for i in ch);H=sum(i.height+10 for i in ch)
    c=Image.new('RGB',(W,H),'white');y=0
    for i in ch:c.paste(i,(0,y));y+=i.height+10
    c.save(f'{d}/ALL-{pre}-{k}.png')
  print(pre,len(chunks))
