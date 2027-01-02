"""One picture for each factory design (front left large, front right and the line below) and all three next to the original. china_factory_sheet.py <out folder>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../perf/work/chwf/'; F=ImageFont.truetype('arialbd.ttf',34); o=sys.argv[1]
def pic(f,w,h,t=''):
    p=Image.open(W+f).convert('RGB').resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(p)
    if t: d.rectangle((0,0,d.textlength(t,F)+32,54),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F)
    return p
for n in 'abc':
    S=Image.new('RGB',(1400,880+10+436),(20,20,20)); S.paste(pic(n+'_hero.jpg',1400,880,n.upper()),(0,0)); [S.paste(pic(f'{n}_{v}.jpg',695,436),(705*i,890)) for i,v in enumerate(('right','line_'+n))]; S.save(f'{o}/17-china-warfactory-{n}.jpg',quality=90)
S=Image.new('RGB',(2010,1266),(20,20,20)); [S.paste(pic(f,1000,628,t),(1010*(i%2),638*(i//2))) for i,(f,t) in enumerate((('orig_hero.jpg','Original'),('a_hero.jpg','A'),('b_hero.jpg','B'),('c_hero.jpg','C')))]; S.save(o+'/17-china-warfactory-compare.jpg',quality=90)
