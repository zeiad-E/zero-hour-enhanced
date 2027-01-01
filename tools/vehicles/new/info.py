"""info.py <model>...: bones and parts of the game's own models"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import model as M, numpy as np
for n in sys.argv[1:]:
    m=M.Model(n); print('##',n,'skeleton',m.skeleton); r=lambda a:','.join(f'{x:.1f}' for x in a)
    print('  bones',' '.join(f'{b[0]}<{b[1]}({r(b[2][:3,3])}|{"" if np.allclose(b[2][:3,:3],np.eye(3),atol=.02) else "x"+r(b[2][:3,0])+"z"+r(b[2][:3,2])})' for b in m.bones[1:]))
    for x in m.mesh:
        w=x.v@x.world[:3,:3].T+x.world[:3,3]; print('  ',x.name,'b',x.bone,hex(x.attr),len(x.t),','.join(x.tex),'P' if x.plain else 'special','O' if x.opaque else 'T',r(w.min(0)),'..',r(w.max(0)))
