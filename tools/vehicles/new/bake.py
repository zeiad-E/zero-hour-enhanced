"""blender -b --factory-startup --python bake.py -- <vehicle module> <out prefix> <size> <preview only 0|1>"""
import sys, os, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from kit import *; import importlib
mod,out,size,pre=sys.argv[sys.argv.index('--')+1:][:4]; size=int(size); t0=time.time(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=24; S.cycles.use_denoising=False; S.view_settings.view_transform='Raw'; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('THREADS','4'))
M_=importlib.import_module(mod); size=getattr(M_,'SIZE',size); P,TEAM,TREADS=(*M_.build(),{})[:3]; MAIN,SIDE,SEE=getattr(M_,'MAIN','CHASSIS'),getattr(M_,'SIDE',7.9),getattr(M_,'SEE',None); CAMO,PIX=getattr(M_,'CAMO',([(104,112,72),(62,74,54),(160,136,100)],.62)); mats=paint(dict(camo=CAMO,pix=PIX)); hi={n:obj(p.hi,'hi_'+n,mats) for n,p in P.items()}; NEAR=lambda n,m: m in SEE.get(n,()) if SEE is not None else n in('CHASSIS','BARREL01') and m=='TURRET01'
TR={}                                                    # the moving surface of the tracks: a strip, the picture runs along it
for n,(L,y0,y1) in TREADS.items():
    c=[sum(p[i] for p in L)/len(L) for i in (0,1)]; v,N,uv=[],[],[]; m=len(L); d=0
    for i in range(m):
        a,b=L[i],L[(i+1)%m]; e=math.dist(a,b)
        if e<1e-4: continue
        nn=[((L[(j+1)%m][1]-L[j-1][1]),-(L[(j+1)%m][0]-L[j-1][0])) for j in (i,(i+1)%m)]; nn=[(p[0]/math.hypot(*p),0,p[1]/math.hypot(*p)) for p in nn]; s0=-(d%4.1)*.244; s1=s0-e*.244; d+=e   # the picture runs backwards on the ground, forwards on top
        A,B,C,D=((a[0],y0,a[1]),(a[0],y1,a[1]),(b[0],y1,b[1]),(b[0],y0,b[1])); g=lambda p:V(p)
        q=[(A,nn[0],(s0,1)),(B,nn[0],(s0,0)),(C,nn[1],(s1,0)),(D,nn[1],(s1,1))]; o=V(nn[0]).dot((V(B)-V(A)).cross(V(C)-V(A)))>0
        for t in ((0,1,2),(0,2,3)) if o else ((0,2,1),(0,3,2)): v.append([q[j][0] for j in t]); N.append([q[j][1] for j in t]); uv.append([q[j][2] for j in t])
    TR.update({n+'_v':np.array(v,'f4'),n+'_n':np.array(N,'f4'),n+'_uv':np.array(uv,'f4')})
SH=(0,12)
print('light:',{n:len(p.lo.faces) for n,p in P.items()},'detailed:',{n:len(p.hi.faces) for n,p in P.items()},flush=True)
def cam(at,eye,fov=.5,res=(1100,800)):
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(c); c.location=eye; c.rotation_euler=(V(at)-V(eye)).to_track_quat('-Z','Y').to_euler(); c.data.angle=fov; S.camera=c; S.render.resolution_x,S.render.resolution_y=res
def shot(path): S.render.filepath=path; bpy.ops.render.render(write_still=True)
S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; S.world.node_tree.nodes['Background'].inputs[0].default_value=(.45,.38,.30,1)
if pre=='1':
    S.cycles.samples=10; HD=getattr(M_,'PREVIEW',lambda n:(0,0,0)); red=bpy.data.materials.new('r'); red.use_nodes=True; red.node_tree.nodes.clear(); e_=red.node_tree.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value=(.75,.08,.06,1); red.node_tree.links.new(e_.outputs[0],red.node_tree.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    for n,o in hi.items(): o.location=HD(n)
    for n,p in TEAM.items(): obj(p.lo,n,[red]).location=HD(n)
    pts=np.array([o.matrix_world@v.co+V(HD(o.name[3:])) for o in hi.values() for v in list(o.data.vertices)[::7]]); ct=(pts.min(0)+pts.max(0))/2; rr=np.linalg.norm(pts.max(0)-pts.min(0))
    for i,e in enumerate(((.68,.5,.5),(-.68,-.5,.55))): cam(ct,tuple(V(ct)+V(e).normalized()*rr*1.75),.5,(900,640)); shot(f'{out}_hi{i}.png')
    print('PREVIEW',f'{time.time()-t0:.0f}s'); sys.exit()
lo={}
for n,p in P.items():
    o=obj(p.lo,n,mats[:1]); me=o.data
    for f in me.polygons: f.material_index=0
    while len(me.materials)>1: me.materials.pop()
    lo[n]=o
for o in S.collection.objects: o.select_set(o.name in lo)
bpy.context.view_layer.objects.active=lo[MAIN]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=.9,island_margin=.001,area_weight=.2,correct_aspect=True,scale_to_bounds=False)
bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
for n,o in lo.items():                                   # what nobody looks at gets less room
    me=o.data; uv=me.uv_layers.active.data; bm=bmesh.new(); bm.from_mesh(me); L=bm.loops.layers.uv.active; seen=set(); bm.faces.ensure_lookup_table()
    for f in bm.faces:
        if f.index in seen: continue
        isl=[f]; seen.add(f.index); k=0
        while k<len(isl):
            for l in isl[k].loops:
                for q in l.edge.link_faces:
                    if q.index in seen: continue
                    a=[(x[L].uv.copy()) for x in isl[k].loops if x.vert in l.edge.verts]; b=[x[L].uv.copy() for x in q.loops if x.vert in l.edge.verts]
                    if min((a[0]-b[0]).length+(a[1]-b[1]).length,(a[0]-b[1]).length+(a[1]-b[0]).length)<1e-5: seen.add(q.index); isl.append(q)
            k+=1
        A=sum(q.calc_area() for q in isl); nz=sum(q.normal.z*q.calc_area() for q in isl)/max(A,1e-9); yy=sum(q.calc_center_median().y*q.calc_area() for q in isl)/max(A,1e-9); ny=sum(q.normal.y*q.calc_area() for q in isl)/max(A,1e-9); zz=sum(q.calc_center_median().z*q.calc_area() for q in isl)/max(A,1e-9)
        s=.3 if nz<-.6 or (n==MAIN and ny*yy<0 and abs(ny)>.6) else .6 if n==MAIN and zz<4.5 and nz<.5 and abs(yy)<SIDE else 1.35 if nz>.6 or n!=MAIN else 1.0
        if (tl:=bm.faces.layers.int.get('tag')) is not None and P[n].tags[f[tl]].startswith('belt'): s=.35
        for q in isl:
            for l in q.loops: l[L].uv*=s
    bm.to_mesh(me); bm.free()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=4/size,margin_method='FRACTION',rotate=True,shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT')
