"""Dia 12B — "E se você fosse uma gaivota no porto?" (formato CURTO; paleta: manhã de porto, céu azul-claro com nuvens
brancas, mar azul-marinho, casco vermelho-ferrugem com faixa preta, contêineres coloridos, gaivotão branco com costas
pretas e bico amarelo com pinta vermelha; raio-X azul-noite com água verde (empuxo), ar verde-menta claro e aço cinza;
ultravioleta em falsa cor violeta).

Cenas: hook (a gaivota batendo as asas e descendo de pata aberta sobre a amurada do navio gigante), steel (um bloco de
aço afunda num tanque; o navio do mesmo aço boia), vision (Visão do Bicho: o mar como você vê × em ultravioleta, os
peixes brilham), push (corte do casco: a água é empurrada para os lados e o nível sobe), back (setas verdes de baixo para
cima + balança: navio = água afastada), air (raio-X: o navio por dentro é quase todo ar), avg (barras de densidade: aço,
navio na média, água), salt (rio × mar: no mar o navio fica mais alto), loop (marcas da linha de carga: no rio a água sobe
pelas marcas; volta à gaivota pousando).
Fatos: Britannica (peso e empuxo); Gard ("Why do ships float?"); Håstad et al. 2005 (visão UV das gaivotas).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached, cloud

SKY0 = (120, 190, 240); SKY1 = (200, 232, 250); SEA0 = (30, 70, 130); SEA1 = (12, 34, 80)
HULL = (180, 52, 40); HULL_D = (120, 30, 26); HULL_B = (30, 30, 40); DECK = (230, 226, 220)
CONT = [(230, 120, 40), (40, 120, 200), (70, 160, 90), (220, 60, 60), (240, 200, 60), (120, 120, 140)]
GW = (250, 250, 248); GB = (36, 36, 44); GB_L = (70, 70, 84); BILL = (250, 200, 40); SPOT = (220, 40, 30); LEG = (230, 200, 100)
XR0 = (10, 20, 46); XR1 = (24, 46, 94); XRL = (150, 210, 255)
WATER = (60, 220, 140); AIR = (190, 255, 230); STEEL = (170, 176, 190); YEL = (255, 222, 40)
UV0 = (60, 20, 110); UV1 = (150, 80, 230); UVG = (230, 200, 255)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= a gaivota
def gull(ss, x, y, s, t=0.0, flap=None, feet=1.0, ang=0.0, alpha=255, eye=1.0):
    """gaivotão de lado, cabeça para a direita; origem = centro do corpo; s = meio comprimento do corpo"""
    a = alpha; iw = max(2, s * 0.03)
    def P(pts): return A.xf(pts, x, y, s, ang)
    f = (0.3 + 0.7 * math.sin(t * 9)) if flap is None else flap  # -1 (asa baixa) .. 1 (asa alta)
    # asa de trás (mais escura)
    wb = [(-0.1, -0.15), (-0.5, -0.4 - 1.3 * f), (-1.4, -0.5 - 1.9 * f), (-0.9, -0.3 - 0.9 * f), (-0.4, -0.05)]
    ss.poly(P(A.spline(wb, n=5)), fill=(*GB_L, a), ink=(*INK, a), w=iw)
    # patas
    if feet > 0.01:
        for dx in (-0.05, 0.12):
            kx, ky = P([(dx, 0.3)])[0]
            fx, fy = P([(dx + 0.05, 0.3 + 0.55 * feet)])[0]
            ss.line([(kx, ky), (fx, fy)], (*LEG, a), max(3, s * 0.05))
            ss.poly([(fx - s * 0.12, fy + s * 0.03), (fx + s * 0.16, fy + s * 0.05), (fx + s * 0.02, fy - s * 0.04)],
                    fill=(*LEG, a), ink=(*INK, a), w=max(2, iw * 0.6))
    # corpo
    body = A.spline([(-0.95, -0.02), (-0.5, -0.22), (0.2, -0.28), (0.55, -0.2), (0.62, 0.05), (0.3, 0.28),
                     (-0.4, 0.22), (-0.9, 0.06)], n=6)
    ss.poly(P(body), fill=(*GW, a), ink=(*INK, a), w=iw)
    # cauda
    ss.poly(P([(-0.85, -0.04), (-1.25, -0.12), (-1.2, 0.1), (-0.85, 0.08)]), fill=(*GW, a), ink=(*INK, a), w=iw)
    ss.poly(P([(-1.1, -0.1), (-1.25, -0.12), (-1.22, 0.1), (-1.08, 0.08)]), fill=(*GB, a))
    # cabeça
    hx, hy = P([(0.72, -0.32)])[0]
    ss.circle(hx, hy, s * 0.26, fill=(*GW, a), ink=(*INK, a), w=iw)
    # bico amarelo com pinta vermelha
    bill = [(0.9, -0.38), (1.32, -0.32), (1.36, -0.26), (1.2, -0.24), (0.92, -0.24)]
    ss.poly(P(bill), fill=(*BILL, a), ink=(*INK, a), w=max(2, iw * 0.8))
    ss.circle(*P([(1.2, -0.25)])[0], s * 0.035, fill=(*SPOT, a))
    # olho claro com anel
    ex, ey = P([(0.8, -0.38)])[0]
    r = s * 0.06 * eye
    ss.circle(ex, ey, r * 1.3, fill=(*SPOT, a))
    ss.circle(ex, ey, r, fill=(250, 236, 170, a))
    ss.circle(ex + r * 0.1, ey, r * 0.5, fill=(10, 10, 10, a))
    ss.circle(ex - r * 0.2, ey - r * 0.3, r * 0.2, fill=(255, 255, 255, a))
    # asa da frente (costas pretas com pontas brancas)
    wf = [(0.2, -0.2), (-0.2, -0.45 - 1.1 * f), (-0.9, -0.7 - 1.7 * f), (-1.5, -0.75 - 2.0 * f), (-0.9, -0.42 - 1.0 * f),
          (-0.3, -0.1)]
    ss.poly(P(A.spline(wf, n=5)), fill=(*GB, a), ink=(*INK, a), w=iw)
    tip = P([(-1.5, -0.75 - 2.0 * f)])[0]
    ss.circle(tip[0], tip[1], s * 0.05, fill=(*GW, a))


# ======================================================================= o navio
def ship(ss, x, wl, L, sink=0.0, alpha=255, marks=False, cont=True):
    """navio de lado, proa para a direita; x = centro; wl = y da linha d'água; L = comprimento"""
    a = alpha
    hgt = L * 0.11
    top = wl - hgt * (0.62 - sink)
    bot = top + hgt
    pts = [(x - L * 0.5, top), (x + L * 0.46, top - hgt * 0.06), (x + L * 0.5, top - hgt * 0.1),
           (x + L * 0.44, bot), (x - L * 0.46, bot), (x - L * 0.5, bot - hgt * 0.3)]
    ss.poly(pts, fill=(*HULL, a), ink=(*INK, a), w=max(3, L * 0.004))
    ss.poly([(x - L * 0.5, top), (x + L * 0.46, top - hgt * 0.06), (x + L * 0.5, top - hgt * 0.1),
             (x + L * 0.488, top + hgt * 0.22), (x - L * 0.5, top + hgt * 0.22)], fill=(*HULL_B, a))
    if cont:
        cw = L * 0.045; ch = hgt * 0.32
        rng = np.random.default_rng(11)
        for col in range(16):
            cx0 = x - L * 0.38 + col * cw * 1.02
            if cx0 > x + L * 0.36: break
            for row in range(rng.integers(2, 5)):
                c = CONT[rng.integers(0, len(CONT))]
                y1 = top - row * ch
                ss.rect(cx0, y1 - ch, cx0 + cw, y1, (*c, a))
                ss.line([(cx0, y1 - ch), (cx0 + cw, y1 - ch)], (*A.mixc(c, (0, 0, 0), 0.4), a), 2)
        # ponte de comando
        bx = x - L * 0.44
        ss.rect(bx, top - hgt * 1.5, bx + L * 0.06, top, (*DECK, a))
        for k in range(4):
            ss.rect(bx + L * 0.006, top - hgt * 1.4 + k * hgt * 0.3, bx + L * 0.054, top - hgt * 1.3 + k * hgt * 0.3,
                    (60, 90, 130, a))
    if marks:
        mx = x + L * 0.1
        for k, lab in enumerate(["D", "M"]):
            yy = wl - hgt * 0.04 - k * hgt * 0.12
            ss.line([(mx, yy), (mx + L * 0.06, yy)], (255, 255, 255, a), max(3, L * 0.004))
            ss.text((mx + L * 0.075, yy), lab, max(20, int(L * 0.03)), "mont-Black", fill=(255, 255, 255, a), anchor="lm")
    return top, bot


