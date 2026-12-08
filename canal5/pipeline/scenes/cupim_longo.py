"""Longo ORIGINAL 09/12/2026 — "E se você fosse um cupim?" (16:9, 1920x1080, modo horizontal do motor).

Paleta: savana de fim de tarde (céu pêssego, terra vermelho-tijolo, torre ocre), túneis por dentro em chocolate com
luz âmbar, raio-X café (ar verde, quente vermelho, frio azul), noite azul-petróleo, fungo branco-marfim, cristais
azul-cobalto. Reaproveita o cupim, a torre e o corte da torre de scenes/cupim.py (Dia 10B).

Sistemas (cada um com uma Visão do Bicho): 1 quem sou eu (cheiro: trilhas âmbar) · 2 a obra sem planta (umidade:
bolha azul-esverdeada) · 3 a fazenda de fungos (calor e frio: mapa de temperatura) · 4 a torre que respira (o ar
velho: gás carbônico em nuvens cinza-oliva) · 5 o ataque (tremor: anéis pelo chão) · 6 a rainha (payoff: 1 ovo a
cada 4 s). Uma função por tipo de cena; o "v" no script.json escolhe a variação.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached
from scenes.cupim import termite, mound, mound_xray, mound_pts, TBODY, THEAD, TDARK, MOUND, MOUND_D, MOUND_L, HOT, COLD, AIR

YEL = (255, 222, 40); OLD = (150, 156, 110); AMBER = (255, 176, 60)
SKY0 = (255, 168, 112); SKY1 = (255, 218, 172); SOIL = (172, 72, 42); SOIL_D = (106, 40, 24)
TUN0 = (78, 44, 28); TUN1 = (40, 22, 14); TUNL = (120, 70, 44)
NIGHT0 = (14, 42, 62); NIGHT1 = (6, 18, 30)
FUNG = (250, 244, 228); COMB = (150, 104, 66); COMB_D = (100, 64, 38)
COBALT = (40, 110, 255); ANT = (30, 24, 26)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def V(ctx):
    return ctx.p.get("v", 0)


def U(ctx, lt, a=0.0, d=0.6):
    return ease(clamp01((lt - a) / d))


# ======================================================================= fundos e utilidades
def savanna():
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.66, SKY1), (0.67, (200, 100, 56)), (1, SOIL_D)])
        A.paste_c(im, A.glow(500, (255, 240, 200), 150), W * 0.78, H * 0.55)
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(21)
        for k in range(7):
            x = rng.uniform(0, W); y = H * 0.67
            ss.line([(x, y), (x + 8, y - 70)], (100, 54, 50), 7)
            ss.ellipse(x + 8, y - 78, 70, 18, fill=(116, 62, 58))
        for k in range(160):
            ss.circle(rng.uniform(0, W), rng.uniform(H * 0.7, H), rng.uniform(2, 7), fill=(*SOIL, 170))
        im.alpha_composite(ss.get())
        return im
    return cached("cl_sav", mk).copy()


def night():
    def mk():
        im = A.vgrad(W, H, [(0, NIGHT0), (0.66, (30, 70, 90)), (0.67, (50, 40, 44)), (1, (24, 18, 20))])
        A.paste_c(im, A.glow(160, (255, 244, 210), 200), W * 0.82, H * 0.18)
        ss = SS(W, H, s=1)
        ss.circle(W * 0.82, H * 0.18, 50, fill=(255, 246, 220))
        rng = np.random.default_rng(5)
        for k in range(90): ss.circle(rng.uniform(0, W), rng.uniform(0, H * 0.6), rng.uniform(1, 2.5), fill=(255, 255, 255, 200))
        im.alpha_composite(ss.get())
        return im
    return cached("cl_night", mk).copy()


def tunnel():
    """por dentro da terra: túneis em corte, luz âmbar"""
    def mk():
        im = A.vgrad(W, H, [(0, TUN0), (1, TUN1)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(9)
        for k in range(260):
            ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 8), fill=(*TUNL, 120))
        # galerias
        for y, a in ((330, 0.0), (700, 1.4)):
            pts = [(x, y + 60 * math.sin(x / 260 + a)) for x in range(-40, W + 60, 40)]
            ss.line(pts, (24, 12, 8), 150)
            ss.line([(x, yy - 48) for x, yy in pts], (*TUNL, 160), 6)
        im.alpha_composite(ss.get())
        A.paste_c(im, A.glow(700, AMBER, 60), W * 0.5, H * 0.45)
        return im
    return cached("cl_tun", mk).copy()


def xbg():
    def mk():
        im = A.vgrad(W, H, [(0, (52, 32, 24)), (1, (22, 13, 9))])
        ss = SS(W, H, s=1)
        for x in range(0, W, 64): ss.line([(x, 0), (x, H)], (100, 66, 44, 70), 1)
        for y in range(0, H, 64): ss.line([(0, y), (W, y)], (100, 66, 44, 70), 1)
        im.alpha_composite(ss.get()); return im
    return cached("cl_x", mk).copy()


def dark():
    return Image.new("RGBA", (W, H), (8, 6, 8, 255))


def caption_safe(img):
    img.alpha_composite(cached("cl_cs", lambda: A.vgrad(W, H, [(0, (0, 0, 0, 0)), (0.72, (0, 0, 0, 0)), (1, (0, 0, 0, 120))])))
    return img


def drift_cam(img, lt, z=1.03, amp=10):
    return A.cam(img, zoom=z + 0.015 * math.sin(lt * 0.35), dx=amp * math.sin(lt * 0.27), dy=amp * 0.5 * math.sin(lt * 0.31))


def big_text(ss, x, y, txt, size, col=(255, 255, 255), anchor="mm"):
    ss.text((x, y), txt, max(1, int(size)), "anton", fill=col, anchor=anchor, stroke=max(6, int(size) // 14))


def fin(img, lt, z=1.03, amp=10):
    return caption_safe(drift_cam(A.vignette(img, 0.35), lt, z, amp))


def walkers(ss, t, n, y0, y1, s=26, seed=0, speed=60, dirx=1, col=None):
    rng = np.random.default_rng(seed)
    for k in range(n):
        y = rng.uniform(y0, y1); ph = rng.uniform(0, W + 200)
        x = (ph + dirx * t * speed * rng.uniform(0.7, 1.3)) % (W + 200) - 100
        termite(ss, x, y, s * rng.uniform(0.8, 1.2), t=t + k, flip=dirx)


# ======================================================================= outros bichos
def soldier(ss, x, y, s, t=0.0, flip=1, bang=0.0, ang=0.0):
    """soldado: cabeça grande escura e mandíbulas em tesoura (origem = tórax)"""
    P = lambda pts: A.xf(pts, x, y + bang * s * 0.25, s, ang, flip)
    iw = max(2, s * 0.06)
    for k in range(3):
        bx = -0.3 + k * 0.35
        ss.line(P([(bx, 0.15), (bx + 0.25, 0.55), (bx + 0.1, 0.85)]), TDARK, max(2, s * 0.07))
    ss.poly(P(A.ell_pts(-1.0, 0.0, 0.85, 0.42, 0)), fill=TBODY, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0, 0, 0.36, 0.3, 0)), fill=TBODY, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0.85, -0.05, 0.62, 0.45, 0)), fill=(196, 110, 30), ink=INK, w=iw)
    op = 0.12 + 0.1 * math.sin(t * 5)
    for sgn in (-1, 1):
        ss.poly(P([(1.35, -0.05 + sgn * 0.08), (1.95, -0.05 + sgn * (0.18 + op)), (2.1, -0.05 + sgn * 0.02),
                   (1.4, -0.05 + sgn * 0.02)]), fill=(90, 40, 14), ink=INK, w=iw * 0.6)
    for k in range(2):
        ss.line(P([(1.0, -0.45), (1.3 + k * 0.1, -0.85), (1.6 + k * 0.1, -0.9)]), TDARK, max(2, s * 0.045))


def ant(ss, x, y, s, t=0.0, flip=1):
    P = lambda pts: A.xf(pts, x, y, s, 0, flip)
    for k in range(3):
        sw = 0.18 * math.sin(t * 14 + k * 2)
        ss.line(P([(-0.2 + k * 0.25, 0.1), (-0.1 + k * 0.3 + sw, 0.55), (-0.25 + k * 0.3 + sw, 0.8)]), ANT, max(2, s * 0.07))
    ss.poly(P(A.ell_pts(-0.85, -0.05, 0.5, 0.36, 0.2)), fill=ANT, ink=INK, w=2)
    ss.poly(P(A.ell_pts(0.0, -0.05, 0.36, 0.16, 0)), fill=ANT, ink=INK, w=2)
    ss.poly(P(A.ell_pts(0.6, -0.15, 0.3, 0.26, 0)), fill=ANT, ink=INK, w=2)
    ss.circle(*P([(0.72, -0.22)])[0], max(2, s * 0.06), fill=(255, 255, 255))
    ss.line(P([(0.75, -0.35), (1.0, -0.75), (1.3, -0.6)]), ANT, max(2, s * 0.05))
    ss.poly(P([(0.85, -0.1), (1.15, 0.0), (0.9, 0.08)]), fill=ANT)


def roach_sprite(ss, x, y, s, t=0.0):
    P = lambda pts: A.xf(pts, x, y, s)
    for k in range(3):
        sw = 0.1 * math.sin(t * 8 + k)
        ss.line(P([(-0.4 + k * 0.4, 0.2), (-0.3 + k * 0.45 + sw, 0.6), (-0.5 + k * 0.5 + sw, 0.85)]), (90, 50, 30), max(2, s * 0.05))
    ss.poly(P(A.ell_pts(-0.1, 0, 1.15, 0.42, 0)), fill=(150, 80, 40), ink=INK, w=max(2, s * 0.04))
    ss.line(P([(-0.1, -0.4), (-0.1, 0.4)]), (110, 56, 28), max(2, s * 0.03))
    ss.poly(P(A.ell_pts(0.95, -0.02, 0.28, 0.3, 0)), fill=(196, 140, 80), ink=INK, w=max(2, s * 0.04))
    for k in range(2):
        ss.line(P([(1.1, -0.15), (1.7, -0.7 - k * 0.2 + 0.05 * math.sin(t * 3)), (2.3, -0.6 - k * 0.3)]), (90, 50, 30), max(2, s * 0.025))


def alate(ss, x, y, s, t=0.0, wings=1.0, flip=1):
    P = lambda pts: A.xf(pts, x, y, s, 0, flip)
    if wings > 0.02:
        fl = 0.25 * math.sin(t * 30)
        for k in range(2):
            ss.poly(P([(0.0, -0.2), (-2.6, -0.6 - k * 0.35 - fl), (-2.8, -0.2 - k * 0.3 - fl), (-0.2, 0.0)]),
                    fill=(230, 220, 200, int(150 * wings)), ink=(160, 140, 110, int(200 * wings)), w=2)
    ss.poly(P(A.ell_pts(-0.8, 0.0, 0.8, 0.36, 0)), fill=(120, 74, 40), ink=INK, w=2)
    ss.poly(P(A.ell_pts(0, 0, 0.34, 0.28, 0)), fill=(110, 64, 34), ink=INK, w=2)
    ss.poly(P(A.ell_pts(0.55, -0.02, 0.32, 0.28, 0)), fill=(90, 50, 26), ink=INK, w=2)
    ss.circle(*P([(0.66, -0.1)])[0], max(2, s * 0.09), fill=(20, 14, 14))
    ss.line(P([(0.75, -0.2), (1.1, -0.55), (1.4, -0.6)]), (90, 50, 26), max(2, s * 0.04))


def queen(ss, x, y, s, t=0.0, grow=1.0):
    """rainha: cabeça e tórax de cupim + barriga enorme listrada (origem = tórax)"""
    P = lambda pts: A.xf(pts, x, y, s)
    L = lerp(0.9, 6.0, grow); R = lerp(0.42, 1.7, grow)
    br = 1 + 0.02 * math.sin(t * 2)
    ss.poly(P(A.ell_pts(-0.3 - L, 0.0, L * br, R * br, 0, 60)), fill=(250, 238, 214), ink=INK, w=max(2, s * 0.05))
    n = int(4 + 10 * grow)
    for k in range(n):
        u = (k + 0.5) / n
        xx = -0.3 - 2 * L * u + L * 0.0
        xx = -0.3 - L + (u * 2 - 1) * L * 0.92
        hh = R * math.sqrt(max(0, 1 - ((xx + 0.3 + L) / L) ** 2)) * 0.96
        ss.line(P([(xx, -hh), (xx, hh)]), (176, 120, 70), max(2, s * 0.09))
    ss.poly(P(A.ell_pts(0.1, 0, 0.36, 0.3, 0)), fill=(176, 112, 50), ink=INK, w=max(2, s * 0.05))
    ss.poly(P(A.ell_pts(0.7, -0.02, 0.34, 0.3, 0)), fill=(150, 90, 34), ink=INK, w=max(2, s * 0.05))
    for k in range(2):
        ss.line(P([(0.9, -0.2), (1.2 + k * 0.1, -0.6 + 0.06 * math.sin(t * 3 + k)), (1.5 + k * 0.1, -0.7)]), TDARK, max(2, s * 0.045))


def mushroom(ss, x, y, h, u=1.0):
    if u <= 0: return
    hh = h * u
    ss.poly([(x - h * 0.06, y), (x + h * 0.06, y), (x + h * 0.04, y - hh), (x - h * 0.04, y - hh)], fill=(246, 238, 220), ink=INK, w=4)
    cr = h * 0.42 * u
    ss.poly(A.ell_pts(x, y - hh, cr, cr * 0.42, 0, 40, math.pi, 2 * math.pi) + [(x + cr, y - hh), (x - cr, y - hh)],
            fill=(214, 186, 150), ink=INK, w=4)
    ss.circle(x, y - hh - cr * 0.38, cr * 0.14, fill=(150, 100, 60))


def comb(ss, cx, cy, rx, ry, seed=3, nod=0.0, t=0.0):
    ss.ellipse(cx, cy, rx, ry, fill=COMB, ink=INK, w=5)
    rng = np.random.default_rng(seed)
    for k in range(int(rx * ry / 1400)):
        a = rng.uniform(0, 2 * math.pi); r = math.sqrt(rng.uniform(0, 0.9))
        x = cx + math.cos(a) * rx * r; y = cy + math.sin(a) * ry * r
        ss.ellipse(x, y, rng.uniform(8, 22), rng.uniform(6, 16), fill=COMB_D)
    if nod > 0:
        rng = np.random.default_rng(seed + 1)
        for k in range(int(40 * nod)):
            a = rng.uniform(0, 2 * math.pi); r = math.sqrt(rng.uniform(0, 0.85))
            ss.circle(cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r, 9 + 2 * math.sin(t * 2 + k), fill=FUNG, ink=INK, w=2)


# ======================================================================= abertura
def hook_frame(t):
    img = savanna()
    ss = SS(W, H, s=2)
    mound(ss, 1180, 860, 820, 620)
    rx = 1580
    ss.line([(rx, 860), (rx, 40)], (255, 255, 255), 6)
    for k in range(5): ss.line([(rx - 18, 860 - k * 205), (rx + 18, 860 - k * 205)], (255, 255, 255), 6)
    big_text(ss, rx + 80, 450, "2 m", 70, YEL)
    termite(ss, 470 + 30 * math.sin(t * 0.6), 820, 120, t=t, walk=1.0)
    ss.circle(470 + 30 * math.sin(t * 0.6), 820, 260, ink=(*YEL, 200), w=6)
    img.alpha_composite(ss.get())
    return caption_safe(A.vignette(img, 0.35))


def hook(ctx, lt):
    u = clamp01(lt / ctx.dur)
    return A.cam(hook_frame(lt), zoom=1.12 - 0.08 * ease(u), dx=-40 * u, cy=700)


def title(ctx, lt):
    v = V(ctx)
    img = savanna() if v == 0 else night()
    ss = SS(W, H, s=2)
    mound(ss, 960 + (300 if v else -500), 860, 600, 460)
    walkers(ss, lt, 8, 900, 1000, s=22, seed=4 + v)
    u = A.back(clamp01(lt / 0.5))
    if v == 0:
        ss.rrect(W / 2 - 560, 200, W / 2 + 560, 520, 40, fill=(60, 26, 14, 200), ink=YEL, w=6)
        big_text(ss, W / 2, 290, "UM DIA NA PELE DE", 70 * u)
        big_text(ss, W / 2, 420, "UM CUPIM", 150 * u, YEL)
    else:
        icons = ["CONSTRUIR", "PLANTAR", "RESPIRAR", "DEFENDER", "RAINHA"]
        for k, ic in enumerate(icons):
            a = clamp01((lt - 0.4 * k) / 0.4)
            if a <= 0: continue
            x = 240 + k * 360
            ss.circle(x, 380, 140 * A.back(a), fill=(20, 30, 40, 210), ink=YEL if k < 4 else (255, 120, 90), w=6)
            big_text(ss, x, 380, ic, 40 * a + 1, YEL if k < 4 else (255, 150, 120))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def chapter(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    u = A.back(clamp01(lt / 0.45))
    ss.circle(W / 2, 380, 150 * u + 1, fill=YEL, ink=INK, w=8)
    ss.text((W / 2, 380), ctx.p.get("num", "1"), int(190 * u) + 1, "anton", fill=INK)
    big_text(ss, W / 2, 640, ctx.p.get("title", ""), 110 * clamp01((lt - 0.2) / 0.4) + 1)
    walkers(ss, lt, 10, 830, 960, s=24, seed=31)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= 1 · quem sou eu
def body(ctx, lt):
    img = tunnel()
    ss = SS(W, H, s=2)
    x = 900 + 20 * math.sin(lt * 0.5)
    termite(ss, x, 520, 260, t=lt, walk=0.4)
    u = U(ctx, lt, 0.4)
    x0, x1 = x - 260 * 2.05, x + 260 * 1.45
    ss.line([(x0, 240), (lerp(x0, x1, u), 240)], (255, 255, 255), 6)
    for xx in (x0, lerp(x0, x1, u)): ss.line([(xx, 220), (xx, 260)], (255, 255, 255), 6)
    if u > 0.9: big_text(ss, (x0 + x1) / 2, 190, "5 mm", 60, YEL)
    tf = ctx.wt("formigas")
    g = U(ctx, lt, tf - 0.3, 0.4)
    if g > 0:
        ant(ss, 1600, 560, 110 * g, t=lt)
        ss.line([(1480, 420), (1740, 700)], (230, 60, 50), 16); ss.line([(1740, 420), (1480, 700)], (230, 60, 50), 16)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def roach(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    if v == 0:
        u = U(ctx, lt, ctx.wt("baratas") - 0.3)
        roach_sprite(ss, 560, 470, 200, lt)
        termite(ss, 1360, 480, 150, t=lt, walk=0.5)
        if u > 0:
            ss.line([(820, 470), (lerp(820, 1070, u), 470)], YEL, 10)
            big_text(ss, 945, 400, "PARENTES", 56 * u + 1, YEL)
        g = U(ctx, lt, ctx.wt("2007") - 0.3)
        if g > 0:
            for k in range(14):   # fita de DNA
                xx = 560 + k * 60; ph = lt * 2 + k * 0.6
                ss.circle(xx, 760 + 40 * math.sin(ph), 10, fill=(90, 200, 255))
                ss.circle(xx, 760 - 40 * math.sin(ph), 10, fill=(255, 120, 90))
            big_text(ss, 1500, 760, "2007", 90 * g, YEL)
    else:
        u = U(ctx, lt, 0.2, 1.4)
        roach_sprite(ss, lerp(560, 760, u), 480, lerp(200, 120, u), lt)
        for k in range(5):
            a = U(ctx, lt, 0.5 + 0.25 * k, 0.4)
            if a > 0: termite(ss, 1100 + (k % 3) * 220, 360 + (k // 3) * 260 + (k % 2) * 40, 90 * a, t=lt + k, walk=0.5)
        big_text(ss, 1320, 180, "FAMÍLIA", 90 * U(ctx, lt, ctx.wt("família") - 0.2, 0.3), YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)




def castes(ctx, lt):
    v = V(ctx)
    img = tunnel()
    ss = SS(W, H, s=2)
    if v == 0:
        for k in range(4):
            x = 380 + k * 400
            termite(ss, x, 520 + 20 * math.sin(lt + k), 120, t=lt + k, walk=0.8)
            labels = ["CAVA", "CONSTRÓI", "CUIDA", "BUSCA"]
            a = U(ctx, lt, ctx.beat_t(1) + 0.6 * k, 0.4)
            if a > 0: big_text(ss, x, 330, labels[k], 54 * a, YEL)
    else:
        soldier(ss, 700, 480, 170, t=lt)
        a = U(ctx, lt, ctx.wt("rainha") - 0.4)
        if a > 0:
            ss.ellipse(1450, 520, 360 * a, 220 * a, fill=(60, 34, 22), ink=AMBER, w=6)
            queen(ss, 1560, 520, 50 * a, t=lt, grow=0.8)
            termite(ss, 1640, 600, 40 * a, t=lt, walk=0.2)
            big_text(ss, 1450, 230, "REI E RAINHA", 60 * a, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def blind(ctx, lt):
    u = U(ctx, lt, 0.2, 1.6)
    img = Image.blend(tunnel(), dark(), u)
    ss = SS(W, H, s=2)
    termite(ss, 960, 520, 200, t=lt, walk=0.2)
    ex, ey = 960 + 200 * 0.7, 520 - 200 * 0.05
    ss.circle(ex, ey, 60, ink=(230, 60, 50), w=8); ss.line([(ex - 40, ey + 40), (ex + 40, ey - 40)], (230, 60, 50), 8)
    big_text(ss, 960, 200, "SEM OLHOS", 80 * U(ctx, lt, 0.4, 0.4), (255, 255, 255))
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.02, 4)


def smell(ctx, lt):
    v = V(ctx)
    img = dark()
    ss = SS(W, H, s=2)
    # trilhas de cheiro âmbar no breu
    trails = [[(x, 600 + 140 * math.sin(x / 300)) for x in range(-50, W + 60, 30)],
              [(x, 330 + 90 * math.sin(x / 220 + 2)) for x in range(-50, W + 60, 30)]]
    for k, tr in enumerate(trails):
        strength = 1.0 if (v == 1 or k == 0) else U(ctx, lt, 1.5, 1.0)
        n = int(len(tr) * (U(ctx, lt, 0, 2.0) if v == 0 and k == 0 else 1))
        if n > 1:
            ss.line(tr[:n], (*AMBER, int(60 * strength)), 46)
            ss.line(tr[:n], (*AMBER, int(200 * strength)), 10)
        for j in range(12):
            f = (lt * 0.15 + j / 12) % 1
            i = int(f * (len(tr) - 1))
            ss.circle(*tr[i], 8, fill=(255, 220, 140, int(220 * strength)))
    if v == 1:  # irmãos seguindo a trilha
        tr = trails[0]
        for j in range(int(3 + 9 * U(ctx, lt, ctx.wt("vem") - 1.5, 1.5))):
            f = (lt * 0.06 + j / 12) % 1
            i = int(f * (len(tr) - 2)); p0, p1 = tr[i], tr[i + 1]
            ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
            termite(ss, p0[0], p0[1] - 10, 30, t=lt + j, ang=ang)
    # antenas na borda (POV)
    for side in (-1, 1):
        wob = 30 * math.sin(lt * 3 + side)
        ss.line([(960 + side * 200, H + 40), (960 + side * 380, 820 + wob), (960 + side * 520, 700 + wob)], TDARK, 18)
        for j in range(5):
            ss.circle(lerp(960 + side * 380, 960 + side * 520, j / 4), lerp(820 + wob, 700 + wob, j / 4), 14, fill=TDARK)
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.03, 6)


def crowd(ctx, lt):
    img = tunnel()
    ss = SS(W, H, s=2)
    walkers(ss, lt, 46, 160, 940, s=22, seed=12, speed=70)
    walkers(ss, lt, 30, 160, 940, s=22, seed=13, speed=60, dirx=-1)
    n = int(lerp(1, 1000000, ease(U(ctx, lt, 0.2, max(0.5, ctx.wt("milhão")))) ))
    ss.rrect(W / 2 - 420, 360, W / 2 + 420, 560, 30, fill=(30, 16, 10, 220), ink=YEL, w=5)
    big_text(ss, W / 2, 460, f"{n:,}".replace(",", "."), 120, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 2 · a obra
def build(ctx, lt):
    v = V(ctx)
    img = tunnel() if v == 0 else savanna()
    ss = SS(W, H, s=2)
    if v == 0:
        termite(ss, 760, 560, 240, t=lt, walk=0.1)
        u = U(ctx, lt, ctx.wt("bolinha") - 1.2, 1.2)
        bx, by = 760 + 240 * 1.3, 560 + 30
        ss.circle(bx, by, 26 + 24 * u, fill=A.mixc((150, 90, 50), (190, 110, 60), u), ink=INK, w=4)
        if u > 0.05:
            for k in range(5):
                f = (lt * 1.5 + k / 5) % 1
                ss.circle(bx - 60 * f, by - 30 + 10 * k, 6, fill=(200, 230, 255, int(200 * (1 - f))))
        big_text(ss, 1500, 300, "TERRA + SALIVA", 70 * U(ctx, lt, ctx.wt("saliva") - 0.2, 0.3), YEL)
    else:
        mound(ss, 960, 880, 640, 520)
        for k in range(10):   # cupins subindo com bolinhas pela parede
            f = (lt * 0.12 + k / 10) % 1
            y = lerp(870, 300, f); half = 260 * (1 - (880 - y) / 640) ** 0.7
            side = -1 if k % 2 else 1
            x = 960 + side * (half + 6)
            termite(ss, x, y, 22, t=lt + k, ang=-80 if side > 0 else -100, flip=1)
            ss.circle(x + side * 10, y - 34, 9, fill=(190, 110, 60), ink=INK, w=2)
        a = U(ctx, lt, ctx.wt("todo") - 1.0, 0.6)
        if a > 0: big_text(ss, 1600, 300, "× 1 MILHÃO", 80 * a, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def noplan(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    # planta (blueprint) que se apaga
    u = U(ctx, lt, ctx.wt("planta") - 0.2, 0.5)
    ss.rrect(560, 160, 1360, 760, 20, fill=(30, 80, 160, 230), ink=(255, 255, 255), w=6)
    pts = mound_pts(960, 700, 480, 420)
    ss.poly(pts, ink=(220, 240, 255), w=4)
    for k in range(6): ss.line([(600, 220 + k * 90), (1320, 220 + k * 90)], (120, 170, 230, 120), 2)
    big_text(ss, 960, 460, "?", 260, (255, 255, 255))
    if u > 0:
        ss.line([(560, 160), (lerp(560, 1360, u), lerp(160, 760, u))], (230, 60, 50), 22)
        ss.line([(1360, 160), (lerp(1360, 560, u), lerp(160, 760, u))], (230, 60, 50), 22)
    a = U(ctx, lt, ctx.wt("chefe") - 0.2, 0.4)
    if a > 0:
        ss.rrect(80, 300, 460, 520, 24, fill=(255, 255, 255, 230), ink=INK, w=5)
        ss.text((270, 410), "CHEFE: —", int(56 * a) + 1, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def rules(ctx, lt):
    img = savanna()
    ss = SS(W, H, s=2)
    # pilares crescendo onde já tem barro (estigmergia)
    rng = np.random.default_rng(7)
    base = 880
    u = U(ctx, lt, 0.3, max(1.0, ctx.dur - 1.0))
    cols = [(500, 1.0), (760, 0.4), (960, 1.3), (1180, 0.6), (1420, 1.1)]
    for k, (x, g) in enumerate(cols):
        h = 60 + 520 * u * g / 1.3
        n = int(h / 22)
        for j in range(n):
            y = base - j * 22
            ss.circle(x + rng.uniform(-14, 14), y, 18, fill=MOUND if j % 3 else MOUND_D, ink=INK, w=2)
    if u > 0.6:   # arcos ligando os pilares mais altos
        a = (u - 0.6) / 0.4
        ss.line(A.ell_pts(730, base - 560, 230, 120, 0, 30, math.pi, math.pi + math.pi * a), MOUND, 40)
        ss.line(A.ell_pts(1190, base - 640, 230, 120, 0, 30, math.pi, math.pi + math.pi * a), MOUND, 40)
    walkers(ss, lt, 10, 900, 1000, s=20, seed=8)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def humid(ctx, lt):
    v = V(ctx)
    img = savanna()
    g = img.convert("L").convert("RGBA")
    img = Image.blend(g, Image.new("RGBA", (W, H), (30, 30, 40, 255)), 0.5)
    ss = SS(W, H, s=2)
    pts = mound_pts(960, 900, 600, 500)
    # bolha úmida em azul-esverdeado vazando pela parede
    grow = U(ctx, lt, 0.3, 2.0)
    for k in range(6, 0, -1):
        f = k / 6
        pad = 20 + 70 * f * grow + 8 * math.sin(lt * 2 + k)
        P = [(960 + (x - 960) * (1 + pad / 260), 900 - (900 - y) * (1 + pad / 600)) for x, y in pts]
        ss.poly(P, fill=(70, 220, 200, int(36 + 10 * (6 - k))))
    ss.poly(pts, fill=(90, 70, 60, 230), ink=(255, 255, 255), w=4)
    ss.poly([(960 + (x - 960) * 0.8, 900 - (900 - y) * 0.85) for x, y in pts], fill=(60, 200, 190, 150))
    big_text(ss, 960, 640, "ÚMIDO", 70, (220, 255, 250))
    big_text(ss, 300, 300, "SECO", 70, (255, 230, 190))
    if v == 1:   # paredes novas crescendo na borda da bolha
        for k in range(14):
            a = U(ctx, lt, 0.3 + 0.25 * k, 0.4)
            if a <= 0: continue
            u = k / 13
            i = int(u * (len(pts) - 1)); x, y = pts[i]
            ox = (x - 960) * 0.18; oy = -(900 - y) * 0.1
            ss.circle(x + ox, y + oy, 18 * a, fill=MOUND, ink=INK, w=3)
        termite(ss, 1400, 640, 50, t=lt, ang=-60)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def brick(ctx, lt):
    img = savanna()
    ss = SS(W, H, s=2)
    mound(ss, 600, 900, 620, 480)
    u = U(ctx, lt, ctx.wt("casa") - 0.6, 0.8)
    if u > 0:   # casinha de tijolos de terra de cupinzeiro
        x0 = lerp(1900, 1150, u)
        ss.rect(x0, 560, x0 + 520, 900, (196, 110, 70))
        for j in range(8):
            for i in range(7):
                ss.rect(x0 + 8 + i * 74 + (j % 2) * 30, 568 + j * 42, x0 + 70 + i * 74 + (j % 2) * 30, 602 + j * 42, (176, 92, 56))
        ss.poly([(x0 - 40, 560), (x0 + 260, 380), (x0 + 560, 560)], fill=(120, 70, 40), ink=INK, w=5)
        ss.rect(x0 + 210, 740, x0 + 310, 900, (70, 40, 26))
    t1 = ctx.wt("tijolo")
    a = U(ctx, lt, t1 - 0.3, 0.3)
    if a > 0:
        ss.rrect(420, 160, 780, 300, 20, fill=(255, 255, 255, 230), ink=INK, w=5)
        ss.text((600, 230), "TOC TOC", int(56 * a) + 1, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def tease(ctx, lt):
    v = V(ctx)
    ss = SS(W, H, s=2)
    if v == 0:   # câmera desce da torre para o subsolo
        u = U(ctx, lt, 0.8, ctx.dur - 1.2)
        top = savanna(); bot = tunnel()
        img = Image.new("RGBA", (W, H * 2)); img.paste(top, (0, 0)); img.paste(bot, (0, H))
        s2 = SS(W, H * 2, s=1)
        mound(s2, 960, H, 700, 520)
        comb(s2, 960, H + 600, 380, 200, nod=1.0, t=lt)
        img.alpha_composite(s2.get())
        img = img.crop((0, int(H * u), W, int(H * u) + H))
        big_text(ss, 960, 160, "LÁ EMBAIXO…", 80 * clamp01(u * 2), YEL)
    elif v == 1:
        img = savanna()
        mound(ss, 1300, 900, 560, 440)
        for k in range(10):
            f = (lt * 0.25 + k / 10) % 1
            ant(ss, lerp(-100, 900, f) + (k % 3) * 30, 880 + (k % 2) * 30, 34, t=lt + k)
        img.alpha_composite(Image.new("RGBA", (W, H), (60, 10, 10, int(80 * U(ctx, lt, 1.0, 2.0)))))
    else:
        img = tunnel()
        ss.ellipse(960, 520, 520, 300, fill=(50, 28, 18), ink=AMBER, w=8)
        queen(ss, 1180, 520, 70, t=lt, grow=1.0)
        a = U(ctx, lt, ctx.wt("rainha") - 0.2, 0.4)
        if a > 0: big_text(ss, 960, 160, "A RAINHA", 100 * a, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 3 · a fazenda
def forage(ctx, lt):
    img = night()
    ss = SS(W, H, s=2)
    for k in range(18):   # capim seco
        x = 100 + k * 100
        ss.line([(x, 760), (x + 30 * math.sin(lt * 0.8 + k), 520 + (k % 3) * 40)], (200, 170, 100), 8)
    ss.rect(1200, 700, 1800, 760, (110, 76, 50))   # galho morto
    ss.ellipse(1200, 730, 30, 30, fill=(150, 110, 70), ink=INK, w=3)
    ss.rect(0, 760, W, H, (60, 40, 30))
    # túnel de barro coberto por onde andam
    ss.line([(-50, 790), (W + 50, 790)], (150, 80, 50, 230), 70)
    walkers(ss, lt, 14, 770, 800, s=20, seed=21, speed=80)
    termite(ss, 1150 + 20 * math.sin(lt), 690, 60, t=lt, walk=0.6)
    a = U(ctx, lt, ctx.wt("duro") - 0.2, 0.4)
    if a > 0: big_text(ss, 960, 200, "DURO DEMAIS", 80 * a, (255, 160, 120))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def comb_sc(ctx, lt):
    img = tunnel()
    ss = SS(W, H, s=2)
    u = U(ctx, lt, 0.3, max(1.0, ctx.dur - 1.5))
    comb(ss, 960, 560, 500 * (0.3 + 0.7 * u), 280 * (0.3 + 0.7 * u), nod=0.0)
    for k in range(6):
        a = 2 * math.pi * k / 6 + lt * 0.2
        termite(ss, 960 + math.cos(a) * 560, 560 + math.sin(a) * 320, 40, t=lt + k, ang=math.degrees(a) + 180)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def fungus(ctx, lt):
    v = V(ctx)
    img = xbg() if v == 0 else tunnel()
    ss = SS(W, H, s=2)
    if v == 0:   # fio do fungo desmontando a madeira
        ss.rrect(300, 380, 1000, 620, 20, fill=(150, 110, 70), ink=INK, w=5)
        for k in range(8): ss.line([(320, 400 + k * 28), (980, 400 + k * 28)], (120, 84, 50), 4)
        u = U(ctx, lt, 0.5, max(1.0, ctx.dur - 1.0))
        rng = np.random.default_rng(3)
        for k in range(26):   # hifas brancas
            y = rng.uniform(400, 600); L = rng.uniform(200, 700) * u
            pts = [(1000 - j * L / 8, y + 14 * math.sin(j + k)) for j in range(9)]
            ss.line(pts, (*FUNG, 220), 4)
        for k in range(int(20 * u)):   # pedacinhos se soltando
            ss.circle(1100 + (k * 37) % 500, 380 + (k * 53) % 260, 9, fill=(180, 140, 90))
        big_text(ss, 1400, 220, "FUNGO", 90, FUNG)
    else:
        comb(ss, 760, 540, 520, 300, nod=1.0, t=lt)
        termite(ss, 1400, 560, 120, t=lt, walk=0.3)
        bite = (lt * 1.2) % 1
        ss.circle(1400 + 120 * 1.3, 560 + 10, 14 * (1 - bite), fill=FUNG, ink=INK, w=2)
        a = U(ctx, lt, ctx.wt("milhões") - 0.3, 0.4)
        if a > 0: big_text(ss, 1400, 220, "AGRICULTOR", 80 * a, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def thermo(ctx, lt):
    v = V(ctx)
    img = tunnel()
    ss = SS(W, H, s=2)
    # mapa de calor em falsa cor (azul frio → vermelho quente) sobre o ninho
    hot = 0.0 if v == 0 else U(ctx, lt, 0.4, 1.5)
    for j in range(9):
        for i in range(16):
            x = 60 + i * 115; y = 80 + j * 105
            d = math.hypot(x - 960, y - 520) / 900
            tval = 0.5 + 0.12 * math.sin(i * 0.7 + lt) - 0.25 * d
            if v == 1 and x > 1200: tval += 0.4 * hot
            c = A.mixc(COLD, HOT, clamp01(tval))
            ss.rect(x - 52, y - 47, x + 52, y + 47, (*c, 120))
    comb(ss, 760 if v == 0 else lerp(1300, 700, hot), 520, 280, 170, nod=1.0, t=lt)
    # termômetro
    ss.rrect(1680, 180, 1740, 760, 30, fill=(240, 240, 245), ink=INK, w=5)
    ss.circle(1710, 780, 50, fill=HOT, ink=INK, w=5)
    lvl = 0.55 + 0.3 * (hot if v == 1 else 0)
    ss.rrect(1696, 760 - 560 * lvl, 1724, 780, 12, fill=HOT)
    big_text(ss, 1710, 120, "30 °C", 60, YEL)
    # antenas na borda (POV)
    for side in (-1, 1):
        wob = 30 * math.sin(lt * 3 + side)
        ss.line([(960 + side * 200, H + 40), (960 + side * 360, 820 + wob), (960 + side * 500, 720 + wob)], TDARK, 18)
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.03, 6)


def mushroom_sc(ctx, lt):
    img = savanna()
    img.alpha_composite(Image.new("RGBA", (W, H), (40, 50, 70, 90)))
    ss = SS(W, H, s=2)
    for k in range(40):   # chuva
        x = (k * 97 + lt * 300) % W; y = (k * 151 + lt * 900) % H
        ss.line([(x, y), (x - 10, y + 40)], (220, 230, 255, 160), 3)
    u = U(ctx, lt, 0.4, 1.5)
    for k, (x, h) in enumerate(((560, 300), (760, 220), (980, 340))):
        mushroom(ss, x, 860, h, clamp01(u * 1.3 - k * 0.15))
    a = U(ctx, lt, ctx.wt("feira") - 0.4, 0.6)
    if a > 0:
        x0 = lerp(1950, 1300, a)
        ss.rect(x0, 600, x0 + 520, 860, (190, 120, 70)); ss.poly([(x0 - 30, 600), (x0 + 260, 480), (x0 + 550, 600)], fill=(230, 60, 50), ink=INK, w=4)
        for k in range(5): mushroom(ss, x0 + 70 + k * 95, 640, 80)
        big_text(ss, x0 + 260, 420, "IGUARIA", 60, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 4 · a torre respira
def stale(ctx, lt):
    v = V(ctx)
    img = tunnel()
    ss = SS(W, H, s=2)
    walkers(ss, lt, 30, 200, 900, s=22, seed=41, speed=40)
    comb(ss, 960, 560, 300, 170, nod=1.0, t=lt)
    k0 = U(ctx, lt, 0.3, ctx.dur - 0.5) if v == 1 else 0.4
    rng = np.random.default_rng(4)
    for k in range(int(10 + 40 * k0)):
        x = rng.uniform(0, W); y = rng.uniform(100, 900)
        r = rng.uniform(40, 110) * (0.6 + 0.4 * math.sin(lt + k))
        ss.circle(x + 20 * math.sin(lt * 0.5 + k), y, r, fill=(*OLD, 60))
    if v == 1:
        a = U(ctx, lt, ctx.wt("carbônico") - 0.2, 0.4)
        if a > 0: big_text(ss, 960, 200, "CO₂", 120 * a, (220, 230, 180))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def nofan(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    items = [("VENTILADOR", 380), ("MOTOR", 960), ("JANELA", 1540)]
    for k, (txt, x) in enumerate(items):
        a = U(ctx, lt, 0.3 + 0.5 * k, 0.4)
        if a <= 0: continue
        ss.circle(x, 420, 170 * a, fill=(40, 26, 20), ink=(255, 255, 255), w=6)
        big_text(ss, x, 420, txt, 46 * a, (255, 255, 255))
        ss.line([(x - 150, 270), (x + 150, 570)], (230, 60, 50), 18)
    p = U(ctx, lt, ctx.wt("pulmão") - 0.3, 0.5)
    if p > 0:
        img.alpha_composite(Image.new("RGBA", (W, H), (20, 10, 6, int(200 * p))))
        mound(ss, 960, 900, 600 * (1 + 0.03 * math.sin(lt * 2.5)), 470 * (1 + 0.03 * math.sin(lt * 2.5)))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def xray(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    mode = "night" if v == 2 else "day"
    u = 0.0 if v == 0 else 1.0
    if v == 0: u = U(ctx, lt, ctx.wt("sobe") - 0.4, 0.5)
    mound_xray(ss, 960, 960, 880, 700, lt, mode=mode, u=u, temps=1.0)
    if v == 2:
        ss.circle(1700, 160, 60, fill=(255, 246, 220)); big_text(ss, 1700, 270, "NOITE", 50, (200, 230, 255))
    else:
        ss.circle(1700, 160, 70, fill=(255, 210, 80)); big_text(ss, 1700, 270, "DIA", 50, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.02, 6)


def pores(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    ss.rect(760, 60, 1160, 900, (190, 108, 62))
    rng = np.random.default_rng(2)
    holes = [(rng.uniform(790, 1130), rng.uniform(90, 880)) for _ in range(40)]
    for x, y in holes: ss.circle(x, y, 9, fill=(40, 20, 12))
    big_text(ss, 520, 300, "DENTRO", 56, (220, 230, 180)); big_text(ss, 1420, 300, "FORA", 56, (200, 240, 220))
    for k in range(16):
        f = (lt * 0.4 + k / 16) % 1
        x, y = holes[k * 2 % len(holes)]
        ss.circle(lerp(560, 1500, f), y, 14, fill=(*OLD, int(240 * (1 - abs(f - 0.5)))))   # gás velho saindo
        x2, y2 = holes[(k * 2 + 1) % len(holes)]
        ss.circle(lerp(1500, 560, f), y2, 12, fill=(*AIR, int(240 * (1 - abs(f - 0.5)))))   # ar fresco entrando
    a = U(ctx, lt, ctx.wt("areia") - 0.3, 0.4)
    if a > 0: big_text(ss, 960, 990 - 80, "< 1 grão de areia", 46 * a, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.03, 4)


def breath(ctx, lt):
    ph = (lt / max(1.0, ctx.dur)) * 2 * math.pi * 1.5
    day = 0.5 + 0.5 * math.cos(ph)
    img = Image.blend(night(), savanna(), day)
    ss = SS(W, H, s=2)
    sc = 1 + 0.04 * math.sin(ph)
    mound(ss, 960, 880, 620 * sc, 480 * sc)
    ax = 960; ay = 220
    for k in range(5):
        f = (lt * 0.5 + k / 5) % 1
        dy = -1 if day > 0.5 else 1
        ss.circle(ax + (k - 2) * 80, ay + dy * f * 120, 14, fill=(*AIR, int(220 * (1 - f))))
    big_text(ss, 1640, 330, "DIA" if day > 0.5 else "NOITE", 70, YEL if day > 0.5 else (200, 230, 255))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def co2(ctx, lt):
    img = dark()
    ss = SS(W, H, s=2)
    pts = mound_pts(960, 960, 860, 700)
    ss.poly(pts, ink=(120, 90, 70), w=4)
    rng = np.random.default_rng(6)
    for k in range(60):   # nuvens de CO2: mais densas embaixo, onde está o ninho
        y = rng.uniform(300, 940); x = 960 + rng.uniform(-1, 1) * 300 * (1 - (960 - y) / 860) ** 0.7
        d = (y - 300) / 640
        r = 30 + 60 * d + 10 * math.sin(lt * 1.5 + k)
        ss.circle(x, y - 20 * ((lt * 0.3 + k / 60) % 1), r, fill=(200, 210, 120, int(30 + 70 * d)))
    hot = (960 - 120, 860)
    a = U(ctx, lt, ctx.wt("aviso") - 0.4, 0.5)
    if a > 0:
        ss.circle(*hot, 120, ink=(*YEL, int(255 * a)), w=8)
        big_text(ss, 1400, 820, "AR PARADO", 70 * a, YEL)
    for side in (-1, 1):
        wob = 30 * math.sin(lt * 3 + side)
        ss.line([(960 + side * 260, H + 40), (960 + side * 420, 860 + wob), (960 + side * 560, 760 + wob)], TDARK, 18)
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.03, 6)


def eastgate(ctx, lt):
    img = savanna()
    img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 30)))
    ss = SS(W, H, s=2)
    mound(ss, 330, 900, 520, 380)
    by = 900
    ss.rect(700, 360, 1720, by, (196, 186, 170))
    for j in range(6):
        for i in range(11):
            ss.rect(730 + i * 90, 390 + j * 80, 790 + i * 90, 440 + j * 80, (90, 100, 112))
    for i in range(8):
        x = 760 + i * 120
        ss.rect(x, 220, x + 50, 360, (176, 166, 152)); ss.rect(x - 8, 210, x + 58, 228, (120, 110, 100))
        for k in range(3):
            ph = (lt * 0.8 + k / 3 + i * 0.2) % 1
            ss.circle(x + 25, lerp(200, 40, ph), 12, fill=(*AIR, int(220 * (1 - ph))))
    ss.rect(0, by, W, H, (120, 110, 100))
    big_text(ss, 1210, 970, "Harare, Zimbábue", 46, (255, 255, 255))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def old(ctx, lt):
    img = savanna()
    ss = SS(W, H, s=2)
    mound_xray(ss, 1100, 960, 820, 640, lt, mode="day", u=U(ctx, lt, ctx.wt("pouco") - 0.5, 0.5), temps=1.0)
    for k in range(4):   # setas de vento (a explicação antiga)
        y = 300 + k * 140
        A.arrow(ss, 80, y, 520, y, (255, 255, 255, 230), w=26)
    a = U(ctx, lt, ctx.wt("pouco") - 0.3, 0.4)
    if a > 0:
        ss.line([(60, 240), (560, 760)], (230, 60, 50), 20); ss.line([(560, 240), (60, 760)], (230, 60, 50), 20)
    g = U(ctx, lt, ctx.wt("2015") - 0.3, 0.4)
    if g > 0:
        ss.rrect(1480, 120, 1840, 260, 20, fill=(255, 255, 255, 230), ink=INK, w=5)
        ss.text((1660, 190), "2015", int(70 * g) + 1, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 5 · o ataque
def ants(ctx, lt):
    img = savanna()
    ss = SS(W, H, s=2)
    mound(ss, 1450, 900, 620, 480)
    ss.line([(1250, 880), (1290, 800), (1270, 760)], (40, 20, 12), 10)   # rachadura
    for k in range(16):
        f = (lt * 0.14 + k / 16) % 1
        ant(ss, lerp(-80, 1250, f), 880 - 8 * math.sin(f * 20 + k), 36, t=lt + k)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def soldier_sc(ctx, lt):
    img = tunnel()
    ss = SS(W, H, s=2)
    ss.ellipse(960, 520, 520, 220, fill=(24, 12, 8))   # boca do túnel
    a = U(ctx, lt, ctx.wt("cabeça") - 0.6, 0.6)
    soldier(ss, lerp(380, 820, a), 520, 190, t=lt * (3 if lt > ctx.wt("tesoura") - 0.2 else 1))
    for k in range(3):
        ant(ss, 1500 + k * 140, 470 + k * 50, 70, t=lt + k, flip=-1)
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.04, 6)


def drum(ctx, lt):
    v = V(ctx)
    img = dark()
    ss = SS(W, H, s=2)
    beat = (lt * 6) % 1
    bang = max(0.0, 1 - beat * 3)
    if v == 0:
        soldier(ss, 560, 640, 150, t=lt, bang=bang)
        sx, sy = 560 + 150 * 0.9, 760
        for k in range(6):
            f = (lt * 0.9 + k / 6) % 1
            ss.ellipse(sx, sy, 60 + 1200 * f, (60 + 1200 * f) * 0.18, ink=(255, 140, 220, int(230 * (1 - f))), w=6)
        ss.line([(0, 770), (W, 770)], (90, 70, 80), 4)
    else:   # a onda passa de um cupim para o próximo
        ss.line([(0, 700), (W, 700)], (90, 70, 80), 4)
        front = lerp(-100, W + 200, U(ctx, lt, 0.2, ctx.dur - 0.6))
        for k in range(9):
            x = 120 + k * 210
            on = 1.0 if x < front else 0.0
            b = bang * on
            termite(ss, x, 660 - b * 20, 50, t=lt + k, walk=0.0)
            if on:
                ss.ellipse(x + 40, 702, 90, 18, ink=(255, 140, 220, 200), w=5)
        for k in range(4):
            f = (lt * 0.8 + k / 4) % 1
            ss.ellipse(front, 702, 60 + 300 * f, (60 + 300 * f) * 0.2, ink=(255, 140, 220, int(220 * (1 - f))), w=6)
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.03, 4 + 8 * bang)


def seal(ctx, lt):
    img = tunnel()
    ss = SS(W, H, s=2)
    u = U(ctx, lt, 0.4, max(1.0, ctx.dur * 0.7))
    # parede fechando o buraco (bolinhas de barro do lado de dentro)
    ss.rect(900, 120, 1020, 940, (150, 84, 50))
    hole = 240 * (1 - u)
    ss.rect(900, 520 - hole, 1020, 520 + hole, (24, 12, 8))
    for k in range(int(30 * u)):
        ss.circle(960 + (k % 3 - 1) * 30, 520 - hole - 10 - (k // 3) * 4, 12, fill=(190, 110, 60), ink=INK, w=2)
    for k in range(5):
        termite(ss, 820 - k * 110, 500 + (k % 2) * 60, 40, t=lt + k, walk=1.0)
    a = U(ctx, lt, ctx.wt("atrás") - 1.4, 0.8)
    soldier(ss, 1220, 520, 80, t=lt)
    soldier(ss, 1420, 600, 70, t=lt + 1)
    for k in range(3): ant(ss, 1650 + k * 90, 480 + k * 60, 50, t=lt + k, flip=-1)
    if a > 0: big_text(ss, 1400, 220, "DO LADO DE FORA", 60 * a, (255, 160, 120))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def explode(ctx, lt):
    v = V(ctx)
    img = tunnel()
    ss = SS(W, H, s=2)
    x, y, s = 900, 520, 200
    if v == 0:
        termite(ss, x, y, s, t=lt, walk=0.3)
        u = U(ctx, lt, ctx.wt("mochila") - 0.4, 0.6)
        if u > 0:
            ss.poly(A.xf(A.ell_pts(-1.0, -0.42, 0.42, 0.22, 0), x, y, s), fill=(*COBALT, int(255 * u)), ink=INK, w=4)
            for k in range(6):
                cx, cy = A.xf([(-1.25 + k * 0.1, -0.45 + 0.06 * (k % 2))], x, y, s)[0]
                ss.poly([(cx, cy - 12), (cx + 10, cy), (cx, cy + 12), (cx - 10, cy)], fill=(140, 200, 255))
        a = U(ctx, lt, ctx.wt("amazônia") - 0.2, 0.4)
        if a > 0: big_text(ss, 1500, 200, "AMAZÔNIA", 80 * a, (120, 220, 140))
    else:
        te = ctx.wt("estouram")
        if lt < te:
            termite(ss, x, y, s, t=lt, walk=0.3)
            ss.poly(A.xf(A.ell_pts(-1.0, -0.42, 0.42, 0.22, 0), x, y, s), fill=COBALT, ink=INK, w=4)
            ant(ss, x + 420, y, 120, t=lt, flip=-1)
        else:
            f = ease(clamp01((lt - te) / 0.6))
            for k in range(24):
                a = k * 2 * math.pi / 24
                ss.circle(x - 100 + math.cos(a) * 420 * f, y + math.sin(a) * 260 * f, 30 * (1 - 0.5 * f), fill=(*COBALT, int(240 * (1 - f * 0.4))))
            ss.ellipse(x - 100, y + 120, 380 * f, 90 * f, fill=(60, 120, 255, 180))
            ant(ss, x + 420, y + 30 * f, 120, t=0, flip=-1)
            if lt > ctx.wt("tóxico") - 0.2: big_text(ss, 1460, 200, "TÓXICO", 90, (140, 200, 255))
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 6 · a rainha
def royal(ctx, lt):
    img = tunnel()
    ss = SS(W, H, s=2)
    ss.ellipse(960, 540, 640, 340, fill=(60, 34, 22), ink=AMBER, w=10)
    a = U(ctx, lt, ctx.wt("asas") - 1.5, 1.2)
    if a < 1: queen(ss, 1180, 540, 70, t=lt, grow=1.0)
    if a > 0:
        img.alpha_composite(ss.get()); ss = SS(W, H, s=2)
        ss.circle(960, 540, 400 * a, fill=(30, 20, 14, int(230 * a)))
        alate(ss, 960, 540, 160 * a, t=lt)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def flight(ctx, lt):
    v = V(ctx)
    img = night()
    ss = SS(W, H, s=2)
    if v == 0:
        ss.line([(1500, 0), (1500, 260)], (60, 60, 60), 8)
        ss.circle(1500, 300, 50, fill=(255, 240, 200))
        A.paste_c(img, A.glow(300, (255, 230, 170), 140), 1500, 300)
        mound(ss, 500, 900, 600, 460)
        for k in range(30):
            a = lt * (1.2 + 0.1 * (k % 5)) + k
            r = 120 + 30 * (k % 6)
            if k < 14:
                x = 1500 + math.cos(a) * r; y = 300 + math.sin(a) * r * 0.6
            else:
                f = (lt * 0.2 + k / 16) % 1
                x = lerp(500, 1300, f) + 80 * math.sin(a); y = lerp(300, 200, f) + 40 * math.cos(a)
            alate(ss, x, y, 18, t=lt + k, flip=1 if math.cos(a) > 0 else -1)
    else:
        ss.rect(0, 760, W, H, (70, 46, 34))
        u = U(ctx, lt, ctx.wt("asas") - 0.4, 0.8)
        alate(ss, 760, 700, 90, t=0, wings=1 - u)
        alate(ss, 1100, 700, 80, t=0, wings=1 - u, flip=-1)
        for k in range(4):   # asas caídas
            if u > 0.3: ss.poly([(700 + k * 140, 760), (820 + k * 140, 740), (830 + k * 140, 756)], fill=(230, 220, 200, 150))
        g = U(ctx, lt, ctx.wt("buraco") - 0.4, 0.8)
        if g > 0: ss.ellipse(930, 820, 160 * g, 60 * g, fill=(24, 12, 8))
        big_text(ss, 960, 200, "UM CASAL", 80 * U(ctx, lt, ctx.wt("casal") - 0.2, 0.4), YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def queen_sc(ctx, lt):
    v = V(ctx)
    img = tunnel()
    ss = SS(W, H, s=2)
    if v == 0:
        g = U(ctx, lt, 0.6, max(1.0, ctx.dur - 1.2))
        queen(ss, 1300, 540, 70, t=lt, grow=g)
        a = U(ctx, lt, ctx.wt("dedo") - 0.4, 0.4)
        if a > 0:
            ss.line([(1330 - 70 * 12.3, 760), (1330, 760)], (255, 255, 255), 6)
            big_text(ss, 900, 830, "~10 cm", 60 * a, YEL)
    else:
        a = U(ctx, lt, ctx.wt("baleia") - 0.6, 0.6)
        queen(ss, 1300, 460, 60, t=lt, grow=1.0)
        for k in range(5):   # operários cuidando
            termite(ss, 400 + k * 200, 760 + (k % 2) * 30, 40, t=lt + k, walk=0.6)
        if a > 0:
            ss.rrect(80, 120, 700, 300, 26, fill=(255, 255, 255, int(230 * a)), ink=INK, w=5)
            ss.text((390, 210), "PESSOA DE 34 m", int(56 * a) + 1, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def eggs(ctx, lt):
    v = V(ctx)
    img = tunnel()
    ss = SS(W, H, s=2)
    queen(ss, 1500, 420, 50, t=lt, grow=1.0)
    per = 4.0 if v == 1 else 0.6
    n = int(lt / per) + 1
    for k in range(min(n, 30)):   # fila de ovos saindo e sendo levados
        f = clamp01((lt - k * per) / 6.0)
        ss.ellipse(lerp(1500 - 60 * 6.6, 300, f), 640 + 40 * math.sin(k), 14, 20, fill=(255, 250, 235), ink=INK, w=2)
    if v == 0:
        c = int(lerp(0, 20000, U(ctx, lt, 0.5, max(1.0, ctx.wt("dia")))))
        ss.rrect(200, 120, 900, 300, 30, fill=(30, 16, 10, 220), ink=YEL, w=5)
        big_text(ss, 550, 210, f"{c:,} ovos".replace(",", "."), 90, YEL)
    else:
        ss.circle(500, 320, 170, fill=(250, 250, 250), ink=INK, w=8)
        a = -math.pi / 2 + (lt % 4.0) / 4.0 * 2 * math.pi
        ss.line([(500, 320), (500 + 140 * math.cos(a), 320 + 140 * math.sin(a))], (230, 60, 50), 10)
        big_text(ss, 500, 560, "4 SEGUNDOS", 70, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def life(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    u = U(ctx, lt, 0.4, 1.0)
    termite(ss, 260, 330, 70, t=lt)
    ss.rrect(420, 290, 420 + 1300 * (2 / 240) * u + 20, 370, 16, fill=(200, 200, 210))
    big_text(ss, 620, 250, "OPERÁRIO: 2 MESES", 50, (255, 255, 255), anchor="lm")
    g = U(ctx, lt, ctx.wt("anos") - 1.2, 1.4)
    queen(ss, 300, 640, 22, t=lt, grow=1.0)
    ss.rrect(420, 600, 420 + 1300 * g, 680, 16, fill=YEL)
    big_text(ss, 620, 560, "RAINHA: ATÉ 20 ANOS", 50, YEL, anchor="lm")
    img.alpha_composite(ss.get())
    return fin(img, lt, 1.02, 4)


def rank(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    items = ["BARATA QUE VIROU FAMÍLIA", "OBRA SEM PLANTA", "FAZENDA DE FUNGO", "TORRE QUE RESPIRA",
             "VELHOS QUE EXPLODEM", "1 OVO A CADA 4 SEGUNDOS"]
    show = 4 if v == 0 else 6
    for k in range(show):
        if v == 0:
            a = U(ctx, lt, ctx.wt(["barata", "obra", "fazenda", "torre"][k]) - 0.2, 0.4) if k < 4 else 0
        else:
            a = 1.0 if k < 4 else U(ctx, lt, ctx.wt(["velhos", "rainha"][k - 4]) - 0.2, 0.4)
        if a <= 0: continue
        y = 235 + k * 104
        ss.rrect(360, y - 50, 1560, y + 50, 24, fill=(60, 30, 18, 220), ink=YEL if k == 5 else (255, 255, 255), w=5)
        ss.text((430, y), f"{k + 1}", 64, "anton", fill=YEL, anchor="mm")
        ss.text((520, y), items[k], int(54 * A.back(a)) + 1, "anton", fill=(255, 255, 255), anchor="lm")
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.03 * lt / max(1, ctx.dur))


def end(ctx, lt):
    img = hook_frame(lt)
    ss = SS(W, H, s=2)
    ss.rrect(W / 2 - 600, 140, W / 2 + 600, 360, 40, fill=(60, 26, 14, 220), ink=YEL, w=6)
    big_text(ss, W / 2, 210, "QUAL FOI A MAIS ABSURDA?", 70, (255, 255, 255))
    big_text(ss, W / 2, 300, "ESCREVE NOS COMENTÁRIOS", 50, YEL)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04, cy=700)


# ======================================================================= miniatura 16:9
def cover_bg(cv):
    img = savanna()
    ss = SS(W, H, s=2)
    mound(ss, 1250, 1000, 980, 760)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 300)
    ss = SS(int(s * 4.9), int(s * 2.6), s=2)
    termite(ss, s * 2.6, s * 1.4, s, t=0.3, walk=0.4)
    return ss.get()
