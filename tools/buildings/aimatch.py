"""aimatch.py: test archives for perf/aitest.py: a 2x map inside the archive and seven computer players, four of them American (air force first) -> ../perf/work/allai_new.big/.rep and allai_old"""
import sys, os, re; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import pack
W=H+'/../perf/work/'; M={k:v for k,v in pack.read(W+'hqai_new.big').items() if k.lower().startswith('maps\\')}; print(list(M))
b=open(W+'zh_dry_hills.rep','rb').read(); m=re.search(rb';S=([^;]*);',b); q=m[1].decode().split(':'); F=iter('7 2 5 6 3 4 9'.split())
q=[','.join([*x.split(',')[:2],next(F),*x.split(',')[3:]]) if x.startswith('CH') else x for x in q]; r=b[:m.start(1)]+':'.join(q).encode()+b[m.end(1):]
for t,f in (('new',W+'all_new.big'),('old',H+'/../../play/ZHLooks-all-armies.big')): pack.write(f'{W}allai_{t}.big',{**pack.read(f),**M}); open(f'{W}allai_{t}.rep','wb').write(r)
