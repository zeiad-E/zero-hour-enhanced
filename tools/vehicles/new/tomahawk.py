"""Tomahawk: low tracked launcher; command cab on the left, long cruise missile in an open cradle on the right, search radar"""
from army import *
CAMO=US; MAIN,SIDE='CHASSIS',7.2; SEE=dict(CHASSIS=['TURRET','TURRETEL'],TURRET=['CHASSIS','RADAR'],TURRETEL=['CHASSIS'],MISSILE=[])
def PREVIEW(n): return (0,0,0)
def build():
    H,T,E,M,D=(Part() for _ in range(5)); C1,C2,C3=Part(),Part(),Part(); TR={}
    thull(H,-10.5,6.4,13.5,7.5,4.2,6.0,4.6,0,tail=.3,plates=4)
    for k in (1,-1):
        y=lambda v:k*v; gear(H,[(-6.2+2.9*i,1.55,1.38) for i in range(6)],[(-8.7,2.9,1.1),(11.4,2.9,1.1)],4.7,7.2,k,f'TREADS{"L" if k>0 else "R"}01',TR,0,n=12)
        for i,(a,b) in enumerate(((-10.2,-1.1),(-.9,8.4))): skirt(H,a,b,2.1,4.7,7.6,k,f'skirt{i}{"L" if k>0 else "R"}',0,cut=(1.0 if i==0 else .2,1.2 if i==1 else .2),t=.3)
        lamp(H,11.6,k*5.6,4.9,(.6,1.3,.5),lo=False); num(H,-7.5,k*7.72,3.9,k); H.box((-10.65,k*6.2,5.0),(.25,1.4,.8),mat='red',lo=False)
    doors(H,-10.55,-4.0,4.0,1.9,5.6); H.box((9.5,3.2,5.5),(2.4,2.6,.3),lo=False); hatch(H,8.0,3.2,5.9,1.1,.3,lo=False,glass=5); slats(H,5.4,9.6,-5.6,-1.0,5.45,.4) if 0 else slats(H,3.4,6.4,-6.4,-1.2,5.98,.4)
    # command cab
    T.side([(-9.2,5.9),(-9.2,11.2),(-8.4,12.0),(.8,12.0),(3.6,9.4),(3.9,5.9)],-.6,6.6); win(T,[(3.75,.1,9.15),(3.75,5.9,9.15),(1.4,5.7,11.55),(1.4,.3,11.55)],(1,0,1),bars=1)
    for k,y in ((1,6.6),(-1,-.6)): panel(T,[(-9.0,y,6.3),(-3.2,y,6.3),(-3.2,y,10.8),(-9.0,y,10.8)],(0,k,0),2,2,h=.12,bolts=4)
    door(T,-2.6,.4,6.2,11.2,6.62,1); sidewin(T,.7,2.7,7.6,9.2,6.6,6.6,1); slats(T,-8.4,-5.2,.4,5.4,12.0,.4); hatch(T,-3.6,1.2,11.95,1.1,.25,lo=False); T.box((-9.3,3,8.6),(.3,5.4,3.6),mat='dark',lo=False); [T.box((-9.42,.8+.75*i,8.6),(.25,.3,3.4),lo=False) for i in range(7)]; smoke(T,[(1.6-.9*i,6.5,11.4) for i in range(3)],(.5,.8,.5),lo=False)
    D.lathe((-3.0,5.0,11.9),(0,0,1),[(0,.8),(.6,.7)],6); D.box((-3.0,5.0,13.4),(.9,3.6,2.1)); D.box((-2.52,5.0,13.4),(.1,3.3,1.8),mat='dark',lo=False); [D.box((-2.45,3.7+.65*i,13.4),(.1,.45,1.6),mat='steel',lo=False,bevel=.02) for i in range(5)]; D.box((-3.5,5.0,13.3),(.3,2.4,1.2),mat='dark',lo=False)
    # cradle
    y0=-3.85; E.front([(y0-2.6,9.6),(y0-2.9,9.6),(y0-2.9,7.6),(y0+2.9,7.6),(y0+2.9,9.6),(y0+2.6,9.6),(y0+2.1,8.2),(y0-2.1,8.2)],-12.3,5.6)
    for k in (1,-1): panel(E,[(-12.1,y0+k*2.9,7.8),(5.4,y0+k*2.9,7.8),(5.4,y0+k*2.9,9.4),(-12.1,y0+k*2.9,9.4)],(0,k,0),6,1,h=.12,bolts=4); [E.box((x,y0+k*2.2,9.3),(.5,1.1,.6),mat='steel',lo=False) for x in (-9.5,-3,3.4)]
    E.box((-12.5,y0,8.9),(.5,5.9,2.8)); E.box((-12.2,y0,8.9),(.2,4.6,2.0),mat='dark',lo=False); [E.lathe((-5.2,y0+k*1.4,6.0),(.55,0,.6),[(0,.35),(2.4,.35)],10,mat='bare',lo=False) for k in (1,-1)]
    missile(M,-12.1,12.4,y0,11.25,1.28,7,mat='bare',nose=4.0); M.lathe((6.4,y0,11.25),(1,0,0),[(0,1.28),(0,1.33),(.35,1.33),(.35,1.28)],28,mat='yellow',lo=False)
    for k in (1,-1): M.loft([[(-1.6,y0+k*1.1,11.1),(.9,y0+k*1.1,11.1),(.9,y0+k*1.1,11.35),(-1.6,y0+k*1.1,11.35)],[(-2.6,y0+k*2.6,11.15),(-1.4,y0+k*2.6,11.15),(-1.4,y0+k*2.6,11.3),(-2.6,y0+k*2.6,11.3)]])
    C1.box((-9.3,-3.85,6.1),(2.2,6.6,.25),**hc); C1.box((6.9,3.6,6.0),(1.4,6.4,.3),**hc); [C1.box((-1,k*7.66,5.2),(13,.2,.5),**hc) for k in (1,-1)]
    C2.box((-4.6,3.0,12.08),(1.4,7.3,.24),**hc); C2.box((-5.8,6.68,8.6),(4.6,.24,1.2),**hc)
    for a in range(4): a=math.pi/4+a*math.pi/2; u,w=math.cos(a),math.sin(a); n=(-w*.1,u*.1); C3.loft([[(-11.6,y0+u*1.1+s*n[0],11.25+w*1.1+s*n[1]),(-9.0,y0+u*1.1+s*n[0],11.25+w*1.1+s*n[1]),(-10.0,y0+u*2.6+s*n[0],11.25+w*2.6+s*n[1]),(-11.6,y0+u*2.6+s*n[0],11.25+w*2.6+s*n[1])] for s in (1,-1)],**hc)
    return dict(CHASSIS=H,TURRET=T,TURRETEL=E,MISSILE=M,RADAR=D),dict(HOUSECOLOR01=C1,HOUSECOLOR02=C2,HOUSECOLOR03=C3),{}
