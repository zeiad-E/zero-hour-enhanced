"""gla_shadow.py <gb|bar|arm|sup>_<ok|hurt|dead>...: shadow bodies that do not show through the drawn walls -> ../perf/work/gla/<name>_shadow.npy (read by the gla_export*.py)
Bodies that stood in open gates or filled lattice work get a new shape here; the others are drawn in, a little at a time, until the walls cover them (measured with peek.py)
blender -b --factory-startup -t 1 --python gla_shadow.py -- arm_ok"""
import sys, os, math, numpy as np; PI=math.pi; HERE=os.path.dirname(os.path.abspath(__file__)); W=HERE+'/../perf/work/gla/'; names_=sys.argv[sys.argv.index('--')+1:]; names=[n for n in names_ if n!='-v']; G=1.0
def closed(F):
    T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)],float); return T if np.einsum('ij,ij->i',T[:,0],np.cross(T[:,1],T[:,2])).sum()>0 else T[:,::-1]
def prism(*R): n=len(R[0]); return closed([R[0][::-1],R[-1]]+[[a[i],a[(i+1)%n],b[(i+1)%n],b[i]] for a,b in zip(R,R[1:]) for i in range(n)])
def box(x0,x1,y0,y1,z0,z1): r=lambda z:[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; return prism(r(z0),r(z1))
def oc(x,y,r,n,z): return [(x+r*math.cos(2*PI*i/n+PI/n),y+r*math.sin(2*PI*i/n+PI/n),z) for i in range(n)]
def arc(cx,R,zs,k,e,y,base): return [(cx-R-e,y,base)]*(base<zs)+[(cx-(R+e)*math.cos(PI*i/6),y,zs+(R+e)*k*math.sin(PI*i/6)) for i in range(7)]+[(cx+R+e,y,base)]*(base<zs)
def shell(cx,R,zs,k,y0,y1):
    """the vault as a thin arch between its outer and its inner side"""
    A,B,C,D=arc(cx,R,zs,k,-.45,y0,G),arc(cx,R,zs,k,-1.2,y0,G),arc(cx,R,zs,k,-.45,y1,G),arc(cx,R,zs,k,-1.2,y1,G); F=[]
    for i in range(len(A)-1): j=i+1; F+=[[A[i],A[j],C[j],C[i]],[B[j],B[i],D[i],D[j]],[A[j],A[i],B[i],B[j]],[C[i],C[j],D[j],D[i]]]
    return closed(F+[[A[0],C[0],D[0],B[0]],[C[-1],A[-1],B[-1],D[-1]]])
def full(cx,R,zs,k,y0,y1,base=G): return prism(arc(cx,R,zs,k,-.45,y0,base),arc(cx,R,zs,k,-.45,y1,base))
def rod(a,b,w):
    a,b=np.array(a,float),np.array(b,float); u=np.array([1,0,0]) if abs(b-a)[0]<1 else np.array([0,1,0]); v=np.cross(b-a,u); v=v/np.linalg.norm(v); q=[u*s*w+v*t*w for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]; return prism([a+p for p in q],[b+p for p in q])
def plain(t):
    """walls with a rim round a sunken roof -> the same walls up to the roof only (the rim is thinner than what the light model leaves room for)"""
    q=np.unique(t.reshape(-1,3).round(3),axis=0); z=np.unique(q[:,2].round(1)); n={28:4,60:8 if b_=='gb' else None}.get(len(t))
    if n is None or len(q)!=4*n: return None
    c=(q.min(0)+q.max(0))[:2]/2; an=lambda p:p[np.argsort(np.arctan2(p[:,1]-c[1],p[:,0]-c[0]))]; A=an(q[abs(q[:,2]-q[:,2].min())<.05]); r=q[q[:,2]>A[0,2]+1]; d=np.linalg.norm(r[:,:2]-c,axis=1); low=r[np.argsort(d)[:n],2].min(); B=an(r[np.argsort(-d)[:n]])
    if len(A)!=n: return None
    f=(low-.1-A[0,2])/(B[:,2]-A[0,2]); m=(A+(B-A)*f[:,None]); m[:,2]=low-.1; g=lambda R,e:[tuple(p-np.r_[(p[:2]-c)/np.linalg.norm(p[:2]-c)*e,0]) for p in R]; return prism(g(A,.3),g(m,.3))
def sides(b_,D):
    """walls that are seen but have no face in the light model; they borrow the picture of a wall like them: [(corners, part, direction it looks)]"""
    return {'arm':[([(x,a,G),(x,b,G),(x,b,17.5),(x,a,17.5)],'eng',d) for x,d in ((-37.3,(-1,0)),(7.3,(1,0))) for a,b in ((-13.6,18),(18,49.8))],'gb':[([(-11.5,-15.15,20),(11.5,-15.15,20),(11.5,-15.15,35.1),(-11.5,-15.15,35.1)],'tfl',(0,1))],'bar':[],'sup':[]}[b_]
def addsides(b_,path):
    """put them into the baked file as one more part, 'side'"""
    import zipfile,io
    D=np.load(path)
    if 'side_v' in D.files or not (L:=sides(b_,D)): return
    V,N,U,T=[],[],[],[]
    for P,g,d in L:
        v,uv=D[g+'_v'],D[g+'_uv']; n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); a=np.linalg.norm(n,axis=1); I=np.where((n[:,:2]@np.array(d))/a>.98)[0]; I=I[np.argsort(-a[I])[:2]]; q=v[I].reshape(-1,3); w=uv[I].reshape(-1,2).astype(float); ax=1 if d[0] else 0
        M=np.linalg.lstsq(np.c_[q[:,ax],q[:,2],np.ones(6)],w,rcond=None)[0]; P=np.array(P,float); lo,hi=q.min(0),q.max(0); t_=q[q[:,2]>hi[2]-1]; lo[ax],hi[ax]=max(lo[ax],t_[:,ax].min()),min(hi[ax],t_[:,ax].max()); fit=lambda x,a0,a1,b0,b1:b0+.3+(x-a0)/(a1-a0)*(b1-b0-.6); p0,p1=P.min(0),P.max(0); z=np.clip(P[:,2]-p0[2]+(hi[2]-3-(p1[2]-p0[2]) if b_=='gb' else lo[2]),lo[2]+.3,hi[2]-.3); uvq=np.c_[fit(P[:,ax],p0[ax],p1[ax],lo[ax],hi[ax]),z,np.ones(4)]@M
        for t in ((0,1,2),(0,2,3)):
            t=list(t); f=np.cross(P[t][1]-P[t][0],P[t][2]-P[t][0]); t=t if f[:2]@np.array(d)>0 else t[::-1]; V.append(P[t]); N.append(np.tile((*d,0),(3,1))); U.append(uvq[t]); T.append(D[g+'_tag'][I[0]])
    add=lambda v,uv,g: (V.append(np.array(v,float)),U.append(np.array(uv)),N.append(np.tile((lambda f:f/np.linalg.norm(f))(np.cross(v[1]-v[0],v[2]-v[0])),(3,1))),T.append(D[g+'_tag'][0]))
    for g in ('v2','v3') if b_=='arm' else ():                                   # wedges open above the workshop doors: the wall above, turned over its lower edge
        for i in [i for i,t in enumerate(D[g+'_v']) if (abs(t[:,1]-11.9)<.05).all() and 14<t[:,2].max()<20]:
            t,uv=D[g+'_v'][i].astype(float),D[g+'_uv'][i]; a,b,c=np.argsort(t[:,2]); new=t[b]+(.9*np.sign(t[b,0]-t[a,0]),0,t[a,2]-t[b,2]); o=(a,b,c) if np.cross(t[b]-t[a],new-t[a])[1]<0 else (b,a,c); q=t.copy(); q[c]=new; add([q[j] for j in o],[uv[j] for j in o],g)
    for t,uv in zip(D['furn_v'].astype(float),D['furn_uv']) if b_=='arm' else ():  # the chimney of the furnace stands on its plate
        low=abs(t[:,2]-43.9)<.06
        if low.sum() and t[:,2].max()>51 and np.hypot(t[:,0]-33,t[:,1]+7).max()<4.9:
            f=(51.8-t[:,2])/7.9; q=t.copy(); q[:,2]=42+1.95*(1-f); r=np.hypot(q[:,0]-33,q[:,1]+7); q[:,:2]=(33,-7)+(q[:,:2]-(33,-7))*(4.55/r)[:,None]; add(q,uv,'furn')
    D.close(); z=zipfile.ZipFile(path,'a')
    for k,x in (('v',np.array(V)),('n',np.array(N,'f4')),('uv',np.array(U,'f4')),('tag',np.array(T))): f=io.BytesIO(); np.save(f,x); z.writestr(f'side_{k}.npy',f.getvalue())
    z.close(); print('   walls added',len(V),flush=True)
