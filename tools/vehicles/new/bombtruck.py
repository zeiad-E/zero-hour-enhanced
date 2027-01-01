"""Bomb truck: old army six-wheeler with a steel ram and a bed full of explosives"""
from army import *
from quad import truckcab
CAMO=GLA; SIDE=6.0; SEE=dict(CHASSIS=['BOMBLOAD01'],BOMBLOAD01=['CHASSIS'],BOMBLOAD02=['CHASSIS'],BOMBLOAD04=['CHASSIS'])
def PREVIEW(n): return dict(BOMBLOAD02=(0,0,9),BOMBLOAD04=(0,0,18)).get(n,(0,0,0))
def drum(P,x,y,z,r,h,m='canvas',lo=True): P.lathe((x,y,z),(0,0,1),[(0,r),(h,r)],6,mat=m,hi=False) if lo else None; P.lathe((x,y,z),(0,0,1),[(0,r*.96),(h*.3,r*.96),(h*.3,r),(h*.36,r),(h*.36,r*.96),(h*.66,r*.96),(h*.66,r),(h*.72,r),(h*.72,r*.96),(h-.1,r*.96),(h,r),(h,r*.9),(h-.1,r*.88)],22,mat=m,lo=False)
def build():
    H,W,A,B,D=(Part() for _ in range(5)); C1=Part()
    truckcab(H,2.4,16.8,7.0,4.6,9.6,14.6); H.box((-3.0,0,4.3),(34.0,5.4,1.8),mat='dark'); H.box((-9.7,0,7.2),(20.4,14.8,1.2)); [H.box((-9.7,k*7.1,10.2),(20.4,.6,5.0)) for k in (1,-1)]; H.box((-19.6,0,9.6),(.6,13.6,3.8)); H.box((.3,0,11.6),(.6,14.8,7.8))
    for k in (1,-1):
        [H.box((-18.4+2.9*i,k*7.45,10.2),(.5,.25,5.0),mat='steel',lo=False) for i in range(7)]; [H.box((-9.7,k*7.42,z),(20,.16,.3),mat='dark',lo=False) for z in (9.0,11.4)]; rivets(H,(.3,k*7.45,8.5),(.3,k*7.45,14.6),6,(0,k,0)); H.lathe((-1.2,k*5.8,4.7),(1,0,0),[(0,1.3),(4.2,1.3)],7,mat='paint',hi=False); H.lathe((-1.2,k*5.8,4.7),(1,0,0),[(0,1.2),(.2,1.3),(1.2,1.3),(1.2,1.37),(1.5,1.37),(1.5,1.3),(2.8,1.3),(2.8,1.37),(3.1,1.37),(3.1,1.3),(4.1,1.3),(4.2,1.2)],20,mat='paint',lo=False); H.lathe((2.0,k*6.5,12.5),(0,0,1),[(-5,.45),(3.4,.45),(3.4,.3)],8,mat='bare',lo=False); mirror(H,9.2,7.9,11.4,k)
        H.front([(k*5.0,5.2),(k*5.0,5.8),(k*7.9,5.8),(k*8.1,4.8),(k*7.8,4.8),(k*7.7,5.2)],7.4,14.0,lo=False); H.box((-10.6,k*7.9,6.5),(12.4,.9,.2),lo=False)
    H.loft([[(16.8,-7.4,1.9),(18.2,-7.4,1.9),(17.6,-7.4,7.4),(16.8,-7.4,7.4)],[(18.6,0,1.9),(20.6,0,1.9),(19.4,0,8.2),(18.6,0,8.2)],[(16.8,7.4,1.9),(18.2,7.4,1.9),(17.6,7.4,7.4),(16.8,7.4,7.4)]],mat='steel'); [H.box((19.4-abs(y)*.3,y,7.9-abs(y)*.1),(.5,.4,1.2),mat='hazard',lo=False) for y in (-6,-4,-2,0,2,4,6)]
    tyre(W,(10.7,6.8,2.6),2.6,2.2,1,10,lean=True); rng=__import__('random').Random(5)
    for x,y in ((-17.4,-4.4),(-17.2,1.0),(-16.9,4.9),(-12.0,-5.0),(-12.2,4.6),(-7.4,5.0),(-3.4,-4.8),(-3.0,3.0)): drum(A,x,y,7.8,1.7,4.4+rng.random()*.6,('red','canvas','steel')[rng.randrange(3)])
    A.box((-9.6,-.2,9.3),(5.6,6.0,3.0)); [A.box((-9.6+t,-.2,10.85),(.4,6.1,.16),mat='dark',lo=False) for t in (-1.8,0,1.8)]; A.lathe((-6.0,-3.0,11.0),(.3,1,0),[(0,.9),(6.6,.9)],12,mat='canvas',lo=False); A.box((-14.6,-.6,9.0),(2.6,3.6,2.4),mat='canvas',lo=False)
    for i in range(3): B.lathe((-18.6,-4.0+4.0*i,10.0),(1,0,0),[(0,1.3),(1.0,1.9),(15.6,1.9),(17.0,1.0)],8,mat='canvas',hi=False); B.lathe((-18.6,-4.0+4.0*i,10.0),(1,0,0),[(0,1.3),(1.0,1.9),(4,1.9),(4,1.98),(4.6,1.98),(4.6,1.9),(10.6,1.9),(10.6,1.98),(11.2,1.98),(11.2,1.9),(15.6,1.9),(17.0,1.0),(17.0,.4),(17.6,.4)],26,mat='canvas',lo=False); [B.box((-18.6+t,-4.0+4.0*i,11.95),(1.3,1.3,.12),mat='hazard',lo=False) for t in (7.8,13.4)]
    D.box((-9.9,0,9.6),(18.2,12.6,3.6)); [D.box((-18.0+2.3*i,0,11.45),(1.9,12.4,.25),mat='red' if i%3==1 else 'canvas',lo=False) for i in range(8)]; [D.box((-9.9,y,11.6),(18.2,.3,.2),mat='dark',lo=False) for y in (-3.6,0,3.6)]; D.box((-8.0,0,12.4),(3.4,4.4,1.8)); D.box((-8.0,0,13.35),(2.4,3.0,.2),mat='dark',lo=False); [D.box((-7.4,y,13.5),(.5,.5,.3),mat='red' if y else 'lamp',lo=False) for y in (-1,0,1)]
    C1.box((5.6,0,14.68),(4.4,9.4,.26),**hc); C1.box((13.4,0,9.1),(2.4,6.0,.5),**hc); [C1.box((-9.7,k*7.1,12.78),(18.0,.66,.24),**hc) for k in (1,-1)]; [C1.lathe((.0,k*5.8,4.7),(1,0,0),[(0,1.42),(1.6,1.42)],7,**hc) for k in (1,-1)]
    return dict(CHASSIS=H,TIRE01=W,BOMBLOAD01=A,BOMBLOAD02=B,BOMBLOAD04=D),dict(HOUSECOLOR01=C1)
