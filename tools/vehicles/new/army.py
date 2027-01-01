"""What the American and the GLA vehicles share: colours, hulls, bodies, guns"""
from gear import *
US=([(140,125,97),(119,106,82),(154,141,115)],.95); GLA=([(134,108,70),(84,61,41),(77,79,53)],.16)
hc=dict(hi=False)
def R(L,z,c0=0): return [(x,c0+y,z) for x,y in L]
def sym(L): return L+[(x,-y) for x,y in reversed(L)]                       # half of an outline -> the whole one
def body(H,rings,c0=0,**k): H.loft([sec(*r,c0=c0) for r in rings],**k)
def thull(H,x0,x1,nose,w,low,dk,tub,c0=0,tail=0,plates=5):
    """tank hull: deck, sloping front, tub between the tracks"""
    body(H,[(x0,w-.2,low+tail,dk-.6,w-.6,dk-.1),(x1,w,low,dk-.6,w-.5,dk),(nose,w-.5,low-.6,low-.1,w-1.1,low+.35)],c0); H.side([(x0+.5,low+.3),(x0+.5,3.2),(x0+2,1.4),(nose-4.2,1.4),(nose-.3,low-.7),(nose-.9,low+.1)],c0-tub,c0+tub)
    panel(H,[(nose-.2,c0-w+1.4,low+.5),(nose-.2,c0+w-1.4,low+.5),(x1+.3,c0+w-.9,dk-.05),(x1+.3,c0-w+.9,dk-.05)],(1,0,1),plates,2,h=.1,bolts=4); H.box((nose-.7,c0,low-.8),(.5,w*1.1,.5),mat='dark',lo=False)
    for k in (1,-1): H.lathe((nose-.1,c0+k*tub*.8,low-.9),(1,0,-.2),[(0,.28),(.6,.28),(.8,.12)],10,mat='dark',lo=False)
def deck(H,x0,x1,w,z,c0=0):
    """engine deck: grilles, hatches, bolts"""
    m=(x0+x1)/2; slats(H,x0+.3,m-.2,c0-w*.8,c0-.4,z,.42); slats(H,x0+.3,m-.2,c0+.4,c0+w*.8,z,.42); [H.box(((m+x1)/2,c0+k*w*.42,z+.06),(x1-m-.5,w*.7,.16),lo=False) for k in (1,-1)]; [H.lathe((x,c0+y,z+.1),(0,0,1),[(0,.13),(.12,.1)],6,mat='bare',lo=False) for x in (m+.3,x1-.5) for y in (-w*.7,-w*.14,w*.14,w*.7)]
def barrel(B,a,b,r,c0=0,sleeve=(.36,.5),brake=0,seg=6):
    """a big gun from a to b (x,z): thermal jacket, fume extractor, muzzle brake"""
    A=V((a[0],c0,a[1])); D=V((b[0],c0,b[1]))-A; L=D.length; d=D.normalized(); B.lathe(A,d,[(0,r*1.25),(L,r*.92)],seg,hi=False); B.lathe(A+d*L*sleeve[0],d,[(0,r*1.7),(L*(sleeve[1]-sleeve[0]),r*1.7)],seg,hi=False)
    B.lathe(A,d,[(0,r*1.3),(L*.2,r*1.26),(L*.2,r*1.14),(L*sleeve[0],r*1.1),(L*sleeve[0]+.3,r*1.7),(L*sleeve[1]-.3,r*1.7),(L*sleeve[1],r*1.06),(L*.78,r),(L*.78,r*1.1),(L*.81,r*1.1),(L*.81,r*.95),(L-.5,r*.92),(L-.5,r*1.08),(L,r*1.08),(L,r*.6),(L-.8,r*.55)],20,lo=False)
    if brake: B.box(A+d*(L-.9),(1.7,r*3.4,r*2.5)); [B.box(A+d*(L-.9+t),(.4,r*3.6,r*1.5),mat='dark',lo=False) for t in (-.4,.35)]
def num(P,x,y,z,k,s=1):
    """light grey bar marking on a side"""
    for i,w in enumerate((.5,.16,.34)): P.box((x+(i-1)*.85*s,y,z),(w*s,.08,1.0*s),mat='dark',lo=False,bevel=0)
def rivets(P,a,b,n,out,mat='bare'):
    a,b,o=V(a),V(b),V(out).normalized(); [P.lathe(a.lerp(b,i/(n-1))-o*.04,o,[(0,.1),(.12,.07)],6,mat=mat,lo=False) for i in range(n)]
def win(P,q,out,frame=.0,bars=0):
    """window on a four-cornered surface"""
    a,b,c,d=map(V,q); q=q if (b-a).cross(d-a).dot(V(out))>0 else (b,a,d,c); P.tiles(q,1,1,gap=.22,h=.05,mat='dark'); P.tiles(q,1+bars,1,gap=.5,h=.09,mat='glass')
