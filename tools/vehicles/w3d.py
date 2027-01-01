"""Reads W3D models from the game archives (read-only)."""
import glob, os, struct
ROOT=r'D:\Game\Command and Conquer - Generals'; BIGS=sorted(glob.glob(ROOT+r'\Command and Conquer Generals Zero Hour\*.big'))+sorted(glob.glob(ROOT+r'\Command and Conquer Generals\*.big'))
def index():
    d={}
    for p in BIGS:
        f=open(p,'rb'); f.seek(8); n,h=struct.unpack('>II',f.read(8)); b=f.read(h+64) if h<5_000_000 else f.read(5_000_000); o=0
        for _ in range(n):
            a,s=struct.unpack_from('>II',b,o); e=b.index(b'\0',o+8); d.setdefault(b[o+8:e].decode('latin1').lower(),(p,a,s)); o=e+1
    return d
I=index()
def data(name):
    p,a,s=I[name.lower()]; f=open(p,'rb'); f.seek(a); return f.read(s)
def chunks(b,o=0,end=None):
    end=len(b) if end is None else end; out=[]
    while o+8<=end: i,s=struct.unpack_from('<II',b,o); sub=s>>31; s&=0x7fffffff; out.append((i,sub,b[o+8:o+8+s])); o+=8+s
    return out
def meshes(b):
    """name, flags, vertices, triangles, number of material passes, textures"""
    r=[]
    for i,sub,c in chunks(b):
        if i!=0: continue
        m={'tex':[],'passes':0}
        for j,s2,d in chunks(c):
            if j==0x1f: v,at=struct.unpack_from('<II',d); m.update(attr=at,name=d[8:24].split(b'\0')[0].decode('latin1'),cont=d[24:40].split(b'\0')[0].decode('latin1'),tris=struct.unpack_from('<I',d,40)[0],verts=struct.unpack_from('<I',d,44)[0])
            if j==0x38: m['passes']+=1
            if j==0x30: m['tex']+=[x.split(b'\0')[0].decode('latin1') for k,_,t in chunks(d) for q,_,x in chunks(t) if q==0x32]
        r.append(m)
    return r
