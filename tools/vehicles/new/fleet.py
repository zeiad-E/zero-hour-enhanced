"""fleet.py: puts the baked Chinese vehicles into the game's own model files (same bones, same part names) -> out/*.w3d, out/zhn_*.dds
A mesh is made of pieces: P(module, part, without these tags, moved by T, in the frame of bone F, only these tags)"""
import sys, os, struct, numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(HERE)); import model as M, shade, w3d; from remake import dds; from PIL import Image, ImageFilter
O=os.path.join(HERE,os.environ.get('OUT','out')); BK=os.path.join(HERE,os.environ.get('BK','bk')); _D={}; _R={}
def D(m):
    if m not in _D: _D[m]=dict(np.load(f'{BK}/{m}.npz' if os.path.exists(f'{BK}/{m}.npz') else f'{HERE}/bk0/{m}.npz'))
    return _D[m]
def ref(n):
    if n not in _R: _R[n]=M.Model(n)
    return _R[n]
def bone(n,b): return next(x[2] for x in ref(n).bones if x[0].strip().upper()==b)
def T(x=0,y=0,z=0,turn=0,roll=0,about=(0,0,0)):
    R=np.eye(4); a=np.radians(turn); R[:2,:2]=[[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]; b=np.radians(roll); Q=np.eye(4); Q[1:3,1:3]=[[np.cos(b),-np.sin(b)],[np.sin(b),np.cos(b)]]; R=R@Q; c=np.array(about,float); R[:3,3]=c-R[:3,:3]@c+(x,y,z); return R
def move(A,v,n): return v@A[:3,:3].T+A[:3,3],n@A[:3,:3].T
def P(mod,part,gone=('belt',),t=None,only=None):
    d=D(mod); v,n=d[part+'_v'].astype(float),d[part+'_n'].astype(float)
    if part+'_uv' in d: uv=d[part+'_uv'].astype(float)
    else:                                                # the player's colour: a painted metal piece of the game's own picture
        f=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); a=np.abs(f).argmax(1); uv=np.zeros(v.shape[:2]+(2,)); lo,hi=v.reshape(-1,3).min(0),v.reshape(-1,3).max(0); w=(v-lo)/np.maximum(hi-lo,1e-6)
        for q,(i,j) in enumerate(((1,2),(0,2),(0,1))): uv[a==q]=np.stack([w[a==q][...,i],w[a==q][...,j]],-1)
        uv=uv*(.36,.15)+(.57,.53)
    if part+'_tag' in d:
        g=d[part+'_tag']; k=~np.array([x.startswith(tuple(gone)) if gone else False for x in g])
        if only: k=np.array([x.startswith(tuple(only)) for x in g])
        v,n,uv=v[k],n[k],uv[k]
    if t is not None: v,n=move(t,v,n)
    return mod,v,n,uv
def weld(v,n,uv):
    v,n,uv=(a.reshape(-1,a.shape[-1]).astype('f8') for a in (v,n,uv)); key=np.round(np.concatenate([v*500,n*50,uv*4096],1)); _,f,i=np.unique(key,axis=0,return_index=True,return_inverse=True); return v[f],n[f],i.reshape(-1,3),uv[f]
LOG=[]
def write(file,look,parts):
    """parts: mesh name -> pieces in the standing pose of this file, or (pieces, file, bone): as they sit on that bone over there"""
    m=M.Model(file); new={}
    for x in m.mesh:
        p=parts.get(x.name.strip().replace('\t','_'))
        if p is None: continue
        A=np.linalg.inv(x.world)
        if isinstance(p,tuple): A=np.linalg.inv(p[1] if isinstance(p[1],np.ndarray) else bone(*p[1:])); p=p[0]
        mod=p[0][0]; v,n,uv=(np.concatenate([q[i] for q in p]) for i in (1,2,3)); v,n=move(A,v,n); v,n,t,uv=weld(v,n,uv); k=x.name.upper(); tex=None if 'FX' in k else 'Housecolor2.tga' if k.startswith('HOUSE') else 'zhn_tread.tga' if k.startswith(('TREADS','DESTROYED')) else f'zhn_{mod}_{look}.tga'
        new[x.name]=M.build(x,v,n,t,np.full(len(t),x.surf[0]),uv,tex=tex); y=M.Mesh(new[x.name]); LOG.append((file,x.name.strip(),len(x.t),len(y.t),shade.leaks(x),shade.leaks(y),x.v.min(0),x.v.max(0),y.v.min(0),y.v.max(0)))
        if not(np.isfinite(y.v).all() and np.isfinite(y.n).all()): raise SystemExit(f'{file} {x.name}: bad numbers')
    gone=[x.name for x in m.mesh if x.name.strip().replace('\t','_') not in parts]; miss=set(parts)-{x.name.strip().replace('\t','_') for x in m.mesh}
    print(file,'kept as it was:',[g.strip() for g in gone],'| NOT FOUND:' if miss else '',miss or ''); open(f'{O}/{file}.w3d','wb').write(m.save(new,set()))
