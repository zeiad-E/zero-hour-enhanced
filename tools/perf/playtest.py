"""lets seven computer players play on a theme map and counts what each one owns. usage: playtest.py <tag> <minutes>"""
import csv, collections, os, subprocess, sys, time, win, re
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; tag,mins=sys.argv[1],float(sys.argv[2])
p=subprocess.Popen(f'"{W}\\{os.environ.get("V","v3")}\\generalszh.exe" -setCwd "{GAME}" -win -xres 800 -yres 600 -nologo -ignoreReplaySyncErrors -mod "{W}\\{tag}.big" -loadreplay "{W}\\{tag}.rep"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'])); win.keep_hidden(p.pid); win.hide(p.pid)
S=lambda *a: subprocess.run([os.path.join(HERE,'sampler.exe'),str(p.pid),*a],capture_output=True,text=True).stdout.strip()
try:
    f=os.path.join(W,f'play_{tag}.csv'); t=time.time()
    for _ in range(60):
        time.sleep(1); m=re.search(r'logic (\d+) objects',S('dump',f))
        if m and int(m[1])>30: break
    r=S('ff',str(int(mins*1800))).splitlines()[-1]; S('dump',f); rows=list(csv.reader(open(f))); print(tag,r,f'{time.time()-t:.0f}s','running',p.poll() is None,'exit code',p.returncode,'| header',rows[0][:9]); k=[i for i,c in enumerate(rows[0]) if 'player' in c.lower()]; print('  per player',sorted(collections.Counter(x[k[0]] for x in rows[1:] if k and len(x)>k[0]).items()))
finally: p.kill(); p.wait()
