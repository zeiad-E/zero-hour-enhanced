"""The game's version of the GLA barracks (function camp of gla_barracks.py): a light model with all the detail painted into one picture.
blender -b --factory-startup --python gla_barg.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]     -> <out>_<state>.npz, see lowkit.py; gla_exportbar.py makes the game's files"""
import sys, os, inspect; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gla_light import *; import gla_light as T, gla_barracks as B; from contextlib import contextmanager
U=B.U; D0={}; C=(-2.5,31)
# --- what is built around the origin and then turned and moved: the light shapes go along
@contextmanager
def put(P,x,y,ang=0,z=0,s=1):
    parts,lo=P.parts,dict(LO); P.parts={}; LO.clear(); k=[len(l) for l in (SH,TEAM,GLOW,CUTS,T.FLAGS)]; yield
    c,q=math.cos(ang)*s,math.sin(ang)*s; f=lambda p:V((x+p[0]*c-p[1]*q,y+p[0]*q+p[1]*c,z+p[2]*s))
    for g,p in P.parts.items():
        for v in p.hi.verts: v.co=f(v.co)
        if g in parts: me=bpy.data.meshes.new('t'); p.hi.to_mesh(me); parts[g].hi.from_mesh(me); bpy.data.meshes.remove(me)
        else: parts[g]=p
    for g,p in LO.items():
        o=lo.setdefault(g,Part())
        for a in p.lo.faces:
            t=p.tags[a[p.lay]]; t in o.tags or o.tags.append(t); n=o.lo.faces.new([o.lo.verts.new(f(v.co)) for v in a.verts]); n.smooth=a.smooth; n[o.lay]=o.tags.index(t)
    P.parts=parts; LO.clear(); LO.update(lo); SH[k[0]:]=[tuple([f(p) for p in r] for r in a) for a in SH[k[0]:]]; TEAM[k[1]:]=[[f(p) for p in a] for a in TEAM[k[1]:]]; GLOW[k[2]:]=[(n,[tuple(f(p)) for p in a]) for n,a in GLOW[k[2]:]]; CUTS[k[3]:]=[(n,[tuple(f(p)) for p in a]) for n,a in CUTS[k[3]:]]; T.FLAGS[k[4]:]=[tuple(f(p)) for p in T.FLAGS[k[4]:]]
B.put=put; CUTS=L.CUTS
# --- light twins of the camp's own things
up=lambda k,x0,x1,y,z0,z1:cut(k,[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)])
def low(f):
    """lies on the ground: painted into the floor"""
    def w(P_,*a,**k):
        if DRAW: return f(P_,*a,**k)
        g=P_.g; P_.g='slab'; stack.append(())
        try: return f(P_,*a,**k)
        finally: stack.pop(); P_.g=g
    return w
def rpg(P_,c,u,*a,**k): return (low(old_rpg) if V(c).z<2 else old_rpg)(P_,c,u,*a,**k)
def gun_(P,c,u,v,L=5,kind='rifle',mat='dsteel',t=.35):
    c,u,v=V(c),V(u).normalized(),V(v).normalized(); a,b,d=dict(rifle=(.52,.2,'rifle'),mg=(.62,.24,'mg'))[kind]; cut(d,[c+(u*i*a+v*j*b)*L for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))])
def rack_(P,w=12,n=7,h=6.4,kind='rifle'): up('rackm' if kind=='mg' else 'rackr',-4,4,-.9,0,7)
def wallboard_(P,w=12,h=7): up('board',-3.5,3.5,-.5,-.3,7.7)
def table_(P,w=11,d=4,h=3.4,load='rifle',cover='tan'): cube(P.g,-w/2,w/2,-d/2,d/2,h-.35,h); [stick(P.g,(x,y,0),(x,y,h-.3),.26,'pole') for x in (-w/2+.5,w/2-.5) for y in (-d/2+.4,d/2-.4)]
def climb_(P,w=12,h=11): cube(P.g,-w/2-.1,w/2+.1,-.55,.55,0,h+.45); SH.append((at(rect(-w/2,w/2,-.5,.5),0),at(rect(-w/2,w/2,-.5,.5),h+.3))); [stick(P.g,(x,1,h*.8),(x,5.5,0),.4) for x in (-w/2+.5,0,w/2-.5)]
def net_(P,w=13,h=13,d=7):
    if DMG==2: return False
    [cut('net',[(-w*.55,k*d/2,0),(w*.55,k*d/2,0),(w*.55,0,h),(-w*.55,0,h)]) for k in (1,-1)]; stick(P.g,(-w/2-.8,0,h),(w/2+.8,0,h),.5)
