"""The game's version of design B: a light model, and all the detail of hq.py painted into one picture of it.
blender -b --factory-startup --python gameb.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]      -> <out>_<state>.npz
x right, front at -y, as in hq.py; exportb.py turns and shrinks it for the game"""
import sys, os, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import real, hq; from real import *
state,out,size,*rest=sys.argv[sys.argv.index('--')+1:]; size=int(size); T0=time.time(); DMG={'ok':0,'hurt':1,'dead':2}[state]; rnd=random.Random(11)
class Game(P_):
    """detailed shapes go to the piece named in g; thin things are left out, the light model has them as shapes of its own"""
    def __init__(s): s.parts={}; s.g='slab'; s.text=[]
    def add(s,pts,faces,mat='conc',**k):
        if mat=='mesh' or s.g in ('net','thin'): return
        k['lo']=False; k['hi']=True; k.setdefault('bevel',.12); Part.add(s.parts.setdefault(s.g,Part()),pts,faces,mat=mat,**k)
P=Game(); hq.BOLTS=False; none=lambda *a,**k:None
for n in ('rail','whip','fence','flagpole','ladder'): setattr(hq,n,none)
hq.text=lambda s,at,size,mat='mark',rot=(0,0,0):P.text.append((P.g,s,at,size,mat,rot))
# the radome; damaged it has lost the panels around two hits, in the end it is a burnt shell, broken along its own panels
def shell(r,z_cut=-.35):
    """panels (three corners, still there?) and ribs of the dome, around 0,0,0"""
    import bmesh as bmx; t=bmx.new(); bmx.ops.create_icosphere(t,subdivisions=3,radius=r); q=random.Random(4); F=[]; hits=[(V(d).normalized(),k) for d,k in (((.55,-.75,.35),.34),((-.5,.6,.62),.27))]
    for f in t.faces:
        m=f.calc_center_median(); a=math.atan2(m.y,m.x); d=m.normalized()
        if max(v.co.z for v in f.verts)<z_cut*r+.01: continue
        gone=any((d-h).length<k*q.uniform(.8,1.25) for h,k in hits) if DMG==1 else m.z>r*(.34+.55*math.cos(a-2.2)+.10*math.sin(5*a)) if DMG==2 else False
        F.append(([V((v.co.x,v.co.y,max(v.co.z,z_cut*r))) for v in f.verts],not gone,[tuple(w.co[:] for w in e.verts) for e in f.edges]))
    return F
def radome_(P,c,r):
    c=V(c)
    if DMG<2: P.lathe(c,(0,0,1),[(r*.955*math.sin(a),max(r*.955*math.cos(a),.02)) for a in (math.asin(-.35)+(math.pi/2-math.asin(-.35))*i/16 for i in range(17))],40,mat='black' if DMG else 'white')
    for p,there,E_ in shell(r):
        if there or DMG==1:
            for a,b in E_:                                   # the ribs that hold the panels
                if min(a[2],b[2])>-.35*r: beam(P,c+V(a)*1.002,c+V(b)*1.002,.10,'sheet',4)
        if not there: continue
        m=sum(p,V((0,0,0)))/3; p=[m+(a-m)*.985 for a in p]; P.loft([[c+a*.97 for a in p],[c+a for a in p]],mat='white',bevel=0)
        if DMG==2: p=[m+(a-m)*1.02 for a in p]; P.loft([[c+a*.955 for a in p],[c+a*.963 for a in p]],mat='black',bevel=0)
hq.radome=radome_
hq.b(P); oct_=lambda r_,z:[(60+r_*math.cos(math.pi/4*(i+.5)),37+r_*math.sin(math.pi/4*(i+.5)),z) for i in range(8)]; G=1.0; Zr,Yt,g=21.4,39.4,23.5; H=g+3.6
def wall(x0,x1,y0,y1,z0,z1,i): lo,hi=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,i); return [((*lo[k],z0),(*lo[(k+1)%4],z0),(*hi[(k+1)%4],z1),(*hi[k],z1)) for k in range(4)]
MW,TW,GW=wall(-62,32,-34,58,G,21,8),wall(-44,6,-8,44,Zr,39,6),wall(38,82,10,64,G,g,5)
def hole(g_,q,u,v,r):
    """a shell hole: dark inside, broken edge, bent steel bars"""
    P.g=g_; L=(V(q[1])-V(q[0])).length; K=(V(q[3])-V(q[0])).length; n=11; R=[r*rnd.uniform(.65,1.2) for _ in range(n)]; at=lambda f,e:[onq(q,u+R[i]*f*math.cos(2*math.pi*i/n)/L,v+R[i]*f*math.sin(2*math.pi*i/n)/K,e) for i in range(n)]
    P.loft([at(1.35,.6),at(1.25,.95)],mat='conc2',bevel=.1); P.loft([at(1,.7),at(.95,1.12)],mat='black',bevel=0)
    for i in range(0,n,2): a=onq(q,u+R[i]*.95*math.cos(2*math.pi*i/n)/L,v+R[i]*.95*math.sin(2*math.pi*i/n)/K,1.2); b=onq(q,u+R[i]*.35*math.cos(2*math.pi*i/n+.5)/L,v+R[i]*.35*math.sin(2*math.pi*i/n+.5)/K,1.25); beam(P,a,b,.14,'rust',6)
