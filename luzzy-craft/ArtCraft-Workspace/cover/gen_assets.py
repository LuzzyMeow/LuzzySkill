
import numpy as np, os
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

def gblur(a, s):
    if s <= 0.3: return a
    if a.ndim == 3:
        return np.stack([gblur(a[..., c], s) for c in range(a.shape[2])], axis=2)
    H, W = a.shape[:2]
    fy = np.fft.fftfreq(H)[:, None]
    fx = np.fft.rfftfreq(W)[None, :]
    g = np.exp(-2.0 * np.pi**2 * s * s * (fx**2 + fy**2))
    return np.fft.irfft2(np.fft.rfft2(a) * g, s=(H, W))

def smooth_noise(H, W, cells, rng):
    h = max(2, int(cells * H / max(H, W))); w = max(2, int(cells * W / max(H, W)))
    small = rng.random((h, w)).astype(np.float32)
    return np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255.0

def fbm(H, W, rng, cells=4, octaves=5, gain=0.55):
    total = np.zeros((H, W), np.float32); amp = 1.0; norm = 0.0; c = cells
    for i in range(octaves):
        total += amp * smooth_noise(H, W, c, rng); norm += amp; amp *= gain; c *= 2.2
    return total / norm

def soft_disc(H, W, cx, cy, r, soft=0.65):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / max(r, 1e-3)
    return np.exp(-0.5 * (d / soft) ** 2)

def make_bg(W, H, sun, charc, out_name, seed=11):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    xn, yn = xx / W, yy / H

    top = np.array([3, 4, 10], np.float32) / 255
    bot = np.array([7, 11, 21], np.float32) / 255
    base = top[None, None, :] * (1 - yn[..., None]) + bot[None, None, :] * yn[..., None]

    lx, ly = sun[0] * W, sun[1] * H
    dist = np.sqrt((xx - lx) ** 2 + (yy - ly) ** 2)
    dn = dist / np.hypot(W, H)
    key = np.exp(-((dn / 0.50) ** 1.9))
    core = np.exp(-((dn / 0.085) ** 2))
    mid = np.exp(-((dn / 0.23) ** 2))

    haze = fbm(H, W, rng, cells=3, octaves=5)
    haze2 = gblur(fbm(H, W, rng, cells=2, octaves=4), 8.0)
    vol = 0.55 * haze + 0.45 * haze2

    ang = np.arctan2(yy - ly, xx - lx)
    angn = ang / (2 * np.pi) + 0.5
    row = gblur(fbm(1, 2048, rng, cells=36, octaves=3)[0][None, :], 2.0)[0]
    rays = row[(np.clip(angn, 0, 0.9999) * 2047).astype(np.int32)]
    rays = gblur(rays, 2.5)
    rays = np.clip((rays - 0.44) * 3.0, 0, 1) * np.exp(-((dn / 0.44) ** 1.7))

    warm = np.array([1.0, 0.760, 0.500], np.float32)
    warm_deep = np.array([1.0, 0.470, 0.220], np.float32)
    light = (key * 1.05 + mid * 0.42 + core * 2.6)[..., None] * warm
    light += (vol * key * 1.15)[..., None] * warm * 0.9
    light += (rays * 0.85)[..., None] * warm_deep

    # anamorphic horizontal flare
    streak = np.exp(-((yy - ly) ** 2) / (2 * 5.5 ** 2)) * np.exp(-np.abs(xx - lx) / 780.0)
    light += (streak * 1.1)[..., None] * np.array([1.0, 0.80, 0.60])

    # cool halo behind the character + cool ambient bottom-left
    cx, cy = charc[0] * W, charc[1] * H
    d_ch = np.sqrt((xx - cx) ** 2 + ((yy - cy) * 1.15) ** 2) / (W * 0.42)
    cool_halo = np.exp(-(d_ch ** 2))[..., None] * np.array([0.055, 0.150, 0.245])
    d_cool = np.sqrt((xn - 0.10) ** 2 + (yn - 0.95) ** 2)
    cool_fill = np.exp(-(d_cool / 0.46) ** 2)[..., None] * np.array([0.030, 0.085, 0.130])

    img = base + light * 0.95 + cool_halo * 0.95 + cool_fill * 0.8

    # bokeh
    bok = np.zeros((H, W, 3), np.float32)
    for i in range(24):
        cx2 = lx + (rng.random() - 0.5) * W * 1.4
        cy2 = ly + (rng.random() - 0.10) * H * 1.25
        if not (-0.15 * W < cx2 < 1.15 * W and -0.15 * H < cy2 < 1.15 * H): continue
        r = 8 + rng.random() ** 2.3 * 130
        m = soft_disc(H, W, cx2, cy2, r, soft=0.5 + rng.random() * 0.45)
        c = np.array([1.0, 0.74 + rng.random() * 0.18, 0.42 + rng.random() * 0.25])
        bok += (m * (0.05 + rng.random() * 0.20))[..., None] * c
    for i in range(10):
        cx2 = rng.random() * W * 0.5; cy2 = rng.random() * H
        r = 10 + rng.random() * 60
        m = soft_disc(H, W, cx2, cy2, r, soft=0.85)
        bok += (m * (0.035 + rng.random() * 0.07))[..., None] * np.array([0.35, 0.68, 1.0])
    img += bok

    img = np.clip(img, 0, None)
    img = 1.0 - np.exp(-img * 1.45)
    lum = img.mean(axis=2)
    bm = np.clip((lum - 0.60) / 0.40, 0, 1)[..., None] * img
    img += gblur(bm, 22) * 0.30 + gblur(bm, 70) * 0.16
    img = np.clip(img, 0, 1)

    xxn = (xx / W - 0.5) * 2; yyn = (yy / H - 0.5) * 2
    v = 1 - 0.52 * np.clip((xxn ** 2 * 0.8 + yyn ** 2 * 0.9), 0, 1) ** 1.1
    v *= (1 - 0.34 * np.clip((0.44 - xn) / 0.44, 0, 1) ** 1.3)
    v *= (1 - 0.18 * np.clip((yn - 0.55) / 0.45, 0, 1))
    img *= v[..., None]

    img += rng.normal(0, 1, (H, W, 1)).astype(np.float32) * 0.0075
    img = np.clip(img, 0, 1)
    Image.fromarray((img * 255).astype(np.uint8), "RGB").save(os.path.join(OUT, out_name))

