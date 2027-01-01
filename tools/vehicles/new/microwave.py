"""Microwave tank: after the Active Denial vehicles: low hull, power pack, large flat eight-sided beam panel on a turning arm"""
from army import *
CAMO=US; MAIN,SIDE='BOX01',8.0; SEE={}
def build():
    H=Part(); C1,C2,C3=Part(),Part(),Part(); TR={}; c0=-.8; thull(H,-13.9,4.6,13.9,8.2,4.7,7.0,4.5,c0,tail=.3)
    for k in (1,-1):
        y=lambda v:c0+k*v; gear(H,[(-8.0+2.85*i,1.6,1.4) for i in range(7)],[(-11.3,3.15,1.2),(11.0,3.15,1.2)],4.7,8.0,k,'TREADSL' if k>0 else 'TREADSR',TR,c0,n=12)
        for i,(a,b) in enumerate(((-12.6,-1.0),(-.8,11.4))): skirt(H,a,b,2.2,5.2,8.35,k,f'skirt{i}{"L" if k>0 else "R"}',c0,cut=(1.0 if i==0 else .2,1.5 if i==1 else .2),top=4.6 if i==1 else None,t=.3)
        num(H,-10.5,y(8.45),4.2,k); H.box((-14.0,y(6.6),5.9),(.25,1.5,.8),mat='red',lo=False)
    hatch(H,5.6,c0+3.0,6.4,1.25,.35,lo=False,glass=6); grille(H,-13.85,c0-4.6,c0+4.6,3.5,5.9,11,-1)
    H.loft([R(sym([(3.6,-3.2),(1.6,-5.6),(-5.4,-5.6)][::-1]),6.8,c0),R(sym([(2.2,-2.8),(.6,-4.6),(-5.0,-4.6)][::-1]),9.6,c0)]); [panel(H,[(-5.2,c0+k*5.55,7.2),(1.4,c0+k*5.5,7.2),(.5,c0+k*4.7,9.4),(-4.9,c0+k*4.7,9.4)],(0,k,.3),3,1,h=.12,bolts=4) for k in (1,-1)]; slats(H,-4.4,-.4,c0-3.6,c0+3.6,9.58,.42); sight(H,1.0,c0+2.6,9.5,(1.3,1.3,1.1),.35); gun(H,1.6,c0-2.4,10.3)
    for k in (1,-1): H.box((-10.6,c0+k*5.2,8.0),(4.8,3.0,2.2)); [H.box((-12.6+.5*i,c0+k*5.2,9.15),(.24,2.6,.14),mat='dark',lo=False) for i in range(9)]; H.lathe((-8.3,c0+k*4.4,8.0),(1,-k*.25,.3),[(0,.45),(3.4,.45)],12,mat='bare',lo=False)
    H.lathe((-10.2,c0,6.9),(0,0,1),[(0,2.6),(1.6,2.1)],10,hi=False); H.lathe((-10.2,c0,6.9),(0,0,1),[(0,2.7),(.5,2.7),(.5,2.3),(1.6,2.1)],32,mat='steel',lo=False); [H.side([(-11.4,8.2),(-10.8,13.8),(-8.8,14.8),(-8.3,13.4),(-9.0,8.2)],c0+k*1.0,c0+k*1.7) for k in (1,-1)]
    # the panel: eight sides, leaning a little back
    o=[(math.cos(a),math.sin(a)) for a in (math.pi/8+i*math.pi/4 for i in range(8))]; Q=lambda x,r,l=.16:[(x-l*r*w,c0+r*u,13.2+r*w) for u,w in o]; H.loft([Q(-8.6,3.4),Q(-7.9,4.9),Q(-7.3,4.9)],hi=False); H.loft([Q(-8.6,3.4),Q(-7.9,4.95),Q(-7.35,4.95)],lo=False); H.loft([Q(-7.5,4.2),Q(-7.25,4.2)],mat='dark',lo=False)
    for i in range(-3,4):
        for j in range(-3,4):
            if abs(i)+abs(j)<5: y,z=i*1.08,j*1.08; H.box((-7.2-.16*z,c0+y,13.2+z),(.3,.86,.86),mat='steel',lo=False,bevel=.1)
    [H.box((-9.0,c0+k*1.9,12.6),(1.2,1.2,3.4),mat='dark',lo=False) for k in (1,-1)]; H.lathe((-6.9,c0,13.2),(1,0,.16),[(0,.6),(.4,.45)],20,mat='hazard',lo=False)
    C1.box((-2.4,c0,9.72),(1.4,8.6,.24),**hc); [C1.box((-10.6,c0+k*5.2,9.2),(1.5,3.1,.24),**hc) for k in (1,-1)]
    [C2.box((-3.5,c0+k*7.5,7.0),(15.5,.9,.24),**hc) for k in (1,-1)]; C2.box((-13.95,c0,6.3),(.3,8.0,.9),**hc); C3.loft([[(12.2,c0-5,5.5),(12.2,c0+5,5.5),(10.8,c0+5,5.85),(10.8,c0-5,5.85)],[(12.2,c0-5,5.8),(12.2,c0+5,5.8),(10.8,c0+5,6.15),(10.8,c0-5,6.15)]],**hc)
    return dict(BOX01=H),dict(HOUSECOLOR01=C1,HOUSECOLOR02=C2,HOUSECOLOR03=C3),TR
