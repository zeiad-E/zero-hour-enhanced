"""exportsup.py [size]: puts the baked supply center (supgame.py) into the game's files -> ../perf/work/supg/out/
12 main models at the original's size. Landing place, waiting places and the building site stay the game's own"""
import exportbar as X, exportb as E, exportwf as F; from exportbar import *
E.O=F.O=O=H+'/../perf/work/supg/out/'; E.NAME='zhb_sup'; K=1/1.2; BK=H+'/../perf/work/supg/gb_'          # the design was drawn 1.2 times as large
E.PLAIN.update(white=(.24,.235,.215),lampface=(.34,.32,.26))
def g(v,off=True): v=np.asarray(v,'f8'); return v*K+((0,0,-.45) if off else 0)
E.g=X.g=F.g=g
PAD=[(24.24+a*b,-19.68+c*b) for b in (22.9,) for a,c in ((.924,.383),(.383,.924),(-.383,.924),(-.924,.383),(-.924,-.383),(-.383,-.924),(.383,-.924),(.924,-.383))]; LIGHTS=dict(zip([f'RUNWAYLIGHT{i:02}' for i in (1,3,4,5,6,7,8,9,10)],PAD+[(24.24,-41)]))
HURT=[(50,30,20),(20,20,36),(-39,-30,19),(22,8,32),(-45,-50,20),(-30,40,23),(10,40,36),(30,40,23)]
DEAD=[(-41,39,24),(51,36,18),(20,24,34),(-39,-20,19),(-10,8,32),(4,48,28),(-45,-50,20),(49,-52,14),(30,40,24),(-39,10,19),(33,8,4),(-22,18,4),(10,40,37)]
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}
    for st in STATE:
        if os.path.exists(BK+st+'.npz'): D=dict(np.load(BK+st+'.npz')); D['shadow']=np.load(BK+st+'_shadow.npy') if os.path.exists(BK+st+'_shadow.npy') else D['shadow']; sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='absupplyct'+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; tex=f'zhb_sup_{st}{"_s" if snow else ""}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v')],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        L+=[[x.name,x.bone,x.raw,x.attr] for x in m.mesh if x.name.startswith('RUNWAYLIGHT')]                    # the blinking lights of the pad are the game's own
        mv={k:(*g((*p,1.3)[:3])[:2],.75) for k,p in LIGHTS.items()}; j=0
        for b in m.bones:
            if b[0].startswith(('SMOKE','FIRE')): P=DEAD if st=='dead' else HURT; mv[b[0]]=g(P[j%len(P)])+(0,0,-2 if b[0][0]=='F' else 0); j+=1
        R=save(m,f,L,mv); a=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in R.mesh if x.name!='GLOW'])
        print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  size {a.min(0).round(1).tolist()} {a.max(0).round(1).tolist()}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    for f in ('a7','a8','a9','a6','a6n','a6s','a6sn'):                           # the old loading belts and their crane stood where the yard and the truck are now: kept as files (the game asks for them), not drawn. a6: only the old square landing place of the building site
        d=bytearray(w3d.data(f'art\\w3d\\absupplyct_{f}.w3d')); i=0
        while (i:=d.find(struct.pack('<I',0x1F),i))>=0:
            if struct.unpack_from('<I',d,i+4)[0]==116 and (f[1]!='6' or d[i+16:i+21]==b'BOX27'): struct.pack_into('<I',d,i+12,struct.unpack_from('<I',d,i+12)[0]|0x1000)
            i+=4
        open(O+f'absupplyct_{f}.w3d','wb').write(d)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
