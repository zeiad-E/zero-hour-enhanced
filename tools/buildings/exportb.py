"""exportb.py [size]: puts the baked command center (gameb.py) into the game's files -> ../perf/work/hq/out/
Skeletons and animations stay the game's own; all meshes are new. 48 main files, the turning dish (_AC) and the garage door (_A7)"""
import sys, os, re, struct, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d, model as M, shade
from model import put, name; from remake import dds; from PIL import Image, ImageFilter
W=H+'/../perf/work/hq/'; O=W+'out/'; S=.93; GAIN=float(os.environ.get('GAIN','1.95')); OWN=int(os.environ.get('OWN','100')); SIZE=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 1024
def g(v,off=True): v=np.asarray(v,'f8'); return np.stack([-(v[...,1]-(3 if off else 0)),v[...,0],v[...,2]],-1)*(S if off else 1)   # design -> game
T=M.Model('abbtcmdhq'); N=M.Model('abbtcmdhq_n'); pick=lambda m,n:next(x for x in m.mesh if x.name==n); SOLID,CUT,ADD=pick(T,'HOUSECOLOR05'),pick(T,'GIRDERS'),pick(N,'PLANE06')
SUF=('','_d','_e','_n','_dn','_en','_s','_ds','_es','_ns','_dns','_ens'); STATE=('ok','hurt','dead')
def weld(v,n,uv):
    v,n,uv=(np.asarray(a).reshape(-1,np.shape(a)[-1]).astype('f8') for a in (v,n,uv)); _,f,i=np.unique(np.round(np.concatenate([v*200,n*50,uv*8192],1)),axis=0,return_index=True,return_inverse=True); return v[f],n[f],i.reshape(-1,3),uv[f]
def flat(v): n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); return np.repeat(n[:,None],3,1)
def quads(Q,uv): i=[0,1,2,0,2,3]; return np.asarray(Q)[:,i].reshape(-1,3,3),np.asarray(uv)[:,i].reshape(-1,3,2)
def lift(raw,k):
    """k (0-255) of its own light, warm because the shade in the game is violet, so that the side away from the sun does not turn black; the sunlit side is at full light already"""
    def walk(b): return b''.join(put(i,walk(y) if s else y[:16]+bytes((k,int(k*.95),int(k*.80)))+y[19:] if i==0x2d else y,s) for i,s,y in w3d.chunks(b))
    return b''.join(put(i,walk(y) if i==0x2a else y,s) for i,s,y in w3d.chunks(raw))
def mesh(t,nm,v,n,uv,tex,attr=0,bone=0,world=None,own=0):
    """-> (name, bone, bytes); v in game space"""
    v,n,i,uv=weld(v,n,uv)
    if world is not None: v=(v-world[:3,3])@world[:3,:3]; n=n@world[:3,:3]
    x=M.build(t,v,n,i,np.full(len(i),t.surf[0]),uv,tex=tex); return [nm,bone,lift(x,own) if own else x,attr]
