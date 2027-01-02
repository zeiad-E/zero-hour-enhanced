"""stuck.py <tag> <minute>...: looks for units that stand still inside the footprint of a command center, barracks, factory: twice, 10 seconds apart; takes a picture of each place"""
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
    for g in mins:
        a=int(float(g)*1800); S('ff',str(a)); A=rows(); S('ff',str(a+300)); B=rows(); S('set','m_useCameraInReplay','0'); S('pause','1'); made=sum(bool(UNIT.search(v[0])) for v in B.values()); print(tag,'minute',g,'units',made,flush=True)
        for i,b in B.items():
            r=next((r for k,r in BIG.items() if b[0].endswith(k)),None)
            if not r: continue
            c=s=math.sqrt(.5); q=[(u[0],round((u[2]-b[2])*c+(u[3]-b[3])*s),round(-(u[2]-b[2])*s+(u[3]-b[3])*c),round(math.hypot(u[2]-A[j][2],u[3]-A[j][3]))) for j,u in B.items() if j in A and UNIT.search(u[0]) and max(abs((u[2]-b[2])*c+(u[3]-b[3])*s),abs(-(u[2]-b[2])*s+(u[3]-b[3])*c))<r]; still=[x for x in q if x[3]<3]
            if still: print('   ',b[0],'player',b[1],'at',round(b[2]),round(b[3]),'standing inside',still[:8],flush=True)
            if still and n<int(os.environ.get('N','4')): S('look',str(b[2]),str(b[3]-20)); S('angle','0'); time.sleep(.3); win.wheel(p.pid,60); win.wheel(p.pid,-26); time.sleep(.8); subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',os.path.join(HERE,'shot.ps1'),'-Id',str(p.pid),'-Out',os.path.join(W,f'stuck_{tag}_{n}.png')],capture_output=True); n+=1
        S('pause','0')
finally: p.kill(); p.wait()
