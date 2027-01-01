"""Six maps with the looks of the user's pictures, on the enlarged Twilight Flame. usage: [AREA=1.5] themes.py <out folder> [theme...]
Ground comes from ground.py; trees are official models with recoloured pictures. Textures go into one .big that is loaded with -mod."""
from concurrent.futures import ProcessPoolExecutor
import io, math, os, re, struct, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import mapfile as m, enlarge as en, dress as ds, relief
HERE = os.path.dirname(os.path.abspath(__file__)); BASE, AREA = 'Twilight Flame', float(os.environ.get('AREA', 2)); FORD = math.sqrt(AREA / 2); PARTS = ['open', 'open2', 'floor', 'slope']
NATURE = m.from_big(r'Data\INI\Object\NatureProp.ini').decode('latin1')
DRAWTAG = re.search(r'(?m)^\s*Draw\s*=\s*\S+\s+(\S+)', m.from_big(r'Data\INI\Default\Object.ini').decode('latin1'))[1]
def water(c, depth=7, clear=.88):   # colour of deep water; the bottom shows through less and less down to `depth`
    return 'StandingWaterTexture = ZHWater.tga\n  StandingWaterColor = R:%d G:%d B:%d\n  TransparentWaterMinOpacity = %s\n  TransparentWaterDepth = %s\n  RadarWaterColor = R:%d G:%d B:%d' % (*c, clear, depth, *(min(255, int(v * 1.5 + 25)) for v in c))
