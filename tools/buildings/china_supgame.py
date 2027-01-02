"""The game's version of the Chinese supply center (design B of china_supply.py, silos and loading tower): a light model with all the detail painted into one picture.
Drawn in the sizes of the design, 1.25 times the ground of the game's own; china_exportsup.py makes it fit that ground exactly. The lane along y = 0 from the small roof to +x stays free: there the supply trucks drive out.
blender -b --factory-startup --python china_supgame.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as LK; from lowkit import *; import real, hq, industry as I, china_hq as Q, china_factory as F_, airfield as A, china_airfield as CA, powerplant as PP, china_power as C, china_supply as CS; from china_hq import octa, grow, sides, walls, length, rubble, band, tube, star
M.update(pane=('metal',(66,88,100),(50,70,82),.3,.2),timber=('stone',(132,104,72),(104,80,56),.9,0),hut=('metal',(150,154,146),(120,122,114),.6,.1),cab2=('metal',(84,90,88),(66,72,70),.7,.05),crate=('stone',(158,126,82),(128,100,64),.9,0)); kit.MATS[:]=list(M); DOWN=(0,0,-9999); PI=math.pi; DEAD=DMG==2; at=lambda r,z:[(*p[:2],z) for p in r]
PALE={'crates':dict(wood='crate',dsteel='cab2',steel='hut'),'train':dict(dsteel='cab2',glass='pane')}      # lighter than in the picture: dark things turn black in the game
add0=Game.add
def add(s,pts,faces,mat='conc',**k): add0(s,pts,faces,mat='pane' if mat=='glass' else PALE.get(s.g,{}).get(mat,mat),**k)
Game.add=add
# --- the detailed model, in pieces, without what is too thin for the game's picture
for m in (hq,Q,F_,I,real,A,CA,PP,C,CS):
    for k in ('whip','cable','wires','ladder','camera','speakers','flood','flagpole','xrail','gallery','cowl','walllamp','horns','light','rail','fence','lattice','truss','insul','worker','barrel','dashes','clutter','text','tyres'):
        if hasattr(m,k): setattr(m,k,text if k=='text' else none)
RY=CS.RY; g_=lambda n:setattr(P,'g',n); X0,X1,Y0,Y1=CS.X0,CS.X1,CS.Y0,CS.Y1; C.AREA[:]=X0,X1,Y0,Y1; posts=lambda r,z:[bx(P,x-1.0,x+1.0,y-1.0,y+1.0,G,z,'lime2',.1) for x,y in grow(r,-.35)]      # corner posts close the gaps between the walls
H_=36; SILO=[(x,y) for x in (-50,-24,2) for y in (20.8,46.8)]; BROKEN={(2,20.8):(.55,.18,.6),(-50,20.8):(.74,.14,2.6),(-24,46.8):(.66,.16,4.4)} if DEAD else {}      # share of the height that still stands, how much it varies, where it is highest
def cut(q,a): h,d,w=BROKEN[q]; return h+d*math.cos(a-w)+.045*math.sin(3*a+w)+.03*math.sin(7*a)
def silo_(P,q):
    if q not in BROKEN: CS.silo(P,*q,h=H_); return
    x,y=q; n=56; A_=[2*PI*i/n for i in range(n)]; z=lambda a,t:G+H_*t*cut(q,a); R=lambda r,t,d=0:[(x+r*math.cos(a),y+r*math.sin(a),z(a,t)+d) for a in A_]; cyl(P,x,y,G-.1,12.7,1.8,'stone2',seg=56)
    def skin(L,mat): P.add([p for r in L for p in r],[[i*n+k,i*n+(k+1)%n,i*n+n+(k+1)%n,i*n+n+k] for i in range(len(L)-1) for k in range(n)],mat=mat,bevel=0)
    skin([R(12,t) for t in (0,.25,.5,.75,1)],'silo'); skin([R(10.6,t) for t in (1,.6,0)],'mortar'); skin([R(12.05,1),R(10.55,1)],'conc2'); hoop(P,(x,y,G+12),(0,0,1),[(-.8,12.4),(.8,12.4),(.8,11.8),(-.8,11.8)],56,'rust'); cyl(P,x,y,G+10,10.7,.3,'sand' if 'sand' in M else 'bag',seg=32)
    r_=random.Random(int(x)); [beam(P,(x+11.3*math.cos(a),y+11.3*math.sin(a),z(a,1)-.5),(x+(11.3+r_.uniform(-2,1))*math.cos(a),y+(11.3+r_.uniform(-2,1))*math.sin(a),z(a,1)+r_.uniform(1,2.4)),.16,'rust',5) for a in (2*PI*i/13 for i in range(13))]
g_('slab'); hq.apron(P,[(X0,X1,Y0,Y1)],mat='slab',step=12); bx(P,X0-.8,X1+.8,Y0-.8,Y1+.8,-1,G-.35,'lime2',.3); CS.track(P,X0+1,X1-1,RY)
for i,q in enumerate(SILO): g_(f'silo{i}'); silo_(P,q)
# the red bridge over the silos; in the ruin it lies in two parts
BY=33.8; BZ=G+43; BR=[('bridge',-62,27)] if not DEAD else [('bridge0',-62,-13),('bridge1',-8,27)]
for nm,a,b in BR:
    g_(nm); n=round((b-a)/5); bx(P,a,b,BY-3,BY+3,BZ,BZ+5.4,'redw',.15); [bx(P,a+(b-a)*i/n-.25,a+(b-a)*i/n+.25,BY+k*3.1-.2,BY+k*3.1+.2,BZ,BZ+5.4,'redc',.03) for i in range(n+1) for k in (1,-1)]; [bx(P,a+(b-a)*(i+.25)/n,a+(b-a)*(i+.75)/n,BY+k*3.05-.1,BY+k*3.05+.1,BZ+2.4,BZ+4.4,'glass',0) for i in range(n) for k in (1,-1)]; P.loft([[(x,p,q) for p,q in ((BY-3.8,BZ+5.2),(BY+3.8,BZ+5.2),(BY,BZ+7))] for x in (a-.6,b)],mat='pipe',bevel=0)
def house_(P,nm,r,foot,floors,seed,rise,bay):
    """like house of china_power.py, walls and roof apart"""
    g_(nm); [C.side(P,s,foot,(foot,*floors),seed+i,bay) for i,s in enumerate(sides(r))]; C.teamband(P,r,floors[-1]-1.9); posts(r,floors[-1]+1); g_(nm+'r'); C.roof8(P,r,floors[-1]+.6,rise)
RT,RO,RC=rect(26,45,32,52),rect(-58,-15,-54,-36),rect(-23,8,-7.4,6.6); house_(P,'tower',RT,14,(30,46),9,10,6); house_(P,'office',RO,6,(16,),51,8,5.4)
g_('post'); C.poster(P,29.5,41.5,30.6,4.6,11.4,'物资供应',2.7); g_('canopy'); bx(P,-23.6,-22.4,-7,6.4,G,14,'lime',.1); g_('canopyr'); C.roof8(P,RC,14.2,6,2.2)
CO=[((46,-21,15),(36,31.5,40))] if not DEAD else [((46,-21,15),(44.2,-11.4,19.5)),((40.6,7.5,27.5),(36,31.5,40))]; g_('conv'); [CS.convey(P,a,b) for a,b in CO]
g_('hopper'); bx(P,35,58,-32,-12,G,14,'lime',.3); [bx(P,x-1,x+1,-32.5,-11.5,G,14.2,'lime2',.15) for x in (35.6,46.5,57.4)]; bx(P,34.2,58.8,-32.8,-11.2,13.6,15.4,'lime2',.2); [bx(P,*sorted((e,e+k*.3)),RY-5,RY+5,G,11.6,'soot',0) for e,k in ((35,-1),(58,1))]; [bx(P,*sorted((e+k*.1,e+k*.9)),a,c,G,12.6,'yel',.05) for e,k in ((35,-1),(58,1)) for a,c in ((RY-6,RY-5),(RY+5,RY+6))]; C.louver(P,38,44.5,-32.2,5,10); C.louver(P,48.5,55,-32.2,5,10)
H2=(53,-27); g_('ac'); Q.ac(P,*H2,15.4,4.4,3.8,3.2,'armour') if hasattr(Q,'ac') else hq.ac(P,*H2,15.4,4.4,3.8,3.2,'armour')
PALE['train0']=PALE['train1']=PALE['train2']=PALE['train']; g_('train0'); CS.wagon(P,-46,-24,RY,'wagon'); g_('train1'); CS.wagon(P,-21.5,.5,RY,'wagon2'); g_('train2'); CS.loco(P,3,RY)
PILES=[(-5,-50,3,2,2,2,'wood'),(21,-52,4,3,2,5,'wood'),(49,-47,2,2,1,7,'green')]; g_('crates'); [CS.pile(P,*q) for q in PILES]; SACK=(-58,-48.5,-39); g_('sacks'); [CS.sacks(P,x,-4) for x in SACK]
WALL=[((-64,59),(-64,RY+7)),((-64,RY-7),(-64,-58)),((-64,-58),(14,-58)),((65,59),(-64,59))]; OFF=lambda p,q,o,z:[(*(V(e)+(V(q)-V(p)).normalized().yx*V((1,-1))*o),z) for e in (p,q)]; g_('wall')
def wall_(P,p,q,sd): L=lambda c,mat,b=0:P.loft([[ [*OFF(p,q,o,G+h)][k] for o,h in c] for k in (0,1)],mat=mat,bevel=b); rubble(P,((*p,G),(*q,G),(*q,G+6),(*p,G+6)),sd,2.2,(2,5)); rubble(P,((*OFF(p,q,-1.8,G)[1],),(*OFF(p,q,-1.8,G)[0],),(*OFF(p,q,-1.8,G+6)[0],),(*OFF(p,q,-1.8,G+6)[1],)),sd+5,2.2,(2,5)); L(((-1.9,0),(.1,0),(.1,6),(-1.9,6)),'mortar'); L(((1.1,5.7),(1.1,6.2),(-.9,7.8),(-2.9,6.2),(-2.9,5.7)),'tile',.1)
[wall_(P,p,q,70+k) for k,(p,q) in enumerate(WALL)]; WP=[(-63,58),(-63,RY+8),(-63,RY-8),(-63,-57),(13,-57),(64,58)]; g_('wposts'); [(bx(P,x-1.8,x+1.8,y-1.8,y+1.8,G,G+8.4,'lime2',.2),bx(P,x-2.3,x+2.3,y-2.3,y+2.3,G+8.2,G+9.2,'tile2',.2)) for x,y in WP]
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
NS=14      # sides of a silo
def ten(x,y,r,z,n=NS): return oc(x,y,r,n,z,0)
Y_=rect(X0-.8,X1+.8,Y0-.8,Y1+.8); ring('slab',Y_,-1.5,Y_,G); cap('slab',Y_,G); solid(grow(Y_,-.3),-1.4,G-.25)
def loft_(g_n,L,cen,inside=False,smooth=True): n=len(L[0]); [poly(g_n,[[a[i],a[(i+1)%n],b[(i+1)%n],b[i]] for i in range(n)],cen,inside=inside,smooth=smooth) for a,b in zip(L,L[1:])]
for i,(x,y) in enumerate(SILO):
    g=f'silo{i}'; r=12.6; q=(x,y)
    if q not in BROKEN:
        loft_(g,[ten(x,y,r,.9),ten(x,y,r,G+H_+.6)],(x,y,20)); loft_(g,[ten(x,y,r+.1,G+H_+.6),ten(x,y,2.6,G+H_+5.8)],(x,y,0),smooth=False); c=oc(x,y,3.0,5,0); body(g,at(c,G+H_+5.0),at(c,G+H_+7.1)); sh(ten(x,y,r-.3,G-.1,7),ten(x,y,r-.3,G+H_+1.5,7))
    else:
        zt=lambda R:[(*p[:2],G+H_*cut(q,2*PI*k/NS)) for k,p in enumerate(R)]; a,b,c=ten(x,y,r,.9),zt(ten(x,y,r-.2,0)),zt(ten(x,y,10.9,0)); loft_(g,[a,b],(x,y,10)); loft_(g,[b,c],DOWN,smooth=False); f=ten(x,y,10.9,G+10.4); loft_(g,[c,f],(x,y,20),inside=True); cap(g,f,G+10.4); S_=[[(*o[:2],G-.1),(*o[:2],t[2]-.25),(*i_[:2],t[2]-.25),(*i_[:2],G-.1)] for o,i_,t in zip(ten(x,y,12.15,0),ten(x,y,11.3,0),zt(ten(x,y,r,0)))]; S_.append(S_[0])      # the shadow is the wall alone, in two halves with a hair of room between them, so that nothing shows in the open silo
        for h in (S_[:NS//2+1],S_[NS//2:]): h=[list(c) for c in h]; h[0]=[tuple(V(c)+(V(d)-V(c)).normalized()*.03) for c,d in zip(h[0],h[1])]; h[-1]=[tuple(V(c)+(V(d)-V(c)).normalized()*.03) for c,d in zip(h[-1],h[-2])]; sh(*h)
for nm,a,b in BR:
    e=3.35; S_=[(BY-e,BZ-.1),(BY+e,BZ-.1),(BY+e,BZ+5.3),(BY-e,BZ+5.3)]; body(nm,[(a-.3,*p) for p in S_],[(b,*p) for p in S_],bot=True,shadow=True); T_=[(BY-3.9,BZ+5.2),(BY+3.9,BZ+5.2),(BY,BZ+7.2)]; F=[[(a-.7,*p) for p in T_],[(b,*p) for p in T_]]; poly(nm,[[F[0][i],F[0][j],F[1][j],F[1][i]] for i,j in ((1,2),(2,0))]+[F[0],F[1]],((a+b)/2,BY,BZ+5.5))
def house8(nm,r,top,rise,out=4.2,up=1.2):
    """walls, roof with a ridge in the army's colour, its belt"""
    e=grow(r,.55); ring(nm,e,.9,e,top+1.2) if nm!='canopy' else None; solid(grow(r,.3),G,top+.9) if nm!='canopy' else None; (x0,y0),_,(x1,y1),_=r; w,d=x1-x0,y1-y0; m,n=max((w-d)/2,.1),max((d-w)/2,.1); c,k=(x0+x1)/2,(y0+y1)/2; t=top+1.8; roof(nm+'r',grow(r,out),t,rect(c-m,c+m,k-n,k+n),t+rise,up)
    a=(m+2.2,1.3) if m>=n else (1.3,n+2.2); R=rect(c-a[0],c+a[0],k-a[1],k+a[1]); R=rect(c-a[0],c+a[0],k-a[1],k+a[1]); z=t+rise; Z.append((nm+'r',len(TEAM))); team(R,z-.9,z+1.9); TEAM.append(at(R,z+1.9)); Z.append((nm+'r',len(TEAM))); team(grow(r,.62),top-1.9,top-.4) if nm!='canopy' else None
