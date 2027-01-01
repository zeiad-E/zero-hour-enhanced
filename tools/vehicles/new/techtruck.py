"""Technical: present-day double-cab pickup with roll bar and welded plates"""
from pickup import *
CAMO=GLA; SIZE=512; SIDE=5.0
def build():
    H,W=Part(),Part(); C=Part(); car(H,-17.4,18.6,5.9,1.9,6.5,9.7,.2,.7,5.6,9.2); [arch(H,x,1.9,1.9,5.9) for x in (9.9,-7.4)]
    H.box((-8.8,0,6.55),(16.0,10.4,.12),mat='dark',lo=False); [H.box((-8.8,-4.6+1.02*i,6.66),(15.8,.3,.12),mat='steel',lo=False) for i in range(10)]; [H.box((-8.9,k*5.55,6.9),(16.6,.5,1.0)) for k in (1,-1)]; H.box((-17.2,0,6.9),(.4,11.0,1.0)); H.side([(-.6,6.4),(-.2,9.6),(.1,9.6),(-.1,6.4)],-5.0,5.0,mat='steel')
    panel(H,[(-.55,-4.7,6.9),(-.55,4.7,6.9),(-.22,4.7,9.4),(-.22,-4.7,9.4)],(-1,0,.1),4,1,h=.1,mat='steel',bolts=4)
    for k in (1,-1): H.lathe((-1.4,k*5.2,7.0),(0,0,1),[(0,.18),(3.0,.18)],8,mat='steel',lo=False); H.box((3.2,k*5.98,4.4),(6.8,.2,2.6),mat='steel'); rivets(H,(.2,k*6.1,5.4),(6.2,k*6.1,5.4),7,(0,k,0)); H.box((-12.8,k*5.98,4.6),(4.6,.12,1.8),mat='steel',lo=False)
    H.box((19.0,0,4.2),(.3,7.0,2.6),mat='steel'); [H.box((19.2,-2.9+1.45*i,4.3),(.2,.25,3.0),mat='dark',lo=False) for i in range(5)]; [lamp(H,5.0,y,10.05,(.5,.9,.7),lo=False) for y in (-3,-1,1,3)]; [H.box((-14.6+1.9*i,y,7.3),(1.5,2.2,1.3),mat='canvas',bevel=.3,lo=False) for i,y in enumerate((3.6,3.4))]; H.box((-13.6,3.5,7.3),(3.6,2.4,1.3),mat='canvas',hi=False); slats(H,12.4,16.4,-3.0,3.0,6.15,.5)
    tyre(W,(9.9,5.65,1.9),1.92,1.4,1,10,lean=True); C.box((2.9,0,9.78),(4.0,8.6,.24),**hc); [C.box((-8.9,k*5.55,7.46),(9.0,.5,.2),**hc) for k in (1,-1)]
    return dict(CHASSIS=H,TIRE01=W),dict(HOUSECOLOR01=C)
