"""Battle bus: city bus turned into a fort: steel plates over the windows, firing slits, a wedge in front, sandbags on the roof"""
from army import *
CAMO=GLA; SIDE=6.0; SEE=dict(CHASSIS=['BUSUP01'])
def PREVIEW(n): return (0,0,0)
def build():
    H,W,U1,U2,O=(Part() for _ in range(5)); C=Part(); w=7.0
    H.loft([[(-20.4,-w+.2,3.2),(17.2,-w+.2,3.2),(17.2,w-.2,3.2),(-20.4,w-.2,3.2)],[(-20.6,-w,9.0),(17.8,-w,8.6),(17.8,w,8.6),(-20.6,w,9.0)],[(-20.2,-w+.3,13.8),(16.6,-w+.3,13.8),(16.6,w-.3,13.8),(-20.2,w-.3,13.8)],[(-19.6,-w+1.3,15.0),(15.4,-w+1.3,15.0),(15.4,w-1.3,15.0),(-19.6,w-1.3,15.0)]])
    win(H,[(17.75,-6.3,9.0),(17.75,6.3,9.0),(16.75,6.1,13.4),(16.75,-6.1,13.4)],(1,0,.2),bars=1); [H.box((17.5,0,z),(.4,13.0,.3),mat='steel',lo=False) for z in (10.3,11.6)]; grille(H,17.75,-4.0,4.0,4.6,7.0,10); [lamp(H,17.5,k*5.4,5.9,(.5,1.5,1.3),lo=False) for k in (1,-1)]; H.box((17.8,0,3.4),(.9,14.0,1.3),mat='dark'); H.box((-20.7,0,3.8),(.8,13.4,1.3),mat='dark'); grille(H,-20.55,-4.8,4.8,4.8,8.2,12,-1); win(H,[(-20.55,-5.6,9.6),(-20.55,5.6,9.6),(-20.25,5.4,13.2),(-20.25,-5.4,13.2)],(-1,0,0),bars=2)
    for k in (1,-1):
        for i in range(8):
            x=-19.4+4.35*i; z0,z1=9.5,13.2
            if i in (1,4,6): win(H,[(x,k*6.97,z0),(x+4.0,k*6.97,z0),(x+4.0,k*6.74,z1),(x,k*6.74,z1)],(0,k,.1))
            else: H.box((x+2,k*6.92,11.4),(4.0,.3,3.7),mat='steel',lo=False); H.box((x+2,k*7.06,12.0),(2.4,.12,.45),mat='dark',lo=False); rivets(H,(x+.3,k*7.07,9.9),(x+3.7,k*7.07,9.9),4,(0,k,0)); rivets(H,(x+.3,k*7.05,13.0),(x+3.7,k*7.05,13.0),4,(0,k,0))
        [H.lathe((x,k*(w-.9),2.7),(0,k,0),[(0,3.1),(.96,3.1)],22,mat='dark',lo=False) for x in (8.6,-9.3)]; door(H,12.4,16.4,3.8,12.8,7.0,k) if k<0 else None; H.box((16.9,k*6.0,15.0),(.5,1.0,.9),mat='lamp',lo=False); mirror(H,17.9,7.5,11.6,k)
        H.box((-3.0,k*5.6,15.5),(24.0,1.5,1.3),mat='canvas',hi=False); [H.box((-14.0+2.0*i+j*1.0,k*5.6,15.3+.62*j),(1.9,1.5,.65),mat='canvas',lo=False,bevel=.25) for i in range(11+1) for j in (0,1)]
    for x in (-15.4,9.4): H.box((x,0,15.6),(1.5,11.8,1.3),mat='canvas',hi=False); [H.box((x,-5.0+2.0*i,15.3+.62*j),(1.5,1.9,.65),mat='canvas',lo=False,bevel=.25) for i in range(6) for j in (0,1)]
    H.box((12.6,0,15.3),(3.6,6.0,.7),mat='steel'); hatch(H,-10.0,2.0,14.95,1.4,.35,lo=False); hatch(H,2.0,-2.0,14.95,1.4,.35,lo=False)
    for k in (1,-1): U1.box((-5.9,k*7.15,6.9),(28.4,.45,5.8),mat='steel'); [(U1.box((-18.2+4.1*i,k*7.42,6.9),(3.8,.2,5.5),mat='paint' if i%2 else 'steel',lo=False),rivets(U1,(-19.7+4.1*i,k*7.52,9.2),(-16.7+4.1*i,k*7.52,9.2),4,(0,k,0)),rivets(U1,(-19.7+4.1*i,k*7.52,4.6),(-16.7+4.1*i,k*7.52,4.6),4,(0,k,0))) for i in range(7)]
    U2.loft([[(18.0,-7.9,3.9),(19.4,-7.9,3.9),(18.8,-7.9,9.4),(18.0,-7.9,9.4)],[(19.2,0,3.9),(21.4,0,3.9),(20.0,0,10.2),(19.2,0,10.2)],[(18.0,7.9,3.9),(19.4,7.9,3.9),(18.8,7.9,9.4),(18.0,7.9,9.4)]],mat='steel'); [U2.box((20.4-abs(y)*.25,y,6.8),(.5,.5,5.6),mat='hazard' if i%2 else 'dark',lo=False) for i,y in enumerate((-7,-4.7,-2.3,0,2.3,4.7,7))]
    O.box((12.2,0,9.7),(6.6,13.6,.2),mat='dark'); tyre(W,(8.6,5.75,2.7),2.75,2.1,1,11,lean=True)
    C.box((-3.0,0,15.12),(20.0,3.2,.26),**hc); [C.box((-2.0,k*7.03,8.3),(33.0,.24,.9),**hc) for k in (1,-1)]; C.box((17.55,0,8.0),(.7,10.0,.9),**hc)
    return dict(CHASSIS=H,TIRE01=W,BUSUP01=U1,BUSUP02=U2,OBJECT01=O),dict(HOUSECOLOR01=C)
