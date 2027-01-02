"""gla_exportarm.py [size]: puts the baked GLA arms dealer (gla_armg.py) into the game's files -> ../perf/work/gla/outarm/
24 buildings (plain and with the Fortified Structure upgrade, 12 states each), the hull on the line in place of the gate (A7, A7D, A7E), building site (A4, A6) fitted to the new size.
Moving: the scrap bucket runs up and down the hoist and the turret swings on its chain all the time; when a vehicle is ready, the hull rolls into the hall, the vehicle comes out there, and the next hull rolls out"""
import sys, os, struct, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; from PIL import ImageDraw; import exportwf as WF, gla_exportb as GE; from gla_exportb import *
X.O=O=WF.O=W+'outarm/'; X.NAME='zhb_garm'; C=-15
def g(v,o=True): v=np.asarray(v,'f8'); return np.stack([-(v[...,1]-(3 if o else 0)),v[...,0],v[...,2]-(.6 if o else 0)],-1)          # design -> game; the floor lies .4 above the ground
X.g=WF.g=g; PUFF={'ok':dict(ZHSTACK=(-55,38,78),ZHFURN=(33,-7,53),ZHKILN=(54,-25,33),ZHFLARE=(66,44,73)),'hurt':dict(ZHSTACK=(-55,38,78),ZHFURN=(33,-7,53),ZHKILN=(54,-25,33),ZHFLARE=(66,44,73)),'dead':dict(ZHSTACK=(-55,38,42),ZHFURN=(33,-7,53),ZHKILN=(54,-25,33),ZHFLARE=(66,44,24))}
HURT=[(3,10,32),(24,30,27),(-54,24,20),(56,32,25),(-58,-16,15),(24,-14,17)]; DEAD=[(-8,18,30),(56,24,20),(-54,30,20),(24,-16,16),(30,34,26),(-58,-36,13),(5,-13,24),(62,-9,8)]
h0,h1=np.array([66,-9,4.]),np.array([40,-8,44.]); BUCKET=h0+(h1-h0)*.46; TURRET=np.array([C,-26,31.])
def rig(file,add,chan,frames,fps):
    """the game's skeleton with bones more, and an animation of our own. add: (name, place in the game); chan: (bone, kind 0 1 2 = along x y z, 6 = turn, values)"""
    out=b''; A_=b''; top=M.Model(file).top; nm=file.upper().encode().ljust(16,b'\0'); names=[b[0] for b in M.Model(file).bones]+[n for n,_ in add]
    for b,k,v in chan: v=np.asarray(v,'<f4'); A_+=put(0x202,struct.pack('<6H',0,len(v)-1,v.shape[1] if v.ndim>1 else 1,k,names.index(b),0)+v.tobytes())
    A_=put(0x200,put(0x201,struct.pack('<I',0x40001)+nm+nm+struct.pack('<II',frames,fps))+A_,True)
    for i,sub,x in top:
        if i==0x100:
            L=[]
            for j,sj,y in w3d.chunks(x):
                if j==0x101: y=y[:20]+struct.pack('<I',len(names))+y[24:]
                if j==0x102: y+=b''.join(n.encode().ljust(16,b'\0')+struct.pack('<i10f',0,*p,0,0,0,0,0,0,1) for n,p in add)
                if j==0x103: y+=struct.pack('<12f',1,0,0,0,0,1,0,0,0,0,1,0)*len(add)
                L.append(put(j,y,sj))
            x=b''.join(L)
        if i==0x200: continue
        out+=put(i,x,sub)
        if i==0x100: out+=A_
    return out
def moves(st):
    """ten seconds, over and over: bucket up, wait, down, wait; the turret turns a little on its chain"""
    n=150; t=np.arange(n+1)/n; s=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)); u=.05+.86*(s((t-.05)/.38)-s((t-.55)/.38)) if st!='dead' else np.full(n+1,.10); d=(u[:,None]-.46)*(g(h1)-g(h0)); a=(.16*np.sin(2*np.pi*t)+.05*np.sin(4*np.pi*t+1))*(st!='dead')
    return [('ZHBUCKET',k,d[:,k]) for k in range(3)]+[('ZHTURRET',6,np.stack([0*a,0*a,np.sin(a/2),np.cos(a/2)],1))],n+1,15
