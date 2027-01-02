"""Shared half of the game versions of buildings: detailed pieces, light pieces, shadow bodies, and the baking of one picture (from gameb.py).
Runs inside Blender: blender -b --factory-startup --python <building>.py -- <ok|hurt|dead> <out prefix> <size> [lo|hi|snow|shape]"""
import sys, os, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import real; from real import *; from mathutils import Matrix
state,out,size,*rest=sys.argv[sys.argv.index('--')+1:]; size=int(size); T0=time.time(); DMG={'ok':0,'hurt':1,'dead':2}[state]; rnd=random.Random(11)
class Game(P_):
    """detailed shapes go to the piece named in g; thin things and see-through things are left out, the light model has them as shapes of its own"""
    def __init__(s): s.parts={}; s.g='slab'; s.tg=[]
    def meshes(s): return [p.hi for p in s.parts.values()]
    def add(s,pts,faces,mat='conc',**k):
        if mat=='mesh' or s.g in ('net','thin','cut'): return
        k['lo']=False; k['hi']=True; k.setdefault('bevel',.12); Part.add(s.parts.setdefault(s.g,Part()),pts,faces,mat=mat,**k)
P=Game(); none=lambda *a,**k:None; G=1.0; LO={}; SH=[]; RAIL=[]; TEAM=[]; GLOW=[]; CUTS=[]; INS=.05
def text(s,at,size,mat='mark',rot=(0,0,0)):
    if P.g not in ('net','thin','cut'): real.TEXT.append((s,at,size,mat,rot)); P.tg.append(P.g)
def wall(x0,x1,y0,y1,z0,z1,i): lo,hi=rect(x0,x1,y0,y1),rect(x0,x1,y0,y1,i); return [((*lo[k],z0),(*lo[(k+1)%4],z0),(*hi[(k+1)%4],z1),(*hi[k],z1)) for k in range(4)]
def hole(g_,q,u,v,r):
    """a shell hole: dark inside, broken edge, bent steel bars"""
    P.g=g_; L=(V(q[1])-V(q[0])).length; K=(V(q[3])-V(q[0])).length; n=11; R=[r*rnd.uniform(.65,1.2) for _ in range(n)]; at=lambda f,e:[onq(q,u+R[i]*f*math.cos(2*math.pi*i/n)/L,v+R[i]*f*math.sin(2*math.pi*i/n)/K,e) for i in range(n)]
    P.loft([at(1.35,.6),at(1.25,.95)],mat='conc2',bevel=.1); P.loft([at(1,.7),at(.95,1.12)],mat='black',bevel=0)
    for i in range(0,n,2): a=onq(q,u+R[i]*.95*math.cos(2*math.pi*i/n)/L,v+R[i]*.95*math.sin(2*math.pi*i/n)/K,1.2); b=onq(q,u+R[i]*.35*math.cos(2*math.pi*i/n+.5)/L,v+R[i]*.35*math.sin(2*math.pi*i/n+.5)/K,1.25); beam(P,a,b,.14,'rust',6)
def poly(g_,F,cen=None,inside=False,smooth=False,tag=''):
    """faces (lists of points), turned away from cen"""
    p=LO.setdefault(g_,Part()); bm=p.lo
    for f in F:
        f=[V(q) for q in f]; n=sum(((f[i]-f[0]).cross(f[i+1]-f[0]) for i in range(1,len(f)-1)),V((0,0,0)))
        if cen is not None and (n.dot(sum(f,V((0,0,0)))/len(f)-V(cen))<0)!=inside: f=f[::-1]
        if tag not in p.tags: p.tags.append(tag)
        vs=[bm.verts.new(q) for q in f]
        for i in range(1,len(f)-1): a=bm.faces.new((vs[0],vs[i],vs[i+1])); a.smooth=smooth; a[p.lay]=p.tags.index(tag)
