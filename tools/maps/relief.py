"""Mountains, hills, hollows and water for an enlarged map. Starts, supplies, roads, bridges and the computer players' routes stay open."""
import math, re, struct
import numba, numpy as np
import mapfile as m, dress as ds
from scipy import ndimage as nd
def context(old, K, b, way):
    """cells of the starts, of the things that need flat ground around them, and of the ways that stay open"""
    nm=lambda o:m.R(o,20).str().decode('latin1'); pos=lambda o:[v*K/10+b for v in struct.unpack_from('<ff',o)]; O=[o for _,_,o in ds.objects(old)]; wp={}
    for o in O:
        if nm(o).startswith('*Waypoint'): p=o.index(struct.pack('<I',1|32<<8))+4; wp[struct.unpack_from('<i',o,p)[0]]=pos(o)
    starts=[pos(o) for o in O if re.search(rb'Player_\d_Start',o)]; raw=[struct.unpack_from('<ff',o) for o in O if re.search(rb'Player_\d_Start',o)]; spots=[]
    for o in O:
        if not re.match('Supply|Tech|.*Bridge|WoodTower|Quonset',nm(o)): continue
        x,y=struct.unpack_from('<ff',o); q=min(raw,key=lambda q:np.hypot(q[0]-x,q[1]-y)); spots.append([v*K/10+b for v in (x,y)] if not nm(o).startswith('Supply') or np.hypot(q[0]-x,q[1]-y)>=900 else [(q[0]*K+x-q[0])/10+b,(q[1]*K+y-q[1])/10+b])
    n,=struct.unpack_from('<i',way); routes=list(wp.values())
    for i in range(n):
        p,q=struct.unpack_from('<ii',way,4+8*i)
        if p in wp and q in wp: routes+=[tuple(t) for t in np.linspace(wp[p],wp[q],60)]
    road=[pos(o) for o in O if 'Road' in nm(o)]
    for p,q in zip(road[::2],road[1::2]): routes+=[tuple(t) for t in np.linspace(p,q,40)]
    return starts,spots,routes
def perlin(shape, cell, rng):
    """gradient noise with its slopes"""
    h, w = shape; gy, gx = int(h / cell) + 3, int(w / cell) + 3; a = rng.random((gy, gx)) * 2 * np.pi; G = np.stack([np.cos(a), np.sin(a)], -1)
    y, x = np.arange(h) / cell, np.arange(w) / cell; iy, ix = y.astype(int), x.astype(int); fy, fx = (y - iy)[:, None], (x - ix)[None]; u, v = fx ** 3 * (fx * (fx * 6 - 15) + 10), fy ** 3 * (fy * (fy * 6 - 15) + 10)
    d = lambda j, i: (lambda g: g[..., 0] * (fx - i) + g[..., 1] * (fy - j))(G[np.ix_(iy + j, ix + i)]); n = (d(0, 0) * (1 - u) + d(0, 1) * u) * (1 - v) + (d(1, 0) * (1 - u) + d(1, 1) * u) * v
    return n * 1.5
def peaks(shape, rng, cell=46):
    """worn mountains: every finer layer is weaker where the ground is already steep, which leaves ridges and gullies"""
    a = np.zeros(shape); b = 1.; sy = sx = np.zeros(shape)
    for k in range(5):
        n = perlin(shape, cell, rng); n = 1 - np.abs(n) * 1.9 if k < 3 else n; gy, gx = np.gradient(n); sy, sx = sy + gy * cell * .55, sx + gx * cell * .55
        a += b * n / (1 + .55 * (sx * sx + sy * sy)); b *= .48; cell /= 2.05
    lo, hi = np.percentile(a, [3, 99.5]); return np.clip((a - lo) / (hi - lo), 0, 1.1)
