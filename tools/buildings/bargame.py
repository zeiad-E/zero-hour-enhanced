"""The game's version of the American barracks (design A of barracks.py): a light model with all the detail painted into one picture.
Nets, bars, wire, targets and the badge are flat see-through pictures (tiles). -> <out>_<state>.npz, see lowkit.py; exportbar.py makes the game's files"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit; from lowkit import *; import barracks as B
B.DMG=DMG; B.rail=B.flagpole=B.flood=B.ladder=B.whip=none; B.text=real.text=text; B.a(P); ALL=(0,0,-999)
# --- damage on the detailed model
DQ=wall(-48,-18,14,51,G,23,4.2); AF=((23.9,-23,1),(23.9,-53,1),(23.9,-53,17),(23.9,-23,17)); AT=((28.5,-52,15.7),(47.5,-52,15.7),(47.5,-24,15.7),(28.5,-24,15.7)); TQ=lambda i:wall(B.TOWERS[i][0]-6,B.TOWERS[i][0]+6,B.TOWERS[i][1]-6,B.TOWERS[i][1]+6,G,G+B.TOWERS[i][2],1.5)
GQ=lambda k:((k*14-3.6,-65.6,1),(k*14+3.6,-65.6,1),(k*14+2.9,-64.6,17),(k*14-2.9,-64.6,17)); CW=((-51.9,40,1),(-51.9,-40,1),(-51.5,-40,9),(-51.5,40,9)); HQ=((-13.1,43.9,1),(13.1,43.9,1),(13.1,43.9,14),(-13.1,43.9,14))
if DMG: [hole(*q) for q in (('dorm',DQ[0],.44,.66,3.4),('dorm',DQ[3],.55,.45,4),('dorm',DQ[1],.45,.55,3.6),('arm',AT,.6,.55,4.5),('tower0',TQ(0)[0],.5,.5,2.6),('tower3',TQ(3)[1],.5,.5,3.2),('gate',GQ(1),.5,.4,2.4),('hall',HQ,.88,.6,2.6),('wall',CW,.4,.5,2.8))]
if DMG==2: [hole(*q) for q in (('dorm',DQ[0],.16,.72,4.4),('dorm',DQ[0],.85,.5,3.8),('dorm',DQ[3],.2,.6,4.6),('dorm',DQ[3],.85,.5,4),('dorm',DQ[1],.75,.6,4.4),('dorm',DQ[2],.5,.5,5),('arm',AT,.25,.2,4),('tower2',TQ(2)[3],.5,.5,3),('tower1',TQ(1)[0],.4,.5,3),('gate',GQ(-1),.5,.6,2.8),('lintel',((-16.6,-64.1,16.6),(16.6,-64.1,16.6),(16.6,-64.1,21),(-16.6,-64.1,21)),.78,.5,2.3),('wall',CW,.8,.5,3.4),('hall',HQ,.5,.7,3.4))]
# --- light model
slab=[(-53,53,-66,-53),(-53,24,-53,-23),(48,53,-53,-23),(-53,53,-23,14),(-53,-48,14,51),(-18,53,14,44),(-53,-18,51,60),(-18,-13,44,60),(13,53,44,60),(-53,53,60,66)]
poly('slab',[[(*p,G) for p in rect(*q)] for q in slab],ALL); R_=rect(-53,53,-66,66); poly('slab',[[(*R_[k],-1),(*R_[(k+1)%4],-1),(*R_[(k+1)%4],G),(*R_[k],G)] for k in range(4)],(0,0,0),tag='small')
def seg(a,b):
    x0,x1=sorted((a[0],b[0])); y0,y1=sorted((a[1],b[1])); w=lambda e,z:[(*p,z) for p in (rect(x0-e,x1+e,y0,y1) if x0==x1 else rect(x0,x1,y0-e,y1+e))]
    body('wall',w(1.5,.9),w(.95,3.1),top=False); body('wall',w(.95,3.1),w(.85,G+9)); body(None,w(.8,G),w(.75,G+8.9),shadow=True)
for i,(p,q) in enumerate(B.WALLS): [seg(*w) for w in (((p,B.GAPS[i][0]),(B.GAPS[i][1],q)) if DMG==2 and i<2 else ((p,q),))]
sq=lambda x,y,e,z:[(*p,z) for p in rect(x-e,x+e,y-e,y+e)]; SHT={}
for i,(x,y,h,l) in enumerate(B.TOWERS):
    n,z,a=f'tower{i}',G+h,len(SH); body(n,sq(x,y,6.6,.9),sq(x,y,5.1,z),top=False,shadow=True); body(n,sq(x,y,6,z),sq(x,y,6.9,z+1.6),bot=True); body(n,sq(x,y,6.15,z+1.6),sq(x,y,6.15,z+7.5),top=False); body(n,sq(x,y,7.3,z+7.4),sq(x,y,7.3,z+8.5),bot=True); body(None,sq(x,y,6.1,z),sq(x,y,6.1,z+8.4),shadow=True); SHT[n]=range(a,len(SH))
    lamp(x+l[0]*3,y+l[1]*3,z+8.5,3.2,l,2); TEAM.extend([[(*p,z+7.45),(*q,z+7.45),(*q,z+8.15),(*p,z+8.15)] for c in [rect(x-7.4,x+7.4,y-7.4,y+7.4)] for p,q in zip(c,c[1:]+c[:1])])
for k in (1,-1): body('gate',[(*p,.9) for p in rect(k*14-3.6,k*14+3.6,-65.5,-57.5)],[(*p,17) for p in rect(k*14-2.8,k*14+2.8,-64.5,-58.5)],shadow=True); lamp(k*13,-61.5,21,3.4,(0,-1),2)
cube('lintel',-16.6,16.6,-64,-59,16.6,21,bot=True,shadow=True)
# dormitory
t=block_lo('dorm',-48,-18,14,51,G,23,4.2,24.5,thick=.6); tray('dorm',t,(-42.9,-23.1,19.1,45.9),24.5,23.4)
for w in B.DW:
    for u,v in B.DW[w]: k=.13 if w==0 else .10; onwall('dorm',DQ[w],u-.015,u+k+.015,v+.145,v+.225,.5,2.1)
def eave(g_,x0,x1,y0,y1,z,r,ax='y',n=4,sides=(-1,1)):
    """curved roof edges as quarter rounds"""
    for s in sides:
        if ax=='y': c=x1-r if s>0 else x0+r; A=[(c,z)]+[(c+s*(r+.9)*math.cos(math.pi/2*i/n),z+(r+.9)*math.sin(math.pi/2*i/n)) for i in range(n+1)]; f=lambda q,e:(q[0],e,q[1]); e0,e1=y0-.8,y1+.8
        else: c=y1-r if s>0 else y0+r; A=[(c,z)]+[(c+s*(r+.9)*math.cos(math.pi/2*i/n),z+(r+.9)*math.sin(math.pi/2*i/n)) for i in range(n+1)]; f=lambda q,e:(e,q[0],q[1]); e0,e1=x0-.8,x1+.8
        m=len(A); cen=f((c+s*r*.45,z+r*.45),(e0+e1)/2); poly(g_,[[f(A[i],e0),f(A[i+1],e0),f(A[i+1],e1),f(A[i],e1)] for i in range(1,m-1)],cen,smooth=True); poly(g_,[[f(A[m-1],e0),f(A[0],e0),f(A[0],e1),f(A[m-1],e1)]]+[[f(a,e) for a in A] for e in (e0,e1)],cen); SH.append(([V(f((a+(c+s*2-a)*.05,b+(z+2-b)*.05),e0+.1)) for a,b in A],[V(f((a+(c+s*2-a)*.05,b+(z+2-b)*.05),e1-.1)) for a,b in A]))
EV=len(SH); eave('eaves',-42.4,-23.6,19.6,45.6,23.4,5.4,sides=(1,) if DMG==2 else (-1,1))
if DMG==2:                                                   # the left roof edge is gone
    bm=P.parts['eaves'].hi; import bmesh; bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x<-33],context='VERTS')
band=lambda x0,x1,y0,y1,z0,z1,sides=(0,1,2,3):TEAM.extend([[(*c[k],z0),(*c[(k+1)%4],z0),(*c[(k+1)%4],z1),(*c[k],z1)] for c in [rect(x0,x1,y0,y1)] for k in sides]); j=t; band(j[0]-.12,j[1]+.12,j[2]-.12,j[3]+.12,23.15,24.4)
[cube('roof',-36.1,-29.9,y-2.6,y+2.6,23.4,27.4) for y in (24,38)]
for x0,x1,y0,y1 in ((-37,-29,10.6,18),(-22.5,-15.1,17,25)): cube('porch',x0,x1,y0,y1,.9,12.4)
band(-37.35,-28.65,10.1,18,10.2,11.4,(0,1,3)); band(-22.5,-14.65,16.65,25.35,10.2,11.4,(0,1,2))
# class rooms
body('hall',[(*p,.9) for p in rect(-14.3,14.3,42.7,61.3)],[(*p,5) for p in rect(-13.3,13.3,43.7,60.3)]); body('hall',[(*p,5) for p in rect(-13.1,13.1,43.9,60.1)],[(*p,14.6) for p in rect(-13.1,13.1,43.9,60.1)]); body(None,[(*p,1) for p in rect(-13.1,13.1,43.9,60.1)],[(*p,14.5) for p in rect(-13.1,13.1,43.9,60.1)],shadow=True); eave('hall',-13,13,44,60,14.5,3.84,'x'); band(-13.65,13.65,43.35,60.65,12.5,13.9); cube('roof',-3.1,3.1,49.4,54.6,14.9,18.5)
body('hall',[(-8.9,44,11.2),(-1.1,44,11.2),(-1.1,38.7,10.1),(-8.9,38.7,10.1)],[(-8.9,44,11.8),(-1.1,44,11.8),(-1.1,38.7,10.6),(-8.9,38.7,10.6)],bot=True); [pole('whips',(-5+k*3.5,39.1,G),(-5+k*3.5,39.1,10.3),.25,None,3) for k in (1,-1)]
# range
w=30.6/4; hs=lambda x:min(max(x,18.3),48.3)
for i in range(5): x=hs(18+w*i); cube('shed',x-.3,x+.3,-13,-6,.9,6.4)
for i in range(4): x=18+w*(i+.5); cube('shed',x-w/2+.35,x+w/2-.35,-7.9,-6.1,3.6,4.3)
sr=[(17.4,-16.6),(49.2,-16.6),(49.2,-5),(17.4,-5)]; body('shedroof',[(a,b,12.6 if b<-9 else 10.3) for a,b in sr],[(a,b,13.1 if b<-9 else 10.9) for a,b in sr],bot=True); sr=rect(17.6,49,-16.4,-5.2); SH.append(([V((a,b,12.72 if b<-9 else 10.45)) for a,b in sr],[V((a,b,12.95 if b<-9 else 10.75)) for a,b in sr])); SR=len(SH)-1; TEAM.append([(17.3,-16.95,12.0),(49.3,-16.95,12.0),(49.3,-16.95,13.3),(17.3,-16.95,13.3)])
for x in (18.5,33.3,48.1): pole('shedpole',(x,-15.2,G),(x,-15.2,12.5),.42,None,3); pole('shedpole',(x,-6,G),(x,-6,10.5),.42,None,3)
f=lambda v:G+10*min(1,v/.62)**.75 if v<.72 else G+10*(1-(v-.72)*1.1); pr=[(41.05,.9),(41.05,3.85),(42,3.9)]+[(42+10*v,f(v)) for v in (.12,.30,.62,.75,1)]+[(52,.9)]; poly('berm',[[(18,*pr[i]),(48.6,*pr[i]),(48.6,*pr[i+1]),(18,*pr[i+1])] for i in range(len(pr)-1)],(33,48,3)); poly('berm',[[(x,*q) for q in pr] for x in (18,48.6)],(33,46,3)); SH.append(([V((18.1,*q)) for q in ((42.5,1),(48,10.7),(51.9,7.7),(51.9,1))],[V((48.5,*q)) for q in ((42.5,1),(48,10.7),(51.9,7.7),(51.9,1))]))
# weapons
W_=lambda a0,a1,b0,b1:(24+b0,24+b1,-38-a1,-38-a0); cube('arm',*W_(-15,15,6.5,24),.9,11.2,top=False); cube('arm',*W_(-15,15,3.9,24),11.1,16,top=False,bot=True); tray('arm',W_(-15,15,3.9,24),W_(-14,14,4.9,23),16,15.6); cube('arm',*W_(-15,15,-.3,4),12.1,15.5,bot=True); [cube('arm',*W_(a,b,0,6.6),.9,12.2,top=False) for a,b in ((-15,-12.6),(12.6,15))]; cube('arm',*W_(-12.6,12.6,0,6.5),.9,1.3); cube(None,*W_(-15,15,6.5,23.9),1,15.5,shadow=True); cube(None,*W_(-15,15,.1,6.4),12.3,15.3,shadow=True); [cube(None,*W_(a,b,.1,6.4),1,12.2,shadow=True) for a,b in ((-15,-12.6),(12.6,15))]
TEAM.append([(23.35,-22.8,12.5),(23.35,-53.2,12.5),(23.35,-53.2,13.9),(23.35,-22.8,13.9)]); cube('roof',*W_(5.4,12.6,15.4,20.6),15.6,19.7)
for y,_ in B.TABLES: cube('table',15.5,19.7,y-4.3,y+4.3,3.8,4.25,bot=True); [cube('table',16,19.2,y+k*3.7-.15,y+k*3.7+.15,.9,3.9,top=False,tag='pole') for k in (1,-1)]
# yard
for i in range(3): cube('yard',21+4.4*i-2.15,21+4.4*i+2.15,-21.5,-18.5,.9,G+(4 if i%2==0 else 2))
[body('yard',oc(x,-21,1.45,7,G),oc(x,-21,1.45,7,G+4.2)) for x in (36,39)]; cube('yard',-24.6,-18.4,-61.3,-55.1,.9,10.5,top=False); cube('yard',-25.45,-17.55,-62.15,-54.25,10.4,11.1,bot=True); cube(None,-25,-18,-61.8,-54.6,1,11,shadow=True); band(-25.55,-17.45,-62.25,-54.15,9.95,10.9); cube('yard',23.7,38.3,-62.3,-55.7,.9,7.6,shadow=True)
q=random.Random(4)
for x,y,z,a_,d,h,lim in ((-32,-58.5,G,5,3.6,3.2,.2),(-31.6,-58.3,G+3.2,4.2,3,2.4,.3),(-26,-59.1,G,4.4,4.4,4,.2),(-37.4,-57.9,G,3.6,3,2.2,.4)): a=q.uniform(-lim,lim); c=[(x+X*math.cos(a)-Y*math.sin(a),y+X*math.sin(a)+Y*math.cos(a)) for X,Y in rect(-a_/2-.05,a_/2+.05,-d/2-.05,d/2+.05)]; body('yard',[(*p,z) for p in c],[(*p,z+h) for p in c])
pole('whips',(-10.2,-57.4,G),(-10.2,-57.4,5.6),.75,None,5,'white'); d=V((math.cos(1.42),0,math.sin(1.42))); pole('whips',V((-10.2,-58.3,5)),V((-10.2,-58.3,5))+d*16,.3,None,3,'white'); pole('whips',(10,32,G),(10,32,36),.4,.28,5); body('whips',[(*p,.9) for p in rect(7.8,12.2,29.8,34.2)],[(*p,3.4) for p in rect(8.7,11.3,30.7,33.3)],tag='white'); [lamp(x,y,G,20,l,2) for x,y,l in B.YLAMPS]
# training ground
cube('climb',-47.5,-34.5,-3.55,-2.2,.9,13.0,shadow=True); [pole('whips',(x,-2,10),(x,2.5,G),.4,None,3,'wood') for x in (-47,-41,-35)]
for i in range(6):
    for k in (1,-1): c=(-33+k*1.8,-33+i*2.71+(k>0)*1.4); body('tyre',oc(*c,1.85,6,G),oc(*c,1.85,6,G+1.25))
for i in range(2): y=-46+5*i; pole('whips',(-44.5,y,3.2+.9*i),(-35.5,y,3.2+.9*i),.62,None,4,'wood'); [pole('whips',(x,y,G),(x,y,3.9+.9*i),.4,None,3,'wood') for x in (-43.9,-36.1)]
pole('whips',(-31.5,-44,3),(-18.8,-44,3),.62,None,4,'wood'); [pole('whips',(x,-45.3,G),(x,-44,2.8),.3,None,3,'wood') for x in (-30.5,-20)]; [pole('whips',(x,-42.7,G),(x,-44,2.8),.3,None,3,'wood') for x in (-30.5,-20)]
# --- flat see-through pictures: name, four corners (lower left, lower right, upper right, upper left, seen from the front)
def cut(k,q,back=None): q=[V(p) for p in q]; CUTS.append((k,[tuple(p) for p in q])); CUTS.append((back or k,[tuple(q[i]) for i in (1,0,3,2)]))
def cutx(k,x,z,w0,w1,h,y,back=None): cut(k,[(x-w0,y,z),(x+w1,y,z),(x+w1,y,z+h),(x-w0,y,z+h)],back)
if DMG<2: [cut('net',[(-33,-6+s*4.2,G),(-19,-6+s*4.2,G),(-19,-6,G+13.2),(-33,-6,G+13.2)]) for s in (-1,1)]
[cut('bars',[(-42.5+k*2.2,-36.5,G),(-42.5+k*2.2,-15.5,G),(-42.5+k*2.2,-15.5,G+9),(-42.5+k*2.2,-36.5,G+9)]) for k in (1,-1)]; cut('bartop',[(-45,-36.5,9.6),(-40,-36.5,9.6),(-40,-15.5,9.6),(-45,-15.5,9.6)])
cut('wiretop',[(-28.8,-36.8,3.55),(-19.2,-36.8,3.55),(-19.2,-19.2,3.55),(-28.8,-19.2,3.55)]); [cut('wire',[(-24+k*4.5,-36.8,G),(-24+k*4.5,-19.2,G),(-24+k*4.5,-19.2,G+2.9),(-24+k*4.5,-36.8,G+2.9)]) for k in (1,-1)]
cutx('badge',-1,G,6.3,6.3,12.8,33,'badgeb')
q=random.Random(5)
for i in range(4):
    x=18+w*(i+.5)
    for j,t in enumerate((.45,.70,.93)):
        y=-6+(42+6)*t; u=q.random()
        if u<(0,.2,.5)[DMG]: continue
        if (i+j)%3==2: cutx('bull',x,G,2.8,2.8,6.5,y,'bullb')
        else: cutx('man'+('g' if (i+j)%2 else 't'),x+(.6 if j%2 else -.6),G,1.8,1.8,7.4,y,'manb')
# tiles of the see-through picture, 1024 x 512: name -> place (x,y,w,h), frame (x0,z0,x1,z1), from behind, what to draw
def net_(Q): [beam(Q,(x,0,0),(x,0,13.2),.42,'woodd',8) for x in (-6,6)]; beam(Q,(-6.9,0,12.8),(6.9,0,12.8),.42,'wood',8); [beam(Q,(-6+1.2*i,0,.4),(-6+1.2*i,0,12.8),.20,'rope',5) for i in range(1,10)]; [beam(Q,(-6,0,.4+1.38*i),(6,0,.4+1.38*i),.20,'rope',5) for i in range(1,9)]
def bars_(Q): [beam(Q,(x,0,0),(x,0,8.6),.36,'yel',8) for x in (-10,0,10)]; beam(Q,(-10.3,0,8.5),(10.3,0,8.5),.34,'yel',8)
def bartop_(Q): [beam(Q,(-10.3,0,z),(10.3,0,z),.34,'yel',8) for z in (.3,4.7)]; [beam(Q,(-10+20*i/12,0,.3),(-10+20*i/12,0,4.7),.24,'steel',6) for i in range(13)]
def wire_(Q): [beam(Q,(-8.5+4.25*i,0,0),(-8.5+4.25*i,0,2.7),.26,'woodd',6) for i in range(5)]; [beam(Q,(-8.5,0,z),(8.5,0,z),.13,'dsteel',5) for z in (1.3,2.55)]
def wiretop_(Q): [beam(Q,(-8.5+17*i/8,0,.3),(-8.5+17*i/8,0,9.3),.14,'dsteel',5) for i in range(9)]; [beam(Q,(-8.5+4.25*(i+a),0,z0),(-8.5+4.25*(i+b),0,z1),.13,'dsteel',5) for i in range(4) for z0,z1 in ((.3,4.8),(4.8,9.3)) for a,b in ((0,1),(1,0))]; [beam(Q,(-8.5+4.25*i,0,z),(-8.5+4.25*i,.2,z),.4,'woodd',6) for i in range(5) for z in (.5,4.8,9.1)]
TILE=dict(net=((0,0,300,283),(-7,0,7,13.2),0,net_),badge=((304,0,240,244),(-6.3,0,6.3,12.8),0,lambda Q:B.shield(Q,0,0,0)),badgeb=((548,0,240,244),(-6.3,0,6.3,12.8),1,lambda Q:B.shield(Q,0,0,0)),
  bars=((304,248,400,172),(-10.5,0,10.5,9),0,bars_),bartop=((304,424,368,88),(-10.5,0,10.5,5),0,bartop_),wiretop=((708,248,316,172),(-8.8,0,8.8,9.6),0,wiretop_),wire=((676,424,348,58),(-8.8,0,8.8,2.9),0,wire_),
  mang=((0,287,72,148),(-1.8,0,1.8,7.4),0,lambda Q:B.man(Q,0,0,0,1,'green')),mant=((76,287,72,148),(-1.8,0,1.8,7.4),0,lambda Q:B.man(Q,0,0,0,1,'tan')),manb=((152,287,72,148),(-1.8,0,1.8,7.4),1,lambda Q:B.man(Q,0,0,0,1,'green')),bull=((792,0,112,130),(-2.8,0,2.8,6.5),0,lambda Q:B.bull(Q,0,0,0)),bullb=((908,0,112,130),(-2.8,0,2.8,6.5),1,lambda Q:B.bull(Q,0,0,0)))
def tiles(S,ml,snow):
    A=np.zeros((512,1024,4),'f4'); keep=(S.render.resolution_x,S.render.resolution_y,S.cycles.samples); S.render.film_transparent=True; S.cycles.samples=12; r=S.render.image_settings; r.file_format='PNG'; r.color_mode='RGBA'; r.color_depth='16'; U={}; S.view_settings.view_transform='Raw'
    c=bpy.data.objects.new('tc',bpy.data.cameras.new('tc')); S.collection.objects.link(c); c.data.type='ORTHO'; S.camera=c
    for k,((x,y,w,h),(x0,z0,x1,z1),b,f) in TILE.items():
        Q=B.Camp(); n=len(real.TEXT); f(Q); del real.TEXT[n:]; o=obj(Q.hi,'tile',ml,38); S.render.resolution_x,S.render.resolution_y=w,h; m=((x0+x1)/2,0,(z0+z1)/2); c.data.ortho_scale=max(x1-x0,z1-z0); c.location=(m[0],60 if b else -60,m[2]); c.rotation_euler=(math.pi/2,0,math.pi if b else 0); p=f'{out}_tile.png'; S.render.filepath=p; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); A[y:y+h,x:x+w]=a.reshape(h,w,4)[::-1]; bpy.data.images.remove(im); bpy.data.objects.remove(o); U[k]=(x/1024,1-(y+h)/512,(x+w)/1024,1-y/512)
    os.remove(p); S.render.film_transparent=False; S.render.resolution_x,S.render.resolution_y,S.cycles.samples=keep; return {f'cut{snow}':A,'tilek':np.array([*U]),'tileu':np.array([*U.values()],'f4')}
# --- night
for w_ in (0,1,3): [shine('win',[onq(DQ[w_],u+a*(.13 if w_==0 else .1),v+b*.15,.95) for a,b in ((0,0),(1,0),(1,1),(0,1))],.75) for u,v in B.DW[w_]]
for x,y,h,l in B.TOWERS: shine('win',[(x-4.6,y-6.3,G+h+3.8),(x+4.6,y-6.3,G+h+3.8),(x+4.6,y-6.3,G+h+7),(x-4.6,y-6.3,G+h+7)])
for x,y,r in ((26,-2,11),(-2,24,12),(0,-62,11),(19,-38,9),(-33,-20,12)): shine('spot',[(x-r,y-r,1.2),(x+r,y-r,1.2),(x+r,y+r,1.2),(x-r,y+r,1.2)])
for a,b in ((1.2,0),(0,1.2)): shine('red',[(46-a,59-b,27),(46+a,59+b,27),(46+a,59+b,29.4),(46-a,59-b,29.4)])
# --- ruins: what leans or lies
if DMG==2:
    q=random.Random(21); P.g='rubble'
    for x,y,k in ((-50,3,9),(50,-9,7),(-30,8,4),(-52,44,3),(8,-55,3),(30,-20,3)):
        for _ in range(k):
            X,Y,r_=x+q.uniform(-5,5),y+q.uniform(-7,7),q.uniform(.9,2.6); X=min(max(X,-52),52); A=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*math.pi*i/5+q.uniform(-.3,.3) for i in range(5))]; C=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in A]; body('rubble',A,C); P.loft([A,C],mat='conc2',bevel=.1)
def lean(names,sh,at,axis,deg):
    tilt(names,at,axis,deg); M_=Matrix.Translation(at)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-V(at))
    for i in sh: SH[i]=tuple([M_@V(p) for p in r] for r in SH[i])
if DMG: lean(['shedroof'],[SR],(18,-10.8,12),'Y',(0,3,11)[DMG])
if DMG==2: lean(['tower2'],SHT['tower2'],(-52,59,G),'Y',-5); del LO['shedpole']
CAMS=dict(front=((0,1,10),(-100,-204,130),49),back=((0,0,12),(104,200,138),49),top=((0,-1,8),(0,-214,198),53),near=((-20,-20,6),(-80,-120,90),49))
if __name__=='__main__': run(CAMS[os.environ.get('VIEW','front')],pair=dict(shedpole=None),dens=dict(slab=.8,wall=.8,berm=.7),tiles=tiles)
