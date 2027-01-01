"""Pieces that every new vehicle shares: tracks, wheels, hatches, smoke launchers, six-barrel guns... k is the side: 1 left, -1 right; c0 the middle of the vehicle in y"""
from kit import *
def belt(W,extra,n): return [(c[0]+(c[2]+extra)*math.cos(a),c[1]+(c[2]+extra)*math.sin(a)) for a in (2*math.pi*(i+.5)/n for i in range(n)) for c in [max(W,key=lambda c:c[0]*math.cos(a)+c[1]*math.sin(a)+c[2])]]
def gear(H,W,ends,a,b,k,tread,TR,c0=0,n=14,rollers=()):
    """road wheels W and end wheels (x,z,radius) with a belt between y=a and y=b. TR gets the belt's own moving surface"""
    y=lambda v:c0+k*v; A=W+ends; o,i=belt(A,.30,18),belt(A,.02,18); ring=[[(x,y(v),z) for x,z in p] for v,p in ((a,o),(b,o),(b,i),(a,i))]
    H.add([p for r in ring for p in r],[[q*18+j,q*18+(j+1)%18,((q+1)%4)*18+(j+1)%18,((q+1)%4)*18+j] for q in range(4) for j in range(18)],mat='steel',bevel=0,lo=False); H.side(belt(A,0,18),y(a+.1),y(a+(b-a)*.5),mat='dark',lo=False,bevel=0)
    L=belt(A,.30,n); cx=sum(p[0] for p in L)/n; cz=sum(p[1] for p in L)/n; old=H.tag
    H.shell([(x,y(b),z) for x,z in L],(cx,y((a+b)/2),cz)); H.tag='belt'+('L' if k>0 else 'R')+str(tread[-1]); H.loft([[(x,y(a),z) for x,z in L],[(x,y(b-.01),z) for x,z in L]],hi=False); H.tag=old; TR[tread]=(L,min(y(a),y(b)),max(y(a),y(b)))
    F=belt(A,.30,360); d=[0]
    for p,q in zip(F,F[1:]+F[:1]): d.append(d[-1]+math.dist(p,q))
    m=int(d[-1]/.9); mid=(a+b)/2
    for q in range(m):
        t=d[-1]*q/m; j=max(i for i in range(360) if d[i]<=t); p0,p1=V(F[j]),V(F[(j+1)%360]); u=(p1-p0).normalized() if (p1-p0).length>1e-6 else V((1,0)); p=p0.lerp(p1,(t-d[j])/max(d[j+1]-d[j],1e-9)); w=V((u[1],-u[0]))
        for y0,y1 in ((a+.05,mid-.1),(mid+.1,b-.05)): H.loft([[((p+u*s*.32+w*e)[0],y(yy),(p+u*s*.32+w*e)[1]) for s,e in ((-1,-.1),(1,-.1),(1,.13),(-1,.13))] for yy in (y0,y1)],mat='rubber',lo=False,bevel=0)
        H.box((p[0]-w[0]*.12,y(b-.03),p[1]-w[1]*.12),(.36,.2,.34),mat='steel',lo=False,bevel=.05)
    y0=a+.35; w=b-a-.6
    for x,z,r in W:
        H.lathe((x,y(y0),z),(0,k,0),[(0,r),(w,r),(w+.05,r-.08),(w+.05,r-.28),(w*.7,r-.30)],32,mat='rubber',lo=False); H.lathe((x,y(y0),z),(0,k,0),[(0,r-.25),(w+.02,r-.27),(w*.86,r-.45),(w*.80,r*.42),(w*.98,r*.34),(w+.04,r*.2)],32,lo=False)
        for q in range(8): q*=math.pi/4; H.lathe((x+r*.62*math.cos(q),y(y0+w*.77),z+r*.62*math.sin(q)),(0,k,0),[(0,r*.12),(.16,r*.12)],10,mat='dark',lo=False)
    for x,z,r in ends:
        H.lathe((x,y(y0),z),(0,k,0),[(0,r),(w,r)],12,mat='steel',lo=False); H.lathe((x,y(y0+w*.85),z),(0,k,0),[(0,r-.3),(.3,r-.5),(.45,.4)],24,lo=False)
        for q in range(6): q*=math.pi/3; H.box((x+r*.72*math.cos(q),y(y0+w),z+r*.72*math.sin(q)),(.3,.2,.3),mat='dark',lo=False,bevel=.05)
    for x,z,r in rollers: H.lathe((x,y(y0),z),(0,k,0),[(0,r),(w,r)],16,mat='rubber',lo=False); H.lathe((x,y(y0+w),z),(0,k,0),[(0,r-.2),(.1,r-.3)],16,lo=False)
