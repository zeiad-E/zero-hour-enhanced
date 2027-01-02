"""The Chinese airfield: one picture with five views, and the original next to the new one. china_airfield_sheet.py <out folder>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../perf/work/chair/'; F=ImageFont.truetype('arialbd.ttf',34); o=sys.argv[1]
def pic(f,w,h,t=''):
    p=Image.open(W+f).convert('RGB').resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(p)
    if t: d.rectangle((0,0,d.textlength(t,F)+32,54),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F)
    return p
S=Image.new('RGB',(1400,880+2*446),(20,20,20)); S.paste(pic('a_hero.jpg',1400,880),(0,0)); [S.paste(pic(f'a_{v}.jpg',695,436),(705*(i%2),890+446*(i//2))) for i,v in enumerate(('game','back','game_night','close'))]; S.save(o+'/21-china-airfield-a.jpg',quality=90)
S=Image.new('RGB',(1400,1770),(20,20,20)); [S.paste(pic(f,1400,880,t),(0,890*i)) for i,(f,t) in enumerate((('orig_hero.jpg','Original'),('a_hero.jpg','New')))]; S.save(o+'/21-china-airfield-compare.jpg',quality=90)