if DMG: [hole(*q) for q in (('main',MW[0],.86,.34,3.6),('main',MW[1],.5,.5,4.6),('tower',TW[0],.13,.3,2.6),('garage',GW[1],.4,.55,4.2),('main',MW[3],.5,.4,4))]
if DMG==2: [hole(*q) for q in (('main',MW[0],.15,.4,5.5),('main',MW[0],.93,.62,4.5),('tower',TW[0],.62,.55,5),('tower',TW[1],.45,.5,5.5),('main',MW[2],.3,.5,6),('main',MW[1],.82,.45,4),('tower',((-37,-1,39.4),(-1,-1,39.4),(-1,37,39.4),(-37,37,39.4)),.75,.3,5.5),('main',((-53,-25,21.4),(23,-25,21.4),(23,49,21.4),(-53,49,21.4)),.12,.12,6),('garage',((38.5,9.2,20),(81.5,9.2,20),(81.5,9.2,24),(38.5,9.2,24)),.8,.4,2.2))]
if DMG==2: hole('pad',((41,18,26.4),(79,18,26.4),(79,56,26.4),(41,56,26.4)),.74,.66,5.5); P.g='pad'; P.loft([oct_(17,18),oct_(19,g+.3)],mat='conc2',bevel=0)
# --- the light model
LO={}; SH=[]; RAIL=[]; TEAM=[]; INS=.05                   # INS: how much smaller the shadow bodies are; more leaves lit stripes along the edges of the back walls
def poly(g_,F,cen=None,inside=False,smooth=False,tag=''):
    """faces (lists of points), turned away from cen"""
    p=LO.setdefault(g_,Part()); bm=p.lo
    for f in F:
        f=[V(q) for q in f]; n=sum(((f[i]-f[0]).cross(f[i+1]-f[0]) for i in range(1,len(f)-1)),V((0,0,0)))
        if cen is not None and (n.dot(sum(f,V((0,0,0)))/len(f)-V(cen))<0)!=inside: f=f[::-1]
        if tag not in p.tags: p.tags.append(tag)
        vs=[bm.verts.new(q) for q in f]
        for i in range(1,len(f)-1): a=bm.faces.new((vs[0],vs[i],vs[i+1])); a.smooth=smooth; a[p.lay]=p.tags.index(tag)
def body(g_,A,B,top=True,bot=False,shadow=False,skip=(),tag='',smooth=False,C=None):
    """a solid between two outlines; shadow: also a slightly smaller closed one that only throws the shadow"""
    A,B=[V(p) for p in A],[V(p) for p in B]; n=len(A); cen=sum(A+B,V((0,0,0)))/(2*n); F=[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n) if i not in skip]+([B] if top else [])+([A] if bot else [])
    if g_: poly(g_,F,cen,tag=tag,smooth=smooth)
    if shadow: s=[p-V([math.copysign(min(INS,abs(d)),d) for d in p-cen]) for p in A+B]; SH.append((s[:n],s[n:]))
def cube(g_,x0,x1,y0,y1,z0,z1,**k): R_=rect(x0,x1,y0,y1); body(g_,[(*p,z0) for p in R_],[(*p,z1) for p in R_],**k)
def tray(g_,out_,in_,zt,zf,holes=None):
    """top of a building: rim, inner side of the rim, floor (holes: what stands on the floor and hides it)"""
    o,i=rect(*out_),rect(*in_); c=(sum(p[0] for p in i)/4,sum(p[1] for p in i)/4,zt+50); poly(g_,[[(*o[k],zt),(*o[(k+1)%4],zt),(*i[(k+1)%4],zt),(*i[k],zt)] for k in range(4)],(0,0,-999)); poly(g_,[[(*i[k],zt),(*i[(k+1)%4],zt),(*i[(k+1)%4],zf),(*i[k],zf)] for k in range(4)],c,inside=True)
    x0,x1,y0,y1=in_
    if holes: a,b,c_,d=holes; Q=[(x0,x1,y0,c_),(x0,x1,d,y1),(x0,a,c_,d),(b,x1,c_,d)]
    else: Q=[in_]
    poly(g_,[[(*p,zf) for p in rect(*q)] for q in Q],(0,0,-999))
def onwall(g_,q,u0,u1,v0,v1,e0,e1): c=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; body(g_,[onq(q,u,v,e0) for u,v in c],[onq(q,u,v,e1) for u,v in c])
def tub(A,B,k,R,zt,zf): SH.append((A,B,[(*p,zt-.12) for p in rect(*R,k)],[(*p,zf-.3) for p in rect(*R,k)]))
def block_lo(g_,x0,x1,y0,y1,z0,z1,i,zt,**k):
    f=i/(z1-z0); e=.75*math.sqrt(1+f*f); a=rect(x0,x1,y0,y1,-e); b=rect(x0,x1,y0,y1,-e+f*(zt-z0)); body(g_,[(*p,z0-.1) for p in a],[(*p,zt) for p in b],top=False,**k); j=-e+f*(zt-z0); tub([(*p,z0) for p in rect(x0,x1,y0,y1,-e+INS)],[(*p,zt-.12) for p in rect(x0,x1,y0,y1,j+INS)],j+.95,(x0,x1,y0,y1),zt,z1); return (x0+j,x1-j,y0+j,y1-j)
