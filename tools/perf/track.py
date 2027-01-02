"""track.py <tag> <from minute> <seconds>: follows the aircraft on the ground around the airfields at normal speed and draws their way over the airfield's own plan -> work/track_<tag>.png"""
import collections, csv, math, os, re, subprocess, sys, time, win
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; tag,mn,sec=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
p=subprocess.Popen(f'"{W}\\{os.environ.get("V","v4")}\\generalszh.exe" -setCwd "{GAME}" -win -xres 800 -yres 600 -nologo -ignoreReplaySyncErrors -mod "{W}\\{tag}.big" -loadreplay "{W}\\{tag}.rep"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'])); win.keep_hidden(p.pid); win.hide(p.pid)
S=lambda *a: subprocess.run([os.path.join(HERE,'sampler.exe'),str(p.pid),*a],capture_output=True,text=True).stdout.strip(); f=os.path.join(W,f'track_{tag}.csv'); T=collections.defaultdict(list); A={}
try:
    for _ in range(80):
        time.sleep(1); m=re.search(r'logic (\d+) objects',S('dump',f))
        if m and int(m[1])>30: break
    S('ff',str(int(mn*1800))); t=time.time()
    while time.time()-t<sec:
        m=re.search(r'logic (\d+)',S('dump',f)); R=[x for x in csv.DictReader(open(f))]
        for x in R:
            if x['name'].endswith('Airfield'): A[x['id']]=(x['name'],float(x['x']),float(x['y']),float(x['z']))
        for x in R:
            if ('Jet' in x['name'] or 'Aurora' in x['name']) and 'Missile' not in x['name']:
                for k,a in A.items():
                    if math.hypot(float(x['x'])-a[1],float(x['y'])-a[2])<190: T[x['id'],x['name'],k].append((int(m[1]),float(x['x'])-a[1],float(x['y'])-a[2],float(x['z'])-a[3]))
        time.sleep(.1)
finally: p.kill(); p.wait()
import json; json.dump([[*k,v] for k,v in T.items()],open(os.path.join(W,f'track_{tag}.json'),'w')); print(tag,len(A),'airfields',len(T),'aircraft seen')
for k,v in T.items(): print(k,len(v),'ground',sum(q[3]<8 for q in v),'from',[round(c) for c in v[0][1:]],'to',[round(c) for c in v[-1][1:]])
