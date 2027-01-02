"""The game's version of the GLA arms dealer (design B, the foundry, function b of gla_arms.py): a light model with all the detail painted into one picture.
blender -b --factory-startup --python gla_armg.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py; gla_exportarm.py makes the game's files"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gla_light import *; import gla_light as T, gla_barracks as B, gla_arms as A; from contextlib import contextmanager
C=A.C; none=lambda *a,**k:None; CUTS=L.CUTS; V_=lambda R:[V(p) for p in R]
M.update(char=('mud',(74,60,46),(50,40,31),1,0),tanks=('metal',(178,162,126),(150,134,102),.7,.05),tankb=('metal',(150,126,100),(116,96,76),.6,.2)); kit.MATS[:]=list(M)
@contextmanager
def put(P,x,y,ang=0,z=0,s=1):
    """what is built around the origin and then turned and moved: the light shapes go along (as in gla_barg.py)"""
    parts,lo=P.parts,dict(LO); P.parts={}; LO.clear(); k=[len(l) for l in (SH,TEAM,GLOW,CUTS)]; yield
    c,q=math.cos(ang)*s,math.sin(ang)*s; f=lambda p:V((x+p[0]*c-p[1]*q,y+p[0]*q+p[1]*c,z+p[2]*s))
    for g,p in P.parts.items():
        for v in p.hi.verts: v.co=f(v.co)
        if g in parts: me=bpy.data.meshes.new('t'); p.hi.to_mesh(me); parts[g].hi.from_mesh(me); bpy.data.meshes.remove(me)
        else: parts[g]=p
    for g,p in LO.items():
        o=lo.setdefault(g,Part())
        for a in p.lo.faces:
            t=p.tags[a[p.lay]]; t in o.tags or o.tags.append(t); n=o.lo.faces.new([o.lo.verts.new(f(v.co)) for v in a.verts]); n.smooth=a.smooth; n[o.lay]=o.tags.index(t)
    P.parts=parts; LO.clear(); LO.update(lo); SH[k[0]:]=[tuple([f(p) for p in r] for r in a) for a in SH[k[0]:]]; TEAM[k[1]:]=[[f(p) for p in a] for a in TEAM[k[1]:]]; GLOW[k[2]:]=[(n,[tuple(f(p)) for p in a]) for n,a in GLOW[k[2]:]]; CUTS[k[3]:]=[(n,[tuple(f(p)) for p in a]) for n,a in CUTS[k[3]:]]
B.put=A.put=put
def sh(*R):
    """a closed body that only throws the shadow; its rings may run either way"""
    R=[V_(r) for r in R]; m=len(R[0]); c=sum(R[0]+R[-1],V((0,0,0)))/(2*m); a,b,d=R[0][0]-c,R[0][1]-c,R[1][1]-c; e=sum(((R[0][i]-R[0][0]).cross(R[0][(i+1)%m]-R[0][0]) for i in range(m)),V((0,0,0))); SH.append(tuple(R) if e.dot(R[1][0]-R[0][0])>0 else tuple(r[::-1] for r in R))
up=lambda a,b,z0,z1:[(*a,z0),(*b,z0),(*b,z1),(*a,z1)]
# --- teeth of any length of row; loose things
def merlons(P,a,b,z,n,h=3.0,w=2.6,t=1.7,mat='mud'):
    a,b=V(a),V(b); m=math.ceil(n/8); [T.merlons(P,a.lerp(b,i/m),a.lerp(b,(i+1)/m),z,min(8,max(1,round(n/m)))) for i in range(m)]
A.merlons=merlons; A.light=I_light=none; A.man=A.welder=A.worklamp=A.bags=A.pylon_=none; A.I.light=A.I.rail=none; A.P_=lambda:P
for n in ('bunting','cable'): setattr(A,n,none)
def melon(P,c,r,h,n=16,**k):
    if DMG==2 and c[0]<C: return
    old_melon(P,c,r,h,n,**k); N=10; R=[oc(c[0],c[1],r*q+.1,N,c[2]+h*u) for u,q in ((0,1),(.2,1.04),(.5,.9),(.78,.53))]; poly(P.g,[[a[i],a[(i+1)%N],b[(i+1)%N],b[i]] for a,b in zip(R,R[1:]) for i in range(N)]+[[R[-1][i],R[-1][(i+1)%N],(c[0],c[1],c[2]+h*1.04)] for i in range(N)],c[:2]+(c[2]+h*.3,),smooth=True); stick(P.g,(c[0],c[1],c[2]+h),(c[0],c[1],c[2]+h+4.4),.45,'wood')
old_melon=K.melon; A.melon=melon; A.spire=none
# --- the vaults: rows that have fallen in when the building is nearly destroyed: (vault, row) -> what is left of the arch
HOLES={(1,i):s for i,s in {3:((0,.62),(1.15,PI)),4:((0,.40),(1.62,PI)),5:((0,.28),(1.85,PI)),6:((0,.45),(1.5,PI)),7:((0,.75),(1.1,PI))}.items()}|{(3,i):s for i,s in {2:((0,1.2),(1.9,PI)),3:((0,.8),(2.3,PI)),4:((0,1.1),(2.0,PI))}.items()} if DMG==2 else {}
def vrow(P,Q,seed,i,u,v):
    for a,b in HOLES.get((seed,i),((0,PI),)):
        m=max(3,round((b-a)/PI*24)); P.side(Q(0,a,b,m)+Q(-2,a,b,m)[::-1],u,v+.02,mat='mud',smooth=True); i and P.side(Q(.55,a,b,m)+Q(-.2,a,b,m)[::-1],u-.8,u+.8,mat='mudd',smooth=True)
A.vrow=vrow
def burnt():
    """inside of the fallen vaults: soot on walls and floor, beams that still hang over the hole"""
    for g,cx,R,zs,k,y0,y1,i0,i1 in (('v1',C,22,17,.92,-14,50,3,7),('v3',55.5,13.5,13,.9,8,50,2,4)):
        row=round((y1-y0)/6); P.g=g
        for i in range(row):
            for a,b in HOLES.get(({'v1':1,'v3':3}[g],i),((0,PI),)): m=max(3,round((b-a)/PI*16)); f=lambda e,t:(cx+(R+e)*math.cos(t),zs+(R+e)*k*math.sin(t)); q=[a+(b-a)*j/m for j in range(m+1)]; P.side([f(-2.0,t) for t in q]+[f(-2.07,t) for t in q][::-1],y0+(y1-y0)*i/row,y0+(y1-y0)*(i+1)/row,mat='char',bevel=0)
        for s in (1,-1): bx(P,cx+s*(R-3.5)-.1,cx+s*(R-3.5)+.1,y0+3,y1-1,G,zs+1,'char',0)
        bx(P,cx-R+3.6,cx+R-3.6,y1-2.3,y1-2.1,G,zs+(R-2)*k*.75,'char',0)
        y=lambda i:y0+(y1-y0)*i/row; [(beam(P,a_,b_,.5,'woodd',8),stick(g,a_,b_,.55,'wood',4)) for a_,b_ in ((V((cx-R*.45,y(i0)+2,zs+R*k*.80)),V((cx+R*.80,y(i0)+5,zs+R*k*.42))),(V((cx-R*.2,y(i1)+1,zs+R*k*.90)),V((cx+R*.55,y(i1)-7,G+1))))]
# --- the tank on the line: hull on its trolley and the turret on the hoist are pieces of their own, they move
def car(g,mod,pick,at_,ang,paint):
    parts,names=A.vehicle(mod,(0,0,0),0)[:2]; old,P.g=P.g,g; c,s=math.cos(ang),math.sin(ang); NM=dict(paint=paint,rubber='dsteel',steel='dsteel',glass='glass',dark='black',canvas='tarpg',red=paint,yellow='steel',bare='steel',lamp='white',hazard='steel'); X=[]
    for k,p in parts.items():
        if not pick(k) or not len(p.hi.verts): continue
        q=np.array([v.co[:] for v in p.hi.verts]); print('  part',k,q.min(0).round(1).tolist(),q.max(0).round(1).tolist()); Lm={}
        for f in p.hi.faces: Lm.setdefault(NM[names[f.material_index]],[]).append([(at_[0]+w.co.x*c-w.co.y*s,at_[1]+w.co.x*s+w.co.y*c,at_[2]+w.co.z) for w in f.verts])
        for m,F in Lm.items():
            pts=[];fc=[]
            for f in F: fc.append(list(range(len(pts),len(pts)+len(f)))); pts+=f
            P.add(pts,fc,mat=m,bevel=0); X+=pts
    P.g=old; a=np.array(X); print(g,'box',a.min(0).round(1).tolist(),a.max(0).round(1).tolist())
# --- build, piece by piece
src=inspect.getsource(A.b); GR=[('yardwall(P,((-50',"walls"),('z1=nubian(','v1'),('z2=nubian(','v2'),('z3=nubian(','v3'),('bx(P,L0+2,L1-2,48','v1'),("m=(a_+b_)/2; R=",None),('openarch(P,C,-15.5','gate'),('rails(P,-46,46,C','slab'),('with put(P,C,-26','gantry'),('cars+=[vpart','_drop'),('fx,fy=33,-7;','furn'),('bx(P,fx-1.7,fx+1.7,fy-24','slab'),('h0,h1=V(','hoist'),('q=h0.lerp(h1,.46)','bucket'),('bx(P,fx+2,fx+8','furn'),('heap(P,62','heap'),('x,y,s=54,-25','kiln'),('hall(P,-68','eng'),('stack(P,-55','stack'),('[boiler(P','boil'),('leanto(P,-68','lean'),('tank_(P,-58,-16','oil'),('drums(P,-45','yard'),('E=pylon(','_drop'),('watertank(P,24','vents'),('at(P,54,-42.5','shop'),('post(P,67.5','walls'),('plates(P,14,-26','yard'),('I.flare(','_drop'),('I.column_(','col'),('flagp(P,8','walls')]
def sub(a,b):
    global src
    assert src.count(a)==1,(a,src.count(a)); src=src.replace(a,b)
for a,g in GR:
    if a.startswith('with put'): sub('    '+a,f"    P.g='{g}'\n    {a}")
    else: sub(a,(f"P.g='{g}'; " if g else "P.g='v2' if a_<20 else 'v3'; ")+a)
sub("P.side(Q(0)+Q(-2)[::-1],u,v+.02,mat='mud',smooth=True); i and P.side(Q(.55)+Q(-.2)[::-1],u-.8,u+.8,mat='mudd',smooth=True)","vrow(P,Q,seed,i,u,v)")
sub('plates(P,14,-17,4,.1)','plates(P,14,-17,4,8,5.4,.1)')                                    # the width and the angle had changed places: a stack of plates like the other one
P.g='slab'; exec(compile(src,'b','exec'),A.__dict__); A.b(); P.parts.pop('_drop',None); CUTS[:]=[c for c in CUTS if c[0]!='mast']
car('hull','glatank',A.HULL,(C,-24,G+2.3),-PI/2,'tankb'); P.g='hull'; A.trolley(P,C,-24,PI/2); car('tur','glatank',A.TOP,(C,-26,G+14.6),-PI/2,'tanks')
# the hoist's chain: the upper half hangs from the crane, the sling goes up and down with the turret
def near(g,f):
    """takes the faces for which f(middle) holds out of a detailed piece"""
    bm=P.parts[g].hi; bmesh.ops.delete(bm,geom=[q for q in bm.faces if f(q.calc_center_median())],context='FACES')
near('gantry',lambda m:abs(m.x-C)<3.4 and abs(m.y+26)<3.4 and m.z<30.6); P.g='tur'; Z=22.4; [beam(P,(C,-26,Z+3.6),(C+i*2.6,-26+j*2.6,Z),.14,'dsteel',6) for i in (1,-1) for j in (1,-1)]; bx(P,C-.9,C+.9,-26.9,-25.1,Z+3.2,Z+5,'rust',.1)
if DMG==2:                                                                         # the great chimney has broken off
    edge=lambda a:44+3.4*math.sin(a+.6)+1.3*math.sin(3*a); bm=P.parts['stack'].hi; bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>edge(math.atan2(v.co.y-38,v.co.x+55))+2],context='VERTS'); P.g='stack'; cyl(P,-55,38,38,3.2,.2,'black',seg=24)
if DMG==2: burnt()
# --- light model of what has no light twin
def vault(g,x0,x1,y0,y1,zs,k,seed,n=14,ring=True):
    cx=(x0+x1)/2; R=(x1-x0)/2; q=lambda e,t,y:(cx-(R+e)*math.cos(t),y,zs+(R+e)*k*math.sin(t)); c=(cx,(y0+y1)/2,zs-4); S=[PI*i/n for i in range(n+1)]; row=round((y1-y0)/6); ya=lambda i:y0+(y1-y0)*i/row if i else y0-.5
    H_={i:HOLES[seed,i] for i in range(row) if (seed,i) in HOLES}; W_=[(a,b,0,PI) for a,b in (((0,min(H_)),(max(H_)+1,row)) if H_ else ((0,row),))]+[(i,i+1,PI-b,PI-a) for i,s in H_.items() for a,b in s]          # the detailed arch runs from right to left
    for a,b,t0,t1 in W_: m=max(2,round((t1-t0)/PI*n)); s=[t0+(t1-t0)*i/m for i in range(m+1)]; poly(g,[[q(.6,u,ya(a)),q(.6,v,ya(a)),q(.6,v,ya(b)+.6*(b==row)),q(.6,u,ya(b)+.6*(b==row))] for u,v in zip(s,s[1:])],c,smooth=True)
    if H_:                                                                            # inside of the arch and the walls, seen through the hole
        i0,i1=min(H_),max(H_)+1; poly(g+'i',[[q(-2.1,u,ya(a)),q(-2.1,v,ya(a)),q(-2.1,v,ya(b)),q(-2.1,u,ya(b))] for a,b,t0,t1 in W_ for s in [[t0+(t1-t0)*i/5 for i in range(6)]] for u,v in zip(s,s[1:])],c,inside=True,smooth=True)
        has=lambda i,t:any(a<=i<b and t0<=t<=t1 for a,b,t0,t1 in W_)                     # broken edges: only where the next row is missing
        for a,b,t0,t1 in W_:
            o=q(-.7,(t0+t1)/2,(ya(a)+ya(b))/2); E=[[q(.6,t,ya(a)),q(.6,t,ya(b)),q(-2.1,t,ya(b)),q(-2.1,t,ya(a))] for t in (t0,t1) if .01<t<PI-.01]; m=max(2,round((t1-t0)/PI*n)); s=[t0+(t1-t0)*i/m for i in range(m+1)]
            E+=[[q(.6,u,ya(e)),q(.6,v,ya(e)),q(-2.1,v,ya(e)),q(-2.1,u,ya(e))] for e,k_ in ((a,a-1),(b,b)) if 0<e<row for u,v in zip(s,s[1:]) if not has(k_,(u+v)/2)]; poly(g+'i',E,o)
    if ring: poly(g,[[q(1.1,u,y0-.55),q(1.1,v,y0-.55),q(-2.2,v,y0-.55),q(-2.2,u,y0-.55)] for u,v in zip(S,S[1:])],c); poly(g,[[q(-2.0,u,y0-.55),q(-2.0,v,y0-.55),q(-2.0,v,y0+4),q(-2.0,u,y0+4)] for u,v in zip(S,S[1:])],(cx,y0,zs),inside=True); poly(g,[[q(1.1,u,y0-.55),q(1.1,v,y0-.55),q(.6,v,y0+1.3),q(.6,u,y0+1.3)] for u,v in zip(S,S[1:])],c)
    e=y1+.1; poly(g,[[q(.6,u,e+.5),q(.6,v,e+.5),(cx,e+.5,zs)] for u,v in zip(S,S[1:])]+[up((x0+3,e-1.3),(x1-3,e-1.3),G,zs)],c); s=[PI*i/6 for i in range(7)]; sh([(x0+.4,y0+.3,G)]+[q(-.4,t,y0+.3) for t in s]+[(x1-.4,y0+.3,G)],[(x0+.4,y1-.3,G)]+[q(-.4,t,y1-.3) for t in s]+[(x1-.4,y1-.3,G)]); return q
q1=vault('v1',-37,7,-14,50,17,.92,1,16,False)
for g,a,b,seed in (('v2',10,39,2),('v3',42,69,3)):
    q=vault(g,a,b,8,50,13,.9,seed); m=(a+b)/2; S=[PI*i/10 for i in range(11)]; f=(m,99,8); y=11.9; poly(g,[[q(-2,u,y),q(-2,v,y),(m,y,13.2)] for u,v in zip(S[1:-1],S[2:-1])]+[up((a+3,y),(m-6,y),G,13.3),up((m+6,y),(b-3,y),G,13.3)],f); p=(m,14,7); poly(g,[up((m-6.4,16.6),(m+6.4,16.6),G,13.2),up((m-6.1,12),(m-6.1,16.6),G,13.2),up((m+6.1,12),(m+6.1,16.6),G,13.2)],p,inside=True); shine('win',[(m-5.6,16.4,2),(m+5.6,16.4,2),(m+5.6,16.4,12.4),(m-5.6,16.4,12.4)])
if DMG==2: poly('v3i',[up((x,17.4),(x,47.4),G,14) for x in (45.2,65.8)]+[[(45,y,G),(66,y,G)]+[(55.5+11.3*math.cos(PI*i/7),y,13+11.3*.9*math.sin(PI*i/7)) for i in range(8)] for y in (47.4,17.4)],(55.5,32,8),inside=True)
# gate of the first vault: front with the pointed opening, its edge, the walls inside
n=9; AP=[(C+p,z) for p,z in K.archpts(13,G,15,27,5)]; y=-15.6; f=(C,0,15); out_=lambda t:(C-22.4*math.cos(t),17.4+20.6*math.sin(t)); top=AP[1:-1]; k=len(top); F=[]
for i in range(k-1): (a,b),(c,d)=top[i],top[i+1]; u,v=(out_(PI*(.02+.96*j/(k-1))) for j in (i,i+1)); F.append([(a,y,b),(c,y,d),(v[0],y,v[1]),(u[0],y,u[1])])
poly('gate',F+[up((C+s*13,y),(C+s*22.4,y),G,15) for s in (1,-1)]+[[(C+s*13,y,15),(C+s*22.4,y,15),(out_(PI*(.5+s*.48))[0],y,out_(PI*.02)[1])] for s in (1,-1)],f)
t=[PI*i/12 for i in range(13)]; poly('gate',[[(out_(u)[0],y,out_(u)[1]),(out_(v)[0],y,out_(v)[1]),(out_(v)[0],-13.6,out_(v)[1]),(out_(u)[0],-13.6,out_(u)[1])] for u,v in zip(t,t[1:])],(C,-15,16)); poly('gate',[[(a,y,b),(c,y,d),(c,-12,d),(a,-12,b)] for (a,b),(c,d) in zip(AP,AP[1:])],(C,-14,12),inside=True)
DEEP=48; poly('v1i',[up((x,-12),(x,DEEP),G,18) for x in (-33.2,3.2)]+[up((-33.2,DEEP-.2),(3.2,DEEP-.2),G,18)]+([] if DMG==2 else [[q1(-2.1,u,-12),q1(-2.1,v,-12),q1(-2.1,v,DEEP),q1(-2.1,u,DEEP)] for u,v in zip(t[::2],t[2::2])])+[[q1(-2.1,u,DEEP-.2),q1(-2.1,v,DEEP-.2),(C,DEEP-.2,17)] for u,v in zip(t[::2],t[2::2])],(C,20,12),inside=True)
cube('gate',C-7.9,C+7.9,-16.5,-15.5,29.9,37); [sh(rect_(C+s*25,-13,4.6,6.6,G),rect_(C+s*25,-13,3.5,5.5,41.5)) for rect_ in [lambda x,y,a,b,z:[(*p,z) for p in rect(x-a,x+a,y-b,y+b)]] for s in (1,-1)]
# crane over the line
P.g='gantry'
with put(P,C,-26,PI/2,0):
    for y in (-17,17):
        [L.pole('gantry',(k*9,y,G),(k*1.5,y,31.4),1.15,None,4,'') for k in (1,-1)]; cube('gantry',-3.9,3.9,y-.5,y+.5,24.2,25.4,bot=True); sh([(-9.4,y-.6,G),(9.4,y-.6,G),(1.6,y-.6,31),(-1.6,y-.6,31)],[(-9.4,y+.6,G),(9.4,y+.6,G),(1.6,y+.6,31),(-1.6,y+.6,31)])
    for x in (-1.5,1.5): cut('truss',[(x,-18.6,30.8),(x,18.6,30.8),(x,18.6,34.6),(x,-18.6,34.6)])
    poly('gantry',[[(x,-18.6,z) for x in (-2,2)]+[(x,18.6,z) for x in (2,-2)] for z in (34.4,)],DOWN); cube('gantry',-3.3,3.3,-2.0,2.0,34.2,37); sh(at(rect(-1.8,1.8,-18.4,18.4),31),at(rect(-1.8,1.8,-18.4,18.4),34)); stick('gantry',(0,0,26.6),(0,0,34.4),.42,'pole')
# furnace, its hoist, the scrap, the kiln
x,y=33,-7; body('furn',oc(x,y,4.5,10,43.9),oc(x,y,4.1,10,51.8),smooth=True); cube('furn',x-4.8,x+4.8,y-10.9,y-7,G,11.9); cube('furn',x+1.8,x+8.2,-11.6,-4.4,43.8,49.7); R_=lambda a,z:[(*p,z) for p in rect(x-a,x+a,y-a,y+a)]; sh(R_(8.6,G),R_(6.2,41)); sh(oc(x,y,4,8,41.5),oc(x,y,3.6,8,51))
h0,h1=V((66,-9,G+3)),V((40,-8,44)); w=V((0,2.3,0)); cut('hoist',[h0-w,h0+w,h1+w,h1-w])
for s in (.3,.58,.82): p=h0.lerp(h1,s); [stick('hoist',p+V((0,k*2,0)),(p.x,-9+k*2.6,G),.5,'wood') for k in (1,-1)]
sh([h0-w,h0+w,h0+w-V((1.4,0,0)),h0-w-V((1.4,0,0))],[h1-w,h1+w,h1+w-V((1.4,0,0)),h1-w-V((1.4,0,0))])
q=h0.lerp(h1,.46); R=[[q+V((a,k*1.95,b)) for a,b in ((-2.75,.35),(2.7,-2.75),(3.55,0),(-1.6,3.35))] for k in (-1,1)]; poly('bucket',[[R[0][i],R[0][(i+1)%4],R[1][(i+1)%4],R[1][i]] for i in range(4)]+R,sum(R[0]+R[1],V((0,0,0)))/8)
n=12; R=[[(62+8*a*math.cos(u)*(1+.14*math.sin(3*u+5)),-9+10*a*math.sin(u)*(1+.14*math.sin(3*u+5)),G+7.5*e) for u in (2*PI*i/n for i in range(n))] for a,e in ((1.02,-.03),(.82,.34),(.52,.68),(.14,.86))]; poly('heap',[[a[i],a[(i+1)%n],b[(i+1)%n],b[i]] for a,b in zip(R,R[1:]) for i in range(n)]+[R[-1]],DOWN,smooth=True)
x,y=54,-25; n=12; R=[oc(x,y,w_*.86+.15,n,G+z*.86) for z,w_ in ((0,8.5),(9,8.5),(15,7.45),(21,5.6),(27,4.0),(36,3.25))]; poly('kiln',[[a[i],a[(i+1)%n],b[(i+1)%n],b[i]] for a,b in zip(R,R[1:]) for i in range(n)]+[R[-1]],(x,y,8),smooth=True); cube('kiln',x-3.1,x+3.1,y-8.1,y-5,G,8.5); sh(*[oc(x,y,r,8,z) for r,z in ((6.9,G),(6.9,8.5),(4.5,18.5),(2.6,31))])
# power: chimney, boilers, roof; oil; column; flare
n=10; a_=lambda i:2*PI*(i+.5)/n; z1=(lambda i:edge(a_(i) if a_(i)<PI else a_(i)-2*PI)) if DMG==2 else (lambda i:75.6); r=lambda z:4.6*(1-.36*(z-21.5)/53.5)+.12; lo_,hi_=oc(-55,38,r(21.5),n,21.5),[(-55+r(z1(i))*math.cos(a_(i)),38+r(z1(i))*math.sin(a_(i)),z1(i)) for i in range(n)]; poly('stack',[[lo_[i],lo_[(i+1)%n],hi_[(i+1)%n],hi_[i]] for i in range(n)],(-55,38,40),smooth=True)
if DMG==2: R=oc(-55,38,3.1,n,38.3); poly('stack',[[R[i],R[(i+1)%n],hi_[(i+1)%n],hi_[i]] for i in range(n)],(-55,38,60),inside=True); poly('stack',[R],DOWN)
else: body('stack',oc(-55,38,3.5,n,73.9),oc(-55,38,3.5,n,76.1),bot=True,smooth=False)
sh(oc(-55,38,4.3,8,21),oc(-55,38,2.8,8,41 if DMG==2 else 74))
for x in (-62,-52):
    R=[[(x+3.72*math.cos(u),y,6.2+3.72*math.sin(u)) for u in (2*PI*(i+.5)/10 for i in range(10))] for y in (1.3,18.4)]; poly('boil',[[R[0][i],R[0][(i+1)%10],R[1][(i+1)%10],R[1][i]] for i in range(10)]+[R[0]],(x,10,6.2),smooth=True); cube('boil',x-3,x+3,3.9,16.2,G,4.2,top=False); stick('boil',(x,15,13),(x,23,13),.95,'small',4); sh(R[0][::1],[(p[0],18.2,p[2]) for p in R[0]])
if DMG<2: poly('lean',[[(-68.2,0,14.2),(-44.8,0,14.2),(-44.8,20,17.35),(-68.2,20,17.35)]],DOWN); poly('lean',[[(-68.2,0,13.9),(-44.8,0,13.9),(-44.8,20,16.9),(-68.2,20,16.9)]],(-56,10,99)); sh([(-68,.3,13.7),(-45,.3,13.7),(-45,20,16.8),(-68,20,16.8)],[(-68,.3,14.1),(-45,.3,14.1),(-45,20,17.2),(-68,20,17.2)])
for y,r_,h in ((-16,8.6,13),(-36,7.4,11)):
    n=14; R=oc(-58,y,r_+.2,n,G+h+.3); body('oil',oc(-58,y,r_+.2,n,G),R,top=False,smooth=True); poly('oil',[[R[i],R[(i+1)%n],(-58,y,G+h+2.3)] for i in range(n)],DOWN); sh(oc(-58,y,r_-.1,8,G),oc(-58,y,r_-.1,8,G+h))
body('col',oc(-44,-6,3.6,8,G),oc(-44,-6,2.8,8,G+38),top=False,smooth=True); R=oc(-44,-6,2.8,8,G+38); poly('col',[[R[i],R[(i+1)%8],(-44,-6,G+39.8)] for i in range(8)],DOWN); [both('col',oc(-44,-6,4.7,8,G+38*i/2-1.45),tag='small') for i in (1,2)]; sh(oc(-44,-6,2.5,6,G),oc(-44,-6,2.5,6,38))
cross('pyl',(-46,-42,G),14,34.1,.4)
if DMG<2:
    for a,b in (((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): cut('lat',[(66+a[0]*4.6,44+a[1]*4.6,G),(66+b[0]*4.6,44+b[1]*4.6,G),(66+b[0]*1.5,44+b[1]*1.5,57),(66+a[0]*1.5,44+a[1]*1.5,57)])
    stick('walls',(66,44,G),(66,44,66),.8,'pole',4); body('walls',oc(66,44,1.5,6,65.5),oc(66,44,1.8,6,71.8),tag='pole'); sh(oc(66,44,3,4,G),oc(66,44,.9,4,69))
else: stick('walls',(66,44,G),(66.5,43,23),.9,'pole',4); stick('walls',(67,50,25.2),(46,28,26.4),.8,'pole',4)
for x,y,z in ((C,10,37.24),(C,24,37.24),(C,38,37.24),(24.5,20,26.05),(24.5,31,26.05),(55.5,20,25.15)):
    if not (DMG==2 and x in (C,55.5) and y<30): body('vents',oc(x,y,1.9,6,z-1.2),oc(x,y,1.75,6,z+2.1))
# the dealer's stall
with put(P,54,-42.5,0,G):
    w,d,h=30,10.5,11.5; e=.35; c=(0,0,0); poly('shop',[[(-w/2-.2,-d/2-.9,h-2.6+e),(w/2+.2,-d/2-.9,h-2.6+e),(w/2+.2,0,h+1.6+e),(-w/2-.2,0,h+1.6+e)],[(-w/2-.2,d/2+.9,h-2.6+e),(w/2+.2,d/2+.9,h-2.6+e),(w/2+.2,0,h+1.6+e),(-w/2-.2,0,h+1.6+e)]],c); e=-.1; poly('shop',[[(-w/2-.2,k*(d/2+.9),h-2.6+e),(w/2+.2,k*(d/2+.9),h-2.6+e),(w/2+.2,0,h+1.6+e),(-w/2-.2,0,h+1.6+e)] for k in (1,-1)],(0,0,40)); cut('goods',[(-w/2,d/2-1.5,0),(w/2,d/2-1.5,0),(w/2,d/2-1.5,7.4),(-w/2,d/2-1.5,7.4)]); cube('shop',-w*.3-4,-w*.3+4,-d*.2-1.7,-d*.2+1.7,2.6,3.4); sh(at(rect(-w/2,w/2,-d/2-.7,d/2+.7),h-3),[(x,y,z) for x,y,z in ((-w/2,-.4,h+1.3),(w/2,-.4,h+1.3),(w/2,.4,h+1.3),(-w/2,.4,h+1.3))])
cube('yard',9.8,18.2,-28.9,-23.2,G,5.2); cube('yard',9.8,18.2,-19.9,-14.2,G,3.6); cube('yard',6.4,20.6,-40,-34,G,4.4)
# the hull with its trolley, the turret
with put(P,C,-24,-PI/2,G+2.3):
    R=[(-12.6,.3),(9.6,.3),(14.3,3.4),(14.1,5.5),(5.7,8.6),(-13.9,8.6),(-14.3,3.4)]; f=[[(a,s*8.6,b) for a,b in R] for s in (-1,1)]; poly('hull',[[f[0][i],f[0][(i+1)%7],f[1][(i+1)%7],f[1][i]] for i in range(7)]+f,(0,0,4)); cube('hull',-9,9,-6.7,6.7,-1.5,.2,top=False)
with put(P,C,-26,-PI/2,G+14.6):
    o=[(-4.2,-2.1),(-2.5,-3.4),(1.2,-3.4),(3.1,-1.7)]; o=o+[(a,-b) for a,b in o[::-1]]; u=[(a*.76-.3,b*.76) for a,b in o]; body('tur',at(o,8.2),at(o,10.95),top=False,bot=True); body('tur',at(o,10.95),at(u,13.2)); cube('tur',-5.5,-4,-2.2,2.2,9,11); L.pole('tur',(2.6,0,11.6),(12.1,0,11.7),.5,None,5,''); L.pole('tur',(0,0,13),(0,0,16.4),.5,None,4,'pole')
# --- damage painted on
S_=lambda n,x0,x1,y0,y1,z1,i:(n,H.slopeq(x0,x1,y0,y1,G,z1,i)); roof=lambda x0,x1,y0,y1,zs,k,i,n:[(lambda a,y:((x0+x1)/2-((x1-x0)/2+.6)*math.cos(a),y,zs+((x1-x0)/2+.6)*k*math.sin(a)))(PI*t/n,y) for t,y in ((i,y0),(i+1,y0),(i+1,y1),(i,y1))]
TL,TR=S_('gate',C-30,C-20,-20,-6,42,1.2),S_('gate',C+20,C+30,-20,-6,42,1.2); FU,EN=S_('furn',24,42,-16,2,24,1.6),S_('eng',-68,-41,22,50,18,.9); V1=lambda i:('v1',[roof(-37,7,-14,50,17,.92,i,14)]); V2=lambda i:('v2',[roof(10,39,8,50,13,.9,i,14)]); V3=lambda i:('v3',[roof(42,69,8,50,13,.9,i,14)])
def hits(Q_): [hole(n,Q[k],u,v,r) for (n,Q),k,u,v,r in Q_]
if DMG: hits(((TL,0,.5,.72,2.3),(TR,1,.5,.5,2.6),(FU,0,.24,.72,2.4),(FU,1,.5,.5,2.8),(V1(9),0,.5,.30,2.6),(V1(7),0,.5,.66,2.8),(V2(8),0,.5,.45,2.2),(V3(8),0,.5,.62,2.1),(EN,0,.66,.72,2.4),(EN,3,.5,.55,2.8),(V1(3),0,.5,.45,2.6)))
if DMG==2: hits(((TL,0,.5,.30,2.4),(TL,3,.5,.62,2.8),(TR,0,.5,.66,2.5),(TR,1,.4,.85,2.2),(FU,0,.74,.45,2.6),(V1(10),0,.5,.72,2.7),(V1(4),0,.5,.16,2.7),(V2(9),0,.5,.78,2.3),(V2(5),0,.5,.3,2.3),(V3(10),0,.5,.3,2.2),(EN,0,.25,.5,2.6),(EN,2,.5,.5,3))); rubble(((-24,-4,G,2),(-7,20,G,5),(-20,26,G,4),(20,-22,G,2),(55,24,G,4),(-50,6,G,2),(38,-32,G,2)))
# --- floor: only what can be seen of it, and the trodden edge
X0,X1,Y0,Y1=A.X0,A.X1,A.Y0,A.Y1; poly('slab',[[(*p,G) for p in rect(*q)] for q in ((X0,X1,Y0,-20),(X0,-45,-20,22),(-45,-37,-20,50),(-33.2,3.2,-20,48.4 if DMG==2 else 20),(3.2,24,-20,8),(3.2,10,8,50),(24,42,-20,-16),(24,42,2,8),(42,X1,-20,8),(13,36,8,17),(45,66,8,48 if DMG==2 else 17),(X0,X1,50,Y1),(39,42,8,50))],DOWN)
E_=rect(X0,X1,Y0,Y1); O_=[(X0+3,Y0-4.2),(X1-2.5,Y0-4.2),(X1+2.6,Y0+1.5),(X1+2.6,Y1-1.5),(X1-2.5,Y1+4.2),(X0+3,Y1+4.2),(X0-4.2,Y1-3),(X0-4.2,Y0+3)]; I_=[E_[i//2] for i in (0,2,2,4,4,6,6,0)]
poly('slab',[[(*I_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25),(*I_[(i+1)%8],G)] if i%2==0 else [(*I_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25)] for i in range(8)],DOWN,tag='small')
# --- night: lamps in the halls and at the gate, the fire of the furnace and the kiln
for x,y,z,r in ((C,-20,1.2,16),(C,2,1.2,12),(33,-24,1.3,15),(54,-36,1.2,10),(24.5,8,1.2,10),(55.5,8,1.2,9)): shine('spot',[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z)])
for a,b,y,z0,z1 in ((-2.1,2.1,-18.1,1.2,6.6),):
    for x,y in ((33,y),(54,-33.3)): shine('win',[(x+a,y,z0),(x+b,y,z0),(x+b,y,z1),(x+a,y,z1)])
shine('spot',[(33+a*4.6,-7+b*4.6,52.1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]); [shine('red',[(66-a,44-b,71),(66+a,44+b,71),(66+a,44+b,73.4),(66-a,44-b,73.4)]) for a,b in ((1.2,0),(0,1.2))]; [shine('red',[(-55-a,38-b,76.5),(-55+a,38+b,76.5),(-55+a,38+b,78.9),(-55-a,38-b,78.9)]) for a,b in ((1.2,0),(0,1.2))]
# --- what the Fortified Structure upgrade adds (only in the GARRISONED models); the way out and the repair place stay free
P.g='fort'; [K.bags(P,p,n) for p,n in (([(-66,-50.6,0),(-51,-50.6,0)],5),([(23,-50.6,0),(38,-50.6,0)],5),([(72.6,-42,0),(72.6,-16,0)],5),([(72.6,4,0),(72.6,26,0)],5),([(-70.6,-10,0),(-70.6,16,0)],5))]; [K.hedgehog(P,x,y,.4,3.4,t) for x,y,t in ((76,-28,.2),(76,-6,1.0),(-36,-54.5,.6),(10,-54.5,.4),(-74,22,1.2))]; [K.sheetp(P,(x,y),(x+5,y+.1),7.4,z,m) for x,y,z,m in ((-46.8,-49.1,3,'scrap'),(9,-49.1,2.4,'scrapb'),(15.2,-49.3,2.6,'scrap'))]; [cut('wire',[(a[0],a[1],z),(b[0],b[1],z),(b[0],b[1],z+4.6),(a[0],a[1],z+4.6)]) for a,b,z in (((70.5,-40),(70.5,-9),12.5),((70.5,-9),(70.5,22),12.5),((-68.5,-44),(-68.5,-13),14.5),((-68.5,-13),(-68.5,18),14.5))]
P.g='slab'
# --- see-through pictures: name -> place (x,y,w,h), frame (x0,z0,x1,z1), what to draw
def truss(Q): A.I.truss(Q,(-18.5,0,.5),(18.5,0,.5),2.7,11,.42,'rust')
def pylon(Q): A.pylon(Q,0,0,34)
def lat(Q): bar,k_=A.bar,'rust'; [bar(Q,(k*2.15,0,0),(k*2.15,0,56),.62,k_) for k in (1,-1)]; [bar(Q,(-2.2,0,8*i+.3),(2.2,0,8*i+.3),.5,k_) for i in range(8)]; [bar(Q,(k*2.1,0,8*i),(-k*2.1,0,8*i+8),.42,k_) for i in range(7) for k in (1,-1)]
def hoist(Q): N=47.7; [A.bar(Q,(k*2,0,0),(k*2,0,N),.62,'rust') for k in (1,-1)]; [A.bar(Q,(-2,0,N*i/12),(2,0,N*i/12),.36,'rust') for i in range(13)]
def goods(Q):
    g=type(P)(); old=A.scorpion; A.scorpion=none; A.shop(g,30,10.5,11.5); A.scorpion=old; b=Q.hi
    for p in g.parts.values(): me=bpy.data.meshes.new('t'); p.hi.to_mesh(me); b.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z>7.6],context='VERTS')
def wire(Q):
    [A.beam(Q,(x,0,0),(x,0,4.4),.16,'dsteel',6) for x in (-15,-7.5,0,7.5,15)]; p=lambda i,o:(-15.4+30.8*i/150,0,2.3+2.0*math.sin(i*.62+o)); [A.beam(Q,p(i,o),p(i+1,o),.10,'steel',4) for o in (0,2.1) for i in range(150)]; [A.beam(Q,(-15.4,0,z),(15.4,0,z),.09,'steel',4) for z in (1.0,3.6)]
T.TILE={**{k:T.TILE[k] for k in ('teeth','teethd')},'hedge':((0,226,224,173),*T.TILE['hedge'][1:]),'truss':((0,402,560,57),(-18.6,0,18.6,3.786),truss),'goods':((0,462,620,153),(-15,0,15,7.4),goods),'wire':((0,690,860,128),(-15.5,0,15.5,4.6),wire),'pyl':((800,226,160,390),(-7,0,7,34.1),pylon),'lat':((964,226,40,448),(-2.5,0,2.5,56),lat),'hoist':((740,226,44,456),(-2.3,0,2.3,47.7),hoist)}
if __name__=='__main__':
    print('team',len(TEAM),'cut',len(CUTS),'glow',len(GLOW),flush=True); old_look=L.look
    def look():
        ms=old_look()
        for n,c in (('hot',(1.5,.42,.06,1)),('lit',(.42,.19,.055,1)),('spark',(.5,.7,1,1))):                          # what shines keeps its colour in the picture
            if n in ms: t=ms[n].node_tree; q=t.nodes.new('ShaderNodeRGB'); q.outputs[0].default_value=c; t.links.new(q.outputs[0],next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'])
        return ms
    L.look=look; old_obj=L.obj
    def obj(me,n,*a):
        o=old_obj(me,n,*a)
        if n in ('hi_fort','hi_hull','hi_tur','hi_bucket'): o.visible_shadow=False                                  # they move or are not always there: no shade from them on the rest
        return o
    L.obj=obj; L.run(tuple(eval(os.environ['CAM'])) if os.environ.get('CAM') else ((1,0,33),(176,-286,223),55),tiles=T.tiles,pair=dict(v1i='v1',v3i='v3'),dens=dict(slab=.75,fort=.5,v1i=.35,v3i=.35,heap=.8),cage=dict(hull=2.5,tur=1.5,heap=3,slab=2.0,v2=2.4,v3=2.4,boil=2,yard=2,shop=1.6,stack=1.2))
