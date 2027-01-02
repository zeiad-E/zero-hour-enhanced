"""china_peek.py: looks for places where the shadow body of a finished model shows through the visible shell, from 48 directions.
blender -b --factory-startup --python china_peek.py -- <folder of .npz: china|chbar> [state...]; prints the share of seen rays and the worst places (design units)"""
import sys, os, math, numpy as np; from mathutils import Vector as V; from mathutils.bvhtree import BVHTree
d,*st=sys.argv[sys.argv.index('--')+1:]; W=os.path.dirname(os.path.abspath(__file__))+f'/../perf/work/{d}/'
for s in st or ('ok','hurt','dead'):
    D=np.load(f'{W}gb_{s}.npz'); vis=np.concatenate([D[k].reshape(-1,3,3) for k in D if k.endswith('_v') and k!='door_v']); sh=D['shadow'].reshape(-1,3,3); n=len(vis); T=np.concatenate([vis,sh]).astype(float); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); B=BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist()); lo,hi=vis.reshape(-1,3).min(0),vis.reshape(-1,3).max(0); seen=[]; rays=0
    for e in (22,40,55,75):
        for a in range(12):
            t,p=math.radians(30*a+7),math.radians(e); o=V((math.cos(t)*math.cos(p),math.sin(t)*math.cos(p),math.sin(p))); u=V((-math.sin(t),math.cos(t),0)); w=o.cross(u); c=V((lo+hi)/2); r=(hi-lo).max()*.75
            for i in range(150):
                for j in range(150):
                    q=c+u*(i/75-1)*r+w*(j/75-1)*r+o*400
                    for _ in range(12):                        # faces seen from behind are not drawn
                        h=B.ray_cast(q,-o)
                        if h[0] is None: break
                        if N[h[2]]@np.array(o)>0: break
                        q=h[0]-o*.002
                    if h[0] is None: continue
                    rays+=1
                    if h[2]>=n: seen.append((*h[0],h[2]-n))
    S=np.array(seen) if seen else np.zeros((0,4)); print('PEEK',s,f'{len(S)}/{rays} = {100*len(S)/max(1,rays):.2f}%'); cells={}
    for x,y,z,k in S: cells.setdefault((int(k)),[]).append((x,y,z))
    for k,p in sorted(cells.items(),key=lambda q:-len(q[1]))[:14]: p=np.array(p); print('   face',k,len(p),'from',p.min(0).round(1),'to',p.max(0).round(1))
