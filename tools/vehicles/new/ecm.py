"""The ECM tank as a present-day jamming vehicle: the flat hull of the lighter vehicles, a big tilted antenna panel on a turntable, whip masts"""
from gear import *; from gattling import hull
MAIN,SIDE='CHASIS',9.0; SEE=dict(CHASIS=['TURRET01'])
def build():
    H,T=Part(),Part(); C=Part(); TR={}; hc=dict(hi=False); c0=.1; hull(H,C,-12.4,3.0,12.1,deck=7.4,low=5.0,tub=5.8)
    for k in (1,-1):
        y=lambda v:c0+k*v; n=f'TREADS{"L01" if k>0 else "R02"}'; gear(H,[(-10.3+3.35*i,1.42,1.35) for i in range(6)],[(-13.7,3.25,1.25),(9.95,3.3,1.15)],6.0,9.3,k,n,TR,c0,rollers=((-6.5,4.0,.45),(-.5,4.0,.45)))
        H.side([(-12.5,5.7),(-12.5,5.1),(-14.6,4.9),(-15.2,4.3),(-15.3,4.6),(-14.7,5.4)],y(6.0),y(9.5)); H.box((-12.45,y(3.65),7.4),(.3,2.2,1.3)) if 0 else None
        lamp(H,5.6,y(7.55),7.1,(1.1,1.5,1.2)); sidestar(H,-1.0,y(9.58),5.95,k,.72); C.box((-9.4,y(8.0),7.44),(5.0,1.2,.16),**hc); C.loft([[(8.3,y(1.6),5.5),(8.3,y(5.6),5.5),(5.4,y(5.6),6.4),(5.4,y(1.6),6.4)],[(8.3,y(1.6),6.04),(8.3,y(5.6),6.04),(5.4,y(5.6),6.93),(5.4,y(1.6),6.93)]],**hc)
        H.tag='mast'+('L' if k>0 else 'R'); H.lathe((-11.3,y(7.6),7.3),(0,0,1),[(0,.5),(1.1,.42)],5); H.lathe((-11.3,y(7.6),8.3),(-.08,0,1),[(0,.16),(9.0,.07)],3,mat='steel',small=True); [H.lathe((-11.3-.08*a,y(7.6),8.3+a),(0,0,1),[(0,.3),(.35,.3)],10,mat='dark',lo=False) for a in (.3,3.0,6.0)]; H.tag=''
        H.box((1.2,y(6.6),7.75),(3.2,3.4,.8)); [H.box((.1+.5*i,y(6.6),8.18),(.22,3.0,.12),mat='dark',lo=False) for i in range(6)]
    # crew shelter in front of the panel, generator behind it
    H.loft([[(-.2,-3.6,7.3),(-.2,3.8,7.3),(5.2,3.4,6.6),(5.2,-3.2,6.6)],[(-.2,-3.2,9.0),(-.2,3.4,9.0),(3.2,3.0,9.0),(3.2,-2.8,9.0)]]); [H.box((4.35,d,7.95),(.2,1.6,.8),mat='glass',lo=False) for d in (-1.9,.1,2.1)]; hatch(H,1.4,1.7,9.0,1.0,.25,lo=False); hatch(H,1.4,-1.5,9.0,1.0,.25,lo=False)
    H.lathe((-6.1,0,7.3),(0,0,1),[(0,3.7),(1.9,3.4)],32,mat='steel',lo=False); H.lathe((-6.1,0,7.3),(0,0,1),[(0,3.7),(1.95,3.4)],10,mat='steel',hi=False); slats(H,-12.2,-10.2,-5.2,5.4,7.42,.4); H.box((-12.3,c0,6.0),(.3,4.2,2.2)); doors(H,-12.45,-4.9,5.1,2.8,5.6); panel(H,[(-9.9,2.6+c0,7.4),(-9.9,5.6,7.4),(-2.6,5.6,7.4),(-2.6,2.6+c0,7.4)],(0,0,1),4,1,h=.1); panel(H,[(-9.9,-5.4,7.4),(-9.9,-2.6,7.4),(-2.6,-2.6,7.4),(-2.6,-5.4,7.4)],(0,0,1),4,1,h=.1)
    # the panel: x is its front, leaning back a little
    T.lathe((-6.1,0,9.2),(0,0,1),[(0,2.9),(.8,2.7)],9,hi=False); T.lathe((-6.1,0,9.2),(0,0,1),[(0,2.9),(.8,2.7)],32,lo=False); u=V((1,0,.20)).normalized(); w=V((-u.z,0,u.x)); c=V((-2.0,0,13.9)); Q=lambda a,z,e:tuple(c+V((0,a,0))+w*z+u*e)
    O=[(-4.6,-4.1),(4.6,-4.1),(6.9,-2.0),(6.9,2.0),(4.6,4.1),(-4.6,4.1),(-6.9,2.0),(-6.9,-2.0)]; T.loft([[Q(a*.82,z*.82,-1.3) for a,z in O],[Q(a,z,-.5) for a,z in O],[Q(a,z,.55) for a,z in O]]); T.loft([[Q(a*.94,z*.94,.45) for a,z in O],[Q(a*.94,z*.94,.60) for a,z in O]],mat='dark',lo=False,bevel=0)
    for i in range(12):
        for j in range(7):
            a,z=-5.9+1.073*i,-3.25+1.083*j
            if abs(a)*.95+abs(z)<8.0: p=V(Q(a,z,.6)); T.loft([[tuple(p+V((0,s*.43,0))+w*t*.44+u*e) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))] for e in (-.05,.14)],mat='bare' if (i*5+j*3)%23==0 else 'steel',lo=False,bevel=.05)
    for k in (1,-1): T.side([(-8.4,9.8),(-4.4,9.8),(-3.0,12.0),(-3.2,16.6),(-4.4,16.4),(-5.2,12.6)],k*2.0-.45,k*2.0+.45); T.lathe((-7.6,k*2.0,10.6),(1,0,.95),[(0,.35),(4.2,.25)],10,mat='bare',lo=False)
    T.box((-7.0,0,11.3),(3.0,3.2,2.6)); [T.box((-8.52,0,10.5+.42*i),(.12,2.7,.2),mat='dark',lo=False) for i in range(5)]; panel(T,[Q(-4.5,-3.1,-1.3),Q(4.5,-3.1,-1.3),Q(4.5,3.1,-1.3),Q(-4.5,3.1,-1.3)],-u,5,3,h=.12,bolts=4)
    return dict(CHASIS=H,TURRET01=T),dict(HOUSECOLOR06=C),TR
