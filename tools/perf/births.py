"""births.py <tag> <minute> <seconds>: pictures of new units on their way out of each kind of building, and their way in the building's own plan (turned by 45 degrees)"""
import csv, math, os, re, subprocess, sys, time, win
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; tag,*mins=sys.argv[1:]
p=subprocess.Popen(f'"{W}\\{os.environ.get("V","v4")}\\generalszh.exe" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\{tag}.big" -loadreplay "{W}\\{tag}.rep"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'])); win.keep_hidden(p.pid); win.hide(p.pid)
S=lambda *a: subprocess.run([os.path.join(HERE,'sampler.exe'),str(p.pid),*a],capture_output=True,text=True).stdout.strip(); f=os.path.join(W,f'stuck_{tag}.csv')
def rows(): S('dump',f); return {x['id']:(x['name'],x['player'],float(x['x']),float(x['y'])) for x in csv.DictReader(open(f))}
BIG={'CommandCenter':70,'Barracks':50,'WarFactory':70,'ArmsDealer':60}; UNIT=re.compile(r'Vehicle|Tank|Infantry|Dozer|Worker'); n=0
try:
    for _ in range(80):
        time.sleep(1); m=re.search(r'logic (\d+) objects (\d+)',S('dump',f))
        if m and int(m[1])>30 and int(m[2])>30: break
    else: sys.exit('the match did not load')
    S('ff',str(int(float(mins[0])*1800))); S('set','m_useCameraInReplay','0'); old=rows(); P={}; done={}; t=time.time()
    while time.time()-t<float(mins[1]):
        R=rows(); c=math.sqrt(.5)
        for j,u in R.items():
            if j in old or not UNIT.search(u[0]) or 'Comanche' in u[0]: continue
            if j not in P:
                near=[(math.hypot(u[2]-b[2],u[3]-b[3]),b) for b in R.values() if b[1]==u[1] and any(b[0].endswith(k) for k in BIG)]
                if not near or min(near)[0]>95: old[j]=u; continue
                P[j]=(u[0],min(near)[1],[])
            b=P[j][1]; x,y=u[2]-b[2],u[3]-b[3]; P[j][2].append((round((x-y)*c),round((x+y)*c)))
            kind=re.sub('^(AirF|Lazr|SupW|Infa)_','',b[0])
            if kind.endswith(os.environ.get('ONLY','')) and len(P[j][2])>1 and P[j][2][-1]!=P[j][2][0] and done.get(kind,0)<int(os.environ.get('MAX','2')) and len(P[j][2])<9 and (kind,j) not in done:
                done[kind]=done.get(kind,0)+1; done[kind,j]=1; S('pause','1'); S('look',str(b[2]),str(b[3]-20)); S('angle','0'); time.sleep(.3); win.wheel(p.pid,60); win.wheel(p.pid,-24); time.sleep(.7); subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',os.path.join(HERE,'shot.ps1'),'-Id',str(p.pid),'-Out',os.path.join(W,f'birth_{n}.png')],capture_output=True); print('picture',n,kind,u[0],P[j][2],flush=True); n+=1; S('pause','0')
        time.sleep(.15)
    for u,b,v in P.values(): print(b[0],u,v[::max(1,len(v)//12)])
finally: p.kill(); p.wait()