def save(m,file,meshes,move={},anim=None):
    """the game's skeleton (bones in move go to a new place) and animation with these meshes"""
    out=b''; C=file.upper().encode(); done=False
    def head(x,nm,attr): q=w3d.chunks(x); h=bytearray(q[0][2]); struct.pack_into('<I',h,4,attr); h[8:40]=nm.encode().ljust(16,b'\0')+C.ljust(16,b'\0'); return put(0x1f,bytes(h))+b''.join(put(i,y,s) for i,s,y in q[1:])
    for i,sub,x in m.top:
        if i==0x100:
            L=[(j,sj,bytearray(y)) for j,sj,y in w3d.chunks(x)]
            for j,_,y in L:
                if j==0x102:
                    for k,(nm,par,_) in enumerate(m.bones):
                        if nm in move: R=m.bones[par][2] if par>=0 else np.eye(4); p=(np.asarray(move[nm])-R[:3,3])@R[:3,:3]; struct.pack_into('<3f',y,60*k+20,*p)
                        if anim and nm==anim[0]: struct.pack_into('<7f',y,60*k+32,0,0,0,0,0,0,1)
            x=b''.join(put(j,bytes(y),sj) for j,sj,y in L)
        if i==0x200 and anim:
            k=[b[0] for b in m.bones].index(anim[0]); q=np.array([(0,0,np.sin(a/2),np.cos(a/2)) for a in 2*np.pi*np.arange(361)/360*anim[1]],'<f4'); c=w3d.chunks(x); x=put(0x201,c[0][2])+put(0x202,struct.pack('<6H',0,360,4,6,k,0)+q.tobytes())
        if i==0: continue
        if i==0x700:
            out+=b''.join(put(0,head(b,nm,at),True) for nm,_,b,at in meshes); L=w3d.chunks(x); y=b''
            for j,sj,c in L:
                if j==0x702: s=next(z for k,_,z in w3d.chunks(c) if k==0x703); c=put(0x703,struct.pack('<I',len(meshes))+s[4:])+b''.join(put(0x704,struct.pack('<I',bn)+C.ljust(0)+b'.'+nm.encode()+bytes(32-len(C)-1-len(nm))) for nm,bn,_,_ in meshes)
                y+=put(j,c,sj)
            x=y
        out+=put(i,x,sub)
    open(f'{O}{file}.w3d','wb').write(out); R=M.Model(file,out); return R
