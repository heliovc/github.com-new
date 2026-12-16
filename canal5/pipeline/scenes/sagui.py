"""Dia 24A — "E se você fosse um sagui no fio da internet?" (formato CURTO; paleta: manhã de cidade, céu
azul-celeste → creme-limão, prédios pastel menta / rosa-chá / mostarda, poste cinza, fio preto, sagui cinza-prateado
com tufos brancos e cara café; raio-X uva-escuro com vidro ciano e a luz em rosa-choque; Visão do Bicho = só duas
cores básicas, vermelho e verde parecidos).

Cenas: hook (contra-plongée: o sagui andando no fio que cruza a rua, rabo anelado balançando, carros lá embaixo),
who (close no sagui no fio + selo do raio riscado), glass (corte do cabo: capa, casca de vidro, miolo de 9 µm que
acende, e um fio de cabelo do lado para comparar), vision (tela dividida: a mangueira com mangas vermelhas como você
vê × como o sagui macho vê; mãozinhas na borda), bounce (corte comprido da fibra: o raio rosa quica nas paredes),
speed (a Terra com o rastro de luz dando 5 voltas e o relógio de 1 s), blink (pulsos acesos/apagados viram 1 e 0 e
montam o vídeo), loop (o fio entra na casa, o celular mostra o sagui → volta ao quadro inicial).
Fatos: Corning e USP (núcleo ~9 µm, reflexão total, 1310/1550 nm); v = c/n (~200 mil km/s); visão de cores do
Callithrix ligada ao X (machos dicromatas). Nada que incentive maltratar animal (a descrição avisa sobre fios de
energia e pede para não alimentar).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (118, 190, 236); SKY1 = (190, 226, 240); SKY2 = (246, 240, 186)
B1 = (150, 214, 186); B2 = (240, 186, 176); B3 = (232, 196, 96); B4 = (170, 190, 226)
WIN = (236, 246, 250); WIN_D = (90, 120, 140)
POLE = (150, 150, 158); POLE_D = (110, 110, 118); WIRE = (36, 32, 40)
ROAD = (92, 96, 108); ROAD_L = (240, 236, 220)
FUR = (150, 146, 144); FUR_D = (96, 90, 88); FUR_L = (196, 192, 186); FACE = (70, 50, 40); TUFT = (250, 250, 246)
EYE = (156, 96, 40)
GRAPE0 = (40, 20, 56); GRAPE1 = (18, 8, 30); GRID = (62, 36, 84)
GLASS = (110, 230, 240); GLASS_D = (50, 150, 180); PINK = (255, 70, 170); PINK_L = (255, 180, 225)
GOLD = (255, 205, 40); RED = (236, 60, 60)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= o sagui (de lado, olhando para a esquerda)
def sagui(ss, x, y, s, t=0.0, walk=0.0, tail=0.0, blink=0.0, head=1.0, flip=1, look=0.0):
    """(x, y) = ponto do fio sob a barriga; s = comprimento do corpo. Devolve o centro da cabeça."""
    P = lambda pts: A.xf(pts, x, y, s, 0, flip)
    lw = max(2.0, s * 0.012)
    # rabo comprido e anelado, pendurado para baixo e para trás
    sw = 0.08 * tail
    tp = A.spline([(0.42, -0.2), (0.62, -0.12), (0.72 + sw, 0.12), (0.7 + 2 * sw, 0.42), (0.6 + 3 * sw, 0.7),
                   (0.66 + 3.5 * sw, 0.92)], 8, closed=False)
    tps = P(tp)
    ss.line(tps, INK, s * 0.12)
    ss.line(tps, FUR, s * 0.1)
    for k in range(2, len(tps) - 1, 4):
        (ax, ay), (bx, by) = tps[k], tps[k + 1]
        L = math.hypot(bx - ax, by - ay) or 1
        nx, ny = -(by - ay) / L, (bx - ax) / L
        ss.line([(ax + nx * s * 0.05, ay + ny * s * 0.05), (ax - nx * s * 0.05, ay - ny * s * 0.05)], FUR_D, s * 0.035)
    # patas (agarradas no fio); o andar alterna
    for k, (px, ph) in enumerate(((-0.34, 0.0), (-0.18, math.pi), (0.22, math.pi), (0.36, 0.0))):
        dx = 0.05 * math.sin(walk * 2 * math.pi + ph)
        lift = max(0.0, math.sin(walk * 2 * math.pi + ph)) * 0.05
        top = (px + dx * 0.4, -0.18)
        foot = (px + dx, -0.02 - lift)
        col = FUR_D if k in (1, 2) else FUR
        ss.line(P([top, foot]), INK, s * 0.085)
        ss.line(P([top, foot]), col, s * 0.065)
        ss.poly(P(A.ell_pts(foot[0], foot[1] + 0.02, 0.045, 0.03, 0, 14)), fill=(60, 50, 46), ink=INK, w=lw * 0.7)
    # corpo com listras nas costas
    body = A.spline([(-0.42, -0.14), (-0.44, -0.3), (-0.24, -0.42), (0.1, -0.44), (0.4, -0.38), (0.5, -0.24),
                     (0.4, -0.12), (0.0, -0.1)], 10)
    ss.poly(P(body), fill=FUR, ink=INK, w=lw)
    ss.poly(P(A.ell_pts(-0.05, -0.17, 0.3, 0.06, 0, 20)), fill=FUR_L)
    for k in range(6):
        u = -0.2 + k * 0.11
        ss.line(P([(u, -0.43), (u + 0.03, -0.34), (u + 0.01, -0.26)]), FUR_D, s * 0.03)
    # cabeça
    hk = head
    hx, hy = -0.46, -0.5
    r = 0.2 * hk
    for ex in (-1, 1):   # tufos brancos das orelhas (a marca do sagui)
        bx = hx + ex * 0.15 * hk
        tuft = A.spline([(bx, hy - 0.06 * hk), (bx + ex * 0.1 * hk, hy - 0.17 * hk), (bx + ex * 0.17 * hk, hy - 0.06 * hk),
                         (bx + ex * 0.13 * hk, hy + 0.06 * hk), (bx + ex * 0.03 * hk, hy + 0.04 * hk)], 8)
        ss.poly(P(tuft), fill=TUFT, ink=INK, w=lw)
        for j in range(4):
            a = -0.9 + j * 0.4
            ss.line(P([(bx + ex * 0.04 * hk, hy - 0.02 * hk),
                       (bx + ex * (0.04 + 0.1 * math.cos(a)) * hk, hy + (-0.02 + 0.1 * math.sin(a)) * hk)]),
                    (214, 214, 210), lw * 0.7)
    ss.poly(P(A.ell_pts(hx, hy, r * 1.05, r, 0, 36)), fill=FUR_D, ink=INK, w=lw)
    ss.poly(P(A.ell_pts(hx, hy + 0.03 * hk, r * 0.8, r * 0.78, 0, 30)), fill=FACE)
    # mancha branca na testa
    ss.poly(P(A.ell_pts(hx, hy - 0.13 * hk, 0.05 * hk, 0.035 * hk, 0, 14)), fill=TUFT)
    # olhos grandes
    ey = hy - 0.02 * hk
    op = 1.0 - clamp01(blink)
    for ex in (-1, 1):
        cx = hx + ex * 0.075 * hk
        er = 0.058 * hk
        if op > 0.08:
            ss.poly(P(A.ell_pts(cx, ey, er, er * op, 0, 24)), fill=EYE, ink=INK, w=lw)
            px = cx + look * 0.02 * hk
            ss.poly(P(A.ell_pts(px, ey, er * 0.55, er * 0.55 * op, 0, 18)), fill=(14, 10, 12))
            hx2, hy2 = P([(px + 0.018 * hk, ey - 0.02 * hk * op)])[0]
            ss.circle(hx2, hy2, s * 0.014 * hk, fill=(255, 255, 255))
        else:
            ss.line(P([(cx - er, ey), (cx + er, ey)]), INK, lw * 1.5)
    # focinho
    ss.poly(P(A.ell_pts(hx, hy + 0.1 * hk, 0.06 * hk, 0.04 * hk, 0, 16)), fill=(110, 84, 70))
    ss.circle(*P([(hx - 0.02 * hk, hy + 0.09 * hk)])[0], s * 0.008 * hk, fill=INK)
    ss.circle(*P([(hx + 0.02 * hk, hy + 0.09 * hk)])[0], s * 0.008 * hk, fill=INK)
    ss.line(P([(hx - 0.025 * hk, hy + 0.14 * hk), (hx + 0.025 * hk, hy + 0.14 * hk)]), INK, lw * 0.7)
    return P([(hx, hy)])[0]


# ======================================================================= a rua de manhã (sem o sagui)
def city_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (1, SKY2)])
        ss = SS(W, H, s=1)
        ss.circle(220, 300, 220, fill=(255, 250, 210, 70))
        ss.circle(220, 300, 110, fill=(255, 250, 220, 255))
        rng = np.random.default_rng(24)
        cols = [B1, B2, B3, B4]
        x = -30
        k = 0
        while x < W + 30:   # prédios pastel
            w = rng.uniform(170, 260); h = rng.uniform(500, 1000)
            c = cols[k % 4]
            ss.rect(x, 1900 - h, x + w, 1900, (*c, 255))
            ss.rect(x + w - 26, 1900 - h, x + w, 1900, (*A.mixc(c, INK, 0.18), 255))
            for yy in range(int(1900 - h + 40), 1700, 110):
                for xx in range(int(x + 26), int(x + w - 60), 70):
                    ss.rect(xx, yy, xx + 40, yy + 60, (*(WIN if rng.uniform() < 0.7 else WIN_D), 255))
            x += w + rng.uniform(0, 26); k += 1
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(3)))
        return img
    return cached("city", mk).copy()


def wire_y(x):
    """o fio cai em catenária de (−50, 760) a (1130, 700)"""
    u = (x + 50) / 1180
    return lerp(760, 700, u) + 170 * 4 * u * (1 - u)


def street(ss, t):
    # rua lá embaixo, vista de baixo para cima (só a calçada e os carros na parte de baixo)
    ss.poly([(-20, 1660), (W + 20, 1640), (W + 20, H + 20), (-20, H + 20)], fill=ROAD)
    for k in range(6):
        x = ((k * 230 - t * 80) % 1380) - 150
        ss.rect(x, 1770, x + 120, 1784, ROAD_L)
    for k, (col, sp, y) in enumerate((((232, 88, 70), 160, 1700), ((70, 130, 210), -120, 1830))):
        cx = ((sp * t + k * 500) % 1500) - 200
        ss.rrect(cx - 110, y - 46, cx + 110, y + 20, 22, fill=col, ink=INK, w=4)
        ss.rrect(cx - 60, y - 82, cx + 60, y - 40, 16, fill=(200, 230, 246), ink=INK, w=4)
        for wx in (-62, 62):
            ss.circle(cx + wx, y + 22, 24, fill=(40, 40, 46), ink=INK, w=3)


def poles(ss):
    for px in (40, 1050):
        ss.rect(px - 26, 500, px + 26, 1700, POLE)
        ss.rect(px + 8, 500, px + 26, 1700, POLE_D)
        ss.rrect(px - 90, 560, px + 90, 590, 8, fill=POLE_D, ink=INK, w=3)
        ss.rrect(px - 34, 640, px + 34, 700, 10, fill=(70, 70, 78), ink=INK, w=3)   # caixa de emenda


def wires(ss):
    # fios de energia lá no alto (bem longe do sagui) e o fio de internet embaixo
    ss.line([(-50, 575), (W + 50, 575)], (60, 56, 64), 6)
    pts = [(x, wire_y(x)) for x in range(-50, 1140, 20)]
    ss.line(pts, WIRE, 16)


def world(t, with_sagui=True):
    img = city_bg()
    ss = SS(W, H, s=2)
    street(ss, t)
    poles(ss)
    wires(ss)
    if with_sagui:
        x = 560 - 18 * math.sin(t * 0.5)
        sagui(ss, x, wire_y(x) - 4, 440, t, walk=t * 0.9, tail=math.sin(t * 1.8), head=1.35,
              blink=1.0 if t > 0.5 and (t % 3.3) > 3.15 else 0.0, look=0.4 * math.sin(t * 0.6))
    img.alpha_composite(ss.get())
    return img


def hook_frame(t):
    return A.vignette(world(t), 0.28)


def hook_cam(t):
    push = 0.14 * easeio(clamp01((t - 2.6) / 1.2))
    return A.cam(hook_frame(t), zoom=1.08 + push + 0.015 * math.sin(t * 0.9), cy=900 - 1500 * push, dx=10 * math.sin(t * 0.8),
                 rot=0.6 * math.sin(t * 0.7))


def hook(ctx, lt):
    return hook_cam(lt)


# ======================================================================= quem sou: close + selo sem eletricidade
def who(ctx, lt):
    te = ctx.wt("eletricidade")
    img = city_bg()
    img = A.cam(img, zoom=1.4, cy=800).filter(ImageFilter.GaussianBlur(6))
    ss = SS(W, H, s=2)
    ss.line([(-50, 1010), (W + 50, 960)], WIRE, 34)
    x = 600
    sagui(ss, x, lerp(1010, 960, (x + 50) / 1180) - 8, 860, lt, walk=lt * 0.4, tail=math.sin(lt * 1.6), head=1.3,
          look=-0.6)
    u = ease(clamp01((lt - te + 0.4) / 0.45))
    if u > 0:
        cx, cy, R = 800, 1480, 170 * A.back(u)
        ss.circle(cx, cy, R, fill=(255, 255, 255), ink=INK, w=8)
        bolt = [(-0.15, -0.6), (0.25, -0.6), (0.05, -0.1), (0.3, -0.1), (-0.2, 0.65), (-0.02, 0.05), (-0.28, 0.05)]
        ss.poly(A.xf(bolt, cx, cy, R), fill=GOLD, ink=INK, w=5)
        ss.circle(cx, cy, R * 0.92, ink=RED, w=22)
        ss.line([(cx - R * 0.65, cy + R * 0.65), (cx + R * 0.65, cy - R * 0.65)], RED, 22)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.12, 1.0, ease(clamp01(lt / 1.4))), cy=1000, dx=6 * math.sin(lt))


# ======================================================================= raio-X: o vidro por dentro
def xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, GRAPE0), (1, GRAPE1)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (*GRID, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (*GRID, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("xray", mk).copy()


def glass(ctx, lt):
    tl = ctx.wt("luz"); tc = ctx.wt("cabelo")
    img = xray_bg()
    ss = SS(W, H, s=2)
    cx, cy = 320, 700
    z = ease(clamp01(lt / 1.2))
    R = lerp(140, 250, z)                       # casca de vidro = 125 µm
    ss.circle(cx, cy, R * 1.12, fill=(30, 28, 34), ink=(90, 90, 100), w=6)       # capa
    ss.circle(cx, cy, R, fill=(*GLASS_D, 150), ink=GLASS, w=6)
    li = ease(clamp01((lt - tl + 0.3) / 0.4))
    rc = R * 9 / 125                            # miolo = 9 µm (mesma escala)
    if li > 0:
        ss.circle(cx, cy, rc * (4 + 0.8 * math.sin(lt * 8)), fill=(*PINK, int(110 * li)))
    ss.circle(cx, cy, max(rc, 8), fill=A.mixc(GLASS, PINK_L, li), ink=PINK if li > 0 else GLASS, w=3)
    ss.text((cx, cy - R * 1.12 - 60), "FIBRA", 64, "anton", fill=GLASS, stroke=6)
    if li > 0:
        A.arrow(ss, cx, cy + R * 1.12 + 40, cx, cy + rc + 14, PINK, w=18)
        ss.text((cx, cy + R * 1.12 + 75), "MIOLO 9 µm", 56, "anton", fill=PINK_L, stroke=6)
    # o fio de cabelo na mesma escala (~90 µm: 10× o miolo)
    u = ease(clamp01((lt - tc + 0.9) / 0.6))
    if u > 0:
        hx = 830
        hr = R * 90 / 125 * A.back(u)
        ss.circle(hx, cy, hr, fill=(120, 76, 44), ink=INK, w=6)
        ss.circle(hx - hr * 0.3, cy - hr * 0.3, hr * 0.25, fill=(160, 110, 70))
        ss.text((hx, cy - R * 1.12 - 60), "CABELO ~90 µm", 56, "anton", fill=(230, 190, 150), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.05, lt / max(1, ctx.dur)), cy=1000, dx=4 * math.sin(lt))


# ======================================================================= Visão do Bicho: 2 cores
def mango_tree(t):
    img = A.vgrad(W, H, [(0, (150, 210, 240)), (1, (210, 236, 200))])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(5)
    ss.poly([(380, 1950), (430, 1300), (520, 1100), (600, 1300), (660, 1950)], fill=(120, 80, 50), ink=INK, w=5)
    for k in range(26):   # copa
        x, y = rng.uniform(40, 1040), rng.uniform(420, 1350)
        ss.circle(x, y, rng.uniform(110, 190), fill=(54, 150, 60) if k % 3 else (34, 120, 50))
    for k in range(40):   # folhas
        x, y = rng.uniform(40, 1040), rng.uniform(420, 1400)
        a = rng.uniform(0, 6.28)
        ss.poly(A.ell_pts(x, y, 46, 16, a, 14), fill=(80, 186, 70), ink=(30, 90, 40), w=3)
    for k in range(9):    # mangas maduras vermelhas
        x, y = rng.uniform(140, 940), rng.uniform(600, 1300)
        sw = 6 * math.sin(t * 1.5 + k)
        ss.poly(A.ell_pts(x + sw, y, 52, 66, 0.3, 24), fill=(222, 40, 50), ink=INK, w=4)
        ss.circle(x + sw - 16, y - 22, 14, fill=(255, 140, 130))
    # mãozinhas do sagui na borda de baixo (POV)
    for k, dx in enumerate((-240, 240)):
        px = 540 + dx; py = 1880 - 12 * math.sin(t * 2.2 + k * 3)
        ss.poly(A.ell_pts(px, py, 120, 96, 0, 24), fill=FUR, ink=INK, w=6)
        for j in (-1, 0, 1):
            ss.poly(A.ell_pts(px + j * 46, py - 92, 20, 34, 0, 14), fill=(60, 50, 46), ink=INK, w=3)
    img.alpha_composite(ss.get())
    return img


DEUT = np.array([[0.367, 0.861, -0.228], [0.280, 0.673, 0.047], [-0.012, 0.043, 0.969]], dtype=np.float32)


def dichromat(img):
    a = np.asarray(img.convert("RGB"), dtype=np.float32) / 255.0
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    o = np.clip(lin @ DEUT.T, 0, 1)
    s = np.where(o <= 0.0031308, o * 12.92, 1.055 * o ** (1 / 2.4) - 0.055)
    return Image.fromarray((s * 255).astype(np.uint8)).convert("RGBA")


def vision(ctx, lt):
    tv = ctx.wt("vermelho")
    base = mango_tree(lt)
    dich = dichromat(base)
    u = ease(clamp01((lt - 0.3) / max(0.6, tv - 0.2)))
    split = int(lerp(W, 540, u))
    out = base.copy()
    if split < W:
        out.paste(dich.crop((split, 0, W, H)), (split, 0))
    ss = SS(W, H, s=2)
    if split < W:
        ss.line([(split, 0), (split, H)], (255, 255, 255), 10)
    ss.text((270, 580), "VOCÊ", 80, "anton", fill=(255, 255, 255), stroke=7)
    if u > 0.3:
        ss.text((810, 580), "EU", 80, "anton", fill=GOLD, stroke=7)
    v = ease(clamp01((lt - tv) / 0.4))
    if v > 0:
        ss.text((540, 1500), "SÓ 2 CORES BÁSICAS", int(lerp(50, 80, v)), "anton", fill=GOLD, stroke=8)
    out.alpha_composite(ss.get())
    return A.cam(out, zoom=lerp(1.0, 1.06, lt / max(1, ctx.dur)), cy=1000, dx=6 * math.sin(lt * 0.9))


# ======================================================================= a luz quica nas paredes
def fiber_long(ss, top, bot, t):
    ss.rect(-20, top - 70, W + 20, top, (*GLASS_D, 160))
    ss.rect(-20, bot, W + 20, bot + 70, (*GLASS_D, 160))
    ss.rect(-20, top, W + 20, bot, (*GLASS, 70))
    ss.line([(-20, top), (W + 20, top)], GLASS, 6)
    ss.line([(-20, bot), (W + 20, bot)], GLASS, 6)


def bounce(ctx, lt):
    tv = ctx.wt("volta")
    img = xray_bg()
    ss = SS(W, H, s=2)
    top, bot = 680, 1000
    fiber_long(ss, top, bot, lt)
    # raio em zigue-zague: avança com o tempo
    head = lt * 520 - 60
    seg = 300
    pts = []
    x = -60
    while x <= head:
        k = int((x + 60) // seg)
        f = ((x + 60) % seg) / seg
        y = lerp(top + 10, bot - 10, f) if k % 2 == 0 else lerp(bot - 10, top + 10, f)
        pts.append((x, y)); x += 12
    if len(pts) > 1:
        ss.line(pts, (*PINK, 90), 40)
        ss.line(pts, PINK, 14)
        ss.line(pts, PINK_L, 5)
        ss.circle(*pts[-1], 24, fill=(255, 240, 250))
    for k in range(1, 6):   # brilho nos pontos onde bate
        bx = -60 + k * seg
        if bx < head:
            by = bot - 10 if k % 2 else top + 10
            g = clamp01(1 - (head - bx) / 400)
            ss.circle(bx, by, 30 + 40 * g, fill=(255, 255, 255, int(200 * g + 40)))
    u = ease(clamp01((lt - tv + 0.3) / 0.4))
    if u > 0:
        ss.text((540, 1440), "VOLTA SEMPRE", int(lerp(50, 92, u)), "anton", fill=PINK_L, stroke=8)
    ss.text((540, 560), "VIDRO", 60, "anton", fill=GLASS, stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.15, 1.0, ease(clamp01(lt / 1.5))), cy=1000, dx=-30 * ease(clamp01(lt / 3)))


# ======================================================================= 5 voltas na Terra em 1 segundo
def earth(ss, cx, cy, R, t):
    ss.circle(cx, cy, R * 1.12, fill=(80, 160, 255, 50))
    ss.circle(cx, cy, R, fill=(40, 110, 210), ink=INK, w=8)
    for (a, b, rx, ry) in ((-0.5, -0.3, 0.32, 0.38), (0.35, 0.1, 0.28, 0.42), (0.0, -0.75, 0.4, 0.12),
                           (-0.3, 0.55, 0.22, 0.2)):
        x = cx + R * (a + 0.08 * math.sin(t * 0.3)); y = cy + R * b
        ss.poly(A.ell_pts(x, y, R * rx, R * ry, 0.4, 24), fill=(90, 190, 100))


def speed(ctx, lt):
    ts = ctx.wt("segundo"); tv = ctx.wt("voltas")
    img = A.vgrad(W, H, [(0, (10, 8, 30)), (1, (30, 14, 50))])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(9)
    for k in range(60):
        ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), fill=(255, 255, 255, 180))
    cx, cy, R = 540, 1040, 260
    earth(ss, cx, cy, R, lt)
    go = clamp01((lt - ts + 0.2) / max(0.8, ctx.dur - (ts - 0.2) - 0.6))
    laps = 5 * ease(go)
    rr = R + 50
    if laps > 0:
        n = int(laps * 90) + 2
        pts = []
        for i in range(n):
            a = -math.pi / 2 + (i / 90) * 2 * math.pi
            k = i / 90
            r2 = rr + 22 * k
            pts.append((cx + r2 * math.cos(a), cy + r2 * 0.92 * math.sin(a)))
        ss.line(pts[-60:] if len(pts) > 60 else pts, PINK, 12)
        ss.circle(*pts[-1], 22, fill=(255, 240, 250))
    ss.text((540, 1560), (lambda n: f"{n} VOLTA" + ("S" if n != 1 else ""))(min(5, int(laps + 0.02))), 110, "anton", fill=PINK_L, stroke=9)
    # relógio de 1 segundo
    sec = clamp01(go)
    ss.rrect(330, 490, 750, 620, 30, fill=(255, 255, 255), ink=INK, w=6)
    ss.text((540, 555), f"{sec:0.2f} s".replace(".", ","), 90, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.0, ease(clamp01(lt / 1.5))), cy=1000, rot=0.5 * math.sin(lt))


# ======================================================================= pisca: 1 e 0
def blink(ctx, lt):
    ta = ctx.wt("Acesa"); tp = ctx.wt("Apagada")
    img = xray_bg()
    ss = SS(W, H, s=2)
    top, bot = 880, 1030
    fiber_long(ss, top, bot, lt)
    bits = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0]
    off = (lt * 360) % 140
    sh = ease(clamp01((lt - ta + 0.3) / 0.5))
    for i, b in enumerate(bits):
        x = W + 60 - i * 140 + off - 140
        if b:
            ss.rrect(x - 50, top + 30, x + 50, bot - 30, 20, fill=(*PINK, 220))
            ss.circle(x, (top + bot) / 2, 70, fill=(*PINK, 60))
        else:
            ss.rrect(x - 50, top + 30, x + 50, bot - 30, 20, ink=(120, 90, 140), w=4)
        if sh > 0:
            ss.text((x, top - 70), str(b), int(90 * sh), "anton", fill=GOLD if b else (180, 160, 200), stroke=7)
    # o vídeo se montando a partir dos bits
    u = ease(clamp01((lt - tp + 0.2) / 0.6))
    if u > 0:
        fx, fy = 540, 600
        ss.rrect(fx - 220, fy - 150, fx + 220, fy + 150, 24, fill=(20, 16, 30), ink=(255, 255, 255), w=6)
        n = int(u * 24)
        for k in range(n):
            cx = fx - 200 + (k % 6) * 72; cy = fy - 130 + (k // 6) * 72
            ss.rect(cx, cy, cx + 68, cy + 68, (*A.mixc(SKY0, B3, (k % 5) / 4), 255))
        if u > 0.9:
            ss.poly([(fx - 40, fy - 50), (fx - 40, fy + 50), (fx + 50, fy)], fill=(255, 255, 255), ink=INK, w=4)
    ss.text((540, 1460), "BILHÕES POR SEGUNDO", 64, "anton", fill=PINK_L, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.06, lt / max(1, ctx.dur)), cy=1000, dx=5 * math.sin(lt * 1.2))


# ======================================================================= loop: o celular mostra o sagui → início
def phone_scene(t):
    img = city_bg()
    img = A.cam(img, zoom=1.2, cy=900).filter(ImageFilter.GaussianBlur(8))
    ss = SS(W, H, s=2)
    # o fio desce do poste e entra na casa; a luz rosa corre por ele
    path = [(-40, 520), (300, 600), (300, 1500)]
    ss.line(path, WIRE, 18)
    for k in range(6):
        ph = (t * 0.8 + k / 6) % 1
        d = ph * (360 + 900)
        p = (lerp(-40, 300, d / 360), lerp(520, 600, d / 360)) if d < 360 else (300, 600 + (d - 360))
        ss.circle(*p, 14, fill=PINK)
    # celular
    px, py = 640, 1150
    ss.rrect(px - 230, py - 430, px + 230, py + 430, 50, fill=(24, 22, 30), ink=INK, w=8)
    ss.rect(px - 200, py - 380, px + 200, py + 380, (*SKY1, 255))
    img.alpha_composite(ss.get())
    mini = world(t).resize((400, 760), Image.LANCZOS)
    img.alpha_composite(mini, (px - 200, py - 380))
    s2 = SS(W, H, s=2)
    s2.line([(300, 1500), (300, 1700), (px, 1700), (px, py + 430)], WIRE, 18)
    img.alpha_composite(s2.get())
    return img


def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - (ctx.dur - 1.2)) / 1.0))
    hk = hook_cam(tr)
    if k >= 1:
        return hk
    a = A.cam(phone_scene(lt), zoom=lerp(1.0, 1.25, ease(clamp01(lt / max(1, ctx.dur - 1.2)))), cx=640, cy=1150)
    if k <= 0:
        return a
    return Image.blend(a.convert("RGBA"), hk.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    return world(0.4, with_sagui=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 620)
    w, h = int(s * 1.5), int(s * 1.6)
    ss = SS(w, h, s=2)
    ss.line([(0, h * 0.62), (w, h * 0.58)], WIRE, s * 0.04)
    sagui(ss, w * 0.55, h * 0.6, s * 0.95, 0.6, walk=0.1, tail=0.3, head=1.7, look=0.4)
    return ss.get()
