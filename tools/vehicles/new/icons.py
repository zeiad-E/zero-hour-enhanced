"""blender -b --factory-startup --python icons.py -- <vehicle>...: pictures for the build buttons -> ic/<vehicle>.png ; python icons.py: puts them in the game's button pages (out/SNUserInterface512_*.tga)"""
import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
BOX=dict(overlord=(('002',1,393),('003',435,297)),emperor=(('001',245,197),('004',187,201)),gattling=(('002',123,1),('004',125,1)),dragon=(('001',123,393),('004',1,151)),ecm=(('001',123,295),('004',187,151)),inferno=(('002',367,99),('003',63,388)),nuke=(('002',367,197),('003',311,347)),crawler=(('002',245,99),('003',1,388)),assault=(('001',245,295),('004',63,151)),outpost=(('001',367,393),('004',311,101)))
# the American and GLA vehicles, the dozers, the truck and the worker: page letters, page, x, y of the big and the small picture
BOX2=dict(crusader=('SA','004',245,197,'005',373,251),laser=('SA','002',123,197,'005',435,151),paladin=('SA','003',367,1,'005',187,101),tomahawk=('SA','002',245,197,'005',1,201),microwave=('SA','001',245,1,'005',311,351),avenger=('SA','004',367,1,'004',373,438),humvee=('SA','002',367,393,'005',435,101),ambulance=('SA','001',367,1,'005',1,401),sentry=('SA','001',245,393,'005',249,251),usdozer=('SA','001',123,393,'005',63,301),
 cndozer=('SN','001',367,295,'004',125,151),cnsupply=('SN','002',245,197,'003',249,347),glatank=('SU','002',245,295,'003',435,445),marauder=('SU','003',367,197,'003',438,295),quad=('SU','003',245,1,'003',311,395),toxin=('SU','002',367,99,'004',311,51),buggy=('SU','002',1,393,'003',187,443),bombtruck=('SU','003',367,99,'003',125,393),scud=('SU','001',1,1,'004',63,1),techtruck=('SU','002',123,197,'004',63,51),radarvan=('SU','003',1,1,'003',435,395),battlebus=('SU','002',1,1,'004',311,151),bike=('SU','001',1,393,'004',373,201))
if '--' not in sys.argv:
    import io; from PIL import Image, ImageFilter; sys.path.insert(0,os.path.dirname(HERE)); import w3d; pages={}
    W_={n:(('SN'+p[0],*p[1:]) for p in b) for n,b in BOX.items()}; W_.update({n:((b[0]+b[1],b[2],b[3]),(b[0]+b[4],b[5],b[6])) for n,b in BOX2.items() if os.path.exists(f'{HERE}/ic/{n}.png')})
    for n,bx in W_.items():
        I=Image.open(f'{HERE}/ic/{n}.png').convert('RGB')
        for (pg,x,y),(w,h) in zip(bx,((120,96) if n!='crusader' else (108,89),(60,48))):
            if pg not in pages:
                f=f'{HERE}/out/{pg[:2]}UserInterface512_{pg[2:]}.tga'; pages[pg]=Image.open(io.BytesIO(open(f,'rb').read() if os.path.exists(f) else w3d.data(f'data\\english\\art\\textures\\{pg[:2].lower()}userinterface512_{pg[2:]}.tga')))
            im=pages[pg]; b=(x,y,x+w,y+h); p=I.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8,80,1)).convert('RGBA'); p.putalpha(im.crop(b).getchannel('A')); im.paste(p,b[:2])
    for k,im in pages.items(): im.save(f'{HERE}/out/{k[:2]}UserInterface512_{k[2:]}.tga')
    print('pages',list(pages)); sys.exit()
