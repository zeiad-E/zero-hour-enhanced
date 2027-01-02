"""peek.py: where does the shadow body of a finished building show through what is drawn? Looks from 48 directions. With "fix" every side that shows is pushed in until the drawn walls and roofs cover it.
blender -b --factory-startup --python peek.py -- <baked .npz> [fix|saved]"""
import sys, os, math, numpy as np; from mathutils import Vector as V; from mathutils.bvhtree import BVHTree
a=sys.argv[sys.argv.index('--')+1:]; F=np.load(a[0]); D={k:F[k] for k in F.files if k.endswith('_v') and k!='door_v'}
vis=np.concatenate([v.reshape(-1,3,3) for v in D.values()]).astype(float); sh=(np.load(a[0][:-4]+'_shadow.npy') if 'saved' in a and os.path.exists(a[0][:-4]+'_shadow.npy') else F['shadow']).reshape(-1,3,3).astype(float); n=len(vis); lo,hi=vis.reshape(-1,3).min(0),vis.reshape(-1,3).max(0); tree=lambda T:BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist()); nor=lambda T:np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); unit=lambda q:q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9); BV=tree(vis); NV=unit(nor(vis))
P={}; root=list(range(len(sh)))
def up(i):
    while root[i]!=i: i=root[i]
    return i
for i,t in enumerate(sh):
    for p in t: root[up(i)]=up(P.setdefault(tuple(np.round(p,2)),i))
body=np.array([up(i) for i in range(len(sh))])
def look(sh,R):
    """-> share of the picture that is shadow body, and for each face of it the places where it shows"""
    T=np.concatenate([vis,sh]); N=nor(T); B=tree(T); S={}; rays=0
    for e in (22,40,55,75):
        for b in range(12):
            t,p=math.radians(30*b+7),math.radians(e); o=V((math.cos(t)*math.cos(p),math.sin(t)*math.cos(p),math.sin(p))); u=V((-math.sin(t),math.cos(t),0)); w=o.cross(u); c=V((lo+hi)/2); r=(hi-lo).max()*.62
            for i in range(R):
                for j in range(R):
                    q=c+u*((2*i+1)/R-1)*r+w*((2*j+1)/R-1)*r+o*400
                    for _ in range(12):
                        h=B.ray_cast(q,-o)
                        if h[0] is None or N[h[2]]@np.array(o)>0: break
                        q=h[0]-o*.002
                    if h[0] is None: continue
                    rays+=1
                    if h[2]>=n: S.setdefault(h[2]-n,[]).append(h[0])
    return 100*sum(map(len,S.values()))/max(rays,1),S
def push(sh,S):
    sh=sh.copy(); N=unit(nor(sh)); done=set()
    for f in sorted(S,key=lambda f:-len(S[f])):
        nf=N[f]; d0=sh[f,0]@nf; key=(body[f],*np.round(nf,2),round(float(d0),1))
        if key in done: continue
        done.add(key); I=np.where(body==body[f])[0]; pts=sh[I].reshape(-1,3); on=pts@nf>d0-.02; deep=[]
        for g in S:                                                   # all triangles of this side
            if body[g]==body[f] and N[g]@nf>.999 and abs(sh[g,0]@nf-d0)<.05:
                for p in S[g]:
                    q=p+V(nf)*.01; s=.01
                    for _ in range(6):                                # the first drawn face behind it that looks the same way
                        h=BV.ray_cast(q,-V(nf),40)
                        if h[0] is None: break
                        s+=h[3]
                        if NV[h[2]]@nf>.3: deep.append(s); break
                        q=h[0]-V(nf)*.002
        ext=float((pts@nf).max()-(pts@nf).min()); m=min((np.percentile(deep,98) if deep else ext*.15)+.12,ext*.6); pts[on]-=nf*m; sh[I]=pts.reshape(-1,3,3)
    return sh
b0,S=look(sh,70); print('PEEK',a[0][-22:],f'{b0:.2f}%',flush=True)
if 'saved' in a:
    C={}
    for f,p in S.items(): C.setdefault(body[f],[]).extend(p)
    for q,p in sorted(C.items(),key=lambda q:-len(q[1]))[:9]: t=sh[body==q].reshape(-1,3); p=np.array(p); print('   body',t.min(0).round(1).tolist(),t.max(0).round(1).tolist(),'seen',len(p),'at',p.min(0).round(0).tolist(),p.max(0).round(0).tolist())
S0=sh.copy()
def same(q,t):
    """a body may shrink a little, it may not lose its shape or wander off"""
    o,t=S0[body==q].reshape(-1,3),t[body==q].reshape(-1,3); lim=np.maximum((o.max(0)-o.min(0))*.2,5.6); return bool((t.max(0)-t.min(0)>=(o.max(0)-o.min(0))*.1).all() and (abs(o.min(0)-t.min(0))<=lim).all() and (abs(o.max(0)-t.max(0))<=lim).all())
def count(S): return {k:sum(len(v) for f,v in S.items() if body[f]==k) for k in set(body)}
if 'fix' in a:
    keep={k:(c,sh[body==k]) for k,c in count(S).items()}          # the best shape of every body so far
    for k in range(1 if 'one' in a else 5):
        sh=push(sh,S); b,S=look(sh,70); print('  push',k+1,f'{b:.2f}%',flush=True); 
        for q,c in count(S).items():
            if c<keep[q][0] and same(q,sh): keep[q]=(c,sh[body==q])
        if 'one' in a: [print('   box',S0[body==q].reshape(-1,3).min(0).round(1).tolist(),S0[body==q].reshape(-1,3).max(0).round(1).tolist(),'->',sh[body==q].reshape(-1,3).min(0).round(1).tolist(),sh[body==q].reshape(-1,3).max(0).round(1).tolist()) for q,c in keep.items() if c[0]>100]
        if b<.15: break
    for q,(c,t) in keep.items(): sh[body==q]=t
    b,S=look(sh,70)
    for q,c in sorted(count(S).items(),key=lambda q:-q[1])[:8]:
        if c>20: t=sh[body==q].reshape(-1,3); print('   still',c,t.min(0).round(1).tolist(),t.max(0).round(1).tolist(),'was',F['shadow'].reshape(-1,3,3)[body==q].reshape(-1,3).min(0).round(1).tolist(),F['shadow'].reshape(-1,3,3)[body==q].reshape(-1,3).max(0).round(1).tolist(),{tuple(unit(nor(sh[f:f+1]))[0].round(1).tolist()):len(v) for f,v in S.items() if body[f]==q and len(v)>5})
    np.save(a[0][:-4]+'_shadow.npy',sh.reshape(F['shadow'].shape).astype(F['shadow'].dtype)); print('SAVED',f'{b0:.2f}% -> {b:.2f}%')
