"""Dia 20A — "E se você fosse um urubu no aterro?" (formato CURTO; paleta: tarde quente, céu amarelo-mostarda →
rosa-queimado, montanha de lixo em terracota e sépia com pintas coloridas, prédio azul-acinzentado, urubu preto-azulado
com penas de voo prateadas e cabeça vermelho-tomate; raio-X verde-oliva escuro com chorume verde-água, gás verde-claro,
chama vermelha e energia amarela; anos 30 em sépia; Visão do Bicho = o cheiro em plumas verdes).

Cenas: hook (o urubu planando grande sobre a montanha de lixo, um prédio do mesmo tamanho ao lado), nose (cabeça de
perfil: a narina furada deixa ver o céu do outro lado), vision (POV de cima com as pontas das asas na borda: plumas de
cheiro saindo do mato), liner (corte do aterro: camadas de lixo e terra sobre a manta de plástico e a argila), leach
(o chorume pinga até a manta e corre pelo cano até o tratamento), gas (sem ar, bactérias comem o lixo e soltam bolhas),
energy (poços puxam o gás: chama + gerador + lâmpada; pizza 50% metano), leak (anos 30 em sépia: urubus circulando
sobre o vazamento do cano no deserto), loop (botijão de gás com o cheiro saindo pela janela → volta ao quadro inicial).
Fatos: EPA (gás de aterro, AP-42 2.4), Smith & Paselk 1986 (The Auk), Petrobras (mercaptana no GLP). Nada que ponha
animal em perigo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (246, 206, 96); SKY1 = (226, 140, 108); SKY2 = (190, 98, 104)
HILL = (176, 112, 74); HILL_D = (130, 78, 56); HILL_L = (204, 146, 98)
SOIL = (150, 100, 62); SOIL_D = (110, 72, 46)
TRASH = [(240, 236, 226), (96, 150, 200), (230, 90, 80), (120, 180, 110), (250, 200, 70), (180, 120, 190)]
BLD = (120, 136, 160); BLD_D = (86, 98, 122); WIN = (255, 226, 150)
BLK = (38, 36, 48); BLK_L = (74, 72, 92); SILV = (176, 176, 190); SILV_D = (128, 128, 144)
HEAD = (216, 62, 50); HEAD_D = (160, 40, 36); BEAK = (244, 232, 204)
OLIVE = (48, 58, 30); OLIVE_D = (24, 30, 14); OLIVE_L = (78, 92, 50)
LINER = (34, 34, 40); CLAY = (170, 110, 80)
LEACH = (80, 210, 170); GASC = (150, 240, 120); FLAME = (255, 80, 50); ELEC = (255, 220, 40)
SEPIA0 = (236, 214, 170); SEPIA1 = (196, 160, 112); SEPIA_D = (110, 82, 52)
GOLD = (255, 205, 40)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= urubu planando (visto de baixo/frente)
def vulture(ss, x, y, s, t=0.0, bank=0.0, flap=0.0, col=None, ink=INK, head=1.0):
    """(x, y) = centro do corpo; s = meia envergadura; asas em V raso (diedro), como o urubu plana."""
    P = lambda pts, fl=1: A.xf(pts, x, y, s, bank, fl)
    lw = max(1.5, s * 0.012)
    blk = col or BLK; sil = col or SILV; sild = col or SILV_D; hd = col or HEAD
    d = 0.24 + 0.05 * math.sin(t * 1.3) + flap
    for fl in (1, -1):
        lead = [(0.05, -0.06), (0.3, -0.13 - d * 0.3), (0.62, -0.2 - d * 0.65), (0.86, -0.24 - d * 0.9)]
        mid = [(0.84, -0.13 - d * 0.9), (0.6, -0.08 - d * 0.65), (0.3, -0.02 - d * 0.3), (0.06, 0.02)]
        trail = [(0.06, 0.1), (0.3, 0.09 - d * 0.3), (0.6, 0.03 - d * 0.65), (0.84, -0.06 - d * 0.9)]
        # penas de voo (prateadas) — da linha do meio até a borda de trás
        ss.poly(P(mid[::-1] + trail[::-1], fl), fill=sil, ink=ink, w=lw)
        # dedos da ponta da asa
        for k in range(5):
            a0 = -0.5 + k * 0.22
            bx, by = 0.82 + 0.02 * k, -0.2 - d * 0.9 + k * 0.035
            ex, ey = bx + 0.2 * math.cos(a0), by + 0.2 * math.sin(a0) * 0.6
            ss.line(P([(bx, by), (ex, ey)], fl), sild, max(2, s * 0.045))
            ss.line(P([(bx, by), (ex, ey)], fl), blk, max(1.5, s * 0.03))
        # cobertura preta da frente
        ss.poly(P(lead + mid, fl), fill=blk, ink=ink, w=lw)
        for k in range(4):   # risquinhos de penas
            u = 0.25 + k * 0.17
            ss.line(P([(u, -0.07 - d * u * 0.95), (u + 0.05, 0.03 - d * u * 0.95)], fl), (*sild[:3], 160) if not col
                    else col, max(1, s * 0.006))
    # cauda
    ss.poly(P([(-0.06, 0.16), (0.06, 0.16), (0.1, 0.36), (-0.1, 0.36)]), fill=blk, ink=ink, w=lw)
    # corpo
    ss.poly(P(A.ell_pts(0, 0.04, 0.085, 0.17, 0, 30)), fill=blk, ink=ink, w=lw)
    # pescoço e cabeça vermelha com bico marfim
    hk = head
    hy = -0.13 - 0.06 * hk
    ss.poly(P(A.ell_pts(0, -0.13, 0.04 * hk, 0.05 * hk, 0, 20)), fill=(col or BLK_L), ink=ink, w=lw)
    ss.poly(P(A.ell_pts(0, hy, 0.05 * hk, 0.058 * hk, 0, 24)), fill=hd, ink=ink, w=lw)
    ss.poly(P([(-0.02 * hk, hy - 0.04 * hk), (0.02 * hk, hy - 0.04 * hk), (0.0, hy - 0.1 * hk)]),
            fill=(col or BEAK), ink=ink, w=lw * 0.8)
    for fl in (1, -1):
        ex, ey = P([(0.026 * hk, hy - 0.012 * hk)], fl)[0]
        er = max(1.5, s * 0.011 * hk)
        if hk > 1.3 and not col:
            ss.circle(ex, ey, er * 1.7, fill=(255, 250, 240), ink=ink, w=lw * 0.6)
            ss.circle(ex, ey + er * 0.2, er * 1.1, fill=(60, 30, 20))
            ss.circle(ex, ey + er * 0.2, er * 0.7, fill=(10, 8, 8))
            ss.circle(ex + er * 0.35, ey - er * 0.3, er * 0.35, fill=(255, 255, 255))
        else:
            ss.circle(ex, ey, er, fill=(20, 14, 12))
    return P([(0, hy)])[0]


# ======================================================================= cabeça de perfil (narina furada)
def head_profile(ss, x, y, s, t=0.0, bg=SKY1, sniff=0.0):
    """(x, y) = centro da cabeça; s = tamanho; olha para a direita"""
    P = lambda pts: A.xf(pts, x, y, s, 0, 1)
    lw = max(3, s * 0.012)
    # colarinho de penas pretas (pescoço)
    ss.poly(P(A.spline([(-1.1, 0.9), (-0.9, 0.2), (-0.55, 0.05), (-0.3, 0.4), (-0.1, 0.95), (-0.4, 1.3),
                        (-1.0, 1.3)], 8)), fill=BLK, ink=INK, w=lw)
    for k in range(6):
        px, py = P([(-0.95 + k * 0.14, 0.3 + 0.08 * (k % 2))])[0]
        ss.line([(px, py), (px + s * 0.05, py + s * 0.25)], BLK_L, max(2, s * 0.012))
    # cabeça careca vermelha
    hd = A.spline([(-0.55, 0.25), (-0.5, -0.2), (-0.2, -0.42), (0.15, -0.4), (0.38, -0.25), (0.48, 0.0),
                   (0.4, 0.22), (0.0, 0.34), (-0.35, 0.45)], 8)
    ss.poly(P(hd), fill=HEAD, ink=INK, w=lw)
    for k in range(5):   # rugas
        px, py = P([(-0.4 + k * 0.12, 0.1 + 0.04 * math.sin(k))])[0]
        ss.line([(px, py), (px + s * 0.04, py + s * 0.12)], HEAD_D, max(2, s * 0.01))
    # bico marfim em gancho
    bk = [(0.38, -0.22), (0.72, -0.2), (0.98, -0.08), (1.04, 0.08), (0.95, 0.12), (0.92, 0.02), (0.7, 0.05),
          (0.42, 0.14)]
    ss.poly(P(A.spline(bk, 6)), fill=BEAK, ink=INK, w=lw)
    ss.line(P([(0.45, 0.02), (0.9, 0.04)]), (190, 170, 140), max(2, s * 0.008))
    # narina furada: dá para ver o fundo do outro lado
    nx, ny = P([(0.6, -0.1)])[0]
    rx = s * (0.11 + 0.015 * sniff); ry = s * 0.045
    ss.ellipse(nx, ny, rx, ry, fill=bg, ink=INK, w=lw * 0.8)
    # olho escuro
    ex, ey = P([(0.1, -0.16)])[0]
    ss.circle(ex, ey, s * 0.07, fill=(70, 40, 30), ink=INK, w=lw * 0.7)
    ss.circle(ex + s * 0.01, ey, s * 0.045, fill=(14, 10, 10))
    ss.circle(ex + s * 0.025, ey - s * 0.025, s * 0.018, fill=(255, 255, 255))
    return nx, ny


# ======================================================================= cenário: montanha de lixo + prédio
def sky_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (1, SKY2)])
        ss = SS(W, H, s=1)
        ss.circle(800, 520, 150, fill=(255, 236, 170, 200))
        ss.circle(800, 520, 240, fill=(255, 236, 170, 50))
        # cidade lá longe
        rng = np.random.default_rng(20)
        x = -20
        while x < W + 20:
            w = rng.uniform(50, 110); h = rng.uniform(80, 260)
            ss.rect(x, 1130 - h, x + w, 1140, (198, 128, 120, 255))
            x += w + rng.uniform(0, 14)
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(2)))
        return img
    return cached("sky", mk).copy()


def landfill(ss, x0, x1, base, top, t=0.0, seed=4, trucks=True):
    """montanha de lixo em terraços (aterro) entre x0 e x1, do chão base até o topo top"""
    rng = np.random.default_rng(seed)
    h = base - top; wid = x1 - x0
    steps = 3
    for k in range(steps):
        f0 = k / steps; f1 = (k + 1) / steps
        ya = base - h * f0; yb = base - h * f1
        ia = wid * 0.12 * k; ib = wid * 0.12 * (k + 1)
        pts = [(x0 + ia, ya), (x0 + ib, yb + h * 0.06), (x0 + ib + wid * 0.03, yb), (x1 - ib - wid * 0.03, yb),
               (x1 - ib, yb + h * 0.06), (x1 - ia, ya)]
        ss.poly(pts, fill=[HILL, HILL_L, HILL][k % 3], ink=INK, w=4)
        ss.line([(x0 + ib + wid * 0.03, yb + 6), (x1 - ib - wid * 0.03, yb + 6)], HILL_D, 6)
        # pintas de lixo colorido
        for j in range(int(26 - k * 6)):
            u = rng.uniform(0.05, 0.95)
            px = lerp(x0 + ia, x1 - ia, u); py = rng.uniform(yb + h * 0.08, ya - 8)
            c = TRASH[rng.integers(len(TRASH))]
            r = rng.uniform(5, 13)
            ss.poly(A.ell_pts(px, py, r, r * 0.6, rng.uniform(0, 3), 8), fill=c)
    if trucks:   # caminhão e trator no topo
        tx = lerp(x0 + wid * 0.4, x0 + wid * 0.6, 0.5 + 0.5 * math.sin(t * 0.6))
        ty = top
        ss.rrect(tx - 34, ty - 30, tx + 10, ty, 4, fill=(250, 180, 40), ink=INK, w=3)
        ss.rrect(tx + 10, ty - 22, tx + 30, ty, 3, fill=(240, 240, 240), ink=INK, w=3)
        ss.circle(tx - 22, ty + 2, 7, fill=INK); ss.circle(tx + 18, ty + 2, 7, fill=INK)


def building(ss, x, base, w, h):
    ss.rect(x, base - h, x + w, base, BLD_D)
    ss.rect(x + 6, base - h + 6, x + w - 6, base, BLD)
    rows = int(h // 46); cols = max(2, int(w // 42))
    for r in range(rows):
        for c in range(cols):
            wx = x + 14 + c * (w - 28) / cols; wy = base - h + 18 + r * 46
            ss.rect(wx, wy, wx + (w - 28) / cols - 10, wy + 24, WIN if (r * 3 + c) % 4 else (200, 200, 210))


def scene_world(t):
    img = sky_bg()
    ss = SS(W, H, s=2)
    building(ss, 790, 1560, 190, 600)
    landfill(ss, -60, 860, 1560, 960, t)
    ss.rect(-10, 1555, W + 10, H + 10, (138, 120, 76))
    ss.rect(-10, 1555, W + 10, 1575, (110, 96, 60))
    # régua "10 andares" no prédio
    ss.line([(1010, 960), (1010, 1560)], (255, 255, 255), 6)
    for yy in (960, 1560): ss.line([(990, yy), (1030, yy)], (255, 255, 255), 6)
    # urubus pequenos circulando ao longe
    for k in range(4):
        a = t * 0.5 + k * 1.6
        cx = 420 + 300 * math.cos(a); cy = 760 + 90 * math.sin(a)
        vulture(ss, cx, cy, 46, t + k, bank=12 * math.sin(a), col=(60, 50, 60))
    img.alpha_composite(ss.get())
    return img


def hook_frame(t):
    img = scene_world(t)
    ss = SS(W, H, s=2)
    # o urubu grande planando em primeiro plano
    vx = 540 + 30 * math.sin(t * 0.7); vy = 760 + 25 * math.sin(t * 1.1)
    vulture(ss, vx, vy, 400, t, bank=5 * math.sin(t * 0.7), head=1.5)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.25)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.04 + 0.012 * math.sin(lt * 0.9), cy=900, dx=4 * math.sin(lt * 1.3))


# ======================================================================= narina furada
def nose(ctx, lt):
    tn = ctx.wt("nariz")
    img = A.vgrad(W, H, [(0, SKY0), (1, SKY1)])
    ss = SS(W, H, s=2)
    sn = 0.5 + 0.5 * math.sin(lt * 9) if lt > tn - 0.2 else 0.0
    nx, ny = head_profile(ss, 430, 980, 520, lt, bg=(255, 236, 170), sniff=sn)
    u = ease(clamp01((lt - tn + 0.3) / 0.6))
    if u > 0:
        ss.circle(nx, ny, lerp(260, 120, u), ink=(255, 255, 255, int(255 * u)), w=8)
        A.arrow(ss, nx + 340, ny - 330, nx + 110, ny - 90, GOLD, w=26)
        ss.text((nx + 120, ny - 420), "DÁ PRA VER", 70, "anton", fill=(255, 255, 255), stroke=7)
        ss.text((nx + 120, ny - 340), "O CÉU ATRÁS!", 70, "anton", fill=GOLD, stroke=7)
    # cheiro entrando: fiapos verdes
    for k in range(6):
        ph = (lt * 0.8 + k / 6) % 1
        x = lerp(1100, nx + 40, ph); y = ny + 60 * math.sin(ph * 6 + k) + (k - 3) * 20
        ss.circle(x, y, 10 + 6 * (1 - ph), fill=(*GASC, int(200 * (1 - ph * 0.5))))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.1, 1.0, ease(clamp01(lt / 1.0))), cy=1000)


# ======================================================================= Visão do Bicho: o cheiro
def ground_top():
    def mk():
        img = A.vgrad(W, H, [(0, (120, 128, 70)), (1, (96, 104, 56))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(31)
        for k in range(260):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            ss.circle(x, y, rng.uniform(10, 34), fill=(*A.mixc((70, 96, 46), (150, 150, 80), rng.uniform()), 255))
        ss.line([(-20, 300), (400, 700), (600, 1300), (1100, 1700)], (196, 170, 120, 255), 50)
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(3)))
        return img
    return cached("ground", mk).copy()


def vision(ctx, lt):
    ts = ctx.wt("sinto")
    img = ground_top()
    # o mundo fica escuro e sem cor; só o cheiro brilha
    g = img.convert("L").convert("RGBA")
    k = ease(clamp01((lt - 0.1) / 0.6))
    img = Image.blend(img, g, 0.7 * k)
    img = Image.blend(img, Image.new("RGBA", (W, H), (20, 26, 30, 255)), 0.45 * k)
    ss = SS(W, H, s=2)
    sx, sy = 640 + 20 * math.sin(lt), 1330
    u = ease(clamp01((lt - ts + 0.5) / 1.2))
    for j in range(5):   # plumas de cheiro subindo e se espalhando
        for i in range(24):
            f = i / 23
            if f > u: break
            x = sx + (j - 2) * 30 * f * 3 + 70 * math.sin(f * 7 + lt * 2.2 + j) * f
            y = sy - f * 820
            r = lerp(18, 90, f)
            ss.circle(x, y, r, fill=(*GASC, int(lerp(150, 30, f))))
    ss.circle(sx, sy, 40 + 8 * math.sin(lt * 6), fill=(*GASC, 220))
    ss.text((sx - 260, sy + 20), "CARNE PODRE", 54, "anton", fill=GASC, stroke=6)
    # POV: pontas das asas nas bordas e bico embaixo
    for fl in (1, -1):
        bx = 540 + fl * 600
        pts = [(bx, 1300), (540 + fl * 330, 1500 + 20 * math.sin(lt)), (540 + fl * 300, 1980), (bx, 1980)]
        ss.poly(pts, fill=BLK, ink=INK, w=5)
        for k in range(4):
            ss.line([(540 + fl * (360 + k * 50), 1480 + k * 30), (540 + fl * (430 + k * 60), 1340 + k * 20)], BLK, 30)
    ss.poly([(470, 1980), (500, 1800), (540, 1760), (580, 1800), (610, 1980)], fill=BEAK, ink=INK, w=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.08, lt / max(1, ctx.dur)), cy=1000, dx=10 * math.sin(lt * 0.9))


# ======================================================================= corte do aterro
def xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, OLIVE_L), (1, OLIVE_D)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (*OLIVE, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (*OLIVE, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("xray", mk).copy()


SEC_X0, SEC_X1 = 60, 1020
SEC_TOP, SEC_BOT = 560, 1560


def section(ss, t, layers=6.0, seed=8):
    """corte: argila, manta preta (com caimento para a direita), camadas de lixo e terra"""
    # argila
    ss.poly([(SEC_X0, SEC_BOT - 20), (SEC_X1, SEC_BOT + 20), (SEC_X1, SEC_BOT + 150), (SEC_X0, SEC_BOT + 150)],
            fill=CLAY, ink=INK, w=4)
    # manta
    ss.line([(SEC_X0, SEC_BOT - 20), (SEC_X1, SEC_BOT + 20)], LINER, 22)
    rng = np.random.default_rng(seed)
    lh = (SEC_BOT - SEC_TOP) / 6
    n = int(math.ceil(layers))
    for k in range(n):
        f = clamp01(layers - k)
        y1 = SEC_BOT - 30 - k * lh
        y0 = y1 - lh * 0.72
        drop = (1 - ease(f)) * 500
        y0d, y1d = y0 - drop, y1 - drop
        a = int(255 * min(1, f * 2))
        ss.rect(SEC_X0, y0d, SEC_X1, y1d, (*HILL_L, a))
        for j in range(30):
            px = rng.uniform(SEC_X0 + 10, SEC_X1 - 10); py = rng.uniform(y0d + 8, y1d - 8)
            c = TRASH[rng.integers(len(TRASH))]
            r = rng.uniform(8, 18)
            ss.poly(A.ell_pts(px, py, r, r * 0.6, rng.uniform(0, 3), 8), fill=(*c, a))
        ss.rect(SEC_X0, y0d - lh * 0.28, SEC_X1, y0d, (*SOIL, a))   # terra por cima


def liner(ctx, lt):
    tm = ctx.wt("manta")
    img = xray_bg()
    ss = SS(W, H, s=2)
    layers = lerp(2.0, 5.0, ease(clamp01(lt / max(0.5, tm))))
    section(ss, lt, layers)
    u = ease(clamp01((lt - tm + 0.2) / 0.5))
    if u > 0:
        ss.line([(SEC_X0, SEC_BOT - 20), (SEC_X1, SEC_BOT + 20)], (255, 255, 255, int(200 * u)), 30 + 10 * u)
        ss.line([(SEC_X0, SEC_BOT - 20), (SEC_X1, SEC_BOT + 20)], LINER, 22)
        ss.text((540, SEC_BOT + 220), "MANTA DE PLÁSTICO", 66, "anton", fill=(255, 255, 255), stroke=7)
        ss.text((540, SEC_BOT + 300), "+ ARGILA", 52, "anton", fill=CLAY, stroke=6)
    ss.text((540, SEC_TOP - 110), "LIXO + TERRA", 64, "anton", fill=HILL_L, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.06, ease(clamp01(lt / 2))), cy=1200)


# ======================================================================= chorume
def leach(ctx, lt):
    tc = ctx.wt("canos")
    img = xray_bg()
    ss = SS(W, H, s=2)
    section(ss, lt, 5.0)
    rng = np.random.default_rng(5)
    for k in range(26):   # gotas descendo pelas camadas
        x = rng.uniform(SEC_X0 + 40, SEC_X1 - 40)
        ph = (lt * 0.45 + rng.uniform()) % 1
        y = lerp(SEC_TOP + 100, SEC_BOT - 30 + (x - SEC_X0) / (SEC_X1 - SEC_X0) * 40, ph)
        ss.ellipse(x, y, 11, 16, fill=(*LEACH, 230), ink=INK, w=2)
    # caldo correndo em cima da manta para a direita
    yb = lambda x: SEC_BOT - 20 + (x - SEC_X0) / (SEC_X1 - SEC_X0) * 40 - 18
    ss.line([(SEC_X0, yb(SEC_X0)), (SEC_X1, yb(SEC_X1))], (*LEACH, 200), 14)
    for k in range(10):
        ph = (lt * 0.6 + k / 10) % 1
        x = lerp(SEC_X0, SEC_X1, ph)
        ss.circle(x, yb(x), 9, fill=(220, 255, 240))
    # cano e tanque de tratamento
    u = ease(clamp01((lt - tc + 0.6) / 0.8))
    ss.rrect(820, SEC_BOT + 200, 1060, SEC_BOT + 330, 20, fill=(70, 80, 90), ink=INK, w=5)
    ss.line([(SEC_X1 - 20, yb(SEC_X1)), (SEC_X1 - 20, SEC_BOT + 200)], (100, 110, 120), 30)
    ss.line([(SEC_X1 - 20, yb(SEC_X1)), (SEC_X1 - 20, lerp(yb(SEC_X1), SEC_BOT + 200, u))], LEACH, 16)
    if u > 0.1: ss.rect(830, SEC_BOT + 322 - 110 * u, 1050, SEC_BOT + 322, (*LEACH, 220))
    ss.text((940, SEC_BOT + 380), "TRATAMENTO", 46, "anton", fill=(255, 255, 255), stroke=5)
    ss.text((360, SEC_BOT + 260), "CHORUME", 92, "anton", fill=LEACH, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.12, cy=1500, dx=-30)


# ======================================================================= bactérias sem ar → gás
def gas(ctx, lt):
    tb = ctx.wt("bactérias"); tg = ctx.wt("gás")
    img = xray_bg()
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(12)
    # pedaços de lixo grandes (zoom dentro da camada)
    for k in range(9):
        px, py = rng.uniform(80, 1000), rng.uniform(650, 1650)
        r = rng.uniform(80, 150)
        ss.poly(A.ell_pts(px, py, r, r * 0.6, rng.uniform(0, 3), 10), fill=TRASH[k % len(TRASH)], ink=INK, w=5)
    # bactérias (bastõezinhos roxos) mordendo
    u = ease(clamp01((lt - tb + 0.4) / 0.6))
    for k in range(24):
        a = rng.uniform(0, 6.28); bx, by = rng.uniform(80, 1000), rng.uniform(650, 1650)
        wig = 6 * math.sin(lt * 8 + k)
        L = 34 * u
        if L > 2:
            ss.line([(bx - L * math.cos(a), by - L * math.sin(a) + wig), (bx + L * math.cos(a), by + L * math.sin(a) - wig)],
                    (200, 120, 230), 20)
    # bolhas de gás subindo
    v = ease(clamp01((lt - tg + 1.4) / 1.0))
    for k in range(30):
        x = rng.uniform(60, 1020)
        ph = (lt * 0.5 + rng.uniform()) % 1
        y = lerp(1750, 520, ph)
        r = rng.uniform(10, 26) * v
        if r > 1: ss.circle(x + 14 * math.sin(ph * 9 + k), y, r, fill=(*GASC, 180), ink=(*INK, 180), w=2)
    # O₂ riscado
    ss.rrect(330, 330, 750, 470, 30, fill=(20, 30, 20, 210), ink=(255, 255, 255), w=5)
    ss.text((540, 400), "SEM AR", 80, "anton", fill=(255, 255, 255))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.12, 1.02, ease(clamp01(lt / 1.2))), cy=1100)


# ======================================================================= metano → energia
def energy(ctx, lt):
    tm = ctx.wt("Metade"); te = ctx.wt("energia")
    img = sky_bg()
    ss = SS(W, H, s=2)
    landfill(ss, -200, 760, 1500, 1000, lt, trucks=False)
    ss.rect(-10, 1495, W + 10, H + 10, (138, 120, 76))
    # poços (canos verticais) e coletor
    for x in (120, 300, 480):
        ss.rect(x - 14, 980, x + 14, 1420, (200, 200, 210))
        ss.rect(x - 22, 960, x + 22, 990, (150, 150, 160))
    ss.line([(120, 970), (800, 970)], (200, 200, 210), 26)
    for k in range(10):   # gás no cano
        ph = (lt * 0.8 + k / 10) % 1
        ss.circle(lerp(120, 800, ph), 970, 9, fill=GASC)
    # chama vermelha + gerador + lâmpada amarela
    fl = 1 + 0.15 * math.sin(lt * 13)
    ss.rect(780, 860, 820, 1500, (170, 170, 180))
    ss.poly([(770, 860), (800, 860 - 150 * fl), (830, 860)], fill=FLAME, ink=INK, w=4)
    ss.poly([(786, 860), (800, 860 - 80 * fl), (814, 860)], fill=(255, 200, 60))
    u = ease(clamp01((lt - te + 0.8) / 0.6))
    ss.rrect(860, 1300, 1040, 1500, 16, fill=(80, 110, 90), ink=INK, w=5)
    ss.text((950, 1400), "GERADOR", 34, "anton", fill=(255, 255, 255))
    ss.line([(950, 1300), (950, 1120)], (60, 60, 60), 8)
    for k in range(5):
        if u > 0:
            yy = lerp(1300, 1120, ((lt * 1.5 + k / 5) % 1))
            ss.circle(950, yy, 10, fill=ELEC)
    ss.circle(950, 1080, 50, fill=A.mixc((120, 120, 110), (255, 240, 150), u), ink=INK, w=5)
    if u > 0.2:
        ss.circle(950, 1080, 120 * u, fill=(*ELEC, int(90 * u)))
    # pizza 50% metano
    v = ease(clamp01((lt - tm + 0.3) / 0.6))
    cx, cy, r = 540, 600, 170
    ss.circle(cx, cy, r, fill=(170, 170, 190), ink=INK, w=6)
    pts = [(cx, cy)] + [(cx + r * math.cos(-math.pi / 2 + a), cy + r * math.sin(-math.pi / 2 + a))
                        for a in np.linspace(0, math.pi * v, 30)]
    if v > 0.02: ss.poly(pts, fill=GASC, ink=INK, w=5)
    ss.text((cx + 270, cy - 30), "METANO", 52, "anton", fill=GASC, stroke=6)
    ss.text((cx - 280, cy - 30), "CO₂", 52, "anton", fill=(220, 220, 235), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.0, ease(clamp01(lt / 1.0))), cy=1000)


# ======================================================================= anos 30: vazamento achado pelos urubus
def leak(ctx, lt):
    tv = ctx.wt("vazamentos")
    img = A.vgrad(W, H, [(0, SEPIA0), (1, SEPIA1)])
    ss = SS(W, H, s=2)
    ss.poly([(-20, 1200), (260, 1000), (520, 1160), (800, 980), (1100, 1150), (1100, 1940), (-20, 1940)],
            fill=(214, 186, 140), ink=SEPIA_D, w=4)
    # cano comprido
    ss.line([(-20, 1500), (1100, 1420)], SEPIA_D, 34)
    ss.line([(-20, 1500), (1100, 1420)], (160, 130, 96), 22)
    for x in range(40, 1100, 160):
        y = 1500 - (x + 20) / 1120 * 80
        ss.rect(x, y - 22, x + 12, y + 22, SEPIA_D)
    lx = 640; ly = 1500 - (lx + 20) / 1120 * 80
    u = ease(clamp01((lt - tv + 0.4) / 0.6))
    for k in range(4):   # cheiro escapando
        ph = (lt * 0.7 + k / 4) % 1
        ss.circle(lx + 30 * math.sin(ph * 8), ly - 30 - ph * 300, 16 + 30 * ph, fill=(*GASC, int(140 * u * (1 - ph))))
    # urubus em círculo em cima do vazamento
    for k in range(5):
        a = lt * 0.9 + k * 1.25
        cx = lx + 220 * math.cos(a); cy = 800 + 70 * math.sin(a)
        vulture(ss, cx, cy, 80, lt + k, bank=14 * math.sin(a), col=(70, 52, 36), ink=(70, 52, 36))
    # funcionário com binóculo apontando
    px, py = 170, 1330
    ss.line([(px, py), (px, py - 120)], SEPIA_D, 26)
    ss.circle(px, py - 150, 30, fill=SEPIA_D)
    ss.line([(px, py - 100), (px + 90, py - 170)], SEPIA_D, 14)
    ss.line([(px - 10, py), (px - 30, py + 90)], SEPIA_D, 16); ss.line([(px + 10, py), (px + 30, py + 90)], SEPIA_D, 16)
    ss.text((540, 520), "ANOS 30", 120, "anton", fill=(255, 246, 220), stroke=10, stroke_fill=SEPIA_D)
    if u > 0:
        ss.circle(lx, ly, 70, ink=(200, 60, 40), w=8)
        ss.text((lx, ly + 120), "VAZAMENTO!", 58, "anton", fill=(200, 60, 40), stroke=6, stroke_fill=(255, 246, 220))
    img.alpha_composite(ss.get())
    # grão de filme antigo
    g = A.vignette(img, 0.5)
    return A.cam(g, zoom=1.03 + 0.02 * math.sin(lt * 0.7), cy=1000, dx=2 * math.sin(lt * 23))


# ======================================================================= loop: o gás da cozinha → início
def kitchen(lt, tg):
    img = A.vgrad(W, H, [(0, (250, 232, 196)), (1, (232, 200, 160))])
    ss = SS(W, H, s=2)
    # azulejos
    for y in range(500, 1300, 90):
        for x in range(0, W, 90):
            ss.rrect(x + 4, y + 4, x + 86, y + 86, 8, fill=(236, 246, 240))
    # janela com o céu da tarde e um urubu
    ss.rrect(600, 520, 1000, 900, 10, fill=SKY1, ink=INK, w=8)
    ss.line([(800, 520), (800, 900)], INK, 8)
    vulture(ss, 860 + 20 * math.sin(lt), 690, 90, lt)
    # fogão e botijão
    ss.rect(-10, 1300, W + 10, H + 10, (190, 150, 110))
    ss.rrect(80, 1100, 520, 1700, 18, fill=(240, 240, 244), ink=INK, w=6)
    for k in (180, 420):
        ss.circle(k, 1100, 50, fill=(60, 60, 66), ink=INK, w=4)
    ss.rrect(130, 1300, 470, 1600, 14, fill=(60, 60, 70), ink=INK, w=5)
    ss.rrect(160, 1330, 440, 1440, 10, fill=(255, 150, 60, 120))
    for k in range(4):
        ss.circle(140 + k * 110, 1200, 20, fill=(200, 200, 210), ink=INK, w=3)
    ss.rrect(620, 1260, 900, 1700, 70, fill=(210, 60, 60), ink=INK, w=6)
    ss.rrect(700, 1200, 820, 1270, 12, fill=(170, 170, 180), ink=INK, w=5)
    ss.text((760, 1500), "GÁS", 70, "anton", fill=(255, 255, 255))
    u = ease(clamp01((lt - tg + 0.3) / 0.6))
    for k in range(7):   # cheiro de mercaptana subindo até a janela
        ph = (lt * 0.5 + k / 7) % 1
        x = lerp(760, 820, ph) + 40 * math.sin(ph * 7 + k)
        y = lerp(1180, 720, ph)
        ss.circle(x, y, 20 + 40 * ph, fill=(*GASC, int(170 * u * (1 - ph * 0.6))))
    img.alpha_composite(ss.get())
    return img


def loop(ctx, lt):
    tg = ctx.wt("gás")
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - (ctx.dur - 1.2)) / 1.0))
    hk = A.cam(hook_frame(tr), zoom=1.04 + 0.012 * math.sin(tr * 0.9), cy=900, dx=4 * math.sin(tr * 1.3))
    if k >= 1:
        return hk
    a = A.cam(kitchen(lt, tg), zoom=1.02 + 0.04 * lt / max(1, ctx.dur), cy=1000)
    if k <= 0:
        return a
    return Image.blend(a.convert("RGBA"), hk.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    img = scene_world(0.4)
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 860)
    w, h = int(s * 1.25), int(s * 0.9)
    ss = SS(w, h, s=2)
    vulture(ss, w / 2, h * 0.55, s * 0.5, 0.6, bank=0, head=2.2)
    return ss.get()
