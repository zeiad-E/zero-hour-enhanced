"""Hot source lines and collision-pair counts in the fight. usage: hot_lines.py x4 [exe]   (needs work/<tag>.rep from battle.py)"""
import os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'work'); GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; T = sys.argv[1]
EXE = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, r'..\..\GeneralsGameCode\build\win32\GeneralsMD\Release\generalszh.exe'))
p = subprocess.Popen(f'"{EXE}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\perf_{T}.big" -loadreplay "{W}\\{T}.rep"', cwd=GAME, env=dict(os.environ, PATH=GAME + ';' + os.environ['PATH']))
def S(*a): r = subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), *a], capture_output=True, text=True).stdout.strip(); return r
try:
    for _ in range(90):
        time.sleep(1); m = re.search(r'logic (\d+) objects (\d+)', S('dump', os.path.join(W, 'tmp.csv')))
        if m and int(m[1]) > 60: break
    S('cam', '3'); print(S('ff', '600'), flush=True); print(S('contacts', '8'), flush=True); print(S('rec', '15', os.path.join(W, f'{T}_lines.txt')), flush=True); print(S('contacts', '6'), flush=True)
finally: p.kill()
t = open(os.path.join(W, f'{T}_lines.txt')).read(); print(t.split('== lines')[1].split('== tree')[0][:2600])