from kit import *; import importlib
G=-14.6; O='overlord'; GUN=[(O,'BARREL01',(0,0,0)),(O,'BARREL01',(0,G,0)),(O,'HOUSECOLOR01',(0,0,0)),(O,'HOUSECOLOR01',(0,G,0))]; Z=(0,0,0); ALL=lambda m,names:[(m,n,Z) for n in names.split()]
WH=lambda m,n,xs,x0,y:[(m,n,(x-x0,0,0)) for x in xs]+[(m,n,(x-x0,-2*y,0)) for x in xs]; CR=ALL('crawler','BOX01 HOUSECOLOR')+WH('crawler','WHEEL01',(11.1,3.9,-7.5,-14.7),11.1,6.85)
SET=dict(overlord=(ALL(O,'CHASSIS TURRET01 RADARDISH01 HOUSECOLOR02 HOUSECOLOR03')+GUN,()),emperor=(ALL(O,'CHASSIS EMPHULL TURRET01 EMPROOF')+GUN+[('addons','SPEAKER01',(-13.2,0,14))],('skirt','roof')),
 gattling=(ALL('gattling','CHASSIS TURRET01 TURRETEL01 BARREL01 HOUSECOLOR01 HOUSECOLOR02 HOUSECOLOR03'),()),dragon=(ALL('dragon','CHASSIS TURRET TURRETEL HOUSECOLOR01 HOUSECOLOR02 HOUSECOLOR03'),()),ecm=(ALL('ecm','CHASIS TURRET01 HOUSECOLOR06'),()),inferno=(ALL('inferno','CHASSIS TURRET BARREL01 HOUSECOLOR01 HOUSECOLOR02'),()),
 nuke=([('nuke',n,d) for n,d in (('CHASSIS',Z),('TF',(5.57,0,0)),('TB',(-5.88,0,0)),('EL',(-17.4,0,13.3)),('BARREL01',(-17.4,0,13.3)),('HOUSECOLOR05',Z))],()),crawler=(CR,()),assault=(CR+[('crawler','ARMOUR',Z)],()),outpost=(ALL('outpost','CHASSIS BOX31 LINE27 TURRET01 SMALLDISH HOUSECOLOR01 HOUSECOLOR02 HOUSECOLOR03')+WH('outpost','TIRE01',(13.1,-10.4),13.1,4.65),()))
def four(m,part,x0,y0,places): return [(m,part,(x-x0,y-y0,0)) for x,y in places]
S4=lambda m,x0,y0,xs,y2=None,part='TIRE01': four(m,part,x0,y0,[(x,y) for x in xs for y in (y0,-y0 if y2 is None else y2)])
HID=dict(glatank='TURRETUP01 BARREL02 TURRETEL01 MISSLERACK01 MISSLERACK02 WEAPONA01 WEAPONA02 HOUSECOLOR02 HOUSECOLOR03 HOUSECOLOR05',marauder='TURRETUP01 BARRELUP0101 TURRETUP02 BARRELUP0201 BARRELUP0202 HOUSECOLOR03 HOUSECOLOR04 HOUSECOLOR05 HOUSECOLOR06 HOUSECOLOR07',quad='TURRETUP01 TURRETEL01 BARRELUP01 TURRETUP02 TURRETEL02 RADARDISH01 OBJECT01 MUZZLEBACK MUZZLEBACK01',buggy='TURRETUP01',toxin='TURRETUP01 TURRETEL01 TURRETUP02 TURRETEL02 HC1 HC2',bombtruck='BOMBLOAD02 BOMBLOAD04',scud='TURRETUP01 TURRETUP02 TURRETEL01 TURRETEL02 WEAPONB01 WEAPONC01 HOUSECOLOR00 HOUSECOLOR03 HOUSECOLOR04 HOUSECOLOR06',radarvan='RADARUPGRADE RADARPIECE01 RADARPIECE02',battlebus='BUSUP01 BUSUP02',humvee='TURRETUP01')
MORE=dict(usdozer=S4('usdozer',-1.6,7.2,(-1.6,-14.5)),quad=S4('quad',15.0,6.25,(15.0,))+[('quad','BARREL01',(0,y-3.8,z-14.7)) for y,z in ((3.8,12.5),(-3.9,14.7),(-3.9,12.5))],buggy=S4('buggy',6.7,5.25,(6.7,-6.5)),toxin=S4('toxin',9.9,5.1,(9.9,))+S4('toxin',-7.6,7.5,(-7.6,),part='TIRE03')+[('toxin','TANK0',(0,0,1.6))],bombtruck=S4('bombtruck',10.7,6.8,(10.7,-7.3,-13.8)),scud=S4('scud',17.7,5.9,(17.7,7.7,-7.6,-17.5)),techtruck=S4('techtruck',9.9,5.65,(9.9,-7.4)),radarvan=S4('radarvan',9.5,5.15,(9.5,-8.6)),battlebus=S4('battlebus',8.6,5.75,(8.6,-9.3)),cnsupply=S4('cnsupply',10,6.05,(10,))+S4('cnsupply',-6.3,5.1,(-6.3,-12.4),part='TIRE03'),bike=[('bike','TIRE01',(-5.3,-.5,3.4)),('bike','TIRE01',(9.0,-.3,3.3))],humvee=S4('humvee',10.5,0,(0,)) if 0 else [],avenger=[],ambulance=[])
def auto(m,built):
    P,TEAM=built[:2]; h=HID.get(m,'').split(); mv=MORE.get(m,[]); own={q[1] for q in mv if q[1].startswith('TIRE')}; Z=(0,0,0)
    at=lambda n:(0,0,0)
    if m in ('humvee','ambulance','avenger'):       # the wheels where the game's own file has them
        sys.path.insert(0,os.path.dirname(HERE)); import json; L=json.load(open(HERE+'/wheels.json'))[m]; b=[v.co for v in P['TIRE01'].lo.verts]; c=[(min(v[i] for v in b)+max(v[i] for v in b))/2 for i in range(3)]; mv=[(m,'TIRE01',tuple(p[i]-c[i] for i in range(3))) for p in L]; own={'TIRE01'}
    if m=='avenger': T_={n:(-6.5,0,8.6) for n in ('TURRET01','TURRETEL01','BARREL01','BARREL02','HOUSECOLOR03','HOUSECOLOR04')}; at=lambda n:T_.get(n,(0,0,0))
    return [(m,n,at(n)) for n in [*P,*TEAM] if n not in h and n not in own]+mv,()