def arm(st):
    """the box that the old body fills -> new bodies"""
    dead=st=='dead'; v1=(-15,22,17,.92); v2=(24.5,14.5,13,.9); v3=(55.5,13.5,13,.9); low=lambda v,y0,y1:[box(v[0]+s*(v[1]-.72)-.4,v[0]+s*(v[1]-.72)+.4,y0-.1,y1+.1,G+.05,v[2]) for s in (1,-1)]; hall=lambda v:[box(v[0]-v[1]+.5,v[0]+v[1]-.5,17.2,48.6,G,v[2]+.2),full(*v,12.5,48.6,v[2])]
    h0,h1=np.array((66,-9,4.)),np.array((40,-8,44.)); R=lambda a,b,c,d,z:[(a,c,z),(b,c,z),(b,d,z),(a,d,z)]
    N={(-36.6,-13.7,1.0):[shell(*v1,-13.4,2),*low(v1,2,36),shell(*v1,36,48.6),full(*v1,48.0,48.65)] if dead else [shell(*v1,-13.4,48.6),full(*v1,48.0,48.65)],
       (10.4,8.3,1.0):hall(v2),(42.4,8.3,1.0):[shell(*v3,8.4,17.2),*low(v3,17.2,40.5),shell(*v3,40.5,48.6),full(*v3,48.0,48.65)] if dead else hall(v3),
       (24.4,-15.6,1.0):[prism(R(24.8,41.2,-15.2,1.2,G),R(28.2,37.8,-11.8,-2.2,40.5))],(29.3,-10.7,41.5):[prism(oc(33,-7,3.9,8,42.3),oc(33,-7,3.5,8,50.8))],(47.6,-31.4,1.0):[prism(*[oc(54,-25,r,8,z) for z,r in ((1,6.9),(8.5,6.9),(13.9,5.6),(19.1,4.2),(24.2,2.9),(31.5,2.4))])],
       (38.6,-11.3,4.0):[rod(h0+(-.13,s*2,-.08),h1+(-.13,s*2,-.08),.08) for s in (1,-1)],(-33.4,-27.8,31.0):[box(-33.2,3.2,-27.4,-24.6,33.95,34.3)],(63.9,41.9,1.0):[box(65.6,66.4,43.6,44.4,G,65.6),prism(oc(66,44,1.2,6,65.8),oc(66,44,1.4,6,71.5))],
       (-68.0,0.3,13.7):[prism([(-67.9,.3,14.02),(-45.1,.3,14.02),(-45.1,19.7,16.98),(-67.9,19.7,16.98)],[(-67.9,.3,14.16),(-45.1,.3,14.16),(-45.1,19.7,17.25),(-67.9,19.7,17.25)])]}
    if dead: N[(-59.0,34.0,21.0)]=[prism(oc(-55,38,4,8,21),oc(-55,38,2.6,8,36))]
    for x in (2,-32): N[(x-.6,-35.4,1.0)]=[rod((x,-26+s*9,G),(x,-26+s*2.1,29.8),.38) for s in (1,-1)]
    return N
