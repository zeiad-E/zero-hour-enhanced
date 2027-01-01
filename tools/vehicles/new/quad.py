"""Quad cannon: armoured half-track truck with four fast guns; the towers grow with salvage"""
from army import *
from glatank import cage
CAMO=GLA; MAIN,SIDE='CHASSIS',7.0; SEE=dict(CHASSIS=['TURRET'],TURRET=['TURRETEL','CHASSIS'],TURRETEL=['TURRET'],TURRETUP01=['TURRETEL01','CHASSIS'],TURRETEL01=['TURRETUP01'],TURRETUP02=['TURRETEL02','CHASSIS'],TURRETEL02=['TURRETUP02'])
U1=('TURRETUP01','TURRETEL01','BARRELUP01','OBJECT01'); U2=('TURRETUP02','TURRETEL02','RADARDISH01')
def PREVIEW(n): return (0,0,12) if n in U1 else (0,0,24) if n in U2 else (0,0,0)
def truckcab(H,x,nose,w,z0,zh,zr,armour=True,c0=0):
    """bonneted cab: x back wall, nose front"""
    xm=x+(nose-x)*.52; body(H,[(x,w,z0,zh+.2,w-.5,zr),(xm-1.6,w,z0,zh+.2,w-.6,zr-.1),(xm+.4,w,z0,zh-.4,w-.9,zh+.3),(nose-1.0,w-.5,z0,zh-1.1,w-1.3,zh-.5),(nose,w-1.0,z0,zh-1.6,w-1.8,zh-1.2)],c0)
    win(H,[(xm+.45,c0-w+1.3,zh+.55),(xm+.45,c0+w-1.3,zh+.55),(xm-1.2,c0+w-1.1,zr-.4),(xm-1.2,c0-w+1.1,zr-.4)],(1,0,.8),bars=1); grille(H,nose,c0-w+2.0,c0+w-2.0,z0+.4,zh-1.5,7)
    for k in (1,-1): door(H,x+.4,xm-1.4,z0+.3,zh+.1,w+.05,k,c0); sidewin(H,x+.7,xm-2.0,zh+.35,zr-.4,w-.05,w-.45,k,c0); lamp(H,nose-.2,c0+k*(w-1.4),zh-2.3,(.6,1.0,1.0),lo=False); rivets(H,(xm+.8,c0+k*(w-.1),zh-.9),(nose-1.2,c0+k*(w-.55),zh-1.4),5,(0,k,0))
    slats(H,xm+1.4,nose-1.6,c0-w+2.4,c0+w-2.4,zh-.05,.4)
