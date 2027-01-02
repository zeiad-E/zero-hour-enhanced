"""china_exportbar.py [size]: puts the baked Chinese barracks (china_barb.py) into the game's files -> ../perf/work/chbar/out/
12 main models, and the game's own building site (fence, scaffold, crane: A4-A6, AB) fitted to the new size. Skeletons stay the game's own; its hanging banner becomes the waving flag on the pole"""
import math, exportwf as F, exportbar as X, exportb as E; from exportwf import *
W_=H+'/../perf/work/chbar/'; F.O=E.O=O=W_+'out/'; E.NAME='zhb_cba'; K=1.2
E.PLAIN.clear(); E.PLAIN.update(pole=(.10,.10,.095),white=(.26,.255,.235),lampface=(.34,.32,.26),wood=(.10,.06,.035))
def g(v,off=True): v=np.asarray(v,'f8'); return np.stack([-v[...,1],v[...,0],v[...,2]-(.6 if off else 0)],-1)
F.g=E.g=X.g=g
BOWL=(4,1.6,5.2)                                            # the fire bowl; the game lights its fire at the bones that stood in the old bowl
HURT=[(-30,12,20),(20,41,18),(-47,-13,14),(5,46,11),(56,-22,5),(50,35,14),(-19,-43,12)]
DEAD=[(13.6,27.4,25),(-30,16,26),(-47,-5,14),(54,5,3),(5,-45,3),(-44,30,14),(20,41,18),(-30,-43,22),(50,35,14),(-26,46,12),(36,33,9),(-10,9,3)]
def spots(m,S):
    """smoke and fire that stood close together stay together"""
    C=[]; mv={}
    for b in m.bones:
        if b[0].startswith(('SMOKE','FIRE')):
            p=b[2][:3,3]
            if np.linalg.norm(p[:2]-(17,-6))<4: mv[b[0]]=g(np.array(BOWL)); continue
            k=next((i for i,c in enumerate(C) if np.linalg.norm(c-p)<5),None)
            if k is None: k=len(C); C.append(p)
            mv[b[0]]=g(np.array(S[k%len(S)],float))+(0,0,-2 if b[0].startswith('FIRE') else 0)
    return mv
FLAG=(13.7,11.5,35.2); FW=3.5; FH=6.2; CHAIN=('BANNERB01','BANNERB02','BANNERB03')        # the flag: three pieces, one behind the other, each on a bone of the game's banner
def flag(m):
    """the three pieces, in the space of their bones"""
    L=[]
    for i,b in enumerate(CHAIN):
        X=[0,FW/2,FW]; w=[0,(.28,-.24,.2)[i],0]; drop=lambda y:-.10*(i*FW+y)**2/FW/2.2; P=[[(w[j],X[j],drop(X[j])),(w[j],X[j],drop(X[j])-FH)] for j in range(3)]; Q=[[P[j][1],P[j+1][1],P[j+1][0],P[j][0]] for j in (0,1)]; Q+=[q[::-1] for q in Q]
        V_,U=quads(np.array(Q,'f8'),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(4,1,1))); L.append(mesh(SOLID,f'HOUSECOLOR0{i+2}',V_,flat(V_),U,'Housecolor2.tga',own=OWN,bone=[q[0] for q in m.bones].index(b)))
    return L
def wave(file):
    """the three bones stand in a row to the right of the pole and wave; 3 seconds, without a jump at the end"""
    m=M.Model(file,open(f'{O}{file}.w3d','rb').read()); N=[b[0] for b in m.bones]; I=[N.index(b) for b in CHAIN]; assert [m.bones[i][1] for i in I]==[0,*I[:2]],file; out=b''
    for i,sub,x in m.top:
        if i==0x100:
            L=[(j,sj,bytearray(y)) for j,sj,y in w3d.chunks(x)]; y=next(y for j,_,y in L if j==0x102)
            for k,n in enumerate(I): struct.pack_into('<10f',y,60*n+20,*(g(np.array(FLAG)) if k==0 else (0,FW,0)),0,0,0,0,0,0,1)
            x=b''.join(put(j,bytes(y),sj) for j,sj,y in L)
        if i==0x200:
            h=w3d.chunks(x)[0][2]; n=struct.unpack_from('<I',h,36)[0]; x=put(0x201,h)
            for k,b in enumerate(I): a=(.14,.30,.38)[k]*np.sin(4*np.pi*np.arange(n)/(n-1)-1.1*k)+(.10 if k==0 else 0); x+=put(0x202,struct.pack('<6H',0,n-1,4,6,b,0)+np.stack([a*0,a*0,np.sin(a/2),np.cos(a/2)],1).astype('<f4').tobytes())
        out+=put(i,x,sub)
    open(f'{O}{file}.w3d','wb').write(out); return M.Model(file,out)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}; st_=[s for s in STATE if os.path.exists(f'{W_}gb_{s}.npz')]
    for st in st_: D=dict(np.load(f'{W_}gb_{st}.npz')); D.setdefault('img1',D['img0']); D.setdefault('cut1',D['cut0']); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    [cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_cba_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='nbbarracks'+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_cba_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v')],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] for k in D['cutk'] for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U); L.append(mesh(CUT,'NETS',Q,flat(Q),U,f'zhb_cba_cut{x_}.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        mv=spots(m,DEAD if st=='dead' else HURT); mv.update(EXITSTART=(-5,-30,.3),EXITEND=(47,-30,.3)); B={b[0] for b in m.bones}; save(m,f,L+flag(m),{k:v for k,v in mv.items() if k in B}); R=wave(f)
        print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    for a in sorted(w3d.index()):
        q=re.fullmatch(r'art\\w3d\\(nbbarracks_(a[456b][a-z]*))\.w3d',a.lower())
        if q: refit(q[1],(K,K,K),lambda n,p:p*K)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
