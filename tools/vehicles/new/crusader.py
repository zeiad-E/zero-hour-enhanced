"""Crusader: after the M1A2 SEPv3 and the AbramsX: flat wedge turret, heavy skirts, remote gun, two day/night sights"""
from army import *
CAMO=US; MAIN,SIDE='CHASSIS',8.3; SEE=dict(CHASSIS=['TURRET'],BARREL01=['TURRET'])
def hull(H,C,TR,c0=.05):
    thull(H,-15.0,5.6,13.6,8.7,4.9,7.0,5.5,c0,tail=.3)
    for k in (1,-1):
        y=lambda v:c0+k*v; gear(H,[(-8.3+2.95*i,1.62,1.42) for i in range(7)],[(-10.6,3.2,1.2),(12.2,3.2,1.2)],5.7,8.5,k,f'TREADS{"R" if k>0 else "L"}01',TR,c0,n=12)
        for i,(a,b) in enumerate(((-13.2,-3.4),(-3.2,5.0),(5.2,12.6))): skirt(H,a,b,2.3,5.4,8.95,k,f'skirt{i}{"L" if k>0 else "R"}',c0,cut=(1.0 if i==0 else .2,1.4 if i==2 else .2),top=4.9 if i==2 else None,t=.35)
        panel(H,[(-14.6,y(8.55),5.4),(5.4,y(8.75),5.2),(5.4,y(8.75),6.3),(-14.6,y(8.55),6.3)],(0,k,0),6,1,h=.1,bolts=4); num(H,-11,y(9.02),4.2,k); lamp(H,11.5,y(6.4),5.65,(.6,1.4,.5),lo=False); H.box((-15.1,y(6.9),5.9),(.25,1.6,.8),mat='red',lo=False)
    deck(H,-14.6,-7.6,8.2,6.95,c0); grille(H,-14.95,c0-4.8,c0+4.8,3.6,5.9,11,-1); hatch(H,6.6,c0,6.55,1.3,.25,lo=False,glass=5)
def build():
    H,T,B=Part(),Part(),Part(); C2,C3,C4,C5=(Part() for _ in range(4)); TR={}; c0=.05; hull(H,C2,TR)
    C2.box((-11.2,c0,7.06),(6.6,4.2,.22),**hc); [C2.box((-3,c0+k*8.1,6.98),(9.4,.9,.2),**hc) for k in (1,-1)]
    o=sym([(7.9,-2.0),(5.2,-5.2),(-2.0,-6.9),(-8.2,-6.3)][::-1]); q=[(x*.90-.3,y*.80) for x,y in o]; c=.3
    T.loft([R(o,7.15,c),R([(x*1.0+.25,y*1.03) for x,y in o],8.5,c),R(q,10.5,c)]); T.lathe((0,c,6.7),(0,0,1),[(0,5.4),(.6,5.3)],32,mat='dark',lo=False)
    O=lambda i,z,s: ((q if s else [(x+.25,y*1.03) for x,y in o])[i][0],c+(q if s else [(x,y*1.03) for x,y in o])[i][1],z)
    for i,n,out in ((0,3,(0,-1,.3)),(1,2,(.7,-1,.4)),(2,2,(1,-1,.5)),(5,2,(1,1,.5)),(4,1,(1,1,.5)),(6,3,(0,1,.3))):
        if i+1<len(o): panel(T,[O(i,8.55,0),O(i+1,8.55,0),O(i+1,10.45,1),O(i,10.45,1)],out,n,1,h=.14,bolts=4)
    for k in (1,-1): smoke(T,[(1.2-1.0*i,c+k*6.2,9.4) for i in range(4)],(.5,k*.8,.5),lo=False); T.box((-5.4,c+k*6.55,8.7),(4.4,.9,1.7)); rivets(T,(-7.2,c+k*7.05,9.2),(-3.6,c+k*7.05,9.2),6,(0,k,0))
    T.box((-9.3,c,8.6),(2.2,10.6,1.9)); slats(T,-10.3,-8.3,c-5.1,c+5.1,9.55,.34); [T.box((-10.45,c-4.6+1.15*i,8.6),(.12,.25,1.9),mat='dark',lo=False) for i in range(9)]
    hatch(T,-2.2,c+2.7,10.35,1.35,.3,glass=6); hatch(T,-2.0,c-2.7,10.35,1.2,.22,lo=False); sight(T,2.2,c-3.0,10.35,(1.5,1.4,1.3),.45); gun(T,-.6,c+.2,11.9); T.box((-.9,c+.2,10.9),(1.3,1.1,1.0),mat='dark'); T.box((3.6,c+2.6,10.3),(2.2,1.9,1.1)); T.box((4.72,c+2.6,10.35),(.08,1.3,.6),mat='glass',lo=False,bevel=.02)
    [T.lathe((-7.4,c+y,10.4),(-.05,0,1),[(0,.18),(.9,.14),(.9,.05),(6.0,.03)],8,mat='dark',lo=False) for y in (-4.4,4.4)]
    barrel(B,(7.0,9.0),(28.9,9.8),.52,.15); B.box((7.7,.15,8.95),(2.6,3.2,2.0)); panel(B,[(9.0,-1.3,8.05),(9.0,1.6,8.05),(9.0,1.6,9.85),(9.0,-1.3,9.85)],(1,0,0),2,1,h=.12,bolts=4)
    C3.box((-5.3,c,10.42),(4.6,3.0,.25),**hc); [C4.box((1.2,c+k*4.1,10.45),(3.2,.8,.24),**hc) for k in (1,-1)]; C5.lathe((25.9,.15,9.69),(1,0,.036),[(0,.68),(2.2,.66)],6,**hc)
    return dict(CHASSIS=H,TURRET=T,BARREL01=B),dict(HOUSECOLOR02=C2,HOUSECOLOR03=C3,HOUSECOLOR04=C4,HOUSECOLOR05=C5),TR
