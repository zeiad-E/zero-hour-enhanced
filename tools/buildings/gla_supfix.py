# gla_supfix.py <ok|hurt|dead>...: the top corners of the walls got small dark marks in the bake (the light shape is sharp there, the detailed one is round). They are made empty; the export fills empty places with the colour next to them.
import sys,os,numpy as np
from PIL import Image,ImageDraw
W=os.path.dirname(os.path.abspath(__file__))+'/../perf/work/gla/'; R=2.2
def grow(m): p=np.pad(m,1); return p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
for st in sys.argv[1:]:
    D=dict(np.load(f'{W}sup_{st}.npz')); n=len(D['img0']); N=0; out=[]
    for k in ('walls','portal'):
        v=D[k+'_v'].astype('f8'); uv=D[k+'_uv'].astype('f8')
        for t,u in zip(v,uv):
            p=np.stack([u[:,0]*n,(1-u[:,1])*n],1); s=np.linalg.norm(p[1]-p[0])/max(np.linalg.norm(t[1]-t[0]),1e-6); r=int(R*s)+2
            for j in range(3):
                if t[j][2]<5: continue
                x0,y0=max(int(p[j][0])-r,0),max(int(p[j][1])-r,0); box=(slice(y0,y0+2*r),slice(x0,x0+2*r)); im=Image.new('L',(D['img0'][box].shape[1],D['img0'][box].shape[0])); ImageDraw.Draw(im).polygon([(float(a-x0),float(b-y0)) for a,b in p],fill=1); m=np.asarray(im)>0
                if m.sum()<30: continue
                for sn in ('img0','img1'):
                    a=D[sn][box].astype('f4'); L=a[...,:3].max(-1); ok=m&(a[...,3]>.5)
                    if ok.sum()<30: continue
                    dark=ok&(L<.12); yy,xx=np.mgrid[:m.shape[0],:m.shape[1]]; f=dark&((xx+x0-p[j][0])**2+(yy+y0-p[j][1])**2<(1.1*s+2)**2)
                    while True:
                        g=grow(f)&dark
                        if g.sum()==f.sum(): break
                        f=g
                    if 0<f.sum()<min(2.5*s*s,.8*ok.sum()):                # larger dark places are real shadow
                        f=grow(grow(f))&m; D[sn][box][...,3][f]=0; N+=int(f.sum()); out.append((k,j,sn))
    np.savez(f'{W}sup_{st}.npz',**D); print(st,'corners',len(out),'texels',N)
