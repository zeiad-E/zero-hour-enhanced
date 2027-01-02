"""The three arms dealers and the original in one picture, all at the same scale. gla_arms_sheet.py <hero|back> <out.jpg>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/gla/arms/'; F=ImageFont.truetype('arialbd.ttf',30); w,h=1000,628; v=sys.argv[1]; S=Image.new('RGB',(2*w+12,2*h+12),(20,20,20))
for i,(f,t) in enumerate((('orig_hero','Original'),(f'a_{v}','A'),(f'b_{v}','B'),(f'c_{v}','C'))):
    p=Image.open(W+f+'.jpg').convert('RGB').resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(p); d.rectangle((0,0,d.textlength(t,F)+32,48),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F); S.paste(p,((i%2)*(w+12),(i//2)*(h+12)))
S.save(sys.argv[2],quality=90)
