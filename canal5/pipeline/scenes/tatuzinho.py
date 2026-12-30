"""Dia 38A — "E se você fosse um tatuzinho-de-jardim?" (formato CURTO; paleta: embaixo do vaso de manhã depois da
rega, terracota e musgo verde-lima, terra cacau, folhas secas mostarda, tatuzinho cinza-ardósia azulado com pintas
creme; raio-X azul-noite com água verde e amônia lilás; sol seco branco-limão com chão ocre rachado; Visão do Bicho
escura e borrada com a umidade em névoa verde).

Cenas: hook (rente ao musgo: o tatuzinho andando de lado, as 14 patas em onda, gotas caindo; o camarão "primo" aparece
em cima), pot (corte do vaso de barro: o tatuzinho embaixo da borda, medidor de umidade subindo), gills (raio-X de
baixo: as plaquinhas da barriga com água verde e bolhas de ar), dry (sol forte: chão rachado, as plaquinhas no
selo ficam cinza, ondas de calor), vision (Visão do Bicho: tudo escuro e borrado, a umidade em névoa verde, antenas na
borda de baixo), drink (close: o bumbum encosta na gota e a água sobe em verde), gas (raio-X de lado: a amônia sai em
bolhas lilás "NH3"), ball (uma formiga chega e o tatuzinho vira bola), loop (a bola abre e volta ao quadro do gancho).
Fatos: Spencer & Edney 1954 (J. Exp. Biol.), Wright & O'Donnell 1993 (J. Exp. Biol.), Univ. Wuppertal 2025.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

BODY = (96, 110, 136); BODY_D = (56, 64, 86); BODY_L = (156, 172, 198); SPOT = (240, 224, 170)
MOSS = (162, 200, 64); MOSS_D = (96, 140, 40); MOSS_L = (206, 232, 110)
SOIL = (96, 62, 46); SOIL_D = (60, 38, 30); POT = (206, 104, 66); POT_D = (150, 70, 46); POT_L = (236, 150, 104)
LEAF = (218, 172, 60); LEAF_D = (166, 120, 40)
BG0 = (40, 74, 52); BG1 = (120, 150, 80)
XR0 = (10, 22, 54); XR1 = (24, 48, 96); WATER = (90, 240, 150); NH3 = (200, 150, 255)
SUN0 = (255, 252, 214); SUN1 = (250, 220, 120); DRY = (214, 168, 96); DRY_D = (160, 116, 64)
SHRIMP = (255, 150, 130)
GROUND = 1000
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def P_(x, y, s, rot=0.0, flip=1):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(x + (flip * px * c - py * sn) * s, y + (flip * px * sn + py * c) * s) for px, py in pts]


def dome_top(u):
    """altura do casco (u de -0.5 a 0.5)."""
    return -0.3 * math.sqrt(max(0.0, 1 - (u / 0.5) ** 2)) ** 0.8


# ======================================================================= o tatuzinho de lado (cabeça para +x)
def tatu_side(ss, x, y, s, t=0.0, flip=1, walk=1.0, alpha=255, rot=0.0, eye=True, xray=False, legs=True):
    """(x, y) = centro da base do corpo (onde as patas encostam ~0.08*s abaixo). s = comprimento do corpo."""
    P = P_(x, y, s, rot, flip)
    ink = (*INK, alpha); iw = max(2, s * 0.010)
    body = (*BODY, alpha) if not xray else (*BODY_L, int(alpha * 0.22))
    # patas: 7 pares, em onda (metacrônica)
    if legs:
        for side, dk in ((0, 0.0), (1, 0.5)):
            for k in range(7):
                bx = -0.34 + k * 0.115
                ph = 2 * math.pi * (2.2 * t - k * 0.14 + dk)
                sw = walk * 0.035 * math.sin(ph)
                lift = max(0.0, walk * 0.03 * math.cos(ph))
                col = BODY_D if side == 0 else A.mixc(BODY_D, (0, 0, 0), 0.35)
                pts = [(bx, -0.01), (bx + 0.02 + sw * 0.5, 0.04 - lift * 0.5), (bx + 0.035 + sw, 0.085 - lift)]
                ss.line(P(pts), ink, max(2, s * 0.022))
                ss.line(P(pts), (*col, alpha), max(1, s * 0.012))
    # rabinho (urópodes)
    ss.poly(P([(-0.5, -0.02), (-0.57, 0.0), (-0.55, 0.03), (-0.48, 0.02)]), fill=body, ink=ink, w=iw)
    # casco
    top = [(u, dome_top(u)) for u in np.linspace(-0.5, 0.5, 40)]
    shell = top + [(0.5, 0.0), (0.42, 0.02), (-0.42, 0.02), (-0.5, 0.0)]
    ss.poly(P(shell), fill=body, ink=ink, w=iw)
    if not xray:
        # brilho de cima
        hl = [(u, dome_top(u) * 0.92) for u in np.linspace(-0.36, 0.3, 20)] + [(u, dome_top(u) * 0.72) for u in np.linspace(0.3, -0.36, 20)]
        ss.poly(P(hl), fill=(*BODY_L, int(alpha * 0.55)))
    # segmentos: 7 do tórax + 5 da cauda (mais estreitos)
    xs = [0.36 - k * 0.1 for k in range(7)] + [-0.34 - k * 0.035 for k in range(5)]
    for k, u in enumerate(xs):
        top_y = dome_top(u)
        pts = [(u + 0.015, 0.01), (u - 0.005, top_y * 0.5), (u - 0.02, top_y + 0.005)]
        ss.line(P(pts), (*BODY_D, alpha if not xray else int(alpha * 0.4)), max(2, s * 0.011))
        if not xray and k < 7:
            # pintas creme na borda de cada placa
            ss.poly(P(A.ell_pts(u - 0.04, -0.035, 0.022, 0.013, 0, 10)), fill=(*SPOT, int(alpha * 0.85)))
            ss.poly(P(A.ell_pts(u - 0.05, top_y * 0.55, 0.012, 0.009, 0, 8)), fill=(*SPOT, int(alpha * 0.5)))
    # cabeça
    hd = A.ell_pts(0.5, -0.06, 0.07, 0.075, 0, 20)
    ss.poly(P(hd), fill=(*BODY_D, alpha) if not xray else body, ink=ink, w=iw)
    if eye:
        ss.poly(P(A.ell_pts(0.51, -0.085, 0.03, 0.03, 0, 14)), fill=(*INK, alpha))
        ss.poly(P(A.ell_pts(0.502, -0.095, 0.011, 0.011, 0, 8)), fill=(255, 255, 255, alpha))
    # antenas (2 segmentos, balançando)
    for j, off in enumerate((0.0, 0.9)):
        a1 = 0.06 * math.sin(t * 5 + off); a2 = 0.08 * math.sin(t * 6.3 + off + 1)
        ant = [(0.55, -0.09), (0.66 + j * 0.02, -0.17 + a1), (0.8 + j * 0.03, -0.12 + a1 + a2)]
        ss.line(P(ant), ink, max(2, s * 0.018))
        ss.line(P(ant), (*BODY_D, alpha), max(1, s * 0.009))
    return P


# ======================================================================= a bola
def tatu_ball(ss, x, y, r, rot=0.0, alpha=255):
    ink = (*INK, alpha)
    ss.circle(x, y, r, fill=(*BODY, alpha), ink=ink, w=max(3, r * 0.04))
    ss.oval(x - r * 0.25, y - r * 0.3, r * 0.55, r * 0.32, -30, fill=(*BODY_L, int(alpha * 0.5)))
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for k in range(-5, 6):
        d = k * r * 0.17
        hw = math.sqrt(max(0.0, r * r - d * d)) * 0.96
        pts = []
        for v in np.linspace(-1, 1, 16):
            px, py = v * hw, d + r * 0.07 * (1 - v * v)
            pts.append((x + px * c - py * sn, y + px * sn + py * c))
        ss.line(pts, (*BODY_D, alpha), max(2, r * 0.03))
        if abs(k) < 5:
            px, py = hw * 0.8, d + r * 0.04
            ss.circle(x + px * c - py * sn, y + px * sn + py * c, r * 0.04, fill=(*SPOT, int(alpha * 0.8)))
    ss.circle(x, y, r, ink=ink, w=max(3, r * 0.04))


# ======================================================================= camarão (o primo)
def shrimp(ss, x, y, s, alpha=255):
    P = P_(x, y, s)
    ink = (*INK, alpha)
    segs = []
    for k in range(6):
        a = math.radians(-20 + k * 30)
        segs.append((0.3 * math.cos(a) - 0.1, 0.25 * math.sin(a)))
    for k, (px, py) in enumerate(segs):
        rr = 0.12 - k * 0.012
        ss.poly(P(A.ell_pts(px, py, rr, rr * 0.8, 0, 16)), fill=(*SHRIMP, alpha), ink=ink, w=3)
    ss.poly(P(A.ell_pts(0.25, -0.12, 0.2, 0.11, -15, 20)), fill=(*SHRIMP, alpha), ink=ink, w=3)
    ss.poly(P([(-0.2, 0.32), (-0.38, 0.42), (-0.3, 0.28)]), fill=(*SHRIMP, alpha), ink=ink, w=3)
    ss.circle(*P([(0.38, -0.18)])[0], s * 0.025, fill=ink)
    for j in range(2):
        ss.line(P([(0.42, -0.15), (0.75, -0.42 + j * 0.12), (1.0, -0.3 + j * 0.2)]), ink, 3)
    for k in range(5):
        bx = 0.2 - k * 0.08
        ss.line(P([(bx, 0.0), (bx + 0.02, 0.12)]), ink, 3)


# ======================================================================= fundo do gancho (rente ao musgo)
def ground_bg(key="ground"):
    def mk():
        im = A.vgrad(W, H, [(0, BG0), (0.45, BG1), (0.52, (180, 170, 110)), (1, SOIL_D)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(38)
        # vaso desfocado no alto à esquerda
        ss.ellipse(140, 420, 420, 520, fill=(*POT, 255))
        ss.ellipse(140, 420, 420, 520, ink=(*POT_D, 255), w=30)
        ss.rect(-300, -100, 560, 120, (*POT_L, 255))
        # folhas grandes desfocadas no alto à direita
        for k in range(5):
            ss.oval(800 + k * 70, 260 + 90 * k, 240, 70, 30 + 20 * k, fill=(*MOSS_D, 255))
        im.alpha_composite(ss.get())
        im = im.filter(ImageFilter.GaussianBlur(22))
        ss = SS(W, H, s=1)
        # chão: musgo e terra
        ss.rect(0, GROUND - 10, W, H, (*SOIL, 255))
        for i in range(900):
            px = rng.uniform(-20, W + 20); py = GROUND - 30 + rng.uniform(0, 70)
            ss.circle(px, py, rng.uniform(10, 26), fill=(*[MOSS, MOSS_D, MOSS_L][rng.integers(0, 3)], 255))
        for i in range(1400):
            px = rng.uniform(0, W); py = GROUND + 60 + rng.uniform(0, H - GROUND)
            c = [SOIL_D, (124, 84, 60), (80, 50, 36), MOSS_D][rng.integers(0, 4)]
            ss.circle(px, py, rng.uniform(3, 12), fill=(*c, int(rng.uniform(120, 255))))
        # folha seca mostarda no chão
        ss.oval(880, GROUND + 40, 150, 46, -8, fill=(*LEAF, 255), ink=(*LEAF_D, 255), w=5)
        ss.line([(740, GROUND + 58), (1020, GROUND + 20)], (*LEAF_D, 255), 4)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def drops(ss, t, seed=1, n=7, x0=0, x1=W, y0=0, y1=GROUND):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = rng.uniform(x0, x1); sp = rng.uniform(0.6, 1.0); ph = rng.uniform(0, 1)
        v = (t * sp * 0.7 + ph) % 1
        y = lerp(y0, y1, v * v)
        ss.ellipse(x, y, 9, 15, fill=(210, 250, 255, 200), ink=(255, 255, 255, 220), w=2)


def hook_frame(t, with_bug=True, shrimp_k=0.0):
    img = ground_bg().copy()
    ss = SS(W, H, s=2)
    drops(ss, t + 0.37, seed=5, n=6, y1=GROUND + 10)
    if with_bug:
        tatu_side(ss, 560 - 30 * t, GROUND + 6, 780, t=t, walk=1.0, rot=-1.5)
    if shrimp_k > 0:
        a = int(235 * clamp01(shrimp_k))
        sc = lerp(0.6, 1.0, A.back(clamp01(shrimp_k)))
        ss.rrect(250, 430, 830, 760, 40, fill=(255, 250, 240, a), ink=(*INK, a), w=7)
        shrimp(ss, 560, 600, 380 * sc, alpha=a)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.42)


def hook(ctx, lt):
    tc = ctx.wt("camarão")
    k = clamp01((lt - tc + 0.25) / 0.45)
    return A.cam(hook_frame(lt, shrimp_k=k), zoom=1.05 + 0.015 * math.sin(lt * 1.1), rot=1.2 * math.sin(lt * 0.7), cy=GROUND - 120)


# ======================================================================= cena 2: corte do vaso
def pot_bg(key="potbg"):
    def mk():
        im = A.vgrad(W, H, [(0, (226, 236, 210)), (0.55, (196, 214, 170)), (0.56, SOIL), (1, SOIL_D)])
        ss = SS(W, H, s=1)
        # vaso de barro (de lado), com a planta
        for k in range(6):
            ss.oval(540 + (k - 2.5) * 90, 230 - 30 * abs(k - 2.5), 70, 210, (k - 2.5) * 16, fill=(*MOSS_D, 255), ink=(*INK, 255), w=6)
        ss.poly([(250, 420), (830, 420), (760, 1040), (320, 1040)], fill=(*POT, 255), ink=(*INK, 255), w=10)
        ss.rect(220, 380, 860, 470, (*POT_L, 255))
        ss.rrect(220, 380, 860, 470, 10, ink=(*INK, 255), w=10)
        ss.poly([(290, 470), (380, 470), (350, 1040), (320, 1040)], fill=(*POT_L, 120))
        # pratinho com água
        ss.rrect(250, 1030, 830, 1070, 16, fill=(*POT_D, 255), ink=(*INK, 255), w=8)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def pot(ctx, lt):
    tu = ctx.wt("úmida")
    u = ease(clamp01((lt - tu + 0.6) / 1.0))
    img = pot_bg().copy()
    ss = SS(W, H, s=2)
    drops(ss, lt, seed=9, n=5, x0=300, x1=780, y0=470, y1=1040)
    # névoa verde de umidade embaixo do vaso
    fog = A.rgrad(330, [(0, (*WATER, int(110 * (0.3 + 0.7 * u)))), (1, (*WATER, 0))])
    img.alpha_composite(fog, (540 - 330, 1130 - 330))
    # tatuzinhos embaixo do pratinho
    tatu_side(ss, 430 + 30 * math.sin(lt * 0.8), 1160, 330, t=lt, walk=0.8)
    tatu_side(ss, 720, 1170, 230, t=lt + 0.4, flip=-1, walk=0.5)
    tatu_ball(ss, 230, 1150, 60, rot=20)
    # medidor de umidade
    gx, gy = 900, 1420
    ss.rrect(gx - 60, gy - 330, gx + 60, gy + 40, 40, fill=(250, 250, 240), ink=INK, w=8)
    lvl = lerp(0.35, 0.95, u)
    ss.rrect(gx - 38, gy + 18 - 330 * lvl, gx + 38, gy + 18, 26, fill=WATER)
    ss.text((gx, gy + 110), f"{int(round(lerp(35, 95, u)))}%", 76, "anton", fill=(255, 255, 255), stroke=6, stroke_fill=INK)
    ss.text((300, 1520), "UMIDADE", 60, "mont-Black", fill=(255, 255, 255, int(255 * u)), stroke=5, stroke_fill=INK)
    img.alpha_composite(ss.get())
    img = A.vignette(img, 0.35)
    return A.cam(img, zoom=1.02 + 0.06 * ease(clamp01(lt / ctx.dur)), cy=1150)


# ======================================================================= cena 3: raio-X da barriga
def xr_bg(key="xr"):
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (1, XR1)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 60): ss.line([(k, 0), (k, H)], (70, 110, 190, 40), 2)
        for k in range(0, H, 60): ss.line([(0, k), (W, k)], (70, 110, 190, 40), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def belly(ss, cx, cy, s, t, wet=1.0, alpha=255):
    """tatuzinho visto de baixo (cabeça para cima), translúcido; plaquinhas da barriga embaixo."""
    P = P_(cx, cy, s)
    ink = (*INK, alpha)
    ss.poly(P(A.ell_pts(0, 0, 0.3, 0.52, 0, 40)), fill=(*BODY_L, int(alpha * 0.25)), ink=(200, 220, 255, alpha), w=5)
    for k in range(7):
        yy = -0.36 + k * 0.085
        for sg in (-1, 1):
            ph = math.sin(t * 9 - k * 0.6 + (sg > 0) * 3)
            pts = [(sg * 0.12, yy), (sg * (0.3 + 0.02 * ph), yy + 0.02), (sg * (0.38 + 0.03 * ph), yy + 0.06)]
            ss.line(P(pts), (200, 220, 255, alpha), max(3, s * 0.014))
    ss.poly(P(A.ell_pts(0, -0.52, 0.12, 0.07, 0, 20)), fill=(*BODY_L, int(alpha * 0.4)), ink=(200, 220, 255, alpha), w=4)
    for sg in (-1, 1):
        ss.line(P([(sg * 0.05, -0.57), (sg * 0.2, -0.75), (sg * 0.3, -0.82)]), (200, 220, 255, alpha), 6)
    # plaquinhas (pleópodes): 5 pares, batendo
    for k in range(5):
        yy = 0.2 + k * 0.07
        beat = 0.012 * math.sin(t * 6 - k * 0.8)
        for sg in (-1, 1):
            pl = A.ell_pts(sg * 0.1, yy + beat, 0.1 - k * 0.008, 0.04, sg * 8, 18)
            col = A.mixc((150, 160, 170), WATER, wet)
            ss.poly(P(pl), fill=(*col, int(alpha * 0.85)), ink=(230, 255, 240, alpha), w=4)
            if k < 2:  # "pulmõezinhos" brancos
                ss.poly(P(A.ell_pts(sg * 0.1, yy + beat, 0.04, 0.018, 0, 12)), fill=(255, 255, 255, int(alpha * 0.9)))
    ss.poly(P([(-0.06, 0.52), (-0.12, 0.62), (-0.03, 0.56)]), fill=(*BODY_L, alpha // 2))
    ss.poly(P([(0.06, 0.52), (0.12, 0.62), (0.03, 0.56)]), fill=(*BODY_L, alpha // 2))
    return P


def gills(ctx, lt):
    tm = ctx.wt("molhadas"); tb = ctx.wt("barriga")
    wet = ease(clamp01((lt - tm + 0.5) / 0.6))
    b = ease(clamp01((lt - tb + 0.2) / 0.5))
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    cx, cy, s = 540, 860, 1080
    P = belly(ss, cx, cy, s, lt, wet=0.35 + 0.65 * wet)
    # bolhas de ar entrando nas plaquinhas
    rng = np.random.default_rng(4)
    for k in range(16):
        sg = -1 if k % 2 else 1
        ph = (lt * 0.7 + rng.uniform(0, 1)) % 1
        x0, y0 = cx + sg * rng.uniform(380, 520), cy + rng.uniform(150, 450)
        x1, y1 = P([(sg * 0.1, 0.25 + rng.uniform(0, 0.15))])[0]
        ss.circle(lerp(x0, x1, ph), lerp(y0, y1, ph), 14 * (1 - ph * 0.5), ink=(255, 255, 255, int(220 * (1 - ph) * b)), w=4)
    # setinha para a barriga
    if b > 0:
        A.arrow(ss, 140, 1560, lerp(140, 380, b), lerp(1560, 1310, b), (255, 222, 40), w=30)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.08 * ease(clamp01(lt / ctx.dur)), cy=1100)


# ======================================================================= cena 4: sol seco
def dry_bg(key="drybg"):
    def mk():
        im = A.vgrad(W, H, [(0, SUN0), (0.5, SUN1), (0.56, DRY), (1, DRY_D)])
        im.alpha_composite(A.rgrad(420, [(0, (255, 255, 240, 255)), (0.35, (255, 250, 200, 200)), (1, (255, 240, 160, 0))]), (780 - 420, 300 - 420))
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(14)
        for k in range(22):
            x = rng.uniform(0, W); y = rng.uniform(1100, H)
            pts = [(x, y)]
            for j in range(4):
                x += rng.uniform(-90, 90); y += rng.uniform(20, 80)
                pts.append((x, y))
            ss.line(pts, (*DRY_D, 255), 6)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def dry(ctx, lt):
    ts = ctx.wt("sufoco"); tc = ctx.wt("secam")
    d = ease(clamp01((lt - tc + 0.3) / 1.2))
    sf = clamp01((lt - ts + 0.1) / 0.4)
    img = dry_bg().copy()
    ss = SS(W, H, s=2)
    # ondas de calor (vermelho = quente)
    for k in range(5):
        yy = 760 + k * 70 + 20 * math.sin(lt * 3 + k)
        pts = [(x, yy + 14 * math.sin(x / 70 + lt * 5 + k)) for x in np.linspace(60, 1020, 40)]
        ss.line(pts, (240, 80, 60, 110), 6)
    shake = 8 * sf * math.sin(lt * 60)
    tatu_side(ss, 500 + shake, 960, 600, t=lt * (1 - 0.7 * d), walk=1 - 0.8 * d)
    # selo com as plaquinhas ficando cinza
    bx, by = 800, 1460
    ss.circle(bx, by, 170, fill=(255, 255, 255, 235), ink=INK, w=8)
    for k in range(4):
        col = A.mixc(WATER, (170, 170, 160), d)
        ss.oval(bx, by - 75 + k * 50, 110 - k * 10, 24, 0, fill=col, ink=INK, w=4)
    if sf > 0:
        r = 70 * A.back(sf)
        ss.line([(bx - r, by - r), (bx + r, by + r)], (230, 50, 60), 22)
        ss.line([(bx - r, by + r), (bx + r, by - r)], (230, 50, 60), 22)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.03 + 0.03 * math.sin(lt * 0.9), cy=1100)


# ======================================================================= cena 5: Visão do Bicho (umidade)
def vision(ctx, lt):
    ta = ctx.wt("antenas"); tu = ctx.wt("úmido")
    a = ease(clamp01((lt - ta + 0.3) / 0.8)); u = ease(clamp01((lt - tu + 0.3) / 0.6))
    def mk():
        base = ground_bg().filter(ImageFilter.GaussianBlur(34))
        arr = np.asarray(base.convert("RGB"), np.float32)
        gr = arr.mean(axis=2, keepdims=True)
        arr = (arr * 0.2 + gr * 0.8) * 0.42
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    img = cached("vis_base", mk).copy()
    # névoa verde onde o ar é úmido (embaixo do vaso, à esquerda)
    for k, (fx, fy, fr) in enumerate([(260, 700, 380), (420, 900, 300), (180, 1000, 260)]):
        pul = 0.75 + 0.25 * math.sin(lt * 3 + k)
        fog = A.rgrad(int(fr * pul), [(0, (*WATER, int(170 * (0.25 + 0.75 * a)))), (1, (*WATER, 0))])
        img.alpha_composite(fog, (int(fx - fr * pul), int(fy - fr * pul)))
    ss = SS(W, H, s=2)
    # partículas de vapor
    rng = np.random.default_rng(2)
    for k in range(40):
        ph = (lt * 0.3 + rng.uniform(0, 1)) % 1
        x = rng.uniform(60, 600) + 30 * math.sin(lt + k); y = rng.uniform(520, 1100) - 120 * ph
        ss.circle(x, y, 6, fill=(200, 255, 220, int(200 * a * (1 - ph))))
    if u > 0:
        A.arrow(ss, 800, 820, lerp(800, 560, u), lerp(820, 900, u), (255, 222, 40), w=30)
        ss.text((780, 740), "AQUI É ÚMIDO", 58, "mont-Black", fill=(255, 236, 120, int(255 * u)), stroke=5, stroke_fill=INK)
    # antenas na borda de baixo (POV), tateando
    for sg in (-1, 1):
        sw = 0.08 * math.sin(lt * 4 + sg)
        pts = [(540 + sg * 150, H + 30), (540 + sg * (260 + 80 * sw * 10), 1500), (540 + sg * (330 + 160 * sw * 10) - 120 * a, 1150 - 60 * a)]
        pts = A.spline(pts, n=8, closed=False)
        ss.line(pts, INK, 40); ss.line(pts, BODY_D, 24)
        ss.circle(*pts[-1], 22, fill=(*WATER, int(255 * (0.3 + 0.7 * a))), ink=INK, w=5)
    ss.poly([(-20, H + 20), (-20, 1830), (300, 1790), (540, 1810), (780, 1790), (1100, 1830), (1100, H + 20)], fill=A.mixc(BODY_D, (0, 0, 0), 0.4), ink=INK, w=8)
    img.alpha_composite(ss.get())
    img = A.cam(img, zoom=1.03, rot=1.4 * math.sin(lt * 1.2))
    return A.vignette(img, 0.6)


# ======================================================================= cena 6: bebendo pelo bumbum
def drink(ctx, lt):
    tb = ctx.wt("boca"); tm = ctx.wt("bumbum")
    m = ease(clamp01((lt - tb + 0.2) / 0.5))
    k = ease(clamp01((lt - tm + 0.2) / 0.9))
    img = ground_bg().copy()
    img = A.cam(img, zoom=1.4, cy=GROUND)
    ss = SS(W, H, s=2)
    x, y, s = 540, GROUND + 140, 720
    P = tatu_side(ss, x, y, s, t=lt * 0.3, walk=0.15, rot=-6)
    # gota na boca (pequena) e gota grande no bumbum
    mx, my = P([(0.62, 0.02)])[0]
    ss.ellipse(mx + 10, my + 18, 26 * (1 - 0.5 * m), 22 * (1 - 0.5 * m), fill=(190, 245, 255, 230), ink=(255, 255, 255), w=3)
    rx, ry = P([(-0.6, 0.06)])[0]
    rr = 90 * (1 - 0.45 * k)
    ss.ellipse(rx - 30, ry + 40 - rr * 0.3, rr, rr * 0.75, fill=(190, 245, 255, 220), ink=(255, 255, 255), w=4)
    # água subindo em verde pela barriga
    if k > 0:
        path = [(-0.58, 0.03), (-0.45, 0.03), (-0.3, 0.025), (-0.1, 0.02), (0.1, 0.02)]
        n = max(2, int(len(path) * k + 0.5))
        ss.line(P(path[:n]), (*WATER, 230), 22)
        for j in range(6):
            ph = (lt * 1.2 + j / 6) % 1 * k
            px, py = P([(lerp(-0.58, 0.1, ph), 0.02)])[0]
            ss.circle(px, py, 12, fill=(220, 255, 235, 230))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.05 * ease(clamp01(lt / ctx.dur)), cx=500, cy=GROUND + 100)


# ======================================================================= cena 7: amônia vira gás
def gas(ctx, lt):
    tn = ctx.wt("amônia"); tg = ctx.wt("gás"); tx = ctx.wt("xixi")
    n = ease(clamp01((lt - tn + 0.2) / 0.6)); g = A.back(clamp01((lt - tg + 0.1) / 0.4))
    x = clamp01((lt - tx + 0.1) / 0.4)
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    cx, cy, s = 560, 1020, 860
    P = tatu_side(ss, cx, cy, s, t=lt, walk=0.4, xray=True)
    # intestino em contorno e "saída" na cauda
    ss.line(P(A.spline([(0.45, -0.05), (0.2, -0.1), (0.0, -0.07), (-0.2, -0.1), (-0.42, -0.05)], n=8, closed=False)), (120, 255, 200, 160), 16)
    # sem xixi: gota riscada
    if x > 0:
        bx, by = 220, 560
        ss.circle(bx, by, 110 * A.back(x), fill=(255, 255, 255, 235), ink=INK, w=6)
        ss.ellipse(bx, by + 6, 40, 54, fill=(255, 224, 90), ink=INK, w=5)
        r = 62 * x
        ss.line([(bx - r, by - r), (bx + r, by + r)], (230, 50, 60), 18)
    # bolhas de amônia (lilás) saindo da parte de trás e subindo
    rng = np.random.default_rng(11)
    for k in range(22):
        ph = (lt * 0.5 + rng.uniform(0, 1)) % 1
        sx, sy = P([(rng.uniform(-0.45, -0.15), -0.05)])[0]
        px = sx + 60 * math.sin(lt * 2 + k) * ph - 120 * ph; py = sy - 620 * ph
        ss.circle(px, py, (16 + 26 * ph) * (0.3 + 0.7 * n), fill=(*NH3, int(170 * (1 - ph) * n)), ink=(240, 220, 255, int(220 * (1 - ph) * n)), w=3)
    if g > 0:
        ss.rrect(600, 560, 940, 700, 30, fill=(*NH3, 240), ink=INK, w=7)
        ss.text((770, 630), "NH3", int(96 * g), "anton", fill=(255, 255, 255), stroke=5, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.05 * ease(clamp01(lt / ctx.dur)), cy=1000)


# ======================================================================= cena 8: vira bola
def ant_side(ss, x, y, s, t, flip=-1, alpha=255):
    P = P_(x, y, s, 0, flip)
    ink = (*INK, alpha); A_ = (70, 30, 34)
    for k, bx in enumerate((-0.05, 0.05, 0.15)):
        ph = math.sin(t * 16 + k * 2)
        ss.line(P([(bx, -0.05), (bx + 0.08, -0.15), (bx + 0.14 + 0.04 * ph, 0.08)]), ink, max(3, s * 0.03))
    ss.poly(P(A.ell_pts(-0.25, -0.12, 0.17, 0.12, -10, 20)), fill=(*A_, alpha), ink=ink, w=3)
    ss.poly(P(A.ell_pts(0.05, -0.1, 0.14, 0.06, 0, 16)), fill=(*A_, alpha), ink=ink, w=3)
    ss.poly(P(A.ell_pts(0.3, -0.16, 0.1, 0.09, 0, 16)), fill=(*A_, alpha), ink=ink, w=3)
    ss.line(P([(0.36, -0.22), (0.46, -0.38), (0.58, -0.32)]), ink, 4)
    ss.circle(*P([(0.34, -0.18)])[0], s * 0.02, fill=(255, 255, 255, alpha))


def ball(ctx, lt):
    tb = ctx.wt("bola"); ta = ctx.wt("armadura")
    c = easeio(clamp01((lt - ta + 0.1) / max(0.4, tb - ta + 0.2)))
    img = ground_bg().copy()
    ss = SS(W, H, s=2)
    # formiga chegando pela direita
    ax = lerp(1150, 820, ease(clamp01(lt / max(0.6, ta))))
    if c > 0.6:
        ax += 60 * ease((c - 0.6) / 0.4)
    ant_side(ss, ax, GROUND + 4, 300, lt)
    if c < 0.98:
        sc = lerp(1.0, 0.55, c)
        tatu_side(ss, 440, GROUND + 6 - 40 * c, 560 * sc, t=lt, walk=1 - c, rot=-60 * c, alpha=int(255 * (1 - c)))
    if c > 0.02:
        tatu_ball(ss, 440, GROUND - 130, 140 * lerp(0.6, 1.0, c), rot=lt * 40 * c, alpha=int(255 * c))
    if c > 0.6:
        ss.text((780, GROUND - 260), "?!", 90, "anton", fill=(255, 236, 120), stroke=6, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.42), zoom=1.08, cy=GROUND - 100)


# ======================================================================= cena 9: a bola abre → volta ao gancho
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.55) / (ctx.dur * 0.4)))
    base = hook_frame(tr)
    if k >= 1:
        return A.cam(base, zoom=1.05 + 0.015 * math.sin(tr * 1.1), rot=1.2 * math.sin(tr * 0.7), cy=GROUND - 120)
    img = ground_bg().copy()
    ss = SS(W, H, s=2)
    drops(ss, lt, seed=5, n=6, y1=GROUND + 10)
    tatu_ball(ss, 540, GROUND - 150, 170, rot=8 * math.sin(lt * 2))
    # anel verde: a umidade fica dentro
    ss.circle(540, GROUND - 150, 220 + 10 * math.sin(lt * 4), ink=(*WATER, 200), w=10)
    img.alpha_composite(ss.get())
    img = A.cam(A.vignette(img, 0.42), zoom=1.08, cy=GROUND - 100)
    z = A.cam(base, zoom=1.05 + 0.015 * math.sin(tr * 1.1), rot=1.2 * math.sin(tr * 0.7), cy=GROUND - 120)
    return Image.blend(img.convert("RGBA"), z.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_bug=False)
    img.alpha_composite(A.rgrad(560, [(0, (255, 244, 200, 110)), (1, (255, 244, 200, 0))]), (540 - 560, 1000 - 560))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 820)
    ww, hh = int(s * 1.5), int(s * 0.75)
    ss = SS(ww, hh, s=2)
    tatu_side(ss, ww * 0.44, hh * 0.78, s, t=0.15, walk=0.6)
    return ss.get()