def lit(m):
    N=m.node_tree; e=next(n for n in N.nodes if n.type=='EMISSION'); o=next(n for n in N.nodes if n.type=='OUTPUT_MATERIAL'); g=N.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value=2.2; d=N.nodes.new('ShaderNodeBsdfDiffuse'); N.links.new(e.inputs[0].links[0].from_socket,g.inputs[0]); N.links.new(g.outputs[0],d.inputs[0]); N.links.new(d.outputs[0],o.inputs[0])
def flat(c):
    m=bpy.data.materials.new('f'); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.6; return m
os.makedirs(HERE+'/ic',exist_ok=True)
for name in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=40; S.cycles.use_denoising=True; S.view_settings.view_transform='Standard'; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('THREADS','4'))
    CAMO,PIX=getattr(importlib.import_module(name),'CAMO',([(104,112,72),(62,74,54),(160,136,100)],.62)) if name in BOX2 else ([(104,112,72),(62,74,54),(160,136,100)],.62); M=paint(dict(camo=CAMO,pix=PIX)); [lit(m) for m in M]; red=flat((.75,.01,.01)); built={name:importlib.import_module(name).build()} if name in BOX2 else {m:importlib.import_module(m).build() for m in {p[0] for p in SET[name][0]}}; parts,gone=auto(name,built[name]) if name in BOX2 else SET[name]; made={}; pts=[]
    for m,n,d in parts:
        P,TEAM=built[m][:2]
        if (m,n) not in made:
            if n in P:
                bm=P[n].hi
                if gone and m==O and (t:=bm.faces.layers.int.get('tag')) is not None: bmesh.ops.delete(bm,geom=[f for f in bm.faces if P[n].tags[f[t]].startswith(tuple(gone))],context='FACES')
                made[m,n]=obj(bm,n,M)
            else: made[m,n]=obj(TEAM[n].lo,n,[red])
            o=made[m,n]
        else: o=made[m,n].copy(); S.collection.objects.link(o)
        o.location=d; pts+=[v.co+V(d) for v in list(o.data.vertices)[::9]]
    bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(flat((.50,.45,.38)))
    l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); S.collection.objects.link(l); l.data.energy=4.2; l.data.angle=.02; l.rotation_euler=V((.62,-.55,-.75)).to_track_quat('-Z','Y').to_euler(); S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; b=S.world.node_tree.nodes['Background']; b.inputs[0].default_value=(.55,.6,.75,1); b.inputs[1].default_value=.75
    e=V((50,30,48)).normalized(); r=e.to_track_quat('Z','Y').to_matrix(); q=[r.transposed()@p for p in pts]; lo=[min(p[i] for p in q) for i in (0,1)]; hi=[max(p[i] for p in q) for i in (0,1)]; c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(c); c.data.type='ORTHO'; c.data.ortho_scale=max(hi[0]-lo[0],(hi[1]-lo[1])*1.25)*1.04; c.rotation_euler=r.to_euler(); c.location=r@V(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,max(p[2] for p in q)+60)); S.camera=c; S.render.resolution_x,S.render.resolution_y=480,384; S.render.filepath=f'{HERE}/ic/{name}.png'; bpy.ops.render.render(write_still=True); print('ICON',name,flush=True)