def pic(mod,part,bn,file,only=None):
    """flat little plates: all corners get a spot inside the plate's picture"""
    d=D(mod); v,uv=d[part+'_v'],d[part+'_uv']; f=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); i=int(np.abs(f[:,2]).argmax()); x=next(q for q in ref(file).mesh if q.name.strip()==bn); c=uv[i].mean(0); w=np.array([c,c*.7+uv[i][0]*.3,c*.7+uv[i][1]*.3]); tv=x.v[x.t]; n=x.n[x.t]; return [(mod,*move(x.world,tv.astype(float),n.astype(float)),np.repeat(w[None],len(tv),0).astype(float))]
def treadpic():
    """two links of the track with rubber pads, pins and dirt"""
    S=256; y,x=np.mgrid[:S,:S]/S; u=(x*4)%1; rng=np.random.default_rng(3); a=np.full((S,S,3),(46,42,38),float); g=np.abs(u-.5)
    a[g<.40]=(92,87,78); pad=(g<.30)&((np.abs(y-.26)<.19)|(np.abs(y-.74)<.19)); a[pad]=(66,64,62); edge=(g<.30)&(g>.25)&pad; a[edge]=(96,93,88); a[(np.abs(y-.5)<.045)&(g<.33)]=(120,114,102); a[((y<.05)|(y>.95))&(g<.34)]=(128,121,108)
    nz=np.asarray(Image.fromarray((rng.random((32,32))*255).astype('u1')).resize((S,S),Image.BICUBIC),float)/255; nz=(nz+nz[:,::-1]+nz[::-1])/3; a=a*(.82+.36*nz[...,None]); a=a*(1-.34*nz[...,None])+np.array((128,110,82))*.34*nz[...,None]; return Image.fromarray(np.clip(a,0,255).astype('u1'))
