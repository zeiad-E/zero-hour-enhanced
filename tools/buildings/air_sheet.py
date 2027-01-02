"""One picture for each airfield design (front right large; game camera and back below) and all three next to the original. air_sheet.py <out folder>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../perf/work/air/'; F=ImageFont.truetype('arialbd.ttf',34); o=sys.argv[1]
def pic(f,w,h,t=''):
    p=Image.open(W+f).convert('RGB').resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(p)
    if t: d.rectangle((0,0,d.textlength(t,F)+32,54),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F)
    return p
for n,k in (('a',6),('b',8),('c',8)):
    S=Image.new('RGB',(1400,880+10+436),(20,20,20)); S.paste(pic(n+'_hero.jpg',1400,880,f'{n.upper()} - {k} jets'),(0,0)); [S.paste(pic(f'{n}_{v}_d.jpg',695,436),(705*i,890)) for i,v in enumerate(('game','back'))]; S.save(f'{o}/19-us-airfield-{n}.jpg',quality=90)
S=Image.new('RGB',(2010,1266),(20,20,20)); [S.paste(pic(f+'_hero.jpg',1000,628,t),(1010*(i%2),638*(i//2))) for i,(f,t) in enumerate((('orig','Original - 4 jets'),('a','A - 6 jets'),('b','B - 8 jets'),('c','C - 8 jets')))]; S.save(o+'/19-us-airfield-compare.jpg',quality=90)
