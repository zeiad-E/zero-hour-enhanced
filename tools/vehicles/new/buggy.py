"""Rocket buggy: light tube-frame desert racer with a rocket pack"""
from army import *
CAMO=GLA; SIZE=512; SIDE=4.0; SEE=dict(CHASSIS=['TURRET'],TURRET=['CHASSIS'],TURRETUP01=['CHASSIS'])
def PREVIEW(n): return (0,0,9) if n=='TURRETUP01' else (0,0,0)
def tube(H,a,b,r=.2,lo=True,mat='steel'): a,b=V(a),V(b); H.lathe(a,b-a,[(0,r),((b-a).length,r)],8,mat=mat,lo=False); lo and H.lathe(a,b-a,[(0,r*1.1),((b-a).length,r*1.1)],3,mat=mat,hi=False)
def tubes(T,pos,a,x0,L,r,lo=False):
    d=V((math.cos(a),0,math.sin(a)))
    for y,z in pos: p=V((x0,y,z)); T.lathe(p,d,[(0,r),(L,r),(L,r*.78),(L-.5,r*.75)],12,mat='steel',lo=False); T.lathe(p+d*(L-.55),d,[(0,r*.75),(.45,r*.15)],10,mat='red',lo=False)
def build():
    H,W,T,U=(Part() for _ in range(4)); C1=Part()
    body(H,[(-9.0,2.4,3.0,4.2,2.2,5.4),(-3.4,3.2,2.6,4.0,3.0,5.4),(3.2,3.0,2.6,4.2,2.6,6.4),(9.8,1.7,2.8,3.6,1.3,4.4)]); H.box((-.6,0,2.7),(5.6,5.6,.3),mat='dark',lo=False)
    for k in (1,-1):
        tube(H,(3.4,k*2.7,6.0),(.4,k*2.5,10.4)); tube(H,(.4,k*2.5,10.4),(-3.0,k*2.5,10.2)); tube(H,(-3.0,k*2.5,10.2),(-8.6,k*2.1,5.2)); tube(H,(-3.0,k*2.5,10.2),(-3.2,k*3.0,5.0),lo=False); tube(H,(-.6,k*3.0,5.0),(2.0,k*2.6,8.0),.15,lo=False)
        for x in (6.7,-6.5): H.box((x,k*3.0,2.9),(1.0,3.4,.4),mat='steel'); tube(H,(x-.9,k*1.8,5.0),(x,k*3.6,2.7),.34,lo=False,mat='bare')
        H.box((-.7,k*1.3,5.9),(1.8,2.0,.6),mat='dark',lo=False); H.box((-1.8,k*1.3,7.2),(.6,2.0,2.6),mat='canvas'); lamp(H,9.4,k*1.15,4.6,(.5,.9,.9),lo=False); H.lathe((-4.6,k*3.1,4.0),(0,1,0),[(-.5,.0),(-.5,.9),(.5,.9)],12,mat='canvas',lo=False); [H.box((7.0,k*(4.9),5.6),(3.6,1.8,.16)) for _ in (0,)]; H.box((-6.5,k*4.9,5.6),(3.8,1.8,.16))
    [tube(H,(x,-2.5,z),(x,2.5,z)) for x,z in ((.4,10.4),(-3.0,10.2))]; tube(H,(10.2,-2.6,3.2),(10.2,2.6,3.2),.28); [lamp(H,.7,y,10.9,(.5,.8,.8),lo=False) for y in (-1.6,-.5,.6,1.7)]; H.box((3.3,0,6.9),(.4,4.6,1.0),mat='dark',lo=False); H.box((-7.4,0,5.6),(2.8,2.8,1.6),mat='steel'); [H.box((-8.3+.5*i,0,6.5),(.22,2.4,.2),mat='dark',lo=False) for i in range(5)]; tyre(W,(6.7,5.25,2.5),2.5,2.6,1,10,rim=.5,lean=True)
    T.lathe((-6.5,0,6.3),(0,0,1),[(0,1.5),(2.4,1.0)],6,mat='steel'); a=.42; c_,s_=math.cos(a),math.sin(a)
    def pack(P,x,z,y0,y1,L,h,ny,nz,c=0):
        """a box of tubes that points up"""
        o=lambda u,v:(x+u*c_-v*s_,z+u*s_+v*c_); q=[o(0,0),o(L,0),o(L,h),o(0,h)]; P.side(q,y0,y1); sy=(y1-y0)/ny; sz=h/nz; r=min(sy,sz)*.43; d=V((c_,0,s_))
        for i in range(ny):
            for j in range(nz): px,pz=o(L-.35,sz*(j+.5)); p=V((px,y0+sy*(i+.5),pz)); P.lathe(p,d,[(0,r),(.55,r),(.55,r*.78),(.4,r*.76)],14,mat='steel',lo=False); P.lathe(p-d*.05,d,[(0,r*.75),(.55,r*.2)],12,mat='red',lo=False)
        for t in (.2,.8): px,pz=o(L*t,h); P.box((px,(y0+y1)/2,pz),(.4,y1-y0+.15,.2),mat='dark',lo=False)
    for y0,y1 in ((-5.0,-1.75),(-1.6,1.6),(1.75,5.0)): pack(T,-8.4,7.3,y0,y1,6.0,3.0,2,2)
    U.lathe((-6.5,0,6.3),(0,0,1),[(0,1.9),(2.0,1.4)],6,mat='steel'); pack(U,-9.4,7.2,-6.4,6.4,6.8,3.2,7,2); pack(U,-10.5,10.3,-4.4,4.4,6.8,3.2,5,2)
    C1.box((6.2,0,5.55),(4.6,2.4,.3),**hc); [C1.box((-6.5,k*4.9,5.75),(2.6,1.4,.24),**hc) for k in (1,-1)]; [C1.box((7.0,k*4.9,5.75),(2.4,1.4,.24),**hc) for k in (1,-1)]; C1.box((-1.3,0,10.5),(2.4,4.6,.2),**hc)
    return dict(CHASSIS=H,TIRE01=W,TURRET=T,TURRETUP01=U),dict(HOUSECOLOR01=C1)