def tyre(P,c,r,w,k,seg=11,rim=.60,lean=False):
    """a wheel with a deep tread; c: middle, outside looks to side k"""
    x,y,z=c; q=lambda v:y+k*v
    if lean: P.loft([[(x+r*math.cos(a),q(v),z+r*math.sin(a)) for a in (2*math.pi*(i+.5)/seg for i in range(seg))] for v in (-w/2,w/2)],hi=False)
    else: P.shell([(x+r*math.cos(a),q(w/2),z+r*math.sin(a)) for a in (2*math.pi*(i+.5)/seg for i in range(seg))],(x,q(-.1),z)); P.loft([[(x+r*math.cos(a),q(v),z+r*math.sin(a)) for a in (2*math.pi*(i+.5)/seg for i in range(seg))] for v in (-w/2,w/2-.01)],hi=False)
    P.lathe((x,q(-w/2),z),(0,k,0),[(0,r-.35),(.12,r-.08),(w-.12,r-.08),(w,r-.35),(w,r*rim+.06),(w*.8,r*rim)],40,mat='rubber',lo=False); n=int(2*math.pi*r/.62)
    for i in range(n):
        a=2*math.pi*i/n; u=V((math.cos(a),0,math.sin(a))); t=V((-u.z,0,u.x)); C=V((x,y,z))+u*(r-.05)
        for s in (-1,1): P.loft([[tuple(C+t*(.17*i_+s*.12)+V((0,s*v,0))+u*h) for i_,h in ((-1,-.1),(1,-.1),(1,.08),(-1,.08))] for v in (.06,w*.46)],mat='rubber',lo=False,bevel=0); P.loft([[tuple(V((x,q(w/2-.02),z))+u*(r-.2+h)+t*.15*i_+V((0,k*v,0))) for i_,h in ((-1,-.35),(1,-.35),(1,.1),(-1,.1))] for v in (-.05,.07)],mat='rubber',lo=False,bevel=0)
    P.lathe((x,q(0),z),(0,k,0),[(0,r*rim),(w*.45,r*rim),(w*.45,r*rim-.1),(w*.28,r*rim-.22),(w*.30,r*.30),(w*.46,r*.24),(w*.52,r*.14)],32,lo=False)
    for i in range(10): a=math.pi*i/5; P.lathe((x+r*.40*math.cos(a),q(w*.28),z+r*.40*math.sin(a)),(0,k,0),[(0,.11),(.14,.09)],8,mat='bare',lo=False)
def skirt(H,x0,x1,z0,z1,y,k,tag,c0=0,cut=(.7,.7),top=None,t=.22):
    Y=lambda v:c0+k*v; old=H.tag; H.tag=tag; top=z1 if top is None else top; P=[(x0,z1),(x0,z0+cut[0]),(x0+cut[0],z0),(x1-cut[1],z0),(x1,z0+cut[1]),(x1,top)]; xm,zm=(x0+x1)/2,(z0+z1)/2; w=x1-x0
    H.side(P,Y(y-t),Y(y),lo=False); H.shell([(a,Y(y),b) for a,b in P],(xm,Y(y-.5),zm)); H.box((xm,Y(y+.02),z1-.5),(w*.9,.1,.12),lo=False)
    for i in range(4): H.lathe((x0+w*(.14+.24*i),Y(y-.04),z1-.22),(0,k,0),[(0,.11),(.14,.09)],8,mat='bare',lo=False)
    H.box((xm,Y(y),zm),(.45,.1,.36),mat='dark',lo=False,bevel=.02)
    for s in (.28,.72): H.box((x0+w*s,Y(y+.02),zm-.2),(.12,.08,(z1-z0)*.42),lo=False,bevel=.02)
    H.tag=old
def panel(P,q,out,nu,nv,**k):
    a,b,c,d=map(V,q); P.tiles(q if (b-a).cross(d-a).dot(V(out))>0 else (b,a,d,c),nu,nv,**k)
def slats(H,x0,x1,y0,y1,z,step=.4,across=True):
    cx,cy=(x0+x1)/2,(y0+y1)/2; H.box((cx,cy,z+.02),(x1-x0,abs(y1-y0),.12),mat='dark',lo=False)
    if across: [H.box((x0+step*(i+.5),cy,z+.12),(step*.45,abs(y1-y0)-.1,.14),lo=False,bevel=.03) for i in range(int((x1-x0)/step))]
    for s in (y0,y1): H.box((cx,s,z+.1),(x1-x0+.2,.18,.2),lo=False)
    for s in (x0,x1): H.box((s,cy,z+.1),(.18,abs(y1-y0),.2),lo=False)
def hatch(T,x,y,z,r,h=.4,lo=True,glass=0):
    T.lathe((x,y,z-.1),(0,0,1),[(0,r),(h+.1,r*.94)],24,lo=False); T.lathe((x,y,z+h),(0,0,1),[(-.05,r*.7),(.12,r*.66),(.18,r*.4)],28,lo=False); T.box((x-r*.8,y,z+h+.05),(.35,r*.7,.2),mat='dark',lo=False)
    if lo: T.disc((x,y,z+h),(0,0,1),r,8,h+.5)
    for i in range(glass): a=2*math.pi*i/glass; T.box((x+r*.84*math.cos(a),y+r*.84*math.sin(a),z+h+.1),(.34,.34,.24),mat='glass',lo=False,bevel=.03)