def main():
    L3=('ok','hurt','dead'); os.makedirs(O,exist_ok=True); dds(treadpic(),O+'/zhn_tread.dds')
    for m in ('overlord','addons','gattling','dragon','ecm','inferno','nuke','crawler','outpost'):
        for k in L3: dds(Image.fromarray((D(m)['img_'+k][...,:3]*(.8 if k=='dead' else 1)).astype('u1')).filter(ImageFilter.UnsharpMask(1.6,110,2)),f'{O}/zhn_{m}_{k}.dds')
    b=('belt',); R=lambda m,names:{n:[P(m,n)] for n in names}
    # Overlord and Emperor
    G=-14.6; o='overlord'; a='addons'; tr={f'TREADS{s}0{i}':[P(o,f'TREADS{s}0{i}')] for s in 'LR' for i in (1,2)}; gun=dict(BARREL02=[P(o,'BARREL01')],BARREL01=[P(o,'BARREL01',t=T(y=G))],HOUSECOLOR04=[P(o,'HOUSECOLOR01')],HOUSECOLOR01=[P(o,'HOUSECOLOR01',t=T(y=G))])
    lostO=('belt','skirt01L','skirt12R','drumL'); deadO=('skirt01','skirt12','skirt00L','drum')
    for f,l,g,h in (('nvovrlrd','ok',b,b),('nvovrlrd_d','hurt',lostO,b)):
        rad=[P(o,'RADARDISH01')]; write(f,l,dict(CHASSIS=[P(o,'CHASSIS',g)],TURRET01=[P(o,'TURRET01',h)],RADARDISH01=(rad,'nvovrlrd','RADARDISH01'),HOUSECOLOR02=[P(o,'HOUSECOLOR02')],HOUSECOLOR03=[P(o,'HOUSECOLOR03')],**gun,**tr))
    write('nvovrlrd_d1','dead',dict(CHASSIS=[P(o,'CHASSIS',deadO,T(z=-.7,roll=2))],TURRET01=([P(o,'TURRET01',('roof',))],'nvovrlrd','TURRET01'))); write('nvovrlrd_d2','dead',dict(RADARDISH01=([P(o,'RADARDISH01')],'nvovrlrd','RADARDISH01'))); write('nvovrlrd_d3','dead',dict(BARREL01=[P(o,'BARREL01',t=T(-21,-7.3,-12.6))])); write('nvovrlrd_d4','dead',dict(CHUNK=[P(o,'CHASSIS',t=T(-12.9,-11.9,-5.4),only=('skirt01L',))]))
    HK=dict(HOUSECOLOR06=gun['HOUSECOLOR04'],BARREL01=gun['BARREL02'],HOUSECOLOR05=gun['HOUSECOLOR01'],BARREL02=gun['BARREL01']); etr=dict(TREADSL03=tr['TREADSL01'],TREADSL04=tr['TREADSL02'],TREADSR01_01=tr['TREADSR01'],TREADSR02_01=tr['TREADSR02']); tow=[P(a,'SPEAKER01',t=T(-13.2,0,14.0))]
    def fx(n,dy):
        x=next(q for q in ref('nvovrlrdt').mesh if q.name.strip()==n); v,nn=move(x.world,x.v[x.t].astype(float),x.n[x.t].astype(float)); return [(o,v+(-.3,dy,.3),nn,x.uv[x.t].astype(float))]
    FX=dict(MUZZLEFX01=fx('MUZZLEFX01',2.3),MUZZLEFX02=fx('MUZZLEFX02',-1.2))
    for f,l,g in (('nvovrlrdt','ok',b),('nvovrlrdt_d','hurt',lostO)): write(f,l,dict(CHASSIS01=[P(o,'CHASSIS',g+('skirt',)),P(o,'EMPHULL')],HANK=[P(o,'TURRET01',('roof',)),P(o,'EMPROOF'),P(o,'HOUSECOLOR02')][:2],SPEAKER01=tow,**HK,**etr,**FX))
    hank=lambda p:(p,'nvovrlrdt','HANK'); write('nvovrlrdt_d1','dead',dict(CHASSIS=[P(o,'CHASSIS',('skirt','drum'),T(z=-.7,roll=2))],HANK=hank([P(o,'TURRET01',('roof',)),P(o,'EMPROOF')]),SPEAKER01=(tow,'nvovrlrdt','SPEAKER01'),BARREL02=(HK['BARREL02'],'nvovrlrdt','BARREL02'),HOUSECOLOR05=(HK['HOUSECOLOR05'],'nvovrlrdt','HOUSECOLOR05')))
    for s,l in (('','ok'),('d','hurt')):
        write('nvovrlrd_g'+s,l,dict(GATTLING01=[P(a,'GATTLING01')],TURRET01=[P(a,'TURRET01')],TURRETEL=[P(a,'TURRETEL')],BARREL01=[P(a,'BARREL01')],BARREL02=[P(a,'BARREL01',t=T(y=-6.3))],HOUSECOLORUP01=[P(a,'HOUSECOLORUP01')],HOUSECOLORUP02=[P(a,'HOUSECOLORUP01',t=T(y=-6.3))])); write('nvovrlrd_s'+s,l,dict(SPEAKER01=[P(a,'SPEAKER01')])); write('nvovrlrd_b'+s,l,dict(BUNKER01=[P(a,'BUNKER01')]))
    # Gattling
    g='gattling'; N=('TURRET01','TURRETEL01','BARREL01','HOUSECOLOR01','HOUSECOLOR02','HOUSECOLOR03','TREADSL01','TREADSR01')
    for f,l in (('nvgatttank','ok'),('nvgatttank_d','hurt')): write(f,l,dict(CHASSIS=[P(g,'CHASSIS')],**R(g,N)))
    write('nvgatttank_d1','dead',dict(CHASSIS=[P(g,'CHASSIS',b,T(z=-.5,roll=-2))],HOUSECOLOR01=[P(g,'HOUSECOLOR01',t=T(z=-.5,roll=-2))],TREADS01=[P(g,'TREADSL01',t=T(y=1.6,roll=7))],TREADS02=[P(g,'TREADSR01',t=T(z=-.4,roll=-2))]))
    write('nvgatttank_d2','dead',dict(NVGATTTANK_D2=[P(g,'TURRET01',('radar',),T(5.9,-.1,-12.5))])); write('nvgatttank_d3','dead',dict(NVGATTTANK_D3=[P(g,'TURRET01',t=T(10.0,-.1,-19.2),only=('radar',))]))
    # Dragon
    g='dragon'; N=('TURRET','TURRETEL','HOUSECOLOR01','HOUSECOLOR02','HOUSECOLOR03','TREADSL01','TREADSR01')
    for f,l,q in (('nvdragon','ok',b),('nvdragon_d','hurt',('belt','skirt1L','skirt2R'))): write(f,l,dict(CHASSIS=[P(g,'CHASSIS',q)],**R(g,N)))
    write('nvdragon_d1','dead',dict(CHASSIS=[P(g,'CHASSIS',('tankL','skirt1','skirt2L','blade'),T(z=-.4,roll=2))],HOUSECOLOR01=[P(g,'HOUSECOLOR01',t=T(z=-.4,roll=2))])); write('nvdragon_d2','dead',dict(OBJECT01=[P(g,'CHASSIS',t=T(6.5,-2.75,-8.6),only=('tankL',))])); write('nvdragon_d3','dead',dict(TURRET=[P(g,'TURRET',t=T(-3.6,0,-11.6)),P(g,'TURRETEL',t=T(-3.6,0,-11.6))]))
    # ECM
    g='ecm'; N=('HOUSECOLOR06','TREADSL01','TREADSR02')
    for f,l,q in (('nvbanshee','ok',b),('nvbanshee_d','hurt',('belt','mastL'))): write(f,l,dict(CHASIS=[P(g,'CHASIS',q)],TURRET01=[P(g,'TURRET01')],**R(g,N)))
    write('nvbanshee_d1','dead',dict(CHASSIS=[P(g,'CHASIS',('mast','beltR'),T(z=-.5,roll=3))],TREADSR02=[P(g,'TREADSR02',t=T(z=-.5,roll=3))])); write('nvbanshee_d2','dead',dict(TURRET05=([P(g,'TURRET01')],'nvbanshee','TURRET01')))
    # Inferno
    g='inferno'; N=('TURRET','BARREL01','HOUSECOLOR01','HOUSECOLOR02','TREADSL01','TREADSR01')
    for f,l in (('nvinferno','ok'),('nvinferno_d','hurt')): write(f,l,dict(CHASSIS=[P(g,'CHASSIS')],**R(g,N)))
    on=lambda p:(p,'nvinferno','CHASSIS'); write('nvinferno_d1','dead',dict(CHASSIS=on([P(g,'CHASSIS')]),DESTROYED01=(R(g,N)['TREADSL01'],'nvinferno','TREADSL01'),DESTROYED02=(R(g,N)['TREADSR01'],'nvinferno','TREADSR01'),TURRET=([P(g,'TURRET',('gun',))],'nvinferno','TURRET'))); write('nvinferno_d2','dead',dict(NVINFERNO_D2=[P(g,'BARREL01',t=T(-16.7,0,-12.8))])); write('nvinferno_d3','dead',dict(OBJECT01=[P(g,'TURRET',t=T(5,3.4,-18.3),only=('gun',))]))
    # Nuke Cannon: the halves and the lowered gun are placed so that they end exactly where the closed turret stands
    g='nuke'; E_=bone('nvnukecn','TURRETEL'); EL=[P(g,'EL',t=E_)]; BA=[P(g,'BARREL01',t=E_)]; up=T(z=.36); F0,F1=pose('nvnukecn',0),pose('nvnukecn',100); up=F1['TURRETEL']@np.linalg.inv(E_)
    arm={f'ARM0{i}':([P(g,'ARM01')],'nvnukecn','ARM01') for i in (1,2,3,4)}; jack={f'HOUSECOLOR0{i}':([P(g,'HCJACK') if 0 else P(g,'HOUSECOLOR01')],'nvnukecn','HOUSECOLOR01') for i in (1,2,3,4)}; toes=lambda f:{f'TOE{i:02d}':pic(g,'TOE',f'TOE{i:02d}',f) for i in range(1,13)}; tn={f'TREADS{s}0{i}':[P(g,f'TREADS{s}0{i}')] for s in 'LR' for i in (1,2)}
    back=lambda p,b_:([(q[0],*move(up,q[1],q[2]),q[3]) for q in p],F1[b_])
    def nk(q): return dict(CHASSIS=[P(g,'CHASSIS',q)],TURRET01=[P(g,'TF',t=T(.03)),P(g,'TB')],TURRETEL=EL,BARREL01=BA,TURRETFRONT=back([P(g,'TF')],'TURRETFRONT'),TURRETBACK=back([P(g,'TB')],'TURRETBACK'),ELEVATIONBARREL=back(EL,'ELEVATIONBARREL'),GUNBARREL=back(BA,'GUNBARREL'),LIFTERS=[P(g,'LIFTERS')],HOUSECOLOR05=[P(g,'HOUSECOLOR05')],**arm,**jack,**tn)
    write('nvnukecn','ok',dict(**nk(b),**toes('nvnukecn'))); write('nvnukecn_d','hurt',dict(**nk(('belt','skirt01L','skirt12R')),**toes('nvnukecn_d')))
    write('nvnukecn_d1','dead',dict(CHASSIS=[P(g,'CHASSIS',('skirt01','skirt12','skirt10L'),T(z=-.8,roll=-2))],TURRET01=back([P(g,'TB')],'TURRETBACK'),BARREL01=back(EL,'ELEVATIONBARREL'),BARREL02=back(BA,'GUNBARREL')))
    write('nvnukecn_d2','dead',dict(TURRET02=([(q[0],q[1]-(-2.38,0,7.1),q[2],q[3]) for q in [P(g,'TF')]],np.eye(4)) if 0 else [P(g,'TF',t=T(2.38,0,-7.1))])); write('nvnukecn_d3','dead',dict(ARM01=[P(g,'ARM01',t=T(-11,8.8,-6.5))])); write('nvnukecn_d4','dead',dict(ARM03=[P(g,'CHASSIS',t=T(21.9,0,-9.7),only=('shell',))]))
    # Troop Crawlers
    g='crawler'; W0={1:(11.1,1),2:(3.9,1),3:(-14.7,1),4:(-7.5,1),5:(-14.7,-1),6:(-7.5,-1),7:(3.9,-1),8:(11.1,-1)}
    def wheel(mod,part,cx,cy,cz,x,s): return [P(mod,part,t=T(x-cx) if s>0 else T(x-cx,-2*cy)@T(turn=180,about=(cx,cy,cz)))]
    WH={f'WHEEL0{i}':wheel(g,'WHEEL01',11.1,6.85,3.1,x,s) for i,(x,s) in W0.items()}; HC=[P(g,'HOUSECOLOR')]
    for s,l in (('','ok'),('_d','hurt')): write('nvtcrawler'+s,l,dict(BOX01=[P(g,'BOX01')],HOUSECOLOR=HC,**WH)); write('nvtclri'+s,l,{'GENERALS MOD':[P(g,'BOX01'),P(g,'ARMOUR')],'HOUSECOLOR':HC,**WH})
    lw={k:(WH[k],'nvtcrawler',k) for k in ('WHEEL02','WHEEL04','WHEEL06','WHEEL08')}
    write('nvtcrawler_d1','dead',dict(BOX01=([P(g,'BOX01')],'nvtcrawler','BOX01'),HOUSECOLOR=[P(g,'HOUSECOLOR',t=T(z=-3.3))],**lw)); write('nvtclri_d1','dead',dict(BOX01=([P(g,'BOX01'),P(g,'ARMOUR')],'nvtcrawler','BOX01'),HOUSECOLOR=[P(g,'HOUSECOLOR',t=T(z=-3.3))],**lw))
    for i in (2,3,4,5): write(f'nvtcrawler_d{i}','dead',{f'NVTCRAWLER_D{i}':[P(g,'WHEEL01',t=T(roll=(0,8,-25,12)[i-2])@T(-11.1,-6.85,-3.1))]})
    # Listening Outpost
    g='outpost'; TI={f'TIRE0{i}':wheel(g,'TIRE01',13.1,4.65,2.33,x,s) for i,(x,s) in {1:(13.1,1),2:(13.1,-1),3:(-10.4,1),4:(-10.4,-1)}.items()}; r_='nvloutpost_a'
    for s,l in (('','ok'),('_d','hurt')): write('nvloutpost'+s,l,dict(CHASSIS=[P(g,'CHASSIS')],HOUSECOLOR02=[P(g,'HOUSECOLOR02')],**TI))
    flip=T(y=9.44); mir=lambda p,pn: ([(q[0],q[1]*(1,-1,1),q[2]*(1,-1,1),q[3]) for q in p]); rev=lambda p:[(q[0],q[1][:,::-1],q[2][:,::-1],q[3][:,::-1]) for q in p]      # the other arm is a mirror image
    AR=[P(g,'ARM05')]; JK=[P(g,'HOUSECOLOR04')]; UP=lambda f:dict(ARM05=(AR,r_,'ARM05'),ARM06=(rev(mir(AR,0)),r_,'ARM06'),HOUSECOLOR04=(JK,r_,'HOUSECOLOR04'),HOUSECOLOR05=(rev(mir(JK,0)),r_,'HOUSECOLOR05'),BOX31=([P(g,'BOX31')],r_,'BOX31'),LINE27=([P(g,'LINE27')],r_,'LINE27'),TURRET01=([P(g,'TURRET01')],r_,'TURRET01'),SMALLDISH=([P(g,'SMALLDISH')],r_,'SMALLDISH'),HOUSECOLOR01=([P(g,'HOUSECOLOR01')],r_,'HOUSECOLOR01'),HOUSECOLOR03=([P(g,'HOUSECOLOR03')],r_,'HOUSECOLOR03'),**{f'TOE{i}':pic(g,'TOE',f'TOE{i}',f) for i in range(13,19)})
    for s in 'abc': write('nvloutpost_'+s,'ok',UP('nvloutpost_'+s)); write(f'nvloutpost_{s}d','hurt',UP(f'nvloutpost_{s}d'))
    lean=T(z=-.45,roll=8.7,about=(0,0,6)); K=UP('nvloutpost_d1'); K.update(CHASSIS=[P(g,'CHASSIS',t=lean)],HOUSECOLOR02=[P(g,'HOUSECOLOR02',t=lean)],**{k:(v,'nvloutpost',k) for k,v in TI.items()}); write('nvloutpost_d1','dead',K)
    write('nvloutpost_d2','dead',dict(OBJECT01=([P(g,'BOX31')],r_,'BOX31'))); write('nvloutpost_d3','dead',dict(CHASSIS=[P(g,'CHASSIS',t=T(-14.1,0,-7.9),only=('cab',))])); write('nvloutpost_d4','dead',dict(ARM05=([P(g,'ARM05',t=T(-3.6,4.7,-4))],np.eye(4)))); write('nvloutpost_d5','dead',dict(NVLOUTPOST_D5=[P(g,'LINE27',t=T(-17,.2,-15))]))