def harbor_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.5, SKY1), (0.5001, SEA0), (1, SEA1)])
        for k, (cx, cy, s) in enumerate([(220, 260, 1.0), (820, 420, 0.8), (520, 160, 0.6)]):
            cl = cloud(int(420 * s), int(180 * s), seed=k, col=(255, 255, 255), a=220)
            A.paste_c(img, cl, cx, cy)
        # guindastes do porto ao fundo
        ss = SS(W, H, s=1)
        for k, gx in enumerate((120, 980)):
            ss.line([(gx, 960), (gx, 640)], (150, 170, 190), 14)
            ss.line([(gx - 60, 650), (gx + 160 * (1 if k == 0 else -1), 650)], (150, 170, 190), 12)
        img.alpha_composite(ss.get())
        return img
    return cached("harbor", mk).copy()


def sea_lines(img, t, y0=960, a=110):
    ss = SS(W, H, s=1)
    for k in range(12):
        y = y0 + 20 + k * k * 6
        ss.line([(x, y + 5 * math.sin(x * 0.015 + t * 1.5 + k)) for x in range(-20, W + 40, 40)],
                (200, 230, 255, int(a * (1 - k / 12))), 3)
    img.alpha_composite(ss.get())


# ======================================================================= cena 1: gancho
def hook_frame(t):
    img = harbor_bg()
    ss = SS(W, H, s=2)
    ship(ss, 620, 1010, 1500)
    img.alpha_composite(ss.get())
    sea_lines(img, t, 1010)
    ss = SS(W, H, s=2)
    gy = 1560 + 22 * math.sin(t * 1.4)
    gull(ss, 620, gy, 280, t=t * 0.9, ang=-6, feet=1.0)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.3)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.8), dx=10 * math.sin(lt * 0.6),
                 rot=0.6 * math.sin(lt * 0.7))


