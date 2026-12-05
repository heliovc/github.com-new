"""Dia 13B — "E se você fosse uma minhoca embaixo da rua?" (formato CURTO; paleta: tarde de chuva, céu chumbo-lilás,
asfalto azul-ardósia com faixa branca, terra chocolate em corte, minhoca rosa-salmão, concreto bege; água em
verde-água (raio-X: verde = água), luz morna na pele da minhoca).

Cenas: hook (corte da rua: chuva em cima, a minhoca na terra e a galeria com um rio correndo embaixo), asphalt (gotas
batendo no asfalto, a água não entra), vision (Visão do Bicho: sem olhos, a pele sente a luz e o tremor), gutter (do
meio-fio: a água desce pela sarjeta até a boca de lobo), liter (1 m² com 1 mm de água = 1 garrafa de 1 litro), street
(rua de 100 m vista de cima, contador até 50 mil litros = 50 caixas-d'água), pipe (raio-X: boca de lobo → galeria de
concreto), slope (a galeria desce até o rio, sem bomba), loop (volta ao corte da rua, o lixo boiando rumo ao rio).
A minhoca fica sempre na terra, fora do tubo.
Fatos: SNIS Águas Pluviais (glossário); Poli-USP drenagem; Hess 1924–1925; 1 mm = 1 L/m².
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (96, 88, 128); SKY1 = (150, 140, 170)
ASP = (62, 70, 88); ASP_D = (40, 46, 60)
SOIL0 = (110, 72, 48); SOIL1 = (62, 38, 26)
WORM = (242, 146, 136); WORM_D = (196, 96, 92); WORM_L = (255, 200, 190)
CONC = (184, 176, 158); CONC_D = (128, 120, 104)
WATER = (70, 210, 160); WATER_D = (30, 130, 110); WATER_L = (190, 255, 225)
RAIN = (210, 220, 240)
YEL = (255, 222, 40)
ST_Y = 560     # superfície da rua no corte
PIPE_Y = 1520  # centro da galeria no corte
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= a minhoca
def worm(ss, x, y, s, t=0.0, ang=0.0, alpha=255, n=26, amp=0.12, head_glow=0.0):
    """minhoca de lado, cabeça para a direita; origem = centro; s = meio comprimento"""
    a = alpha
    pts = []
    for i in range(n):
        u = i / (n - 1)
        px = -1 + 2 * u
        py = amp * math.sin(u * 2 * math.pi * 1.2 - t * 3.0)
        pts.append((px, py))
    P = A.xf(pts, x, y, s, ang)
    # corpo em segmentos (círculos encadeados)
    for i, (px, py) in enumerate(P):
        u = i / (n - 1)
        r = s * (0.07 + 0.03 * math.sin(math.pi * u))
        if 0.62 < u < 0.7: r *= 1.18  # clitelo
        col = A.mixc(WORM_D, WORM, 0.6 + 0.4 * math.sin(math.pi * u)) if not (0.62 < u < 0.7) else (226, 110, 110)
        ss.circle(px, py, r + max(2, s * 0.012), fill=(*INK, a))
    for i, (px, py) in enumerate(P):
        u = i / (n - 1)
        r = s * (0.07 + 0.03 * math.sin(math.pi * u))
        if 0.62 < u < 0.7: r *= 1.18
        col = A.mixc(WORM_D, WORM, 0.6 + 0.4 * math.sin(math.pi * u)) if not (0.62 < u < 0.7) else (226, 110, 110)
        ss.circle(px, py, r, fill=(*col, a))
        ss.circle(px - r * 0.2, py - r * 0.35, r * 0.35, fill=(*WORM_L, int(a * 0.5)))
    if head_glow > 0:
        hx, hy = P[-1]
        for k in range(3):
            ss.circle(hx, hy, s * (0.16 + 0.08 * k), fill=(255, 240, 200, int(80 * head_glow / (k + 1))))


# ======================================================================= corte da rua
def section_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (ST_Y / H - 0.01, SKY1), (ST_Y / H, ASP), ((ST_Y + 60) / H, ASP_D),
                             ((ST_Y + 61) / H, SOIL0), (1, SOIL1)])
        ss = SS(W, H, s=1)
        # prédios ao fundo
        for k, (x, w, h) in enumerate([(-20, 220, 320), (220, 180, 240), (420, 260, 380), (700, 200, 280), (900, 220, 340)]):
            ss.rect(x, ST_Y - h, x + w, ST_Y - 40, (120, 112, 150, 255))
            for j in range(int(h / 70) - 1):
                for i in range(int(w / 60)):
                    ss.rect(x + 20 + i * 60, ST_Y - h + 30 + j * 70, x + 48 + i * 60, ST_Y - h + 70 + j * 70,
                            (255, 220, 140, 170) if (i + j + k) % 3 == 0 else (90, 84, 120, 255))
        # calçada e meio-fio
        ss.rect(0, ST_Y - 40, 300, ST_Y, (170, 164, 156, 255))
        ss.rect(300, ST_Y - 40, 312, ST_Y, (120, 116, 110, 255))
        # faixa branca
        for x in range(380, W, 220): ss.rect(x, ST_Y - 2, x + 110, ST_Y + 6, (240, 240, 240, 255))
        # pedrinhas na terra
        rng = np.random.default_rng(3)
        for k in range(160):
            px, py = rng.uniform(0, W), rng.uniform(ST_Y + 80, H)
            r = rng.uniform(4, 16)
            ss.ellipse(px, py, r, r * 0.7, fill=(*A.mixc(SOIL0, (170, 140, 110), rng.uniform(0, 0.5)), 200))
        # raízes
        for k in range(5):
            x0 = rng.uniform(0, W)
            ss.line([(x0, ST_Y + 70), (x0 + rng.uniform(-80, 80), ST_Y + 260), (x0 + rng.uniform(-140, 140), ST_Y + 420)],
                    (150, 110, 80, 200), 6)
        img.alpha_composite(ss.get())
        # galeria (tubo em corte longitudinal)
        ss = SS(W, H, s=2)
        ss.rect(0, PIPE_Y - 190, W, PIPE_Y + 190, CONC)
        ss.rect(0, PIPE_Y - 150, W, PIPE_Y + 150, (40, 40, 44))
        ss.line([(0, PIPE_Y - 190), (W, PIPE_Y - 190)], INK, 6); ss.line([(0, PIPE_Y + 190), (W, PIPE_Y + 190)], INK, 6)
        for x in range(0, W, 360): ss.line([(x, PIPE_Y - 190), (x, PIPE_Y - 150)], CONC_D, 6)
        # boca de lobo ligada ao tubo
        ss.rect(330, ST_Y - 30, 470, PIPE_Y - 150, CONC)
        ss.rect(352, ST_Y - 10, 448, PIPE_Y - 150, (40, 40, 44))
        img.alpha_composite(ss.get())
        return img
    return cached("sec", mk).copy()


def rain(img, t, n=120, seed=1, y1=ST_Y, a=200, slant=0.18):
    ss = SS(W, H, s=1)
    rng = np.random.default_rng(seed)
    for k in range(n):
        x0 = rng.uniform(-100, W); sp = rng.uniform(1600, 2200); ph = rng.uniform(0, 1)
        y = ((t * sp / y1 + ph) % 1) * y1
        x = x0 + y * slant
        ss.line([(x, y - 40), (x + 40 * slant, y)], (*RAIN, a), 3)
    img.alpha_composite(ss.get())


def flow(img, t, y0, y1, x0=0, x1=W, speed=520, n=40, seed=2, trash=True):
    """água correndo (da esquerda para a direita) entre y0 e y1"""
    ss = SS(W, H, s=2)
    ss.rect(x0, y0, x1, y1, (*WATER, 220))
    ss.rect(x0, y0, x1, y0 + 14, (*WATER_L, 200))
    rng = np.random.default_rng(seed)
    for k in range(n):
        yy = rng.uniform(y0 + 20, y1 - 10); ln = rng.uniform(60, 160); ph = rng.uniform(0, W)
        xx = (ph + t * speed * rng.uniform(0.8, 1.3)) % (x1 - x0 + 200) + x0 - 100
        ss.line([(xx, yy), (xx + ln, yy)], (*WATER_L, 170), 5)
    if trash:
        # garrafa e latinha boiando
        bx = (t * speed * 0.9 + 200) % (W + 400) - 200
        ss.rrect(bx - 60, y0 + 6, bx + 60, y0 + 40, 14, fill=(230, 80, 80), ink=INK, w=4)
        ss.rrect(bx + 60, y0 + 14, bx + 80, y0 + 32, 4, fill=(250, 250, 250), ink=INK, w=3)
        cx = (t * speed * 0.9 + 900) % (W + 400) - 200
        ss.rrect(cx - 26, y0 + 2, cx + 26, y0 + 44, 8, fill=(80, 150, 230), ink=INK, w=4)
    img.alpha_composite(ss.get())


def hook_frame(t):
    img = section_bg()
    rain(img, t)
    # lâmina d'água correndo na rua e caindo no bueiro
    ss = SS(W, H, s=2)
    ss.rect(312, ST_Y - 10, W, ST_Y, (*WATER, 160))
    v = (t * 1.6) % 1
    for k in range(6):
        yy = lerp(ST_Y, PIPE_Y - 150, (v + k / 6) % 1)
        ss.line([(380 + 12 * math.sin(k + t * 4), yy), (380 + 12 * math.sin(k + t * 4), yy + 60)], (*WATER_L, 220), 10)
    img.alpha_composite(ss.get())
    flow(img, t, PIPE_Y - 40, PIPE_Y + 150)
    ss = SS(W, H, s=2)
    worm(ss, 650, 830 + 10 * math.sin(t * 1.3), 230, t=t, ang=-6)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.35)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.015 * math.sin(lt * 0.7), dx=6 * math.sin(lt * 0.5))


# ======================================================================= cena 2: o asfalto não deixa entrar
def asphalt(ctx, lt):
    img = A.vgrad(W, H, [(0, SKY0), (0.42, SKY1), (0.4201, ASP), (1, ASP_D)])
    te = ctx.wt("entrar")
    ss = SS(W, H, s=1)
    rng = np.random.default_rng(8)
    for k in range(500):  # textura do asfalto
        ss.circle(rng.uniform(0, W), rng.uniform(810, H), rng.uniform(2, 5), fill=(110, 118, 140, 120))
    img.alpha_composite(ss.get())
    rain(img, lt, n=90, y1=1200, a=210, slant=0.1)
    ss = SS(W, H, s=2)
    # respingos onde a gota bate
    rng = np.random.default_rng(9)
    for k in range(18):
        ph = rng.uniform(0, 1); x = rng.uniform(80, 1000); y = rng.uniform(900, 1500)
        v = (lt * 2.2 + ph) % 1
        ss.line(A.ell_pts(x, y, 20 + 70 * v, 6 + 20 * v, 0, 24), (*RAIN, int(220 * (1 - v))), 4)
        for j in (-1, 1):
            ss.circle(x + j * 50 * v, y - 60 * math.sin(math.pi * v), 6, fill=(*RAIN, int(220 * (1 - v))))
    # lâmina d'água escorrendo
    for k in range(10):
        yy = 1100 + k * 70; xx = (lt * 300 + k * 140) % (W + 200) - 100
        ss.line([(xx, yy), (xx + 140, yy + 6)], (*WATER_L, 150), 6)
    # setas: a água bate e não entra (X)
    u = ease(clamp01((lt - te + 0.4) / 0.4))
    if u > 0:
        A.arrow(ss, 540, 1500, 540, 1700, (*WATER, int(255 * u)), w=40)
        ss.line([(450, 1580), (630, 1760)], (230, 60, 60, int(255 * u)), 26)
        ss.line([(630, 1580), (450, 1760)], (230, 60, 60, int(255 * u)), 26)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), rot=-0.6)


# ======================================================================= cena 3: Visão do Bicho (pele)
def vision(ctx, lt):
    img = A.vgrad(W, H, [(0, (40, 24, 18)), (1, (14, 8, 6))])
    tl = ctx.wt("luz"); tt = ctx.wt("tremor")
    # pele: pontinhos sensíveis que acendem
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(12)
    # feixe de luz vindo de cima (fresta) depois de "luz"
    u = ease(clamp01((lt - tl + 0.3) / 0.5))
    if u > 0:
        ss.poly([(560, 0), (700, 0), (900, 1100), (520, 1100)], fill=(255, 236, 190, int(90 * u)))
    # ondas de tremor depois de "tremor"
    v = clamp01((lt - tt + 0.2) / 0.3)
    if v > 0:
        for k in range(4):
            w = ((lt - tt) * 0.9 + k / 4) % 1
            ss.line(A.ell_pts(540, 380, 120 + 700 * w, 60 + 350 * w, 0, 50), (255, 160, 120, int(200 * v * (1 - w))), 8)
        ss.rrect(380, 300, 700, 380, 30, fill=(50, 50, 60), ink=(120, 120, 140), w=4)  # carro passando lá em cima
    img.alpha_composite(ss.get())
    ss = SS(W, H, s=2)
    worm(ss, 540, 1000, 380, t=lt, ang=-18, head_glow=u)
    # células da pele acendendo onde a luz bate (mais na ponta da frente)
    for k in range(60):
        f = rng.uniform(0.2, 1.0) ** 0.5
        px = lerp(540 - 380 * math.cos(math.radians(18)), 540 + 380 * math.cos(math.radians(18)), f)
        py = lerp(1000 + 380 * math.sin(math.radians(18)), 1000 - 380 * math.sin(math.radians(18)), f)
        py += 0.12 * 380 * math.sin(f * 2 * math.pi * 1.2 - lt * 3.0) + rng.uniform(-18, 18)
        lit = u * f * (0.6 + 0.4 * math.sin(lt * 8 + k))
        ss.circle(px, py, 9, fill=(255, 250, 220, int(255 * lit)))
    img.alpha_composite(ss.get())
    ss = SS(W, H, s=2)
    ss.text((540, 1560), "SEM OLHOS", 100, "anton", fill=(255, 255, 255), stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.03 + 0.03 * math.sin(lt * 1.2), dx=6 * math.sin(lt * 13) * v)


# ======================================================================= cena 4: sarjeta até o bueiro
def gutter(ctx, lt):
    img = A.vgrad(W, H, [(0, SKY0), (0.36, SKY1), (0.3601, (150, 146, 140)), (1, (110, 106, 100))])
    tb = ctx.wt("bueiro")
    ss = SS(W, H, s=2)
    # rua em perspectiva: asfalto à esquerda, meio-fio, calçada à direita; ponto de fuga em (620, 690)
    vx, vy = 620, 690
    ss.poly([(vx, vy), (-600, H), (760, H)], fill=ASP)
    ss.poly([(vx, vy), (760, H), (900, H)], fill=(80, 84, 96))   # sarjeta
    ss.poly([(vx, vy), (900, H), (980, H)], fill=(190, 184, 172))  # meio-fio
    ss.poly([(vx, vy), (980, H), (W + 600, H)], fill=(170, 164, 156))
    # faixas do meio da rua
    for k in range(8):
        f0 = ((k / 8) + lt * 0.15) % 1; f1 = f0 + 0.04
        def at(f, off):
            yy = vy + (H - vy) * f ** 2; xx = vx + (-300 - vx) * f ** 2
            return xx + off * f ** 2, yy
        ss.poly([at(f0, 0), at(f0, 60), at(f1, 60), at(f1, 0)], fill=(240, 240, 240))
    # água descendo pela sarjeta (rumo à câmera)
    for k in range(28):
        f = ((k / 28) + lt * 0.6) % 1
        yy = vy + (H - vy) * f ** 2; xx = vx + (830 - vx) * f ** 2
        ss.line([(xx - 30 * f, yy), (xx + 30 * f, yy + 10 * f)], (*WATER_L, int(230 * f)), max(2, 14 * f))
    ss.poly([(vx, vy), (760, H), (900, H)], fill=(*WATER, 120))
    # boca de lobo no primeiro plano
    gy = 1600
    ss.rrect(720, gy - 40, 1000, gy + 160, 12, fill=(30, 30, 34), ink=INK, w=6)
    for k in range(6):
        ss.line([(740 + k * 46, gy - 30), (740 + k * 46, gy + 150)], (110, 110, 116), 12)
    # seta de inclinação
    u = ease(clamp01((lt - 0.3) / 0.6))
    A.arrow(ss, 640, 820, lerp(640, 820, u), lerp(820, 1400, u), (*YEL, 240), w=30)
    img.alpha_composite(ss.get())
    rain(img, lt, n=60, y1=H, a=150, slant=0.1)
    return A.cam(img, zoom=1.03 + 0.04 * ease(clamp01((lt - tb + 0.5) / 0.6)), cx=860, cy=1600)


# ======================================================================= cena 5: 1 mm = 1 litro por m²
def liter(ctx, lt):
    img = A.vgrad(W, H, [(0, (70, 64, 100)), (1, (36, 32, 56))])
    tm = ctx.wt("milímetro"); tl = ctx.wt("litro")
    ss = SS(W, H, s=2)
    # quadrado de 1 m² em perspectiva isométrica
    cx, cy, s = 540, 840, 320
    def iso(x, y, z=0.0): return (cx + (x - y) * s * 0.87, cy + (x + y) * s * 0.5 - z * s)
    top = [iso(-0.5, -0.5), iso(0.5, -0.5), iso(0.5, 0.5), iso(-0.5, 0.5)]
    ss.poly(top, fill=(140, 132, 170), ink=(255, 255, 255), w=6)
    u = ease(clamp01((lt - tm + 0.3) / 0.6))
    h = 0.06 * u
    if u > 0:
        ss.poly([iso(-0.5, 0.5), iso(0.5, 0.5), iso(0.5, 0.5, h), iso(-0.5, 0.5, h)], fill=WATER_D)
        ss.poly([iso(0.5, -0.5), iso(0.5, 0.5), iso(0.5, 0.5, h), iso(0.5, -0.5, h)], fill=(40, 160, 130))
        ss.poly([iso(-0.5, -0.5, h), iso(0.5, -0.5, h), iso(0.5, 0.5, h), iso(-0.5, 0.5, h)], fill=(*WATER, 230),
                ink=WATER_L, w=4)
    ss.text((iso(0.0, 0.5)[0] - 250, iso(0.0, 0.5)[1] + 50), "1 m", 60, "anton", fill=(255, 255, 255), stroke=6)
    ss.text((iso(0.5, 0.0)[0] + 70, iso(0.5, 0.0)[1] + 70), "1 m", 60, "anton", fill=(255, 255, 255), stroke=6)
    ss.text((540, 545), "1 mm de chuva", 80, "anton", fill=WATER_L, stroke=8)
    # garrafa de 1 litro enchendo
    v = ease(clamp01((lt - tl + 0.7) / 0.8))
    bx, by = 540, 1560
    ss.rrect(bx - 90, by - 200, bx + 90, by + 160, 40, fill=(255, 255, 255, 50), ink=(255, 255, 255), w=6)
    ss.rrect(bx - 40, by - 270, bx + 40, by - 196, 12, fill=(255, 255, 255, 50), ink=(255, 255, 255), w=6)
    if v > 0:
        ss.rrect(bx - 80, by + 150 - 340 * v, bx + 80, by + 150, 32, fill=(*WATER, 230))
    ss.text((bx + 250, by), "= 1 L", 90, "anton", fill=YEL, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 6: 50 mil litros
def tank(ss, x, y, r, fill_u):
    ss.rrect(x - r, y - r * 1.1, x + r, y + r * 0.9, r * 0.3, fill=(70, 120, 200), ink=INK, w=4)
    ss.oval(x, y - r * 1.1, r, r * 0.3, 0, fill=(110, 160, 230), ink=INK, w=4)
    if fill_u > 0:
        ss.rrect(x - r * 0.7, y + r * 0.7 - r * 1.5 * fill_u, x + r * 0.7, y + r * 0.7, r * 0.2, fill=(*WATER, 230))


def street(ctx, lt):
    img = A.vgrad(W, H, [(0, (52, 50, 74)), (1, (28, 26, 44))])
    tm = ctx.wt("mil")
    ss = SS(W, H, s=2)
    # rua de 100 m vista de cima, na esquerda
    ss.rect(60, 260, 300, 1770, ASP)
    for y in range(300, 1780, 140): ss.rect(174, y, 186, y + 70, (240, 240, 240))
    ss.rect(40, 260, 60, 1770, (190, 184, 172)); ss.rect(300, 260, 320, 1770, (190, 184, 172))
    u = easeio(clamp01(lt / max(1.0, tm + 0.6)))
    ss.rect(60, 1770 - 1540 * u, 300, 1770, (*WATER, 150))
    A.arrow(ss, 350, 1770, 350, 260, (255, 255, 255), w=16)
    ss.text((180, 1835), "100 m", 56, "anton", fill=(255, 255, 255), stroke=6)
    # 50 caixas-d'água de mil litros
    n = int(50 * u)
    for k in range(50):
        i, j = k % 5, k // 5
        x = 560 + i * 110; y = 400 + j * 112
        tank(ss, x, y, 42, 1.0 if k < n else 0.0)
    num = int(round(50000 * u / 1000.0)) * 1000
    ss.text((780, 1700), f"{num:,} L".replace(",", "."), 120, "anton", fill=YEL, stroke=9)
    ss.text((780, 1580), "50 caixas-d'água", 50, "mont-Black", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    rain(img, lt, n=40, y1=H, a=120, slant=0.05)
    return A.cam(img, zoom=1.02 + 0.02 * math.sin(lt))


# ======================================================================= cena 7: a galeria (raio-X)
def pipe(ctx, lt):
    img = section_bg()
    # escurece a terra para destacar (raio-X)
    img.alpha_composite(Image.new("RGBA", (W, H), (10, 20, 50, 120)))
    rain(img, lt, n=60)
    tg = ctx.wt("galeria")
    ss = SS(W, H, s=2)
    v = (lt * 1.8) % 1
    for k in range(8):
        yy = lerp(ST_Y, PIPE_Y - 150, (v + k / 8) % 1)
        ss.line([(400, yy), (400, yy + 70)], (*WATER_L, 230), 14)
    img.alpha_composite(ss.get())
    flow(img, lt, PIPE_Y - 120 + 40 * (1 - ease(clamp01(lt / 2))), PIPE_Y + 150, speed=700)
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tg + 0.3) / 0.5))
    if u > 0:
        ss.rrect(520, PIPE_Y + 210, 1040, PIPE_Y + 310, 24, fill=(255, 255, 255, int(235 * u)), ink=INK, w=5)
        ss.text((780, PIPE_Y + 260), "tubo de concreto", 50, "mont-Black", fill=(20, 20, 20, int(255 * u)))
    ss.text((620, 700), "BUEIRO", 60, "anton", fill=(255, 255, 255), stroke=6)
    worm(ss, 820, 860, 160, t=lt, ang=10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.08 + 0.03 * lt / max(1, ctx.dur), cx=540, cy=1300)


# ======================================================================= cena 8: só a descida
def slope(ctx, lt):
    img = A.vgrad(W, H, [(0, SKY0), (0.3, SKY1), (0.3001, SOIL0), (1, SOIL1)])
    td = ctx.wt("descida")
    ss = SS(W, H, s=2)
    # galeria descendo em diagonal até o rio (embaixo à direita)
    x0, y0, x1, y1 = -40, 700, 840, 1500
    def P(f, off): return (lerp(x0, x1, f), lerp(y0, y1, f) + off)
    ss.poly([P(0, -110), P(1, -110), P(1, 110), P(0, 110)], fill=CONC, ink=INK, w=6)
    ss.poly([P(0, -80), P(1, -80), P(1, 80), P(0, 80)], fill=(40, 40, 44))
    ss.poly([P(0, 0), P(1, 0), P(1, 80), P(0, 80)], fill=(*WATER, 230))
    for k in range(16):
        f = ((k / 16) + lt * 0.8) % 1
        ax, ay = P(f, 30)
        ss.line([(ax, ay), (ax + 70, ay + 64)], (*WATER_L, 220), 6)
    # o rio
    ss.rect(700, 1440, W + 20, H + 20, (50, 150, 150))
    for k in range(8):
        yy = 1500 + k * 50; xx = (lt * 120 + k * 90) % 400 + 700
        ss.line([(xx, yy), (xx + 120, yy)], (*WATER_L, 160), 6)
    ss.text((900, 1760), "RIO", 80, "anton", fill=(255, 255, 255), stroke=7)
    # bomba riscada
    ss.circle(860, 520, 110, fill=(255, 255, 255), ink=INK, w=6)
    ss.text((860, 520), "BOMBA", 46, "anton", fill=(40, 40, 40))
    ss.line([(780, 440), (940, 600)], (230, 60, 60), 18)
    # seta da gravidade
    u = ease(clamp01((lt - td + 0.5) / 0.5))
    A.arrow(ss, 160, 900, lerp(160, 560, u), lerp(900, 1300, u), (*YEL, 250), w=36)
    img.alpha_composite(ss.get())
    rain(img, lt, n=50, y1=560, a=180)
    ss = SS(W, H, s=2)
    worm(ss, 260, 1500, 150, t=lt, ang=-30)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 9: loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.6)))
    img = hook_frame(tr)
    return A.cam(img, zoom=lerp(1.25, 1.05 + 0.015 * math.sin(tr * 0.7), u), dx=6 * math.sin(tr * 0.5) * u,
                 cx=540, cy=PIPE_Y)


# ======================================================================= capa
def cover_bg(cv):
    img = section_bg()
    rain(img, 0.4)
    flow(img, 0.4, PIPE_Y - 40, PIPE_Y + 150)
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.5
    w, h = int(s * 2.4), int(s * 1.0)
    ss = SS(w, h, s=2)
    worm(ss, w * 0.5, h * 0.5, s, t=0.6, amp=0.16)
    # olhar "simpático": a minhoca não tem olhos; a ponta da frente brilha (pele sensível à luz)
    return ss.get()
