"""The game's version of the Chinese airfield (design A of china_airfield.py, the Great Wall airfield, 8 jets): a light model with all the detail painted into one picture.
Balcony posts, battlements, pines and the stars on the banners are flat see-through pictures (tiles). The floor of the platform is z = 1 here; china_exportair.py lifts it over the ground.
blender -b --factory-startup --python china_airgame.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as LK; from lowkit import *; import real, hq, bmesh, industry as I, china_hq as Q, china_factory as F_, airfield as A, china_airfield as C; from china_hq import octa, grow, sides, walls, length; from contextlib import contextmanager; from mathutils.bvhtree import BVHTree
M.update(pane=('metal',(62,82,94),(46,64,76),.3,.2),timber=('stone',(96,72,50),(70,52,36),.9,0),glassc=('metal',(74,104,120),(56,82,98),.2,.1)); kit.MATS[:]=list(M); DOWN=(0,0,-9999); PI=math.pi; DEAD=DMG==2; ALL=(0,0,-999); DOTS=[]; at=lambda r,z:[(*p[:2],z) for p in r]
add0=Game.add
def add(s,pts,faces,mat='conc',**k): add0(s,pts,faces,mat='pane' if mat=='glass' else mat,**k)
Game.add=add
# --- the detailed model: the approved design, in pieces, without what is too thin for the game's picture
pine0,cdoor0,radar0,deck0=C.pine,C.cdoor,C.radar,C.deck8
for m in (hq,Q,F_,I,real,A,C):
    for k in ('whip','cable','wires','path','ladder','camera','speakers','flood','flagpole','xrail','gallery','cowl','walllamp','cloth','horns','light','rail','fence','lattice','merlons','posts','pennant','lantern','pine','helix','beacon','clutter','jet','mast','bank','cdoor','barrel','crates','text'):
        if hasattr(m,k): setattr(m,k,text if k=='text' else none)
def patch(f,*R):
    s=inspect.getsource(f)
    for a,b in R: assert s.count(a)==1,(f.__name__,a,s.count(a)); s=s.replace(a,b)
    exec(compile(s,f.__name__,'exec'),C.__dict__)
def room_(P,c,y0,y1,top,num,o=28):
    """every hangar is open behind its door and as deep as the building allows"""
    g=P.g; P.g='bayt' if g=='tun' else 'bays'; y1=28 if g=='tun' else 42; bx(P,c-o/2,c+o/2,y0-3,y1,G-.1,G+.1,'slab',0); bx(P,c-o/2-.6,c+o/2+.6,y1,y1+1,G,top,'inner',0); bx(P,c-o/2,c+o/2,y1-.4,y1+.1,6.6,7.5,'team',0); [bx(P,c+a_*8-2,c+a_*8+2,y1-.5,y1+.1,9.4,12.4,'lamp' if a_ else 'dsteel',0) for a_ in (-1,0,1)]; w=y0+(1 if P.g=='bayt' else -3); [bx(P,*sorted((c+k*(o/2+.06),c+k*(o/2+1))),w,y1,G,top,'inner',0) for k in (1,-1)]; [bx(P,*sorted((c+k*(o/2-.2),c+k*o/2)),y0+2,y1,4.4,5.2,'team',0) for k in (1,-1)]; P.g=g
def dish_(P,c,r,a,mat='white',ribs=True):
    """the dish without joints between its plates: they would turn into black dots (as in china_gameb.py)"""
    c=V(c); a=V(a).normalized(); f=lambda q:r*.34*(q/r)**2; u=a.orthogonal().normalized(); w=a.cross(u); P.lathe(c,a,[(f(r*i/12),max(r*i/12,.02)) for i in range(13)]+[(f(r*i/12)-.5,max(r*i/12,.02)) for i in range(12,-1,-1)],56,mat='dishw',smooth=True)
    for i in range(12): t=2*PI*i/12; e=u*math.cos(t)+w*math.sin(t); g=w*math.cos(t)-u*math.sin(t); P.add([tuple(c+e*q+g*k+a*(f(q)+.05)) for q in (r*.14,r*.4,r*.7,r*.98) for k in (-.16,.16)],[[2*j,2*j+1,2*j+3,2*j+2] for j in range(3)],mat='stone3',bevel=0)
    P.lathe(c-a*.3,a,[(0,r*.11),(1.0,r*.11),(1.3,r*.07)],20,mat='stone3'); P.lathe(c-a*r*.24,a,[(0,r*.17),(r*.22,r*.17)],20,mat='dishw')
def bigdish_(P,x,y,z,r,h=7): bx(P,x-4.6,x+4.6,y-4.2,y+4.2,z-.2,z+2.4,'conc',.15); bx(P,x-2.2,x+2.2,y-2,y+2,z+2.2,z+h+2.4,'armour',.1); bx(P,x-2.6,x+2.6,y-2,y+2,z+h+2.2,z+h+6.4,'armour',.15); dish_(P,(x,y-3.4,z+h+6),r,(.22,-.76,.60))
def deck_(P,*a,**k): P.g='deck'; return deck0(P,*a,**k)
def radar_(P,*a,**k): g=P.g; P.g='radar'; radar0(P,*a,**k); P.g=g
s_=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gameb.py'),encoding='utf8').read(); exec(s_[s_.index('def shell('):s_.index('hq.radome=radome_')])            # the dome that loses panels comes from the American command center
def ball_(P,x,y,z,r): cyl(P,x,y,z,r*.72,2.6,'conc',seg=40); cyl(P,x,y,z+2.4,r*.84,.8,'steel',seg=40); cyl(P,x,y,z+3.1,r*.84,3.1,'conc',r*.93,40); radome_(P,(x,y,z+r*.78),r)
[setattr(C,k,v) for k,v in dict(room=room_,bigdish=bigdish_,deck8=deck_,radar=radar_,ball=ball_,Camp=lambda:P).items()]; d0=A.dot; A.dot=C.dot=lambda P,x,y,mat,r=.62:(DOTS.append((x,y,mat)),d0(P,x,y,mat,r)) and None
patch(C.hangar,("w*j+1.4,1,25,","w*j+1.4,1,43,")); patch(C.gwall,("for e0,e1 in ((-.8,.5),(-T-.3,-T+.8)):","for e0,e1 in ():")); patch(C.tunnels,("for i in range(n)]; bx(P,w0,w1,f0+.3","for i in range(0)]; bx(P,w0,w1,f0+.3"),("(c-aw,h-.2)]+arc_[::-1],f0+2,f0+30,mat='mortar'","(c-aw,h-.2)]+[(c+(p-c)*1.014,q+.2) for p,q in arc_[::-1]],f0+2,f0+8,mat='mortar'"),("bx(P,e0,c-aw,f0+2","bx(P,e0,c-aw-.2,f0+2"),("bx(P,c+aw,e1,f0+2","bx(P,c+aw+.2,e1,f0+2"))      # no two faces in one place: they would turn into dots; patch(C.parap,("for i in range(n) if min(","for i in range(0) if min("))
S_=[('terrace(P,*E_)','terr'),('R=(-70,-39)','slab'),('        cliff(P,-1,178','cliff'),('gwall(P,(-4,33.5)','gw'),('tunnels(P,[17,51]','tun'),('        for i,(p0,p1,t_)','gw'),('        boulders(P','cliff'),('        prism(P,rect(17,40','bast'),('watch(P,4,24','watchm'),('        with place(P,98,-15)','bunk'),('    bigdish(P','dish'),('pagoda(P,-110','pag'),
  ('        Z=hangar(P','row'),('z2=tier(P,rect(3','tier'),('        t=tier(P,rect(c-40','hall'),('crown(P,rect(c-27','top'),('emblem(P,(c,19','emb'),('sign(P,c,13.2','sign'),('        H_=hpad','pad'),('r=rect(158','fort'),('teamband(P,grow(r,-2),z2+13.4)','thin'),('ball(P,174','ball'),('emblem(P,(99,49','emb'),("    parap(P,(-100",'parap'),('stairs(P,-45','stairs'),('pailou(P','pai'),('    [bx(P,126.6','terr'),('[pillar(P,123.6','parap'),('    row(P,[','slab'),('    [mast(P','stuff')]
src=inspect.getsource(C.a)
for a_,n in S_: assert src.count(a_)==1,(a_,src.count(a_)); ind=a_[:len(a_)-len(a_.lstrip())]; src=src.replace(a_,f"{ind}P.g='{n}'\n"+a_ if ind else f"P.g='{n}'; "+a_)
for a_,b in (('bowser(P,117,24,1.9)','bowser(P,122,13,PI/2)'),("bombs(P,53,32,1.57); bombs(P,59,32,1.57)","bombs(P,56,31,PI/2)")): assert src.count(a_)==1,a_; src=src.replace(a_,b)      # out of the way of the jets, which drive through all six gates
exec(compile(src,'a','exec'),C.__dict__); C.a(); P.g='door'
with A.place(P,0,-400): cdoor0(P,0,0,15.2,True)
P.g='cliff'; rk=random.Random(4)
with A.place(P,-101,-87,PI/2): [C.hull(P,(x,13.6,z),[(i*rk.uniform(1.6,2.9),j*rk.uniform(.9,1.6),w*rk.uniform(1.6,2.6)) for i in (-1,1) for j in (-1,1) for w in (-1,0,1)]) for x in [3+3.1*i for i in range(22)] for z in (26.2,)]      # rocks close the edge of the mountain behind the wall with the tunnels
P.g='ac'; AC=[(-76+149,42+18),(-76+149,42+27),(-76+57,42+36)]; [real.ac(P,x,y,43.6,4.6,4.2,3.2,m) for (x,y),m in zip(AC,('tan','armour','tan'))]
# --- light model: tools (as in china_wfgame.py and airgame.py)
@contextmanager
def at_(x,y,ang=0):
    """like place, for the light model"""
    n={g:len(p.lo.verts) for g,p in LO.items()}; L=[len(q) for q in (SH,TEAM,CUTS,GLOW)]; yield; c,s=math.cos(ang),math.sin(ang); f=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c,p[2])
    for g,p in LO.items():
        p.lo.verts.ensure_lookup_table()
        for v in p.lo.verts[n.get(g,0):]: v.co=f(v.co)
    SH[L[0]:]=[tuple([V(f(p)) for p in r] for r in a) for a in SH[L[0]:]]; TEAM[L[1]:]=[[f(p) for p in q] for q in TEAM[L[1]:]]
    for Q_,k in ((CUTS,L[2]),(GLOW,L[3])): Q_[k:]=[(m,[f(p) for p in q]) for m,q in Q_[k:]]
def quad(g_,*q,cen=None,**k): poly(g_,[list(q)],cen or DOWN,**k)
def ring(g_,a,za,b,zb,cen=None,skip=(),**k): cen=cen or [sum(p[i] for p in a)/len(a) for i in (0,1)]; n=len(a); poly(g_,[[(*a[i],za),(*a[(i+1)%n],za),(*b[(i+1)%n],zb),(*b[i],zb)] for i in range(n) if i not in skip],(*cen,(za+zb)/2) if abs(za-zb)>.9 else DOWN,**k)
def cap(g_,r,z): poly(g_,[at(r,z)],DOWN)
def sh(*R): SH.append(tuple([V(p) for p in r] for r in R))
def solid(r,z0,z1): sh(at(r,z0),at(r,z1))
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
NT=dict(gal=(4,8.5),mer=(12,5.945),par=(12,3.7)); VAR=set()       # see-through pictures of rows: how many pieces are in the picture, their normal distance
def strip_(k,a,b,z,h,gap=None,two=False):
    """a row of posts or battlements from a to b"""
    a,b=V(a),V(b); N,g_=NT[k]; n=max(1,round((b-a).length/(gap or g_))); m=-(-n//N); c=[n*i//m for i in range(m+1)]
    for i,j in zip(c,c[1:]): VAR.add((k,j-i)); p,q=a.lerp(b,i/n),a.lerp(b,j/n); (both if two else CUT_)(f'{k}{j-i}',[(*p,z),(*q,z),(*q,z+h),(*p,z+h)])
def strips(k,r,z,h,gap=None,two=False): [strip_(k,a,b,z,h,gap,two) for a,b in sides(r)]
def merl(r,z,h,gap=5.9,t=1.5): strips('mer',grow(r,.05),z,h,gap); [strip_('mer',b,a,z,h,gap) for a,b in sides(grow(r,-t))]
def team(r,z0,z1,k=None): TEAM.extend([[(*a,z0),(*b,z0),(*b,z1),(*a,z1)] for i,(a,b) in enumerate(sides(r)) if k is None or i in k])
def cloth(x,y,z0,z1,w,d=-1,star_=True):
    """banner on a wall that looks to -y (d=-1) or +y"""
    q=[(x+d*w/2,z0),(x-d*w/2,z0),(x-d*w/2,z1),(x+d*w/2,z1)]; TEAM.append([(a,y,z) for a,z in q]); r=w*.27; zc=z1-w*.75; star_ and CUT_('star',[(a,y+d*.12,z) for a,z in ((x+d*r,zc-r),(x-d*r,zc-r),(x-d*r,zc+r),(x+d*r,zc+r))])
def point(k,x,y,z,r): shine(k,[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z)],1 if DMG<2 else 0)
def redl(x,y,z): [shine('red',[(x-a,y-b,z-1.3),(x+a,y+b,z-1.3),(x+a,y+b,z+1.3),(x-a,y-b,z+1.3)]) for a,b in ((1.3,0),(0,1.3))]
def lantern(x,y,z,r=1.35): a,b,c=(oc(x,y,q,5,z-t) for q,t in ((r*.12,1.1),(r,1.2+r*.75),(r*.6,1.3+r*1.5))); [poly('whips',[[p[i],p[(i+1)%5],q[(i+1)%5],q[i]] for i in range(5)],(x,y,z-1.2-r*.75),tag='lantern',smooth=True) for p,q in ((a,b),(b,c))]; point('red',x,y,z-1.2-r*.75,2.4)
def lit(a,b,z0,z1,n,out_=.25,p=.5):
    """windows that are lit at night, on the wall a -> b (the outside is on the right)"""
    a,b=V(a),V(b); d=(b-a).normalized(); o=V((d.y,-d.x))*out_; [shine('win',[(*q,z) for q,z in ((a.lerp(b,(i+.2)/n)+o,z0),(a.lerp(b,(i+.8)/n)+o,z0),(a.lerp(b,(i+.8)/n)+o,z1),(a.lerp(b,(i+.2)/n)+o,z1))],p) for i in range(n)]
def tier(g_,r,z,hi,h=10.4,rise=3.4,out=2.6,top=True,rg=None):
    """storey with a balcony and a tiled roof, as tier() of the design"""
    q=grow(r,-2.7); e=grow(r,.85); ring(g_,e,z-.75,e,z+.35); ring(g_,e,z+.35,q,z+.35); ring(g_,q,z+.3,q,z+h+.6); strips('gal',grow(r,-.4),z+.2,h); team(grow(q,.45),z+h-1.7,z+h-.2); t=z+h+1.2; rg=rg or g_; roof(rg,grow(r,out),t,hi,t+rise,1.3); solid(grow(q,-.3),z-.4,z+h+.6); [lit(a,b,z+3.4,z+h-2,max(1,round(length((a,b))/12))) for a,b in sides(q)]
    if top: ring(rg,grow(hi,.1),t+rise-.3,grow(hi,.1),t+rise+1.25); ring(rg,grow(hi,.1),t+rise+1.25,grow(hi,-.9),t+rise+.55); cap(rg,grow(hi,-.9),t+rise+.55)
    return t+rise+.5
# --- platform, stairs, gate of honour, low wall
E_=rect(-136,128,-92,92); lo_=grow(E_,2.6); ring('terr',grow(lo_,.55),-7.2,grow(E_,.55),-.5); ring('terr',grow(E_,1.35),-.5,grow(E_,1.35),1.3); ring('terr',grow(E_,1.35),1.3,grow(E_,-1.5),1.3); ring('terr',grow(E_,-1.5),1.3,grow(E_,-1.8),.95); solid(grow(E_,-.4),-7,-1.2)
F2=lambda g_,x0,x1,y0,y1,z:quad(g_,(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)); [F2('slab',*q,G) for q in ((-97.5,126.6,-90.6,42),(-97.5,-79.4,42,90.6),(125.5,126.6,42,90.6),(-134.6,-97.5,-90.6,-85),(-134.6,-97.5,83,90.6),(-134.6,-128,-85,83))]
c,y=-45,-92.2
for k in (1,-1): quad('stairs',(c+k*2.95,y+.3,1.25),(c+k*9,y+.3,1.25),(c+k*9,y-11.6,-6),(c+k*2.95,y-11.6,-6)); body('stairs',[(c+k*8.95,y+.1,-7.2),(c+k*10.65,y+.1,-7.2),(c+k*10.65,y-11.9,-7.2),(c+k*8.95,y-11.9,-7.2)],[(c+k*8.95,y+.1,3),(c+k*10.65,y+.1,3),(c+k*10.65,y-11.9,-3.7),(c+k*8.95,y-11.9,-3.7)]); cube('stairs',*sorted((c+k*8.45,c+k*11.15)),y-12.9,y-10.2,-7.2,-1.9)
quad('stairs',(c-3.05,y+.3,1.3),(c+3.05,y+.3,1.3),(c+3.05,y-11.6,-5.6),(c-3.05,y-11.6,-5.6)); y=-90; X_=(c-12,c-5.04,c+5.04,c+12)
for x,t in zip(X_,(14.5,20.5,20.5,14.5)): cube('pai',x-1.35,x+1.35,y-2.65,y+2.65,.9,3.6); body('pai',oc(x,y,1.3,4,3.5),oc(x,y,1.3,4,t-.9),top=False)
for x0,x1,t in ((X_[0],X_[1],14.5),(X_[1],X_[2],20.5),(X_[2],X_[3],14.5)): cube('pai',x0,x1,y-.72,y+.72,t-6.05,t+.6,top=False,bot=True); roof('pai',rect(x0-1.6,x1+1.6,y-3.4,y+3.4),t+.9,rect(x0+1,x1-1,y-.02,y+.02),t+4.4,.9,1.0,small=True); solid(rect(x0+.2,x1-.2,y-.5,y+.5),t-5.8,t+.9)
[lantern(c+k*8.5,y-.2,8.6,1.1) for k in (1,-1)]
def parap(a_,b_,ends=(1,1)):
    A_,B_=V(a_),V(b_); L=(B_-A_).length; d=(B_-A_)/L; o=V((d.y,-d.x)); W=lambda t,e,z:(*(A_+d*t+o*e),z); h=G+2.5; quad('parap',W(0,.45,.9),W(L,.45,.9),W(L,.45,h+.4),W(0,.45,h+.4),cen=(*(A_+d*L/2-o),2)); quad('parap',W(0,-2.15,.9),W(L,-2.15,.9),W(L,-2.15,h+.4),W(0,-2.15,h+.4),cen=(*(A_+d*L/2-o),2)); quad('parap',W(0,.45,h+.4),W(L,.45,h+.4),W(L,-2.15,h+.4),W(0,-2.15,h+.4)); strip_('par',A_-o*.15,B_-o*.15,h+.35,1.95); strip_('par',B_-o*1.55,A_-o*1.55,h+.35,1.95); sh([W(.2,.2,1),W(L-.2,.2,1),W(L-.2,-1.9,1),W(.2,-1.9,1)],[W(.2,.2,h+.2),W(L-.2,.2,h+.2),W(L-.2,-1.9,h+.2),W(.2,-1.9,h+.2)]); m=max(1,round(L/22))
    for i in range(m+1):
        if (i==0 and not ends[0]) or (i==m and not ends[1]): continue
        p=A_+d*L*i/m-o*.9; r=lambda e:rect(p.x-e,p.x+e,p.y-e,p.y+e); ring('parap',r(2.0),.9,r(1.55),h+5.1); q=at(r(2.55),h+5.2); poly('parap',[[q[j],q[(j+1)%4],(*p,h+7.2)] for j in range(4)],(*p,h)); shine('win',[(p.x-1.7,p.y-1.7,h+3.1),(p.x+1.7,p.y+1.7,h+3.1),(p.x+1.7,p.y+1.7,h+5),(p.x-1.7,p.y-1.7,h+5)]); shine('win',[(p.x-1.7,p.y+1.7,h+3.1),(p.x+1.7,p.y-1.7,h+3.1),(p.x+1.7,p.y-1.7,h+5),(p.x-1.7,p.y+1.7,h+5)]); shine('spot',at(r(7),1.32))
parap((-100,-91),(-58.5,-91),(0,1)); parap((-31.5,-91),(127,-91)); parap((127,-91),(127,-85.5),(0,0)); parap((127,-23.5),(127,33))
def pillar(g_,x0,x1,y0,y1,h,b,e=.55,**k): body(g_,at(rect(x0-e,x1+e,y0-e,y1+e),.9),at(rect(x0-e+b,x1+e-b,y0-e+b,y1+e-b),h+.95),shadow=True,**k)
[pillar('parap',123.6,128.4,y-2.4,y+2.4,9,.5) for y in (-87.5,-21)]
def pennant(x,y,z,h=15): pole('whips',(x,y,z),(x,y,z+h+1),.26,.2,3,'wood'); TEAM.extend([[(a,y,z+h-9.4),(b,y,z+h-9.4),(b,y,z+h-.6),(a,y,z+h-.6)] for a,b in ((x+.1,x+3.9),(x+3.9,x+.1))])
if not DEAD: [pennant(x,-89.6,3.9) for x in (-74,-64,-26,-16)]; [pennant(125.4,y,3.9) for y in (-10,12)]
# --- mountain: a grid laid over the rocks of the detailed model, then thinned out
bm=P.parts['cliff'].hi; BV=BVHTree.FromBMesh(bm); wx=lambda u,v:(-101-v,-87+u); top=lambda u,v:max([(BV.ray_cast(V((*wx(u+a,v+b),95)),V((0,0,-1)))[0] or V((0,0,.2))).z for a,b in ((0,0),(.8,0),(-.8,0),(0,.8),(0,-.8))]); st=2.6
U=[-2.5+st*i for i in range(71)]; W_=[-18+st*i for i in range(21)]; W_[12]=13.0; U[28]=70.7; HM=np.array([[max(.2,top(u,v)) if u>70.5 or v>=13 else -1 for v in W_] for u in U]); me=bpy.data.meshes.new('m'); vt=[(*wx(u,v),HM[i][j]) for i,u in enumerate(U) for j,v in enumerate(W_)]; n_=len(W_); fc=[]
for i in range(len(U)-1):
    for j in range(n_-1):
        q=[HM[a][b] for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
        if min(q)<0 or max(q)<1.0: continue
        k=i*n_+j; fc.append((k,k+1,k+n_+1,k+n_))
    k=i*n_+12
    if U[i+1]<72: vt+=[(*wx(U[i],13),24.6),(*wx(U[i+1],13),24.6)]; fc.append((k,k+n_,len(vt)-1,len(vt)-2))
for j in range(12):                # the end beside the wall with the tunnels
    k=28*n_+j; vt+=[(*wx(U[28],W_[j]),0),(*wx(U[28],W_[j+1]),0)]; fc.append((k+1,k,len(vt)-2,len(vt)-1))
for i in range(len(U)-1):          # the outer edge goes down to the ground
    k=i*n_+n_-1; vt+=[(*wx(U[i],W_[-1]),0),(*wx(U[i+1],W_[-1]),0)]; fc.append((k+n_,k,len(vt)-2,len(vt)-1))
for j in range(12,n_-1): vt+=[(*wx(U[0],W_[j]),0),(*wx(U[0],W_[j+1]),0)]; fc.append((j+1,j,len(vt)-2,len(vt)-1))
me.from_pydata(vt,[],fc); o=bpy.data.objects.new('m',me); bpy.context.scene.collection.objects.link(o); q=o.modifiers.new('d','DECIMATE'); q.ratio=.235; bpy.context.view_layer.update(); e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); tr=[[tuple(e.vertices[i].co) for i in t.vertices] for t in e.loop_triangles]; bpy.data.objects.remove(o)
tr=[t[::-1] for t in tr]; poly('cliff',tr); print('mountain',len(tr)); os.environ.get('HM') and [print(round(U[i],1),[int(h) for h in HM[i]]) for i in (*range(26,38),*range(66,71))]
for u0,u1 in ((1,23),(23,46),(46,69),(75,88),(88,108),(108,128),(128,148),(148,162),(162,171)):      # its shadow: the largest box under each part of it
    k=[i for i,u in enumerate(U) if u0-1<=u<=u1+1]; L_=[((W_[b]-W_[a]-2)*(HM[k][:,a:b+1].min()-2.5),a,b) for a in range(12 if u1<71 else 3,18) for b in range(a+2,20)]; s_,a,b=max(L_); H_=HM[k][:,a:b+1].min()-2.5; s_>0 and (u1>71 or H_>22) and solid([wx(u,v) for u,v in rect(u0,u1,W_[a]+1,W_[b]-1)],19 if u1<71 else 1,H_)
with at_(-101,-87,PI/2):
    def gwall(a_,b_,z0,h,T=4.4):
        A_,B_=V(a_),V(b_); L=(B_-A_).length; d=(B_-A_)/L; o=V((d.y,-d.x)); W=lambda t,e:tuple(A_+d*t+o*e); r=[W(-.1,.6),W(L+.1,.6),W(L+.1,-T-.5),W(-.1,-T-.5)]; body('gw',at(r,z0),at(r,h+.7),shadow=True); strip_('mer',W(0,.5),W(L,.5),h+.4,3.6,4.3); strip_('mer',W(L,.5-1.2),W(0,.5-1.2),h+.4,3.6,4.3); strip_('mer',W(L,-T-.35),W(0,-T-.35),h+.4,3.6,4.3); strip_('mer',W(0,-T+.85),W(L,-T+.85),h+.4,3.6,4.3)
    gwall((-4,33.5),(-4,1),.9,26.5);
    for p0,p1,t_ in (((70,3),(80,1.5),33),((80,1.5),(90,1.5),39),((90,1.5),(99,3),45),((99,3),(112,7),50),((143,7),(154,8),47),((154,8),(165,11),42),((165,11),(175,18),38)): gwall(p0,p1,t_-14,t_)
    # the wall with the two tunnels
    fy=lambda z:-4.5+2*(z-1)/24; W=lambda x,z:(x,fy(z),z); ZT=25.35; F0=(30,6,12); ed=(-4,34,71)
    for k,cx in enumerate((17,51)):
        arc_=[(cx+14,10.5)]+[(cx+14*math.cos(PI*i/8),10.5+7*math.sin(PI*i/8)) for i in range(1,8)]+[(cx-14,10.5)]
        for a,b in ((ed[k],cx-14),(cx+14,ed[k+1])): quad('tun',W(a,.9),W(b,.9),W(b,ZT),W(a,ZT),cen=F0)
        poly('tun',[[W(*a),W(*b),W(b[0],ZT),W(a[0],ZT)] for a,b in zip(arc_,arc_[1:])],F0); poly('tun',[[(a[0],fy(a[1]),a[1]),(b[0],fy(b[1]),b[1]),(b[0],3.5,b[1]),(a[0],3.5,a[1])] for a,b in zip([(cx+14,.9)]+arc_,arc_+[(cx-14,.9)])],(cx,0,8),inside=True)
        x0,x1=cx-14,cx+14; quad('bayt',(x0,-4.4,1.12),(x1,-4.4,1.12),(x1,28,1.12),(x0,28,1.12)); poly('bayt',[[(x0,28,1.1),(x1,28,1.1),(x1,28,17.2),(x0,28,17.2)],[(x0,3.4,1.1),(x0,28,1.1),(x0,28,17.2),(x0,3.4,17.2)],[(x1,3.4,1.1),(x1,28,1.1),(x1,28,17.2),(x1,3.4,17.2)]],(cx,15,9),inside=True); point('spot',cx,10,1.3,13)
    quad('tun',(-4,fy(ZT),ZT),(71,fy(ZT),ZT),(71,13.2,ZT),(-4,13.2,ZT)); quad('tun',(-4,fy(.9),.9),(-4,2,.9),(-4,2,ZT),(-4,fy(ZT),ZT),cen=(40,0,12)); quad('tun',(71,fy(.9),.9),(71,13.2,.9),(71,13.2,ZT),(71,fy(ZT),ZT),cen=(40,0,12)); strip_('mer',(-4,-3.3),(71,-3.3),25.1,4.1,5.8); strip_('mer',(71,-1.8),(-4,-1.8),25.1,4.1,5.8); TEAM.append([(-3.8,-3.82,22.4),(70.8,-3.82,22.4),(70.8,-3.82,23.9),(-3.8,-3.82,23.9)])
    for a,b in ((-3.3,2.7),(31.3,36.7),(65.3,70.3)): solid(rect(a,b,-1.7,11.8),1,24.6)
    solid(rect(-3.5,70.5,-1.9,12),18,25); body('lamps',[(30.6,.6,28.6),(37.4,.6,28.6),(37.4,2.6,28.6),(30.6,2.6,28.6)],[(30.6,1.4,31.4),(37.4,1.4,31.4),(37.4,2.6,31.4),(30.6,2.6,31.4)],tag='lampface')
    def bast(g_,r,z0,h,b,w): u=grow(r,-b); body(g_,at(grow(r,.6),z0),at(grow(u,.6),h+.5),top=True,shadow=True); merl(grow(u,.75),h+.05,w+.95)
    bast('bast',rect(17,40,12,33),22.5,37,1.6,3)
    X,Y,h_,w=4,24,47,5.6; q,u=rect(X-w-.4,X+w+.4,Y-w-.4,Y+w+.4),rect(X-w+1.2,X+w-1.2,Y-w+1.2,Y+w-1.2); body('watchm',at(q,22),at(u,h_),top=False,shadow=True); e=grow(rect(X-w+1.6,X+w-1.6,Y-w+1.6,Y+w-1.6),1.4); body('watchm',at(e,h_-.3),at(e,h_+1)); [strip_('gal',a,b,h_+.95,9) for a,b in sides(grow(e,-.5))]; [strip_('gal',b,a,h_+.95,9) for a,b in sides(grow(e,-.6))]; roof('watchm',rect(X-w-1.2,X+w+1.2,Y-w-1.2,Y+w+1.2),h_+9.6,rect(X-.05,X+.05,Y-.05,Y+.05),h_+15,1.0,small=True)
    with at_(98,-15):
        [pillar('bunk',*sorted((k*8.4,k*13)),-3,8,17,1) for k in (1,-1)]; quad('bunk',(-9,1.1,.9),(9,1.1,.9),(9,1.1,12.5),(-9,1.1,12.5),cen=(0,8,6)); cube('bunk',-9,9,-.75,8,12.3,18.6,bot=True,skip=(1,2,3),shadow=True); roof('bunk',rect(-15.6,15.6,-6,8),18.8,rect(-9,9,2,4),23,1.1); cap('bunk',rect(-9,9,2,4),23.45); [lantern(k*7,-2.6,16.4) for k in (1,-1)]; shine('spot',[(-13,-20,1.35),(13,-20,1.35),(13,4,1.35),(-13,4,1.35)])
def dish_lo(g_,c,r,a,n):
    """as in gameb.py"""
    c=V(c); a=V(a).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); f=lambda q:r*.34*(q/r)**2; R=lambda q,o:[c+(u*math.cos(2*PI*i/n)+w*math.sin(2*PI*i/n))*q+a*(f(q)+o) for i in range(n)]; A_,B_,D=R(r*.55,0),R(r+.2,0),R(r*.5,-.6); m=c+a*99
    poly(g_,[[c,A_[i],A_[(i+1)%n]] for i in range(n)]+[[A_[i],A_[(i+1)%n],B_[(i+1)%n],B_[i]] for i in range(n)],c-a*99,smooth=True); poly(g_,[[D[i],D[(i+1)%n],B_[(i+1)%n],B_[i]] for i in range(n)]+[[c-a*r*.24,D[i],D[(i+1)%n]] for i in range(n)],m,smooth=True,tag='small'); F=c+a*r*.86
    for i in range(3): t=2*PI*i/3+.5; e=u*math.cos(t)+w*math.sin(t); s=a.cross(e)*.2; p=c+e*r*.72+a*f(r*.72); poly(g_,[[p-s,p+s,F+s,F-s],[F-s,F+s,p+s,p-s]],tag='pole')
    body(g_,[F+(u*math.cos(q)+w*math.sin(q))*.9-a for q in (0,1.57,3.14,4.71)],[F+(u*math.cos(q)+w*math.sin(q))*.6+a*1.2 for q in (0,1.57,3.14,4.71)],tag='white'); SH.append((R(r*.04,-2.6),R(r*.93,0),R(r*.5,-.1),R(r*.04,-.2)))        # a thin bowl, so that it does not fill the hollow of the dish
x,y,z=-123.5,-58.5,37.5; cube('bast',x-4.7,x+4.7,y-4.3,y+4.3,z-.1,z+2.45); cube('dish',x-2.65,x+2.65,y-2.05,y+2.05,z+2.3,z+10.4); ND0=[len(q) for q in (SH,TEAM,CUTS)]; dish_lo('dish',(x,y-3.4,z+10),12.5,(.22,-.76,.60),16); ND1=[len(q) for q in (SH,TEAM,CUTS)]; DC=(x,y,z+4); P.g='bast'; bx(P,x-4.6,x+4.6,y-4.2,y+4.2,z-.2,z+2.4,'conc',.15)
# --- pagoda of the controllers
x,y=-110,40; O=lambda q:octa(x,y,q); ring('pag',O(17.75),28,O(15.6),50.35); ring('pag',O(15.9),50.35,O(11.6),50.35); sh(at(O(16.4),28),at(O(14.5),50)); z,r=50,14
for k in range(3):
    r2=r-1.25; ring('pag',O(r+.35),z-1.1,O(r+.35),z+.3) if k else None; ring('pag',O(r+.35),z+.3,O(r-2.2),z+.3) if k else None; ring('pag',O(r-2.2),z+.2,O(r-2.2),z+8.6); [CUT_('pgal',[(*a,z+.25),(*b,z+.25),(*b,z+8.2),(*a,z+8.2)]) for a,b in sides(O(r-.25))]; roof('pag',O(r+4.2),z+9.2,O(r2-1.4),z+13.6,1.3,small=True); k==0 and team(O(r-1.75),z+6.7,z+8.2); sh(at(O(r-2.5),z),at(O(r-2.5),z+8.6)); [lit(a,b,z+2.8,z+6.4,1,p=.6) for a,b in sides(O(r-2.2))]; z+=13.8; r=r2
NA=[len(q) for q in (SH,TEAM,CUTS)]; z,r=91.3,9.85; ring('deck',O(r+.45),z-.2,O(r+.45),z+4.6); body('deck',at(O(r+1.75),z+4.5),at(O(r+1.75),z+5.75)); ring('cab',O(r-.1),z+5.6,O(r+2.6),z+12.4); u=z+12.4; body('deck',at(O(r+2.9),u-.1),at(O(r+4.5),u+1),top=False); ring('deck',O(r+4.5),u+1,O(r+4.5),u+2.35); cap('deck',O(r+4.5),u+2.35); team(O(r+4.75),u+1.85,u+3.15); team(O(r+4.2),u+1.85,u+3.15) if 0 else None
sh(at(O(r),z),at(O(r),z+5)); sh(at(O(r-.5),z+5.7),at(O(r+2),z+12.4)); sh(at(O(r+2.6),u),at(O(r+4.2),u+1.1),at(O(r+4.2),u+2.1)); q=[O(r+0),O(r+2.75)]; [shine('win',[(*q[0][k],z+5.8),(*q[0][(k+1)%8],z+5.8),(*q[1][(k+1)%8],z+12.2),(*q[1][k],z+12.2)]) for k in range(8)]
t=u+3.2; ca,sa=math.cos(.3),math.sin(.3); rf=lambda X,Y,Z:(x+X*ca-(Y+Z*.2)*sa,y+X*sa+(Y+Z*.2)*ca,t+6.1+Z); q=lambda Z:[rf(X,Y,Z) for X,Y in ((-8.6,-1.5),(8.6,-1.5),(8.6,.85),(-8.6,.85))]; body('radar',q(-.1),q(9.55),bot=True); q=lambda Z:[rf(X,Y,Z) for X,Y in ((-8.2,-1.1),(8.2,-1.1),(8.2,.45),(-8.2,.45))]; sh(q(.4),q(9.1)); body('radar',oc(x,y,2.9,6,t-.9),oc(x,y,2.3,6,t+6),top=False); DEAD or [pole('whips',(x+k*(r+2),y+e,u+2.3),(x+k*(r+2),y+e,u+2.3+h),.26,.1,3) for k,e,h in ((1,3,17),(-1,-3,13),(-.9,4,20))]; redl(x,y,t+17); NB=[len(q) for q in (SH,TEAM,CUTS)]
def lean(names,at__,axis,deg,N0,N1):
    """tilts pieces with their shadows, team colours and see-through pictures"""
    tilt(names,at__,axis,deg); M_=Matrix.Translation(at__)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-V(at__))
    for i in range(N0[0],N1[0]): SH[i]=tuple([M_@V(p) for p in r_] for r_ in SH[i])
    for i in range(N0[1],N1[1]): TEAM[i]=[tuple(M_@V(p)) for p in TEAM[i]]
    for i in range(N0[2],N1[2]): CUTS[i]=(CUTS[i][0],[tuple(M_@V(p)) for p in CUTS[i][1]])
if DEAD: lean(['dish'],DC,V((1,0,0)),34,ND0,ND1); lean(['deck','cab','radar'],(x-8,y-4,z+1),V((.4,-.9,0)),-11,NA,NB)
# --- the long row with the three-roofed hall
with at_(-76,42):
    L=198; R=rect(-3,L+3,-1,48)
    for e,z0,z1 in ((.8,.9,13),(.15,13,22.9)): a,b=grow(R,e),grow(R,e); poly('row',[[(*a[i],z0),(*a[(i+1)%4],z0),(*b[(i+1)%4],z1),(*b[i],z1)] for i in (1,2,3)],(99,23,10))
    ring('row',grow(R,.8),13,grow(R,.1),13,skip=(0,)); quad('row',(-3.2,-2.4,15.1),(L+3.2,-2.4,15.1),(L+3.2,-2.4,22.9),(-3.2,-2.4,22.9),cen=(99,20,18)); [quad('row',(a,-1.5,.9),(b,-1.5,.9),(b,-1.5,15.3),(a,-1.5,15.3),cen=(99,20,8)) for a,b in ((-3.8,-1.5),(L+1.5,L+3.8))]
    for j in range(7): x=min(max(33*j,.6),L-.6); body('row',at(rect(x-3.1,x+3.1,-5.5,1.5),.9),at(rect(x-2.6,x+2.6,-5,1.5),17.3),skip=(2,)); solid(rect(33*j-2.2,33*j+2.2,-4.4,41.8),1,15.2); lantern(33*j,-6.6,21.2,1.5)
    for j in range(6): x0,x1=33*j+2.5,33*j+30.5; quad('bays',(x0,-3.2,1.12),(x1,-3.2,1.12),(x1,42,1.12),(x0,42,1.12)); poly('bays',[[(x0,42,1.1),(x1,42,1.1),(x1,42,18.8),(x0,42,18.8)],[(x0,-1,1.1),(x0,42,1.1),(x0,42,18.8),(x0,-1,18.8)],[(x1,-1,1.1),(x1,42,1.1),(x1,42,18.8),(x1,-1,18.8)]],((x0+x1)/2,20,9),inside=True); point('spot',(x0+x1)/2,18,1.3,14)
    solid(rect(-2.6,L+2.6,-1.6,47.6),18.6,22.5); solid(rect(-2.6,L+2.6,42.4,47.6),1,18.7); hi=rect(1,L-1,3.4,45); roof('eave',rect(-7,L+7,-7,52),22.8,hi,27.4,1.3); ring('eave',grow(hi,.1),27.1,grow(hi,.1),28.75); ring('eave',grow(hi,.1),28.75,grow(hi,-.9),28.05); cap('eave',grow(hi,-.9),28.05)
    for j in range(1,6): x=33*j; body('lamps',[(x-3.4,2.0,28.3),(x+3.4,2.0,28.3),(x+3.4,4.2,28.3),(x-3.4,4.2,28.3)],[(x-3.4,2.8,31.6),(x+3.4,2.8,31.6),(x+3.4,4.2,31.6),(x-3.4,4.2,31.6)],tag='lampface')
    z2=tier('tier',rect(3,195,6,44),28,rect(8,190,11,41)); cx=103; t=tier('hall',rect(cx-40,cx+40,11.5,41),z2,rect(cx-35,cx+35,16,37.5),11,3.8,3); t=tier('hall',rect(cx-34,cx+34,16.6,37),t,rect(cx-29,cx+29,21,33.6),9.6,3.8,3)
    NC=[len(q) for q in (SH,TEAM,CUTS)]; r=rect(cx-27,cx+27,20.4,34.6); m=27.5; w=14.85; tier('top',r,t,rect(cx-w,cx+w,m-.1,m+.1),8.6,9.5,4.4,top=False); z=t+8.6+1.2+9.5; q=rect(cx-w-1,cx+w+1,m-1.25,m+1.25); team(q,z-.5,z+1.6); TEAM.extend([[(cx-w-1,m-1.25,z+1.6),(cx+w+1,m-1.25,z+1.6),(cx+w+1,m,z+2.5),(cx-w-1,m,z+2.5)],[(cx+w+1,m+1.25,z+1.6),(cx-w-1,m+1.25,z+1.6),(cx-w-1,m,z+2.5),(cx+w+1,m,z+2.5)]])
    for k in (1,-1): H=[(cx+k*(w+a),b+z) for a,b in ((0,0),(3.6,.6),(4.6,4.6),(2,3.2),(0,2))]; poly('top',[[(a,m+e,b) for a,b in H] for e in (-.9,.9)],(cx+k*w,m,z+2)); poly('top',[[(a[0],m-.9,a[1]),(a[0],m+.9,a[1]),(b[0],m+.9,b[1]),(b[0],m-.9,b[1])] for a,b in zip(H[1:],H[2:]+H[:1])],(cx+k*(w+1.5),m,z+1.5))
    ND=[len(q) for q in (SH,TEAM,CUTS)]; zc=t+5.4; n_=V((0,-1,.05)).normalized(); R_=lambda q,d:[tuple(V((cx,19,zc))+n_*d+V((q*math.cos(PI*(i+.5)/5),0,0))+V((0,.05,1))*q*math.sin(PI*(i+.5)/5)) for i in range(10)]; body('emb',R_(5.25,-.3),R_(5.1,.72)); R_=lambda q,d:[(99-q*math.cos(PI*(i+.5)/5),49+d,13+q*math.sin(PI*(i+.5)/5)) for i in range(10)]; body('emb',R_(4.8,-.5),R_(4.7,.72)); cube('sign',cx-19.25,cx+19.25,12.35,13.6,z2+2.55,z2+8.25,bot=True,skip=(2,))
    for x in (cx-27,cx+27): cloth(x,11.8,z2+1.6,z2+9.4,4.6)
    for x in (30,cx-16,cx+16,174): cloth(x,5.6,29.4,36.6,4.4)
    for x in (16.5,66,132,181.5): cloth(x,49.3,6,19,4.8,1)
    o=octa(30,26,17); body('pad',at(grow(o,.05),z2-.3),at(grow(o,.05),z2+1.37),shadow=True); shine('spot',[(11,7,z2+1.6),(49,7,z2+1.6),(49,45,z2+1.6),(11,45,z2+1.6)]); [point('grn',*p,z2+1.9,1.5) for p in octa(30,26,16.5)]
    bast('fort',rect(158,190,10,41),z2-.6,z2+17,2.2,3.8); team(grow(rect(158,190,10,41),-1.15),z2+13.3,z2+14.9); z=z2+17.5; body('ball',oc(174,25.5,10.15,12,z),oc(174,25.5,10.15,12,z+2.5),top=False,smooth=True); body('ball',oc(174,25.5,11.8,12,z+2.4),oc(174,25.5,13.05,12,z+6.1),top=False,smooth=True)
c=(98,67.5,z2+17.5+14*.78); RA=14.1; N_=14; K_=5; rg=lambda j,r:[V((c[0]+r*math.cos(t)*math.cos(2*PI*i/N_),c[1]+r*math.cos(t)*math.sin(2*PI*i/N_),c[2]+r*math.sin(t))) for t in (-.357+(PI/2+.357)*j/K_,) for i in range(N_)]
if not DEAD: L_=[rg(j,RA) for j in range(K_+1)]; poly('ball',[[L_[j][i],L_[j][(i+1)%N_],L_[j+1][(i+1)%N_],L_[j+1][i]] if j<K_-1 else [L_[j][i],L_[j][(i+1)%N_],V((c[0],c[1],c[2]+RA))] for j in range(K_) for i in range(N_)],c,smooth=True); SH.append(tuple(rg(j,RA*.94) for j in (0,2,4)))
else: F=[p for p,there,_ in shell(14) if there]; poly('ball',[[V(c)+a for a in p] for p in F],c,smooth=True); poly('ball_in',[[V(c)+a*.95 for a in p] for p in F],c,inside=True,smooth=True); cap('ball',oc(98,67.5,12.9,12,0),z2+23.4)
redl(c[0],c[1],c[2]+15.5)
if DEAD: lean(['top'],(-76+103-22,69,t+2),V((.45,.9,0)),9,NC,ND)
[cube('ac',x-2.35,x+2.35,y-2.15,y+2.15,43.4,46.9) for x,y in AC]; [pole('whips',(-76+x,81,z2),(-76+x,81,z2+q),.26,.1,3) for x,q in ((146,20),(61,16))]
# --- things on the ground
for x_,y_,(a_,b_),h in ((123,29,(72,-24),46),(-66,-87,(-18,-44),42)):
    lamp(x_,y_,G,h,(a_-x_,b_-y_),5); d=V((a_-x_,b_-y_,0)).normalized(); s_=V((-d.y,d.x,0)); m=V((x_,y_,G+h+3)); body('lamps',[m-s_*5.2+d*.3+V((0,0,-.6)),m+s_*5.2+d*.3+V((0,0,-.6)),m+s_*5.2+d*1.5+V((0,0,-1.1)),m-s_*5.2+d*1.5+V((0,0,-1.1))],[m-s_*5.2+d*.5+V((0,0,.6)),m+s_*5.2+d*.5+V((0,0,.6)),m+s_*5.2+d*1.7+V((0,0,.1)),m-s_*5.2+d*1.7+V((0,0,.1))],bot=True,tag='lampface'); redl(x_,y_,G+h+6)
if not DEAD: pole('whips',(-82,-19,G),(-82,-19,G+42),.4,.22,4); fl=[(-82,-19),(-78,-18.2),(-74,-19.7),(-70,-19)]; TEAM.extend([q0[i] for i in k] for (a,b),(a2,b2) in zip(fl,fl[1:]) for q0 in [[(a,b,35.6),(a2,b2,35.2),(a2,b2,42.2),(a,b,42.6)]] for k in ((0,1,2,3),(1,0,3,2)))
with at_(122,13,PI/2): cube('stuff',-9.3,8.7,-2.3,2.3,2,8.1,shadow=True)
with at_(22,24,.9): cube('stuff',-3.5,3.5,-2.1,2.1,.9,3.8); cube('stuff',-1.1,1.1,-1.7,1.7,3.7,5.9)
cube('stuff',53.5,58.5,25.9,36.4,.9,3.9); cube('door',-13.95,13.95,-400.6,-398.6,1.0,15.2)
# --- night
for x_,y_,r in (*[(-59.5+33*k,18,23) for k in range(6)],(-76,-70,22),(-76,-39,22),(20,-54,34),(85,-54,34),(-45,-98,12)): shine('spot',[(x_-r,y_-r,1.3),(x_+r,y_-r,1.3),(x_+r,y_+r,1.3),(x_-r,y_+r,1.3)] if y_>-95 else [(x_-r,y_-r,-5.5),(x_+r,y_-r,-5.5),(x_+r,y_+r,-5.5),(x_-r,y_+r,-5.5)])
[point({'grn':'grn','cyan':'blu','redl':'red'}[m],x,y,1.5,2.0) for x,y,m in DOTS]; [point('blu',-28+155*(k+.5)/11,y_+s*14.1,1.5,1.8) for k in range(11) for s in (1,-1) for y_ in (-70,-39)]
# --- damage on the detailed model
def holes(at__,L):
    with A.place(P,*at__): [hole(*q) for q in L]
RW=(-76,42); MT=(-101,-87,PI/2); tw=lambda r,z,h:walls(grow(r,-2.8),z,grow(r,-2.8),z+h); T0,T1,T2=tw(rect(3,195,6,44),28,10.4),tw(rect(63,143,11.5,41),43.5,11),tw(rect(69,137,16.6,37),60,9.6); FR=((-3,-2.3,15.2),(201,-2.3,15.2),(201,-2.3,21),(-3,-2.3,21)); BK=((201,48,1),(-3,48,1),(-3,48,12),(201,48,12)); TN=((-4,-4,1),(71,-4,1),(71,-2,25),(-4,-2,25)); FT=walls(rect(158,190,10,41),43,rect(158,190,10,41,2.2),60.5); PG=walls(octa(-110,40,17.2),30,octa(-110,40,15),50)
if DMG: holes(RW,[('tier',T0[0],.17,.5,3.4),('tier',T0[0],.80,.45,3),('hall',T1[0],.25,.5,3.4),('tier',T0[2],.4,.5,3.4),('row',BK,.35,.5,3.6),('row',FR,.58,.5,2.2),('fort',FT[0],.6,.45,3.4)]); holes(MT,[('tun',TN,.47,.45,3.2)]); [hole('pag',PG[k],.5,.55,3.2) for k in (0,2)]
if DEAD: holes(RW,[('tier',T0[0],.36,.5,3.6),('tier',T0[0],.62,.5,3.6),('hall',T1[0],.68,.5,4),('hall',T2[0],.35,.5,3.6),('tier',T0[2],.7,.5,3.6),('tier',T0[1],.5,.5,3.6),('row',BK,.72,.5,4),('row',FR,.25,.5,2.4),('fort',FT[1],.5,.5,4),('fort',FT[0],.25,.7,3)]); holes(MT,[('tun',TN,.95,.6,3),('tun',TN,.03,.7,2.4)]); [hole('pag',PG[k],.4,.6,3.4) for k in (1,7)]
if DEAD:
    q=random.Random(21); P.g='rubble'
    for x_,y_,k in ((-43,34,5),(23,35,4),(89,36,5),(-92,-52,4),(-83,30,5),(-45,-84,3),(60,-84,3)):
        for _ in range(k): X,Y,r_=x_+q.uniform(-3.5,3.5),y_+q.uniform(-4,3),q.uniform(1,2.6); C_=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; D=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in C_]; body('rubble',C_,D); P.loft([C_,D],mat=q.choice(('conc2','stone','tile')),bevel=.1)
# --- pictures with holes, 1024 x 1024
def xr_(K,w,h,n,mat='wood'): [beam(K,(-w/2,0,q),(w/2,0,q),.24,mat,6) for q in (.35,h)]; [beam(K,(-w/2+w*i/n,0,0),(-w/2+w*i/n,0,h+.2),.27,mat,6) for i in range(n+1)]; [beam(K,(-w/2+w*i/n,0,a),(-w/2+w*(i+1)/n,0,b),.17,mat,6) for i in range(n) for a,b in ((.35,h),(h,.35))]
def gal_(K,w,h,n,r_=2.5): [cyl(K,-w/2+w*i/n,0,0,.55,h,'red',seg=12) for i in range(n+1)]; [cyl(K,-w/2+w*i/n,0,0,.8,.6,'lime2',seg=12) for i in range(n+1)]; bx(K,-w/2,w/2,-.4,.4,h-1.2,h-.1,'wood',.05); xr_(K,w,r_,2*n)
def mer_(K): bx(K,-1,72,-.3,.3,0,1.2,'stone3',0); [(bx(K,x+.9,x+5.0,-.5,.5,1.1,3.8,('stone','stone3')[i%2],.1),bx(K,x+.75,x+5.15,-.65,.65,3.75,4.35,'lime2',.05)) for i in range(12) for x in (5.945*i,)]
def par_(K): [(bx(K,x+.74,x+2.96,-.5,.5,-.2,1.6,('stone','stone3')[i%2],.1),bx(K,x+.59,x+3.11,-.65,.65,1.6,1.95,'lime2',.05)) for i in range(12) for x in (3.7*i,)]
def pinet(K): pine0(K,0,0,0,9,5); K.hi.transform(Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))))
T_=LK.tiler((1024,1024),dict(gal=((0,0,1020,308),(-17,0,17,10.4),0,lambda K:gal_(K,34,10.4,4)),mer=((0,314,1020,64),(0,0,71.34,4.35),0,mer_),par=((0,384,1020,46),(0,0,44.4,1.95),0,par_),pgal=((0,436,360,250),(-5.7,0,5.7,8),0,lambda K:gal_(K,11.3,8,3,2.3)),star=((370,436,128,128),(-1.5,0,1.5,3),0,lambda K:star(K,(0,0,1.45),(0,-1,0),(0,0,1),1.5,'gold',.05)),
  pine=((510,436,330,330),(-6.5,-1.5,6.5,11.5),0,lambda K:pine0(K,0,0,0,9,5)),pinet=((510,690,330,330),(-6.5,-6.5,6.5,6.5),0,pinet)),P_)
for u,v,h in ((52,24,9),(62,20,7),(76,16,8),(84,24,10),(96,22,8),(152,22,9),(164,24,8),(58,29,8),(103,-7,7)):
    X,Y=wx(u,v); z=top(u,v)-1.2; k=h/9
    for a in (.4,.4+PI/2): d=V((math.cos(a),math.sin(a)))*6.5*k; both('pine',[(X-d.x,Y-d.y,z-1.5*k),(X+d.x,Y+d.y,z-1.5*k),(X+d.x,Y+d.y,z+11.5*k),(X-d.x,Y-d.y,z+11.5*k)])
    CUT_('pinet',[(X+a*6.5*k,Y+b*6.5*k,z+7.2*k) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))])
def tiles(S,ml,snow):
    R=T_(S,ml,snow); D=dict(zip(R['tilek'],R['tileu']))
    for k,n in VAR: u0,v0,u1,v1=D[k]; D[f'{k}{n}']=(u0,v0,u0+(u1-u0)*n/NT[k][0],v1)
    R['tilek'],R['tileu']=np.array([*D]),np.array([*D.values()],'f4'); return R
def volume(s):
    """more than 0: the faces of a shadow body look to the outside"""
    p=[V(q) for r_ in s for q in r_]; c=p[0]; m_=len(s[0]); n_=len(s); T=[t for a in range(n_-1) for b in range(m_) for t in ((a*m_+b,a*m_+(b+1)%m_,(a+1)*m_+(b+1)%m_),(a*m_+b,(a+1)*m_+(b+1)%m_,(a+1)*m_+b))]+[(0,i+1,i) for i in range(1,m_-1)]+[((n_-1)*m_,(n_-1)*m_+i,(n_-1)*m_+i+1) for i in range(1,m_-1)]; return sum((p[i]-c).dot((p[j]-c).cross(p[k]-c)) for i,j,k in T)
SH[:]=[s if volume(s)>0 else tuple(r_[::-1] for r_ in s) for s in SH]
_look=LK.look
def look_():
    ms=_look(); A.asphalt(ms,(-70,-39))
    for n,c_ in dict(redl=(.75,.045,.02),cyan=(.05,.26,.85),grn=(.04,.55,.14),winlit=(.42,.19,.055),lit=(.42,.19,.055),spark=(.25,.45,.8),lantern=(.32,.03,.018)).items():
        if n in ms: N=ms[n].node_tree; q=N.nodes.new('ShaderNodeRGB'); q.outputs[0].default_value=(*c_,1); N.links.new(q.outputs[0],next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'])
    return ms
CLEAR.append((-90,140,-90,-11)); LK.look=look_; CAMS={**A.cams((-2,-4),1.19,30),'back':A.cams((0,10),1.24,18)['back'],'top':((0,0,20),(0,-60,480),50),'door':((0,-400,8),(20,-450,26),40),'mount':((-108,0,30),(-10,-130,120),45),'row':((30,62,40),(70,-120,130),42),'corner':((-98,-88,6),(-60,-150,60),30),'bays':((-43,48,8),(0,-45,40),38),'tunnel':((-105,-54,8),(-55,-85,30),48),'left':((-10,0,25),(-330,-120,190),45)}
if __name__=='__main__':
    print('cuts',len(CUTS),'team',len(TEAM),'glow',len(GLOW),flush=True); LK.run(CAMS[os.environ.get('VIEW','hero')],pair=dict(eave='row',cab='deck',ball_in='ball'),dens=dict(slab=.95,terr=.55,bays=.45,bayt=.45,rubble=.5,sign=1.5,emb=1.3,cliff=.8,gw=.8),cage=dict(terr=1.3,slab=1.4,cliff=3.0,stairs=1.2,stuff=1.6,bays=.4,bayt=.4,parap=1.0,ball=.6,ball_in=.3,emb=.9,door=1,pai=.8,dish=1.2,ac=.6),tiles=tiles)
