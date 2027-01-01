"""Paladin: heavy tank with an active-armour belt, long gun and a laser ball behind the turret against missiles"""
from army import *
CAMO=US; MAIN,SIDE='CHASSIS',9.0; SEE=dict(CHASSIS=['TURRET01'],BARREL01=['TURRET01'],TURRET01=['LASER'])
def build():
    H,T,B,L=(Part() for _ in range(4)); C1,C2,C3=Part(),Part(),Part(); TR={}; c0=-.05; c=-.05; thull(H,-16.3,5.8,15.0,9.3,4.6,7.3,5.8,c0,tail=.3,plates=6)
    for k in (1,-1):
        y=lambda v:c0+k*v; gear(H,[(-10.3+3.1*i,1.72,1.5) for i in range(7)],[(-12.4,3.3,1.3),(12.6,3.3,1.3)],6.0,8.8,k,f'TREADS{"R" if k>0 else "L"}01',TR,c0,n=12)
        for i,(a,b) in enumerate(((-15.6,-5.6),(-5.4,4.4),(4.6,13.4))): skirt(H,a,b,1.9,6.2,10.3,k,f'skirt{i}{"L" if k>0 else "R"}',c0,cut=(1.6 if i==0 else .2,2.0 if i==2 else .2),top=5.2 if i==2 else None,t=.9); panel(H,[(a+.3,y(10.32),3.1),(b-.5,y(10.32),3.1),(b-.5,y(10.32),4.9),(a+.3,y(10.32),4.9)],(0,k,0),4,1,h=.16,bolts=4)
        C3.box((-6.0,y(9.0),7.3),(13.0,1.2,.22),**hc); lamp(H,12.6,y(6.9),5.7,(.7,1.5,.6),lo=False); H.box((-16.4,y(7.4),6.0),(.25,1.8,.9),mat='red',lo=False); num(H,-12.0,y(10.45),4.0,k)
    deck(H,-16.0,-8.4,8.8,7.25,c0); grille(H,-16.25,c0-5.2,c0+5.2,3.6,6.0,12,-1); hatch(H,7.2,c0+2.5,6.75,1.3,.25,lo=False,glass=5)
    o=sym([(8.0,-2.4),(5.0,-6.4),(-6.5,-7.6),(-13.4,-6.0)][::-1]); q=[(x*.9-.5,y*.82) for x,y in o]; o2=[(x+.2,y*1.03) for x,y in o]; T.loft([R(o,7.6,c),R(o2,9.0,c),R(q,11.7,c)]); T.lathe((-1.1,c,7.1),(0,0,1),[(0,6.0),(.7,5.9)],32,mat='dark',lo=False)
    at=lambda i,z,s: ((q if s else o2)[i][0],c+(q if s else o2)[i][1],z)
    for i,n,out in ((0,2,(0,-1,.3)),(1,4,(0,-1,.3)),(2,2,(1,-1,.5)),(4,2,(1,1,.5)),(5,4,(0,1,.3)),(6,2,(0,1,.3))): panel(T,[at(i,9.05,0),at(i+1,9.05,0),at(i+1,11.65,1),at(i,11.65,1)],out,n,2,h=.16,bolts=4)
    for k in (1,-1): smoke(T,[(2.6-1.0*i,c+k*6.6,10.3) for i in range(4)],(.5,k*.8,.5),lo=False); T.box((-4.6,c+k*7.6,9.2),(5.2,.8,1.6)); rivets(T,(-6.8,c+k*8.05,9.6),(-2.4,c+k*8.05,9.6),6,(0,k,0))
    slats(T,-12.4,-9.6,c-4.4,c-2.0,11.7,.35); slats(T,-12.4,-9.6,c+2.0,c+4.4,11.7,.35); hatch(T,-3.0,c+3.0,11.6,1.45,.3,glass=6); hatch(T,-2.6,c-3.0,11.6,1.3,.22,lo=False); sight(T,2.0,c-3.4,11.6,(1.6,1.5,1.3),.4); gun(T,-.4,c+.3,13.0); T.box((-.7,c+.3,12.0),(1.4,1.2,1.0),mat='dark'); T.box((3.8,c+3.0,11.5),(2.4,2.0,1.2)); T.box((5.02,c+3.0,11.6),(.08,1.4,.6),mat='glass',lo=False,bevel=.02)
    barrel(B,(6.0,9.7),(31.8,10.9),.62,.05,sleeve=(.34,.47),brake=0); B.box((7.6,.05,9.75),(3.4,3.8,2.5)); panel(B,[(9.35,-1.6,8.65),(9.35,1.7,8.65),(9.35,1.7,10.85),(9.35,-1.6,10.85)],(1,0,0),2,1,h=.12,bolts=4)
    L.lathe((-10.3,.05,11.6),(0,0,1),[(0,1.9),(1.3,1.7)],8,hi=False); L.lathe((-10.3,.05,11.6),(0,0,1),[(0,2.0),(.3,2.0),(.3,1.7),(1.3,1.6)],28,mat='steel',lo=False); [L.box((-10.3,.05+k*1.55,14.2),(1.5,.5,3.2)) for k in (1,-1)]; L.lathe((-10.3,-1.2,14.9),(0,1,0),[(0,.9),(.5,1.6),(2.0,1.6),(2.5,.9)],8,hi=False); L.lathe((-10.3,-1.2,14.9),(0,1,0),[(0,.9),(.25,1.4),(.6,1.65),(1.9,1.65),(2.25,1.4),(2.5,.9)],28,lo=False); L.lathe((-9.0,.05,15.2),(1,0,.25),[(0,1.0),(.5,1.0),(.5,.8),(.3,.8)],24,mat='dark',lo=False); L.lathe((-8.85,.05,15.24),(1,0,.25),[(0,.78),(.2,.7)],20,mat='glass',lo=False)
    C1.box((-6.3,c,11.72),(3.2,8.0,.25),**hc); C2.lathe((27.6,.05,10.71),(1,0,.046),[(0,.84),(2.6,.82)],6,**hc)
    return dict(CHASSIS=H,TURRET01=T,BARREL01=B,LASER=L),dict(HOUSECOLOR01=C1,HOUSECOLOR02=C2,HOUSECOLOR03=C3),TR
