"""A W3D model as plain arrays, and back. Everything that is not touched keeps its original bytes."""
import io, re, struct, numpy as np, w3d
from PIL import Image
def put(i,x,sub=False): return struct.pack('<II',i,len(x)|(0x80000000 if sub else 0))+x
def name(x): return x.split(b'\0')[0].decode('latin1').strip()
SOLID=bytes.fromhex('03010000000100010100000000000000')
def once(s):
    """aircraft are drawn twice: first a mirrored sky, then their skin over it. This leaves the skin only, drawn once"""
    P=[w3d.chunks(x) for i,_,x in s.parts if i==0x38]; T=[x for i,_,x in s.parts if i==0x30]
    if len(P)!=2 or not T: return False
    T=w3d.chunks(T[0]); V=w3d.chunks(next(x for i,_,x in s.parts if i==0x2a)); q={i:x for i,_,x in P[1]}
    if len(T)!=2 or b'LAKEDUSK' not in T[0][2].upper() or len(q.get(0x39,b''))!=4 or 0x48 not in q: return False
    k,=struct.unpack('<I',q[0x39]); new={0x28:struct.pack('<4I',1,1,1,1),0x29:SOLID,0x2a:put(0x2b,V[k][2],True),0x30:put(0x31,T[1][2],True)}; out=[]; n=0
    for i,sub,x in s.parts:
        n+=i==0x38
        if i==0x38 and n==1: continue
        out.append((i,sub,put(0x39,bytes(4))+put(0x3a,bytes(4))+put(0x48,q[0x48],True) if i==0x38 else new.get(i,x)))
    s.parts=out; return True
class Mesh:
    def __init__(s,raw):
        s.raw=raw; s.parts=w3d.chunks(raw); s.mirror=once(s); d={}
        for i,_,x in s.parts: d.setdefault(i,x)
        s.d=d; h=d[0x1f]; s.attr,=struct.unpack_from('<I',h,4); s.name=h[8:24].split(b'\0')[0].decode('latin1'); s.cont=h[24:40].split(b'\0')[0].decode('latin1')
        f=lambda k,n: np.frombuffer(d[k],'<f4').reshape(-1,n).copy()
        s.v=f(2,3); s.n=f(3,3); t=np.frombuffer(d[0x20],'<u4').reshape(-1,8); s.t=t[:,:3].astype(int); s.surf=t[:,3].copy()
        s.tex=[name(x) for k,_,t in w3d.chunks(d.get(0x30,b'')) for q,_,x in w3d.chunks(t) if q==0x32]
        P=[w3d.chunks(x) for i,_,x in s.parts if i==0x38]; s.passes=len(P); s.uv=None; s.plain=False
        if len(P)==1 and len(s.tex)==1 and 0x0e not in d:       # one pass, one texture, no skin: the kind that can be rebuilt
            p={i:x for i,_,x in P[0]}; st=[w3d.chunks(x) for i,_,x in P[0] if i==0x48]
            if len(st)==1 and {i for i in p}<={0x39,0x3a,0x48}:
                q={i:x for i,_,x in st[0]}
                if 0x4a in q and len(q[0x4a])==8*len(s.v) and len(p[0x39])==4 and len(p[0x3a])==4: s.uv=np.frombuffer(q[0x4a],'<f4').reshape(-1,2).copy(); s.plain=set(q)<={0x49,0x4a}
        s.shader=d.get(0x29,b''); s.look=(s.shader,d.get(0x2a,b''),s.attr)
    opaque=property(lambda s: len(s.shader)==16 and s.shader[3]==0 and s.shader[7]==1 and s.shader[12]==0)   # no blending, no alpha test
