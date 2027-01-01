"""Scud launcher: eight-wheeled carrier with two split cabs; the missile lies between them; three sizes of missile"""
from army import *
CAMO=GLA; SIDE=7.0; SEE=dict(CHASSIS=['TURRETEL'],TURRETEL=['CHASSIS'],TURRETEL01=['CHASSIS'],TURRETEL02=['CHASSIS'])
def PREVIEW(n): return (0,0,10) if n in ('TURRETEL01','WEAPONB01','HOUSECOLOR03','HOUSECOLOR00','TURRETUP01') else (0,0,20) if n in ('TURRETEL02','WEAPONC01','HOUSECOLOR04','HOUSECOLOR06','TURRETUP02') else (0,0,0)
def rocket(P,x0,x1,z,r,rn,m):
    """body from x0 to x1; the nose is the player's colour"""
    L=x1-x0; P.lathe((x0,0,z),(1,0,0),[(0,r*.8),(1.2,r),(L-1.5,r),(L,rn)],8,mat=m,hi=False); P.lathe((x0,0,z),(1,0,0),[(0,r*.72),(1.2,r),(L*.3,r),(L*.3,r*1.03),(L*.315,r*1.03),(L*.315,r),(L*.55,r),(L*.55,r*1.03),(L*.565,r*1.03),(L*.565,r),(L-1.5,r),(L,rn)],32,mat=m,lo=False); P.lathe((x0-.15,0,z),(1,0,0),[(0,r*.55),(.3,r*.6)],20,mat='dark',lo=False); P.box((x0+L*.45,0,z+r),(L*.7,.35,.25),mat='steel',lo=False)
def fins(P,x0,l,z,r,R_,**k):
    for a in range(4): a=math.pi/4+a*math.pi/2; u,w=math.cos(a),math.sin(a); n=(-w*.1,u*.1); P.loft([[(x0,u*r+s*n[0],z+w*r+s*n[1]),(x0+l,u*r+s*n[0],z+w*r+s*n[1]),(x0+l*.55,u*R_+s*n[0],z+w*R_+s*n[1]),(x0,u*R_+s*n[0],z+w*R_+s*n[1])] for s in (1,-1)],**k)
def cradle(P,x0,x1,w,z0,z1,n):
    P.front([(w-.5,z1),(w,z1),(w,z0),(-w,z0),(-w,z1),(-w+.5,z1),(-w+.5,z0+.8),(w-.5,z0+.8)],x0,x1)
    for k in (1,-1): panel(P,[(x0+.3,k*w,z0+.2),(x1-.3,k*w,z0+.2),(x1-.3,k*w,z1-.2),(x0+.3,k*w,z1-.2)],(0,k,0),9,1,h=.12,bolts=4)
    for i in range(n): x=x0+2.5+(x1-x0-5)*i/max(n-1,1); [P.box((x,k*(w-.2),(z0+z1)/2+.3),(1.2,.9,z1-z0+.8),mat='steel',lo=False) for k in (1,-1)]
