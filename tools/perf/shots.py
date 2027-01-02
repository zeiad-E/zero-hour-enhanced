"""shots.py <out> <columns> <picture>...: game pictures from still.py on one sheet, without the window frame and the interface"""
import sys; from PIL import Image
o,c,*f=sys.argv[1:]; c=int(c); im=[Image.open(x).convert('RGB').crop((240,48,1288,540)) for x in f]; w,h=im[0].size; s=Image.new('RGB',(w*c,h*((len(im)+c-1)//c)))
for i,x in enumerate(im): s.paste(x,(i%c*w,i//c*h))
s.save(o,quality=90)