def body(g_,A,B,top=True,bot=False,shadow=False,skip=(),tag='',smooth=False,C=None):
    """a solid between two outlines; shadow: also a slightly smaller closed one that only throws the shadow"""
    A,B=[V(p) for p in A],[V(p) for p in B]; n=len(A); cen=sum(A+B,V((0,0,0)))/(2*n); F=[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n) if i not in skip]+([B] if top else [])+([A] if bot else [])
    if g_: poly(g_,F,cen,tag=tag,smooth=smooth)
    if shadow: s=[p-V([math.copysign(min(INS,abs(d)),d) for d in p-cen]) for p in A+B]; SH.append((s[:n],s[n:]))
def cube(g_,x0,x1,y0,y1,z0,z1,**k): R_=rect(x0,x1,y0,y1); body(g_,[(*p,z0) for p in R_],[(*p,z1) for p in R_],**k)
def tray(g_,out_,in_,zt,zf,holes=None):
    """top of a building: rim, inner side of the rim, floor (holes: what stands on the floor and hides it)"""
    o,i=rect(*out_),rect(*in_); c=(sum(p[0] for p in i)/4,sum(p[1] for p in i)/4,zt+50); poly(g_,[[(*o[k],zt),(*o[(k+1)%4],zt),(*i[(k+1)%4],zt),(*i[k],zt)] for k in range(4)],(0,0,-999)); poly(g_,[[(*i[k],zt),(*i[(k+1)%4],zt),(*i[(k+1)%4],zf),(*i[k],zf)] for k in range(4)],c,inside=True)
    x0,x1,y0,y1=in_
    if holes: a,b,c_,d=holes; Q=[(x0,x1,y0,c_),(x0,x1,d,y1),(x0,a,c_,d),(b,x1,c_,d)]
    else: Q=[in_]
    poly(g_,[[(*p,zf) for p in rect(*q)] for q in Q],(0,0,-999))
def onwall(g_,q,u0,u1,v0,v1,e0,e1): c=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; body(g_,[onq(q,u,v,e0) for u,v in c],[onq(q,u,v,e1) for u,v in c])
def tub(A,B,k,R,zt,zf): SH.append((A,B,[(*p,zt-.12) for p in rect(*R,k)],[(*p,zf-.3) for p in rect(*R,k)]))
def block_lo(g_,x0,x1,y0,y1,z0,z1,i,zt,thick=.75,**k):
    f=i/(z1-z0); e=thick*math.sqrt(1+f*f); a=rect(x0,x1,y0,y1,-e); b=rect(x0,x1,y0,y1,-e+f*(zt-z0)); body(g_,[(*p,z0-.1) for p in a],[(*p,zt) for p in b],top=False,**k); j=-e+f*(zt-z0); tub([(*p,z0) for p in rect(x0,x1,y0,y1,-e+INS)],[(*p,zt-.12) for p in rect(x0,x1,y0,y1,j+INS)],j+.95,(x0,x1,y0,y1),zt,z1); return (x0+j,x1-j,y0+j,y1-j)
def oc(x,y,r,n,z,a=.5): return [(x+r*math.cos(2*math.pi*(i+a)/n),y+r*math.sin(2*math.pi*(i+a)/n),z) for i in range(n)]
def pole(g_,a,b,w,w2=None,n=4,tag='pole'): a,b=V(a),V(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); k=d.cross(u); R=lambda p,s:[p+(u*math.cos(2*math.pi*i/n)+k*math.sin(2*math.pi*i/n))*s for i in range(n)]; body(g_,R(a,w),R(b,w if w2 is None else w2),top=False,tag=tag)
def lamp(x,y,z,h,a,n):
    pole('lamps',(x,y,z),(x,y,z+h),.36,None,3); d=V((*a,0)).normalized(); s=V((-d.y,d.x,0))*(n*1.05); m=V((x,y,z+h)); body('lamps',[m-s+d*.3+V((0,0,-.6)),m+s+d*.3+V((0,0,-.6)),m+s+d*1.5+V((0,0,-1.1)),m-s+d*1.5+V((0,0,-1.1))],[m-s+d*.5+V((0,0,.6)),m+s+d*.5+V((0,0,.6)),m+s+d*1.7+V((0,0,.1)),m-s+d*1.7+V((0,0,.1))],bot=True,tag='lampface')