# floor: only what can be seen of it
S_=[(-84,84,-66,-34.5),(-84,-62.6,-34.5,72),(-62.6,84,58.6,72),(32.6,84,-34.5,12),(32.6,38,12,58.6),(82.6,84,8.8,58.6)]; poly('slab',[[(*p,G) for p in rect(*q)] for q in S_],(0,0,-999)); R_=rect(-84,84,-66,72); poly('slab',[[(*R_[k],-1),(*R_[(k+1)%4],-1),(*R_[(k+1)%4],G),(*R_[k],G)] for k in range(4)],(0,0,0),tag='small')
t=block_lo('main',-62,32,-34,58,G,21,8,23.5); tray('main',t,(-53.1,23.1,-25.1,49.1),23.5,Zr,(-44,6,-8,44))
hood=lambda g_,q,u0,w:(onwall(g_,q,u0-.01,u0+w+.01,.72,.79,.7,2.6),onwall(g_,q,u0-.01,u0+w+.01,.50,.56,.7,1.5))
[hood('main',MW[0],u,.085) for u in (.04,.165,.75,.875)]; [hood('main',MW[1],u,.085) for u in (.06,.20)]; [hood('main',MW[3],u,.085) for u in (.08,.24,.40,.60,.76)]
t=block_lo('tower',-44,6,-8,44,Zr,39,6,41.4); tray('tower',t,(-37.2,-.8,-1.2,37.2),41.4,Yt); [onwall('tower',q,.27,.73,.16,.90,.7,1.8) for q in TW[:2]]; [hood('tower',TW[0],u,.14) for u in (.06,.80)]
oc=lambda x,y,r,n,z,a=.5:[(x+r*math.cos(2*math.pi*(i+a)/n),y+r*math.sin(2*math.pi*(i+a)/n),z) for i in range(n)]
body('radome',oc(-20,24,9.6,8,Yt),oc(-20,24,10.4,8,46),top=DMG==2); r=12.55; c=(-20,24,Yt+10.5); N_=14
def ball(f,n,k):
    R=[]
    for j in range(k+1):
        row=[]
        for i in range(n):
            a=2*math.pi*i/n; zt=f(math.cos(a),math.sin(a)); z=-.35*r+(zt+.35*r)*(math.sin(math.pi/2*j/k) if zt>r*.99 else j/k); z=min(z,r*.9999); q=math.sqrt(r*r-z*z); row.append(V((c[0]+q*math.cos(a),c[1]+q*math.sin(a),c[2]+z)))
        R.append(row)
    return R
if DMG<2:
    B_=ball(lambda x,y:r,N_,5); F=[[B_[j][i],B_[j][(i+1)%N_],B_[j+1][(i+1)%N_],B_[j+1][i]] for j in range(len(B_)-1) for i in range(N_)]; poly('radome',[f if (f[2]-f[3]).length>.3 else f[:3] for f in F],c,smooth=True)