# light: ambient, sun colour, sun direction, blue sky fill, side fill.  trees: official names or (official name, hue shift, saturation, brightness)
T = {
 'green': dict(name='ZH Green Valley', water=water((22, 66, 70)), calm=.45, seed=11, light=((.34, .35, .34), (1., .94, .78), (-.72, -.30, -.62), (.12, .14, .20), (.12, .12, .10)), village=('Heartland Shield', 'German|Chalet'), forest=.26,
    trees=[('TreeOak01', 0, .9, .85), ('TreeOak02', 0, .9, .85), ('TreeDogwood8', 0, 1.1, 1.1), ('TreeDogwood7', 0, 1.1, 1.0), ('TreeOak1', .03, .9, .95), ('TreeDogwood2', 0, 1, 1), ('TreeCypress01', 0, 1, 1)], bush=[('Bush03', .05, .7, .8), ('DesertShrub04', .06, 1.5, .8), ('Bush11', .04, 1.1, .9)]),
 'dry': dict(name='ZH Dry Hills', water=water((26, 84, 88)), lakes=4, seed=7, light=((.33, .30, .30), (1., .87, .64), (-.80, -.27, -.52), (.24, .28, .42), (.16, .13, .12)), village=('sand serpent', 'Mogadishu|Stan'), forest=.20,
    trees=[('TreeDogwood2', 0, .8, .95), ('TreeDogwood3', 0, .8, .9), ('TreeDogwood4', 0, .9, 1), ('TreeDogwood5', 0, .8, 1), ('TreeDogwood8', -.03, .8, .95), ('TreeOak1', -.02, .75, .85)], bush=['DesertShrub01', 'DesertShrub04', 'DesertShrub08', 'Bush11']),
 'lava': dict(name='ZH Lava Fields', shade=.46, volcano=True, wet=(255, 120, 20), water='StandingWaterTexture = ZHLava.tga\n  StandingWaterColor = R:0 G:0 B:0\n  TransparentWaterMinOpacity = 1.0\n  TransparentWaterDepth = 1.0\n  RadarWaterColor = R:255 G:110 B:20', seed=23, light=((.50, .45, .43), (.60, .50, .44), (-.72, -.30, -.62), (.30, .12, .04), (.34, .14, .05)), village=('sand serpent', 'Mogadishu|Stan'), health=20, road='GravelRoad', forest=.16,
    trees=[('TreeDogwood8', -.10, .45, .38), ('TreeOak1', -.04, .45, .42), ('TreeDogwood2', -.02, .5, .45), ('TreeFir01', 0, .2, .32), 'TreeBurnedStump', ('TreeOakFall5', 0, .1, .35)], bush=[('Bush11', -.05, .3, .35), ('DesertShrub04', 0, .3, .35)], props=['BurntCarHulk', 'BurntTruckHulk', 'BurntRubble01', 'BurntRubble02'], nprops=60,
    weather='SnowTexture = ZHEmber.tga\n SnowBoxDensity = 0.35\n SnowAmplitude = 9.0\n SnowVelocity = 2.5\n SnowPointSize = 0.8'),
 'swamp': dict(name='ZH Swamp', shade=.46, wet=(62, 66, 44), seed=31, light=((.46, .48, .44), (.64, .64, .52), (-.60, -.30, -.74), (.14, .17, .18), (.08, .10, .08)), road='DirtRoad3', village=None, forest=.30, ponds=26,
    trees=[('TreeWillow01', .02, 1.1, .85), ('TreeWillow02', 0, .9, .85), ('TreeCypress01', 0, 1, .85), ('TreeCypress02', 0, 1, .85), ('TreeOak01', 0, .8, .72), ('TreeDogwood8', .02, 1.2, .95), ('TreeDogwood7', .02, 1.1, .9)], bush=[('DesertShrub04', .08, 1.9, .75), ('DesertShrub04', .05, 1.6, .9), ('Bush03', .05, .8, .7)],
    water=water((58, 62, 36), 4, .94)),
 'war': dict(name='ZH War Zone', water=water((44, 58, 60), 5, .92), shade=.44, seed=43, light=((.45, .45, .46), (.68, .65, .62), (-.70, -.32, -.64), (.12, .13, .16), (.10, .10, .10)), village=('sand serpent', 'Mogadishu|Stan'), health=25, road='GravelRoad', forest=.18,
    trees=[('TreeDogwood8', -.10, .55, .72), ('TreeOak1', -.03, .5, .72), ('TreeDogwood2', -.02, .5, .75), ('TreeFir01', 0, .45, .7), ('TreeOakFall5', 0, .2, .7), ('TreeDogwood3', 0, .45, .8), 'TreeBurnedStump'], bush=[('Bush11', -.05, .4, .7), ('DesertShrub04', 0, .5, .75), 'DesertShrub08'], props=['CementChunks01', 'CementChunks02', 'BurntCarHulk', 'BurntTruckHulk', 'BurntRubble01', 'BurntRubble02', 'BrokenWallPiece04', 'BrokenWallPiece05'], nprops=130,
    weather='SnowTexture = ZHAsh.tga\n SnowBoxDensity = 0.25\n SnowVelocity = 2.0\n SnowPointSize = 0.6'),
 'snow': dict(name='ZH Snow', water=water((26, 70, 92)), seed=59, light=((.44, .50, .62), (.84, .80, .74), (-.72, -.36, -.58), (.10, .14, .24), (.06, .08, .12)), road='DirtRoadSnow', village=('Bitter Winter', 'German|Chalet'), forest=.24, snowy=True, flat=.60, bright=.86,
    trees=['TreeFir06Snow', 'TreeFir08Snow', 'TreeFir10Snow', 'TreeSpruce03Snow', 'TreeSpruce04Snow', 'TreeOak01Snow'], bush=['Bush12Snow', 'Bush13Snow', 'Bush14Snow', 'DesertShrub11'], weather='SnowBoxDensity = 0.8\n SnowVelocity = 7.0\n SnowAmplitude = 7.0')}
def tga(im):
    a = np.asarray(im)[::-1]; n = a.shape[2]; a = a[..., [2, 1, 0, 3][:n]]; return struct.pack('<BBBHHBHHHHBB', 0, 0, 2, 0, 0, 0, 0, 0, im.width, im.height, 8 * n, 8 if n == 4 else 0) + a.tobytes()
def dither(a):
    """the game keeps 5 bits per colour, so the lost part is spread over the neighbours (the texture repeats, so does the noise)"""
    n = np.random.default_rng(1).random(a.shape[:2]); n = n - np.roll(n, 1, 0) * .5 - np.roll(n, 1, 1) * .5; n = (np.argsort(np.argsort(n.ravel())) / n.size).reshape(n.shape); return np.clip(a + n[..., None] * 8, 0, 255)
