"""variants.py <base> <other>...: how the parts of other files differ from the base file"""
import sys; sys.path.insert(0,'..'); import model as M, numpy as np
A=M.Model(sys.argv[1]); a={x.name.strip():x for x in A.mesh}; r=lambda q:','.join(f'{x:.1f}' for x in q)
for n in sys.argv[2:]:
    B=M.Model(n); b={x.name.strip():x for x in B.mesh}; o=[]
    for k,x in b.items():
        w=x.v@x.world[:3,:3].T+x.world[:3,3]
        if k not in a: o.append(f'+{k}[{len(x.t)} {"" if x.plain else "S"}{",".join(x.tex)} {r(w.min(0))}..{r(w.max(0))} bone {r(x.world[:3,3])}{"" if np.allclose(x.world[:3,:3],np.eye(3),atol=.05) else " rot"}]')
        elif not np.allclose(x.world,a[k].world,atol=.15): o.append(f'~{k}[{r(w.min(0))}..{r(w.max(0))}]')
    print(n,'missing',[k for k in a if k not in b],' '.join(o))