def monkey_(P,L=18,w=4.4,h=8.6,mat='yel'): [cut('monk',[(x,-7,0),(x,7,0),(x,7,8),(x,-7,8)]) for x in (-w/2,w/2)]; cut('monkt',[(-2.3,-7,h),(-2.3,7,h),(2.3,7,h),(2.3,-7,h)][::1])
def crawl_(P,w=10,L=16,h=2.6): [cut('crawl',[(x,-7.7,0),(x,7.7,0),(x,7.7,2.8),(x,-7.7,2.8)]) for x in (-w/2,0,w/2)]
def berm_(P,x0,x1,y0,y1,z,h,mat='earth'):
    p=[(y0+(y1-y0)*v,z+h*q) for v,q in ((0,0),(.25,.505),(.60,.98),(.74,.98),(1,.69))]; F=[[(x0,a,b),(x1,a,b),(x1,c,d),(x0,c,d)] for (a,b),(c,d) in zip(p,p[1:])]; poly(P.g,F,DOWN,smooth=True); cen=((x0+x1)/2,(y0+y1)/2,z+1); poly(P.g,[[(x,a,b) for a,b in p+[(y1,z)]] for x in (x0,x1)]+[[(x0,y1,z),(x1,y1,z),(x1,*p[-1]),(x0,*p[-1])]],cen); cube(P.g,x0,x1,y0-1.5,y0+.2,z,z+3.1); SH.append((at(rect(x0,x1,y0,y1),z),at(rect(x0+.3,x1-.3,y0+(y1-y0)*.62,y1-.3),z+h*.68)))
def bed_(P,m='rug',roll=True): cube(P.g,-1.65,1.65,-3.1,3.1,0,2.0)
def dummy_(P,m='bag'): up('dummy',-2.5,2.5,0,0,7.6)
def doorboard_(P,w=4.6,h=6,m='plateb'): up({'plateb':'tgt0','plate':'tgt1','scrapb':'tgt2'}[m],-2.6,2.6,0,0,6.8)
def cans_(P,w=7): up('cans',-4.2,4.2,0,0,5.8)
def hulk_(P):
    g=P.g; body(g,at(rect(-7.6,7.4,-5,5),.1),at(rect(-9,8.8,-5,5),2.0),top=False); body(g,at(rect(-9,8.8,-5,5),2.0),at(rect(-8.7,8.5,-4.9,4.9),3.6)); body(g,at(rect(-8.6,8.6,-3.9,3.9),3.5),at(rect(-7.7,8.3,-3.9,3.9),4.35)); SH.append((at(rect(-8.5,8.3,-4.6,4.6),.3),at(rect(-8.3,8.1,-4.6,4.6),3.4)))
    with put(P,-.6,0,-.28,4.1): body(g,oc(0,0,3.6,6,0),oc(0,0,2.4,6,2.35)); stick(g,(-2.8,0,1.1),(-11,0,.5),.5,'small',4)
def campfire_(P): cross('fire',(0,0,0),6.6,5.6,.4)
def well_(P): body(P.g,oc(0,0,2.95,8,0),oc(0,0,2.55,8,2.8)); cut('wellf',[(-3.4,0,1.4),(3.4,0,1.4),(3.4,0,8.4),(-3.4,0,8.4)])
def wash_(P,a,b,n,seed=1):
    if DMG==2: return False
    a,b=V(a),V(b); u=V((0,0,4)); cut('wash',[a-u,b-u,b,a])