def render_cracks(W, H, seed=5):
    rng = np.random.default_rng(seed); S = 2
    mask = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(mask)
    origin = (W * 0.175 * S, H * 0.285 * S)
    def walk(p, ang, length, width, depth):
        pts = [p]; cur = np.array(p, float); a = ang; step = 10.0
        for i in range(int(length / step)):
            a += rng.normal(0, 0.09)
            cur = cur + np.array([np.cos(a), np.sin(a)]) * step * S
            pts.append((float(cur[0]), float(cur[1])))
            if depth > 0 and rng.random() < 0.045:
                walk(cur, a + rng.choice([-1, 1]) * (0.55 + rng.random() * 0.9),
                     max(length * (0.3 + rng.random() * 0.35), 40), max(1, width - 1), depth - 1)
        if len(pts) < 2: return
        flat = [int(round(v)) for pt in pts for v in pt]
        d.line(flat, fill=int(min(255, 80 + depth * 45)), width=max(1, width))
        for i in range(0, len(pts) - 1, 3):
            if rng.random() < 0.4 and width >= 2:
                d.line([int(pts[i][0]), int(pts[i][1]), int(pts[i][0] + rng.normal(0, 7) * S), int(pts[i][1] + rng.normal(0, 7) * S)],
                       fill=int(min(255, 55 + depth * 30)), width=1)
    for k in range(6):
        walk(origin, rng.uniform(0, 2 * np.pi), 220 + rng.random() * 220, 3, 2)
    mask = mask.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.7))
    m = np.asarray(mask).astype(np.float32) / 255.0
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[..., 0] = 226; rgba[..., 1] = 242; rgba[..., 2] = 255
    rgba[..., 3] = (np.clip(m * 1.15, 0, 1) * 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(os.path.join(OUT, f"cracks_{W}x{H}.png"))

def make_fx(W, H, seed=23):
    S = 2; rng = np.random.default_rng(seed)
    W2, H2 = W * S, H * S
    col = np.zeros((H2, W2, 3), np.float32); al = np.zeros((H2, W2), np.float32)
    yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32)
    def add(cx, cy, r, a, c, soft):
        m = np.exp(-0.5 * (((xx - cx) ** 2 + (yy - cy) ** 2) ** 0.5 / max(r, 0.5) / soft) ** 2)
        nonlocal col, al
        col += (m * a)[..., None] * c
        al = np.maximum(al, m * a)
    for i in range(40):
        add(rng.random() * W2, rng.random() * H2, (2 + rng.random() ** 2.2 * 70) * S,
            (0.10 + rng.random() * 0.30), np.array([1.0, 0.82, 0.56]) if rng.random() < 0.62 else np.array([0.62, 0.86, 1.0]), 0.6)
    for i in range(180):
        add(rng.random() * W2, rng.random() * H2, (1.1 + rng.random() * 1.8) * S,
            0.18 + rng.random() * 0.42, np.array([1.0, 0.90, 0.74]) if rng.random() < 0.7 else np.array([0.70, 0.92, 1.0]), 0.5)
    col = np.stack([gblur(col[..., c], 0.8 * S) for c in range(3)], axis=2)
    al = gblur(al, 0.55 * S)
    def down(a, mode):
        return np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((W, H), Image.LANCZOS))
    out = np.dstack([down(np.clip(col[..., c], 0, 1), 0) for c in range(3)] + [down(np.clip(al, 0, 1), 0)])
    out8 = np.clip(out * 255, 0, 255).astype(np.uint8)
    Image.fromarray(out8, "RGBA").save(os.path.join(OUT, f"fx_{W}x{H}.png"))

specs = [("16x9", 1920, 1080, (1.07, -0.03), (0.685, 0.60)),
         ("4x3", 1440, 1080, (1.05, -0.04), (0.605, 0.60))]
for tag, W, H, sun, charc in specs:
    make_bg(W, H, sun, charc, f"bg_{tag}.png")
    render_cracks(W, H)
    make_fx(W, H)
print("done")
for f in sorted(os.listdir(OUT)):
    if f.endswith(".png"): print(f, os.path.getsize(os.path.join(OUT, f)))