def shine(k,q,p=1):
    if rnd.random()<(1,.45,0)[DMG]*p: GLOW.append((k,[tuple(v) for v in q]))
def tilt(names,at,axis,deg):
    M_=Matrix.Translation(at)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-V(at))
    for n in names:
        for bm in (LO[n].lo if n in LO else None,P.parts[n].hi if n in P.parts else None):
            if bm: bm.transform(M_)
GLASS=[(.10,.135,.165,1),(.16,.21,.26,1)]                        # window glass: near the ground, high up
CLEAR=[]                                                        # x0 x1 y0 y1 on the ground where the snow is ploughed away (runways)
def bakeize(mats,snow):
    for name,m in mats.items():
        N,K=m.node_tree.nodes,m.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); O=next(n for n in N if n.type=='OUTPUT_MATERIAL')
        def nd(t,**k): n=N.new(t); [setattr(n,a,b) for a,b in k.items()]; return n
        def put(s,v): K.new(v,s) if hasattr(v,'node') else setattr(s,'default_value',v)
        def ma(op,a,b=None,c=None,clamp=False): n=nd('ShaderNodeMath',operation=op,use_clamp=clamp); [put(n.inputs[i],v) for i,v in enumerate((a,b,c)) if v is not None]; return n.outputs[0]
        def mix(f,a,b,mode='MIX'): n=nd('ShaderNodeMix',data_type='RGBA',blend_type=mode); [put(s,v) for s,v in zip([i for i in n.inputs if i.enabled],(f,a,b))]; return [x for x in n.outputs if x.enabled][0]
        E=nd('ShaderNodeEmission')
        if name=='lamp': E.inputs[0].default_value=(.95,.88,.68,1); K.new(E.outputs[0],O.inputs[0]); continue
        link=B.inputs['Base Color'].links; c=link[0].from_socket if link else B.inputs['Base Color'].default_value; geo=nd('ShaderNodeNewGeometry'); sep=nd('ShaderNodeSeparateXYZ'); K.new(geo.outputs['Position'],sep.inputs[0]); nn=nd('ShaderNodeSeparateXYZ'); K.new(geo.outputs['Normal'],nn.inputs[0]); up=nn.outputs[2]
        def noise(s,d,off=0): a=nd('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); K.new(geo.outputs['Position'],a.inputs[0]); a.inputs[1].default_value=(s,s,s); a.inputs[2].default_value=(off,off,off); n=nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=d; K.new(a.outputs[0],n.inputs['Vector']); return n.outputs[0]
        def step(v,a,b): n=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); put(n.inputs[0],v); n.inputs[1].default_value=a; n.inputs[2].default_value=b; return n.outputs[0]
        def ao(d): n=nd('ShaderNodeAmbientOcclusion',samples=4); n.inputs['Distance'].default_value=d; return n.outputs['AO']
        def plough(sn):
            for x0,x1,y0,y1 in CLEAR:
                X,Y=(ma('ADD',sep.outputs[i],ma('MULTIPLY',ma('SUBTRACT',noise(.12,4,31+i),.5),9)) for i in (0,1)); k=ma('LESS_THAN',sep.outputs[2],1.6)
                for v in (step(X,x0-1.5,x0+1.5),ma('SUBTRACT',1,step(X,x1-1.5,x1+1.5)),step(Y,y0-1.5,y0+1.5),ma('SUBTRACT',1,step(Y,y1-1.5,y1+1.5))): k=ma('MULTIPLY',k,v)
                sn=ma('MULTIPLY',sn,ma('SUBTRACT',1,ma('MULTIPLY',k,.93)))
            return sn
        al=B.inputs['Alpha'].links
        if al: under=(.255,.235,.195,1); under=mix(ma('GREATER_THAN',sep.outputs[2],20),under,(.062,.060,.056,1)) if name.startswith('mark') else under; c=mix(al[0].from_socket,under,c)
        if name=='team': c=mix(0,(.23,.22,.20,1),c)
        if name=='glass': c=mix(step(sep.outputs[2],0,45),*GLASS)
        if DMG: k=DMG/2; so=step(noise(.055,7,40),.60-.16*k,.74-.10*k); c=mix(ma('MULTIPLY',so,.55+.35*k),c,(.016,.014,.013,1)); c=mix(ma('MULTIPLY',step(noise(.35,7,90),.55,.72),.25+.3*k),c,(.045,.038,.032,1))
        a=ao(13); f=ma('ADD',.45,ma('MULTIPLY',ma('POWER',a,1.1),.55)); bl=B.inputs['Normal'].links
        if snow: sn=ma('MULTIPLY',ma('MULTIPLY',step(up,.35,.85),step(ma('ADD',noise(.10,6,7),ma('MULTIPLY',a,.25)),.53,.70)),step(a,.25,.55)); sn=plough(sn) if CLEAR else sn; c=mix(ma('MULTIPLY',sn,.94),c,(.36,.385,.43,1))
        if bl and bl[0].from_node.type=='BUMP':
            L=(-.42,-.52,.74); d=[]
            for v in (bl[0].from_socket,geo.outputs['Normal']): q=nd('ShaderNodeVectorMath',operation='DOT_PRODUCT'); K.new(v,q.inputs[0]); q.inputs[1].default_value=L; d.append(q.outputs['Value'])
            f=ma('MULTIPLY',f,ma('MINIMUM',ma('MAXIMUM',ma('ADD',1,ma('MULTIPLY',ma('SUBTRACT',d[0],d[1]),.40)),.70),1.25))
        K.new(c,E.inputs[0]); put(E.inputs[1],f); K.new(E.outputs[0],O.inputs[0])