def smoke(T,P,a,tag='smoke',lo=True,r=.36,L=1.25):
    old=T.tag; T.tag=tag; a=V(a).normalized()
    for p in P:
        p=V(p); T.lathe(p,a,[(0,r*.86),(L*.8,r*.86),(L*.8,r),(L,r),(L,r*.68),(L*.8,r*.62)],14,lo=False); T.lathe(p+a*L*.8,a,[(0,r*.7),(.06,r*.7)],12,mat='dark',lo=False)
        if lo: T.disc(p+a*L,a,r*1.05,5,L+.2,small=True)
    T.tag=old
def lamp(H,x,y,z,s=(.7,.9,.7),lo=True): H.box((x,y,z),s,lo=lo); H.box((x+s[0]/2,y,z),(.07,s[1]*.78,s[2]*.66),mat='lamp',lo=False,bevel=.01)
def sight(T,x,y,z,s=(1.35,1.25,1.5),base=.7,tag=''):
    old=T.tag; T.tag=tag; T.lathe((x,y,z),(0,0,1),[(0,s[1]*.6),(base,s[1]*.55)],20,lo=False)
    if base>.4: T.lathe((x,y,z),(0,0,1),[(0,s[1]*.6),(base,s[1]*.55)],5,hi=False)
    T.box((x,y,z+base+s[2]/2),s); T.box((x+s[0]/2+.02,y-s[1]*.18,z+base+s[2]*.56),(.08,s[1]*.42,s[2]*.5),mat='glass',lo=False,bevel=.02); T.box((x+s[0]/2+.02,y+s[1]*.28,z+base+s[2]*.56),(.08,s[1]*.26,s[2]*.3),mat='glass',lo=False,bevel=.02); T.box((x,y,z+base+s[2]+.05),(s[0]*.85,s[1]*.85,.12),lo=False); T.tag=old
def gun(T,x,y,z,tag='gun'):
    old=T.tag; T.tag=tag; T.box((x,y,z),(2.3,.42,.5),mat='dark',small=True); T.lathe((x+1.1,y,z+.1),(1,0,.03),[(0,.17),(3.0,.13)],4,mat='dark',small=True); T.box((x-.1,y,z-.45),(.5,.5,.6),mat='dark',lo=False); T.box((x-.1,y-.55,z-.05),(.8,.6,.6),small=True); T.tag=old
def gatling(B,x0,x1,y,z,R,r,seg=8,lo6=True):
    """six barrels that turn together around (y,z)"""
    for i in range(6):
        a=math.pi*i/3; c=(x0,y+R*math.cos(a),z+R*math.sin(a)); B.lathe(c,(1,0,0),[(0,r),(x1-x0,r*.92),(x1-x0,r*.55),(x1-x0-.3,r*.5)],12,mat='steel',lo=False); B.lathe(c,(1,0,0),[(0,r*1.1),(x1-x0,r)],4,hi=False)
    L=x1-x0
    for t,w,e in ((.0,L*.16,.28),(.55,.5,.10),(.86,.7,.12)): B.lathe((x0+L*t,y,z),(1,0,0),[(0,R+r+e-.08),(.08,R+r+e),(w-.08,R+r+e),(w,R+r+e-.08)],24,mat='dark',lo=False); B.lathe((x0+L*t,y,z),(1,0,0),[(0,R+r+e),(w,R+r+e)],seg,hi=False)
def sec(x,w,z0,zm,w2,z1,c0=0): return [(x,c0-w,z0),(x,c0+w,z0),(x,c0+w,zm),(x,c0+w2,z1),(x,c0-w2,z1),(x,c0-w,zm)]
def sidestar(P,x,y,z,k,r,dz=0): n=V((0,k,dz)).normalized(); star(P,(x,y,z),n,V((0,0,1))-n*n.z,r)
def doors(H,x,y0,y1,z0,z1,s=-1):
    """two doors on a flat front (s=1) or back (s=-1)"""
    m=(y0+y1)/2; w=abs(y1-y0)/2
    for q in (-1,1):
        c=m+q*w/2; H.box((x,c,(z0+z1)/2),(.3,w*.92,z1-z0),lo=False); H.box((x+s*.16,c-q*w*.25,(z0+z1)/2),(.12,.2,.8),mat='dark',lo=False,bevel=.02)
        for z in (z0+.5,z1-.5): H.box((x+s*.16,c+q*w*.4,z),(.14,.35,.3),mat='bare',lo=False,bevel=.02)
