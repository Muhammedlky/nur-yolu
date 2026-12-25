import sys,glob; from PIL import Image
out=sys.argv[1]; fs=sys.argv[2:]; w,h=460,268;c=Image.new('RGB',(w*4,h*((len(fs)+3)//4)))
for i,f in enumerate(fs): c.paste(Image.open(f).convert('RGB').resize((w,h)),((i%4)*w,(i//4)*h))
c.save(out,quality=85)
