"""Writes a synthetic Zero Hour replay: an observer plus seven Brutal AIs, with a scripted camera.
usage: make_replay.py out.rep map minutes x,y,zoom[,minute] ..."""
import struct, sys
MAPS = {'twilight': ('maps/twilight flame', 4042777579, 400412), 'whiteout': ('maps/whiteout', 2643984891, 217005),
        'avalanche': ('maps/fortress avalanche', 1539830094, 218664), 'dragon': ('maps/iron dragon', 1698804579, 306186)}
CAMERA, FPS = 1092, 30          # MSG_SET_REPLAY_CAMERA, logic frames per second
out, name, minutes = sys.argv[1], sys.argv[2], float(sys.argv[3])
cams = [tuple(map(float, c.split(','))) for c in sys.argv[4:]]
path, crc, size = MAPS[name]
# colour, faction, start position, team (-1 = free for all)
ais = [(0, 2, 1), (1, 3, 2), (2, 4, 3), (3, 8, 4), (4, 9, 5), (5, 5, 6), (6, 12, 7)]
slots = 'HObserver,0,0,TT,-1,1,-1,-1,1:' + ''.join(f'CH,{c},{f},{p},-1:' for c, f, p in ais)
info = f'US=1;M=03{path};MC={crc:X};MS={size};SD=379456984;C=100;SR=0;SC=50000;O=N;S={slots};'
w = lambda s: s.encode('utf-16le') + b'\0\0'
frames = int(minutes * 60 * FPS)
b = b'GENREP' + struct.pack('<IIIBB8x', 0, 0, frames, 0, 0) + w('Perf battle') + struct.pack('<8H', 2026, 12, 4, 31, 0, 0, 0, 0)
b += w('Version 1.04') + w('Mar 10 2005 13:47:03') + struct.pack('<III', 0x10004, 0xa7471e47, 0xfeaae3f3)
b += info.encode() + b'\0' + b'0\0' + struct.pack('<4i', 2, 2, 0, 30)
def cam(f, x, y, zoom):
    return struct.pack('<iiiB8B', f, CAMERA, 0, 4, 6, 1, 1, 3, 0, 1, 7, 1) + struct.pack('<3f3fiii', x, y, 0, 0, 0, zoom, 0, 0, 0)
for f in range(0, frames, 15):
    c = [c for c in cams if len(c) < 4 or c[3] * 60 * FPS <= f][-1]
    b += cam(f, *c[:3])
open(out, 'wb').write(b)
print(out, len(b), 'bytes', info)
