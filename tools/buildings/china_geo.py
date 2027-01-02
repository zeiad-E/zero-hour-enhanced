"""china_geo.py: the light model and its shadow bodies without the painting, for china_peek.py (a few seconds, before a long bake).
blender -b --factory-startup --python china_geo.py -- <ok|hurt|dead> <out prefix> <size> <module>      e.g. ok ../perf/work/chgeo/gb 8 china_barb; then china_peek.py -- chgeo ok"""
import sys, os; mod=sys.argv.pop(); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import importlib, numpy as np; m=importlib.import_module(mod); import lowkit as L
D={}
for n,p in L.LO.items(): p.lo.faces.ensure_lookup_table(); T=[t for f in p.lo.faces for t in ([(f.verts[0],f.verts[i],f.verts[i+1]) for i in range(1,len(f.verts)-1)])]; D[n+'_v']=np.array([[v.co[:] for v in t] for t in T]).reshape(-1,3,3)
D['shadow']=L.shadow_(); np.savez(f'{L.out}_{L.state}.npz',**D); print('GEO',L.state,sum(len(v) for v in D.values()))