def at_(p): w=np.eye(4); w[:3,3]=p; return w
def site(file,k):
    """a part of the building site: places k times as far out; scaffolds and the line on the ground are stretched as well, heaps and boxes keep their size"""
    m=M.Model(file); k=np.array(k,'f8'); out=b''; K=np.diag(k); big=lambda n:n.startswith(('BOX68','BOX02','MESH06','LINE')); rot=lambda b:m.bones[b][2][:3,:3]; root=lambda b:m.bones[b][1]<=0
    for i,sub,x in m.top:
        if i==0x100:
            L=[]
            for j,sj,y in w3d.chunks(x):
                if j==0x102:
                    y=bytearray(y)
                    for b in range(1,len(m.bones)): R=rot(max(m.bones[b][1],0)); struct.pack_into('<3f',y,60*b+20,*(R.T@K@R@np.array(struct.unpack_from('<3f',y,60*b+20))))
                    y=bytes(y)
                L.append(put(j,y,sj))
            x=b''.join(L)
        elif i==0x200:
            L=[]
            for j,sj,y in w3d.chunks(x):
                if j==0x202:
                    fl,b=struct.unpack_from('<6H',y)[3:5]
                    if fl<3: y=y[:12]+(np.frombuffer(y[12:12+4*((len(y)-12)//4)],'<f4')*k[fl]).astype('<f4').tobytes()
                L.append(put(j,y,sj))
            x=b''.join(L)
        elif i==0:
            q=M.Mesh(x); b=next(z.bone for z in m.mesh if z.name==q.name)
            if big(q.name): R=rot(b); x=WF.remesh(x,lambda v:v@(R.T@K@R).T)
        elif i==0x740: y=bytearray(x); struct.pack_into('<6f',y,44,*(np.array(struct.unpack_from('<6f',y,44))*np.tile(k,2))); x=bytes(y)
        out+=put(i,x,sub)
    open(f'{O}{file}.w3d','wb').write(out); R=M.Model(file,out); P=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in R.mesh]); print(f'{file:16} {P.min(0).round(1).tolist()} {P.max(0).round(1).tolist()}')
PATCH=((-37,70.5,48.8,50,1),(70,72,8,50,1),(-35.5,-32,-20,-12,.9),(13,34,19.5,21,.9),(13,18,21,31,.9),(45,66,19.5,20.8,.9),(45,66,27.5,31,.9))          # floor that the light model leaves open (found with chk/holes.py): x0 x1 y0 y1 z
def spots_(D,ks,n):
    """where the triangles of these parts lie in the baked picture"""
    im=Image.new('1',(n,n)); d=ImageDraw.Draw(im)
    for k in ks: [d.polygon([(u*n,(1-v)*n) for u,v in t],fill=1) for t in D[k+'_uv'].tolist()]
    return np.array(im)
def finish(D,st):
    """what the bake leaves out: the flag, closed gaps, no snow on molten metal, glass of the turret as light as in the design"""
    n=len(D['img0']); a=D['img0']
    if st!='dead': p=[(8.2+3.6*i,-9+(0,.9,-.5,.5)[i],65.8-(0,.15,.7,1.5)[i]) for i in range(4)]; D['team']=np.concatenate([D['team'],[[(*a_[:2],a_[2]-6.6),(*b[:2],b[2]-6.6),b,a_][::s] for a_,b in zip(p,p[1:]) for s in (1,-1)]])
    hot=(a[...,0]>.45)&(a[...,0]>10*a[...,2])&spots_(D,[k[:-3] for k in D if k.endswith('_uv') and k[:-3] in ('furn','slab','yard')],n); D['img1'][hot]=a[hot]
    dark=spots_(D,['tur'],n)
    for i in '01': q=D['img'+i]; m=dark&(q[...,:3].max(-1)<.05); q[m,:3]=q[m,:3]*1.5+np.array([.025,.030,.040])
    F=np.load(f'{W}fill_{st}.npz'); real=(F['n']>3)&np.isin(F['part'],('lean','shop','col','walls')); F=dict(part=F['part'][real],idx=F['idx'][real]); V=[D[p+'_v'][i][::-1]-.06*D[p+'_n'][i].mean(0) for p,i in zip(F['part'],F['idx'])]; N=[-D[p+'_n'][i][::-1] for p,i in zip(F['part'],F['idx'])]; U=[D[p+'_uv'][i][::-1] for p,i in zip(F['part'],F['idx'])]; G=[D[p+'_tag'][i][::-1] if D[p+'_tag'].ndim>1 else D[p+'_tag'][i] for p,i in zip(F['part'],F['idx'])]; S=D['slab_v']
    for x0,x1,y0,y1,z in PATCH:
        c=np.array([(x0+x1)/2,(y0+y1)/2,1]); up=[i for i in range(len(S)) if np.ptp(S[i][:,2])<.01]; i=min(up,key=lambda i:np.linalg.norm(S[i].mean(0)-c)); w=np.random.default_rng(1).dirichlet((2,2,2),99)@D['slab_uv'][i]; l=[a[min(int((1-v)*n),n-1),min(int(u*n),n-1),:3].sum() for u,v in w]; uv=w[np.argsort(l)[60]]
        q=np.array([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],float)
        for t in ((0,1,2),(0,2,3)): V.append(q[list(t)]); N.append(np.tile([0,0,1.],(3,1))); U.append(np.tile(uv,(3,1))); G.append(D['slab_tag'][i])
    v=D['gate_v']; y_=v[:,:,1]; front=np.where((abs(y_+15.6)<.05).all(1))[0]; rim=[t for t,m in zip(v,D['gate_n']) if m[:,2].mean()>.4 and abs(t[:,1].min()+15.6)<.05 and abs(t[:,1].max()+13.6)<.05]
    def near(p):                                                                # picture of the wall at the spot closest to p
        best=(9e9,None)
        for i in front:
            A=np.c_[v[i][:,[0,2]],np.ones(3)]; w=np.clip(np.linalg.solve(A.T,[p[0],p[2],1]),.02,1); w/=w.sum(); d=np.hypot(*((w@v[i])[[0,2]]-p[[0,2]])); best=min(best,(d,tuple(w@D['gate_uv'][i])),key=lambda q:q[0])
        return best[1]
    for t in rim:                                                               # strip behind the gate wall up to the arch, whose corners are finer than those of the wall
        e=t[abs(t[:,1]+15.6)<.05]
        if len(e)<2: continue
        e=e[np.argsort(e[:,0])]; c=np.array([-15,-15.6,17]); b=c+(e-c)*.9; q=np.array([b[0],b[1],e[1],e[0]])+(0,.05,0)
        for k in ((0,1,2),(0,2,3)): V.append(q[list(k)]); N.append(np.tile([0,-1.,0],(3,1))); U.append(np.array([near(x) for x in q[list(k)]])); G.append(D['gate_tag'][front[0]])
    D.update(fill_v=np.array(V),fill_n=np.array(N),fill_uv=np.array(U),fill_tag=np.array(G)); print(st,'molten',int(hot.sum()),'glass',int(m.sum()),'closed',len(V),flush=True)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); [os.remove(O+f) for f in os.listdir(O)]; A={}; open(O+'zhb_gglow.dds','wb').write(open(W+'out/zhb_gglow.dds','rb').read())
    for st in [s for s in X.STATE if os.path.exists(f'{W}arm_{s}.npz')]: D=dict(np.load(f'{W}arm_{st}.npz')); D['shadow']=np.load(f'{W}arm_{st}_shadow.npy'); finish(D,st); sp=X.picture(D,st,0); X.picture(D,st,1); A[st]=(D,sp)
    [XB.cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_garm_cut{"_s" if k else ""}.dds') for k in (0,1)]; FREE=('fort_v','hull_v','tur_v','bucket_v')
    for pre,fort in (('ubarmdeal',0),('ubarmdleg',1)):
        for i,s in enumerate(X.SUF):
            f=pre+s; st=X.STATE[i%3]; snow=i>=6; night=i%6>=3
            if st not in A: continue
            old=M.Model(f); m=M.Model(f,rig(f,[('ZHBUCKET',g(BUCKET)),('ZHTURRET',g(TURRET))]+[(n,g(np.array(p,float))) for n,p in PUFF[st].items()],*moves(st))); B=[b[0] for b in m.bones]; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_garm_{st}{x_}.tga'; own=X.OWN//4 if night else X.OWN*2//3 if snow else X.OWN
            v,nn,uv=X.part(D,[k[:-2] for k in D if k.endswith('_v') and (k not in FREE or fort and k=='fort_v')],sp); L=[X.mesh(X.CUT,'BUILDING',v,nn,uv,tex,own=own)]
            v=g(D['shadow']); L.append(X.mesh(X.SOLID,'SHADOW',v,X.flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
            Q,U=X.quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(X.mesh(X.SOLID,'HOUSECOLOR01',Q,X.flat(Q),U,'Housecolor2.tga',own=own))
            J=[j for j,k in enumerate(D['cutk']) if fort or '#' not in str(k)]; T_=dict(zip(map(str,D['tilek']),D['tileu'])); Q,U=X.quads(g(D['cutq'][J]),np.array([[(a,c),(b,c),(b,d),(a,d)] if '<' not in k else [(b,c),(a,c),(a,d),(b,d)] for k in map(str,D['cutk'][J]) for a,c,b,d in [T_[k.strip('<#')]]])); L.append(X.mesh(X.CUT,'CUTS',Q,X.flat(Q),U,f'zhb_garm_cut{x_}.tga',own=own))
            for n,k,p in (('BUCKET','ZHBUCKET',BUCKET),('TURRET','ZHTURRET',TURRET)): v,nn,uv=X.part(D,[n.lower()[:3] if n=='TURRET' else 'bucket'],sp); L.append(X.mesh(X.CUT,n,v,nn,uv,tex,0,B.index(k),at_(g(p)),own))
            if night and len(D['glow']): Q,U=X.glow(D); L.append(X.mesh(X.ADD,'GLOW',Q,X.flat(Q),U,'zhb_gglow.tga'))
            mv=WF.spots(old,DEAD if st=='dead' else HURT) if st!='ok' else {}; mv={k:v for k,v in mv.items() if k in B}; mv.update({k:v for k,v in dict(SMOKE01=g(np.array(dict(ok=(-55,38,78),hurt=HURT[0],dead=DEAD[0])[st],float)),STEAM01=g(np.array([33,-7,53.])),EXITEND=(74,-15,0),EXITSTART=(-20,-15,0)).items() if k in B})
            R=X.save(m,f,L,mv)
            if i<6: print(f'{f:14} triangles {sum(len(x.t) for x in old.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in old.mesh):2} -> {len(R.mesh)-1:2}  shadow {len(R.mesh[1].t)}, open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    for st,e in zip(X.STATE,('','d','e')):
        if st not in A: continue
        D,sp=A[st]; f='ubarmdeal_a7'+e; p=np.array([C,-24,1.]); n=50; t=np.arange(n+1)/n; u=t*t*(3-2*t); R=rig(f,[('ZHHULL',g(p))],[('ZHHULL',0,-57*u)],n+1,30); m=M.Model(f,R); b=[x[0] for x in m.bones].index('ZHHULL'); v,nn,uv=X.part(D,['hull'],sp); L=[X.mesh(X.CUT,'HULL',v,nn,uv,f'zhb_garm_{st}.tga',0,b,at_(g(p)),X.OWN*2//5)]           # the game shows this one by day and by night
        c=[(x,y,z) for x in (C-8.1,C+8.1) for y,z in ((-37.6,6.9),(-37.4,8.4),(-29.5,11.3),(-10.6,11.3),(-10.3,6.9),(-11.8,4.2),(-33.4,4.2))]; i=[(0,k,k+1) for k in range(1,6)]+[(7,k+8,k+7) for k in range(1,6)]+[t_ for j in range(7) for t_ in ((j,j+7,(j+1)%7+7),(j,(j+1)%7+7,(j+1)%7))]; v=np.array(c,float)[np.array(i)]; v=g(v if np.einsum('ij,ij->i',v[:,0],np.cross(v[:,1],v[:,2])).sum()>0 else v[:,::-1]); L.append(X.mesh(X.SOLID,'HULLSHADOW',v,X.flat(v),np.full((len(v),3,2),sp['pole']),f'zhb_garm_{st}.tga',0x8000,b,at_(g(p)))); R=X.save(m,f,L,{}); print(f,len(R.mesh[0].t),'shadow open',shade.leaks(R.mesh[1]))
    for a in ('a4','a6'):
        for e in ('','n','s','sn'): site(f'ubarmdeal_{a}{e}',(1.33,1.15,1.15 if a=='a6' else 1))
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
