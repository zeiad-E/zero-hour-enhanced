"""exportwf.py [size]: puts the baked war factory (wfgame.py) into the game's files -> ../perf/work/wfg/out/
12 main models, and the game's own moving parts fitted to the new building: door A8, belt A7, crane A1/A3, police lights A2, fence, scaffold and crane of the building site A4-A6, AB"""
import exportbar as X, exportb as E; from exportbar import *
E.O=O=H+'/../perf/work/wfg/out/'; E.NAME='zhb_wf'; BX=10; K=1.4          # the building is moved 10 so that the game's middle is its middle; K: size of the building site
E.PLAIN.update(wood=(.235,.150,.075),white=(.24,.235,.215),lampface=(.34,.32,.26),steel=(.085,.086,.084),dsteel=(.048,.048,.047),robot=(.23,.10,.030),green=(.055,.060,.038),yel=(.27,.155,.035))
def g(v,off=True): v=np.asarray(v,'f8'); return np.stack([-v[...,1]-(BX if off else 0),v[...,0],v[...,2]-(.6 if off else 0)],-1)
E.g=X.g=g
CH=[(-30,55,104),(-12,55,104),(6,55,104)]; TOP=dict(zip(('SMOKE01','SMOKE02','EXITSTART'),CH),EXITEND=(82,50,93))                           # the three chimneys and the flare
HURT=[(-30,55,104),(6,55,104),(0,-14,33),(-91,-10,18),(-60,-30,44),(-67,61,12),(27,12,26),(74,2,19),(-12,46,40)]
DEAD=[(-12,55,86),(-52,-30,14),(0,-14,33),(-22,-14,30),(-60,-30,44),(-67,61,12),(27,12,26),(74,2,19),(-12,46,40),(-90,-10,20),(40,58,5),(-35,9,62),(-80,-29,46),(74,-34,20),(50,-60,3)]
def remesh(raw,f):
    """the vertices of a mesh go through f"""
    q=w3d.chunks(raw); v=f(np.frombuffer(next(y for i,_,y in q if i==2),'<f4').reshape(-1,3).astype('f8')); out=b''; lo,hi=v.min(0),v.max(0)
    for i,s,y in q:
        if i==0x90: continue
        if i==0x1f: h=bytearray(y); struct.pack_into('<10f',h,76,*lo,*hi,*((lo+hi)/2),float(np.linalg.norm(hi-lo)/2)); y=bytes(h)
        if i==2: y=v.astype('<f4').tobytes()
        if i==0x20: t=np.frombuffer(y,[('i','<u4',3),('s','<u4'),('n','<f4',3),('d','<f4')]).copy(); a=v[t['i']]; n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]); l=np.linalg.norm(n,axis=1,keepdims=True); t['n']=np.where(l>1e-9,n/np.maximum(l,1e-9),t['n']); t['d']=(t['n']*a[:,0]).sum(1); y=t.tobytes()
        out+=put(i,y,s)
    return out
