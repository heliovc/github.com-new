"""Dia 15B — "E se você fosse uma coruja na torre do relógio?" (formato CURTO; paleta: madrugada azul-aço, tijolo
bordô, mostrador creme-âmbar aceso por trás, engrenagens de latão, suindara (coruja-das-torres) branca e caramelo;
Visão do Bicho = o som no breu, em anéis ciano; mecanismo em raio-X sobre fundo vinho-escuro com latão).

Cenas: hook (a coruja no parapeito por dentro da torre, o mostrador gigante aceso atrás e o pêndulo balançando), dark
(Visão do Bicho: breu total, o rato faz barulho e anéis ciano chegam nas orelhas), ears (o rosto em disco com as duas
orelhas em alturas diferentes), strike (a mira cruza os 2 sons e trava no ponto), inside (raio-X: o relógio por dentro),
weight (o peso desce e puxa o tambor e as engrenagens), runaway (sem nada segurando: tudo dispara e o peso despenca),
pendulum (a âncora e a roda de escape: a cada ida solta 1 dente), tictac (close no escape: TIC / TAC), meter (pêndulo
com régua de 1 m e cronômetro de 1 s), amplitude (balanço grande × pequeno, os dois com 1 s), loop (contador de tics,
volta ao quadro inicial).
Fatos: pêndulo de segundos ≈ 0,994 m (período quase igual para balanços pequenos; o escape só conta e repõe o
empurrão); Payne (1971), J. Exp. Biol. 54: 535 — suindaras acham a presa no escuro total só pelo som (erro < 1°),
orelhas assimétricas. Nada que ponha animal em perigo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (26, 40, 66); SKY1 = (58, 84, 120)
BRICK = (122, 42, 50); BRICK_D = (86, 26, 34); MORTAR = (150, 80, 84)
DIAL = (255, 226, 160); DIAL_D = (226, 180, 100)
BRASS = (222, 172, 70); BRASS_D = (160, 116, 36); BRASS_L = (255, 222, 140)
WINE = (44, 14, 24); WINE_L = (80, 30, 44)
OWL = (214, 162, 92); OWL_D = (150, 104, 56); OWL_G = (170, 160, 150); FACE = (250, 246, 236)
CYAN = (90, 230, 255)
RED = (230, 60, 60)
YEL = (255, 222, 40)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def swing(t, amp=0.32):
    """pêndulo de segundos: 1 ida por segundo (período 2 s)"""
    return amp * math.sin(math.pi * t)


# ======================================================================= a suindara (de frente)
def owl(ss, x, y, s, t=0.0, eye=1.0, tilt=0.0, wings=0.0):
    P = lambda pts: A.xf(pts, x, y, s, tilt)
    # asas
    for side in (-1, 1):
        wing = [(side * 0.55, -0.35), (side * (0.95 + 0.5 * wings), -0.1 - 0.4 * wings), (side * (0.9 + 0.3 * wings), 0.6),
                (side * 0.45, 0.95)]
        ss.poly(P(A.spline(wing, 6)), fill=OWL, ink=INK, w=max(2, s * 0.02))
        for k in range(3):
            ss.line(P([(side * 0.6, 0.1 + k * 0.22), (side * 0.85, 0.2 + k * 0.22)]), OWL_D, max(2, s * 0.02))
    # corpo
    ss.poly(P(A.ell_pts(0, 0.35, 0.62, 0.78, 0, 40)), fill=OWL, ink=INK, w=max(2, s * 0.022))
    ss.poly(P(A.ell_pts(0, 0.5, 0.45, 0.6, 0, 36)), fill=FACE)
    for k in range(10):   # pintinhas no peito
        ss.circle(*P([(0.3 * math.cos(k * 2.1), 0.35 + 0.5 * ((k * 0.37) % 1))])[0], s * 0.02, fill=OWL_D)
    # pés
    for side in (-1, 1):
        for k in (-1, 0, 1):
            ss.line(P([(side * 0.2, 1.05), (side * 0.2 + k * 0.08, 1.18)]), (120, 110, 100), max(2, s * 0.03))
    # cabeça
    ss.poly(P(A.ell_pts(0, -0.55, 0.62, 0.55, 0, 40)), fill=OWL, ink=INK, w=max(2, s * 0.022))
    # disco facial em coração
    heart = []
    for i in range(40):
        th = 2 * math.pi * i / 40
        px = 16 * math.sin(th) ** 3; py = -(13 * math.cos(th) - 5 * math.cos(2 * th) - 2 * math.cos(3 * th) - math.cos(4 * th))
        heart.append((px / 16 * 0.55, -py / 16 * 0.5 - 0.55))
    ss.poly(P(heart), fill=FACE, ink=OWL_D, w=max(2, s * 0.03))
    # olhos escuros e grandes
    blink = 0.15 if 1.8 < (t % 3.7) < 1.92 else 1.0
    for side in (-1, 1):
        ex, ey = P([(side * 0.22, -0.55)])[0]
        ss.ellipse(ex, ey, s * 0.11 * eye, s * 0.12 * eye * blink, fill=(16, 10, 14))
        if blink > 0.5: ss.circle(ex + s * 0.03, ey - s * 0.04, s * 0.035 * eye, fill=(255, 255, 255))
    # bico
    ss.poly(P([(-0.05, -0.45), (0.05, -0.45), (0, -0.3)]), fill=(240, 200, 190), ink=INK, w=2)


# ======================================================================= torre por dentro
def tower_bg():
    def mk():
        img = A.vgrad(W, H, [(0, BRICK), (1, BRICK_D)])
        ss = SS(W, H, s=1)
        for row in range(0, H // 60 + 1):
            y = row * 60
            ss.line([(0, y), (W, y)], (*MORTAR, 255), 4)
            off = 0 if row % 2 == 0 else 90
            for x in range(-off, W, 180):
                ss.line([(x, y), (x, y + 60)], (*MORTAR, 255), 4)
        img.alpha_composite(ss.get())
        return img
    return cached("tower", mk).copy()


DCX, DCY, DR = 540, 760, 430   # mostrador (visto por trás, aceso)


def dial_back(ss, t):
    for k in range(4):
        ss.circle(DCX, DCY, DR * (1.05 + 0.08 * k), fill=(*DIAL, 40 // (k + 1)))
    ss.circle(DCX, DCY, DR, fill=DIAL, ink=BRASS_D, w=22)
    for k in range(12):   # algarismos vistos por trás (só marcas)
        a = k * math.pi / 6
        ss.line([(DCX + DR * 0.82 * math.cos(a), DCY + DR * 0.82 * math.sin(a)),
                 (DCX + DR * 0.94 * math.cos(a), DCY + DR * 0.94 * math.sin(a))], (*DIAL_D, 255), 16)
    # ponteiros (sombras por trás) — o dos minutos anda 1 passo por segundo
    am = -math.pi / 2 - (math.floor(t) * 0.004 + 1.2)
    ah = -math.pi / 2 - 2.2
    ss.line([(DCX, DCY), (DCX + DR * 0.78 * math.cos(am), DCY + DR * 0.78 * math.sin(am))], (60, 40, 30, 200), 22)
    ss.line([(DCX, DCY), (DCX + DR * 0.5 * math.cos(ah), DCY + DR * 0.5 * math.sin(ah))], (60, 40, 30, 200), 30)
    ss.circle(DCX, DCY, 40, fill=BRASS, ink=INK, w=5)


def pendulum(ss, px, py, L, ang, bob=60, col=BRASS):
    bx, by = px + L * math.sin(ang), py + L * math.cos(ang)
    ss.line([(px, py), (bx, by)], BRASS_D, 14)
    ss.circle(bx, by, bob, fill=col, ink=INK, w=5)
    ss.circle(bx - bob * 0.3, by - bob * 0.3, bob * 0.3, fill=BRASS_L)
    ss.circle(px, py, 16, fill=BRASS_D, ink=INK, w=4)
    return bx, by


def hook_frame(t):
    img = tower_bg()
    ss = SS(W, H, s=2)
    dial_back(ss, t)
    pendulum(ss, 540, DCY + 60, 760, swing(t), bob=70)
    # parapeito de pedra
    ss.rect(0, 1560, W, 1640, (110, 100, 104))
    ss.rect(0, 1640, W, H, (70, 60, 66))
    owl(ss, 830, 1310 + 4 * math.sin(t * 1.3), 230, t=t, eye=1.0, tilt=3 * math.sin(t * 0.7))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.38)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.012 * math.sin(lt * 0.9), cy=1100)


# ======================================================================= cena 2: Visão do Bicho (o som no breu)
def dark(ctx, lt):
    img = Image.new("RGBA", (W, H), (6, 6, 12, 255))
    to = ctx.wt("ouvido")
    ss = SS(W, H, s=2)
    mx, my = 300, 1500
    for k in range(6):   # anéis do som saindo do rato
        f = (lt * 0.8 + k / 6) % 1
        ss.circle(mx, my, 40 + 900 * f, ink=(*CYAN, int(220 * (1 - f))), w=8)
    ss.ellipse(mx, my, 50, 26, fill=(70, 80, 90, 255))   # silhueta do rato, quase invisível
    u = ease(clamp01((lt - to + 0.6) / 0.6))
    # orelhas da coruja (só contorno do disco facial, no alto)
    ss.ellipse(720, 560, 240 + 10 * u, 220, ink=(*CYAN, int(120 + 100 * u)), w=6)
    for side in (-1, 1):
        ss.circle(720 + side * 200, 560 + side * 30, 30 + 10 * u * math.sin(lt * 8), fill=(*CYAN, 230))
    ss.text((540, 1820), "BREU TOTAL", 90, "anton", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: orelhas tortas
def ears(ctx, lt):
    img = A.vgrad(W, H, [(0, (30, 26, 40)), (1, (10, 8, 16))])
    ss = SS(W, H, s=2)
    owl(ss, 540, 1020, 560, t=lt + 1, eye=1.0)
    # as duas aberturas das orelhas: direita mais alta
    for side, dy in ((-1, 60), (1, -60)):
        ex, ey = 540 + side * 330, 720 + dy
        ss.ellipse(ex, ey, 46, 70, fill=(40, 20, 20, 230), ink=CYAN, w=8)
        A.arrow(ss, ex + side * 190, ey, ex + side * 70, ey, CYAN, w=24)
    ss.line([(150, 660), (930, 660)], (255, 255, 255, 120), 4)
    ss.line([(150, 780), (930, 780)], (255, 255, 255, 120), 4)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * ease(clamp01(lt / max(1, ctx.dur))), cy=820)


# ======================================================================= cena 4: a mira
def strike(ctx, lt):
    img = Image.new("RGBA", (W, H), (6, 6, 12, 255))
    tb = ctx.wt("breu")
    ss = SS(W, H, s=2)
    tx, ty = 560, 1500
    u = ease(clamp01(lt / max(0.8, tb)))
    # dois feixes de som (um de cada orelha) se cruzando no alvo
    for side, (ox, oy) in ((-1, (200, 300)), (1, (900, 220))):
        ss.line([(ox, oy), (lerp(ox, tx, u), lerp(oy, ty, u))], (*CYAN, 200), 10)
    r = lerp(300, 90, u)
    ss.circle(tx, ty, r, ink=(*YEL, 255), w=8)
    ss.line([(tx - r - 40, ty), (tx + r + 40, ty)], YEL, 6); ss.line([(tx, ty - r - 40), (tx, ty + r + 40)], YEL, 6)
    for k in range(3):
        f = (lt * 1.2 + k / 3) % 1
        ss.circle(tx, ty, 20 + 120 * f, ink=(*CYAN, int(200 * (1 - f))), w=5)
    if lt > tb:
        ss.text((540, 1800), "ERRO MENOR QUE 1°", 72, "anton", fill=YEL, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.05 * u)


# ======================================================================= mecanismo (raio-X vinho + latão)
def gear(ss, x, y, r, n, ang, col=BRASS, ink=INK, hub=True):
    pts = []
    for i in range(n * 4):
        a = ang + i * 2 * math.pi / (n * 4)
        rr = r if (i % 4) in (1, 2) else r * 0.86
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    ss.poly(pts, fill=col, ink=ink, w=4)
    ss.circle(x, y, r * 0.62, fill=A.mixc(col, (0, 0, 0), 0.25))
    for k in range(4):
        a = ang + k * math.pi / 2
        ss.line([(x, y), (x + r * 0.62 * math.cos(a), y + r * 0.62 * math.sin(a))], col, max(6, r * 0.12))
    if hub: ss.circle(x, y, r * 0.14, fill=BRASS_D, ink=INK, w=3)


def mech_bg():
    def mk():
        img = A.vgrad(W, H, [(0, WINE_L), (1, WINE)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (100, 46, 60, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (100, 46, 60, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("mech", mk).copy()


def escape_wheel(ss, x, y, r, ang, n=30):
    pts = []
    for i in range(n):
        a = ang + i * 2 * math.pi / n
        a2 = a + 2 * math.pi / n * 0.75
        pts += [(x + r * 0.84 * math.cos(a), y + r * 0.84 * math.sin(a)), (x + r * math.cos(a2), y + r * math.sin(a2)),
                (x + r * 0.84 * math.cos(a2 + 0.02), y + r * 0.84 * math.sin(a2 + 0.02))]
    ss.poly(pts, fill=BRASS_L, ink=INK, w=3)
    ss.circle(x, y, r * 0.6, fill=BRASS_D)
    ss.circle(x, y, r * 0.15, fill=BRASS, ink=INK, w=3)


def anchor(ss, x, y, r, ang):
    """âncora: braço em arco com 2 garras, gira junto com o pêndulo"""
    pts_l = A.xf([(0, 0), (-0.8, 0.55), (-0.72, 0.85)], x, y, r, math.degrees(ang))
    pts_r = A.xf([(0, 0), (0.8, 0.55), (0.72, 0.85)], x, y, r, math.degrees(ang))
    ss.line(pts_l, (200, 205, 215), max(10, r * 0.12)); ss.line(pts_r, (200, 205, 215), max(10, r * 0.12))
    ss.circle(x, y, r * 0.14, fill=(200, 205, 215), ink=INK, w=3)


def mechanism(ss, t, run=1.0, cx=540, cy=820, s=1.0, runaway=False):
    """trem de engrenagens + roda de escape + âncora + pêndulo. Retorna a altura do peso."""
    if runaway:
        step = t * 6.0
    else:   # a roda de escape anda 1 dente por ida do pêndulo, com um tranco rápido
        k = math.floor(t); f = t - k
        step = k + ease(clamp01(f / 0.12))
    ew = step * 2 * math.pi / 30
    # engrenagens grandes
    gear(ss, cx - 220 * s, cy + 160 * s, 190 * s, 24, -ew / 4)
    gear(ss, cx + 90 * s, cy + 20 * s, 120 * s, 16, ew / 2.5 + 0.1)
    escape_wheel(ss, cx + 90 * s, cy - 250 * s, 120 * s, ew)
    pa = swing(t) * (0 if runaway else 1)
    anchor(ss, cx + 90 * s, cy - 400 * s, 130 * s, pa)
    return step


def inside(ctx, lt):
    img = mech_bg()
    ss = SS(W, H, s=2)
    mechanism(ss, lt, cx=500, cy=1000, s=1.5)
    pendulum(ss, 635, 400, 1150, swing(lt), bob=70)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=lerp(1.3, 1.02, ease(clamp01(lt / 1.4))), cy=900)


def drum_weight(ss, x, y, rope_len, ang):
    ss.circle(x, y, 90, fill=BRASS_D, ink=INK, w=5)
    for k in range(6):
        a = ang + k * math.pi / 3
        ss.line([(x, y), (x + 80 * math.cos(a), y + 80 * math.sin(a))], BRASS, 8)
    ss.line([(x + 90, y), (x + 90, y + rope_len)], (220, 210, 190), 8)
    ss.rrect(x + 30, y + rope_len, x + 150, y + rope_len + 220, 16, fill=(110, 116, 128), ink=INK, w=5)
    ss.text((x + 90, y + rope_len + 110), "PESO", 40, "anton", fill=(255, 255, 255), stroke=4)


def weight(ctx, lt):
    img = mech_bg()
    ss = SS(W, H, s=2)
    step = mechanism(ss, lt, cx=720, cy=960, s=1.2)
    drum_weight(ss, 100, 520, 420 + step * 18, step * 0.4)
    A.arrow(ss, 190, 1200 + step * 18, 190, 1340 + step * 18, (255, 255, 255), w=26)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.03 * lt / max(1, ctx.dur), cy=900)


def runaway(ctx, lt):
    img = mech_bg()
    td = ctx.wt("despencaria")
    ss = SS(W, H, s=2)
    mechanism(ss, lt * 2.2, cx=720, cy=960, s=1.2, runaway=True)
    fall = max(0.0, lt - td + 0.5) ** 2 * 1400
    drum_weight(ss, 100, 520, 420 + lt * 140 + fall, lt * 9)
    for k in range(6):   # linhas de velocidade
        y = 500 + k * 120
        ss.line([(80, y), (80, y + 200)], (255, 255, 255, 120), 5)
    img.alpha_composite(ss.get())
    if lt > td:
        ss = SS(W, H, s=2)
        ss.line([(200, 500), (880, 1400)], RED, 30); ss.line([(880, 500), (200, 1400)], RED, 30)
        img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04, dx=8 * math.sin(lt * 40) * clamp01(lt), cy=900)


# ======================================================================= o escape
def pendulum_sc(ctx, lt):
    img = mech_bg()
    td = ctx.wt("dente")
    ss = SS(W, H, s=2)
    mechanism(ss, lt, cx=450, cy=900, s=1.4)
    pendulum(ss, 576, 340, 1200, swing(lt), bob=70)
    u = ease(clamp01((lt - td + 0.4) / 0.4))
    if u > 0: ss.circle(576, 550, 230, ink=(*YEL, int(255 * u)), w=10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.25 * ease(clamp01(lt / max(1, ctx.dur))), cx=576, cy=600)


def tictac(ctx, lt):
    img = mech_bg()
    ss = SS(W, H, s=2)
    cx, cy = 540, 1000
    k = math.floor(lt); f = lt - k
    step = k + ease(clamp01(f / 0.12))
    escape_wheel(ss, cx, cy, 380, step * 2 * math.pi / 30)
    anchor(ss, cx, cy - 480, 420, swing(lt))
    word = "TIC" if k % 2 == 0 else "TAC"
    pop = 1 + 0.3 * (1 - clamp01(f / 0.2))
    ss.text((540, 1640), word, int(200 * pop), "anton", fill=YEL, stroke=10)
    ss.text((540, 1820), "1 dente por vez", 60, "mont-Black", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03, cy=900)


# ======================================================================= 1 metro = 1 segundo
def stopwatch(ss, x, y, r, t):
    ss.circle(x, y, r, fill=(250, 250, 250), ink=INK, w=8)
    ss.rect(x - 20, y - r - 40, x + 20, y - r, (200, 205, 215))
    for k in range(12):
        a = k * math.pi / 6
        ss.line([(x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a)), (x + r * 0.92 * math.cos(a), y + r * 0.92 * math.sin(a))], INK, 5)
    a = -math.pi / 2 + (t % 1) * 2 * math.pi
    ss.line([(x, y), (x + r * 0.78 * math.cos(a), y + r * 0.78 * math.sin(a))], RED, 8)
    ss.circle(x, y, 12, fill=INK)


def meter(ctx, lt):
    img = tower_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (20, 10, 20, 120)))
    ss = SS(W, H, s=2)
    px, py, L = 420, 300, 1000
    bx, by = pendulum(ss, px, py, L, swing(lt), bob=70)
    # régua de 1 m
    ss.rrect(90, py, 160, py + L, 10, fill=YEL, ink=INK, w=4)
    for k in range(11):
        yy = py + k * L / 10
        ss.line([(90, yy), (130 if k % 5 else 160, yy)], INK, 4)
    ss.text((125, py + L + 60), "1 m", 64, "anton", fill=YEL, stroke=6)
    stopwatch(ss, 830, 560, 170, lt)
    ss.text((830, 800), "1 s", 110, "anton", fill=(255, 255, 255), stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=900)


def amplitude(ctx, lt):
    img = tower_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (20, 10, 20, 120)))
    ss = SS(W, H, s=2)
    pendulum(ss, 300, 300, 800, swing(lt, 0.42), bob=60)
    pendulum(ss, 780, 300, 800, swing(lt, 0.1), bob=60, col=(200, 205, 215))
    ss.text((300, 1300), "MUITO", 70, "anton", fill=BRASS_L, stroke=6)
    ss.text((780, 1300), "POUCO", 70, "anton", fill=(220, 225, 235), stroke=6)
    stopwatch(ss, 300, 1560, 110, lt); stopwatch(ss, 780, 1560, 110, lt)
    ss.text((540, 1790), "QUASE O MESMO TEMPO", 70, "anton", fill=YEL, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03, cy=900)


# ======================================================================= loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.65)))
    img = hook_frame(tr)
    if u < 0.98:
        ss = SS(W, H, s=2)
        n = int(lerp(0, 86400, ease(clamp01(lt / max(0.5, ctx.dur * 0.5)))))
        ss.text((540, 560), f"{n:,}".replace(",", "."), 150, "anton", fill=YEL, stroke=9)
        ss.text((540, 690), "tics por dia", 64, "mont-Black", fill=(255, 255, 255), stroke=6)
        tx = ss.get(); tx.putalpha(tx.split()[3].point(lambda v: int(v * (1 - u))))
        img.alpha_composite(tx)
    return A.cam(img, zoom=lerp(1.3, 1.05 + 0.012 * math.sin(tr * 0.9), u), cy=1100)


# ======================================================================= capa
def cover_bg(cv):
    img = tower_bg()
    ss = SS(W, H, s=2)
    dial_back(ss, 0.0)
    pendulum(ss, 540, DCY + 60, 760, 0.25, bob=70)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.42
    w, h = int(s * 2.6), int(s * 3.0)
    ss = SS(w, h, s=2)
    owl(ss, w * 0.5, h * 0.48, s, t=1.0, eye=1.35)
    return ss.get()


escape = pendulum_sc
