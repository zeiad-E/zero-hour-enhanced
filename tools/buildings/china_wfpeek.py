import sys; sys.path[:0]=['.','../vehicles']
import os,re; os.chdir('../vehicles')
import model as M, w3d, numpy as np
s=w3d.data('data\\ini\\object\\factionbuilding.ini').decode('latin1'); a=re.search(r'(?m)^Object\s+ChinaWarFactory\b',s).start(); e=re.search(r'(?m)^End\b',s[a:]).end()+a
t='\n'.join(l.rstrip() for l in s[a:e].split('\n') if l.strip() and not l.strip().startswith(';')); print(t)
for f in sorted(w3d.index()):
    q=re.fullmatch(r'art\\w3d\\(nbwarfact\w*)\.w3d',f.lower())
    if q:
        m=M.Model(q[1]); P=[x.v@x.world[:3,:3].T+x.world[:3,3] for x in m.mesh if len(x.v)]; P=np.concatenate(P) if P else np.zeros((1,3)); print(q[1],'tri',sum(len(x.t) for x in m.mesh),'box',P.min(0).round(1).tolist(),P.max(0).round(1).tolist())
for q in ('nbwarfact','nbwarfact_d','nbwarfact_e','nbwarfact_a1','nbwarfact_a2','nbwarfact_a7','nbwarfact_a8'):
    try: m=M.Model(q)
    except Exception as x: print(q,x); continue
    print('==',q,[(b[0],b[1],b[2][:3,3].round(1).tolist()) for b in m.bones]); print('  ',[(x.name,x.bone,len(x.t),x.tex,hex(x.attr)) for x in m.mesh]); print('  ',[(hex(i),len(x)) for i,_,x in m.top if i in(0x200,0x280)])