@numba.njit(cache=True)
def fall(z, gy, gx, ys, xs, steps, change):
    """one round of drops over ground that stays as it is until the round ends"""
    h, w = z.shape
    def at(y, x):
        i, j = min(max(int(y), 0), h - 2), min(max(int(x), 0), w - 2); f, g = y - int(y), x - int(x); return (z[i, j] * (1 - g) + z[i, j + 1] * g) * (1 - f) + (z[i + 1, j] * (1 - g) + z[i + 1, j + 1] * g) * f
    for k in range(len(ys)):
        y, x = ys[k], xs[k]; dy = dx = load = 0.; v = water = 1.
        for _ in range(steps):
            i, j = min(max(int(y), 1), h - 3), min(max(int(x), 1), w - 3); fy, fx = y - i, x - j; dy, dx = dy * .35 - gy[i, j] * .65, dx * .35 - gx[i, j] * .65; n = math.hypot(dy, dx) + 1e-6; dy /= n; dx /= n
            ny, nx = min(max(y + dy, 1.), h - 3.), min(max(x + dx, 1.), w - 3.); drop = at(y, x) - at(ny, nx); cap = max(drop, .04) * v * water * 2.2
            a = -min(load, -drop) if drop < 0 else min((cap - load) * .22, max(drop, 0.) * .7) if cap > load else -(load - cap) * .22
            load = max(load + a, 0.); change[i, j] -= a * (1 - fy) * (1 - fx); change[i, j + 1] -= a * (1 - fy) * fx; change[i + 1, j] -= a * fy * (1 - fx); change[i + 1, j + 1] -= a * fy * fx
            v = min(math.sqrt(max(v * v + drop * .5, .1)), 4.); water *= .965; y, x = ny, nx
def rain(z, where, rng, rounds=34, drops=26000, steps=38):
    """drops run downhill, take ground along where they are fast and leave it where they slow down: gullies, ridges and fans"""
    ys, xs = np.nonzero(where); z = z.copy()
    for _ in range(rounds):
        k = rng.integers(len(ys), size=drops); change = np.zeros(z.shape); gy, gx = np.gradient(nd.gaussian_filter(z, .7)); fall(z, gy, gx, ys[k] + rng.random(drops), xs[k] + rng.random(drops), steps, change); z += np.clip(nd.gaussian_filter(change, .55), -2.5, 2.5) * where
    return z
