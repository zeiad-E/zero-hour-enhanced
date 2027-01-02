"""aitest.py <tag> <minute>...: seven computer players on a map; at every minute: what each one owns of the big buildings, units, memory in use, and pictures of the airfields with the most aircraft
V=<engine folder in work>, N=<pictures per stop>"""
import collections, csv, math, os, re, subprocess, sys, time, win
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; tag,*mins=sys.argv[1:]
p=subprocess.Popen(f'"{W}\\{os.environ.get("V","v4")}\\generalszh.exe" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\{tag}.big" -loadreplay "{W}\\{tag}.rep"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'])); win.keep_hidden(p.pid); win.hide(p.pid)
S=lambda *a: subprocess.run([os.path.join(HERE,'sampler.exe'),str(p.pid),*a],capture_output=True,text=True).stdout.strip()
mem=lambda: subprocess.run(['powershell','-NoProfile','-Command',f'$q=Get-Process -Id {p.pid}; [int]($q.PrivateMemorySize64/1MB)'],capture_output=True,text=True).stdout.strip()
JET=('Raptor','Stealth','Aurora','MiG','Comanche','KingRaptor'); BIG=('CommandCenter','Barracks','WarFactory','Airfield','ArmsDealer'); SKIP=('Missile','Debris','Hulk','Dead')
try:
    f=os.path.join(W,f'ai_{tag}.csv')
    for _ in range(int(os.environ.get("LOAD","80"))):
        time.sleep(1); m=re.search(r'logic (\d+) objects',S('dump',f))
        if m and int(m[1])>30: break
    else: sys.exit('the match did not load')
    n=0
    for g in mins:
        t=time.time(); r=S('ff',str(int(float(g)*1800))).splitlines()[-1:]; S('set','m_useCameraInReplay','0'); S('pause','1'); S('dump',f); R=[(x['name'],x['player'],float(x['x']),float(x['y']),float(x['z'])) for x in csv.DictReader(open(f))]
        print(tag,'minute',g,r,f'{time.time()-t:.0f}s','running',p.poll() is None,'objects',len(R),'memory MB',mem(),flush=True); C=collections.Counter((q[1],next(b for b in BIG if b in q[0])) for q in R if any(q[0].endswith(b) for b in BIG))
        for k in sorted({q[1] for q in R}): print('   player',k,{b:C[k,b] for b in BIG if C[k,b]},'objects',sum(q[1]==k for q in R),flush=True)
        A=[(sum(math.hypot(j[2]-q[2],j[3]-q[3])<190 and j[1]==q[1] and any(w in j[0] for w in JET) and not any(w in j[0] for w in SKIP) for j in R),q) for q in R if q[0].endswith('Airfield')]
        for c,q in sorted(A,key=lambda a:-a[0])[:int(os.environ.get('N','2'))]:
            print('   airfield',q[0],'player',q[1],'at',q[2:4],'aircraft',c,[(j[0],round(j[2]-q[2]),round(j[3]-q[3]),round(j[4]-q[4])) for j in R if math.hypot(j[2]-q[2],j[3]-q[3])<190 and any(w in j[0] for w in JET) and not any(w in j[0] for w in SKIP)],'picture',n,flush=True)
            S('look',str(q[2]),str(q[3]-20)); S('angle','0'); time.sleep(.4); win.wheel(p.pid,60); win.wheel(p.pid,-30); time.sleep(1); subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',os.path.join(HERE,'shot.ps1'),'-Id',str(p.pid),'-Out',os.path.join(W,f'ai_{tag}_{n}.png')],capture_output=True); n+=1
        S('pause','0')
finally: p.kill(); p.wait()
