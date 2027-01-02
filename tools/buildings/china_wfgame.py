"""The game's version of the Chinese war factory (design B of china_factory.py, the arsenal behind a city gate): a light model with all the detail painted into one picture.
Balcony posts, battlements, trusses, the switchyard's steel and its fence are flat see-through pictures (tiles).
blender -b --factory-startup --python china_wfgame.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py; china_exportwf.py makes the game's files"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as L; from lowkit import *; import real, bmesh, industry as I, china_hq as Q, china_factory as C; from china_hq import grow, sides, walls, length
M.update(pane=('metal',(44,52,56),(30,36,40),.3,.2),tankg=('metal',(92,100,67),(70,79,49),.7,.05),tankb=('metal',(150,148,138),(118,116,108),.6,.2)); kit.MATS[:]=list(M); DOWN=(0,0,-9999); PI=math.pi; DEAD=DMG==2
at=lambda r,z:[(*p[:2],z) for p in r]; c=-27; X0,X1,Y0,Y1=-84,84,-72,66; add0=Game.add
def add(s,pts,faces,mat='conc',**k):
    if mat=='tyre' or (s.g in ('conv','pipes') and mat in ('rust','steel') and len(pts)<9): return      # tyre marks turn into dots; legs are shapes of their own
    add0(s,pts,faces,mat='pane' if mat=='glass' else mat,**k)
Game.add=add
# --- the detailed model: the approved design, in pieces, without what is too thin for the game's picture
for m in (Q,C,I,real):
    for k in ('whip','cable','wires','path','ladder','camera','speakers','flood','flagpole','xrail','gallery','cowl','walllamp','cloth','horns','worker','light','rail','fence','lattice','truss','merlons','welders','text'):
        if hasattr(m,k): setattr(m,k,text if k=='text' else none)
def split(src,S):
    for a,n in S:
        assert src.count(a)==1,(a,src.count(a)); ind=a[:len(a)-len(a.lstrip())]; src=src.replace(a,f"{ind}P.g='{n}'\n"+a if ind else f"P.g='{n}'; "+a)
    return src
I.oiltank.__globals__['hoop']=real.hoop; s_=inspect.getsource(I.oiltank).split('\n'); exec(compile('\n'.join(l for l in s_ if not l.startswith('    m=34')),'oil','exec'),I.__dict__); C.oiltank=I.oiltank
def repair_(P,x,y,w=15,d=12): bx(P,x-w,x+w,y-d,y+d,G-.2,G+.5,'dsteel',.1); bx(P,x-w+1.5,x+w-1.5,y-d+1.5,y+d-1.5,G+.4,G+.8,'belt',.05); [bx(P,x-w+2,x+w-2,y+k*6-2.6,y+k*6+2.6,G+.8,G+1.1,'steel',.05) for k in (1,-1)]; [bx(P,x-w+2*w*i/14,x-w+2*w*(i+.5)/14,y+k*(d-.5)-.5,y+k*(d-.5)+.5,G+.5,G+.62,'yel',0) for i in range(14) for k in (1,-1)]
C.repair=repair_; C.Camp=lambda:P
run_=lambda f,S:exec(compile(split(inspect.getsource(f),S),f.__name__,'exec'),C.__dict__)
run_(C.base,[('    apron(','slab'),('    wallcap(','walls')]); run_(C.front,[('repair(P','slab') if 0 else ('bags(P,[(-66','bags')])
run_(C.b,[('    arcp=[','gate'),('sign(P,c','sign'),('    for k in (1,-1): cloth(','gate'),('    r=rect(c-27','tow'),('tiled(P,grow(r2,5)','top'),('emblem(P,(c,-39.9','emb'),('radar(P,c+27','radar'),('    # long hall','hall'),('f=6; [slope(P,a_,b_','roof'),('brackets(P,R,33.8','hall'),('    l=rect(xm-f','lant'),('    [cowl(','dorm'),('    z=30; [belt(','belt'),('bx(P,13,69,-28','slab'),('    for x in (13.5,40.5,68):','posts'),('crane(P,14,40','cra0'),('crane(P,41,67.5','cra1'),
  ('    # coal power','power'),('[chimney(P,x,51','chim'),('poster(P,20','power'),('coalheap(P,77,50','coal'),('conveyor(P,(77','conv'),('oiltank(P,76.4,20','oil'),('pipes(P,[(10,40','pipes'),('    front(P)','slab'),('switchyard(P,62','yards'),('plates(P,2,','plates'),('barrels_(P,4,','stuff'),('watch(P,-74','watch0')])
src=inspect.getsource(C.b) if 0 else None
_,CARS,_=C.b(); B=34.5
[setattr(v,'co',v.co+V((-3.5,-1,0))) for v in P.parts['plates'].hi.verts]      # room for the repair crane beside its pad
# what the design leaves open: the hall's front gable above the gate; the hall behind the gate is deeper here, so that a tank fits behind the closed doors; the furnace mouth where the buckets come out
P.g='hall'; P.side([(-62,30),(8,30),(8,33),(-21,46.4),(-33,46.4),(-62,33)],-15,-14,mat='lime',bevel=0)
bm=P.parts['hall'].hi; bmesh.ops.delete(bm,geom=[v for v in bm.verts if -61<v.co.x<7 and 11.9<v.co.y<13.1],context='VERTS')
P.g='inner'; bx(P,-58,4,-16,21,G-.2,G+.1,'tarmac',0); bx(P,-58,4,20.5,21.5,G,33,'mortar',0); [bx(P,a,b,-16,21,G,33,'mortar',0) for a,b in ((-59,-57.5),(3.5,5))]; [bx(P,x,x+.9,19.8,20.6,G,33,'rust',.05) for x in (-50,-39,-28,-17,-6)]; bx(P,-58,4,19.6,20.6,12,13.4,'rust',.05); [bx(P,x,x+5,17.4,20.5,G,G+4,m,.1) for x,m in ((-46,'green'),(-14,'tan'))]
FX,FZ=34.7,24.5; P.g='mouth'; bx(P,FX-4.6,FX+4.6,34.2,38.5,12.2,FZ-.2,'rust',.1); bx(P,FX-3.5,FX+3.5,34.0,34.3,13.2,FZ-1.4,'lit',0); [bx(P,FX+k*4.1-.5,FX+k*4.1+.5,33.9,34.4,12.2,FZ-.2,'dsteel',.05) for k in (1,-1)]
def put(v,g_,col):
    """a vehicle of ours as part of the detailed model; col: colour of the painted faces"""
    parts,names,at_,ang=v; P.g=g_; k,s=math.cos(ang),math.sin(ang); NM=dict(paint=col,rubber='black',steel='dsteel',glass='glass',dark='black',canvas=col,red=col,yellow='yel',bare='steel',lamp='white',hazard='yel'); box=[]
    for p in parts.values():
        D={}
        for f in p.hi.faces: D.setdefault(NM[names[f.material_index]],[]).append([(at_[0]+q.co.x*k-q.co.y*s,at_[1]+q.co.x*s+q.co.y*k,at_[2]+q.co.z) for q in f.verts])
        for m,F in D.items():
            pts=[];fc=[]
            for f in F: fc.append(list(range(len(pts),len(pts)+len(f)))); pts+=f
            P.add(pts,fc,mat=m,bevel=0); box+=pts
    a=np.array(box); print(g_,'box',a.min(0).round(1).tolist(),a.max(0).round(1).tolist())
t_=CARS[2]; put(({'CHASSIS':t_[0]['CHASSIS']},*t_[1:]),'hull','tankg'); put(({k:v for k,v in t_[0].items() if k!='CHASSIS'},*t_[1:]),'turret','tankg'); [put(v,'hull',m) for v,m in zip(CARS[3:],('tankg','tankg','tankb'))]; P.g='slab'
# --- light model
def quad(g_,*q,cen=None,**k): poly(g_,[list(q)],cen or DOWN,**k)
def ring(g_,a,za,b,zb,cen=None,skip=(),**k): cen=cen or [sum(p[i] for p in a)/len(a) for i in (0,1)]; n=len(a); poly(g_,[[(*a[i],za),(*a[(i+1)%n],za),(*b[(i+1)%n],zb),(*b[i],zb)] for i in range(n) if i not in skip],(*cen,(za+zb)/2) if abs(za-zb)>.6 else DOWN,**k)
def cap(g_,r,z): poly(g_,[at(r,z)],DOWN)
def sh(*R): SH.append(tuple([V(p) for p in r] for r in R))
def roof(g_,lo,z0,hi,z1,up=1.0,fr=1.3,o=.4,small=False,shadow=True):
    """a tiled roof with lifted corners and a dark edge"""
    n=len(lo); m_=[sum(p[k] for p in lo)/n for k in (0,1)]; cen=(*m_,z0-40); F=[]; lo=grow(lo,.35)
    for i in range(n):
        a,b,a2,b2=V(lo[i]),V(lo[(i+1)%n]),(*hi[i],z1+o),(*hi[(i+1)%n],z1+o); e=[(*a,z0+o+up*.3),(*b,z0+o+up*.3)] if small else [(*a,z0+o+up*.8),(*a.lerp(b,.16),z0+o),(*a.lerp(b,.84),z0+o),(*b,z0+o+up*.8)]; pt=math.dist(a2,b2)<.3
        F+=[[e[0],e[1],a2]] if small and pt else [[e[0],e[1],b2,a2]] if small else [[e[0],e[1],a2],[e[1],e[2],a2],[e[2],e[3],a2]] if pt else [[e[0],e[1],a2],[e[1],e[2],b2,a2],[e[2],e[3],b2]]
        m=V(m_); dn=lambda q:(*(V(q[:2])+(m-V(q[:2])).normalized()*.5),q[2]-fr); poly(g_,[[p,q,dn(q),dn(p)] for p,q in zip(e,e[1:])],(*m,z0))
    poly(g_,F,cen)
    if shadow: sh(at(grow(lo,-1.0),z0+.2),at(hi if min(math.dist(hi[0],hi[1]),math.dist(hi[1],hi[2]))>.5 else grow(hi,.3),z1))
CUT_=lambda k,q:CUTS.append((k,[tuple(V(p)) for p in q]))
def both(k,q): CUT_(k,q); CUT_(k,[q[i] for i in (1,0,3,2)])
def rail(k,r,z,h,two=False): [(both if two else CUT_)(k[i%2] if len(k)==2 else k[0],[(*a,z),(*b,z),(*b,z+h),(*a,z+h)]) for i,(a,b) in enumerate(sides(r))]
def team(r,z0,z1,k=None): TEAM.extend([[(*a,z0),(*b,z0),(*b,z1),(*a,z1)] for i,(a,b) in enumerate(sides(r)) if k is None or i in k])
# gate: stone block with the arch; the wall leans back
gy=lambda z:-44.62+3*(z-1)/29; gx=lambda k,z:c+k*(37.6-3*(z-1)/29); ZT=30.3; W_=lambda x,z:(x,gy(z),z); ARC=[(c+16,12.)]+[(c+16*math.cos(PI*i/6),12+10*math.sin(PI*i/6)) for i in range(1,6)]+[(c-16,12.)]; F0=(c,0,15)
for k in (1,-1): quad('gate',(gx(k,.9),gy(.9),.9),(c+k*16,gy(.9),.9),(c+k*16,gy(ZT),ZT),(gx(k,ZT),gy(ZT),ZT),cen=F0); quad('gate',(gx(k,.9),gy(.9),.9),(gx(k,ZT),gy(ZT),ZT),(gx(k,ZT),-15.02,ZT),(gx(k,.9),-15.02,.9),cen=F0); quad('gate',(gx(k,.9),-15.02,.9),(c+k*33.5,-15.02,.9),(c+k*33.5,-15.02,ZT),(gx(k,ZT),-15.02,ZT),cen=(c,-30,15)); quad('gate',(c+k*16,gy(.9),.9),(c+k*16,-15.6,.9),(c+k*16,-15.6,12),(c+k*16,gy(12),12),cen=(c,-30,8),inside=True)
poly('gate',[[W_(*a),W_(*b),W_(b[0],ZT),W_(a[0],ZT)] for a,b in zip(ARC,ARC[1:])],F0); poly('gate',[[(a[0],gy(a[1]),a[1]),(b[0],gy(b[1]),b[1]),(b[0],-15.6,b[1]),(a[0],-15.6,a[1])] for a,b in zip(ARC,ARC[1:])],(c,-30,8),inside=True)
r=rect(c-27,c+27,-37,-20); r1=grow(r,-2.35); g0=rect(gx(-1,ZT),gx(1,ZT),gy(ZT),-15.02); ring('gate',g0,ZT,r1,ZT)
for k in (1,-1): a,b=sorted((c+k*16.5,c+k*36.6)); w=sorted((c+k*16.5,c+k*33.8)); sh(at(rect(a,b,-43.6,-17.5),1),at(rect(*w,-40.8,-17.5),30))
sh(at(rect(c-16.4,c+16.4,-41.2,-17.5),22.6),at(rect(c-16.4,c+16.4,-40.8,-17.5),30)); cube('sign',c-18.2,c+18.2,-43.5,-41.5,24.6,30.1,bot=True,skip=(2,))
MR=grow(rect(-61,7,-41,-17),.6)
for e in (0,-1.5): rail(('mer','mers'),grow(MR,e),30,4.35,True)
for (a,b),(a2,b2),k in zip(sides(MR),sides(grow(MR,-1.5)),('mert','merts')*2): CUT_(k,[(*a,34.33),(*b,34.33),(*b2,34.33),(*a2,34.33)])
for k in (1,-1): TEAM.append([(c+k*26-3.2,-44.95,7),(c+k*26+3.2,-44.95,7),(c+k*26+3.2,-43.2,26),(c+k*26-3.2,-43.2,26)]); CUT_('star',[(c+k*26-1.9,-44.0,19.2),(c+k*26+1.9,-44.0,19.2),(c+k*26+1.9,-43.6,23),(c+k*26-1.9,-43.6,23)])
# gate tower
r2=grow(r,-5.4); r3=grow(r2,-1.15); e=grow(r,-4.35); ring('tow',r1,ZT-.1,r1,43.4); rail(('gal','gals'),r,30.3,12.3); roof('tow',grow(r,5),43.6,grow(r,-5),49.6,1.5); ring('tow',e,49.3,e,50.55); ring('tow',e,50.55,r3,50.55); ring('tow',r3,50.5,r3,60.4); sh(at(grow(r1,-.3),30.4),at(grow(r1,-.3),43)); sh(at(grow(r3,-.3),49.8),at(grow(r3,-.3),60.2))
NC=len(CUTS); rail(('gal2','gal2s'),r2,50.5,9.4); NS=len(SH),len(TEAM); roof('top',grow(r2,5),60.6,rect(c-17,c+17,-28.6,-28.4),71,1.8); team(grow(r2,.65),57.95,59.5); cube('top',c-18,c+18,-29.65,-27.35,70.7,73.1)
for k in (1,-1): poly('top',[[(c+k*17,-28.5+y,72),(c+k*20.5,-28.5+y,72.6),(c+k*21.5,-28.5+y,76.4),(c+k*19,-28.5+y,75),(c+k*17,-28.5+y,74)] for y in (-.7,.7)],(c,-28.5,74)); poly('top',[[(c+k*a,-29.2,z),(c+k*a,-27.8,z),(c+k*b,-27.8,w),(c+k*b,-29.2,w)] for a,z,b,w in ((20.5,72.6,21.5,76.4),(21.5,76.4,19,75),(19,75,17,74))],(c+k*19,-28.5,73.6))
NE=len(SH),len(TEAM); u=V((0,-1,.05)).normalized(); w=V((0,.05,1)).normalized(); R_=lambda q,d:[tuple(V((c,-39.9,55))+u*d+V((q*math.cos(PI*(i+.5)/5),0,0))+w*q*math.sin(PI*(i+.5)/5)) for i in range(10)]; body('emb',R_(4.85,-.3),R_(4.85,.62),bot=True); pole('whips',(c,-39.4,46),(c,-39.4,52),.3,None,3)
x,y=c+27,-22; ca,sa=math.cos(.4),math.sin(.4); rf=lambda X,Y,Z:(x+X*ca-(Y+Z*.2)*sa,y+X*sa+(Y+Z*.2)*ca,36.3+Z); q=lambda Z:[rf(X,Y,Z) for X,Y in ((-5.6,-1.45),(5.6,-1.45),(5.6,.7),(-5.6,.7))]; body('radar',q(-.1),q(6.9),bot=True); body('radar',oc(x,y,2.3,5,30.3),oc(x,y,2.3,5,36.2),top=False)
def horn(x,y,z,h,L_):
    pole('whips',(x,y,z),(x,y,z+h),.45,None,3,'rust')
    for q,a in L_:
        d=V(a).normalized(); c_=V((x,y,z+h-q)); e1=d.cross(V((0,0,1))).normalized(); e2=d.cross(e1); A,B_=[[c_+d*t+(e1*math.cos(PI*i/2+.78)+e2*math.sin(PI*i/2+.78))*r_ for i in range(4)] for t,r_ in ((.1,.6),(2.9,2.2))]; poly('whips',[[A[j],A[(j+1)%4],B_[(j+1)%4],B_[j]] for j in range(4)],c_+d*1.5,tag='armour',smooth=True); poly('whips',[[B_[j],B_[(j+1)%4],c_+d*1.3] for j in range(4)],c_+d*4,inside=True,tag='pole')
HN=((.5,(-.7,-1,-.12)),(.5,(.8,-.8,-.12)),(4.0,(.1,-1,-.12)),(4.0,(1,.5,-.12))); horn(62,-67,G,20,HN); [horn(c+k*29,-38,30.3,9,HN[:2]) for k in (1,-1)]
# long hall
u0,u1,v0,v1=-62,8,-15,58; xm=-27; f=6; H_=lambda e,z:[(u1+e,v0,z),(u1+e,v1+e,z),(u0-e,v1+e,z),(u0-e,v0,z)]
for (a,za),(b,zb) in (((.75,.9),(.75,12.8)),((.75,12.8),(.02,12.8)),((.02,12.8),(.02,34.4))): A,B_=H_(a,za),H_(b,zb); poly('hall',[[A[i],A[i+1],B_[i+1],B_[i]] for i in range(3)],(xm,20,(za+zb)/2) if zb-za>1 else DOWN)
for p in ((u1,v1),(u0,v1)): body('hall',oc(*p,1.95,6,.9),oc(*p,1.5,6,33.5),top=False)
poly('hall',[[(u0,y,34.2),(u1,y,34.2),(xm+f,y,46.6),(xm-f,y,46.6)] for y in (-15.05,58.05)],(xm,20,40)); quad('hall',(u0-.75,-15.05,12),(u1+.75,-15.05,12),(u1+.75,-15.05,34.4),(u0-.75,-15.05,34.4),cen=(xm,20,33))
pf=lambda t,k,o=.45:(xm+k*(f+33*(1-t)),34+13*t**1.3+.9*(1-t)**2+o); ts=(0,.45,1); YA,YB=-15,61
for k in (1,-1):
    e=[pf(t,k) for t in ts]; poly('roof',[[(a[0],YA,a[1]),(b[0],YA,b[1]),(b[0],YB,b[1]),(a[0],YB,a[1])] for a,b in zip(e,e[1:])],(xm,20,-60)); a=e[0]; quad('roof',(a[0],YA,a[1]),(a[0],YB,a[1]),(a[0]-k*.4,YB,a[1]-1.3),(a[0]-k*.4,YA,a[1]-1.3),cen=(xm,20,30)); [poly('roof',[[(p[0],y,p[1]),(q[0],y,q[1]),(q[0],y,q[1]-1.9),(p[0],y,p[1]-1.9)] for p,q in zip(e,e[1:])],(xm,20,36)) for y in (YA,YB)]
l=rect(xm-f-.05,xm+f+.05,-13,59.05); ring('lant',l,46.5,l,51.4)
for k in (1,-1): quad('lant',(xm+k*8.5,-14,51.3),(xm+k*8.5,61,51.3),(xm,61,55.4),(xm,-14,55.4),cen=(xm,20,0)); quad('lant',(xm+k*8.5,-14,51.3),(xm+k*8.5,61,51.3),(xm+k*8,61,50.3),(xm+k*8,-14,50.3),cen=(xm,20,50))
poly('lant',[[(xm-8.4,y,51),(xm+8.4,y,51),(xm,y,55.2)] for y in (-13.6,60.6)],(xm,20,52))
gs=lambda Q_,y0,y1:sh(*[[(x,y,z) for x,z in Q_] for y in (y0,y1)])
NR=len(SH); gs([(u0-3,34.1),(u0-3,34.6),(xm-20,39.6),(xm-f-.5,46.5),(xm-f-.5,34.1)],-14.5,57) if 0 else None
for k in (1,-1): [gs([(xm+k*a,z) for a,z in ((5.4,34.2),(5.4,46.6),(20.8,39.1),(38.0,34.4))][::k],*y_) for y_ in (((-14.6,7),(42,57.5)) if DEAD and abs(xm+k*21+6)<17 else ((-14.6,57.5),))]
gs([(xm-5.3,34.3),(xm+5.3,34.3),(xm+5.3,51),(xm,54.6),(xm-5.3,51)],-12.6,57.5)
for a,b in ((u0+.4,u0+3.5),(u1-3.5,u1-.4)): sh(at(rect(a,b,-14.7,21.9),1),at(rect(a,b,-14.7,21.9),33.9))
sh(at(rect(u0+.5,u1-.5,22,57.5),1),at(rect(u0+.5,u1-.5,22,57.5),33.8)); TR=len(TEAM); a=[(xm-1,54.9),(xm-1,56.3),(xm+1,56.3),(xm+1,54.9)]; TEAM.extend([[(a[i][0],-14.1,a[i][1]),(a[i][0],61.1,a[i][1]),(a[i+1][0],61.1,a[i+1][1]),(a[i+1][0],-14.1,a[i+1][1])] for i in range(3)]+[[(xm-1,y,54.9),(xm+1,y,54.9),(xm+1,y,56.3),(xm-1,y,56.3)] for y in (-14.1,61.1)])
for i in range(TR,len(TEAM)):                                # the ridge looks outwards
    q=[V(p) for p in TEAM[i]]; n_=(q[1]-q[0]).cross(q[2]-q[0]); m_=sum(q,V((0,0,0)))/4; n_.dot(m_-V((xm,23.5,55.4)))<0 and TEAM.__setitem__(i,TEAM[i][::-1])
h=rect(-57.5,3.5,-15.6,20); poly('inner',[[(*h[i],1.1),(*h[(i+1)%4],1.1),(*h[(i+1)%4],33),(*h[i],33)] for i in (1,2,3)]+[at(h,1.1)],(c,0,15),inside=True)
COWL=[(xm+k*20,y,39.2) for y in (0,18,36,50) for k in (1,-1)]
for x,y,z in COWL: A,B_=oc(x,y,1.1,5,z),oc(x,y,1.95,5,z+3.0); poly('whips',[[A[i],A[(i+1)%5],B_[(i+1)%5],B_[i]] for i in range(5)],(x,y,z+1),tag='rust',smooth=True); poly('whips',[[B_[i],B_[(i+1)%5],(x,y,z+4.9)] for i in range(5)],(x,y,z),tag='rust',smooth=True)
for y in (8,26,44):
    for k in (1,-1):
        X=lambda t,e,z:(xm+k*(33.05-e),y+t,z); w=(xm+k*26,y,38); poly('dorm',[[X(-3,0,35.6),X(3,0,35.6),X(3,0,39.7),X(0,0,41.4),X(-3,0,39.7)]],w); poly('dorm',[[X(t,0,35.6),X(t,7,39.7),X(t,0,39.7)] for t in (-3,3)],w); poly('dorm',[[X(t,-1.1,39.5),X(0,-1.1,42.3),X(0,9,42.3),X(t,9,39.5)] for t in (-4,4)],w)
# two open lines
PX,PY=(13.5,40.5,68),(-27,-7,13,32)
for x in PX:
    for y in PY: cube('posts',x-1.15,x+1.15,y-1.15,y+1.15,.9,30,top=False); x>14 and cube('posts',x-2.05,x+2.05,y-2.05,y+2.05,.9,3.3)
    cube('posts',x-1.2,x+1.2,-28.3,33,29.5,31.55,bot=True,skip=(2,)); sh(at(rect(x-.9,x+.9,-28,32.8),29.7),at(rect(x-.9,x+.9,-28,32.8),31.4)); [sh(at(rect(x-.9,x+.9,y-.9,y+.9),1),at(rect(x-.9,x+.9,y-.9,y+.9),29.65)) for y in PY]; team(rect(x-1.3,x+1.3,-28.45,33),29.9,31.15,(0,1,3))
[both('truss',[(13.5,y,27.2),(68,y,27.2),(68,y,30),(13.5,y,30)]) for y in (-27,32)]
NK=[]
for i,(x0,x1,y,at_,dr) in enumerate(((14,40,-6,27,21),(41,67.5,12,54,23))):
    n=f'cra{i}'; z=31.5; a=len(SH); [cube(n,x0,x1,y+k*2.6-.8,y+k*2.6+.8,z-.05,z+2.85,bot=True,shadow=True) for k in (1,-1)]; NK.append(range(a,len(SH))); cube(n,at_-3.05,at_+3.05,y-3.55,y+3.55,z+2.75,z+5.3); cube(n,at_-1.85,at_+1.85,y-1.65,y+1.65,z+5.2,z+7.05)
    pole('whips',(at_,y,z),(at_,y,dr+7) if not (DEAD and i==0) else (at_,y,z-.5),.35,None,3,'dsteel'); i==0 and DEAD or cube('whips',at_-1.3,at_+1.3,y-1.3,y+1.3,dr+5,dr+7.2,bot=True,tag='yel')
[cube('belt',x-9.55,x+9.55,-27.1,33.1,.9,1.95) for x in (27,54)]
def hull(x,y,full=False):
    """tank on the line, facing the front"""
    body('hull',[(x-8.3,y-13.4,2.4),(x+8.3,y-13.4,2.4),(x+8.3,y+13.2,2.4),(x-8.3,y+13.2,2.4)],[(x-8.3,y-14.0,7.4),(x+8.3,y-14.0,7.4),(x+8.3,y+13.4,7.4),(x-8.3,y+13.4,7.4)]); body('hull',[(x-7.2,y-12.6,7.3),(x+7.2,y-12.6,7.3),(x+7.2,y+12.6,7.3),(x-7.2,y+12.6,7.3)],[(x-6.6,y-6,8.9),(x+6.6,y-6,8.9),(x+6.6,y+12.2,8.9),(x-6.6,y+12.2,8.9)]); sh(at(rect(x-7.6,x+7.6,y-12.6,y+12.4),2.5),at(rect(x-7.6,x+7.6,y-12.6,y+12.4),7.2))
[hull(x,y) for x,y in ((27,-17),(27,15),(54,-14),(54,16))]; T_=((-3,-8),(3,-8),(6.4,-4),(6,7),(4,9),(-4,9),(-6,7),(-6.4,-4)); body('turret',[(27+a,-17+b,8.8) for a,b in T_],[(27+a*.8,-17+b*.82,12.9) for a,b in T_]); pole('turret',(27,-24,11),(27,-41,11),.62,None,4,'tankg')
for X,Y,s in ((54,-10,1),(27,17,1)):
    for i,j,d in ((-5,-14,2),(6,-14,-2),(-5,14,2),(6,14,-2)): x,y=X-j,Y+i; b=V((X-j*.52,Y+i+d,8.5)); s_=V((x,y,4.6)); e=s_.lerp(b,.42); e.z=14; pole('whips',(x,y,G),(x,y,4.8),1.5,1.1,3,'dsteel'); pole('whips',s_,e,1.0,.9,3,'robot'); pole('whips',e,b,.8,.4,3,'robot')
# power station, chimneys
p_=rect(14,70,38,62); q=grow(p_,1.0); ring('power',q,.9,q,B-.2); roof('power',rect(11,73,35,65),B-.6,rect(17,67,41,59),B+4.2,.9); cap('power',rect(17,67,41,59),B+4.62); sh(at(rect(14.5,69.5,38.5,61.5),1),at(rect(14.5,69.5,38.5,61.5),B-.5)); CH=(25,42,59)
for i,x in enumerate(CH):
    n='chimb' if DEAD and i==1 else 'chim'; z0=B-1; top=z0+47 if n=='chim' else 63; R=lambda z:3.9*(1-.34*(z-z0)/47)+.1; A=len(SH); body(n,oc(x,51,R(B+4),8,B+4.5),oc(x,51,R(top),8,top),smooth=True); sh(oc(x,51,R(B+4)-.5,6,B+3.6),oc(x,51,R(top)-.5,6,top-.4))
    for t in (.62,.90)[:2 if n=='chim' else 0]: e=R(z0+47*t)+1.75; body(n,oc(x,51,e,8,z0+47*t-.1),oc(x,51,e,8,z0+47*t+.35),bot=True)
if DEAD:                                                     # the middle chimney is broken off
    bm=P.parts['chim'].hi; bmesh.ops.delete(bm,geom=[v for v in bm.verts if 33.5<v.co.x<50.5],context='VERTS'); P.g='chimb'; I.chimney(P,42,51,B-1,47,3.9,None); b2=P.parts['chimb'].hi; bmesh.ops.delete(b2,geom=[v for v in b2.verts if v.co.z>63.6],context='VERTS')
cube('mouth',FX-4.65,FX+4.65,34.0,37.2,12.15,FZ-.15,bot=True,skip=(2,)); [pole('whips',a,b,.35,None,3,'rust') for a,b in (((FX,36.5,23.7),(FX,20.5,23.7)),((FX,20.5,23.7),(FX-4,17.8,23.7)),((FX-4,17.8,23.7),(7.5,17.8,23.7)))]; pole('whips',(13.5,17.8,23.7),(13.5,17.8,30),.3,None,3,'rust')
# coal, conveyor, oil, pipes
for x,y,r_,h_ in ((77,50,5.6,8),(77,37,5,6)): A,B_=[[(x+r_*q*math.cos(2*PI*i/7),y+r_*.8*q*math.sin(2*PI*i/7),G+h_*z) for i in range(7)] for q,z in ((1.12,0),(.55,.68))]; poly('coal',[[A[i],A[(i+1)%7],B_[(i+1)%7],B_[i]] for i in range(7)]+[[B_[i],B_[(i+1)%7],(x,y,G+h_+.2)] for i in range(7)],(x,y,0),smooth=True)
a,b=V((77,44,4)),V((69,44,32)); d=(b-a).normalized(); s=V((0,1,0)); w=s.cross(d)*-1; q=lambda p:[p-s*2.25-w*.1,p+s*2.25-w*.1,p+s*2.25+w*2.0,p-s*2.25+w*2.0]; A,B_=q(a),q(b); up=V((0,0,1)); A,B_=[[p-s*2.25-up*.7,p+s*2.25-up*.7,p+s*2.25+up*3.3,p+up*4.2,p-s*2.25+up*3.3] for p in (a,b)]; body('conv',A,B_,bot=True); pole('whips',(73,46,G),(73,46,17),.35,None,3,'rust'); pole('whips',(73,42,G),(73,42,17),.35,None,3,'rust')
for y in (20,7): body('oil',oc(76.4,y,5.05,10,.9),oc(76.4,y,5.05,10,13.3),top=False,smooth=True); A=oc(76.4,y,5.05,10,13.3); poly('oil',[[A[i],A[(i+1)%10],(76.4,y,15.3)] for i in range(10)],DOWN); sh(oc(76.4,y,4.6,7,1),oc(76.4,y,4.6,7,12.9))
cube('pipes',8,15,36.2,43.8,22.7,25.3,bot=True,skip=(1,3)); cube('pipes',74.2,77.8,24.5,32.8,8,10,bot=True); cube('pipes',67.2,74.3,29.2,32.8,8,10,bot=True); cube('pipes',67.2,70.8,32.8,38,8,10,bot=True); [pole('whips',(x,y,G),(x,y,8.2),.4,None,3,'steel') for x,y in ((74.6,28),(77.4,28),(69,31))]
# wall around, watch tower
WP=[(-82.3,-20),(-82.3,64.3),(82.3,64.3),(82.3,-4)]
for i,(a,b) in enumerate(zip(WP,WP[1:])):
    A_,B2=V(a),V(b); d=(B2-A_).normalized(); o=V((d.y,-d.x)); ext=lambda p,e:p-d*(e if i==1 else 0) if p==A_ else p+d*(e if i==1 else 0); W1=lambda p,e,z:(*(ext(p,1.3)+o*e),z); m=(*((A_+B2)/2),5)
    poly('walls',[[W1(A_,e,.9),W1(B2,e,.9),W1(B2,e,9.6),W1(A_,e,9.6)] for e in (-1.3,1.3)]+[[W1(A_,e,9.5),W1(B2,e,9.5),W1(B2,0,11.9),W1(A_,0,11.9)] for e in (-2.15,2.15)],m); [poly('walls',[[W1(p,-1.3,.9),W1(p,1.3,.9),W1(p,2.1,9.5),W1(p,0,11.9),W1(p,-2.1,9.5)]],m) for p in ((A_,) if i==0 else (B2,) if i==2 else ())]; E0,E1=d*(.2 if i<2 else 0),d*(-.2 if i else 0); sh([V(W1(p,e,1))+V((*t,0)) for p,e,t in ((A_,-1.1,E0),(B2,-1.1,E1),(B2,1.1,E1),(A_,1.1,E0))],[V(W1(p,e,11))+V((*t,0)) for p,e,t in ((A_,-.6,E0),(B2,-.6,E1),(B2,.6,E1),(A_,.6,E0))])
X,Y,h_,w=-74,56,33,5.6; WA=len(SH),len(CUTS); q,u=rect(X-w-.4,X+w+.4,Y-w-.4,Y+w+.4),rect(X-w+1.2,X+w-1.2,Y-w+1.2,Y+w-1.2); body('watch0',at(q,.9),at(u,h_),top=False,shadow=True); e=grow(rect(X-w+1.6,X+w-1.6,Y-w+1.6,Y+w-1.6),1.4); body('watch0',at(e,h_-.3),at(e,h_+1)); rail(('post',),grow(e,-.5),h_+.95,9,True); roof('watch0',rect(X-w-1.2,X+w+1.2,Y-w-1.2,Y+w+1.2),h_+9.6,rect(X-.05,X+.05,Y-.05,Y+.05),h_+15,1.0,small=True); WA=range(WA[0],len(SH)),range(WA[1],len(CUTS))
# switchyard, pad, things on the ground
for x in (67,77): cube('yards',x-4.1,x+4.1,-54.1,-46.9,.9,7.1); cube('yards',x-3.2,x+2.6,-50.8,-48.4,7,9.4)
[both('gantry',[(61.5,y,G),(82.5,y,G),(82.5,y,21),(61.5,y,21)]) for y in (-58,-40)]
if not DEAD: [both('fence',[(*a,G),(*b,G),(*b,9.2),(*a,9.2)]) for a,b in (((61,-37),(61,-61)),((61,-61),(83,-61)),((83,-61),(83,-37)))]
else: both('fence',[(61,-37,G),(61,-61,G),(61,-61,9.2),(61,-37,9.2)])
poly('slab',[at(rect(23.5,54.5,-63.5,-38.5),2.05)],DOWN); ring('slab',rect(23.5,54.5,-63.5,-38.5),1,rect(23.5,54.5,-63.5,-38.5),2.05,tag='small'); [cube('whips',39+i*13.5-.65,39+i*13.5+.65,-51+j*10-.65,-51+j*10+.65,G,6.6,tag='yel') for i in (1,-1) for j in (1,-1)]
cube('plates',-7.8,4.8,-55.4,-46.6,.9,5.9); cube('plates',2.2,14.8,-51.4,-42.6,.9,4.4) ; cube('stuff',-4.2,12.2,-63.4,-56.6,.9,5)
for x,y,a,b,h_ in ((-70,-40,2.7,2.0,6.6),(-64,-40.6,2.3,2.3,5.1),(-75.4,-39.4,1.9,1.6,3.3)): cube('stuff',x-a,x+a,y-b,y+b,.9,h_)
for a,b in (((-66,-69),(-57.5,-69)),((-57.2,-69.2),(-56,-65)),((3.8,-69),(12,-69)),((2,-65),(3.6,-69.2))): a,b=V(a),V(b); d=(b-a).normalized(); o=V((d.y,-d.x))*1.15; c_=[tuple(p) for p in (a+o,b+o,b-o,a-o)]; body('bags',at(c_,.9),at([tuple(p) for p in (a+o*.8,b+o*.8,b-o*.8,a-o*.8)],4.9))
[body('stuff',oc(x,y,1.5,5,.9),oc(x,y,1.5,5,5.2)) for x,y in ((74,-10),(77,-10),(75.5,-13))]
[lamp(x,y,G,25,l,3) for x,y,l in ((-58,-69,(.7,.6)),(6,-69,(-.5,.8)),(80,-26,(-1,-.3)))]; pole('whips',(-76,-56,G),(-76,-56,41),.4,.25,4,'white'); cube('whips',-77.3,-74.7,-57.3,-54.7,.9,2.6,tag='conc')
fl=[(-76,-56),(-72,-57.1),(-68,-55.1),(-64.4,-56.2)]; DEAD or TEAM.extend([q for (a,b),(a2,b2) in zip(fl,fl[1:]) for q0 in [[(a,b,32.5),(a2,b2,32.1),(a2,b2,39.6),(a,b,40.2)]] for q in (q0,[q0[i] for i in (1,0,3,2)])])
# ground: only what can be seen of it
foot=((-63.5,-43.2,-44,-16),(-10.8,9.5,-44,-16),(-61.8,7.8,-15.6,58),(14.5,69.5,38.5,61.5),(17.6,36.4,-27,33),(44.6,63.4,-27,33),(23.6,54.4,-63.4,-38.6)); X=sorted({X0,X1,*[v for q in foot for v in q[:2]]}); Y=sorted({Y0,Y1,*[v for q in foot for v in q[2:]]}); B2={}
for a,b in zip(Y,Y[1:]):
    run=None
    for c_,d in [*zip(X,X[1:]),(99,99)]:
        free=c_<90 and not any(q[0]<=c_ and d<=q[1] and q[2]<=a and b<=q[3] for q in foot)
        if free: run=(run[0] if run else c_,d)
        elif run: B2.setdefault(run,[]).append([a,b]); run=None
for (c_,d),S in B2.items():
    m=[S[0]]
    for a,b in S[1:]: m[-1][1]=b if m[-1][1]==a else m[-1][1]; m[-1][1]==b or m.append([a,b])
    poly('slab',[at(rect(c_,d,a,b),G) for a,b in m],DOWN)
ring('slab',rect(X0-1.5,X1+1.5,Y0-1.5,Y1+1.5),-.3,rect(X0,X1,Y0,Y1),G,tag='small')
# --- night
[shine('win',[(u1+.25 if k>0 else u0-.25,y+k*1.9,z0),(u1+.25 if k>0 else u0-.25,y-k*1.9,z0),(u1+.25 if k>0 else u0-.25,y-k*1.9,z1),(u1+.25 if k>0 else u0-.25,y+k*1.9,z1)][::-1 if k>0 else -1],.55) for k in (1,-1) for z0,z1 in ((16,21),(26.3,30.6)) for y in [v0+73*(i+.5)/11 for i in range(1,11)]]
[shine('win',[(x+2,v1+.3,z0),(x-2,v1+.3,z0),(x-2,v1+.3,z1),(x+2,v1+.3,z1)],.5) for z0,z1 in ((16,21),(26.3,30.6)) for x in [u0+70*(i+.5)/11 for i in range(11)]]
for q,z0,z1,n in ((r1,34,40,9),(r3,53.3,57,8)):
    for i,w in enumerate(walls(q,z0,q,z1)): m=n if i%2==0 else 2; [shine('win',[onq(w,u,v,.12) for u,v in (((j+.15)/m,0),((j+.85)/m,0),((j+.85)/m,1),((j+.15)/m,1))],.7) for j in range(m)]
for i in range(7): x=14+56*(i+.5)/7; [shine('win',[(x-k*3,y,z),(x+k*3,y,z),(x+k*3,y,z+6),(x-k*3,y,z+6)],.5) for y,k in ((36.7,1),(63.3,-1)) for z in (4.5,15.5) if abs(x-FX)>7 or k<0 or z<9]
shine('red',[(FX-4,33.85,13),(FX+4,33.85,13),(FX+4,33.85,23.2),(FX-4,33.85,23.2)],1)
for x,y,r_ in ((c,-57,14),(39,-51,14),(27,-22,12),(54,2,13),(c,-30,11)): shine('spot',[(x-r_,y-r_,1.25),(x+r_,y-r_,1.25),(x+r_,y+r_,1.25),(x-r_,y+r_,1.25)])
for i,x in enumerate(CH): DEAD and i==1 or [shine('red',[(x-a,47-b,77.2),(x+a,47+b,77.2),(x+a,47+b,79.6),(x-a,47-b,79.6)]) for a,b in ((1.2,0),(0,1.2))]
# --- damage
GF=[(-64,-44,1),(10,-44,1),(7,-41,30),(-61,-41,30)]; HL=[(u0,v1,G),(u0,v0,G),(u0,v0,33),(u0,v1,33)]; HR=[(u1,v0,G),(u1,v1,G),(u1,v1,33),(u1,v0,33)]; HB=[(u1,v1,G),(u0,v1,G),(u0,v1,33),(u1,v1,33)]; PW=walls(p_,G,p_,B); T1=walls(grow(r,-2.4),30.3,grow(r,-2.4),42); T2=walls(grow(r2,-1.2),50.5,grow(r2,-1.2),59); WT=walls(rect(-79.6,-68.4,50.4,61.6),G,rect(-78,-70,52,60),33); GS=[(10,-44,1),(10,-16,1),(7,-17,30),(7,-41,30)]
if DMG: [hole(*q) for q in (('gate',GF,.10,.62,3.2),('gate',GF,.80,.82,2.4),('gate',GS,.5,.5,3.4),('hall',HL,.35,.6,4),('hall',HL,.75,.3,3.6),('hall',HB,.6,.5,4),('hall',HR,.9,.75,3.4),('tow',T1[0],.25,.5,3),('tow',T2[2],.5,.5,3),('power',PW[0],.84,.45,4),('power',PW[2],.3,.5,4.4),('power',PW[1],.5,.5,4),('watch0',WT[0],.5,.5,2.8))]
if DEAD: [hole(*q) for q in (('gate',GF,.92,.35,3.4),('gate',GF,.17,.25,2.8),('gate',[(-64,-16,1),(-64,-44,1),(-61,-41,30),(-61,-17,30)],.5,.5,4),('hall',HL,.55,.8,4),('hall',HB,.25,.35,4.4),('hall',HB,.85,.7,4),('tow',T1[0],.7,.5,3.4),('tow',T1[2],.4,.5,3.6),('tow',T2[0],.7,.5,3),('power',PW[0],.12,.6,4),('power',PW[2],.72,.5,5),('power',PW[3],.5,.5,4),('watch0',WT[3],.5,.6,3))]
def bite(names,planes,keep=lambda p:False):
    """takes away what lies inside all the planes: cleanly from the light model, along a ragged line from the detailed one"""
    PL=[(V(a),V(n).normalized()) for a,n in planes]; ins=lambda p,e=0:all((p-a).dot(n)>e for a,n in PL) and not keep(p)
    for n in names:
        bm=LO[n].lo
        for a,m_ in PL: F=[f_ for f_ in bm.faces if not keep(f_.calc_center_median()) and all(max((v.co-b).dot(n_) for v in f_.verts)>.01 for b,n_ in PL)]; bmesh.ops.bisect_plane(bm,geom=[*{v for f_ in F for v in f_.verts},*{e for f_ in F for e in f_.edges},*F],plane_co=a,plane_no=m_,dist=.001)
        bmesh.ops.triangulate(bm,faces=[f_ for f_ in bm.faces if len(f_.verts)>3]); bmesh.ops.delete(bm,geom=[f_ for f_ in bm.faces if ins(f_.calc_center_median())],context='FACES'); bm=P.parts[n].hi; bmesh.ops.delete(bm,geom=[f_ for f_ in bm.faces if ins(f_.calc_center_median(),.25)],context='FACES')
def lean(names,at_,axis,deg,sh_=(),cut_=(),team_=()):
    tilt(names,at_,axis,deg); M_=Matrix.Translation(at_)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-V(at_))
    for i in sh_: SH[i]=tuple([M_@V(p) for p in r_] for r_ in SH[i])
    for i in cut_: CUTS[i]=(CUTS[i][0],[tuple(M_@V(p)) for p in CUTS[i][1]])
    for i in team_: TEAM[i]=[tuple(M_@V(p)) for p in TEAM[i]]
if DEAD:
    lean(['watch0'],(-74,50.5,1),'X',4,*WA)                  # the watch tower leans
    lean(['top'],(c-20,-26,58),V((.5,.85,0)),9,range(NS[0],NE[0]),(),range(NS[1],NE[1])); [CUTS.pop(i) for i in (NC+1,NC)]      # the upper roof has sunk
    lean(['cra0'],(40,-6,31.5),'Y',-22,NK[0])                # the crane has fallen onto the line
    hx=[(-6+math.cos(t)*r_,24+math.sin(t)*r_*1.5) for t,r_ in zip((.2,1.3,2.5,3.6,4.9),(9,9,10,9.5,11))]; P.g='attic'; prism(P,rect(-20,7.6,5,45),33.6,rect(-20,7.6,5,45),34,'black',0); [beam(P,(-19,y,43.5),(6,y,35.5),.45,'wood',6) for y in (10,16,22,28,34,40)]; [beam(P,(x,6,z),(x,44,z),.3,'wood',6) for x,z in ((-14,42),(-6,39.4),(2,36.8))]; poly('attic',[at(rect(-20.5,7.8,4,46),34.05)],DOWN); mid=V((sum(p[0] for p in hx)/5,sum(p[1] for p in hx)/5)); bite(['roof'],[((*a,0),(*(mid-V(a)-(V(b)-V(a)).normalized()*(mid-V(a)).dot((V(b)-V(a)).normalized())),0)) for a,b in sides(hx)])
    q=random.Random(21); P.g='rubble'
    for x,y,k,sx,sy in ((-4,-49,4,7,3),(-56,-50,3,5,4),(12,20,3,2,9),(44,-33,3,8,3),(-70,20,3,5,12),(66,-32,2,4,2)):
        for _ in range(k): X,Y,r_=x+q.uniform(-sx,sx),y+q.uniform(-sy,sy),q.uniform(1.2,3.0); A=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; C_=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in A]; body('rubble',A,C_); P.loft([A,C_],mat=q.choice(('conc2','stone','tile')),bevel=.1)
# --- tiles of the see-through picture, 1024 x 1024: name -> place (x,y,w,h), frame (x0,z0,x1,z1), what to draw
def xr_(K,w,h,n,mat='wood'): [beam(K,(-w/2,0,q),(w/2,0,q),.24,mat,6) for q in (.35,h)]; [beam(K,(-w/2+w*i/n,0,0),(-w/2+w*i/n,0,h+.2),.27,mat,6) for i in range(n+1)]; [beam(K,(-w/2+w*i/n,0,a),(-w/2+w*(i+1)/n,0,b),.17,mat,6) for i in range(n) for a,b in ((.35,h),(h,.35))]
def gal_(K,w,h,n,r_=2.7): [cyl(K,-w/2+w*i/n,0,0,.55,h,'red',seg=12) for i in range(n+1)]; [cyl(K,-w/2+w*i/n,0,0,.8,.6,'lime2',seg=12) for i in range(n+1)]; bx(K,-w/2,w/2,-.4,.4,h-1.2,h-.1,'wood',.05); xr_(K,w,r_,2*n)
def mer_(K): bx(K,0,69.2,-.3,.3,0,1.7,'stone3',0); [(bx(K,x,x+3.8,-.5,.5,1.6,3.8,('stone','stone3')[i%2],.1),bx(K,x-.15,x+3.95,-.65,.65,3.75,4.35,'lime2',.05)) for i in range(12) for x in (5.945*i,)]
def lattice_(Q_,x,h,w=.9): [beam(Q_,(x+k*w,0,0),(x+k*w,0,h),.24,'steel',6) for k in (1,-1)]; n=8; [beam(Q_,(x+k*w,0,h*i/n),(x-k*w,0,h*(i+1)/n),.15,'steel',6) for i in range(n) for k in (1,-1)]
tr0=inspect.getsource(I.switchyard) and None
def truss_(K,x0,x1,z,h,n,w): bar(K,(x0,0,z),(x1,0,z),w,'steel'); bar(K,(x0,0,z+h),(x1,0,z+h),w,'steel'); q=lambda i:x0+(x1-x0)*i/n; [bar(K,(q(i),0,z),(q(i),0,z+h),w*.6,'steel') for i in range(n+1)]; [bar(K,(q(i),0,z+(h if i%2 else 0)),(q(i+1),0,z+(0 if i%2 else h)),w*.6,'steel') for i in range(n)]
def gantry_(K): [lattice_(K,x,18.6) for x in (-9.4,0,9.4)]; truss_(K,-10.4,10.4,17.8,1.7,10,.26); [cyl(K,-5+10*i+j*2.2,0,14.4,.5,3.4,'rust',seg=8) for i in (0,1) for j in (-1,0,1)]
def fence_(K): [beam(K,(x,0,0),(x,0,8.1),.28,'steel',8) for x in (-10.8,-3.6,3.6,10.8)]; [beam(K,(-11,0,z),(11,0,z),.2,'steel',6) for z in (.3,7.8)]; [beam(K,(x,0,.3),(x+7.5*a,0,7.8),.10,'steel',4) for x in [-19+1.7*i for i in range(23)] for a in (1,-1)]
TILE=dict(gal=((0,0,760,172),(-27.4,0,27.4,12.3),lambda K:gal_(K,54,12.3,8)),gals=((764,0,240,172),(-8.9,0,8.9,12.3),lambda K:gal_(K,17,12.3,3)),gal2=((0,176,640,140),(-22,0,22,9.4),lambda K:gal_(K,43.2,9.4,7,2.3)),gal2s=((644,176,92,140),(-3.5,0,3.5,9.4),lambda K:gal_(K,6.2,9.4,1,2.3)),post=((740,176,144,140),(-5.1,0,5.1,9),lambda K:gal_(K,9.9,9,1)),star=((888,176,128,128),(-1.5,0,1.5,3),lambda K:star(K,(0,0,1.45),(0,-1,0),(0,0,1),1.5,'gold',.05)),
  mer=((0,320,1020,64),(-.2,0,69.4,4.35),mer_),mert=((0,388,1020,24),(-.2,0,69.4,1.5),lambda K:[bx(K,5.945*i-.15,5.945*i+3.95,-.1,.1,.0,1.5,'lime2',0) for i in range(12)]),truss=((0,416,1020,56),(-27.25,0,27.25,2.8),lambda K:truss_(K,-27.25,27.25,.3,2.2,14,.34)),gantry=((0,476,400,400),(-10.6,0,10.6,20),gantry_),fence=((404,476,460,170),(-11.1,0,11.1,8.2),fence_))
def tiles(S,ml,snow):
    A=np.zeros((1024,1024,4),'f4'); keep=(S.render.resolution_x,S.render.resolution_y,S.cycles.samples); S.render.film_transparent=True; S.cycles.samples=12; r=S.render.image_settings; r.file_format='PNG'; r.color_mode='RGBA'; r.color_depth='16'; W={}; S.view_settings.view_transform='Raw'
    cam=bpy.data.objects.new('tc',bpy.data.cameras.new('tc')); S.collection.objects.link(cam); cam.data.type='ORTHO'; S.camera=cam
    for k,((x,y,w,h),(x0,z0,x1,z1),f) in TILE.items():
        K=P_(); f(K); o=obj(K.hi,'tile',ml,38); S.render.resolution_x,S.render.resolution_y=w,h; S.render.pixel_aspect_x,S.render.pixel_aspect_y=(1,(z1-z0)/h/((x1-x0)/w)) if (z1-z0)/h>(x1-x0)/w else ((x1-x0)/w/((z1-z0)/h),1); cam.data.sensor_fit='HORIZONTAL'; cam.data.ortho_scale=x1-x0; cam.location=((x0+x1)/2,-60,(z0+z1)/2); cam.rotation_euler=(PI/2,0,0); p=f'{out}_tile.png'; S.render.filepath=p; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); A[y:y+h,x:x+w]=a.reshape(h,w,4)[::-1]; bpy.data.images.remove(im); bpy.data.objects.remove(o); W[k]=(x/1024,1-(y+h)/1024,(x+w)/1024,1-y/1024)
    for a,b in (('mers','mer'),('merts','mert')): u0,v0,u1,v1=W[b]; W[a]=(u0,v0,u0+(u1-u0)*(4*5.945+4.2)/69.6,v1)
    os.remove(p); S.render.pixel_aspect_x=S.render.pixel_aspect_y=1; S.render.film_transparent=False; S.render.resolution_x,S.render.resolution_y,S.cycles.samples=keep; return {f'cut{snow}':A,'tilek':np.array([*W]),'tileu':np.array([*W.values()],'f4')}
def volume(s):
    """more than 0: the faces of a shadow body look to the outside"""
    p=[V(q) for r_ in s for q in r_]; c=p[0]; m_=len(s[0]); n_=len(s); T=[t for a in range(n_-1) for b in range(m_) for t in ((a*m_+b,a*m_+(b+1)%m_,(a+1)*m_+(b+1)%m_),(a*m_+b,(a+1)*m_+(b+1)%m_,(a+1)*m_+b))]+[(0,i+1,i) for i in range(1,m_-1)]+[((n_-1)*m_,(n_-1)*m_+i,(n_-1)*m_+i+1) for i in range(1,m_-1)]; return sum((p[i]-c).dot((p[j]-c).cross(p[k]-c)) for i,j,k in T)
SH[:]=[s if volume(s)>0 else tuple(r_[::-1] for r_ in s) for s in SH]
# --- the worn colours of the approved pictures (as in wfgame.py)
_look=L.look
def look_():
    ms=_look()
    for n,m in ms.items():
        N=m.node_tree.nodes; K=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED')
        if n in ('lit','spark'): q=N.new('ShaderNodeRGB'); q.outputs[0].default_value=(.42,.19,.055,1) if n=='lit' else (.25,.45,.8,1); K.new(q.outputs[0],b.inputs['Base Color'])
    return ms
L.look=look_
CAMS=dict(front=((-1,-2,30),(-142,-292,190),50),back=((0,0,30),(150,276,190),50),top=((0,0,26),(0,-300,272),50),right=((3,-6,26),(150,-286,188),48),lines=((40,0,12),(70,-130,88),46),arch=((c,-30,14),(-60,-130,50),40),play=((0,0,26),(220,-220,300),46))
if __name__=='__main__':
    print('cuts',len(CUTS),'team',len(TEAM),'glow',len(GLOW),flush=True); L.run(CAMS[os.environ.get('VIEW','front')],pair=dict(whips=None),dens=dict(slab=.55,inner=.4,rubble=.5,attic=.5,walls=.75,power=.85,sign=1.7,emb=1.4,belt=.5),cage=dict(hull=2.2,turret=2.2,inner=.6,attic=8,coal=1.2,conv=1.2,yards=2,stuff=1.6,cra0=1.2,cra1=1.2,posts=.8,emb=.9,slab=1.0),tiles=tiles)
