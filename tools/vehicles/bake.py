"""Runs inside Blender: gives every part of a vehicle its own place in one new texture and paints into it the old texture, soft shadows,
worn edges, dust and paint variation. blender -b --factory-startup --python bake.py -- <in.npz> <out prefix> <size>"""
import bpy, sys, os, time, numpy as np
src,out,size=sys.argv[sys.argv.index('--')+1:][:3]; size=int(size); D=np.load(src,allow_pickle=True); M=D['meshes'].tolist(); t0=time.time()
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=24; S.cycles.use_denoising=False; S.view_settings.view_transform='Standard'
S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('THREADS','4'))
allv=np.concatenate([m['w'] for m in M]); L=float(np.ptp(allv,0).max()); low=float(np.quantile(allv[:,2],.02)); high=float(np.quantile(allv[:,2],.98))
img=bpy.data.images.new('bake',size,size,alpha=True,float_buffer=False); img.colorspace_settings.name='Non-Color'
def material(png):
    m=bpy.data.materials.new('m'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear()
    def node(t,**k):
        n=N.new(t)
        for a,b in k.items(): setattr(n,a,b)
        return n
    def math(op,a,b=None,c=None,clamp=False):
        n=node('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: K.new(v,n.inputs[i])
        return n.outputs[0]
    def mix(f,a,b,mode='MIX'):
        n=node('ShaderNodeMix',data_type='RGBA',blend_type=mode); q=[i for i in n.inputs if i.enabled]
        for s,v in zip(q,(f,a,b)):
            if isinstance(v,(int,float)): s.default_value=v
            elif isinstance(v,tuple): s.default_value=(*v,1)
            else: K.new(v,s)
        return [o for o in n.outputs if o.enabled][0]
    uv=node('ShaderNodeUVMap',uv_map='old'); t=node('ShaderNodeTexImage',interpolation='Cubic'); t.image=bpy.data.images.load(png); t.image.colorspace_settings.name='Non-Color'; K.new(uv.outputs[0],t.inputs[0])
    g=node('ShaderNodeNewGeometry'); xyz=node('ShaderNodeSeparateXYZ'); K.new(g.outputs['Position'],xyz.inputs[0]); nz=node('ShaderNodeSeparateXYZ'); K.new(g.outputs['Normal'],nz.inputs[0])
    wide=node('ShaderNodeAmbientOcclusion',samples=6,inside=False); wide.inputs['Distance'].default_value=L*.16
    near=node('ShaderNodeAmbientOcclusion',samples=6,inside=False); near.inputs['Distance'].default_value=L*.035
    edge=node('ShaderNodeAmbientOcclusion',samples=6,inside=True,only_local=True); edge.inputs['Distance'].default_value=L*.014
    def noise(s,d): n=node('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s/L; n.inputs['Detail'].default_value=d; K.new(g.outputs['Position'],n.inputs['Vector']); return n.outputs[0]
    coarse,fine=noise(9,4),noise(70,3)
    shade=math('MULTIPLY',math('POWER',wide.outputs['AO'],1.25),math('ADD',math('MULTIPLY',near.outputs['AO'],.45),.55)); shade=math('ADD',math('MULTIPLY',shade,.88),.30)
    shade=math('MULTIPLY',shade,math('ADD',math('MULTIPLY',nz.outputs[2],.13),.97)); shade=math('MULTIPLY',shade,math('ADD',math('MULTIPLY',coarse,.30),.85)); shade=math('MULTIPLY',shade,math('ADD',math('MULTIPLY',fine,.22),.89))
    c=mix(1.0,t.outputs[0],(1,1,1),'MULTIPLY'); sc=node('ShaderNodeVectorMath',operation='SCALE'); K.new(c,sc.inputs[0]); K.new(shade,sc.inputs['Scale']); c=sc.outputs[0]
    h=math('DIVIDE',math('SUBTRACT',xyz.outputs[2],low),max(high-low,.1)); dust=math('MULTIPLY',math('SUBTRACT',.55,h,clamp=True),math('MULTIPLY',coarse,.75),clamp=True); c=mix(dust,c,(.42,.37,.29))
    e=math('MULTIPLY',math('SUBTRACT',math('SUBTRACT',1,edge.outputs['AO']),.10,clamp=True),2.2,clamp=True); e=math('MULTIPLY',e,math('ADD',math('MULTIPLY',fine,.9),-.02,clamp=True)); c=mix(math('MULTIPLY',e,.85),c,(.78,.77,.72),'SCREEN')
    em=node('ShaderNodeEmission'); K.new(c,em.inputs[0]); o=node('ShaderNodeOutputMaterial'); K.new(em.outputs[0],o.inputs[0]); b=node('ShaderNodeTexImage'); b.image=img; N.active=b; return m
mats={}; objs=[]
for m in M:
    w,inv=np.unique(np.round(m['w'],3),axis=0,return_inverse=True); f=inv.reshape(-1)[m['t']]; me=bpy.data.meshes.new(m['name']); me.from_pydata(w.tolist(),[],f.tolist()); assert len(me.polygons)==len(f); me.shade_flat()
    o=bpy.data.objects.new(m['name'],me); S.collection.objects.link(o); objs.append(o); l=me.uv_layers.new(name='old')
    if m['uv'] is not None: q=m['uv'][m['t']].reshape(-1,2).astype('f4').copy(); l.data.foreach_set('uv',q.ravel())
    if m['target']:
        if m['png'] not in mats: mats[m['png']]=material(m['png'])
        me.materials.append(mats[m['png']]); me.uv_layers.active=me.uv_layers.new(name='new')
T=[o for o,m in zip(objs,M) if m['target']]
for o in objs: o.select_set(o in T)
bpy.context.view_layer.objects.active=T[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
W=os.environ.get('MARGIN','FRACTION'); bpy.ops.uv.smart_project(angle_limit=1.0,island_margin=3/size if W=='FRACTION' else .004,area_weight=.3,correct_aspect=True,scale_to_bounds=False,margin_method=W); bpy.ops.object.mode_set(mode='OBJECT')
S.render.bake.margin=6; S.render.bake.use_clear=False; S.render.bake.margin_type='EXTEND'; res={}
for o,m in zip(objs,M):
    if not m['target']: continue
    for p,q in zip(objs,M): p.hide_render=not (p is o or q['group']==m['group'] or (m['group']=='' and q['name'].upper().startswith('TURRET') and q['target'])); p.select_set(p is o)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='EMIT'); l=o.data.uv_layers['new']; a=np.empty(len(l.data)*2,'f4'); l.data.foreach_get('uv',a); res[m['name']]=a.reshape(-1,3,2)
px=np.empty(size*size*4,'f4'); img.pixels.foreach_get(px); np.savez_compressed(out+'.npz',img=(np.clip(px.reshape(size,size,4)[::-1],0,1)*255+.5).astype('u1'),**{'uv_'+k:v for k,v in res.items()})
print('BAKED',os.path.basename(out),f'{time.time()-t0:.1f}s',sum(len(v) for v in res.values()),'triangles',flush=True)
