"""team.py [model]...: is as much of the team colour seen on the new model as on the old one? four directions"""
import sys, glob, os, numpy as np, model as M, sheet
from concurrent.futures import ProcessPoolExecutor
sheet.S=150
def one(n):
    a=M.Model(n); b=M.Model(n,open(f'work/{n}.w3d','rb').read()); Q=np.concatenate([x.v@x.world[:3,:3].T+x.world[:3,3] for x in a.mesh if len(x.v)]); box=((Q.min(0)+Q.max(0))/2,np.linalg.norm(Q.max(0)-Q.min(0))/2*.92)
    r=[(sheet.draw(a,box,z,e,True),sheet.draw(b,box,z,e,True)) for z,e in ((215,38),(35,38),(125,50),(305,50))]; return n,r
if __name__=='__main__':
    N=sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob('work/*.w3d'))]
    with ProcessPoolExecutor(6) as p:
        bad=[(n,r) for n,r in p.map(one,N) if any(x-y>max(12,.12*x) for x,y in r)]
    for n,r in bad: print(n,r)
    print(len(N),'checked,',len(bad),'lost team colour'); open('work/bad.txt','w').write(' '.join(n for n,_ in bad))
