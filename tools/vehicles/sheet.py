"""sheet.py <out.png> <model>...: old and new model side by side, drawn without the game (nearest surface wins)"""
import sys, os, numpy as np, model as M; from PIL import Image, ImageDraw
S=230
def draw(m,box,az=215,el=38,team=False):
    im=np.full((S,S,3),58.); z=np.full((S,S),-1e9); a,e=np.radians(az),np.radians(el); c,s=np.cos(a),np.sin(a); R=np.array([[c,-s,0],[s*np.sin(e),c*np.sin(e),np.cos(e)],[-s*np.cos(e),-c*np.cos(e),np.sin(e)]]); mid,ext=box; L=np.array([.3,.5,.8]); L=L/np.linalg.norm(L)
    for x in m.mesh:
        if x.name.upper().startswith(('MUZZLE','TURRETFX','BURNER','HEADL')) or not len(x.t): continue
        uv=x.uv
        if uv is None:
            q=[y for i,_,y in M.w3d.chunks(next(y for i,_,y in x.parts if i==0x38)) if i==0x48]; q=[y for i,_,y in (M.w3d.chunks(q[0]) if q else []) if i==0x4a]; uv=np.frombuffer(q[0],'<f4').reshape(-1,2) if q else None
        n=x.tex[0] if x.tex else ''; p='work/'+n[:-4]+'.png'; t=Image.open(p) if n.startswith('zhv_') else M.texture(n) if n else None; T=np.asarray(t.convert('RGB')).astype(float) if t is not None else np.full((1,1,3),200.)
        if n.lower().startswith('housecolor'): T=T*(.25,.45,1)
        if team: T=np.full((1,1,3),0.)+(n.lower().startswith('housecolor'))*9999.
        W=x.v@x.world[:3,:3].T+x.world[:3,3]; N=x.n@x.world[:3,:3].T; P=(W-mid)@R.T; X=P[:,0]/ext*S*.47+S/2; Y=S/2-P[:,1]/ext*S*.47; D=P[:,2]; li=.55+.6*np.clip(N@L,0,1)
        for a,b,c_ in x.t:
            x0,x1=int(max(min(X[a],X[b],X[c_]),0)),int(min(max(X[a],X[b],X[c_])+1,S-1)); y0,y1=int(max(min(Y[a],Y[b],Y[c_]),0)),int(min(max(Y[a],Y[b],Y[c_])+1,S-1)); d=(Y[b]-Y[c_])*(X[a]-X[c_])+(X[c_]-X[b])*(Y[a]-Y[c_])
            if x1<x0 or y1<y0 or abs(d)<1e-9: continue
            gy,gx=np.mgrid[y0:y1+1,x0:x1+1]+.0; u=((Y[b]-Y[c_])*(gx-X[c_])+(X[c_]-X[b])*(gy-Y[c_]))/d; v=((Y[c_]-Y[a])*(gx-X[c_])+(X[a]-X[c_])*(gy-Y[c_]))/d; w=1-u-v; k=(u>=-.001)&(v>=-.001)&(w>=-.001); dz=u*D[a]+v*D[b]+w*D[c_]; zz=z[y0:y1+1,x0:x1+1]; k&=dz>zz
            if not k.any(): continue
            zz[k]=dz[k]; col=np.full(k.sum(),0)
            if uv is not None: q=u[...,None]*uv[a]+v[...,None]*uv[b]+w[...,None]*uv[c_]; q=q[k]; tx=(q[:,0]%1*T.shape[1]).astype(int)%T.shape[1]; ty=((1-q[:,1])%1*T.shape[0]).astype(int)%T.shape[0]; col=T[ty,tx]
            else: col=np.full((k.sum(),3),9999. if team and n.lower().startswith('housecolor') else 0 if team else 180.)
            im[y0:y1+1,x0:x1+1][k]=col*(u*li[a]+v*li[b]+w*li[c_])[k][:,None]
    if team: return int((im[...,0]>1000).sum())
    return Image.fromarray(np.clip(im,0,255).astype('u1'))
if __name__=='__main__':
    N=sys.argv[2:]; C=5; out=Image.new('RGB',(C*S*2,-(-len(N)//C)*S)); d=ImageDraw.Draw(out)
    for k,n in enumerate(N):
        a=M.Model(n); b=M.Model(n,open(f'work/{n}.w3d','rb').read()); Q=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in a.mesh if len(x.v)]); box=((Q.min(0)+Q.max(0))/2,np.linalg.norm(Q.max(0)-Q.min(0))/2*.92); x,y=k%C*2*S,k//C*S; out.paste(draw(a,box),(x,y)); out.paste(draw(b,box),(x+S,y)); d.text((x+4,y+4),n,fill=(255,255,0))
    out.save(sys.argv[1])
