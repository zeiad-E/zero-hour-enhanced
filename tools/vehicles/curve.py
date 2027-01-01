"""Makes round shapes rounder: an edge between two different vertex normals gets a middle point on the curve. Flat parts stay as they are."""
import numpy as np
def away(p,a,b,c):
    """smallest distance from points p to the triangle a b c"""
    def seg(a,b): d=b-a; k=np.clip((p-a)@d/max(d@d,1e-9),0,1); return np.linalg.norm(p-a-k[:,None]*d,axis=1)
    r=np.minimum(np.minimum(seg(a,b),seg(b,c)),seg(c,a)); q=np.cross(b-a,c-a); l=np.linalg.norm(q)
    if l>1e-9:
        q=q/l; inside=np.all([np.einsum('ij,j->i',np.cross(f-e,p-e),q)>=0 for e,f in ((a,b),(b,c),(c,a))],axis=0); r=np.where(inside,np.abs((p-a)@q),r)
    return r.min()
def rounder(v,n,t,surf,uv,lo=12,hi=62,on=None):
    """on: points of thin parts that lie on this one; it must not grow over them"""
    ln=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6); n=n/ln; _,w=np.unique(np.round(v,3),axis=0,return_inverse=True); w=w.reshape(-1); P={}   # welded edge -> largest bend
    for tri in t:
        for a,b in ((tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])):
            k=(min(w[a],w[b]),max(w[a],w[b]))
            if k[0]==k[1]: continue
            e=v[b]-v[a]; l=np.linalg.norm(e); c=np.degrees(np.arccos(np.clip(n[a]@n[b],-1,1))); m=(v[a]+v[b])/2
            d=(np.dot(e,n[a])*-n[a]+np.dot(e,n[b])*n[b])/8 if lo<c<hi else np.zeros(3)
            # the curve must bend outwards, as a round part does, and only a little
            if np.dot(d,n[a]+n[b])<0 or np.linalg.norm(d)>.2*l: d=np.zeros(3)
            if k not in P or np.linalg.norm(d)>np.linalg.norm(P[k]-m): P[k]=m+d
    if on is not None and len(on):
        for tri in t:
            E=[(min(w[a],w[b]),max(w[a],w[b]),(v[a]+v[b])/2) for a,b in ((tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0]))]; d=max((np.linalg.norm(P[(i,j)]-m) for i,j,m in E if (i,j) in P),default=0)
            if d>0 and away(on,*v[tri])<2*d+.1:
                for i,j,m in E:
                    if (i,j) in P: P[(i,j)]=m
    use={k for k,p in P.items() if 1e-4<np.linalg.norm(p-(v[w==k[0]][0]+v[w==k[1]][0])/2)}
    if not use: return v,n*ln,t,surf,uv
    V,N,UV,T,S=list(v),list(n),list(uv),[],[]; mid={}
    def point(a,b):
        k=(min(w[a],w[b]),max(w[a],w[b]))
        if k not in use: return None
        q=(min(a,b),max(a,b))
        if q not in mid: mid[q]=len(V); V.append(P[k]); x=n[a]+n[b]; N.append(x/max(np.linalg.norm(x),1e-6)); UV.append((uv[a]+uv[b])/2)
        return mid[q]
    for tri,s in zip(t,surf):
        a,b,c=(int(x) for x in tri); ab,bc,ca=point(a,b),point(b,c),point(c,a); k=sum(x is not None for x in (ab,bc,ca))
        if k==0: r=[(a,b,c)]
        elif k==3: r=[(a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)]
        else:
            while not (ab is not None and (k==1 or bc is not None)): a,b,c,ab,bc,ca=b,c,a,bc,ca,ab
            r=[(a,ab,c),(ab,b,c)] if k==1 else [(ab,b,bc),(a,ab,bc),(a,bc,c)]
        T+=r; S+=[s]*len(r)
    return np.array(V),np.array(N),np.array(T),np.array(S,dtype=surf.dtype),np.array(UV)