else: F=[p for p,there,_ in shell(r) if there]; poly('radome',[[V(c)+a for a in p] for p in F],c,smooth=True); poly('radome_in',[[V(c)+a*.95 for a in p] for p in F],c,inside=True,smooth=True)
SB=ball(lambda x,y:r,8,3) if DMG<2 else None; SH+=[tuple([V(c)+(p-V(c))*.95 for p in SB[j]] for j in range(3))] if SB else []
cube('roof',-22,-14,0,7,Yt,Yt+6); ACS=[(-32,4,Yt,7,6,4.6),(-7,8,Yt,8,6,4.6),(14,40,Zr,9,7,5),(14,28,Zr,7,6,4.6),(-49,8,Zr,5,9,4.6)]; [cube('roof',x-w/2,x+w/2,y-d/2,y+d/2,z,z+h) for x,y,z,w,d,h in ACS]
for a,b,w in (((-32,8,Yt+1.8),(-32,16,Yt+1.8),1.1),((14,24,Zr+1.8),(14,8,Zr+1.8),1.4),((14,8,Zr+1.8),(7,8,Zr+1.8),1.4)): cube('roof',min(a[0],b[0])-w,max(a[0],b[0])+w,min(a[1],b[1])-w,max(a[1],b[1])+w,a[2]-w,a[2]+w)
body('roof',oc(15,-12.4,1.3,6,Zr),oc(15,-12.4,1.3,6,Zr+7.5),top=False); body('roof',oc(-49,-13.6,.8,5,Zr),oc(-49,-13.6,.8,5,Zr+4.6),top=False)
def dish_lo(g_,c,r,a,n):
    c=V(c); a=V(a).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); f=lambda q:r*.34*(q/r)**2; R=lambda q,o:[c+(u*math.cos(2*math.pi*i/n)+w*math.sin(2*math.pi*i/n))*q+a*(f(q)+o) for i in range(n)]; A,B,D=R(r*.55,0),R(r+.2,0),R(r*.5,-.6); m=c+a*99
    poly(g_,[[c,A[i],A[(i+1)%n]] for i in range(n)]+[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)],c-a*99,smooth=True); poly(g_,[[D[i],D[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)]+[[c-a*r*.24,D[i],D[(i+1)%n]] for i in range(n)],m,smooth=True,tag='small'); F=c+a*r*.86
    for i in range(3): t=2*math.pi*i/3+.5; e=u*math.cos(t)+w*math.sin(t); s=a.cross(e)*.16; p=c+e*r*.72+a*f(r*.72); poly(g_,[[p-s,p+s,F+s,F-s],[F-s,F+s,p+s,p-s]],tag='pole')
    body(g_,[F+(u*math.cos(q)+w*math.sin(q))*.8-a for q in (0,1.57,3.14,4.71)],[F+(u*math.cos(q)+w*math.sin(q))*.5+a*1.2 for q in (0,1.57,3.14,4.71)],tag='white')
dish_lo('dish',(15,-13,Zr+10),7.5,(.35,-.70,.62),14); dish_lo('roof',(-49,-14,Zr+6),4.6,(-.3,-.75,.58),9)
# the way in
c0=-15; [body('entry',[(c0+k*13,-62,.9),(c0+k*17,-62,.9),(c0+k*17,-28,.9),(c0+k*13,-28,.9)],[(c0+k*13,-61,8),(c0+k*16,-61,8),(c0+k*16,-28,22.3),(c0+k*13,-28,22.3)],shadow=True,skip=(2,)) for k in (1,-1)]; cube('entry',c0-13,c0+13,-36,-25,18.6,26,bot=True,shadow=True); poly('entry',[[(c0-13,-34.9,.9),(c0+13,-34.9,.9),(c0+13,-34.9,18.6),(c0-13,-34.9,18.6)]],(0,0,0))
# garage and helipad
f=5/(g-G); e=.75*math.sqrt(1+f*f); a=rect(38,82,10,64,-e); b=rect(38,82,10,64,-e+f*24.3); body('garage',[(*p,.9) for p in a],[(*p,25.3) for p in b],top=False,skip=(0,)); j=-e+f*24.3; tray('garage',(38+j,82-j,9.3,64-j),(43.8,76.2,15.8,58.2),25.3,g+.4)
cube('garage',38.5,45.5,8.8,16,.9,21.6); cube('garage',74.5,81.5,8.8,16,.9,21.6); cube('garage',38.5,81.5,9.2,16,20,g+.6,bot=True); cube('garage',45.3,74.7,9.8,11.8,17.6,20,bot=True,top=False); poly('garage',[[(x,y,z) for x,y,z in q] for q in ([(45.5,11,1),(45.5,56,1),(45.5,56,20),(45.5,11,20)],[(74.5,11,1),(74.5,56,1),(74.5,56,20),(74.5,11,20)],[(45.5,56,1),(74.5,56,1),(74.5,56,20),(45.5,56,20)],[(45.5,11,1),(74.5,11,1),(74.5,56,1),(45.5,56,1)],[(45.5,16,20),(74.5,16,20),(74.5,56,20),(45.5,56,20)])],(60,33,10),inside=True,tag='pole'); q=lambda x0,x1,y0,y1,z:[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; SH.append((q(37.7,82.3,16.4,64.3,1),q(38.3+j-.2,81.7-j+.2,16.4,63.7-j+.2,25.1),q(43.5,76.5,17,58.5,25.1),q(43.5,76.5,17,58.5,g-.1))); cube('door',46.3,73.7,11.25,11.9,.2,17.7)
body('pad',oct_(19,g+.3),oct_(21.5,g+2.4),top=False); DMG==2 and body('pad',oct_(17,18),oct_(19,g+.3),top=False,tag='small'); body('pad',oct_(23,g+2.4),oct_(23,H),shadow=True,bot=True); PADS=len(SH)-1
cube('bridge',18,38.5,34,38,H-.8,H-.2,bot=True); body('bridge',[(18.4,26,Zr),(22.4,26,Zr),(22.4,34,H-.6),(18.4,34,H-.6)],[(18.4,26,Zr+.5),(22.4,26,Zr+.5),(22.4,34,H-.1),(18.4,34,H-.1)])
# yard
def sack(x0,x1,y0,y1): body('hesco',[(*p,.9) for p in rect(x0,x1,y0,y1)],[(*p,10) for p in rect(x0,x1,y0,y1)],top=False,shadow=True); body('hesco',[(*p,10) for p in rect(x0,x1,y0,y1)],[(*p,11) for p in rect(x0,x1,y0,y1,2.2)])
sack(-83.6,-76.4,-44,68); sack(-76,34,64.4,71.6)
[body('twall',[(x,-61+p,z) for p,z in pr],[(x+35.6,-61+p,z) for p,z in pr],top=False,skip=(5,)) for x in (-82.8,) for pr in ([(-2.6,.9),(-2.6,1.8),(-.9,3.2),(.9,3.2),(2.6,1.8),(2.6,.9)][::-1],)]; body('twall',[(*p,3) for p in rect(-82.8,-47.2,-61.85,-60.15)],[(*p,16) for p in rect(-82.8,-47.2,-61.65,-60.35)]); cube(None,-82.6,-47.4,-61.6,-60.4,1,15.9,shadow=True)
bagp=[(8,-64),(18,-64),(22,-58),(22,-50)]
for a,b in zip(bagp,bagp[1:]): a,b=V((*a,0)),V((*b,0)); d=(b-a).normalized()*.7; s=V((-d.y,d.x,0)).normalized(); a-=d; b+=d; body('yard',[p+V((0,0,.9)) for p in (a-s*1.2,b-s*1.2,b+s*1.2,a+s*1.2)],[p+V((0,0,5.7)) for p in (a-s*.95,b-s*.95,b+s*.95,a+s*.95)])
for y in (30,14): cube('yard',-77.2,-62.8,y-3.4,y+3.4,1,7.6)
cube('yard',-75.8,-66.2,-34,-10,1,11.2,shadow=True); cube('yard',31.5,37.5,16,24,1,6)
q=random.Random(3)                                          # the same dice as crates() in real.py
for x,y,z,w,d,h,lim in ((14,-42,G,5,3.6,3.2,.2),(14.4,-41.8,G+3.2,4.2,3,2.4,.3),(20,-42.6,G,4.4,4.4,4,.2),(8.6,-41.4,G,3.6,3,2.2,.4)): a=q.uniform(-lim,lim); R_=[(x+X*math.cos(a)-Y*math.sin(a),y+X*math.sin(a)+Y*math.cos(a)) for X,Y in rect(-w/2-.05,w/2+.05,-d/2-.05,d/2+.05)]; body('yard',[(*p,z) for p in R_],[(*p,z+h) for p in R_])
[body('yard',oc(x,y,1.42,7,G),oc(x,y,1.42,7,G+4.2)) for x,y in ((24,-40),(27,-39),(25,-37))]; body('yard',[(*p,.9) for p in rect(31,41,-65,-62)],[(*p,5) for p in rect(31,41,-64,-63)])
def pole(g_,a,b,w,w2=None,n=4): a,b=V(a),V(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); k=d.cross(u); R=lambda p,s:[p+(u*math.cos(2*math.pi*i/n)+k*math.sin(2*math.pi*i/n))*s for i in range(n)]; body(g_,R(a,w),R(b,w if w2 is None else w2),top=False,tag='pole')
for x,y,z,h,a,n in ((-76,-52,G,27,(1,-.3),3),(35,-8,G,27,(.6,-1),3),(-3,-34,26,4,(0,-1),2),(-27,-34,26,4,(0,-1),2)):
    g_='lamp1' if x==35 else 'lamps'; pole(g_,(x,y,z),(x,y,z+h),.42); d=V((*a,0)).normalized(); s=V((-d.y,d.x,0))*(n*1.05); m=V((x,y,z+h)); body(g_,[m-s+d*.3+V((0,0,-.6)),m+s+d*.3+V((0,0,-.6)),m+s+d*1.5+V((0,0,-1.1)),m-s+d*1.5+V((0,0,-1.1))],[m-s+d*.5+V((0,0,.6)),m+s+d*.5+V((0,0,.6)),m+s+d*1.7+V((0,0,.1)),m-s+d*1.7+V((0,0,.1))],bot=True,tag='lampface')
pole('whips',(26,-44,3),(26,-44,45.6),.42,.3,5); [pole('whips',(x,y,z),(x,y,z+h),.30,.08,3) for x,y,z,h in ((-35,35,Yt,26),(-4,35,Yt,30),(-3,30,Yt,20),(76,58,g,22))]; pole('whips',(-33,30,Yt),(-33,30,Yt+24),1.0,.5,3); [pole('whips',(-33-w,30,Yt+z),(-33+w,30,Yt+z),.16,None,3) for w,z in ((3,23),(2.4,20.5),(3,18))]; body('yard',[(*p,.9) for p in rect(23.8,28.2,-46.2,-41.8)],[(*p,3.4) for p in rect(24.7,27.3,-45.3,-42.7)])
if DMG==2:                                                   # bent ribs still standing above the break
    T_=shell(r); up=sorted({tuple(sorted(e)) for p,there,E_ in T_ if not there for e in E_}-{tuple(sorted(e)) for p,there,E_ in T_ if there for e in E_}); on={v for p,there,E_ in T_ if there for e in E_ for v in e}; q=random.Random(9); [pole('whips',V(c)+V(a if a in on else b),V(c)+V(b if a in on else a)*q.uniform(.90,1.04),.22,.16,3) for a,b in up if (a in on)!=(b in on) and q.random()<.6]
rl=lambda a,b,h:RAIL.append((a,b,h)); [rl((23,-25.3,23.5),(c0+13,-25.3,23.5),2.6),rl((c0-13,-25.3,23.5),(-53,-25.3,23.5),2.6),rl((c0-13,-36,26),(c0+13,-36,26),3.2),rl((18.5,34,H-.2),(38.5,34,H-.2),3.6),rl((22.6,38,H-.2),(38.5,38,H-.2),3.6)]
def band(q,u0,u1,v0,v1,e): TEAM.append([onq(q,u,v,e) for u,v in ((u0,v0),(u1,v0),(u1,v1),(u0,v1))])
[band(q,-.004,1.004,.0,.16,.95) for q in TW]; TEAM.append([(c0-13,-36.7,21.2),(c0+13,-36.7,21.2),(c0+13,-36.7,23.5),(c0-13,-36.7,23.5)]); TEAM.append([(45.5,8.95,23),(74.5,8.95,23),(74.5,8.95,24),(45.5,8.95,24)])
GLOW=[]                                                      # what shines at night: (picture, four corners)
def shine(k,q,p=1):
    if rnd.random()<(1,.45,0)[DMG]*p: GLOW.append((k,[tuple(v) for v in q]))
for q,U,w,v0,v1 in ((MW[0],(.04,.165,.75,.875),.085,.56,.72),(MW[1],(.06,.20),.085,.56,.72),(MW[3],(.08,.24,.40,.60,.76),.085,.56,.72),(TW[0],(.06,.80),.14,.50,.72)): [shine('win',[onq(q,u,v,1.0) for u,v in ((u0,v0),(u0+w,v0),(u0+w,v1),(u0,v1))],.8) for u0 in U]
for x,y,z,r in ((-64,-52,1.15,13),(46,-24,1.15,15),(c0,-49,1.15,12),(60,0,1.15,13),(60,37,H+.1,17)): shine('spot',[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z)])
for x,y,z in ((-33,30,Yt+24.3),(-4,35,Yt+30),(76,58,g+22)): [shine('red',[(x-a,y-b,z-1.2),(x+a,y+b,z-1.2),(x+a,y+b,z+1.2),(x-a,y-b,z+1.2)]) for a,b in ((1.2,0),(0,1.2))]
if DMG==2:                                                   # lumps of concrete lying around
    q=random.Random(21); P.g='rubble'
    for x,y,k in ((-50,-38,7),(20,-38,5),(36,12,5),(-20,24,6),(60,4,4),(-40,-20,4)):
        for _ in range(k):
            X,Y,r_=x+q.uniform(-7,7),y+q.uniform(-5,3),q.uniform(1,3); z={-20:46,-40:Zr}.get(x,.9); A=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),z) for a in (2*math.pi*i/5+q.uniform(-.3,.3) for i in range(5))]; B=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,z+r_*q.uniform(.4,.8)) for p in A]; body('rubble',A,B); P.loft([A,B],mat='conc2',bevel=.1)
