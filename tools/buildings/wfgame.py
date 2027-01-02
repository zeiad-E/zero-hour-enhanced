"""The game's version of the American war factory (design C of warfactory.py): a light model with all the detail painted into one picture.
Open steel work and fences are flat see-through pictures (tiles). -> <out>_<state>.npz, see lowkit.py; exportwf.py makes the game's files"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit; from lowkit import *; import barracks as B, industry as I, warfactory as W; from industry import place
PI=math.pi; B.DMG=DMG; M['tankg']=('metal',(104,108,76),(82,86,60),.7,.05); M['tankb']=('metal',(150,148,138),(118,116,108),.6,.2); kit.MATS[:]=list(M); real.text=text; Y0,Y1=-84,64
for m_ in (W,I,B): m_.text=text; [setattr(m_,k,none) for k in ('rail','flagpole','flood','ladder','whip','fence','worker','light')]
# no barriers in front of the repair pad: vehicles drive over it
_j=W.jersey; W.jersey=lambda P,x,y,a,L:None if -12<x<24 else _j(P,x,y,a,L)
# the game's own repair crane stands on a foot here instead of a pile of plates
_p=W.plates; W.plates=lambda P,x,y,*a:_p(P,x,y,*a) if x<0 else (I.bx(P,30.1,36.1,-57.5,-51.5,G,16.2,'conc',.3),I.bx(P,29.4,36.8,-58.2,-50.8,G,3,'conc2',.3),I.stripes(P,30.1,36.1,-57.52,4,8,n=2))
_,CARS,_=W.c(P); ALL=(0,0,-999)
def put(v,g_,col):
    """a vehicle of ours as part of the detailed model; col: colour of the painted faces"""
    parts,names,at,ang=v; P.g=g_; c,s=math.cos(ang),math.sin(ang); NM=dict(paint=col,rubber='black',steel='dsteel',glass='glass',dark='black',canvas='tankg',red=col,yellow='yel',bare='steel',lamp='white',hazard='yel'); box=[]
    for p in parts.values():
        L={}
        for f in p.hi.faces: L.setdefault(NM[names[f.material_index]],[]).append([(at[0]+q.co.x*c-q.co.y*s,at[1]+q.co.x*s+q.co.y*c,at[2]+q.co.z) for q in f.verts])
        for m,F in L.items():
            pts=[];fc=[]
            for f in F: fc.append(list(range(len(pts),len(pts)+len(f)))); pts+=f
            P.add(pts,fc,mat=m,bevel=0); box+=pts
    a=np.array(box); print(g_,'box',a.min(0).round(1).tolist(),a.max(0).round(1).tolist()); return a.min(0),a.max(0)
BX=[put(v,g_,c) for v,g_,c in ((CARS[2],'line','tankg'),(CARS[3],'line','tankg'),(CARS[5],'line','tankb'),(CARS[4],'turret','tankg'))]
# --- damage on the detailed model
H,Q=56.8,46.3; GF=((-92,-38.4,1),(-44,-38.4,1),(-44,-38.4,34),(-92,-38.4,34)); TW=wall(-87,-48,-28,18,35.5,56.3,0); SW=wall(-44,26,-12,30,G,45.8,0); GL=((-92.4,22,1),(-92.4,-38,1),(-92.4,-38,34),(-92.4,22,34)); AN=wall(-90,-44,26,60,G,22,0)
if DMG: [hole(*q) for q in (('gate',GF,.085,.62,2.6),('gate',GL,.45,.55,4),('tower',TW[0],.70,.45,4),('tower',TW[3],.4,.5,3.6),('shop',SW[0],.62,.72,4.4),('shop',SW[1],.5,.6,4.4),('shop',SW[2],.5,.7,5),('annex',AN[2],.5,.5,3.6))]
if DMG==2: [hole(*q) for q in (('gate',GF,.915,.45,3),('gate',GL,.8,.6,4.6),('tower',TW[0],.25,.6,4.4),('tower',TW[3],.75,.4,4),('tower',TW[2],.5,.5,4.6),('shop',SW[0],.25,.6,5),('shop',SW[0],.88,.5,4),('shop',SW[1],.75,.3,4),('annex',AN[3],.5,.5,4),('annex',AN[2],.15,.5,3))]
# --- light model: F_ = one wall or floor seen from one side
def F_(g_,q,cen=None,**k): poly(g_,[q],cen or ALL,**k)
def flat_(g_,x0,x1,y0,y1,z,**k): F_(g_,[(*p,z) for p in rect(x0,x1,y0,y1)],**k)
def walls(g_,x0,x1,y0,y1,z0,z1,e=.9,sides=(0,1,2,3)):
    c=rect(x0-e,x1+e,y0-e,y1+e); m=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2); poly(g_,[[(*c[k],z0),(*c[(k+1)%4],z0),(*c[(k+1)%4],z1),(*c[k],z1)] for k in sides],m)
def shade_(x0,x1,y0,y1,z0,z1): cube(None,x0,x1,y0,y1,z0,z1,shadow=True)
def eave(g_,x0,x1,y0,y1,z,r,ax='y',n=4,sides=(-1,1)):
    """curved roof edges as quarter rounds"""
    for s in sides:
        if ax=='y': c=x1-r if s>0 else x0+r; A=[(c,z)]+[(c+s*(r+.9)*math.cos(PI/2*i/n),z+(r+.9)*math.sin(PI/2*i/n)) for i in range(n+1)]; f=lambda q,e:(q[0],e,q[1]); e0,e1=y0-.8,y1+.8
        else: c=y1-r if s>0 else y0+r; A=[(c,z)]+[(c+s*(r+.9)*math.cos(PI/2*i/n),z+(r+.9)*math.sin(PI/2*i/n)) for i in range(n+1)]; f=lambda q,e:(e,q[0],q[1]); e0,e1=x0-.8,x1+.8
        cen=f((c+s*r*.45,z+r*.45),(e0+e1)/2); poly(g_,[[f(A[i],e0),f(A[i+1],e0),f(A[i+1],e1),f(A[i],e1)] for i in range(1,n+1)],cen,smooth=True); poly(g_,[[f(a,e) for a in A] for e in (e0,e1)],cen)
        k=lambda a,b,e:V(f((a+(c+s*2-a)*.05,b+(z+2-b)*.05),e)); SH.append(([k(a,b,e0+.1) for a,b in A],[k(a,b,e1-.1) for a,b in A]))
def band(x0,x1,y0,y1,z0,z1,sides=(0,1,2,3)): c=rect(x0,x1,y0,y1); TEAM.extend([[(*c[k],z0),(*c[(k+1)%4],z0),(*c[(k+1)%4],z1),(*c[k],z1)] for k in sides])
# ground
[flat_('slab',*q,G) for q in ((-94,94,-84,-12),(-94,-44,-12,-3),(-94,-92,-3,64),(-92,-44,22,26),(26,94,-12,30),(-44,94,30,64),(-92,-44,60,64))]; R_=rect(-94,94,-84,64); poly('slab',[[(*R_[k],-1),(*R_[(k+1)%4],-1),(*R_[(k+1)%4],G),(*R_[k],G)] for k in range(4)],(0,-10,0),tag='small')
# gate: front with the opening, side and back, inside
y=-38.9; fr=lambda *q:F_('gate',[(a,y,b) for a,b in q],(-68,0,18)); fr((-92.9,.9),(-83.5,.9),(-83.5,36.1),(-92.9,36.1)); fr((-52.5,.9),(-43.1,.9),(-43.1,36.1),(-52.5,36.1)); fr((-83.5,25),(-52.5,25),(-52.5,36.1),(-83.5,36.1)); [fr((-68+k*15.5,19),(-68+k*15.5,25),(-68+k*9.5,25)) for k in (1,-1)]
ins=(-68,-20,13); [poly('gate',[[(-68+k*15.5,-38.9,.9),(-68+k*15.5,-32,.9),(-68+k*15.5,-32,19),(-68+k*15.5,-38.9,19)],[(-68+k*15.5,-38.9,19),(-68+k*15.5,-32,19),(-68+k*9.5,-32,25),(-68+k*9.5,-38.9,25)]],ins,inside=True) for k in (1,-1)]; poly('gate',[[(-77.5,-38.9,25),(-58.5,-38.9,25),(-58.5,-32,25),(-77.5,-32,25)],[(-91,-32,.9),(-91,-3.2,.9),(-91,-3.2,30),(-91,-32,30)],[(-91,-3.9,.9),(-44,-3.9,.9),(-44,-3.9,30),(-91,-3.9,30)]],ins,inside=True)
walls('gate',-92,-44,-38,22,.9,36.1,sides=(2,3)); F_('gate',[(-43.1,-38.9,.9),(-43.1,-34,.9),(-43.1,-34,36.1),(-43.1,-38.9,36.1)],ins); F_('gate',[(-43.1,-34,25),(-43.1,-12,25),(-43.1,-12,36.1),(-43.1,-34,36.1)],ins); tray('gate',(-92.9,-43.1,-38.9,22.9),(-91.6,-44.4,-37.4,21.6),36.1,35.1,holes=(-87,-48,-28,18))
shade_(-92,-83.5,-38,22,1,35.8); shade_(-52.6,-44.2,-38,-34,1,35.8); shade_(-83.5,-44.2,-38,22,25.2,35.8); shade_(-83.5,-44.2,-3,22,1,25.2); [lamp(-68+k*17.5,-37.4,35.6,2.4,(0,-1),2) for k in (1,-1)]
band(-93.0,-43.0,-39.35,-20,34.3,35.3,(0,)); TEAM.append([(-93.05,20,34.3),(-93.05,-39.3,34.3),(-93.05,-39.3,35.3),(-93.05,20,35.3)])
# five storeys, white curved roof, control room
walls('tower',-87,-48,-28,18,35,H); eave('towroof',-87,-48,-28,18,H,9,sides=(1,) if DMG==2 else (-1,1)); cube('towroof',-78.4,-56.6,-28.4,18.4,H-.2,67.7); shade_(-87,-48,-28,18,35.2,H); shade_(-78,-57,-28,18,H,67.4)
if DMG==2:                                                   # the left roof edge is gone
    import bmesh; bm=P.parts['towroof'].hi; bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x<-78.9],context='VERTS'); flat_('tower',-87,-78,-28,18,H)
cube('cab',-76.4,-58.6,-16.9,8.9,67.4,78.2,shadow=True); [pole('whips',(-67.5+k*6,5,77),(-67.5+k*6,5,77+h),.22,None,3) for k,h in ((1,22),(-1,16))]; band(-87.5,-47.5,-29.85,10,H-1.6,H-.2,(0,))
d=V((-.3,-.8,.5)).normalized(); u=d.cross(V((0,0,1))).normalized(); w_=u.cross(d); c_=V((-65.5,-7,82.9)); rim=[c_+d*1.4+(u*math.cos(2*PI*i/8)+w_*math.sin(2*PI*i/8))*4.4 for i in range(8)]; F_('dish',[tuple(p) for p in rim],c_-d*9); poly('dish',[[tuple(rim[i]),tuple(rim[(i+1)%8]),tuple(c_-d*.9)] for i in range(8)],tuple(c_+d*3)); pole('whips',(-65.5,-6.2,77),(-65.5,-6.2,82.6),.7,None,4)
# crane way over the line, the line itself
for x in (-42,-19,3,25): cube('way',x-1.3,x+1.3,-38.3,-35.7,.9,26,top=False,shadow=True)
cube('way',-44,26.5,-38,-36,25.6,27.5,bot=True,shadow=True); cube('way',-43,26.5,-13.5,-12.3,25.6,27.5); band(-44,26.6,-38.15,-30,25.9,27.1,(0,))
for x,a,z in ((-9,-25,20),(17,-16,25)):
    [cube('crane',x+k*2.6-.8,x+k*2.6+.8,-37.3,-12.8,28.3,31.3,bot=True,shadow=True) for k in (1,-1)]; cube('crane',x-3.6,x+3.6,a-3.1,a+3.1,31.2,34.2,bot=True); pole('whips',(x,a,29),(x,a,z),.5,.9,3,'yel')
cube('belt',-45,25,-35,-13,.9,1.95)
def hull(g_,x,top=None):
    """tank on the line, facing -x"""
    body(g_,[(x-14,-32.6,2.2),(x+14,-32.6,2.2),(x+14,-15.4,2.2),(x-14,-15.4,2.2)],[(x-14.4,-32.6,8.3),(x+13.4,-32.6,8.3),(x+13.4,-15.4,8.3),(x-14.4,-15.4,8.3)]); body(g_,[(x-13,-30.5,8.2),(x+13,-30.5,8.2),(x+13,-17.5,8.2),(x-13,-17.5,8.2)],[(x-6,-29.5,9.7),(x+12.4,-29.5,9.7),(x+12.4,-18.5,9.7),(x-6,-18.5,9.7)])
def turret(g_,x,z): body(g_,[(x+a,-24+b,z) for a,b in ((-8,-3),(-4,-6.4),(7,-6),(9,-4),(9,4),(7,6),(-4,6.4),(-8,3))],[(x+a*.82,-24+b*.78,z+4) for a,b in ((-8,-3),(-4,-6.4),(7,-6),(9,-4),(9,4),(7,6),(-4,6.4),(-8,3))],bot=g_=='turret'); pole(g_,(x-7,-24,z+2),(x-23,-24,z+2),.65,None,4,'green')
hull('line',-32); turret('line',-32,9.6); hull('line',-9); hull('line',14); turret('turret',-9,BX[3][0][2]); shade_(-45,27,-31,-17,2,8.5)
for x,y,dx in ((9,-37,2),(20,-37,-2),(9,-12.8,2),(20,-12.8,-2)):
    b=V((x+dx,-16.4 if y>-24 else -31.6,8)); s=V((x,y,4.6)); e=s.lerp(b,.42); e.z=14; pole('whips',(x,y,G),(x,y,4.8),1.5,1.1,5,'dsteel'); pole('whips',s,e,1.0,.9,4,'robot'); pole('whips',e,b,.8,.4,4,'robot')
# workshop, white roof along x with the raised middle, fans
walls('shop',-44,26,-12,30,.9,Q,sides=(0,1,2)); F_('shop',[(-44.9,-12.9,35),(-44.9,30.9,35),(-44.9,30.9,Q),(-44.9,-12.9,Q)],(0,0,40)); eave('shoproof',-44,26,-12,30,Q,11,'x'); pr=[(-1.5,Q),(-1.5,58),(-2.7,58.3),(-2.7,60.3),(2,65.5),(16,65.5),(20.7,60.3),(20.7,58.3),(19.5,58),(19.5,Q)]
mid=(-9,9,55); poly('shoproof',[[(x,*pr[i]) for i in (0,1,8,9)] for x in (-44.5,26.5)],mid); poly('shoproof',[[(x,*pr[i]) for i in range(2,8)] for x in (-42.4,24.4)],mid); poly('shoproof',[[(-42.4,*pr[i]),(24.4,*pr[i]),(24.4,*pr[i+1]),(-42.4,*pr[i+1])] for i in range(2,7)],mid); [flat_('shoproof',a,b,-1.5,19.5,58.2) for a,b in ((-44.5,-42.4),(24.4,26.5))]
shade_(-44,26,-12,30,1,Q); SH.append(([V((-42,a,b)) for a,b in pr[3:7]+[(20.5,Q),(-2.5,Q)]],[V((24,a,b)) for a,b in pr[3:7]+[(20.5,Q),(-2.5,Q)]])); FANS=((19,9),(-9,9),(-23,9)); [body('shoproof',oc(x,y,4.5,8,65.1),oc(x,y,3.8,8,67.9)) for x,y in FANS]; [cube('shoproof',x-4.1,x+4.1,5.4,12.6,65.4,66.9) for x in (5,-37)]
# boiler house: see-through pictures on four sides, floors; chimneys
ZF=63; [flat_('frame',-40,16,33.6,60,G+12.4*l+.15) for l in range(1,6)]; shade_(-34,10,40,58,1,ZF-1); CH=(-30,-12,6)
for i,x in enumerate(CH):
    a=len(SH); n='chim' if DMG<2 or i!=1 else 'chimb'; top=103 if n=='chim' else 84; r1=2.4 if n=='chim' else 2.9; body(n,oc(x,55,5,8,ZF),oc(x,55,4.4,8,ZF+4),smooth=True); body(n,oc(x,55,3.5,8,ZF+4),oc(x,55,r1,8,top),smooth=True,shadow=True)
    if n=='chim': body(n,oc(x,55,4.3,8,98.8),oc(x,55,4.3,8,99.4),bot=True)
    cube('ducts',x-2.3,x+2.3,46.9,54,ZF+.7,ZF+5.3)
if DMG==2:                                                   # the middle chimney is broken off
    P.parts['chimb']=Part(); bm=P.parts['chim'].hi; P.g='chimb'; I.chimney(P,-12,55,62,40,3.3,None); b2=P.parts['chimb'].hi; bmesh.ops.delete(b2,geom=[v for v in b2.verts if v.co.z>84.5],context='VERTS'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if -18<v.co.x<-6],context='VERTS')
walls('annex',-90,-44,26,60,.9,23.6); tray('annex',(-90.9,-43.1,25.1,60.9),(-89.4,-44.6,26.6,59.4),23.6,22.4); shade_(-90,-44,26,60,1,23)
# oil and gas
def tank_(g_,x,y,r,h): body(g_,oc(x,y,r+.25,14,.9),oc(x,y,r+.25,14,G+h+.3),top=False,smooth=True); A=oc(x,y,r+.25,14,G+h+.3); poly(g_,[[A[i],A[(i+1)%14],(x,y,G+h+2.4)] for i in range(14)],ALL); SH.append((V_(oc(x,y,r,10,1)),V_(oc(x,y,r,10,G+h)))); e=r+3.45; o,n=rect(x-e,x+e,y-e,y+e),rect(x-e+.9,x+e-.9,y-e+.9,y+e-.9); q=lambda a,b,z0,z1:[[(*a[k],z0),(*a[(k+1)%4],z0),(*b[(k+1)%4],z1),(*b[k],z1)] for k in range(4)]; poly(g_+'b',q(o,o,.9,3.65),(x,y,2)); poly(g_+'b',q(o,n,3.65,3.65),ALL); poly(g_+'b',q(n,n,.9,3.65),(x,y,2),inside=True)
V_=lambda L:[V(p) for p in L]; tank_('oil0',74,-34,14,19); tank_('oil1',74,2,13,17)
c=(44,-32,14.4); n,m=10,6; S_=lambda i,j:(c[0]+9.5*math.sin(PI*j/m)*math.cos(2*PI*i/n),c[1]+9.5*math.sin(PI*j/m)*math.sin(2*PI*i/n),c[2]-9.5*math.cos(PI*j/m)); poly('ball',[[S_(i,j),S_(i+1,j),S_(i+1,j+1),S_(i,j+1)] if 0<j<m-1 else [S_(i,j),S_(i,j+1),S_(i+1,j+1)] if j==0 else [S_(i,j),S_(i+1,j),S_(i,j+1)] for i in range(n) for j in range(m)],c,smooth=True); [pole('whips',(44+9.7*math.cos(t),-32+9.7*math.sin(t),G),(44+9.7*math.cos(t),-32+9.7*math.sin(t),14.4),.65,None,3) for t in (2*PI*i/5 for i in range(5))]; SH.append((V_(oc(44,-32,7.5,8,8.5)),V_(oc(44,-32,9,8,14)),V_(oc(44,-32,6.5,8,21)))); cube('ball',42,46,-34,-30,23.4,24.8)
for i,(x,y,h,r) in enumerate(((34,44,64,3.6),(47,50,50,3.0),(58,42,40,3.4),(36,26,30,2.6))):
    body('cols',oc(x,y,r*1.15,8,.9),oc(x,y,r+.15,8,G+h),top=False,smooth=True); A=oc(x,y,r+.15,8,G+h); poly('cols',[[A[k],A[(k+1)%8],(x,y,G+h+r*.7)] for k in range(8)],ALL); SH.append((V_(oc(x,y,r,6,1)),V_(oc(x,y,r,6,G+h)))); m=max(2,int(h/13)); [body('cols',oc(x,y,r+2,8,z-.1),oc(x,y,r+2,8,z+.4),bot=True) for z in [G+h*k/m-1.6 for k in range(2 if i==0 else m,m+1,2)]]
FL=(82,50)
if DMG<2: pole('whips',(*FL,G),(*FL,86),.95,None,4); pole('whips',(*FL,86),(*FL,92),1.6,None,5); body(None,oc(*FL,3,4,1),oc(*FL,.9,4,90),shadow=True)
walls('plant',44,64,20,34,.9,14.4); tray('plant',(43.1,64.9,19.1,34.9),(44.5,63.5,20.5,33.5),14.4,13.4); shade_(44,64,20,34,1,14); [flat_('frame2',60,78,21.6,36,G+11*l+.15) for l in (1,2)]; shade_(63,75,25,35,1,22)
# pipe bundles as flat boxes
for x0,x1,y0,y1,z0,z1,sh in ((27,35.3,-12,25.2,13,15.1,1),(35.3,70,14.8,25.2,13,15.1,1),(27,55.8,10.2,17.8,25.2,26.9,1),(48.2,55.8,17.8,40,25.2,26.9,1),(30,58,-19.5,-12.5,8,10,0),(14,32,39.4,48.6,17,19,0)): cube('pipes',x0,x1,y0,y1,z0,z1,bot=True,shadow=bool(sh))
[pole('pipelegs',(x,y,G),(x,y,z),.5,None,3) for x,y,z in ((25.6,-4,13),(35,-4,13),(35,8,13),(47,15.5,13),(60,15.5,13),(60,24.5,13),(41,10.6,25),(41,17.4,25),(48.6,30,25),(55.4,30,25),(37,-19,8),(51,-19,8),(37,-13,8),(51,-13,8))]
# switchyard, things on the ground
for i in range(3): x=58+34/3*(i+.5); body('yards',[(*p,.9) for p in rect(x-3.7,x+3.7,-75.2,-67.8)],[(*p,7.2) for p in rect(x-3.7,x+3.7,-75.2,-67.8)]); cube('yards',x-3,x+3,-73.6,-69.4,7.1,11,top=True)
cube('stuff',-40.3,-27.7,-56.2,-47.8,.9,5.2); cube('stuff',29.9,36.3,-57.7,-51.3,.9,16.3,shadow=True); cube('stuff',-30.2,-13.8,-53.4,-46.6,.9,4.9); [body('stuff',oc(x,y,1.45,6,.9),oc(x,y,1.45,6,5.2)) for x,y in ((54,-20),(57,-20),(55,-17),(33,-44))]
for x in (-46,-34,-22,26,38): body('stuff',[(x-5,-83.5,.9),(x+5,-83.5,.9),(x+5,-80.5,.9),(x-5,-80.5,.9)],[(x-5,-82.5,5),(x+5,-82.5,5),(x+5,-81.5,5),(x-5,-81.5,5)])
[lamp(x,y,G,26,l,3) for x,y,l in ((-92,-62,(1,.1)),(-20,-78,(-.3,1)),(50,-50,(-.6,.8)))]; pole('whips',(51,-52,G),(51,-52,29),.4,.28,5)
fl=[(51,-52),(56,-51.1),(61,-52.9),(66,-52)]; TEAM.extend([q for (a,b),(a2,b2) in zip(fl,fl[1:]) for q0 in [[(a,b,21),(a2,b2,20.6),(a2,b2,27.8),(a,b,28.4)]] for q in (q0,[q0[i] for i in (1,0,3,2)])]) if DMG<2 else None
# --- flat see-through pictures: name, four corners (lower left, lower right, upper right, upper left, seen from the front)
def cut(k,q,back=None): q=[V(p) for p in q]; CUTS.append((k,[tuple(p) for p in q])); CUTS.append((back or k,[tuple(q[i]) for i in (1,0,3,2)]))
def one(k,q): CUTS.append((k,[tuple(V(p)) for p in q]))
up=lambda a,b,z0,z1:[(*a,z0),(*b,z0),(*b,z1),(*a,z1)]
one('fback',up((16.6,60.6),(-40.6,60.6),.9,67)); one('fleft',up((-38.9,60.6),(-38.9,33),.9,67)); one('fright',up((15,33),(15,60.6),.9,67)); one('ffront',up((-40.6,33.2),(16.6,33.2),40,67))
[cut('fr2',up((59.4,y),(78.6,y),.9,27)) for y in (22.4,36.4)]; [cut('fr2s',up((x,22),(x,37),.9,27)) for x in (61.4,76.6)]
[cut('truss',up((x,-37),(x,-13),23.2,26)) for x in (-42,-19,3,25)]; [cut('gantry',up((57.5,y),(92.5,y),.9,21)) for y in (-80,-60)]
if DMG<2:
    for a,b in ((( -1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): cut('lat',[(82+a[0]*2.3,50+a[1]*2.3,G),(82+b[0]*2.3,50+b[1]*2.3,G),(82+b[0]*.75,50+b[1]*.75,73),(82+a[0]*.75,50+a[1]*.75,73)])
def fen(a,b):
    n=max(1,round((V((*b,0))-V((*a,0))).length/31)); [cut('fence',up(tuple(a[i]+(b[i]-a[i])*k/n for i in (0,1)),tuple(a[i]+(b[i]-a[i])*(k+1)/n for i in (0,1)),G,G+9)) for k in range(n) if DMG<2 or k%3]
[fen(a,b) for a,b in (((93,-52),(93,62.5)),((93,62.5),(-93,62.5)),((57,-83),(93,-83)),((57,-57),(57,-83)),((93,-83),(93,-57)))]
def fr(ang,x0,x1,y0,y1,l,h,s):
    def f(Q):
        with place(Q,0,0,ang): I.frame_(Q,x0,x1,y0,y1,l,h,s)
    return f
def gantry_(Q): [I.lattice(Q,.6+34/3*i*.985-17.5,0,0,19,.9,.6,5,'steel',.26) for i in range(4)]; I.truss(Q,(-17.5,0,18),(17.5,0,18),1.6,15,.3); [I.cyl(Q,-17+34/3*(i+.5)+j*2.2,0,15.2,.5,3,'rust',seg=8) for i in range(3) for j in (-1,0,1)]
def fence_(Q): [I.beam(Q,(x,0,0),(x,0,9),.3,'steel',8) for x in (-15.3,-5.1,5.1,15.3)]; [I.beam(Q,(-15.5,0,z),(15.5,0,z),.2,'steel',6) for z in (.3,8.6)]; [I.beam(Q,(x+a*0,0,.3),(x+8.3*a,0,8.6),.10,'steel',4) for x in [-24+1.7*i for i in range(29)] for a in (1,-1)]
def lat_(Q): [I.bar(Q,(k*2.15,0,0),(k*2.15,0,72),.55,'steel') for k in (1,-1)]; [I.bar(Q,(-2.2,0,8*i+.2),(2.2,0,8*i+.2),.5,'steel') for i in range(10)]; [I.bar(Q,(k*2.1,0,8*i),(-k*2.1,0,8*i+8),.38,'steel') for i in range(9) for k in (1,-1)]
TS=(1024,1024); TILE=dict(fback=((0,0,512,592),(-16.6,.9,40.6,67),1,fr(0,-38,14,36,60,5,12.4,5)),fleft=((516,0,248,592),(-60.6,.9,-33,67),0,fr(PI/2,-38,14,36,60,5,12.4,5)),fright=((768,0,248,592),(33,.9,60.6,67),0,fr(-PI/2,-38,14,36,60,5,12.4,5)),ffront=((0,596,512,242),(-40.6,40,16.6,67),0,fr(0,-38,14,36,60,5,12.4,5)),
  fr2=((516,596,200,272),(59.4,.9,78.6,27),0,fr(0,62,76,24,36,2,11,9)),fr2s=((720,596,156,272),(-37,.9,-22,27),0,fr(PI/2,62,76,24,36,2,11,9)),truss=((0,842,400,46),(-12,0,12,2.8),0,lambda Q:I.truss(Q,(-12,0,.2),(12,0,.2),2.3,6,.36)),gantry=((0,892,400,132),(-17.5,0,17.5,20.1),0,gantry_),fence=((404,892,460,132),(-15.5,0,15.5,9),0,fence_),lat=((880,596,70,428),(-2.4,0,2.4,72),0,lat_))
def tiles(S,ml,snow):
    TW_,TH=TS; A=np.zeros((TH,TW_,4),'f4'); keep=(S.render.resolution_x,S.render.resolution_y,S.cycles.samples); S.render.film_transparent=True; S.cycles.samples=12; r=S.render.image_settings; r.file_format='PNG'; r.color_mode='RGBA'; r.color_depth='16'; U={}; S.view_settings.view_transform='Raw'
    c=bpy.data.objects.new('tc',bpy.data.cameras.new('tc')); S.collection.objects.link(c); c.data.type='ORTHO'; c.data.clip_end=900; S.camera=c
    for k,((x,y,w,h),(x0,z0,x1,z1),b,f) in TILE.items():
        Q_=B.Camp(); n=len(real.TEXT); f(Q_); del real.TEXT[n:]; o=obj(Q_.hi,'tile',ml,38); S.render.resolution_x,S.render.resolution_y=w,h; S.render.pixel_aspect_x=1; S.render.pixel_aspect_y=((z1-z0)/h)/((x1-x0)/w); S.render.pixel_aspect_x,S.render.pixel_aspect_y=(1,S.render.pixel_aspect_y) if S.render.pixel_aspect_y>=1 else (1/S.render.pixel_aspect_y,1)
        xa,xb=(-x1,-x0) if b else (x0,x1); m=((xa+xb)/2,0,(z0+z1)/2); c.data.sensor_fit='HORIZONTAL'; c.data.ortho_scale=x1-x0; c.location=(m[0],300 if b else -300,m[2]); c.rotation_euler=(PI/2,0,PI if b else 0); p=f'{out}_tile.png'; S.render.filepath=p; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); A[y:y+h,x:x+w]=a.reshape(h,w,4)[::-1]; bpy.data.images.remove(im); bpy.data.objects.remove(o); U[k]=(x/TW_,1-(y+h)/TH,(x+w)/TW_,1-y/TH)
    os.remove(p); S.render.film_transparent=False; S.render.pixel_aspect_x=S.render.pixel_aspect_y=1; S.render.resolution_x,S.render.resolution_y,S.cycles.samples=keep; return {f'cut{snow}':A,'tilek':np.array([*U]),'tileu':np.array([*U.values()],'f4')}
# --- night
for q,nx,nz,z0,z1 in ((TW[0],4,2,.1,.9),(TW[3],5,2,.1,.9),(SW[0],8,2,.55,.95),(SW[1],5,3,.3,.95),(SW[2],8,3,.3,.95)):
    for i in range(nx):
        for j in range(nz): u0,u1=(i+.14)/nx,(i+.86)/nx; v0=z0+(z1-z0)*(j+.25)/nz; v1=z0+(z1-z0)*(j+.85)/nz; shine('win',[onq(q,u,v,1.0) for u,v in ((u0,v0),(u1,v0),(u1,v1),(u0,v1))],.5)
for x,y,r in ((-68,-56,15),(6,-62,15),(-9,-44,14),(70,-52,10)): shine('spot',[(x-r,y-r,1.2),(x+r,y-r,1.2),(x+r,y+r,1.2),(x-r,y+r,1.2)])
for x in CH+(82,):
    for a,b in ((1.2,0),(0,1.2)): y_,z_=(55,101) if x!=82 else (50,74); shine('red',[(x-a,y_-4*(x!=82)-b,z_),(x+a,y_-4*(x!=82)+b,z_),(x+a,y_-4*(x!=82)+b,z_+2.4),(x-a,y_-4*(x!=82)-b,z_+2.4)])
# --- ruins: what lies around
if DMG==2:
    q=random.Random(21); P.g='rubble'
    for x,y,k in ((-60,-50,5),(-10,-44,7),(20,-46,5),(-93,0,4),(30,38,6),(-20,61,5),(84,40,5)):
        for _ in range(k):
            X,Y,r_=x+q.uniform(-6,6),y+q.uniform(-7,7),q.uniform(1.2,3.2); X=min(max(X,-91),91); Y=min(max(Y,-81),61); A=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; C=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in A]; body('rubble',A,C); P.loft([A,C],mat='conc2',bevel=.1)
    pole('whips',(82,50,2),(40,58,3.5),1,None,4)               # the flare has fallen
# --- the worn colours of the approved pictures
_look=lowkit.look
def look_():
    ms=_look()
    for n,m in ms.items():
        N=m.node_tree.nodes; K=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED')
        if n in ('lit','spark'): q=N.new('ShaderNodeRGB'); q.outputs[0].default_value=(.42,.19,.055,1) if n=='lit' else (.25,.45,.8,1); K.new(q.outputs[0],b.inputs['Base Color']); continue
        L=b.inputs['Base Color'].links
        if not L: continue
        c=L[0].from_socket; g=N.new('ShaderNodeNewGeometry')
        for s,d,o,(a,e,lo,hi) in ((.09,9,40,(.40,.62,.90,1.06)),(.8,7,90,(.36,.66,.92,1.06))):
            v=N.new('ShaderNodeVectorMath'); v.operation='ADD'; v.inputs[1].default_value=(o,o*2,o*.5); K.new(g.outputs['Position'],v.inputs[0]); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=s; t.inputs['Detail'].default_value=d; t.inputs['Roughness'].default_value=.66; K.new(v.outputs[0],t.inputs['Vector']); r=N.new('ShaderNodeMapRange'); K.new(t.outputs[0],r.inputs[0]); [setattr(r.inputs[i+1],'default_value',x) for i,x in enumerate((a,e,lo,hi))]; w=N.new('ShaderNodeVectorMath'); w.operation='SCALE'; K.new(c,w.inputs[0]); K.new(r.outputs[0],w.inputs['Scale']); c=w.outputs[0]
        K.new(c,b.inputs['Base Color'])
    return ms
lowkit.look=look_; lowkit.GLASS[:]=[(.035,.045,.052,1),(.055,.072,.085,1)]
CAMS=dict(front=((1,-4,37),(-184,-352,236),49),back=((0,0,34),(205,338,236),49),top=((0,2,32),(0,-380,345),52),near=((-40,-30,20),(-110,-170,110),49))
if __name__=='__main__': run(CAMS[os.environ.get('VIEW','front')],pair=dict(pipelegs=None,oil0b='oil0',oil1b='oil1'),dens=dict(slab=.8,cols=.7,annex=.7,oil0b=.6,oil1b=.6,chim=.8),cage=dict(line=2.5,turret=2.5,stuff=2,pipes=1,ball=1,cols=2.2,chim=2,chimb=2),tiles=tiles)
