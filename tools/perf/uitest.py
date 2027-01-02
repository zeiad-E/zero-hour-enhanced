"""uitest.py <exe> <archive.big>: starts the game off the screens and keeps it open; then uitest.py <pid> <step>... steps: shot:<name> click:x,y rclick:x,y wait:s key:<vk>
Clicks go to that window only, the real mouse stays free"""
import ctypes, os, subprocess, sys, time, win
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'work'); GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; U=ctypes.windll.user32
if not sys.argv[1].isdigit():
    p=subprocess.Popen(f'"{os.path.abspath(sys.argv[1])}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -noshellmap -mod "{os.path.abspath(sys.argv[2])}"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'])); print(p.pid); win.hide(p.pid); sys.exit()
pid=int(sys.argv[1]); h=win.find(pid); P=lambda m,w,x=0,y=0: U.PostMessageW(h,m,w,(y<<16)|x)
P(0x1C,1); P(0x07,0); P(0x06,1)                                          # the game takes the mouse only while it believes to be in front
for s in sys.argv[2:]:
    k,_,v=s.partition(':')
    if k=='wait': time.sleep(float(v))
    elif k=='key': P(0x100,int(v)); time.sleep(.05); P(0x101,int(v))
    elif k=='shot': subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',os.path.join(HERE,'shot.ps1'),'-Id',str(pid),'-Out',os.path.join(W,v+'.png')],capture_output=True)
    else:
        x,y=map(int,v.split(',')); a=0x201 if k=='click' else 0x204
        for _ in range(3): P(0x200,0,x,y); time.sleep(.08)
        P(a,1 if k=='click' else 2,x,y); time.sleep(.12); P(a+1,0,x,y); time.sleep(.25)
print('running',win.find(pid) is not None)
