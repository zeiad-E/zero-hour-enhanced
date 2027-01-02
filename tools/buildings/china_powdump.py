"""The original Chinese power plant as meshes and pictures for Blender (stays in work/, never committed)"""
import sys,os,pickle; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../vehicles'); os.chdir(H+'/../vehicles'); import model as M,w3d,numpy as np
W=H+'/../perf/work/chpow/'; res=[]
for x in M.Model('nbpwrplant').mesh:
    v=(x.world@np.c_[x.v,np.ones(len(x.v))].T).T[:,:3]; print(x.name,len(x.t),x.tex,hex(x.attr),v.min(0).round(1).tolist(),v.max(0).round(1).tolist())
    for i,_,p in x.parts:
        if i!=0x38: continue
        s=next((dict((a,q) for a,_,q in w3d.chunks(q)) for a,_,q in w3d.chunks(p) if a==0x48),{}); ids=np.frombuffer(s.get(0x49,bytes(4)),'<u4'); ids=np.broadcast_to(ids,len(x.t)) if len(ids)==1 else ids
        uv=np.frombuffer(s[0x4a],'<f4').reshape(-1,2) if 0x4a in s else np.zeros((len(v),2),'f'); T=[t.rsplit('.',1)[0].lower() for t in x.tex] or ['none']; res.append((x.name,v.tolist(),x.t.tolist(),uv.tolist(),[(T[min(i,len(T)-1)],False) for i in ids])); break
    for q in x.tex:
        im=M.texture(q)
        if im: im.save(W+q.rsplit('.',1)[0].lower()+'.png')
pickle.dump(res,open(W+'orig.pkl','wb'))
