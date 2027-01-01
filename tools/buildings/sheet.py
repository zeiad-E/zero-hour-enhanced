"""Side by side: the original from the game next to the three new designs, same kind of camera. sheet.py <out.jpg>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../perf/work/'; F=ImageFont.truetype('arialbd.ttf',30); w,h=1000,620; S=Image.new('RGB',(2*w+12,2*h+12),(20,20,20))
for i,(f,t) in enumerate(((W+'bp_0.png','Original (in game)'),(W+'hq/a_game.jpg','A  Modernised original'),(W+'hq/b_game.jpg','B  Fortified HQ'),(W+'hq/c_game.jpg','C  Modern forward base'))):
    p=Image.open(f).convert('RGB'); p=p.crop((300,45,1000,479)) if not i else p; k=max(w/p.width,h/p.height); p=p.resize((round(p.width*k),round(p.height*k)),Image.LANCZOS); x,y=(p.width-w)//2,(p.height-h)//2; p=p.crop((x,y,x+w,y+h)); d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+32,48),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F); S.paste(p,((i%2)*(w+12),(i//2)*(h+12)))
S.save(sys.argv[1],quality=90)
