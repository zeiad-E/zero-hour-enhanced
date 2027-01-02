"""origview.py <model> <out.png> [az el]: draws one of the game's own models without the game or Blender (several pictures per mesh), on a see-through ground"""
import sys, os, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; os.chdir(H+'/../vehicles'); import model as M, w3d; from PIL import Image
def view(file,az=45,el=38,W=1400,HH=1000,scale=None):
    """camera in front of the right corner (+x,-y), as in the game"""
    m=M.Model(file); a,e=np.radians(az),np.radians(el); r=np.array([np.cos(a),np.sin(a),0]); o=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]); u=np.cross(o,r); sun=np.array([.25,-.55,.8]); sun/=np.linalg.norm(sun); TC={}; T_=[]
    def tex(n):
        if n not in TC:
            try: TC[n]=np.asarray(M.texture(n).convert('RGBA')).astype('f4')
            except Exception: TC[n]=np.full((1,1,4),(150,150,150,255),'f4')
        return TC[n]
    for x in m.mesh:
        if x.attr&0x8000 and 'COVER' not in x.name or not len(x.t): continue
        V=(x.v@x.world[:3,:3].T+x.world[:3,3]); N=x.n@x.world[:3,:3].T; uv=np.zeros((len(V),2)); ids=np.zeros(len(x.t),int)
        for i,_,p in x.parts:
            if i==0x38:
                s=next((dict((k,q) for k,_,q in w3d.chunks(q)) for k,_,q in w3d.chunks(p) if k==0x48),{}); ids=np.frombuffer(s.get(0x49,bytes(4)),'<u4').astype('i8'); ids=np.broadcast_to(ids,len(x.t)); uv=np.frombuffer(s[0x4a],'<f4').reshape(-1,2) if 0x4a in s else uv; break
        T_.append((x,V,N,uv,ids))
    P=np.concatenate([t[1] for t in T_]); q=np.c_[P@r,P@u]; c=(q.min(0)+q.max(0))/2; S=scale or min(W/np.ptp(q[:,0]),HH/np.ptp(q[:,1]))*.92; im=np.zeros((HH,W,4),'f4'); Z=np.full((HH,W),-1e9)
    for x,V,N,uv,ids in T_:
        X=(V@r-c[0])*S+W/2; Y=HH/2-(V@u-c[1])*S; D=V@o; L=.50+.62*np.clip(N@sun,0,1)
        for t,(i,j,k) in enumerate(x.t):
            d=(Y[j]-Y[k])*(X[i]-X[k])+(X[k]-X[j])*(Y[i]-Y[k])
            if abs(d)<1e-6: continue
            x0,x1=max(int(min(X[[i,j,k]])),0),min(int(max(X[[i,j,k]]))+1,W-1); y0,y1=max(int(min(Y[[i,j,k]])),0),min(int(max(Y[[i,j,k]]))+1,HH-1)
            if x1<x0 or y1<y0: continue
            gy,gx=np.mgrid[y0:y1+1,x0:x1+1]; a_=((Y[j]-Y[k])*(gx-X[k])+(X[k]-X[j])*(gy-Y[k]))/d; b_=((Y[k]-Y[i])*(gx-X[k])+(X[i]-X[k])*(gy-Y[k]))/d; g=1-a_-b_; z=a_*D[i]+b_*D[j]+g*D[k]; zz=Z[y0:y1+1,x0:x1+1]; K=(a_>=-1e-4)&(b_>=-1e-4)&(g>=-1e-4)&(z>zz)
            if not K.any(): continue
            T=tex(x.tex[ids[t]]) if ids[t]<len(x.tex) else np.array([[[45,80,170,255]]],'f4'); w=a_[...,None]*uv[i]+b_[...,None]*uv[j]+g[...,None]*uv[k]; C=T[((1-w[...,1])%1*T.shape[0]).astype(int)%T.shape[0],(w[...,0]%1*T.shape[1]).astype(int)%T.shape[1]]; K&=C[...,3]>96; zz[K]=z[K]; l=(a_*L[i]+b_*L[j]+g*L[k])[...,None]; im[y0:y1+1,x0:x1+1][K]=np.dstack([np.clip(C[...,:3]*l*1.15,0,255),np.full(K.shape,255.)])[K]
    return Image.fromarray(im.astype('u1'),'RGBA'),S
if __name__=='__main__': o=os.path.join(H,sys.argv[2]); view(sys.argv[1],*map(float,sys.argv[3:5]))[0].save(o)
