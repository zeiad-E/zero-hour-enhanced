"""china_exportsup.py [size]: puts the baked Chinese supply center (china_supgame.py) into the game's files -> ../perf/work/chsupg/out/ (12 models, 6 pictures).
It gets exactly the ground of the game's own, so no data of the game changes; the way out of the trucks, the skeletons and the building site stay the game's own."""
import exportbar as X, exportb as E; from exportbar import *
W_=H+'/../perf/work/chsupg/'; E.O=O=W_+'out/'; E.NAME='zhb_csup'; LO_,HI_=np.array([-65.2,-59.8]),np.array([66.2,60.8]); GLO,GHI=np.array([-51.26,-46.65]),np.array([52.04,47.88])
k_=(GHI-GLO)/(HI_-LO_); K=np.array([*k_,.79]); AT=np.array([*(GLO-LO_*k_),-.15])
E.PLAIN.clear(); E.PLAIN.update(pole=(.10,.10,.095),lampface=(.34,.32,.26),hut=(.24,.25,.235),rust=(.17,.085,.045),red=(.22,.030,.018))
def g(v,off=True): v=np.asarray(v,'f8'); return v*K+AT if off else (v/K)/np.maximum(np.linalg.norm(v/K,axis=-1,keepdims=True),1e-9)   # design -> game
E.g=X.g=g
BONE=dict(ok={},hurt={'FIREL01':(-40,-50,22),'SMOKEL01':(-40,-50,24),'SMOKEM01':(-24,14,30),'FIRES01':(-24,9,26),'SMOKEL02':(36,31,36),'FIRES02':(34,31,35),'SMOKES01':(2,20,42),'FIRES03':(50,-33,8),'SMOKES02':(-50,46,42),'FIREM01':(54,20,1)},
 dead={'FIREL01':(-26,-50,22),'SMOKEL01':(-26,-50,24),'SMOKEM01':(2,20.8,20),'FIREM01':(2,20.8,13),'SMOKEL02':(36,40,54),'FIREL02':(34,36,50),'SMOKEM02':(-50,20.8,24),'FIREM02':(-50,20.8,13),'SMOKES01':(-24,46,20),'FIRES01':(20,18,3)})
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}
    for st in [s for s in STATE if os.path.exists(f'{W_}gb_{s}.npz')]: D=dict(np.load(f'{W_}gb_{st}.npz')); D['shadow']=np.load(f'{W_}gb_{st}_shadow.npy'); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='nbsupcent'+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_csup_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v')],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]; v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        B={b[0] for b in m.bones}; mv=BONE[st]; no=[b for b in B if b.startswith(('SMOKE','FIRE','SPARK')) and b not in mv]; assert not no,(f,no); R=save(m,f,L,{k:g(np.array(p,float)) for k,p in mv.items() if k in B}); P=np.concatenate([x.v for x in R.mesh])
        print(f'{f:15} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}  box {P.min(0).round(1).tolist()} {P.max(0).round(1).tolist()}',flush=True)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
