"""Packs a map from out/ as a test mod plus a replay with seven AI players, so nothing is written to the user's folders. usage: testmap.py "<map>" <minutes> [x,y,zoom[,minute]]..."""
import math, os, re, struct, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapfile as m
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, '..', 'perf', 'work'); name, minutes, cams = sys.argv[1], float(sys.argv[2]), [tuple(map(float, c.split(','))) for c in sys.argv[3:]] or [(0, 0, 1)]
folder = os.path.join(HERE, 'out', name); mp = open(os.path.join(folder, name + '.map'), 'rb').read(); names, ch = m.read(mp); D = {n: d for n, _, d in ch}
w, h, b, _ = struct.unpack_from('<iiii', D['HeightMapData']); r = m.R(D['ObjectsList']); start = {}; sup = []
while r.p < len(r.b):
    r.u('IHi'); o = r.p; s = struct.unpack_from('<i', r.b, o - 4)[0]; x, y = struct.unpack_from('<ff', r.b, o); t = r.b[o:o + s]; r.p = o + s; k = re.search(rb'Player_(\d)_Start', t)
    if k: start[int(k[1])] = x, y
    elif m.R(t, 20).str().startswith(b'Supply'): sup.append((x, y))
enc = ''.join(c if c.isalnum() else f'_{ord(c):02X}' for c in f'maps\\{name}\\{name}.map'.lower())
cache = m.from_big(r'Maps\MapCache.ini').decode('latin1') + f'\r\nMapCache {enc}\r\n  fileSize = {len(mp)}\r\n  fileCRC = 12345678\r\n  timestampLo = 1\r\n  timestampHi = 1\r\n  isOfficial = yes\r\n  isMultiplayer = yes\r\n  numPlayers = {len(start)}\r\n' \
    f'  extentMin = X:0.00 Y:0.00 Z:0.00\r\n  extentMax = X:{(w - 2 * b) * 10}.00 Y:{(h - 2 * b) * 10}.00 Z:0.00\r\n  nameLookupTag = MAP:KandaharHighlands\r\n  InitialCameraPosition = X:0.00 Y:0.00 Z:0.00\r\n' \
    + ''.join(f'  Player_{k}_Start = X:{x:.2f} Y:{y:.2f} Z:0.00\r\n' for k, (x, y) in sorted(start.items())) + ''.join(f'  supplyPosition = X:{x:.2f} Y:{y:.2f} Z:0.00\r\n' for x, y in sup) + 'END\r\n'
files = {rf'Maps\{name}\{f}': open(os.path.join(folder, f), 'rb').read() for f in os.listdir(folder)}; files[r'Maps\MapCache.ini'] = cache.encode('latin1')
looks = os.path.join(HERE, 'out', 'ZHLooks.big')
if b'ZH' in files.get(rf'Maps\{name}\map.ini', b''):                # the textures that map.ini names
    q = open(looks, 'rb').read(); p = 16
    for _ in range(struct.unpack_from('>I', q, 8)[0]): o, s = struct.unpack_from('>II', q, p); e = q.index(b'\0', p + 8); k = q[p + 8:e].decode(); p = e + 1; files[k] = q[o:o + s]
tag = name.replace(' ', '_').lower(); head = 16 + sum(9 + len(k) for k in files); off = head; idx = body = b''
for k, v in files.items(): idx += struct.pack('>II', off, len(v)) + k.encode() + b'\0'; off += len(v); body += v
open(os.path.join(W, tag + '.big'), 'wb').write(b'BIGF' + struct.pack('<I', off) + struct.pack('>II', len(files), head) + idx + body)
src = open(os.path.join(HERE, '..', 'perf', 'twilight.rep'), 'rb').read(); i = src.index(b'US='); e = src.index(b'\0', i); body = src.index(b'\0', e + 1) + 17
info = re.sub(rb'M=03[^;]*;MC=[^;]*;MS=\d+;', f'M=03maps/{name.lower()};MC={12345678:X};MS={len(mp)};'.encode(), src[i:e]); frames = int(minutes * 1800); out = src[:i] + info + src[e:body]
for f in range(0, frames, 5):
    x, y, z = [c for c in cams if len(c) < 4 or c[3] * 1800 <= f][-1][:3]; out += struct.pack('<iiiB8B', f, 1092, 0, 4, 6, 1, 1, 3, 0, 1, 7, 1) + struct.pack('<3f3fiii', x, y, 0, 0, 0.6545, z, 0, 0, 0)
open(os.path.join(W, tag + '.rep'), 'wb').write(out); print(tag, info[:120], sorted(start.items()))
