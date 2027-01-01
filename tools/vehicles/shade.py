"""shade.py [model]...: does the game's shadow outline of every part close? An open one throws a long stripe. Same steps as W3DVolumetricShadow"""
import sys, glob, os, numpy as np, model as M, collections
from concurrent.futures import ProcessPoolExecutor
rng=np.random.default_rng(1); LIGHT=[np.array([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)]) for a in np.radians(range(0,360,30)) for e in np.radians((35,55))]
def leaks(x):
    """how many of the light directions leave an open outline"""
    V=x.v.astype('f4'); _,w=np.unique(V,axis=0,return_inverse=True); w=w.reshape(-1); t=w[x.t]; A=V[x.t[:,0]].astype(float); N=np.cross(V[x.t[:,1]]-A,V[x.t[:,2]]-A); N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12); E=collections.defaultdict(list)
    for i,q in enumerate(t):
        for a,b in ((0,1),(1,2),(2,0)): E[(min(q[a],q[b]),max(q[a],q[b]))].append((i,q[a],q[b]))
    nb=[{} for _ in t]; S=[set(q) for q in t]
    for L in E.values():
        for i,a,b in L:
            for j,c,d in L:
                if i!=j and a==d and b==c and len(S[i]&S[j])==2 and abs(N[i]@N[j]+1)>.01: nb[i].setdefault(j,(a,b))
    nb=[dict(sorted(q.items())[:3]) for q in nb]; bad=0
    for l in LIGHT:
        vis=N@l>1e-6; net=collections.Counter(); out=collections.Counter(); done=set()
        for i in np.nonzero(vis)[0]:
            q=t[i]
            for a,b in ((q[0],q[1]),(q[1],q[2]),(q[2],q[0])): net[(a,b)]+=1; net[(b,a)]-=1
        for i in range(len(t)):
            for j,(a,b) in nb[i].items():
                if j in done: continue
                if vis[i] and not vis[j]: out[(a,b)]+=1; out[(b,a)]-=1
                elif vis[j] and not vis[i]: out[(b,a)]+=1; out[(a,b)]-=1
            if vis[i] and len(nb[i])<3:
                have={tuple(sorted(e)) for e in nb[i].values()}; q=t[i]
                for a,b in ((q[0],q[1]),(q[1],q[2]),(q[2],q[0])):
                    if (min(a,b),max(a,b)) not in have: out[(a,b)]+=1; out[(b,a)]-=1
            done.add(i)
        bad+=any(net[k]!=out[k] for k in set(net)|set(out))
    return bad
def one(n):
    a=M.Model(n); b=M.Model(n,open(f'work/{n}.w3d','rb').read()); return n,[(x.name,p,q) for x,y in zip(a.mesh,b.mesh) for p,q in [(leaks(x),leaks(y))] if q>p]
if __name__=='__main__':
    N=sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob('work/*.w3d'))]
    with ProcessPoolExecutor(6) as p: R=[(n,r) for n,r in p.map(one,N) if r]
    for n,r in R: print(n,r)
    print(len(N),'checked,',len(R),'with worse shadows')
