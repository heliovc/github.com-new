"""Dia 22A — "E se você fosse uma saúva?" (formato CURTO; paleta: manhã de mata, céu verde-água → creme, folhagem
verde-limão e verde-garrafa desfocada, galho cor de canela, saúva vermelho-rubi com reflexo cobre; subterrâneo
marrom-café com horta de fungo creme e bolinhas amarelo-manteiga; veneno da planta em roxo; tremor em ciano).

Cenas: hook (contra-luz baixo: a saúva andando no galho com um pedaço de folha enorme erguido, fila de formigas atrás),
fert (a folha não é comida: prato riscado → a folha vira picadinho e cai no fungo), nest (corte do formigueiro, a câmera
desce a régua até 7 m, salas com fungo), food (macro da horta: bolinhas de açúcar brotando, larva comendo), vision
(POV cortando a folha: no começo tudo borrado; o canto vira anéis ciano pelas nervuras e as vizinhas chegam), warn (a
folha roxa entra na horta, o fungo murcha e manda o aviso para cima), stop (relógio corre 10 h e a trilha troca de
planta), loop (o cardápio carimbado pelo fungo → volta ao quadro inicial).
Fatos: carga ~8,8× (Moll 2019), ninhos de Atta sexdens até ~7 m (SciELO), gongilídios, rejeição atrasada ~10 h
(Herz 2008), estridulação recruta (Roces 1993). Nada que incentive mexer em formigueiro.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (120, 214, 206); SKY1 = (214, 240, 200); SKY2 = (252, 238, 196)
LEAF = (126, 204, 64); LEAF_D = (58, 132, 44); LEAF_L = (196, 236, 120); BOT = (40, 96, 56)
TWIG = (196, 132, 84); TWIG_D = (140, 86, 52)
ANT = (176, 58, 36); ANT_D = (112, 32, 22); ANT_L = (232, 128, 76)
SOIL0 = (104, 70, 46); SOIL1 = (58, 36, 24); SOIL_L = (140, 98, 64)
FUN = (246, 238, 214); FUN_D = (214, 200, 168); GONG = (255, 228, 120)
POIS = (170, 70, 200); POIS_L = (220, 140, 240)
CYAN = (70, 232, 240); GOLD = (255, 205, 40); RED = (236, 60, 52)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= pedaço de folha
def leaf_piece(ss, cx, cy, r, rot=0.0, col=LEAF, dark=LEAF_D, flut=0.0):
    """pedaço meia-lua de folha (como a saúva corta), centro (cx, cy), raio r"""
    pts = []
    for k in range(25):
        a = math.pi + math.pi * k / 24
        rr = r * (1 + 0.04 * math.sin(k * 2.3) + 0.03 * flut * math.sin(k * 1.1))
        pts.append((rr * math.cos(a), rr * 0.82 * math.sin(a)))
    # borda cortada embaixo, em zigue-zague leve (marca das mandíbulas)
    for k in range(9):
        x = r - 2 * r * k / 8
        pts.append((x, r * 0.06 * (1 if k % 2 else -1)))
    P = lambda q: A.xf(q, cx, cy, 1, rot)
    ss.poly(P(pts), fill=col, ink=INK, w=max(2, r * 0.03))
    ss.line(P([(-r * 0.9, -r * 0.02), (r * 0.9, -r * 0.02)]), dark, max(2, r * 0.035))
    ss.line(P([(0, 0), (0, -r * 0.78)]), dark, max(2, r * 0.03))
    for s in (-1, 1):
        for k in range(3):
            x0 = s * r * (0.15 + 0.22 * k)
            ss.line(P([(x0, -r * 0.03), (x0 + s * r * 0.16, -r * (0.42 - 0.08 * k))]), dark, max(1.5, r * 0.02))


# ======================================================================= a saúva (de perfil, cabeça p/ a direita)
def sauva(ss, x, y, s, t=0.0, flip=1, walk=1.0, leaf=True, eye=1.0, rot=0.0, col=ANT, leafcol=LEAF, flut=1.0,
          mand=0.0):
    """(x, y) = centro do tórax; s = px por unidade (~2,6 u de comprimento)."""
    P = lambda pts: A.xf(pts, x, y, s, rot, flip)
    lw = max(2.0, s * 0.022)
    dark = A.mixc(col, (0, 0, 0), 0.4); hi = A.mixc(col, (255, 220, 180), 0.35)
    # pernas (longas, saúva anda empinada)
    hips = [(-0.18, 0.1), (0.02, 0.12), (0.2, 0.1)]
    for far in (True, False):
        for i, (hx, hy) in enumerate(hips):
            ph = t * 9 * walk + [0, math.pi, 0][i] + (math.pi if far else 0)
            fx = hx + [-0.62, 0.05, 0.62][i] + 0.16 * math.sin(ph) * walk + (0.06 if far else 0)
            fy = 0.72 - 0.08 * max(0.0, math.cos(ph)) * walk
            kx = (hx + fx) / 2 + [-0.12, 0, 0.12][i]; ky = min(hy, fy) - 0.24
            pts = P([(hx, hy), (kx, ky), (fx, fy)])
            c = dark if far else col
            ss.line(pts, INK, s * 0.075 + 2 * lw); ss.line(pts, c, s * 0.075)
    # gáster (abdome) pequeno, pecíolo de 2 nós
    ss.poly(P(A.ell_pts(-0.86, -0.02, 0.34, 0.28, -18, 40)), fill=col, ink=INK, w=lw)
    ss.poly(P(A.ell_pts(-0.92, -0.12, 0.16, 0.07, -18, 20)), fill=hi)
    ss.circle(*P([(-0.46, 0.0)])[0], s * 0.1, fill=col, ink=INK, w=lw)
    ss.circle(*P([(-0.3, -0.02)])[0], s * 0.09, fill=col, ink=INK, w=lw)
    # tórax com espinhos (marca da saúva)
    th = A.spline([(-0.22, 0.04), (-0.2, -0.16), (0.0, -0.22), (0.24, -0.2), (0.34, -0.04), (0.2, 0.12),
                   (-0.08, 0.12)], 8)
    ss.poly(P(th), fill=col, ink=INK, w=lw)
    for bx, by, tx, ty in ((-0.16, -0.16, -0.26, -0.38), (0.02, -0.21, -0.02, -0.44), (0.2, -0.2, 0.26, -0.42)):
        ss.poly(P([(bx - 0.05, by + 0.02), (tx, ty), (bx + 0.05, by + 0.02)]), fill=col, ink=INK, w=lw * 0.8)
    # cabeça grande em coração, com espinhos atrás
    hx, hy = 0.66, -0.1
    head = A.spline([(0.4, -0.06), (0.42, -0.34), (0.6, -0.44), (0.82, -0.36), (0.96, -0.14), (0.92, 0.12),
                     (0.72, 0.22), (0.5, 0.16)], 8)
    ss.poly(P(head), fill=col, ink=INK, w=lw)
    ss.poly(P([(0.44, -0.3), (0.34, -0.5), (0.52, -0.38)]), fill=col, ink=INK, w=lw * 0.8)
    ss.poly(P(A.ell_pts(0.62, -0.3, 0.14, 0.05, -20, 20)), fill=hi)
    # olho (pequeno na vida real; a capa usa eye>1 para ficar expressivo)
    er = 0.075 * eye
    ex, ey = 0.78, -0.16
    ss.circle(*P([(ex, ey)])[0], s * er, fill=(24, 16, 14), ink=INK, w=lw * 0.6)
    ss.circle(*P([(ex + er * 0.3, ey - er * 0.35)])[0], s * er * 0.36, fill=(255, 255, 255))
    # antenas (cotovelo)
    for far in (True, False):
        sw = math.sin(t * 3.4 + (1.2 if far else 0))
        b = (0.84, -0.3); e = (0.98 + 0.04 * sw, -0.66); tp = (1.32 + 0.06 * sw, -0.5 + 0.06 * math.cos(t * 2.7))
        pts = P([b, e, tp]); c = dark if far else col
        ss.line(pts, INK, s * 0.04 + 2 * lw); ss.line(pts, c, s * 0.04)
    # mandíbulas segurando a folha
    ma = 0.08 * math.sin(mand)
    for k, dy in enumerate((-0.02, 0.1)):
        ss.poly(P([(0.9, 0.04 + dy), (1.14, -0.02 + dy - ma * (1 if k else -1)), (1.08, 0.08 + dy), (0.92, 0.12 + dy)]),
                fill=dark, ink=INK, w=lw * 0.7)
    if leaf:
        lx, ly = P([(-0.05, -1.1)])[0]
        ang = (-8 + 3 * math.sin(t * 2.3) * flut) * flip + rot
        leaf_piece(ss, lx, ly + s * 0.72, s * 1.05, ang, col=leafcol, flut=math.sin(t * 5) * flut)
        # o talo preso nas mandíbulas
        ss.line(P([(1.08, 0.02), (0.92, -0.42), (0.6, -0.46)]), A.mixc(leafcol, (0, 0, 0), 0.35), s * 0.05)
    return P([(hx, hy)])[0]


# ======================================================================= cenário do galho (sem a formiga principal)
def bokeh_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.5, SKY1), (1, SKY2)])
        ss = SS(W, H, s=1)
        ss.circle(260, 420, 300, fill=(255, 250, 220, 90))
        ss.circle(260, 420, 150, fill=(255, 252, 230, 200))
        rng = np.random.default_rng(22)
        for k in range(60):
            x, y = rng.uniform(-50, W + 50), rng.uniform(500, H)
            r = rng.uniform(40, 150)
            c = [LEAF, LEAF_D, BOT, LEAF_L][k % 4]
            ss.ellipse(x, y, r, r * rng.uniform(0.5, 0.9), fill=(*c, int(rng.uniform(150, 240))))
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(18)))
        return img
    return cached("bokeh", mk).copy()


TW_Y = 1080   # altura do galho no meio da tela


def twig(ss, t, speed=1.0):
    path = [(-40, TW_Y + 40), (W + 40, TW_Y - 40)]
    ss.line(path, INK, 104); ss.line(path, TWIG, 90)
    ss.line([(-40, TW_Y + 20), (W + 40, TW_Y - 60)], (226, 170, 120), 16)
    off = (t * 140 * speed) % 160
    for k in range(9):   # marcas da casca passando (andar)
        xx = -80 + k * 160 + off
        yy = TW_Y + 40 - (xx + 40) / (W + 80) * 80
        ss.line([(xx, yy + 10), (xx + 40, yy + 4)], TWIG_D, 7)
    # folhas presas ao galho, em primeiro plano
    for lx, a, r in ((120, -30, 90), (980, 200, 110)):
        ly = TW_Y + 40 - (lx + 40) / (W + 80) * 80
        leaf_piece(ss, lx, ly + 60, r, a, col=LEAF_D, dark=BOT)


def trail(ss, t, y0=1500, n=7, s=46, speed=1.0, col=ANT):
    """fila de saúvas pequenas mais embaixo (outra planta), cada uma com sua folha"""
    for k in range(n):
        x = ((k * 190 - t * 90 * speed) % (W + 300)) - 150
        sauva(ss, x, y0 - 0.06 * x, s, t + k * 0.7, flip=-1, walk=1.0, col=col)


def world(t, with_ant=True):
    img = bokeh_bg()
    ss = SS(W, H, s=2)
    ss.line([(-40, 1640), (W + 40, 1560)], (*TWIG_D, 255), 40)
    trail(ss, t, y0=1580, n=7, s=40)
    twig(ss, t)
    if with_ant:
        sauva(ss, 520, TW_Y - 120, 230, t, flip=1, walk=1.0, mand=t * 3)
    img.alpha_composite(ss.get())
    return img


def hook_cam(t):
    return A.cam(A.vignette(world(t), 0.28), zoom=1.08 + 0.02 * math.sin(t * 0.9), cy=1000,
                 dy=8 * math.sin(t * 9), dx=5 * math.sin(t * 1.3))


def hook(ctx, lt):
    out = hook_cam(lt)
    tv = ctx.wt("vezes")
    u = ease(clamp01((lt - tv + 0.2) / 0.4))
    if u > 0:
        ss = SS(W, H, s=2)
        # balança: 1 formiga × folha
        ss.text((540, 1560), "8×", int(lerp(90, 200, A.back(u))), "anton", fill=GOLD, stroke=10)
        out.alpha_composite(ss.get())
    return out


# ======================================================================= não é comida: é adubo
def paper_bg(top=(236, 248, 226), bot=(206, 232, 196)):
    return A.vgrad(W, H, [(0, top), (1, bot)])


def fungus_blob(ss, cx, cy, r, t=0.0, grow=1.0, col=FUN, dark=FUN_D, seed=5, gong=0.0, sick=0.0):
    """horta de fungo: esponja creme feita de bolotas; gong = bolinhas amarelas; sick = murcha (cinza-marrom)"""
    rng = np.random.default_rng(seed)
    c = A.mixc(col, (150, 130, 110), sick); d = A.mixc(dark, (110, 90, 70), sick)
    R = r * grow
    ss.ellipse(cx, cy, R * 1.05, R * 0.72, fill=d, ink=INK, w=5)
    for k in range(38):
        a = rng.uniform(0, 2 * math.pi); rr = math.sqrt(rng.uniform(0, 1))
        x = cx + math.cos(a) * rr * R * 0.92; y = cy + math.sin(a) * rr * R * 0.6
        q = rng.uniform(0.16, 0.28) * R * (1 + 0.04 * math.sin(t * 2 + k))
        ss.circle(x, y, q, fill=c, ink=d, w=3)
    if gong > 0:
        for k in range(16):
            a = rng.uniform(0, 2 * math.pi); rr = math.sqrt(rng.uniform(0.05, 0.9))
            x = cx + math.cos(a) * rr * R * 0.85; y = cy + math.sin(a) * rr * R * 0.55
            v = ease(clamp01(gong * 1.6 - k / 16 * 0.6))
            if v > 0:
                q = R * 0.07 * A.back(v)
                ss.circle(x, y, q * 1.8, fill=(*GONG, 70))
                ss.circle(x, y, q, fill=GONG, ink=INK, w=3)
                ss.circle(x - q * 0.3, y - q * 0.35, q * 0.3, fill=(255, 255, 240))


def plate(ss, cx, cy, r):
    ss.ellipse(cx, cy, r, r * 0.35, fill=(250, 250, 250), ink=INK, w=6)
    ss.ellipse(cx, cy, r * 0.7, r * 0.22, fill=(232, 236, 240))
    ss.line([(cx + r * 1.15, cy - r * 0.6), (cx + r * 1.15, cy + r * 0.2)], (200, 200, 210), 14)
    for k in (-1, 0, 1):
        ss.line([(cx + r * 1.15 + k * 10, cy - r * 0.75), (cx + r * 1.15 + k * 10, cy - r * 0.55)], (200, 200, 210), 6)


def fert(ctx, lt):
    tc = ctx.wt("comida"); ta = ctx.wt("adubo")
    img = paper_bg()
    ss = SS(W, H, s=2)
    # prato com a folha em cima, riscado
    chop = ease(clamp01((lt - ta + 0.5) / 0.6))
    if chop < 1:
        plate(ss, 540, 820, 260)
        leaf_piece(ss, 540, 820 - 40, 230 * (1 - 0.3 * chop), -4 + 6 * math.sin(lt * 3))
    x = ease(clamp01((lt - tc + 0.1) / 0.35))
    if x > 0 and chop < 1:
        L = 300 * x
        ss.line([(540 - L, 600 - L * 0.4), (540 + L, 600 + L * 0.9)], RED, 36)
        ss.line([(540 + L, 600 - L * 0.4), (540 - L, 600 + L * 0.9)], RED, 36)
    # picadinho caindo no fungo
    rng = np.random.default_rng(9)
    fungus_blob(ss, 540, 1560, 300, lt, grow=lerp(0.8, 1.05, chop))
    if chop > 0:
        for k in range(22):
            ph = clamp01(chop * 1.4 - rng.uniform(0, 0.4))
            sx = 540 + rng.uniform(-260, 260); sy = 800 + rng.uniform(-120, 60)
            ex = 540 + rng.uniform(-220, 220); ey = 1500 + rng.uniform(-60, 40)
            px = lerp(sx, ex, ph); py = lerp(sy, ey, ph * ph)
            ss.poly(A.xf([(-1, -0.6), (1, -0.8), (0.8, 0.7), (-0.9, 0.5)], px, py, 26, k * 40 + lt * 200),
                    fill=LEAF if k % 3 else LEAF_L, ink=INK, w=3)
        ss.text((540, 1880 - 60), "ADUBO", int(lerp(60, 110, A.back(clamp01(chop * 1.5)))), "anton", fill=GOLD,
                stroke=8)
    # mandíbulas na borda de cima (POV da formiga picando)
    for sgn in (-1, 1):
        a = 0.25 * math.sin(lt * 14) if chop > 0 and chop < 1 else 0.1
        P = A.xf([(0, 0), (0.95, 0.55 + a), (0.55, 0.62 + a), (0.05, 0.4)], 540 + sgn * 330, 300, 300, 0, -sgn)
        ss.poly(P, fill=ANT_D, ink=INK, w=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.1, 1.0, ease(clamp01(lt / 1.0))), cy=1000, dx=4 * math.sin(lt * 2))


# ======================================================================= corte do formigueiro, descendo até 7 m
NEST_H = 4200   # altura do quadro "alto" do corte


def nest_tall():
    def mk():
        h = NEST_H
        img = A.vgrad(W, h, [(0, SKY1), (0.1, SKY1), (0.1001, SOIL0), (1, SOIL1)])
        ss = SS(W, h, s=1)
        # grama e montinho de terra solta
        ss.poly([(0, 420), (W, 420), (W, 440), (0, 440)], fill=(*LEAF_D, 255))
        ss.poly([(300, 424), (540, 330), (780, 424)], fill=(*SOIL_L, 255))
        for k in range(40):
            x = k * 28
            ss.line([(x, 424), (x + 8, 380 - (k % 3) * 14)], (*LEAF, 255), 6)
        rng = np.random.default_rng(4)
        for k in range(500):   # grãos de terra
            x, y = rng.uniform(0, W), rng.uniform(450, h)
            ss.circle(x, y, rng.uniform(3, 9), fill=(*SOIL_L, int(rng.uniform(40, 120))))
        img.alpha_composite(ss.get())
        return img
    return cached("nest_tall", mk).copy()


ROOMS = [(360, 900, 150), (760, 1300, 170), (420, 1850, 190), (740, 2400, 160), (380, 2950, 180), (700, 3500, 200),
         (420, 3980, 150)]


def nest(ctx, lt):
    tf = ctx.wt("fungo")
    img = nest_tall()
    h = NEST_H
    ss = SS(W, h, s=1)
    # túneis ligando as salas
    path = [(540, 430)] + [(x, y) for x, y, r in ROOMS]
    for a, b in zip(path, path[1:]):
        ss.line([a, b], (*SOIL1, 255), 46)
        ss.line([a, b], (36, 22, 16, 255), 30)
    g = ease(clamp01((lt - tf + 0.3) / 0.5))
    for i, (x, y, r) in enumerate(ROOMS):
        ss.ellipse(x, y, r * 1.25, r * 0.85, fill=(34, 20, 14, 255), ink=INK, w=6)
        if g > 0:
            ss.ellipse(x, y, r * 1.6, r * 1.1, fill=(*GONG, int(60 * g)))
        fungus_blob(ss, x, y + r * 0.1, r * 0.95, lt, seed=i)
    # formiguinhas descendo com pedacinhos verdes
    for k in range(14):
        ph = (lt * 0.25 + k / 14) % 1
        seg = ph * (len(path) - 1); i = int(seg); f = seg - i
        (ax, ay), (bx, by) = path[i], path[min(i + 1, len(path) - 1)]
        px, py = lerp(ax, bx, f), lerp(ay, by, f)
        ss.ellipse(px, py, 14, 9, fill=(*ANT, 255), ink=INK, w=2)
        ss.ellipse(px, py - 16, 15, 9, fill=(*LEAF, 255), ink=INK, w=2)
    # régua à esquerda: 0 a 7 m
    x0 = 70
    ss.line([(x0, 440), (x0, 440 + 7 * 520)], (255, 255, 255, 255), 8)
    for m in range(8):
        y = 440 + m * 520
        ss.line([(x0, y), (x0 + 50, y)], (255, 255, 255, 255), 8)
        ss.text((x0 + 100, y), f"{m} m", 54, "anton", fill=GOLD if m == 7 else (255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    # câmera desce do topo até o fundo
    d = easeio(clamp01(lt / max(1.0, ctx.dur - 0.3)))
    y0 = int(lerp(150, h - H, d))
    out = img.crop((0, y0, W, y0 + H))
    return A.cam(out, zoom=1.0 + 0.04 * math.sin(lt * 1.5))


# ======================================================================= macro: bolinhas de açúcar, larva comendo
def larva(ss, x, y, s, t):
    for k in range(6):
        ss.circle(x - k * s * 0.32, y + 0.08 * s * math.sin(t * 4 + k), s * (0.5 - 0.04 * k), fill=(250, 246, 236),
                  ink=INK, w=4)
    ss.circle(x + s * 0.28, y - s * 0.05, s * 0.34, fill=(240, 210, 160), ink=INK, w=4)
    ss.line([(x + s * 0.5, y + s * 0.0), (x + s * 0.62, y + s * 0.08 * math.sin(t * 8))], INK, 6)


def food(ctx, lt):
    tb = ctx.wt("bolinhas"); ta = ctx.wt("almoço")
    img = A.rgrad(1300, [(0, (92, 62, 40, 255)), (1, (34, 20, 14, 255))], W, H, 540, 900)
    ss = SS(W, H, s=2)
    g = clamp01((lt - tb + 0.3) / 1.4)
    fungus_blob(ss, 540, 900, 640, lt, gong=g, seed=12)
    # larva e operária comendo
    e = ease(clamp01((lt - ta + 0.5) / 0.5))
    larva(ss, 420 + 60 * e, 1560, 150, lt)
    sauva(ss, 860, 1500, 130, lt, flip=-1, walk=0.2, leaf=False, mand=lt * 6)
    ss.circle(700 - 40 * e, 1470, 30, fill=GONG, ink=INK, w=4)
    if e > 0:
        ss.text((540, 1700), "ALMOÇO", int(lerp(60, 96, A.back(e))), "anton", fill=GOLD, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.12, ease(clamp01(lt / max(1, ctx.dur)))), cy=1000, dx=6 * math.sin(lt))


# ======================================================================= Visão do Bicho: o tremor pela folha
def leaf_surface():
    def mk():
        img = A.vgrad(W, H, [(0, (96, 184, 58)), (1, (64, 146, 44))])
        ss = SS(W, H, s=1)
        ss.line([(540, -20), (540, H + 20)], (*LEAF_L, 255), 26)
        for k in range(9):
            y = 80 + k * 240
            for s in (-1, 1):
                ss.line([(540, y + 120), (540 + s * 300, y - 20), (540 + s * 620, y - 120)], (*LEAF_L, 220), 12)
                ss.line([(540 + s * 300, y - 20), (540 + s * 380, y + 120)], (*LEAF_L, 150), 6)
        img.alpha_composite(ss.get())
        return img
    return cached("leafsurf", mk).copy()


def vision(ctx, lt):
    tc = ctx.wt("canto"); th = ctx.wt("ajuda")
    base = leaf_surface()
    # quase não enxergo: começa borrado e sem cor
    sharp = ease(clamp01((lt - tc + 0.2) / 0.5))
    blur = float(22 - 16 * sharp)
    img = base.filter(ImageFilter.GaussianBlur(blur))
    img = Image.blend(img, img.convert("L").convert("RGBA"), 0.55)
    img = Image.blend(img, Image.new("RGBA", (W, H), (10, 30, 30, 255)), 0.35)
    ss = SS(W, H, s=2)
    # anéis ciano saindo da mordida e correndo pelas nervuras
    ox, oy = 540, 1640
    if sharp > 0:
        for k in range(6):
            ph = ((lt - tc) * 0.8 + k / 6) % 1
            r = 80 + ph * 1300
            ss.ellipse(ox, oy, r, r * 0.8, ink=(*CYAN, int(230 * (1 - ph))), w=10)
        for k in range(9):   # nervuras acendendo
            y = 80 + k * 240
            v = clamp01(sharp * 2 - abs(y - oy) / 1600)
            for s in (-1, 1):
                ss.line([(540, y + 120), (540 + s * 300, y - 20), (540 + s * 620, y - 120)], (*CYAN, int(200 * v)), 8)
        ss.line([(540, -20), (540, H + 20)], (*CYAN, int(220 * sharp)), 12)
    # vizinhas chegando pelas bordas (silhuetas em ciano)
    a = ease(clamp01((lt - th + 0.4) / 0.8))
    if a > 0:
        for k, (sx, sy, ex, ey, fl) in enumerate(((-140, 500, 260, 860, 1), (W + 140, 640, 820, 980, -1),
                                                  (-140, 1200, 230, 1320, 1))):
            sauva(ss, lerp(sx, ex, a), lerp(sy, ey, a), 120, lt + k, flip=fl, walk=1.0, leaf=False,
                  col=(40, 150, 160))
    # a mordida: meia-lua cortada e as mandíbulas na borda de baixo
    ss.poly(A.ell_pts(ox, oy + 40, 260, 160, 0, 30, math.pi, 2 * math.pi), fill=(150, 200, 150))
    for sgn in (-1, 1):
        cut = 0.18 * math.sin(lt * 16)
        P = A.xf([(0, 0), (0.9, -0.55 - cut), (0.6, -0.68 - cut), (0.05, -0.4)], 540 + sgn * 360, 1960, 380, 0, -sgn)
        ss.poly(P, fill=ANT_D, ink=INK, w=7)
    ss.text((540, 640), "EU SINTO PELAS PATAS", 58, "anton", fill=(255, 255, 255, int(255 * sharp)), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.06, lt / max(1, ctx.dur)), cy=1000, dy=3 * math.sin(lt * 30) * sharp)


# ======================================================================= o fungo avisa
def warn(ctx, lt):
    tm = ctx.wt("mal"); ta = ctx.wt("avisa")
    img = A.rgrad(1300, [(0, (80, 54, 36, 255)), (1, (30, 18, 12, 255))], W, H, 540, 1100)
    ss = SS(W, H, s=2)
    sick = ease(clamp01((lt - tm + 0.2) / 0.8)) * 0.8
    fungus_blob(ss, 540, 1350, 520, lt, seed=3, sick=sick)
    # a folha roxa caindo na horta
    d = ease(clamp01(lt / 0.8))
    leaf_piece(ss, 560, lerp(500, 1230, d), 170, 10 + 20 * (1 - d), col=POIS, dark=(110, 40, 140))
    if sick > 0:
        ss.circle(560, 1260, 140 + 260 * sick, fill=(*POIS, int(70 * sick)))
    # aviso subindo até as formigas
    a = ease(clamp01((lt - ta + 0.4) / 0.4))
    if a > 0:
        for k in range(4):
            ph = (lt * 1.2 + k / 4) % 1
            ss.ellipse(540, lerp(1150, 520, ph), 120 + 180 * ph, 40 + 50 * ph, ink=(*POIS_L, int(230 * (1 - ph))), w=9)
        ss.text((540, 380), "!", int(lerp(100, 220, A.back(a))), "anton", fill=POIS_L, stroke=10)
    for k, x in enumerate((240, 840)):
        sauva(ss, x, 560, 110, lt + k, flip=1 if k == 0 else -1, walk=0.3, leaf=False)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.0, ease(clamp01(lt / 1.2))), cy=1000, dx=a * 6 * math.sin(lt * 25))


# ======================================================================= 10 horas depois: a trilha troca de planta
def plant(ss, cx, by, s, col, dark, t):
    ss.line([(cx, by), (cx, by - s * 1.6)], BOT, s * 0.08)
    for k in range(6):
        y = by - s * (0.4 + 0.22 * k); sg = 1 if k % 2 else -1
        leaf_piece(ss, cx + sg * s * 0.32, y, s * 0.34, sg * 30 + 4 * math.sin(t * 2 + k), col=col, dark=dark)


def clock(ss, cx, cy, r, hours):
    ss.circle(cx, cy, r, fill=(252, 248, 236), ink=INK, w=8)
    for k in range(12):
        a = math.radians(90 - k * 30)
        ss.line([(cx + r * 0.8 * math.cos(a), cy - r * 0.8 * math.sin(a)),
                 (cx + r * 0.92 * math.cos(a), cy - r * 0.92 * math.sin(a))], INK, 6)
    am = math.radians(90 - (hours % 1) * 360); ah = math.radians(90 - hours * 30)
    ss.line([(cx, cy), (cx + r * 0.75 * math.cos(am), cy - r * 0.75 * math.sin(am))], INK, 10)
    ss.line([(cx, cy), (cx + r * 0.5 * math.cos(ah), cy - r * 0.5 * math.sin(ah))], RED, 16)
    ss.circle(cx, cy, r * 0.08, fill=INK)


def stop(ctx, lt):
    th = ctx.wt("horas"); tp = ctx.wt("planta")
    img = A.vgrad(W, H, [(0, SKY0), (0.6, SKY1), (0.6001, (150, 110, 72)), (1, (110, 76, 50))])
    ss = SS(W, H, s=2)
    hrs = 10 * ease(clamp01(lt / max(0.6, th + 0.4)))
    sw = ease(clamp01((lt - th) / 0.8))
    plant(ss, 240, 1180, 380, A.mixc(LEAF, POIS, 0.75), (100, 40, 120), lt)
    plant(ss, 840, 1180, 380, LEAF, LEAF_D, lt)
    # trilha: antes vai para a esquerda, depois para a direita
    nest = (540, 1760)
    for side, w in ((240, 1 - sw), (840, sw)):
        if w < 0.05: continue
        for k in range(7):
            ph = (lt * 0.5 + k / 7) % 1
            px = lerp(nest[0], side, ph); py = lerp(nest[1], 1200, ph)
            ss.ellipse(px, py, 16, 10, fill=(*ANT, int(255 * w)), ink=(*INK, int(255 * w)), w=2)
            ss.ellipse(px, py - 18, 16, 10, fill=(*LEAF, int(255 * w)))
    ss.poly([(440, 1800), (540, 1700), (640, 1800)], fill=SOIL_L, ink=INK, w=5)
    x = ease(clamp01((lt - tp + 0.3) / 0.3))
    if x > 0:
        L = 200 * x
        ss.line([(240 - L, 820 - L), (240 + L, 820 + L)], RED, 34)
        ss.line([(240 + L, 820 - L), (240 - L, 820 + L)], RED, 34)
    clock(ss, 540, 520, 150, hrs)
    ss.text((540, 740), f"{int(round(hrs))} h", 80, "anton", fill=GOLD, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.05, ease(clamp01(lt / max(1, ctx.dur)))), cy=1000)


# ======================================================================= loop: o cardápio do fungo → início
def menu(ss, cx, cy, t, stamp):
    ss.rrect(cx - 300, cy - 400, cx + 300, cy + 400, 26, fill=(252, 246, 226), ink=INK, w=8)
    ss.text((cx, cy - 320), "CARDÁPIO", 72, "anton", fill=INK)
    rows = [(LEAF, True), (A.mixc(LEAF, POIS, 0.75), False), (LEAF_L, True), (LEAF_D, True)]
    for k, (c, ok) in enumerate(rows):
        y = cy - 170 + k * 150
        leaf_piece(ss, cx - 140, y + 30, 70, 0, col=c)
        if ok:
            ss.line([(cx + 90, y), (cx + 130, y + 40), (cx + 200, y - 40)], (40, 170, 70), 18)
        else:
            ss.line([(cx + 90, y - 40), (cx + 190, y + 40)], RED, 18)
            ss.line([(cx + 190, y - 40), (cx + 90, y + 40)], RED, 18)
    if stamp > 0:
        fungus_blob(ss, cx + 200, cy + 380, 120 * A.back(stamp), t, seed=8)


def loop(ctx, lt):
    tc = ctx.wt("cardápio")
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - (ctx.dur - 1.2)) / 1.0))
    hk = hook_cam(tr)
    if k >= 1:
        return hk
    img = A.vgrad(W, H, [(0, (230, 244, 220)), (1, (190, 224, 190))])
    ss = SS(W, H, s=2)
    menu(ss, 540, 900, lt, ease(clamp01((lt - tc + 0.2) / 0.5)))
    sauva(ss, 540, 1640, 150, lt, flip=1, walk=1.0)
    img.alpha_composite(ss.get())
    a = A.cam(img, zoom=lerp(1.12, 1.0, ease(clamp01(lt / max(1, ctx.dur - 1.2)))), cy=1100)
    if k <= 0:
        return a
    return Image.blend(a.convert("RGBA"), hk.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    return world(0.4, with_ant=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 640)
    w, h = int(s * 1.7), int(s * 1.9)
    ss = SS(w, h, s=2)
    sauva(ss, w * 0.42, h * 0.62, s * 0.5, 0.5, flip=1, walk=0.4, eye=2.2, flut=0.0)
    return ss.get()
