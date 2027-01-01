"""Same logic frames, different builds. usage: speed.py <tag> <from> <to> <exe>..."""
import os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'work'); GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; T, A, B = sys.argv[1:4]
for exe in sys.argv[4:]:
    p = subprocess.Popen(f'"{os.path.abspath(exe)}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\perf_{T}.big" -loadreplay "{W}\\{T}.rep"', cwd=GAME, env=dict(os.environ, PATH=GAME + ';' + os.environ['PATH']))
    S = lambda *a: subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), *a], capture_output=True, text=True).stdout.strip()
    try:
        for _ in range(200):
            time.sleep(1); m = re.search(r'logic (\d+) objects', S('dump', os.path.join(W, 'tmp.csv')))
            if m and int(m[1]) > 60: break
        S('cam', '3'); S('ff', A); print(T, exe.split('/')[-2], S('span', str(int(A) + 5), B), '|', S('hash', 'x'), flush=True); subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(HERE, 'shot.ps1'), '-Id', str(p.pid), '-Out', os.path.join(W, f'after_{T}.png')], capture_output=True)
    finally: p.kill(); p.wait()
