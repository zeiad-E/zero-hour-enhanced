"""Mass battle benchmark. usage: battle.py <scale> [exe]
Each of 7 armies gets 60 tanks, 100 infantry, 30 helicopters and 10 jets per scale step (1400 units per step in total).
The armies come from a generated test mod in work/, so the game folder is never written to."""
import collections, csv, math, os, re, struct, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(HERE, 'work'); os.makedirs(WORK, exist_ok=True)
GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'
scale = float(sys.argv[1])
EXE = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, r'..\..\GeneralsGameCode\build\win32\GeneralsMD\Release\generalszh.exe')
TAG = f'x{scale:g}'; ORDER, REPEAT, FPS = 450, 900, 30
# player index: faction, base, battle point. Three armies meet in the north, four in the south, so nobody needs the bridge.
N, SO = (3000, 3500), (2600, 1250)
ARMY = {3: ('America', (1733, 4205), N), 4: ('China', (3196, 4103), N), 5: ('GLA', (4361, 3126), N), 6: ('ChinaTankGeneral', (4426, 1630), SO),
        7: ('ChinaInfantryGeneral', (3095, 539), SO), 8: ('AmericaSuperWeaponGeneral', (1770, 640), SO), 9: ('GLADemolitionGeneral', (460, 1679), SO)}
KIT = {'A': (['AmericaTankCrusader', 'AmericaTankPaladin'], 'AmericaInfantryRanger', 'AmericaVehicleComanche', 'AmericaJetRaptor'),
       'C': (['ChinaTankBattleMaster', 'ChinaTankOverlord'], 'ChinaInfantryRedguard', 'ChinaVehicleHelix', 'ChinaJetMIG'),
       'G': (['GLATankScorpion'], 'GLAInfantryRebel', 'ChinaVehicleHelix', 'ChinaJetMIG')}

def grid(n, step, cx, cy):
    w = max(1, math.ceil(math.sqrt(n * 1.6)))
    return [(cx + (i % w - w / 2) * step, cy + (i // w - n / w / 2) * step) for i in range(n)]

def big(path, files):
    head = 16 + sum(8 + len(k) + 1 for k in files); off = head; idx = b''; body = b''
    for k, v in files.items():
        idx += struct.pack('>II', off, len(v)) + k.encode() + b'\0'; off += len(v); body += v
    open(path, 'wb').write(b'BIGF' + struct.pack('<I', off) + struct.pack('>II', len(files), head) + idx + body)

def original(name):
    f = open(os.path.join(GAME, 'INIZH.big'), 'rb'); f.read(8); n, = struct.unpack('>I', f.read(4)); f.read(4); hit = None
    for _ in range(n):
        o, s = struct.unpack('>II', f.read(8)); b = bytearray()
        while (c := f.read(1)) != b'\0': b += c
        if b.decode('latin1').lower() == name.lower(): hit = (o, s)
    f.seek(hit[0]); return f.read(hit[1]).decode('latin1')

def make_mod():
    ocl = original(r'Data\INI\ObjectCreationList.ini'); pt = original(r'Data\INI\PlayerTemplate.ini'); obj = ''
    for i, (fac, (bx, by), (tx, ty)) in ARMY.items():
        tanks, inf, heli, jet = KIT['A' if fac.startswith('America') else 'C' if fac.startswith('China') else 'G']
        d = math.hypot(tx - bx, ty - by); ux, uy = (tx - bx) / d, (ty - by) / d; at = lambda f, s: (ux * f - uy * s, uy * f + ux * s)
        r = lambda n: round(n * scale); units = []
        units += [(tanks[k % len(tanks)], p) for k, p in enumerate(grid(r(60), 45, *at(430, 0)))]
        units += [(inf, p) for p in grid(r(100), 16, *at(430 + 210 * math.sqrt(scale), 0))]
        units += [(heli, p) for p in grid(r(30), 60, *at(300, 330))] + [(jet, p) for p in grid(r(10), 60, *at(300, -330))]
        ocl += f'\r\nObjectCreationList OCL_Perf{i}\r\n'
        for name, (x, y) in units:
            x = min(max(x, 60 - bx), 4740 - bx); y = min(max(y, 60 - by), 4640 - by)
            ocl += f'  CreateObject\r\n    ObjectNames = {name}\r\n    Offset = X:{x:.0f} Y:{y:.0f} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n'
        ocl += 'End\r\n'
        obj += (f'Object PerfSpawner{i}\r\n  EditorSorting = SYSTEM\r\n  KindOf = NO_COLLIDE IMMOBILE\r\n  Body = InactiveBody ModuleTag_01\r\n  End\r\n'
                f'  Behavior = OCLUpdate ModuleTag_02\r\n    OCL = OCL_Perf{i}\r\n    MinDelay = 1000\r\n    MaxDelay = 1000\r\n  End\r\n'
                f'  Behavior = LifetimeUpdate ModuleTag_03\r\n    MinLifetime = 1500\r\n    MaxLifetime = 1500\r\n  End\r\n  Behavior = DestroyDie ModuleTag_04\r\n  End\r\n'
                f'  Geometry = SPHERE\r\n  GeometryIsSmall = Yes\r\n  GeometryMajorRadius = 1.0\r\nEnd\r\n\r\n')
        pt, n = re.subn(rf'(PlayerTemplate Faction{fac}\b.*?StartingUnit0[^\n]*\n)', lambda m: m[1] + f'  StartingUnit1     = PerfSpawner{i}\r\n', pt, count=1, flags=re.S); assert n == 1, fac
    path = os.path.join(WORK, f'perf_{TAG}.big')
    big(path, {r'Data\INI\ObjectCreationList.ini': ocl.encode('latin1'), r'Data\INI\PlayerTemplate.ini': pt.encode('latin1'), r'Data\INI\Object\PerfSpawner.ini': obj.encode('latin1')}); return path

def replay(path, orders):
    ais = [(0, 2, 1), (1, 3, 2), (2, 4, 3), (3, 8, 4), (4, 9, 5), (5, 5, 6), (6, 12, 7)]
    slots = 'HObserver,0,0,TT,-1,1,-1,-1,1:' + ''.join(f'CH,{c},{f},{p},-1:' for c, f, p in ais); frames = 12000
    info = f'US=1;M=03maps/twilight flame;MC=F0F7E3EB;MS=400412;SD=379456984;C=100;SR=0;SC=0;O=N;S={slots};'
    w = lambda s: s.encode('utf-16le') + b'\0\0'
    b = b'GENREP' + struct.pack('<IIIBB8x', 0, 0, frames, 0, 0) + w('Perf battle') + struct.pack('<8H', 2026, 12, 4, 31, 0, 0, 0, 0) + w('Version 1.04') + w('Mar 10 2005 13:47:03')
    b += struct.pack('<III', 0x10004, 0xa7471e47, 0xfeaae3f3) + info.encode() + b'\0' + b'0\0' + struct.pack('<4i', 2, 2, 0, 30)
    msgs = collections.defaultdict(list)
    for f in range(0, frames, 15): msgs[f].append(struct.pack('<iiB8B', 1092, 3, 4, 6, 1, 1, 3, 0, 1, 7, 1) + struct.pack('<3f3fiii', *N, 0, 0, 0.6545, 1.3, 0, 0, 0))
    for rep in range(6):
        for player, groups in orders.items():
            for g, ids in enumerate(groups):
                f = ORDER + rep * REPEAT + g // 2
                msgs[f].append(struct.pack('<iiB4B?', 1001, player, 2, 2, 1, 3, len(ids), True) + struct.pack(f'<{len(ids)}I', *ids))
                msgs[f].append(struct.pack('<iiB2B3f', 1069, player, 1, 6, 1, *ARMY[player][2], 98.0))
    for f in sorted(msgs): b += b''.join(struct.pack('<i', f) + m for m in msgs[f])
    open(path, 'wb').write(b)

def launch(rep, mod):
    env = dict(os.environ, PATH=GAME + ';' + os.environ['PATH'])
    return subprocess.Popen(f'"{os.path.abspath(EXE)}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{mod}" -loadreplay "{rep}"', cwd=GAME, env=env)

def sampler(p, *a):
    r = subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), *map(str, a)], capture_output=True, text=True); print('  ' + r.stdout.strip().replace('\n', '\n  '), flush=True); return r.returncode

