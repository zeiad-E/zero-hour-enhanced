"""Makes a larger copy of a map with the same unit and building sizes.
usage: enlarge.py "<official map name>" <area factor> <out folder>      The game folder is only read."""
import collections, math, os, re, struct, sys
import numpy as np
import mapfile as m
NEAR = 900   # supplies this close to a start position keep their distance to it

RENAME = {}   # ground texture swaps, set by dress.py
def renamed(b, n):
    r = m.R(b); out = b''
    for _ in range(n): q = r.raw(16); t = r.str(); out += q + m.wstr(RENAME.get(t.decode(), t.decode()).encode())
    return out
def classes_names(b, n):
    r = m.R(b); out = []
    for _ in range(n): r.u('iiii'); out.append(r.str().decode())
    return out

def enlarge(name, area, dress=None, theme=None):
    """theme: ground textures (each 8x8 tiles) that replace the ones of the map, later ones cover earlier ones"""
    K = math.sqrt(area)
    names, chunks = m.read(m.from_big(rf'Maps\{name}\{name}.map')); D = {n: (v, d) for n, v, d in chunks}; new = {}
    # --- heights
    r = m.R(D['HeightMapData'][1]); w, h, b, nb = r.u('iiii'); bounds = [r.u('ii') for _ in range(nb)]; r.u('i')
    H = np.frombuffer(r.raw(w * h), 'u1').reshape(h, w).astype(float); W2, H2 = round((w - 2 * b) * K) + 2 * b, round((h - 2 * b) * K) + 2 * b
    gx, gy = (np.arange(W2) - b) / K + b, (np.arange(H2) - b) / K + b
    x0, y0 = np.clip(np.floor(gx).astype(int), 0, w - 2), np.clip(np.floor(gy).astype(int), 0, h - 2); fx, fy = (gx - x0)[None, :], (gy - y0)[:, None]
    A = lambda dy, dx: H[np.ix_(y0 + dy, x0 + dx)]
    N = np.rint(A(0, 0) * (1 - fx) * (1 - fy) + A(0, 1) * fx * (1 - fy) + A(1, 0) * (1 - fx) * fy + A(1, 1) * fx * fy).astype('u1')
    heights = lambda: struct.pack('<iiii', W2, H2, b, nb) + b''.join(struct.pack('<ii', round(x * K), round(y * K)) for x, y in bounds) + struct.pack('<i', W2 * H2) + N.tobytes()
    # --- ground textures
    ver, d = D['BlendTileData']; r = m.R(d); n = r.u('i'); assert ver == 8, ver
    tile, blend, _, _ = (np.frombuffer(r.raw(2 * n), '<i2').reshape(h, w) for _ in range(4)); rb = (w + 7) // 8
    cliff = np.unpackbits(np.frombuffer(r.raw(h * rb), 'u1').reshape(h, rb), axis=1, bitorder='little')[:, :w]
    ntile, nblend, ncliff, nclass = r.u('iiii'); c0 = r.p; classes = []
    for _ in range(nclass): first, cnt, cw, _z = r.u('iiii'); classes.append((first, cnt, cw)); r.str()
    class_bytes = d[c0:r.p]; e0 = r.p; _, ne = r.u('ii')
    for _ in range(ne): r.u('iii'); r.str()
    edge_bytes = d[e0:r.p]; over = [0]
    for _ in range(nblend - 1): over.append(r.u('i')); r.raw(14)
    cls_of = np.zeros(ntile, int)
    for i, (f, c, _) in enumerate(classes): cls_of[f:f + c] = i
    C = cls_of[tile >> 2]; wins = collections.Counter()
    for y, x in zip(*np.nonzero(blend)): wins[cls_of[over[blend[y, x]] >> 2], C[y, x]] += 1
    on_top = lambda a, c: (wins[a, c], a) > (wins[c, a], c)      # does texture a fade over texture c, as in the original
    C = C[np.ix_(y0, x0)].copy(); cl = cliff[np.ix_(y0, x0)]
    def near(mask, corners):
        p = np.pad(mask, 1, mode='edge').astype(int); s = p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]
        return s + (p[:-2, :-2] + p[:-2, 2:] + p[2:, :-2] + p[2:, 2:] if corners else 0)
    best = np.full(C.shape, -1); pick = C.copy()                 # round off the doubled corners
    for i in range(nclass):
        q = near(C == i, True) * 2 + (C == i) * 3; pick = np.where(q > best, i, pick); best = np.maximum(best, q)
    C = pick
    for _ in range(12):                                          # a cell almost surrounded by a covering texture becomes that texture
        changed = 0
        for i in range(nclass):
            M = C == i
            if not M.any(): continue
            hit = ~M & ((near(M, False) > 2) | (near(M, True) > 5)); hit &= np.array([on_top(i, c) for c in range(nclass)])[C]; C[hit] = i; changed += hit.sum()
        if not changed: break
    if theme:
        C[:] = 0; nclass = len(theme); classes = [(64 * i, 64, 8) for i in range(nclass)]; ntile = 64 * nclass; on_top = lambda a, c: a > c
        class_bytes = b''.join(struct.pack('<iiii', *c, 0) + m.wstr(t.encode()) for c, t in zip(classes, theme))
    extra = dress(C, N, cl, b, d, classes_names(class_bytes, nclass), D['ObjectsList'][1], K) if dress else b''; new['HeightMapData'] = heights()
    X, Y = np.meshgrid(np.arange(W2), np.arange(H2)); F = np.array([c[0] for c in classes]); CW = np.array([c[2] for c in classes])
    ndx = lambda c, x, y: ((F[c] + (x // 2) % CW[c] + CW[c] * ((y // 2) % CW[c])) << 2) + 2 * (y & 1) + (x & 1)
    T = ndx(C, X, Y).astype('<i2'); B = np.zeros_like(T); infos = {}
    P = np.pad(C, 1, mode='edge'); edge = np.zeros(C.shape, bool)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): edge |= P[1 + dy:1 + dy + H2, 1 + dx:1 + dx + W2] != C
    for y, x in zip(*np.nonzero(edge)):
        a = C[y, x]; q = P[y:y + 3, x:x + 3]; cand = [(int((q == c).sum()), int(c)) for c in set(q.flat) if c != a and on_top(c, a)]
        if not cand: continue
        c = max(cand)[1]; S = {(dx, dy) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)) if q[1 + dy, 1 + dx] == c}; long = 0
        if len(S) == 2 and len({s[0] == 0 for s in S}) == 2:     # inner corner
            sx, sy = (sum(s[0] for s in S), sum(s[1] for s in S)); long = 1; key = (0, 0, int(sx > 0), int(sx < 0), int(sy < 0))
        else:
            sx, sy = min(S) if S else next((dx, dy) for dx in (-1, 1) for dy in (-1, 1) if q[1 + dy, 1 + dx] == c)
            key = (1, 0, 0, 0, int(sx < 0)) if sy == 0 else (0, 1, 0, 0, int(sy < 0)) if sx == 0 else (0, 0, int(sx > 0), int(sx < 0), int(sy < 0))
        B[y, x] = infos.setdefault((int(ndx(c, x, y)), *key, long), len(infos) + 1)
    assert len(infos) < 16192, len(infos); zero = bytes(2 * W2 * H2)
    new['BlendTileData'] = struct.pack('<i', W2 * H2) + T.tobytes() + B.tobytes() + zero + zero + np.packbits(cl, axis=1, bitorder='little').tobytes() + struct.pack('<iiii', ntile, len(infos) + 1, 1, nclass) + renamed(class_bytes, nclass) + edge_bytes \
        + b''.join(struct.pack('<i6Bii', i[0], *i[1:7], -1, 0x7ADA0000) for i in infos)
    # --- objects, roads, waypoints
    ver, d = D['ObjectsList']; r = m.R(d); objs = []
    while r.p < len(d): i, v, s = r.u('IHi'); objs.append((i, v, r.raw(s)))
    starts = [struct.unpack_from('<ff', o[2]) for o in objs if re.search(rb'Player_\d_Start', o[2])]; out = b''; kept = []
    for i, v, o in objs:
        x, y = struct.unpack_from('<ff', o); nx, ny = x * K, y * K
        if m.R(o, 20).str().startswith(b'Supply'):
            s = min(starts, key=lambda s: math.dist(s, (x, y)))
            if math.dist(s, (x, y)) < NEAR: nx, ny = s[0] * K + x - s[0], s[1] * K + y - s[1]; kept.append((round(nx), round(ny), round(math.dist(s, (x, y)))))
        out += struct.pack('<IHi', i, v, len(o)) + struct.pack('<ff', nx, ny) + o[8:]
    new['ObjectsList'] = out + extra
    # --- script areas and water
    ver, d = D['PolygonTriggers']; r = m.R(d); cnt = r.u('i'); out = struct.pack('<i', cnt); assert ver >= 3
    for _ in range(cnt):
        p = r.p; r.str(); ver >= 4 and r.str(); r.raw(4 + 1 + 1 + 4); k = r.u('i'); out += d[p:r.p]
        for _ in range(k): x, y, z = r.u('iii'); out += struct.pack('<iii', round(x * K), round(y * K), z)
    new['PolygonTriggers'] = out
    d = D['WorldInfo'][1]; key = struct.pack('<I', 3 | next(k for k, v in names.items() if v == 'mapName') << 8); p = d.index(key) + 4; ln, = struct.unpack_from('<H', d, p)
    new['WorldInfo'] = d[:p] + b'\0\0' + d[p + 2 + ln:]          # no name tag, so the lobby shows the file name
    print(f'{name}: {w - 2 * b}x{h - 2 * b} -> {W2 - 2 * b}x{H2 - 2 * b} cells, {len(infos)} blends, {(B != 0).sum()} blended cells, supplies kept near a base: {kept}')
    return m.table(names) + b''.join(m.chunk(names, n, v, new.get(n, d)) for n, v, d in chunks), N

if __name__ == '__main__':
    name, area, folder = sys.argv[1:]; new_name = f'{name} x{area}'; data, _ = enlarge(name, float(area)); p = os.path.join(folder, new_name); os.makedirs(p, exist_ok=True)
    open(os.path.join(p, new_name + '.map'), 'wb').write(data)
    for src, dst in ((f'{name}.tga', new_name + '.tga'), (f'{name}.str', new_name + '.str'), ('map.ini', 'map.ini')):
        try: extra = m.from_big(rf'Maps\{name}\{src}')
        except FileNotFoundError: continue
        open(os.path.join(p, dst), 'wb').write(extra)
    print(p, len(data))
