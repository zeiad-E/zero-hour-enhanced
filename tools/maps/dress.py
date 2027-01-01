"""Trial: adds forests, villages and ground variety to an enlarged map, and keeps the bases and the ways open.
usage: dress.py "<official map name>" <area factor> <out folder> [seed] [oasis|green] [sunset]"""
import collections, math, os, re, struct, sys
import numpy as np
import mapfile as m, enlarge as en
TREES = ['TreeDogwood2', 'TreeDogwood3', 'TreeDogwood4', 'TreeDogwood5', 'TreeDogwood7', 'TreeDogwood8', 'TreeOak1']; BUSH = ['Bush01', 'Bush03', 'Bush11', 'DesertShrub01', 'DesertShrub04', 'DesertShrub08']
FOREST, SHRUB, BASE, SPOT, NTREE, NBUSH, VILLAGES = .24, .42, 95, 22, 2700, 700, 5   # shares of the map, cells kept free around bases and points of interest, counts
LOOKS = {'oasis': {'GrassMediumType36': 'GrassMediumType32'},
         'green': {'GrassMediumType36': 'GrassMediumType30', 'SandMediumType12Grassy': 'GrassMediumType34', 'SandMediumType6': 'GrassMediumType32', 'DirtMediumType10': 'DirtMediumType3', 'SandMediumType10': 'GrassMediumType34', 'SandMediumType8': 'GrassMediumType22', 'SandMediumType5b': 'GrassMediumType32', 'SandMediumType7Grassy': 'GrassMediumType34'}}
def objects(d):
    r = m.R(d)
    while r.p < len(d): i, v, s = r.u('IHi'); yield i, v, r.raw(s)
def kinds(f): return set(re.findall(r'(?m)^Object(?:Reskin)? (\S+)', m.from_big(rf'Data\INI\Object\{f}.ini').decode('latin1')))
def blur(a, s):
    f = np.exp(-2 * (math.pi * s) ** 2 * (np.fft.fftfreq(a.shape[0])[:, None] ** 2 + np.fft.fftfreq(a.shape[1])[None, :] ** 2)); return np.fft.ifft2(np.fft.fft2(a) * f).real
def village(src, want, rad=33):
    """the closest group of buildings on an official map, as (name, dx, dy, z, angle)"""
    names, ch = m.read(m.from_big(rf'Maps\{src}\{src}.map')); d = {n: x for n, v, x in ch}['ObjectsList']; rad *= 10
    O = [(m.R(o, 20).str().decode('latin1'), *struct.unpack_from('<ffffi', o)) for _, _, o in objects(d)]; B = [o for o in O if re.match(want, o[0])]; near = lambda c: [o for o in O if math.hypot(o[1] - c[1], o[2] - c[2]) < rad]
    score = lambda c: sum(1 for o in B if math.hypot(o[1] - c[1], o[2] - c[2]) < rad); out = []
    for c in sorted(B, key=score, reverse=True):
        if score(c) < 5 or any(math.hypot(c[1] - q[1], c[2] - q[2]) < 2 * rad for q in out): continue
        out.append(c)
        if len(out) == 3: break
    ok = (kinds('CivilianBuilding') | kinds('CivilianProp')) - {'SupplyDock', 'SupplyPileSmall'}
    return [[(n, x - c[1], y - c[2], z, a) for n, x, y, z, a, fl in near(c) if n in ok and fl == 0 and not re.search('Bridge|Supply|Tech|Light[A-Z]{3}', n)] for c in out]
