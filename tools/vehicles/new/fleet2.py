"""fleet2.py: the American and GLA vehicles, and the dozers and the Chinese truck, into the game's own model files (same bones, same part names).
Most meshes are found by their name; the places of flying pieces come from the piece that the game itself used there"""
import sys; from fleet import *; import fleet as F
from PIL import Image, ImageFilter
b=('belt',)
def box_(x): w=x.v@x.world[:3,:3].T+x.world[:3,3]; return w.min(0),w.max(0)
def mesh(file,n): return next(x for x in ref(file).mesh if x.name.strip()==n)
def mid(P_): v=np.concatenate([p[1].reshape(-1,3) for p in P_]); return (v.min(0)+v.max(0))/2
def shift(P_,t): return [(q[0],q[1]+np.asarray(t,float),q[2],q[3]) for q in P_]
def turn(P_,A): return [(q[0],*move(A,q[1],q[2]),q[3]) for q in P_]
def wheelat(mod,part,file,n,base=None,bn=None):
    x=mesh(file,n); w=[P(mod,part)]; c=mid(w); s=mesh(base or file,bn or n); side=1 if s.world[1,3]>=C0.get(mod,0) else -1; lo,hi=box_(x); g=(lo+hi)/2; g[1]=2*C0.get(mod,0)-sum(q[1] for q in box_(mesh(file,'TIRE01')))/2 if mod=='avenger' and n=='TIRE02' else g[1]; p=np.array([x.world[0,3],g[1],x.world[2,3]]); w=shift(w,-c); w=w if side>0 else turn(w,T(turn=180)); lean=x.world[:3,:3]@np.linalg.inv(s.world[:3,:3]) if base else np.eye(3); A=np.eye(4); A[:3,:3]=lean; A[:3,3]=p; return turn(w,A)
C0=dict(humvee=-.5,ambulance=0,avenger=-.4)
def nil(mod,at): a=np.array([(0,0,0),(.1,0,0),(0,.1,0),(0,0,.1)],float)+at; t=a[[[0,2,1],[0,1,3],[0,3,2],[1,2,3]]]; n=np.repeat(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])[:,None],3,1); n/=np.linalg.norm(n,axis=2,keepdims=True); return [(mod,t,n,np.zeros((4,3,2)))]
def parts(mod): return {k[:-2] for k in D(mod) if k.endswith('_v')}
def whole(mod,files,tires={},alias={},gone=b,hurt=b,extra=lambda f:{}):
    """files: (name, look)"""
    for f,look in files:
        m=ref(f); K={}
        for x in m.mesh:
            n=x.name.strip(); q=n.replace('\t','_')
            if q in alias: K[q]=alias[q]() if callable(alias[q]) else [P(mod,*([alias[q]] if isinstance(alias[q],str) else alias[q]))]
            elif q in tires: K[q]=wheelat(mod,tires[q],f,n)
            elif q in parts(mod): K[q]=[P(mod,q,hurt if look=='hurt' and q==MAIN.get(mod,'CHASSIS') else gone)]
        K.update(extra(f)); write(f,look,K)
MAIN=dict(microwave='BOX01',cnsupply='NVSSUPPLYTK')
def deb(file,mod,M_):
    """flying pieces: mesh -> pieces; they are put where the old piece had its middle"""
    write(file,'dead',{n.replace('\t','_'):shift(p,(lambda b_:(b_[0]+b_[1])/2)(box_(mesh(file,n)))-mid(p)) for n,p in M_.items()})
def wreck(file,mod,hull,base,tires={},x=0,z=-.5,roll=2,gone=b,more={},hullname='CHASSIS'):
    """hull: names in the module that make the burnt hull"""
    A=T(x,0,z,roll=roll); K={hullname:[P(mod,h,gone,A) for h in hull]}
    for n,(part,bn) in tires.items(): K[n]=wheelat(mod,part,file,n,base,bn)
    for n,v in more.items(): K[n]=turn(v,A)
    write(file,'dead',K)