def shot(p, name):
    subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(HERE, 'shot.ps1'), '-Id', str(p.pid), '-Out', os.path.join(WORK, name)], capture_output=True)

def ready(p):   # wait until the match itself is running
    for _ in range(300):
        time.sleep(1)
        if p.poll() is not None: sys.exit(f'game exited with code {p.returncode:#x} while loading')
        r = subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), 'dump', os.path.join(WORK, 'tmp.csv')], capture_output=True, text=True)
        m = re.search(r'logic (\d+) objects (\d+)', r.stdout)
        if m and int(m[1]) > 100 and int(m[2]) > 200: return
    p.kill(); sys.exit('match did not start')

mod = make_mod(); rep = os.path.join(WORK, f'{TAG}.rep'); names = {n for t, *o in KIT.values() for n in (*t, *o)}
print(f'== {TAG}: pass 1, find unit ids', flush=True); replay(rep, {}); p = launch(rep, mod); ready(p); p.kill(); p.wait()
rows = [r for r in csv.DictReader(open(os.path.join(WORK, 'tmp.csv'))) if r['name'] in names and int(r['player']) in ARMY]
print('  units:', len(rows), dict(collections.Counter(r['name'] for r in rows)), flush=True)
orders = {}
for pl in ARMY:
    kinds = collections.defaultdict(list)
    for r in rows:
        if int(r['player']) == pl: kinds[r['name']].append(int(r['id']))
    orders[pl] = [sorted(v)[i:i + 100] for v in kinds.values() for i in range(0, len(v), 100)]
replay(rep, orders); print('== pass 2, measure', flush=True); p = launch(rep, mod)
try:
    ready(p); sampler(p, 'cam', 3)
    print(' idle', flush=True); sampler(p, 'rec', 6, os.path.join(WORK, f'{TAG}_idle.txt'))
    sampler(p, 'ff', ORDER + 5); print(' march', flush=True); shot(p, f'{TAG}_march.png'); sampler(p, 'rec', 15, os.path.join(WORK, f'{TAG}_march.txt'))
    print(' fight', flush=True); sampler(p, 'rec', 15, os.path.join(WORK, f'{TAG}_fight.txt')); shot(p, f'{TAG}_fight.png'); sampler(p, 'dump', os.path.join(WORK, f'{TAG}_fight.csv'))
    if p.poll() is not None: print(f'  GAME EXITED {p.returncode:#x}')
finally:
    if p.poll() is None: p.kill()
