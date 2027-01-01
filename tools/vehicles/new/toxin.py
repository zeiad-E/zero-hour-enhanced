"""Toxin tractor: armoured farm tractor with a sealed cab, pressure tanks and a spray cannon"""
from army import *
from buggy import tube
CAMO=GLA; SIDE=6.0; MAIN='CHASSIS'; SEE=dict(CHASSIS=['TANKS'],TURRET=['CHASSIS'],TURRETUP01=['CHASSIS'],TURRETUP02=['CHASSIS'])
def PREVIEW(n): return (0,0,7) if n in('TURRETUP01','TURRETEL01') else (0,0,14) if n in ('TURRETUP02','TURRETEL02') else (0,0,0)
def build():
    H,W,X,T,E,T1,E1,T2,E2,N0,N3=(Part() for _ in range(11)); C1,C2,C4=(Part() for _ in range(3))
    body(H,[(-1.6,2.5,4.2,8.0,2.1,9.6),(8.4,2.4,4.2,7.6,2.0,9.0),(12.4,2.1,4.4,6.8,1.7,7.8)]); H.box((9.9,0,3.0),(1.4,8.0,1.0),mat='steel'); H.box((-7.6,0,5.0),(8.0,10.6,3.0),mat='paint'); grille(H,12.45,-1.7,1.7,4.8,6.9,6)
    H.loft([[(-9.0,-4.2,6.4),(-1.2,-4.2,6.4),(-1.2,4.2,6.4),(-9.0,4.2,6.4)],[(-9.0,-4.4,10.4),(-.6,-4.4,10.4),(-.6,4.4,10.4),(-9.0,4.4,10.4)],[(-8.4,-3.8,15.8),(-2.0,-3.8,15.8),(-2.0,3.8,15.8),(-8.4,3.8,15.8)]]); H.box((-5.1,0,16.0),(7.8,8.6,.5)); win(H,[(-.55,-3.7,10.9),(-.55,3.7,10.9),(-1.75,3.3,15.2),(-1.75,-3.3,15.2)],(1,0,.5),bars=1)
    for k in (1,-1):
        sidewin(H,-7.9,-2.0,11.0,15.0,4.38,3.9,k,n=2); door(H,-6.6,-2.2,7.0,10.6,4.35,k); panel(H,[(-1.2,k*2.45,4.8),(8.0,k*2.35,4.8),(8.0,k*2.35,7.4),(-1.2,k*2.45,7.4)],(0,k,0),4,1,h=.1,bolts=4); lamp(H,11.9,k*2.9,6.4,(.7,.9,.9),lo=False); H.lathe((-7.6,k*5.3,5.1),(0,k,0),[(0,1.9),(1.2,1.9)],20,mat='dark',lo=False)
        H.loft([[(-7.6+6.0*math.cos(a),y_,5.1+6.0*math.sin(a)) for a in (math.pi*(.16+.17*i) for i in range(5))]+[(-7.6+5.6*math.cos(a),y_,5.1+5.6*math.sin(a)) for a in (math.pi*(.16+.17*i) for i in range(4,-1,-1))] for y_ in (k*6.0,k*8.8)]); mirror(H,-1.6,5.0,13.0,k)
    H.lathe((4.6,2.9,7.4),(0,0,1),[(0,.5),(7.2,.5),(7.2,.35)],6,mat='bare'); slats(H,2.0,7.6,-1.4,1.4,9.25,.45); H.box((-12.2,0,6.6),(1.4,9.0,3.4)); [H.box((-12.95,-3.4+1.35*i,6.6),(.14,.5,2.6),mat='hazard' if i%2 else 'dark',lo=False) for i in range(6)]
    tyre(W,(9.9,5.1,2.6),2.6,1.9,1,10,rim=.5,lean=True); tyre(X,(-7.6,7.5,5.1),5.1,2.5,1,12,rim=.5,lean=True)
    def can(P,x,y,z0,z1,r,lo=True): P.lathe((x,y,z0),(0,0,1),[(0,r),(z1-z0-.5,r),(z1-z0,r*.55)],7,hi=False); P.lathe((x,y,z0),(0,0,1),[(0,r*.8),(.4,r),((z1-z0)*.3,r),((z1-z0)*.3,r*1.04),((z1-z0)*.36,r*1.04),((z1-z0)*.36,r),((z1-z0)*.66,r),((z1-z0)*.66,r*1.04),((z1-z0)*.72,r*1.04),((z1-z0)*.72,r),(z1-z0-.6,r),(z1-z0-.15,r*.6),(z1-z0-.15,r*.25),(z1-z0+.3,r*.25)],24,mat='canvas',lo=False); P.box((x,y+math.copysign(r,y)*.98,(z0+z1)/2),(r*.9,.12,r*.9),mat='hazard',lo=False)
    [can(N0,2.9,k*4.9,8.9,10.6,1.6) for k in (1,-1)]; [can(N3,x,k*4.95,10.6,15.4,1.9) for x,k in ((3.2,1),(3.2,-1))]; can(N3,-11.9,0,8.4,15.2,1.4)
    def gunner(P,Q,s,L,z,y2=()):
        P.lathe((-3.9,0,16.2),(0,0,1),[(0,2.3*s),(.8,2.0*s)],8,hi=False,mat='steel'); P.lathe((-3.9,0,16.2),(0,0,1),[(0,2.4*s),(.35,2.4*s),(.35,2.1*s),(.8,2.0*s)],28,mat='steel',lo=False); P.loft([R(sym([(2.4*s-3.9,-1.0*s),(.8-3.9,-2.0*s),(-2.8*s-3.9,-1.7*s)][::-1]),16.9),R(sym([(1.6*s-3.9,-.8*s),(.3-3.9,-1.4*s),(-2.4*s-3.9,-1.2*s)][::-1]),z+1.1)])
        Q.lathe((-1.6,0,z),(1,0,.04),[(0,.55*s),(L*.8,.42*s),(L*.8,.75*s),(L,.9*s)],6,mat='steel',hi=False); Q.lathe((-1.6,0,z),(1,0,.04),[(0,.6*s),(1.2,.6*s),(1.2,.42*s),(L*.45,.42*s),(L*.45,.6*s),(L*.55,.6*s),(L*.55,.4*s),(L*.82,.4*s),(L*.82,.72*s),(L,.92*s),(L,.7*s),(L*.9,.4*s)],18,mat='steel',lo=False); [Q.lathe((-1.0,k*.75*s,z-.3),(1,0,.04),[(0,.2),(L*.72,.2)],8,mat='red' if k>0 else 'bare',lo=False) for k in (1,-1)]
    gunner(T,E,.9,8.2,17.5); gunner(T1,E1,1.1,11.0,17.7); gunner(T2,E2,1.3,12.0,17.9); [E2.box((1.5,k*1.9,17.7),(4.4,.9,1.4)) for k in (1,-1)]; [can(T2,-5.2,k*4.2,16.3,19.0,1.25) for k in (1,-1)]
    C1.lathe((2.9,4.9,4.4),(0,0,1),[(0,1.72),(4.5,1.72)],7,**hc); C1.lathe((2.9,-4.9,4.4),(0,0,1),[(0,1.72),(4.5,1.72)],7,**hc); C2.lathe((3.2,4.95,4.2),(0,0,1),[(0,2.0),(6.4,2.0)],7,**hc); C2.lathe((3.2,-4.95,4.2),(0,0,1),[(0,2.0),(6.4,2.0)],7,**hc); [C4.lathe((3.2,k*4.95,12.2),(0,0,1),[(0,2.16),(1.4,2.16)],7,**hc) for k in (1,-1)]; C4.lathe((-11.9,0,10.6),(0,0,1),[(0,1.66),(1.6,1.66)],7,**hc)
    return dict(CHASSIS=H,TIRE01=W,TIRE03=X,TURRET=T,TURRETEL=E,TURRETUP01=T1,TURRETEL01=E1,TURRETUP02=T2,TURRETEL02=E2,TANK0=N0,TANK3=N3),dict(HC1=C1,HC2=C2,HOUSECOLOR04=C4)
