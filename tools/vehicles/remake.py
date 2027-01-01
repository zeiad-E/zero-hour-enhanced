"""remake.py <model>...: writes work/<model>.w3d and work/zhv_<model>.dds. Same triangles, fewer parts, one new texture"""
import curve, shade, io, os, subprocess, sys, struct, re, numpy as np, model as M
from PIL import Image, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); BL=r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'; HID=None; SIZE=int(os.environ.get('SIZE','512'))
SPECIAL=('TREAD','MUZZLE','TURRETFX','BARRELFX','HEADLIGHT','BURNER','LIGHT','PROP')
def sharp(im,to=1024):
    im=im.convert('RGB'); k=max(1,round(to/im.width)); im=im.resize((im.width*k,im.height*k),Image.LANCZOS); return im.filter(ImageFilter.UnsharpMask(k*1.0,90,1))
def group(m,x):
    b=x.bone
    while b>0:
        if re.match('TURRET',m.bones[b][0].upper()): return m.bones[b][0]
        b=m.bones[b][1]
    return ''
def dds(im,path):
    """DXT1 with all smaller sizes"""
    L=[]; im=im.convert('RGB'); s=im.width
    while True:
        b=io.BytesIO(); im.resize((s,s),Image.BOX).save(b,'DDS',pixel_format='DXT1'); L.append(b.getvalue()[128:])
        if s==4: break
        s//=2
    L+=[L[-1]]*2; n=len(L); h=bytearray(128); h[:4]=b'DDS '; struct.pack_into('<7I',h,4,124,0xA1007,im.height,im.width,len(L[0]),0,n); struct.pack_into('<II4s',h,76,32,4,b'DXT1'); struct.pack_into('<I',h,108,0x401008); open(path,'wb').write(bytes(h)+b''.join(L))
def shine():
    # what a shiny surface mirrors, by direction; the middle grey changes nothing
    y,x=np.mgrid[:128,:128]/63.5-1; r=np.hypot(x,y); a=.45+.08*np.clip(1-r,0,1)+.20*np.exp(-((x+.30)**2+(y-.62)**2)/.045)+.10*np.exp(-((x-.45)**2+(y-.25)**2)/.05)-.07*np.clip(-y,0,1); a=np.clip(a,0,1)[...,None]*255*(1,.99,.96)
    dds(Image.fromarray(np.clip(a,0,255).astype('u1')),os.path.join(W,'zhv_shine.dds'))
