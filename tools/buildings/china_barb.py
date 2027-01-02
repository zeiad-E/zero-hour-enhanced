"""The game's version of the Chinese barracks (the walled camp of china_barracks.py): a light model with all the detail painted into one picture.
Battlements, railings, columns, targets, bars and nets are flat see-through pictures (tiles).
blender -b --factory-startup --python china_barb.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py; china_exportbar.py makes the game's files"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as L; from lowkit import *; import real, bmesh, barracks as U, china_hq as Q, china_barracks as C; from china_hq import octa, grow, sides, walls, length
M.update(pane=('metal',(44,52,56),(30,36,40),.3,.2),tile=('stone',(116,74,52),(80,53,38),.85,0),ember=('stone',(235,98,28),(196,62,16),.9,0)); kit.MATS[:]=list(M); DOWN=(0,0,-9999); PI=math.pi; DEAD=DMG==2
at=lambda r,z:[(*p[:2],z) for p in r]; GX=C.GX; cx,cy=GX,26; O=lambda ap:octa(cx,cy,ap); old={k:getattr(C,k) for k in ('gwall','pier','drum','hulk','firebowl')}; add0=Game.add
def add(s,pts,faces,mat='conc',**k):
    if mat!='tyre': add0(s,pts,faces,mat='pane' if mat=='glass' else mat,**k)
Game.add=add
def into(g_,f):
    def w(*a,**k): o,P.g=P.g,g_; f(*a,**k); P.g=o
    return w
# --- the detailed model: the approved design, in pieces, without what is too thin for the game's picture
xrail0=Q.xrail; gallery0=Q.gallery; man0,bull0,monkey0,crawl0,net0=(getattr(U,k) for k in ('man','bull','monkey','crawl','net')); emblem0=Q.emblem; dummy0=C.dummy; hbags0=C.heavybags; rocket0=C.rocket; wash0=C.washing
for m in (Q,U,C,real):
    for k in ('whip','cable','wires','path','ladder','camera','speakers','barrel','flood','flagpole','xrail','gallery','cowl','tyres','lattice','walllamp','washing','dummy','heavybags','horns','monkey','crawl','net','merlons','emblem'):
        if hasattr(m,k): setattr(m,k,none)
    if hasattr(m,'text'): m.text=text
src=inspect.getsource(old['gwall']); a="    for i in range(n): on(P,s,w*(i+.17)"; assert src.count(a)==1; exec(compile(src.replace(a,"    P.g='cut'\n"+a).replace('def gwall','def gwall1'),'gwall','exec'),C.__dict__)
LW=[]; LP=[]; GAPS={(56,-8):(8.5,17),(-16,-46):(17,25.5)} if DEAD else {}
def gwall_(P,a,b,h,seed):
    """a piece of the wall, in the ruin with a gap; what was built is kept for the light model"""
    L_=math.dist(a,b); t=GAPS.get(tuple(a)); f=lambda q:(a[0]+(b[0]-a[0])*q/L_,a[1]+(b[1]-a[1])*q/L_)
    for p,q,e in ((a,f(t[0]),2),(f(t[1]),b,1)) if t else ((a,b,0),): into('wall',C.gwall1)(P,p,q,h,seed); LW.append((p,q,h,e))
def pier_(P,x,y,h,seed,w=3.1,roof=False): into('pier',old['pier'])(P,x,y,h,seed,w,roof); LP.append((x,y,h,w,roof))
C.gwall=gwall_; C.pier=pier_; C.drum=into('drum',old['drum']); C.hulk=into('hulk',old['hulk']); C.firebowl=into('bowl',old['firebowl']); C.bags=into('bags',C.bags); U.Camp=lambda:P; Q.FINE=.62
SPLIT=[('    q,u=rect(45.4','bast'),('    watch(P,50,40','watch'),('    # gate at the left','gate'),('    for k in (1,-1):                                          # the two leaves','leaf'),('    [walllamp(P,GX+k*4','slab'),('    # drum tower','drumt'),('    nx,ny=10,8;','cut'),('    band(P,hi,-1,1,11.5','drumt'),('[cyl(P,*p,28','cut'),('tiled(P,O(12.2)','top'),('beam(P,(cx,cy,49)','cut'),
  ('    # dormitory','dorm'),('[cyl(P,x0-2.4+','cut'),('    bx(P,m-3.6','dorm'),('[cyl(P,cx+k*5.4,f-8,G,.42','cut'),('bx(P,m-4.6,m+4.6,y0-3.4','board'),('tiled(P,grow(r,4.3)','dorm'),('    for i,(a,b) in enumerate(((x0-1,m-5)','cut'),('    beam(P,(m-2,17.9,T)','yard'),('    # yard','slab'),('    # weapon store','store'),('    for y,l in ((-21.5','table'),('    _at(P,-49,-33.4','yard'),('    # ranges','slab'),('U.berm(P,41.2','berm'),('bx(P,41.2,51.6,-8,40','slab'),('[(beam(P,(X,-10.6','cut'),('box_(P,46.2,-17','crate'),("text('火箭筒'",'slab'),('        for i in range(5): x,y=23','cut'),('    for x,y,t in ((41.4','slab')]
src=inspect.getsource(C.camp)
for a,n in SPLIT:
    assert src.count(a)==1,(a,src.count(a)); ind=a[:len(a)-len(a.lstrip())]; src=src.replace(a,f"{ind}P.g='{n}'\n"+a if ind else f"P.g='{n}'; "+a)
src0=inspect.getsource(C.store); a="    tiled(P,rect(-w/2-1.9"; b="bx(P,-4.2,4.2,-1.05"; assert src0.count(a)==1 and src0.count(b)==1; exec(compile(src0.replace(b,"P.g='sboard'; "+b).replace('n=3; [cyl',"n=3; P.g='cut'; [cyl").replace('    u=(w-4.6)/3;',"    P.g='store'; u=(w-4.6)/3;"),'store','exec'),C.__dict__)
exec(compile(src,'camp','exec'),C.__dict__); C.camp(); P.g='table'; [bx(P,-38.9-1.75,-38.9+1.75,y-3.65,y+3.65,G,4.0,'green',.05) for y in (-21.5,-13,-4.5)]
HX,HY=22.2,8.6; P.g='yard'; bx(P,HX-1.8,HX+1.8,HY-1.8,HY+1.8,G,G+1.2,'conc',.12); bx(P,HX-1.5,HX+1.5,HY-1.5,HY+1.5,18,18.5,'armour',.05); bx(P,HX-1,HX+1,HY-1,HY+1,18.4,21.5,'armour',.08); bx(P,HX-1.6,HX+1.6,HY-1.6,HY+1.6,21.4,21.9,'armour',.05); prism(P,rect(11.3,15.7,9.3,13.7),G,rect(12.2,14.8,10.2,12.8),G+2.4,'conc'); P.g='slab'
# --- light model
def ring(g_,a,za,b,zb,c=None,**k): c=c or [sum(p[i] for p in a)/len(a) for i in (0,1)]; n=len(a); poly(g_,[[(*a[i],za),(*a[(i+1)%n],za),(*b[(i+1)%n],zb),(*b[i],zb)] for i in range(n)],(*c,(za+zb)/2) if abs(za-zb)>.6 else DOWN,**k)
def cap(g_,r,z): poly(g_,[at(r,z)],DOWN)
def sh(*R): SH.append(tuple([V(p) for p in r] for r in R))
def roof(g_,lo,z0,hi,z1,up=1.0,fr=1.3,o=.4,small=False,shadow=True):
    """a tiled roof with lifted corners and a dark edge"""
    n=len(lo); c=(*[sum(p[k] for p in lo)/n for k in (0,1)],z0-40); F=[]; lo=grow(lo,.35)
    for i in range(n):
        a,b,a2,b2=V(lo[i]),V(lo[(i+1)%n]),(*hi[i],z1+o),(*hi[(i+1)%n],z1+o); e=[(*a,z0+o+up*.3),(*b,z0+o+up*.3)] if small else [(*a,z0+o+up*.8),(*a.lerp(b,.16),z0+o),(*a.lerp(b,.84),z0+o),(*b,z0+o+up*.8)]; pt=math.dist(a2,b2)<.3
        F+=[[e[0],e[1],a2]] if small and pt else [[e[0],e[1],b2,a2]] if small else [[e[0],e[1],a2],[e[1],e[2],a2],[e[2],e[3],a2]] if pt else [[e[0],e[1],a2],[e[1],e[2],b2,a2],[e[2],e[3],b2]]
        m=V(c[:2]); dn=lambda q:(*(V(q[:2])+(m-V(q[:2])).normalized()*.5),q[2]-fr); poly(g_,[[p,q,dn(q),dn(p)] for p,q in zip(e,e[1:])],(*m,z0))
    poly(g_,F,c)
    if shadow: sh(at(grow(lo,-1.3),z0),at(hi if math.dist(hi[0],hi[1])>.5 else grow(hi,.3),z1-.6))
CUT_=lambda k,q:CUTS.append((k,[tuple(V(p)) for p in q]))
def both(k,q): CUT_(k,q); CUT_(k,[q[i] for i in (1,0,3,2)])
def rail(k,r,z,h,two=False,skip=()): [(both if two else CUT_)(k,[(*a,z),(*b,z),(*b,z+h),(*a,z+h)]) for i,(a,b) in enumerate(sides(r)) if i not in skip]
def team(r,z0,z1,k=None): TEAM.extend([[(*a,z0),(*b,z0),(*b,z1),(*a,z1)] for i,(a,b) in enumerate(sides(r)) if k is None or i in k])
def ridge(a,b,z,w=.75,h=1.1):
    """team coloured ridge of a roof: two slanted sides, a top, two ends"""
    a,b=V(a),V(b); d=(b-a).normalized(); o=V((d.y,-d.x))*w; q=lambda p,s,z:(*(p+o*s),z); TEAM.extend([[q(a,1,z),q(b,1,z),q(b,.5,z+h),q(a,.5,z+h)],[q(b,-1,z),q(a,-1,z),q(a,-.5,z+h),q(b,-.5,z+h)],[q(a,.5,z+h),q(b,.5,z+h),q(b,-.5,z+h),q(a,-.5,z+h)],[q(a,-1,z),q(a,1,z),q(a,.5,z+h),q(a,-.5,z+h)],[q(b,1,z),q(b,-1,z),q(b,-.5,z+h),q(b,.5,z+h)]])
# the wall
for a,b,h,e in LW:
    A,B=V(a),V(b); L_=(B-A).length; d=(B-A)/L_; o=V((d.y,-d.x)); f=lambda p,t,z:(*(p+o*t),z); m=(A+B)/2; PR=[(.35,.9),(.38,h+1.6),(-.78,h+1.6),(-.78,h+.75),(-4.55,h+.75),(-4.6,.9)]; face=lambda p,q:[f(A,*p),f(B,*p),f(B,*q),f(A,*q)]
    poly('wall',[face(PR[i],PR[i+1]) for i in (0,4)],f(m,-2,h/2)); poly('wall',[face(PR[i],PR[i+1]) for i in (1,3)],DOWN); poly('wall',[face(PR[2],PR[3])],f(m,9,h)); e and poly('wall',[[f(B if e==2 else A,*q) for q in PR]],f(m,-2,h/2))
    sh(*[[f(p,t,z) for p,t in ((A+d*.5,.1),(B-d*.5,.1),(B-d*.5,-4.3),(A+d*.5,-4.3))] for z in (1,h+.55)]); n=max(1,round(L_/4.3)); [both(f'm{n}',[f(A,t,h+1.5),f(B,t,h+1.5),f(B,t,h+4.1),f(A,t,h+4.1)]) for t in (.45,-.75)]; CUT_(f't{n}',[f(A,.6,h+4.08),f(B,.6,h+4.08),f(B,-.9,h+4.08),f(A,-.9,h+4.08)])
sq=lambda x,y,w:rect(x-w,x+w,y-w,y+w)
def crown(x,y,w,z,h,k): rail(k,sq(x,y,w),z,h,True); CUT_(k+'t',at(sq(x,y,w),z+h-.03))
for x,y,h,w,rf_ in LP:
    zt=h+(1.9 if rf_ else .85); body('pier',at(sq(x,y,w+.5),.9),at(sq(x,y,w+.15),zt),top=not rf_)
    if rf_: roof('pier',sq(x,y,w+1.3),h+1.9,sq(x,y,.05),h+4.9,.5,small=True,shadow=False); sh(at(sq(x,y,w),1),at(sq(x,y,w-.2),h+1.8),at(sq(x,y,.4),h+4.4))
    else: crown(x,y,w+.25,h+.8,2.9,'mp')
body('bast',at(sq(51,-41,6.05),.9),at(sq(51,-41,5.1),10.15),shadow=True); crown(51,-41,5.25,10.1,3.45,'mb'); pole('whips',(51,-41,10),(51,-41,12.8),.4,None,3); pole('whips',(49.9,-38.6,13),(52.7,-44.4,13),.34,.2,3)
X,Y,h_,w=50,40,21,5.4; body('watch',at(sq(X,Y,w+.4),.9),at(sq(X,Y,w-1.2),h_),top=False,shadow=True); body('watch',at(sq(X,Y,w-.2),h_-.3),at(sq(X,Y,w-.2),h_+1)); rail('post',sq(X,Y,w-.7),h_+.95,9,True); roof('watch',sq(X,Y,w+1.2),h_+9.6,sq(X,Y,.05),h_+15,1.0,small=True)
# gate
for k in (1,-1):
    X=GX+k*11.2; body('gate',at(rect(X-5.05,X+5.05,-48.05,-38.55),.9),at(rect(X-4.45,X+4.45,-47.45,-39.15),15.75),shadow=True); TEAM.append([(X-1.95,-48.8,4.6),(X+1.95,-48.8,4.6),(X+1.95,-48.75,13.6),(X-1.95,-48.75,13.6)]); CUT_('star',[(X-1.4,-49,9.4),(X+1.4,-49,9.4),(X+1.4,-49,12.2),(X-1.4,-49,12.2)]); x0,x1=sorted((GX+k*5.95,GX+k*7.05)); cube('leaf',x0,x1,-40.45,-34.35,1.2,12.65)
cube('gate',GX-7.3,GX+7.3,-46.95,-39.9,12.95,15.75,bot=True,skip=(1,3)); r=rect(GX-14.25,GX+14.25,-46.25,-40.15); body('gate',at(r,15.6),at(r,20.7),top=False); cube(None,GX-14.1,GX+14.1,-46.1,-40.3,13.2,20.6,shadow=True); roof('gate',rect(GX-16.5,GX+16.5,-48.5,-37.9),20.5,rect(GX-9.6,GX+9.6,-43.25,-43.15),24.8); ridge((GX-10.2,-43.2),(GX+10.2,-43.2),24.7)
# drum tower
ring('drumt',O(15.95),.9,O(14.95),11.5); ring('drumt',O(15.55),11.4,O(15.55),12.4); ring('drumt',O(15.55),12.4,O(12.8),12.4); ring('drumt',O(12.95),12.35,O(12.95),21.9); rail('galo',O(14.9),12.4,8.4); roof('drumt',O(18.2),21.9,O(10.9),26.8,1.1,shadow=False); ring('drumt',O(11.3),26.6,O(11.3),28.2); cap('drumt',O(11.3),28.2)
sh(at(O(14.6),1.05),at(O(14.3),11.3),at(O(12.5),12.3),at(O(12.5),21.8)); sh(at(O(17.2),22.2),at(O(10.7),26.9),at(O(10.7),27.9)); N0=len(CUTS),len(SH),len(TEAM); rail('open',O(9.8),28.15,13.3,True,skip=(0,1,7) if DEAD else ()); roof('top',O(12.2),42,O(.1),48.5,1.2,small=True); N1=len(CUTS),len(SH),len(TEAM)
if not DEAD:
    body('top',oc(cx,cy,1.5,6,48),oc(cx,cy,.5,6,50.2)); pole('whips',(cx,cy,49),(cx,cy,58.6),.3,None,3)
    for x in (cx-2.4,cx+2.4): q=[(x-1.7,cy,52),(x+1.7,cy,52),(x+1.7,cy,57.8),(x-1.7,cy,57.8)]; TEAM.extend([q,[q[i] for i in (1,0,3,2)]]); beam_=pole('whips',(x-1.9,cy,57.9),(x+1.9,cy,57.9),.16,None,3)
    u=V((math.cos(-PI*.27),math.sin(-PI*.27),0)); q=V((-u.y,u.x,0)); c=V((cx+1.2,cy-1.6,33.6)); R=[[c+u*t+(q*math.cos(2*PI*i/9)+V((0,0,1))*math.sin(2*PI*i/9))*r_ for i in range(9)] for t,r_ in ((-2.75,3.75),(0,4.4),(2.75,3.75))]; poly('drum',[[a[i],a[(i+1)%9],b[(i+1)%9],b[i]] for a,b in zip(R,R[1:]) for i in range(9)],c,smooth=True); poly('drum',[R[0],R[2]],c); cube('stand',cx-.6,cx+3,cy-3.4,cy+.2,28.1,30.2,top=False,tag='wood')
f=cy-15.6; cube('drumt',cx-5.55,cx+5.55,f-1.95,f+.6,.9,11.95,skip=(2,)); q=[(cx-5.9,f-8.6,11.1),(cx+5.9,f-8.6,11.1),(cx+5.9,f-1.6,12.3),(cx-5.9,f-1.6,12.3)]; TEAM.extend([q,[q[i] for i in (1,0,3,2)],[(cx-5.9,f-8.62,10.3),(cx+5.9,f-8.62,10.3),(cx+5.9,f-8.62,11.15),(cx-5.9,f-8.62,11.15)]]); CUT_('star',[(cx-2.3,f-7.4,11.5),(cx+2.3,f-7.4,11.5),(cx+2.3,f-2.8,12.3),(cx-2.3,f-2.8,12.3)]); [pole('whips',(cx+k*5.4,f-8,G),(cx+k*5.4,f-8,11.1),.42,None,3,'wood') for k in (1,-1)]
# dormitory
x0,x1,y0,y1=-12.5,20.5,26,41; m=4; T=3.6; r=rect(x0,x1,y0,y1); q=rect(x0-2.05,x1+2.05,16.05,y1+.85); ring('dorm',q,.9,q,T+.03); poly('dorm',[at(rect(*a),T+.03) for a in ((x0-2.05,x1+2.05,16.05,y0),(x0-2.05,x0,y0,y1+.85),(x1,x1+2.05,y0,y1+.85),(x0,x1,y1,y1+.85))],DOWN); body('dorm',at(rect(m-5.05,m+5.05,13.05,16.1),.9),[(m-5.05,13.05,1.75),(m+5.05,13.05,1.75),(m+5.05,16.1,3.6),(m-5.05,16.1,3.6)],skip=(2,))
ring('dorm',grow(r,.05),T,grow(r,.05),12.6); q=grow(r,3.05); body('dorm',at(q,12.45),at(q,13.35)); ring('dorm',grow(r,.05),13.3,grow(r,.05),23); cube('dorm',m-3.65,m+3.65,y0-.95,y0,T,11.45,skip=(2,)); cube('board',m-4.65,m+4.65,y0-3.5,y0-2.65,10.35,12.65,top=False); R_=rect(x0+5.5,x1-5.5,33.45,33.55); roof('dorm',grow(r,4.3),23,R_,31.6,1.1,shadow=not DEAD); ridge((x0+4.8,33.5),(x1-4.8 if not DEAD else 6.5,33.5),31.5,.85,1.5)
if DEAD: sh(at(rect(-15.6,5.6,22.9,44.1),23.3),at(rect(-7,5.6,33.3,33.7),31.3)); sh(at(rect(5.7,23.6,34.4,44.1),23.3),at(rect(5.7,15,34.4,34.7),30.6))
cube(None,x0,x1,y0,y1,T+.1,22.7,shadow=True); q=grow(r,2.9); sh(at(q,12.55),at(q,13.25)); CUT_('low',[(m-19.1,y0-2.4,T),(m+19.1,y0-2.4,T),(m+19.1,y0-2.4,T+9),(m-19.1,y0-2.4,T+9)]); q=sides(grow(r,2.6)); [CUT_(k,[(*q[i][0],13.35),(*q[i][1],13.35),(*q[i][1],21.75),(*q[i][0],21.75)]) for i,k in enumerate(('galf','gals','galf','gals'))]; CUT_('emb',[(m-2.9,y0-3.2,15),(m+2.9,y0-3.2,15),(m+2.9,y0-3.0,20.8),(m-2.9,y0-3.0,20.8)])
for X in (m-10.5,m,m+10.5)[:2 if DEAD else 3]:
    q=lambda t,y,z:(X+t,25.35+y,z); poly('dorm',[[q(-2.25,0,25.5),q(2.25,0,25.5),q(2.25,0,28.6),q(0,0,30.3),q(-2.25,0,28.6)]],(X,40,27)); [poly('dorm',[[q(t,0,25.5),q(t,4.1,28.6),q(t,0,28.6)]],(X,26,28)) for t in (-2.25,2.25)]; poly('dorm',[[q(t,-.95,28.3),q(0,-.95,31),q(0,7,31),q(t,7,28.3)] for t in (-3.15,3.15)],(X,28,20))
cube('yard',m-1.05,m+2.45,17.35,18.85,T,T+3.55)
# weapon store, open to the right
W_=lambda a0,a1,b0,b1:(-41.6-b1,-41.6-b0,-13+a0,-13+a1); cube('store',*W_(-14.5,14.5,6.4,10.7),.9,12.9,top=False,skip=(1,)); [cube('store',*W_(a,b,-.05,6.4),.9,12.9,top=False,skip=(3,)) for a,b in ((-14.5,-12),(12,14.5))]; a=W_(-12,12,-.6,5.6); poly('rack',[[(a[0],a[2],1.3),(a[0],a[3],1.3),(a[0],a[3],12),(a[0],a[2],12)]],(-60,-13,6)); poly('sfloor',[at(rect(*a),1.38)],DOWN); cube(None,*W_(-14.3,14.3,6.6,10.4),1,12.6,shadow=True); CUT_('sfr',[(-41.3,-27.4,G),(-41.3,1.4,G),(-41.3,1.4,12),(-41.3,-27.4,12)])
roof('store',rect(*W_(-15.9,15.9,-1.2,11.5)),12.9,rect(*W_(-9.6,9.6,6,6.2)),17.2,.7); a=W_(-10,10,6.1,6.1); ridge((a[0],a[2]),(a[0],a[3]),17.1,.65,1.0); cube('sboard',*W_(-4.25,4.25,-1.1,-.4),9.95,12.15,bot=True)
[cube('table',-40.75,-37.05,y-3.75,y+3.75,.9,4.25) for y in (-21.5,-13,-4.5)]; [cube('yard',x-2.15,x+2.15,-34.85,-31.95,.9,h) for x,h in ((-49,4.85),(-44.6,2.95),(-40.2,4.85))]
# fire bowl, loudspeakers, flag pole
e=octa(4,1.6,6.45); ring('bowl',e,.9,e,1.9); cap('bowl',e,1.9); body('bowl',at(octa(4,1.6,3.95),1.8),at(octa(4,1.6,4.25),4.75)); cube('yard',HX-1.85,HX+1.85,HY-1.85,HY+1.85,.9,2.25); cube('yard',HX-1.6,HX+1.6,HY-1.6,HY+1.6,18,21.3,bot=True,top=False); cube('yard',HX-1.65,HX+1.65,HY-1.65,HY+1.65,21.3,21.95); team(sq(HX,HY,1.75),21.2,21.95)
[both('mast',q) for q in ([(HX-1.25*a,HY-1.25*b,2),(HX+1.25*a,HY+1.25*b,2),(HX+1.25*a,HY+1.25*b,18.2),(HX-1.25*a,HY-1.25*b,18.2)] for a,b in ((1,0),(0,1)))]
for i in range(4):
    t=PI/4+PI/2*i; u=V((math.cos(t),math.sin(t),-.16)).normalized(); c=V((HX,HY,20))+u*1.0; a=V((-math.sin(t),math.cos(t),0)); b=u.cross(a); cr=lambda r,k:[c+u*k+(a*math.cos(2*PI*j/6)+b*math.sin(2*PI*j/6))*r for j in range(6)]; A,B=cr(.55,0),cr(2.1,2.9); poly('whips',[[A[j],A[(j+1)%6],B[(j+1)%6],B[j]] for j in range(6)],c+u*1.5,tag='white',smooth=True); poly('whips',[[B[j],B[(j+1)%6],c+u*.9] for j in range(6)],c+u*3.4,inside=True,tag='pole')
body('yard',at(rect(11.25,15.75,9.25,13.75),.9),at(rect(12.15,14.85,10.15,12.85),3.45)); pole('whips',(13.5,11.5,3),(13.5,11.5,36),.34,.2,4,'white')
# ranges
for i in range(3): cube('shed',25+5.2*i+.35,25+5.2*(i+1)-.35,-9.95,-8.1,3.8,4.35,bot=True)
for x in (25.3,30.2,35.4,40.3): cube('shed',x-.27,x+.27,-15.05,-7.95,.9,6.45)
for i in range(3):
    for j,t in enumerate((.38,.64,.90)):
        x,y=25+5.2*(i+.5),-8+38.4*t
        if (i+2*j)%4<(0,1,2)[DMG]: continue
        if (i+j)%3==2: both('bull',[(x-2.7,y,G),(x+2.7,y,G),(x+2.7,y,7.4),(x-2.7,y,7.4)])
        else: x+=.6 if j%2 else -.6; both('man' if (i+j)%2 else 'mant',[(x-1.8,y,G),(x+1.8,y,G),(x+1.8,y,8.3),(x-1.8,y,8.3)])
fb=lambda v:G+9.5*min(1,v/.62)**.75 if v<.72 else G+9.5*(1-(v-.72)*1.1); pr=[(29.4,.9),(29.4,3.85),(30.4,3.9)]+[(30.4+10*v,fb(v)) for v in (.12,.30,.62,.75,1)]+[(40.45,.9)]; poly('berm',[[(24.95,*pr[i]),(51.85,*pr[i]),(51.85,*pr[i+1]),(24.95,*pr[i+1])] for i in range(len(pr)-1)],(38,36,2)); poly('berm',[[(x,*q) for q in pr] for x in (24.95,51.85)],(38,36,3)); SH.append(tuple([V((x,*q)) for q in ((31,1),(36.6,10.1),(40.2,7.3),(40.2,1))] for x in (25.2,51.6)))
ca,sa=math.cos(.3),math.sin(.3); f=lambda x,y,z:(46.3+x*ca-y*sa,19+x*sa+y*ca,G+z); q=lambda x0,x1,y,z:[f(*p,z) for p in rect(x0,x1,-y,y)]; body('hulk',q(-5.9,6,3.4,-.05),q(-5.8,4.6,3.35,3.4)); body('hulk',q(-3.3,3,2.35,3.3),q(-2.9,2.3,1.75,5.35)); pole('whips',f(2.2,0,4.2),f(8.6,.5,3.5),.35,None,3)
for x0_,x1_,y0_,y1_ in ((41.2,51.4,-10.4,-8.8),(41.2,42.8,-14.8,-10.4),(49.8,51.4,-14.8,-10.4)): cube('bags',x0_,x1_,y0_,y1_,.9,3.9)
for X,k in ((44.3,1),(48.3,-1)): u=V((.05*k,1,.05)).normalized(); c=V((X,-10.4,G+4.7)); pole('whips',c+u*4,c-u*4,.3,.5,4)
cube('crate',42.65,49.75,-18.35,-15.65,.9,3.5)
# obstacles
[both('bars',[(-10.4,-27+s_*2,G),(5.2,-27+s_*2,G),(5.2,-27+s_*2,9.6),(-10.4,-27+s_*2,9.6)]) for s_ in (-1,1)]; CUT_('bart',[(-10.4,-29.3,9.3),(5.2,-29.3,9.3),(5.2,-24.7,9.3),(-10.4,-24.7,9.3)]); CUT_('wirt',[(-9.9,-39.4,3.35),(3.5,-39.4,3.35),(3.5,-32.6,3.35),(-9.9,-32.6,3.35)]); [both('wire',[(-9.9,-36+s_*3.2,G),(3.5,-36+s_*3.2,G),(3.5,-36+s_*3.2,3.6),(-9.9,-36+s_*3.2,3.6)]) for s_ in (-1,1)]
ca,sa=math.cos(.25),math.sin(.25); f=lambda x,y,z:(10.4+x*ca-y*sa,-33.4+x*sa+y*ca,G+z); [both('net',[f(-4.9,s_*3,0),f(4.9,s_*3,0),f(4.9,0,9.9),f(-4.9,0,9.9)]) for s_ in (-1,1)]
for j in range(4): x,y,z=23+(j%2)*1.5,-37.6+3.6*j,G+.6*j; both('plum',[(x-.9,y,z-2),(x+13.3,y,z-2),(x+13.3,y,z+5),(x-.9,y,z+5)]); CUT_('plt',[(x-.9,y-.95,z+1.95),(x+13.3,y-.95,z+4.75),(x+13.3,y+.95,z+4.75),(x-.9,y+.95,z+1.95)])
for y in (-38,-32.2,-26.4): [both('dum',[(41.4-3*a,y-3*b,G),(41.4+3*a,y+3*b,G),(41.4+3*a,y+3*b,9),(41.4-3*a,y-3*b,9)]) for a,b in ((.88,.48),(-.48,.88))]
both('bag',[(23.9,-21.2,G),(40.1,-21.2,G),(40.1,-21.2,10.8),(23.9,-21.2,10.8)]); [both('wash',[(x,a,G),(x,b,G),(x,b,9),(x,a,9)]) for x,a,b in ((-50.4,6,19),(-47.6,6,16))]
# ground: only what can be seen of it
foot=((-41.2,-18.8,14.8,37.2),(-14.5,22.5,16.2,41.7),(-51.9,-48,-27,1),(25.1,51.7,30,40.3),(-56,56,42.3,46),(52,56,-36,46),(-56,-51.9,-46,46),(-16,47,-46,-42)); X=sorted({-56,56,*[v for f in foot for v in f[:2]]}); Y=sorted({-46,46,*[v for f in foot for v in f[2:]]}); B2={}
for a,b in zip(Y,Y[1:]):
    run=None
    for c_,d in [*zip(X,X[1:]),(99,99)]:
        free=c_<90 and not any(f[0]<=c_ and d<=f[1] and f[2]<=a and b<=f[3] for f in foot)
        if free: run=(run[0] if run else c_,d)
        elif run: B2.setdefault(run,[]).append([a,b]); run=None
for (c_,d),S in B2.items():
    m_=[S[0]]
    for a,b in S[1:]: m_[-1][1]=b if m_[-1][1]==a else m_[-1][1]; m_[-1][1]==b or m_.append([a,b])
    poly('slab',[at(rect(c_,d,a,b),G) for a,b in m_],DOWN)
if DEAD: poly('slab',[at(r_,G+.02) for r_ in (rect(51.9,56,.4,9.2),rect(.8,9.7,-46,-41.9))],DOWN)
ring('slab',rect(-57.5,57.5,-47.5,47.5),-.3,rect(-56,56,-46,46),G,tag='small')
# --- night
W1=walls(O(13.05),13,O(13.05),21); [shine('win',[onq(W1[k],u+a*.3,v,.12) for a,v in ((0,.3),(1,.3),(1,.83),(0,.83))],.8) for k in range(8) for u in (.12,.58)]
for z in (T+2.9,16.1): [shine('win',[(m+X-1.35,y0-.15,z),(m+X+1.35,y0-.15,z),(m+X+1.35,y0-.15,z+4),(m+X-1.35,y0-.15,z+4)],.85) for X in (-13.3,-8.9,8.9,13.3,*((-4.4,0,4.4) if z>10 else ()))]
[shine('win',[(x,y+k*1.35,16.1),(x,y-k*1.35,16.1),(x,y-k*1.35,20.1),(x,y+k*1.35,20.1)],.8) for x,k in ((x0-.15,1),(x1+.15,-1)) for y in (29.5,33.5,37.5)]; [shine('win',[(GX+X-1,-46.4,17),(GX+X+1,-46.4,17),(GX+X+1,-46.4,19),(GX+X-1,-46.4,19)],.85) for X in (-11,-7.3,-3.6,0,3.6,7.3,11)]
for x,y,r_ in ((GX,-22,11),(GX,4,9),(4,1.6,13),(33,-14,10),(46,18,9),(3,-33,10)): shine('spot',[(x-r_,y-r_,1.2),(x+r_,y-r_,1.2),(x+r_,y+r_,1.2),(x-r_,y+r_,1.2)])
DEAD or [shine('red',[(cx-a,cy-b,58),(cx+a,cy+b,58),(cx+a,cy+b,60.4),(cx-a,cy-b,60.4)]) for a,b in ((1.2,0),(0,1.2))]
# --- damage
F_=walls(O(15.6),G,O(14.6),11.6); U_=walls(O(12.9),12.4,O(12.9),20.8); DL=walls(r,T,r,12.6); DU=walls(r,13.3,r,22); ST=walls(rect(-51.8,-41.6,-27,1),G,rect(-51.8,-41.6,-27,1),11.6); WT=walls(sq(50,40,5.4),G,sq(50,40,3.8),21); GT=lambda k:walls(sq(GX+k*11.2,-43.3,4.3),G,sq(GX+k*11.2,-43.3,3.6),15); W5=lambda a,b,h:((*a,G),(*b,G),(*b,h),(*a,h))
if DMG: [hole(*q) for q in (('drumt',F_[1],.5,.5,2.8),('drumt',F_[6],.5,.55,3),('drumt',U_[1],.5,.5,2.8),('drumt',U_[4],.5,.5,3),('dorm',DU[0],.2,.5,3),('dorm',DU[1],.5,.5,3.2),('dorm',DL[0],.86,.5,2.6),('dorm',DU[2],.6,.5,3.2),('store',ST[3],.4,.5,3),('watch',WT[0],.5,.5,2.6),('gate',GT(1)[0],.72,.25,2),('wall',W5((56,-36),(56,-8),5.4),.5,.5,2.2),('wall',W5((-56,40),(-56,14),13),.5,.5,3.2),('wall',W5((18,-46),(47,-46),5),.4,.5,2),('wall',W5((20,46),(-10,46),11),.5,.5,3))]
if DEAD: [hole(*q) for q in (('drumt',F_[2],.5,.5,3.2),('drumt',F_[7],.5,.5,3),('drumt',F_[4],.5,.5,3.4),('drumt',U_[7],.5,.5,3.2),('drumt',U_[2],.5,.5,3.2),('drumt',U_[5],.5,.5,3),('dorm',DU[0],.72,.5,3.8),('dorm',DU[3],.5,.5,3.6),('dorm',DL[1],.5,.5,3.4),('dorm',DL[2],.3,.5,3.6),('store',ST[3],.75,.5,3.6),('watch',WT[3],.5,.55,2.8),('gate',GT(-1)[0],.3,.4,2.4),('wall',W5((56,18),(56,36),9.4),.5,.5,3),('wall',W5((-10,46),(-50,46),13),.45,.5,3.6),('wall',W5((-56,-14),(-56,-46),9),.5,.5,2.8))]
def bite(names,planes,keep=lambda p:False):
    """takes away what lies inside all the planes: cleanly from the light model, along a ragged line from the detailed one"""
    PL=[(V(a),V(n).normalized()) for a,n in planes]; ins=lambda p,e=0:all((p-a).dot(n)>e for a,n in PL) and not keep(p)
    for n in names:
        bm=LO[n].lo
        for a,m_ in PL: F=[f for f in bm.faces if not keep(f.calc_center_median()) and all(max((v.co-b).dot(n_) for v in f.verts)>.01 for b,n_ in PL)]; bmesh.ops.bisect_plane(bm,geom=[*{v for f in F for v in f.verts},*{e for f in F for e in f.edges},*F],plane_co=a,plane_no=m_,dist=.001)
        bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3]); bmesh.ops.delete(bm,geom=[f for f in bm.faces if ins(f.calc_center_median())],context='FACES'); bm=P.parts[n].hi; bmesh.ops.delete(bm,geom=[f for f in bm.faces if ins(f.calc_center_median(),.25)],context='FACES')
if DEAD:
    # the drum is gone, the top roof has sunk to the front
    del P.parts['drum']; M_=Matrix.Translation((cx-6,cy+6,28))@Matrix.Rotation(math.radians(13),4,V((.71,.71,0)))@Matrix.Translation((-(cx-6),-(cy+6),-28)); tilt(['top'],(cx-6,cy+6,28),V((.71,.71,0)),13); SH[N0[1]:N1[1]]=[tuple([M_@V(p) for p in r_] for r_ in s_) for s_ in SH[N0[1]:N1[1]]]; CUTS[N0[0]:N1[0]]=[(k,[tuple(M_@V(p)) for p in q]) for k,q in CUTS[N0[0]:N1[0]]]
    # a hole in the roof of the dormitory: attic floor and beams below
    hx=[(13.6+math.cos(t)*a,27.4+math.sin(t)*b) for t,a,b in ((.2,6,4.6),(1.25,5.6,5.2),(2.4,6.6,4.8),(3.6,6.2,4),(4.9,5.4,4.2))]; P.g='attic'; prism(P,rect(-12,20,22,41),22.6,rect(-12,20,22,41),22.9,'black',0); [beam(P,(x,22.6,24),(x,33,31),.35,'wood',6) for x in (9,12,15,18)]; [beam(P,(5,y,z),(22,y,z),.3,'wood',6) for y,z in ((25,25),(28.5,27.4))]; poly('attic',[at(rect(5.7,20.3,21.9,34.4),23.0)],DOWN); poly('attic',[[(5.7,23.2,23.1),(5.7,34.3,23.1),(5.7,33.6,30.9)],[(5.7,34.3,23.1),(23.6,34.3,23.1),(15.2,34.3,30.6),(5.7,34.3,30.6)]],(12,27,26),inside=True,tag='wood'); mid=V((13.6,27.4)); bite(['dorm'],[((*a,0),(*(mid-V(a)-(V(b)-V(a)).normalized()*(mid-V(a)).dot((V(b)-V(a)).normalized())),0)) for a,b in sides(hx)],keep=lambda p:p.z<23.35)
    q=random.Random(21); P.g='rubble'
    for x,y,k,sx,sy in ((56,4.8,4,2.5,3.5),(5.2,-46,4,3.5,1.6),(-12,10,3,3,4),(-24,-2,2,3,3),(24,21,2,1,5)):
        for _ in range(k): X,Y,r_=x+q.uniform(-sx,sx),y+q.uniform(-sy,sy),q.uniform(1.0,2.5); A=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.8) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; B=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in A]; body('rubble',A,B); P.loft([A,B],mat=q.choice(('conc2','stone','tile')),bevel=.1)
# --- tiles of the see-through picture, 1024 x 1024: name -> place (x,y,w,h), frame (x0,z0,x1,z1), what to draw
def xr_(K,w,h,n,mat='wood',z=0): [beam(K,(-w/2,0,z+q),(w/2,0,z+q),.24,mat,6) for q in (.35,h)]; [beam(K,(-w/2+w*i/n,0,z),(-w/2+w*i/n,0,z+h+.2),.27,mat,6) for i in range(n+1)]; [beam(K,(-w/2+w*i/n,0,z+a),(-w/2+w*(i+1)/n,0,z+b),.17,mat,6) for i in range(n) for a,b in ((.35,h),(h,.35))]
def gal_(K,w,h,n,r_=2.6,skip=()): [cyl(K,-w/2+w*i/n,0,0,.5,h,'red',seg=12) for i in range(n+1) if i not in skip]; [cyl(K,-w/2+w*i/n,0,0,.75,.6,'lime2',seg=12) for i in range(n+1) if i not in skip]; bx(K,-w/2,w/2,-.4,.4,h-1.2,h-.1,'wood',.05); r_ and xr_(K,w,r_,2*n)
def galf_(K):
    gal_(K,37.6,8.3,7); q=random.Random(6); t=-18
    while t<16.5:
        w_=q.uniform(1.6,2.4)
        if abs(t+w_/2)>4.5: bx(K,t,t+w_,-.7,-.45,.5+q.uniform(-.3,.3),2.8,q.choice(('green','green','tan','redc')),.05)
        t+=w_+q.uniform(.8,2.6)
def merl_(K): [(bx(K,4.3*(i+.17),4.3*(i+.83),-.5,.5,0,2.2,('stone','stone3')[i%2],.1),bx(K,4.3*(i+.17)-.15,4.3*(i+.83)+.15,-.65,.65,2.15,2.6,'lime2',.05)) for i in range(10)]
def crown_(K,w,n,mw,h,low): bx(K,-w,w,-.3,.3,0,low,'stone3',0); [(bx(K,x,x+mw,-.3,.3,low-.1,h-.5,'stone3',.06),bx(K,x-.1,x+mw+.1,-.4,.4,h-.5,h,'lime2',.04)) for x in (-w+(2*w-mw)*i/(n-1) for i in range(n))]
def crownt_(K,w,n,mw,t): [(bx(K,x,x+mw,-.1,.1,z0,z0+t,'lime2',0),bx(K,z0-w,z0-w+t,-.1,.1,x+w,x+w+mw,'lime2',0)) for x in (-w+(2*w-mw)*i/(n-1) for i in range(n)) for z0 in (0,2*w-t)]
def open_(K): [cyl(K,x,0,0,.45,13.3,'red',seg=12) for x in (-4,4)]; xr_(K,8.1,2.5,2); bx(K,-4.06,4.06,-.4,.4,11.4,12.6,'wood',.05); bx(K,-4.06,4.06,-.3,.3,12.6,13.3,'gold',0); [bx(K,x,x+.5,-.5,.5,10.5,11.5,'wood',.05) for x in (-3.3,2.8)]
def sfr_(K): [cyl(K,-11.7+23.4*i/3,0,.3,.45,10,'red',seg=12) for i in range(4)]; bx(K,-14.4,14.4,-.5,.5,9.9,10.9,'wood',.06); bx(K,-12,12,-.3,.3,9.5,9.9,'gold',0)
def mast_(K): [beam(K,(s*1.1,0,0),(s*.7,0,16.2),.24,'rust',6) for s in (1,-1)]; w_=lambda z:1.1-.4*z/16.2; [beam(K,(s*w_(z),0,z),(-s*w_(z+2.7),0,z+2.7),.15,'rust',6) for i in range(6) for z in (2.7*i,) for s in (1,-1)]
def plum_(K): [(cyl(K,3.1*i,0,0,.72,4+.6*i,'timber',seg=12),cyl(K,3.1*i,0,4+.6*i-.1,.8,.2,'mark',seg=12)) for i in range(5)]
def dum_(K): cyl(K,0,0,0,.95,7.0,'timber',seg=14); [cyl(K,0,0,z,1.03,.32,'redc',seg=14) for z in (5.6,3.9)]; [beam(K,(-2.9,0,z),(2.9,0,z),.27,'timber',8) for z in (5.1,3.4)]; beam(K,(0,-.9,2.3),(2.3,-.9,1.2),.3,'timber',8)
def bag_(K): [beam(K,(x+k*1.1,0,0),(x,0,8.4),.3,'red',8) for x in (-7,7) for k in (1,-1)]; beam(K,(-8,0,8.4),(8,0,8.4),.36,'red',8); [(beam(K,(x,0,8.4),(x,0,6.6),.16,'dsteel',5),K.lathe((x,0,1.9),(0,0,1),[(0,.5),(.15,.95),(4.5,.95),(4.85,.3)],16,mat='tan' if i%2 else 'redc')) for i,x in enumerate((-5.6,-2.8,0,2.8,5.6))]
def wash_(K): [beam(K,(x,0,0),(x,0,7.9),.24,'rust',6) for x in (-6.3,6.3)]; beam(K,(-6.3,0,7.6),(6.3,0,7.6),.13,'rope',5); [bx(K,x,x+w_,-.1,.1,7.6-h,7.6,c_,0) for x,w_,h,c_ in ((-5.6,1.7,2.6,'green'),(-3.3,1.4,2.1,'tan'),(-1.4,1.8,2.7,'mark'),(.9,1.5,2.4,'green'),(3,2,2.8,'green'))]
def bars_(K): [beam(K,(x,0,0),(x,0,8.2),.36,'red',8) for x in (-7.5,0,7.5)]; beam(K,(-7.7,0,8.2),(7.7,0,8.2),.34,'red',8)
def bart_(K): [beam(K,(-7.7,0,z),(7.7,0,z),.34,'red',8) for z in (.35,4.25)]; [beam(K,(-7.5+15*i/12,0,.3),(-7.5+15*i/12,0,4.3),.22,'steel',6) for i in range(13)]
def wire_(K): [beam(K,(-6.5+3.25*i,0,0),(-6.5+3.25*i,0,2.45),.26,'woodd',6) for i in range(5)]; [beam(K,(-6.5,0,z),(6.5,0,z),.13,'dsteel',5) for z in (1.2,2.3)]
def wirt_(K): [beam(K,(-6.5+13*i/8,0,.2),(-6.5+13*i/8,0,6.6),.13,'dsteel',5) for i in range(9)]; [beam(K,(-6.5+3.25*(i+a),0,z0),(-6.5+3.25*(i+b),0,z0+3.2),.13,'dsteel',5) for i in range(4) for z0 in (.2,3.4) for a,b in ((0,1),(1,0))]
def net_(K): [beam(K,(x,0,0),(x,0,9.7),.42,'woodd',8) for x in (-4.3,4.3)]; beam(K,(-4.9,0,9.4),(4.9,0,9.4),.42,'wood',8); [beam(K,(-4.2+1.2*i,0,.3),(-4.2+1.2*i,0,9.4),.19,'rope',5) for i in range(1,7)]; [beam(K,(-4.2,0,1.3*i),(4.2,0,1.3*i),.19,'rope',5) for i in range(1,7)]
TILE=dict(galf=((0,0,688,152),(-19.1,0,19.1,8.4),galf_),gals=((692,0,332,152),(-10.1,0,10.1,8.4),lambda K:gal_(K,19.2,8.3,4)),low=((0,156,688,160),(-19.1,0,19.1,9),lambda K:gal_(K,37.8,9,7,0,(3,4))),galo=((692,156,224,152),(-6.2,0,6.2,8.4),lambda K:gal_(K,11.6,8.3,2)),open=((692,312,148,200),(-4.06,0,4.06,13.3),open_),merl=((0,320,688,44),(0,0,43,2.6),merl_),mtop=((0,368,688,26),(0,0,43,1.5),lambda K:[bx(K,4.3*(i+.17)-.15,4.3*(i+.83)+.15,-.1,.1,.05,1.45,'lime2',0) for i in range(10)]),
  mp=((0,398,100,52),(-2.95,0,2.95,2.9),lambda K:crown_(K,2.9,2,1.9,2.9,.75)),mpt=((104,398,100,100),(-2.95,0,2.95,5.9),lambda K:crownt_(K,2.95,2,1.9,.9)),mb=((208,398,180,60),(-5.25,0,5.25,3.45),lambda K:crown_(K,5.2,3,2.4,3.45,1.0)),mbt=((844,312,176,176),(-5.25,0,5.25,10.5),lambda K:crownt_(K,5.25,3,2.4,1.0)),post=((392,398,128,112),(-5.1,0,5.1,9),lambda K:gal_(K,9.9,9,1)),emb=((524,398,110,110),(-2.9,0,2.9,5.8),lambda K:emblem0(K,(0,0,2.9),(0,-1,0),2.7)),star=((920,156,100,100),(-1.5,0,1.5,3),lambda K:star(K,(0,0,1.45),(0,-1,0),(0,0,1),1.5,'gold',.05)),
  sfr=((0,516,460,180),(-14.4,0,14.4,11),sfr_),bars=((464,516,250,140),(-7.8,0,7.8,8.6),bars_),bart=((464,660,250,74),(-7.8,0,7.8,4.6),bart_),wire=((718,516,214,42),(-6.7,0,6.7,2.6),wire_),wirt=((718,562,214,108),(-6.7,0,6.7,6.8),wirt_),net=((718,674,160,160),(-4.9,0,4.9,9.9),net_),mast=((936,516,60,400),(-1.25,0,1.25,16.2),mast_),plum=((0,700,300,156),(-.9,0,13.3,7),plum_),plt=((0,860,300,40),(-.9,0,13.3,1.9),lambda K:[K.lathe((3.1*i,0,.95),(0,-1,0),[(0,.85),(.1,.85)],20,mat='mark') for i in range(5)]),
  bag=((304,738,320,200),(-8.1,0,8.1,9.8),bag_),dum=((628,738,84,112),(-3,0,3,8),dum_),man=((628,862,72,148),(-1.8,0,1.8,7.3),lambda K:man0(K,0,0,0,1,'green')),mant=((704,862,72,148),(-1.8,0,1.8,7.3),lambda K:man0(K,0,0,0,1,'tan')),bull=((780,862,112,130),(-2.7,0,2.7,6.4),lambda K:bull0(K,0,0,0)),wash=((0,904,300,100),(-6.5,0,6.5,8),wash_))
def tiles(S,ml,snow):
    A=np.zeros((1024,1024,4),'f4'); keep=(S.render.resolution_x,S.render.resolution_y,S.cycles.samples); S.render.film_transparent=True; S.cycles.samples=12; r=S.render.image_settings; r.file_format='PNG'; r.color_mode='RGBA'; r.color_depth='16'; W={}; S.view_settings.view_transform='Raw'
    c=bpy.data.objects.new('tc',bpy.data.cameras.new('tc')); S.collection.objects.link(c); c.data.type='ORTHO'; S.camera=c
    for k,((x,y,w,h),(x0,z0,x1,z1),f) in TILE.items():
        K=P_(); n=len(real.TEXT); f(K); del real.TEXT[n:]; o=obj(K.hi,'tile',ml,38); S.render.resolution_x,S.render.resolution_y=w,h; S.render.pixel_aspect_x,S.render.pixel_aspect_y=(1,(z1-z0)/h/((x1-x0)/w)) if (z1-z0)/h>(x1-x0)/w else ((x1-x0)/w/((z1-z0)/h),1); c.data.sensor_fit='HORIZONTAL'; c.data.ortho_scale=x1-x0; c.location=((x0+x1)/2,-60,(z0+z1)/2); c.rotation_euler=(PI/2,0,0); p=f'{out}_tile.png'; S.render.filepath=p; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); A[y:y+h,x:x+w]=a.reshape(h,w,4)[::-1]; bpy.data.images.remove(im); bpy.data.objects.remove(o); W[k]=(x/1024,1-(y+h)/1024,(x+w)/1024,1-y/1024)
    for n in range(1,11):
        for a,b in (('m','merl'),('t','mtop')): u0,v0,u1,v1=W[b]; W[f'{a}{n}']=(u0,v0,u0+(u1-u0)*n/10,v1)
    os.remove(p); S.render.pixel_aspect_x=S.render.pixel_aspect_y=1; S.render.film_transparent=False; S.render.resolution_x,S.render.resolution_y,S.cycles.samples=keep; return {f'cut{snow}':A,'tilek':np.array([*W]),'tileu':np.array([*W.values()],'f4')}
def volume(s):
    """more than 0: the faces of a shadow body look to the outside"""
    p=[V(q) for r_ in s for q in r_]; c=p[0]; m_=len(s[0]); n_=len(s); T=[t for a in range(n_-1) for b in range(m_) for t in ((a*m_+b,a*m_+(b+1)%m_,(a+1)*m_+(b+1)%m_),(a*m_+b,(a+1)*m_+(b+1)%m_,(a+1)*m_+b))]+[(0,i+1,i) for i in range(1,m_-1)]+[((n_-1)*m_,(n_-1)*m_+i,(n_-1)*m_+i+1) for i in range(1,m_-1)]; return sum((p[i]-c).dot((p[j]-c).cross(p[k]-c)) for i,j,k in T)
SH[:]=[s if volume(s)>0 else tuple(r_[::-1] for r_ in s) for s in SH]
CAMS=dict(front=((0,0,11),(104,-176,138),51),play=((0,0,11),(146,-146,186),55),back=((0,0,12),(-118,168,132),50),top=((0,0,8),(0,-150,200),50),near=((-26,-10,16),(20,-110,70),48),right=((32,0,8),(70,-90,90),50))
if __name__=='__main__':
    print('cuts',len(CUTS),'team',len(TEAM),'glow',len(GLOW),flush=True); L.run(CAMS[os.environ.get('VIEW','front')],pair=dict(rack='store',sfloor='store',stand=None,whips=None),dens=dict(slab=.85,wall=.9,berm=.6,rubble=.5,attic=.5,board=1.6,sboard=1.6,drum=1.1),cage=dict(rack=2.6,sfloor=.3,top=.9,hulk=1.2,bowl=.6,attic=8,table=1.0),tiles=tiles)
