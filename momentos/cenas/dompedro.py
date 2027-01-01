"""M03 — "E se você fosse Dom Pedro I no grito do Ipiranga?" (curto; paleta: fim de tarde de setembro com céu pêssego →
amarelo-limão, morros verde-oliva, estrada de terra vermelho-tijolo, mato verde-garrafa, mula baia (castanho-dourado),
casaco de viagem cinza-castanho; cartas creme com lacre vermelho; museu vinho com moldura dourada; farda de gala azul
com dragonas douradas). Personagem sem rosto: POV, mãos, botas, casaco; na capa e na cena da mula só de costas, sob o chapéu.

Cenas: hook (POV em cima da mula: orelhas na borda de baixo, a estrada e um mato acendendo), trip (mapa creme Santos →
São Paulo com a mulinha andando), mule (ride: a mula de lado, andando, cavaleiro só de costas), belly (o casaco e as mãos na
barriga, tudo tremendo), letters (VISÃO: as cartas chegando na mão, lacres vermelhos, o riacho atrás), anger (de cima:
o papel amassado na grama e a bota pisando), shout (POV: o braço erguendo o chapéu, ondas do grito, a comitiva pequena),
painting (o quadro na parede do museu, contador 1822 → 1888), truth (antes × depois: mula → cavalo, casaco → gala),
loop (volta ao quadro 0).
Fontes: relatos do padre Belchior Pinheiro e do coronel Marcondes (via Laurentino Gomes, "1822"); Revista Pesquisa
FAPESP; sobre o quadro: Pedro Américo, 1888.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (255, 200, 150); SKY1 = (250, 240, 170); HILL0 = (150, 170, 90); HILL1 = (110, 140, 70); HILL2 = (80, 112, 60)
ROAD = (196, 92, 60); ROAD_D = (150, 66, 44); BUSH = (40, 96, 64); BUSH_L = (70, 132, 80)
MULE = (190, 146, 88); MULE_D = (132, 96, 56); MULE_L = (226, 190, 130); HOOF = (60, 44, 36)
COAT = (112, 98, 86); COAT_D = (78, 66, 58); SKIN = (236, 190, 150); BOOT = (48, 36, 32); HAT = (36, 32, 40)
PAPER = (248, 238, 210); SEAL = (200, 40, 40); STREAM = (100, 170, 210)
WINE = (96, 30, 44); GOLD = (232, 184, 70); GOLD_D = (170, 120, 40); GALA = (36, 64, 140); GREEN = (40, 170, 90)
WHITE = (255, 255, 255)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= paisagem
def land_bg(key="land"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.45, SKY1), (1, SKY1)])
        ss = SS(W, H, s=1)
        ss.circle(760, 520, 110, fill=(255, 250, 220, 255))
        for k, (y0, col) in enumerate([(820, HILL0), (930, HILL1), (1050, HILL2)]):
            pts = [(-20, H)] + [(x, y0 + 60 * math.sin(x / (230 + 60 * k) + k * 2)) for x in range(-20, W + 60, 40)] + [(W + 20, H)]
            ss.poly(pts, fill=(*col, 255))
        rng = np.random.default_rng(7)
        for k in range(14):
            x = rng.uniform(0, W); y = rng.uniform(900, 1060)
            ss.circle(x, y, rng.uniform(16, 30), fill=(*HILL2, 255))
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(2))
    return cached(key, mk)


def road(ss, t, speed=60.0):
    ss.poly([(470, 1060), (610, 1060), (W + 300, H), (-220, H)], fill=ROAD)
    for k in range(7):  # marcas da estrada vindo
        u = ((t * speed / 600) + k / 7) % 1.0
        y = lerp(1070, H, u * u)
        w = lerp(10, 90, u * u)
        ss.ellipse(540 + lerp(0, -160, u * u) * (1 if k % 2 else -1), y, w, w * 0.3, fill=ROAD_D)


def bush(ss, x, y, r, t, hi=0.0):
    if hi > 0:
        ss.circle(x, y - r * 0.4, r * (1.5 + 0.1 * math.sin(t * 6)), ink=(255, 250, 200, int(230 * hi)), w=12)
    for k in range(7):
        a = k * 0.9
        ss.circle(x + r * 0.6 * math.cos(a), y - r * 0.5 + r * 0.35 * math.sin(a), r * 0.55, fill=BUSH if k % 2 else BUSH_L, ink=INK, w=4)


def mule_ears(ss, t, y0=H + 20):
    b = 18 * math.sin(t * 2 * math.pi * 1.5)
    for sx in (-1, 1):
        x = 540 + sx * 120
        ss.poly([(x - 55, y0), (x + sx * 30, y0 - 330 + b), (x + 55, y0)], fill=MULE, ink=INK, w=6)
        ss.poly([(x - 25, y0), (x + sx * 24, y0 - 260 + b), (x + 25, y0)], fill=MULE_L)
    # crina
    ss.poly([(380, y0), (540, y0 - 120 + b * 0.5), (700, y0)], fill=MULE_D, ink=INK, w=6)


def hook_frame(t, with_ears=True):
    img = land_bg().copy()
    ss = SS(W, H, s=2)
    road(ss, t)
    bush(ss, 250 + 30 * t, 1120 + 20 * t, 90 + 10 * t, t, hi=0.5 + 0.5 * math.sin(t * 3))
    bush(ss, 900, 1160, 80, t)
    if with_ears:
        mule_ears(ss, t)
    img.alpha_composite(ss.get())
    bob = 10 * math.sin(t * 2 * math.pi * 1.5)
    return A.cam(A.vignette(img, 0.32), zoom=1.04, dy=bob, rot=0.8 * math.sin(t * 2 * math.pi * 0.75))


def hook(ctx, lt):
    return hook_frame(lt)


# ======================================================================= cena 2: o mapa
def trip(ctx, lt):
    u = ease(clamp01(lt / ctx.dur))
    img = A.vgrad(W, H, [(0, (120, 60, 50)), (1, (70, 34, 34))])
    ss = SS(W, H, s=2)
    ss.rrect(90, 420, 990, 1500, 30, fill=PAPER, ink=INK, w=8)
    # costa e serra
    ss.line([(120, 1380), (300, 1330), (460, 1400), (640, 1360), (960, 1440)], (90, 150, 200), 16)
    for k in range(6):
        x = 240 + k * 120
        ss.poly([(x - 60, 1250), (x, 1150 + 20 * (k % 2)), (x + 60, 1250)], fill=(150, 170, 110), ink=INK, w=4)
    A0, B0 = (300, 1320), (720, 640)
    ss.circle(*A0, 20, fill=INK); ss.circle(*B0, 20, fill=INK)
    ss.text((300, 1430), "SANTOS", 48, "mont-Black", fill=INK)
    ss.text((720, 560), "SÃO PAULO", 48, "mont-Black", fill=INK)
    ss.text((620, 760), "IPIRANGA", 36, "mont-Black", fill=(60, 110, 170))
    route = [(lerp(A0[0], B0[0], q) + 60 * math.sin(q * 7), lerp(A0[1], B0[1], q)) for q in np.linspace(0, 1, 30)]
    n = max(2, int(30 * u))
    ss.line(route[:n], ROAD, 12)
    mx, my = route[n - 1]
    ss.circle(mx, my, 36, fill=MULE, ink=INK, w=5)
    ss.poly([(mx - 20, my - 30), (mx - 12, my - 70), (mx - 4, my - 30)], fill=MULE, ink=INK, w=4)
    ss.poly([(mx + 4, my - 30), (mx + 12, my - 70), (mx + 20, my - 30)], fill=MULE, ink=INK, w=4)
    # carimbo 23 anos
    k = A.back(clamp01((lt - ctx.wt("23") + 0.2) / 0.4))
    if k > 0:
        ss.circle(300, 700, 130 * k, fill=(255, 255, 255, 230), ink=SEAL, w=10)
        ss.text((300, 690), "23", int(110 * k), "anton", fill=SEAL)
        ss.text((300, 770), "ANOS", int(40 * k), "mont-Black", fill=SEAL)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.0 + 0.04 * u, cy=960)


# ======================================================================= a mula de lado, cavaleiro de costas
def mule(ss, x, y, s, t=0.0, walk=1.0, rider=True, flip=1):
    """(x, y) = meio do lombo; cabeça para +x; s = comprimento do corpo."""
    P = lambda pts: [(x + flip * px * s, y + py * s) for px, py in pts]
    iw = max(3, s * 0.01)
    ph = 2 * math.pi * 1.5 * t
    for k, (bx, off, col) in enumerate([(-0.32, 0.0, MULE_D), (0.3, math.pi, MULE_D), (-0.26, math.pi, MULE), (0.36, 0.0, MULE)]):
        a = walk * 0.35 * math.sin(ph + off)
        kx, ky = bx + 0.08 * math.sin(a), 0.42
        fx, fy = kx + 0.06 * math.sin(a), 0.78
        ss.line(P([(bx, 0.2), (kx, ky), (fx, fy)]), INK, s * 0.085)
        ss.line(P([(bx, 0.2), (kx, ky), (fx, fy)]), col, s * 0.06)
        ss.poly(P(A.ell_pts(fx + 0.01, fy + 0.02, 0.045, 0.025, 0, 10)), fill=HOOF, ink=INK, w=iw)
    # rabo
    ss.line(P([(-0.48, 0.0), (-0.58, 0.2 + 0.03 * math.sin(ph)), (-0.56, 0.45)]), INK, s * 0.05)
    ss.line(P([(-0.48, 0.0), (-0.58, 0.2 + 0.03 * math.sin(ph)), (-0.56, 0.45)]), MULE_D, s * 0.03)
    ss.poly(P(A.ell_pts(0, 0.08, 0.5, 0.22, 0, 40)), fill=MULE, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0.02, 0.18, 0.36, 0.08, 0, 30)), fill=MULE_L)
    # pescoço e cabeça
    nb = 0.02 * math.sin(ph * 2)
    ss.poly(P([(0.32, -0.08), (0.56, -0.42 + nb), (0.7, -0.36 + nb), (0.5, 0.12)]), fill=MULE, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0.74, -0.32 + nb, 0.17, 0.09, 30, 30)), fill=MULE, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0.84, -0.24 + nb, 0.07, 0.06, 0, 20)), fill=MULE_L, ink=INK, w=iw)
    for ex in (0.6, 0.66):  # orelhas compridas
        ss.poly(P([(ex - 0.03, -0.42 + nb), (ex - 0.02, -0.66 + nb), (ex + 0.04, -0.42 + nb)]), fill=MULE, ink=INK, w=iw)
    ss.circle(*P([(0.72, -0.36 + nb)])[0], s * 0.018, fill=INK)
    ss.line(P([(0.5, -0.4 + nb), (0.34, -0.1)]), MULE_D, s * 0.03)  # crina
    if rider:
        # sela, perna, bota, casaco e cabeça de costas com chapéu (sem rosto)
        ss.poly(P([(-0.2, -0.12), (0.2, -0.12), (0.16, 0.05), (-0.16, 0.05)]), fill=(90, 50, 30), ink=INK, w=iw)
        ss.line(P([(0.0, -0.1), (0.08, 0.2), (0.04, 0.4)]), INK, s * 0.09)
        ss.line(P([(0.0, -0.1), (0.08, 0.2), (0.04, 0.4)]), COAT_D, s * 0.065)
        ss.poly(P(A.ell_pts(0.07, 0.43, 0.07, 0.04, 0, 12)), fill=BOOT, ink=INK, w=iw)
        ss.poly(P([(-0.14, -0.1), (0.14, -0.1), (0.1, -0.55), (-0.12, -0.55)]), fill=COAT, ink=INK, w=iw)
        ss.line(P([(0.08, -0.5), (0.2, -0.3), (0.34, -0.3)]), COAT_D, s * 0.05)
        ss.circle(*P([(-0.01, -0.64)])[0], s * 0.085, fill=(60, 40, 30), ink=INK, w=iw)   # cabelo (de costas)
        ss.poly(P([(-0.2, -0.68), (0.0, -0.86), (0.2, -0.68), (0.0, -0.7)]), fill=HAT, ink=INK, w=iw)  # bicorne


def ride(ctx, lt):
    img = land_bg().copy()
    ss = SS(W, H, s=2)
    ss.poly([(-20, 1380), (W + 20, 1340), (W + 20, H), (-20, H)], fill=ROAD)
    for k in range(8):
        x = (k * 180 - lt * 120) % (W + 200) - 100
        ss.ellipse(x, 1500 + 40 * (k % 3), 50, 12, fill=ROAD_D)
    # cavalo branco riscado (o que NÃO era)
    tm = ctx.wt("cavalo")
    c = ease(clamp01((lt - tm + 0.2) / 0.4)) * (1 - ease(clamp01((lt - ctx.wt("mula") + 0.3) / 0.4)))
    if c > 0.02:
        mule(ss, 760, 560, 300, t=lt, rider=False)
        ss.line([(560, 400), (960, 760)], (220, 40, 40), 24); ss.line([(560, 760), (960, 400)], (220, 40, 40), 24)
    mule(ss, 470, 1020, 620, t=lt)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.02, dy=4 * math.sin(lt * 9.4))


# ======================================================================= cena 4: a dor de barriga
def belly(ctx, lt):
    tt = ctx.wt("terrível")
    k = ease(clamp01((lt - tt + 0.3) / 0.5))
    img = land_bg().copy()
    ss = SS(W, H, s=2)
    sh = 12 * k * math.sin(lt * 38)
    cx = 540 + sh
    # casaco (do peito para baixo)
    ss.poly([(cx - 380, 300), (cx + 380, 300), (cx + 430, H + 20), (cx - 430, H + 20)], fill=COAT, ink=INK, w=8)
    ss.line([(cx, 300), (cx, H + 20)], COAT_D, 10)
    for j in range(5):
        ss.circle(cx + 40, 420 + j * 170, 18, fill=GOLD, ink=INK, w=4)
    ss.rect(cx - 430, 1350, cx + 430, 1420, (60, 44, 36, 255))   # cinto
    ss.rrect(cx - 50, 1345, cx + 50, 1425, 10, fill=GOLD, ink=INK, w=5)
    # mãos na barriga
    for sx in (-1, 1):
        hx = cx + sx * 150; hy = 1000 + 20 * math.sin(lt * 3 + sx)
        ss.line([(cx + sx * 420, 500), (cx + sx * 330, 850), (hx, hy)], INK, 110)
        ss.line([(cx + sx * 420, 500), (cx + sx * 330, 850), (hx, hy)], COAT_D, 90)
        ss.oval(hx, hy, 95, 70, sx * 20, fill=SKIN, ink=INK, w=6)
    # ondas da barriga roncando
    for j in range(3):
        rr = 120 + j * 70 + 30 * ((lt * 2) % 1)
        pts = [(cx + rr * math.cos(a), 1000 + rr * 0.6 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)]
        ss.line(pts, (255, 240, 200, int(160 * (1 - j / 3))), 6)
    if k > 0:
        for j in range(3):
            a = lt * 4 + j * 2.1
            x, y = cx + 300 * math.cos(a), 700 + 60 * math.sin(a)
            ss.line([(x + 30 * math.cos(q) * (1 - q / 12), y + 30 * math.sin(q) * (1 - q / 12)) for q in np.linspace(0, 12, 20)], (255, 255, 255, int(230 * k)), 6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.03 * k, rot=1.2 * k * math.sin(lt * 20))


# ======================================================================= cena 5: VISÃO — as cartas
def letter(ss, x, y, w, h, rot, seal=True, lines=7):
    P = lambda pts: [(x + px * math.cos(math.radians(rot)) - py * math.sin(math.radians(rot)),
                      y + px * math.sin(math.radians(rot)) + py * math.cos(math.radians(rot))) for px, py in pts]
    ss.poly(P([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]), fill=PAPER, ink=INK, w=6)
    for j in range(lines):
        yy = -h / 2 + h * (0.18 + j * 0.1)
        ss.line(P([(-w * 0.38, yy), (w * (0.38 - 0.1 * (j % 3)), yy)]), (110, 90, 80), 6)
    if seal:
        sx, sy = P([(0, h * 0.34)])[0]
        ss.circle(sx, sy, w * 0.1, fill=SEAL, ink=INK, w=4)


def letters(ctx, lt):
    tc = ctx.wt("cartas"); tm = ctx.wt("mandar")
    c = ease(clamp01((lt - tc + 0.3) / 0.6)); m = ease(clamp01((lt - tm + 0.2) / 0.5))
    img = land_bg().copy()
    ss = SS(W, H, s=2)
    ss.poly([(-20, 1180), (W + 20, 1120), (W + 20, 1260), (-20, 1320)], fill=STREAM)
    for k in range(6):
        x = (k * 220 + lt * 90) % (W + 200) - 100
        ss.line([(x, 1200), (x + 90, 1195)], (220, 240, 255), 6)
    img.alpha_composite(ss.get())
    img = img.filter(ImageFilter.GaussianBlur(8))
    ss = SS(W, H, s=2)
    # mão do mensageiro (luva) entregando, a sua mão recebendo
    gx = lerp(W + 200, 760, c)
    ss.line([(W + 300, 560), (gx + 80, 620)], INK, 120); ss.line([(W + 300, 560), (gx + 80, 620)], (60, 60, 80), 100)
    for j, (dx, dy, r) in enumerate([(-260, 40, -12), (-200, 10, 6), (-140, -20, 18)]):
        letter(ss, gx + dx * c, 640 + dy, 380, 480, r * c)
    # lupa da VISÃO sobre o lacre
    if m > 0:
        lx, ly = 520, 760
        ss.circle(lx, ly, 200 * m, fill=(255, 255, 255, 60), ink=INK, w=14)
        ss.line([(lx + 140 * m, ly + 140 * m), (lx + 260 * m, ly + 260 * m)], INK, 34)
        ss.circle(lx, ly, 80 * m, fill=SEAL, ink=INK, w=6)
        ss.text((lx, ly), "P", int(90 * m), "anton", fill=(255, 220, 200))
        ss.text((lx, ly - 250 * m), "LISBOA", int(60 * m), "mont-Black", fill=WHITE, stroke=6, stroke_fill=INK)
    # sua mão (de baixo)
    ss.line([(300, H + 50), (420, 1500), (480, 1330)], INK, 150); ss.line([(300, H + 50), (420, 1500), (480, 1330)], COAT, 130)
    ss.oval(490, 1300, 110, 80, -30, fill=SKIN, ink=INK, w=6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.02 + 0.03 * m, cy=900)


# ======================================================================= cena 6: amassa e pisa
def anger(ctx, lt):
    ta = ctx.wt("amassei"); tp = ctx.wt("pisei")
    a = ease(clamp01((lt - ta + 0.1) / 0.6)); p = clamp01((lt - tp + 0.35) / 0.35)
    img = A.vgrad(W, H, [(0, (110, 150, 70)), (1, (80, 120, 56))])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(12)
    for k in range(160):
        x = rng.uniform(0, W); y = rng.uniform(0, H)
        ss.line([(x, y), (x + rng.uniform(-10, 10), y - rng.uniform(20, 50))], (*[HILL0, HILL2, (170, 190, 100)][k % 3], 255), 5)
    cx, cy = 540, 1400
    if a < 1:
        letter(ss, cx, cy - 200 * (1 - a), 420 * (1 - 0.6 * a), 520 * (1 - 0.65 * a), 20 * a, lines=int(7 * (1 - a)) + 1)
    if a > 0.4:
        pts = [(cx + (130 + 30 * math.sin(q * 5)) * math.cos(q), cy + (120 + 30 * math.cos(q * 4)) * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 18)]
        ss.poly(pts, fill=PAPER, ink=INK, w=6)
        for j in range(6):
            q = j * 1.1
            ss.line([(cx + 30 * math.cos(q), cy + 30 * math.sin(q)), (cx + 110 * math.cos(q + 0.4), cy + 100 * math.sin(q + 0.4))], (150, 130, 110), 5)
    # bota descendo
    by = lerp(-500, cy - 420, p * p) if p < 1 else cy - 420
    ss.rrect(cx - 130, by - 900, cx + 130, by + 280, 60, fill=BOOT, ink=INK, w=8)
    ss.oval(cx + 40, by + 300, 210, 110, 0, fill=BOOT, ink=INK, w=8)
    ss.rrect(cx - 140, by - 100, cx + 140, by - 40, 10, fill=(90, 70, 60), ink=INK, w=5)
    if p >= 1:
        k = math.exp(-(lt - tp) * 4)
        for j in range(10):
            q = j * math.pi / 5
            ss.line([(cx + 260 * math.cos(q), cy + 100 + 150 * math.sin(q)), (cx + (260 + 120 * k) * math.cos(q), cy + 100 + (150 + 80 * k) * math.sin(q))], (255, 250, 220), 10)
    img.alpha_composite(ss.get())
    sh = 18 * math.exp(-max(0.0, lt - tp) * 6) if p >= 1 else 0
    return A.cam(A.vignette(img, 0.4), zoom=1.03, dy=sh)


# ======================================================================= cena 7: o grito
def shout(ctx, lt):
    ti = ctx.wt("independência")
    k = ease(clamp01((lt - ti + 0.5) / 0.6))
    img = land_bg().copy()
    ss = SS(W, H, s=2)
    # comitiva pequena ao longe
    for j in range(9):
        x = 140 + j * 100; y = 1120 + 14 * (j % 2)
        ss.ellipse(x, y, 34, 18, fill=MULE_D); ss.rect(x - 6, y - 50, x + 6, y - 14, (*COAT_D, 255))
        ss.circle(x, y - 60, 12, fill=HAT)
        if k > 0.5:
            ss.line([(x + 6, y - 40), (x + 30, y - 80 - 20 * k)], COAT_D, 8)
    # ondas do grito
    for j in range(4):
        rr = ((lt * 1.5 + j / 4) % 1.0)
        R = 200 + 700 * rr
        pts = [(540 + R * math.cos(a), 560 + R * 0.7 * math.sin(a)) for a in np.linspace(math.pi * 1.1, math.pi * 1.9, 20)]
        ss.line(pts, (255, 255, 255, int(220 * k * (1 - rr))), 14)
    # braço erguendo o chapéu (POV de baixo, à direita)
    ax = 760; ay = lerp(1500, 620, k)
    ss.line([(980, H + 60), (880, 1400), (ax, ay)], INK, 160); ss.line([(980, H + 60), (880, 1400), (ax, ay)], COAT, 140)
    ss.oval(ax, ay + 20, 80, 60, -20, fill=SKIN, ink=INK, w=6)
    ss.poly([(ax - 180, ay - 20), (ax, ay - 170), (ax + 180, ay - 20), (ax, ay - 50)], fill=HAT, ink=INK, w=8)
    ss.circle(ax + 40, ay - 90, 26, fill=GREEN, ink=INK, w=4)   # laço verde
    mule_ears(ss, lt)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.32), zoom=1.03 + 0.03 * k, rot=-1.2 * k, dy=6 * math.sin(lt * 9))


# ======================================================================= cena 8: o quadro no museu
def frame_art(ss, x0, y0, x1, y1, t, gala=True):
    ss.rect(x0, y0, x1, y1, (214, 196, 150, 255))
    ss.rect(x0, y0 + (y1 - y0) * 0.6, x1, y1, (150, 150, 90, 255))
    rng = np.random.default_rng(1)
    for j in range(8):  # cavaleiros idealizados: cavalos e fardas
        x = lerp(x0 + 70, x1 - 70, j / 7); y = y0 + (y1 - y0) * (0.66 + 0.06 * (j % 2))
        ss.ellipse(x, y, 46, 24, fill=(120, 80, 60) if j % 3 else (236, 232, 220))
        ss.rect(x - 8, y - 70, x + 8, y - 20, (*GALA, 255))
        ss.circle(x, y - 80, 12, fill=HAT)
        ss.line([(x + 8, y - 60), (x + 30, y - 110 - 10 * math.sin(t * 2 + j))], (230, 230, 240), 5)
    ss.rect(x0, y0, x1, y1, (0, 0, 0, 0))


def painting(ctx, lt):
    t6 = ctx.wt("66")
    k = ease(clamp01((lt - t6 + 0.6) / 0.9))
    img = A.vgrad(W, H, [(0, WINE), (1, (60, 18, 30))])
    ss = SS(W, H, s=2)
    ss.rrect(70, 420, 1010, 1060, 10, fill=GOLD, ink=INK, w=8)
    ss.rrect(110, 460, 970, 1020, 6, fill=GOLD_D, ink=INK, w=5)
    frame_art(ss, 130, 480, 950, 1000, lt)
    ss.rrect(360, 1120, 720, 1200, 10, fill=GOLD, ink=INK, w=5)
    # contador 1822 → 1888
    yr = int(round(lerp(1822, 1888, k)))
    ss.text((540, 1430), str(yr), 180, "anton", fill=WHITE if k < 1 else GOLD, stroke=10, stroke_fill=INK)
    ss.text((540, 1600), f"+{yr - 1822} ANOS", 64, "mont-Black", fill=WHITE, stroke=6, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.0 + 0.05 * ease(clamp01(lt / ctx.dur)), cy=800)


# ======================================================================= cena 9: antes × depois
def truth(ctx, lt):
    tc = ctx.wt("cavalo"); tg = ctx.wt("gala")
    c = ease(clamp01((lt - tc + 0.3) / 0.5)); g = ease(clamp01((lt - tg + 0.3) / 0.5))
    img = A.vgrad(W, H, [(0, (250, 236, 200)), (1, (230, 206, 160))])
    ss = SS(W, H, s=2)
    ss.line([(540, 560), (540, 1860)], (120, 90, 70), 6)
    ss.text((270, 620), "1822", 90, "anton", fill=INK)
    ss.text((810, 620), "1888", 90, "anton", fill=GOLD_D, stroke=4, stroke_fill=INK)
    mule(ss, 250, 860, 330, t=lt, rider=False)
    if c > 0:   # cavalo branco elegante
        s = 330
        P = lambda pts: [(800 + px * s, 860 + py * s) for px, py in pts]
        ss.poly(P(A.ell_pts(0, 0.08, 0.5, 0.2, 0, 40)), fill=(246, 244, 236, int(255 * c)), ink=(*INK, int(255 * c)), w=4)
        ss.poly(P([(0.3, -0.05), (0.52, -0.5), (0.68, -0.44), (0.5, 0.1)]), fill=(246, 244, 236, int(255 * c)), ink=(*INK, int(255 * c)), w=4)
        ss.poly(P(A.ell_pts(0.7, -0.42, 0.14, 0.08, 30, 24)), fill=(246, 244, 236, int(255 * c)), ink=(*INK, int(255 * c)), w=4)
        for bx in (-0.32, -0.2, 0.26, 0.38):
            ss.line(P([(bx, 0.2), (bx + 0.04 * math.sin(lt * 6 + bx * 10), 0.78)]), (*INK, int(255 * c)), 18)
        ss.line(P([(-0.48, 0.0), (-0.62, 0.35)]), (220, 214, 200, int(255 * c)), 22)
    # roupas
    def coat(cx, cy, col, gala):
        ss.poly([(cx - 150, cy - 180), (cx + 150, cy - 180), (cx + 180, cy + 260), (cx - 180, cy + 260)], fill=col, ink=INK, w=6)
        ss.line([(cx, cy - 180), (cx, cy + 260)], INK, 4)
        if gala:
            for sx in (-1, 1):
                ss.ellipse(cx + sx * 150, cy - 170, 70, 30, fill=GOLD, ink=INK, w=4)
                for q in range(5): ss.line([(cx + sx * (110 + q * 16), cy - 150), (cx + sx * (110 + q * 16), cy - 110)], GOLD_D, 5)
            for q in range(5): ss.circle(cx - 40, cy - 120 + q * 80, 14, fill=GOLD, ink=INK, w=3)
            ss.line([(cx - 160, cy - 160), (cx + 170, cy + 200)], GREEN, 26)
        else:
            for q in range(3): ss.circle(cx + 30, cy - 100 + q * 110, 12, fill=(80, 60, 50))
            ss.oval(cx - 60, cy + 120, 40, 26, 10, fill=COAT_D)   # mancha da estrada
    coat(270, 1420, COAT, False)
    if g > 0:
        coat(810, 1420 + 200 * (1 - g), GALA, True)
    A.arrow(ss, 470, 1000, 470 + 140 * c, 1000, GREEN, w=30)
    if g > 0: A.arrow(ss, 470, 1560, 470 + 140 * g, 1560, GREEN, w=30)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.0 + 0.02 * math.sin(lt))


# ======================================================================= cena 10: volta ao quadro 0
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.35) / (ctx.dur * 0.6)))
    z = hook_frame(tr)
    if k >= 1:
        return z
    img = land_bg().copy()
    ss = SS(W, H, s=2)
    road(ss, lt, speed=30)
    bush(ss, 250, 1120, 90, lt, hi=1.0)
    mule_ears(ss, lt)
    img.alpha_composite(ss.get())
    img = A.cam(A.vignette(img, 0.32), zoom=1.2 - 0.16 * ease(clamp01(lt / ctx.dur)), cx=300, cy=1100)
    return Image.blend(img.convert("RGBA"), z.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    return hook_frame(0.4, with_ears=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 800)
    ww, hh = int(s * 1.0), int(s * 1.05)
    ss = SS(ww, hh, s=2)
    mule(ss, ww * 0.42, hh * 0.52, s * 0.62, t=0.2)
    return ss.get()
