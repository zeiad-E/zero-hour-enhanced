"""cmp.py <dir>: where new parts end far from the old ones (world boxes of every mesh, old and new)"""
import sys,os,glob,numpy as np; sys.path.insert(0,'..'); import model as M
for f in sorted(glob.glob(sys.argv[1]+'/nv*.w3d')):
    n=os.path.basename(f)[:-4]
    if n.startswith('nvbt'): continue
    a=M.Model(n); b=M.Model(n,open(f,'rb').read()); w=lambda x:(lambda v:(v.min(0),v.max(0)))(x.v@x.world[:3,:3].T+x.world[:3,3])
    for x,y in zip(a.mesh,b.mesh):
        p,q=w(x),w(y); d=max(np.abs(p[0]-q[0]).max(),np.abs(p[1]-q[1]).max()); s=np.ptp(np.array(p),0).max()
        if d>max(1.6,.16*s): print(n,x.name.strip(),'old',*(np.round(k,1).tolist() for k in p),'new',*(np.round(k,1).tolist() for k in q))
