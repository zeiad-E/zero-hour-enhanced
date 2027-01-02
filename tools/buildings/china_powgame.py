"""The game's version of the Chinese power plant (design A of china_power.py, steam): a light model with all the detail painted into one small picture.
It stands on exactly the ground of the game's own (53 x 62 units) and is as high; the tower and the big house are therefore lower here than in the first picture. china_exportpow.py makes it small.
blender -b --factory-startup --python china_powgame.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as LK; from lowkit import *; import real, hq, industry as I, china_hq as Q, china_factory as F_, airfield as A, china_airfield as CA, powerplant as PP, china_power as C; from china_hq import octa, grow, sides, walls, length
M.update(pane=('metal',(66,88,100),(50,70,82),.3,.2),timber=('stone',(96,72,50),(70,52,36),.9,0),hut=('metal',(128,136,132),(104,112,108),.7,.1),ribs=('metal',(150,154,146),(120,122,114),.6,.1),cab=('metal',(112,76,54),(88,60,44),.7,.05),cab2=('metal',(84,90,88),(66,72,70),.7,.05),oil=('metal',(108,116,92),(84,92,72),.7,.05)); kit.MATS[:]=list(M); DOWN=(0,0,-9999); PI=math.pi; DEAD=DMG==2; at=lambda r,z:[(*p[:2],z) for p in r]
PALE=dict(gen=dict(pipe='hut',steel='ribs'),tray=dict(dsteel='hut',armour='ribs',tyre='cab2',rust='cab',steel='ribs'),trafo=dict(steel='oil',dsteel='ribs',rust='cab'))      # lighter than in the picture: dark things turn black in the game
add0=Game.add
def add(s,pts,faces,mat='conc',**k): add0(s,pts,faces,mat='pane' if mat=='glass' else PALE.get(s.g,{}).get(mat,mat),**k)
Game.add=add
# --- the detailed model, in pieces, without what is too thin for the game's picture
for m in (hq,Q,F_,I,real,A,CA,PP,C):
    for k in ('whip','cable','wires','ladder','camera','speakers','flood','flagpole','xrail','gallery','cowl','walllamp','horns','light','rail','fence','lattice','truss','insul','worker','barrel','dashes','clutter','text','tyres'):
        if hasattr(m,k): setattr(m,k,text if k=='text' else none)
C.TX,C.TY=TX,TY=-17,18.4; TOP,HT=22,33; TZ=TOP+8; RB=rect(TX-18.5,TX+18.5,TY-18.5,TY+18.5); HB=rect(TX-15.2,TX+15.2,TY-15.2,TY+15.2); RH=rect(17,38,16,36); RT=rect(19,39,-21,9); HH=rect(22.5,35.5,-17.5,5.5)
CUT=[1 if not DEAD else .66-.20*math.cos(math.atan2(p[1],p[0])+PI/4)+e for p,e in zip(octa(0,0,1),(.05,-.09,.07,-.02,-.10,.09,-.09,.06))]          # how much of the tower still stands at each of its eight corners
f8=lambda t:12.7*(.78+.22*((t-.82)/.82)**2)
def ring8(t,e=0):
    """outline of the tower at the share t of its height, e out of its wall"""
    L=[]
    for k in range(8): q=octa(TX,TY,f8(t*CUT[k])+e)[k]; L.append((*q,TZ+HT*t*CUT[k]))
    return L
def tower_(P):
    n=14; A_=[ring8(i/n) for i in range(n+1)]; B_=[ring8(i/n,-1.5) for i in range(n+1)]; O=lambda q:octa(TX,TY,q); up=lambda L,d:[(x,y,z+d) for x,y,z in L]
    def skin(L,mat): P.add([p for r in L for p in r],[[i*8+k,i*8+(k+1)%8,i*8+8+(k+1)%8,i*8+8+k] for i in range(len(L)-1) for k in range(8)],mat=mat,bevel=0)      # open at both ends
    skin(A_,'lime'); skin(B_[::-1],'mortar')
    def belt(t,e0,e1,h,mat,d=0): skin([up(ring8(t,e0),d-h),up(ring8(t,e1),d-h),up(ring8(t,e1),d+h),up(ring8(t,e0),d+h)],mat)
    for i in range(n): [beam(P,a_,b_,.6,'lime2',6) for a_,b_ in zip(A_[i],A_[i+1])]
    [belt(t,-.3,.35,.5,'lime2') for t in (.25,.5,.75)]; belt(0,-1,1.5,1.3,'lime2',.9); belt(0,-.2,1.0,.8,'team',3.0)
    skin([ring8(1,.25),ring8(1,-1.5)],'lime2' if not DEAD else 'conc2')
    if not DEAD: belt(.88,-.4,.45,1.3,'team'); skin([up(ring8(1,.5),-1.6),up(ring8(1,.5),.5),up(ring8(1,-1.5),.5),up(ring8(1,-1.5),-1.2)],'lime2'); [bx(P,TX-1.3,TX+1.3,TY-f8(t)-.55,TY-f8(t)-.1,TZ+HT*t,TZ+HT*t+.5,'rust',0) for t in (i/26 for i in range(3,24))]
    z=TZ+HT*(.8 if not DEAD else .22); P.loft([at(O(f8(.8)-1.2 if not DEAD else f8(.2)-1.2),z),at(O(f8(.8)-1.2 if not DEAD else f8(.2)-1.2),z+.2)],mat='armour',bevel=0); star(P,(TX+f8(.5)+.4,TY,TZ+HT*.54),(1,0,0),(0,0,1),3.8,'redc',.2) if not DEAD else None
g_=lambda n:setattr(P,'g',n); C.AREA[:]=C.X0,C.X1,C.Y0,C.Y1; posts=lambda r,z:[bx(P,x-1.0,x+1.0,y-1.0,y+1.0,G,z,'lime2',.1) for x,y in grow(r,-.35)]      # corner posts close the gaps between the walls
g_('slab'); C.yard(P)
g_('blk'); [C.side(P,s,14,(14,TOP),3+i,6) for i,s in enumerate(sides(RB))]; C.teamband(P,RB,TOP-1.9); posts(RB,TOP+1)
with A.place(P,TX+18.5,TY,PI/2): C.gate(P,-5.4,5.4,-1.2,G,11.5)
g_('post'); C.poster(P,TX-3,TX+13,TY-20.8,5.6,12,'安全生产',3.7)
g_('box'); y0=TY-21.1; bx(P,TX-15,TX-7,y0-2.2,TY-18.1,G,8.5,'oil',.25); C.louver(P,TX-14.2,TX-7.8,y0-2.2,3.2,7.2,mat='ribs'); bx(P,TX-15.4,TX-6.6,y0-2.6,TY-18.1,8.3,9.2,'lime2',.1)
g_('skirt'); C.brackets(P,RB,TOP+.9,3.2,gap=3.8,h=1.4,mat='wood'); C.tiled(P,grow(RB,4),TOP+1.8,HB,TOP+7.2,soffit='wood',up=1.3); C.flat(P,HB,TOP+7.8,.8); g_('tower'); tower_(P)
g_('house'); [C.side(P,s,11,(11,20,29),21+i,5.4) for i,s in enumerate(sides(RH))]; C.teamband(P,RH,27.1); posts(RH,29.6); g_('hroof'); C.roof8(P,RH,29.6,8)
g_('hall'); [C.side(P,s,8,(8,17),40+i,5) for i,s in enumerate(sides(RT))]; posts(RT,17.8)
with A.place(P,39,-6,PI/2): bx(P,-7,7,-1.3,0,2.2,7.8,'rust',.1); bx(P,-6,6,-1.5,-1.1,3,7,'lit',0); star(P,(0,-1.0,13),(0,-1,0),(0,0,1),2.6,'gold',.2)
g_('troof'); C.brackets(P,RT,17.9,3,gap=3.6,h=1.3,mat='wood'); C.tiled(P,grow(RT,3.4),18.8,HH,23,soffit='wood',up=1.2); C.flat(P,HH,23.7,.8)
g_('gen'); C.gen(P,31,-37); g_('tank0'); tanks0=C.tanks; C.path=none; tanks0(P,-7.3,-43,n=1); g_('tank1'); tanks0(P,3.3,-43,n=1); C.path=real.path; g_('tpipe'); C.path(P,[(-7.3,-43,G+12),(-7.3,-43,G+16),(3.3,-43,G+16),(3.3,-43,G+12)],1.0,'pipe',12)
LN=[[(TX-12-q,TY-20,4.4),(TX-12-q,-9-q,4.4),(31+q,-9-q,4.4),(31+q,-27,4.4)] for q in (0,2.6)]; LN=[[(TX-12-q,TY-20,4.4),(TX-12-q,-9-q,4.4),(19.5,-9-q,4.4)] for q in (0,2.6)]; g_('lines'); [C.path(P,L,.95,m,12) for L,m in zip(LN,('pipe','piper'))]; BP=[(1.0,9,16),(8,9,16),(8,4,16),(19.5,4,16)]; g_('bpipe'); C.path(P,BP,1.5,'pipe',14)
trafo=C.transformer; C.transformer=none; C.truss=none; g_('tray'); C.tray(P); g_('trafo'); trafo(P,10,-32,1.15)
# what the nuclear general's own plant has more: two chimneys on the house and four ribbed ducts into the tower; the exporter leaves it out of the others
CH=[(22.5,31,50),(32.5,22,44.5)] if not DEAD else [(22.5,31,41),(32.5,22,38.5)]; DUCT=[[(TX+a*12.6,TY+b*12.6,TOP+8),(TX+a*12.2,TY+b*12.2,TZ+7.5),(TX+a*5.8,TY+b*5.8,TZ+13.5)] for a in (1,-1) for b in (1,-1)]; g_('nuke')
if not ({'lo','hi','snow'}&set(sys.argv)): CH=[(x+300,y,z) for x,y,z in CH]; DUCT=[[(x+300,y,z) for x,y,z in L] for L in DUCT]      # painted far away from the building, or they leave dark spots on the version without them; the exporter brings them back
for x,y,z in CH:
    P.lathe((x,y,30),(0,0,1),[(0,3.5),(z-30,2.9)],24,mat='lime'); P.lathe((x,y,z-.1),(0,0,1),[(0,2.95),(0,2.2)],24,mat='lime2'); cyl(P,x,y,z-.1,2.2,.15,'soot',seg=24); [cyl(P,x,y,w,3.66-.6*(w-30)/(z-30),1.7,'redc',seg=24) for w in (z-3.2,z-7.4)]
for L in DUCT: [(beam(P,a,b,2.3,'hut',18),[beam(P,V(a).lerp(V(b),t),V(a).lerp(V(b),t+.07),2.55,'ribs',18) for t in (i/n for i in range(n))]) for a,b,n in ((L[0],L[1],5),(L[1],L[2],6))]
# --- light model
def quad(g_,*q,cen=None,**k): poly(g_,[list(q)],cen or DOWN,**k)
def ring(g_,a,za,b,zb,cen=None,skip=(),**k): cen=cen or [sum(p[i] for p in a)/len(a) for i in (0,1)]; n=len(a); poly(g_,[[(*a[i],za),(*a[(i+1)%n],za),(*b[(i+1)%n],zb),(*b[i],zb)] for i in range(n) if i not in skip],(*cen,(za+zb)/2) if abs(za-zb)>.6 else DOWN,**k)
def cap(g_,r,z): poly(g_,[at(r,z)],DOWN)
def cap_(g_,r,z,tag): poly(g_,[at(r,z)],DOWN,tag=tag)
def sh(*R): SH.append(tuple([V(p) for p in r] for r in R))
solid=lambda r,z0,z1:sh(at(r,z0),at(r,z1))
def roof(g_,lo,z0,hi,z1,up=1.0,fr=1.3,o=.4):
    """a tiled roof with lifted corners and an edge, and its shadow"""
    n=len(lo); m_=[sum(p[k] for p in lo)/n for k in (0,1)]; cen=(*m_,z0-40); F=[]; lo=grow(lo,.35)
    for i in range(n):
        a,b,a2,b2=V(lo[i]),V(lo[(i+1)%n]),(*hi[i],z1+o),(*hi[(i+1)%n],z1+o); e=[(*a,z0+o+up*.8),(*a.lerp(b,.16),z0+o),(*a.lerp(b,.84),z0+o),(*b,z0+o+up*.8)]; pt=math.dist(a2,b2)<1.2
        F+=[[e[0],e[1],a2],[e[1],e[2],a2],[e[2],e[3],a2]] if pt else [[e[0],e[1],a2],[e[1],e[2],b2,a2],[e[2],e[3],b2]]; m=V(m_); dn=lambda q:(*(V(q[:2])+(m-V(q[:2])).normalized()*.5),q[2]-fr); poly(g_,[[p,q,dn(q),dn(p)] for p,q in zip(e,e[1:])],(*m,z0))
    poly(g_,F,cen); sh(at(grow(lo,-1.0),z0+.2),at(hi if math.dist(hi[0],hi[1])>1.2 else grow(hi,.3),z1))
def team(r,z0,z1,k=None): TEAM.extend([[(*a,z0),(*b,z0),(*b,z1),(*a,z1)] for i,(a,b) in enumerate(sides(r)) if k is None or i in k])
def pipe(g_,pts,r,n=5,ends=(0,0)):
    """a pipe with mitred bends"""
    pts=[V(p) for p in pts]; D=[(b-a).normalized() for a,b in zip(pts,pts[1:])]; R=[]
    for i,p in enumerate(pts):
        a=D[max(i-1,0)]; b=D[min(i,len(D)-1)]; t=(a+b).normalized(); side_=a.cross(b); w=side_.normalized() if side_.length>.01 else (V((0,0,1)) if abs(t.z)<.5 else V((0,1,0))); u=t.cross(w).normalized(); k=1/max(t.dot(a),.5); R.append([(p,u*k,w)])
    R=[q[0] for q in R]; w0=None; out_=[]
    for i,(p,u,w) in enumerate(R):       # every ring is the one before pushed along its piece of pipe into the plane of the bend
        t=(D[max(i-1,0)]+D[min(i,len(D)-1)]).normalized()
        if i==0: d=D[0]; e=V((0,0,1)) if abs(d.z)<.5 else V((0,1,0)); f=d.cross(e); out_.append([p+(e*math.cos(2*PI*(j+.5)/n)+f*math.sin(2*PI*(j+.5)/n))*r for j in range(n)])
        else: d=D[i-1]; out_.append([q+d*((p-q).dot(t)/d.dot(t)) for q in out_[-1]])
    for i,(a,b) in enumerate(zip(out_,out_[1:])): poly(g_,[[a[j],a[(j+1)%n],b[(j+1)%n],b[j]] for j in range(n)],(pts[i]+pts[i+1])/2,smooth=True)
def spot(k,x,y,z,r): shine(k,[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z)],1 if DMG<2 else 0)
def lit(a,b,z0,z1,n,out_=.75,p=.55):
    a,b=V(a),V(b); d=(b-a).normalized(); o=V((d.y,-d.x))*out_; [shine('win',[(*q,z) for q,z in ((a.lerp(b,(i+.22)/n)+o,z0),(a.lerp(b,(i+.78)/n)+o,z0),(a.lerp(b,(i+.78)/n)+o,z1),(a.lerp(b,(i+.22)/n)+o,z1))],p) for i in range(n)]
Y_=rect(C.X0-.8,C.X1+.8,C.Y0-.8,C.Y1+.8); ring('slab',Y_,-1.5,Y_,G); cap('slab',Y_,G); solid(grow(Y_,-.3),-1.4,G-.25)
for n,r,z in (('blk',RB,TOP+1.2),('house',RH,30),('hall',RT,18.2)): e=grow(r,.55); ring(n,e,.9,e,z); solid(grow(r,.3),G,z)
x,y=TX+5,TY-20.9; cube('post',x-8.2,x+8.2,y-.35,y+2.2,5.4,12.2,bot=True,skip=(2,)); cube('box',TX-15.4,TX-6.6,TY-23.7,TY-18.2,.9,9.2,skip=(2,))
roof('skirt',grow(RB,4),TOP+1.8,HB,TOP+7.2,1.3); e=grow(HB,.1); ring('skirt',e,TOP+6.9,e,TOP+8.6); cap('skirt',e,TOP+8.6); roof('hroof',grow(RH,4.2),30.8,rect(27.45,27.55,25.95,26.05),38.8,1.3); roof('troof',grow(RT,3.4),18.8,HH,23,1.2); e=grow(HH,.1); ring('troof',e,22.7,e,24.5); cap('troof',e,24.5)
cube(None,26.0,29.0,24.8,27.2,38.4,40.6); H_=rect(25.8,29.2,24.8,27.2); team(H_,38.6,40.9); TEAM.append(at(H_,40.9))
# the tower
up=lambda L,d:[(x,y,z+d) for x,y,z in L]; C8=V((TX,TY,TZ+HT/2))
def wall8(a,b,cen=C8,inside=False,sm=False): poly('tower',[[a[i],a[(i+1)%8],b[(i+1)%8],b[i]] for i in range(8)],cen,inside=inside,smooth=sm)
b0=ring8(0,1.5); wall8(up(b0,-.6),up(b0,2.2)); wall8(up(b0,2.2),up(ring8(0,1.0),2.2),DOWN); wall8(up(ring8(0,1.05),2.2),up(ring8(0,1.05),3.8)); wall8(up(ring8(0,1.05),3.8),up(ring8(.1,.25),0),DOWN)
T_=(.1,.4,.7,.95) if not DEAD else (.1,.5,1); L8=[ring8(t,.25) for t in T_]; [wall8(a,b) for a,b in zip(L8,L8[1:])]; zc=TZ+HT*(.8 if not DEAD else .22)+.2
if not DEAD: a,b=up(ring8(1,.5),-1.6),up(ring8(1,.5),.5); wall8(a,b); i8=up(ring8(1,-1.5),.5); wall8(b,i8,DOWN); wall8(i8,at(octa(TX,TY,f8(.8)-1.5),zc),inside=True); cap('tower',octa(TX,TY,f8(.8)-1.5),zc)
else: i8=ring8(1,-1.5); wall8(L8[-1],i8,DOWN); wall8(i8,at(octa(TX,TY,f8(.2)-1.5),zc),inside=True); cap('tower',octa(TX,TY,f8(.2)-1.5),zc)
sh(*[ring8(t,-.1) for t in (0,.4,.99)]); TEAM.extend([[a[i],a[(i+1)%8],b[(i+1)%8],b[i]] for a,b in ([(up(ring8(0,1.25),2.25),up(ring8(0,1.25),3.75))]+([(up(ring8(.88,.75),-1.3),up(ring8(.88,.75),1.3))] if not DEAD else [])) for i in range(8)])
team(grow(RB,.62),TOP-1.9,TOP-.4); team(grow(RH,.62),27.1,28.6)
for x,y,z in CH: a,b=oc(x,y,3.7,8,30),oc(x,y,3.1,8,z); poly('nuke',[[a[i],a[(i+1)%8],b[(i+1)%8],b[i]] for i in range(8)],(x,y,35),smooth=True); cap('nuke',b,z)
[pipe('nuke',L,2.6,6) for L in DUCT]
# hall of the turbines: chimneys and cowls
for y in (-10,-2): pole('whips',(25.5,y,24.3),(25.5,y,29.2),1.3,None,6,'hut'); poly('whips',[oc(25.5,y,1.3,6,29.2)],DOWN,tag='pole')
for y in (-13,-6,1): A_,B_=oc(31,y,1.5,4,24.4),oc(31,y,1.9,4,26.6); poly('whips',[[A_[i],A_[(i+1)%4],B_[(i+1)%4],B_[i]] for i in range(4)]+[[B_[i],B_[(i+1)%4],(31,y,28)] for i in range(4)],(31,y,24),tag='rust')
# generator hut
x,y,w,d,h=31,-37,15,19,8; cube('gen',x-w/2-2,x+w/2+2,y-d/2-2,y+d/2+2,.9,G+1.2); q=w/2+.45; arc=[(x+q,G+1),(x+q,h)]+[(x+q*math.cos(t),h+q*.62*math.sin(t)) for t in (PI*i/6 for i in range(1,6))]+[(x-q,h),(x-q,G+1)]; a,b=y-d/2-.15,y+d/2+.15; poly('gen',[[(p[0],a,p[1]),(r[0],a,r[1]),(r[0],b,r[1]),(p[0],b,p[1])] for p,r in zip(arc,arc[1:])],(x,y,5)); poly('gen',[[(p[0],Y,p[1]) for p in arc] for Y in (a,b)],(x,y,5)); sh(*[[(x+(p-x)*.95,Y,z*.97+.1) for p,z in arc] for Y in (b-.3,a+.3)]); [body('whips',oc(x,y+e,1.5,4,h+4.2),oc(x,y+e,1.9,4,h+6.8),tag='rust') for e in (-4,4)]
# tanks
for n,c in (('tank0',-7.3),('tank1',3.3)):
    y=-43; cube(n,c-6.3,c+6.3,y-6.4,y+6.4,.9,G+1.4); R_=[oc(c,y,r,8,z) for r,z in ((3.3,G+1.3),(4.75,G+5),(4.75,G+9.4),(1.6,G+12.1))]; [poly(n,[[a[i],a[(i+1)%8],b[(i+1)%8],b[i]] for i in range(8)],(c,y,G+7),smooth=True) for a,b in zip(R_,R_[1:])]; cap(n,oc(c,y,1.6,8,0),G+12.1); sh(oc(c,y,3,8,G+1.2),oc(c,y,4.5,8,G+5),oc(c,y,4.5,8,G+9.3),oc(c,y,1.4,8,G+11.9))
pipe('tpipe',[(-7.3,-43,G+12),(-7.3,-43,G+16),(3.3,-43,G+16),(3.3,-43,G+12)],1.05); [pipe('lines',L,1.05) for L in LN]; pipe('bpipe',BP,1.6,6)
# cable tray
y,w=-32,5.4; a_,b_,c_=V((-35,y,31)),V((-13,y,22)),V((3,y,9))
for p,q in ((a_,b_),(b_,c_)): d=(q-p).normalized(); u=V((-d.z,0,d.x)); u=u if u.z>0 else -u; s=V((0,1,0)); K=lambda v,h,t:p.lerp(q,t)+s*v+u*h; o=w+.4; body('tray',[K(v,h,0) for v,h in ((-o,-.9),(o,-.9),(o,1.2),(-o,1.2))],[K(v,h,1) for v,h in ((-o,-.9),(o,-.9),(o,1.2),(-o,1.2))],bot=True,shadow=True)
for c,top in ((-33.5,35),(-14,21.5)):
    for k in (1,-1): cube('tray',c-.95,c+.95,y+k*6.9-.95,y+k*6.9+.95,.9,top,shadow=True)
    pole('whips',(c,y-6.5,top-5),(c,y+6.5,top-5),.55,None,4,'hut')
x,y,s=10,-32,1.15; cube('trafo',x-5.4*s,x+5.4*s,y-4.8*s,y+4.8*s,.9,G+.7); cube('trafo',x-4.1*s,x+4.1*s,y-4.3*s,y+4.3*s,1.6,G+7*s,shadow=True); cube('trafo',x-3.4*s,x+2.2*s,y+.3*s,y+2.1*s,G+6.9*s,G+9.7*s,bot=False); [pole('whips',(x+i*2.2*s,y-.9*s,G+6.9*s),(x+i*2.2*s,y-.9*s,G+11.5*s),.72,.4,4,'rust') for i in (-1,0,1)]; [cap_('whips',oc(x+i*2.2*s,y-.9*s,.5,4,0),G+11.5*s,'rust') for i in (-1,0,1)]
# --- night
for r,z0,z1,w in ((RB,TOP-5.8,TOP-2.6,6),(RH,13.4,17.6,5.4),(RH,22.4,26.6,5.4),(RT,10.4,14.6,5)): [lit(a,b,z0,z1,max(1,round((length((a,b))-2)/w))) for a,b in sides(r)]
with_=lambda *q:shine('win',q); [with_((39.8,-12,z0),(39.8,0,z0),(39.8,0,z1),(39.8,-12,z1)) for z0,z1 in ((3,7),)]; spot('spot',43,-6,1.3,10) if 0 else None
[spot('spot',*q) for q in ((34,-6,1.25,9),(3,-12,1.25,13),(-22,-36,1.25,14),(20,-42,1.25,12),(6,24,1.25,11))]
for k in (0,2,4,6): x,y,z=ring8(1,-.3)[k]; z+=1.3; [shine('red',[(x-a,y-b,z-1.5),(x+a,y+b,z-1.5),(x+a,y+b,z+1.5),(x-a,y-b,z+1.5)],1 if not DEAD else 0) for a,b in ((1.5,0),(0,1.5))]
# --- damage
W8=lambda k,a,b:(ring8(a)[k],ring8(a)[(k+1)%8],ring8(b)[(k+1)%8],ring8(b)[k]); WB,WH,WT=walls(RB,G,RB,TOP),walls(RH,G,RH,29),walls(RT,G,RT,17)
slope_=lambda lo,z0,hi,z1:[((*lo[i],z0),(*lo[(i+1)%4],z0),(*hi[(i+1)%4],z1),(*hi[i],z1)) for i in range(4)]; SK,SH_,ST=slope_(grow(RB,4),TOP+2,HB,TOP+7.4),slope_(grow(RH,4.2),31,rect(27.45,27.55,25.95,26.05),38.8),slope_(grow(RT,3.4),19,HH,23.2)
if DMG: [hole(*q) for q in (('tower',W8(0,0,1),.4,.55,3.2),('tower',W8(2,0,1),.5,.35,3.0),('blk',WB[0],.62,.62,3.0),('blk',WB[1],.25,.5,2.8),('house',WH[1],.4,.5,3.2),('house',WH[0],.6,.7,2.8),('hall',WT[1],.8,.5,2.6),('skirt',SK[1],.6,.45,2.6),('troof',ST[0],.5,.45,2.2),('house',WH[2],.5,.55,3.2),('blk',WB[2],.4,.5,3.2))]
if DEAD: [hole(*q) for q in (('skirt',SK[0],.35,.45,3.0),('hroof',SH_[0],.5,.35,3.4),('hroof',SH_[1],.5,.35,3.4),('troof',ST[1],.6,.45,2.6),('troof',ST[3],.3,.45,2.6),('hall',WT[0],.5,.5,3.2),('hall',WT[2],.5,.5,3.0),('blk',WB[3],.5,.5,3.4),('blk',WB[0],.12,.6,2.6),('house',WH[3],.5,.4,3.2),('tower',W8(5,0,1),.5,.6,3.2))]
if DEAD:
    q=random.Random(5); P.g='rubble'
    for x_,y_,k,R0 in ((-6,-6,4,4),(5,3,4,4),(38,13,3,3),(13,-22,3,3),(-27,-22,3,3)):
        for _ in range(k): X,Y,r_=x_+q.uniform(-R0,R0),y_+q.uniform(-R0,R0),q.uniform(1.4,2.9); C_=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; D=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in C_]; body('rubble',C_,D); P.loft([C_,D],mat=q.choice(('conc2','stone','tile')),bevel=.1)
    tilt(['hroof'],(27.5,26,31),V((.5,.85,0)),9); tilt(['troof'],(29,-6,19),V((.3,-1,0)),-8); tilt(['tank1'],(8,-43,G),V((.2,1,0)),16); tilt(['tray'],(-20,-38,G),V((1,.1,0)),9)
    for p in TEAM:                                    # the ridge leans with its roof
        if min(v[2] for v in p)>38: M_=Matrix.Translation((27.5,26,31))@Matrix.Rotation(math.radians(9),4,V((.5,.85,0)))@Matrix.Translation(-V((27.5,26,31))); p[:]=[tuple(M_@V(v)) for v in p]
def volume(s):
    """more than 0: the faces of a shadow body look to the outside"""
    p=[V(q) for r_ in s for q in r_]; c=p[0]; m_=len(s[0]); n_=len(s); T=[t for a in range(n_-1) for b in range(m_) for t in ((a*m_+b,a*m_+(b+1)%m_,(a+1)*m_+(b+1)%m_),(a*m_+b,(a+1)*m_+(b+1)%m_,(a+1)*m_+b))]+[(0,i+1,i) for i in range(1,m_-1)]+[((n_-1)*m_,(n_-1)*m_+i,(n_-1)*m_+i+1) for i in range(1,m_-1)]; return sum((p[i]-c).dot((p[j]-c).cross(p[k]-c)) for i,j,k in T)
SH[:]=[s if volume(s)>0 else tuple(r_[::-1] for r_ in s) for s in SH]
_look=LK.look
def look_():
    ms=_look()
    for n,m in ms.items():                     # every plain colour gets a node of its own, as the baking wants it
        N=m.node_tree; i=next((x for x in N.nodes if x.type=='BSDF_PRINCIPLED'),None)
        if i and not i.inputs['Base Color'].links: q=N.nodes.new('ShaderNodeRGB'); q.outputs[0].default_value=(*dict(winlit=(.42,.19,.055),lit=(.60,.24,.05)).get(n,tuple(i.inputs['Base Color'].default_value)[:3]),1); N.links.new(q.outputs[0],i.inputs['Base Color'])
    return ms
LK.look=look_; CAMS=dict(hero=((0,0,24),(75,-150,140),42),back=((0,0,24),(-90,140,120),42),top=((0,0,20),(0,-60,300),42))
if __name__=='__main__': print('team',len(TEAM),'glow',len(GLOW),flush=True); LK.run(CAMS[os.environ.get('VIEW','hero')],dens=dict(slab=.55,rubble=.5,post=1.5,lines=.6,bpipe=.7,tpipe=.6),cage=dict(slab=1.4,tower=1.6,gen=1.2,tray=1.0,trafo=1.2,lines=.5,bpipe=.5,tpipe=.5,rubble=1.0))