def arcade_(P,n,w,zt,depth,r=3.0):
    g=P.g; A=K.archpts(r,G,zt-7.4,zt-2.6,3); L_=n*w/2; c=(0,99,5); cube(g,-L_-.6,L_+.6,-.35,1.5,zt-.6,zt+1.7); poly(g,[[(-L_,1.5,zt),(L_,1.5,zt),(L_,depth,zt),(-L_,depth,zt)]],DOWN); SH.append((at(rect(-L_+.3,L_-.3,.2,depth),zt-2.4),at(rect(-L_+.3,L_-.3,.2,depth),zt-.1)))
    for i in range(n):
        x=(i-(n-1)/2)*w; poly(g,[[(x+a,0,b),(x+d,0,e),(x+d,0,zt-.5),(x+a,0,zt-.5)] for (a,b),(d,e) in zip(A[1:-2],A[2:-1]) if d-a>.001],c); [poly(g,[[(x+k*r,0,G),(x+k*w/2,0,G),(x+k*w/2,0,zt-.5),(x+k*r,0,zt-.5)]],c) for k in (1,-1)]; [poly(g,[[(x+k*r,0,G),(x+k*r,1.9,G),(x+k*r,1.9,zt-7.4),(x+k*r,0,zt-7.4)]],(x,1,5),inside=True) for k in (1,-1)]
    for i in range(n+1): x=(i-n/2)*w; body(g,at(rect(x-1.5,x+1.5,-1.0,.5),G),at(rect(x-1.15,x+1.15,-.65,.5),zt+1.5))
old_rpg,old_dr,old_crossed=B.rpg,{n:getattr(U,n) for n in ('net','monkey','crawl','gun')},U.crossed; T.MODS[:]=[U]
for n,f,h in (('gun',gun_,True),('rack',rack_,False),('wallboard',wallboard_,False),('table',table_,True),('climb',climb_,True),('net',net_,False),('monkey',monkey_,False),('crawl',crawl_,False),('berm',berm_,True)): twin(n,f,hi=h)
U.pit=low(U.pit); U.tyres=low(U.tyres); T.MODS[:]=[B]
for n,f,h in (('bed',bed_,True),('dummy',dummy_,False),('doorboard',doorboard_,False),('cans',cans_,False),('hulk',hulk_,True),('well',well_,True),('wash',wash_,False),('arcade',arcade_,True)): twin(n,f,hi=h)
twin('gunline',None,allow=('bags','gun')); B.mat_=low(B.mat_); B.bedroll=low(B.bedroll); B.rpg=rpg
def campfire(P_,f=B.campfire): DRAW or campfire_(P_); return low(f)(P_)
B.campfire=campfire; B.beam=T.beam_end(B.beam); B.toron=(lambda old:lambda *a,**k:old(*a,**{**k,'out':.35}))(B.toron); B.melon=domed(K.melon,D0,16,(0,.25,.55,.82,1.0))
# --- see-through pictures: name -> place (x,y,w,h), frame (x0,z0,x1,z1), what to draw
def net1(Q): [beam(Q,(x,0,0),(x,0,11),.42,'woodd',8) for x in (-5,5)]; [beam(Q,(-5+i,0,.3),(-5+i,0,11),.13,'rope',5) for i in range(1,10)]; [beam(Q,(-5,0,1.15*j),(5,0,1.15*j),.13,'rope',5) for j in range(1,10)]
def turn(f,a):
    def w(Q): f(Q); Q.hi.transform(a)
    return w
