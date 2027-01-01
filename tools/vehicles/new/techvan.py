"""Technical: cut-open station wagon with a fighting platform behind"""
from pickup import *
CAMO=GLA; SIZE=512; SIDE=5.2; c=-.1
def build():
    H,W=Part(),Part(); C=Part(); car(H,-13.3,13.6,6.3,2.0,6.3,9.6,-.6,.0,4.4,8.2,c); [arch(H,x,2.1,2.1,6.3,c) for x in (10.4,-7.6)]
    H.box((-7.2,c,6.35),(11.4,10.8,.12),mat='dark',lo=False); [H.box((-7.2,c-4.6+1.3*i,6.46),(11.2,.35,.12),mat='steel',lo=False) for i in range(8)]; [H.box((-7.1,c+k*5.9,7.1),(12.2,.5,1.9),mat='steel') for k in (1,-1)]; [rivets(H,(-12.6,c+k*6.18,z),(-1.6,c+k*6.18,z),9,(0,k,0)) for k in (1,-1) for z in (6.6,7.7)]; H.box((-13.1,c,7.0),(.4,11.4,1.7),mat='steel')
    for k in (1,-1): H.box((1.6,c+k*6.4,4.3),(5.4,.2,2.4),mat='steel'); H.box((1.9,c+k*3.9,9.85),(5.0,.2,.5),mat='dark',lo=False)
    [H.box((1.9-1.8+1.2*i,c,9.95),(.25,8.0,.2),mat='dark',lo=False) for i in range(4)]; slats(H,9.6,12.0,c-3,c+3,5.95,.5); H.box((14.1,c,4.0),(.3,8.0,2.2),mat='steel')
    tyre(W,(10.4,5.9,2.1),2.12,1.6,1,10,lean=True); C.box((2.1,c,9.68),(4.0,8.4,.26),**hc); [C.box((-7.1,c+k*5.9,8.12),(8.0,.55,.2),**hc) for k in (1,-1)]
    return dict(CHASSIS=H,TIRE01=W),dict(HOUSECOLOR01=C)