def sidewin(P,x0,x1,z0,z1,y0,y1,k,c0=0,n=1):
    """side windows on a wall that leans from y0 (below) to y1 (above)"""
    for i in range(n):
        a=x0+(x1-x0)*i/n+.12; b=x0+(x1-x0)*(i+1)/n-.12; win(P,[(a,c0+k*y0,z0),(b,c0+k*y0,z0),(b,c0+k*y1,z1),(a,c0+k*y1,z1)],(0,k,.2))
def door(P,x0,x1,z0,z1,y,k,c0=0):
    m=(x0+x1)/2; w=x1-x0; h=z1-z0; P.box((m,c0+k*y,(z0+z1)/2),(w-.16,.16,h),lo=False,bevel=.05); P.box((x0+w*.2,c0+k*(y+.1),z1-h*.2),(.6,.14,.16),mat='dark',lo=False,bevel=.02); [P.box((x1-.2,c0+k*(y+.1),z0+h*t),(.3,.12,.4),mat='dark',lo=False,bevel=.02) for t in (.2,.8)]
def mirror(P,x,y,z,k,c0=0): P.box((x,c0+k*y,z),(.35,.9,1.5),mat='dark'); P.box((x-.2,c0+k*y,z),(.06,.7,1.2),mat='glass',lo=False,bevel=.01); P.box((x+.1,c0+k*(y-.7),z-.5),(.15,1.2,.15),mat='dark',lo=False)
def grille(P,x,y0,y1,z0,z1,n=7,s=1): P.box((x,(y0+y1)/2,(z0+z1)/2),(.16,y1-y0,z1-z0),mat='dark',lo=False); [P.box((x+s*.08,y0+(y1-y0)*(i+.5)/n,(z0+z1)/2),(.2,(y1-y0)/n*.42,z1-z0),lo=False,bevel=.03) for i in range(n)]
def mg(T,x,y,z,L,shield=0,lo=True):
    """heavy machine gun that ends at x+L"""
    T.box((x,y,z),(2.6,.55,.7),mat='dark',lo=lo); T.lathe((x+1.2,y,z+.05),(1,0,0),[(0,.3),(L*.42,.3),(L*.42,.15),(L-1.7,.15),(L-1.7,.24),(L-1.2,.24)],12,mat='dark',lo=False); T.lathe((x+1.2,y,z+.05),(1,0,0),[(0,.26),(L-1.2,.17)],4,mat='dark',hi=False); T.box((x+.2,y-.75,z-.1),(1.1,.9,.9),lo=lo); T.box((x,y,z-.7),(.6,.6,1.0),mat='steel',lo=False)
def rocketpod(T,x0,x1,y0,y1,z0,z1,ny,nz,c=(1,0,0)):
    """box of tubes, open in front"""
    T.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0)); sy,sz=(y1-y0)/ny,(z1-z0)/nz; r=min(sy,sz)*.40
    for i in range(ny):
        for j in range(nz): p=(x1,y0+sy*(i+.5),z0+sz*(j+.5)); T.lathe((p[0]-.4,p[1],p[2]),c,[(0,r),(.52,r),(.52,r*.8),(.42,r*.8)],14,mat='steel',lo=False); T.lathe((p[0]-.1,p[1],p[2]),c,[(0,r*.82),(.14,r*.8)],12,mat='dark',lo=False)
    for t in (.15,.5,.85): x=x0+(x1-x0)*t; [T.box((x,y,(z0+z1)/2),(.3,.1,z1-z0+.1),lo=False,bevel=.02) for y in (y0,y1)]; T.box((x,(y0+y1)/2,z1),(.3,y1-y0+.1,.1),lo=False,bevel=.02)
def missile(P,x0,x1,y,z,r,seg=7,mat='paint',nose=3.0,fins=()):
    L=x1-x0; P.lathe((x0,y,z),(1,0,0),[(0,r*.8),(.5,r),(L-nose,r),(L-nose*.4,r*.62),(L,r*.12)],seg,mat=mat,hi=False); P.lathe((x0,y,z),(1,0,0),[(0,r*.75),(.5,r),(L*.3,r),(L*.3,r*1.03),(L*.31,r*1.03),(L*.31,r),(L*.62,r),(L*.62,r*1.03),(L*.63,r*1.03),(L*.63,r),(L-nose,r),(L-nose*.6,r*.84),(L-nose*.25,r*.45),(L,r*.08)],28,mat=mat,lo=False); P.lathe((x0-.1,y,z),(1,0,0),[(0,r*.6),(.15,r*.6)],16,mat='dark',lo=False)