def ground_light(t):
    """the ground gets a lower sun and less light from all sides than the objects, so slopes, hollows and shadows show; flat ground is then `flat` bright
    and there is room left for slopes that face the sun. returns sun, two fills, and the colour of flat ground"""
    amb, sun, d, sky, side = map(np.array, t['light']); F, part, low = t.get('flat', .64), t.get('shade', .36), t.get('low', .52); hue = lambda c: c / c.mean()
    d = np.array([-.58, -.70, 0.]); h = math.sqrt(1 - low * low) / math.hypot(d[0], d[1])
    a, s, k = hue(amb) * F * part * .8, hue(sun) * F * (1 - part) / low, hue(sky) * F * part * .2 / .34; flat = a + s * low + k * .34; return (*a, *s, d[0] * h, d[1] * h, -low), (0, 0, 0, *k, .76, .55, -.34), (0,) * 6 + (.50, -.80, -.33), flat
def recolour(tex, h, s, v):
    im = Image.open(io.BytesIO(m.from_big('art\\terrain\\' + tex) if exists('art\\terrain\\' + tex) else m.from_big('art\\textures\\' + tex[:-3] + 'dds'))).convert('RGBA'); im = im.resize((128, 128), Image.LANCZOS) if im.width < 128 else im
    a = np.asarray(im).astype(float) / 255; mx, mn = a[..., :3].max(-1), a[..., :3].min(-1); hsv = np.asarray(im.convert('RGB').convert('HSV')).astype(float); hsv[..., 0] = (hsv[..., 0] + h * 255) % 256; hsv[..., 1] = np.clip(hsv[..., 1] * s, 0, 255); hsv[..., 2] = np.clip(hsv[..., 2] * v, 0, 255)
    rgb = np.asarray(Image.fromarray(hsv.astype('u1'), 'HSV').convert('RGB')); return Image.fromarray(np.dstack([rgb, np.clip((a[..., 3] - .5) * 2.2 + .5, 0, 1) * 255]).astype('u1'), 'RGBA')
_files = {}
def exists(p):
    try: _files[p] = _files.get(p) or m.from_big(p); return True
    except FileNotFoundError: return False
def plants(key, files):
    """ini text for the recoloured trees, and the names to place"""
    ini = ''; out = {}
    for kind in ('trees', 'bush'):
        L = []
        for i, t in enumerate(T[key][kind]):
            if isinstance(t, str): L.append(t); continue
            n, h, s, v = t; body = re.search(rf'(?ms)^Object(?:Reskin)? {n}\b.*?^End\b', NATURE)[0]; new = f'ZH{key.title()}{kind.title()}{i}'; tex = re.search(r'TextureName\s*=\s*(\S+)', body)[1]
            files[f'Art\\Terrain\\{new}.tga'] = tga(recolour(tex.lower(), h, s, v)); p = re.match(r'ObjectReskin \S+ (\S+)', body); base = re.search(rf'(?ms)^Object {p[1]}\b.*?^End\b', NATURE)[0] if p else body; draw = lambda q: re.search(r'(?ms)^[ \t]*Draw\b.*?^[ \t]+End\b', q)[0]
            rest = lambda q: '\n'.join(l for l in q.replace(draw(q), '').split('\n')[1:-1] if l.split(';')[0].strip()); own = rest(body) if p else ''
            ini += f'Object {new}\n  RemoveModule {DRAWTAG}\n  AddModule\n{draw(body).replace(tex, new + ".tga", 1)}\n  End\n{rest(base)}\n{own}\nEnd\n\n'.replace('ModuleTag_01', 'ModuleTag_ZHTree').replace('  RemoveModule None\n', ''); L.append(new)
        out[kind] = L
    return ini, out
