"""still.py <tag> <out prefix> <x,y,notches,angle>...: pictures of a test map that stands still, from any side"""
import win, os, re, subprocess, sys, time
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; tag,out=sys.argv[1:3]
p=subprocess.Popen(f'"{HERE}\\work\\{os.environ.get("V","v3")}\\generalszh.exe" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\{tag}.big" -loadreplay "{W}\\{tag}.rep"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'],TESTOPT=r'..\..\AppData\Local\Temp\zh-perf\opt\sh.ini')); win.keep_hidden(p.pid); win.hide(p.pid)
S=lambda *a: subprocess.run([os.path.join(HERE,'sampler.exe'),str(p.pid),*a],capture_output=True,text=True).stdout.strip()
try:
    for _ in range(80):
        time.sleep(.5); m=re.search(r'logic (\d+) objects',S('dump',os.path.join(W,f'tmp_{tag}.csv')))
        if m and int(m[1])>30: break
    S('ff',os.environ.get('AT','90')); S('set','m_useCameraInReplay','0'); S('pause','1')
    for k,v in enumerate(sys.argv[3:]):
        x,y,n,a=v.split(','); S('look',x,y); S('angle',a); time.sleep(.3); win.wheel(p.pid,60); win.wheel(p.pid,-int(n)); S('angle',a); time.sleep(.8)
        subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',os.path.join(HERE,'shot.ps1'),'-Id',str(p.pid),'-Out',os.path.join(W,f'{out}_{k}.png')],capture_output=True)
    print(tag,'still running:',p.poll() is None)
finally: p.kill(); p.wait()