def build():
    H,W,E,E1,E2,A,B,D,T0=(Part() for _ in range(9)); C={k:Part() for k in ('01','02','03','04','00','06')}
    H.box((-1.0,0,5.4),(49.0,6.4,2.2),mat='dark'); H.box((-5.4,0,7.2),(40.6,14.6,1.5)); H.box((-25.4,0,5.6),(.9,13.6,2.2)); [H.box((-25.9,k*5.6,5.8),(.2,1.5,.8),mat='red',lo=False) for k in (1,-1)]
    body(H,[(14.6,4.0,3.2,7.4,3.9,8.2),(25.4,4.0,3.2,7.4,3.9,8.0),(28.2,4.0,3.6,6.0,3.9,6.6)]); grille(H,28.25,-2.8,2.8,4.0,6.0,8); H.box((28.3,0,2.9),(.9,15.0,1.5)); [H.box((28.8,-6+2*i,3.6),(.25,.35,2.6),mat='steel',lo=False) for i in range(7)]
    for k in (1,-1):
        y=lambda v:k*v; H.loft([[(15.0,y(3.2),4.4),(28.0,y(3.2),4.4),(28.0,y(7.8),4.4),(15.0,y(7.8),4.4)],[(15.0,y(3.2),9.2),(28.3,y(3.2),9.2),(28.3,y(7.9),9.2),(15.0,y(7.9),9.2)],[(15.4,y(3.3),13.2),(25.9,y(3.3),13.2),(25.9,y(7.1),13.2),(15.4,y(7.1),13.2)]]); win(H,[(28.1,y(3.7),9.6),(28.1,y(7.4),9.6),(26.3,y(6.8),12.7),(26.3,y(3.8),12.7)],(1,0,.6)); sidewin(H,20.6,25.4,9.6,12.6,7.85,7.25,k); sidewin(H,16.0,20.2,9.6,12.6,7.85,7.25,k); door(H,20.6,25.6,5.0,9.3,7.85,k); door(H,16.0,20.2,5.0,9.3,7.85,k); mirror(H,27.2,8.3,10.6,k); lamp(H,28.3,y(5.6),5.6,(.6,1.3,1.1),lo=False); hatch(H,20.6,y(5.2),13.1,1.1,.3,lo=False); H.box((28.25,y(5.5),7.6),(.2,3.4,1.0),mat='dark',lo=False)
        for x,l in ((12.7,2.0),(0,7.6),(-12.6,3.2)): H.box((x,y(6.0),5.1),(l,3.4,3.0)); panel(H,[(x-l/2+.1,y(7.7),3.8),(x+l/2-.1,y(7.7),3.8),(x+l/2-.1,y(7.7),6.4),(x-l/2+.1,y(7.7),6.4)],(0,k,0),max(1,int(l/2.4)),1,h=.1,bolts=4)
        H.box((-4.6,y(6.2),8.7),(37.0,2.4,1.7)); [H.box((-21.6+3.7*i,y(7.42),8.7),(3.2,.12,1.2),lo=False) for i in range(10)]; H.lathe((-23.8,y(6.4),4.0),(0,0,1),[(0,.9),(1.0,.9),(1.0,.5),(3.2,.5)],12,mat='steel',lo=False); H.lathe((12.9,y(6.6),8.0),(0,0,1),[(0,.5),(6.0,.5),(6.0,.35)],6,mat='bare')
    tyre(W,(17.7,5.9,3.0),3.1,2.3,1,11,lean=True)
    cradle(E,-23.4,8.8,2.9,8.9,11.4,4); cradle(E1,-23.4,8.8,3.4,8.7,12.2,5); cradle(E2,-23.4,8.8,3.75,8.7,13.2,6); T0.lathe((-23.2,-.5,9.5),(0,1,0),[(0,.45),(1,.45)],6,mat='steel')
    for P in (E1,E2): P.box((6.6,0,14.6 if P is E1 else 15.3),(1.2,7.0 if P is E1 else 7.6,.7)); [P.box((6.6,k*(3.3 if P is E1 else 3.7),13.3),(1.2,.5,3.2 if P is E1 else 4.2)) for k in (1,-1)]
    rocket(A,-22.2,12.8,11.9,1.75,1.5,'canvas'); rocket(B,-22.2,14.6,11.9,2.1,1.9,'canvas'); rocket(D,-22.2,18.6,11.9,2.45,2.2,'canvas'); [B.lathe((-16+9*i,0,11.9),(1,0,0),[(0,2.13),(1.0,2.13)],32,mat='hazard',lo=False) for i in range(4)]; [D.lathe((-18+9*i,0,11.9),(1,0,0),[(0,2.48),(1.6,2.48)],32,mat='hazard' if i%2 else 'red',lo=False) for i in range(4)]
    C['02'].lathe((12.7,0,11.9),(1,0,0),[(0,1.5),(6,1.0),(11,.12)],8,**hc); fins(C['02'],-22.0,4.0,11.9,1.5,2.75,**hc); C['03'].lathe((14.5,0,11.9),(1,0,0),[(0,1.9),(1.6,2.1),(6.0,1.2),(9.2,.15)],8,**hc); fins(C['03'],-22.0,4.6,11.9,1.8,2.75,**hc); C['04'].lathe((18.5,0,11.9),(1,0,0),[(0,2.2),(2.0,2.65),(7.0,1.7),(11.4,.15)],8,**hc); fins(C['04'],-22.0,5.4,11.9,2.1,2.8,**hc)
    for n,w,h in (('00',3.45,12.3),('06',3.8,13.3)):
        for x in ((-10.2,) if n=='00' else (-10.2,-4.6,1.0)): [C[n].box((x,k*w,(8.9+h)/2),(1.4,.24,h-8.9),**hc) for k in (1,-1)]
    [C['01'].box((20.6,k*5.2,13.32),(4.6,3.4,.26),**hc) for k in (1,-1)]; [C['01'].box((-8.0,k*6.2,9.66),(16.0,1.6,.24),**hc) for k in (1,-1)]
    return dict(CHASSIS=H,TIRE01=W,TURRETEL=E,TURRETEL01=E1,TURRETEL02=E2,WEAPONA01=A,WEAPONB01=B,WEAPONC01=D,TURRET=T0),{'HOUSECOLOR'+k:v for k,v in C.items()}
