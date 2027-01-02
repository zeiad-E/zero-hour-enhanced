"""exportpow.py [size]: puts the baked power plant (powgame.py) into the game's files -> ../perf/work/powg/out/
12 main models at the original's size and the glowing rods of the upgrade (A1), moved onto the new roof. The building site stays the game's own: the ground is the same"""
import exportbar as X, exportb as E, exportwf as F; from exportbar import *
E.O=F.O=O=H+'/../perf/work/powg/out/'; E.NAME='zhb_pow'; K=1/1.42; BK=H+'/../perf/work/powg/gb_'          # the design was drawn 1.42 times as large
E.PLAIN.update(white=(.24,.235,.215),lampface=(.34,.32,.26),rust=(.13,.055,.030))
def g(v,off=True): v=np.asarray(v,'f8'); return v*K+((0,.6,-.45) if off else 0)
E.g=X.g=F.g=g
TOP=(-27.5,37.5,66.5); WHEEL=(-13,-17.05,9.6)
WIRE=[(-30,-38.5,33.5),(-30,-30.5,33.5),(-19.5,-36.5,18),(-19.5,-32.5,18),(-6.5,-36.5,18),(-6.5,-32.5,18),(20,-34.5,14),(-29,10,30),(3,10,30),(-13,-18,16),(20,-3,13)]        # where sparks fly
HURT=[(-27.5,37.5,66),(-3,13,38),(31,27,10),(-8,-20,20),(25,-9,8),(-22,8,45)]
DEAD=[(-27.5,37.5,43),(-3,0,36),(-13,26,36),(24,22,12),(4,3,12),(-23,8,36),(31,36,11),(5,-22,4)]
def spin(f,bone,n=6):
    """the wheel turns about its axis (y): in one round of the animation from one blade gap to another that looks the same"""
    p=f'{O}{f}.w3d'; m=M.Model(f,open(p,'rb').read()); k=[b[0] for b in m.bones].index(bone); out=b''
    for i,sub,x in m.top:
        if i==0x200:
            c=w3d.chunks(x); N=struct.unpack_from('<I',c[0][2],36)[0]; a=2*np.pi/n*2*np.arange(N)/(N-1)/2; q=np.stack([0*a,np.sin(a/2),0*a,np.cos(a/2)],1).astype('<f4'); x=put(0x201,c[0][2])+put(0x202,struct.pack('<6H',0,N-1,4,6,k,0)+q.tobytes())
        out+=put(i,x,sub)
    open(p,'wb').write(out)
def slim(S):
    """the steep span of the cable bridge: its shadow body lay so close under the drawn one that it showed from above"""
    q=S.reshape(-1,3).copy(); n=np.array([.76,0,.65]); d=q@n; m=(q[:,0]>-30.1)&(q[:,0]<-19.4)&(abs(q[:,1]+34.5)<3.1)&(q[:,2]>16)
    for a,b in ((-3.3,-4.0),(-5.4,-4.9)): k=m&(abs(d-a)<.16); assert k.any(); q[k]+=n*(b-a)
    return q.reshape(S.shape)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}; SUF_=('','_d','_e','_n','_dn','_en','_s','_ds','_es','_ns','_dns','_ens')
    for st in STATE:
        if os.path.exists(BK+st+'.npz'): D=dict(np.load(BK+st+'.npz')); D['shadow']=np.load(BK+st+'_shadow.npy') if os.path.exists(BK+st+'_shadow.npy') else D['shadow']; D['shadow']=D['shadow'] if st=='dead' else slim(D['shadow']); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    for i,s in enumerate(SUF_):
        st=STATE[i%3]
        if st not in A: continue
        f='abpwrplant'+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; tex=f'zhb_pow_{st}{"_s" if snow else ""}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN; B=[b[0] for b in m.bones]
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v') and k!='wheel_v'],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        b=B.index('CYLINDER01'); w=np.eye(4); w[:3,3]=g(WHEEL); v,nn,uv=part(D,['wheel'],sp); L.append(mesh(CUT,'WHEEL',v,nn,uv,tex,0,b,w,own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        P=DEAD if st=='dead' else HURT; mv={'CYLINDER01':g(WHEEL)}; n=j=0
        for q in B:
            if q.startswith('SPARK'): mv[q]=g(WIRE[n%len(WIRE)]); n+=1
            elif q=='SMOKE02' or (st=='ok' and q.startswith('SMOKE')): mv[q]=g((*TOP[:2],43 if st=='dead' else TOP[2]))
            elif q.startswith(('SMOKE','FIRE')): mv[q]=g(P[1+j%(len(P)-1)])+(0,0,-2 if q[0]=='F' else 0); j+=1
        R=save(m,f,L,mv,('CYLINDER01',0)); spin(f,'CYLINDER01'); R=M.Model(f,open(f'{O}{f}.w3d','rb').read()); a=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in R.mesh if x.name!='GLOW'])
        print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  size {a.min(0).round(1).tolist()} {a.max(0).round(1).tolist()}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    d=g((-13,8.5,43.7))-(-7.3,7.4,25.4)+(0,0,3.8)      # the glowing core of the upgrade stands out of the roof and carries the cap
    for a in ('abpwrplant_a1','abpwrplant_a1d','abpwrplant_a1e','abpwrplantsw_a1','abpwrplants_a1d','abpwrplants_a1e'): F.refit(a,move=lambda n,p:p+d)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
