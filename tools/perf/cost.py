"""what each look option costs: one game after another, two cores only, no speed limit, same place and moment.
usage: cost.py <exe> <tag> <x,y,notches> <label:Option=value,Option=value>..."""
import win, os, re, subprocess, sys, time
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'
exe,tag,view=sys.argv[1:4]; x,y,n=view.split(','); OPT=os.path.join(os.environ['SCR'],'opt')
base=dict(l.rstrip('\n').split(' = ',1) for l in open(os.path.join(OPT,'on.ini')) if ' = ' in l)
LOW=dict(AntiAliasing='0',TextureFilter='Bilinear',AnisotropyLevel='0',TextureReduction='2',UseShadowVolumes='no',UseLightMap='no',ShowSoftWaterEdge='no',ExtraAnimations='no',HeatEffects='no',BuildingOcclusion='no',MaxParticleCount='500',StaticGameLOD='Custom',UseColorGrading='no')
for c in sys.argv[4:]:
    label,_,o=c.partition(':'); d=dict(base); 
    if label.startswith('low'): d.update(LOW)
    d.update(v.split('=') for v in o.split(',') if v); f=os.path.join(OPT,f'cost_{os.getpid()}.ini'); open(f,'w').write(''.join(f'{k} = {v}\n' for k,v in d.items()))
    big='' if tag.endswith('twilight') else f'-mod "{W}\\{tag}.big" '
    p=subprocess.Popen(f'"{os.path.abspath(exe)}" -setCwd "{GAME}" -win {os.environ.get('RES','-xres 1366 -yres 768')} -nologo -noFPSLimit -ignoreReplaySyncErrors {big}-loadreplay "{W}\\{tag}.rep"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'],TESTOPT=r'..\..\AppData\Local\Temp\zh-perf\opt'+'\\'+os.path.basename(f)))
    win.keep_hidden(p.pid); win.hide(p.pid); subprocess.run(['powershell','-NoProfile','-Command',f'(Get-Process -Id {p.pid}).ProcessorAffinity=5'])
    S=lambda *a: subprocess.run([os.path.join(HERE,'sampler.exe'),str(p.pid),*a],capture_output=True,text=True).stdout.strip()
    try:
        t=os.path.join(W,f'tmp_cost.csv')
        for _ in range(60):
            time.sleep(.5); m=re.search(r'logic (\d+) objects',S('dump',t))
            if m and int(m[1])>30: break
        S('ff',os.environ.get('AT','600')); S('set','m_useCameraInReplay','0'); os.environ.get('PAUSE') and S('pause','1'); S('look',x,y); time.sleep(.5); win.wheel(p.pid,60); win.wheel(p.pid,-int(n)); S('set','m_useFpsLimit','0'); time.sleep(1.5)
        print(f'{label:16}',S('rec','4',os.path.join(W,'cost_prof.txt'))[:330].replace('\n',' | '),flush=True)
    finally: p.kill(); p.wait()
