"""bench.py <scale>: drawing time of the same crowd of tanks with the old and the new vehicles, one game after the other, two cores"""
import os, re, shutil, subprocess, sys, pack
P=os.path.abspath('../perf'); W=P+'/work'; s=sys.argv[1]; F=pack.read(f'{W}/perf_x{s}.big'); shutil.copy(f'{W}/perf_x{s}.big',f'{W}/bench_old.big'); G=pack.read('work/try.big'); G.update(F); pack.write(f'{W}/bench_new.big',G)
env=dict(os.environ,SCR=os.path.join(os.environ['LOCALAPPDATA'],'Temp','zh-perf'),AT=os.environ.get('AT','300'))
for k in sys.argv[2:]:                                           # old, new, oldlow, newlow
    t=k[:3]; shutil.copy(f'{W}/x{s}.rep',f'{W}/bench_{t}.rep')
    r=subprocess.run([sys.executable,'-u','cost.py','work/v3/generalszh.exe','bench_'+t,os.environ.get('VIEW','3080,3980,25'),('low:' if 'low' in k else 'now:UseTerrainShadows=yes,UseWaterReflections=yes')],cwd=P,env=env,capture_output=True,text=True).stdout
    fps=float(re.search(r'render ([\d.]+)/s',r)[1]); T=open(W+'/cost_prof.txt').read(); q=lambda n:(lambda m: float(m[1]) if m else 0)(re.search(r'([\d.]+)%\s+'+re.escape(n)+r'\s*$',T,re.M))
    print(f'{k:7} {fps:6.1f} frames/s | drawing {q("W3DDisplay::draw")*10/fps:5.2f} ms per frame | shadows {q("W3DShadowManager::renderShadows")*10/fps+q("W3DVolumetricShadowManager::renderShadows")*0/fps:4.2f} ms |',re.search(r'private \w+',r)[0],flush=True)