def tiler(TS,TILE,new):
    """-> tiles(...) for run: paints the flat see-through pictures of TILE: name -> (place in the picture, x0 z0 x1 z1 of what is painted, seen from behind?, builder); new: makes an empty shape"""
    def tiles(S,ml,snow):
        TW_,TH=TS; A=np.zeros((TH,TW_,4),'f4'); keep=(S.render.resolution_x,S.render.resolution_y,S.cycles.samples); S.render.film_transparent=True; S.cycles.samples=12; r=S.render.image_settings; r.file_format='PNG'; r.color_mode='RGBA'; r.color_depth='16'; U={}; S.view_settings.view_transform='Raw'; p=f'{out}_tile.png'
        c=bpy.data.objects.new('tc',bpy.data.cameras.new('tc')); S.collection.objects.link(c); c.data.type='ORTHO'; c.data.clip_end=900; S.camera=c
        for k,((x,y,w,h),(x0,z0,x1,z1),b,f) in TILE.items():
            Q_=new(); f(Q_); o=obj(Q_.hi,'tile',ml,38); S.render.resolution_x,S.render.resolution_y=w,h; e=((z1-z0)/h)/((x1-x0)/w); S.render.pixel_aspect_x,S.render.pixel_aspect_y=(1,e) if e>=1 else (1/e,1)
            xa,xb=(-x1,-x0) if b else (x0,x1); c.data.sensor_fit='HORIZONTAL'; c.data.ortho_scale=x1-x0; c.location=((xa+xb)/2,300 if b else -300,(z0+z1)/2); c.rotation_euler=(math.pi/2,0,math.pi if b else 0); S.render.filepath=p; bpy.ops.render.render(write_still=True)
            im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); A[y:y+h,x:x+w]=a.reshape(h,w,4)[::-1]; bpy.data.images.remove(im); bpy.data.objects.remove(o); U[k]=(x/TW_,1-(y+h)/TH,(x+w)/TW_,1-y/TH)
        os.remove(p); S.render.film_transparent=False; S.render.pixel_aspect_x=S.render.pixel_aspect_y=1; S.render.resolution_x,S.render.resolution_y,S.cycles.samples=keep; return {f'cut{snow}':A,'tilek':np.array([*U]),'tileu':np.array([*U.values()],'f4')}
    return tiles