def builder(t, names_, info):
    rng = np.random.default_rng(t['seed'])
    def dress(C, H, cliff, b, _, names, old, K):
        h, w = C.shape; Y, X = np.mgrid[:h, :w]; objs = list(ds.objects(old)); nm = lambda o: m.R(o, 20).str().decode('latin1'); pos = lambda o: [v * K / 10 + b for v in struct.unpack_from('<ff', o)]
        starts = [pos(o) for _, _, o in objs if re.search(rb'Player_\d_Start', o)]; spots = [pos(o) for _, _, o in objs if re.match('Supply|Tech|.*Road|.*Bridge|WoodTower|Quonset', nm(o))]
        ctx = relief.context(old, K, b, info['way']); N, closed, mt, water, lakes, _, nh = relief.shape(H, cliff, b, *ctx, t['seed'], t.get('lakes', 8), (b + round(222 * FORD), b + round(452 * FORD)), t.get('volcano', False)); H[:] = N; cliff[:] = closed
        ids, lab = relief.reachable(~closed & ~lakes, ctx[0]); assert len(set(ids)) == 1 and ids[0] > 0, (t['name'], ids); info.update(water=water, lakes=lakes)
        free = nd.distance_transform_edt(~lakes) > 2.5
        for x, y in starts: free &= np.hypot(X - x, Y - y) > ds.BASE
        for x, y in spots: free &= np.hypot(X - x, Y - y) > ds.SPOT
        z = H.astype(float); slope = np.hypot(*np.gradient(ds.blur(z, 1.5))); bad = ds.blur((cliff.astype(bool) | (slope > 2.2)).astype(float), 1.5) > .15; free &= ~bad
        inside = (X > b + 6) & (X < w - b - 7) & (Y > b + 6) & (Y < h - b - 7); free &= inside
        flat = ds.blur(z * z, 12) - ds.blur(z, 12) ** 2; cost = np.where(free, flat, 1e9); sites = []
        for x, y in starts + spots: cost[np.hypot(X - x, Y - y) < (ds.BASE + 15 if [x, y] in starts else 42)] = 1e9
        for x in (b, w - b): cost[np.abs(X - x) < 75] = 1e9
        for y in (b, h - b): cost[np.abs(Y - y) < 75] = 1e9
        for _ in range(ds.VILLAGES):
            y, x = np.unravel_index(np.argmin(cost + rng.random(cost.shape) * .5), cost.shape)
            if cost[y, x] > 60: break
            sites.append((int(x), int(y))); cost[np.hypot(X - x, Y - y) < 110] = 1e9
        for x, y in sites: free &= np.hypot(X - x, Y - y) > 38
        noisy = lambda s, f: (lambda q: q / q.std())((lambda q: q / q.std())(ds.blur(rng.standard_normal(C.shape), s)) + f * (lambda q: q / q.std())(ds.blur(rng.standard_normal(C.shape), 3)))
        n1, n2 = noisy(13, .35), noisy(9, .5); forest = free & (n1 > np.quantile(n1[inside], 1 - t['forest'])); ponds = []; wet = lakes.copy()
        if t.get('ponds'):                                         # shallow pools in and around the woods: a bowl in the ground and a water area over it
            want = np.where((nd.distance_transform_edt(free) > 11) & (flat < 60), ds.blur(forest.astype(float), 6) + rng.random(C.shape) * .25, -1)
            for _ in range(t['ponds']):
                y, x = np.unravel_index(np.argmax(want), want.shape); r0 = float(rng.uniform(6, 12))
                if want[y, x] < 0: break
                want[np.hypot(X - x, Y - y) < 2.6 * r0 + 14] = -1; d = np.hypot(X - x, Y - y); near = d < 1.5 * r0 + 3
                if free[near].mean() < .93: continue
                shape = 1 - d / r0 + .22 * n2; L = int(np.floor(np.quantile(z[near], .3))); level = int(L * .625 - .5); pool = near & (shape > 0); deep = (level - .4 - np.minimum(shape * 7, 3.6)) / .625
                if L < 10: continue
                H[near & ~pool] = np.maximum(H[near & ~pool], L); H[pool] = np.clip(np.floor(deep[pool]), 0, 255); H[near & (H * .625 == level)] += 1; wet |= pool; r1 = (1.5 * r0 + 1) * 10
                ponds.append([(int((x - b) * 10 + r1 * math.cos(a)), int((y - b) * 10 + r1 * math.sin(a)), level) for a in np.arange(12) * math.pi / 6])
            for P in ponds:                                            # the shore is higher than the water all around, also where two pools are close
                q = np.ones(C.shape, bool)
                for (x0, y0, _), (x1, y1, _) in zip(P, P[1:] + P[:1]): q &= (x1 - x0) * ((Y - b) * 10 - y0) - (y1 - y0) * ((X - b) * 10 - x0) >= 0
                rim = nd.binary_dilation(q, iterations=2) & ~nd.binary_erosion(q, iterations=2); H[rim] = np.maximum(H[rim], int(P[0][2] / .625 + 2))
        v = np.zeros(C.shape)
        for x, y in sites: v = np.maximum(v, 1 - np.hypot(X - x, Y - y) / 40)
        C[n2 > .45] = 1; C[(ds.blur(forest.astype(float), 2) > .4) | (ds.blur(wet.astype(float), 2) > .1) | (n2 < -1.75) & ~(v > 0)] = 2; C[v + .12 * n2 > .25] = 1
        C[ds.blur((cliff.astype(bool) | (slope > 1.9) | (mt > .12)).astype(float), 1.5) + .06 * n2 > .35] = 3
        proto = {nm(o): (i, ver, o[22 + len(nm(o)):]) for i, ver, o in objs if nm(o) in ('TreeDogwood8', 'QuonsetHut01')}
        def add(like, n, x, y, z_, a):
            i, ver, rest = proto[like]
            if t.get('health') and like == 'QuonsetHut01': k = struct.pack('<I', 1 | 21 << 8); p = rest.index(k) + 4; rest = rest[:p] + struct.pack('<i', t['health']) + rest[p + 4:]
            o = struct.pack('<ffffi', x, y, z_, a, 0) + m.wstr(n.encode()) + rest; return struct.pack('<IHi', i, ver, len(o)) + o
        out = []; taken = set()
        def scatter(mask, count, kind, gap, like='TreeDogwood8'):
            ys, xs = np.nonzero(mask); k = 0
            for j in rng.permutation(len(xs))[:count * 12]:
                x, y = (xs[j] - b + rng.random()) * 10, (ys[j] - b + rng.random()) * 10; c = (int(x // gap), int(y // gap))
                if any((c[0] + p, c[1] + q) in taken for p, q in ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1))): continue
                taken.add(c); out.append(add(like, str(rng.choice(kind)), x, y, 0, rng.random() * 6.28)); k += 1
                if k == count: break
            return k
        deepwet = ds.blur(wet.astype(float), 1.5) > .8
        nt = scatter(forest & ~deepwet, 2700, names_['trees'], 17); nb = scatter(free & (n1 > np.quantile(n1[inside], .45)) & ~forest & ~deepwet | (ds.blur(wet.astype(float), 2) > .08) & ~deepwet, 700, names_['bush'], 18)
        np_ = scatter(free & ~forest & (v == 0), t['nprops'], t['props'], 40, 'QuonsetHut01') if t.get('props') else 0; nv = 0
        for k, (x, y) in enumerate(sites):
            for n, dx, dy, z_, a in info['groups'][k % len(info['groups'])]: out.append(add('QuonsetHut01', n, (x - b) * 10 + dx, (y - b) * 10 + dy, z_, a)); nv += 1
        fb = ds.blur(forest.astype(float), 12); q = np.unravel_index(np.argmax(fb), fb.shape); cl = ds.blur((C == 3).astype(float) * inside, 10) * (ds.blur(forest.astype(float), 15) + .1); s = np.unravel_index(np.argmax(cl), cl.shape); at = lambda x, y: (int((x - b) * 10), int((y - b) * 10))
        info.update(ponds=ponds, C=C, H=H, wet=wet, forest=forest, b=b); info['at'] = [at(*np.mean(P, 0)) for P, _, k in water if k != 'river']; print(t['name'], f'hills {nh} lakes {info["at"]} closed {closed[b:-b, b:-b].mean():.2f} trees {nt} bushes {nb} props {np_} ponds {len(ponds)} villages {len(sites)} ({nv}) | look: slope {at(s[1], s[0])} forest {at(q[1], q[0])} village {at(*sites[0])}' + (f' pond {ponds[len(ponds) // 2][6][:2]}' if ponds else ''), flush=True); return b''.join(out)
    return dress
