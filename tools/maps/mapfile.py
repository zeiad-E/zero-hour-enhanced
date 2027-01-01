"""Reads and writes Generals .map files (read-only on the game folder)."""
import glob, os, struct
GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'

def from_big(name):
    for p in glob.glob(os.path.join(GAME, '*.big')):
        f = open(p, 'rb'); f.seek(8); n, = struct.unpack('>I', f.read(4)); f.read(4); hit = None
        for _ in range(n):
            o, s = struct.unpack('>II', f.read(8)); b = bytearray()
            while (c := f.read(1)) != b'\0': b += c
            if b.decode('latin1').lower() == name.lower(): hit = o, s
        if hit: f.seek(hit[0]); return f.read(hit[1])
    raise FileNotFoundError(name)

def unpack(b):  # EAR header, then RefPack
    if b[:4] != b'EAR\0': return b
    size, = struct.unpack('<I', b[4:8]); p = 8; h = struct.unpack('>H', b[p:p+2])[0]; p += 2; n = 4 if h & 0x8000 else 3
    if h & 0x100: p += n
    p += n; o = bytearray()
    while True:
        a = b[p]
        if a < 0x80: c = b[p+1]; p += 2; lit = a & 3; ln = ((a >> 2) & 7) + 3; d = ((a & 0x60) << 3) + c + 1
        elif a < 0xC0: c, e = b[p+1], b[p+2]; p += 3; lit = c >> 6; ln = (a & 63) + 4; d = ((c & 63) << 8) + e + 1
        elif a < 0xE0: c, e, g = b[p+1:p+4]; p += 4; lit = a & 3; ln = ((a & 12) << 6) + g + 5; d = ((a & 16) << 12) + (c << 8) + e + 1
        elif a < 0xFC: p += 1; lit = ((a & 31) + 1) * 4; ln = 0
        else: p += 1; lit = a & 3; o += b[p:p+lit]; break
        o += b[p:p+lit]; p += lit
        for _ in range(ln): o.append(o[-d])
    assert len(o) == size, (len(o), size); return bytes(o)

class R:
    def __init__(s, b, p=0): s.b = b; s.p = p
    def u(s, f): v = struct.unpack_from('<' + f, s.b, s.p); s.p += struct.calcsize('<' + f); return v if len(v) > 1 else v[0]
    def raw(s, n): v = s.b[s.p:s.p+n]; s.p += n; return v
    def str(s): return s.raw(s.u('H'))
wstr = lambda t: struct.pack('<H', len(t)) + t

def read(b):
    b = unpack(b); assert b[:4] == b'CkMp'; r = R(b, 4); names = {}
    for _ in range(r.u('i')): k = r.raw(r.u('B')); names[r.u('I')] = k.decode()
    chunks = []
    while r.p < len(b): i, v, s = r.u('IHi'); chunks.append((names[i], v, r.raw(s)))
    return b[:r.p] and names, chunks

def table(names): return b'CkMp' + struct.pack('<i', len(names)) + b''.join(bytes([len(v)]) + v.encode() + struct.pack('<I', k) for k, v in names.items())
def chunk(names, name, ver, data): return struct.pack('<IHi', next(k for k, v in names.items() if v == name), ver, len(data)) + data