def build(m,v,n,t,surf,uv,tex=None,shine=None):
    """the same mesh with other geometry"""
    v=np.asarray(v,'<f4'); n=np.asarray(n,'<f4'); uv=np.asarray(uv,'<f4'); t=np.asarray(t,'<u4'); h=bytearray(m.d[0x1f]); lo,hi=v.min(0),v.max(0); c=(lo+hi)/2
    struct.pack_into('<II',h,40,len(t),len(v)); struct.pack_into('<10f',h,76,*lo,*hi,*c,float(np.linalg.norm(v-c,axis=1).max()))
    a,b,c3=v[t[:,0]],v[t[:,1]],v[t[:,2]]; N=np.cross(b-a,c3-a); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); T=np.zeros(len(t),dtype=[('i','<u4',3),('s','<u4'),('n','<f4',3),('d','<f4')]); T['i']=t; T['s']=surf; T['n']=N; T['d']=(N*a).sum(1)
    st=put(0x49,struct.pack('<I',0))+put(0x4a,uv.tobytes()); new={0x1f:bytes(h),2:v.tobytes(),3:n.tobytes(),0x20:T.tobytes(),0x22:np.arange(len(v),dtype='<u4').tobytes(),0x38:put(0x39,bytes(4))+put(0x3a,bytes(4))+put(0x48,st,True)}
    if tex:
        old=w3d.chunks(w3d.chunks(m.d[0x30])[0][2]); T=lambda f: put(0x31,b''.join(put(i,f.encode()+b'\0' if i==0x32 else x,s) for i,s,x in old),True); new[0x30]=T(tex)
        if shine:                                        # a second texture that the surroundings are seen in: twice its colour times the first one
            new[0x30]+=T(shine); new[0x28]=struct.pack('<4I',1,1,1,2); q=bytearray(m.d[0x29]); q[9]=11; new[0x29]=bytes(q)
            new[0x38]+=put(0x48,put(0x49,struct.pack('<I',1)),True); L=[(i,bytearray(x)) for i,_,x in w3d.chunks(w3d.chunks(m.d[0x2a])[0][2])]
            for i,x in L:
                if i==0x2d: struct.pack_into('<I',x,0,struct.unpack_from('<I',x)[0]&~0xFF00|0x0D00)
            new[0x2a]=put(0x2b,b''.join(put(i,bytes(x)) for i,x in L),True)
    return b''.join(put(i,new.get(i,x),s) for i,s,x in m.parts if i!=0x90)          # the box tree is made again by the game
class Model:
    def __init__(s,file,raw=None):
        s.file=file.lower(); s.top=w3d.chunks(raw or w3d.data(f'art\\w3d\\{file}.w3d')); s.mesh=[Mesh(x) for i,_,x in s.top if i==0]
        H=[x for i,_,x in s.top if i==0x100]; s.bones=[('ROOT',-1,np.eye(4))]; s.on={}
        if H:
            p={i:x for i,_,x in w3d.chunks(H[0])}[0x102]; s.bones=[]
            for k in range(len(p)//60):
                nm=name(p[60*k:60*k+16]); par,=struct.unpack_from('<i',p,60*k+16); T=struct.unpack_from('<3f',p,60*k+20); x,y,z,w=struct.unpack_from('<4f',p,60*k+44); M=np.eye(4)
                M[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; M[:3,3]=T; s.bones.append((nm,par,(s.bones[par][2] if par>=0 else np.eye(4))@M))
        s.skeleton=name(next((x for i,_,x in w3d.chunks(H[0]) if i==0x101))[4:20]) if H else ''
        for i,_,x in s.top:
            if i==0x700:
                for j,_,y in w3d.chunks(x):
                    if j==0x702:
                        for k,_,z in w3d.chunks(y):
                            if k==0x704: s.on[name(z[4:]).split('.')[-1].upper()]=struct.unpack_from('<I',z)[0]
        for m in s.mesh: m.bone=s.on.get(m.name.strip().upper(),0); m.world=s.bones[m.bone][2] if m.bone<len(s.bones) else np.eye(4)
    def save(s,new,gone):
        """new: {mesh name: bytes}, gone: names of meshes that are part of another one now"""
        out=b''
        for i,sub,x in s.top:
            if i==0:
                m=next(m for m in s.mesh if m.raw is x or m.raw==x)
                if m.name in gone: continue
                x=new.get(m.name,x)
            if i==0x700: 
                y=b''
                for j,sj,c in w3d.chunks(x):
                    if j==0x702:
                        L=[(k,z) for k,_,z in w3d.chunks(c) if not (k==0x704 and name(z[4:]).split('.')[-1].upper() in {g.strip().upper() for g in gone})]; n=sum(k==0x704 for k,_ in L)
                        c=b''.join(put(k,struct.pack('<I',n)+z[4:] if k==0x703 else z) for k,z in L)
                    y+=put(j,c,sj)
                x=y
            out+=put(i,x,sub)
        return out
def texture(n):
    for e in ('dds','tga'):
        f='art\\textures\\'+n.lower().rsplit('.',1)[0]+'.'+e
        if f in w3d.I: return Image.open(io.BytesIO(w3d.data(f))).convert('RGBA')
def hidden_names():
    """mesh names that game data turns on and off on their own"""
    r=set()
    for f in w3d.I:
        if f.startswith('data\\ini\\') and f.endswith('.ini'):
            for l in re.findall(r'(?im)^\s*(?:Show|Hide)SubObject\w*\s*=?\s*([^;\r\n]*)',w3d.data(f).decode('latin1')): r|={q.upper() for q in l.split()}
    return r