Z=[]; house8('tower',RT,46,10); house8('office',RO,16,8); house8('canopy',RC,13.6,6,2.2)
cube('canopy',-23.9,-22.1,-7.3,6.7,.9,14.3); [pole('whips',(x,y,.9),(x,y,15),.95,None,4,'red') for x in (-7.5,7) for y in (-6.6,5.8)]; cube('post',29.2,41.8,30.2,32.2,4.3,11.8,bot=True,skip=(2,))
def conv_(a,b,w=2.85): a,b=V(a),V(b); d=b-a; s=V((-d.y,d.x,0)).normalized()*w; K=lambda p:[p-s+V((0,0,-.9)),p+s+V((0,0,-.9)),p+s+V((0,0,3.3)),p+V((0,0,4.8)),p-s+V((0,0,3.3))]; body('conv',K(a),K(b),bot=True,shadow=True)
[conv_(a,b) for a,b in CO]; a,b=map(V,((46,-21,15),(36,31.5,40)))
for t in (.20,.68) if not DEAD else (.68,): p=a.lerp(b,t); d=b-a; s=V((-d.y,d.x,0)).normalized()*2.7; [pole('whips',(*(p+s*k*1.5)[:2],.9),tuple(p+s*k*.8-V((0,0,.8))),.6,None,4,'rust') for k in (1,-1)]
for i,x in enumerate((-50,-24,2)): [pole('whips',(x,BY+k*2,BZ+.6),(x,BY+k*12,G+H_+6.2),1.15,None,4,'hut') for k in (1,-1) if (x,(20.8,46.8)[k>0]) not in BROKEN and not DEAD]
cube('hopper',34.8,58.3,-32.5,-11.6,.9,13.7,shadow=True); cube('hopper',34.1,58.9,-32.9,-11.1,13.6,15.5,bot=True); cube('ac',H2[0]-2.5,H2[0]+2.5,H2[1]-2.2,H2[1]+2.2,15.4,19.1)
def under_(g,x0,x1): cube(g,x0,x1,RY-4.1,RY+4.1,1.2,G+4.5,top=False)
for g,x0,x1 in (('train0',-46,-24),('train1',-21.5,.5)):
    under_(g,x0,x1); S_=[(RY-4.75,G+4.3),(RY+4.75,G+4.3),(RY+4.85,G+13.2),(RY+2.5,G+14.9),(RY-2.5,G+14.9),(RY-4.85,G+13.2)]; body(g,[(x0,*p) for p in S_],[(x1,*p) for p in S_],bot=True,shadow=True)