# --- pictures: fill the empty places with the nearest colour, so that small sizes stay clean; three plain colours for thin things
NAME='zhb_hq'; PLAIN={'pole':(.10,.10,.095),'white':(.42,.41,.38),'lampface':(.60,.57,.46)}
def picture(D,st,snow):
    a=D[f'img{snow}'].astype('f4'); c=np.clip(a[...,:3],0,None); m=(a[...,3]>.5).astype('f4'); n=len(m); L=[(c*m[...,None],m)]
    while L[-1][1].shape[0]>1: q,w=L[-1]; L.append(tuple(x.reshape(x.shape[0]//2,2,x.shape[1]//2,2,*x.shape[2:]).mean((1,3)) for x in (q,w)))
    f=L[-1][0]/max(L[-1][1].max(),1e-6)
    for q,w in L[-2::-1]: f=f.repeat(2,0).repeat(2,1); k=w[...,None]; f=np.where(k>0,q/np.maximum(k,1e-6),f)
    sp={}; b=n//64; free=[(y,x) for y in range(0,n,b) for x in range(0,n,b) if m[y:y+b,x:x+b].max()==0]; assert len(free)>=len(PLAIN),len(free)
    for (k,col),(y,x) in zip(PLAIN.items(),free): f[y:y+b,x:x+b]=np.array(col)*((.25 if k=='lampface' else .6) if st=='dead' else 1); sp[k]=((x+b/2)/n,1-(y+b/2)/n)
    G=GAIN*(.8 if snow else 1); f=f*G/(1+.35*f*G); im=Image.fromarray((np.clip(f,0,1)**(1/2.2)*255+.5).astype('u1')); im=im if n==SIZE else im.resize((SIZE,SIZE),Image.BOX); im=im.filter(ImageFilter.UnsharpMask(1.2,60,2)); dds(im,f'{O}{NAME}_{st}{"_s" if snow else ""}.dds'); return sp
def part(D,names,sp):
    v=np.concatenate([D[n+'_v'] for n in names]); n=np.concatenate([D[n+'_n'] for n in names]); uv=np.concatenate([D[n+'_uv'] for n in names]).astype('f8').copy(); tg=np.concatenate([D[n+'_tag'] for n in names])
    for k,p in sp.items(): uv[tg==k]=p
    return g(v),g(n,False),uv
RU=(0,1); RV=(0,1); GU={'spot':(0,.5,.5,1),'win':(.56,.94,.56,.94),'red':(0,.5,0,.5)}
def rails(R):
    Q=[];U=[]
    for a in R:
        p,q,h=g(a[:3]),g(a[3:6]),a[6]*S; L=np.linalg.norm(q-p); k=max(1,round(L/12)); up=np.array([0,0,h])
        for i in range(k): s,e=p+(q-p)*i/k,p+(q-p)*(i+1)/k; w=1; u0,u1=RU[0],RU[0]+(RU[1]-RU[0])*w; c=[(u0,RV[0]),(u1,RV[0]),(u1,RV[1]),(u0,RV[1])]; Q+=[[s,e,e+up,s+up],[e,s,s+up,e+up]]; U+=[c,[c[1],c[0],c[3],c[2]]]
    return quads(Q,U)
def glow(D):
    Q=[];U=[]
    for k,q in zip(D['glowk'],g(D['glow'])): a,b,c,d=GU[str(k)]; u=[(a,c),(b,c),(b,d),(a,d)]; Q+=[q]+([q[::-1]] if k=='red' else []); U+=[u]+([u[::-1]] if k=='red' else [])
    return quads(Q,U)
SPOT=[(14,-33,9),(30,12,11),(-35,-7,28),(79,37,14),(-61,12,9),(-20,24,42),(15,30,23),(60,12,23)]
def club():
    """the officers' club flag (only for those who ordered the game early) hangs under the new flag, on the same pole"""
    for e in ('','_d','_e'):
        at=lambda m:m.bones[[b[0] for b in m.bones].index('HOUSECOLOR04')][2][:3,3]; f='abbtcmdhq'+e; d=at(M.Model(f,open(f'{O}{f}.w3d','rb').read()))-at(M.Model(f)); m=M.Model('ocflagusa'+e); save(m,'ocflagusa'+e,[[x.name,x.bone,x.raw,x.attr] for x in m.mesh],{'HOUSECOLOR07':m.bones[1][2][:3,3]+d})
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); A={}; n=0
    y,x=np.mgrid[:128,:128]/63.5-1; r=np.hypot(x,y); sp=np.clip(1-r,0,1)**1.3; im=np.zeros((256,256,3)); im[:128,:128]=sp[...,None]*(150,122,70); im[128:,:128]=(np.clip(1-r*1.05,0,1)**.8)[...,None]*(255,60,40); im[128:,128:]=(205,165,92); im[128:,128:]*=(.75+.25*np.cos(x*9)**2)[...,None]; dds(Image.fromarray(np.clip(im,0,255).astype('u1')),O+'zhb_glow.dds')
    im=np.zeros((64,128,4),'u1'); im[...,:3]=(176,176,166)           # railing: three bars and posts, the rest is see-through
    for a,b in ((0,7),(25,30),(46,51)): im[a:b,:,3]=255
    for a in (0,31,63,95,121): im[:,a:a+7,3]=255
    im[:3,:,:3]=150; Image.fromarray(im).save(O+'zhb_rail.tga')
    for st in STATE: D=np.load(f'{W}gb_{st}.npz'); sp=picture(D,st,0); picture(D,st,1); A[st]=(dict(D),sp)
    for pre in ('','a','l','s'):
        for i,s in enumerate(SUF):
            f='abbtcmdhq'+pre+s; m=M.Model(f); st=STATE[i%3]; snow=i>=6; night=i%6>=3; D,sp=A[st]; tex=f'zhb_hq_{st}{"_s" if snow else ""}.tga'; B=[b[0] for b in m.bones]
            v,nn,uv=part(D,[k[:-2] for k in D if k.endswith('_v') and k!='door_v' and k!='dish_v'],sp); own=OWN//4 if night else OWN*2//3 if snow else OWN; L=[mesh(CUT,'BUILDING',v,nn,uv,tex,own=own)]
            v=g(D['shadow']); L.append(mesh(SOLID,'SHADOW',v,flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
            Q,U=quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(mesh(SOLID,'HOUSECOLOR01',Q,flat(Q),U,'Housecolor2.tga',own=own))
            Q,U=rails(D['rail']); L.append(mesh(CUT,'RAILS',Q,flat(Q),U,'zhb_rail.tga'))
            if night and len(D['glow']): Q,U=glow(D); L.append(mesh(ADD,'GLOW',Q,flat(Q),U,'zhb_glow.tga'))
            old=m.bones[B.index('HOUSECOLOR04')][2][:3,3]; top=next(x for x in m.mesh if x.name=='HOUSECOLOR04'); w=top.v@top.world[:3,:3].T+top.world[:3,3]; edge=np.array([w[:,0].min(),w[w[:,0].argmin(),1],w[:,2].max()]); pole=g(np.array([26,-44,45.])); mv={'HOUSECOLOR04':old+pole-edge-(0,0,.4)}
            for k in ('04','05','06'): x=next(x for x in m.mesh if x.name=='HOUSECOLOR'+k); L.append(['HOUSECOLOR'+k,x.bone,x.raw,x.attr])
            F=[b for b in B if b.startswith(('SMOKE','FIRE'))]; mv.update({b:g(np.array(SPOT[k%len(SPOT)],float)) for k,b in enumerate(F)})
            for x in m.mesh:
                if x.name in ('SWORD','LASER_LOGO'):
                    w=x.v@x.world[:3,:3].T+x.world[:3,3]; w+=g(np.array([60,-44,1.2]))-(w.min(0)+w.max(0))/2; h=bytearray(x.d[0x1f]); lo,hi=w.min(0),w.max(0); struct.pack_into('<10f',h,76,*lo,*hi,*((lo+hi)/2),float(np.linalg.norm(hi-lo)/2)); N_=x.n@x.world[:3,:3].T; tr=np.frombuffer(x.d[0x20],[('i','<u4',3),('s','<u4'),('n','<f4',3),('d','<f4')]).copy(); tr['n']=tr['n']@x.world[:3,:3].T.astype('f4'); tr['d']=(tr['n']*w[tr['i'][:,0]]).sum(1)
                    new={0x1f:bytes(h),2:w.astype('<f4').tobytes(),3:N_.astype('<f4').tobytes(),0x20:tr.tobytes()}; L.append([x.name,0,b''.join(put(i_,new.get(i_,y_),s_) for i_,s_,y_ in x.parts if i_!=0x90),x.attr])
            R=save(m,f,L,mv); n+=1
            if pre=='': print(f'{f:16} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  vertices {sum(len(x.v) for x in R.mesh)}  shadow open {shade.leaks(R.mesh[1]) if i<3 else "-"}  smoke {len(F)}',flush=True)
    for st,e in zip(STATE,('','d','e')):
        D,sp=A[st]; tex=f'zhb_hq_{st}.tga'; f='abbtcmdhq_ac'+e; m=M.Model(f); v,nn,uv=part(D,['dish'],sp); k=[b[0] for b in m.bones].index('RADARDISH'); w=np.eye(4); w[:3,3]=g(np.array([15,-12.4,31.4])); save(m,f,[mesh(CUT,'RADARDISH',v,nn,uv,tex,0,k,w,OWN)],{'RADARDISH':w[:3,3]},('RADARDISH',0 if st=='dead' else 1))
        f='abbtcmdhq_a7'+e; m=M.Model(f); x=m.mesh[0]; v,nn,uv=part(D,['door'],sp); c=next(y for i,_,y in m.top if i==0x200); z0=max(0,struct.unpack_from('<f',next(y for i,_,y in w3d.chunks(c) if i==0x202),12)[0]); w=x.world.copy(); w[2,3]+=z0; save(m,f,[mesh(CUT,'GARAGE DOOR',v,nn,uv,tex,0,x.bone,w,OWN)]); n+=2
    club()
    print(n,'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
