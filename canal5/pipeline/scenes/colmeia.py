"""Dia 25A — "E se você fosse uma abelha na colmeia?" (formato CURTO; paleta: dentro da colmeia, breu chocolate com
favo dourado-mel translúcido, cera marfim, abelha âmbar com listras café; raio-X azul-noite com glândulas e escamas de
cera branco-gelo; tremor do favo em ciano; lousa verde-garrafa com giz creme; mel em âmbar).

Cenas: hook (macro: a abelha na borda do favo, colando uma escama de cera na parede de um hexágono que cresce),
glands (raio-X da barriga: 4 pares de glândulas acendem e soltam escamas), cost (balança: 1 bloco de cera × 8 potes de
mel), hexa (círculos deixam buraco, quadrados gastam mais parede, hexágonos encaixam), vision (Visão do Bicho: favo no
breu, patas na borda, anéis ciano do tremor de uma dançarina), store (favo enchendo de mel, contador 20 kg), proof
(lousa: grade de hexágonos e o carimbo 1999), loop (régua riscada, a barriga brilha → volta ao quadro inicial).
Fatos: 8 glândulas de cera (4 pares); ~8 kg de mel por 1 kg de cera (Whitcomb 1946: 6,66–8,80); 1 kg de cera guarda
~22 kg de mel; teorema do favo (Hales 1999); abelhas sentem a vibração do favo pelas patas (Tautz; Nieh & Tautz 2000).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

DARK0 = (44, 26, 16); DARK1 = (18, 10, 6)
COMB = (236, 176, 52); COMB_D = (170, 112, 28); COMB_L = (255, 222, 130)
WAX = (252, 242, 214); WAX_D = (214, 196, 150)
HONEY = (232, 140, 20); HONEY_L = (255, 196, 70)
BEE = (240, 172, 36); BEE_D = (64, 38, 22); BEE_T = (196, 138, 44); WING = (230, 244, 255)
XR0 = (14, 22, 58); XR1 = (30, 46, 100); ICE = (210, 240, 255)
CYAN = (80, 232, 240); GOLD = (255, 210, 50); RED = (236, 64, 56)
BOARD = (30, 74, 60); CHALK = (246, 236, 206)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= hexágonos
def hex_pts(x, y, R, rot=0.0):
    return [(x + R * math.cos(rot + k * math.pi / 3), y + R * math.sin(rot + k * math.pi / 3)) for k in range(6)]


def comb_grid(ss, x0, y0, x1, y1, R, t=0.0, seed=1, fillfn=None, wall=COMB_D, w=None):
    """grade de hexágonos de ponta para cima (como o favo); fillfn(i, j, x, y) -> cor ou None"""
    w = w or max(3, R * 0.16)
    dx = R * math.sqrt(3); dy = R * 1.5
    j = 0
    y = y0
    while y < y1 + R:
        x = x0 + (dx / 2 if j % 2 else 0)
        i = 0
        while x < x1 + R:
            c = fillfn(i, j, x, y) if fillfn else COMB
            if c is not None:
                ss.poly(hex_pts(x, y, R * 0.98, math.pi / 6), fill=c, ink=wall, w=w)
            x += dx; i += 1
        y += dy; j += 1


def comb_bg(key="cb_bg", R=70, light=1.0):
    def mk():
        im = A.vgrad(W, H, [(0, DARK0), (1, DARK1)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(5)

        def f(i, j, x, y):
            r = rng.uniform()
            base = A.mixc(COMB, HONEY, 0.5) if r < 0.45 else (A.mixc(COMB_D, DARK0, 0.35) if r < 0.75 else WAX_D)
            return A.mixc(base, DARK1, 0.25 + 0.5 * abs(y - 1100) / 1300)
        comb_grid(ss, -40, -40, W + 40, H + 40, R, fillfn=f, wall=(110, 66, 20))
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(4))
    return cached(key, mk).copy()


# ======================================================================= abelha (de lado), olho grande opcional
def bee(ss, x, y, s, t=0.0, ang=0.0, flip=1, wing=1.0, eye=1.0, flakes=0.0):
    """origem = tórax; s ~ comprimento do tórax; cabeça para a direita (flip=-1 → esquerda)"""
    def P(pts): return A.xf(pts, x, y, s, ang, flip)
    iw = max(2, s * 0.05)
    fl = math.sin(t * 2 * math.pi * 9) * wing
    for k, (dx, L) in enumerate(((-0.1, 1.5), (-0.4, 1.1))):
        a = math.radians(-70 - 35 * fl - k * 18)
        tip = (dx + math.cos(a) * L, -0.3 + math.sin(a) * L)
        pts = A.spline([(dx, -0.3), (dx + (tip[0] - dx) * 0.5 - 0.25, (tip[1] - 0.3) * 0.5), tip,
                        (dx + (tip[0] - dx) * 0.5 + 0.25, (tip[1] - 0.3) * 0.5 + 0.1)], n=6)
        ss.poly(P(pts), fill=(*WING, 150), ink=(90, 110, 140), w=iw * 0.6)
    for k in range(3):
        bx = -0.25 + k * 0.3
        sw = 0.08 * math.sin(t * 6 + k * 2)
        ss.line(P([(bx, 0.35), (bx - 0.2 + sw, 0.75), (bx - 0.1 + sw, 1.05)]), BEE_D, max(2, s * 0.07))
    ab = A.ell_pts(-1.05, 0.1, 0.85, 0.6, 15)
    ss.poly(P(ab), fill=BEE, ink=INK, w=iw)
    for k in range(3):
        band = A.ell_pts(-0.75 - k * 0.32, 0.1 + k * 0.03, 0.1, 0.55 - k * 0.06, 15)
        ss.poly(P(band), fill=BEE_D)
    if flakes > 0:  # escamas de cera saindo da barriga
        for k in range(4):
            fx, fy = P([(-0.6 - k * 0.3, 0.68 + 0.04 * k)])[0]
            ss.oval(fx, fy, s * 0.12 * flakes, s * 0.07 * flakes, math.degrees(ang) + 10 * k, fill=WAX, ink=WAX_D, w=2)
    ss.poly(P([(-1.85, 0.25), (-2.15, 0.35), (-1.85, 0.4)]), fill=BEE_D)
    ss.poly(P(A.ell_pts(0, 0, 0.5, 0.48, 0)), fill=BEE_T, ink=INK, w=iw)
    for k in range(10):
        a = math.pi * 1.1 + k * 0.18
        ss.line(P([(0.45 * math.cos(a), 0.45 * math.sin(a)), (0.6 * math.cos(a), 0.6 * math.sin(a))]), (232, 196, 100), max(1, s * 0.03))
    hx = 0.72
    ss.poly(P(A.ell_pts(hx, 0.05, 0.34, 0.4, 0)), fill=BEE_D, ink=INK, w=iw)
    ex, ey = P([(hx + 0.08, -0.02)])[0]
    ss.oval(ex, ey, s * 0.2 * eye, s * 0.3 * eye, math.radians(ang), fill=(34, 22, 22), ink=(140, 100, 60), w=iw * 0.6)
    gx, gy = P([(hx + 0.04, -0.14)])[0]
    ss.circle(gx, gy, s * 0.075 * eye, fill=(255, 255, 255))
    ss.circle(gx + s * 0.06 * eye * flip, gy + s * 0.1 * eye, s * 0.03 * eye, fill=(255, 255, 255, 200))
    for k, d in enumerate((0, 0.12)):
        wob = 0.08 * math.sin(t * 5 + k)
        ss.line(P([(hx + 0.15, -0.3), (hx + 0.35 + d, -0.85 + wob), (hx + 0.7 + d, -0.95 + wob)]), BEE_D, max(2, s * 0.05))


# ======================================================================= cena 1: gancho (macro construindo o hexágono)
def hook_frame(t):
    img = comb_bg()
    ss = SS(W, H, s=2)
    # célula em construção, grande, no centro-baixo
    cx, cy, R = 560, 1240, 300
    pts = hex_pts(cx, cy, R, math.pi / 6)
    grow = 4.3 + 0.5 * math.sin(t * 1.6)  # quantos lados já estão prontos (de 6)
    ss.poly(pts, fill=(60, 34, 14, 200))
    for k in range(6):
        u = clamp01(grow - k)
        if u <= 0: continue
        p0, p1 = pts[k], pts[(k + 1) % 6]
        ss.line([p0, (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u))], WAX, 40)
        ss.line([p0, (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u))], (255, 255, 240), 10)
    # brilho na ponta que está crescendo
    k = int(grow); u = grow - k
    p0, p1 = pts[k % 6], pts[(k + 1) % 6]
    gx, gy = lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u)
    ss.circle(gx, gy, 46, fill=(255, 240, 180, 120))
    # escamas caindo e brilhando
    for k in range(5):
        ph = (t * 0.7 + k * 0.21) % 1
        ss.oval(820 - k * 40 + 30 * math.sin(t + k), lerp(980, 1180, ph), 26, 14, 20 * k + t * 60,
                fill=(*WAX, int(255 * (1 - ph))), ink=(*WAX_D, int(255 * (1 - ph))), w=2)
    # abelha colando a escama
    bee(ss, gx + 190, gy - 250 + 10 * math.sin(t * 3), 210, t=t, ang=-28 + 4 * math.sin(t * 2), flip=-1,
        wing=0.25, eye=1.25, flakes=0.9)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.42)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.4), rot=0.5 * math.sin(lt * 0.6))


# ======================================================================= cena 2: raio-X das glândulas
def glands(ctx, lt):
    img = A.vgrad(W, H, [(0, XR1), (1, XR0)])
    ss = SS(W, H, s=2)
    for k in range(14):  # grade de planta
        ss.line([(0, k * 150), (W, k * 150)], (60, 90, 160, 70), 2)
        ss.line([(k * 90, 0), (k * 90, H)], (60, 90, 160, 50), 2)
    # abdômen de baixo, enorme
    cx, cy = 540, 1000
    ss.poly(A.ell_pts(cx, cy, 330, 560, 0), fill=(60, 90, 170, 120), ink=ICE, w=8)
    for k in range(5):
        y = cy - 380 + k * 170
        ss.line([(cx - 300 + 30 * abs(k - 2), y), (cx + 300 - 30 * abs(k - 2), y)], (*ICE, 140), 4)
    tg = ctx.wt("glândulas")
    lit = 0
    for k in range(4):  # 4 pares = 8 glândulas
        y = cy - 260 + k * 170
        on = clamp01((lt - tg + 0.3 - k * 0.15) / 0.25)
        lit += on
        for sx in (-1, 1):
            gx = cx + sx * 140
            if on > 0: ss.oval(gx, y, 140, 60, 0, fill=(*GOLD, int(80 * on)))
            ss.oval(gx, y, 95, 38, 0, fill=A.mixc((70, 100, 170), GOLD, on), ink=ICE, w=4)
            # escama saindo
            te = ctx.wt("cera")
            e = ease(clamp01((lt - te + 0.4 - k * 0.1) / 0.6))
            if e > 0:
                ex = gx + sx * (60 + 260 * e); ey = y + 30 + 40 * e
                ss.oval(ex, ey, 70 * (0.5 + 0.5 * e), 34 * (0.5 + 0.5 * e), sx * 20 * e, fill=WAX, ink=WAX_D, w=3)
    if lit > 0.05: ss.text((cx, 1690), "%d" % round(lit * 2), 150, "anton", fill=GOLD, stroke=10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.05 * lt / max(1, ctx.dur), dy=-20 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: balança cera × mel
def honey_jar(ss, x, y, s, fill=1.0):
    ss.rrect(x - s * 0.5, y - s * 0.7, x + s * 0.5, y + s * 0.6, s * 0.18, fill=(255, 240, 210, 120), ink=INK, w=5)
    top = y + s * 0.55 - s * 1.15 * fill
    ss.rrect(x - s * 0.44, top, x + s * 0.44, y + s * 0.54, s * 0.12, fill=HONEY)
    ss.rect(x - s * 0.42, y - s * 0.86, x + s * 0.42, y - s * 0.7, fill=(190, 60, 40))
    ss.line([(x - s * 0.25, top + s * 0.15), (x - s * 0.25, y + s * 0.3)], (255, 220, 140, 160), max(3, s * 0.07))


def cost(ctx, lt):
    img = A.vgrad(W, H, [(0, (70, 40, 22)), (1, (24, 14, 8))])
    ss = SS(W, H, s=2)
    tq = ctx.wt("quilos")
    n = int(clamp01((lt - tq + 0.9) / 1.0) * 8 + 1e-6) if lt > tq - 0.9 else 0
    tilt = clamp01(n / 8) * 14 + 1.5 * math.sin(lt * 3)
    cx, cy = 540, 1000
    a = math.radians(tilt)
    L = 320
    lx, ly = cx - L * math.cos(a), cy - L * math.sin(a)
    rx, ry = cx + L * math.cos(a), cy + L * math.sin(a)
    ss.poly([(cx - 40, 1700), (cx + 40, 1700), (cx + 14, cy), (cx - 14, cy)], fill=(150, 110, 70), ink=INK, w=5)
    ss.rrect(cx - 200, 1690, cx + 200, 1740, 20, fill=(120, 84, 50), ink=INK, w=5)
    ss.line([(lx, ly), (rx, ry)], (200, 160, 110), 24)
    ss.circle(cx, cy, 30, fill=(230, 200, 150), ink=INK, w=5)
    for (px, py) in ((lx, ly), (rx, ry)):
        ss.line([(px, py), (px - 150, py + 300)], (230, 220, 200), 4)
        ss.line([(px, py), (px + 150, py + 300)], (230, 220, 200), 4)
        ss.poly(A.ell_pts(px, py + 310, 200, 34, 0), fill=(200, 170, 120), ink=INK, w=5)
    # bloco de cera (esquerda, sobe)
    ss.rrect(lx - 90, ly + 200, lx + 90, ly + 300, 16, fill=WAX, ink=INK, w=6)
    ss.text((lx, ly + 250), "1 kg", 52, "anton", fill=(120, 84, 40))
    ss.text((lx, ly + 440), "CERA", 54, "mont-Black", fill=WAX)
    # potes de mel (direita, desce)
    for k in range(n):
        col, row = k % 4, k // 4
        honey_jar(ss, rx - 105 + col * 70, ry + 250 - row * 110, 64)
    ss.text((rx, ry + 440), "MEL", 54, "mont-Black", fill=HONEY_L)
    # abelha preocupada no alto
    bee(ss, 820 + 20 * math.sin(lt * 2), 660 + 15 * math.sin(lt * 3), 100, t=lt, flip=1, eye=1.2)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 4: por que hexágono
def hexa(ctx, lt):
    img = A.vgrad(W, H, [(0, (250, 236, 200)), (1, (236, 206, 150))])
    ss = SS(W, H, s=2)
    th = ctx.wt("hexágonos"); te = ctx.wt("Encaixam")
    rows = [(640, "circ"), (970, "sq"), (1400, "hex")]
    reveal = [1.0, ease(clamp01((lt - 0.4) / 0.4)), ease(clamp01((lt - th + 0.3) / 0.5))]
    R = 70
    for (y0, kind), rv in zip(rows, reveal):
        if rv <= 0: continue
        al = int(255 * rv)
        if kind == "circ":
            for i in range(5):
                for j in range(2):
                    x = 200 + i * 2 * R + (R if j else 0); y = y0 + j * R * 1.75
                    ss.circle(x, y, R * 0.96, fill=(*COMB, al), ink=(*COMB_D, al), w=8)
            for i in range(4):  # buracos em vermelho
                ss.circle(200 + R + i * 2 * R, y0 + R * 0.6, 14, fill=(*RED, al))
            ss.text((930, y0 + 60), "buraco", 44, "mont-Black", fill=(*RED, al))
        elif kind == "sq":
            for i in range(5):
                for j in range(1):
                    x = 200 + i * 2 * R * 0.89; y = y0 + j * 2 * R * 0.89
                    ss.rect(x - R * 0.89, y - R * 0.89, x + R * 0.89, y + R * 0.89, fill=(*COMB, al))
                    ss.poly([(x - R * 0.89, y - R * 0.89), (x + R * 0.89, y - R * 0.89), (x + R * 0.89, y + R * 0.89), (x - R * 0.89, y + R * 0.89)],
                            ink=(*COMB_D, al), w=8)
            ss.text((930, y0), "+ parede", 44, "mont-Black", fill=(150, 90, 30, al))
        else:
            pk = 1 + 0.06 * math.sin(lt * 6) * clamp01((lt - te) / 0.3)
            dx = R * math.sqrt(3)
            for i in range(5):
                for j in range(3):
                    x = 180 + i * dx + (dx / 2 if j % 2 else 0); y = y0 + j * R * 1.5
                    ss.poly(hex_pts(x, y, R * pk, math.pi / 6), fill=(*HONEY_L, al), ink=(*COMB_D, al), w=8)
            ok = clamp01((lt - te) / 0.4)
            if ok > 0:
                ss.circle(940, y0 + 100, 60, fill=(60, 180, 90, int(255 * ok)), ink=INK, w=5)
                ss.line([(910, y0 + 100), (935, y0 + 128), (975, y0 + 75)], (255, 255, 255, int(255 * ok)), 14)
    # x vermelho nos dois de cima quando o hexágono entra
    xr = clamp01((lt - th) / 0.3)
    if xr > 0:
        for y0 in (720, 970):
            ss.line([(110, y0 - 90), (110 + 820 * xr, y0 - 90 + 180 * xr)], (*RED, 200), 14)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur), dy=-30 * ease(clamp01((lt - th) / 0.6)))


# ======================================================================= cena 5: Visão do Bicho (tremor no favo, no escuro)
def vision(ctx, lt):
    img = comb_bg("cb_dark", R=90)
    img = Image.blend(img, Image.new("RGBA", (W, H), (0, 0, 0, 255)), 0.62)
    ss = SS(W, H, s=2)
    tp = ctx.wt("patas")
    on = ease(clamp01((lt - tp + 0.8) / 0.5))
    # dançarina lá no meio, se sacudindo
    dx, dy = 560, 820
    wag = 26 * math.sin(lt * 2 * math.pi * 13)
    bee(ss, dx + wag * 0.3, dy, 130, t=lt, ang=-70 + wag * 0.4, flip=1, wing=0.3)
    # anéis ciano pelo favo (como se o favo inteiro tremesse)
    for k in range(5):
        r = 80 + ((lt * 380) + k * 170) % 900
        a = int(230 * on * (1 - r / 980))
        if a > 0:
            pts = [(dx + r * math.cos(q) * 1.0, dy + r * math.sin(q) * 0.82) for q in np.linspace(0, 2 * math.pi, 60)]
            ss.line(pts + [pts[0]], (*CYAN, a), 9)
    # paredes do favo acesas em ciano quando a onda passa
    R = 90; ddx = R * math.sqrt(3)
    for j in range(-1, 18):
        for i in range(-1, 8):
            x = i * ddx + (ddx / 2 if j % 2 else 0); y = j * R * 1.5
            d = math.hypot(x - dx, (y - dy) / 0.82)
            ph = math.sin((d - lt * 380) / 60)
            if ph > 0.75 and on > 0:
                ss.poly(hex_pts(x, y, R * 0.98, math.pi / 6), ink=(*CYAN, int(160 * on * (ph - 0.75) * 4)), w=5)
    # patas na borda (POV)
    for sx, k in ((-1, 0), (1, 1)):
        jit = 6 * math.sin(lt * 30 + k) * on
        ss.line([(540 + sx * 200, H + 60), (540 + sx * 330, 1650 + jit), (540 + sx * 470, 1560 + jit), (540 + sx * 520, 1640 + jit)], BEE_D, 30)
        ss.circle(540 + sx * 520, 1640 + jit, 34, fill=(*CYAN, int(140 * on)))
    img.alpha_composite(ss.get())
    img = A.compound_eye(img, cell=24, amount=0.3)
    return A.cam(A.vignette(img, 0.5), zoom=1.03 + 0.01 * math.sin(lt * 40) * on)


# ======================================================================= cena 6: 1 kg de cera guarda 20 kg de mel
def store(ctx, lt):
    img = comb_bg("cb_store", R=80, light=1.0)
    img = Image.blend(img, Image.new("RGBA", (W, H), (30, 16, 8, 255)), 0.35)
    ss = SS(W, H, s=2)
    tk = ctx.wt("quilos")
    u = ease(clamp01((lt - 0.2) / max(0.8, tk + 0.4)))
    R = 92; ddx = R * math.sqrt(3)
    cells = []
    for j in range(0, 12):
        for i in range(-1, 7):
            x = 60 + i * ddx + (ddx / 2 if j % 2 else 0); y = 520 + j * R * 1.5
            if y > 1660: continue
            cells.append((x, y))
    cells.sort(key=lambda p: -p[1])
    nfill = int(u * len(cells))
    for n, (x, y) in enumerate(cells):
        full = n < nfill
        ss.poly(hex_pts(x, y, R * 0.98, math.pi / 6), fill=HONEY if full else (70, 40, 18), ink=WAX, w=9)
        if full:
            ss.oval(x - R * 0.25, y - R * 0.3, R * 0.2, R * 0.1, -30, fill=(255, 230, 150, 170))
    kg = 22 * u
    ss.rrect(220, 560, 860, 730, 40, fill=(20, 12, 8, 230), ink=GOLD, w=6)
    ss.text((540, 645), "%d kg de mel" % round(kg), 96, "anton", fill=GOLD, stroke=0)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.05 * u)


# ======================================================================= cena 7: a lousa de 1999
def proof(ctx, lt):
    img = A.vgrad(W, H, [(0, BOARD), (1, (16, 44, 36))])
    ss = SS(W, H, s=2)
    ss.rrect(40, 300, 1040, 1720, 20, ink=(150, 100, 60), w=24)
    # grade de hexágonos desenhada a giz
    u = ease(clamp01(lt / 1.6))
    R = 80; ddx = R * math.sqrt(3); n = 0
    for j in range(5):
        for i in range(6):
            n += 1
            if n > u * 30: break
            x = 170 + i * ddx + (ddx / 2 if j % 2 else 0); y = 560 + j * R * 1.5
            ss.poly(hex_pts(x, y, R, math.pi / 6), ink=(*CHALK, 220), w=6)
    ss.text((540, 1300), "menor parede", 70, "mont-Black", fill=CHALK)
    ss.text((540, 1390), "para a mesma área", 58, "mont-ExtraBold", fill=(*CHALK, 200))
    # carimbo 1999
    ty = ctx.wt("1999")
    s = clamp01((lt - ty + 0.25) / 0.25)
    if s > 0:
        sc = lerp(1.8, 1.0, ease(s))
        ss.rrect(540 - 250 * sc, 1560 - 95 * sc, 540 + 250 * sc, 1560 + 95 * sc, 24, fill=(*RED, int(230 * s)), ink=(255, 255, 255, int(255 * s)), w=8)
        ss.text((540, 1560), "1999", int(150 * sc), "anton", fill=(255, 255, 255, int(255 * s)))
    # abelha olhando a lousa
    bee(ss, 900 + 10 * math.sin(lt * 2), 1805 + 12 * math.sin(lt * 3), 90, t=lt, flip=-1, eye=1.3)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 8: sem régua → loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.55) / (ctx.dur * 0.4)))
    base = hook_frame(tr)
    if k < 1:
        bg = comb_bg()
        ss = SS(W, H, s=2)
        tr_ = ctx.wt("régua")
        x = ease(clamp01((lt - tr_ + 0.1) / 0.4))
        # régua riscada
        ss.rrect(140, 620, 940, 760, 16, fill=(250, 220, 120), ink=INK, w=6)
        for i in range(17):
            ss.line([(170 + i * 45, 620), (170 + i * 45, 680 if i % 2 else 710)], INK, 5)
        if x > 0:
            ss.line([(140, 560), (140 + 800 * x, 560 + 260 * x)], (*RED, 230), 22)
        # barriga brilhando
        tb = ctx.wt("barriga")
        g = ease(clamp01((lt - tb + 0.2) / 0.4))
        bee(ss, 520, 1250, 210, t=lt, flip=-1, ang=-10, eye=1.25, flakes=0.5 + 0.5 * g, wing=0.3)
        if g > 0:
            ss.circle(680, 1330, 200 * g, fill=(*GOLD, int(70 * g)))
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.4), base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.03, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.4) * k,
                 rot=0.5 * math.sin(tr * 0.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = comb_bg()
    ss = SS(W, H, s=2)
    pts = hex_pts(540, 1180, 420, math.pi / 6)
    ss.poly(pts, fill=(60, 34, 14, 160), ink=WAX, w=40)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 700) * 0.26
    ss = SS(int(s * 5.0), int(s * 4.4), s=2)
    bee(ss, s * 2.7, s * 2.1, s, t=0.02, flip=1, wing=0.6, eye=1.35, flakes=1.0)
    return ss.get()
