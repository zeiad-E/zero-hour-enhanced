"""Side by side, same camera and scale: the original Chinese barracks and the walled camp. china_barracks_sheet.py <out.jpg>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../perf/work/chbar/'; F=ImageFont.truetype('arialbd.ttf',30); w,h=1000,628; S=Image.new('RGB',(2*w+12,2*h+12),(20,20,20))
for i,(f,t) in enumerate((('orig_hero.jpg','Original (front)'),('hero.jpg','New design (front)'),('orig_back.jpg','Original (back)'),('back.jpg','New design (back)'))):
    p=Image.open(W+f).convert('RGB').resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+32,48),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F); S.paste(p,((i%2)*(w+12),(i//2)*(h+12)))
S.save(sys.argv[1],quality=90)
