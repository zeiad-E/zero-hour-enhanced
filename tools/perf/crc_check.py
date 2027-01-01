"""State fingerprints without a window. usage: crc_check.py <replay> <mod.big|-> <last frame> <exe> <out.txt>
Plants a zero CRC every 10 frames, so the game prints its own CRC (all objects, random seed, partition) for each one."""
import os, re, struct, subprocess, sys, time
rep, mod, last, exe, out = sys.argv[1:]; last = int(last); STEP = 10; SIZE = [4, 4, 1, 4, 4, 4, 12, 8, 16, 4, 2]
GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'
b = open(rep, 'rb').read(); i = b.index(b'US=1;'); e = b.index(b'\0', i); body = b.index(b'\0', e + 1) + 1 + 16
head = b[:i] + b[i:e].replace(b'C=100;', b'C=%d;' % STEP) + b[e:body]
crc = lambda f: struct.pack('<iiiBBBi', f, 1095, 2, 1, 0, 1, 0)
msgs = {f: [crc(f)] for f in range(STEP, last, STEP)}; p = body
while p < len(b):
    q = p; f, t, pl, n = struct.unpack_from('<iiiB', b, p); p += 13; pairs = [struct.unpack_from('BB', b, p + 2 * k) for k in range(n)]; p += 2 * n + sum(SIZE[a] * c for a, c in pairs)
    if f < last and t != 1092: msgs.setdefault(f, []).append(b[q:p])
r = os.path.abspath(out)[:-4] + '.rep'; open(r, 'wb').write(head + b''.join(m for f in sorted(msgs) for m in msgs[f]))
t0 = time.time()
cmd = f'"{os.path.abspath(exe)}" -headless -ignoreReplaySyncErrors -setCwd "{GAME}"' + ('' if mod == '-' else f' -mod "{os.path.abspath(mod)}"') + f' -replay "{r}"'
x = subprocess.run(cmd, cwd=GAME, env=dict(os.environ, PATH=GAME + ';' + os.environ['PATH']), capture_output=True, text=True)
c = re.findall(r'Frame (\d+) \(ignored\) InGame:(\w+)', x.stdout); open(out, 'w').write(''.join(f'{a} {v}\n' for a, v in c))
print(os.path.basename(out), 'exit', x.returncode, 'fingerprints', len(c), 'last', c[-1:] , f'{time.time()-t0:.0f}s', '' if c else x.stdout[-600:])
