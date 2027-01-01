"""Pictures of a test map in a hidden window. usage: look.py <exe> <tag> <big|-> <frame> <out prefix> <x,y,wheel notches back>..."""
import win, os, re, struct, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'work'); GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'
exe, tag, big, A, out = sys.argv[1:6]; TMP = os.path.join(W, f'tmp_{tag}.csv'); views = [tuple(map(float, v.split(','))) for v in sys.argv[6:]]
p = subprocess.Popen(f'"{os.path.abspath(exe)}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors ' + (f'-mod "{W}\\{big}" ' if big != '-' else '') + f'-loadreplay "{W}\\{tag}.rep"', cwd=GAME, env=dict(os.environ, PATH=GAME + ';' + os.environ['PATH']))
win.keep_hidden(p.pid); win.hide(p.pid); S = lambda *a: subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), *a], capture_output=True, text=True).stdout.strip()
try:
    for _ in range(100):
        time.sleep(1); m = re.search(r'logic (\d+) objects', S('dump', TMP))
        if m and int(m[1]) > 30: break
    print(S('ff', A).splitlines()[-1], flush=True); S('set', 'm_useCameraInReplay', '0')
    x, y, n = views[0]; S("look", str(x), str(y)); win.wheel(p.pid, 60); win.wheel(p.pid, -int(n)); print(S("rec", "7", os.path.join(W, "stall.txt"))[:900]); views = []
    for k, (x, y, n) in enumerate(views):
        S('look', str(x), str(y)); time.sleep(.5); win.wheel(p.pid, 60); win.wheel(p.pid, -int(n)); time.sleep(1); f = int(re.search(r'logic (\d+)', S('dump', TMP))[1])
        print(k, S('view', 'x'), '|', S('span', str(f + 5), str(f + 65)), flush=True)
        subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(HERE, 'shot.ps1'), '-Id', str(p.pid), '-Out', os.path.join(W, f'{out}_{k}.png')], capture_output=True)
    print(S('rec', os.environ.get('REC', '8'), os.path.join(W, out + '_prof.txt'))[:300], flush=True)
    os.replace(TMP, os.path.join(W, out + '.csv')); print('still running:', p.poll() is None)
finally: p.kill(); p.wait()
