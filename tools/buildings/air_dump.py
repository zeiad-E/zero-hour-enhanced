"""air_dump.py: the original airfield and the American aircraft as plain data for Blender -> ../perf/work/air/<name>.pkl and the pictures as png"""
import sys, os, pickle, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../vehicles'); import w3d, model; O=H+'/../perf/work/air/'
def dump(name,files):
    res=[]
    for f in files:
        for x in model.Model(f).mesh:
            if 'FX0' in x.name or x.name in ('NVBUGGY_M','MISSILEUPGRADE','AVCOMANCHE_PROP'): continue
            v=x.v@x.world[:3,:3].T+x.world[:3,3]; p=next(q for i,_,q in x.parts if i==0x38); st=[dict((a,q) for a,_,q in w3d.chunks(q)) for a,_,q in w3d.chunks(p) if a==0x48]; s=st[0] if st else {}; one=lambda d,k:(lambda q:np.array(np.broadcast_to(q,len(x.t)) if len(q)==1 else q))(np.frombuffer(d.get(k,bytes(4)),'<u4'))
            sh=x.d.get(0x29,b''); cut=[bool(sh[i+12]) for i in range(0,len(sh),16)] or [False]; sid=one({a:q for a,_,q in w3d.chunks(p)},0x3a); tex=[t.rsplit('.',1)[0].lower() for t in x.tex] or ['housecolor' if 'HOUSE' in x.name else 'none']; uv=np.frombuffer(s[0x4a],'<f4').reshape(-1,2) if 0x4a in s else np.zeros((len(v),2),'f')
            for t in x.tex:
                im=model.texture(t); im and im.save(O+t.rsplit('.',1)[0].lower()+'.png')
            res.append((x.name,v.tolist(),x.t.tolist(),uv.tolist(),[(tex[i] if i<len(tex) else tex[0],cut[min(c,len(cut)-1)]) for i,c in zip(one(s,0x49),sid)]))
    pickle.dump(res,open(f'{O}{name}.pkl','wb')); print(name,len(res),sum(len(r[2]) for r in res))
dump('airfield',['abarfrccmd','abarfrccmd_a2','abarfrccmd_a3','abarfrccmd_a7']); [dump(n,[f]) for n,f in (('raptor','avraptor'),('stealth','avstealth'),('aurora','avaurora'),('comanche','avcomanche'))]