TOP=lambda *R:[prism(*[oc(-21.5,30,r,8,z) for z,r in ((55,19.8),(78.3,18.2),(78.4,16.1),*R)])]
def gb(st): return {(-39.9,11.6,55.0):TOP((88.3,15.6)) if st=='dead' else TOP((90.1,15.3),(101.1,14.2),(110.9,6)),(-16.4,-26.0,1.0):[box(-16.2,16.2,-20.5,-15.4,G,35.2),box(-11,11,-24.5,-20.5,23.6,35.2),*[box(s*12-4,s*12+4,-24.6,-20.5,G,35.2) for s in (1,-1)]]}
def bar(st): return {**({(-11.7,21.8,18.0):[prism(oc(-2.5,31,8.9,8,18.3),oc(-2.5,31,8.9,8,25))]} if st=='dead' else {}),(-12.7,10.2,1.0):[box(-12.4,7.4,13.8,16.6,G,21.7),box(-12.2,7.2,11.2,13.9,15.1,21.6)]}
def sup(st):
    """the two thin legs of the crane -> one mast body up into the boom, and a core in each lookout from the tower up into its roof: without them boom and roofs threw shadows of their own, apart from the building"""
    dead=st=='dead'; return {(round(26.6+.1*dead,1),-14.0,1.7):[box(25.2,26.2,-12.95,-11.95,1.5,14.5 if dead else 27.2)],(24.2,-11.5 if dead else -11.6,1.7):[box(x-2.2,x+2.2,26.45,30.85,22.4,31.7) for x in ((-29.05,) if dead else (-29.05,29.05))]}
