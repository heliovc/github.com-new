"""Dia 36A — "E se você fosse um rola-bosta?" (formato CURTO; paleta: noite de savana, céu índigo → ameixa → damasco
no horizonte, Via Láctea creme-lilás, capim ocre-dourado sob a lua, acácias azul-petróleo quase preto; besouro
preto-azulado com brilho verde-esmeralda e olho âmbar; bola chocolate com fiapos de capim; Visão do Bicho dessaturada
em mosaico com a faixa em creme; planetário azul-noite; Egito em lápis-lazúli e ouro com sol vermelho-coral).

Cenas: hook (contra-plongée: o besouro girando em cima da bola contra a Via Láctea), ball (de lado: a bola cresce ao
lado do monte de esterco, contador ×50), thief (de cima: ladrões chegando; a volta que retorna ao monte riscada × a
reta para fora), dance (close: gira na bola e "tira uma foto" do céu), vision (Visão do Bicho: as estrelas somem no
borrão e fica só a faixa), roll (de lado: empurra de costas, de cabeça para baixo, trilha reta sob a faixa), first
(planetário: a mesa redonda, a galáxia projetada, medalha 1º e bússola), arena (de cima: trilha reta com céu × trilha
perdida com o céu tapado), egypt (parede lápis-lazúli: escaravelho dourado empurrando o sol), loop (o sol vira a bola,
o céu escurece → volta ao gancho).
Fatos: Dacke et al. 2013 (Current Biology), Scientific American 2013, San Diego Zoo (até 50× o peso), NHM Londres.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (12, 10, 44); SKY1 = (46, 24, 92); SKY2 = (118, 52, 112); SKY3 = (240, 150, 118)
MILK = (250, 236, 220); MILK_L = (206, 186, 255)
GRASS = (196, 150, 64); GRASS_D = (98, 70, 40); SOIL = (78, 52, 44); SOIL_D = (44, 28, 30)
ACACIA = (14, 34, 44)
BEET = (24, 30, 46); BEET_L = (56, 150, 128); BEET_M = (40, 64, 96); EYE = (255, 190, 70)
DUNG = (110, 70, 42); DUNG_D = (64, 40, 26); DUNG_L = (160, 112, 64); FIBER = (196, 160, 90)
THIEF = (150, 70, 40)
LAPIS = (22, 52, 140); LAPIS_D = (12, 28, 84); GOLD = (240, 190, 60); GOLD_D = (170, 120, 30); SUN = (240, 80, 60)
DOME0 = (6, 10, 30); DOME1 = (24, 34, 78)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def P_(x, y, s, rot=0.0, flip=1, sx=1.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def f(pts):
        out = []
        for px, py in pts:
            px *= flip * sx
            out.append((x + (px * c - py * sn) * s, y + (px * sn + py * c) * s))
        return out
    return f


# ======================================================================= o besouro de lado (cabeça para +x)
def beetle_side(ss, x, y, s, t=0.0, rot=0.0, flip=1, sx=1.0, pose="stand", alpha=255, col=BEET, eye=True, walk=0.0):
    """origem = centro do corpo; s = comprimento do corpo (px). pose: stand | push (patas de trás para cima/trás)."""
    P = P_(x, y, s, rot, flip, sx)
    ink = (*INK, alpha); iw = max(2, s * 0.012)
    lw = max(2, s * 0.028)
    ph = 2 * math.pi * 2.2 * t
    sw = lambda k: walk * 0.06 * math.sin(ph + k * 2.1)
    if pose == "push":
        legs = [[(-0.2, 0.0), (-0.48, -0.18), (-0.66, -0.4)], [(0.0, 0.04), (-0.3, 0.0), (-0.52, -0.14)],
                [(0.3, 0.04), (0.42, 0.24 + sw(0)), (0.62 + sw(1), 0.34)]]
    else:
        legs = [[(-0.22, 0.04), (-0.4 + sw(0), 0.2), (-0.5 + sw(0), 0.33)], [(0.0, 0.06), (-0.02 + sw(1), 0.22), (-0.08 + sw(1), 0.34)],
                [(0.3, 0.05), (0.46 + sw(2), 0.18), (0.56 + sw(2), 0.33)]]
    # patas do lado de lá (mais escuras)
    for lg in legs:
        q = [(px + 0.05, py - 0.01) for px, py in lg]
        ss.line(P(q), (*A.mixc(col, (0, 0, 0), 0.5), alpha), lw * 0.85)
    # élitro (cúpula)
    dome = A.ell_pts(-0.1, 0.02, 0.36, 0.34, 0, 40, math.pi, 2 * math.pi) + [(0.26, 0.06), (-0.46, 0.06)]
    ss.poly(P(dome), fill=(*col, alpha), ink=ink, w=iw)
    ss.poly(P(A.ell_pts(-0.16, -0.16, 0.16, 0.07, -18, 24)), fill=(*BEET_L, int(alpha * 0.55)))
    ss.poly(P(A.ell_pts(-0.24, -0.22, 0.06, 0.025, -22, 12)), fill=(255, 255, 255, int(alpha * 0.6)))
    for k in range(4):
        yy = -0.25 + k * 0.07
        ss.line(P([(-0.4 + k * 0.02, yy + 0.2), (-0.1, yy), (0.2 - k * 0.02, yy + 0.2)][1:]), (*BEET_M, int(alpha * 0.6)), max(1, iw * 0.5))
    # pronoto
    ss.poly(P(A.ell_pts(0.3, -0.06, 0.13, 0.15, 0, 28)), fill=(*A.mixc(col, BEET_M, 0.35), alpha), ink=ink, w=iw)
    ss.poly(P(A.ell_pts(0.28, -0.13, 0.06, 0.03, -20, 12)), fill=(*BEET_L, int(alpha * 0.5)))
    # cabeça em pá (borda serrilhada)
    head = [(0.4, -0.12), (0.52, -0.1), (0.6, -0.04), (0.64, 0.0), (0.6, 0.02), (0.63, 0.05), (0.56, 0.07), (0.42, 0.06)]
    ss.poly(P(head), fill=(*A.mixc(col, BEET_M, 0.2), alpha), ink=ink, w=iw)
    for k in range(3):
        ss.line(P([(0.56 + 0.02 * k, -0.07 + 0.05 * k), (0.64 + 0.02 * k, -0.08 + 0.05 * k)]), ink, max(1, iw * 0.7))
    # antena em leque
    ss.line(P([(0.5, -0.08), (0.56, -0.18)]), ink, max(1, iw * 0.8))
    for k in range(3):
        ss.poly(P(A.ell_pts(0.56 + 0.025 * k, -0.2 - 0.01 * k, 0.035, 0.014, 60 - 20 * k, 10)), fill=(*(150, 110, 60), alpha), ink=ink, w=max(1, iw * 0.5))
    if eye:
        ex, ey = 0.47, -0.05
        ss.poly(P(A.ell_pts(ex, ey, 0.055, 0.055, 0, 20)), fill=(*EYE, alpha), ink=ink, w=iw * 0.8)
        ss.poly(P(A.ell_pts(ex + 0.012, ey + 0.005, 0.028, 0.032, 0, 16)), fill=(*INK, alpha))
        ss.poly(P(A.ell_pts(ex - 0.012, ey - 0.02, 0.014, 0.012, 0, 10)), fill=(255, 255, 255, alpha))
    # patas do lado de cá (com espinhos)
    for k, lg in enumerate(legs):
        ss.line(P(lg), ink, lw)
        ss.line(P(lg), (*A.mixc(col, BEET_M, 0.4), alpha), lw * 0.55)
        a, b = lg[1], lg[2]
        for j in range(3):
            m = (lerp(a[0], b[0], 0.3 + 0.25 * j), lerp(a[1], b[1], 0.3 + 0.25 * j))
            ss.line(P([m, (m[0] + 0.035, m[1] - 0.02)]), ink, max(1, lw * 0.35))
    return P


# ======================================================================= o besouro de cima (cabeça para -y)
def beetle_top(ss, x, y, s, t=0.0, rot=0.0, alpha=255, col=BEET):
    P = P_(x, y, s, rot)
    ink = (*INK, alpha); iw = max(1.5, s * 0.02)
    ph = 2 * math.pi * 2.5 * t
    for sg in (-1, 1):
        for k, (by, ex, ey) in enumerate([(-0.12, 0.42, -0.36), (0.02, 0.44, 0.08), (0.14, 0.4, 0.42)]):
            w_ = 0.05 * math.sin(ph + k * 2 + (sg > 0) * 3.1)
            ss.line(P([(sg * 0.12, by), (sg * ex * 0.75, by + (ey - by) * 0.4 + w_), (sg * ex, ey + w_)]), ink, max(2, s * 0.04))
    ss.poly(P(A.ell_pts(0, 0.14, 0.2, 0.3, 0, 30)), fill=(*col, alpha), ink=ink, w=iw)
    ss.line(P([(0, -0.14), (0, 0.44)]), (*BEET_M, alpha), max(1, iw * 0.6))
    ss.poly(P(A.ell_pts(-0.08, 0.06, 0.05, 0.16, 0, 16)), fill=(*BEET_L, int(alpha * 0.5)))
    ss.poly(P(A.ell_pts(0, -0.2, 0.17, 0.1, 0, 24)), fill=(*A.mixc(col, BEET_M, 0.35), alpha), ink=ink, w=iw)
    ss.poly(P([(-0.14, -0.27), (0.14, -0.27), (0.12, -0.38), (0.06, -0.42), (0, -0.39), (-0.06, -0.42), (-0.12, -0.38)]),
            fill=(*A.mixc(col, BEET_M, 0.2), alpha), ink=ink, w=iw)


def dung_ball(ss, x, y, r, ang=0.0, alpha=255, seed=3):
    ss.circle(x, y, r, fill=(*DUNG, alpha), ink=(*INK, alpha), w=max(3, r * 0.03))
    ss.circle(x - r * 0.18, y - r * 0.2, r * 0.7, fill=(*DUNG_L, int(alpha * 0.35)))
    ss.circle(x + r * 0.1, y + r * 0.12, r * 0.85, fill=(*DUNG_D, int(alpha * 0.25)))
    rng = np.random.default_rng(seed)
    for k in range(22):
        a = math.radians(ang) + rng.uniform(0, 2 * math.pi); d = r * math.sqrt(rng.uniform(0.02, 0.85))
        cx, cy = x + d * math.cos(a), y + d * math.sin(a)
        b = rng.uniform(0, 2 * math.pi) + math.radians(ang); L = r * rng.uniform(0.08, 0.18)
        ss.line([(cx, cy), (cx + L * math.cos(b), cy + L * math.sin(b))], (*FIBER, int(alpha * 0.8)), max(2, r * 0.018))
    ss.oval(x - r * 0.35, y - r * 0.45, r * 0.18, r * 0.09, -30, fill=(255, 230, 190, int(alpha * 0.35)))


# ======================================================================= o céu
def _milky(w, h, p0, p1, width, seed=1, stars=900, band_a=1.0):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    d = (xx - p0[0]) * nx + (yy - p0[1]) * ny
    along = (xx - p0[0]) * dx / L + (yy - p0[1]) * dy / L
    wob = 0.25 * np.sin(along / 160.0) + 0.15 * np.sin(along / 57.0 + 1.3)
    g = np.exp(-((d / width) - wob) ** 2 * 1.4)
    rng = np.random.default_rng(seed)
    nz = np.asarray(Image.fromarray((rng.random((h // 16 + 1, w // 16 + 1)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    dust = np.exp(-((d / (width * 0.25)) - 0.3 * np.sin(along / 90.0)) ** 2) * 0.55
    a = np.clip(g * (0.55 + 0.6 * nz) - dust * g, 0, 1) * band_a
    col = np.zeros((h, w, 4), np.float32)
    mix = np.clip(nz, 0, 1)[..., None]
    col[..., :3] = np.array(MILK, np.float32) * mix + np.array(MILK_L, np.float32) * (1 - mix)
    col[..., 3] = a * 210
    band = Image.fromarray(col.astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(6))
    ss = SS(w, h, s=1)
    for k in range(stars):
        sx, sy = rng.uniform(0, w), rng.uniform(0, h)
        dd = abs((sx - p0[0]) * nx + (sy - p0[1]) * ny)
        if dd > width * 1.6 and rng.random() < 0.55: continue
        r = rng.choice([1.2, 1.6, 2.2, 3.2], p=[0.5, 0.3, 0.15, 0.05])
        ss.circle(sx, sy, r, fill=(255, 250, 240, int(rng.uniform(120, 255))))
    return band, ss.get()


def sky_bg(key="sky", horizon=0.74, ground=True):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.3, SKY1), (horizon - 0.12, SKY2), (horizon, SKY3), (1, SKY3)])
        band, st = _milky(W, H, (-200, 1500), (1300, 0), 210, seed=36)
        im.alpha_composite(st); im.alpha_composite(band)
        hy = int(H * horizon)
        if ground:
            ss = SS(W, H, s=2)
            # acácias no horizonte
            for (ax, aw, ah) in [(140, 260, 150), (760, 340, 190), (1020, 200, 120)]:
                ss.line([(ax, hy + 10), (ax + 10, hy - ah * 0.6), (ax - 30, hy - ah)], ACACIA, 14)
                ss.line([(ax + 10, hy - ah * 0.6), (ax + 50, hy - ah)], ACACIA, 12)
                ss.oval(ax, hy - ah - 18, aw / 2, 36, 0, fill=ACACIA)
            ss.rect(0, hy, W, H, fill=(*SOIL_D, 255))
            rng = np.random.default_rng(5)
            for k in range(160):
                gx = rng.uniform(-20, W + 20); gh = rng.uniform(30, 120); gy = hy + rng.uniform(0, H - hy)
                gh *= 0.6 + (gy - hy) / (H - hy)
                c = A.mixc(GRASS_D, GRASS, rng.uniform(0, 1) * (0.4 + 0.6 * (gy - hy) / (H - hy)))
                ss.poly([(gx - 5, gy), (gx + 5, gy), (gx + rng.uniform(-30, 30), gy - gh)], fill=(*c, 255))
            im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


# ======================================================================= cena 1: gancho (girando na bola contra a galáxia)
def hook_frame(t, with_bug=True):
    img = sky_bg()
    ss = SS(W, H, s=2)
    bx, by, br = 540, 1420, 270
    ss.oval(bx, by + br - 10, br * 1.1, 34, 0, fill=(0, 0, 0, 90))
    dung_ball(ss, bx, by, br, ang=8 * math.sin(t))
    if with_bug:
        a = t * 2.6
        sxv = math.cos(a)
        fl = 1 if sxv >= 0 else -1
        beetle_side(ss, bx, by - br - 0.3 * 470 + 18, 470, t=t, flip=fl, sx=max(0.18, abs(sxv)), walk=1.0)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.42)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.8), dy=8 * math.sin(lt * 1.1))


# ======================================================================= cena 2: a bola cresce (×50)
def side_ground(key="sideg"):
    def mk():
        im = sky_bg("sky_side", horizon=0.62, ground=False)
        ss = SS(W, H, s=2)
        hy = 1190
        ss.rect(0, hy, W, H, fill=(*SOIL, 255))
        ss.rect(0, hy, W, hy + 26, fill=(*GRASS_D, 255))
        rng = np.random.default_rng(8)
        for k in range(120):
            gx = rng.uniform(-20, W + 20); gh = rng.uniform(40, 170)
            ss.poly([(gx - 6, hy + 10), (gx + 6, hy + 10), (gx + rng.uniform(-40, 40), hy - gh)], fill=(*A.mixc(GRASS_D, GRASS, rng.uniform()), 255))
        for k in range(60):
            ss.circle(rng.uniform(0, W), rng.uniform(hy + 60, H), rng.uniform(3, 10), fill=(*SOIL_D, 200))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def dung_pile(ss, x, y, s):
    for (dx, dy, r) in [(-0.5, 0, 0.42), (0.1, 0.02, 0.5), (0.6, 0.04, 0.36), (-0.1, -0.38, 0.36), (0.32, -0.3, 0.3)]:
        ss.circle(x + dx * s, y + dy * s - r * s * 0.5, r * s, fill=DUNG_D, ink=INK, w=5)
        ss.circle(x + dx * s - r * s * 0.2, y + dy * s - r * s * 0.7, r * s * 0.5, fill=(*DUNG, 160))


def ball(ctx, lt):
    t5 = ctx.wt("50")
    u = ease(clamp01(lt / max(1.0, t5 + 0.4)))
    g = ease(clamp01((lt - t5 + 0.2) / 0.5))
    img = side_ground()
    ss = SS(W, H, s=2)
    hy = 1190
    dung_pile(ss, 230, hy + 20, 260)
    r = lerp(50, 210, u)
    bx = 640
    dung_ball(ss, bx, hy - r + 8, r, ang=lt * 40)
    beetle_side(ss, bx + r + 110, hy - 0.33 * 190, 190, t=lt, flip=-1, walk=1.0)
    n = int(round(lerp(1, 50, u)))
    ss.text((540, 700), f"×{n}", 230 if g < 1 else 230 + 12 * math.sin(lt * 8), "anton", fill=(255, 222, 40), stroke=10, stroke_fill=INK)
    ss.text((540, 860), "O PESO DO BESOURO", 52, "mont-Black", fill=(255, 255, 255), stroke=5, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.04 * u, cy=1000)


# ======================================================================= cena 3: ladrões (de cima)
def top_ground(key="topg"):
    def mk():
        im = A.vgrad(W, H, [(0, (86, 62, 60)), (1, (58, 40, 44))])
        ss = SS(W, H, s=2)
        rng = np.random.default_rng(31)
        for k in range(300):
            ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 7), fill=(*A.mixc(SOIL_D, (140, 110, 90), rng.uniform()), 160))
        for k in range(22):
            cx, cy = rng.uniform(0, W), rng.uniform(0, H)
            for j in range(9):
                a = rng.uniform(0, 2 * math.pi); L = rng.uniform(40, 110)
                ss.line([(cx, cy), (cx + L * math.cos(a), cy + L * math.sin(a))], (*A.mixc(GRASS_D, GRASS, rng.uniform()), 255), 7)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def thief(ctx, lt):
    tl = ctx.wt("ladrão"); tr = ctx.wt("reta")
    th = ease(clamp01((lt - tl + 0.3) / 1.2)); x = ease(clamp01((lt - tr + 1.2) / 0.6)); g = ease(clamp01((lt - tr + 0.2) / 0.6))
    img = top_ground()
    ss = SS(W, H, s=2)
    # monte de esterco no centro de cima
    for (dx, dy, r) in [(0, 0, 150), (-110, 40, 100), (120, 30, 110), (30, -90, 90)]:
        ss.circle(520 + dx, 520 + dy, r, fill=DUNG_D, ink=INK, w=5)
    ss.circle(500, 490, 70, fill=(*DUNG, 180))
    me = (540, 1100)
    # volta que retorna ao monte (errada)
    if x > 0:
        pts = [(me[0] + 260 * math.sin(v * 2 * math.pi) * (1 - v * 0.2), me[1] - 520 * v * v + 160 * math.sin(v * math.pi)) for v in np.linspace(0, 1, 50)]
        npt = max(2, int(len(pts) * min(1, x * 1.4)))
        for k in range(0, npt - 1, 2):
            ss.line([pts[k], pts[k + 1]], (255, 255, 255, 200), 10)
        if x > 0.7:
            cx, cy = pts[30]
            ss.line([(cx - 60, cy - 60), (cx + 60, cy + 60)], (255, 70, 70), 18)
            ss.line([(cx - 60, cy + 60), (cx + 60, cy - 60)], (255, 70, 70), 18)
    if g > 0:
        A.arrow(ss, me[0], me[1] + 120, me[0], lerp(me[1] + 120, H - 120, g), (255, 222, 40), w=34)
    # ladrões chegando dos lados
    for k, (sx_, sy_, ex_, ey_) in enumerate([(-120, 1300, 300, 1150), (1200, 1450, 790, 1230), (1150, 820, 820, 980)]):
        px, py = lerp(sx_, ex_, th), lerp(sy_, ey_, th)
        ang = math.degrees(math.atan2(me[0] - px, -(me[1] - py)))
        beetle_top(ss, px, py, 170, t=lt + k, rot=ang, col=THIEF)
        if th > 0.6:
            ss.text((px, py - 130), "!", 90, "anton", fill=(255, 90, 80), stroke=6, stroke_fill=INK)
    dung_ball(ss, me[0], me[1] + 40, 110, ang=lt * 30)
    beetle_top(ss, me[0], me[1] - 70, 180, t=lt, rot=0)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.03 + 0.03 * th, cy=1050)


# ======================================================================= cena 4: a dança e a "foto" do céu
def dance(ctx, lt):
    tg = ctx.wt("giro"); tf = ctx.wt("foto")
    spin = clamp01((lt - tg + 0.6) / 0.6)
    fl_ = clamp01(1 - abs(lt - tf) / 0.25)
    ph = ease(clamp01((lt - tf) / 0.6))
    img = sky_bg("sky_dance", horizon=0.8, ground=False)
    ss = SS(W, H, s=2)
    bx, by, br = 540, 1700, 470
    dung_ball(ss, bx, by, br, ang=3 * math.sin(lt))
    a = (lt - tg + 0.6) * 4.0 * spin
    sxv = math.cos(a) if spin > 0 else 1.0
    beetle_side(ss, bx, by - br - 0.3 * 640 + 22, 640, t=lt, flip=1 if sxv >= 0 else -1, sx=max(0.16, abs(sxv)), walk=0.6 + spin)
    if spin > 0:
        pts = [(bx + 380 * math.cos(v), by - br - 120 + 70 * math.sin(v)) for v in np.linspace(0.3, 2 * math.pi - 0.3, 40)]
        ss.line(pts, (255, 222, 40, int(200 * spin)), 10)
    img.alpha_composite(ss.get())
    if ph > 0:
        # polaroid do céu
        crop = sky_bg("sky_dance", horizon=0.8, ground=False).crop((240, 120, 840, 720)).resize((340, 340))
        card = Image.new("RGBA", (400, 460), (252, 248, 236, 255))
        card.alpha_composite(crop, (30, 30))
        s2 = SS(400, 460, s=2)
        s2.text((200, 418), "MEU MAPA", 40, "mont-Black", fill=INK)
        card.alpha_composite(s2.get())
        card = card.rotate(-8 + 6 * (1 - ph), expand=True, resample=Image.BICUBIC)
        sh, pad = A.shadow_of(card)
        A.paste(img, sh, 50 - pad + 10, lerp(-600, 450, ph) - pad + 24)
        A.paste(img, card, 50, lerp(-600, 450, ph))
    if fl_ > 0:
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(230 * fl_))))
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.03 * spin, dy=4 * math.sin(lt * 3))


# ======================================================================= cena 5: Visão do Bicho (só a faixa)
def vision_sky(key="vsky"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (1, SKY1)])
        band, st = _milky(W, H, (-100, 1700), (1180, 100), 240, seed=77, stars=1600)
        im.alpha_composite(st); im.alpha_composite(band)
        return im
    return cached(key, mk)


def vision(ctx, lt):
    te = ctx.wt("estrelas"); tf = ctx.wt("faixa")
    b = ease(clamp01((lt - te + 0.1) / 1.0)); f = ease(clamp01((lt - tf + 0.2) / 0.6))
    base = vision_sky()
    blur = cached("vsky_blur", lambda: vision_sky().filter(ImageFilter.GaussianBlur(26)))
    img = Image.blend(base, blur, b)
    # realça a faixa (o borrão some com as estrelas, a faixa fica)
    if b > 0:
        band, _ = cached("vband", lambda: _milky(W, H, (-100, 1700), (1180, 100), 240, seed=77, stars=0))
        bb = cached("vband_b", lambda: band.filter(ImageFilter.GaussianBlur(20)))
        k = np.array(bb); k[..., 3] = (k[..., 3] * min(1.0, 0.8 * b + 0.6 * f)).astype(np.uint8)
        img.alpha_composite(Image.fromarray(k))
    a = math.radians(4 * math.sin(lt * 0.9))
    img = A.cam(img, rot=math.degrees(a) * 0.5, zoom=1.04)
    img = A.compound_eye(img, cell=34, amount=0.35 + 0.55 * b, tint=(0.95, 0.95, 1.05))
    gr = np.asarray(img.convert("L").convert("RGB"), np.float32)
    col = np.asarray(img.convert("RGB"), np.float32)
    img = Image.fromarray(np.clip(col * (1 - 0.5 * b) + gr * 0.5 * b, 0, 255).astype(np.uint8)).convert("RGBA")
    ss = SS(W, H, s=2)
    if f > 0:
        A.arrow(ss, lerp(300, 200, 0), 1250, lerp(300, 820, f), lerp(1250, 520, f), (255, 222, 40), w=30)
        ss.text((400, 700), "NORTE DO DIA", 50, "mont-Black", fill=(255, 236, 120, int(255 * f)), stroke=5, stroke_fill=INK)
    # borda da cabeça (pá) e antenas em leque (POV)
    ss.poly([(-20, H + 20), (-20, 1760), (200, 1700), (380, 1740), (540, 1690), (700, 1740), (880, 1700), (1100, 1760), (1100, H + 20)],
            fill=BEET, ink=INK, w=8)
    for k in range(6):
        ss.line([(200 + k * 136, 1720), (240 + k * 136, 1690)], INK, 8)
    for sg in (-1, 1):
        x0 = 540 + sg * 330
        ss.line([(x0, 1720), (x0 + sg * 60, 1560)], INK, 14)
        for j in range(3):
            ss.oval(x0 + sg * (70 + 26 * j), 1530 - 14 * j, 60, 20, sg * (60 - 20 * j), fill=(150, 110, 60), ink=INK, w=5)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.55)


# ======================================================================= cena 6: empurra de costas, reto
def roll(ctx, lt):
    td = ctx.wt("desviar")
    g = ease(clamp01((lt - td + 0.3) / 0.6))
    img = sky_bg("sky_side2", horizon=0.66, ground=False)
    ss = SS(W, H, s=2)
    hy = 1060
    off = (lt * 160) % 120
    ss.rect(0, hy, W, H, fill=(*SOIL, 255))
    rng = np.random.default_rng(66)
    for k in range(5):
        yy = hy + 200 + k * 150
        ss.rect(0, yy, W, yy + 70, fill=(*A.mixc(SOIL, SOIL_D, 0.3 + 0.12 * k), 255))
    for k in range(70):
        px = (rng.uniform(0, W + 200) - lt * 160) % (W + 200) - 100; py = rng.uniform(hy + 80, H - 40); r = rng.uniform(8, 30)
        ss.oval(px, py, r * 1.4, r, rng.uniform(-20, 20), fill=(*A.mixc(SOIL, (150, 120, 100), rng.uniform(0.2, 0.7)), 255), ink=(*INK, 120), w=3)
    for k in range(4):
        rx = (k * 320 + 80 - lt * 160) % (W + 300) - 150
        ss.line(A.spline([(rx, hy + 20), (rx + 40, hy + 260), (rx - 30, hy + 480), (rx + 60, hy + 700)], n=8, closed=False), (*GRASS_D, 200), 8)
    for k in range(-1, 11):
        x = k * 120 - off
        ss.poly([(x, hy + 6), (x + 10, hy + 6), (x + 30, hy - 90 - 40 * math.sin(k * 1.7))], fill=(*GRASS_D, 255))
    # trilha reta no chão (pontilhado ficando para trás)
    for k in range(14):
        x = 520 - k * 70 + (lt * 160) % 70
        ss.rrect(x - 20, hy + 40, x + 20, hy + 54, 7, fill=(255, 222, 40, 200))
    # monte ficando para trás
    dung_pile(ss, -60 - lt * 120, hy + 30, 200)
    br = 200; bx = 720
    dung_ball(ss, bx, hy - br + 6, br, ang=lt * 80)
    # besouro de cabeça para baixo, empurrando com as patas de trás
    beetle_side(ss, bx - br - 90, hy - 170, 340, t=lt, rot=-48, flip=-1, pose="push", walk=1.0)
    if g > 0:
        A.arrow(ss, 280, 640, lerp(280, 900, g), lerp(640, 500, g), (255, 222, 40), w=26)
        ss.text((560, 760), "MESMA DIREÇÃO", 48, "mont-Black", fill=(255, 240, 160, int(255 * g)), stroke=5, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.42), zoom=1.03, dy=4 * math.sin(lt * 9))


# ======================================================================= cena 7: o planetário (1º)
def first(ctx, lt):
    tp = ctx.wt("primeiro"); tb = ctx.wt("bússola")
    m = A.back(clamp01((lt - tp + 0.1) / 0.5)); c = ease(clamp01((lt - tb + 0.3) / 0.7))
    def mk():
        im = A.vgrad(W, H, [(0, DOME0), (0.6, DOME1), (1, (10, 12, 26))])
        band, st = _milky(W, H, (-150, 900), (1230, 300), 170, seed=12, stars=700)
        im.alpha_composite(st); im.alpha_composite(band)
        ss = SS(W, H, s=2)
        for k in range(7):
            yy = 200 + k * 140
            ss.line([(540 + 1100 * math.cos(math.radians(a)), yy + 140 * math.sin(math.radians(a)) * 0.0 + 400 * (1 - math.sin(math.radians(a))) * 0)
                     for a in np.linspace(180, 360, 2)], (90, 110, 180, 30), 2)
        ss.oval(540, 1500, 470, 150, 0, fill=(232, 236, 244), ink=INK, w=6)
        ss.rect(90, 1500, 990, 1560, fill=(150, 160, 180))
        ss.oval(540, 1560, 450, 140, 0, fill=(110, 120, 140))
        ss.oval(540, 1500, 470, 150, 0, fill=(232, 236, 244), ink=INK, w=6)
        ss.oval(540, 1500, 420, 128, 0, ink=(150, 160, 190), w=4)
        im.alpha_composite(ss.get())
        return im
    img = cached("planet", mk).copy()
    ss = SS(W, H, s=2)
    dung_ball(ss, 600, 1440, 80, ang=lt * 60)
    beetle_side(ss, 600 - 80 - 40, 1480 - 50, 130, t=lt, rot=-48, flip=-1, pose="push", walk=1.0)
    if m > 0:
        r = 170 * m
        ss.circle(540, 720, r * 1.15, fill=(255, 190, 40), ink=INK, w=8)
        ss.circle(540, 720, r * 0.92, fill=(255, 222, 80), ink=(200, 140, 20), w=6)
        ss.text((540, 730), "1º", int(200 * m) + 1, "anton", fill=INK)
        for sg in (-1, 1):
            ss.poly([(540 + sg * 60 * m, 720 + r), (540 + sg * 150 * m, 720 + r + 180 * m), (540 + sg * 100 * m, 720 + r + 150 * m),
                     (540 + sg * 20 * m, 720 + r + 20)], fill=(220, 60, 70), ink=INK, w=5)
    if c > 0:
        cx, cy, R = 870, 900, 120 * c
        ss.circle(cx, cy, R, fill=(250, 246, 236, 230), ink=INK, w=6)
        a = math.radians(-24)
        ss.poly([(cx + R * 0.8 * math.sin(a), cy - R * 0.8 * math.cos(a)), (cx + R * 0.15 * math.cos(a), cy + R * 0.15 * math.sin(a)),
                 (cx - R * 0.15 * math.cos(a), cy - R * 0.15 * math.sin(a))], fill=(230, 60, 60), ink=INK, w=4)
        ss.poly([(cx - R * 0.8 * math.sin(a), cy + R * 0.8 * math.cos(a)), (cx + R * 0.15 * math.cos(a), cy + R * 0.15 * math.sin(a)),
                 (cx - R * 0.15 * math.cos(a), cy - R * 0.15 * math.sin(a))], fill=(60, 70, 110), ink=INK, w=4)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.04 * ease(clamp01(lt / ctx.dur)), cy=1000)


# ======================================================================= cena 8: a arena (céu tapado = perdido)
def arena(ctx, lt):
    tt = ctx.wt("tapado"); tp = ctx.wt("perdido")
    u = clamp01((lt - tt + 0.2) / max(0.8, ctx.dur - tt))
    p = ease(clamp01((lt - tp + 0.2) / 0.5))
    img = A.vgrad(W, H, [(0, (20, 24, 52)), (1, (8, 10, 26))])
    ss = SS(W, H, s=2)
    cx, cy, R = 540, 1100, 400
    ss.circle(cx, cy, R + 30, fill=(110, 120, 140), ink=INK, w=6)
    ss.circle(cx, cy, R, fill=(236, 238, 244), ink=INK, w=6)
    ss.circle(cx, cy, 20, fill=(150, 150, 170))
    # trilha com céu (reta, apagada)
    ss.line([(cx, cy), (cx + R * 0.97 * math.cos(math.radians(-60)), cy + R * 0.97 * math.sin(math.radians(-60)))], (255, 200, 40, 170), 14)
    ss.text((cx + 300, cy - 440), "COM CÉU", 46, "mont-Black", fill=(255, 222, 40), stroke=5, stroke_fill=INK)
    # trilha perdida
    pts = []
    for v in np.linspace(0, 1, 160):
        ang = v * 7.0 + 0.6 * math.sin(v * 23)
        rr = R * 0.9 * v ** 0.8
        pts.append((cx + rr * math.cos(ang + 2.0) + 30 * math.sin(v * 31), cy + rr * math.sin(ang + 2.0) + 30 * math.cos(v * 27)))
    n = max(2, int(len(pts) * ease(u)))
    ss.line(pts[:n], (230, 60, 70), 12)
    hx, hy = pts[n - 1]
    hx2, hy2 = pts[max(0, n - 4)]
    ang = math.degrees(math.atan2(hx - hx2, -(hy - hy2))) + 180
    ss.circle(hx, hy, 34, fill=DUNG, ink=INK, w=4)
    beetle_top(ss, hx - 50 * math.sin(math.radians(ang + 180)) * -1, hy + 50 * math.cos(math.radians(ang + 180)) * -1, 90, t=lt, rot=ang)
    # nuvem tapando o céu
    for (dx, dy, r) in [(-90, 0, 90), (0, -40, 110), (100, 0, 90), (0, 30, 80)]:
        ss.circle(210 + dx * 0.7, 560 + dy * 0.7, r * 0.7, fill=(150, 156, 176), ink=INK, w=5)
    ss.text((210, 680), "CÉU TAPADO", 46, "mont-Black", fill=(255, 255, 255), stroke=5, stroke_fill=INK)
    if p > 0:
        ss.text((cx, cy + R + 140), "?", int(160 * p) + 1, "anton", fill=(230, 60, 70), stroke=8, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.02 * u, cy=1000)


# ======================================================================= cena 9: Egito (empurra o sol)
def scarab_gold(ss, x, y, s, alpha=255):
    P = P_(x, y, s)
    ink = (*INK, alpha)
    for sg in (-1, 1):
        for k, (by, ex, ey) in enumerate([(-0.12, 0.42, -0.36), (0.02, 0.46, 0.06), (0.14, 0.4, 0.42)]):
            ss.line(P([(sg * 0.12, by), (sg * ex * 0.75, by + (ey - by) * 0.4), (sg * ex, ey)]), ink, s * 0.05)
            ss.line(P([(sg * 0.12, by), (sg * ex * 0.75, by + (ey - by) * 0.4), (sg * ex, ey)]), (*GOLD_D, alpha), s * 0.025)
        # asas abertas
        ss.poly(P([(sg * 0.14, 0.0), (sg * 0.9, -0.1), (sg * 1.05, 0.08), (sg * 0.8, 0.2), (sg * 0.18, 0.18)]), fill=(*LAPIS, alpha), ink=ink, w=5)
        for j in range(4):
            ss.line(P([(sg * (0.3 + 0.17 * j), -0.05 + 0.01 * j), (sg * (0.28 + 0.15 * j), 0.18)]), (*GOLD, alpha), 6)
    ss.poly(P(A.ell_pts(0, 0.14, 0.2, 0.3, 0, 30)), fill=(*GOLD, alpha), ink=ink, w=6)
    ss.line(P([(0, -0.14), (0, 0.44)]), (*GOLD_D, alpha), 6)
    ss.poly(P(A.ell_pts(0, -0.2, 0.17, 0.1, 0, 24)), fill=(*GOLD, alpha), ink=ink, w=6)
    ss.poly(P([(-0.14, -0.27), (0.14, -0.27), (0.12, -0.38), (0, -0.4), (-0.12, -0.38)]), fill=(*GOLD_D, alpha), ink=ink, w=6)


def egypt_bg(key="egypt"):
    def mk():
        im = A.vgrad(W, H, [(0, LAPIS), (1, LAPIS_D)])
        ss = SS(W, H, s=2)
        for y in (150, 1700):
            ss.rect(0, y, W, y + 50, fill=(*GOLD, 255))
            for k in range(0, W, 60):
                ss.rect(k, y + 10, k + 30, y + 40, fill=(*SUN, 255))
        rng = np.random.default_rng(2)
        for col_ in range(2):
            x0 = 60 if col_ == 0 else W - 140
            for k in range(9):
                yy = 260 + k * 150
                kind = rng.integers(0, 4)
                c = (*GOLD, 200)
                if kind == 0: ss.circle(x0 + 40, yy + 40, 30, ink=c, w=7)
                elif kind == 1: ss.line([(x0 + 10, yy + 70), (x0 + 40, yy + 10), (x0 + 70, yy + 70)], c, 7)
                elif kind == 2: ss.line([(x0 + 10, yy + 40), (x0 + 70, yy + 40)], c, 9); ss.circle(x0 + 40, yy + 20, 12, fill=c)
                else: ss.rrect(x0 + 10, yy + 20, x0 + 70, yy + 60, 10, ink=c, w=7)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def egypt(ctx, lt):
    ts = ctx.wt("sol")
    g = ease(clamp01((lt - ts + 0.3) / 0.7))
    img = egypt_bg()
    y0 = lerp(1010, 970, ease(clamp01(lt / ctx.dur)))
    sun_y = y0 - 380 - 30 * g
    A.paste_c(img, A.glow(300 + 100 * g, (255, 160, 80), int(120 + 100 * g)), 540, sun_y)
    ss = SS(W, H, s=2)
    ss.circle(540, sun_y, 180, fill=SUN, ink=INK, w=8)
    ss.circle(540, sun_y, 148, ink=(*GOLD, 255), w=10)
    for k in range(12):
        a = 2 * math.pi * k / 12 + lt * 0.3
        ss.line([(540 + 200 * math.cos(a), sun_y + 200 * math.sin(a)), (540 + (240 + 30 * g) * math.cos(a), sun_y + (240 + 30 * g) * math.sin(a))],
                (*GOLD, int(120 + 135 * g)), 12)
    scarab_gold(ss, 540, y0, 440)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.03 * g, cy=800)


# ======================================================================= cena 10: o sol vira a bola → volta ao gancho
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.72) / (ctx.dur * 0.26)))
    base = hook_frame(tr)
    if k >= 1:
        return A.cam(base, zoom=1.05 + 0.02 * math.sin(tr * 0.8), dy=8 * math.sin(tr * 1.1))
    u = ease(clamp01(lt / max(0.5, ctx.dur * 0.6)))
    sky = sky_bg()
    eg = egypt_bg()
    bg = Image.blend(eg, sky, u)
    ss = SS(W, H, s=2)
    bx, by = 540, lerp(880, 1420, u); r = lerp(230, 270, u)
    if u < 1:
        ss.circle(bx, by, r, fill=(*SUN, int(255 * (1 - u))))
    dung_ball(ss, bx, by, r, alpha=int(255 * u), ang=lt * 20)
    beetle_side(ss, bx, by - r - 0.3 * 470 + 18, 470, t=lt, alpha=int(255 * u), walk=1.0)
    bg.alpha_composite(ss.get())
    img = Image.blend(A.vignette(bg, 0.42), base, k)
    return A.cam(img, zoom=lerp(1.03, 1.05 + 0.02 * math.sin(tr * 0.8), k), dy=lerp(0, 8 * math.sin(tr * 1.1), k))


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_bug=False)
    img.alpha_composite(A.rgrad(560, [(0, (255, 236, 200, 110)), (1, (255, 236, 200, 0))]), (540 - 560, 1080 - 560))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760)
    ww, hh = int(s * 1.5), int(s * 0.95)
    ss = SS(ww, hh, s=2)
    beetle_side(ss, ww / 2 + s * 0.05, hh * 0.42, s, t=0.0, flip=-1)
    return ss.get()
