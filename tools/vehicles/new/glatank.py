"""Scorpion: old light tank rebuilt in the workshop: spaced armour, cage against rockets, two missiles on rails"""
from army import *
CAMO=GLA; MAIN,SIDE='CHASSIS',8.0; SEE=dict(CHASSIS=['TURRET01'],TURRET01=['CHASSIS','BARREL01'],TURRETUP01=['CHASSIS'])
def cage(H,x0,x1,z0,z1,y,k,c0=0,n=6,tag='cage'):
    """bar armour: one thin plate for the game, real bars in the picture"""
    old=H.tag; H.tag=tag; Y=c0+k*y; H.box(((x0+x1)/2,Y,(z0+z1)/2),(x1-x0,.16,z1-z0),hi=False); H.box(((x0+x1)/2,Y-k*.06,(z0+z1)/2),(x1-x0,.04,z1-z0),mat='dark',lo=False,bevel=0); [H.box(((x0+x1)/2,Y+k*.05,z0+(z1-z0)*(i+.5)/n),(x1-x0,.14,(z1-z0)/n*.45),mat='steel',lo=False,bevel=.02) for i in range(n)]; m=max(2,int((x1-x0)/2.2)); [H.box((x0+(x1-x0)*i/m,Y+k*.1,(z0+z1)/2),(.25,.18,z1-z0),mat='steel',lo=False,bevel=.02) for i in range(m+1)]; H.tag=old
def missile_v(P,c,d,L,r):
    c,d=V(c),V(d).normalized(); P.lathe(c-d*L/2,d,[(0,r*.9),(L*.7,r),(L,r*.15)],6,mat='canvas',hi=False); P.lathe(c-d*L/2,d,[(0,r*.8),(.3,r),(L*.35,r),(L*.35,r*1.08),(L*.4,r*1.08),(L*.4,r),(L*.68,r),(L*.85,r*.7),(L,r*.1)],20,mat='canvas',lo=False)