# ======================================================================= cena 2: aço afunda × navio boia
def tank(ss, x0, x1, y0, y1, wl, col=(60, 140, 220)):
    ss.rect(x0, wl, x1, y1, (*col, 150))
    ss.line([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], (230, 240, 255), 8)
    ss.line([(x0, wl), (x1, wl)], (200, 230, 255), 4)


def steel(ctx, lt):
    img = A.vgrad(W, H, [(0, (230, 240, 248)), (1, (180, 200, 220))])
    tb = ctx.wt("boia")
    ss = SS(W, H, s=2)
    tank(ss, 60, 520, 600, 1500, 900)
    tank(ss, 560, 1020, 600, 1500, 900)
    # bloco de aço caindo e afundando
    u = clamp01(lt / 1.6); yb = lerp(500, 1380, ease(u))
    ss.rrect(220, yb - 60, 360, yb + 60, 10, fill=STEEL, ink=INK, w=5)
    ss.text((290, yb), "AÇO", 40, "mont-Black", fill=INK)
    for k in range(5):  # bolhas
        v = (lt * 1.2 + k / 5) % 1
        if u > 0.3: ss.circle(260 + k * 20, lerp(yb - 80, 900, v), 9, fill=(255, 255, 255, int(200 * (1 - v))))
    # o navio do mesmo aço, boiando
    bob = 8 * math.sin(lt * 2)
    v = ease(clamp01((lt - tb + 0.8) / 0.8))
    ship(ss, 790, 900 + bob, 380, alpha=int(255 * max(0.15, v)))
    ss.text((290, 1580), "afunda", 54, "anton", fill=INK)
    if v > 0.2: ss.text((790, 1580), "BOIA", 64, "anton", fill=(40, 150, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: Visão do Bicho (ultravioleta)
def sea_top(t, uv=False):
    img = A.vgrad(W, H, [(0, UV1 if uv else (40, 110, 170)), (1, UV0 if uv else (14, 50, 100))])
    ss = SS(W, H, s=2)
    for k in range(18):  # ondinhas
        y = 120 + k * 100
        ss.line([(x, y + 10 * math.sin(x * 0.01 + t + k)) for x in range(-20, W + 40, 40)],
                (*(UVG if uv else (150, 200, 240)), 70), 4)
    rng = np.random.default_rng(6)
    for k in range(26):  # cardume perto da superfície
        cx = (rng.uniform(0, W) + t * 60) % (W + 200) - 100; cy = 1050 + rng.uniform(-260, 260)
        if uv:
            ss.oval(cx, cy, 46, 16, 0.1, fill=(255, 245, 255, 255))
            ss.circle(cx, cy, 60, fill=(*UVG, 60))
        else:
            ss.oval(cx, cy, 46, 16, 0.1, fill=(60, 110, 150, 110))
        ss.poly([(cx - 44, cy), (cx - 70, cy - 16), (cx - 70, cy + 16)], fill=(255, 245, 255, 255) if uv else (60, 110, 150, 110))
    img.alpha_composite(ss.get())
    return img


def vision(ctx, lt):
    hum = sea_top(lt, False); uvi = sea_top(lt, True)
    u = easeio(clamp01((lt - 0.3) / 1.2))
    R = u * 1500
    m = Image.new("L", (W, H), 0)
    if R > 1:
        ms = SS(W, H, s=1); ms.circle(540, 1050, R, fill=(255, 255, 255, 255))
        m = ms.get().split()[3].filter(ImageFilter.GaussianBlur(24))
    img = Image.composite(uvi, hum, m)
    ss = SS(W, H, s=2)
    if R > 1: ss.circle(540, 1050, R, ink=(*UVG, int(220 * (1 - u) + 30)), w=8)
    # pontas das asas na borda (POV de cima)
    f = math.sin(lt * 5)
    for sgn in (-1, 1):
        x0 = 540 + sgn * 600
        ss.poly([(x0, 1960), (x0 + sgn * 40, 1500 + 60 * f), (x0 + sgn * 200, 1600 + 60 * f), (x0 + sgn * 220, 1960)],
                fill=GB, ink=INK, w=5)
        ss.circle(x0 + sgn * 40, 1500 + 60 * f, 22, fill=GW)
    ss.text((540, 560), "você: só azul" if u < 0.5 else "eu: os peixes brilham", 56, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.35)


# ======================================================================= raio-X
def xray_bg():
    return cached("xr", lambda: A.vgrad(W, H, [(0, XR1), (1, XR0)])).copy()


def grid(img, a=36):
    ss = SS(W, H, s=1)
    for x in range(0, W, 90): ss.line([(x, 0), (x, H)], (*XRL, a), 2)
    for y in range(0, H, 90): ss.line([(0, y), (W, y)], (*XRL, a), 2)
    img.alpha_composite(ss.get())


def hull_section(ss, cx, wl, wd, dep, fill=(60, 80, 120, 200), inner=False):
    """corte transversal do casco (U); devolve contorno"""
    top = wl - dep * 0.6
    pts = A.spline([(cx - wd / 2, top), (cx - wd / 2, wl + dep * 0.25), (cx - wd * 0.42, wl + dep * 0.4),
                    (cx, wl + dep * 0.42), (cx + wd * 0.42, wl + dep * 0.4), (cx + wd / 2, wl + dep * 0.25),
                    (cx + wd / 2, top)], n=6, closed=False)
    ss.poly(pts, fill=fill, ink=(220, 230, 250), w=10)
    return pts


def push(ctx, lt):
    img = xray_bg(); grid(img)
    te = ctx.wt("empurra")
    u = ease(clamp01((lt - te + 0.5) / 1.0))
    wl0 = 1000; wl = wl0 - 90 * u
    ss = SS(W, H, s=2)
    ss.rect(0, wl, W, H, (*WATER, 70))
    ss.line([(0, wl), (W, wl)], (*WATER, 230), 6)
    # casco descendo na água
    cy = lerp(780, wl + 40, u)
    hull_section(ss, 540, cy, 560, 520)
    # setas verdes para os lados
    for sgn in (-1, 1):
        for k in range(3):
            yy = cy + 40 + k * 70
            v = (lt * 1.2 + k / 3) % 1
            x0 = 540 + sgn * (300 + 120 * v)
            A.arrow(ss, x0, yy, x0 + sgn * 150, yy - 20, (*WATER, int(255 * u * (1 - 0.5 * v))), w=24)
    ss.text((900, wl - 60), "+ água", 48, "mont-Black", fill=WATER, anchor="rm", stroke=5) if u > 0.5 else None
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


def back(ctx, lt):
    img = xray_bg(); grid(img)
    tv = ctx.wt("volta"); ta = ctx.wt("afastada")
    wl = 860
    ss = SS(W, H, s=2)
    ss.rect(0, wl, W, H, (*WATER, 70))
    ss.line([(0, wl), (W, wl)], (*WATER, 230), 6)
    hull_section(ss, 540, wl + 40, 560, 520)
    u = ease(clamp01((lt - tv + 0.4) / 0.6))
    for k in range(5):
        x = 540 + (k - 2) * 110
        y0 = wl + 340 + 30 * math.sin(lt * 4 + k)
        A.arrow(ss, x, y0 + 160, x, y0, (*WATER, int(255 * u)), w=32)
    # balança: navio = bloco de água afastada
    v = ease(clamp01((lt - ta + 0.4) / 0.6))
    if v > 0:
        bx, by = 540, 1560
        ss.line([(bx - 330, by), (bx + 330, by)], (255, 255, 255, int(255 * v)), 10)
        ss.poly([(bx, by), (bx - 40, by + 80), (bx + 40, by + 80)], fill=(255, 255, 255, int(255 * v)))
        ship(ss, bx - 230, by - 32, 220, alpha=int(255 * v), cont=True)
        ss.rrect(bx + 150, by - 110, bx + 310, by - 6, 12, fill=(*WATER, int(200 * v)), ink=INK, w=4)
        ss.text((bx, by + 130), "=", 80, "anton", fill=(255, 255, 255, int(255 * v)), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.02 * math.sin(lt * 0.8))


def air(ctx, lt):
    img = xray_bg(); grid(img)
    ta = ctx.wt("ar")
    u = ease(clamp01((lt - ta + 0.5) / 0.6))
    ss = SS(W, H, s=2)
    L = 1000; x = 540; wl = 960; hgt = L * 0.32
    top = wl - hgt * 0.55; bot = top + hgt
    pts = [(x - L * 0.5, top), (x + L * 0.5, top - 20), (x + L * 0.44, bot), (x - L * 0.46, bot)]
    ss.poly(pts, fill=(*A.mixc((40, 60, 100), AIR, 0.35 * u), 220), ink=STEEL, w=14)
    # anteparas (paredes finas de aço)
    for k in range(1, 6):
        xx = x - L * 0.5 + k * L / 6
        ss.line([(xx, top + 8), (xx, bot - 8)], (*STEEL, 230), 7)
    ss.line([(x - L * 0.47, top + hgt * 0.5), (x + L * 0.47, top + hgt * 0.5)], (*STEEL, 230), 7)
    # bolinhas de ar flutuando nos compartimentos
    rng = np.random.default_rng(9)
    for k in range(int(70 * u)):
        px = rng.uniform(x - L * 0.44, x + L * 0.42); py = rng.uniform(top + 20, bot - 30)
        ss.circle(px + 6 * math.sin(lt * 2 + k), py + 6 * math.cos(lt * 2 + k), 10, fill=(*AIR, 220))
    ss.rect(0, wl, W, H, (*WATER, 50))
    ss.line([(0, wl), (W, wl)], (*WATER, 220), 6)
    ss.text((x - L * 0.3, top - 60), "aço: só as paredes", 46, "mont-Black", fill=STEEL, anchor="lm", stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 - 0.03 * lt / max(1, ctx.dur), dy=-20)


def avg(ctx, lt):
    img = xray_bg(); grid(img)
    ss = SS(W, H, s=2)
    base = 1500; unit = 110
    bars = [("AÇO", 7.85, STEEL, ctx.wt("aço")), ("NAVIO", 0.6, (220, 90, 70), ctx.wt("média")),
            ("ÁGUA", 1.0, WATER, ctx.wt("água"))]
    for i, (lab, val, col, t0) in enumerate(bars):
        u = ease(clamp01((lt - t0 + 0.6) / 0.6))
        x = 220 + i * 320
        h = min(val, 8) * unit * u
        ss.rrect(x - 90, base - h, x + 90, base, 14, fill=col, ink=INK, w=5)
        ss.text((x, base + 70), lab, 54, "anton", fill=(255, 255, 255), stroke=6)
    # linha da água
    ss.line([(80, base - unit), (1000, base - unit)], (*WATER, 230), 6)
    ss.text((1000, base - unit - 40), "água = 1", 40, "mont-Black", fill=WATER, anchor="rm", stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.02 * math.sin(lt * 0.8), dy=-60)


def salt(ctx, lt):
    img = A.vgrad(W, H, [(0, (246, 240, 228)), (1, (222, 214, 200))])
    tm = ctx.wt("mar")
    ss = SS(W, H, s=2)
    for i, (lab, col, rise) in enumerate([("RIO", (110, 180, 230), 0.0), ("MAR", (20, 70, 150), 1.0)]):
        x0 = 60 + i * 500; x1 = x0 + 460
        wl = 1000
        ss.rect(x0, wl, x1, 1560, (*col, 230))
        ss.line([(x0, 640), (x0, 1560), (x1, 1560), (x1, 640)], (255, 255, 255), 8)
        if i == 1:
            rng = np.random.default_rng(1)
            for k in range(40):
                ss.circle(rng.uniform(x0 + 20, x1 - 20), rng.uniform(wl + 30, 1530), 5, fill=(255, 255, 255, 170))
        u = ease(clamp01((lt - tm + 0.4) / 0.8)) * rise
        ship(ss, (x0 + x1) / 2, wl + 6 * math.sin(lt * 2 + i), 400, sink=-0.4 * u)
        ss.text(((x0 + x1) / 2, 1640), lab, 64, "anton", fill=INK)
        if i == 1 and u > 0.3:
            for k in range(3):
                xx = x0 + 130 + k * 100
                A.arrow(ss, xx, 1300, xx, 1140, (*WATER, int(255 * u)), w=26)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 9: marcas no casco + loop
def marks_frame(lt, u):
    img = harbor_bg()
    ss = SS(W, H, s=2)
    # o casco bem de perto (vermelho, faixa preta em cima)
    ss.rect(-10, 420, W + 10, 1400, HULL)
    ss.rect(-10, 420, W + 10, 520, HULL_B)
    for k in range(9):
        ss.circle(60 + k * 125, 470, 12, fill=(90, 90, 100))
    # marcas da linha de carga
    mx, my = 380, 900
    ss.circle(mx, my, 90, ink=(255, 255, 255), w=12)
    ss.line([(mx - 140, my), (mx + 140, my)], (255, 255, 255), 12)
    for yy, lab, nome in ((my - 40, "M", "mar"), (my - 150, "D", "rio")):
        ss.line([(mx + 210, yy), (mx + 370, yy)], (255, 255, 255), 12)
        ss.text((mx + 400, yy), lab, 60, "mont-Black", fill=(255, 255, 255), anchor="lm")
        ss.text((mx + 480, yy), nome, 44, "mont-Bold", fill=(255, 255, 255), anchor="lm")
    img.alpha_composite(ss.get())
    # água subindo pelo casco
    wl = int(1010 - 170 * u)
    sea = A.vgrad(W, H - wl, [(0, (*SEA0, 235)), (1, (*SEA1, 255))])
    img.alpha_composite(sea, (0, wl))
    sea_lines(img, lt, wl)
    return A.vignette(img, 0.3)


def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    ta = ctx.wt("afunda")
    tp = ctx.wt("pouso")
    u = ease(clamp01((lt - ta + 0.5) / 1.0))
    a = marks_frame(lt, u)
    b = hook_frame(tr)
    v = easeio(clamp01((lt - tp + 0.5) / 0.6))
    img = Image.blend(a, b, v) if v > 0 else a
    return A.cam(img, zoom=lerp(1.1, 1.05 + 0.02 * math.sin(tr * 0.8), v), dx=10 * math.sin(tr * 0.6) * v,
                 rot=0.6 * math.sin(tr * 0.7) * v)


# ======================================================================= capa
def cover_bg(cv):
    img = harbor_bg()
    ss = SS(W, H, s=2)
    ship(ss, 620, 1010, 1500)
    img.alpha_composite(ss.get())
    sea_lines(img, 0.5, 1010)
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 820) * 0.42
    w, h = int(s * 3.2), int(s * 3.0)
    ss = SS(w, h, s=2)
    gull(ss, w * 0.55, h * 0.6, s, flap=0.25, feet=0.9, eye=1.6, ang=-4)
    return ss.get()
