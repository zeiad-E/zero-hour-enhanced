"""china_exportpow.py [size]: puts the baked Chinese power plant (china_powgame.py) into the game's files -> ../perf/work/chpowg/out/ (12 models and 12 more with two chimneys and ducts for the nuclear general, 6 pictures).
It gets exactly the ground and nearly the height of the game's own, so no data of the game changes; skeletons, animations and the building site stay the game's own. The upgraded plant is the same model with sparks."""
import exportbar as X, exportb as E; from exportbar import *
W_=H+'/../perf/work/chpowg/'; E.O=O=W_+'out/'; E.NAME='zhb_cpow'; K=np.array([.6364,.6717,.64]); AT=np.array([-.67,-.98,-.13])
E.PLAIN.clear(); E.PLAIN.update(pole=(.10,.10,.095),hut=(.215,.235,.225),rust=(.17,.085,.045))
def g(v,off=True): v=np.asarray(v,'f8'); return v*K+AT if off else (v/K)/np.maximum(np.linalg.norm(v/K,axis=-1,keepdims=True),1e-9)   # design -> game
E.g=X.g=g; TX,TY=-17,18.4
TRAY={'SPARK01':(-33.5,-25.1,36),'SPARK02':(-33.5,-38.9,36),'SPARK03':(-14,-38.9,22.5),'SPARK04':(-14,-25.1,22.5),'SPARK05':(7.5,-33,15),'SPARK06':(12.5,-33,15),'SPARK07':(2,-10,6)}      # cable tray, transformer, pipes
TOPS={'SMOKE03':(22.5,31,51),'SMOKE04':(32.5,22,45.5)}; BONE=dict(ok={**TRAY,'SMOKE01':(TX,TY+2,66),'SMOKE02':(TX,TY-2,63)},
 hurt={**TRAY,'SMOKE01':(TX,TY+2,62),'SMOKE02':(TX,TY-2,62),'SMOKE06':(4,22,26),'SMOKEM01':(29,14,23),'FIRES01':(29,15,21),'SMOKEL01':(31,-37,16),'SMOKES02':(6,-2,16)},
 dead={**TRAY,**{f'SPARK0{i}':(x,y-5,z-1) for i,(x,y,z) in enumerate([TRAY[f'SPARK0{i}'] for i in (1,2,3,4)],1)},'SMOKE01':(TX,TY+2,44),'SMOKE02':(TX,TY-2,42),'SMOKE06':(4,22,25),'SMOKEM01':(27,19,34),'FIREL01':(27,19,32),'SMOKEL01':(31,-37,16),'SMOKEM02':(6,-2,15),'FIREM01':(13,-22,3)})
CH=[(22.5,31,50),(32.5,22,44.5)]
def chimneys(st):
    """shadow bodies of the two chimneys"""
    T=[]
    for x,y,z in CH if st!='dead' else [(22.5,31,41),(32.5,22,38.5)]: R=[[(x+r*np.cos(a),y+r*np.sin(a),h) for a in np.pi*np.arange(6)/3] for r,h in ((3.3,31),(2.8,z-.3))]; T+=[t for i in range(6) for j in [(i+1)%6] for t in ((R[0][i],R[0][j],R[1][j]),(R[0][i],R[1][j],R[1][i]))]+[t for i in range(1,5) for t in ((R[0][0],R[0][i+1],R[0][i]),(R[1][0],R[1][i],R[1][i+1]))]
    return np.array(T,'f4')
def deep(D):
    """the mouth of the cooling tower turns dark towards the inside, so that it reads as an open hole from the game's height"""
    from PIL import Image as I_, ImageDraw, ImageFilter as Fl
    v,uv=D['tower_v'],D['tower_uv']; c=v.mean(1); near=(np.hypot(c[:,0]-TX,c[:,1]-TY)<8.9)&(c[:,2]>50); flat_=np.ptp(v[...,2],1)<.05; inn,cap=near&~flat_,near&flat_; z0=v[inn][...,2].min(); z1=v[inn][...,2].max(); N=len(D['img0']); K=np.ones((N,N),'f4'); assert inn.sum()==16 and cap.sum()==6,(inn.sum(),cap.sum())
    for i in np.where(inn|cap)[0]:
        q=np.c_[uv[i][:,0]*N,(1-uv[i][:,1])*N]; m=I_.new('L',(N,N)); ImageDraw.Draw(m).polygon([tuple(p) for p in q],fill=255); m=np.asarray(m.filter(Fl.MaxFilter(9)))>0
        if cap[i]: K[m]=.10; continue
        y,x=np.nonzero(m); A_=np.c_[q,np.ones(3)]; k=np.linalg.solve(A_,(v[i][:,2]-z0)/(z1-z0)); K[y,x]=np.minimum(K[y,x],.10+.70*np.clip(x*k[0]+y*k[1]+k[2],0,1)**1.3)
    for g_ in ('img0','img1'): a=D[g_].astype('f4'); a[...,:3]*=K[...,None]; D[g_]=a
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}; st_=[s for s in STATE if os.path.exists(f'{W_}gb_{s}.npz')]
    for st in st_: D=dict(np.load(f'{W_}gb_{st}.npz')); p=f'{W_}gb_{st}_shadow.npy'; D['shadow']=np.load(p) if os.path.exists(p) else D['shadow']; D['nuke_v']=D['nuke_v']-np.array([300,0,0],'f4')*(D['nuke_v'][...,:1].min()>150); deep(D) if st!='dead' else None; sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    for nuke,i,s in [(k,*e) for k in (0,1) for e in enumerate(SUF)]:
        st=STATE[i%3]
        if st not in A: continue
        f=('nbpwrpti' if nuke else 'nbpwrplant')+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_cpow_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v') and (nuke or k!='nuke_v')],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(np.concatenate([D['shadow'],chimneys(st)]) if nuke else D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        B={b[0] for b in m.bones}; mv={**TOPS,**BONE[st]}; no=[b for b in B if b.startswith(('SMOKE','FIRE','SPARK')) and b not in mv]; assert not no,(f,no); R=save(m,f,L,{k:g(np.array(p,float)) for k,p in mv.items() if k in B}); P=np.concatenate([x.v for x in R.mesh])
        print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}  box {P.min(0).round(1).tolist()} {P.max(0).round(1).tolist()}',flush=True)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
