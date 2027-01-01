"""Zone numbers the pathfinder hands out on a map (counts only ground and cliff cells). usage: zones.py <map file or official name>..."""
import sys, numpy as np, mapfile as m
def count(b):
    _, ch = m.read(b); D = {n: d for n, _, d in ch}; r = m.R(D['HeightMapData']); w, h, bd, nb = r.u('iiii'); bs = [r.u('ii') for _ in range(nb)]
    X, Y = max(x for x, _ in bs), max(y for _, y in bs); rb = (w + 7) // 8; r = m.R(D['BlendTileData']); n = r.u('i'); r.raw(8 * n)
    c = np.unpackbits(np.frombuffer(r.raw(h * rb), 'u1').reshape(h, rb), axis=1, bitorder='little')[bd:bd + Y, bd:bd + X]; raw = 0; joined = 0
    for y0 in range(0, Y, 10):
        for x0 in range(0, X, 10):
            t = c[y0:y0 + 10, x0:x0 + 10]; z = np.zeros(t.shape, int); par = {}; k = 0
            def f(a):
                while par[a] != a: a = par[a]
                return a
            for j in range(t.shape[0]):
                for i in range(t.shape[1]):
                    near = [z[q] for q in ((j, i - 1), (j - 1, i)) if min(q) >= 0 and t[q] == t[j, i]]
                    if not near: k += 1; par[k] = k; z[j, i] = k
                    else:
                        z[j, i] = near[0]
                        if len(near) == 2: par[f(near[1])] = f(near[0])
            raw += k; joined += sum(par[a] == a for a in par)
    return X, Y, raw, joined
if __name__ == '__main__':
    for a in sys.argv[1:]: print(a, *count(open(a, 'rb').read() if a.endswith('.map') else m.from_big(rf'Maps\{a}\{a}.map')))
