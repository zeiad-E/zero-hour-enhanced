"""The game's version of the Chinese command center (design A2 of china_hq.py): a light model with all the detail painted into one picture.
Balcony posts, railings, the mast and the stars on the cloths are flat see-through pictures (tiles).
blender -b --factory-startup --python china_gameb.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py; china_exportb.py makes the game's files"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as L; from lowkit import *; import real, bmesh, china_hq as Q; from china_hq import octa, grow, sides, walls, length; M.update(Q.WORN); M.update(pane=('metal',(44,52,56),(30,36,40),.3,.2),tile=('stone',(116,74,52),(80,53,38),.85,0)); kit.MATS[:]=list(M); DOWN=(0,0,-9999); PI=math.pi
cx,cy,g=-26,23,54; O=lambda ap:octa(cx,cy,ap); at=lambda r,z:[(*p[:2],z) for p in r]; old={k:getattr(Q,k) for k in ('ac','xrail','garage','lattice')}
add0=Game.add
def add(s,pts,faces,mat='conc',**k):
    if getattr(s,'g','')=='dish' and mat in ('steel','dsteel'): mat='dishw'                     # joints and bolts of the dish would turn into dots
    if mat!='tyre': add0(s,pts,faces,mat='pane' if mat=='glass' else mat,**k)                # darker windows than the American ones; tyre marks would turn into dots
Game.add=add
# --- the detailed model: the approved design, in pieces, without what is too thin for the game's picture
def ac_(P,x,y,z,w=7,d=5,h=4.4,mat='white',fans=1,rot=0): k,P.g=P.g,'ac'; old['ac'](P,x,y,z,w,d,h,mat,fans,rot); P.g=k; cube('ac',x-w/2,x+w/2,y-d/2,y+d/2,z-.05,z+h+.1)
def clut(P,pts,z,seed=3): [ac_(P,x,y,z,4.6,4.2,3.2,m) for (x,y),m in zip(pts[1::6],('tan','armour','tan','armour'))]
def garage_(P,x0,x1,y0,y1,h,o0,o1,oh,wall,G=1.0):
    """a real opening with a hall behind it, and the door as its own piece"""
    bx(P,x0,o0,y0,y1,G,h,wall); bx(P,o1,x1,y0,y1,G,h,wall); bx(P,o0,o1,y0,y1,oh,h,wall,0); P.g='hall'; bx(P,o0,o1,y0+1,26,G-.5,G+.05,'slab',0); bx(P,o0,o1,26,27,G,oh,'conc2',0); [bx(P,a,b,y0+2,26,G,oh,'conc2',0) for a,b in ((o0-1,o0+.1),(o1-.1,o1+1))]; bx(P,o0,o1,y0+2,26,oh-.1,oh+1,'conc2',0); [bx(P,o0,o1,y,y+.9,oh-1.2,oh,'steel',0) for y in (4,13,22)]; [bx(P,x,x+2.6,24.4,26,G,G+7,'green',.1) for x in (41,44,62,65)]
    P.g='door'; bx(P,o0,o1,y0+1.7,y0+2.3,G,oh,'door',0); stripes(P,o0,o1,y0+1.69,G+.05,G+.8); P.g='garage'; [bx(P,a,b,y0-.35,y0+1.5,G,oh,'steel',.08) for a,b in ((o0-.1,o0+.5),(o1-.5,o1+.1))]; stripes(P,o0,o1,y0-.06,oh+.1,oh+1.1)
stripes=Q.stripes
for m in (Q,real): [setattr(m,k,v) for k,v in dict(text=text,walllamp=none,ac=ac_).items() if hasattr(m,k)]
[setattr(Q,k,none) for k in ('whip','cable','wires','path','ladder','camera','speakers','barrel','flood','flagpole','xrail','gallery','cowl','tyres','box_','crates','lattice')]; Q.clutter=clut; Q.garage=garage_; Q.P_=lambda:P; Q.FINE=.62
def dish_(P,c,r,a,mat='white',ribs=True):
    """the dish without joints between its plates: they would turn into black dots"""
    c=V(c); a=V(a).normalized(); f=lambda q:r*.34*(q/r)**2; u=a.orthogonal().normalized(); w=a.cross(u); P.lathe(c,a,[(f(r*i/12),max(r*i/12,.02)) for i in range(13)]+[(f(r*i/12)-.5,max(r*i/12,.02)) for i in range(12,-1,-1)],56,mat='dishw',smooth=True)
    for i in range(12): t=2*PI*i/12; e=u*math.cos(t)+w*math.sin(t); g=w*math.cos(t)-u*math.sin(t); P.add([tuple(c+e*q+g*k+a*(f(q)+.05)) for q in (r*.14,r*.4,r*.7,r*.98) for k in (-.16,.16)],[[2*j,2*j+1,2*j+3,2*j+2] for j in range(3)],mat='stone3',bevel=0)
    P.lathe(c-a*.3,a,[(0,r*.11),(1.0,r*.11),(1.3,r*.07)],20,mat='stone3'); P.lathe(c-a*r*.24,a,[(0,r*.17),(r*.22,r*.17)],20,mat='dishw')
def radome_(P,c,r,z_cut=-.35):
    c=V(c); R=lambda k:[(k*r*math.sin(t),max(k*r*math.cos(t),.02)) for t in (math.asin(z_cut)+(PI/2-math.asin(z_cut))*i/16 for i in range(17))]; P.lathe(c,(0,0,1),R(1),48,mat='dishw'); [P.lathe(c+V((0,0,z*r)),(0,0,1),[(-.1,r*math.sqrt(1-z*z)+.04),(.1,r*math.sqrt(1-z*z)+.04)],48,mat='stone3') for z in (0,.5)]
Q.dish=dish_; Q.radome=radome_
SPLIT=[('    # 1: foot','tower'),('band(P,U,-.5,1.6,72','deck'),('radar(P,cx+2','radar'),('cyl(P,cx-10,cy-11.5,z,2.6','ball'),('clutter(P,[(cx+2,cy+14)','deck'),('    # drain pipes','tower'),('    # gate: two','gate'),('    [bx(P,cx-9.3-1.3*i','slab'),('bags(P,[(cx-19','yard'),('    # signals','sig'),('dish(P,(-68.5','dish'),('clutter(P,[(-78,-36)','sig'),('    # garage\n','garage'),('star(P,(g,y0+1.6','door'),('    bx(P,x0+.2,x1-.2,y0-.6','garage'),
  ('    # passage','pass'),('    # wall, watch','walls'),('watch(P,-73.5','watch0'),('watch(P,75.6','watch1'),('wires(P,[(-82.3,-28)','walls'),('    generator(P,6,70','yard'),('    # forecourt','slab'),('    # security','sec'),('    for X in (16.5,)','bridge'),('    # workshop','yard'),('    screen(P','screen'),('bags(P,[(-1,-76','yard')]
src=inspect.getsource(Q.a2)
for a,n in SPLIT:
    assert src.count(a)==1,(a,src.count(a)); src=src.replace(a,f"    P.g='{n}'\n"+a if a.startswith('    ') else f"P.g='{n}'; "+a)
exec(compile(src,'a2','exec'),Q.__dict__); Q.a2(); P.g='slab'
# --- light model
def ring(g_,a,za,b,zb,c=None,**k): c=c or [sum(p[i] for p in a)/len(a) for i in (0,1)]; n=len(a); poly(g_,[[(*a[i],za),(*a[(i+1)%n],za),(*b[(i+1)%n],zb),(*b[i],zb)] for i in range(n)],(*c,(za+zb)/2) if abs(za-zb)>.6 else DOWN,**k)
def rim(g_,r,z0,z1,t,zf):
    """parapet: outside, top, inside"""
    i=grow(r,-t); ring(g_,r,z0,r,z1); ring(g_,r,z1,i,z1); c=[sum(p[k] for p in r)/len(r) for k in (0,1)]; n=len(r); poly(g_,[[(*i[k],z1),(*i[(k+1)%n],z1),(*i[(k+1)%n],zf),(*i[k],zf)] for k in range(n)],(*c,z1),inside=True)
def cap(g_,r,z): poly(g_,[at(r,z)],DOWN)
def sh(*R): SH.append(tuple([V(p) for p in r] for r in R))
def roof(g_,lo,z0,hi,z1,up=1.0,fr=1.3,o=.4,small=False,shadow=True):
    """a tiled roof with lifted corners and a dark edge"""
    n=len(lo); c=(*[sum(p[k] for p in lo)/n for k in (0,1)],z0-40); F=[]; lo=grow(lo,.35)
    for i in range(n):
        a,b,a2,b2=V(lo[i]),V(lo[(i+1)%n]),(*hi[i],z1+o),(*hi[(i+1)%n],z1+o); e=[(*a,z0+o+up*.8),(*a.lerp(b,.16),z0+o),(*a.lerp(b,.84),z0+o),(*b,z0+o+up*.8)]; e=[(*a,z0+o+up*.3),(*b,z0+o+up*.3)] if small else e; pt=math.dist(a2,b2)<.3
        F+=[[e[0],e[1],a2]] if small and pt else [[e[0],e[1],b2,a2]] if small else [[e[0],e[1],a2],[e[1],e[2],a2],[e[2],e[3],a2]] if pt else [[e[0],e[1],a2],[e[1],e[2],b2,a2],[e[2],e[3],b2]]
        m=V(c[:2]); dn=lambda q:(*(V(q[:2])+(m-V(q[:2])).normalized()*.5),q[2]-fr); poly(g_,[[p,q,dn(q),dn(p)] for p,q in zip(e,e[1:])],(*m,z0))
    poly(g_,F,c)
    if shadow and not small: sh(at(grow(lo,-1.0),z0+.2),at(hi if math.dist(hi[0],hi[1])>.5 else grow(hi,.3),z1))
CUT_=lambda k,q:CUTS.append((k,[tuple(V(p)) for p in q]))
def rail(k,r,z,h,both=False,skip=()):
    for i,(a,b) in enumerate(sides(r)):
        if i in skip: continue
        q=[(*a,z),(*b,z),(*b,z+h),(*a,z+h)]; CUT_(k,q); both and CUT_(k,[q[i_] for i_ in (1,0,3,2)])
def team(r,z0,z1,k=None): TEAM.extend([[(*a,z0),(*b,z0),(*b,z1),(*a,z1)] for i,(a,b) in enumerate(sides(r)) if k is None or i in k])
DEAD=DMG==2
# tower
ring('tower',O(49.6),.9,O(46.7),13.2); ring('tower',O(47.1),13.2,O(47.1),14.5); ring('tower',O(47.1),14.5,O(42.4),14.5); ring('tower',O(42.5),14.5,O(42.5),25.4); rail('gal',O(45.5),14.5,10.2)
for p,q in zip(O(49),O(46)):
    u=(V(p)-V((cx,cy))).normalized(); v=V((-u.y,u.x)); f=lambda c_,a_,w_:[tuple(c_+u*i+v*j) for i,j in ((-3,-w_),(a_,-w_),(a_,w_),(-3,w_))]; body('tower',at(f(V(p),4.0,2.6),.9),at(f(V(q),2.0,2.1),15.05),skip=(3,))
roof('tower',O(49.2),25.2,O(37.8),31.1,1.3)
for k,s in enumerate(sides(O(45.6))):
    a_,b_=V(s[0]),V(s[1]); d=(b_-a_).normalized(); o=V((d.y,-d.x)); Z=length(s)
    for u in ((.28,.72) if k else ()):
        c=a_+d*Z*u+o*.1; X=lambda t,e,z:(*(c+d*t-o*e),z); poly('tower',[[X(-2.4,0,26.4),X(2.4,0,26.4),X(2.4,0,31),X(0,0,32.8),X(-2.4,0,31)]],(*(c-o*9),29)); w=(*(c-o*3),28)
        if DEAD and (k*2+(u>.5))%3==0: poly('tower',[[X(t,0,26.4),X(t,6,29.6),X(t,6,31),X(t,0,31)] for t in (-2.4,2.4)]+[[X(-2.4,0,31),X(2.4,0,31),X(2.4,6,31),X(-2.4,6,31)]],w); continue
        poly('tower',[[X(t,0,26.4),X(t,6,29.6),X(t,0,31)] for t in (-2.4,2.4)],w); poly('tower',[[X(t,-1.1,30.8),X(0,-1.1,33.5),X(0,7.4,33.5),X(t,7.4,30.8)] for t in (-2.9,2.9)],w)
rim('tower',O(38.85),30.6,33.4,1.2,32.05); ring('tower',O(37.65),32.05,O(31.3),32.05); rail('xr',O(38.4),33.3,2.4); ring('tower',O(31.5),32.05,O(29.7),45.2); W3=walls(O(31),31.5,O(29.2),43); [onwall('tower',W3[k],.12,.88,.10,.95,.3,1.8) for k in (1,3,5,7)]
roof('tower',O(33),45.4,O(25.7),49.8,1.1,small=True); ring('tower',O(26),49.6,O(26),51.05); ring('tower',O(26),51.05,O(21.9),50.6); ring('tower',O(22),50.6,O(22),61); rail('gal2',O(24.9),51,9.4)
roof('tower',O(27.8),60.8,O(20.4),65,1.1,small=True); rim('tower',O(21),64.6,67.05,1.1,66.05); ring('tower',O(19.9),66.05,O(17.7),66.05); ring('tower',O(17.8),66.05,O(17.8),72.1); rail('xr',O(20.6),67,2.3)
ring('deck',O(19.1),72,O(19.1),73.15); ring('deck',O(19.1),73.15,O(16.8),73.15); ring('deck',O(16.8),73.15,O(19),79); ring('deck',O(21.25),78.9,O(21.25),81.75); cap('deck',O(21.25),81.75); D0=len(CUTS); rail('xr',O(20.6),81.7,2.0,True); D1=len(CUTS); T0=len(TEAM); team(O(21.45),80.55,81.75); T1=len(TEAM); S0=len(SH)
up=(at(O(17.5),66),at(O(16.5),73.1),at(O(18.7),79.05),at(O(20.9),79.15),at(O(20.9),81.5))      # behind the glass, then out under the deck
if not DEAD: sh(at(O(42),1.05),at(O(42.2),25.2),at(O(31),31.6),at(O(21.6),50.5),at(O(21.6),60.5),*up); [sh(at(O(r0),z0),at(O(r1),z1)) for r0,z0,r1,z1 in ((48.6,25.4,38.2,30.8),)]
else: sh(at(O(42),1.05),at(O(42.2),25.2),at(O(31),31.6),at(O(28.4),45)); [sh(at(O(r0),z0),at(O(r1),z1)) for r0,z0,r1,z1 in ((48.6,25.4,38.2,30.8),)]
# radar plate, ball, mast
c,s=math.cos(.3),math.sin(.3); rf=lambda X,Y,Z:(cx+2+X*c-(Y+Z*.2)*s,cy+2+X*s+(Y+Z*.2)*c,88.2+Z); fr_=lambda e,Z:[rf(X,Y,Z) for X,Y in ((-9.1+e,-1.55+e),(9.1-e,-1.55+e),(9.1-e,.6-e),(-9.1+e,.6-e))]; body('radar',fr_(0,-.1),fr_(0,9.95),bot=True); sh(fr_(.1,0),fr_(.1,9.8)); body('radar',oc(cx+2,cy+2,2.2,6,81.7),oc(cx+2,cy+2,2.2,6,88.6),top=False)
def ball(c_,r,n,S): R=[[(c_[0]+r*math.cos(t)*math.cos(2*PI*i/n),c_[1]+r*math.cos(t)*math.sin(2*PI*i/n),c_[2]+r*math.sin(t)) for i in range(n)] for t in S]; poly('ball',[[a[i],a[(i+1)%n],b[(i+1)%n],b[i]] for a,b in zip(R,R[1:]) for i in range(n)]+[[R[-1][i],R[-1][(i+1)%n],(c_[0],c_[1],c_[2]+r)] for i in range(n)],c_,smooth=True)
ball((cx-10,cy-11.5,85.8),4.3,10,(-.45,.45)); body('ball',oc(cx-10,cy-11.5,2.7,6,81.7),oc(cx-10,cy-11.5,2.7,6,84.4),top=False)
def mast(x,y,z,k='mast',w=1.9,h=17.4): [(CUT_(k,q),CUT_(k,[q[i] for i in (1,0,3,2)])) for q in ([(x-w*a,y-w*b,z),(x+w*a,y+w*b,z),(x+w*a,y+w*b,z+h),(x-w*a,y-w*b,z+h)] for a,b in ((1,0),(0,1)))]
mast(cx+10,cy+9,81.6); D2=len(CUTS); D3=len(SH)
# gate
y0=-64; r=rect(cx-18.7,cx+18.7,-60.5,-22); body('gate',at(r,.9),at(r,23.6),top=False,skip=(0,2),shadow=True); poly('gate',[[(cx-9.5,-61.6,.9),(cx+9.5,-61.6,.9),(cx+9.5,-61.6,15),(cx-9.5,-61.6,15)]],(cx,0,8)); cube('gate',cx-9.7,cx+9.7,-64.5,-59,14.7,22.6,bot=True,skip=(1,2,3))
roof('gate',rect(cx-22,cx+22,-63,-23.5),22.8,rect(cx-11.4,cx+11.4,-52,-34),28.0)
for k in (1,-1):
    X=cx+k*15; a_,b_=rect(X-6.4,X+6.4,-68.6,-55.5),rect(X-4.8,X+4.8,-67,-57); body('gate',at(a_,.9),at(b_,19),top=False,skip=(2,),shadow=True); b_=rect(X-4.3,X+4.3,-66.5,-57.5); e=grow(b_,1.05); body('gate',at(e,18.7),at(e,19.85),skip=(2,)); body('gate',at(grow(b_,-.1),19.8),at(grow(b_,-.1),27),top=False,skip=(2,))
    if not (DEAD and k==1): roof('gate',grow(b_,3),26.8,[(X-.05,-62.05),(X+.05,-62.05),(X+.05,-61.95),(X-.05,-61.95)],32,.9,small=True)
    else: cap('gate',grow(b_,-.1),27)
    TEAM.append([(X-2.3,-69.35,5.5),(X+2.3,-69.35,5.5),(X+2.3,-69.3,17.4),(X-2.3,-69.3,17.4)]); CUT_('star',[(X-1.5,-69.6,12.3),(X+1.5,-69.6,12.3),(X+1.5,-69.55,15.3),(X-1.5,-69.55,15.3)])
r=rect(cx-11.7,cx+11.7,-52.7,-33.3); cube('gate',cx-11.7,cx+11.7,-52.7,-33.3,26.5,29.95); rail('xr',grow(r,-.3),29.9,2.0); q=rect(cx-7.5,cx+7.5,-49.1,-36.9); body('gate',at(q,29.8),at(q,36.1),top=False,shadow=True); e=grow(q,1.75); body('gate',at(e,35.9),at(e,37.4)); rail('xr',grow(e,-.3),37.3,1.9); team(grow(e,.2),36.1,37.35)
# signals house and dish
r=rect(-81.1,-55.9,-60.1,-31.9); body('sig',at(r,.9),at(r,16),top=False,shadow=True); e=grow(r,1.05); ring('sig',e,15.9,e,18.45); tray('sig',(-82.15,-54.85,-61.15,-30.85),(-80.4,-56.6,-59.4,-32.6),18.45,16.5); team(grow(r,1.3),17.0,18.1); rail('xr',grow(r,.3),18.3,2.0); body('sig',at(rect(-72.8,-64.2,-46.3,-37.7),16.4),at(rect(-71.2,-65.8,-44.3,-39.7),20)); body('sig',at(rect(-71.2,-65.8,-44.3,-39.7),20),at(rect(-71.2,-65.8,-44.3,-39.7),27.9))
dc,da=V((-68.5,-45.2,29.6)),V((-.12,-.76,.62)).normalized(); du=da.orthogonal().normalized(); dw=da.cross(du); N=14; dr=lambda q,o:[dc+(du*math.cos(2*PI*i/N)+dw*math.sin(2*PI*i/N))*q+da*(11*.34*(q/11)**2+o) for i in range(N)]; A=[dr(4.6,.15),dr(10.9,.15)]; J=lambda a,b:[[a[i],a[(i+1)%N],b[(i+1)%N],b[i]] for i in range(N)]
poly('dish',[A[0]]+J(A[0],A[1]),dc-da*90,smooth=True); B_=[dr(4.6,-.75),dr(10.9,.15)]; poly('dishb',[B_[0]]+J(B_[0],B_[1]),dc+da*90,smooth=True); pole('dish',dc,dc+da*8.3,.22,None,3); DI=len(SH); sh(dr(4.5,-.5),dr(10.5,.19),dr(4.5,0))
# garage
x0,x1,Y0,Y1=31,77,-13,66; r=rect(31.3,76.6,-7.3,62.5); poly('garage',[[(*r[i],.9),(*r[(i+1)%4],.9),(*r[(i+1)%4],25.6),(*r[i],25.6)] for i in (1,2,3)],(54,25,12)); poly('garage',[[(39.5,-10.3,19.2),(68.5,-10.3,19.2),(68.5,-10.3,25.6),(39.5,-10.3,25.6)]],(54,20,12)); poly('garage',[[(39.5,-10.3,19.2),(68.5,-10.3,19.2),(68.5,-6,19.2),(39.5,-6,19.2)]],(54,0,99)); poly('garage',[[(39.5,-10.3,25.6),(68.5,-10.3,25.6),(68.5,-8.7,25.6),(39.5,-8.7,25.6)]],DOWN); poly('garage',[[(g+k*26,Y0,25.5),(g+k*26,Y1,25.5),(g+k*22.4,Y1,26.8),(g+k*22.4,Y0,26.8)] for k in (1,-1)],(54,0,99))
SH.append((at(rect(31.5,76.4,26.1,62.3),1),at(rect(31.5,76.4,26.1,62.3),25 if not DEAD else 24.1))); [SH.append((at(rect(a,b,-7,26.2),1),at(rect(a,b,-7,26.2),25 if not DEAD else 24.1))) for a,b in ((31.5,39.2),(68.8,76.4))]; SH.append((at(rect(39.1,68.9,-10,26.3),19.4),at(rect(39.1,68.9,-10,26.3),25 if not DEAD else 24.1)))
h=rect(39.55,68.45,-7.9,26); poly('hall',[[(*h[i],1.05),(*h[(i+1)%4],1.05),(*h[(i+1)%4],18.8),(*h[i],18.8)] for i in (1,2,3)]+[at(h,1.05),at(h,18.8)],(54,8,9),inside=True); body('door',[(39.5,-6.42,1),(68.5,-6.42,1),(68.5,-5.65,1),(39.5,-5.65,1)],[(39.5,-6.42,18.8),(68.5,-6.42,18.8),(68.5,-5.65,18.8),(39.5,-5.65,18.8)])
for k in (1,-1): a,b=sorted((g+k*14.5,g+k*23.9)); body('garage',at(rect(a,b,-12.6,-3),.9),at([(a,-11.1),(b,-11.1),(b,-3),(a,-3)],21),top=False,skip=(2,)); body('garage',at(rect(a-.3,b+.3,-12,-3),20.9),at(rect(a-.3,b+.3,-12,-3),22.2),skip=(2,)); sh(at(rect(a+.2,b-.2,-10.8,-7.2),1),at(rect(a+.2,b-.2,-10.8,-7.2),22))
pf=lambda t,k,o=.45:(g+k*(3.4+23*(1-t)),25.6+9*t**1.3+.9*(1-t)**2+o); ts=(0,.45,1)
for k in (1,-1):
    e=[pf(t,k) for t in ts]; poly('garage',[[(a[0],Y0,a[1]),(b[0],Y0,b[1]),(b[0],Y1,b[1]),(a[0],Y1,a[1])] for a,b in zip(e,e[1:])],(54,25,-60)); a=e[0]; poly('garage',[[(a[0],Y0,a[1]),(a[0],Y1,a[1]),(a[0]-k*.4,Y1,a[1]-1.3),(a[0]-k*.4,Y0,a[1]-1.3)]],(54,25,20)); [poly('garage',[[(p[0],y,p[1]),(q[0],y,q[1]),(q[0],y,q[1]-1.9),(p[0],y,p[1]-1.9)] for p,q in zip(e,e[1:])],(54,25,28)) for y in (Y0,Y1)]; poly('garage',[[(g+k*5,Y0,37.3),(g+k*5,Y1,37.3),(g,Y1,40.3),(g,Y0,40.3)]],(54,25,0)); poly('garage',[[(g+k*3.45,Y0+1,33.8),(g+k*3.45,Y1-1,33.8),(g+k*3.45,Y1-1,37.6),(g+k*3.45,Y0+1,37.6)]],(54,25,35))
[poly('garage',[[(32,y,25.4),(76,y,25.4),(61.4,y,32.4),(57.4,y,34.2),(50.6,y,34.2),(46.6,y,32.4)]],(54,25,28)) for y in (-8.75,62.15)]; [poly('garage',[[(50.5,y,34),(57.5,y,34),(57.5,y,37.5),(50.5,y,37.5)]],(54,25,35)) for y in (Y0+.9,Y1-.9)]; [poly('garage',[[(48.9,y,37.1),(59.1,y,37.1),(54,y,40.3)]],(54,25,38)) for y in (Y0,Y1)]
gs=lambda Q,y0,y1:SH.append(tuple([(x,y,z) for x,z in Q] for y in (y0,y1)))
RD=[(56.9,33.6),(56.9,37.6),(54,39.7),(51,37.6),(51,33.6)]; RL=[(50.6,33.6),(37.95,28.7),(32.6,26.6),(32.6,25.9)]; RR=[(108-a,b) for a,b in RL[::-1]]
gs(RD,-8.6,62)                                                # the lantern, then the roof itself: each bulges outwards only
if not DEAD: gs(RL+RR,-8.6,62)
else: gs(RL+[(56.8,25.9),(56.8,33.5)],-8.6,62); [gs([(57,25.9)]+RR+[(57,33.6)],a,b) for a,b in ((-8.6,-6.1),(44.1,62))]
a=[(53,39.55),(53,41.0),(55,41.0),(55,39.55)]; TEAM.extend([[(a[i][0],Y0-.45,a[i][1]),(a[i][0],Y1+.45,a[i][1]),(a[i+1][0],Y1+.45,a[i+1][1]),(a[i+1][0],Y0-.45,a[i+1][1])] for i in (0,1,2)]+[[(53,y,39.5),(55,y,39.5),(55,y,41),(53,y,41)] for y in (Y0-.45,Y1+.45)])
for y,k in ((15,1),(15,-1),(37,1),(37,-1)):
    X=lambda t,e,z:(g+k*(19.15-e),y+t,z); w=(g+k*14,y,28); poly('garage',[[X(-3.1,0,26.4),X(3.1,0,26.4),X(3.1,0,30.6),X(0,0,32.3),X(-3.1,0,30.6)]],w); poly('garage',[[X(t,0,26.6),X(t,7,30.3),X(t,0,30.6)] for t in (-3.1,3.1)],w); poly('garage',[[X(t,-1.1,30.3),X(0,-1.1,33.1),X(0,9,33.1),X(t,9,30.3)] for t in (-4,4)],w)
# passage, tanks, walls, watch towers, screen, yard
cube('pass',18.6,31.5,33.1,48.9,.9,17.95); cube(None,19,31,34,48,1,17.5,shadow=True); [pole('pass',(80.3,y+.3,6.2),(80.3,y+13.7,6.2),2.45,None,6,'') for y in (8,26)]; [poly('pass',[[(p[0],y,p[2]) for p in [(80.3+2.45*math.cos(PI/3*i),y,6.2+2.45*math.sin(PI/3*i)) for i in range(6)]]],(80.3,m,6.2)) for y,m in ((8.3,15),(21.7,15),(26.3,33),(39.7,33))]
WP=[(-82.3,-28),(-82.3,76.3),(82.3,76.3),(82.3,4)]
for i,(a,b) in enumerate(zip(WP,WP[1:])):
    A_,B2=V(a),V(b); d=(B2-A_).normalized(); o=V((d.y,-d.x)); ext=lambda p,e:p-d*(e if i==1 else 0) if p==A_ else p+d*(e if i==1 else 0); T_=lambda p,e,z:(*(ext(p,1.3)+o*e),z); m=(*((A_+B2)/2),5)
    poly('walls',[[T_(A_,e,.9),T_(B2,e,.9),T_(B2,e,9.6),T_(A_,e,9.6)] for e in (-1.3,1.3)]+[[T_(A_,e,9.5),T_(B2,e,9.5),T_(B2,0,11.9),T_(A_,0,11.9)] for e in (-2.15,2.15)],m); [poly('walls',[[T_(p,-1.3,.9),T_(p,1.3,.9),T_(p,2.1,9.5),T_(p,0,11.9),T_(p,-2.1,9.5)]],m) for p in ((A_,) if i==0 else (B2,) if i==2 else ())]; E0,E1=d*(.2 if i==0 else 0),d*(-.2 if i==2 else 0); sh([V(T_(p,e,1))+V((*t,0)) for p,e,t in ((A_,-1.1,E0),(B2,-1.1,E1),(B2,1.1,E1),(A_,1.1,E0))],[V(T_(p,e,11))+V((*t,0)) for p,e,t in ((A_,-.6,E0),(B2,-.6,E1),(B2,.6,E1),(A_,.6,E0))])
WT=((-73.5,67.5,33,6.2),(75.6,69.6,27,5.4)); WC=[]
for i,(X,Y,h_,w) in enumerate(WT):
    n,a=f'watch{i}',(len(SH),len(CUTS)); q,u=rect(X-w-.4,X+w+.4,Y-w-.4,Y+w+.4),rect(X-w+1.2,X+w-1.2,Y-w+1.2,Y+w-1.2); body(n,at(q,.9),at(u,h_),top=False,shadow=True); e=grow(rect(X-w+1.6,X+w-1.6,Y-w+1.6,Y+w-1.6),1.4); body(n,at(e,h_-.3),at(e,h_+1))
    if not (DEAD and i==1): rail('post',grow(e,-.5),h_+.95,9,True); roof(n,rect(X-w-1.2,X+w+1.2,Y-w-1.2,Y+w+1.2),h_+9.6,rect(X-.05,X+.05,Y-.05,Y+.05),h_+15,1.0,small=True)
    WC.append((range(a[0],len(SH)),range(a[1],len(CUTS))))
X,Y=-68.5,-71; cube('screen',X-11.2,X+11.2,Y-2.5,Y+2.5,.9,3.1); cube('screen',X-10.1,X+10.1,Y-1.75,Y+1.75,3,16.5,top=False); cube(None,X-9.8,X+9.8,Y-1.3,Y+1.3,1,16.4,shadow=True); roof('screen',rect(X-12.2,X+12.2,Y-3.6,Y+3.6),17.4,rect(X-9.4,X+9.4,Y-.05,Y+.05),20.8,.7,small=True)
[cube('yard',x-7.4,x+7.4,66.6,73.3,.9,7.7) for x in (6,24)]; cube('yard',-80.9,-71.1,-20.2,.2,.9,11.3)
for a,b in (((-45,-76),(-38,-76)),((-14,-76),(-7,-76)),((-1,-76),(6,-76))): a,b=V(a),V(b); d=(b-a).normalized(); o=V((d.y,-d.x))*1.15; c_=[tuple(p) for p in (a+o,b+o,b-o,a-o)]; body('yard',at(c_,.9),at([tuple(p) for p in (a+o*.8,b+o*.8,b-o*.8,a-o*.8)],4.9))
pole('whips',(79.5,-12,G),(79.5,-12,47),.32,.2,4,'white'); body('yard',at(rect(77.2,81.8,-14.3,-9.7),.9),at(rect(78.1,80.9,-13.4,-10.6),3.4)); [lamp(x,y,G,24,l,3) for x,y,l in ((37,-22,(.4,-1)),(80.5,-46,(-1,-.3)))]
# security house and bridge
r=rect(5.5,33.5,-66.5,-37.5); body('sec',at(r,.9),at(r,12.6),top=False,shadow=True); e=rect(3.3,35.7,-68.7,-35.3); body('sec',at(e,12.1),at(e,13.2)); q=rect(6.5,32.5,-65.5,-38.5); body('sec',at(q,13.1),at(q,23),top=False,shadow=True); rail('gal',grow(e,-.6),13.15,8.7); roof('sec',rect(2.4,36.6,-69.6,-34.4),22.6,rect(12.3,26.7,-59.2,-44.8),27.1); cube('sec',12,27,-59.5,-44.5,25,29.3); rail('xr',rect(12.3,26.7,-59.2,-44.8),29.2,1.9)
X,Y=19.5,-53; body('sec',at(rect(X-4.5,X+4.5,Y-3.9,Y+3.9),29.2),at(rect(X-5.2,X+5.2,Y-4.6,Y+4.6),34.6),top=False,shadow=True); e=rect(X-6.25,X+6.25,Y-5.65,Y+5.65); body('sec',at(e,34.5),at(e,36.15)); team(grow(e,.2),35.2,36.1); TEAM.append([(17.9,-69.3,13.8),(21.1,-69.3,13.8),(21.1,-69.3,20.9),(17.9,-69.3,20.9)]); CUT_('star',[(18.4,-69.45,17.2),(20.6,-69.45,17.2),(20.6,-69.45,19.4),(18.4,-69.45,19.4)])
cube('bridge',13.6,19.4,-39,-4,13.3,14.4,bot=True); [cube('bridge',13.6,19.4,y-.7,y+.7,.9,13.4,top=False) for y in (-28,-15)]; poly('bridge',[[(16.5+k*4.1,-35.4,21.1),(16.5+k*4.1,-7,21.1),(16.5,-7,23.7),(16.5,-35.4,23.7)] for k in (1,-1)],(16.5,-20,0)); poly('bridge',[[(12.4,y,21.1),(20.6,y,21.1),(16.5,y,23.7)] for y in (-35.4,-7)],(16.5,-20,21)); [CUT_('xr',q) for k in (1,-1) for q in ([(16.5+k*2.7,-5,14.3),(16.5+k*2.7,-38.5,14.3),(16.5+k*2.7,-38.5,17.2),(16.5+k*2.7,-5,17.2)],) for q in (q,[q[i] for i in (1,0,3,2)])]; sh(at(rect(12.8,20.2,-35,-7.4),21.2),at(rect(16.2,16.8,-35,-7.4),23.3)); cube(None,13.8,19.2,-38.8,-4.2,13.4,14.2,shadow=True)
# ground: only what can be seen of it
foot=((-58,6,-9,55),(-44.6,-7.4,-60.4,-22),(-81,-56,-60,-32),(31.4,39.5,-7,62),(39.5,68.5,-7.8,62),(68.5,76.4,-7,62),(6,33,-66,-38)); X=sorted({-84,84,*[v for f in foot for v in f[:2]]}); Y=sorted({-78,78,*[v for f in foot for v in f[2:]]}); B2={}
for a,b in zip(Y,Y[1:]):
    run=None
    for c_,d in [*zip(X,X[1:]),(99,99)]:
        free=c_<90 and not any(f[0]<=c_ and d<=f[1] and f[2]<=a and b<=f[3] for f in foot)
        if free: run=(run[0] if run else c_,d)
        elif run: B2.setdefault(run,[]).append([a,b]); run=None
for (c_,d),S in B2.items():
    m=[S[0]]
    for a,b in S[1:]: m[-1][1]=b if m[-1][1]==a else m[-1][1]; m[-1][1]==b or m.append([a,b])
    poly('slab',[at(rect(c_,d,a,b),G) for a,b in m],DOWN)
ring('slab',rect(-85.5,85.5,-79.5,79.5),-.3,rect(-84,84,-78,78),G,tag='small')
# --- night
for k in range(8): L_=walls(O(22.1),50.6,O(22.1),61)[k]; shine('win',[onq(L_,u,v,.15) for u,v in ((.08,.3),(.92,.3),(.92,.78),(.08,.78))],.8); L_=walls(O(16.9),73.2,O(19.1),79)[k]; shine('win',[onq(L_,u,v,.12) for u,v in ((.03,.05),(.97,.05),(.97,.95),(.03,.95))],.9)
[shine('win',[onq(W3[k],u+a,v,1.0) for a,v in ((-.07,.36),(.07,.36),(.07,.64),(-.07,.64))],.8) for k,U in ((0,(.17,.83)),(2,(.18,.5,.82)),(6,(.18,.5,.82)),(4,(.18,.82))) for u in U]
for q,z0,z1 in ((rect(cx-7.6,cx+7.6,-49.2,-36.8),31.2,35),(rect(6.4,32.6,-65.6,-38.4),16,20),(rect(X0:=14.3,24.7,-57.6,-48.4),31,34.2)): [shine('win',[onq(w,u,v,.1) for u,v in ((.08,0),(.92,0),(.92,1),(.08,1))],.85) for i,w in enumerate(walls(q,z0,q,z1)) if i!=2]
[shine('win',[(x,y,13.2),(x,y+17,13.2),(x,y+17,19.2),(x,y,19.2)][::1 if x>54 else -1]) for x in (76.8,31.1) for y in (3,24,45)]
for x,y,r in ((54,-30,17),(54,-58,12),(cx,-73,12),(20,-26,12),(-64,-20,13)): r=min(r,82-abs(x),77-abs(y)) if abs(y)>60 else r; shine('spot',[(x-r,y-r,1.2),(x+r,y-r,1.2),(x+r,y+r,1.2),(x-r,y+r,1.2)])
for x,y,z in ((cx+10,cy+9,99),): [shine('red',[(x-a,y-b,z-1.3),(x+a,y+b,z-1.3),(x+a,y+b,z+1.3),(x-a,y-b,z+1.3)]) for a,b in ((1.3,0),(0,1.3))]
# --- damage
HQ=lambda n,q,u,v,r:hole(n,q,u,v,r); F_=walls(O(49),G,O(46),13.5); U4=walls(O(22),50.6,O(22),60); GR=lambda k:[(g+k*26.4,Y0 if 0 else -13,26.9),(g+k*26.4,66,26.9),(g+k*3.4,66,35),(g+k*3.4,-13,35)][::1 if k>0 else -1]; GW=walls(rect(32,76,-7.4,62),G,rect(32,76,-7.4,62),25); SW=walls(rect(6,33,-66,-38),G,rect(6,33,-66,-38),12.4); SG=walls(rect(-81,-56,-60,-32),G,rect(-81,-56,-60,-32),16); WQ=lambda i:walls(rect(WT[i][0]-WT[i][3],WT[i][0]+WT[i][3],WT[i][1]-WT[i][3],WT[i][1]+WT[i][3]),G,rect(WT[i][0]-WT[i][3]+1.6,WT[i][0]+WT[i][3]-1.6,WT[i][1]-WT[i][3]+1.6,WT[i][1]+WT[i][3]-1.6),WT[i][2]); TG=lambda k:walls(rect(cx+k*15-5.8,cx+k*15+5.8,-68,-56),G,rect(cx+k*15-4.3,cx+k*15+4.3,-66.5,-57.5),19)
if DMG: [HQ(*a) for a in (('tower',W3[0],.78,.5,3.4),('tower',W3[2],.3,.55,3.8),('tower',W3[6],.6,.5,3.8),('tower',W3[4],.4,.5,3.6),('tower',F_[1],.5,.5,3.4),('tower',F_[6],.5,.5,3.6),('garage',GW[1],.3,.55,4),('garage',GW[2],.3,.5,4),('sec',SW[1],.5,.5,3.4),('sig',SG[0],.4,.55,3.4),('sig',SG[3],.5,.5,3.6),('watch0',WQ(0)[0],.5,.55,2.8),('watch1',WQ(1)[1],.5,.5,2.6),('gate',TG(1)[0],.5,.72,2.2))]
if DEAD: [HQ(*a) for a in (('tower',W3[0],.2,.5,4),('tower',W3[2],.75,.5,4.2),('tower',W3[4],.8,.5,4),('tower',F_[2],.5,.5,4.2),('tower',F_[4],.3,.5,4),('tower',F_[5],.6,.5,4),('garage',GW[1],.7,.5,5),('garage',GW[2],.75,.5,4.6),('garage',GW[3],.5,.5,5),('sec',SW[0],.16,.6,3),('sec',SW[2],.5,.5,4),('sig',SG[1],.5,.5,3.6),('sig',SG[2],.5,.5,4),('watch0',WQ(0)[2],.5,.7,3),('gate',TG(-1)[0],.5,.4,2.6))]
def bite(names,planes,keep=lambda p:False):
    """takes away what lies inside all the planes: cleanly from the light model, along a ragged line from the detailed one; planes: (point, normal to the outside that goes)"""
    PL=[(V(a),V(n).normalized()) for a,n in planes]; ins=lambda p,e=0:all((p-a).dot(n)>e for a,n in PL) and not keep(p)
    for n in names:
        if n in LO:
            bm=LO[n].lo
            for a,m in PL: F=[f for f in bm.faces if not keep(f.calc_center_median()) and all(max((v.co-b).dot(n_) for v in f.verts)>.01 for b,n_ in PL)]; bmesh.ops.bisect_plane(bm,geom=[*{v for f in F for v in f.verts},*{e for f in F for e in f.edges},*F],plane_co=a,plane_no=m,dist=.001)
            bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3]); bmesh.ops.delete(bm,geom=[f for f in bm.faces if ins(f.calc_center_median())],context='FACES')
        if n in P.parts: bm=P.parts[n].hi; bmesh.ops.delete(bm,geom=[f for f in bm.faces if ins(f.calc_center_median(),.25)],context='FACES')
def lean(names,sh_,cut_,at_,axis,deg,team_=()):
    have=[n for n in names if n in LO or n in P.parts]; tilt(have,at_,axis,deg); M_=Matrix.Translation(at_)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-V(at_))
    for i in sh_: SH[i]=tuple([M_@V(p) for p in r] for r in SH[i])
    for L_,I in ((CUTS,cut_),(TEAM,team_)):
        for i in I: L_[i]=(L_[i][0],[tuple(M_@V(p)) for p in L_[i][1]]) if L_ is CUTS else [tuple(M_@V(p)) for p in L_[i]]
if DMG: lean(['dish','dishb'],[DI],(),(-68.5,-45.2,28),'X',(0,9,26)[DMG])
if DEAD:
    TB=[((cx-1,cy+1,52),(.58,-.60,.40)),((cx-3,cy,47),(.93,-.10,.30)),((cx,cy+3,47),(-.10,-.93,.30))]; bite(['tower','ac'],TB,keep=lambda p:p.z<45.3 or abs(p.x-cx)>40)
    # what is seen through the break: the floors and the inner side of the walls
    P.g='inner'; prism(P,O(21.3),50.2,O(21.3),50.7,'conc2',0); prism(P,O(20),61.2,O(20),61.9,'conc2',0); Q.band(P,O(21.9),-1.2,-.5,50.6,61.5,'mortar',0); Q.band(P,O(17.5),-1.2,-.5,61.8,72,'mortar',0); q=random.Random(3)
    for z,R_ in ((50.7,17),(61.9,13)): [P.loft([[(X+r_*math.cos(a),Y+r_*math.sin(a),z) for a in (.3,1.4,2.7,4,5.2)],[(X+r_*.5*math.cos(a),Y+r_*.5*math.sin(a),z+r_*.6) for a in (.3,1.4,2.7,4,5.2)]],mat=q.choice(('conc2','tile','stone','wood')),bevel=.05) for _ in range(34) for X,Y,r_ in [(cx+q.uniform(-R_,R_),cy+q.uniform(-R_,R_),q.uniform(.6,1.9))]]
    prism(P,O(29),44.8,O(29),45.25,'conc2',0); cap('inner',O(29.3),45.3); cap('inner',O(21.3),50.75); cap('inner',O(20),61.95); [poly('inner',[[(*a,z0),(*b,z0),(*b,z1),(*a,z1)] for a,b in sides(O(r_))],(cx,cy,(z0+z1)/2),inside=True) for r_,z0,z1 in ((20.9,50.75,61.9),(16.4,61.95,72.2))]; bite(['inner'],TB,keep=lambda p:p.z<50.9)
    k=[i for i,(n,q) in enumerate(CUTS) if all(V(q[0]).lerp(V(q[1]),.5)[j]>-999 for j in range(3)) and all((V(q[0]).lerp(V(q[2]),.5)-V(a)).dot(V(n_))>-3 for a,n_ in TB) and q[0][2]>46 and i<D0]; SHIFT=len(k); [CUTS.pop(i) for i in reversed(k)]; D0-=SHIFT; D1-=SHIFT; D2-=SHIFT; WC=[(a,range(b.start-SHIFT,b.stop-SHIFT)) for a,b in WC]
    for ra,rb,z0,z1,a_ in ((21.05,21.85,50.8,60.5,7.5),(16.6,17.3,66,72,10.5)):                # what still stands of the walls
        for (a,b),(c_,d) in zip(sides(O(ra)),sides(O(rb))):
            a,b,c_,d=(*(tuple(V(p).lerp(V(q),.004)) for p,q in ((a,b),(b,a),(c_,d),(d,c_))),)
            if all(p[0]-cx<-a_ or p[1]-cy>a_ for p in (a,b)): sh(at([a,b,d,c_],z0),at([a,b,d,c_],z1))
    # the glass deck hangs over the break, the radar and the mast are down
    bite(['deck'],[((cx+9,cy-9,70),(.7,-.7,.12)),((cx+4,cy-6,70),(.8,-.3,0)),((cx+4,cy-6,70),(-.1,-.9,0))]); del CUTS[D0:D2]; SHIFT=D2-D0; WC=[(a,range(b.start-SHIFT,b.stop-SHIFT)) for a,b in WC]; TEAM[:]=[q for i,q in enumerate(TEAM) if not (T0<=i<T1 and (V(q[0][:2]).lerp(V(q[1][:2]),.5)-V((cx,cy))).normalized().dot(V((.7,-.71)))>.3)]
    P.g='inner'; prism(P,O(16),72.3,O(16),73,'conc2',0); cap('inner',O(16),73.05); bite(['inner'],[((cx+5,cy-5,72.5),(.7,-.7,0)),((0,0,72.3),(0,0,1))]); nT=range(T0,T0+sum(1 for i in range(T0,len(TEAM)) if TEAM[i][0][2]>80)); SLAB=[]
    for a,b in sides(O(20.5)):                                # without the piece that broke off
        e=lambda p:p[0]-cx-(p[1]-cy)-15.5
        if e(a)<=0: SLAB.append(a)
        if e(a)*e(b)<0: t=e(a)/(e(a)-e(b)); SLAB.append(tuple(V(a).lerp(V(b),t)))
    SH.append((at(SLAB,80.4),at(SLAB,81.4))); lean(['deck','ball','radar'],[D3-1,len(SH)-1],(),(cx-8,cy+8,73),V((.71,.71,0)),15,nT); lean(['radar'],[D3-1],(),(cx+2,cy+2,83),'X',52)
    # a hole in the garage roof
    hx=[(g+12.5+math.cos(t)*r_,20+math.sin(t)*r_*1.5) for t,r_ in zip((.2,1.3,2.5,3.6,4.9),(11,10,9,8.5,12))]; P.g='ginner'; prism(P,rect(33,75,-6,60),24,rect(33,75,-6,60),24.4,'black',0); [beam(P,(g+4,y,33),(g+22,y,26.6),.45,'wood',6) for y in (4,10,16,22,28,34)]; [beam(P,(x,-4,25.5),(x,42,25.5),.3,'wood',6) for x in (60,67,74)]; poly('ginner',[at(rect(g+3,75,-6,44),24.5)],DOWN); bx(P,g+2,g+2.9,-6,44,24,33,'mortar',0); poly('ginner',[[(g+3,-6,24.5),(g+3,44,24.5),(g+3,44,33.6),(g+3,-6,33.6)]],(g,20,29)); mid=V((sum(p[0] for p in hx)/5,sum(p[1] for p in hx)/5)); bite(['garage'],[((*a,0),(*(mid-V(a)-(V(b)-V(a)).normalized()*(mid-V(a)).dot((V(b)-V(a)).normalized())),0)) for a,b in sides(hx)],keep=lambda p:p.z<26)
    lean(['watch0'],WC[0][0],WC[0][1],(-73.5,61,1),'X',4)
    q=random.Random(21); P.g='rubble'
    for x,y,k,z,sx in ((8,-16,4,.9,8),(26,-32,2,.9,4),(66,-30,2,.9,8),(cx+30,cy-18,3,32,3),(cx+18,cy-29,2,32,3)):
        for _ in range(k): X,Y,r_=x+q.uniform(-sx,sx),y+q.uniform(-5,5),q.uniform(1.0,2.9); A=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),z) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; C=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,z+r_*q.uniform(.5,1)) for p in A]; body('rubble',A,C); P.loft([A,C],mat=q.choice(('conc2','stone','tile')),bevel=.1)
# --- tiles of the see-through picture, 1024 x 512: name -> place (x,y,w,h), frame (x0,z0,x1,z1), what to draw
def xr_(K,w,h,n,mat='wood',z=0): [beam(K,(-w/2,0,z+q),(w/2,0,z+q),.24,mat,6) for q in (.35,h)]; [beam(K,(-w/2+w*i/n,0,z),(-w/2+w*i/n,0,z+h+.2),.27,mat,6) for i in range(n+1)]; [beam(K,(-w/2+w*i/n,0,z+a),(-w/2+w*(i+1)/n,0,z+b),.17,mat,6) for i in range(n) for a,b in ((.35,h),(h,.35))]
def gal_(K,w,h,n,r=2.8): [cyl(K,-w/2+w*i/n,0,0,.55,h,'red',seg=12) for i in range(n+1)]; [cyl(K,-w/2+w*i/n,0,0,.8,.6,'lime2',seg=12) for i in range(n+1)]; bx(K,-w/2,w/2,-.4,.4,h-1.2,h-.1,'wood',.05); xr_(K,w,r,2*n)
def mast_(K): [beam(K,(s*1.8,0,0),(s*.7,0,17),.3,'rust',6) for s in (1,-1)]; W_=lambda z:1.8-1.1*z/17; [beam(K,(s*W_(z),0,z),(-s*W_(z+17/7),0,z+17/7),.2,'rust',6) for i in range(7) for z in (17*i/7,) for s in (1,-1)]; [beam(K,(-1.85,0,z),(1.85,0,z),.16,'dsteel',6) for z in (16.6,15,13)]
TILE=dict(gal=((0,0,760,208),(-18.8,0,18.8,10.2),lambda K:gal_(K,37.6,10.2,6)),gal2=((0,212,420,192),(-10.3,0,10.3,9.4),lambda K:gal_(K,20.5,9.4,4,2.3)),xr=((0,408,760,64),(-16,0,16,2.7),lambda K:xr_(K,32,2.4,7)),post=((424,212,216,192),(-5.1,0,5.1,9),lambda K:(gal_(K,9.9,9,1),)),mast=((768,0,110,500),(-1.95,0,1.95,17.4),mast_),star=((884,0,128,128),(-1.5,0,1.5,3),lambda K:star(K,(0,0,1.45),(0,-1,0),(0,0,1),1.5,'gold',.05)))
def tiles(S,ml,snow):
    A=np.zeros((512,1024,4),'f4'); keep=(S.render.resolution_x,S.render.resolution_y,S.cycles.samples); S.render.film_transparent=True; S.cycles.samples=12; r=S.render.image_settings; r.file_format='PNG'; r.color_mode='RGBA'; r.color_depth='16'; U={}; S.view_settings.view_transform='Raw'
    c=bpy.data.objects.new('tc',bpy.data.cameras.new('tc')); S.collection.objects.link(c); c.data.type='ORTHO'; S.camera=c
    for k,((x,y,w,h),(x0,z0,x1,z1),f) in TILE.items():
        K=P_(); f(K); o=obj(K.hi,'tile',ml,38); S.render.resolution_x,S.render.resolution_y=w,h; S.render.pixel_aspect_x,S.render.pixel_aspect_y=(1,(z1-z0)/h/((x1-x0)/w)) if (z1-z0)/h>(x1-x0)/w else ((x1-x0)/w/((z1-z0)/h),1); c.data.sensor_fit='HORIZONTAL'; c.data.ortho_scale=x1-x0; c.location=((x0+x1)/2,-60,(z0+z1)/2); c.rotation_euler=(PI/2,0,0); p=f'{out}_tile.png'; S.render.filepath=p; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); A[y:y+h,x:x+w]=a.reshape(h,w,4)[::-1]; bpy.data.images.remove(im); bpy.data.objects.remove(o); U[k]=(x/1024,1-(y+h)/512,(x+w)/1024,1-y/512)
    os.remove(p); S.render.pixel_aspect_x=S.render.pixel_aspect_y=1; S.render.film_transparent=False; S.render.resolution_x,S.render.resolution_y,S.cycles.samples=keep; return {f'cut{snow}':A,'tilek':np.array([*U]),'tileu':np.array([*U.values()],'f4')}
def volume(s):
    """more than 0: the faces of a shadow body look to the outside"""
    p=[V(q) for r_ in s for q in r_]; c=p[0]; m_=len(s[0]); n_=len(s); T=[t for a in range(n_-1) for b in range(m_) for t in ((a*m_+b,a*m_+(b+1)%m_,(a+1)*m_+(b+1)%m_),(a*m_+b,(a+1)*m_+(b+1)%m_,(a+1)*m_+b))]+[(0,i+1,i) for i in range(1,m_-1)]+[((n_-1)*m_,(n_-1)*m_+i,(n_-1)*m_+i+1) for i in range(1,m_-1)]; return sum((p[i]-c).dot((p[j]-c).cross(p[k]-c)) for i,j,k in T)
print('shadow bodies turned',sum(volume(s)<0 for s in SH),'of',len(SH))
SH[:]=[s if volume(s)>0 else tuple(r_[::-1] for r_ in s) for s in SH]
CAMS=dict(front=((-1,-1,30),(126,-288,172),48),back=((0,2,26),(-148,278,186),49),top=((0,2,26),(0,-292,262),51),play=((0,0,26),(220,-220,300),46))
if __name__=='__main__':
    print('cuts',len(CUTS),'team',len(TEAM),'glow',len(GLOW),flush=True); L.run(CAMS[os.environ.get('VIEW','front')],pair=dict(dishb='dish',whips=None),dens=dict(slab=.55,hall=.4,inner=.7,ginner=.3,rubble=.5,yard=.7,walls=.8),cage=dict(dish=.9,dishb=.5,hall=.6,inner=.45,door=.5,ball=.7),tiles=tiles)
