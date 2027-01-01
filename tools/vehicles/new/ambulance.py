"""Ambulance: the same 4x4 with a tall medical box, red crosses, stretcher door and an air unit"""
from jltv import *
CAMO=US; SIDE=5.5; SEE=dict(CHASSIS=['BACKDOOR01','TURRETEL'],BACKDOOR01=['CHASSIS'])
def cross(H,c,u,v,n,s):
    c,u,v,n=map(V,(c,u,v,n)); q=lambda a,b,h:[c+u*i*a+v*j*b+n*h for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]; H.loft([q(s*1.45,s*1.45,-.05),q(s*1.45,s*1.45,.07)],mat='lamp',lo=False,bevel=0); H.loft([q(s*1.1,s*.38,0),q(s*1.1,s*.38,.12)],mat='red',lo=False,bevel=0); H.loft([q(s*.38,s*1.1,0),q(s*.38,s*1.1,.13)],mat='red',lo=False,bevel=0)
def build():
    H,W,D,E=(Part() for _ in range(4)); C1=Part(); front(H)
    body(H,CAB+[(4.1,6.6,5.9,8.4,5.6,11.3),(1.2,6.6,5.9,8.4,5.6,11.4)]); body(H,[(1.4,6.9,5.9,10.6,5.9,12.1),(-10.2,6.9,5.9,10.6,5.9,12.1),(-11.0,6.5,5.9,10.0,5.6,11.3)])
    for k in (1,-1):
        cross(H,(-4.6,k*6.95,8.5),(1,0,0),(0,0,1),(0,k,0),1.25); door(H,-1.4,1.1,6.3,10.3,6.9,k); H.box((-8.6,k*6.95,8.6),(2.4,.14,2.6),lo=False); [H.box((-8.6,k*7.02,7.8+.4*i),(2.0,.12,.2),mat='dark',lo=False) for i in range(5)]; H.box((-4.7,k*6.5,11.2),(9.6,.16,.35),mat='red',lo=False,bevel=0); [H.box((x,k*6.35,11.6),(.9,.5,.4),mat='lamp',lo=False) for x in (-9,-.6)]; H.box((-11.05,k*5.6,10.3),(.25,.7,.9),mat='red',lo=False)
    cross(H,(-7.4,0,12.1),(1,0,0),(0,1,0),(0,0,1),1.7); H.box((-1.6,0,12.3),(3.6,5.2,.7)); [H.lathe((-1.6,y,12.6),(0,0,1),[(0,1.05),(.12,1.0)],20,mat='dark',lo=False) for y in (-1.3,1.3)]; H.box((-11.2,0,4.9),(.8,12.4,1.2)); H.box((-11.0,0,11.0),(.2,6.6,.2),mat='dark',lo=False)
    D.box((-11.15,0,8.05),(.3,6.4,4.7)); D.box((-11.33,0,8.05),(.1,.12,4.6),mat='dark',lo=False,bevel=0); [D.box((-11.33,k*1.6,9.5),(.12,1.7,1.1),mat='glass',lo=False) for k in (1,-1)]; [D.box((-11.35,k*.5,7.6),(.16,.2,.9),mat='bare',lo=False) for k in (1,-1)]
    E.lathe((2.4,0,11.3),(0,0,1),[(0,.9),(.6,.8)],6); E.lathe((2.2,0,12.2),(1,0,.04),[(0,.36),(4.2,.28)],6,mat='steel')
    tyre(W,(10.4,5.7,2.9),2.8,2.4,1,10,lean=True)
    C1.box((13.75,0,5.72),(.9,8.6,.2),**hc); [C1.box((-4.8,k*6.98,6.5),(11.0,.2,.6),**hc) for k in (1,-1)]; [C1.box((-4.4,k*4.8,12.14),(11.0,.8,.2),**hc) for k in (1,-1)]; C1.box((9.2,0,8.5),(1.2,10.4,.3),**hc)
    return dict(CHASSIS=H,TIRE01=W,BACKDOOR01=D,TURRETEL=E),dict(HOUSECOLOR01=C1)
