"""exportgreen.py: puts the baked wind turbines and solar fields (greengame.py) into files of the game -> ../perf/work/green/out/
New models zhb_<name><state>: they use the skeleton of the American power plant, whose one turning bone carries the fan"""
import exportbar as X, exportb as E, exportwf as F; from exportbar import *; from exportpow import spin
import exportpow as W_
I_=H+'/../perf/work/green/'; E.O=F.O=W_.O=O=I_+'out/'; SCALE=dict(uswind=.75,cnwind=.75,ussun=1,cnsun=1); HUB=dict(uswind=90,cnwind=94.9); SIZES=dict(uswind=512,cnwind=512,ussun=1024,cnsun=1024); K=1
E.PLAIN.update(white=(.24,.235,.215),lampface=(.34,.32,.26))
def g(v,off=True): return np.asarray(v,'f8')*K
E.g=X.g=F.g=W_.g=g
SMOKE=dict(uswind=[(0,0,60),(0,-1,88),(1,-3,30)],cnwind=[(0,0,60),(0,-1,92),(3,-3,30)],ussun=[(-15,-8,7),(13,6,7),(-11,13,9)],cnsun=[(-7,-10,7),(11,11,18),(-19,14,26)])
def rename(f,new):
    """skeleton, animation and model get the new name, so that they never stand in for those of the power plant"""
    def cut(s): return s.encode().ljust(16,b'\0')
    p=f'{O}{f}.w3d'; d=open(p,'rb').read(); out=b''
    for i,sub,x in w3d.chunks(d):
        if i in (0x100,0x200,0x700):
            c=w3d.chunks(x); h=bytearray(c[0][2]); at={0x100:(4,),0x200:(4,20),0x700:(8,24)}[i]
            for a in at: h[a:a+16]=cut(new)
            x=put(c[0][0],bytes(h))+b''.join(put(j,y.replace(f.upper().encode()+b'.',new.encode()+b'.') if j!=0 else y,s) if i!=0x700 else put(j,hlod(y,f,new),s) for j,s,y in c[1:])
        if i==0: c=w3d.chunks(x); h=bytearray(c[0][2]); h[24:40]=cut(new); x=put(0x1f,bytes(h))+b''.join(put(j,y,s) for j,s,y in c[1:])
        out+=put(i,x,sub)
    os.remove(p); open(f'{O}{new.lower()}.w3d','wb').write(out); return M.Model(new.lower(),out)
def hlod(y,f,new):
    r=b''
    for j,s,z in w3d.chunks(y):
        if j==0x704: n=z[4:].split(b'\0')[0].decode().split('.',1)[1]; z=z[:4]+(new+'.'+n).encode().ljust(32,b'\0')
        r+=put(j,z,s)
    return r
def export(w):
    global K; K=SCALE[w]; E.NAME='zhb_'+w; E.SIZE=SIZES[w]; A={}
    for st in STATE:
        p=f'{I_}{w}_{st}.npz'
        if os.path.exists(p):
            D=dict(np.load(p)); D['shadow']=np.load(p[:-4]+'_shadow.npy') if os.path.exists(p[:-4]+'_shadow.npy') else D['shadow']; sp=picture(D,st,0); picture(D,st,1); A[st]=(D,sp)
            if w=='cnwind':        # the shadow bodies of a leg touched end to end, which the game takes for open bodies: a hair of room between them
                T=D['shadow']=D['shadow'].copy().reshape(-1,3,3)
                for z in [86*(1-(1-k/6)**1.18) for k in (2,4)]:
                    at=abs(T[...,2]-z)<.02; n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])[:,2]; low=np.where(at.all(1),n>0,T[...,2].min(1)<z-1); T[...,2]+=at*np.where(low,-.05,.05)[:,None]
            if len(D['cutq']): [X.cutout(D[f'cut{k}'],f'{O}zhb_{w}net{"_s" if k else ""}.dds') for k in (0,1)] if st=='ok' else None
    for i,s in enumerate(SUF):
        st=STATE[i%3]
        if st not in A: continue
        f='abpwrplant'+s; m=M.Model(f); snow=i>=6; night=i%6>=3; D,sp=A[st]; tex=f'zhb_{w}_{st}{"_s" if snow else ""}.tga'; own=OWN//4 if night else OWN*2//3 if snow else OWN; B=[b[0] for b in m.bones]
        v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v') and k!='rotor_v'],sp); L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
        v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
        Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
        mv={}
        if 'rotor_v' in D: b=B.index('CYLINDER01'); w_=np.eye(4); w_[:3,3]=mv['CYLINDER01']=g((0,-7.2,HUB[w])); v,nn,uv=part(D,['rotor'],sp); L.append(mesh(CUT,'ROTOR',v,nn,uv,tex,0,b,w_,own=own))
        if len(D['cutq']):
            if w=='cnwind':        # one picture over the whole height of a side, as wide as the tower is there
                q=D['cutq'][::2].astype('f8'); hw=np.linalg.norm(q[:,1]-q[:,0],axis=1)/2,np.linalg.norm(q[:,2]-q[:,3],axis=1)/2; z=q[...,2]/86; U=np.array([[(.5-a/18,c[0]),(.5+a/18,c[1]),(.5+b/18,c[2]),(.5-b/18,c[3])] for a,b,c in zip(*hw,z)]); q=g(q); Q,U=quads(np.concatenate([q,q[:,::-1]]),np.concatenate([U,U[:,::-1]]))
            else: T_={k:u for k,u in zip(D['tilek'],D['tileu'])}; U=np.array([[(a,c),(b,c),(b,d),(a,d)] if j%2==0 else [(b,c),(a,c),(a,d),(b,d)] for j,k in enumerate(D['cutk']) for a,c,b,d in [T_[k]]]); Q,U=quads(g(D['cutq']),U)
            L.append(mesh(CUT,'NET',Q,flat(Q),U,f'zhb_{w}net{"_s" if snow else ""}.tga',own=own))
        if night and len(D['glow']): Q,U=E.glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
        j=0
        for q in B:
            if q.startswith(('SMOKE','FIRE','SPARK')): mv[q]=g(SMOKE[w][j%3]); j+=1
        save(m,f,L,mv,('CYLINDER01',0)); spin(f,'CYLINDER01',3); R=rename(f,('zhb_'+w+s).upper()); a=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in R.mesh])
        if i<3: print(f'{w+s:12} triangles {sum(len(x.t) for x in R.mesh):4}  pictures drawn {len(R.mesh)}  size {a.min(0).round(1).tolist()} {a.max(0).round(1).tolist()}  shadow open {shade.leaks(R.mesh[1])}',flush=True)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); [export(w) for w in sys.argv[1].split(',')]; print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
