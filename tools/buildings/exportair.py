"""exportair.py [size]: puts the baked airfield (airgame.py) into the game's files -> ../perf/work/airg/out/
12 main models with the bones of 8 places, four doors that sink into the ground, the lights of the hangars while something is built (A9), and the building site (A4-A6, AB) fitted to the new size"""
import exportwf as F, exportb as E, exportbar as X; from exportwf import *
W=H+'/../perf/work/airg/'; F.O=E.O=O=W+'out/'; E.NAME='zhb_air'; DX=4; K=1.17          # DX: the building is moved so that the game's middle is its middle; K: size of the building site
SUF=('','_d','_e','_n','_nd','_ne','_s','_ds','_es','_ns','_nds','_nes'); E.PLAIN.update(pole=(.10,.10,.095),lampface=(.50,.47,.38))
def g(v,off=True): v=np.asarray(v,'f8'); return v+(DX,0,-.6) if off else v
E.g=X.g=F.g=g
E.GU.update(win=(.56,.94,.06,.44),grn=(.5,.75,.75,1),blu=(.75,1,.75,1))
# --- the places: 1 and 2 in the hall on the left, 3 to 8 in the back row; odd ones use runway 1 (front), even ones runway 2. The jets follow the painted line over two corners
PI_=np.pi; RY={1:-70,2:-39}; LINE=-16.5; B={f'RUNWAYSTART{c}':(-8,y,0) for c,y in RY.items()}; B.update({f'RUNWAYEND{c}':(112,y,0) for c,y in RY.items()},HELIPARK01=(92,68.5,-PI_/2)); Z={'HELIPARK01':38.5-.6}
for p in range(8):
    c,r=p%2+1,p//2+1; y=RY[c]; x=-59.5+33*(p-2)
    if p<2: B.update({f'RUNWAY{c}PARK{r}HAN':(-115,y,0),f'RUNWAY{c}PARKING{r}':(-76,y,0),f'RUNWAY{c}PREP{r}':(-52,y,0)})
    else: B.update({f'RUNWAY{c}PARK{r}HAN':(x,64,-PI_/2),f'RUNWAY{c}PARKING{r}':(x,18,-PI_/2),f'RUNWAY{c}PREP{r}':(x,LINE,0),f'RUNWAY{c}TAXI{r}A':(-42,LINE,0),f'RUNWAY{c}TAXI{r}B':(-42,y,0)})
DOOR={'a7':(-101,-70.5,1),'a8':(-101,-37.5,1),'a2':(-59.5,43,0),'a3':(-26.5,43,0)}        # DOOR_1 .. DOOR_4; 1: looks to +x
def skeleton(f):
    """the game's skeleton; the bones in B are moved and turned, or added when the game's airfield has none"""
    m=M.Model(f); out=b''
    for i,s,x in m.top:
        if i==0x100:
            q=dict((j,bytearray(y)) for j,_,y in w3d.chunks(x)); n=len(m.bones); N=[b[0] for b in m.bones]
            for k,(x_,y_,a) in B.items():
                rec=k.encode().ljust(16,b'\0')+struct.pack('<I3f3f4f',0,x_+DX,y_,Z.get(k,0),0,0,a,0,0,np.sin(a/2),np.cos(a/2)); assert len(k)<16 and len(rec)==60
                if k in N: j=N.index(k); assert m.bones[j][1]==0,k; q[0x102][60*j:60*j+60]=rec
                else: q[0x102]+=rec; q[0x103]+=q[0x103][:48] if 0x103 in q else b''
            struct.pack_into('<I',q[0x101],20,len(q[0x102])//60); x=b''.join(put(j,bytes(y)) for j,y in q.items())
        out+=put(i,x,s)
    return M.Model(f,out)
def door(a,at,D,sp):
    """a leaf pair that sinks 16 into the ground in 41 pictures. Made from the game's door A7"""
    raw=w3d.data('art\\w3d\\abarfrccmd_a7.w3d'); n=f'ABARFRCCMD_{a.upper()}'.encode(); raw=re.sub(rb'(?i)ABARFRCCMD_A7',n,raw); m=M.Model(f'abarfrccmd_{a}',raw); out=b''
    for i,s,x in m.top:
        if i==0x100:
            L=[(j,bytearray(y)) for j,_,y in w3d.chunks(x)]; y=dict(L)[0x102]; struct.pack_into('<3f3f4f',y,80,*(0,)*9,1); x=b''.join(put(j,bytes(y)) for j,y in L)
        if i==0x200: h=w3d.chunks(x)[0][2]; z=-16*np.arange(41)/40; assert struct.unpack_from('<I',h,36)[0]==41; x=put(0x201,h)+put(0x202,struct.pack('<6H',0,40,1,2,1,0)+z.astype('<f4').tobytes())
        out+=put(i,x,s)
    m=M.Model(f'abarfrccmd_{a}',out); v,nn,uv=part(D,['door'],sp); v=v-g((0,-400,0),False)-(DX,0,0); t=at[2]; turn=lambda q:np.stack([-q[...,1],q[...,0],q[...,2]],-1) if t else q
    R=save(m,f'abarfrccmd_{a}',[mesh(CUT,m.mesh[0].name,turn(v)+(at[0]+DX,at[1],0),turn(nn),uv,'zhb_air_ok.tga',0,m.mesh[0].bone,None,OWN)]); P=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in R.mesh]); print(f'door {a}',P.min(0).round(1).tolist(),P.max(0).round(1).tolist())
