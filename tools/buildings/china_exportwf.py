"""china_exportwf.py [size]: puts the baked Chinese war factory (china_wfgame.py) into the game's files -> ../perf/work/chwf/out/
12 main models, and the game's own moving parts fitted to the new building: gate A8, buckets A7, repair crane A1/A2, fence, scaffold and crane of the building site A4-A6, AB"""
import math, exportwf as F, exportbar as X, exportb as E; from exportwf import *
W_=H+'/../perf/work/chwf/'; F.O=E.O=O=W_+'out/'; E.NAME='zhb_cwf'; BX=3; K=1.25          # the building is moved 3 so that the game's middle is its middle; K: size of the building site
E.PLAIN.clear(); E.PLAIN.update(pole=(.10,.10,.095),white=(.26,.255,.235),lampface=(.34,.32,.26),wood=(.10,.06,.035),steel=(.085,.086,.084),dsteel=(.048,.048,.047),robot=(.20,.09,.028),yel=(.24,.14,.033),rust=(.105,.050,.027),armour=(.11,.115,.095),conc=(.24,.215,.17),tankg=(.098,.115,.058))
def g(v,off=True): v=np.asarray(v,'f8'); return np.stack([-v[...,1]-(BX if off else 0),v[...,0],v[...,2]-(.6 if off else 0)],-1)
F.g=E.g=X.g=g
TOPS=(('SMOKE01','SPARKS05','SPARKS06'),('GLOW','BASKET04','MESH01'))                     # bones for the smoke of the three chimneys by day and by night; they have no other use in the game's data
HURT=[(25,51,81),(59,51,81),(-27,-44,20),(-62,20,24),(-27,-30,60),(44,37,20),(-74,56,24),(27,8,12),(-27,59,20)]
DEAD=[(42,51,62),(-6,24,38),(-27,-44,14),(-62,28,24),(-27,-29,58),(44,37,16),(-74,56,20),(27,-6,16),(-27,59,20),(-50,-44,12),(66,-32,4),(76,13,14),(-27,20,55),(-3,-50,4),(54,16,10)]
def spots(m,S):
    """smoke and fire that stood close together stay together"""
    C=[]; mv={}
    for b in m.bones:
        if b[0].startswith(('SMOKE','FIRE')):
            p=b[2][:3,3]; k=next((i for i,c in enumerate(C) if np.linalg.norm(c-p)<7),None)
            if k is None: k=len(C); C.append(p)
            mv[b[0]]=g(np.array(S[k%len(S)],float))+(0,0,-3 if b[0].startswith('FIRE') else 0)
    return mv
def dock(p): x,y,z=p; return np.array([x+np.sign(x)*12 if abs(x)>53 else x,y+np.sign(y)*23 if abs(y)>60 else y,z])
def turn(file):
    """the bones on the root turn by -90 degrees: the crane stands beside its pad and reaches to the right"""
    b=bytearray(open(f'{O}{file}.w3d','rb').read()); m=M.Model(file,bytes(b)); i=bytes(b).index(m.bones[1][0].encode() if m.bones[1][0].encode() in b else b'MESH07'); s=math.sqrt(.5); i0=i-60
    for n,q in enumerate(m.bones):
        if n and q[1]==0: x,y,z,w=struct.unpack_from('<4f',b,i0+60*n+44); struct.pack_into('<4f',b,i0+60*n+44,s*x-s*y,s*y+s*x,s*z-s*w,s*w+s*z)      # (0,0,-s,s) * q
    open(f'{O}{file}.w3d','wb').write(bytes(b))
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}; st_=[s for s in STATE if os.path.exists(f'{W_}gb_{s}.npz')]
    for st in st_: D=dict(np.load(f'{W_}gb_{st}.npz')); D.setdefault('img1',D['img0']); D.setdefault('cut1',D['cut0']); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    [cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_cwf_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='nbwarfact'+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_cwf_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v')],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] for k in D['cutk'] for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U); L.append(mesh(CUT,'NETS',Q,flat(Q),U,f'zhb_cwf_cut{x_}.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        B={b[0] for b in m.bones}; mv=spots(m,DEAD if st=='dead' else HURT) if st!='ok' else {b:g(np.array((x,51,81.))) for b,x in zip(TOPS[night],(25,42,59))}; assert st!='ok' or B>=set(TOPS[night]),f
        mv.update(DOCKACTION=(48,39,.4),DOCKSTART=(82,39,.3),DOCKEND=(88,39,.3),EXITSTART=(-3,-27,.3),EXITEND=(69,-27,.3)); mv.update({b[0]:dock(b[2][:3,3]) for b in m.bones if b[0].startswith('DOCKW')}); R=save(m,f,L,{k:v for k,v in mv.items() if k in B})
        print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    for e in ('','d','e'):
        refit('nbwarfact_a8'+e,(1.1,1,1.1),lambda n,p:(14,-27+(p[1]+27.3)*1.1,p[2]-2.3))
        C0=np.array([48.7,23.8]); base=np.array([37.5,20.0])
        for a in ('a1','a2'): refit(f'nbwarfact_{a}{e}',move=lambda n,p:(base[0]+(p[1]-C0[1]),base[1]-(p[0]-C0[0]),p[2]-.4)); turn(f'nbwarfact_{a}{e}')
    refit('nbwarfact_a7',move=lambda n,p:p+(-18,-4,7.3))
    for a in sorted(w3d.index()):
        q=re.fullmatch(r'art\\w3d\\(nbwarfact_(a[456b][a-z]*))\.w3d',a.lower())
        if q: refit(q[1],(K,K,K),lambda n,p:dock(p) if n.startswith('DOCK') else p*K)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
