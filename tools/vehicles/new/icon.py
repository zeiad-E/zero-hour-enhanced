"""blender -b --factory-startup --python icon.py -- <vehicle module> <out.png>: the picture for the build button"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from kit import *; import importlib
mod,out=sys.argv[sys.argv.index('--')+1:][:2]; [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=48; S.cycles.use_denoising=True; S.view_settings.view_transform='Standard'; S.render.threads_mode='FIXED'; S.render.threads=6
P,TEAM=importlib.import_module(mod).build(); M=paint(dict(camo=[(104,112,72),(62,74,54),(160,136,100)],pix=.62))
def lit(m):
    N=m.node_tree; e=next(n for n in N.nodes if n.type=='EMISSION'); o=next(n for n in N.nodes if n.type=='OUTPUT_MATERIAL'); g=N.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value=2.2; d=N.nodes.new('ShaderNodeBsdfDiffuse'); N.links.new(e.inputs[0].links[0].from_socket,g.inputs[0]); N.links.new(g.outputs[0],d.inputs[0]); N.links.new(d.outputs[0],o.inputs[0])
[lit(m) for m in M]
def flat(c):
    m=bpy.data.materials.new('f'); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.6; return m
[obj(p.hi,n,M) for n,p in P.items() if n!='NUKE']; red=flat((.75,.01,.01)); [obj(p.lo,n,[red]) for n,p in TEAM.items()]
bpy.ops.mesh.primitive_plane_add(size=300); bpy.context.object.data.materials.append(flat((.50,.45,.38)))
l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); S.collection.objects.link(l); l.data.energy=4.2; l.data.angle=.02; l.rotation_euler=V((.62,-.55,-.75)).to_track_quat('-Z','Y').to_euler(); S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; S.world.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.75,1); S.world.node_tree.nodes['Background'].inputs[1].default_value=.75
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(c); c.location=(50,30,52); c.rotation_euler=(V((3.5,.5,4))-c.location).to_track_quat('-Z','Y').to_euler(); c.data.angle=.42; S.camera=c; S.render.resolution_x,S.render.resolution_y=600,480; S.render.filepath=out; bpy.ops.render.render(write_still=True)
