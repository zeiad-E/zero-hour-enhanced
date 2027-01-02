"""china_exportair.py [size]: puts the baked Chinese airfield (china_airgame.py) into the game's files -> ../perf/work/chairg/out/
12 main models with the bones of 8 places, three doors that sink into the ground (A9, A10, A8), their lights (A2) and the building site (A4-A6, AB) fitted to the new size.
The platform is 7.4 high in the game. The bones of the places and runways stay on the ground: the game draws the jets higher (LandingDeckHeightOffset), see china_testair.py. LIFT=0: the platform sinks into the ground, nothing else is needed then"""
import exportair as Y, exportwf as F, exportb as E, exportbar as X; from exportwf import *
W_=H+'/../perf/work/chairg/'; Y.O=F.O=E.O=O=W_+'out/'; E.NAME='zhb_cair'; DX=4; LIFT=float(os.environ.get('LIFT','7')); K=np.array((1.34,1.03,1.2)); SUF=E.SUF
E.PLAIN.clear(); E.PLAIN.update(pole=(.10,.10,.095),white=(.26,.255,.235),lampface=(.50,.47,.38),wood=(.10,.06,.035),lantern=(.34,.032,.020))
def g(v,off=True): v=np.asarray(v,'f8'); return v+(DX,0,LIFT-.6) if off else v
E.g=X.g=F.g=Y.g=g
# --- the places: 1 and 2 in the mountain, 3 to 8 in the long row; odd ones use runway 1 (front), even ones runway 2
PI_=np.pi; RY={1:-70,2:-39}; LINE=-16.5; B={f'RUNWAYSTART{c}':(-8,y,0) for c,y in RY.items()}; B.update({f'RUNWAYEND{c}':(112,y,0) for c,y in RY.items()},HELIPARK01=(-46,68,-PI_/2)); Z={'HELIPARK01':44.85+LIFT-.6}
for p in range(8):
    c,r=p%2+1,p//2+1; y=RY[c]; x=-59.5+33*(p-2)
    if p<2: B.update({f'RUNWAY{c}PARK{r}HAN':(-110,(-70,-36.6)[p],0),f'RUNWAY{c}PARKING{r}':(-76,y,0),f'RUNWAY{c}PREP{r}':(-52,y,0)})
    else: B.update({f'RUNWAY{c}PARK{r}HAN':(x,64,-PI_/2),f'RUNWAY{c}PARKING{r}':(x,18,-PI_/2),f'RUNWAY{c}PREP{r}':(x,LINE,0),f'RUNWAY{c}TAXI{r}A':(-42,LINE,0),f'RUNWAY{c}TAXI{r}B':(-42,y,0)})
Y.B,Y.Z,Y.DX=B,Z,DX
DOOR=dict(a9=(-101.4,-70,1,1.09),a10=(-59.5,43.2,0,1),a8=(-26.5,43.2,0,1))        # DOOR_1, DOOR_3, DOOR_4 of the game's data; 1: looks to +x; last: how much higher than the door of the row
def door(a,at,D,sp):
    """two leaves that sink 17 into the ground; the whole door hangs on the first bone of the game's own door"""
    f=f'nbairfield_{a}'; m=M.Model(f); out=b''
    for i,s,x in m.top:
        if i==0x100:
            L=[(j,bytearray(y)) for j,_,y in w3d.chunks(x)]; y=dict(L)[0x102]; n=len(y)//60
            for k in range(1,n): struct.pack_into('<3f3f4f',y,60*k+20,*(0,)*9,1)
            x=b''.join(put(j,bytes(y)) for j,y in L)
        if i==0x200: h=w3d.chunks(x)[0][2]; n=struct.unpack_from('<I',h,36)[0]; z=-17*np.arange(n)/(n-1); x=put(0x201,h)+put(0x202,struct.pack('<6H',0,n-1,1,2,1,0)+z.astype('<f4').tobytes())
        out+=put(i,x,s)
    m=M.Model(f,out); v,nn,uv=part(D,['door'],sp); v=v-g((0,-400,0)); v[...,2]=(v[...,2]-1)*at[3]+1+LIFT-.6; t=at[2]; turn=lambda q:np.stack([-q[...,1],q[...,0],q[...,2]],-1) if t else q
    R=save(m,f,[mesh(CUT,m.mesh[0].name,turn(v)+(at[0]+DX,at[1],0),turn(nn),uv,'zhb_cair_ok.tga',0,1,None,OWN)]); P=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in R.mesh]); print(f'door {a} pictures {n}',P.min(0).round(1).tolist(),P.max(0).round(1).tolist())
