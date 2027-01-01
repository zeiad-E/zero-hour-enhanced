"""pair.py <out> <old.png> <new.png> [<old> <new>...]: old left, new right, the map part of the window only"""
import sys; from PIL import Image
L=[Image.open(f).convert('RGB').crop((8,55,1288,535)) for f in sys.argv[2:]]; R=Image.new('RGB',(2564,484*(len(L)//2)))
for i,p in enumerate(L): R.paste(p,(1284*(i%2),484*(i//2)))
R.save(sys.argv[1])