def build(key, folder, files):
    t = T[key]; fill = ground_light(t)[3] * 1.04 / t.get('bright', 1); names = []
    for p in PARTS:
        a = np.asarray(Image.open(f'{HERE}/themes/{key}_{p}.png')).astype(float)
        if p == 'slope': a = a * .55 + nd.gaussian_filter(a, (20, 20, 0), mode='wrap') * .45; a = a * (1 - t.get('calm', 0)) + (a.mean(-1, keepdims=True) * (1.02, .98, .86)) * t.get('calm', 0)                                   # calmer rock: the form comes from the light
        a = a / fill; n = f'ZH{key.title()}{p.title()}'; names.append(n); files[f'Art\\Terrain\\{n}.tga'] = tga(Image.fromarray(dither(a).astype('u1')))
    ini, pl = plants(key, files); ini = ''.join(f'Terrain {n}\n  Texture = {n}.tga\n  Class = GRASS_ACCENT\nEnd\n\n' for n in names) + ini
    if t.get('weather'): ini += f'Weather\n SnowEnabled = yes\n {t["weather"]}\nEnd\n\n'
    if t.get('water'): ini += f'WaterTransparency\n  {t["water"]}\nEnd\n\n'
    groups = ds.village(*t['village']) if t['village'] else huts(); info = {'groups': groups[:3], 'way': {n: x for n, _, x in m.read(m.from_big(rf'Maps\{BASE}\{BASE}.map'))[1]}['WaypointsList']}; data, _ = en.enlarge(BASE, AREA, builder(t, pl, info), names); keys, ch = m.read(data); out = m.table(keys); swap = {}
    amb, sun, d, sky, side = t['light']; q = math.hypot(d[0], d[1]); d = (-.64 * q, -.77 * q, d[2]); sd = (.76, .55, -.34); dd = (.50, -.80, -.33); S, K1, K2 = (*amb, *sun, *d), (0, 0, 0, *sky, *sd), (0, 0, 0, *side, *dd); G, G1, G2, _ = ground_light(t)
    for n, v, x in ch:
        if n == 'GlobalLighting': x = x[:4 + 216] + b''.join(struct.pack('<9f', *l) for l in (G, S, K1, K2, G1, G2)) + x[4 + 432:]
        if n == 'WorldInfo' and t.get('snowy'): k = struct.pack('<I', 1 | next(i for i, q in keys.items() if q == 'weather') << 8); p = x.index(k) + 4; x = x[:p] + struct.pack('<i', 1) + x[p + 4:]
        if n == 'ObjectsList':                                     # the trees and sounds that were on the map already
            y = b''; rng = np.random.default_rng(3)
            for i, ver, o in ds.objects(x):
                q = m.R(o, 20).str().decode('latin1'); z = q; cx, cy = (min(max(int(u / 10), 0) + info['b'], len(info['lakes']) - 1) for u in struct.unpack_from('<ff', o))
                if re.match('Tree|Bush|DesertShrub|ZH', q) and info['lakes'][cy, cx]: continue
                if re.match('Tree|Bush|DesertShrub', q) and q not in pl['trees'] + pl['bush']: z = str(rng.choice(pl['trees']))
                if q == 'DirtRoad' and t.get('road'): z = t['road']
                if key == 'snow' and q.startswith('Amb_Desert'): z = 'Amb_WinterNatureWindLoop' if q.endswith('Loop') else 'Amb_WinterNatureWindCold'
                if key == 'snow' and re.match(r'RockCluster(Medium|Large)01', q): z = q[:-2] + 'Snow01'
                if z != q: o = o[:20] + m.wstr(z.encode()) + o[22 + len(q):]
                y += struct.pack('<IHi', i, ver, len(o)) + o
            x = y
        if n == 'PolygonTriggers':
            pools = info['ponds'] + [[(round((u - info['b']) * 10), round((q - info['b']) * 10), level) for u, q in P] for P, level, _ in info['water']]
            cnt, = struct.unpack_from('<i', x); x = struct.pack('<i', cnt + len(pools)) + x[4:]
            for i, P in enumerate(pools): x += m.wstr(f'Pool {i + 1}'.encode()) + (m.wstr(b'') if v >= 4 else b'') + struct.pack('<iBBii', 900 + i, 1, 0, 0, len(P)) + b''.join(struct.pack('<iii', *q) for q in P)
        out += m.chunk(keys, n, v, x)
    C, H, b = info['C'], info['H'].astype(float), info['b']; col = np.array([np.asarray(Image.open(f'{HERE}/themes/{key}_{p}.png')).reshape(-1, 3).mean(0) for p in PARTS])[C]; gy, gx = np.gradient(ds.blur(H, 2)); col = col * (1 + .28 * np.clip(gx * .8 - gy * .5, -1.2, 1.2))[..., None]
    col[info['forest']] *= .62; col[info['wet']] = t.get('wet', (52, 84, 104)); pic = Image.fromarray(np.clip(col * 1.1, 0, 255).astype('u1')[b:-b, b:-b][::-1]).resize((128, 128), Image.LANCZOS)
    p = os.path.join(folder, t['name']); os.makedirs(p, exist_ok=True); w = lambda f, x: open(os.path.join(p, f), 'wb').write(x)
    w(t['name'] + '.map', out); w(t['name'] + '.tga', tga(pic)); w('map.ini', ini.replace('\r', '').replace('\n', '\r\n').encode('latin1')); return t['name']
