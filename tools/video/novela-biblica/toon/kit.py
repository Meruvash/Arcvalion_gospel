"""Kit de desenho em tinta: tudo vira poligono preenchido (nunca traco de SVG/Pillow)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageChops

INK = (23, 11, 8)          # #170b08
FINE = (77, 20, 10)        # #4d140a
K = 2                      # supersample

def rgba(c, a=255):
    return (c[0], c[1], c[2], a)

def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def catmull(pts, n=10, closed=False):
    P = [np.array(p, float) for p in pts]
    if closed:
        P = P + P[:3]
    else:
        P = [P[0]] + P + [P[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for j in range(n):
            t = j / n; t2 = t*t; t3 = t2*t
            out.append(0.5*((2*p1) + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t2 + (-p0+3*p1-3*p2+p3)*t3))
    if not closed:
        out.append(P[-2])
    return np.array(out)

class Canvas:
    """Camada RGBA desenhada em K x."""
    def __init__(self, w, h, seed=1):
        self.w, self.h = w, h
        self.im = Image.new('RGBA', (int(w*K), int(h*K)), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.rng = random.Random(seed)

    def reseed(self, s):
        self.rng = random.Random(s)

    def _p(self, pts):
        return [(float(x)*K, float(y)*K) for x, y in pts]

    def poly(self, pts, fill, jitter=0.6, smooth=True, n=8):
        pts = catmull(pts, n, closed=True) if smooth else np.array(pts, float)
        if jitter:
            pts = pts + np.array([[self.rng.uniform(-jitter, jitter), self.rng.uniform(-jitter, jitter)] for _ in pts])
        self.d.polygon(self._p(pts), fill=rgba(fill) if len(fill) == 3 else fill)

    def ink(self, pts, w=2.0, color=INK, taper=0.25, wobble=0.5, closed=False, swell=0.35, alpha=255, n=10):
        """Linha de pena: poligono de largura variavel, pontas finas, leve tremor."""
        if len(pts) < 2:
            return
        P = catmull(pts, n, closed=closed)
        if len(P) < 2:
            return
        seg = np.diff(P, axis=0)
        L = np.r_[0, np.cumsum(np.hypot(seg[:, 0], seg[:, 1]))]
        tot = L[-1] if L[-1] > 0 else 1
        t = L / tot
        tang = np.gradient(P, axis=0)
        nrm = np.stack([-tang[:, 1], tang[:, 0]], 1)
        nrm /= (np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9)
        ph = self.rng.uniform(0, 6.28)
        press = 1 + swell*np.sin(t*math.pi*self.rng.uniform(1.2, 2.2) + ph)
        if closed:
            width = w*press
        else:
            ends = np.clip(np.minimum(t, 1-t)/max(taper, 1e-3), 0, 1)**0.6
            width = w*press*(0.12 + 0.88*ends)
        wob = np.array([self.rng.uniform(-wobble, wobble) for _ in t])
        kn = max(1, min(5, len(wob))); wob = np.convolve(wob, np.ones(kn)/kn, mode='same')[:len(wob)]
        C = P + nrm*wob[:, None]
        left = C + nrm*(width/2)[:, None]
        right = C - nrm*(width/2)[:, None]
        poly = np.vstack([left, right[::-1]])
        self.d.polygon(self._p(poly), fill=rgba(color, alpha))

    def ellipse_pts(self, cx, cy, rx, ry, k=14, lump=0.0, a0=0):
        pts = []
        for i in range(k):
            a = a0 + 2*math.pi*i/k
            r = 1 + self.rng.uniform(-lump, lump)
            pts.append((cx + rx*r*math.cos(a), cy + ry*r*math.sin(a)))
        return pts

    def blob(self, cx, cy, rx, ry, fill, outline=True, w=2.4, lump=0.04, k=14):
        pts = self.ellipse_pts(cx, cy, rx, ry, k, lump)
        self.poly(pts, fill)
        if outline:
            self.ink(pts, w, closed=True)
        return pts

    def ticks(self, x0, y0, x1, y1, count, length=6, w=1.4, color=INK, angle=None, alpha=255):
        for _ in range(count):
            x = self.rng.uniform(x0, x1); y = self.rng.uniform(y0, y1)
            a = angle if angle is not None else self.rng.uniform(0, math.pi)
            a += self.rng.uniform(-0.3, 0.3)
            dx, dy = math.cos(a)*length/2, math.sin(a)*length/2
            self.ink([(x-dx, y-dy), (x+dx, y+dy)], w, color, taper=0.5, wobble=0.1, alpha=alpha)

    def dots(self, x0, y0, x1, y1, count, r=1.2, color=INK, alpha=200):
        for _ in range(count):
            x = self.rng.uniform(x0, x1); y = self.rng.uniform(y0, y1)
            rr = r*self.rng.uniform(0.6, 1.3)
            self.d.ellipse([(x-rr)*K, (y-rr)*K, (x+rr)*K, (y+rr)*K], fill=rgba(color, alpha))

    def dash_row(self, pts, gap=9, length=5, w=1.3, color=INK, angle_off=0.9, alpha=255):
        """fileira de tracinhos ao longo de um caminho (tecido, la, pelo)"""
        P = catmull(pts, 12)
        seg = np.diff(P, axis=0); L = np.r_[0, np.cumsum(np.hypot(seg[:, 0], seg[:, 1]))]
        d = 0
        while d < L[-1]:
            i = min(np.searchsorted(L, d), len(P)-2)
            x, y = P[i]; tx, ty = P[i+1]-P[i]
            a = math.atan2(ty, tx) + angle_off + self.rng.uniform(-0.25, 0.25)
            dx, dy = math.cos(a)*length/2, math.sin(a)*length/2
            self.ink([(x-dx, y-dy), (x+dx, y+dy)], w, color, taper=0.5, wobble=0.05, alpha=alpha)
            d += gap*self.rng.uniform(0.8, 1.2)

    def finish(self, scale=1.4):
        """reduz de K x para 'scale' x com Lanczos (antisserrilhado)"""
        return self.im.resize((int(self.w*scale), int(self.h*scale)), Image.LANCZOS)


def mask_with(layer, mask_layer):
    """mantem 'layer' so onde mask_layer tem alfa"""
    a = ImageChops.multiply(layer.getchannel('A'), mask_layer.getchannel('A'))
    out = layer.copy(); out.putalpha(a)
    return out


def hard_shadow(im, p1, p2, tint=(0.70, 0.66, 0.95), side=1):
    """sombra chapada com borda diagonal dura: multiplica tudo do lado 'side' da reta p1-p2"""
    w, h = im.size
    m = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(m)
    (x1, y1), (x2, y2) = p1, p2
    dx, dy = x2-x1, y2-y1
    big = 10000
    a = (x1-dx*big, y1-dy*big); b = (x2+dx*big, y2+dy*big)
    nx, ny = -dy*side, dx*side
    nl = math.hypot(nx, ny); nx, ny = nx/nl*big, ny/nl*big
    d.polygon([a, b, (b[0]+nx, b[1]+ny), (a[0]+nx, a[1]+ny)], fill=255)
    arr = np.asarray(im).astype(np.float32)
    mk = (np.asarray(m).astype(np.float32)/255)[..., None]
    t = np.array(tint, np.float32)
    arr[..., :3] = arr[..., :3]*(1-mk) + arr[..., :3]*t*mk
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8), 'RGBA')
