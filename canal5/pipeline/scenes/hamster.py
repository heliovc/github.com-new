"""Dia 14B — "E se você fosse um hamster na rodinha?" (formato CURTO; paleta: quarto à noite, parede verde-garrafa,
serragem creme, rodinha tangerina, hamster dourado com barriga creme; raio-X em azul-marinho de planta técnica com
bobina cor de cobre, ímã vermelho × azul e elétrons em amarelo (amarelo = eletricidade); LED branco-quente).

Cenas: hook (o hamster correndo na rodinha, o LED piscando na parede), dynamo (o dínamo encostado na roda, igual o da
bicicleta), vision (Visão do Bicho: tudo borrado e quase sem cor, os bigodes "acendem" o que tocam), magnet (raio-X: o
ímã girando dentro do rolo de cobre), change (as linhas do ímã varrendo o fio, gráfico subindo e descendo), current
(elétrons amarelos correndo no fio até o LED), faraday (1831: ímã parado, LED apagado), light (corre = acende, para =
apaga), loop (volta ao hook).
Fatos: Beaulieu & Reebs (2009) — até ~9 km por noite; Faraday (1831) — indução; acuidade do hamster ~0,5 ciclo/grau
(Emerson 1980) × humano ~30–60. Nada que ponha animal em perigo (rodinha normal de gaiola, o dínamo não pesa).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

WALL0 = (30, 70, 56); WALL1 = (16, 40, 32)
CHIP = (236, 214, 166); CHIP_D = (196, 168, 116)
WHEEL = (255, 140, 40); WHEEL_D = (200, 96, 20)
FUR = (232, 168, 84); FUR_D = (184, 118, 50); BELLY = (252, 236, 206)
PINK = (250, 150, 160)
LED = (255, 246, 200)
NAVY = (14, 26, 60); NAVY_L = (40, 70, 130)
COPPER = (214, 120, 60); COPPER_L = (250, 170, 110)
NRED = (230, 60, 60); SBLUE = (60, 120, 230)
YEL = (255, 222, 40)
WX, WY, WR = 540, 1120, 470   # rodinha
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= o hamster (de lado, cabeça à direita)
def hamster(ss, x, y, s, t=0.0, run=1.0, ang=0.0, eye=1.0, a=255):
    P = lambda pts: A.xf(pts, x, y, s, ang)
    ph = t * 18.0 * run
    # patas (atrás do corpo)
    for k, (bx, off) in enumerate([(-0.45, 0.0), (0.35, math.pi), (-0.3, math.pi), (0.5, 0.0)]):
        sw = math.sin(ph + off)
        col = FUR_D if k < 2 else FUR
        fx, fy = bx + 0.22 * sw, 0.62 - 0.08 * max(0, math.cos(ph + off))
        ss.line(P([(bx, 0.35), (fx, fy)]), (*col, a), max(3, s * 0.12))
        ss.ellipse(*P([(fx + 0.06, fy)])[0], s * 0.09, s * 0.05, fill=(*PINK, a))
    bob = 0.04 * abs(math.sin(ph)) * run
    body = A.ell_pts(0, -bob, 0.85, 0.55, 0, 40)
    ss.poly(P(body), fill=(*FUR, a), ink=(*INK, a), w=max(2, s * 0.035))
    ss.poly(P(A.ell_pts(0.1, 0.25 - bob, 0.6, 0.28, 0, 30)), fill=(*BELLY, a))
    ss.poly(P(A.ell_pts(-0.25, -0.25 - bob, 0.4, 0.18, -10, 24)), fill=(*FUR_D, a))
    # cabeça
    hx, hy = 0.72, -0.18 - bob
    ss.poly(P(A.ell_pts(hx, hy, 0.42, 0.38, 0, 36)), fill=(*FUR, a), ink=(*INK, a), w=max(2, s * 0.035))
    ss.poly(P(A.ell_pts(hx + 0.12, hy + 0.16, 0.26, 0.17, 0, 24)), fill=(*BELLY, a))
    # orelha
    ss.poly(P(A.ell_pts(hx - 0.12, hy - 0.38, 0.14, 0.12, 0, 20)), fill=(*PINK, a), ink=(*INK, a), w=max(2, s * 0.03))
    # olho
    ex, ey = P([(hx + 0.1, hy - 0.08)])[0]
    r = s * 0.11 * eye
    ss.circle(ex, ey, r, fill=(18, 12, 16, a))
    ss.circle(ex + r * 0.35, ey - r * 0.35, r * 0.38, fill=(255, 255, 255, a))
    # nariz e bigodes
    nx, ny = P([(hx + 0.42, hy + 0.04)])[0]
    ss.circle(nx, ny, s * 0.06, fill=(*PINK, a), ink=(*INK, a), w=2)
    for k in (-1, 0, 1):
        q = P([(hx + 0.38, hy + 0.08), (hx + 0.78, hy + 0.02 + 0.12 * k + 0.02 * math.sin(t * 9 + k))])
        ss.line(q, (60, 40, 30, a), max(1, s * 0.012))


# ======================================================================= rodinha + dínamo + LED
def wheel(ss, t, spin, x=WX, y=WY, r=WR):
    ss.circle(x, y, r, ink=WHEEL_D, w=34)
    ss.circle(x, y, r, ink=WHEEL, w=22)
    a0 = spin
    for k in range(8):
        a = a0 + k * math.pi / 4
        ss.line([(x, y), (x + (r - 10) * math.cos(a), y + (r - 10) * math.sin(a))], (*WHEEL, 200), 10)
    # degraus (barrinhas da pista)
    for k in range(36):
        a = a0 + k * math.pi / 18
        ss.circle(x + r * math.cos(a), y + r * math.sin(a), 6, fill=WHEEL_D)
    ss.circle(x, y, 40, fill=WHEEL_D, ink=INK, w=4)
    # suporte
    ss.poly([(x - 20, y), (x + 20, y), (x + 200, y + r + 160), (x + 160, y + r + 160)], fill=(140, 150, 160), ink=INK, w=4)


def dynamo(ss, spin, x=WX + 226, y=WY - WR - 20, s=1.0):
    """dínamo de garrafinha encostado no aro"""
    ss.rrect(x - 40 * s, y - 120 * s, x + 40 * s, y + 90 * s, 24 * s, fill=(200, 205, 215), ink=INK, w=5)
    ss.rrect(x - 40 * s, y - 40 * s, x + 40 * s, y + 10 * s, 6 * s, fill=(160, 166, 180))
    ss.circle(x - 46 * s, y + 70 * s, 22 * s, fill=(60, 60, 70), ink=INK, w=4)  # roldana
    a = spin * 6
    ss.line([(x - 46 * s, y + 70 * s), (x - 46 * s + 18 * s * math.cos(a), y + 70 * s + 18 * s * math.sin(a))],
            (220, 220, 230), 5)


def led(ss, x, y, on, r=40):
    if on > 0.02:
        for k in range(4):
            ss.circle(x, y, r * (1.6 + 1.1 * k), fill=(*LED, int(70 * on / (k + 1))))
    ss.circle(x, y, r, fill=A.mixc((120, 110, 90), LED, on), ink=INK, w=5)
    ss.rect(x - 14, y + r - 4, x - 6, y + r + 50, (180, 180, 190)); ss.rect(x + 6, y + r - 4, x + 14, y + r + 50, (180, 180, 190))


def room_bg():
    def mk():
        img = A.vgrad(W, H, [(0, WALL0), (0.7, WALL1), (0.7001, CHIP_D), (1, CHIP)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(3)
        for k in range(30):  # papel de parede: bolinhas
            ss.circle(rng.uniform(0, W), rng.uniform(0, H * 0.7), 10, fill=(50, 96, 78, 255))
        for k in range(400):  # serragem
            x, y = rng.uniform(0, W), rng.uniform(H * 0.7, H)
            ss.ellipse(x, y, rng.uniform(6, 16), rng.uniform(3, 6), fill=(*A.mixc(CHIP, CHIP_D, rng.uniform(0, 1)), 255))
        # grades da gaiola
        for x in range(30, W, 90): ss.rect(x, 0, x + 6, int(H * 0.7), (170, 180, 176, 255))
        img.alpha_composite(ss.get())
        return img
    return cached("room", mk).copy()


def wire(ss, pts, col=(40, 40, 44), w=10):
    ss.line(pts, col, w)


WIRE_PTS = [(WX + 226, WY - WR - 140), (WX + 226, 470), (900, 470)]


def hook_frame(t, run=1.0, on=None):
    img = room_bg()
    ss = SS(W, H, s=2)
    spin = t * 2.4 * run
    wheel(ss, t, spin)
    hamster(ss, WX - 10, WY + WR - 190, 200, t=t, run=run)
    dynamo(ss, spin)
    wire(ss, WIRE_PTS)
    if on is None: on = 0.55 + 0.45 * math.sin(t * 14) ** 2
    led(ss, 920, 470, on * run)
    # linhas de velocidade atrás do hamster
    if run > 0.1:
        for k in range(5):
            yy = WY + WR - 260 + k * 34; x0 = WX - 280 - 60 * ((t * 4 + k * 0.3) % 1)
            ss.line([(x0, yy), (x0 + 90, yy)], (255, 255, 255, int(150 * run)), 6)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.38)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.06 + 0.012 * math.sin(lt * 0.9), dx=6 * math.sin(lt * 0.6), cy=1350)


# ======================================================================= cena 2: o dínamo (igual o da bicicleta)
def dynamo_sc(ctx, lt):
    img = room_bg()
    tb = ctx.wt("bicicleta")
    ss = SS(W, H, s=2)
    spin = lt * 2.4
    wheel(ss, lt, spin)
    hamster(ss, WX - 10, WY + WR - 190, 200, t=lt)
    dynamo(ss, spin)
    wire(ss, WIRE_PTS)
    led(ss, 920, 470, 0.5 + 0.5 * math.sin(lt * 14) ** 2)
    # círculo amarelo no dínamo
    ss.circle(WX + 210, WY - WR - 40, 150 + 8 * math.sin(lt * 6), ink=YEL, w=10)
    img.alpha_composite(ss.get())
    img = A.cam(img, zoom=1.0 + 0.3 * ease(clamp01(lt / 1.2)), cx=WX + 210, cy=WY - WR - 40)
    # quadro da bicicleta entrando
    u = A.back(clamp01((lt - tb + 0.6) / 0.5))
    if u > 0:
        ss = SS(W, H, s=2)
        bx, by = 540, 1600
        ss.rrect(bx - 230, by - 230, bx + 230, by + 230, 30, fill=(255, 255, 255), ink=INK, w=6)
        ss.circle(bx - 40, by + 60, 130, ink=(40, 40, 44), w=16)
        for k in range(6):
            a = lt * 4 + k * math.pi / 3
            ss.line([(bx - 40, by + 60), (bx - 40 + 120 * math.cos(a), by + 60 + 120 * math.sin(a))], (120, 120, 130), 4)
        ss.rrect(bx + 80, by - 140, bx + 130, by + 10, 16, fill=(200, 205, 215), ink=INK, w=4)
        ss.circle(bx + 80, by - 10, 16, fill=(60, 60, 70))
        ss.circle(bx + 140, by - 190, 30, fill=LED, ink=INK, w=4)
        img2 = ss.get()
        A.paste(img, img2, 0, 0, alpha=min(1.0, u))
    return img


# ======================================================================= cena 3: Visão do Bicho (borrado + bigodes)
def vision(ctx, lt):
    base = hook_frame(lt + 2.0)
    g = base.convert("L").convert("RGBA")
    g = Image.blend(g, base, 0.25).filter(ImageFilter.GaussianBlur(26))
    tb = ctx.wt("bigodes")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tb + 0.6) / 0.6))
    # bigodes gigantes em primeiro plano (POV) varrendo
    for k in range(5):
        a = math.radians(-30 + k * 15 + 6 * math.sin(lt * 9 + k))
        x0, y0 = 160, 1560
        ss.line([(x0, y0), (x0 + 900 * math.cos(a), y0 + 900 * math.sin(a) * 0.6)], (60, 40, 30), 7)
        ex, ey = x0 + 900 * math.cos(a), y0 + 900 * math.sin(a) * 0.6
        if u > 0:
            ss.circle(ex, ey, 30 + 18 * math.sin(lt * 8 + k), fill=(255, 240, 160, int(220 * u)))
    ss.ellipse(60, 1640, 260, 220, fill=FUR, ink=INK, w=6)  # focinho na borda
    ss.circle(230, 1570, 34, fill=PINK, ink=INK, w=4)
    ss.text((540, 1840), "TUDO BORRADO", 80, "anton", fill=(255, 255, 255), stroke=7)
    g.alpha_composite(ss.get())
    return A.cam(A.vignette(g, 0.55), zoom=1.03 + 0.03 * math.sin(lt * 1.3))


# ======================================================================= raio-X do dínamo
def xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, NAVY_L), (1, NAVY)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (60, 90, 150, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (60, 90, 150, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("xray", mk).copy()


def coil(ss, cx, cy, back_side, n=9, rx=230, ry=70, gap=56):
    """espiras de cobre em volta do eixo vertical (back_side: desenha a metade de trás)"""
    for k in range(n):
        y = cy - (n - 1) * gap / 2 + k * gap
        pts = A.ell_pts(cx, y, rx, ry, 0, 30, math.pi if back_side else 0, 2 * math.pi if back_side else math.pi)
        ss.line(pts, COPPER if not back_side else (150, 84, 44), 16)
        if not back_side: ss.line(pts[5:12], COPPER_L, 5)


def magnet(ss, cx, cy, ang, s=1.0):
    c, sn = math.cos(ang), math.sin(ang)
    hw = 170 * s * abs(c) + 30 * s; hh = 60 * s
    # ímã visto de lado girando: N e S se alternam na largura aparente
    left = NRED if c > 0 else SBLUE; right = SBLUE if c > 0 else NRED
    ss.rrect(cx - hw, cy - hh, cx, cy + hh, 10, fill=left, ink=INK, w=5)
    ss.rrect(cx, cy - hh, cx + hw, cy + hh, 10, fill=right, ink=INK, w=5)
    if hw > 90 * s:
        ss.text((cx - hw / 2, cy), "N" if c > 0 else "S", int(60 * s), "anton", fill=(255, 255, 255))
        ss.text((cx + hw / 2, cy), "S" if c > 0 else "N", int(60 * s), "anton", fill=(255, 255, 255))


def magnet_sc(ctx, lt):
    img = xray_bg()
    ti = ctx.wt("ímã")
    ss = SS(W, H, s=2)
    cx, cy = 540, 820
    coil(ss, cx, cy, True)
    ang = lt * 5.0
    magnet(ss, cx, cy, ang)
    coil(ss, cx, cy, False)
    ss.line([(cx, cy - 330), (cx, cy - 80)], (200, 205, 215), 14)  # eixo
    ss.circle(cx, cy - 360, 46, fill=(60, 60, 70), ink=INK, w=5)
    ss.text((cx, 1520), "ÍMÃ", 90, "anton", fill=NRED, stroke=7)
    ss.text((cx, 1640), "+ fio de COBRE", 70, "anton", fill=COPPER_L, stroke=6)
    u = ease(clamp01((lt - ti + 0.4) / 0.5))
    if u > 0: ss.circle(cx, cy, 250 + 20 * (1 - u), ink=(*YEL, int(255 * u)), w=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.05 + 0.03 * lt / max(1, ctx.dur), rot=0.6 * math.sin(lt))


# ======================================================================= cena 5: o campo muda
def change(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    cx, cy = 540, 760
    ang = lt * 4.0
    # linhas de campo (verde-água claro) girando com o ímã
    for k in range(-3, 4):
        if k == 0: continue
        pts = []
        for i in range(41):
            th = lerp(-math.pi * 0.9, math.pi * 0.9, i / 40)
            r = 80 + abs(k) * 70
            px = r * 1.6 * math.sin(th) * (1 if k > 0 else -1)
            py = r * 0.8 * (1 - math.cos(th)) * 0.6 * (1 if k > 0 else -1)
            c, s = math.cos(ang), math.sin(ang)
            pts.append((cx + px * c, cy + py + px * s * 0.25))
        ss.line(pts, (170, 230, 255, 170), 4)
    coil(ss, cx, cy, True, n=7)
    magnet(ss, cx, cy, ang, 0.9)
    coil(ss, cx, cy, False, n=7)
    # gráfico: o campo no fio sobe e desce
    gx0, gy = 120, 1560
    ss.line([(gx0, gy), (960, gy)], (255, 255, 255, 140), 4)
    pts = [(gx0 + i * 4, gy - 170 * math.cos(ang - (210 - i) * 0.04)) for i in range(211)]
    ss.line(pts, (*YEL, 255), 9)
    ss.text((540, 1810), "o campo MUDA", 76, "anton", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.03 * math.sin(lt))


# ======================================================================= cena 6: corrente até o LED
def current(ctx, lt):
    img = xray_bg()
    tc = ctx.wt("corrente")
    ss = SS(W, H, s=2)
    cx, cy = 300, 760
    ang = lt * 5
    coil(ss, cx, cy, True, n=6, rx=170, ry=52, gap=50)
    magnet(ss, cx, cy, ang, 0.7)
    coil(ss, cx, cy, False, n=6, rx=170, ry=52, gap=50)
    # fio até o LED
    path = [(cx + 170, cy - 120), (820, cy - 120), (820, 560), (820, 560)]
    path2 = [(cx + 170, cy + 120), (900, cy + 120), (900, 560)]
    ss.line(path[:3], COPPER, 14); ss.line(path2, COPPER, 14)
    # elétrons amarelos correndo
    seg = [(cx + 170, cy - 120), (820, cy - 120), (820, 600)]
    L1 = 820 - (cx + 170); L2 = (cy - 120) - 600
    for k in range(14):
        f = ((k / 14) + lt * 0.9) % 1
        d = f * (L1 + L2)
        if d < L1: px, py = cx + 170 + d, cy - 120
        else: px, py = 820, cy - 120 - (d - L1)
        ss.circle(px, py, 13, fill=YEL, ink=INK, w=2)
    u = ease(clamp01((lt - tc + 0.8) / 0.6))
    led(ss, 860, 500, 0.3 + 0.7 * u * (0.7 + 0.3 * math.sin(lt * 14) ** 2), r=54)
    ss.text((540, 1560), "ELÉTRONS", 96, "anton", fill=YEL, stroke=8)
    ss.text((540, 1690), "em movimento = corrente", 52, "mont-Black", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 7: Faraday, 1831
def faraday(ctx, lt):
    img = A.vgrad(W, H, [(0, (232, 214, 176)), (1, (190, 164, 120))])  # papel antigo (sépia)
    tn = ctx.wt("nada")
    ss = SS(W, H, s=2)
    ss.text((540, 560), "1831", 230, "anton", fill=(90, 60, 30), stroke=0)
    ss.text((540, 720), "Michael Faraday", 60, "mont-Black", fill=(90, 60, 30))
    cx, cy = 360, 1520
    coil(ss, cx, cy, True, n=5, rx=150, ry=46, gap=48)
    magnet(ss, cx, cy, 0.0, 0.62)  # parado
    coil(ss, cx, cy, False, n=5, rx=150, ry=46, gap=48)
    ss.line([(cx + 150, cy - 90), (800, cy - 90), (800, 1460)], COPPER, 12)
    led(ss, 800, 1400, 0.0, r=50)
    u = ease(clamp01((lt - tn + 0.5) / 0.4))
    if u > 0:
        ss.text((800, 1640), "0", int(140 * u) + 1, "anton", fill=(220, 50, 50), stroke=8)
        ss.line([(cx - 190, cy - 140), (cx + 190, cy + 140)], (220, 50, 50, int(255 * u)), 18)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 8: corre = acende
def light(ctx, lt):
    tc = ctx.wt("corro")
    # para no meio e volta a correr na palavra "corro"
    run = 1.0 if lt < 0.5 else (0.0 if lt < tc - 0.2 else 1.0)
    img = hook_frame(lt + 1.0, run=max(0.0, run), on=1.0)
    if run < 0.5:
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    ss = SS(W, H, s=2)
    ss.text((540, 1810), "CORRE = ACENDE" if run > 0.5 else "PAROU = APAGA", 78, "anton",
            fill=YEL if run > 0.5 else (255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04, cx=700, cy=900)


# ======================================================================= cena 9: loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.6)))
    img = hook_frame(tr)
    return A.cam(img, zoom=lerp(1.3, 1.06 + 0.012 * math.sin(tr * 0.9), u), dx=6 * math.sin(tr * 0.6) * u,
                 cx=540, cy=1350)


# ======================================================================= capa
def cover_bg(cv):
    img = room_bg()
    ss = SS(W, H, s=2)
    wheel(ss, 0, 0.3)
    dynamo(ss, 0.3)
    wire(ss, WIRE_PTS)
    led(ss, 920, 470, 1.0)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.4
    w, h = int(s * 2.8), int(s * 2.0)
    ss = SS(w, h, s=2)
    hamster(ss, w * 0.45, h * 0.52, s, t=0.05, eye=1.35)
    return ss.get()
