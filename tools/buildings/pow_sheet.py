"""The three power plants next to the original, about the same scale. pow_sheet.py <out folder>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../perf/work/pow/'; F=ImageFont.truetype('arialbd.ttf',34); o=sys.argv[1]
def pic(f,w,h,t=''):
    p=Image.open(W+f).convert('RGB').resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(p)
    if t: d.rectangle((0,0,d.textlength(t,F)+32,54),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F)
    return p
T=dict(a='A  Steam',b='B  Electricity',c='C  Reactor')
S=Image.new('RGB',(2010,1386),(20,20,20)); [S.paste(pic(f,1000,686,t),(1010*(i%2),700*(i//2))) for i,(f,t) in enumerate([('orig_hero.jpg','Original')]+[(k+'_hero.jpg',t) for k,t in T.items()])]; S.save(o+'/23-us-power-compare.jpg',quality=90)
