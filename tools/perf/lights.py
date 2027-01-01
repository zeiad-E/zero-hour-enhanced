"""Dynamic light cost test. usage: lights.py <tag> <from> <to> <exe> <mode>... [slow = no fast forward]"""
import os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'work'); GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; FF = 'slow' in sys.argv; sys.argv = [a for a in sys.argv if a != 'slow']; T, A, B, exe = sys.argv[1:5]
for mode in sys.argv[5:]:
    p = subprocess.Popen(f'"{os.path.abspath(exe)}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\perf_{T}.big" -loadreplay "{W}\\{T}.rep"', cwd=GAME, env=dict(os.environ, PATH=GAME + ';' + os.environ['PATH']))
    S = lambda *a: subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), *a], capture_output=True, text=True).stdout.strip()
    try:
        for _ in range(200):
            time.sleep(1); m = re.search(r'logic (\d+) objects', S('dump', os.path.join(W, 'tmp.csv')))
            if m and int(m[1]) > 60: break
        S('cam', '3'); FF or S('ff', A)
        while FF and int(re.search(r'logic (\d+)', S('dump', os.path.join(W, 'tmp.csv')))[1]) < int(A): time.sleep(.3)
        for n in mode.split(':')[1:]: S('set', n, '0')
        if mode.startswith('rec'): print(S('rec', '10', os.path.join(W, f'{T}_{exe.split(chr(47))[-2]}_natural.txt')), flush=True); continue
        q = subprocess.Popen([os.path.join(HERE, 'sampler.exe'), str(p.pid), 'lights', 'hold', B], stdout=subprocess.PIPE, text=True); print(mode, T, exe.split('/')[-2], S('span', str(int(A) + 5), B), '|', q.communicate()[0].strip(), flush=True); subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(HERE, 'shot.ps1'), '-Id', str(p.pid), '-Out', os.path.join(W, f'draw_{mode.replace(chr(58), chr(95))}.png')], capture_output=True)
    finally: p.kill(); p.wait()
