"""Mouse wheel zoom test. usage: zoom.py <exe> <start frame> <x> <y> <out prefix> 1   Turns the wheel in a real match and saves pictures."""
import win, os, re, struct, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'work'); GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'; SIZE = [4, 4, 1, 4, 4, 4, 12, 8, 16, 4, 2]
exe, A, x, y, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]; Z = [float(z) for z in sys.argv[6:]]; STEP = 120
b = open(os.path.join(HERE, 'twilight.rep'), 'rb').read(); i = b.index(b'US='); e = b.index(b'\0', i); body = b.index(b'\0', e + 1) + 1 + 16
msgs = {}; p = body
while p < len(b):
    q = p; f, t, pl, n = struct.unpack_from('<iiiB', b, p); p += 13; pr = [struct.unpack_from('BB', b, p + 2 * k) for k in range(n)]; p += 2 * n + sum(SIZE[a] * c for a, c in pr)
    if t != 1092: msgs.setdefault(f, []).append(b[q:p])
    else: PL = pl
stages = [(z, d) for z in Z for d in (0, 1)]; END = A + STEP * len(stages)
for f in range(0, END + 6000, 5):
    z = stages[min(max(f - A, 0) // STEP, len(stages) - 1)][0]
    msgs.setdefault(f, []).append(struct.pack('<iiiB8B', f, 1092, PL, 4, 6, 1, 1, 3, 0, 1, 7, 1) + struct.pack('<3f3fiii', x, y, 0, 0, 0.6545, z, 0, 0, 0))
r = os.path.join(W, 'zoom.rep'); open(r, 'wb').write(b[:body] + b''.join(m for f in sorted(msgs) for m in msgs[f]))
p = subprocess.Popen(f'"{os.path.abspath(exe)}" -setCwd "{GAME}" -win -xres 1024 -yres 600 -nologo -ignoreReplaySyncErrors -loadreplay "{r}"', cwd=GAME, env=dict(os.environ, PATH=GAME + ';' + os.environ['PATH']))
win.hide(p.pid)
S = lambda *a: subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), *a], capture_output=True, text=True).stdout.strip()
try:
    for _ in range(100):
        time.sleep(1); m = re.search(r'logic (\d+) objects', S('dump', os.path.join(W, 'tmp.csv')))
        if m and int(m[1]) > 30: break
    S('cam', '2'); print(S('ff', str(A - 60)).splitlines()[-1], flush=True)
    time.sleep(3); S('set', 'm_useCameraInReplay', '0'); shot = lambda n: subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(HERE, 'shot.ps1'), '-Id', str(p.pid), '-Out', os.path.join(W, f'{out}_{n}.png')], capture_output=True)
    wheel = lambda n, d: win.wheel(p.pid, n * d)
    def speed(n): f = int(re.search(r'logic (\d+)', S('dump', os.path.join(W, 'tmp.csv')))[1]); print(n, S('span', str(f + 10), str(f + 90)), flush=True)
    v = lambda n: print(n, S('view', 'x'), flush=True); v('start')
    time.sleep(2); v('idle'); time.sleep(2); v('idle')
    for n, d in ((1, -1), (1, -1), (1, -1), (1, 1), (1, 1), (1, 1), (20, 1), (1, -1), (1, -1), (5, -1), (60, -1)): wheel(n, d); time.sleep(1); v(f'{n} notches {"back" if d < 0 else "forward"}:')
    speed('far out'); shot('far')
    print("still running:", p.poll() is None)
finally: p.kill(); p.wait()
