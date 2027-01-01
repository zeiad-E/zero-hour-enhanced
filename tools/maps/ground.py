"""Makes seamless ground textures (512x512, 16x16 map cells) out of the user's six pictures. usage: ground.py [theme...]"""
import os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageFilter
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'themes'); N, P, O = 512, 104, 40   # texture, patch and overlap size
# parts of the pictures without trees: (x0, y0, x1, y1), a 5th value follows the slope to the right by that much per row
A, TOP, LOW, RIGHT, SLOPE = (0, 0, 228, 1040), (0, 0, 350, 340), (745, 905, 1210, 1090), (1470, 190, 1722, 480), (1175, 0, 1385, 1080, .235)
FLOOR = (640, 255, 800, 330)
PARTS = {'green': {'open': [A, TOP], 'open2': [RIGHT, LOW], 'floor': [(930, 735, 1200, 885), (1150, 620, 1290, 860)], 'slope': [SLOPE]},
         'dry': {'open': [A, TOP], 'open2': [LOW, (900, 900, 1250, 1085)], 'floor': [(330, 410, 520, 560), (0, 690, 360, 940)], 'slope': [SLOPE]},
         'lava': {'open': [(0, 940, 340, 1240), LOW, (760, 1100, 1060, 1240)], 'open2': [(1560, 190, 1722, 980)], 'floor': [(0, 940, 340, 1240), LOW], 'slope': [SLOPE]},
         'swamp': {'open': [(0, 260, 228, 1040)], 'open2': [(960, 900, 1290, 1050), (1575, 250, 1722, 480)], 'floor': [(330, 300, 440, 560), (640, 690, 790, 960), (360, 800, 500, 930)], 'slope': [SLOPE]},
         'war': {'open': [A, TOP], 'open2': [(1000, 700, 1330, 1090), (1480, 380, 1722, 640)], 'floor': [(745, 900, 1210, 1090)], 'slope': [SLOPE]},
         'snow': {'open': [A, TOP], 'open2': [LOW, (900, 850, 1250, 1090)], 'floor': [(330, 400, 520, 560), RIGHT], 'slope': [(1215, 0, 1400, 1080, .2)]}}
def source(img, box):
    x0, y0, x1, y1 = box[:4]
    a = np.stack([img[y, x0 + int(box[4] * (y - y0)):x1 + int(box[4] * (y - y0))] for y in range(y0, y1)]) if len(box) > 4 else img[y0:y1, x0:x1]
    im = Image.fromarray(a.astype('u1')); im = im.resize((im.width, int(im.height * 1.25)), Image.LANCZOS); a = np.asarray(im).astype(float)   # undo the view from the side
    return a, np.asarray(im.filter(ImageFilter.GaussianBlur(45))).astype(float)
def cut(e):
    """cheapest top-to-bottom path through the overlap, as a mask of the old side"""
    c = e.copy()
    for y in range(1, len(c)):
        p = np.pad(c[y - 1], 1, constant_values=1e18); c[y] += np.minimum(np.minimum(p[:-2], p[1:-1]), p[2:])
    m = np.zeros(e.shape); x = int(np.argmin(c[-1]))
    for y in range(len(c) - 1, -1, -1):
        m[y, :x] = 1; m[y, x] = .5
        if y: lo = max(0, x - 1); x = lo + int(np.argmin(c[y - 1, lo:x + 2]))
    return m
def quilt(srcs, seed):
    """image quilting on a torus: every patch fits its neighbours, also over the border of the texture"""
    rng = np.random.default_rng(seed); step = P - O; k = N // step; assert k * step == N; used = []; out = np.zeros((N, N, 3)); done = np.zeros((N, N), bool)
    area = np.array([(s.shape[0] - P) * (s.shape[1] - P) for s in srcs], float)
    for j in range(k):
        for i in range(k):
            ys, xs = (np.arange(P) + j * step) % N, (np.arange(P) + i * step) % N; old, m = out[np.ix_(ys, xs)], done[np.ix_(ys, xs)]; cand = []
            for _ in range(500):
                w = rng.choice(len(srcs), p=area / area.sum()); s = srcs[w]; y, x = rng.integers(s.shape[0] - P + 1), rng.integers(s.shape[1] - P + 1); q = s[y:y + P, x:x + P]
                near = sum(max(0, 1 - np.hypot(y - v, x - u) / 70) for a_, v, u in used if a_ == w); d2 = ((q[::2, ::2] - old[::2, ::2]) ** 2).sum(-1)[m[::2, ::2]].sum() / (q.std() + 4) if m.any() else 1
                cand.append((d2 * (1 + 1.5 * near), len(cand), q, w, y, x))
            cand.sort(key=lambda c: c[0]); best = cand[int(rng.integers(3))]; q = best[2]; used.append(best[3:]); e = ((q - old) ** 2).sum(-1); keep = np.zeros((P, P))
            if m[P // 2, 0]: keep[:, :O] = np.maximum(keep[:, :O], cut(e[:, :O]))
            if m[P // 2, -1]: keep[:, -O:] = np.maximum(keep[:, -O:], cut(e[:, ::-1][:, :O])[:, ::-1])
            if m[0, P // 2]: keep[:O] = np.maximum(keep[:O], cut(e[:O].T).T)
            if m[-1, P // 2]: keep[-O:] = np.maximum(keep[-O:], cut(e[::-1][:O].T).T[::-1])
            keep = np.where(m, keep, 0)[..., None]; out[np.ix_(ys, xs)] = old * keep + q * (1 - keep); done[np.ix_(ys, xs)] = True
    return out
def cracks(t, seed):
    """glowing cracks like in the picture: borders of warped cells, thick in few places, with a red glow around them"""
    rng = np.random.default_rng(seed); f = np.fft.fftfreq(N); g = lambda a, s: np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * (np.pi * s) ** 2 * (f[:, None] ** 2 + f[None] ** 2))).real
    n = lambda s: (lambda q: q / q.std())(g(rng.standard_normal((N, N)), s)); Y, X = np.mgrid[:N, :N]; x, y = X + 16 * n(22) + 3 * n(4), Y + 16 * n(22) + 3 * n(4); pts = rng.random((17, 2)) * N
    d = np.sort(np.stack([np.hypot((x - p + N / 2) % N - N / 2, (y - q + N / 2) % N - N / 2) for p, q in pts]), 0); gap = d[1] - d[0]; live = np.clip(n(38) * .9 + .15, 0, 1)
    core = np.clip(1 - gap / (1.2 + 2.6 * live), 0, 1) * (live > .02) * np.clip(.75 + .35 * n(5), 0, 1); glow = g(core, 7) * 2.2 + g(core, 20) * 2
    return t + core[..., None] * np.array([255, 120, 28]) + np.clip(glow, 0, 1)[..., None] * np.array([150, 42, 8])
def make(a):
    theme, part = a; img = np.asarray(Image.open(f'{HERE}/src/{theme}.webp').convert('RGB')); S = [source(img, b) for b in PARTS[theme][part]]; mean = np.mean([s[1].mean((0, 1)) for s in S], 0)
    flat = .25 if part != 'slope' else .5; t = quilt([np.clip(x - low * (1 - flat) + mean * (1 - flat), 0, 255) for x, low in S], 5); t = cracks(t, 3) if (theme, part) == ('lava', 'floor') else t; t = np.clip(t, 0, 255).astype('u1')
    Image.fromarray(t).save(f'{HERE}/{theme}_{part}.png'); return theme, part, mean.round()
if __name__ == '__main__':
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(make, [(t, p) for t in (sys.argv[1:] or PARTS) for p in PARTS[t]]): print(*r)