g='train2'; under_(g,3,25); cube(g,2.9,25.1,RY-4.6,RY+4.6,G+4.2,G+5.6); cube(g,12,24.1,RY-3.2,RY+3.2,G+5.4,G+11.7,shadow=True); cube(g,3.9,12.1,RY-4.3,RY+4.3,G+5.4,G+14.5,shadow=True); cube(g,3.3,12.9,RY-4.8,RY+4.8,G+14.3,G+15.4,bot=True); pole('whips',(17,RY,G+11.5),(17,RY,G+13.7),.95,None,4,'rust'); poly('whips',[oc(17,RY,.95,4,G+13.7,0)],DOWN,tag='rust')
for x,y,nx,ny,nz,_,_ in PILES:
    for k in range(nz): cube('crates',x+k*3.3-3.2,x+k*3.3+(nx-k-1)*6.6+3.2,y-2.5,y+(ny-1)*5.4+2.5,G+k*4.1-.1,G+(k+1)*4.1-.05,shadow=True)
for x in SACK: body('sacks',[(*p,.9) for p in rect(x-3.7,x+3.7,-6.9,-1.1)],[(*p,G+4.8) for p in rect(x-3.1,x+3.1,-6.3,-1.7)],shadow=True)
for p,q in WALL: K=[OFF(p,q,o,z) for o,z in ((.65,.9),(.65,G+5.8),(1.2,G+5.9),(-.9,G+7.9),(-3.0,G+5.9),(-2.45,G+5.8),(-2.45,.9))]; m_=(V(p)+V(q))/2; cen=(*(V((*OFF(p,q,-.9,0)[0][:2],))+V(q)-V(p)+V(OFF(p,q,-.9,0)[0][:2]))*.5,3); poly('wall',[[a[0],a[1],b[1],b[0]] for a,b in zip(K,K[1:])],cen); S_=[(.4,G-.1),(.4,G+5.6),(-.9,G+7.3),(-2.2,G+5.6),(-2.2,G-.1)]; sh([OFF(p,q,o,z)[0] for o,z in S_],[OFF(p,q,o,z)[1] for o,z in S_])
for x,y in WP: cube('wposts',x-2.15,x+2.15,y-2.15,y+2.15,.9,G+9.3)
lamp(62,-56,G,19,(-.7,.7),3); lamp(-60,8,G,22,(.5,-.9),2)
# --- night
for r,z0,z1,w in ((RT,20.6,25.8,6),(RT,36.6,41.8,6),(RO,9.2,12.6,5.4)): [lit(a,b,z0,z1,max(1,round((length((a,b))-2)/w))) for a,b in sides(r)]
for y in (BY-3.5,BY+3.5): [shine('win',[(a,y,BZ+2.4),(a+2.5,y,BZ+2.4),(a+2.5,y,BZ+4.4),(a,y,BZ+4.4)][::1 if y<BY else -1],.5) for a in range(-60,24,5)] if not DEAD else None
[spot('spot',*q) for q in ((52,-48,1.25,13),(-52,0,1.25,12),(30,2,1.25,13),(-6,-46,1.25,12),(50,38,1.25,11))]
for x,y,z in ((35.5,42,59.4),(-62,BY,BZ+8.2)): [shine('red',[(x-a,y-b,z-1.5),(x+a,y+b,z-1.5),(x+a,y+b,z+1.5),(x-a,y-b,z+1.5)],1 if not DEAD else 0) for a,b in ((1.5,0),(0,1.5))]
# --- damage
def SW(q,a,z0=G,z1=G+H_): x,y=q; w=.62; p=[(x+13.2*math.cos(a+k*w/2*1.6),y+13.2*math.sin(a+k*w/2*1.6)) for k in (-1,1)]; return ((*p[0],z0),(*p[1],z0),(*p[1],z1),(*p[0],z1))
W4=lambda r,z:walls(r,G,r,z); WT,WO=W4(RT,46),W4(RO,16); WH=W4(rect(35,58,-32,-12),14)
slope_=lambda lo,z0,hi,z1:[((*lo[i],z0),(*lo[(i+1)%4],z0),(*hi[(i+1)%4],z1),(*hi[i],z1)) for i in range(4)]; ridge=lambda r:(lambda x0,y0,x1,y1:rect((x0+x1)/2-max((x1-x0-y1+y0)/2,.1),(x0+x1)/2+max((x1-x0-y1+y0)/2,.1),(y0+y1)/2-max((y1-y0-x1+x0)/2,.1),(y0+y1)/2+max((y1-y0-x1+x0)/2,.1)))(*r[0],*r[2])
ST,SO,SC=slope_(grow(RT,4.2),48,ridge(RT),57.8),slope_(grow(RO,4.2),18,ridge(RO),25.8),slope_(grow(RC,2.2),15.6,ridge(RC),21.4)
if DMG: [hole(*q) for q in (('silo4',SW(SILO[4],-1.9),.5,.66 if not DEAD else .25,3.0),('silo2',SW(SILO[2],-1.2),.5,.45,3.0),('silo0',SW(SILO[0],-2.3),.5,.3,2.6),('silo5',SW(SILO[5],.9),.5,.6,3.0),('silo1',SW(SILO[1],2.4),.5,.5,3.0),('tower',WT[0],.72,.62,3.0),('tower',WT[1],.5,.45,3.2),('tower',WT[2],.4,.6,3.0),('office',WO[0],.62,.55,2.4),('officer',SO[0],.3,.45,2.8),('canopyr',SC[1],.5,.45,2.0),('hopper',WH[0],.8,.5,2.6),('hopper',WH[1],.15,.55,2.4))]
if DEAD: [hole(*q) for q in (('towerr',ST[0],.5,.4,3.2),('towerr',ST[1],.45,.35,3.2),('officer',SO[0],.72,.5,3.4),('officer',SO[2],.4,.5,3.2),('office',WO[1],.5,.5,3.0),('tower',WT[0],.3,.8,2.8),('tower',WT[1],.3,.75,2.8),('canopyr',SC[0],.35,.5,2.4),('canopyr',SC[2],.6,.5,2.4),('silo2',SW(SILO[2],-2.2),.5,.7,2.8))]
if DEAD:
    q=random.Random(5); P.g='rubble'
    for x_,y_,k,R0 in ((-10,10,3,3),(20,18,5,4),(-60,36,0,0),(-40,6,3,3),(52,24,3,4),(44,-3,0,0),(-12,-52,2,3),(28,-36,2,2),(56,-38,2,3)):
        for _ in range(k): X,Y,r_=x_+q.uniform(-R0,R0),y_+q.uniform(-R0,R0),q.uniform(1.6,3.2); C_=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; D=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in C_]; body('rubble',C_,D); P.loft([C_,D],mat=q.choice(('conc2','silo','tile')),bevel=.1)
    for names,c,ax,deg in ((['towerr'],(35.5,42,47),V((.8,-.6,0)),11),(['canopyr'],(-7.5,0,14),V((1,.2,0)),-9),(['bridge0'],(-24,BY,BZ-1),V((0,1,0)),-13),(['bridge1'],(26,BY,BZ+2),V((0,1,0)),-16),(['train1'],(-10,RY-4,G),V((1,0,0)),13)):
        P_=[q.co.copy() for n_ in names if n_ in LO for q in LO[n_].lo.verts]; B_=[V(f(q[k] for q in P_) for k in range(3)) for f in (min,max)]; tilt(names,c,ax,deg); M_=Matrix.Translation(c)@Matrix.Rotation(math.radians(deg),4,ax)@Matrix.Translation(-V(c))
        SH[:]=[tuple([M_@q for q in r_] for r_ in s) if all(B_[0][k]-.3<=q[k]<=B_[1][k]+.3 for r_ in s for q in r_ for k in range(3)) else s for s in SH]      # and so do the shadow bodies
        for (nm,i),(_,j) in zip(Z[::2],Z[1::2]):       # the ridge leans with its roof
            if nm in names:
                for p in TEAM[i:j]: p[:]=[tuple(M_@V(v)) for v in p]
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
LK.look=look_; CAMS=dict(hero=((0,0,20),(95,-165,150),42),back=((0,0,20),(-110,165,150),42))
if __name__=='__main__': print('team',len(TEAM),'glow',len(GLOW),flush=True); LK.run(CAMS[os.environ.get('VIEW','hero')],dens=dict(slab=.55,rubble=.5,post=1.5,silo1=.75,silo3=.75,silo5=.75,wall=.7),cage=dict(slab=1.4,rubble=1.0,train0=1.0,train1=1.0,train2=1.0,crates=1.0))