def refit(file,k=(1,1,1),move=None,uv=None):
    """a moving part of the game: meshes, paths and bones k times as big; move(name, place) gives the new place of the bones that hang on the root"""
    m=M.Model(file); k=np.array(k,'f8'); out=b''; ROOT=[b[1]<=0 for b in m.bones]
    bone={x.name:x.bone for x in m.mesh}
    for i,sub,x in m.top:
        if i==0x100:
            L=[]
            for j,sj,y in w3d.chunks(x):
                if j==0x102:
                    y=bytearray(y)
                    for n,b in enumerate(m.bones):
                        p=np.array(struct.unpack_from('<3f',y,60*n+20))*k
                        if n and ROOT[n] and move: p=np.asarray(move(b[0],np.array(struct.unpack_from('<3f',y,60*n+20))))
                        struct.pack_into('<3f',y,60*n+20,*p)
                L.append(put(j,bytes(y),sj))
            x=b''.join(L)
        elif i==0x200:
            L=[]
            for j,sj,y in w3d.chunks(x):
                if j==0x202:
                    fl=struct.unpack_from('<6H',y)[3]
                    if fl<3: y=y[:12]+(np.frombuffer(y[12:12+4*((len(y)-12)//4)],'<f4')*k[fl]).astype('<f4').tobytes()
                L.append(put(j,y,sj))
            x=b''.join(L)
        elif i==0x280: raise SystemExit(file+': packed animation')
        elif i==0: x=remesh(x,lambda v:v*k)
        elif i==0x740: y=bytearray(x); struct.pack_into('<6f',y,44,*(np.array(struct.unpack_from('<6f',y,44))*np.tile(k,2))); x=bytes(y)
        out+=put(i,x,sub)
    open(f'{O}{file}.w3d','wb').write(out); R=M.Model(file,out); P=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in R.mesh]); print(f'{file:16} {P.min(0).round(1).tolist()} {P.max(0).round(1).tolist()}'); return R
def spots(m,S):
    """smoke and fire that stood close together stay together"""
    C=[]; mv={}
    for b in m.bones:
        if b[0].startswith(('SMOKE','FIRE','SPARK')):
            p=b[2][:3,3]; k=next((i for i,c in enumerate(C) if np.linalg.norm(c-p)<7),None)
            if k is None: k=len(C); C.append(p)
            mv[b[0]]=g(np.array(S[k%len(S)],float))+(0,0,-3 if b[0].startswith('FIRE') else 0)
    return mv
def dock(p):
    x,y,z=p; return np.array([x+np.sign(x)*21 if abs(x)>53 else x,y+np.sign(y)*34 if abs(y)>60 else y,z])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}; st_=[s for s in STATE if os.path.exists(f'{H}/../perf/work/wfg/gb_{s}.npz')]
    for st in st_: D=dict(np.load(f'{H}/../perf/work/wfg/gb_{st}.npz')); D['shadow']=np.load(f'{H}/../perf/work/wfg/gb_{st}_shadow.npy') if os.path.exists(f'{H}/../perf/work/wfg/gb_{st}_shadow.npy') else D['shadow']; D.setdefault('img1',D['img0']); D.setdefault('cut1',D['cut0']); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    [cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_wf_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='abwarfact'+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_wf_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v')],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] if j%2==0 or k in ('fleft','ffront') else [(b,c),(a,c),(a,d),(b,d)] for j,k in enumerate(D['cutk']) for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U); L.append(mesh(CUT,'NETS',Q,flat(Q),U,f'zhb_wf_cut{x_}.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        for n,at in (('FAN01',(19,9,68.5)),('FAN03',(-9,9,68.5))): x=next(x for x in m.mesh if x.name==n); L.append([n,x.bone,remesh(x.raw,lambda v:v*.85),x.attr])
        mv=spots(m,DEAD if st=='dead' else HURT) if st!='ok' else {b:g(np.array(p,float)) for b,p in TOP.items()}; mv.update(FAN01=g(np.array([19,9,68.5 if st=='ok' else 69.3])),FAN03=g(np.array([-9,9,68.5 if st=='ok' else 69.3])),DOCKACTION=(52,6,.4),DOCKSTART=(86,6,.3),DOCKEND=(92,6,.3)); mv.update({b[0]:dock(b[2][:3,3]) for b in m.bones if b[0].startswith('DOCKW')})
        R=save(m,f,L,{k:v for k,v in mv.items() if k in {b[0] for b in m.bones}})
        print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    for e in ('','d','e'):
        refit('abwarfact_a8'+e,(.985,4/3,4/3),lambda n,p:(24,-68+(p[1]+30.6),(p[2]-2.9)*4/3+.4))
        refit('abwarfact_a7'+e,(.93,70/34.4,.12),lambda n,p:(5+20.7*.93+p[0]*.93,-45+6.8*70/34.4+p[1]*70/34.4,1.05+p[2]*.12))
        for a in ('a1','a3'): refit(f'abwarfact_{a}{e}',move=lambda n,p:p+(5.5,-10.2,-.4))
    L=M.Model('abwarfact_a2'); refit('abwarfact_a2',move=lambda n,p:(30.2-12.03,-50.5,27) if n.endswith('002') else (30.2+12.03,-85.5,27))
    for a in sorted(w3d.index()): 
        q=re.fullmatch(r'art\\w3d\\(abwarfact_(a[456b][a-z]*))\.w3d',a.lower())
        if q: refit(q[1],(K,K,K),lambda n,p:dock(p) if n.startswith('DOCK') else p*K)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
