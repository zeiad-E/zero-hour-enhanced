"""sheet2.py <us|gla>: pictures of every vehicle, old and new, from inside the game -> docs/look-proposals"""
import sys,subprocess,os; from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); Q=H+'/../../perf/'; side=sys.argv[1]; t='ul' if side=='us' else 'gl'
U=[('Crusader',0,0),('Laser Tank',1,0),('Paladin',2,0),('Tomahawk',3,0),('Microwave',4,0),('Avenger',0,1),('Humvee',1,1),('Ambulance',2,1),('Sentry Drone',3,1),('US Dozer',4,1),('China Dozer',0,2),('China Supply Truck',1,2)]; UY=(-405,-470,-540)
G=[('Scorpion',0,0),('Marauder',1,0),('Quad Cannon',2,0),('Toxin Tractor',3,0),('Rocket Buggy',4,0),('Bomb Truck',5,0),('Scud Launcher',0,1),('Technical',1,1),('Radar Van',2,1),('Battle Bus',3,1),('Combat Cycle',4,1),('Scorpion + rockets',0,2),('Marauder + salvage',2,2),('Quad + salvage',4,2),('Jeep',3,3),('Worker',0,9)]; GY=(-405,-475,-550,-625)
L=[(n,1805+1117+68*i,4163+(UY if side=='us' else GY)[j]) if j<9 else (n,1805+1117+20,4163-440) for n,i,j in (U if side=='us' else G)]
L=[(n,x,y+(52 if n=='Microwave' else 0)) for n,x,y in L]
if '-' not in sys.argv:
    V=[f'{x:.0f},{y-4:.0f},0,{25 if i%2 else 0}' for i,(n,x,y) in enumerate(L)]; V=[V[0]]+V; P=[subprocess.run([sys.executable,Q+'still.py',f'{t}_{v}',f'sh_{t}_{v}',*V]) for v in sys.argv[2:] or ('old','new')]; 0
W,HH=330,230; C=4; R=-(-len(L)//C); S=Image.new('RGB',(C*(2*W+14)+10,R*(HH+34)+44),(24,24,24)); d=ImageDraw.Draw(S); f=ImageFont.truetype('arialbd.ttf',17); g=ImageFont.truetype('arialbd.ttf',20); d.text((12,10),('USA + dozers' if side=='us' else 'GLA')+'   -   left: original, right: new (pictures from inside the game)',font=g,fill=(240,220,120))
for k,(n,x,y) in enumerate(L):
    X=10+k%C*(2*W+14); Y=44+k//C*(HH+34); d.text((X+2,Y),n,font=f,fill='white')
    for q,v in enumerate(('old','new')):
        im=Image.open(f'{Q}work/sh_{t}_{v}_{k+1}.png').convert('RGB'); cx,cy=648,300; S.paste(im.crop((cx-165,cy-115,cx+165,cy+115)),(X+q*(W+2),Y+22))
S.save(H+f'/../../../docs/look-proposals/9-{side}-before-after.png'); print(S.size)
