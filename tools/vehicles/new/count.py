import sys; sys.path.insert(0,'.'); import type99; P,T=type99.build()
for n,p in {**P,**T}.items(): print('COUNT',n,len(p.lo.faces),{t:sum(f[p.lay]==i for f in p.lo.faces) for i,t in enumerate(p.tags)})