res=dict(TR)
for n,p in TEAM.items():
    o=obj(p.lo,n,mats[:1]); me=o.data; c=np.empty(len(me.loops)*3,'f4'); me.corner_normals.foreach_get('vector',c); res.update({n+'_v':np.array([me.vertices[l.vertex_index].co[:] for l in me.loops]).reshape(-1,3,3),n+'_n':c.reshape(-1,3,3)}); bpy.data.objects.remove(o)
for n,o in lo.items():
    me=o.data; c=np.empty(len(me.loops)*3,'f4'); me.corner_normals.foreach_get('vector',c); u=np.empty(len(me.loops)*2,'f4'); me.uv_layers.active.data.foreach_get('uv',u); v=np.array([me.vertices[l.vertex_index].co[:] for l in me.loops]); tg=np.empty(len(me.polygons),'i4'); me.attributes['tag'].data.foreach_get('value',tg); res.update({n+'_v':v.reshape(-1,3,3),n+'_n':c.reshape(-1,3,3),n+'_uv':u.reshape(-1,3,2),n+'_tag':np.array(P[n].tags)[tg]})
S.render.bake.use_selected_to_active=True; S.render.bake.cage_extrusion=.26; S.render.bake.margin=6; S.render.bake.use_clear=False; S.render.bake.margin_type='EXTEND'
LOOK=dict(ok=dict(),hurt=dict(burn=.78),dead=dict(burn=.9,light=1.8))
blank=bpy.data.materials.new('blank'); blank.use_nodes=True; bn=blank.node_tree.nodes.new('ShaderNodeTexImage'); blank.node_tree.nodes.active=bn
for o in lo.values(): o.data.materials.clear(); o.data.materials.append(blank)
for k,l in LOOK.items():
    size_=size; size=size//2 if k=='dead' else size; S.render.bake.margin=3 if k=='dead' else 6
    img=bpy.data.images.new('b_'+k,size,size,alpha=True); img.colorspace_settings.name='Non-Color'; bn.image=img; M=paint(dict(camo=CAMO,pix=PIX,**l))
    for h in hi.values():
        for i,m in enumerate(M): h.data.materials[i]=m
    for n,o in lo.items():
        S.render.bake.cage_extrusion=.26 if n==MAIN else .32      # the hull: not as far as the skirts in front of the wheels
        for q in lo.values(): q.hide_render=q is not o
        for m,h in hi.items(): h.hide_render=not(m==n or NEAR(n,m)); h.select_set(m==n)
        for q in lo.values(): q.select_set(q is o)
        bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='EMIT')
    px=np.empty(size*size*4,'f4'); img.pixels.foreach_get(px); res['img_'+k]=(np.clip(px.reshape(size,size,4)[::-1],0,1)*255+.5).astype('u1'); size=size_; print(k,f'{time.time()-t0:.0f}s',flush=True)
np.savez_compressed(out+'.npz',**res); print('BAKED',f'{time.time()-t0:.0f}s')