side=Matrix.Rotation(PI/2,4,'Z'); flat=Matrix.Rotation(PI/2,4,'X')@Matrix.Translation((0,0,-7.6))@side; o=old_dr; tg=lambda *a:lambda Q:B.doorboard(Q,*a)
T.TILE={**{k:T.TILE[k] for k in ('teeth','teethd')},'hedge':((0,226,224,173),*T.TILE['hedge'][1:]),'wash':((0,402,224,80),(-5.6,-4,5.6,0),lambda Q:B.wash(Q,(-5.6,0,0),(5.6,0,0),5,2)),'rackr':((228,226,256,224),(-4,0,4,7),lambda Q:U.rack(Q,7.2,5,6.6,'rifle')),'rackm':((488,226,256,224),(-4,0,4,7),lambda Q:U.rack(Q,7.2,5,6.6,'mg')),'board':((748,226,224,256),(-3.5,-.3,3.5,7.7),lambda Q:U.wallboard(Q,6.4,7.4)),
  'net':((0,490,256,256),(-5.5,0,5.5,11),net1),'monk':((260,490,280,160),(-7,0,7,8),turn(lambda Q:[beam(Q,(0,y,0),(0,y,7.6),.3,'rust',8) for y in (-6.5,0,6.5)]+[beam(Q,(0,-6.5,7.6),(0,6.5,7.6),.28,'rust',8)],side)),'monkt':((260,655,280,92),(-7,-2.3,7,2.3),turn(lambda Q:[beam(Q,(x,-6.5,7.6),(x,6.5,7.6),.24,'rust',8) for x in (-2,2)]+[beam(Q,(-2,-6.5+13*i/12,7.6),(2,-6.5+13*i/12,7.6),.17,'steel',6) for i in range(13)],flat)),
  'dummy':((544,490,160,243),(-2.5,0,2.5,7.6),lambda Q:B.dummy(Q)),'tgt0':((708,490,156,204),(-2.6,0,2.6,6.8),tg()),'tgt1':((866,490,156,204),(-2.6,0,2.6,6.8),tg(4.4,5.6,'plate')),'tgt2':((708,700,156,204),(-2.6,0,2.6,6.8),tg(4,5.4,'scrapb')),'cross':((870,700,150,120),(-5,-4,5,4),lambda Q:old_crossed(Q,(0,0,0),(1,0,0),(0,0,1),8.6,'mark',.12)),
  'cans':((0,750,252,174),(-4.2,0,4.2,5.8),lambda Q:B.cans(Q,7)),'fire':((256,755,165,140),(-3.3,0,3.3,5.6),lambda Q:B.campfire(Q)),'wellf':((430,752,170,175),(-3.4,1.4,3.4,8.4),lambda Q:B.well(Q)),'crawl':((0,930,308,56),(-7.7,0,7.7,2.8),turn(lambda Q:[beam(Q,(0,y,0),(0,y,2.6),.2,'woodd',6) for y in (-7.5,-3.75,0,3.75,7.5)]+[beam(Q,(0,-7.5+3.75*i,a),(0,-3.75+3.75*i,b),.09,'dsteel',4) for i in range(4) for a,b in ((2.5,2.5),(.6,2.5),(2.5,.6))],side)),
  'rifle':((320,930,250,94),(-2.6,-.98,2.6,.98),lambda Q:o['gun'](Q,(0,0,0),(1,0,0),(0,0,1),5,'rifle')),'mg':((580,906,304,118),(-3.1,-1.2,3.1,1.2),lambda Q:o['gun'](Q,(0,0,0),(1,0,0),(0,0,1),5,'mg'))}
# --- build, piece by piece
src=inspect.getsource(B.camp)
for a,g in (('    # ---- outer wall','walls'),('    # ---- gate','gate'),('    # ---- hall with','hall'),('    C=(-2.5,31); o=','drum'),('    melon(P,(*C,D)','dome'),('    # ---- dormitory','dorm'),('    # ---- corner tower','tbl'),('    # ---- weapon market','market'),('    # ---- front left corner','tfl'),('    # ---- training ground','train'),('    # ---- shooting range','range'),('    x0,x1,y0,y1=40.5,53.5,33,47;','tbr'),('    # ---- yard','yard')): assert src.count(a)==1,(a,src.count(a)); src=src.replace(a,f"    P.g='{g}'\n"+a)
a='[muddome(P,x,y,z-.1,2.6)'; assert src.count(a)==1; src=src.replace(a,"P.g='domes'; "+a); B.P_=lambda:P; P.g='slab'; exec(compile(src,'camp','exec'),B.__dict__); B.camp()
z=18; R=10.2; body('drum',oc(*C,R+.95,16,z+6.35),oc(*C,R+.5,16,z+7.35)); body('drum',oc(*C,R+.5,16,z+7.3),oc(*C,R+.1,16,z+7.95)); SH.append((oc(*C,R-.2,8,z),oc(*C,R-.2,8,z+7),*D0['sh']))
for s in (1,-1): TEAM.append([(-6,-44.9,15),(6,-44.9,15),(6,-44.7,23.6),(-6,-44.7,23.6)][::s]) if DMG<2 else None
if DMG<2: cut('cross',[(-5,-45.3,15.6),(5,-45.3,15.6),(5,-45.2,23.6),(-5,-45.2,23.6)])
for x,y,zf in T.FLAGS:                                                  # the flag: a still one in the player's colour
    p=[(x+.3+3.3*i,y+(0,.9,-.5,.5)[i],zf-.3-(0,.1,.5,.9)[i]) for i in range(4)]; [TEAM.append([(*a[:2],a[2]-5.6),(*b[:2],b[2]-5.6),b,a][::s]) for a,b in zip(p,p[1:]) for s in (1,-1)] if DMG<2 else None
