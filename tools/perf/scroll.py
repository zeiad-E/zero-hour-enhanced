"""scroll.py <exe>...: how fast the map moves while the right mouse button is dragged, near and far out (same code path as the arrow keys and the screen edge)"""
import win, os, re, subprocess, sys, time
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; tag='fw_new'
def run(exe):
    p=subprocess.Popen(f'"{os.path.abspath(exe)}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\{tag}.big" -loadreplay "{W}\\{tag}.rep"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'],TESTOPT=r'..\..\AppData\Local\Temp\zh-perf\opt\sh.ini')); win.keep_hidden(p.pid); win.hide(p.pid)
    S=lambda *a: subprocess.run([os.path.join(HERE,'sampler.exe'),str(p.pid),*a],capture_output=True,text=True).stdout.strip()
    try:
        for _ in range(160):
            time.sleep(.5); q=S('dump',os.path.join(W,f'tmp_sc{p.pid}.csv')); m=re.search(r'logic (\d+) objects',q)
            if _ in (60,120): print('waiting:',q[:300],flush=True)
            if m and int(m[1])>30: break
        S('ff','90'); S('set','m_useCameraInReplay','0'); h=win.find(p.pid); post=lambda m,w,x,y: win.U.PostMessageW(h,m,w,(y<<16)|x)
        for n in (0,60):
            S('look','1500','3000'); win.wheel(p.pid,60); win.wheel(p.pid,-n); time.sleep(1.5); post(0x200,0,640,360); time.sleep(.1); post(0x204,2,640,360); time.sleep(.1); post(0x200,2,740,360); time.sleep(.05); a=S('view','x'); t=time.time(); time.sleep(1.5); b=S('view','x'); d=time.time()-t; post(0x205,0,740,360); time.sleep(.3); print(exe,'notches',n,'|',a,'|',b,'| seconds',round(d,2),flush=True)
    finally: p.kill(); p.wait(); None
run(sys.argv[1])
