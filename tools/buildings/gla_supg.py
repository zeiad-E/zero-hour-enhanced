"""The game's version of the GLA supply stash (gla_supply.py): a light model with all the detail painted into one picture, at the original's size.
blender -b --factory-startup --python gla_supg.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py; gla_exportsup.py makes the game's files"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gla_light import *; import gla_light as T, gla_barracks as B, gla_arms as A, gla_supply as S; from contextlib import contextmanager
U=B.U; CUTS=L.CUTS; D0={}; none=lambda *a,**k:None; V_=lambda R:[V(p) for p in R]
@contextmanager
def moved(P,m):
    """what is built in here is moved by the matrix m afterwards, the light shapes as well"""
    parts,lo=P.parts,dict(LO); P.parts={}; LO.clear(); k=[len(l) for l in (SH,TEAM,GLOW,CUTS,FLAGS)]; yield
    f=lambda p:m@V(p)
    for g,p in P.parts.items():
        for v in p.hi.verts: v.co=f(v.co)
        if g in parts: me=bpy.data.meshes.new('t'); p.hi.to_mesh(me); parts[g].hi.from_mesh(me); bpy.data.meshes.remove(me)
        else: parts[g]=p
    for g,p in LO.items():
        o=lo.setdefault(g,Part())
        for a in p.lo.faces:
            t=p.tags[a[p.lay]]; t in o.tags or o.tags.append(t); n=o.lo.faces.new([o.lo.verts.new(f(v.co)) for v in a.verts]); n.smooth=a.smooth; n[o.lay]=o.tags.index(t)
    P.parts=parts; LO.clear(); LO.update(lo); SH[k[0]:]=[tuple([f(p) for p in r] for r in a) for a in SH[k[0]:]]; TEAM[k[1]:]=[[f(p) for p in a] for a in TEAM[k[1]:]]; GLOW[k[2]:]=[(n,[tuple(f(p)) for p in a]) for n,a in GLOW[k[2]:]]; CUTS[k[3]:]=[(n,[tuple(f(p)) for p in a]) for n,a in CUTS[k[3]:]]; FLAGS[k[4]:]=[tuple(f(p)) for p in FLAGS[k[4]:]]
def put(P,x,y,ang=0,z=0,s=1): return moved(P,Matrix.Translation((x,y,z))@Matrix.Rotation(ang,4,'Z')@Matrix.Scale(s,4))
B.put=A.put=put
def sh(*R):
    """a closed body that only throws the shadow; its rings may run either way"""
    R=[V_(r) for r in R]; m=len(R[0]); c=sum(R[0]+R[-1],V((0,0,0)))/(2*m); e=sum(((R[0][i]-R[0][0]).cross(R[0][(i+1)%m]-R[0][0]) for i in range(m)),V((0,0,0))); SH.append(tuple(R) if e.dot(R[1][0]-R[0][0])>0 else tuple(r[::-1] for r in R))
box=lambda x0,x1,y0,y1,z0,z1:sh(at(rect(x0,x1,y0,y1),z0),at(rect(x0,x1,y0,y1),z1))
# --- light twins of this building's own things
def merlons(P,a,b,z,n,h=3.0,w=2.6,t=1.7,mat='mud'):
    """a row of teeth, as in gla_light.py, for teeth of any height"""
    a,b=V(a),V(b); m=math.ceil(n/8); d=(b-a).normalized(); s=V((-d.y,d.x,0)); k=h/3.0
    for i in range(m):
        p,q=(V((*a.lerp(b,(i+j)/m)[:2],z-.5*k)) for j in (0,1)); u=V((0,0,4.7*k))
        for e in (-1,1): g,f=s*e*t/2,s*e*(t/2-.55)+u; cut(f'teeth{"d" if DMG else ""}{min(8,max(1,round(n/m)))}',[p+g,q+g,q+f,p+f])
def iron_roof_(P,x,y,r,z,h,seed=0):
    if DMG==2 and seed==8: return False
    q=at(rect(x-r*1.05,x+r*1.05,y-r*1.05,y+r*1.05),z+.1); c=(x,y,z-9); poly(P.g,[[q[i],q[(i+1)%4],(x,y,z+h+.4)] for i in range(4)],c); sh(at(rect(x-r*.95,x+r*.95,y-r*.95,y+r*.95),z+.15),at(rect(x-.5,x+.5,y-.5,y+.5),z+h-.2))
def bars_(P,w=5,d=4.4,n=4,z=.0): cube(P.g,-w/2-.05,w/2+.05,-d/2-.05,d/2+.05,z-.7*(z==0),z+n*.8+.05); z or box(-w/2+.1,w/2-.1,-d/2+.1,d/2-.1,-.6,n*.8-.1)
def cargo_(P,x,y,z,ang,mat,L=24): solid(P.g,turned(x,y,L+.2,9.2,ang),z-.05,z+9.3); sh(at(turned(x,y,L-.3,8.7,ang),z+.1),at(turned(x,y,L-.3,8.7,ang),z+9))
def plates_(P,x,y,n=5,w=8,d=5.4,ang=0,z=G): solid(P.g,turned(x,y,w+.4,d+.3,ang),z,z+.55+.6*n)
def table_(P,w=11,d=4,h=3.4,load='rifle',cover='tan'): cube(P.g,-w/2,w/2,-d/2,d/2,0,h)
old=S.dome; r_=lambda r:lambda u:max(r*math.cos(math.asin(min(u,1)))**.82,.3) if u<1 else .3
def dome_hi(P,c,r,h,n,mat,bulge,sub): old(P,c,r,h,'gold',64,16,.2); return r_(r+.12)
melon=domed(dome_hi,D0,14,(0,.25,.52,.76,.92,1.0),-1.1)
def dome(P,c,r,h,*a): g=P.g; P.g='dome'; stack.append(()); melon(P,c,r,h); stack.pop(); P.g=g
def jib(P,x,y,X0,X1,z,hook,drop):
    """crane: the lattices and rods are see-through pictures. Destroyed: the post has broken, the beam lies across the container"""
    dead=DMG==2; zt=17 if dead else z; P.g='yard'; bx(P,x-3,x+3,y-3,y+3,G-.3,G+1.6,'block',.25); cube('yard',x-3.05,x+3.05,y-3.05,y+3.05,G,G+1.65); w=lambda h:2.05-.4*(h-G-1.5)/(z-G-1.5); a,b=w(G+1.5),w(zt); lo,hi=at(rect(x-a,x+a,y-a,y+a),G+1.5),at(rect(x-b,x+b,y-b,y+b),zt)
    [cut('post',[lo[i],lo[(i+1)%4],hi[(i+1)%4],hi[i]]) for i in range(4)]; [sh(at(rect(x+i*(a-.4)-.25,x+i*(a-.4)+.25,y-i*(a-.4)-.25,y-i*(a-.4)+.25),G+1),at(rect(x+i*(b-.4)-.25,x+i*(b-.4)+.25,y-i*(b-.4)-.25,y-i*(b-.4)+.25),zt)) for i in (1,-1)]
    P.g='jib'; X0=X0+5*dead; m=Matrix.Translation((x,y,zt))@Matrix.Rotation(-.40,4,'Y')@Matrix.Rotation(.10,4,'Z')@Matrix.Translation((-x,-y,-z)) if dead else Matrix.Identity(4)
    with moved(P,m):
        cyl(P,x,y,z-1.2,2.3,1.3,'rust',seg=24); [bx(P,X0,X1,y-1.1,y+1.1,a,b,'crane',.06) for a,b in ((z,z+.45),(z+2.6,z+3.05))]; bx(P,X0+.1,X1-.1,y-.35,y+.35,z+.3,z+2.8,'crane',0); n=round((X1-X0)/4); [bx(P,X0+(X1-X0)*i/n-.15,X0+(X1-X0)*i/n+.15,y-.95,y+.95,z+.4,z+2.7,'crane',0) for i in range(n+1)]
        bx(P,X1-5.5,X1-.6,y-2,y+2,z-2.2,z+1.2,'block',.2); bx(P,x+3,x+6.6,y-1.4,y+1.4,z+3,z+5,'green',.12); P.lathe((x+4.8,y-2,z+4.2),(0,1,0),[(0,1.3),(.3,1.3),(.3,.9),(3.7,.9),(3.7,1.3),(4,1.3)],18,mat='rust')
        body('jib',oc(x,y,2.35,6,z-1.25),oc(x,y,2.35,6,z),top=False); cube('jib',X0-.05,X1+.05,y-1.15,y+1.15,z-.05,z+3.1,bot=True); cube('jib',X1-5.55,X1-.55,y-2.05,y+2.05,z-2.25,z+1.25,bot=True); cube('jib',x+2.95,x+6.65,y-1.8,y+1.8,z+3,z+5.3); box(X0+.2,X1-.2,y-.9,y+.9,z+.2,z+2.8); box(X1-5.3,X1-.8,y-1.8,y+1.8,z-2,z+1)
        cross('jtop',(x,y,z+3),3.4,6.7,0)
        if not dead: cut('rods',[(X0,y,z+3),(X1,y,z+3),(X1,y,z+9.64),(X0,y,z+9.64)])
    if not dead:
        bx(P,hook-1.6,hook+1.6,y-1.4,y+1.4,z-.8,z-.1,'dsteel',.08); A.chain(P,(hook,y,z-.6),drop); cube('jib',hook-1.65,hook+1.65,y-1.45,y+1.45,z-.85,z,top=False); stick('jib',(hook,y,drop+4),(hook,y,z-.6),.4,'pole'); L.pole('jib',(hook,y,drop+3.3),(hook,y,drop+5.1),.95,None,4,''); P.g='hook'; [stick('hook',(hook+i*3.3,y+j*3.0,19),(hook+i*.3,y+j*.3,drop+3.6),.2,'pole') for i in (1,-1) for j in (1,-1)]; sh(at(turned(hook,y,7,6.2,.12),13.8),at(turned(hook,y,7,6.2,.12),18.7))
def prism(P,lo,z0,hi,z1,mat,b=.15,old=A.prism):
    k=len(TEAM); old(P,lo,z0,hi,z1,mat,b); c=sum((V(p) for q in TEAM[k:] for p in q),V((0,0,0)))/max(4*len(TEAM[k:]),1); TEAM[k:]=[[V(p)-V((math.copysign(.38,p[0]-c.x),math.copysign(.38,p[1]-c.y),0)) for p in q] for q in TEAM[k:]]          # the bands of the gate posts lie close to the post
A.prism=prism
def tyres(P,x,y,z,n,seed=0,old=S.tyres): g=P.g; stack.append(()); DRAW.append(1); old(P,x,y,z,n,seed); DRAW.pop(); stack.pop(); body(g,oc(x,y,2.4,9,z-.05),oc(x,y,2.4,9,z+1.15*n+.05))
S.tyres=tyres; S.M.update(gold=('metal',(212,154,64),(178,122,46),.4,.35)); T.MODS[:]=[S]
for n,f in (('iron_roof',iron_roof_),('bars',bars_),('cargo',cargo_),('plates',plates_)): twin(n,f)
T.MODS[:]=[U]; twin('table',table_); S.merlons=merlons; S.dome=dome; S.jib=jib; S.cable=S.worklamp=none; S.beam=H.beam; S.P_=lambda:P
def crate0(*a): DRAW.append(1); S.crate(*a); DRAW.pop()                            # only painted
S.crate0=crate0
# --- build, piece by piece
src=inspect.getsource(S.stash)
def sub(a,b): global src; assert src.count(a)==1,(a,src.count(a)); src=src.replace(a,b)
for a,g in (('# ---- wall round','walls'),('# ---- gate posts','posts'),('# ---- the two watch','tow'),('# ---- main house','hall'),('# ---- smuggled','cargo'),('# ---- crates in the yard','crates'),('# ---- orange cloths','shop'),('# ---- small things','yard')): sub('    '+a,f"    P.g='{g}'\n    {a}")
for a,g in (('archwall(P,0','portal'),('C=(0,23); o=','drum'),('[shutter(P,(20,y,8)','hall'),('crate(P,-14.6','roof'),('cargo(P,19.5','cargo2'),('for x,y,an in ((30','gold'),('tarp(P,[(20.6','shed')): sub(a,f"P.g='{g}'\n    {a}" if a[:3]=='for' else f"P.g='{g}'; {a}")
sub('[beam(P,(x,11,18.6),(x,7.8,18.6),.4,\'wood\') for x in (-17.5,-14,14,17.5)]','0'); sub('[crate(P,17.7','[crate0(P,17.7'); sub("at(P,31.5,-31.6,0,G,U.table","bx(P,27.8,35.2,-33.2,-30,G,G+2.8,'woodd'); at(P,31.5,-31.6,0,G,U.table")
i=src.index('crate(P,10,-15,13.6'); j=src.index('\n',i); src=src[:i]+('0' if DMG==2 else src[i:j])+src[j:]
# the walls end at the towers and meet in the corner instead of running into each other: what is buried would be black in the picture
for a,b in (('(-41,39.5),(41,39.5),13','(-29.6,39.5),(29.6,39.5),13'),('(-41,-40),(-41,39),13','(-41,-38.1),(-41,29),13'),('(-40,-39.6),(-20,-39.6)','(-42.8,-39.6),(-20,-39.6)'),('(41,39),(41,4)','(41,29),(41,4)'),('gdish(P,(15,15.6,z+4.2)','gdish(P,(13.2,15.0,z+6.0)'),('cyl(P,15,16.1,z,.3,3.4','cyl(P,13.2,15.5,z,.3,5.2')): sub(a,b)
if DMG==2: sub('awall(P,(41,29),(41,4),10.5,3.4)','awall(P,(41,29),(41,21),10.5,3.4); awall(P,(41,10),(41,4),5,3.4)'); sub('merlons(P,(41,8,0),(41,27,0),G+10,4','merlons(P,(41,21.5,0),(41,27,0),G+10,1')
with moved(P,Matrix.Scale(S.SIZE,4)):
    P.g='slab'; exec(compile(src,'stash','exec'),S.__dict__); S.stash(); z=22.1
    # portal: front with the pointed opening, its edge, the doors
    A_=K.archpts(6.6,G,10.4,17.4,4); y0,y1,zt=5.3,7.5,22.6; c=(0,20,12); poly('portal',[[(a,y0,b),(d,y0,e),(d,y0,zt),(a,y0,zt)] for (a,b),(d,e) in zip(A_[1:-2],A_[2:-1]) if d-a>.001]+[[(k*6.6,y0,G),(k*9.3,y0,G),(k*9.3,y0,zt),(k*6.6,y0,zt)] for k in (1,-1)],c)
    poly('portal',[[(a,y0,b),(d,y0,e),(d,y1,e),(a,y1,b)] for (a,b),(d,e) in zip(A_,A_[1:])],(0,6.4,9),inside=True); poly('portal',[[(-6.6,y1,G),(6.6,y1,G),(6.6,y1,10.4),(-6.6,y1,10.4)],[(a,y1,b) for a,b in A_[1:-1]]],c); poly('portal',[at(rect(-11,11,y0,11.4),zt)],DOWN); box(-11.4,11.4,7.9,10.6,G,zt-.3)
    body('drum',oc(0,23,11.35,8,z-.1),oc(0,23,11.35,8,z+3.35)); sh(oc(0,23,10.3,8,z-.1),oc(0,23,10.3,8,z+3.1)); DMG==2 or sh(*D0['sh']); stick('roof',(13.2,15.5,z),(13.2,15.5,z+5.8),.35,'pole')
    for k,a_ in ((1,.5),(-1,.35)):                                          # doors of the container that is being unloaded
        with put(P,19.5+k*4.4,-21.2,-PI/2+k*a_,G): both('cargo2',[(0,0,.6),(4.2,0,.6),(4.2,0,8.6),(0,0,8.6)])
    # damage
    Q=dict(hall=H.slopeq(-20.5,20.5,9,36,G,22,1.2),tl=H.slopeq(-42,-28,27.5,41.5,G,28,1.7),tr=H.slopeq(28,42,27.5,41.5,G,28,1.7),wl=H.slopeq(-42.8,-39.2,-40,39,G,14,.6),wb=H.slopeq(-41,41,37.7,41.3,G,14,.6),wf=H.slopeq(-40,-20,-41.3,-37.9,G,12.5,.6)); nm=dict(hall='hall',tl='tow',tr='tow',wl='walls',wb='walls',wf='walls')
    def hits(N): [hole(nm[n],Q[n][k],u,v,r) for n,k,u,v,r in N]
    if DMG: hits((('hall',1,.5,.62,2.6),('hall',3,.35,.66,2.4),('hall',2,.7,.55,2.6),('tl',0,.5,.30,2.1),('tr',1,.5,.42,2.5),('tr',0,.45,.62,1.9),('tl',3,.5,.5,2.5),('wl',3,.55,.55,2.3),('wf',0,.45,.5,2.3),('wb',2,.5,.5,2.6)))
    if DMG==2: hits((('hall',1,.2,.35,2.3),('hall',3,.8,.5,2.6),('hall',2,.3,.6,2.8),('tl',1,.5,.6,2.3),('tr',0,.55,.28,2.3),('tr',2,.5,.5,2.6),('tl',2,.5,.55,2.5),('wl',3,.2,.5,2.5),('wb',2,.2,.5,2.5))); rubble(((40,15.5,G,5),(13.5,-27,G,2),(-13,4,G,1),(27,30,G,2),(3,20,z+3.3,2)))
    # floor and the trodden edge
    poly('slab',[[(*p,G) for p in rect(*q)] for q in ((-43,43,-42,9.6),(-43,-20,9.6,42),(20,43,9.6,42),(-20,20,34.4,42))],DOWN)
    E_=rect(-43,43,-42,42); O_=[(-40,-46),(40,-46),(46.8,-39),(46.8,39),(40,46),(-40,46),(-46.8,39),(-46.8,-39)]; I_=[E_[i//2] for i in (0,2,2,4,4,6,6,0)]
    poly('slab',[[(*I_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25),(*I_[(i+1)%8],G)] if i%2==0 else [(*I_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25)] for i in range(8)],DOWN,tag='small')
    # night
    for x,y,h,r in ((0,-6,1.2,13),(-3,-36,1.2,11),(30,-31,1.2,10),(31,0,1.2,10)): shine('spot',[(x-r,y-r,h),(x+r,y-r,h),(x+r,y+r,h),(x-r,y+r,h)])
    if DMG<2: [shine('red',[(x-a,-15-b,h),(x+a,-15+b,h),(x+a,-15+b,h+2.2),(x-a,-15-b,h+2.2)]) for x,h in ((31,41.6),(4,35.1)) for a,b in ((1.1,0),(0,1.1))]
    # what the Fortified Structure upgrade adds (only in the GARRISONED models)
    P.g='fort'; [S.bags(P,p,n) for p,n in (([(-37,-43.6,0),(-22.5,-43.6,0)],4),([(18,-43.6,0),(39,-43.6,0)],4),([(44.3,7,0),(44.3,26,0)],4),([(-44.3,-30,0),(-44.3,-8,0)],4))]; [S.hedgehog(P,x,y,.3,3.0,t) for x,y,t in ((45.5,-20,.2),(45.5,-6,1.0),(13.5,-46,.4))]; [S.sheetp(P,(x,y),(x+5,y+.1),6,h,m) for x,y,h,m in ((-38,-41.7,3.5,'scrap'),(28,-41.6,1.6,'scrapb'))]; [cut('wire',[(a[0],a[1],h),(b[0],b[1],h),(b[0],b[1],h+4.6),(a[0],a[1],h+4.6)]) for a,b,h in (((-41,-38),(-41,-7),13.4),((-41,-7),(-41,24),13.4))]
for x,y,zf in FLAGS:                                                        # the flag: a still one in the player's colour
    p=[(x+.25+2.5*i,y+(0,.75,-.4,.4)[i],zf-.3-(0,.1,.4,.8)[i]) for i in range(4)]; [TEAM.append([(*a[:2],a[2]-4.6),(*b[:2],b[2]-4.6),b,a][::s]) for a,b in zip(p,p[1:]) for s in (1,-1)] if DMG<2 else None
P.parts.pop('_drop',None); P.g='slab'
for n_ in ('dome','dome_in'):                                               # the inside of the broken dome: wood and mud, not a black hole
    if DMG and n_ in P.parts:
        for f_ in P.parts[n_].hi.faces:
            if f_.material_index==kit.MATS.index('black'): f_.material_index=kit.MATS.index('woodd' if DMG==1 else 'mudd')
# --- see-through pictures: name -> place (x,y,w,h), frame (x0,z0,x1,z1), what to draw
bar=S.bar; beam=S.beam
def post(Q): h=29.5; [bar(Q,(k*1.65,0,0),(k*1.65,0,h),.42,'mast') for k in (1,-1)]; [(bar(Q,(-1.6*k,-1-k*.3,h*j/8),(1.6*k,-1-k*.3,h*(j+1)/8),.24,'mast') ,bar(Q,(-1.6,-2,h*(j+1)/8-.2),(1.6,-2,h*(j+1)/8-.2),.26,'mast')) for j in range(8) for k in (1,-1)]
def jtop(Q): bar(Q,(-1.4,0,0),(-.5,0,6.6),.3,'crane'); bar(Q,(1.4,0,0),(.5,0,6.6),.3,'crane'); [(bar(Q,(-k*(1.4-.3*j),-1-k*.3,2.2*j),(k*(1.1-.3*j),-1-k*.3,2.2*j+2.2),.17,'crane'),bar(Q,(-1.1+.3*j,-2,2.2*j+2.1),(1.1-.3*j,-2,2.2*j+2.1),.2,'crane')) for j in range(3) for k in (1,-1)]
def rods(Q): [bar(Q,(31,0,6.35),(x,0,.05),.2,'dsteel') for x in (5,15.9,43)]
def wire(Q):
    stack.append(()); [T.REAL and S.beam(Q,(x,0,0),(x,0,4.4),.16,'dsteel',6) for x in (-15,-7.5,0,7.5,15)]; p=lambda i,o:(-15.4+30.8*i/150,0,2.3+2.0*math.sin(i*.62+o)); [S.beam(Q,p(i,o),p(i+1,o),.10,'steel',4) for o in (0,2.1) for i in range(150)]; [S.beam(Q,(-15.4,0,h),(15.4,0,h),.09,'steel',4) for h in (1.0,3.6)]; stack.pop()
T.TILE={**{k:T.TILE[k] for k in ('teeth','teethd')},'hedge':((0,226,224,173),*T.TILE['hedge'][1:]),'post':((228,226,84,590),(-2.1,0,2.1,29.5),post),'jtop':((320,226,150,286),(-1.75,0,1.75,6.673),jtop),'rods':((476,226,544,88),(3.5,0,45,6.713),rods),'wire':((0,850,860,128),(-15.5,0,15.5,4.614),wire)}
old_obj=L.obj
def obj(me,n,*a):
    o=old_obj(me,n,*a)
    if n=='hi_fort': o.visible_shadow=False                            # the upgrade is not always there: no shade from it on the rest
    return o
L.obj=obj
if __name__=='__main__':
    print('flags',FLAGS,'team',len(TEAM),'cut',len(CUTS),'glow',len(GLOW),'triangles',sum(len(p.lo.faces) for p in LO.values())+2*len(TEAM)+2*len(CUTS),flush=True)
    old_look=L.look
    def look():
        ms=old_look()
        for m in ms.values():                                          # the bake wants a colour that comes from a node (the glowing materials of gla_arms.py have a plain one)
            t=m.node_tree; q=next((x for x in t.nodes if x.type=='BSDF_PRINCIPLED'),None); i=q and q.inputs['Base Color']
            if q and not i.links: c=t.nodes.new('ShaderNodeRGB'); c.outputs[0].default_value=i.default_value[:]; t.links.new(c.outputs[0],i)
        return ms
    L.look=look
    bpy.context.scene.render.bake.max_ray_distance=4.0                # past a rounded corner a ray found something far away: dark spots. Now the place stays empty and is filled with the colour next to it
    L.run(tuple(eval(os.environ['CAM'])) if os.environ.get('CAM') else ((0,0,11),(104,-170,150),55),tiles=T.tiles,dens=dict(slab=.75,fort=.5,dome=1.2),cage=dict(hall=2.4,cargo=1.1,cargo2=2.6,cloth=.6,dome=.9,dome_in=.5,slab=2.0,shop=1.2,crates=1.0,gold=1.2))
