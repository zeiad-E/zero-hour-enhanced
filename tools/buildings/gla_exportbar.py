"""gla_exportbar.py [size]: puts the baked GLA barracks (gla_barg.py) into the game's files -> ../perf/work/gla/outbar/
24 files: plain and with the Fortified Structure upgrade, each in 12 states; all four GLA armies use the same ones"""
import sys, os, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import gla_exportb as GE; from gla_exportb import *; from PIL import ImageDraw, ImageFilter
X.O=O=W+'outbar/'; X.NAME='zhb_gbar'
def g(v,o=True): v=np.asarray(v,'f8'); return np.stack([-v[...,1],v[...,0],v[...,2]-(.6 if o else 0)],-1)          # design -> game; the floor lies .4 above the ground
X.g=g; SMOKE=[(-45,38,38),(-2,30,26),(-41,10,27),(47,40,20),(10,-20,2),(-44,-18,14),(-46,-40,24),(22,8,2)]
def spots(D):
    """on top of the outer wall the posts of the wire, which the light model does not have, left dark spots: taken out here, the picture's filling closes them"""
    n=D['img0'].shape[0]; k=(D['walls_v'][...,2].min(1)>6)&(X.flat(D['walls_v'])[:,0,2]>.8); im=Image.new('L',(n,n)); d=ImageDraw.Draw(im); [d.polygon([(float(u*n),float((1-v)*n)) for u,v in t],fill=1) for t in D['walls_uv'][k]]; on=np.asarray(im)>0; c=0
    for i in (0,1):
        a=D[f'img{i}'].copy(); m=on&(a[...,3]>.5); l=a[...,:3].mean(-1).astype('f4')*m; bl=lambda x: (lambda c: c[81:,81:]-c[:-81,81:]-c[81:,:-81]+c[:-81,:-81])(np.pad(np.pad(x.astype('f8'),40).cumsum(0).cumsum(1),((1,0),(1,0)))); q=m&(l<.45*bl(l)/np.maximum(bl(m),1)); q=Image.fromarray((q*255).astype('u1')).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(25)); q=(np.asarray(q)>0)&m; a[q,3]=0; D[f'img{i}']=a; c+=int(q.sum())
    return c
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); [os.remove(O+f) for f in os.listdir(O)]; A={}; open(O+'zhb_gglow.dds','wb').write(open(W+'out/zhb_gglow.dds','rb').read())
    for st in X.STATE: D=dict(np.load(f'{W}bar_{st}.npz')); D['shadow']=np.load(f'{W}bar_{st}_shadow.npy'); print(st,'spots',spots(D)); sp=X.picture(D,st,0); X.picture(D,st,1); A[st]=(D,sp)
    [XB.cutout(A['ok'][0][f'cut{k}'],f'{O}zhb_gbar_cut{"_s" if k else ""}.dds') for k in (0,1)]
    for pre,fort in (('ubbarracks',0),('ubbarrkseg',1)):
        for i,s in enumerate(X.SUF):
            f=pre+s; m=M.Model(f); st=X.STATE[i%3]; snow=i>=6; night=i%6>=3; D,sp=A[st]; x_='_s' if snow else ''; tex=f'zhb_gbar_{st}{x_}.tga'; own=X.OWN//4 if night else X.OWN*2//3 if snow else X.OWN
            v,nn,uv=X.part(D,[k[:-2] for k in D if k.endswith('_v') and (fort or k!='fort_v')],sp); L=[X.mesh(X.CUT,'BUILDING',v,nn,uv,tex,own=own)]
            v=g(D['shadow']); L.append(X.mesh(X.SOLID,'SHADOW',v,X.flat(v),np.full((len(v),3,2),sp['pole']),tex,0x8000))
            Q,U=X.quads(g(D['team']),np.tile([[(.57,.53),(.93,.53),(.93,.68),(.57,.68)]],(len(D['team']),1,1))); L.append(X.mesh(X.SOLID,'HOUSECOLOR01',Q,X.flat(Q),U,'Housecolor2.tga',own=own))
            J=[j for j,k in enumerate(D['cutk']) if (fort or '#' not in str(k)) and not (st=='dead' and str(k).startswith('rifle') and D['cutq'][j][:,2].mean()>15)]; T_=dict(zip(map(str,D['tilek']),D['tileu'])); Q,U=X.quads(g(D['cutq'][J]),np.array([[(a,c),(b,c),(b,d),(a,d)] if '<' not in k else [(b,c),(a,c),(a,d),(b,d)] for k in map(str,D['cutk'][J]) for a,c,b,d in [T_[k.strip('<#')]]])); L.append(X.mesh(X.CUT,'CUTS',Q,X.flat(Q),U,f'zhb_gbar_cut{x_}.tga',own=own))
            if night and len(D['glow']): Q,U=X.glow(D); L.append(X.mesh(X.ADD,'GLOW',Q,X.flat(Q),U,'zhb_gglow.tga'))
            F=[b[0] for b in m.bones if b[0].startswith(('SMOKE','FIRE'))]; mv={b:g(np.array(SMOKE[k%len(SMOKE)],float)) for k,b in enumerate(F)}
            if st=='ok': mv.update(SMOKE01=g(np.array([-13,-3.5,3.])),SMOKE02=g(np.array([12,34,22.])))                 # the camp fire and the pipe on the roof
            R=X.save(m,f,L,mv)
            if i<6: print(f'{f:14} triangles {sum(len(x.t) for x in m.mesh):4} -> {sum(len(x.t) for x in R.mesh):4}  pictures drawn {sum(max(1,len(x.tex)) for x in m.mesh):2} -> {len(R.mesh):2}  shadow {len(R.mesh[1].t)}, open {shade.leaks(R.mesh[1]) if i<3 else "-"}  smoke {len(F)}',flush=True)
    print(len(os.listdir(O)),'files',sum(os.path.getsize(O+q) for q in os.listdir(O))//1024,'KB')
