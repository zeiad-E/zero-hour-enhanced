"""Very simple pictures of building ideas, before anything is modelled: flat coloured shapes with ink lines, from the game's own view (front right corner, +x -y). Sizes in game units.
s=Sketch(); s.box(...); s.picture(width,height) -> PIL picture"""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
PI=math.pi; AZ,EL=math.radians(45),math.radians(38); R=np.array([math.cos(AZ),math.sin(AZ),0]); O=np.array([math.sin(AZ)*math.cos(EL),-math.cos(AZ)*math.cos(EL),math.sin(EL)]); U=np.cross(O,R); SUN=np.array([.30,-.62,.95]); SUN/=np.linalg.norm(SUN)
class Sketch:
    def __init__(s): s.T=[]; s.L=[]
    def face(s,p,c,both=False,flat=False):
        p=np.array(p,float); n=np.zeros(3)
        for i in range(1,len(p)-1): n+=np.cross(p[i]-p[0],p[i+1]-p[0])
        n/=max(np.linalg.norm(n),1e-9); s.T.append((p,n,np.array(c,float),both,flat))
    def solid(s,a,b,c,top=None,bot=False):
        """between two outlines (counter-clockwise from above)"""
        n=len(a); [s.face([a[i],a[(i+1)%n],b[(i+1)%n],b[i]],c) for i in range(n)]; s.face(b,top or c); bot and s.face(a[::-1],c)
    def box(s,x0,x1,y0,y1,z0,z1,c,top=None,i=0): s.solid([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],[(x0+i,y0+i,z1),(x1-i,y0+i,z1),(x1-i,y1-i,z1),(x0+i,y1-i,z1)],c,top,z0>1)
    def cyl(s,x,y,r,z0,z1,c,top=None,r1=None,n=24): f=lambda q,z:[(x+q*math.cos(2*PI*i/n),y+q*math.sin(2*PI*i/n),z) for i in range(n)]; s.solid(f(r,z0),f(r if r1 is None else r1,z1),c,top,z0>1)
    def dome(s,x,y,r,z,c,k=1,n=24,m=8): f=lambda t:(r*math.cos(t),z+r*k*math.sin(t)); [s.face([(x+f(t)[0]*math.cos(a),y+f(t)[0]*math.sin(a),f(t)[1]) for a,t in ((a0,t0),(a1,t0),(a1,t1),(a0,t1))],c) for i in range(n) for j in range(m) for a0,a1,t0,t1 in [(2*PI*i/n,2*PI*(i+1)/n,PI/2*j/m,PI/2*(j+1)/m-1e-4)]]
    def gable(s,x0,x1,y0,y1,z,h,c,ax='x',e=2,wall=None,hip=0,curl=0):
        """roof with its ridge along ax; hip: how far the ridge stops before the end; curl: corners turned up"""
        P=lambda a,b,q:(a,b,q) if ax=='x' else (b,a,q); a0,a1,b0,b1=(x0,x1,y0,y1) if ax=='x' else (y0,y1,x0,x1); m=(b0+b1)/2; A,B,C,D=P(a0-e,b0-e,z+curl),P(a1+e,b0-e,z+curl),P(a1+e,b1+e,z+curl),P(a0-e,b1+e,z+curl); E,F=P(a0-(0 if hip else e)+hip,m,z+h),P(a1+(0 if hip else e)-hip,m,z+h)
        for q in ([A,B,F,E],[C,D,E,F]): s.face(q,c,True)
        for q in ([B,C,F],[D,A,E]): s.face(q,c if hip else (wall or c),True)
    def vault(s,x0,x1,y0,y1,z,h,c,ax='x',e=1,ribs=0,rc=(120,120,118),n=12):
        P=lambda a,b,q:(a,b,q) if ax=='x' else (b,a,q); a0,a1,b0,b1=(x0,x1,y0,y1) if ax=='x' else (y0,y1,x0,x1); m,w=(b0+b1)/2,(b1-b0)/2+e; f=lambda t,k=0:(m-(w+k)*math.cos(t),z+(h+k)*math.sin(t)); Q=[PI*i/n for i in range(n+1)]
        for i in range(n): s.face([P(a0-e,*f(Q[i])),P(a1+e,*f(Q[i])),P(a1+e,*f(Q[i+1])),P(a0-e,*f(Q[i+1]))],c,True)
        [s.face([P(a,*f(t)) for t in Q],c,True) for a in (a0-e,a1+e)]
        for r in range(ribs): a=a0+(a1-a0)*(r+.5)/ribs; [s.face([P(a-.6,*f(Q[i],.3)),P(a+.6,*f(Q[i],.3)),P(a+.6,*f(Q[i+1],.3)),P(a-.6,*f(Q[i+1],.3))],rc,True) for i in range(n)]
    def on(s,x0,x1,y0,y1,z,c): s.face([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],c,flat=True)      # paint on the ground or a roof
    def front(s,x0,x1,y,z0,z1,c): s.face([(x0,y-.15,z0),(x1,y-.15,z0),(x1,y-.15,z1),(x0,y-.15,z1)],c)       # on a wall that looks to -y
    def side(s,x,y0,y1,z0,z1,c): s.face([(x+.15,y0,z0),(x+.15,y1,z0),(x+.15,y1,z1),(x+.15,y0,z1)],c)         # on a wall that looks to +x
    def line(s,a,b,c=(60,58,54),w=2): s.L.append((a,b,c,w))
    def disc(s,x,y,r,z,c,n=28,r0=0):
        f=lambda q,i:(x+q*math.cos(2*PI*i/n),y+q*math.sin(2*PI*i/n),z); [s.face([f(r0,i),f(r,i),f(r,i+1),f(r0,i+1)] if r0 else [(x,y,z),f(r,i),f(r,i+1)],c,flat=True) for i in range(n)]
    def label(s,t,o,u,v,h,c,bold='arialbd.ttf'):
        """words painted on a wall or a roof: middle at o, along u, up v, letters h high"""
        from PIL import ImageFont
        F=ImageFont.truetype(bold,44); b=F.getbbox(t); m=Image.new('L',(b[2]-b[0],b[3]-b[1]),0); ImageDraw.Draw(m).text((-b[0],-b[1]),t,255,F); a=np.array(m)>110; k=h/a.shape[0]; o,u,v=(np.array(q,float) for q in (o,u,v))
        for j,r in enumerate(a):
            d=np.flatnonzero(np.diff(np.r_[0,r,0])); [s.face([o+u*(x-a.shape[1]/2)*k+v*(a.shape[0]/2-y)*k for x,y in ((x0,j+1.15),(x1,j+1.15),(x1,j-.15),(x0,j-.15))],c,True,True) for x0,x1 in zip(d[::2],d[1::2])]
    def picture(s,W,H,scale,at=(0,0,10),sky=(196,176,146)):
        K=2; w,h=W*K,H*K; S=scale*K; at=np.array(at,float); X=lambda p:((p-at)@R*S+w/2); Y=lambda p:(h/2-(p-at)@U*S); im=np.tile(np.array(sky,'f4'),(h,w,1)); Z=np.full((h,w),-1e9,'f4'); WZ=np.zeros((h,w),'f4'); ID=np.zeros((h,w,3),'f4'); D=np.zeros((h,w),'f4')
        sh=Image.new('L',(w,h),0); dr=ImageDraw.Draw(sh)
        for p,n,c,both,flat in s.T:
            if not flat and p[:,2].max()>1.5: q=p-SUN*((p[:,2:]-.6).clip(0)/SUN[2]); dr.polygon([*zip(X(q),Y(q))],fill=255)
        for k,(p,n,c,both,flat) in enumerate(s.T):
            if n@O<1e-6:
                if not both: continue
                n=-n
            x,y,d=X(p),Y(p),p@O; l=.56+.50*max(n@SUN,0)+.06*n[2]; col=np.clip(c*l,0,255); x0,x1,y0,y1=max(int(x.min()),0),min(int(x.max())+1,w-1),max(int(y.min()),0),min(int(y.max())+1,h-1)
            if x1<=x0 or y1<=y0: continue
            m=Image.new('1',(x1-x0+1,y1-y0+1),0); ImageDraw.Draw(m).polygon([*zip(x-x0,y-y0)],fill=1); m=np.array(m); t=n/(n@O); gy,gx=np.mgrid[y0:y1+1,x0:x1+1]; a=(gx-w/2)/S; b=(h/2-gy)/S; pl=n@(p[0]-at); dz=(pl-a*(n@R)-b*(n@U))/(n@O)+(.05 if flat else 0); z=Z[y0:y1+1,x0:x1+1]; m&=dz>z+1e-4
            if not m.any(): continue
            z[m]=dz[m]; im[y0:y1+1,x0:x1+1][m]=col; WZ[y0:y1+1,x0:x1+1][m]=(at[2]+b*U[2]+dz*O[2])[m]; ID[y0:y1+1,x0:x1+1][m]=n; D[y0:y1+1,x0:x1+1][m]=1
        q=np.asarray(sh.filter(ImageFilter.GaussianBlur(3*K)),'f4')/255*.42*(WZ<1.4); im*=(1-q)[...,None]
        ink=np.zeros((h,w),'f4')
        for ax in (0,1):
            j=(np.abs(np.diff(Z,axis=ax))>1.6)|(np.abs(np.diff(ID,axis=ax)).sum(-1)>.55); ink[:-1,:]=np.maximum(ink[:-1,:],j) if ax==0 else ink[:-1,:]
            if ax: ink[:,:-1]=np.maximum(ink[:,:-1],j)
        g=np.asarray(Image.fromarray((ink*255).astype('u1')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.8)),'f4')/255*.72; r=np.random.default_rng(3); no=np.asarray(Image.fromarray(r.integers(0,255,(h//6+1,w//6+1),'u1')).resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4)),'f4')/255; im=im*(.93+.14*no)[...,None]; im=im*(1-g)[...,None]+np.array((44,40,36))*g[...,None]
        out=Image.fromarray(np.clip(im,0,255).astype('u1')); dr=ImageDraw.Draw(out)
        for a,b,c,lw in s.L: a,b=np.array(a,float),np.array(b,float); N=max(2,int(np.linalg.norm(b-a)/1.5)); P=[a+(b-a)*i/N for i in range(N+1)]; [dr.line([(X(u),Y(u)),(X(v),Y(v))],fill=c,width=lw) for u,v in zip(P,P[1:]) for xx,yy in [(int(X(u)),int(Y(u)))] if 0<=xx<w and 0<=yy<h and (u-at)@O>=Z[yy,xx]-1.5]
        return out.resize((W,H),Image.LANCZOS)