from mathutils import Matrix
def tilt(names,at,axis,deg):
    M_=Matrix.Translation(at)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-V(at))
    for n in names:
        for bm in (LO[n].lo if n in LO else None,P.parts[n].hi if n in P.parts else None):
            if bm: bm.transform(M_)
# the two big lamps are their own piece, so that one can be bent
if DMG: tilt(['dish'],(15,-12.4,Zr+7.5),'X',14*DMG); tilt(['lamp1'],(35,-8,G),'Y',9*DMG)
if DMG==2:                                                   # the plate has come off its foot: it lies on its front right edge, the rest stands higher, so no part of it sinks into the roof
    d=V((.55,-.84,0)).normalized(); at=V((60,37,g+1.9))+d*21.3; ax=V((0,0,1)).cross(d); tilt(['pad'],at,ax,5); M_=Matrix.Translation(at)@Matrix.Rotation(math.radians(5),4,ax)@Matrix.Translation(-at); SH[PADS]=tuple([M_@V(p) for p in R_] for R_ in SH[PADS])
# --- materials for painting: colour, soft shadow and a little relief, no sun (the sun is the game's)
def bakeize(mats,snow):
    for name,m in mats.items():
        N,K=m.node_tree.nodes,m.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); O=next(n for n in N if n.type=='OUTPUT_MATERIAL')
        def nd(t,**k): n=N.new(t); [setattr(n,a,b) for a,b in k.items()]; return n
        def put(s,v): K.new(v,s) if hasattr(v,'node') else setattr(s,'default_value',v)
        def ma(op,a,b=None,c=None,clamp=False): n=nd('ShaderNodeMath',operation=op,use_clamp=clamp); [put(n.inputs[i],v) for i,v in enumerate((a,b,c)) if v is not None]; return n.outputs[0]
        def mix(f,a,b,mode='MIX'): n=nd('ShaderNodeMix',data_type='RGBA',blend_type=mode); [put(s,v) for s,v in zip([i for i in n.inputs if i.enabled],(f,a,b))]; return [x for x in n.outputs if x.enabled][0]
        E=nd('ShaderNodeEmission')
        if name=='lamp': E.inputs[0].default_value=(.95,.88,.68,1); K.new(E.outputs[0],O.inputs[0]); continue
        link=B.inputs['Base Color'].links; c=link[0].from_socket if link else B.inputs['Base Color'].default_value; geo=nd('ShaderNodeNewGeometry'); sep=nd('ShaderNodeSeparateXYZ'); K.new(geo.outputs['Position'],sep.inputs[0]); nn=nd('ShaderNodeSeparateXYZ'); K.new(geo.outputs['Normal'],nn.inputs[0]); up=nn.outputs[2]
        def noise(s,d,off=0): a=nd('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); K.new(geo.outputs['Position'],a.inputs[0]); a.inputs[1].default_value=(s,s,s); a.inputs[2].default_value=(off,off,off); n=nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=d; K.new(a.outputs[0],n.inputs['Vector']); return n.outputs[0]
        def step(v,a,b): n=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); put(n.inputs[0],v); n.inputs[1].default_value=a; n.inputs[2].default_value=b; return n.outputs[0]
        def ao(d): n=nd('ShaderNodeAmbientOcclusion',samples=4); n.inputs['Distance'].default_value=d; return n.outputs['AO']
        al=B.inputs['Alpha'].links
        if al: under=(.255,.235,.195,1); under=mix(ma('GREATER_THAN',sep.outputs[2],20),under,(.062,.060,.056,1)) if name.startswith('mark') else under; c=mix(al[0].from_socket,under,c)
        if name=='team': c=mix(0,(.23,.22,.20,1),c)
        if name=='glass': c=mix(step(sep.outputs[2],0,45),(.10,.135,.165,1),(.16,.21,.26,1))
        if DMG: k=DMG/2; so=step(noise(.055,7,40),.60-.16*k,.74-.10*k); c=mix(ma('MULTIPLY',so,.55+.35*k),c,(.016,.014,.013,1)); c=mix(ma('MULTIPLY',step(noise(.35,7,90),.55,.72),.25+.3*k),c,(.045,.038,.032,1))
        a=ao(13); f=ma('ADD',.45,ma('MULTIPLY',ma('POWER',a,1.1),.55)); bl=B.inputs['Normal'].links
        if snow: sn=ma('MULTIPLY',ma('MULTIPLY',step(up,.35,.85),step(ma('ADD',noise(.10,6,7),ma('MULTIPLY',a,.25)),.53,.70)),step(a,.25,.55)); c=mix(ma('MULTIPLY',sn,.94),c,(.36,.385,.43,1))
        if bl and bl[0].from_node.type=='BUMP':
            L=(-.42,-.52,.74); d=[]
            for v in (bl[0].from_socket,geo.outputs['Normal']): q=nd('ShaderNodeVectorMath',operation='DOT_PRODUCT'); K.new(v,q.inputs[0]); q.inputs[1].default_value=L; d.append(q.outputs['Value'])
            f=ma('MULTIPLY',f,ma('MINIMUM',ma('MAXIMUM',ma('ADD',1,ma('MULTIPLY',ma('SUBTRACT',d[0],d[1]),.40)),.70),1.25))
        K.new(c,E.inputs[0]); put(E.inputs[1],f); K.new(E.outputs[0],O.inputs[0])
