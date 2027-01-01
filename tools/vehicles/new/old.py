"""old.py <out.png> <w3d>...: quick pictures of the game's own models (two sides each), painter's order"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import model as M, numpy as np; from PIL import Image, ImageDraw
def draw(n,yaw,S=520,raw=None,hide=()):
    m=M.Model(n,raw); I=Image.new('RGB',(S,S*3//4),(150,140,120)); D=ImageDraw.Draw(I); c,s=np.cos(yaw),np.sin(yaw); e=.55; R=np.array([[-s,c,0],[-c*np.sin(e),-s*np.sin(e),np.cos(e)],[c*np.cos(e),s*np.cos(e),np.sin(e)]]); F=[]
    for x in m.mesh:
        if 'FX' in x.name or 'LIGHT' in x.name or x.name in hide: continue
        v=(x.v@x.world[:3,:3].T+x.world[:3,3]); t=None
        if x.uv is not None and x.tex: t=M.texture(x.tex[0])
        for f in x.t:
            p=v[f]; q=p@R.T; N=np.cross(q[1]-q[0],q[2]-q[0]); 
            if N[2]<=0: continue
            w=np.cross(p[1]-p[0],p[2]-p[0]); w/=max(np.linalg.norm(w),1e-9); col=(160,160,160)
            if x.name.startswith('HOUSE'): col=(200,40,30)
            elif t is not None: u=x.uv[f].mean(0)%1; u=(u[0],(1-u[1])%1); col=t.getpixel((min(int(u[0]*t.width),t.width-1),min(int(u[1]*t.height),t.height-1)))[:3]
            F.append((q[:,2].mean(),q[:,:2],tuple(int(min(255,k*(.75+.6*max(0,w@np.array([.4,.3,.86]))))) for k in col)))
    P=np.concatenate([f[1] for f in F]); lo,hi=P.min(0),P.max(0); k=min(S/(hi-lo)[0],S*.75/(hi-lo)[1])*.92; o=(lo+hi)/2
    for _,p,c in sorted(F,key=lambda f:f[0]): D.polygon([((a-o[0])*k+S/2,S*3/8-(b-o[1])*k) for a,b in p],fill=c,outline=tuple(int(i*.7) for i in c))
    D.text((6,4),n,fill=(0,0,0)); return I
if __name__=='__main__':
    L=sys.argv[2:]; W=Image.new('RGB',(520*4,390*((len(L)+1)//2)))
    for i,n in enumerate(L):
        for j,y in enumerate((.6,3.6)): W.paste(draw(n,y),((i%2*2+j)*520,i//2*390))
    W.save(sys.argv[1])
