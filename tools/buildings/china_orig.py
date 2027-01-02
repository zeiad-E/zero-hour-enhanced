"""The original Chinese command center, drawn from its own mesh in the same light as the new designs.
blender -b --factory-startup --python china_orig.py -- <folder with orig.pkl and the textures> <out folder>"""
import sys, os, pickle; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from real import *
src,out=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); S=studio(1000,628,12); mats=look(); ground(mats,lambda x,y:-64<x<64 and -61<y<61); T={}
def mat(t):
    if t in T: return T[t]
    m=T[t]=bpy.data.materials.new(t); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{src}/{t}.png'); K.new(i.outputs[0],B.inputs['Base Color']); K.new(i.outputs[1],B.inputs['Alpha']); B.inputs['Roughness'].default_value=.9
    if t.startswith('housecolor'): K.remove(B.inputs['Base Color'].links[0]); B.inputs['Base Color'].default_value=(.022,.055,.17,1)
    return m
for name,v,t,uv,tex,op in pickle.load(open(src+'/orig.pkl','rb')):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],t); o=bpy.data.objects.new(name,me); S.collection.objects.link(o); me.materials.append(mat(tex))
    if uv:
        l=me.uv_layers.new()
        for p in me.loops: l.data[p.index].uv=uv[p.vertex_index]
k=1/1.2; [shoot(S,(0,-2*k,12*k),(0,s*262*k,236*k),56,f'{out}/orig_{n}.jpg') for n,s in (('game',-1),('back',1))]
