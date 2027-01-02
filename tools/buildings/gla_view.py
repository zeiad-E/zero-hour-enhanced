"""gla_view.py <ok|hurt|dead> <gb|bar> [snow]: the baked light command center (gb) or barracks (bar) drawn in Blender from four sides, before it goes into the game"""
import sys, os, bpy, math, numpy as np; from mathutils import Vector as V
st,out,*r=sys.argv[sys.argv.index('--')+1:]; W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/gla/'; D=np.load(f'{W}{out}_{st}.npz'); sn=int('snow' in r)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=8; S.cycles.use_denoising=False; S.render.threads_mode='FIXED'; S.render.threads=2; S.view_settings.view_transform='Standard'; S.cycles.transparent_max_bounces=16
PL={'pole':(.10,.10,.095),'white':(.42,.41,.38),'lampface':(.13,.062,.032),'wood':(.185,.108,.054)}
def image(a,n): h,w=a.shape[:2]; i=bpy.data.images.new(n,w,h,alpha=True,float_buffer=True); i.colorspace_settings.name='Non-Color'; i.pixels.foreach_set(a[::-1].astype('f4').ravel()); return i
def mat(n,img=None,col=None,cut=False):
    m=bpy.data.materials.new(n); m.use_nodes=True; N,K=m.node_tree.nodes,m.node_tree.links; N.clear(); O=N.new('ShaderNodeOutputMaterial'); E=N.new('ShaderNodeEmission'); E.inputs[1].default_value=1.95; g=N.new('ShaderNodeNewGeometry'); d=N.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; K.new(g.outputs['True Normal'],d.inputs[0]); d.inputs[1].default_value=(-.42,-.52,.74); a=N.new('ShaderNodeMapRange'); K.new(d.outputs['Value'],a.inputs[0]); a.inputs[1].default_value=-.3; a.inputs[2].default_value=1; a.inputs[3].default_value=1.1; a.inputs[4].default_value=2.1; K.new(a.outputs[0],E.inputs[1]); t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); K.new(x.outputs[0],O.inputs[0])
    if img: T=N.new('ShaderNodeTexImage'); T.image=img; K.new(T.outputs[0],E.inputs[0])
    else: E.inputs[0].default_value=(*col,1)
    if cut: q=N.new('ShaderNodeMath'); q.operation='LESS_THAN'; q.inputs[1].default_value=.4; K.new(T.outputs[1],q.inputs[0]); K.new(q.outputs[0],x.inputs[0])
    else: K.new(g.outputs['Backfacing'],x.inputs[0])
    K.new(E.outputs[0],x.inputs[1]); K.new(t.outputs[0],x.inputs[2]); return m
def add(n,v,uv,mats,mi=None):
    me=bpy.data.meshes.new(n); k=v.shape[1]; me.from_pydata(v.reshape(-1,3).tolist(),[],np.arange(v.size//3).reshape(-1,k).tolist()); [me.materials.append(m) for m in mats]
    if uv is not None: me.uv_layers.new().data.foreach_set('uv',uv.astype('f4').ravel())
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    S.collection.objects.link(bpy.data.objects.new(n,me))
a=D[f'img{sn}'].astype('f4'); L_=[(a[...,:3]*(a[...,3:]>.5),(a[...,3:]>.5).astype('f4'))]
while len(L_[-1][0])>1: L_.append(tuple(x.reshape(len(x)//2,2,len(x)//2,2,-1).mean((1,3)) for x in L_[-1]))
f_=L_[-1][0]/max(L_[-1][1].max(),1e-6)
for q_,w_ in L_[-2::-1]: f_=f_.repeat(2,0).repeat(2,1); f_=np.where(w_>0,q_/np.maximum(w_,1e-6),f_)                       # empty places filled as in exportb.py
print('miss',float((a[...,3]<.5).mean())); a=np.concatenate([f_,np.ones_like(a[...,3:])],2); M=[mat('img',image(a,'i'))]+[mat(k,col=c) for k,c in PL.items()]; names=[k[:-2] for k in D if k.endswith('_v') and k!='fort_v' or 0 and k]
for n in names: t=D[n+'_tag']; add(n,D[n+'_v'],D[n+'_uv'],M,np.array([1+list(PL).index(str(x)) if str(x) in PL else 0 for x in t],'i4'))
TM=D['team'].astype('f8'); nn=np.cross(TM[:,1]-TM[:,0],TM[:,2]-TM[:,0]); TM=TM+(nn/np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)*.03)[:,None]      # both sides of a cloth lie in one plane: a hair apart here
add('team',TM,None,[mat('team',col=(.02,.06,.25))]); T=dict(zip(map(str,D['tilek']),D['tileu'])); J=[j for j,k in enumerate(D['cutk']) if '#' not in str(k) and '<' not in str(k)]; add('cut',D['cutq'][J],np.array([[(a_,c),(b,c),(b,d),(a_,d)] if '<' not in k else [(b,c),(a_,c),(a_,d),(b,d)] for k in map(str,D['cutk'][J]) for a_,c,b,d in [T[k.strip('<#')]]]),[mat('cut',image(D[f'cut{sn}'],'c'),cut=True)])
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.33,.27,.19,1); c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(c); S.camera=c; c.data.lens=50; RES=float(os.environ.get('RES','1')); S.render.resolution_x,S.render.resolution_y=int(1000*RES),int(760*RES); c.data.clip_end=2000; P=[]
for i,(at,eye) in enumerate((((0,-4,42),(150,-330,290)),((0,-4,42),(-230,-290,270)),((0,-4,42),(190,300,280)),((0,-4,42),(-330,120,270)))):
    at,eye=(at,eye) if out=='gb' else ((0,0,16),tuple(q*dict(bar=.72,sup=.52).get(out,.86) for q in eye)); c.location=eye; c.rotation_euler=(V(at)-V(eye)).to_track_quat('-Z','Y').to_euler(); S.render.image_settings.file_format='JPEG'; S.render.filepath=f'{W}view_{out}_{i}.jpg'; bpy.ops.render.render(write_still=True)
