import sys
from PIL import Image
out=sys.argv[1]; fs=sys.argv[2:]; w,h=720,420
c=Image.new('RGB',(w*2,h*((len(fs)+1)//2)))
for i,f in enumerate(fs): c.paste(Image.open(f).convert('RGB').resize((w,h)),((i%2)*w,(i//2)*h))
c.save(out,quality=88)