def extras(files):
    y, x = np.mgrid[:32, :32]; d = np.hypot(x - 15.5, y - 15.5) / 15.5; soft = np.clip(1 - d, 0, 1)
    for n, c, a in (('ZHEmber', (255, 130, 30), np.clip(soft ** 2 * 1.6, 0, 1)), ('ZHAsh', (120, 114, 110), soft ** 1.2 * .55)): files[f'Art\\Textures\\{n}.tga'] = tga(Image.fromarray(np.dstack([np.broadcast_to(c, (32, 32, 3)), a * 255]).astype('u1'), 'RGBA'))
    N = 256; rng = np.random.default_rng(4); f = np.fft.fftfreq(N); g = lambda s: (lambda q: q / q.std())(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * np.exp(-2 * (np.pi * s) ** 2 * (f[:, None] ** 2 + f[None] ** 2))).real)
    a = np.full((N, N, 3), 225.) + 16 * g(22)[..., None]; files['Art\\Textures\\ZHWater.tga'] = tga(Image.fromarray(np.clip(a, 0, 255).astype('u1')))
    q = np.abs(g(9)) * .8 + np.abs(g(4)) * .25; hot = np.exp(-q * 1.5)[..., None]; a = np.array([70, 14, 4.]) * (1 - hot) + np.array([255, 150, 30.]) * hot + np.array([0, 90, 60.]) * hot ** 5; files['Art\\Textures\\ZHLava.tga'] = tga(Image.fromarray(np.clip(a, 0, 255).astype('u1')))