def make(file):
    global HID; HID=HID or M.hidden_names(); m=M.Model(file); tx={}; use=[]
    team=[x for x in m.mesh if x.name.upper().startswith('HOUSECOLOR') and len(x.t)]; g=np.array([(i/5,j/5,1-i/5-j/5) for i in range(6) for j in range(6-i)])
    team=np.concatenate([np.einsum('ij,kjl->kil',g,(x.v@x.world[:3,:3].T+x.world[:3,3])[x.t]).reshape(-1,3) for x in team]) if team else None
    for x in m.mesh:
        x.target=x.plain and x.opaque and bool(x.tex) and not x.tex[0].upper().startswith('ZHC') and len(x.t)>0 and not x.name.upper().startswith(SPECIAL+('HOUSECOLOR',)) and M.texture(x.tex[0]) is not None and x.tex[0].lower() not in ('nvtreads.tga','uvtreads.tga')
        hide=x.name.upper().startswith(SPECIAL[1:]) or not x.opaque and not x.name.upper().startswith('HOUSECOLOR'); png=None
        if x.target:
            png=os.path.join(W,('sky_' if x.mirror else 'src_')+x.tex[0].lower().rsplit('.',1)[0]+'.png')
            if not os.path.exists(png): im=M.texture(x.tex[0]); im=Image.alpha_composite(Image.new('RGBA',im.size,(118,116,124,255)),im) if x.mirror else im; sharp(im).save(png+f'.{file}.png'); os.replace(png+f'.{file}.png',png)
        keep=(x.v,x.n,x.t,x.surf,x.uv); was=shade.leaks(x) if x.plain else 0
        for how in ('round','flat','as it was'):         # never let the outline of its shadow open, that throws a long stripe
            x.v,x.n,x.t,x.surf,x.uv=keep
            if how=='round' and x.plain and (x.target or x.name.upper().startswith('HOUSECOLOR')): x.v,x.n,x.t,x.surf,x.uv=curve.rounder(x.v,x.n,x.t,x.surf,x.uv,on=(team-x.world[:3,3])@np.linalg.inv(x.world[:3,:3]).T if x.target and team is not None else None)
            if how!='as it was' and x.target:            # flat triangles are never seen, and Blender's unwrap hangs on them
                e=np.round(x.v@x.world[:3,:3].T+x.world[:3,3],3); k=np.linalg.norm(np.cross(e[x.t[:,1]]-e[x.t[:,0]],e[x.t[:,2]]-e[x.t[:,0]]),axis=1)>2e-3; x.t,x.surf=x.t[k],x.surf[k]
            if not x.plain or shade.leaks(x)<=was: break
        if x.plain and how!='round': print(file,x.name,how,flush=True)
        if not hide: w=(m.mesh and x.v@x.world[:3,:3].T+x.world[:3,3]); use.append(dict(name=x.name,w=w,t=x.t,uv=None if x.uv is None else x.uv*(1,1),png=png,target=x.target,group=group(m,x)))
    if not any(u['target'] for u in use): print(file,'nothing to do'); return
    a=os.path.join(W,f'in_{file}.npz'); np.savez(a,meshes=np.array(use,dtype=object)); o=os.path.join(W,f'baked_{file}')
    for way in ('FRACTION','SCALED'):                    # the exact margin search never ends for some models
        try: r=subprocess.run([BL,'-b','--factory-startup','--python-exit-code','3','--python',os.path.join(HERE,'bake.py'),'--',a,o,str(SIZE)],capture_output=True,text=True,timeout=45 if way=='FRACTION' else 120,env=dict(os.environ,MARGIN=way)); break
        except subprocess.TimeoutExpired: r=None
    if r is None: print(file,'TIMEOUT',flush=True); return
    if 'BAKED' not in r.stdout: print(file,'FAILED',r.stdout[-1500:],r.stderr[-1500:]); return
    B=np.load(o+'.npz'); dds(Image.fromarray(B['img'][...,:3]),os.path.join(W,f'zhv_{file}.dds')); Image.fromarray(B['img'][...,:3]).save(os.path.join(W,f'zhv_{file}.png')); geo={}
    for x in m.mesh:
        if x.target:
            uv=B['uv_'+x.name].reshape(-1,2); idx=x.t.reshape(-1); key=np.concatenate([idx[:,None],np.round(uv*4096)],1); _,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); geo[x.name]=[x.v[idx[first]],x.n[idx[first]],inv.reshape(-1,3),x.surf,uv[first]]
        elif x.plain and x.name.upper().startswith('HOUSECOLOR'): geo[x.name]=[x.v,x.n,x.t,x.surf,x.uv]
    new,gone={},set()
    for x in m.mesh:                                     # parts on the same bone with the same look become one
        if x.name not in geo or x.name in gone: continue
        same=[y for y in m.mesh if y is not x and y.name in geo and y.name not in gone and y.name not in new and y.bone==x.bone and y.look==x.look and y.target==x.target and (x.target or y.tex==x.tex) and not {x.name.upper(),y.name.upper()}&HID]
        g=geo[x.name]
        for y in same: q=geo[y.name]; n=len(g[0]); g=[np.concatenate([g[0],q[0]]),np.concatenate([g[1],q[1]]),np.concatenate([g[2],q[2]+n]),np.concatenate([g[3],q[3]]),np.concatenate([g[4],q[4]])]; gone.add(y.name)
        new[x.name]=M.build(x,*g,tex=f'zhv_{file}.tga' if x.target else None,shine='zhv_shine.tga' if x.target and len(x.d[0x2a])==len(M.put(0x2b,M.w3d.chunks(x.d[0x2a])[0][2],True)) else None)
    b=m.save(new,gone); open(os.path.join(W,file+'.w3d'),'wb').write(b); print(r.stdout[r.stdout.index('BAKED'):].split('\n')[0],'| parts',len(m.mesh),'->',len(m.mesh)-len(gone),'| triangles',sum(len(M.Mesh(x.raw).t) for x in m.mesh),'->',sum(len(M.Mesh(x).t) for i,_,x in M.w3d.chunks(b) if i==0),'| vertices',sum(len(M.Mesh(x.raw).v) for x in m.mesh),'->',sum(len(M.Mesh(x).v) for i,_,x in M.w3d.chunks(b) if i==0),flush=True)
if __name__=='__main__':
    shine()
    for f in sys.argv[1:]: make(f)
