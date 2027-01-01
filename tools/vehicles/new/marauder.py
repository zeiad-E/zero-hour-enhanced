"""Marauder: heavy tank welded from parts: no turning tower at first, cage armour all around, then bigger towers from salvage"""
from army import *
from glatank import cage
CAMO=GLA; MAIN,SIDE='CHASSIS',9.0; SEE=dict(CHASSIS=['TURRET'],TURRET=['CHASSIS'],TURRETUP01=['CHASSIS'],TURRETUP02=['CHASSIS'])
def PREVIEW(n): return dict(TURRETUP01=(0,0,11),BARRELUP0101=(0,0,11),HOUSECOLOR03=(0,0,11),HOUSECOLOR04=(0,0,11),TURRETUP02=(0,0,22),BARRELUP0201=(0,0,22),BARRELUP0202=(0,0,22),HOUSECOLOR05=(0,0,22),HOUSECOLOR06=(0,0,22),HOUSECOLOR07=(0,0,22)).get(n,(0,0,0))
def build():
    H,T,B,U,B1,X,B2,B3=(Part() for _ in range(8)); C={i:Part() for i in range(1,8)}; TR={}
    thull(H,-17.2,7.0,17.0,9.4,4.9,7.2,5.9,0,tail=.3,plates=4)
    for k in (1,-1):
        y=lambda v:k*v; gear(H,[(-8.6+3.1*i,1.72,1.5) for i in range(7)],[(-10.6,3.1,1.1),(12.3,3.1,1.1)],6.0,9.8,k,f'TREADS{"L" if k>0 else "R"}01',TR,0,n=12)
        skirt(H,-13.4,-5.4,2.0,6.0,10.3,k,'skirt0'+('L' if k>0 else 'R'),0,cut=(1.4,.2),t=.4); cage(H,-5.0,5.4,2.4,6.4,10.6,k,0,n=7); skirt(H,5.8,13.6,2.2,5.8,10.3,k,'skirt2'+('L' if k>0 else 'R'),0,cut=(.2,1.6),top=4.9,t=.4); H.box((-1,y(9.9),6.9),(21,1.3,.3),lo=False); lamp(H,14.2,y(7.4),5.9,(.8,1.2,1.0),lo=False)
        H.box((-14.6,y(6.0),8.0),(4.6,3.2,1.6),mat='paint'); rivets(H,(-16.6,y(7.65),8.3),(-12.6,y(7.65),8.3),5,(0,k,0)); H.lathe((-11.2,y(8.4),8.1),(1,0,0),[(0,.9),(3.6,.9)],12,mat='canvas',lo=False)
    H.box((-17.6,0,5.4),(.5,13.0,2.6)); [H.box((-17.9,-5.8+1.66*i,5.4),(.25,.3,2.6),mat='steel',lo=False) for i in range(8)]; slats(H,-12.4,-8.6,-4.0,4.0,7.18,.42); hatch(H,10.0,3.4,6.4,1.3,.35,lo=False,glass=4); [H.lathe((-12.8,k*3.6,7.0),(-.25,0,1),[(0,.5),(6.4,.5),(6.4,.34)],6,mat='bare') for k in (1,)]; H.box((17.3,0,4.3),(.6,12.6,1.2),mat='steel',lo=False)
    def tower(P,f,r,w,b,z1,s=1):
        """wedge: front x, back x, half width, roof height"""
        o=sym([(f,-w*.42),(f-3.2*s,-w),(b+2.2,-w),(b,-w*.72)][::-1]); q=[(x*.86+.2,y*.72) for x,y in o]; P.loft([R(o,7.0),R(o,7.0+(z1-7.0)*.45),R(q,z1)]); g=lambda i,t:((q if t else o)[i][0],(q if t else o)[i][1],z1-.1 if t else 7.05+(z1-7.0)*.45)
        for i,n,out in ((0,1,(-1,-1,.4)),(1,3,(0,-1,.4)),(2,2,(1,-1,.4)),(4,2,(1,1,.4)),(5,3,(0,1,.4)),(6,1,(-1,1,.4))): panel(P,[g(i,0),g(i+1,0),g(i+1,1),g(i,1)],out,n,1,h=.24,bolts=4)
        hatch(P,(f+b)/2-1.2,w*.34,z1-.1,1.25,.35,lo=False,glass=0); gun(P,(f+b)/2,-w*.3,z1+.9); P.box(((f+b)/2-.1,-w*.3,z1+.2),(.7,.7,.8),mat='steel',lo=False); slats(P,b+1.2,b+3.2,-w*.5,w*.5,z1,.4)
    tower(T,14.0,0,4.3,2.1,12.6,.7); T.box((14.2,0,9.9),(2.8,3.0,2.4)); barrel(B,(15.2,9.9),(31.2,9.9),.5,0,sleeve=(.4,.52),seg=6)
    tower(U,18.0,0,6.6,-1.2,12.8); U.box((18.6,.3,9.6),(5.2,3.8,3.0)); [U.box((15.4,k*4.9+.3,9.3),(3.2,1.3,2.2)) for k in (1,-1)]; barrel(B1,(21.0,9.6),(38.6,9.6),.72,.3,sleeve=(.4,.52),brake=1,seg=6)
    tower(X,16.0,0,8.6,-7.4,13.2); [(X.box((17.2,k*3.55,8.8),(5.0,3.0,2.8)),cage(X,-6.0,6.0,8.2,11.0,9.2,k,0,n=5)) for k in (1,-1)]; X.box((-8.4,0,9.4),(2.2,9.6,2.6)); [X.box((-9.55,-4+1.15*i,9.4),(.12,.25,2.6),mat='steel',lo=False) for i in range(8)]
    for P,y in ((B2,-3.57),(B3,3.48)): barrel(P,(19.2,8.8),(36.7,8.8),.7,y,sleeve=(.4,.52),brake=1,seg=6)
    C[1].box((17.5,0,5.2),(.8,9.0,.45),**hc); [C[1].box((.4,k*8.6,7.28),(11.0,1.0,.24),**hc) for k in (1,-1)]; C[1].box((-14.6,6.0,8.9),(1.6,3.4,.24),**hc); C[1].box((-14.6,-6.0,8.9),(1.6,3.4,.24),**hc)
    C[2].lathe((28.4,0,9.9),(1,0,0),[(0,.7),(2.0,.68)],6,**hc); C[3].box((7.6,0,12.95),(1.6,8.0,.24),**hc); C[4].lathe((34.3,.3,9.6),(1,0,0),[(0,.98),(2.2,.96)],6,**hc); [C[7].box((2.0,k*4.0,13.35),(6.5,1.0,.24),**hc) for k in (1,-1)]
    for i,y in ((5,-3.57),(6,3.48)): C[i].lathe((32.4,y,8.8),(1,0,0),[(0,.96),(2.2,.94)],6,**hc)
    return dict(CHASSIS=H,TURRET=T,BARREL01=B,TURRETUP01=U,BARRELUP0101=B1,TURRETUP02=X,BARRELUP0201=B2,BARRELUP0202=B3),{f'HOUSECOLOR0{i}':p for i,p in C.items()},TR