def big(path, files):
    head = 16 + sum(9 + len(k) for k in files); off = head; idx = body = b''
    for k, v in files.items(): idx += struct.pack('>II', off, len(v)) + k.encode() + b'\0'; off += len(v); body += v
    open(path, 'wb').write(b'BIGF' + struct.pack('<I', off) + struct.pack('>II', len(files), head) + idx + body)
def huts():
    rng = np.random.default_rng(8); return [[(str(rng.choice(['GrassHut01', 'GrassHut02', 'GrassHut03'])), r * math.cos(a), r * math.sin(a), 0., a + 1.57) for r, n in ((70, 3), (150, 6)) for a in np.arange(n) * 2 * math.pi / n + rng.random() * 3] for _ in range(3)]
if AREA != 2:
    for t in T.values(): t['name'] += f' x{AREA:g}'
def one(a): files = {}; build(a[0], a[1], files); return files
if __name__ == '__main__':
    files = {}; extras(files); keys = sys.argv[2:] or list(T)
    with ProcessPoolExecutor(6) as ex: [files.update(f) for f in ex.map(one, [(k, sys.argv[1]) for k in keys])]
    big(os.path.join(sys.argv[1], 'ZHLooks.big'), files); print('textures', len(files), sum(map(len, files.values())) // 1024, 'KB')
