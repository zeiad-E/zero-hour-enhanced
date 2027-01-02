"""The airfield (front right large; game camera, offices, runway and back below), next to the original and next to the command center. air_sheet.py <out folder>"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../perf/work/air/'; F=ImageFont.truetype('arialbd.ttf',34); o=sys.argv[1]
def pic(f,w,h,t=''):
    p=Image.open(W+f).convert('RGB').resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(p)
    if t: d.rectangle((0,0,d.textlength(t,F)+32,54),fill=(20,20,20)); d.text((16,8),t,(240,236,225),F)
    return p
S=Image.new('RGB',(1400,880+2*446),(20,20,20)); S.paste(pic('a_hero.jpg',1400,880,'Day'),(0,0)); [S.paste(pic(f,695,436),(705*(i%2),890+446*(i//2))) for i,f in enumerate(('a_game.jpg','a_back_d.jpg','a_game_night_d.jpg','a_runway_night_d.jpg'))]; S.save(o+'/20-us-airfield-a.jpg',quality=90); pic('a_hero_night.jpg',1400,880,'Night').save(o+'/20-us-airfield-night.jpg',quality=90)
S=Image.new('RGB',(1400,1770),(20,20,20)); S.paste(pic('orig_hero.jpg',1400,880,'Original - 4 jets'),(0,0)); S.paste(pic('a_hero.jpg',1400,880,'New - 8 jets'),(0,890)); S.save(o+'/20-us-airfield-compare.jpg',quality=90)
pic('family_hero.jpg',1400,880).save(o+'/20-us-airfield-with-command.jpg',quality=90)