def build():
    H,W,T,E,B,T1,E1,B1,T2,E2,D,O,M1,M2=(Part() for _ in range(14)); C1=Part(); TR={}
    truckcab(H,4.6,19.4,5.5,3.4,8.0,11.0); H.box((1.2,0,3.6),(33.0,6.0,1.6),mat='dark'); H.box((-5.8,0,6.4),(21.6,15.4,1.6)); panel(H,[(4.8,-7.6,7.2),(4.8,7.6,7.2),(-16.4,7.6,7.2),(-16.4,-7.6,7.2)],(0,0,1),3,6,h=.1,mat='steel'); H.box((19.9,0,3.8),(.9,12.4,1.5)); [H.box((20.5,-5+2*i,4.1),(.25,.3,2.6),mat='steel',lo=False) for i in range(6)]
    for k in (1,-1):
        y=lambda v:k*v; gear(H,[(-11.9+3.0*i,1.5,1.32) for i in range(5)],[(-13.6,2.9,1.2),(3.8,2.9,1.2)],4.9,7.9,k,f'TREADS{"L" if k>0 else "R"}01',TR,0,n=12); cage(H,-15.6,-6.0,4.2,7.0,8.0,k,0,n=5); H.box((-.9,y(7.85),5.6),(9.4,.3,2.6)); rivets(H,(-5.0,y(8.02),6.6),(3.2,y(8.02),6.6),8,(0,k,0)); H.front([(y(4.6),4.9),(y(4.6),5.4),(y(7.2),5.4),(y(7.5),4.6),(y(7.2),4.6),(y(7.1),4.9)],12.2,17.8,lo=False); mirror(H,9.8,6.5,9.2,k); H.lathe((6.4,y(6.1),5.2),(0,0,1),[(0,.5),(6.2,.5),(6.2,.35)],8,mat='bare',lo=False)
        [H.box((-15.6+1.5*i,y(6.6),7.7),(1.3,1.5,1.0),mat='canvas',lo=False,bevel=.2) for i in range(3)]
    tyre(W,(15.0,6.25,2.3),2.3,2.2,1,10,lean=True)
    def mount(P,R_,z0,z1,w,x0,x1,seat=True):
        P.lathe((-4.6,0,7.2),(0,0,1),[(0,R_),(1.1,R_*.94)],9,hi=False,mat='steel'); P.lathe((-4.6,0,7.2),(0,0,1),[(0,R_),(.5,R_),(.5,R_*.92),(1.1,R_*.9)],32,mat='steel',lo=False); [P.side([(x0,z0),(x0+.8,z1),(x1-1.6,z1),(x1,z0)],k*w,k*(w-.55)) for k in (1,-1)]; P.box(((x0+x1)/2-1.6,0,z0+1.2),(3.0,2.4,2.4),mat='canvas'); P.box((x0+1.0,0,z0+3.2),(.7,2.2,2.6),mat='canvas',lo=False); [panel(P,[(x0+.7,k*w,z0+.2),(x1-.5,k*w,z0+.2),(x1-1.7,k*w,z1-.3),(x0+1.0,k*w,z1-.3)],(0,k,0),2,2,h=.12,bolts=4) for k in (1,-1)]
    def guns(P,Q,pos,x0,x1,r,both=True):
        for y,z in pos: P.box((-5.6,y,z),(5.6,1.15,1.3),mat='paint'); P.box((-5.4,y,z+.72),(3.2,.6,.16),mat='dark',lo=False); P.lathe((-2.9,y,z),(1,0,0),[(0,.5),(2.2,.5)],12,mat='dark',lo=False)
        y,z=pos[0]; L=x1-x0; Q.lathe((x0,y,z),(1,0,0),[(0,r),(L,r*.8)],5,mat='steel',hi=False); Q.lathe((x0,y,z),(1,0,0),[(0,r*1.1),(L*.45,r*1.1),(L*.45,r*.75),(L-1.3,r*.7),(L-1.1,r*1.5),(L,r*1.7),(L,r*.8)],14,mat='steel',lo=False)
    mount(T,3.2,7.8,13.4,2.7,-8.6,-.4); guns(E,B,[(3.8,14.7),(3.8,12.5),(-3.9,14.7),(-3.9,12.5)],-3.9,7.8,.34); E.lathe((-5.4,-4.2,13.6),(0,1,0),[(0,.6),(8.4,.6)],6,mat='steel')
    for k in (1,-1): E.box((-8.6,k*3.85,13.6),(1.6,1.5,2.8))
    mount(T1,4.2,7.8,14.6,3.6,-10.2,.6); guns(E1,B1,[(5.05,15.9),(5.05,12.15),(-5.2,12.15),(-5.2,15.85)],-5.9,9.2,.44); E1.lathe((-5.8,-5.4,14.0),(0,1,0),[(0,.7),(10.8,.7)],6,mat='steel'); [E1.box((-9.4,k*5.1,14.0),(2.2,1.9,4.4)) for k in (1,-1)]; E1.side([(-1.8,11.0),(-2.6,17.0),(-3.0,17.0),(-2.6,11.0)],-3.4,3.4)
    mount(T2,4.6,7.8,15.2,3.9,-10.8,1.0)
    for y,z in ((5.05,15.9),(5.05,12.15),(-5.2,12.15),(-5.2,15.85)): E2.box((-5.6,y,z),(6.2,1.5,1.7)); E2.box((-5.4,y,z+.92),(3.6,.8,.16),mat='dark',lo=False); E2.lathe((-2.6,y,z),(1,0,0),[(0,.6),(2.2,.6)],12,mat='dark',lo=False)
    E2.lathe((-5.8,-5.4,14.0),(0,1,0),[(0,.8),(10.8,.8)],6,mat='steel'); [E2.box((-9.8,k*5.3,14.0),(2.8,2.6,5.2)) for k in (1,-1)]; [rivets(E2,(-10.9,k*6.65,z),(-8.7,k*6.65,z),3,(0,k,0)) for k in (1,-1) for z in (12.2,15.8)]; E2.side([(-1.2,10.8),(-2.4,18.0),(-2.9,18.0),(-2.2,10.8)],-3.7,3.7); panel(E2,[(-1.15,-3.4,11.1),(-1.15,3.4,11.1),(-2.3,3.4,17.8),(-2.3,-3.4,17.8)],(1,0,.2),3,3,h=.1,bolts=4)
    T2.lathe((-8.6,0,15.0),(0,0,1),[(0,.9),(4.4,.5)],6,mat='steel'); D.loft([[(-8.7,-3.3,19.5),(-8.7,3.3,19.5),(-8.2,2.6,22.7),(-8.2,-2.6,22.7)],[(-9.1,-3.3,19.5),(-9.1,3.3,19.5),(-8.6,2.6,22.7),(-8.6,-2.6,22.7)]]); panel(D,[(-8.7,-3.1,19.7),(-8.7,3.1,19.7),(-8.2,2.5,22.5),(-8.2,-2.5,22.5)],(1,0,0),7,3,h=.1,mat='steel')
    O.side([(-13.2,13.9),(-11.6,13.9),(-7.2,8.1),(-9.0,8.1)],-.7,.7,mat='steel'); O.box((-12.4,0,15.0),(2.8,3.4,2.6)); O.box((-12.4,0,16.4),(2.0,2.4,.3),mat='dark',lo=False); rivets(O,(-13.85,-1.3,15.8),(-13.85,1.3,15.8),3,(-1,0,0))
    M1.box((-3.9,0,12.6),(1.4,6.2,1.6)); M2.box((-3.4,0,11.6),(1.6,7.2,1.8)); [M2.box((-9.4,k*7.3,12.4),(3.4,1.6,3.0)) for k in (1,-1)]; [rivets(M2,(-10.8,k*8.12,z),(-8.0,k*8.12,z),4,(0,k,0)) for k in (1,-1) for z in (11.3,13.5)]; [M2.box((-9.4+t,k*7.3,13.95),(.5,1.2,.14),mat='hazard',lo=False) for k in (1,-1) for t in (-1,0,1)]
    C1.box((7.6,0,11.08),(4.0,8.6,.26),**hc); [C1.box((-2.0,k*7.2,7.36),(7.0,.8,.24),**hc) for k in (1,-1)]
    return dict(CHASSIS=H,TIRE01=W,TURRET=T,TURRETEL=E,BARREL01=B,TURRETUP01=T1,TURRETEL01=E1,BARRELUP01=B1,TURRETUP02=T2,TURRETEL02=E2,RADARDISH01=D,OBJECT01=O,MUZZLEBACK=M1,MUZZLEBACK01=M2),dict(HOUSECOLOR01=C1),TR
