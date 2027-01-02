"""The game's version of the American power plant (design d of powerplant.py, the original redrawn): a light model with all the detail painted into one picture.
Players build many of these, so it stays as light as it can. -> <out>_<state>.npz, see lowkit.py; exportpow.py makes the game's files at the original's size"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit; from lowkit import *; import barracks as B, industry as I, airfield as A, powerplant as PP; import bmesh
PI=math.pi; B.DMG=DMG; real.text=text; ALL=(0,0,-999); CX=-13
M.update(pad=('slab',(184,177,157),(160,152,133),.93,0),teal=('metal',(74,98,94),(122,84,48),.75,.1),tealp=('metal',(92,112,104),(78,92,70),.7,.08),pipe=('metal',(168,166,158),(138,135,126),.55,.2)); kit.MATS[:]=list(M)
for m_ in (PP,A,I,B): m_.text=text; [setattr(m_,k,none) for k in ('rail','flagpole','whip','light','worker','flood') if hasattr(m_,k)]
# what belongs to which piece; the thin lattices get a dark heart, so that they can be painted on plain boxes
_ds,_br,_py,_tr=PP.dashes,PP.bridge,PP.pylon,PP.truss
def in_(g_,f):
    def w(P,*a,**k): o=P.g; P.g=g_; f(P,*a,**k); P.g=o
    return w
def pylon_(P,x,y,h,w=1.5): bx(P,x-w+.35,x+w-.35,y-w+.35,y+w-.35,G,h,'black',0); _py(P,x,y,h,w)
def truss_(P,a,b,h,*k): a,b=V(a),V(b); bx(P,min(a.x,b.x)-.2,max(a.x,b.x)+.2,min(a.y,b.y),max(a.y,b.y),a.z+.2,a.z+h-.2,'black',0); _tr(P,a,b,h,*k)
PP.dashes=in_('slab',_ds); PP.bridge=in_('way',_br); PP.pylon=in_('pyl',pylon_); PP.truss=truss_; _tb=PP.turbine
def turbine_(P,x,y,z,r=6):
    """the ring belongs to the front, the wheel in it is a piece of its own: it turns in the game"""
    _tb(P,x,y,z,r); P.g='wheel'; hoop(P,(x,y,z),(0,-1,0),[(-3,r-.5),(.2,r-.5),(.2,r-1.0),(-3,r-1.0)],40,'dsteel'); _tb(P,x,y,z,r)
PP.turbine=in_('front',turbine_); PP.Camp=lambda:P; PP.d()
# --- light model
def F_(g_,q,cen=None,**k): poly(g_,[q],cen or ALL,**k)
def walls(g_,x0,x1,y0,y1,z0,z1,e=.5,sides=(0,1,2,3)):
    c=rect(x0-e,x1+e,y0-e,y1+e); m=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2); poly(g_,[[(*c[k],z0),(*c[(k+1)%4],z0),(*c[(k+1)%4],z1),(*c[k],z1)] for k in sides],m)
def flat_(g_,x0,x1,y0,y1,z): F_(g_,[(*p,z) for p in rect(x0,x1,y0,y1)])
def sh_(x0,x1,y0,y1,z0,z1): cube(None,x0,x1,y0,y1,z0,z1,shadow=True)
def arc(g_,m,w,rise,z,e0,e1,ax='x',n=6,ends=(0,1),t0=0,t1=PI):
    """curved roof with its ridge along ax; m, w: middle and half width; ends: which gables are closed"""
    f=lambda q,e:(e,q[0],q[1]) if ax=='x' else (q[0],e,q[1]); Q=[(m-w*math.cos(t0+(t1-t0)*i/n),z+rise*math.sin(t0+(t1-t0)*i/n)) for i in range(n+1)]; cen=f((m,z),(e0+e1)/2)
    poly(g_,[[f(Q[i],e0),f(Q[i],e1),f(Q[i+1],e1),f(Q[i+1],e0)] for i in range(n)],cen,smooth=True); poly(g_,[[f(q,(e0,e1)[k]) for q in Q] for k in ends],cen); k=lambda q:(m+(q[0]-m)*.94,z-.3+(q[1]-z)*.90); s=1 if e1>e0 else -1; SH.append(([V(f(k(q),e0+.5*s)) for q in Q],[V(f(k(q),e1-.5*s)) for q in Q]))
# ground
flat_('slab',-33.8,33.8,-44.8,44.8,G); R_=rect(-33.8,33.8,-44.8,44.8); poly('slab',[[(*R_[k],-.6),(*R_[(k+1)%4],-.6),(*R_[(k+1)%4],G),(*R_[k],G)] for k in range(4)],(0,0,-5),tag='small')
# hall: walls with the pipe bays, curved vents, pale upper hall
walls('side',-30,4,-9,26,.9,21.3); sh_(-30,4,-9,26,1,21); flat_('side',-30.5,4.5,-9.5,26.5,21.3)
for k in (1,-1): x=CX+k*17; c=x-k*9; arc('side',c,9.35,9.35,21.3,-7,24,'y',4,(0,1),*((PI/2,PI) if k>0 else (0,PI/2)))
walls('box',-22.5,-3.5,-8,25,21.3,43.7,.3); flat_('box',-22.8,-3.2,-8.3,25.3,43.7); sh_(-22.5,-3.5,-8,25,21,43.4); cube('box',-20.2,-13.8,16.3,21.7,43.6,46.9)
TEAM.extend([[(*c[k],39.8),(*c[(k+1)%4],39.8),(*c[(k+1)%4],40.9),(*c[k],40.9)] for c in [rect(-23.05,-2.95,-8.55,25.55)] for k in range(4)])
# green towers, turbine ring, pipe between them
for k in (1,-1): x=CX+k*13; walls('front',x-5.25,x+5.25,-20,-10,.9,26,.5); arc('front',x,6.1,2.6,26,-20.8,-9.2,'y',4); sh_(x-5.2,x+5.2,-20,-10,1,26)
q=[(CX-7.8,-16.6),(CX+7.8,-16.6)]; F_('front',[(*q[0],.9),(*q[1],.9),(*q[1],18.4),(*q[0],18.4)],(CX,0,9)); flat_('front',CX-7.8,CX+7.8,-16.6,-9,18.4); sh_(CX-7.5,CX+7.5,-16,-8,1,18)
ring=lambda r,y,n=12:[(CX+r*math.cos(2*PI*(i+.5)/n),y,9.6+r*math.sin(2*PI*(i+.5)/n)) for i in range(n)]; a_,b_,c_,d_=ring(7.0,-16.6),ring(6.6,-18.15),ring(5.2,-18.15),ring(5.2,-16.9); ins=(CX,-12,9.6)
poly('front',[[a_[i],a_[(i+1)%12],b_[(i+1)%12],b_[i]] for i in range(12)],ins,smooth=True); poly('front',[[b_[i],b_[(i+1)%12],c_[(i+1)%12],c_[i]] for i in range(12)],ins); WHEEL=(CX,-17.05,9.6); poly('wheel',[ring(5.25,-17.05)],ins)
pole('front',(CX-8.5,-14,25.5),(CX+8.5,-14,25.5),2.3,None,8,''); [body('front',[(CX+k*3.2+a,-13+b,18.3) for a,b in ((-1.3,-1.3),(1.3,-1.3),(1.3,1.3),(-1.3,1.3))],[(CX+k*3.2+a,-9+b,26) for a,b in ((-1.3,-1.3),(1.3,-1.3),(1.3,1.3),(-1.3,1.3))]) for k in (1,-1)]
# chimney: eight sides; in the ruin the upper half is gone
ST=(-27.5,37.5); TOPZ=65 if DMG<2 else 50; R8=lambda t:4.6*(1-.30*t); body('chim',oc(*ST,6.2,8,.9,0),oc(*ST,5.5,8,4.1,0)); t_=min((TOPZ-G)/55,1); body('chim',oc(*ST,4.7,8,4,0),oc(*ST,R8(t_)+.1,8,min(TOPZ,56),0),smooth=True,shadow=True)
if DMG<2: body('chim',oc(*ST,3.95,8,55.8,0),oc(*ST,4.05,8,65.8,0),shadow=True); body('chim',oc(*ST,5.5,8,54.9),oc(*ST,5.5,8,55.4),bot=True)
else: bm=P.parts['chim'].hi; bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>50.8+1.6*math.sin(3*math.atan2(v.co.y-37.5,v.co.x+27.5))],context='VERTS')
# block with the shield behind the hall
walls('crest',CX-10.5,CX+10.5,27,41,.9,15.2); arc('crest',34,8.3,3.4,15.2,CX-11.5,CX+11.5,'x',4); sh_(CX-10.5,CX+10.5,27,41,1,15); walls('crest',CX-5,CX+5,30,35,16,37.4,.35); flat_('crest',CX-5.35,CX+5.35,29.65,35.35,37.4); sh_(CX-5,CX+5,30,35,15,37); cube('crest',CX-2.3,CX+2.3,25,30,28.7,33.3)
# cable bridge with its posts and pylons
W_=[(-29.4,27.4),(-20.5,17),(-5.5,17),(15.5,8.5)]; N_=3 if DMG<2 else 2
for (xa,za),(xb,zb) in list(zip(W_,W_[1:]))[:N_]:
    d=V((xb-xa,0,zb-za)).normalized(); u=V((-d.z,0,d.x)); u=u if u.z>0 else -u; f=lambda x,z,h,s:(x+u.x*h,-34.5+s*2.95,z+u.z*h); body('way',[f(xa,za,-.9,-1),f(xb,zb,-.9,-1),f(xb,zb,-.9,1),f(xa,za,-.9,1)],[f(xa,za,1.2,-1),f(xb,zb,1.2,-1),f(xb,zb,1.2,1),f(xa,za,1.2,1)],bot=True,shadow=True)
if DMG==2:                                                   # the last span lies on the ground
    bm=P.parts['way'].hi; T_=Matrix.Translation(V((-2.5,1.5,1.9)))@Matrix.Rotation(-math.atan2(8.5,21),4,'Y')@Matrix.Translation(V((5.5,0,-17)))
    todo=set(bm.verts)
    while todo:                                              # every loose part that belongs to the last span
        part_=[todo.pop()]
        for v in part_:
            for e in v.link_edges:
                w=e.other_vert(v)
                if w in todo: todo.discard(w); part_.append(w)
        if sum(v.co.x for v in part_)/len(part_)>-4.5:
            for v in part_: v.co=T_@v.co
    c=[T_@V((x,y,z)) for z0,z1 in ((-.9,1.2),) for h in (z0,z1) for x,y,z in ((-5.5,-37.45,17+h),(15.5,-37.45,8.5+h),(15.5,-31.55,8.5+h),(-5.5,-31.55,17+h))]; body('way',c[:4],c[4:])
for j in (1,-1): cube('grid',-31.0,-29.0,-34.5+j*5-1,-34.5+j*5+1,.9,31.2,shadow=True)
cube('grid',-30.9,-29.1,-41,-28,26.9,30.4,bot=True); [pole('ins',(-30,-34.5+q,30.3),(-30,-34.5+q,33),.6,.08,4,'rust') for q in (-4,0,4)]
for k in (1,-1): cube('grid',CX+k*6.5-.8,CX+k*6.5+.8,-38.2,-30.8,15.4,16.8,bot=True); [cube('pyl',CX+k*6.5-1.3,CX+k*6.5+1.3,-34.5+j*2.6-1.3,-34.5+j*2.6+1.3,.9,15.5,shadow=True) for j in (1,-1)]
# transformer, pipe line, ribbed cabinet, fan box, switch house
bb=lambda n:(lambda a:(a.min(0),a.max(0)))(np.array([v.co[:] for v in P.parts[n].hi.verts]))
lo_,hi_=bb('line'); print('line',lo_.round(1).tolist(),hi_.round(1).tolist()); cube('line',lo_[0],hi_[0],lo_[1],-30.2,.9,8.4,shadow=True); [pole('ins',(20+q,-34.5,8.2),(20+q,-34.5,hi_[2]),.75,.1,4,'rust') for q in (-2.6,0,2.6)]; cube('line',16.8,23.2,-30.2,-8.8,.9,4.3)
walls('cab2',14,26,-9,2,.9,12.9,.4); flat_('cab2',13.6,26.4,-9.4,2.4,12.9); sh_(14,26,-9,2,1,12.6); cube('cab2',18.3,21.7,-10.7,-9.3,.9,9)
walls('duct',15.5,24.5,2.4,22.3,.9,9.9,.3,(1,2,3)); flat_('duct',15.2,24.8,2.4,22.3,9.9); sh_(15.5,24.5,2.5,22.5,1,9.6); cube('duct',4.4,15.3,12.9,15.1,4.9,7.1,bot=True)
walls('hut',10.5,30.5,22.5,40.5,.9,17.2,.3); arc('hut',31.5,10.1,4.3,17.2,9.5,31.5,'x',5); sh_(10.5,30.5,22.5,40.5,1,17); cube('hut',12.8,17.2,29.4,33.6,20,23.5)
[body('life',oc(x,y,1.2,6,.9),oc(x,y,1.1,6,4.3)) for x,y in ((9,-41),(11.4,-41.4),(10,-38.8))]; lamp(30,-41,G,17,(-.7,.7),3)
# --- damage on the detailed model
HB=wall(-22.5,-3.5,-8,25,21.3,43.7,0); SD=wall(-30,4,-9,26,G,21.3,0); HU=wall(10.5,30.5,22.5,40.5,G,17,0); CB=wall(14,26,-9,2,G,12.9,0); T1=wall(-5.25,5.25,-20,-10,G,26,0)
if DMG: [hole(*q) for q in (('box',HB[0],.80,.35,2.8),('box',HB[1],.62,.68,3.2),('hut',HU[1],.25,.5,2.6),('front',T1[0],.5,.75,2.6),('cab2',CB[1],.3,.5,2))]
if DMG==2: [hole(*q) for q in (('box',HB[1],.22,.60,4),('box',HB[3],.5,.6,4),('box',HB[2],.4,.6,3.6),('hut',HU[0],.6,.55,3.2),('hut',HU[1],.75,.55,3),('front',T1[1],.5,.55,2.8),('side',SD[1],.4,.35,3.4),('side',SD[3],.5,.35,3.4))]
if DMG==2:
    q=random.Random(21); P.g='rubble'
    for x,y,k in ((8,-22,4),(27,14,3),(-27,31,3),(6,33,3)):
        for _ in range(k): X,Y,r_=x+q.uniform(-3,3),y+q.uniform(-3,3),q.uniform(1,2.4); C=[(X+r_*q.uniform(.7,1.2)*math.cos(a),Y+r_*q.uniform(.7,1.2)*math.sin(a),.9) for a in (2*PI*i/5+q.uniform(-.3,.3) for i in range(5))]; D=[(X+(p[0]-X)*.55+q.uniform(-.3,.3),Y+(p[1]-Y)*.55,.9+r_*q.uniform(.5,1)) for p in C]; body('rubble',C,D); P.loft([C,D],mat='conc2',bevel=.1)
# --- night
for i in range(6):
    for x,s in ((4.9,1),(-30.9,-1)): y=-9+35*(i+.5)/6; i%3==1 and shine('win',[(x,y-s*.8,17.7),(x,y+s*.8,17.7),(x,y+s*.8,19.5),(x,y-s*.8,19.5)])
for i in range(3): y=-9+35*(i+.5)/3; shine('win',[(4.75,y-4,4),(4.75,y+4,4),(4.75,y+4,13),(4.75,y-4,13)],.7)
for x,y,r in ((-13,-28,13),(27,-26,10),(29,8,9)): shine('spot',[(x-r,y-r,1.15),(x+r,y-r,1.15),(x+r,y+r,1.15),(x-r,y+r,1.15)])
for x,y,z in ((-30,-34.5,33.4),)+(((-27.5,33,64),) if DMG<2 else ()):
    for a,b in ((1.3,0),(0,1.3)): shine('red',[(x-a,y-b,z-1.3),(x+a,y+b,z-1.3),(x+a,y+b,z+1.3),(x-a,y-b,z+1.3)])
# --- the worn, light colours of the chosen picture
_look=lowkit.look
def look_():
    ms=_look()
    for n,m in ms.items():
        N=m.node_tree.nodes; K=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); e=dict(redl=(.75,.045,.02),core=(.10,.85,.55) if DMG<2 else (.03,.05,.045),lit=(.42,.19,.055),winlit=(.42,.19,.055),cyan=(.05,.26,.85)).get(n)
        if not e and not b.inputs['Base Color'].links: e=b.inputs['Base Color'].default_value[:3]
        if e: q=N.new('ShaderNodeRGB'); q.outputs[0].default_value=(*e,1); K.new(q.outputs[0],b.inputs['Base Color']); continue
        L=b.inputs['Base Color'].links
        if not L: continue
        c=L[0].from_socket; g=N.new('ShaderNodeNewGeometry')
        for s,d,(a,z,lo,hi) in ((.14,9,(.38,.62,.90,1.05)),(.9,6,(.36,.64,.92,1.06))): t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=s; t.inputs['Detail'].default_value=d; t.inputs['Roughness'].default_value=.68; K.new(g.outputs['Position'],t.inputs['Vector']); r=N.new('ShaderNodeMapRange'); K.new(t.outputs[0],r.inputs[0]); [setattr(r.inputs[i+1],'default_value',x) for i,x in enumerate((a,z,lo,hi))]; w=N.new('ShaderNodeVectorMath'); w.operation='SCALE'; K.new(c,w.inputs[0]); K.new(r.outputs[0],w.inputs['Scale']); c=w.outputs[0]
        K.new(c,b.inputs['Base Color'])
    return ms
lowkit.look=look_; CAMS={k:v for k,v in PP.V_(1.04,(0,2,22)).items()}
if __name__=='__main__': run(CAMS[os.environ.get('VIEW','hero')],pair=dict(ins=None),dens=dict(slab=.8,crest=.75,line=.9),cage=dict(side=2.2,front=1.8,way=1.2,line=1.6,wheel=2.4,life=.6,pyl=.9,grid=1,chim=1.6,slab=1.0))