def shadow_(): return np.array([np.array(p)[[i,j,k]] for a in SH for p in [[q[:] for r_ in a for q in r_]] for m in [len(a[0])] for (i,j,k) in [t for L in range(len(a)-1) for i in range(m) for t in ((L*m+i,L*m+(i+1)%m,(L+1)*m+(i+1)%m),(L*m+i,(L+1)*m+(i+1)%m,(L+1)*m+i))]+[(0,i+1,i) for i in range(1,m-1)]+[((len(a)-1)*m,(len(a)-1)*m+i,(len(a)-1)*m+i+1) for i in range(1,m-1)]])
def run(cam,pair=None,dens=None,cage=None,tiles=None):
    """cam: for the quick views; pair: light piece -> detailed piece, or several of them; dens: share of the picture; cage: how far outside the painting starts; tiles: see-through pictures"""
    if rest==['shape']: f=f'{out}_{state}.npz'; D=dict(np.load(f)); D['shadow']=shadow_(); np.savez_compressed(f,**D); print('shadow',D['shadow'].shape); return
    bpy.ops.wm.read_factory_settings(use_empty=True) if 0 else [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=4 if size>2048 else 10; S.cycles.use_denoising=False; S.view_settings.view_transform='Raw'; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('THREADS','3'))
    mats=look(); ml=list(mats.values())
    for g_,(s,at,size_,mat,rot) in zip(P.tg,real.TEXT):
        c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size_; c.align_x=c.align_y='CENTER'; c.extrude=.03; o=bpy.data.objects.new('t',c); S.collection.objects.link(o); o.location=at; o.rotation_euler=rot; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); [setattr(p,'material_index',list(mats).index(mat)) for p in me.polygons]; P.parts[g_].hi.from_mesh(me); bpy.data.objects.remove(o)
    PAIR=dict(pair or {},lamps=None,whips=None); hi={n:obj(p.hi,'hi_'+n,ml,38) for n,p in P.parts.items()}; lo={n:obj(p.lo,n,[],50) for n,p in LO.items()}
    print('light',sum(len(p.lo.faces) for p in LO.values()),{n:len(p.lo.faces) for n,p in LO.items()},'shadow',sum(2*len(a[0])*(len(a)-1)+2*len(a[0])-4 for a in SH),'hi',sum(len(p.hi.faces) for p in P.parts.values()),f'{time.time()-T0:.0f}s',flush=True)
    if rest: 
        S.view_settings.view_transform='Standard'; [setattr(h,'hide_render',True) for h in hi.values()] if 'lo' in rest else bakeize(mats,'snow' in rest); cl=bpy.data.materials.new('clay'); cl.use_nodes=True; n=cl.node_tree.nodes; E=n.new('ShaderNodeEmission'); g_=n.new('ShaderNodeNewGeometry'); mu=n.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY_ADD'; cl.node_tree.links.new(g_.outputs['Normal'],mu.inputs[0]); mu.inputs[1].default_value=(.35,.35,.35); mu.inputs[2].default_value=(.5,.5,.5); cl.node_tree.links.new(mu.outputs[0],E.inputs[0]); bf=n.new('ShaderNodeMix'); bf.data_type='RGBA'; i=[q for q in bf.inputs if q.enabled]; cl.node_tree.links.new(g_.outputs['Backfacing'],i[0]); cl.node_tree.links.new(mu.outputs[0],i[1]); i[2].default_value=(1,0,0,1); cl.node_tree.links.new([q for q in bf.outputs if q.enabled][0],E.inputs[0]); cl.node_tree.links.new(E.outputs[0],next(q for q in n if q.type=='OUTPUT_MATERIAL').inputs[0])
        for o in lo.values(): o.data.materials.append(cl); o.hide_render='lo' not in rest
        S.render.resolution_x,S.render.resolution_y=1100,690; shoot(S,*cam,f'{out}_{state}_{rest[0]}.jpg'); print('VIEW',f'{time.time()-T0:.0f}s'); sys.exit()
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in lo.values()]; bpy.context.view_layer.objects.active=next(iter(lo.values())); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.001) ; bpy.ops.uv.smart_project(angle_limit=.9,island_margin=.001,area_weight=.2,correct_aspect=True,scale_to_bounds=False); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
    for n,o in lo.items():
        me=o.data; uv=me.uv_layers.active.data; tg=np.empty(len(me.polygons),'i4'); me.attributes['tag'].data.foreach_get('value',tg); nm=LO[n].tags
        for p in me.polygons:
            k={'pole':0,'white':0,'lampface':0,'wood':0,'small':.45}.get(nm[tg[p.index]],(dens or {}).get(n,1.0)); k=0 if n=='whips' else k*(.15 if p.normal.z<-.9 else 1)
            for l in p.loop_indices: uv[l].uv*=k
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=3/size,margin_method='FRACTION',rotate=True,rotate_method='AXIS_ALIGNED',shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT')
    res={}
    for n,o in lo.items():
        me=o.data; c=np.empty(len(me.loops)*3,'f4'); me.corner_normals.foreach_get('vector',c); u=np.empty(len(me.loops)*2,'f4'); me.uv_layers.active.data.foreach_get('uv',u); tg=np.empty(len(me.polygons),'i4'); me.attributes['tag'].data.foreach_get('value',tg); res.update({n+'_v':np.array([me.vertices[l.vertex_index].co[:] for l in me.loops]).reshape(-1,3,3),n+'_n':c.reshape(-1,3,3),n+'_uv':u.reshape(-1,3,2),n+'_tag':np.array(LO[n].tags)[tg]})
    S.render.bake.use_selected_to_active=True; S.render.bake.margin=4; S.render.bake.use_clear=False; S.render.bake.margin_type='EXTEND'; blank=bpy.data.materials.new('blank'); blank.use_nodes=True; bn=blank.node_tree.nodes.new('ShaderNodeTexImage'); blank.node_tree.nodes.active=bn
    for o in lo.values(): o.data.materials.clear(); o.data.materials.append(blank); o.hide_render=True; o.visible_shadow=False     # the light model must not darken the detail that lies under it
    for snow in (0,1):
        if snow: mats=look(); [h.data.materials.__setitem__(i,m) for h in hi.values() for i,m in enumerate(mats.values())]
        bakeize(mats,snow); img=bpy.data.images.new(f'b{snow}',size,size,alpha=True,float_buffer=True); img.colorspace_settings.name='Non-Color'; img.pixels.foreach_set(np.zeros(size*size*4,'f4')); bn.image=img
        for n,o in lo.items():
            src=PAIR.get(n,n); src=src if src is None or isinstance(src,tuple) else (src,)
            if src is None or src[0] not in hi: continue
            S.render.bake.cage_extrusion=(cage or {}).get(n,1.5)
            for h in hi.values(): h.select_set(any(h is hi.get(q) for q in src))
            for q in lo.values(): q.select_set(q is o)
            o.hide_render=False; bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='EMIT'); o.hide_render=True
        if tiles: [h.__setattr__('hide_render',True) for h in hi.values()]; res.update(tiles(S,ml if not snow else list(mats.values()),snow)); [h.__setattr__('hide_render',False) for h in hi.values()]
        px=np.empty(size*size*4,'f4'); img.pixels.foreach_get(px); res[f'img{snow}']=px.reshape(size,size,4)[::-1].astype('f2'); print('baked',snow,f'{time.time()-T0:.0f}s',flush=True)
    res.update(shadow=shadow_(),team=np.array([[q[:] if hasattr(q,'x') else q for q in f] for f in TEAM],'f4'),rail=np.array([(*a,*b,h) for a,b,h in RAIL],'f4'),glow=np.array([q for _,q in GLOW],'f4').reshape(-1,4,3),glowk=np.array([k for k,_ in GLOW],'U8'),cutq=np.array([q for _,q in CUTS],'f4').reshape(-1,4,3),cutk=np.array([k for k,_ in CUTS],'U12'))
    np.savez_compressed(f'{out}_{state}.npz',**res); print('DONE',f'{time.time()-T0:.0f}s')