def W4(part='TIRE01',n=4,**o): return {**{f'TIRE{i:02d}':part for i in range(1,n+1)},**o}
ALLMODS='crusader laser paladin humvee ambulance avenger tomahawk microwave sentry usdozer cndozer cnsupply glatank marauder quad toxin buggy bombtruck scud techtruck techjeep techvan radarvan battlebus bike worker'.split()
def have(m): return os.path.exists(f'{BK}/{m}.npz')
def main():
    os.makedirs(O,exist_ok=True)
    for m in ALLMODS:
        if not have(m): print('NOT BAKED',m); continue
        if m=='worker': continue
        for k in ('ok','hurt','dead'): dds(Image.fromarray((D(m)['img_'+k][...,:3]*(.8 if k=='dead' else 1)).astype('u1')).filter(ImageFilter.UnsharpMask(1.6,110,2)),f'{O}/zhn_{m}_{k}.dds')
    def two(f): return ((f,'ok'),(f+'_d','hurt'))
    def crusader():
        m='crusader'; whole(m,two('avleopard'),hurt=('belt','skirt0','skirt2')); wreck('avleopard_d1',m,['CHASSIS'],'avleopard',gone=('skirt1',)); deb('avleopard_d2',m,{'TURRET':[P(m,'TURRET')]}); deb('avleopard_d3',m,{'BARREL01':[P(m,'BARREL01')]})
    def laser():
        m='laser'; whole(m,two('avlasertnk')); wreck('avlasertnk_d1',m,['CHASSIS'],'avlasertnk',more={'BOX01':[P(m,'BOX01')],'TREADSR01':[P(m,'TREADSR01')],'TREADSL01':[P(m,'TREADSL01')]})
    def paladin():
        m='paladin'; whole(m,two('avpaladin')); wreck('avpaladin_d1',m,['CHASSIS'],'avpaladin',x=-1.1,more={'HOUSECOLOR03':[P(m,'HOUSECOLOR03')]}); deb('avpaladin_d2',m,{'AVPALADIN_D2':[P(m,'TURRET01')]}); deb('avpaladin_d3',m,{'AVPALADIN_D3':[P(m,'BARREL01')]})
    def humvee():
        m='humvee'; whole(m,two('avhummer'),W4()); wreck('avhummer_d1',m,['CHASSIS'],'avhummer',z=-2.0,roll=3); deb('avhummer_d2',m,{'TIRE01':[P(m,'TIRE01')]}); deb('avhummer_d3',m,{'DOOR02':[P(m,'TURRETUP01')]})
    def ambulance():
        m='ambulance'; whole(m,two('avambulance'),W4()); wreck('avambulance_d1',m,['CHASSIS'],'avambulance',z=-2.0,roll=-3); deb('avambulance_d2',m,{'BACKDOOR01':[P(m,'BACKDOOR01')]}); deb('avambulance_d3',m,{'TIRE02':[P(m,'TIRE01')]})
    def avenger():
        m='avenger'; on=lambda *n:[P(m,q) for q in n]; J='avavnger_g'
        for f,l in (('avavnger','ok'),('avavnger_d','hurt')):
            G=ref(f); K={}; up=dict(TURRET01='TURRET01',TURRETEL01='TURRETEL01',BARREL01='BARREL01',HOUSECOLOR03='HOUSECOLOR03',HOUSECOLOR04='HOUSECOLOR04',BARREL='BARREL01',HOUSECOLOR02_TU='HOUSECOLOR04',BARREL02='BARREL02')
            for x in G.mesh:
                n=x.name.strip(); q=n.replace('\t','_')
                if q.startswith('TIRE'): K[q]=wheelat(m,'TIRE01',f,n)
                elif q in ('CHASSIS','CHASSIS01'): K[q]=on('CHASSIS')
                elif q in ('HOUSECOLOR01','HOUSECOLOR02','LASER01'): K[q]=on(q)
                elif q in up and up[q] in parts(m):
                    r='HOUSECOLOR04' if q=='HOUSECOLOR02_TU' else 'BARREL01' if q=='BARREL' else q; K[q]=(on(up[q]),J,r) if any(a[0].strip().upper()==r for a in ref(J).bones) else on(up[q])
            write(f,l,K)
        for f,l in (('avavnger_g','ok'),('avavnger_gd','hurt')): write(f,l,{q:(on(w),J,{'BARREL':'BARREL01','HOUSECOLOR02':'HOUSECOLOR04'}.get(q,q)) for q,w in dict(TURRET01='TURRET01',TURRETEL01='TURRETEL01',BARREL01='BARREL01',HOUSECOLOR03='HOUSECOLOR03',HOUSECOLOR04='HOUSECOLOR04',BARREL='BARREL01',HOUSECOLOR02='HOUSECOLOR04').items() if any(x.name.strip()==q for x in ref(f).mesh)})
        A=T(z=-1.2,roll=-3); K={'CHASSIS01':[P(m,'CHASSIS',b,A)],**{n:wheelat(m,'TIRE01','avavnger_d1',n,'avavnger',w) for n,w in (('04','TIRE04'),('03','TIRE03'))}}
        K['02']=turn([P(m,'TIRE01')],T()) ; K['02']=shift(K['02'],np.array([9.5,-8.0,2.0])-mid(K['02']))
        for n,p in (('GUNS','BARREL01'),('HOUSECOLOR02','HOUSECOLOR04'),('TURRET12','TURRET01'),('BARREL02','BARREL02')):
            if p in parts(m): lo,hi=box_(mesh('avavnger_d1',n)); K[n]=shift(on(p),(lo+hi)/2-mid(on(p)))
        write('avavnger_d1','dead',K); deb('avavnger_d2',m,{'AVAVNGER_D2':on('TURRET01')}); deb('avavnger_d3',m,{'AVAVNGER_D3':on('BARREL01')}); deb('avavnger_d4',m,{'AVAVNGER_D4':on('TURRETEL01')}); deb('avavnger_d5',m,{'AVAVNGER_D5':on('TIRE01')})
    def tomahawk():
        m='tomahawk'; whole(m,two('avtomahawk'),gone=(),hurt=('skirt0L',)); wreck('avtomahawk_d1',m,['CHASSIS'],'avtomahawk',gone=('skirt0L',)); deb('avtomahawk_d2',m,{'AVTOMAHAWK_D2':[P(m,'RADAR')]}); deb('avtomahawk_d3',m,{'AVTOMAHAWK_D3':[P(m,'TURRET',t=T(turn=0))]}); deb('avtomahawk_d4',m,{'AVTOMAHAWK_D4':[P(m,'TURRETEL')]})
        for f,l in (('avtomahawk_m','ok'),('avtomahawk_md','hurt')): write(f,l,{'MISSILE01':[P(m,'MISSILE',t=T(-.1,3.85,-11.25))],'HOUSECOLOR01':[P(m,'HOUSECOLOR03',t=T(-.1,3.85,-11.25))]})
    def microwave():
        m='microwave'; whole(m,(('avthundrblt','ok'),('avthundrblt_d','hurt')),alias=dict(CHASSIS='BOX01'))
        wreck('avthundrblt_d1',m,['BOX01'],'avthundrblt',hullname='BOX01'); deb('avthundrblt_d3',m,{'BOX01':[P(m,'HOUSECOLOR01')]})
    def sentry():
        m='sentry'; W_={n:(lambda n=n:nil(m,(0,0,3))) for n in ('WHEELSL01','WHEELSR01')}; whole(m,two('avsentry'),alias=W_)
        c=lambda n,p:shift(p,(lambda q:(q[0]+q[1])/2)(box_(mesh('avsentry_d1',n)))-mid(p)); R_=lambda n,r:turn([P(m,n)],T(roll=r)); A=T(z=-.6,roll=3)
        write('avsentry_d1','dead',dict(CHASSIS02=turn([P(m,'CHASSIS')],A),TREADSL10=turn([P(m,'TREADSL01')],A),WHEELSL09=nil(m,(0,0,3)),TURRET01=c('TURRET01',R_('TURRET01',-12)),TURRETUP09=c('TURRETUP09',R_('TURRETUP09',-12)),OBJECT01=c('OBJECT01',R_('OBJECT01',-20)),HOUSECOLOR01=nil(m,(-4,0,4)),HOUSECOLOR02=nil(m,(0,0,4)),HOUSECOLOR04=nil(m,(2,0,4)),OBJECT04=nil(m,(1,0,4))))
        deb('avsentry_d2',m,{'AVSENTRY_D2':[P(m,'OBJECT01')]}); deb('avsentry_d3',m,{'AVSENTRY_D3':[P(m,'TURRETUP09')]}); deb('avsentry_d4',m,{'AVSENTRY_D4':[P(m,'TURRET01')]})
    def usdozer():
        m='usdozer'; whole(m,(('avconstdoz','ok'),('avconstdoz_a','ok'),('avconstdoz_ad','hurt'),('avconstdoz_d','hurt')),W4()); wreck('avconstdoz_d1',m,['CHASSIS'],'avconstdoz',x=5.5,z=-1.8,more={'ARMS':[P(m,'ARMS')],'TIRE01':wheelat(m,'TIRE01','avconstdoz','TIRE01')}); deb('avconstdoz_d2',m,{'TIRE01':[P(m,'TIRE01')]}); deb('avconstdoz_d3',m,{'BUCKET':[P(m,'BUCKET')]}); deb('avconstdoz_d4',m,{'ARMS':[P(m,'ARMS')]})
    def cndozer():
        m='cndozer'; whole(m,(('nvconstdoz','ok'),('nvconstdoz_a','ok'),('nvconstdoz_ad','hurt'),('nvconstdoz_d','hurt'))); wreck('nvconstdoz_d1',m,['CHASSIS'],'nvconstdoz',x=6.0,z=-.6,gone=()); deb('nvconstdoz_d2',m,{'BUCKET':[P(m,'BUCKET')]}); deb('nvconstdoz_d3',m,{'ARMS':[P(m,'ARMS')]})
    def cnsupply():
        m='cnsupply'; t=dict(TIRE01='TIRE01',TIRE02='TIRE01',TIRE03='TIRE03',TIRE04='TIRE03',TIRE05='TIRE03',TIRE06='TIRE03'); whole(m,two('nvssupplytk'),t); wreck('nvssupplytk_d1',m,['NVSSUPPLYTK'],'nvssupplytk',{n:(p,n) for n,p in t.items() if n!='TIRE03'},z=-.9,hullname='NVSSUPPLYTK'); deb('nvssupplytk_d3',m,{'NVSSUPPLYTK_D3':[P(m,'TIRE03')]})
    def glatank():
        m='glatank'; whole(m,two('uvlitetank'),hurt=('belt','skirtAL','cageR')); wreck('uvlitetank_d1',m,['CHASSIS'],'uvlitetank',gone=('belt','skirtA','cageL'),more={'TREADSR01':[P(m,'TREADSR01')],'TREADSL01':[P(m,'TREADSL01')]}); write('uvlitetank_d2','dead',{'TURRET01':shift([P(m,'TURRET01')],(0,0,-8.2)),'MISSLERACK01':shift([P(m,'MISSLERACK01')],(0,0,-8.2))}); deb('uvlitetank_d3',m,{'UVLITETANK_D3':[P(m,'BARREL01')]})
        a=-np.arctan2(.66,.75); R_=np.eye(4); R_[:3,:3]=[[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]]; at=lambda n:turn(shift([P(m,n)],(1.2,3.75,-13.9)),R_); write('uvlitetank_m','ok',{'MISSILE':at('WEAPONA01'),'HOUSECOLOR02':at('HOUSECOLOR02')})
    def marauder():
        m='marauder'; whole(m,two('uvmarauder'),hurt=('belt','skirt0L','cageR')); wreck('uvmarauder_d1',m,['CHASSIS'],'uvmarauder',gone=('belt','cage','skirt2L'),more={'TREADS01':[P(m,'TREADSL01')],'TREADS02':[P(m,'TREADSR01')]}); deb('uvmarauder_d2',m,{'UVMARAUDER_D2':[P(m,'BARREL01')]}); deb('uvmarauder_d3',m,{'UVMARAUDER_D3':turn([P(m,'CHASSIS',t=T(),only=('skirt0L',))],T(roll=0))}); deb('uvmarauder_d4',m,{'UVMARAUDER_D4':[P(m,'TURRET')]})
    def quad():
        m='quad'; B1=lambda y,z:(lambda:[P(m,'BARREL01',t=T(y=y-3.8,z=z-14.7))]); B2=lambda y,z:(lambda:[P(m,'BARRELUP01',t=T(y=y-5.05,z=z-15.9))]); al=dict(BARREL02=B1(3.8,12.5),BARREL03=B1(-3.9,14.7),BARREL04=B1(-3.9,12.5),OBJECT02='OBJECT01')
        for g in '12': al.update({f'BARRELUP0{g}01':B2(5.05,15.9),f'BARRELUP0{g}02':B2(5.05,12.15),f'BARRELUP0{g}03':B2(-5.2,12.15),f'BARRELUP0{g}04':B2(-5.2,15.85)})
        whole(m,two('uvquadcann'),W4(n=2),al,hurt=('belt','cageL')); wreck('uvquadcann_d1',m,['CHASSIS'],'uvquadcann',{'TIRE02':('TIRE01','TIRE02')},gone=('belt','cageL'),z=-.8,more={'TREADSL01':[P(m,'TREADSL01')],'TREADSR01':[P(m,'TREADSR01')]}); deb('uvquadcann_d2',m,{'UVQUADCANN_D2':[P(m,'BARREL01')]}); deb('uvquadcann_d3',m,{'UVQUADCANN_D3':[P(m,'TIRE01')]})
    def toxin():
        m='toxin'; al=dict(TOXTANKS00='TANK0',TOXTANKS01=lambda:[P(m,'TANK0',t=T(z=1.6))],TOXTANKS03='TANK3',HOUSECOLOR01='HC1',HOUSECOLOR02='HC2',HOUSECOLOR04=lambda:[P(m,'HOUSECOLOR04'),P(m,'HC2')]); whole(m,two('uvtoxintrk'),dict(TIRE01='TIRE01',TIRE02='TIRE01',TIRE03='TIRE03',TIRE04='TIRE03'),al); wreck('uvtoxintrk_d1',m,['CHASSIS'],'uvtoxintrk',z=-3.2,roll=-3); deb('uvtoxintrk_d2',m,{'TURRET':[P(m,'TURRET'),P(m,'TURRETEL')]}); deb('uvtoxintrk_d3',m,{'TIRE01':[P(m,'TIRE01')]}); deb('uvtoxintrk_d4',m,{'TIRE03':[P(m,'TIRE03')]}); deb('uvtoxintrk_d5',m,{'UVTOXINTRK_D5':[P(m,'TANK0')]})
    def buggy():
        m='buggy'; whole(m,two('uvrockbug'),W4()); wreck('uvrockbug_d1',m,['CHASSIS'],'uvrockbug',{n:('TIRE01',n) for n in W4()},z=-.4,roll=0); deb('uvrockbug_d2',m,{'TIRE02':[P(m,'TIRE01')]}); deb('uvrockbug_d3',m,{'CHASSIS':[P(m,'TURRET')]})
    def bombtruck():
        m='bombtruck'; whole(m,two('uvbmbtruk'),W4(n=6),dict(BOMBLOAD03='BOMBLOAD04',BOMBLOAD04='BOMBLOAD04')); wreck('uvbmbtruk_d1',m,['CHASSIS'],'uvbmbtruk',z=-1.9); deb('uvbmbtruk_d2',m,{'TIRE05':[P(m,'TIRE01')]})
    def scud():
        m='scud'; t=W4(n=8); al=dict(TURRETUP01='TURRET',TURRETUP02='TURRET'); whole(m,two('uvscudlchr')+(('uvscudlchrhd','ok'),),t,al); up=lambda x,*n:{n_:[P(m,p,t=T(x,0,-11.9))] for n_,p in n}
        write('uvscudlchr_b','ok',up(22.2,('HOUSECOLOR03','HOUSECOLOR03'),('WEAPONB01','WEAPONB01'))); write('uvscudlchr_c','ok',up(22.2,('HOUSECOLOR04','HOUSECOLOR04'),('WEAPONC01','WEAPONC01'))); write('uvscudlchr_m','ok',up(22.1,('HOUSECOLOR02','HOUSECOLOR02'),('MISSILE','WEAPONA01'))); write('uvscudlchr_dm','hurt',up(3.1,('HOUSECOLOR02','HOUSECOLOR02'),('MISSILE','WEAPONA01')))
        wreck('uvscudlchr_d1',m,['CHASSIS','TURRETEL'],'uvscudlchr',z=-1.6); deb('uvscudlchr_d3',m,{'UVSCUDLCHR_D3':[P(m,'TIRE01')]})
    def tech(m,f,dead,wheels):
        whole(m,two(f),W4()); d,dx,dz=dead; wreck(f+'_d1',m,['CHASSIS'],f,{n:('TIRE01',n) for n in d},x=dx,z=dz); [deb(w,m,{w.upper():turn([P(m,'TIRE01')],T(roll=r))}) for w,r in wheels]
    def techtruck(): tech('techtruck','uvtechtrck',(('TIRE04','TIRE01'),2.0,-1.2),(('uvtechtrck_d3',0),('uvtechtrck_d4',0)))
    def techjeep(): tech('techjeep','uvtechjeep',(('TIRE02','TIRE03'),0,-1.0),(('uvtechjeep_d3',90),))
    def techvan(): tech('techvan','uvtechvan',(('TIRE03','TIRE02','TIRE04'),-.4,-.8),(('uvtechvan_d3',0),))
    def radarvan():
        m='radarvan'; whole(m,two('uvradarvan'),W4()); wreck('uvradarvan_d1',m,['CHASSIS'],'uvradarvan',{n:('TIRE01',n) for n in ('TIRE04','TIRE03','TIRE02')},z=-.8); deb('uvradarvan_d2',m,{'UVRADARVAN_D2':[P(m,'RADARPIECE01')]}); deb('uvradarvan_d3',m,{'UVRADARVAN_D3':[P(m,'RADAR')]}); deb('uvradarvan_d4',m,{'UVRADARVAN_D4':[P(m,'TIRE01')]})
    def battlebus():
        m='battlebus'; whole(m,two('uvbattbus')+(('uvbattbushd','ok'),),W4()); wreck('uvbattbus_d1',m,['CHASSIS'],'uvbattbus',z=-1.6,roll=-2,more={'BUSUP01':[P(m,'BUSUP01')],'BUSUP02':[P(m,'BUSUP02')]}); deb('uvbattbus_d3',m,{'TIRE03':[P(m,'TIRE01')]})
    def bike():
        m='bike'; L=[k[8:-4] for k in w3d.I if k.startswith('art\\w3d\\uvcombike')]; t=dict(TIRE00='TIRE01',TIRE01='TIRE01')
        for f in sorted(set(L)-{'uvcombike_d1'}):
            try: ms={x.name.strip() for x in ref(f).mesh}
            except Exception: continue
            if {'CHASIS','SHOCK','TIRE00','TIRE01','HANDLEBAR'}<=ms: C0[m]=-9; whole(m,((f,'hurt' if re.search(r'd$',f) else 'ok'),),t)
            else: print('bike, other meshes:',f,sorted(ms))
    def worker():
        m='worker'; d=D(m); from worker_bones import BONES; sk=ref('uiwrkr_skl').bones; M0=ref('uiwrkr_skn'); x=next(q for q in M0.mesh if q.name.strip()=='WORKER'); V_,N_,T_,U_,I_=[],[],[],[],[]; S_=d['img_ok'].shape[0]; A=Image.new('L',(S_,S_),255); from PIL import ImageDraw; dr=ImageDraw.Draw(A)
        for n,b_ in BONES.items():
            q=P(m,n,()); v,nn=move(np.linalg.inv(sk[b_][2]),q[1],q[2]); v,nn,t,uv=weld(v,nn,q[3]); T_.append(t+sum(map(len,V_))); V_.append(v); N_.append(nn); U_.append(uv); I_+=[b_]*len(v)
            for k in np.flatnonzero(d[n+'_tag']=='team'): p=q[3][k]*(S_,-S_)+(0,S_); c=p.mean(0); dr.polygon([tuple(c+(w-c)*1.08) for w in p],fill=0,outline=0)
        raw=M.build(x,*map(np.concatenate,(V_,N_,T_)),np.full(sum(map(len,T_)),x.surf[0]),np.concatenate(U_),tex='ZHCA_zhnworker.tga'); inf=np.zeros((len(I_),4),'<u2'); inf[:,0]=I_; raw=b''.join(M.put(i,inf.tobytes() if i==0xe else c,s) for i,s,c in w3d.chunks(raw)); open(O+'/uiwrkr_skn.w3d','wb').write(M0.save({x.name:raw},set())); px=d['img_ok'][...,:3].astype(float); px*=np.where(np.asarray(A)[...,None]>0,.66,.88); im=Image.fromarray(px.astype('u1')).filter(ImageFilter.UnsharpMask(1.2,90,2)).convert('RGBA'); im.putalpha(A); im.save(O+'/ZHCA_zhnworker.tga'); F.LOG.append(('uiwrkr_skn','WORKER',len(x.t),sum(map(len,T_)),0,0,0*x.v[0],0*x.v[0],0*x.v[0],0*x.v[0]))
    for n in sys.argv[1:] or ALLMODS:
        if have(n): locals()[n]()
import re
if __name__=='__main__':
    main(); L=F.LOG; tot={}
    for f,n,a,c,la,lb,*_ in L: t=tot.setdefault(f,[0,0]); t[0]+=a; t[1]+=c
    print('triangles',{f:tuple(t) for f,t in tot.items()}); print('open shadows',[(f,n,la,lb) for f,n,_,_,la,lb,*_ in L if lb>la])
    print('bounds far from before',[(f,n,np.round(a-c,1).tolist(),np.round(d-b_,1).tolist()) for f,n,_,_,_,_,a,b_,c,d in L if max(np.abs(a-c).max(),np.abs(b_-d).max())>4.5])
