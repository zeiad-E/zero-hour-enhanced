"""Runs inside Blender. Small building kit for new vehicles: every shape is added to a light model (for the game) and to a detailed one
(bevels, bolts, tiles...), then the detail, the colours and the soft shadows are painted from the detailed one into one texture of the light one."""
import bpy, bmesh, math, os, numpy as np
from mathutils import Vector as V
MATS=['paint','rubber','steel','glass','dark','canvas','red','yellow','bare','lamp','hazard']
class Part:
    """one moving part (hull, turret, barrel)"""
    def __init__(s): s.lo=bmesh.new(); s.hi=bmesh.new(); s.tags=[''] ; s.tag=''; s.lay=s.lo.faces.layers.int.new('tag'); s.keep=s.lo.faces.layers.int.new('dens')
    def add(s,pts,faces,mat='paint',smooth=False,lo=True,hi=True,bevel=.07,small=False):
        for bm,on in ((s.lo,lo),(s.hi,hi)):
            if not on: continue
            t=bmesh.new(); vs=[t.verts.new(p) for p in pts]
            for f in faces: t.faces.new([vs[i] for i in f])
            bmesh.ops.recalc_face_normals(t,faces=t.faces[:])
            if bm is s.hi and bevel and not smooth:
                E=[e for e in t.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.5]
                if E: bmesh.ops.bevel(t,geom=E,offset=bevel,segments=2,profile=.6,affect='EDGES',clamp_overlap=True)
            if bm is s.lo: bmesh.ops.triangulate(t,faces=[f for f in t.faces if len(f.verts)>4 or True])
            m={v:bm.verts.new(v.co) for v in t.verts}
            for f in t.faces:
                try: g=bm.faces.new([m[v] for v in f.verts])
                except ValueError: continue
                g.material_index=MATS.index(mat); g.smooth=smooth
                if bm is s.lo:
                    if s.tag not in s.tags: s.tags.append(s.tag)
                    g[s.lay]=s.tags.index(s.tag); g[s.keep]=int(small)
            t.free()
    def loft(s,rings,**k):
        n=len(rings[0]); p=[q for r in rings for q in r]; f=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(rings)-1) for j in range(n)]
        s.add(p,f+[list(range(n)),list(range((len(rings)-1)*n,len(rings)*n))],**k)
    def box(s,c,d,**k): x,y,z=c; a,b,e=(q/2 for q in d); s.loft([[(x+i*a,y+j*b,z+h*e) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))] for h in (-1,1)],**k)
    def side(s,xz,y0,y1,**k): s.loft([[(x,y,z) for x,z in xz] for y in (y0,y1)],**k)              # a side view, pushed out in y
    def front(s,yz,x0,x1,**k): s.loft([[(x,y,z) for y,z in yz] for x in (x0,x1)],**k)
    def lathe(s,c,axis,prof,seg=12,turn=0,**k):
        c=V(c); a=V(axis).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); k.setdefault('smooth',True)
        s.loft([[c+a*t+(u*math.cos(q)+w*math.sin(q))*r for q in (2*math.pi*(i+turn)/seg for i in range(seg))] for t,r in prof],**k)
    def shell(s,ring,tip,**k):
        """a face with its back drawn together in one point: closed like a solid, for half the triangles. For things whose back is never seen"""
        n=len(ring); s.add([*ring,tip],[list(range(n))]+[[i,(i+1)%n,n] for i in range(n)],hi=False,**k)
    def disc(s,c,axis,r,seg,back,**k): c=V(c); a=V(axis).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); s.shell([c+(u*math.cos(q)+w*math.sin(q))*r for q in (2*math.pi*i/seg for i in range(seg))],c-a*back,**k)
    def tiles(s,q,nu,nv,gap=.12,h=.1,mat='paint',bolts=0,skip=(),sink=.05):
        """raised plates on a four-cornered surface; only in the detailed model. q: corners, u along 0->1, v along 0->3"""
        a,b,c,d=map(V,q); n=(b-a).cross(d-a).normalized(); at=lambda u,v:(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v; lu,lv=(b-a).length,(d-a).length
        for i in range(nu):
            for j in range(nv):
                if (i,j) in skip: continue
                g,e=gap/2/lu,gap/2/lv; u0,u1,v0,v1=i/nu+g,(i+1)/nu-g,j/nv+e,(j+1)/nv-e; P=[at(u0,v0),at(u1,v0),at(u1,v1),at(u0,v1)]; s.loft([[p-n*sink for p in P],[p+n*h for p in P]],mat=mat,lo=False,bevel=.04)
                if bolts:
                    m=at((u0+u1)/2,(v0+v1)/2)
                    for p in P[:bolts]: r=m.lerp(p,.78); s.lathe(r+n*h*.5,n,[(0,.09),(h*.5+.05,.07)],6,lo=False,mat='bare' if mat=='paint' and bolts<0 else mat)
def star(s,c,n,up,r,**k):
    c,n,up=V(c),V(n).normalized(),V(up).normalized(); side=up.cross(n)
    for R,h,m in ((r,.05,'yellow'),(r*.8,.09,'red')):
        P=[c+(up*math.cos(a)+side*math.sin(a))*(R if i%2==0 else R*.42) for i in range(10) for a in [i*math.pi/5]]; s.loft([[p-n*.1 for p in P],[p+n*h for p in P]],mat=m,lo=False,bevel=0)
def obj(bm,name,mats,angle=42):
    me=bpy.data.meshes.new(name); bm.to_mesh(me); [me.materials.append(m) for m in mats]; me.set_sharp_from_angle(angle=math.radians(angle)); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def paint(look):
    """look: dict(camo=[(rgb)*3], burn 0..1)"""
    out=[]
    for name in MATS:
        m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear()
        def nd(t,**k):
            n=N.new(t); [setattr(n,a,b) for a,b in k.items()]; return n
        def ma(op,a,b=None,c=None,clamp=False):
            n=nd('ShaderNodeMath',operation=op,use_clamp=clamp)
            for i,v in enumerate((a,b,c)):
                if v is None: continue
                if isinstance(v,(int,float)): n.inputs[i].default_value=v
                else: K.new(v,n.inputs[i])
            return n.outputs[0]
        def mix(f,a,b,mode='MIX'):
            n=nd('ShaderNodeMix',data_type='RGBA',blend_type=mode); q=[i for i in n.inputs if i.enabled]
            for s,v in zip(q,(f,a,b)):
                if isinstance(v,(int,float)): s.default_value=v
                elif isinstance(v,tuple): s.default_value=(*[c/255 for c in v],1)
                else: K.new(v,s)
            return [o for o in n.outputs if o.enabled][0]
        g=nd('ShaderNodeNewGeometry'); P=g.outputs['Position']
        def noise(scale,d=2,src=None,off=0):
            n=nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=d; v=nd('ShaderNodeVectorMath',operation='ADD'); K.new(src or P,v.inputs[0]); v.inputs[1].default_value=(off,off*.7,off*1.3); K.new(v.outputs[0],n.inputs['Vector']); return n.outputs[0]
        if name=='paint':                                # square patches, like modern camouflage
            a=nd('ShaderNodeVectorMath',operation='ADD'); a.inputs[1].default_value=(.137,.213,.171); K.new(P,a.inputs[0]); q=nd('ShaderNodeVectorMath',operation='SNAP'); q.inputs[1].default_value=(look['pix'],)*3; K.new(a.outputs[0],q.inputs[0]); q=q.outputs[0]
            A,B,C=look['camo']; c=mix(ma('GREATER_THAN',noise(.21,2.5,q,31),.53),A,B); c=mix(ma('GREATER_THAN',noise(.19,2.5,q,77),.575),c,C)
        else: c=mix(0.0,dict(rubber=(56,55,54),steel=(84,80,74),glass=(30,58,72),dark=(28,29,28),canvas=(92,98,70),red=(205,28,20),yellow=(250,205,50),bare=(150,148,138),lamp=(250,246,225),hazard=(226,172,30))[name],(0,0,0))
        nz=nd('ShaderNodeSeparateXYZ'); K.new(g.outputs['Normal'],nz.inputs[0]); z=nd('ShaderNodeSeparateXYZ'); K.new(P,z.inputs[0])
        def ao(d): n=nd('ShaderNodeAmbientOcclusion',samples=8); n.inputs['Distance'].default_value=d; return n.outputs['AO']
        sh=ma('MULTIPLY',ma('ADD',ma('MULTIPLY',ma('POWER',ao(4.0),1.1),.62),.40),ma('ADD',ma('MULTIPLY',ma('POWER',ao(.35),1.3),.62),.38))
        sh=ma('MULTIPLY',sh,ma('ADD',ma('MULTIPLY',nz.outputs[2],.16),.98)); sh=ma('MULTIPLY',sh,ma('ADD',ma('MULTIPLY',noise(1.1,5),.34),.83)); sh=ma('MULTIPLY',sh,look.get('light',1.5))
        sc=nd('ShaderNodeVectorMath',operation='SCALE'); K.new(c,sc.inputs[0]); K.new(sh,sc.inputs['Scale']); c=sc.outputs[0]
        b=nd('ShaderNodeBevel',samples=6); b.inputs['Radius'].default_value=.10; d=nd('ShaderNodeVectorMath',operation='DOT_PRODUCT'); K.new(b.outputs[0],d.inputs[0]); K.new(g.outputs['Normal'],d.inputs[1])
        e=ma('MULTIPLY',ma('SUBTRACT',1,d.outputs['Value']),5,clamp=True); e=ma('MULTIPLY',e,ao(.3)); e=ma('MULTIPLY',e,ma('ADD',ma('MULTIPLY',noise(2.3,4),1.5),-.25,clamp=True),clamp=True)
        if name in ('paint','steel','bare','hazard'): c=mix(ma('MULTIPLY',e,.75),c,(226,226,200))
        dust=ma('MULTIPLY',ma('MULTIPLY',ma('SUBTRACT',4.6,z.outputs[2],clamp=False),.30,clamp=True),ma('ADD',ma('MULTIPLY',noise(.9,5),1.1),-.12,clamp=True),clamp=True); c=mix(ma('MULTIPLY',dust,.62),c,(140,122,92))
        B=look.get('burn',0)
        if B:
            s=ma('MULTIPLY',ma('SUBTRACT',noise(.17,5,None,11),.66-.34*B),5,clamp=True); c=mix(ma('MULTIPLY',s,.92),c,(22,20,18)); r=ma('MULTIPLY',ma('SUBTRACT',noise(.35,6,None,50),.62-.15*B),6,clamp=True); c=mix(ma('MULTIPLY',r,.55),c,(104,76,56))
        em=nd('ShaderNodeEmission'); K.new(c,em.inputs[0]); o=nd('ShaderNodeOutputMaterial'); K.new(em.outputs[0],o.inputs[0]); im=nd('ShaderNodeTexImage'); im.name='BAKE'; out.append(m)
    return out
