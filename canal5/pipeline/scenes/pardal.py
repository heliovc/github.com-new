"""Dia 11B — "E se você fosse um pardal no supermercado?" (formato CURTO; paleta: luz fria de supermercado, branco-gelo
e verde-menta, piso de granilite cinza, gôndolas coloridas, faixa vermelha do leitor, pardal castanho com boné cinza e
babador preto; raio-X do leitor em azul-escuro com luz vermelha e pulsos amarelos (sinal elétrico).

Cenas: hook (do alto: o pardal na placa "CAIXA" pendurada, caixas lá embaixo, um BIP pisca), aisle (esteira: a caixa
passa no vidro do leitor, laser em X, "BIP!"), vision (Visão do Bicho: cabeça vista de cima com os dois cones de visão
quase em volta; caixa e porta acendem; pedacinho cego atrás), laser (o laser varre o código), bars (corte: luz entra,
preto engole, branco devolve), pulses (onda quadrada → 13 números), country (789 em destaque + bandeirinha), check
(conta do dígito verificador, ✓), loop (dígito errado → X e nada de bip; volta ao quadro inicial).
O código desenhado é um EAN-13 de verdade (7891234567895) com dígito verificador certo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

CEIL = (226, 240, 236); MINT = (120, 210, 180); MINT_D = (40, 140, 120); FLOOR = (196, 200, 200); FLOOR_D = (160, 166, 168)
BR = (150, 100, 60); BR_D = (96, 62, 36); BR_L = (196, 160, 116); GRAY = (150, 150, 156); CHEEK = (236, 232, 222)
LASER = (255, 40, 50); ELEC = (255, 222, 40); OKG = (40, 200, 90); BAD = (230, 40, 50)
PROD = [(230, 70, 60), (250, 180, 40), (60, 150, 230), (110, 190, 80), (240, 120, 170), (250, 240, 230)]
CODE = "7891234567895"
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= EAN-13
_L = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"]
_G = ["0100111", "0110011", "0011011", "0100001", "0011101", "0111001", "0000101", "0010001", "0001001", "0010111"]
_R = ["1110010", "1100110", "1101100", "1000010", "1011100", "1001110", "1010000", "1000100", "1001000", "1110100"]
_PAR = ["LLLLLL", "LLGLGG", "LLGGLG", "LLGGGL", "LGLLGG", "LGGLLG", "LGGGLL", "LGLGLG", "LGLGGL", "LGGLGL"]


def ean_bits(code=CODE):
    d = [int(c) for c in code]
    s = "101"
    for k, p in enumerate(_PAR[d[0]]):
        s += (_L if p == "L" else _G)[d[k + 1]]
    s += "01010"
    for k in range(7, 13): s += _R[d[k]]
    return s + "101"


BITS = ean_bits()


def barcode(ss, x0, y0, w, h, digits=True, hi=None, code=CODE, bg=(255, 255, 255)):
    """código EAN-13 desenhado (95 módulos). hi = {índice do dígito: cor} para destacar números"""
    m = w / 95.0
    ss.rect(x0 - m * 9, y0 - m * 4, x0 + w + m * 9, y0 + h + (m * 16 if digits else m * 4), bg)
    for i, b in enumerate(BITS):
        if b == "1":
            guard = i < 3 or 45 <= i < 50 or i >= 92
            ss.rect(x0 + i * m, y0, x0 + (i + 1) * m, y0 + h + (m * 6 if guard else 0), (12, 12, 16))
    if digits:
        fs = int(m * 9)
        pos = [x0 - m * 5] + [x0 + m * (3 + 7 * k + 3.5) for k in range(6)] + [x0 + m * (50 + 7 * k + 3.5) for k in range(6)]
        for k, (px, c) in enumerate(zip(pos, code)):
            col = (hi or {}).get(k, (12, 12, 16))
            ss.text((px, y0 + h + m * 10), c, fs, "mont-Black", fill=col)
    return m


# ======================================================================= cenário
def store_bg():
    def mk():
        im = A.vgrad(W, H, [(0, CEIL), (0.3, (200, 226, 220)), (0.31, FLOOR), (1, FLOOR_D)])
        ss = SS(W, H, s=1)
        for k in range(6):  # luminárias do teto
            y = 80 + k * 90
            ss.rrect(140 + k * 10, y, 940 - k * 10, y + 20, 8, fill=(255, 255, 250))
        rng = np.random.default_rng(5)
        for k in range(5):  # gôndolas ao fundo
            x = -40 + k * 240
            ss.rect(x, 380, x + 200, 600, (230, 232, 230))
            for j in range(4):
                for i in range(6):
                    ss.rect(x + 8 + i * 32, 392 + j * 52, x + 34 + i * 32, 432 + j * 52, PROD[rng.integers(0, 6)])
        for k in range(400):  # granilite
            ss.circle(rng.uniform(0, W), rng.uniform(600, H), rng.uniform(2, 5), fill=(140, 146, 150))
        # caixas lá embaixo (3 balcões em perspectiva)
        for k in range(3):
            x = 120 + k * 330
            ss.poly([(x, 1400), (x + 240, 1400), (x + 300, 1800), (x - 40, 1800)], fill=(80, 90, 100), ink=INK, w=3)
            ss.poly([(x + 20, 1400), (x + 220, 1400), (x + 260, 1700), (x - 20, 1700)], fill=(40, 46, 54))
            ss.rect(x + 70, 1520, x + 170, 1580, (60, 70, 80))
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(2.5))
    return cached("pd_bg", mk).copy()


# ======================================================================= pardal (de lado)
def sparrow(ss, x, y, s, t=0.0, flip=1, ang=0.0, peck=0.0, blink=False):
    """origem = centro do corpo; s ~ comprimento do corpo; cabeça para a direita (flip=-1 → esquerda)"""
    def P(pts): return A.xf(pts, x, y, s, ang, flip)
    iw = max(2, s * 0.025)
    bob = 0.04 * math.sin(t * 6) + 0.12 * peck
    # cauda
    ss.poly(P([(-0.45, 0.0), (-1.05, 0.12), (-1.08, 0.26), (-0.45, 0.2)]), fill=BR_D, ink=INK, w=iw)
    # pernas
    for dx in (-0.05, 0.12):
        ss.line(P([(dx, 0.38), (dx + 0.02, 0.62)]), (190, 140, 120), max(2, s * 0.035))
        ss.line(P([(dx - 0.1, 0.63), (dx + 0.14, 0.63)]), (190, 140, 120), max(2, s * 0.03))
    # corpo
    body = A.spline([(-0.55, 0.0), (-0.2, -0.32), (0.3, -0.3), (0.5, 0.0), (0.35, 0.36), (-0.2, 0.42), (-0.5, 0.2)], n=8)
    ss.poly(P(body), fill=BR, ink=INK, w=iw)
    ss.poly(P(A.spline([(0.45, 0.0), (0.35, 0.34), (-0.15, 0.4), (-0.1, 0.1), (0.25, -0.05)], n=6)), fill=(206, 200, 190))
    # asa com listras
    wing = A.spline([(-0.45, -0.05), (-0.05, -0.25), (0.25, -0.1), (0.05, 0.18), (-0.5, 0.15)], n=6)
    ss.poly(P(wing), fill=BR_D, ink=INK, w=iw)
    for k in range(3):
        ss.line(P([(-0.35 + k * 0.17, -0.1), (-0.25 + k * 0.17, 0.1)]), BR_L, max(2, s * 0.03))
    ss.poly(P(A.ell_pts(0.0, -0.08, 0.1, 0.04, 20)), fill=(240, 236, 226))
    # cabeça
    hx, hy = 0.5, -0.38 + bob
    ss.poly(P(A.ell_pts(hx, hy, 0.27, 0.25, 0)), fill=BR, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(hx + 0.02, hy - 0.1, 0.22, 0.13, 0)), fill=GRAY)
    ss.poly(P(A.ell_pts(hx + 0.08, hy + 0.08, 0.15, 0.1, -10)), fill=CHEEK)
    ss.poly(P([(hx + 0.12, hy + 0.12), (hx + 0.26, hy + 0.08), (hx + 0.2, hy + 0.34), (hx + 0.06, hy + 0.3)]), fill=(24, 20, 20))
    # bico
    ss.poly(P([(hx + 0.22, hy - 0.04), (hx + 0.44, hy + 0.04 + 0.08 * peck), (hx + 0.22, hy + 0.1)]), fill=(70, 60, 56), ink=INK, w=iw * 0.7)
    # olho grande
    ex, ey = P([(hx + 0.1, hy - 0.03)])[0]
    if blink:
        ss.line([(ex - s * 0.05, ey), (ex + s * 0.05, ey)], INK, max(2, s * 0.02))
    else:
        ss.circle(ex, ey, s * 0.065, fill=(14, 10, 10), ink=(250, 250, 250), w=max(1, s * 0.012))
        ss.circle(ex - s * 0.02, ey - s * 0.022, s * 0.022, fill=(255, 255, 255))
    ss.line(P([(hx - 0.12, hy - 0.02), (hx + 0.02, hy - 0.06)]), BR_D, max(2, s * 0.04))


def hanging_sign(ss, cx, cy, w=520, h=150, txt="CAIXA"):
    ss.line([(cx - w * 0.35, 0), (cx - w * 0.35, cy - h / 2)], (120, 130, 130), 6)
    ss.line([(cx + w * 0.35, 0), (cx + w * 0.35, cy - h / 2)], (120, 130, 130), 6)
    ss.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 24, fill=MINT_D, ink=INK, w=6)
    ss.text((cx, cy), txt, int(h * 0.6), "anton", fill=(255, 255, 255))


# ======================================================================= cena 1: gancho
def hook_frame(t):
    img = store_bg()
    ss = SS(W, H, s=2)
    # bip piscando num dos caixas lá embaixo
    ph = (t * 0.9) % 1
    if ph < 0.35:
        ss.circle(620, 1550, 70 + 120 * ph, ink=(*LASER, int(230 * (1 - ph / 0.35))), w=8)
        ss.text((620, 1450), "BIP", 70, "anton", fill=LASER, stroke=6)
    hanging_sign(ss, 540, 960, w=640, h=170)
    sparrow(ss, 560 + 6 * math.sin(t * 1.2), 750, 330, t=t, peck=max(0, math.sin(t * 2.4)) ** 6)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.3)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.2), rot=0.4 * math.sin(lt * 0.6))


# ======================================================================= cena 2: esteira e bip
def product_box(ss, cx, cy, w, h, col, code=True):
    ss.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 14, fill=col, ink=INK, w=5)
    ss.rrect(cx - w / 2 + 20, cy - h / 2 + 20, cx + w / 2 - 20, cy - h / 2 + 80, 10, fill=(255, 255, 255, 120))
    if code:
        barcode(ss, cx - w * 0.3, cy + h * 0.05, w * 0.6, h * 0.25, digits=False)


def aisle(ctx, lt):
    img = A.vgrad(W, H, [(0, (210, 232, 226)), (1, (150, 170, 170))])
    ss = SS(W, H, s=2)
    # balcão e esteira
    ss.rect(0, 1000, W, 1500, (70, 80, 92))
    ss.rect(0, 1040, W, 1300, (34, 38, 44))
    for k in range(14):
        x = (k * 90 - lt * 200) % (W + 90) - 45
        ss.line([(x, 1050), (x, 1290)], (54, 60, 68), 6)
    # vidro do leitor
    ss.rrect(380, 1100, 700, 1240, 20, fill=(30, 20, 30), ink=(140, 150, 160), w=6)
    tb = ctx.wt("bip")
    u = ease(clamp01(lt / max(0.6, tb)))
    bx = lerp(-200, 540, u)
    for k in range(5):  # X de laser saindo do vidro
        a = -0.6 + k * 0.3 + 0.2 * math.sin(lt * 9)
        ss.line([(540, 1170), (540 + math.sin(a) * 260, 1170 - math.cos(a) * 520)], (*LASER, 140), 6)
    product_box(ss, bx, 820, 360, 300, PROD[0])
    if lt > tb - 0.05:
        g = ease(clamp01((lt - tb + 0.05) / 0.3))
        ss.circle(540, 820, 260 * g, ink=(*OKG, int(220 * (1 - 0.6 * g))), w=12)
    # pardal pequeno no canto de cima (lá do teto)
    sparrow(ss, 900, 330, 150, t=lt, flip=-1, ang=10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: Visão do Bicho (campo de visão)
def vision(ctx, lt):
    img = A.vgrad(W, H, [(0, (10, 30, 34)), (1, (4, 12, 16))])
    ss = SS(W, H, s=2)
    cx, cy = 540, 820
    tl = ctx.wt("lado")
    u = ease(clamp01((lt - tl + 0.4) / 1.0))
    R = 760
    # cones: cada olho cobre ~170° do seu lado; sobra um pedacinho cego atrás (para baixo) e frente se cruza
    span = math.radians(lerp(20, 170, u))
    for side, col in ((-1, (80, 230, 200)), (1, (120, 200, 255))):
        mid = -math.pi / 2 + side * math.radians(80)
        a0, a1 = mid - span / 2, mid + span / 2
        pts = [(cx, cy)] + [(cx + math.cos(a0 + (a1 - a0) * j / 30) * R, cy + math.sin(a0 + (a1 - a0) * j / 30) * R) for j in range(31)]
        ss.poly(pts, fill=(*col, 70))
    if u > 0.8:
        ss.poly([(cx, cy), (cx - 160, cy + R), (cx + 160, cy + R)], fill=(0, 0, 0, 180))
        ss.text((cx, cy + 520), "cego", 54, "mont-Black", fill=(255, 255, 255))
    # caixa (esquerda) e porta (direita) acendem
    tc = ctx.wt("caixa")
    for (ix, iy, lb, w0) in ((150, 470, "caixa", "caixa"), (930, 470, "porta", "porta")):
        on = clamp01((lt - ctx.wt(w0) + 0.1) / 0.3) * (u > 0.4)
        c = A.mixc((90, 100, 110), (255, 255, 255), on)
        if lb == "caixa":
            ss.rrect(ix - 100, iy - 60, ix + 100, iy + 60, 12, fill=A.mixc((60, 70, 80), MINT_D, on), ink=c, w=6)
            ss.circle(ix, iy, 26, fill=A.mixc((80, 40, 40), LASER, on))
        else:
            ss.rrect(ix - 80, iy - 130, ix + 80, iy + 100, 10, fill=A.mixc((60, 70, 80), (180, 230, 255), on), ink=c, w=6)
            ss.line([(ix, iy - 130), (ix, iy + 100)], c, 5)
        ss.text((ix, iy + 170), lb, 54, "mont-Black", fill=c)
    # cabeça do pardal vista de cima (bico para cima)
    ss.poly(A.ell_pts(cx, cy, 120, 140, 0), fill=BR, ink=INK, w=6)
    ss.poly(A.ell_pts(cx, cy - 20, 80, 90, 0), fill=GRAY)
    ss.poly([(cx - 34, cy - 130), (cx, cy - 230), (cx + 34, cy - 130)], fill=(70, 60, 56), ink=INK, w=5)
    for sx in (-1, 1):
        ss.circle(cx + sx * 112, cy - 30, 28, fill=(14, 10, 10), ink=(250, 250, 250), w=4)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.04 * lt / max(1, ctx.dur), rot=1.5 * math.sin(lt * 0.8))


# ======================================================================= cena 4: o laser varre
def laser(ctx, lt):
    img = A.vgrad(W, H, [(0, (20, 26, 40)), (1, (8, 10, 18))])
    ss = SS(W, H, s=2)
    ss.rrect(80, 380, 1000, 1080, 40, fill=PROD[2], ink=INK, w=6)
    barcode(ss, 200, 470, 680, 380)
    tv = ctx.wt("vermelha")
    on = clamp01((lt - tv + 0.4) / 0.4)
    for k in range(3):
        y = 660 + 180 * math.sin(lt * 5 + k * 2.1)
        ss.line([(120, y - 120 + k * 120), (960, y + 120 - k * 120)], (*LASER, int(220 * on)), 10)
        ss.line([(120, y - 120 + k * 120), (960, y + 120 - k * 120)], (255, 200, 200, int(220 * on)), 3)
    if on > 0:
        A.paste_c(img, A.glow(300, LASER, int(70 * on)), 540, 660)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.05 * lt / max(1, ctx.dur), dx=-10 * lt)


# ======================================================================= cena 5: preto engole, branco devolve
def bars(ctx, lt):
    img = A.vgrad(W, H, [(0, (230, 236, 240)), (1, (190, 200, 210))])
    ss = SS(W, H, s=2)
    # 4 barras grandes: P B P B
    xs = [100, 320, 540, 760]
    for k, x in enumerate(xs):
        col = (14, 14, 18) if k % 2 == 0 else (255, 255, 255)
        ss.rect(x, 1000, x + 220, 1500, col)
    ss.rect(100, 1000, 980, 1500, (0, 0, 0, 0))
    ss.line([(100, 1000), (980, 1000)], INK, 6)
    tp, td = ctx.wt("pretas"), ctx.wt("devolvem")
    for k, x in enumerate(xs):
        c = x + 110
        ph = (lt * 1.1 + k * 0.13) % 1
        y = lerp(380, 1000, min(1, ph * 1.6))
        ss.line([(c - 40, y - 200), (c, y)], (*LASER, 230), 14)
        if ph > 0.62:
            q = (ph - 0.62) / 0.38
            if k % 2 == 0:
                if lt > tp - 0.2: ss.circle(c, 1020, 70 * (1 - q), fill=(*LASER, 160))
            elif lt > td - 0.6:
                yb = lerp(1000, 400, q)
                A.arrow(ss, c, yb + 160, c + 30, yb, (*LASER,), w=22, iw=4)
    ss.text((210, 1580), "engole", 52, "mont-Black", fill=INK)
    ss.text((650, 1580), "devolve", 52, "mont-Black", fill=INK)
    # sensor no alto à direita
    ss.rrect(820, 300, 1000, 420, 20, fill=(40, 46, 60), ink=INK, w=5)
    ss.circle(910, 360, 34, fill=A.mixc((80, 80, 90), ELEC, clamp01((lt - td) / 0.3)))
    ss.text((910, 470), "sensor", 44, "mont-Black", fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * math.sin(lt * 1.5))


# ======================================================================= cena 6: pisca-pisca → 13 números
def pulses(ctx, lt):
    img = A.vgrad(W, H, [(0, (16, 20, 34)), (1, (6, 8, 16))])
    ss = SS(W, H, s=2)
    barcode(ss, 160, 380, 760, 300, digits=False)
    # onda quadrada sendo escrita
    tp = ctx.wt("pisca")
    u = clamp01((lt - tp + 0.5) / 1.4)
    m = 760 / 95.0; n = int(95 * u)
    pts = []
    for i in range(n):
        yv = 760 if BITS[i] == "1" else 900
        pts += [(160 + i * m, yv), (160 + (i + 1) * m, yv)]
    if len(pts) > 1: ss.line(pts, ELEC, 7)
    if n > 0: ss.circle(160 + n * m, 760 if BITS[n - 1] == "1" else 900, 18, fill=ELEC)
    t13 = ctx.wt("13")
    for k, c in enumerate(CODE):
        g = ease(clamp01((lt - t13 + 0.6 - k * 0.06) / 0.25))
        if g > 0:
            ss.text((95 + k * 74, 1460), c, int(90 * g) + 1, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 7: 789 = Brasil
def flag(ss, cx, cy, w):
    h = w * 0.7
    ss.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, (0, 150, 70))
    ss.poly([(cx - w * 0.42, cy), (cx, cy - h * 0.4), (cx + w * 0.42, cy), (cx, cy + h * 0.4)], fill=(250, 220, 30))
    ss.circle(cx, cy, h * 0.24, fill=(30, 50, 140))
    ss.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 6, ink=INK, w=5)


def country(ctx, lt):
    img = A.vgrad(W, H, [(0, (226, 244, 236)), (1, (170, 214, 200))])
    ss = SS(W, H, s=2)
    t7 = ctx.wt("789")
    on = clamp01((lt - t7 + 0.1) / 0.3)
    hi = {k: A.mixc((12, 12, 16), (0, 150, 70), on) for k in range(3)}
    barcode(ss, 170, 400, 740, 400, hi=hi)
    if on > 0:
        m = 740 / 95.0
        ss.rrect(170 - m * 9, 800 + m * 3, 170 + m * 18, 800 + m * 17, 16, ink=(0, 150, 70), w=8)
        flag(ss, 300, 1450, 300 * ease(on) + 1)
        A.arrow(ss, 300, 1290, 240, 960, (0, 150, 70), w=20, iw=4)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.08 * ease(clamp01(lt / max(0.5, ctx.dur))), cx=260, cy=900)


# ======================================================================= cena 8: dígito verificador
def check(ctx, lt):
    img = A.vgrad(W, H, [(0, (24, 30, 44)), (1, (10, 12, 20))])
    ss = SS(W, H, s=2)
    tu, tc = ctx.wt("último"), ctx.wt("conferência")
    for k, c in enumerate(CODE):
        x = 95 + k * 74
        last = k == 12
        col = ELEC if (last and lt > tu - 0.1) else (255, 255, 255)
        ss.text((x, 560), c, 90, "anton", fill=col, stroke=6)
        if k < 12:
            wv = "×1" if k % 2 == 0 else "×3"
            g = clamp01((lt - tu - 0.2 - k * 0.07) / 0.2)
            if g > 0: ss.text((x, 680), wv, 40, "mont-Black", fill=(140, 200, 255, int(255 * g)))
    if lt > tu - 0.1:
        ss.circle(95 + 12 * 74, 560, 74, ink=ELEC, w=8)
    g = ease(clamp01((lt - tu - 1.0) / 0.4))
    if g > 0:
        ss.text((540, 820), "soma = 135", 80, "anton", fill=(255, 255, 255, int(255 * g)), stroke=6)
        ss.text((540, 930), "135 + 5 = 140", 80, "anton", fill=(255, 255, 255, int(255 * g)), stroke=6)
    ok = ease(clamp01((lt - tc) / 0.3))
    if ok > 0:
        ss.circle(540, 1500, 170 * ok, fill=OKG, ink=(255, 255, 255), w=8)
        ss.line([(450, 1500), (520, 1580), (650, 1410)], (255, 255, 255), 30)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 9: conta errada, sem bip → loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.55) / (ctx.dur * 0.4)))
    base = hook_frame(tr)
    if k < 1:
        tf = ctx.wt("fecha")
        bad = clamp01((lt - tf + 0.2) / 0.3)
        bg = A.vgrad(W, H, [(0, (40, 24, 30)), (1, (14, 8, 12))])
        ss = SS(W, H, s=2)
        code = CODE[:12] + ("8" if bad > 0.5 else "5")
        hi = {12: BAD} if bad > 0.5 else {}
        barcode(ss, 170, 400, 740, 400, hi=hi, code=code)
        if bad > 0:
            g = ease(bad)
            ss.circle(540, 1430, 170 * g, fill=BAD, ink=(255, 255, 255), w=8)
            ss.line([(470, 1360), (610, 1500)], (255, 255, 255), 28)
            ss.line([(610, 1360), (470, 1500)], (255, 255, 255), 28)
            ss.text((540, 1700), "sem BIP", 90, "anton", fill=(255, 255, 255), stroke=7)
        bg.alpha_composite(ss.get())
        img = Image.blend(bg, base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.02, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.2) * k,
                 rot=0.4 * math.sin(tr * 0.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = store_bg()
    ss = SS(W, H, s=2)
    barcode(ss, 120, 1380, 840, 300)
    for k in range(3):
        ss.line([(80, 1440 + k * 90), (1000, 1600 - k * 90)], (*LASER, 200), 10)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.62
    ss = SS(int(s * 2.4), int(s * 1.9), s=2)
    sparrow(ss, s * 1.25, s * 1.05, s, t=0.0)
    return ss.get()