for name in names:
    b_,st=name.split('_'); addsides(b_,f'{W}{name}.npz'); sys.argv=['','--',f'{W}{name}.npz']; E={'__name__':'peek','__file__':HERE+'/peek.py'}; src=open(HERE+'/peek.py',encoding='utf8').read(); exec(src[:src.index('b0,S=look')],E); look,sh,body=E['look'],E['sh'],E['body']
    B=[sh[body==q] for q in dict.fromkeys(body)]; key=lambda t:tuple(t.reshape(-1,3).min(0).round(1).tolist()); N={'arm':arm,'gb':gb,'bar':bar,'sup':sup}[b_](st); K=[key(t) for t in B]; miss=[k for k in N if k not in K]; out=[]; free=[]
    for k,t in zip(K,B): new=N.get(k) or [p for p in (plain(t),) if p is not None]; out+=new or [t]; free+=[k not in N]*len(new or [t])
    seen=lambda O:(lambda r:(r[0],[sum(len(r[1].get(f,())) for f in range(a,a+len(t))) for a,t in zip(np.cumsum([0]+[len(t) for t in O]),O)]))(look(np.concatenate(O),70))
    p0=look(sh,70)[0]; p,c=seen(out); p1=p; best=list(zip(c,out))
    for step in range(1,9):                                                        # .15 further in from all sides and from above, as long as it helps
        if all(x<6 or not f for (x,_),f in zip(best,free)): break
        try_=[]
        for (x,t),f in zip(best,free):
            if x>=6 and f: q=t.reshape(-1,3); lo,hi=q.min(0),q.max(0); m=(lo+hi)/2; s=1-.3/np.maximum(hi-lo,2); q=np.stack([m[0]+(q[:,0]-m[0])*s[0],m[1]+(q[:,1]-m[1])*s[1],lo[2]+(q[:,2]-lo[2])*(1-.15/max(hi[2]-lo[2],1))],1); t=q.reshape(-1,3,3)
            try_.append(t)
        p,c=seen(try_); best=[(x2,t2) if x2<=x else (x,t2) for (x,t),x2,t2 in zip(best,c,try_)]
    O=[t for _,t in best]; p,c=seen(O); np.save(f'{W}{name}_shadow.npy',np.concatenate(O).astype('f8')); print(f'SHADOW {name} {p0:.2f}% -> new shapes {p1:.2f}% -> {p:.2f}%  triangles {len(sh)} -> {sum(map(len,O))}  not found {miss}',flush=True)
    S=look(np.concatenate(O),70)[1]; A=np.cumsum([0]+[len(t) for t in O]); L=sorted(range(len(O)),key=lambda j:-c[j])[:8 if '-v' in names_ else 0]
    for j in L:
        t=O[j]; print('   ',c[j],t.reshape(-1,3).min(0).round(1).tolist(),t.reshape(-1,3).max(0).round(1).tolist())
        for f in range(A[j],A[j+1]):
            if len(S.get(f,()))>4: q=t[f-A[j]]; n=np.cross(q[1]-q[0],q[2]-q[0]); p=np.array(S[f]); print('        side',(n/np.linalg.norm(n)).round(1).tolist(),len(p),'at',p.min(0).round(1).tolist(),p.max(0).round(1).tolist(),flush=True)
