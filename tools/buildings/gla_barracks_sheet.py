"""Side by side: the original GLA barracks next to the new camp, all at the same scale. gla_barracks_sheet.py <out.jpg>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/glab/'; F=ImageFont.truetype('arialbd.ttf',30); w,h=1000,620; S=Image.new('RGB',(2*w+12,2*h+12),(20,20,20))
for i,(f,t) in enumerate((('orig_s','Original'),('game_s','New, front'),('left_s','New, left'),('back','New, back'))):
    p=Image.open(W+f+'.jpg').convert('RGB'); k=max(w/p.width,h/p.height); k=k if p.width>1100 else 1; p=p.resize((round(p.width*k),round(p.height*k)),Image.LANCZOS); x,y=(p.width-w)//2,p.height-h; p=p.crop((x,y,x+w,y+h)); d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+32,48),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F); S.paste(p,((i%2)*(w+12),(i//2)*(h+12)))
S.save(sys.argv[1],quality=90)
