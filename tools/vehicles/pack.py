"""pack.py <base.big> <out.big>: the base archive plus all rebuilt vehicles. Checks every model first."""
import glob, os, struct, sys, numpy as np, model as M
def read(p):
    f=open(p,'rb').read(); n,=struct.unpack_from('>I',f,8); o=16; r={}
    for _ in range(n): a,s=struct.unpack_from('>II',f,o); e=f.index(b'\0',o+8); r[f[o+8:e].decode('latin1')]=f[a:a+s]; o=e+1
    return r
def write(path,files):
    head=16+sum(9+len(k) for k in files); off=head; idx=[]
    for k,v in files.items(): idx.append(struct.pack('>II',off,len(v))+k.encode()+b'\0'); off+=len(v)
    open(path,'wb').write(b'BIGF'+struct.pack('<I',off)+struct.pack('>II',len(files),head)+b''.join(idx)+b''.join(files.values()))
def check(f):
    """same skeleton, same part names, same size as the original model; sane numbers; its textures exist"""
    n=os.path.basename(f)[:-4]; a=M.Model(n); raw=open(f,'rb').read(); b=M.Model(n,raw); e=[]
    if [q[0] for q in a.bones]!=[q[0] for q in b.bones]: e.append('bones')
    if [(x.name,x.bone,x.attr) for x in a.mesh]!=[(x.name,x.bone,x.attr) for x in b.mesh]: e.append('parts')
    for x,y in zip(a.mesh,b.mesh):
        if not np.isfinite(y.v).all() or not np.isfinite(y.n).all() or y.t.max(initial=0)>=len(y.v): e.append(x.name+' numbers')
        d=max(np.abs(x.v.min(0)-y.v.min(0)).max(),np.abs(x.v.max(0)-y.v.max(0)).max()); s=np.ptp(x.v,0).max()
        if d>.07*max(s,1): e.append(f'{x.name} size {d:.2f}/{s:.1f}')
        for t in y.tex:
            if t.startswith('zhv_') and not os.path.exists('work/'+t[:-4]+'.dds'): e.append('no '+t)
    return e,sum(len(M.Mesh(x.raw).t) for x in a.mesh),sum(len(x.t) for x in b.mesh),sum(x.passes for x in b.mesh)
if __name__=='__main__':
    F=read(sys.argv[1]) if sys.argv[1]!='-' else {}; T=[0,0]; n=0
    for f in sorted(glob.glob('work/*.w3d')):
        e,a,b,_=check(f); T[0]+=a; T[1]+=b; n+=1
        if e: print(os.path.basename(f),e)
        if e and any('size' not in q for q in e): continue
        F['Art\\W3D\\'+os.path.basename(f)]=open(f,'rb').read()
    for f in glob.glob('work/zhv_*.dds'): F['Art\\Textures\\'+os.path.basename(f)]=open(f,'rb').read()
    write(sys.argv[2],F); print(n,'models, triangles',*T,'size',os.path.getsize(sys.argv[2])//1024,'KB')