def glowpic():
    """the soft lights of the night: pool of a floodlight, lit window, red, green and blue points"""
    y,x=np.mgrid[:128,:128]/63.5-1; r=np.hypot(x,y); im=np.zeros((256,256,3)); im[:128,:128]=(np.clip(1-r,0,1)**1.3)[...,None]*(135,122,92); im[128:,128:]=np.array((205,165,92))*(.75+.25*np.cos(x*9)**2)[...,None]; im[128:,:128]=(np.clip(1-r*1.05,0,1)**.8)[...,None]*(255,60,40); q=(np.clip(1-r*1.05,0,1)**.8)[::2,::2,None]; im[:64,128:192]=q*(60,255,120); im[:64,192:]=q*(70,150,255); dds(Image.fromarray(np.clip(im,0,255).astype('u1')),O+'zhb_airglow.dds')
HURT=[(-5,48,36),(48,52,44),(18,60,56),(-115,-38,36),(-108,-3,55),(-97,24,45),(-109,-14,18),(39,40,22)]
DEAD=[(-5,48,36),(48,52,44),(-108,56,80),(38,48,70),(-114,-60,38),(-108,-3,78),(-20,48,60),(60,40,22),(-92,52,46),(20,62,74),(-43,30,2),(89,32,2),(-84,0,14),(-6,71,80),(8,52,62)]
def calm(D,k=.62):
    """the sun of the game burns the bright concrete of the ground out to white: darker there, the black runways and the snow stay"""
    from PIL import ImageDraw; a=D['img0']=D['img0'].copy(); n=len(a); m=Image.new('1',(n,n)); d=ImageDraw.Draw(m)
    for t in D['slab_uv']: d.polygon([(float(u)*n,(1-float(v))*n) for u,v in t],fill=1)
    L=a[...,:3].mean(-1); w=np.clip((L-.08)/.12,0,1)*np.array(m); a[...,:3]*=(1-(1-k)*w)[...,None]
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}
    for st in STATE:
        if os.path.exists(f'{W}gb_{st}.npz'): D=dict(np.load(f'{W}gb_{st}.npz')); D['shadow']=np.load(f'{W}gb_{st}_shadow.npy') if os.path.exists(f'{W}gb_{st}_shadow.npy') else D['shadow']; calm(D); sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
    [cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_air_cut{"_s" if k else ""}.dds') for k in (0,1)]; glowpic()
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='abarfrccmd'+s; old=M.Model(f); m=skeleton(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_air_{st}{x_}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v') and k!='door_v'],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] if j%2==0 else [(b,c),(a,c),(a,d),(b,d)] for j,k in enumerate(D['cutk']) for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U); L.append(mesh(CUT,'NETS',Q,flat(Q),U,f'zhb_air_cut{x_}.tga',own=own))
        if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_airglow.tga'))
        R=save(m,f,L,spots(m,DEAD if st=='dead' else HURT) if st!='ok' else {})
        print(f'{f:16} triangles {sum(len(x.t) for x in old.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in old.mesh):2} -> {len(R.mesh):2}  bones {len(old.bones)} -> {len(R.bones)}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}',flush=True)
    for a,at in DOOR.items(): door(a,at,*A['ok'])
    F.O=O; refit('abarfrccmd_a9',move=lambda n,p:(-96.5+DX,{'RED2':-86,'GRE2':-55,'RED4':-53,'GRE4':-22}[n[:3]+n[-1]],22))
    for a in sorted(w3d.index()):
        q=re.fullmatch(r'art\\w3d\\(abarfrccmd_(a[456b][a-z]*))\.w3d',a.lower())
        if q: refit(q[1],(K,K,K),lambda n,p:p*K)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
