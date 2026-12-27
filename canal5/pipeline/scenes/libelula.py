"""Dia 35A — "E se você fosse uma libélula?" (formato CURTO; paleta: lago de manhã, céu turquesa-claro → amarelo-
manteiga, água verde-esmeralda, nenúfares rosa-choque sobre folhas verde-limão, juncos verde-garrafa; libélula
vermelho-escarlate com olhos vinho e asas de vidro com veias grafite; Visão do Bicho azul-noite com mosaico e mira
magenta; placar amarelo-manteiga; Carbonífero em verde-musgo e ocre).

Cenas: hook (de frente: a libélula vermelha pairando, olhos gigantes, asas borradas, um mosquito passando), pond (o lago
visto de cima: ela cruza a água atrás de um enxame), eyes (close do olho com o mosaico de lentes + o leque de visão de
quase 360°), vision (Visão do Bicho: o fundo gira e balança, mas o mosquito fica parado na mira; ele cresce até o
encontro), aim (de cima: a rota "atrás dele" riscada × a reta até onde ele VAI estar; os dois se encontram), wings
(as 4 asas batendo cada uma no seu tempo e a curva fechada), stat (95 de 100 mosquitos acendem; barras libélula 95% ×
leão 25%), fossil (floresta do Carbonífero, o grifo com régua de 70 cm), loop (visão do mosquito: a libélula de frente,
enorme → volta ao gancho).
Fatos: captura de até ~95% (NWF 2014; laboratório Combes, Harvard/UC Davis); até 30 mil omatídeos por olho; presa
mantida no mesmo ponto do olho e rota prevista (Olberg 2007; Mischiati et al. 2015, Nature); 4 asas com músculos
próprios; grifos (Meganeura) com asas de até ~70 cm há ~300 milhões de anos (NHM Londres).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (118, 212, 224); SKY1 = (252, 238, 172); WATER0 = (52, 168, 132); WATER1 = (14, 84, 78)
PAD = (132, 204, 78); PAD_D = (78, 146, 52); LILY = (255, 86, 160); LILY_L = (255, 186, 214); REED = (30, 92, 54)
TREE = (64, 140, 104)
RED = (228, 40, 38); RED_D = (150, 18, 30); RED_L = (255, 120, 96); EYE = (176, 22, 48); EYE_L = (246, 96, 110)
FACE = (250, 196, 88); WING = (226, 244, 255); VEIN = (40, 44, 56)
MOS = (70, 72, 84); MOS_L = (150, 152, 164)
NIGHT0 = (8, 14, 40); NIGHT1 = (24, 40, 92); MAG = (255, 50, 190); MAG_L = (255, 170, 230)
BUTTER = (252, 236, 172); BUTTER_D = (238, 206, 120)
MOSS0 = (36, 58, 34); MOSS1 = (120, 108, 58); OCHRE = (196, 150, 70); FERN = (22, 40, 24)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= a libélula de cima (cabeça para -y)
def _wing(base, length, width, ang, side, hind=False):
    """asa em unidades do corpo: eixo da base para fora (side = +1 direita, -1 esquerda), ang em graus (+ = para trás)"""
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    top, bot = [], []
    for u in np.linspace(0, 1, 16):
        wd = width * (math.sin(math.pi * min(1.0, u * 1.05 + 0.02)) ** 0.55 + (0.45 if hind and u < 0.35 else 0) * (1 - u / 0.35))
        px = u * length
        for lst, off in ((top, -wd * 0.45), (bot, wd * 0.55)):
            lx, ly = px, off
            rx = lx * ca - ly * sa; ry = lx * sa + ly * ca
            lst.append((base[0] + side * rx, base[1] + ry))
    tip = (base[0] + side * length * 0.86 * ca, base[1] + length * 0.86 * sa)
    return top + bot[::-1], top, bot, tip


def dragonfly_top(ss, x, y, s, t=0.0, rot=0.0, col=RED, alpha=255, flap=1.0, wing_a=None, glow_w=None, wing_col=WING):
    """origem = centro do tórax; s = comprimento do corpo em px. wing_a = 4 ângulos fixos (graus) ou None (batendo).
    glow_w = lista de 4 intensidades 0..1 para acender cada asa."""
    P = lambda q: A.xf(q, x, y, s, rot)
    ink = (*INK, alpha); iw = max(2, s * 0.007)
    ph = [0.0, 1.9, 3.1, 5.0]
    bases = [(0.045, -0.04), (-0.045, -0.04), (0.045, 0.045), (-0.045, 0.045)]
    lens = [0.52, 0.52, 0.5, 0.5]
    for k in range(4):
        side = 1 if k % 2 == 0 else -1
        hind = k >= 2
        if wing_a is not None:
            angs = [(wing_a[k], 1.0)]
        else:
            w0 = 2 * math.pi * 3.2 * t + ph[k]
            angs = [(-8 + 22 * math.sin(w0 - d) * flap + (10 if hind else 0), a) for d, a in ((0.0, 1.0), (0.7, 0.45), (1.4, 0.25))]
        for ang, aa in angs[::-1]:
            L = lens[k] * (0.82 + 0.18 * math.cos(ang / 8.0))
            poly, top, bot, tip = _wing(bases[k], L, 0.075 if not hind else 0.085, ang, side, hind)
            g = glow_w[k] if glow_w else 0
            fc = A.mixc(wing_col, (255, 236, 80), g)
            ss.poly(P(poly), fill=(*fc, int(alpha * (0.32 + 0.4 * g) * aa)), ink=(*VEIN, int(alpha * 0.75 * aa)), w=max(1, iw * 0.55))
            if aa >= 1.0:
                mid = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(top, bot)]
                ss.line(P(mid[1:]), (*VEIN, int(alpha * 0.45)), max(1, iw * 0.35))
                for j in range(3, 15, 2):
                    ss.line(P([top[j], bot[j]]), (*VEIN, int(alpha * 0.25)), max(1, iw * 0.25))
                ss.poly(P([top[12], top[14], bot[14], bot[12]]), fill=(*RED_D, int(alpha * 0.9)))
    # abdômen em gomos
    for k in range(10):
        y0 = 0.1 + k * 0.058
        wd = 0.036 - 0.0012 * k
        ss.rrect(*_bb(P, -wd, y0, wd, y0 + 0.062), max(1, s * 0.012), fill=(*(A.mixc(col, RED_D, 0.25 if k % 2 else 0)), alpha),
                 ink=ink, w=iw * 0.7)
    ss.poly(P([(-0.02, 0.68), (-0.035, 0.74), (-0.01, 0.7)]), fill=(*RED_D, alpha))
    ss.poly(P([(0.02, 0.68), (0.035, 0.74), (0.01, 0.7)]), fill=(*RED_D, alpha))
    # tórax
    ss.poly(P(A.ell_pts(0, 0.0, 0.07, 0.11, 0, 30)), fill=(*col, alpha), ink=ink, w=iw)
    ss.line(P([(0, -0.08), (0, 0.08)]), (*RED_D, alpha), max(1, iw * 0.8))
    # cabeça: 2 olhos enormes encostados
    for sg in (-1, 1):
        ss.poly(P(A.ell_pts(sg * 0.05, -0.15, 0.065, 0.06, 0, 30)), fill=(*EYE, alpha), ink=ink, w=iw)
        ss.poly(P(A.ell_pts(sg * 0.06, -0.165, 0.022, 0.016, 0, 16)), fill=(*EYE_L, alpha))
    return P


def _bb(P, x0, y0, x1, y1):
    pts = P([(x0, y0), (x1, y1), (x0, y1), (x1, y0)])
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


# ======================================================================= a libélula de frente (olhos para a câmera)
def dragonfly_front(ss, x, y, s, t=0.0, alpha=255, eye_look=(0.0, 0.0), blink=0.0):
    """origem = entre os olhos; s = largura dos dois olhos juntos (px). As asas saem para os lados (até ±1,05 s)."""
    P = lambda q: A.xf(q, x, y, s)
    ink = (*INK, alpha); iw = max(2, s * 0.008)
    # asas (atrás), batendo para cima e para baixo: borrão de 3 posições
    for k, (by, ln, wd, ph) in enumerate([(0.36, 1.0, 0.085, 0.0), (0.44, 0.95, 0.1, 1.8)]):
        for d, aa in ((1.2, 0.22), (0.6, 0.4), (0.0, 1.0)):
            fl = 0.22 * math.sin(2 * math.pi * 3.2 * t + ph - d)
            for sg in (-1, 1):
                base = (sg * 0.12, by)
                tipy = by - 0.05 + fl
                pts = []
                for u in np.linspace(0, 1, 14):
                    px = base[0] + sg * u * ln
                    py = lerp(by, tipy, u)
                    pts.append((px, py - wd * math.sin(math.pi * min(1, u * 1.04)) ** 0.6 * 0.5))
                bot = []
                for u in np.linspace(1, 0, 14):
                    px = base[0] + sg * u * ln
                    py = lerp(by, tipy, u)
                    bot.append((px, py + wd * math.sin(math.pi * min(1, u * 1.04)) ** 0.6 * 0.5))
                ss.poly(P(pts + bot), fill=(*WING, int(alpha * 0.3 * aa)), ink=(*VEIN, int(alpha * 0.7 * aa)), w=max(1, iw * 0.5))
                if aa >= 1:
                    ss.poly(P([pts[11], pts[13], bot[0], bot[2]]), fill=(*RED_D, int(alpha * 0.9)))
                    ss.line(P([((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(pts, bot[::-1])][1:]),
                            (*VEIN, int(alpha * 0.4)), max(1, iw * 0.35))
    # abdômen indo para trás (encurtado)
    ss.poly(P([(-0.07, 0.62), (0.07, 0.62), (0.035, 0.98), (-0.035, 0.98)]), fill=(*RED_D, alpha), ink=ink, w=iw * 0.7)
    for k in range(4):
        yy = 0.68 + k * 0.08
        ss.line(P([(-0.06 + 0.008 * k, yy), (0.06 - 0.008 * k, yy)]), (*INK, int(alpha * 0.6)), max(1, iw * 0.5))
    # tórax
    ss.poly(P(A.ell_pts(0, 0.5, 0.2, 0.2, 0, 32)), fill=(*RED, alpha), ink=ink, w=iw)
    ss.poly(P(A.ell_pts(-0.06, 0.44, 0.07, 0.05, -20, 16)), fill=(*RED_L, int(alpha * 0.7)))
    # pernas dobradas na frente (cesta de caça)
    for sg in (-1, 1):
        for k in range(3):
            a0 = (sg * (0.08 + 0.03 * k), 0.56 + 0.04 * k)
            a1 = (sg * (0.26 + 0.05 * k), 0.68 + 0.06 * k)
            a2 = (sg * (0.12 + 0.03 * k), 0.84 + 0.05 * k)
            ss.line(P([a0, a1, a2]), ink, max(2, iw * 0.8))
            for j in range(3):
                m = (lerp(a1[0], a2[0], 0.25 + 0.25 * j), lerp(a1[1], a2[1], 0.25 + 0.25 * j))
                ss.line(P([m, (m[0] - sg * 0.03, m[1] - 0.015)]), ink, max(1, iw * 0.4))
    # rosto
    ss.poly(P(A.ell_pts(0, 0.22, 0.17, 0.1, 0, 28)), fill=(*FACE, alpha), ink=ink, w=iw)
    ss.poly(P([(-0.1, 0.28), (-0.02, 0.33), (0.0, 0.3), (0.02, 0.33), (0.1, 0.28), (0.06, 0.38), (-0.06, 0.38)]),
            fill=(*A.mixc(FACE, RED_D, 0.5), alpha), ink=ink, w=iw * 0.7)
    # olhos gigantes
    lx, ly = eye_look
    for sg in (-1, 1):
        ex, ey = sg * 0.255, -0.02
        ss.poly(P(A.ell_pts(ex, ey, 0.28, 0.27 * (1 - 0.85 * blink), 0, 48)), fill=(*EYE, alpha), ink=ink, w=iw * 1.2)
        ss.poly(P(A.ell_pts(ex + 0.03 * sg, ey + 0.05, 0.22, 0.19 * (1 - 0.85 * blink), 0, 40)), fill=(*A.mixc(EYE, RED_L, 0.35), alpha))
        # pseudopupila (o pontinho escuro que "olha" para você)
        ss.poly(P(A.ell_pts(ex + lx * 0.08 - sg * 0.04, ey + ly * 0.08 + 0.02, 0.085, 0.085 * (1 - 0.85 * blink), 0, 24)),
                fill=(*(40, 6, 16), alpha))
        ss.poly(P(A.ell_pts(ex - sg * 0.08, ey - 0.12, 0.07, 0.045, -25 * sg, 20)), fill=(255, 255, 255, int(alpha * 0.85)))
        ss.poly(P(A.ell_pts(ex + sg * 0.1, ey + 0.13, 0.03, 0.02, 0, 12)), fill=(255, 255, 255, int(alpha * 0.5)))


# ======================================================================= o mosquito
def mosquito(ss, x, y, s, t=0.0, rot=0.0, alpha=255, col=MOS):
    """origem = tórax; s = comprimento (px); de perfil olhando para +x"""
    P = lambda q: A.xf(q, x, y, s, rot)
    ink = (*INK, alpha); iw = max(1.5, s * 0.03)
    for d, aa in ((0.0, 1.0), (1.2, 0.4)):
        fl = 0.35 * math.sin(2 * math.pi * 9 * t - d)
        ss.poly(P([(0.0, -0.05), (-0.35, -0.3 - fl), (-0.55, -0.25 - fl), (-0.1, -0.02)]),
                fill=(*(230, 236, 250), int(alpha * 0.4 * aa)), ink=(*VEIN, int(alpha * 0.5 * aa)), w=max(1, iw * 0.4))
    for k in range(3):
        bx = -0.05 + 0.08 * k
        ss.line(P([(bx, 0.06), (bx - 0.2 + 0.15 * k, 0.4), (bx - 0.3 + 0.25 * k, 0.75)]), (*INK, int(alpha * 0.8)), max(1, iw * 0.35))
    ss.poly(P(A.ell_pts(-0.32, 0.06, 0.3, 0.07, 12, 18)), fill=(*col, alpha), ink=ink, w=iw * 0.5)
    ss.poly(P(A.ell_pts(0.02, 0.0, 0.11, 0.09, 0, 16)), fill=(*A.mixc(col, MOS_L, 0.4), alpha), ink=ink, w=iw * 0.5)
    ss.circle(*P([(0.16, 0.0)])[0], max(2, s * 0.06), fill=(*INK, alpha))
    ss.line(P([(0.2, 0.02), (0.48, 0.12)]), ink, max(1, iw * 0.4))


# ======================================================================= o lago
def pond_bg(key="pond"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.42, SKY1), (0.5, SKY1), (0.52, WATER0), (1, WATER1)])
        ss = SS(W, H, s=2)
        # mata no fundo
        rng = np.random.default_rng(35)
        for k in range(18):
            cx = -40 + k * 66 + rng.uniform(-20, 20)
            r = rng.uniform(70, 130)
            ss.circle(cx, 940 - r * 0.4, r, fill=(*A.mixc(TREE, SKY0, rng.uniform(0, 0.35)), 255))
        ss.rect(0, 930, W, 1000, fill=(*TREE, 255))
        # reflexos
        for k in range(26):
            yy = 1020 + k * 34 + rng.uniform(-8, 8)
            x0 = rng.uniform(-100, W)
            ss.rrect(x0, yy, x0 + rng.uniform(120, 360), yy + 8, 4, fill=(255, 255, 255, int(rng.uniform(30, 80))))
        # nenúfares
        for (px, py, r) in [(180, 1260, 120), (820, 1180, 90), (640, 1560, 150), (90, 1720, 130), (980, 1700, 110), (420, 1120, 70)]:
            ss.oval(px, py, r, r * 0.42, 0, fill=PAD, ink=INK, w=4)
            ss.poly([(px, py), (px + r, py - 10), (px + r, py + 12)], fill=(*A.mixc(WATER0, WATER1, 0.4), 255))
            ss.line([(px, py), (px - r * 0.7, py - r * 0.12)], PAD_D, 4)
        for (fx, fy, r) in [(210, 1230, 50), (670, 1520, 60), (1000, 1670, 44)]:
            for k in range(7):
                a = math.radians(-180 + k * 30)
                ss.oval(fx + r * 0.55 * math.cos(a), fy - r * 0.35 + r * 0.4 * math.sin(a) * 0.5, r * 0.28, r * 0.6,
                        90 + math.degrees(a), fill=LILY, ink=INK, w=3)
            ss.circle(fx, fy - r * 0.4, r * 0.22, fill=(255, 220, 80), ink=INK, w=3)
        # juncos nas bordas
        for k in range(14):
            bx = (k * 37) if k < 7 else W - (k - 7) * 37
            hh = 700 + 160 * math.sin(k * 1.7)
            ss.poly([(bx - 12, H + 20), (bx + 12, H + 20), (bx + 30 * math.sin(k), H - hh), (bx + 30 * math.sin(k) - 4, H - hh)],
                    fill=(*A.mixc(REED, (14, 50, 30), (k % 3) / 3), 255), ink=INK, w=3)
            if k % 3 == 0:
                ss.rrect(bx + 30 * math.sin(k) - 16, H - hh + 40, bx + 30 * math.sin(k) + 16, H - hh + 190, 16, fill=(122, 76, 40), ink=INK, w=3)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def motes(ss, t, n=30, seed=4, col=(255, 252, 230), a=120, x0=0, x1=W, y0=0, y1=H):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = (rng.uniform(x0, x1) + 20 * t + 25 * math.sin(t * 0.9 + k)) % W
        y = (rng.uniform(y0, y1) + 18 * math.sin(t * 0.7 + k * 1.3))
        ss.circle(x, y, rng.uniform(2, 6), fill=(*col, int(a * rng.uniform(0.4, 1))))


# ======================================================================= cena 1: gancho
def hook_frame(t, with_fly=True):
    img = cached("pond_blur", lambda: pond_bg().filter(ImageFilter.GaussianBlur(7))).copy()
    ss = SS(W, H, s=2)
    motes(ss, t)
    if with_fly:
        mx = 840 - 120 * t; my = 470 + 30 * math.sin(t * 6)
        mosquito(ss, mx, my, 120, t=t, rot=-8)
        bx = 540 + 14 * math.sin(t * 1.7); by = 760 + 22 * math.sin(t * 2.3)
        dragonfly_front(ss, bx, by, 560, t=t, eye_look=(0.5 + 0.4 * math.sin(t), -0.6))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.38)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.04 + 0.03 * math.sin(lt * 0.8), dy=6 * math.sin(lt * 1.3))


# ======================================================================= cena 2: o lago visto de cima
def lake_top(key="laketop"):
    def mk():
        im = A.vgrad(W, H, [(0, WATER0), (1, WATER1)])
        ss = SS(W, H, s=2)
        rng = np.random.default_rng(7)
        for k in range(40):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            ss.oval(x, y, rng.uniform(40, 120), rng.uniform(6, 14), 0, fill=(255, 255, 255, int(rng.uniform(20, 50))))
        for (px, py, r) in [(160, 300, 150), (900, 520, 120), (300, 1500, 180), (880, 1650, 140), (620, 1050, 90)]:
            ss.circle(px, py, r, fill=PAD, ink=INK, w=5)
            ss.poly([(px, py), (px + r * 1.05, py - 14), (px + r * 1.05, py + 14)], fill=WATER0)
            for j in range(6):
                a = math.radians(30 + j * 55)
                ss.line([(px, py), (px + r * 0.8 * math.cos(a), py + r * 0.8 * math.sin(a))], PAD_D, 4)
        for (fx, fy, r) in [(300, 1500, 70), (160, 300, 54)]:
            for j in range(8):
                a = math.radians(j * 45)
                ss.oval(fx + r * 0.6 * math.cos(a), fy + r * 0.6 * math.sin(a), r * 0.5, r * 0.25, math.degrees(a), fill=LILY, ink=INK, w=3)
            ss.circle(fx, fy, r * 0.3, fill=(255, 220, 80), ink=INK, w=3)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def pond(ctx, lt):
    u = clamp01(lt / max(1.0, ctx.dur))
    img = lake_top()
    ss = SS(W, H, s=2)
    # sombra e libélula atravessando em curva
    px = lerp(160, 860, ease(u)); py = lerp(1560, 760, ease(u)) + 60 * math.sin(u * 3.0)
    ang = math.degrees(math.atan2(-700, 700)) + 90 + 15 * math.cos(u * 3)
    sh = SS(W, H, s=1)
    dragonfly_top(sh, px + 40, py + 70, 520, t=lt, rot=ang, col=(0, 0, 0), alpha=255, wing_col=(0, 0, 0))
    sa = np.array(sh.get()); sa[..., 3] = (sa[..., 3] * 0.18).astype(np.uint8)
    img.alpha_composite(Image.fromarray(sa).filter(ImageFilter.GaussianBlur(8)))
    # enxame
    rng = np.random.default_rng(12)
    for k in range(9):
        mx = 820 + 160 * math.sin(lt * 1.3 + k * 0.7) + rng.uniform(-60, 60)
        my = 420 + 120 * math.cos(lt * 1.1 + k) + rng.uniform(-60, 60)
        mosquito(ss, mx, my, 70, t=lt + k, rot=rng.uniform(-30, 30))
    dragonfly_top(ss, px, py, 520, t=lt, rot=ang)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.05 * u, cx=lerp(400, 700, u), cy=lerp(1300, 900, u))


# ======================================================================= cena 3: o olho e o leque de visão
def eyes(ctx, lt):
    t3 = ctx.wt("30"); tv = ctx.wt("volta")
    g = ease(clamp01((lt - t3 + 0.3) / 0.6)); f = ease(clamp01((lt - tv + 0.9) / 0.9))
    img = A.vgrad(W, H, [(0, (40, 22, 40)), (1, (14, 8, 20))])
    ss = SS(W, H, s=2)
    # olho enorme com a grade de lentes
    cx, cy, R = 540, 640, 470
    ss.circle(cx, cy, R, fill=EYE, ink=INK, w=10)
    hexr = 26
    n = 0
    for j in range(-20, 21):
        for i in range(-20, 21):
            hx = cx + i * hexr * 1.75 + (j % 2) * hexr * 0.875; hy = cy + j * hexr * 1.5
            d = math.hypot(hx - cx, hy - cy)
            if d > R - 18: continue
            lit = clamp01(g * 30 - n * 0.03)
            sh = 1 - 0.45 * (d / R) ** 2
            col = A.mixc(A.mixc(EYE, (20, 4, 10), 1 - sh), EYE_L, 0.5 * lit * sh)
            pts = [(hx + hexr * 0.92 * math.cos(math.radians(30 + 60 * k)), hy + hexr * 0.92 * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
            ss.poly(pts, fill=col, ink=(30, 4, 12), w=2)
            n += 1
    ss.oval(cx - 160, cy - 200, 130, 70, -30, fill=(255, 255, 255, 140))
    # leque de visão de cima
    fx, fy = 540, 1430
    span = lerp(60, 340, f)
    a0 = -90 - span / 2
    pts = [(fx, fy)] + [(fx + 340 * math.cos(math.radians(a0 + span * v)), fy + 340 * math.sin(math.radians(a0 + span * v))) for v in np.linspace(0, 1, 50)]
    ss.poly(pts, fill=(255, 236, 90, 70), ink=(255, 236, 90, 200), w=5)
    if f > 0.6:
        ss.text((fx, fy + 250), "PONTO CEGO", 40, "mont-Black", fill=(255, 255, 255, int(255 * (f - 0.6) / 0.4)))
    img.alpha_composite(ss.get())
    s2 = SS(W, H, s=2)
    dragonfly_top(s2, fx, fy + 30, 300, t=lt, rot=0)
    img.alpha_composite(s2.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.04 * g, cy=800)


# ======================================================================= cena 4: Visão do Bicho (a mira)
def vision_world(key="vworld"):
    def mk():
        w2 = int(W * 1.8); h2 = int(H * 1.6)
        im = A.vgrad(w2, h2, [(0, SKY0), (0.55, SKY1), (0.6, TREE), (1, WATER1)])
        ss = SS(w2, h2, s=1)
        rng = np.random.default_rng(9)
        for k in range(40):
            x = rng.uniform(0, w2); hh = rng.uniform(500, 1200)
            ss.poly([(x - 10, h2), (x + 10, h2), (x + rng.uniform(-60, 60), h2 - hh)], fill=(*REED, 255))
        for k in range(12):
            ss.circle(rng.uniform(0, w2), rng.uniform(100, h2 * 0.45), rng.uniform(60, 160), fill=(255, 255, 255, 150))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def vision(ctx, lt):
    tp = ctx.wt("ponto"); te = ctx.wt("encontrar")
    lock = ease(clamp01((lt - tp + 0.2) / 0.5))
    near = ease(clamp01((lt - te + 1.4) / 1.6))
    wd = vision_world()
    # o mundo gira e balança (é a libélula manobrando)
    a = 14 * math.sin(lt * 1.1) + 8 * math.sin(lt * 2.7)
    ox = 260 * math.sin(lt * 0.8); oy = 180 * math.sin(lt * 1.3)
    big = wd.rotate(a, resample=Image.BILINEAR)
    x0 = int(big.width / 2 - W / 2 + ox); y0 = int(big.height / 2 - H / 2 + oy)
    img = big.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
    ss = SS(W, H, s=2)
    mx, my = 540, 900
    if lock < 1:
        mx = lerp(540 + 300 * math.sin(lt * 2.1), 540, lock); my = lerp(900 + 200 * math.cos(lt * 1.7), 900, lock)
    mosquito(ss, mx, my, 120 + 520 * near, t=lt, rot=-6)
    img.alpha_composite(ss.get())
    img = A.compound_eye(img, cell=26, amount=0.85, tint=(0.75, 0.85, 1.15))
    img.alpha_composite(Image.new("RGBA", (W, H), (*NIGHT0, 70)))
    # mira magenta (fixa no olho)
    s2 = SS(W, H, s=2)
    pul = 0.5 + 0.5 * math.sin(lt * 8)
    for r, al in ((150, 255), (230, 160), (330, 90)):
        s2.circle(540, 900, r * (1 + 0.04 * pul * lock), ink=(*MAG, int(al * (0.35 + 0.65 * lock))), w=8)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        s2.line([(540 + dx * 170, 900 + dy * 170), (540 + dx * 400, 900 + dy * 400)], (*MAG, int(220 * (0.35 + 0.65 * lock))), 8)
    if lock > 0.5:
        s2.text((540, 1330), "TRAVADO", 64, "mont-Black", fill=(*MAG_L, int(255 * (lock - 0.5) * 2)), stroke=5, stroke_fill=INK)
    # olhos na borda de cima (POV)
    for sg in (-1, 1):
        s2.circle(540 + sg * 330, -120, 330, fill=(*EYE, 230), ink=INK, w=8)
        s2.oval(540 + sg * 330 - 100, 60, 80, 30, 0, fill=(255, 255, 255, 90))
    img.alpha_composite(s2.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.0 + 0.04 * lock)


# ======================================================================= cena 5: voa até onde ele VAI estar
def aim(ctx, lt):
    tv = ctx.wt("vai"); tn = ctx.wt("não")
    x1 = ease(clamp01((lt - tn + 0.2) / 0.6)); g = ease(clamp01((lt - tv + 0.3) / 0.6))
    u = clamp01((lt - tv + 0.1) / max(0.8, ctx.dur - (tv - 0.1) - 0.3))
    img = lake_top()
    img.alpha_composite(Image.new("RGBA", (W, H), (10, 40, 40, 120)))
    ss = SS(W, H, s=2)
    m0 = (140, 560); m1 = (960, 700)
    d0 = (540, 1500)
    meet = (lerp(m0[0], m1[0], 0.72), lerp(m0[1], m1[1], 0.72))
    # trilha do mosquito
    for k in range(24):
        v = k / 23
        ss.circle(lerp(m0[0], m1[0], v), lerp(m0[1], m1[1], v), 6, fill=(255, 255, 255, 120))
    # rota "atrás dele" (riscada)
    if x1 > 0:
        cur = []
        for v in np.linspace(0, 1, 30):
            cur.append((lerp(d0[0], m0[0] + 120, v) + 220 * math.sin(math.pi * v), lerp(d0[1], m0[1] + 60, v)))
        ss.line(cur, (255, 255, 255, int(150 * x1)), 8)
        cx, cy = cur[15]
        ss.line([(cx - 70, cy - 70), (cx + 70, cy + 70)], (255, 70, 70, int(255 * x1)), 18)
        ss.line([(cx - 70, cy + 70), (cx + 70, cy - 70)], (255, 70, 70, int(255 * x1)), 18)
    # reta até o futuro + fantasma do mosquito
    if g > 0:
        A.arrow(ss, d0[0], d0[1] - 140, lerp(d0[0], meet[0], g), lerp(d0[1] - 140, meet[1] + 40, g), (255, 236, 80), w=26)
        ss.circle(meet[0], meet[1], 90, ink=(255, 236, 80, int(255 * g)), w=8)
        mosquito(ss, meet[0], meet[1], 110, t=lt, alpha=int(110 * g), col=(255, 255, 255))
    mp = (lerp(m0[0], meet[0], ease(u)), lerp(m0[1], meet[1], ease(u)))
    mosquito(ss, *mp, 110, t=lt, rot=8)
    dp = (lerp(d0[0], meet[0], ease(u)), lerp(d0[1], meet[1] + 120, ease(u)))
    ang = math.degrees(math.atan2(meet[0] - d0[0], -(meet[1] - d0[1])))
    dragonfly_top(ss, dp[0], dp[1], 380, t=lt, rot=ang)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.03 * g)


# ======================================================================= cena 6: 4 asas separadas
def wings(ctx, lt):
    tq = ctx.wt("quatro"); tr = ctx.wt("viro")
    turn = ease(clamp01((lt - tr + 0.2) / 0.7))
    img = A.vgrad(W, H, [(0, (196, 236, 240)), (1, (238, 250, 226))])
    ss = SS(W, H, s=2)
    for k in range(0, W, 90): ss.line([(k, 0), (k, H)], (120, 180, 190, 50), 2)
    for k in range(0, H, 90): ss.line([(0, k), (W, k)], (120, 180, 190, 50), 2)
    ph = [0.0, 2.2, 1.1, 3.6]
    sp = 1.6
    wa = [-10 + 28 * math.sin(lt * sp * 2 * math.pi * 0.55 + ph[k]) + (12 if k >= 2 else 0) for k in range(4)]
    if turn > 0:
        wa = [lerp(a_, a_ + (30 if k % 2 == 0 else -30), turn) for k, a_ in enumerate(wa)]
    gw = []
    for k in range(4):
        on = clamp01((lt - tq - 0.25 * k + 0.2) / 0.3) * (1 - clamp01((lt - tq - 0.25 * k - 0.5) / 0.4))
        gw.append(max(on, 0.25 * (0.5 + 0.5 * math.sin(lt * 6 + ph[k]))))
    rot = lerp(0, -55, turn)
    dragonfly_top(ss, 540, 1000, 1000, t=lt, rot=rot, wing_a=wa, glow_w=gw)
    if turn > 0:
        pts = [(540 + 520 * math.cos(math.radians(a_)), 1000 + 520 * math.sin(math.radians(a_))) for a_ in np.linspace(-80, -80 - 70 * turn, 20)]
        ss.line(pts, (255, 70, 120, int(220 * turn)), 14)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.0 + 0.04 * ease(clamp01(lt / ctx.dur)), dx=8 * math.sin(lt * 20) * turn * (1 - turn) * 4)


# ======================================================================= cena 7: 95 de cada 100
def lion_head(ss, x, y, s):
    for k in range(16):
        a = 2 * math.pi * k / 16
        ss.circle(x + s * 0.62 * math.cos(a), y + s * 0.62 * math.sin(a), s * 0.32, fill=(176, 96, 40), ink=INK, w=4)
    ss.circle(x, y, s * 0.62, fill=(176, 96, 40))
    ss.circle(x - s * 0.36, y - s * 0.4, s * 0.14, fill=(230, 170, 90), ink=INK, w=4)
    ss.circle(x + s * 0.36, y - s * 0.4, s * 0.14, fill=(230, 170, 90), ink=INK, w=4)
    ss.circle(x, y, s * 0.48, fill=(232, 176, 96), ink=INK, w=5)
    ss.circle(x - s * 0.17, y - s * 0.1, s * 0.06, fill=INK); ss.circle(x + s * 0.17, y - s * 0.1, s * 0.06, fill=INK)
    ss.poly([(x - s * 0.1, y + s * 0.08), (x + s * 0.1, y + s * 0.08), (x, y + s * 0.18)], fill=(90, 40, 30))
    ss.line([(x, y + s * 0.18), (x - s * 0.1, y + s * 0.28)], INK, 4); ss.line([(x, y + s * 0.18), (x + s * 0.1, y + s * 0.28)], INK, 4)


def stat(ctx, lt):
    t9 = ctx.wt("95"); tl = ctx.wt("leão"); t25 = ctx.wt("25")
    g = clamp01((lt - t9 + 0.2) / 1.0); l = ease(clamp01((lt - tl + 0.2) / 0.5)); q = ease(clamp01((lt - t25 + 0.2) / 0.6))
    img = A.vgrad(W, H, [(0, BUTTER), (1, BUTTER_D)])
    ss = SS(W, H, s=2)
    gx, gy, st = 160, 300, 84
    for k in range(100):
        r, c = divmod(k, 10)
        x = gx + c * st; y = gy + r * st
        hit = k < 95 and g * 100 > k
        if hit:
            ss.circle(x, y, 32, fill=RED, ink=INK, w=4)
            ss.line([(x - 14, y), (x - 3, y + 12), (x + 16, y - 12)], (255, 255, 255), 7)
        else:
            ss.circle(x, y, 32, fill=(255, 255, 255, 160), ink=(*INK, 120), w=3)
            if k >= 95 and g > 0.95:
                ss.line([(x - 12, y - 12), (x + 12, y + 12)], (*INK, 200), 6); ss.line([(x - 12, y + 12), (x + 12, y - 12)], (*INK, 200), 6)
    # barras
    by = 1290
    ss.rrect(330, by, 330 + 620 * ease(g), by + 110, 30, fill=RED, ink=INK, w=6)
    ss.text((200, by + 55), "EU", 70, "anton", fill=INK)
    if g > 0.3: ss.text((330 + 620 * ease(g) - 90, by + 55), f"{int(95 * ease(g))}%", 70, "anton", fill=(255, 255, 255), stroke=4)
    if l > 0:
        lion_head(ss, 200, by + 260, 110 * l)
        ss.rrect(330, by + 205, 330 + 620 * 0.26 * q + 2, by + 315, 30, fill=OCHRE, ink=INK, w=6)
        if q > 0.3:
            ss.text((330 + 620 * 0.26 * q + 100, by + 260), "25%", 70, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.02 + 0.03 * ease(g), cy=900)


# ======================================================================= cena 8: o grifo de 300 milhões de anos
def carbon_bg(key="carbon"):
    def mk():
        im = A.vgrad(W, H, [(0, (226, 196, 120)), (0.45, MOSS1), (1, MOSS0)])
        ss = SS(W, H, s=2)
        rng = np.random.default_rng(300)
        for k in range(9):
            x = rng.uniform(-40, W + 40); hh = rng.uniform(900, 1500); wd = rng.uniform(40, 80)
            c = A.mixc(FERN, MOSS1, rng.uniform(0, 0.5))
            ss.rect(x - wd / 2, H - hh, x + wd / 2, H, fill=(*c, 255))
            for j in range(int(hh / 70)):
                ss.line([(x - wd / 2, H - hh + j * 70), (x + wd / 2, H - hh + j * 70)], (*INK, 80), 3)
            for j in range(8):
                a = math.radians(-160 + j * 20)
                ss.line(A.spline([(x, H - hh), (x + 160 * math.cos(a), H - hh + 160 * math.sin(a) - 40),
                                  (x + 300 * math.cos(a), H - hh + 300 * math.sin(a) + 60)], n=6, closed=False), (*c, 255), 16)
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(2)))
        return A.vignette(im, 0.5)
    return cached(key, mk).copy()


def fossil(ctx, lt):
    t3 = ctx.wt("300"); t7 = ctx.wt("70")
    g = ease(clamp01((lt - t3 + 0.4) / 0.8)); r = ease(clamp01((lt - t7 + 0.3) / 0.6))
    img = carbon_bg()
    ss = SS(W, H, s=2)
    ga = int(255 * g * (1 - r))
    ss.text((540, 500), "300 MILHÕES", 110, "anton", fill=(255, 246, 220, ga), stroke=6, stroke_fill=(*INK, ga))
    ss.text((540, 610), "DE ANOS ATRÁS", 56, "mont-Black", fill=(255, 246, 220, ga), stroke=4, stroke_fill=(*INK, ga))
    bx = 540 + 20 * math.sin(lt * 1.1); by = lerp(2100, 960, ease(clamp01(lt / (ctx.dur * 0.6)))) + 20 * math.sin(lt * 1.4)
    dragonfly_top(ss, bx, by, 900, t=lt * 0.5, rot=0, col=(120, 80, 40), wing_col=(240, 226, 190))
    # libélula de hoje, pequena, para comparar
    dragonfly_top(ss, 860, 1580, 150, t=lt, rot=80)
    if r > 0:
        y = by - 150
        ss.line([(bx - 470 * r, y), (bx + 470 * r, y)], (255, 246, 220), 10)
        for sg in (-1, 1):
            ss.line([(bx + sg * 470 * r, y - 30), (bx + sg * 470 * r, y + 30)], (255, 246, 220), 10)
        ss.text((bx, y - 70), "70 cm", 80, "anton", fill=(255, 236, 80), stroke=5, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * ease(clamp01(lt / ctx.dur)), cy=1000)


# ======================================================================= cena 9: visão do mosquito → volta ao gancho
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.78) / (ctx.dur * 0.2)))
    base = hook_frame(tr)
    if k >= 1:
        return A.cam(base, zoom=1.04 + 0.03 * math.sin(tr * 0.8), dy=6 * math.sin(tr * 1.3))
    tm = ctx.wt("monstro")
    u = ease(clamp01((lt - tm + 0.4) / 0.6))
    bg = cached("pond_blur", lambda: pond_bg().filter(ImageFilter.GaussianBlur(7))).copy()
    bg.alpha_composite(Image.new("RGBA", (W, H), (*NIGHT0, int(60 + 80 * u))))
    ss = SS(W, H, s=2)
    sz = lerp(520, 980, ease(clamp01(lt / max(0.5, ctx.dur * 0.78))))
    dragonfly_front(ss, 540, 820, sz, t=lt, eye_look=(0, 0.4))
    bg.alpha_composite(ss.get())
    # antena e patinha do mosquito na borda de baixo (POV)
    s2 = SS(W, H, s=2)
    s2.line([(140, H + 20), (300, 1640), (360, 1560)], INK, 14)
    s2.line([(960, H + 20), (820, 1680), (760, 1620)], INK, 14)
    bg.alpha_composite(s2.get())
    img = Image.blend(A.vignette(bg, 0.45), base, k)
    return A.cam(img, zoom=lerp(1.02 + 0.03 * u, 1.04 + 0.03 * math.sin(tr * 0.8), k), dx=6 * math.sin(lt * 30) * u * (1 - k),
                 dy=6 * math.sin(tr * 1.3) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_fly=False)
    img.alpha_composite(A.rgrad(620, [(0, (255, 250, 210, 150)), (1, (255, 250, 210, 0))]), (540 - 620, 1100 - 620))
    ss = SS(W, H, s=2)
    mosquito(ss, 870, 620, 150, t=0.2, rot=-8)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 860)
    ww, hh = int(s * 1.45), int(s * 1.0)
    ss = SS(ww, hh, s=2)
    dragonfly_front(ss, ww / 2, hh * 0.32, s * 0.6, t=0.05, eye_look=(0.0, 0.3))
    return ss.get()