def pose(file,fr):
    """where the bones stand at a frame of the file's own movement"""
    m=ref(file); A=next(x for i,_,x in m.top if i==0x200); p={i:x for i,_,x in w3d.chunks(next(x for i,_,x in m.top if i==0x100))}[0x102]; ch={}; out=[]
    for k,_,y in w3d.chunks(A):
        if k==0x202: f,l,vl,fl,pv,_p=struct.unpack_from('<HHHHHH',y); ch[(pv,fl)]=(f,l,np.frombuffer(y[12:12+4*vl*(l-f+1)],'<f4').reshape(-1,vl))
    def q2m(q):
        x,y,z,w=q; R=np.eye(4); R[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; return R
    for k in range(len(p)//60):
        par,=struct.unpack_from('<i',p,60*k+16); B=np.eye(4); B[:3,3]=struct.unpack_from('<3f',p,60*k+20); B=B@q2m(struct.unpack_from('<4f',p,60*k+44)); t=np.eye(4)
        for a in range(3):
            if (k,a) in ch: f,l,d=ch[(k,a)]; t[a,3]=d[fr-f,0] if f<=fr<=l else 0
        if (k,6) in ch:
            f,l,d=ch[(k,6)]; t=t@q2m(d[fr-f]) if f<=fr<=l else t
        out.append((out[par] if par>=0 else np.eye(4))@B@t)
    return {b[0]:q for b,q in zip(m.bones,out)}
if __name__=='__main__':
    main(); tot={}
    for f,n,a,b,la,lb,*_ in LOG: t=tot.setdefault(f,[0,0]); t[0]+=a; t[1]+=b
    print('triangles',{f:tuple(t) for f,t in tot.items()}); print('open shadows',[(f,n,la,lb) for f,n,_,_,la,lb,*_ in LOG if lb>la])
