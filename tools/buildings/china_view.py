"""china_view.py <out.jpg> <az> <el> <state suffix>: draws the exported war factory with its moving parts, without the game. VIEW="airg abarfrccmd 330" draws the airfield (folder, file, width of the picture)"""
import sys, os, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import model as M, w3d; from PIL import Image
O=H+'/../perf/work/'; out,az,el,s=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),(sys.argv[4] if len(sys.argv)>4 else ''); parts=sys.argv[5].split(',') if len(sys.argv)>5 else ['','_a8','_a7','_a3']; WF,HF=1500,950; TC={}; DIR,BASE,WIDE=(os.environ.get('VIEW') or 'wfg abwarfact 262').split()
def tex(n):
    if n not in TC:
        b=os.path.splitext(n)[0].lower(); p=next((O+d+b+'.dds' for d in (DIR+'/out/','hq/out/') if os.path.exists(O+d+b+'.dds')),None)
        try: t=Image.open(p) if p else M.texture(n)
        except Exception: t=None
        TC[n]=np.asarray(t.convert('RGBA')).astype('f4') if t is not None else np.full((1,1,4),200,'f4')
    return TC[n]
im=np.full((HF,WF,3),(132,112,84),'f4'); z=np.full((HF,WF),-1e9); a,e=np.radians(az),np.radians(el); c,q=np.cos(a),np.sin(a); R=np.array([[c,-q,0],[q*np.sin(e),c*np.sin(e),np.cos(e)],[-q*np.cos(e),-c*np.cos(e),np.sin(e)]]); sun=np.array([.35,-.45,.82]); sun/=np.linalg.norm(sun); SC=WF/float(WIDE); n_=0
for f in parts:
    fn=f'{O}{DIR}/out/{BASE}{f}{s if f=="" else ""}.w3d'; m=M.Model(BASE,open(fn,'rb').read())
    for x in m.mesh:
        if x.name in ('SHADOW','GLOW') or not len(x.t): continue
        uv=x.uv
        if uv is None:
            u_=[y for i,_,y in w3d.chunks(next(y for i,_,y in x.parts if i==0x38)) if i==0x48]; u_=[y for i,_,y in (w3d.chunks(u_[0]) if u_ else []) if i==0x4a]; uv=np.frombuffer(u_[0],'<f4').reshape(-1,2) if u_ else np.zeros((len(x.v),2))
        nm=x.tex[0] if x.tex else ''; T=tex(nm) if nm else np.array([[[60,90,170,255]]],'f4')
        if nm.lower().startswith('housecolor'): T=T*(.25,.45,1,1)
        V=x.v@x.world[:3,:3].T+x.world[:3,3]; N=x.n@x.world[:3,:3].T; P=(V-(0,0,float(os.environ.get("ZC","14"))))@R.T; PX=P[:,0]*SC+WF/2; PY=HF/2-P[:,1]*SC; D=P[:,2]; li=.62+.55*np.clip(N@sun,0,1)
        for i,j,k in x.t:
            d=(PY[j]-PY[k])*(PX[i]-PX[k])+(PX[k]-PX[j])*(PY[i]-PY[k])
            if d>=-1e-6 and f=='': continue
            if abs(d)<1e-6: continue
            x0,x1=max(int(min(PX[[i,j,k]])),0),min(int(max(PX[[i,j,k]]))+1,WF-1); y0,y1=max(int(min(PY[[i,j,k]])),0),min(int(max(PY[[i,j,k]]))+1,HF-1)
            if x1<x0 or y1<y0: continue
            gy,gx=np.mgrid[y0:y1+1,x0:x1+1]+.0; u=((PY[j]-PY[k])*(gx-PX[k])+(PX[k]-PX[j])*(gy-PY[k]))/d; v=((PY[k]-PY[i])*(gx-PX[k])+(PX[i]-PX[k])*(gy-PY[k]))/d; w=1-u-v; dz=u*D[i]+v*D[j]+w*D[k]; zz=z[y0:y1+1,x0:x1+1]; K=(u>=-1e-4)&(v>=-1e-4)&(w>=-1e-4)&(dz>zz)
            if not K.any(): continue
            t=u[...,None]*uv[i]+v[...,None]*uv[j]+w[...,None]*uv[k]; tx=(t[...,0]%1*T.shape[1]).astype(int)%T.shape[1]; ty=((1-t[...,1])%1*T.shape[0]).astype(int)%T.shape[0]; C=T[ty,tx]; K&=C[...,3]>96; zz[K]=dz[K]; im[y0:y1+1,x0:x1+1][K]=(C[...,:3]*(u*li[i]+v*li[j]+w*li[k])[...,None])[K]
Image.fromarray(np.clip(im,0,255).astype('u1')).save(out,quality=90)
