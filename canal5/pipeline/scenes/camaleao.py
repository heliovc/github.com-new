"""Dia 19A — "E se você fosse um camaleão?" (formato CURTO; paleta: mata úmida de manhã, névoa verde-menta, folhas
verde-esmeralda e verde-garrafa, galho canela, camaleão-pigmeu verde-oliva com crista lima e pintas caramelo, língua
rosa-chiclete; raio-X ameixa com molas de colágeno rosa-claro e músculo coral; Visão do Bicho = dois círculos de
visão, cada olho num lado).

Cenas: hook (close no galho: o camaleão do tamanho do dedo gigante ao lado, o olho girando), cricket (o grilo a 2
corpos de distância, régua em 2 blocos), vision (cada olho vê uma coisa: céu × grilo travado na mira), sling (raio-X
da cabeça + estilingue sendo puxado), springs (molas de colágeno esticando em volta do osso), shot (a língua atravessa
a tela, 264 G), astro (barras: astronauta 3 G × ponta da língua 264 G), grip (a ponta gruda no grilo e volta),
loop (camaleões do maior ao menor, o tiro mais forte no menor; volta ao quadro inicial).
Fatos: Anderson 2016 (Sci. Rep.); de Groot & van Leeuwen 2004; Brau et al. 2016; Ott 2001. Nada que ponha animal em
perigo (o grilo é comida natural do camaleão).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

MIST0 = (214, 238, 226); MIST1 = (160, 206, 186)
LEAF = (34, 128, 84); LEAF_D = (16, 78, 58); LEAF_L = (110, 190, 90)
BRANCH = (150, 96, 58); BRANCH_D = (104, 64, 40)
BODY = (122, 160, 70); BODY_D = (86, 118, 50); CREST = (196, 226, 96); SPOT = (214, 150, 80)
TONGUE = (250, 120, 160); TONGUE_D = (200, 70, 120)
SKIN = (236, 186, 156); SKIN_D = (200, 140, 112); NAIL = (250, 222, 214)
CRICK = (120, 84, 46); CRICK_D = (78, 52, 30)
PLUM = (58, 26, 60); PLUM_L = (96, 46, 92)
COLL = (255, 196, 220); MUSC = (255, 120, 96); BONE = (240, 232, 214)
GOLD = (255, 205, 40); SKY = (150, 200, 240)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= camaleão de lado (olhando p/ direita)
def chameleon(ss, x, y, s, t=0.0, eye=0.0, eye_r=1.0, tongue=0.0, tang=0.0, tip=1.0, flip=1, xray=0.0):
    """(x, y) = galho embaixo da barriga; s = comprimento do corpo (focinho até o quadril);
    eye = ângulo do olhar (rad, 0 = para frente); tongue = comprimento da língua para fora (em s);
    tang = ângulo da língua (rad, + = para baixo). Devolve a ponta da boca e a ponta da língua."""
    P = lambda pts: A.xf(pts, x, y, s, 0, flip)
    lw = max(2, s * 0.008)
    a = int(lerp(255, 110, xray))
    body = (*A.mixc(BODY, PLUM_L, xray), a); dark = (*A.mixc(BODY_D, PLUM, xray), a)
    ink = (230, 210, 235) if xray > 0.5 else INK
    br = 0.01 * math.sin(t * 2.0)
    # cauda enrolada (espiral)
    pts = []
    for k in range(60):
        f = k / 59
        ang = -0.3 + f * 4.4 * math.pi / 2 * 1.4
        r = lerp(0.0, 0.17, (1 - f) ** 0.8) + 0.02
        cx, cy = -0.62, -0.12
        if f < 0.25:
            px = lerp(-0.42, -0.62 - 0.17, f / 0.25); py = lerp(-0.3, -0.12, f / 0.25)
        else:
            g = (f - 0.25) / 0.75
            ang = math.pi + g * 3.6 * math.pi / 2 * 1.3
            rr = lerp(0.17, 0.03, g)
            px = cx + rr * math.cos(ang); py = cy + rr * math.sin(ang) * 0.95
        pts.append((px, py))
    P2 = P(pts)
    for k in range(len(P2) - 1):
        wdt = s * lerp(0.075, 0.018, k / len(P2))
        ss.line([P2[k], P2[k + 1]], (*A.mixc(BODY_D, PLUM, xray), a), wdt + lw * 2.2)
    for k in range(len(P2) - 1):
        wdt = s * lerp(0.075, 0.018, k / len(P2))
        ss.line([P2[k], P2[k + 1]], body, wdt)
    # pernas de trás e da frente (atrás do corpo)
    for (hx, hy, fx) in ((-0.3, -0.2, -0.36), (0.22, -0.2, 0.3)):
        ss.line(P([(hx, hy), (hx + 0.06, -0.08), (fx, 0.0)]), dark, s * 0.06)
        ss.line(P([(hx, hy), (hx + 0.06, -0.08), (fx, 0.0)]), body, s * 0.045)
        fxp, fyp = P([(fx, 0.0)])[0]
        ss.ellipse(fxp, fyp, s * 0.045, s * 0.03, fill=dark, ink=ink, w=lw)
    # corpo
    bd = A.spline([(-0.48, -0.32), (-0.3, -0.56 - br), (0.0, -0.64 - br), (0.24, -0.56), (0.36, -0.66),
                   (0.48, -0.62), (0.64, -0.44), (0.6, -0.34), (0.42, -0.24), (0.2, -0.14), (-0.1, -0.12 + br),
                   (-0.4, -0.18)], 8)
    ss.poly(P(bd), fill=body, ink=ink, w=lw)
    # crista e faixa clara
    ss.line(P([(-0.4, -0.38), (-0.2, -0.5), (0.05, -0.54), (0.22, -0.48)]), (*A.mixc(CREST, COLL, xray), a), s * 0.018)
    for k in range(7):   # pintas
        px, py = P([(-0.32 + k * 0.09, -0.36 + 0.04 * math.sin(k * 1.7))])[0]
        ss.circle(px, py, s * (0.022 + 0.008 * (k % 2)), fill=(*A.mixc(SPOT, PLUM_L, xray), a))
    # capacete (casque)
    ss.poly(P(A.spline([(0.3, -0.58), (0.38, -0.72), (0.48, -0.66), (0.5, -0.58)], 6)), fill=dark, ink=ink, w=lw)
    # boca
    mx, my = P([(0.63, -0.42)])[0]
    ss.line(P([(0.63, -0.41), (0.5, -0.38), (0.4, -0.36)]), (*INK, a), max(2, s * 0.007))
    # língua (atrás do focinho saindo da boca)
    tipx, tipy = mx, my
    if tongue > 0.001:
        dx, dy = math.cos(tang) * flip, math.sin(tang)
        tipx = mx + dx * tongue * s; tipy = my + dy * tongue * s
        ss.line([(mx, my), (tipx, tipy)], (*TONGUE_D, a), s * 0.04)
        ss.line([(mx, my), (tipx, tipy)], (*TONGUE, a), s * 0.028)
        ss.ellipse(tipx, tipy, s * 0.05 * tip, s * 0.042 * tip, fill=(*TONGUE, a), ink=ink, w=lw)
        ss.circle(tipx + s * 0.012, tipy - s * 0.012, s * 0.014 * tip, fill=(255, 220, 235, a))
    # olho-torre: cone que gira; pupila aponta para "eye"
    ex, ey = P([(0.47, -0.5)])[0]
    R = s * 0.085 * eye_r
    ss.circle(ex, ey, R, fill=body, ink=ink, w=lw)
    for k in range(3):
        ss.circle(ex, ey, R * (0.85 - k * 0.2), ink=(*dark[:3], a), w=max(1, lw * 0.7))
    pdx = math.cos(eye) * flip * R * 0.45; pdy = math.sin(eye) * R * 0.45
    ss.circle(ex + pdx, ey + pdy, R * 0.34, fill=(*CREST, a))
    ss.circle(ex + pdx, ey + pdy, R * 0.2, fill=(10, 10, 14, a))
    ss.circle(ex + pdx + R * 0.07, ey + pdy - R * 0.08, R * 0.07, fill=(255, 255, 255, a))
    return (mx, my), (tipx, tipy)


# ======================================================================= cenário
def forest_bg():
    def mk():
        img = A.vgrad(W, H, [(0, MIST0), (0.55, MIST1), (1, (90, 150, 120))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(19)
        for k in range(14):   # folhas desfocadas ao fundo
            cx, cy = rng.uniform(-100, W + 100), rng.uniform(0, H)
            r = rng.uniform(120, 260)
            ss.poly(A.ell_pts(cx, cy, r, r * 0.42, rng.uniform(0, 3.1), 30),
                    fill=(*A.mixc(LEAF, MIST1, rng.uniform(0.3, 0.6)), 255))
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(18)))
        return img
    return cached("forest", mk).copy()


def leaf(ss, cx, cy, r, ang, col=LEAF, t=0.0, k=0):
    sw = 0.06 * math.sin(t * 1.4 + k)
    ss.poly(A.ell_pts(cx, cy, r, r * 0.4, ang + sw, 30), fill=col, ink=INK, w=4)
    ss.line([(cx - r * math.cos(ang + sw) * 0.9, cy - r * math.sin(ang + sw) * 0.9),
             (cx + r * math.cos(ang + sw) * 0.9, cy + r * math.sin(ang + sw) * 0.9)], LEAF_D, 4)


def branch(ss, y0, y1, w=60):
    ss.line([(-60, y0), (W + 60, y1)], BRANCH_D, w + 10)
    ss.line([(-60, y0), (W + 60, y1)], BRANCH, w)
    for k in range(8):
        x = 60 + k * 135
        y = lerp(y0, y1, (x + 60) / (W + 120))
        ss.line([(x, y - w * 0.2), (x + 50, y - w * 0.15)], BRANCH_D, 4)


def mist(ss, t, n=30, a=90):
    rng = np.random.default_rng(3)
    for k in range(n):
        x = (rng.uniform(0, W) + 30 * t) % (W + 100) - 50
        y = rng.uniform(0, H) - 12 * t
        ss.circle(x, y % H, rng.uniform(3, 7), fill=(255, 255, 255, a))


def finger(ss, x0, y, length, th):
    """dedo humano deitado vindo da direita; ponta em x0"""
    ss.rrect(x0, y - th / 2, x0 + length, y + th / 2, th / 2, fill=SKIN, ink=INK, w=6)
    ss.rrect(x0 + th * 0.12, y - th * 0.44, x0 + th * 0.9, y + th * 0.06, th * 0.25, fill=NAIL, ink=SKIN_D, w=4)
    for k in range(3):
        xx = x0 + th * 1.6 + k * 16
        ss.line([(xx, y - th * 0.3), (xx + 6, y + th * 0.3)], SKIN_D, 4)


def ruler(ss, x0, x1, y, txt, col=(255, 255, 255)):
    ss.line([(x0, y), (x1, y)], col, 6)
    ss.line([(x0, y - 22), (x0, y + 22)], col, 6); ss.line([(x1, y - 22), (x1, y + 22)], col, 6)
    ss.text(((x0 + x1) / 2, y - 50), txt, 56, "anton", fill=col, stroke=6)


def hook_frame(t, tongue=0.0):
    img = forest_bg()
    ss = SS(W, H, s=2)
    for k, (cx, cy, r, ang) in enumerate([(120, 420, 200, 0.6), (980, 300, 230, -0.5), (900, 1640, 260, 0.3),
                                          (100, 1720, 220, -0.4)]):
        leaf(ss, cx, cy, r, ang, LEAF if k % 2 else LEAF_L, t, k)
    branch(ss, 990, 930, 64)
    # dedo gigante ao lado (8 cm) e o camaleão (5 cm) em cima do galho
    finger(ss, 110, 1450, 1100, 190)
    cs = 560
    chameleon(ss, 520, 955, cs, t=t, eye=0.9 * math.sin(t * 1.6), tongue=tongue + 0.03 * (1 + math.sin(t * 5)),
              tang=0.1)
    ruler(ss, 520 - 0.79 * cs, 520 + 0.64 * cs, 575, "5 cm")
    ruler(ss, 110, 110 + 1.43 * cs * 8 / 5, 1660, "SEU DEDO: 8 cm", col=(255, 236, 200))
    mist(ss, t)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.3)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.015 * math.sin(lt * 0.8), cy=1000, dx=5 * math.sin(lt * 1.1))


# ======================================================================= o grilo a 2 corpos
def cricket(ss, x, y, s, t=0.0, flip=-1):
    P = lambda pts: A.xf(pts, x, y, s, 0, flip)
    lw = max(2, s * 0.012)
    k = 0.02 * math.sin(t * 7)
    # pernas de trás (saltadoras)
    ss.line(P([(-0.1, -0.18), (-0.35, -0.45), (-0.55, 0.0)]), CRICK_D, s * 0.06)
    ss.line(P([(0.15, -0.1), (0.25, 0.0)]), CRICK_D, s * 0.03)
    ss.line(P([(0.3, -0.1), (0.42, 0.0)]), CRICK_D, s * 0.03)
    ss.poly(P(A.ell_pts(0.0, -0.17, 0.42, 0.14, 0, 30)), fill=CRICK, ink=INK, w=lw)
    ss.poly(P(A.ell_pts(0.4, -0.2, 0.12, 0.11, 0, 20)), fill=CRICK_D, ink=INK, w=lw)
    ss.circle(*P([(0.46, -0.24)])[0], s * 0.03, fill=(10, 10, 10))
    # antenas compridas
    ss.line(P([(0.5, -0.26), (0.8, -0.55 + k), (1.1, -0.5 + k)]), CRICK_D, max(2, s * 0.012))
    ss.line(P([(0.48, -0.28), (0.7, -0.68 - k), (0.95, -0.75 - k)]), CRICK_D, max(2, s * 0.012))


def prey(ctx, lt):
    img = forest_bg()
    tm = ctx.wt("mim")
    ss = SS(W, H, s=2)
    leaf(ss, 880, 1000, 230, -0.15, LEAF_L, lt, 1)
    branch(ss, 980, 920, 54)
    cs = 300
    chameleon(ss, 260, 970, cs, t=lt, eye=0.15 * math.sin(lt * 3))
    cricket(ss, 900, 930, 150, lt)
    # régua: 2 corpos
    u = ease(clamp01((lt - tm + 1.6) / 1.2))
    x0 = 260 + 0.63 * cs
    for b in range(2):
        f = clamp01(u * 2 - b)
        if f > 0:
            xa = x0 + b * cs; xb = xa + cs * f
            ss.rrect(xa, 640, xb, 710, 18, fill=(*GOLD, 230), ink=INK, w=5)
            if f > 0.9:
                ss.text(((xa + xb) / 2, 675), f"{b + 1}", 54, "anton", fill=INK)
    ss.text((540, 540), "2 CORPOS", 90, "anton", fill=(255, 255, 255), stroke=8)
    mist(ss, lt, 20)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.12, 1.03, ease(clamp01(lt / 1.2))), cy=900)


# ======================================================================= Visão do Bicho: cada olho num lado
def view_sky(t):
    img = A.vgrad(W, H, [(0, (120, 180, 236)), (1, (210, 236, 250))])
    ss = SS(W, H, s=2)
    for k in range(3):
        ss.ellipse((200 + k * 380 + 40 * t) % 1300 - 100, 400 + k * 160, 190, 60, fill=(255, 255, 255, 220))
    # ave de rapina planando (silhueta), o perigo lá em cima
    bx, by = 540 + 60 * math.sin(t * 0.7), 960
    ss.poly([(bx - 220, by + 20), (bx - 60, by - 10), (bx, by - 30), (bx + 60, by - 10), (bx + 220, by + 20),
             (bx + 50, by + 20), (bx, by + 50), (bx - 50, by + 20)], fill=(40, 40, 50))
    img.alpha_composite(ss.get())
    return img


def view_prey(t, lock=0.0):
    img = forest_bg()
    ss = SS(W, H, s=2)
    leaf(ss, 560, 1050, 330, -0.1, LEAF_L, t, 1)
    cricket(ss, 560, 960, 380, t)
    if lock > 0:
        r = lerp(420, 230, lock)
        ss.circle(600, 860, r, ink=(255, 80, 80), w=8)
        for a0 in range(4):
            ang = a0 * math.pi / 2
            ss.line([(600 + math.cos(ang) * (r - 60), 860 + math.sin(ang) * (r - 60)),
                     (600 + math.cos(ang) * (r + 60), 860 + math.sin(ang) * (r + 60))], (255, 80, 80), 8)
    img.alpha_composite(ss.get())
    return img


def disc(src, r):
    """recorta um círculo de diâmetro 2r do centro da imagem"""
    s = src.resize((int(2 * r * W / H * 1.0), int(2 * r)), Image.LANCZOS) if False else src
    c = s.crop((W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r))
    m = Image.new("L", (2 * r, 2 * r), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    out = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
    out.paste(c, (0, 0), m)
    return out


def vision(ctx, lt):
    tt = ctx.wt("trava")
    img = A.vgrad(W, H, [(0, (30, 70, 56)), (1, (12, 36, 30))])
    lock = ease(clamp01((lt - tt + 0.2) / 0.7))
    r = 245
    d1 = disc(view_sky(lt), r); d2 = disc(view_prey(lt, lock), r)
    img.alpha_composite(d1, (280 - r, 730 - r))
    img.alpha_composite(d2, (800 - r, 730 - r))
    ss = SS(W, H, s=2)
    ss.circle(280, 730, r, ink=(255, 255, 255), w=10)
    ss.circle(800, 730, r, ink=(255, 255, 255), w=10)
    ss.text((280, 730 + r + 50), "OLHO 1: CÉU", 56, "anton", fill=(255, 255, 255), stroke=6)
    ss.text((800, 730 + r + 50), "OLHO 2: GRILO", 56, "anton", fill=GOLD, stroke=6)
    # cabeça do camaleão embaixo (POV na borda) com os 2 olhos apontando para lados diferentes
    a1 = -2.2 + 0.25 * math.sin(lt * 2.3)
    a2 = lerp(0.3 + 0.6 * math.sin(lt * 1.7), -0.5, lock)
    for k, (ex, ang) in enumerate([(300, a1), (780, a2)]):
        ey = 1760
        ss.circle(ex, ey, 130, fill=BODY, ink=INK, w=6)
        for j in range(3):
            ss.circle(ex, ey, 130 * (0.82 - j * 0.2), ink=BODY_D, w=4)
        px, py = ex + math.cos(ang) * 60, ey + math.sin(ang) * 60
        ss.circle(px, py, 44, fill=CREST); ss.circle(px, py, 26, fill=(10, 10, 14))
        ss.circle(px + 8, py - 10, 8, fill=(255, 255, 255))
    ss.poly([(300, 1880), (540, 1840), (780, 1880), (780, 1920), (300, 1920)], fill=BODY_D)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.1, 1.02, ease(clamp01(lt / 0.8))), cy=1000)


# ======================================================================= raio-X: estilingue
def xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, PLUM_L), (1, PLUM)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (110, 60, 108, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (110, 60, 108, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("xray", mk).copy()


def sling(ctx, lt):
    img = xray_bg()
    tl = ctx.wt("língua")
    ss = SS(W, H, s=2)
    pull = ease(clamp01((lt - tl + 0.6) / (ctx.dur - tl + 0.4)))
    # cabeça em raio-X à esquerda, língua recolhida dentro (encurtando e engrossando)
    chameleon(ss, 330, 900, 820, t=lt, xray=1.0, eye=0.0)
    tx0, ty0 = 330 + 0.6 * 820, 900 - 0.4 * 820
    ln = lerp(240, 170, pull)
    ss.line([(tx0 - ln, ty0 + 30), (tx0 - 20, ty0 + 10)], TONGUE, lerp(34, 50, pull))
    ss.line([(tx0 - ln - 120, ty0 + 60), (tx0 - ln, ty0 + 30)], BONE, 14)
    # estilingue à direita sendo puxado
    sx, sy = 780, 1380
    ss.line([(sx, sy + 280), (sx, sy + 60)], BRANCH, 34)
    ss.line([(sx, sy + 60), (sx - 120, sy - 140)], BRANCH, 30)
    ss.line([(sx, sy + 60), (sx + 120, sy - 140)], BRANCH, 30)
    py = sy - 140 + lerp(0, 300, pull)
    ss.line([(sx - 120, sy - 140), (sx, py)], COLL, 12)
    ss.line([(sx + 120, sy - 140), (sx, py)], COLL, 12)
    ss.circle(sx, py, 34, fill=TONGUE, ink=INK, w=5)
    A.arrow(ss, sx + 200, sy - 100, sx + 200, sy - 100 + 260 * pull + 1, GOLD, w=22)
    ss.text((540, 1820), "CARREGANDO…", 72, "anton", fill=GOLD, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.05 * pull, cy=1100)


# ======================================================================= molas de colágeno em volta do osso
def springs(ctx, lt):
    img = xray_bg()
    te = ctx.wt("esticadas")
    ss = SS(W, H, s=2)
    st = ease(clamp01((lt - te + 1.8) / 1.8))
    y = 980
    # osso (processo entoglosso)
    ss.rrect(80, y - 40, 1000, y + 40, 40, fill=BONE, ink=INK, w=5)
    ss.text((540, y + 120), "OSSO", 56, "anton", fill=BONE, stroke=6)
    # molas (bainhas): 3 camadas de bobina em volta do osso, esticando para a direita
    L = lerp(420, 880, st)
    for j, amp in enumerate((120, 170, 220)):
        pts = []
        n = 14
        for k in range(n * 16 + 1):
            f = k / (n * 16)
            pts.append((100 + f * L, y + amp * math.sin(f * n * 2 * math.pi + j)))
        ss.line(pts, (*A.mixc(COLL, (255, 90, 170), st), 255 - j * 40), 7 - j)
    # músculo (anel coral) apertando por fora
    sq = 1 - 0.25 * st * (0.6 + 0.4 * math.sin(lt * 8))
    ss.ellipse(lerp(300, 220, st), y, 90, 300 * sq, ink=MUSC, w=26)
    ss.text((lerp(300, 220, st), y - 380), "MÚSCULO", 52, "anton", fill=MUSC, stroke=6)
    A.arrow(ss, 140 + L - 120, y - 300, 140 + L + 40, y - 300, GOLD, w=26)
    ss.text((540, 1500), "MOLAS DE COLÁGENO", 70, "anton", fill=COLL, stroke=7)
    ss.text((540, 1590), f"energia guardada: {int(100 * st)}%", 52, "mont-Black", fill=GOLD, stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.1, 1.0, ease(clamp01(lt / 1.0))), cy=1000, dx=-6 * st * math.sin(lt * 30))


# ======================================================================= o tiro
def shot(ctx, lt):
    img = forest_bg()
    ts = ctx.wt("solto"); tg = ctx.wt("gravidade")
    ss = SS(W, H, s=2)
    branch(ss, 980, 930, 54)
    leaf(ss, 900, 1010, 210, -0.15, LEAF_L, lt, 1)
    u = clamp01((lt - ts) / 0.25)
    out = ease(u)
    cs = 300
    (mx, my), (tx, ty) = chameleon(ss, 270, 970, cs, t=lt, eye=0.2, tongue=out * 1.9, tang=0.03)
    cricket(ss, 900, 960, 150, lt)
    if 0 < u < 1 or (lt - ts) < 0.6:
        A.speed_lines(ss, lt, 26, 540, 800, 300, 900, (255, 255, 255, 160), w=4, seed=2, speed=3)
    if lt > tg - 0.6:
        g = ease(clamp01((lt - tg + 0.6) / 0.4))
        ss.text((540, 1480), "264 G", int(lerp(120, 230, g)), "anton", fill=GOLD, stroke=12)
        ss.text((540, 1640), "264 × a gravidade", 54, "mont-Black", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    shake = 14 * max(0.0, 1 - abs(lt - ts - 0.2) * 4)
    return A.cam(img, zoom=1.04 + 0.05 * out, cy=1000, dx=shake * math.sin(lt * 60), dy=shake * math.cos(lt * 50))


# ======================================================================= astronauta 3 G × língua 264 G
def astro(ctx, lt):
    img = A.vgrad(W, H, [(0, (20, 30, 70)), (1, (60, 40, 90))])
    tt = ctx.wt("três")
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(7)
    for k in range(60):
        ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), fill=(255, 255, 255, 180))
    base = 1650
    # barra do astronauta (3 G) — curtinha
    u3 = ease(clamp01((lt - tt + 0.8) / 0.6))
    h3 = 3 / 264 * 4200 * u3 + 6
    ss.rect(220, base - h3, 420, base, (120, 190, 255, 255))
    ss.text((320, base - h3 - 60), "3 G", 70, "anton", fill=(200, 230, 255), stroke=7)
    # foguete pequeno com astronauta
    rx, ry = 320, base + 120
    ss.poly([(rx - 40, ry), (rx, ry - 120), (rx + 40, ry), (rx + 40, ry + 60), (rx - 40, ry + 60)],
            fill=(235, 235, 245), ink=INK, w=4)
    ss.circle(rx, ry - 30, 16, fill=(120, 190, 255), ink=INK, w=3)
    # barra da língua (264 G) — sai pelo topo
    h264 = lerp(0, 2200, ease(clamp01(lt / 0.9)))
    ss.rect(640, base - h264, 860, base, (*TONGUE, 255))
    ss.text((750, 760), "264 G", 110, "anton", fill=GOLD, stroke=10)
    ss.text((750, 860), "LÍNGUA", 60, "anton", fill=TONGUE, stroke=6)
    ss.text((320, base + 230), "ASTRONAUTA", 50, "anton", fill=(200, 230, 255), stroke=5)
    ss.text((750, base + 120), "CAMALEÃO", 50, "anton", fill=TONGUE, stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.0, ease(clamp01(lt / 1.0))), cy=1100)


# ======================================================================= a ponta gruda e volta
def grip(ctx, lt):
    img = forest_bg()
    tg = ctx.wt("gruda"); tv = ctx.wt("volta")
    ss = SS(W, H, s=2)
    leaf(ss, 640, 1200, 420, -0.12, LEAF_L, lt, 1)
    back = ease(clamp01((lt - tv + 0.1) / 0.9))
    hit = ease(clamp01((lt - tg + 0.5) / 0.3))
    cx = lerp(640, -300, back); cy = 1080 - 40 * back
    cricket(ss, cx, cy, 420, lt * (1 - back))
    # língua grossa vindo da esquerda até a ponta (macro)
    tipx = lerp(-200, cx + 140, hit) if back == 0 else cx + 140
    ss.line([(-100, 1000), (tipx, cy - 70)], TONGUE_D, 90)
    ss.line([(-100, 1000), (tipx, cy - 70)], TONGUE, 70)
    ss.ellipse(tipx, cy - 70, 120 * (1 + 0.2 * hit * (1 - back)), 100, fill=TONGUE, ink=INK, w=6)
    if hit > 0.5:   # saliva grossa (gotas e fios)
        for k in range(6):
            a = -1.2 + k * 0.5
            x1, y1 = tipx + math.cos(a) * 130, cy - 70 + math.sin(a) * 110
            ss.line([(tipx + math.cos(a) * 90, cy - 70 + math.sin(a) * 80), (x1, y1 + 30 * math.sin(lt * 4 + k))],
                    (255, 220, 240, 220), 8)
            ss.circle(x1, y1 + 30 * math.sin(lt * 4 + k), 12, fill=(255, 230, 245, 230))
    ms = min(20, int(20 * clamp01(lt / max(0.1, tv))))
    ss.rrect(330, 540, 750, 680, 30, fill=(20, 20, 30, 200), ink=GOLD, w=6)
    ss.text((540, 610), f"0,{ms:03d} s", 90, "anton", fill=GOLD)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.05 + 0.04 * hit, cy=1050, dx=-40 * back)


# ======================================================================= loop: quanto menor, mais forte → início
def lineup(lt, tm):
    img = A.vgrad(W, H, [(0, MIST0), (1, MIST1)])
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tm + 0.3) / 0.8))
    for k, (x, y, s, txt) in enumerate([(380, 920, 300, "GRANDE"), (330, 1500, 200, "MÉDIO"), (760, 1500, 110, "EU")]):
        ss.line([(x - s * 0.9, y + 4), (x + s, y + 4)], BRANCH, 26)
        f = clamp01(u * 1.6 - k * 0.3)
        chameleon(ss, x - s * 0.1, y, s, t=lt, eye=0.0, tongue=f * (0.6 + 0.5 * k), tang=0.0)
        ss.text((x, y + 80), txt, 54, "anton", fill=GOLD if k == 2 else INK, stroke=6 if k == 2 else 0)
    ss.text((540, 620), "MENOR = TIRO MAIS FORTE", 64, "anton", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return img


def loop(ctx, lt):
    tm = ctx.wt("menor")
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - (ctx.dur - 1.2)) / 1.0))
    hk = A.cam(hook_frame(tr), zoom=1.05 + 0.015 * math.sin(tr * 0.8), cy=1000, dx=5 * math.sin(tr * 1.1))
    if k >= 1:
        return hk
    a = A.cam(lineup(lt, tm), zoom=1.02 + 0.03 * lt / max(1, ctx.dur), cy=1000)
    if k <= 0:
        return a
    return Image.blend(a.convert("RGBA"), hk.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    img = forest_bg()
    ss = SS(W, H, s=2)
    for k, (cx, cy, r, ang) in enumerate([(120, 420, 200, 0.6), (980, 300, 230, -0.5), (900, 1640, 260, 0.3)]):
        leaf(ss, cx, cy, r, ang, LEAF if k % 2 else LEAF_L, 0.5, k)
    branch(ss, 1330, 1260, 64)
    cricket(ss, 960, 1180, 150, 0.5)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900)
    w, h = int(s * 1.5), int(s * 0.95)
    ss = SS(w, h, s=2)
    chameleon(ss, s * 0.8, h * 0.9, s, t=0.6, eye=-0.2, eye_r=1.35, tongue=0.06, tang=0.15, tip=1.1)
    return ss.get()
