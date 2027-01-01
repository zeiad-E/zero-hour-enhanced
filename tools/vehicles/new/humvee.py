"""Humvee: armoured patrol car with a shielded gun ring, or a twin guided-missile launcher"""
from jltv import *
CAMO=US; SIDE=5.5; SEE=dict(CHASSIS=['TURRET'],TURRET=['CHASSIS'],TURRETUP01=['CHASSIS'])
def PREVIEW(n): return dict(TIRE01=(0,0,0),TURRETUP01=(0,0,8)).get(n,(0,0,0))
def build():
    H,W,T,U=(Part() for _ in range(4)); C1,C2,C3=Part(),Part(),Part(); front(H)
    body(H,CAB+[(4.1,6.6,5.9,8.4,5.6,11.4),(-3.9,6.6,5.9,8.4,5.6,11.5),(-4.5,6.6,5.9,8.4,5.9,9.4),(-10.9,6.5,5.9,8.4,5.9,9.2)]); tail(H,-10.9,6.2,8.6,6.5); H.box((-7.7,0,9.5),(5.6,9.6,.3),lo=False); [H.box((-9.9+1.1*i,0,9.7),(.3,9.4,.2),mat='dark',lo=False) for i in range(5)]; H.box((-11.2,0,4.9),(.8,12.4,1.2)); win(H,[(-4.3,-4.6,9.7),(-4.3,4.6,9.7),(-4.0,4.4,11.0),(-4.0,-4.4,11.0)],(-1,0,.2),bars=1)
    H.lathe((-1.2,0,11.3),(0,0,1),[(0,3.0),(.35,2.9)],32,mat='dark',lo=False); [H.lathe((-9.6,k*5.3,9.2),(-.06,0,1),[(0,.2),(.9,.15),(.9,.05),(7,.03)],8,mat='dark',lo=False) for k in (1,-1)]; tyre(W,(10.4,5.7,2.9),2.8,2.4,1,10,lean=True)
    def ring(P): P.lathe((-1.2,0,11.4),(0,0,1),[(0,2.7),(.6,2.6)],8,mat='paint',hi=False); P.lathe((-1.2,0,11.4),(0,0,1),[(0,2.75),(.6,2.65),(.6,1.9),(.1,1.9)],32,mat='steel',lo=False); [P.box((-1.2+2.3*math.cos(a),2.3*math.sin(a),12.1),(.4,.4,.5),mat='glass',lo=False,bevel=.04) for a in (i*math.pi/4 for i in range(8))]
    ring(T); T.front([(-2.3,11.9),(2.3,11.9),(2.5,13.4),(1.6,14.3),(-1.6,14.3),(-2.5,13.4)],1.4,1.75); [T.side([(1.5,12),(1.5,14.0),(-2.2,13.7),(-3.0,12.9),(-3.0,12)],k*2.35,k*2.6) for k in (1,-1)]; T.box((1.72,-1.2,13.5),(.1,1.0,.5),mat='glass',lo=False); mg(T,1.9,0,12.85,5.5)
    ring(U); U.box((-1.4,0,13.0),(1.6,1.5,2.4)); mg(U,1.9,0,12.85,5.5)
    for k in (1,-1): U.side([(-4.4,13.3),(-4.4,15.0),(2.0,15.0),(2.6,14.6),(2.6,13.3)],k*.95,k*2.75); U.lathe((2.55,k*1.85,14.15),(1,0,0),[(0,.72),(.12,.72),(.12,.6),(-.1,.55)],18,mat='dark',lo=False); [U.box((x,k*1.85,15.05),(.25,1.7,.12),mat='dark',lo=False) for x in (-3.4,-1.2,1.0)]; U.lathe((-4.3,k*1.85,14.15),(-1,0,0),[(0,.6),(.3,.5)],14,mat='dark',lo=False)
    U.box((.2,0,15.5),(1.7,1.3,1.1)); U.box((1.08,0,15.55),(.08,.9,.6),mat='glass',lo=False,bevel=.02)
    C1.box((13.75,0,5.72),(.9,8.6,.2),**hc); C1.box((-7.7,0,9.62),(3.0,9.9,.25),**hc); [C1.box((1.4,k*6.62,7.45),(9.4,.22,.55),**hc) for k in (1,-1)]; C1.box((9.2,4.0,8.42),(4.2,1.5,.24),**hc)
    C2.lathe((6.9,0,12.9),(1,0,0),[(0,.3),(1.6,.3)],5,**hc); C3.lathe((6.9,0,12.9),(1,0,0),[(0,.3),(1.6,.3)],5,**hc); [C3.box((-1.2,k*2.78,14.2),(4.4,.14,.6),**hc) for k in (1,-1)]
    return dict(CHASSIS=H,TIRE01=W,TURRET=T,TURRETUP01=U),dict(HOUSECOLOR01=C1,HOUSECOLOR02=C2,HOUSECOLOR03=C3)