def glowpic():
    """as in exportair.py: pool of a floodlight, lit window, red, green and blue points"""
    y,x=np.mgrid[:128,:128]/63.5-1; r=np.hypot(x,y); im=np.zeros((256,256,3)); im[:128,:128]=(np.clip(1-r,0,1)**1.3)[...,None]*(135,118,84); im[128:,128:]=np.array((205,165,92))*(.75+.25*np.cos(x*9)**2)[...,None]; im[128:,:128]=(np.clip(1-r*1.05,0,1)**.8)[...,None]*(255,60,40); q=(np.clip(1-r*1.05,0,1)**.8)[::2,::2,None]; im[:64,128:192]=q*(60,255,120); im[:64,192:]=q*(70,150,255); dds(Image.fromarray(np.clip(im,0,255).astype('u1')),O+'zhb_cairglow.dds')
HURT=[(0,48,38),(70,48,38),(10,54,54),(94,50,54),(-110,24,40),(-99,-54,18),(-30,92,14),(-110,40,62),(40,42,22)]
DEAD=[(-2,48,38),(50,48,38),(98,67,76),(20,64,72),(-110,40,92),(-99,-20,20),(-123,-58,48),(-46,68,46),(60,92,18),(10,54,54),(-43,30,2),(89,32,2),(-84,0,14),(110,60,54),(-101,-80,18)]
def mend(D):
    """closes the small holes left at the foot of the mountain and turns the white boxes of the roof floodlights into flat dark heads with a lit front"""
    v,u=D['cliff_v'],D['cliff_uv']; E_={}; key=lambda p:tuple(np.round(p,2))
    for t in range(len(v)):
        for i in range(3): a,b=key(v[t,i]),key(v[t,(i+1)%3]); E_.setdefault(frozenset((a,b)),[]).append((a,b,t))
    nx={L[0][1]:(L[0][0],L[0][2]) for e,L in E_.items() if len(L)==1 and len(e)==2 and max(p[2] for p in e)>1.2 and min(p[1] for p in e)>5}; T=[]; U=[]
    for a in [a for a in nx if a not in {b for b,_ in nx.values()}]:          # an open line of edges from the ground up and down again, walked against the faces beside it
        t=nx[a][1]; L=[a]
        while L[-1] in nx: L.append(nx[L[-1]][0])
        T+=[(L[0],L[i],L[i+1]) for i in range(1,len(L)-1)]; U+=[u[t]]*(len(L)-2)
    T=np.array(T,v.dtype); n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]; print('closed',len(T),T.round(1).tolist(),n.round(1).tolist())
    D['cliff_v']=np.concatenate([v,T]); D['cliff_uv']=np.concatenate([u,np.array(U,u.dtype)]); D['cliff_n']=np.concatenate([D['cliff_n'],np.repeat(n[:,None],3,1).astype(v.dtype)]); D['cliff_tag']=np.concatenate([D['cliff_tag'],[D['cliff_tag'][0]]*len(T)])
    k=np.where(D['lamps_tag']=='lampface')[0][:60]; q=D['lamps_v'][k].copy(); z=np.repeat(q[:,:,2].reshape(6,-1).min(1),10)[:,None]; q[:,:,2]=z+(q[:,:,2]-z)*.55; D['lamps_v'][k]=q; D['lamps_tag'][[j for i,j in enumerate(k) if i%10>1]]='pole'
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}
    for st in STATE:
        if os.path.exists(f'{W_}gb_{st}.npz'): D=dict(np.load(f'{W_}gb_{st}.npz')); Y.calm(D,.70); mend(D); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    [cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_cair_cut{"_s" if k else ""}.dds') for k in (0,1)]; glowpic()
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='nbairfield'+s; old=M.Model(f); m=Y.skeleton(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_cair_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v') and k!='door_v'],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] for k in D['cutk'] for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U); L.append(mesh(CUT,'NETS',Q,flat(Q),U,f'zhb_cair_cut{x_}.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_cairglow.tga'))
        R=save(m,f,L,spots(m,DEAD if st=='dead' else HURT) if st!='ok' else {})
        print(f'{f:16} triangles {sum(len(x.t) for x in old.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in old.mesh):2} -> {len(R.mesh):2}  bones {len(old.bones)} -> {len(R.bones)}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    for a,at in DOOR.items(): door(a,at,*A['ok'])
    LA={'01':(-96.5,-84,24),'02':(-96.5,-56,24),'03':(-45.5,39,25)}; refit('nbairfield_a2',move=lambda n,p:np.array(LA[n[-2:]])+(DX+(0 if n[:3]=='GRE' else -1),(2 if n[:3]=='GRE' else -2),LIFT-.6))
    for a in sorted(w3d.index()):
        q=re.fullmatch(r'art\\w3d\\(nbairfield_(a[456b][a-z]*))\.w3d',a.lower())
        if q: refit(q[1],K,lambda n,p:p*K)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