Y0,Y1=-3,43.5; H_=lambda n,x0,x1,y0,y1,z1,i:(n,H.slopeq(x0,x1,y0,y1,G,z1,i)); hallq,dormq,tblq,marq,tflq,tbrq=H_('hall',-22,17,15,44,18,1.1),H_('dorm',-51,-31,Y0,Y1,26.5,1.1),H_('tbl',-54,-37,30,47,37,1.9),H_('market',-51,-36.5,-30,-5.5,13.5,.8),H_('tfl',-53.5,-39,-47,-32.5,23,1.5),H_('tbr',40.5,53.5,33,47,19,1.2)
def hits(L_): [hole(n,Q[k],u,v,r) for (n,Q),k,u,v,r in L_]
if DMG: hits(((hallq,1,.5,.6,2.8),(hallq,0,.2,.62,2.5),(dormq,1,.3,.78,2.8),(dormq,0,.5,.6,3),(tblq,1,.5,.62,3),(tflq,1,.5,.6,2.6),(tbrq,0,.5,.55,2.5),(hallq,2,.4,.5,3),(dormq,3,.5,.55,3)))
if DMG==2: hits(((hallq,0,.82,.55,2.9),(hallq,1,.2,.45,2.5),(dormq,1,.7,.8,3),(dormq,3,.2,.7,3.4),(dormq,0,.3,.25,2.6),(tblq,0,.5,.8,3),(tblq,1,.4,.85,2.6),(tblq,2,.5,.5,3.4),(tflq,0,.5,.7,3),(tflq,1,.5,.25,2.3),(tbrq,1,.5,.5,2.8),(marq,1,.5,.5,2.6),(hallq,2,.75,.55,3))); rubble(((8,-30,G,5),(-12,8,G,5),(22,24,G,4),(-20,-20,G,4),(16,30,18.3,3),(-20,48,-.1,3)))
# floor: only what can be seen of it, and the trodden edge
poly('slab',[[(*p,G) for p in rect(*q)] for q in ((-53,53,-46,-29.5),(-38,53,-29.5,-5),(-31,53,-5,15),(17,53,15,46),(-37,17,44,46),(-53,-50,-29.5,46))],DOWN)
E_=rect(-53,53,-46,46); O_=[(-50,-50.2),(50,-50.2),(56.9,-43.3),(56.9,43.3),(50,50.2),(-50,50.2),(-56.9,43.3),(-56.9,-43.3)]; I_=[E_[i//2] for i in (0,2,2,4,4,6,6,0)]
poly('slab',[[(*I_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25),(*I_[(i+1)%8],G)] if i%2==0 else [(*I_[i],G),(*O_[i],-.25),(*O_[(i+1)%8],-.25)] for i in range(8)],DOWN,tag='small')
for x,y,z,r in ((-13,-3.5,1.2,12),(0,-36,1.2,12),(34,-8,1.3,13),(-28,-18,1.2,10)): shine('spot',[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z)])
# what the Fortified Structure upgrade adds (only in the GARRISONED models)
P.g='fort'; [B.bags(P,p,n) for p,n in (([(-36,-46.6,0),(-21,-46.6,0)],5),([(21,-46.6,0),(47,-46.6,0)],5),([(53.6,-41,0),(53.6,-14,0)],5),([(53.6,8,0),(53.6,30,0)],5),([(-10,14,18+2.8),(4,14,18+2.8)],1))]; [B.hedgehog(P,x,y,.4,3.2,t) for x,y,t in ((57.5,-30,.2),(57.5,-2,1.0),(57.5,20,.6),(-12.5,-50.5,.4),(13,-50.5,1.2))]; [B.sheetp(P,(x,y),(x+4.6,y+.1),6.4,z,m) for x,y,z,m in ((-51.4,-46.9,8.5,'scrap'),(-46,-46.7,8.3,'scrapb'))]
P.parts.pop('_drop',None); P.g='slab'; old_obj=L.obj
def obj(me,n,*a):
    o=old_obj(me,n,*a)
    if n=='hi_fort': o.visible_shadow=False                            # the upgrade is not always there: no shade from it on the walls
    return o
L.obj=obj
if __name__=='__main__':
    print('flags',T.FLAGS,'team',len(TEAM),'cut',len(CUTS),'glow',len(GLOW),flush=True)
    L.run(tuple(eval(os.environ['CAM'])) if os.environ.get('CAM') else ((0,2,18),(112,-240,205),50),tiles=T.tiles,dens=dict(slab=.7,fort=.5),cage=dict(cloth=.6,dome=.7,dome_in=.5))
