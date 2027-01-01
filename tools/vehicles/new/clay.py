"""python clay.py: old and new shapes in plain grey, no pictures on them -> docs/look-proposals/8-china-shapes-no-texture.png"""
import sys,os,subprocess; H=os.path.dirname(os.path.abspath(__file__)); L=['nvovrlrd','nvgatttank','nvdragon','nvinferno','nvtcrawler','nvnukecn']
if 'bpy' not in sys.modules and '--' not in sys.argv:
    import numpy as np; sys.path.insert(0,H+'/..'); import model as M; from PIL import Image, ImageDraw, ImageFont
    R={}
    for n in L:
        for t,m in (('old',M.Model(n)),('new',M.Model(n,open(f'{H}/out/{n}.w3d','rb').read()))):
            R[f'{n}_{t}']=np.concatenate([(x.v@x.world[:3,:3].T+x.world[:3,3])[x.t] for x in m.mesh if not any(k in x.name.upper() for k in ('FX','LIGHT','TOE')) and not (n=='nvnukecn' and x.name.strip() in ('TURRET01','TURRETEL','BARREL01'))])
    np.savez(H+'/pv/clay.npz',**R); subprocess.run([r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe','-b','--factory-startup','--python',__file__,'--'],stdout=subprocess.DEVNULL)
    f=ImageFont.truetype('arial.ttf',30); c=Image.new('RGB',(3*640,4*400+2*0),(20,20,20)); d=ImageDraw.Draw(c)
    for i,n in enumerate(L):
        for j,t in enumerate(('old','new')): x,y=i%3*640,(i//3*2+j)*400; c.paste(Image.open(f'{H}/pv/clay_{n}_{t}.png').convert('RGB'),(x,y)); d.text((x+14,y+10),f'{"OLD 2003" if j==0 else "NEW"}  {len(R[f"{n}_{t}"])} triangles',font=f,fill=(150,40,20) if j==0 else (20,90,30))
    c.save(H+'/../../../docs/look-proposals/8-china-shapes-no-texture.png'); print('ok',{k:len(v) for k,v in R.items()}); sys.exit()
import bpy, numpy as np; from mathutils import Vector as V
Z=np.load(H+'/pv/clay.npz')
for n in L:
    for t in ('old','new'):
        bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=True; S.view_settings.view_transform='Standard'; S.render.resolution_x,S.render.resolution_y=640,400; S.render.threads_mode='FIXED'; S.render.threads=6
        v=Z[f'{n}_{t}'].reshape(-1,3); me=bpy.data.meshes.new('m'); me.from_pydata(v.tolist(),[],np.arange(len(v)).reshape(-1,3).tolist()); o=bpy.data.objects.new('o',me); S.collection.objects.link(o); m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.42,.43,.45,1); me.materials.append(m)
        bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,-.1)); l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); S.collection.objects.link(l); l.data.energy=3; l.data.angle=.05; l.rotation_euler=V((-.5,-.6,-.8)).to_track_quat('-Z','Y').to_euler(); S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; S.world.node_tree.nodes['Background'].inputs[0].default_value=(.7,.75,.85,1); S.world.node_tree.nodes['Background'].inputs[1].default_value=.6
        r=V((.62,.6,.5)).normalized().to_track_quat('Z','Y').to_matrix(); p=np.concatenate([Z[f'{n}_{k}'].reshape(-1,3) for k in ('old','new')])@np.array(r); a,b=p.min(0),p.max(0); k=(a+b)/2; c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(c); c.data.type='ORTHO'; c.data.ortho_scale=max(b[0]-a[0],(b[1]-a[1])*1.6)*1.08; c.data.clip_end=1000; c.rotation_euler=r.to_euler(); c.location=r@V((k[0],k[1],b[2]+60)); S.camera=c; S.render.filepath=f'{H}/pv/clay_{n}_{t}.png'; bpy.ops.render.render(write_still=True)