def shape(H, cliff, b, starts, spots, routes, seed, lakes, fords=(), volcano=False):
    """returns heights, cells nobody can enter, mountain share 0..1, water areas [(points, level)] in cells and world height, centres of the free mountains, number of hills"""
    rng = np.random.default_rng(seed); h, w = H.shape; Y, X = np.mgrid[:h, :w]; z = H.astype(float); z = np.where(z < 160, z * .58, 92.8 + (z - 160) * .5)   # leaves room above for the mountains
    far = lambda pts: nd.distance_transform_edt(~np.isin(np.arange(h * w).reshape(h, w), [int(np.clip(round(y), 0, h - 1)) * w + int(np.clip(round(x), 0, w - 1)) for x, y in pts])) if len(pts) else np.full((h, w), 1e9)
    wob = lambda s, a: a * (lambda q: q / q.std())(nd.gaussian_filter(rng.standard_normal((h, w)), s)); edge = np.minimum.reduce([X - b, w - b - 1 - X, Y - b, h - b - 1 - Y]).astype(float)
    ds_, dp, dr = far(starts), far(spots), far(routes); river = nd.gaussian_filter((H < 14).astype(float), 2) > .3
    room = np.minimum.reduce([ds_ - 54, dp - 19, dr - 10, nd.distance_transform_edt(~river) - 5, far([(fx, y) for fx in fords for y in range(int(h * .38), int(h * .66))]) - 15]) + wob(7, 2.5)                # > 0: may rise
    wall = nd.distance_transform_edt(~cliff.astype(bool)); want = (wall < 21 + wob(9, 5)) | (edge < 17 + wob(11, 7))
    free = (room > 34) & (wall > 34) & (edge > 30); blobs = []                                                                  # massifs of their own in the wide plains
    score = np.where(free, room + wob(20, 12), -1)
    score0 = score.copy(); D0 = lambda u, v: np.hypot(u, v) * .12
    for _ in range(9):
        y, x = np.unravel_index(np.argmax(score), score.shape)
        if score[y, x] < 0: break
        r = float(rng.uniform(17, 27)); a, q = rng.random() * 3.14, rng.uniform(.5, .8); u, v = (X - x) * np.cos(a) + (Y - y) * np.sin(a), (Y - y) * np.cos(a) - (X - x) * np.sin(a)
        blobs.append((x, y)); want |= np.hypot(u, v / q) < r + wob(6, 2); score[np.hypot(X - x, Y - y) < 2 * r + 36] = -1
    M = nd.binary_opening(want & (room > 0), iterations=3); d = nd.distance_transform_edt(M); outside = np.clip(-edge / 30, 0, 1)
    warp = [wob(8, 3.2) + wob(3, 1.1) for _ in range(2)]; roof = nd.map_coordinates(nd.gaussian_filter(np.minimum(np.where(outside > 0, 30, d), 30.), 1), [Y + warp[0], X + warp[1]], order=1, mode='nearest') * nd.gaussian_filter(M.astype(float), 1)   # slopes that rise to a crest in the middle
    P = peaks((h, w), rng, 60); tall = .72 + .42 * np.clip(nd.gaussian_filter(rng.standard_normal((h, w)), 26) * 60, -1, 1); up = np.clip(roof / 25, 0, 1) ** .95 * (78 + 78 * P) * tall * np.clip(d / 5 + outside, 0, 1)
    up = np.clip(rain(up, up > 2, rng), 0, None); up = nd.gaussian_filter(up, .5)
    crater = None
    if volcano and blobs:                                                                                                        # the first mountain becomes a volcano with a lake in the crater
        x, y = blobs[0]; R = float(np.clip(score0[y, x] * .95, 30, 46)); D = np.hypot(X - x, Y - y) * (1 + wob(6, .05) + .04 * np.sin(np.arctan2(Y - y, X - x) * 9 + D0(X - x, Y - y))); t = np.clip(1 - D / R, 0, 1)
        cone = rain(150 * t ** 1.25, t > .02, rng, 14, 6000); up = np.where(t > 0, np.maximum(cone, up * np.clip(D / R * 2 - 1, 0, 1)), up); lip = 150 * (1 - 9 / R) ** 1.25; up = np.where(D < 10, np.minimum(up, lip - 34 * np.clip((10 - D) / 4, 0, 1)), up); crater = (x, y, lip)
    hills = np.zeros((h, w)); hs = np.where((np.minimum.reduce([ds_ - 62, dp - 24, edge - 10]) > 26) & (nd.distance_transform_edt(~M) > 24) & (wall > 30) & ~river, rng.random((h, w)), -1); nh = 0
    for _ in range(14):                                                                                                          # round hills to drive over
        y, x = np.unravel_index(np.argmax(hs), hs.shape)
        if hs[y, x] < 0: break
        r = float(rng.uniform(17, 26)); t = np.clip(1.25 - np.hypot(X - x, (Y - y) * rng.uniform(.8, 1.25)) / r + wob(8, .05), 0, 1); hills = np.maximum(hills, t * t * (3 - 2 * t) * rng.uniform(16, 27)); hs[np.hypot(X - x, Y - y) < 70] = -1; nh += 1
    pools = []; ls = np.where((np.minimum.reduce([ds_ - 60, dp - 22, dr - 13, edge - 8, nd.distance_transform_edt(~M) - 3, wall - 5]) > 15) & (hills < 1) & ~river, rng.random((h, w)) + .8 * (nd.gaussian_filter(M.astype(float), 18)), -1)
    dig = np.zeros((h, w)); rim = np.full((h, w), np.nan)
    for _ in range(lakes):                                                                                                       # lakes in wide hollows
        y, x = np.unravel_index(np.argmax(ls), ls.shape)
        if ls[y, x] < 0: break
        r = float(rng.uniform(12, 17)); D = np.hypot(X - x, Y - y) * (1 + wob(7, .07)); near = D < r * 1.9; L = float(np.quantile(z[near], .2)); ls[np.hypot(X - x, Y - y) < 2.6 * r + 45] = -1
        if np.ptp(z[D < r * 1.5]) > 16: continue
        t = np.clip(1 - D / (r * 1.7), 0, 1); bowl = t * t * (3 - 2 * t) * 40; dig = np.maximum(dig, bowl); pools.append((x, y, r, L))
    z = z + hills - dig; z = z + up
    for fx in fords:                                                                                                             # dry ways through the river
        ys = np.nonzero(river[:, fx])[0]
        if len(ys): z = np.maximum(z, 15.5 * np.clip((15 - np.abs(X - fx) + wob(6, 1)) / 6, 0, 1) * (np.abs(Y - ys.mean()) < np.ptp(ys) / 2 + 10))
    fine = perlin((h, w), 9, rng) * 1.3 + perlin((h, w), 21, rng) * 2.2; calm = np.clip((np.minimum(ds_ - 52, dp - 12) / 12), 0, 1) * np.clip((dr - 3) / 8, .25, 1); z = z + fine * calm * (~river)   # gentle unevenness in the open
    N = np.clip(np.rint(z), 0, 255).astype('u1'); gy, gx = np.gradient(nd.gaussian_filter(N.astype(float), .8)); g = np.hypot(gx, gy); closed = nd.binary_closing((up > 20) | (g > 9) | (cliff.astype(bool) & (g > 6)), iterations=2)
    water = []; f = N * .625
    def ring(x, y, r, n=14): return [(x + r * np.cos(a), y + r * np.sin(a)) for a in np.arange(n) * 2 * np.pi / n]
    for x, y, r, _ in pools:                                                                                                     # as full as the lowest place of the shore allows
        P = ring(x, y, 1.45 * r); a = np.linspace(0, 2 * np.pi, 90); level = int(np.floor(f[(y + 1.45 * r * np.sin(a)).astype(int), (x + 1.45 * r * np.cos(a)).astype(int)].min() - .6))
        if level > f[y - 2:y + 3, x - 2:x + 3].mean() + 5: water.append((P, level, 'lake'))
    if crater: x, y, lip = crater; water.append((ring(x, y, 10), int(f[y - 1:y + 2, x - 1:x + 2].mean() + 9), 'crater'))
    top = np.where(river.any(0), h - 1 - river[::-1].argmax(0), -1); low = np.where(river.any(0), river.argmax(0), h); knots = np.linspace(0, w - 1, 34).round().astype(int)
    span = [(max(top[max(k - 14, 0):k + 15].max(), 0) + 5, low[max(k - 14, 0):k + 15].min() - 5) for k in knots]
    for k in range(len(knots) - 1):                                                                                              # the river, in pieces without inner corners
        (t0, l0), (t1, l1) = span[k], span[k + 1]; water.append(([(knots[k], l0), (knots[k + 1], l1), (knots[k + 1], t1), (knots[k], t0)], 6, 'river'))
    def inside(P):
        q = np.ones((h, w), bool)
        for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]): q &= (x1 - x0) * (Y - y0) - (y1 - y0) * (X - x0) >= 0
        return q
    areas = [(inside(P), level) for P, level, k in water if k != 'river']; areas.append((np.any([inside(P) for P, _, k in water if k == 'river'], 0), 6)); wet = np.zeros((h, w), bool)
    for q, level in areas:                                                                                                       # the shore is always higher than the water where a water area ends
        rim = nd.binary_dilation(q, iterations=3) & ~nd.binary_erosion(q, iterations=2, border_value=1); N[rim] = np.maximum(N[rim], int(level / .625 + 2)); N[q & (N * .625 == level)] += 1; wet |= q & (N * .625 < level)   # ground exactly as high as the water would flicker
    return N, closed, np.clip(up / 60, 0, 1), water, wet, blobs, nh
def reachable(open_, starts, need=3):
    """are all starts joined by ways that are at least 2*need+1 cells wide"""
    lab, _ = nd.label(nd.binary_erosion(open_, iterations=need)); ids = []
    for x, y in starts:
        q = lab[int(y) - 12:int(y) + 13, int(x) - 12:int(x) + 13]; ids.append(int(np.bincount(q[q > 0]).argmax()) if (q > 0).any() else 0)
    return ids, lab