def dresser(seed, info):
    rng = np.random.default_rng(seed)
    def dress(C, H, cliff, b, _, names, old, K):
        h, w = C.shape; Y, X = np.mgrid[:h, :w]; cls = {n: i for i, n in enumerate(names)}; objs = list(objects(old)); nm = lambda o: m.R(o, 20).str().decode('latin1')
        pos = lambda o: [v * K / 10 + b for v in struct.unpack_from('<ff', o)]; starts = [pos(o) for _, _, o in objs if re.search(rb'Player_\d_Start', o)]
        spots = [pos(o) for _, _, o in objs if re.match('Supply|Tech|.*Road|.*Bridge|WoodTower|Quonset', nm(o))]
        free = np.ones(C.shape, bool)
        for x, y in starts: free &= np.hypot(X - x, Y - y) > BASE
        for x, y in spots: free &= np.hypot(X - x, Y - y) > SPOT
        z = H.astype(float); steep = np.hypot(*np.gradient(blur(z, 1.5))) > 2.2; bad = blur((cliff.astype(bool) | steep).astype(float), 1.5) > .15; free &= ~bad
        inside = (X > b + 6) & (X < w - b - 7) & (Y > b + 6) & (Y < h - b - 7); free &= inside
        sites = []; flat = blur(z * z, 12) - blur(z, 12) ** 2
        cost = np.where(free, flat, 1e9)
        for x, y in starts + spots: cost[np.hypot(X - x, Y - y) < (BASE + 15 if [x, y] in starts else 42)] = 1e9
        for x, y in ((b, None), (w - b, None)): cost[np.abs(X - x) < 75] = 1e9
        for y in (b, h - b): cost[np.abs(Y - y) < 75] = 1e9
        for _ in range(VILLAGES):
            y, x = np.unravel_index(np.argmin(cost + rng.random(cost.shape) * .5), cost.shape)
            if cost[y, x] > 60: break
            sites.append((int(x), int(y))); cost[np.hypot(X - x, Y - y) < 110] = 1e9
        for x, y in sites: free &= np.hypot(X - x, Y - y) > 38
        noise = blur(rng.standard_normal(C.shape), 13); noise /= noise.std(); noise += .35 * (lambda q: q / q.std())(blur(rng.standard_normal(C.shape), 3)); lev = lambda share: np.quantile(noise[inside], 1 - share)
        paint = lambda mask, n: C.__setitem__(mask & ~bad, cls[n])
        v = np.zeros(C.shape)
        for x, y in sites: v = np.maximum(v, 1 - np.hypot(X - x, Y - y) / 40)
        forest = free & (noise > lev(FOREST)); paint(free & (noise > lev(SHRUB)), 'SandMediumType12Grassy'); paint(blur(forest.astype(float), 2) > .4, 'GrassMediumType36'); paint(v + .12 * noise > .25, 'DirtMediumType10')
        if info.get('rocks'):                                      # slope blending: stones gather under the slopes, scree on the steep ground
            g = np.hypot(*np.gradient(blur(z, 1.5))) + .25 * noise; foot = blur((cliff.astype(bool) | steep).astype(float), 3.5)
            m1 = inside & ~cliff.astype(bool) & ((g > 1.5) | (foot + .06 * noise > .22)); C[m1] = cls[info['rocks']]; print('stony ground %.1f%%' % (100 * m1.mean()))
        make = {}
        for i, ver, o in objs:
            n = nm(o)
            if n in ('TreeDogwood8', 'QuonsetHut01'): make[n] = (i, ver, o[22 + len(n):])
        def add(like, n, x, y, z_, a):
            i, ver, rest = make[like]; o = struct.pack('<ffffi', x, y, z_, a, 0) + m.wstr(n.encode()) + rest; return struct.pack('<IHi', i, ver, len(o)) + o
        out = []; taken = set()
        def scatter(mask, count, kind, gap):
            ys, xs = np.nonzero(mask); k = 0
            for j in rng.permutation(len(xs) * 1)[:count * 12]:
                x, y = (xs[j] - b + rng.random()) * 10, (ys[j] - b + rng.random()) * 10; c = (int(x // gap), int(y // gap))
                if any((c[0] + p, c[1] + q) in taken for p, q in ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1))): continue
                taken.add(c); out.append(add('TreeDogwood8', str(rng.choice(kind)), x, y, 0, rng.random() * 6.28)); k += 1
                if k == count: break
            return k
        nt = scatter(forest, NTREE, TREES, 17); nb = scatter(free & (noise > lev(.55)) & ~forest, NBUSH, BUSH, 18); nv = 0; groups = info['groups']
        for k, (x, y) in enumerate(sites):
            for n, dx, dy, z_, a in groups[k % len(groups)]: out.append(add('QuonsetHut01', n, (x - b) * 10 + dx, (y - b) * 10 + dy, z_, a)); nv += 1
        info.update(sites=[((x - b) * 10, (y - b) * 10) for x, y in sites], forest=forest, sample=[((x - b) * 10, (y - b) * 10) for x, y in [tuple(np.argwhere(forest)[rng.integers(forest.sum())][::-1])]])
        fb = blur(forest.astype(float), 12); q = np.unravel_index(np.argmax(fb), fb.shape); info['densest'] = ((q[1] - b) * 10, (q[0] - b) * 10)
        info['open'] = 1 - (forest | (v > 0))[inside].mean(); print('trees', nt, 'bushes', nb, 'villages', len(sites), 'objects in them', nv, 'open ground %.0f%%' % (100 * info['open']), 'sites', info['sites'], 'densest forest', info['densest'])
        return b''.join(out)
    return dress
def relight(data):
    """golden hour: low warm sun, blue light from the sky on the shaded side (afternoon slot, the one the map uses)"""
    names, ch = m.read(data); out = m.table(names); sun = (.31, .28, .29, 1., .87, .62, -.84, -.27, -.47); sky = (0, 0, 0, .24, .28, .46, .76, .55, -.34); side = (0, 0, 0, .18, .14, .14, .50, -.80, -.33)
    for n, v, d in ch:
        if n == 'GlobalLighting': d = d[:4 + 216] + b''.join(struct.pack('<9f', *l) for l in (sun, sun, sky, side, sky, side)) + d[4 + 432:]
        out += m.chunk(names, n, v, d)
    return out
if __name__ == '__main__':
    name, area, folder = sys.argv[1:4]; seed = int(sys.argv[4]) if len(sys.argv) > 4 else 7; look = sys.argv[5] if len(sys.argv) > 5 else 'oasis'; en.RENAME.update(LOOKS[look]); sunset = len(sys.argv) > 6; info = {'rocks': 'DirtMediumType10' if sunset else None, 'groups': village('sand serpent', 'Mogadishu|Stan')[:2] + village('md_usa02', 'Mogadishu|Stan')[2:3]}; print([(len(g), collections.Counter(o[0] for o in g).most_common(6)) for g in info['groups']])
    data, _ = en.enlarge(name, float(area), dresser(seed, info)); data = relight(data) if sunset else data; new = f'{name} x{area} {look}' + ' sunset' * sunset; p = os.path.join(folder, new); os.makedirs(p, exist_ok=True); open(os.path.join(p, new + '.map'), 'wb').write(data); open(os.path.join(p, new + '.tga'), 'wb').write(m.from_big(rf'Maps\{name}\{name}.tga')); print(p, len(data))