def build():
    H,A,B,E,A2,B2,E2,K1,K2,M1,M2=(Part() for _ in range(11)); C1,C2,C3,C4,C5=(Part() for _ in range(5)); TR={}; c=.05
    thull(H,-13.6,5.4,13.4,7.6,5.4,8.3,5.6,c,tail=.2)
    for k in (1,-1):
        y=lambda v:c+k*v; gear(H,[(-8.0+3.4*i,1.95,1.72) for i in range(5)],[(-12.3,4.2,1.25),(9.9,4.2,1.25)],5.8,8.0,k,f'TREADS{"L" if k>0 else "R"}01',TR,c,n=12)
        H.box((-3.6,y(7.95),7.0),(18.6,1.1,.3),lo=False); cage(H,-11.6,-2.0,4.6,7.4,8.5,k,c); skirt(H,-1.6,4.4,4.4,7.2,8.45,k,'skirtA'+('L' if k>0 else 'R'),c,cut=(.3,.3),t=.35); skirt(H,4.7,9.6,4.6,7.0,8.4,k,'skirtB'+('L' if k>0 else 'R'),c,cut=(.3,1.2),top=6.4,t=.35)
        [H.box((-11.6+1.8*i,y(6.4),8.75),(1.5,1.6,.9),mat='canvas' if i%2 else 'paint',lo=False,bevel=.2) for i in range(3)]; H.box((-9.8,y(6.4),8.7),(5.4,1.7,.9),hi=False); lamp(H,11.6,y(5.2),7.2,(.8,1.1,1.0),lo=False); [H.box((11.8,y(5.2+d),7.3),(1.1,.1,1.3),mat='steel',lo=False) for d in (-.35,.35)]
    H.box((14.0,c,4.2),(.5,12.0,2.0)); [H.box((14.3,c-5.4+1.55*i,4.2),(.3,.35,2.3),mat='steel',lo=False) for i in range(8)]; H.lathe((8.6,c-3,7.3),(1,0,-.5),[(0,1.5),(.5,1.5),(.5,1.0),(.3,.9)],20,mat='rubber',lo=False)
    hatch(H,7.6,c+2.6,7.45,1.15,.3,lo=False,glass=4); slats(H,-13.0,-9.0,c-4.0,c+4.0,8.28,.42); [H.lathe((-13.0,c+k*1.3,5.9),(-.5,0,1),[(0,.35),(4.4,.35),(4.4,.24)],8,mat='bare') for k in (1,-1)]; H.lathe((-13.9,c-4.6,6.4),(0,1,0),[(0,.95),(3.6,.95)],14,mat='canvas',lo=False)
    def tower(T,s,up):
        o=sym([(3.2,-1.7),(1.2,-3.5),(-2.6,-3.5),(-4.4,-2.2)][::-1]); o=[(x*s,y*s) for x,y in o]; q=[(x*.74-.3,y*.72) for x,y in o]; T.loft([R(o,8.2,c),R(o,10.9,c),R(q,13.0,c)]); ring=lambda i,z,t:((q if t else o)[i][0],c+(q if t else o)[i][1],z)
        for i,n,out in ((0,1,(-1,-1,.3)),(1,2,(0,-1,.3)),(2,1,(1,-1,.3)),(4,1,(1,1,.3)),(5,2,(0,1,.3)),(6,1,(-1,1,.3))): panel(T,[ring(i,10.95,0),ring(i+1,10.95,0),ring(i+1,12.9,1),ring(i,12.9,1)],out,n,1,h=.22,bolts=4,mat='paint' if i%2 else 'steel')
        hatch(T,-1.2*s,c+1.2,12.9,1.05,.3,lo=False,glass=0); gun(T,-.2,c-.8,14.0 if up else 13.9); T.box((-.3,c-.8,13.2),(.6,.6,.9),mat='steel',lo=False); T.box((-4.6*s,c,10.0),(1.3,4.4*s,1.8)); [T.box((-4.6*s-.7,c-1.6*s+1.05*i*s,10.0),(.12,.2,1.8),mat='steel',lo=False) for i in range(4)]
        if up: [T.box((1.9*s,c+k*2.9*s,10.0),(1.9,.9,1.7),mat='hazard' if 0 else 'paint') for k in (1,-1)]
    tower(A,.92,False); tower(A2,1.08,True)
    E.box((3.3,c,11.55),(1.3,2.2,1.7)); E2.box((3.95,c,11.95),(1.4,2.8,2.0)); barrel(B,(3.2,11.55),(12.0,11.65),.34,c,sleeve=(.55,.7),seg=5); barrel(B2,(3.6,11.95),(14.5,12.05),.44,c,sleeve=(.42,.58),brake=1,seg=6)
    d=(.75,0,.66)
    for K,Mz,y in ((K1,M1,-3.75),(K2,M2,3.85)): K.box((-.6,y,11.9),(2.4,.9,1.6)); K.loft([[(-2.3,y+s*.25,11.6),(-2.0,y+s*.25,11.2),(1.4,y+s*.25,14.2),(1.1,y+s*.25,14.6)] for s in (1,-1)],mat='steel'); missile_v(Mz,(-1.2,y,13.9),d,8.4,.62)
    C5.box((-1.9,c+.1,13.1),(2.2,2.4,.24),**hc); C4.lathe((11.0,c,12.02),(1,0,.01),[(0,.68),(1.7,.66)],6,**hc)
    for C,y in ((C2,-3.75),(C3,3.85)):
        D=V(d).normalized(); N=V((-D.z,0,D.x)); S=V((0,1,0)); b=V((-1.2,y,13.9))-D*4.0
        for a in range(4): a=math.pi/4+a*math.pi/2; u=N*math.cos(a)+S*math.sin(a); w=(N*-math.sin(a)+S*math.cos(a))*.06; C.loft([[b+u*.55+w*s,b+D*1.8+u*.55+w*s,b+D*1.0+u*1.35+w*s,b+u*1.35+w*s] for s in (1,-1)],**hc)
    C1.box((14.05,c,5.3),(.7,9.0,.4),**hc); [C1.box((-1.5,c+k*6.6,8.36),(9.6,1.2,.24),**hc) for k in (1,-1)]; C1.loft([[(11.4,c-2.6,6.85),(11.4,c+1.4,6.85),(8.9,c+1.4,7.75),(8.9,c-2.6,7.75)],[(11.4,c-2.6,7.1),(11.4,c+1.4,7.1),(8.9,c+1.4,8.0),(8.9,c-2.6,8.0)]],**hc)
    return dict(CHASSIS=H,TURRET01=A,BARREL01=B,TURRETEL=E,TURRETUP01=A2,BARREL02=B2,TURRETEL01=E2,MISSLERACK01=K1,MISSLERACK02=K2,WEAPONA01=M1,WEAPONA02=M2),dict(HOUSECOLOR01=C1,HOUSECOLOR02=C2,HOUSECOLOR03=C3,HOUSECOLOR04=C4,HOUSECOLOR05=C5),TR
def PREVIEW(n): return (0,0,8) if n in ('TURRETUP01','BARREL02','TURRETEL01','HOUSECOLOR04','HOUSECOLOR05') else (0,0,0)
