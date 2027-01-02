"""Side by side: the original next to design A and its next step A2, front pictures from the same camera, so the sizes can be compared. gla_sheet.py <out.jpg>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/gla/'; F=ImageFont.truetype('arialbd.ttf',30); w,h=1000,620; S=Image.new('RGB',(2*w+12,2*h+12),(20,20,20))
for i,(f,t) in enumerate((('orig_s','Original'),('a_game_s','A  First version'),('a2_game_s','A2  Approved, front'),('a2_back_s','A2  Approved, back'))):
    p=Image.open(W+f+'.jpg').convert('RGB'); x,y=(p.width-w)//2,(p.height-h)//2; p=p.crop((x,y,x+w,y+h)); d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+32,48),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F); S.paste(p,((i%2)*(w+12),(i//2)*(h+12)))
S.save(sys.argv[1],quality=90)