def shadow_(): return np.array([np.array(p)[[i,j,k]] for a in SH for p in [[q[:] for r_ in a for q in r_]] for m in [len(a[0])] for (i,j,k) in [t for L in range(len(a)-1) for i in range(m) for t in ((L*m+i,L*m+(i+1)%m,(L+1)*m+(i+1)%m),(L*m+i,(L+1)*m+(i+1)%m,(L+1)*m+i))]+[(0,i+1,i) for i in range(1,m-1)]+[((len(a)-1)*m,(len(a)-1)*m+i,(len(a)-1)*m+i+1) for i in range(1,m-1)]])
if __name__=='__main__':
    if rest==['shape']: f=f'{out}_{state}.npz'; D=dict(np.load(f)); D['shadow']=shadow_(); np.savez_compressed(f,**D); print('shadow',D['shadow'].shape); sys.exit()   # only the shadow bodies anew
    bpy.ops.wm.read_factory_settings(use_empty=True) if 0 else [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=4 if size>2048 else 10; S.cycles.use_denoising=False; S.view_settings.view_transform='Raw'; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('THREADS','3'))
    mats=look(); ml=list(mats.values())
    for g_,s,at,size_,mat,rot in P.text:
        c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size_; c.align_x=c.align_y='CENTER'; c.extrude=.03; o=bpy.data.objects.new('t',c); S.collection.objects.link(o); o.location=at; o.rotation_euler=rot; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); [setattr(p,'material_index',list(mats).index(mat)) for p in me.polygons]; P.parts[g_].hi.from_mesh(me); bpy.data.objects.remove(o)
    PAIR=dict(radome_in='radome',lamps='yard',lamp1='yard',whips=None); hi={n:obj(p.hi,'hi_'+n,ml,38) for n,p in P.parts.items()}; lo={n:obj(p.lo,n,[],50) for n,p in LO.items()}
    print('light',sum(len(p.lo.faces) for p in LO.values()),{n:len(p.lo.faces) for n,p in LO.items()},'shadow',sum(2*len(a[0])*(len(a)-1)+2*len(a[0])-4 for a in SH),'hi',sum(len(p.hi.faces) for p in P.parts.values()),f'{time.time()-T0:.0f}s',flush=True)
    if rest: 
        S.view_settings.view_transform='Standard'; [setattr(h,'hide_render',True) for h in hi.values()] if 'lo' in rest else bakeize(mats,'snow' in rest); cl=bpy.data.materials.new('clay'); cl.use_nodes=True; n=cl.node_tree.nodes; E=n.new('ShaderNodeEmission'); g_=n.new('ShaderNodeNewGeometry'); mu=n.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY_ADD'; cl.node_tree.links.new(g_.outputs['Normal'],mu.inputs[0]); mu.inputs[1].default_value=(.35,.35,.35); mu.inputs[2].default_value=(.5,.5,.5); cl.node_tree.links.new(mu.outputs[0],E.inputs[0]); bf=n.new('ShaderNodeMix'); bf.data_type='RGBA'; i=[q for q in bf.inputs if q.enabled]; cl.node_tree.links.new(g_.outputs['Backfacing'],i[0]); cl.node_tree.links.new(mu.outputs[0],i[1]); i[2].default_value=(1,0,0,1); cl.node_tree.links.new([q for q in bf.outputs if q.enabled][0],E.inputs[0]); cl.node_tree.links.new(E.outputs[0],next(q for q in n if q.type=='OUTPUT_MATERIAL').inputs[0])
        for o in lo.values(): o.data.materials.append(cl); o.hide_render='lo' not in rest
        S.render.resolution_x,S.render.resolution_y=1100,690; shoot(S,(-2,-2,12),(112,-262,150),52,f'{out}_{state}_{rest[0]}.jpg'); print('VIEW',f'{time.time()-T0:.0f}s'); sys.exit()
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in lo.values()]; bpy.context.view_layer.objects.active=lo['main']; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.001) ; bpy.ops.uv.smart_project(angle_limit=.9,island_margin=.001,area_weight=.2,correct_aspect=True,scale_to_bounds=False); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
    for n,o in lo.items():
        me=o.data; uv=me.uv_layers.active.data; tg=np.empty(len(me.polygons),'i4'); me.attributes['tag'].data.foreach_get('value',tg); nm=LO[n].tags
        for p in me.polygons:
            k={'pole':0,'white':0,'lampface':0,'small':.45}.get(nm[tg[p.index]],.8 if n in('slab','hesco') else 1.0); k=0 if n=='whips' else k*(.15 if p.normal.z<-.9 else 1)
            for l in p.loop_indices: uv[l].uv*=k
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=3/size,margin_method='FRACTION',rotate=True,rotate_method='AXIS_ALIGNED',shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT')
    res={}
    for n,o in lo.items():
        me=o.data; c=np.empty(len(me.loops)*3,'f4'); me.corner_normals.foreach_get('vector',c); u=np.empty(len(me.loops)*2,'f4'); me.uv_layers.active.data.foreach_get('uv',u); tg=np.empty(len(me.polygons),'i4'); me.attributes['tag'].data.foreach_get('value',tg); res.update({n+'_v':np.array([me.vertices[l.vertex_index].co[:] for l in me.loops]).reshape(-1,3,3),n+'_n':c.reshape(-1,3,3),n+'_uv':u.reshape(-1,3,2),n+'_tag':np.array(LO[n].tags)[tg]})
    S.render.bake.use_selected_to_active=True; S.render.bake.margin=4; S.render.bake.use_clear=False; S.render.bake.margin_type='EXTEND'; blank=bpy.data.materials.new('blank'); blank.use_nodes=True; bn=blank.node_tree.nodes.new('ShaderNodeTexImage'); blank.node_tree.nodes.active=bn
    for o in lo.values(): o.data.materials.clear(); o.data.materials.append(blank); o.hide_render=True
    for snow in (0,1):
        if snow: mats=look(); [h.data.materials.__setitem__(i,m) for h in hi.values() for i,m in enumerate(mats.values())]
        bakeize(mats,snow); img=bpy.data.images.new(f'b{snow}',size,size,alpha=True,float_buffer=True); img.colorspace_settings.name='Non-Color'; img.pixels.foreach_set(np.zeros(size*size*4,'f4')); bn.image=img
        for n,o in lo.items():
            src=PAIR.get(n,n)
            if src is None or src not in hi: continue
            S.render.bake.cage_extrusion=.5 if n.startswith('radome') else 1.0 if n in('garage','door','dish') else 1.5
            for h in hi.values(): h.select_set(h is hi[src])
            hi['door'].hide_render=n!='door'
            for q in lo.values(): q.select_set(q is o)
            o.hide_render=False; bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='EMIT'); o.hide_render=True
        px=np.empty(size*size*4,'f4'); img.pixels.foreach_get(px); res[f'img{snow}']=px.reshape(size,size,4)[::-1].astype('f2'); print('baked',snow,f'{time.time()-T0:.0f}s',flush=True)
    res.update(shadow=shadow_(),team=np.array([[q[:] if hasattr(q,'x') else q for q in f] for f in TEAM],'f4'),rail=np.array([(*a,*b,h) for a,b,h in RAIL],'f4'),glow=np.array([q for _,q in GLOW],'f4').reshape(-1,4,3),glowk=np.array([k for k,_ in GLOW],'U8'))
    np.savez_compressed(f'{out}_{state}.npz',**res); print('DONE',f'{time.time()-T0:.0f}s')
