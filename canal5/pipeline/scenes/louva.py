"""Dia 31A — "E se você fosse um louva-a-deus?" (formato CURTO; paleta: cinema vinho-escuro com tela azul-ciano
acesa; roseira ao meio-dia com céu azul-royal → turquesa, rosas coral, folhas verde-garrafa; louva-a-deus verde-maçã
com olhos verde-limão; Visão do Bicho em azul-noite com a imagem de cada olho em azul × verde (as cores das lentes do
estudo); laboratório lilás-gelo com régua creme).

Cenas: hook (de frente, no cinema: o louva-a-deus de óculos 3D, cabeça inclinando, tela piscando atrás), wait (na
roseira, balançando como graveto, a mosca rondando), eyes (esquema de cima: dois olhos, duas linhas de visão fechando
um triângulo na mosca), vision (Visão do Bicho: a mosca do olho esquerdo em azul e a do direito em verde se juntam
numa só, com a mira e a barra de distância), legs (close da pata dobrada, os espinhos brilhando), strike (o bote: a
pata dispara e agarra a mosca, cronômetro < 0,1 s), glasses (pinça pondo os óculos de lentes azul e verde, gota de
cera), cinema (na tela passa uma mosca em 3D, ela "sai" da tela e o louva-a-deus dá o bote no ar), loop (selo "ÚNICO
INSETO EM 3D" → volta ao início).
Fatos: Nityananda et al. 2016 (Scientific Reports, "cinema de inseto", óculos de cera de abelha, lentes azul e
verde); Rossel 1983 (estéreo no louva-a-deus); Rossoni & Niven 2020 (bote de ~60 a 290 ms).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (34, 70, 190); SKY1 = (70, 190, 210); LEAF = (24, 92, 56); LEAF_L = (50, 140, 80)
ROSE = (255, 112, 96); ROSE_D = (210, 70, 70); STEM = (60, 110, 50)
MANT = (150, 212, 72); MANT_D = (92, 150, 40); MANT_L = (206, 240, 130); EYE = (214, 240, 110); PUP = (40, 60, 20)
CIN0 = (40, 10, 28); CIN1 = (92, 22, 52); SEAT = (120, 28, 56); SCREEN = (80, 200, 255); SCREEN_D = (30, 90, 170)
NAVY = (10, 16, 40); BLUE = (70, 140, 255); GREEN = (70, 235, 120); GOLD = (255, 214, 50)
LAB0 = (226, 220, 245); LAB1 = (180, 172, 220); RULER = (250, 238, 200)
FLY = (60, 60, 70); FLY_W = (210, 230, 250)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= mosca
def fly(ss, x, y, s, t=0.0, col=None, a=255):
    c = col or FLY
    wing = 0.5 + 0.5 * math.sin(t * 90)
    wc = (*(col or FLY_W), int(150 * a / 255))
    ss.oval(x - s * 0.3, y - s * (0.55 + 0.25 * wing), s * 0.55, s * 0.22, -0.6, fill=wc)
    ss.oval(x + s * 0.3, y - s * (0.55 + 0.25 * wing), s * 0.55, s * 0.22, 0.6, fill=wc)
    ss.ellipse(x, y, s * 0.6, s * 0.36, fill=(*c, a))
    ss.circle(x + s * 0.62, y - s * 0.05, s * 0.28, fill=(*(col or (190, 50, 40)), a))


# ======================================================================= louva-a-deus de lado (cabeça para +x)
def mantis(ss, x, y, s, t=0.0, flip=1, rot=0.0, strike=0.0, head=0.0, sway=0.0, glasses=0.0, col=None):
    """origem = junção tórax/abdômen. strike 0..1: a pata da frente abre e estica para a frente."""
    def P(pts): return A.xf(pts, x, y, s, rot, flip)
    body, dark, light = (col or MANT), MANT_D if not col else A.mixc(col, (0, 0, 0), 0.35), MANT_L if not col else A.mixc(col, (255, 255, 255), 0.4)
    iw = max(2, s * 0.035)
    sw = sway
    # patas de andar (4)
    for bx, fx in ((0.15, 0.55), (-0.1, -0.5), (-0.35, 0.15), (-0.6, -0.95)):
        ss.line(P([(bx, 0.05), (bx + (fx - bx) * 0.5, -0.35), (fx, 0.95)]), INK, max(3, s * 0.08))
        ss.line(P([(bx, 0.05), (bx + (fx - bx) * 0.5, -0.35), (fx, 0.95)]), dark, max(2, s * 0.05))
    # abdômen + asas
    ab = [(0.1, -0.12), (-0.8, -0.32), (-2.2, -0.3), (-2.75, -0.05), (-2.2, 0.22), (-0.8, 0.26), (0.1, 0.14)]
    ss.poly(P(A.spline(ab, n=6)), fill=body, ink=INK, w=iw)
    wg = [(0.15, -0.16), (-1.0, -0.42), (-2.45, -0.3), (-2.6, -0.12), (-1.0, -0.06)]
    ss.poly(P(A.spline(wg, n=6)), fill=(*light, 200), ink=INK, w=iw * 0.7)
    ss.line(P([(0.05, -0.18), (-2.3, -0.24)]), dark, max(2, s * 0.025))
    # pró-tórax longo, inclinado para cima
    hx, hy = 1.05 + 0.05 * sw, -1.25
    ss.line(P([(0.05, -0.02), (0.6, -0.6), (hx - 0.05, hy + 0.12)]), INK, max(6, s * 0.24))
    ss.line(P([(0.05, -0.02), (0.6, -0.6), (hx - 0.05, hy + 0.12)]), body, max(4, s * 0.17))
    # cabeça triangular (gira levemente)
    a = head
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (hx + px * ca - py * sa, hy + px * sa + py * ca)
    tri = [R(-0.12, -0.22), R(0.3, -0.25), R(0.42, 0.05), R(0.18, 0.32), R(-0.08, 0.1)]
    ss.poly(P(A.spline(tri, n=5)), fill=body, ink=INK, w=iw)
    ex, ey = P([R(0.18, -0.16)])[0]
    er = s * 0.17
    ss.circle(ex, ey, er, fill=EYE, ink=INK, w=iw * 0.8)
    px_, py_ = P([R(0.24, -0.14)])[0]
    ss.circle(px_, py_, er * 0.32, fill=PUP)
    hl = P([R(0.13, -0.22)])[0]
    ss.circle(hl[0], hl[1], er * 0.22, fill=(255, 255, 255, 220))
    for k, d in enumerate((-0.05, 0.08)):
        wob = 0.05 * math.sin(t * 5 + k)
        ss.line(P(A.spline([R(0.05, -0.25), R(0.2, -0.75 + d + wob), R(0.55, -1.05 + d + wob)], n=6, closed=False)),
                INK, max(2, s * 0.03))
    if glasses > 0:
        gx, gy = P([R(0.3, -0.12)])[0]
        ss.circle(gx, gy, er * 1.15, fill=(*BLUE, int(170 * glasses)), ink=(*INK, int(255 * glasses)), w=iw)
    # pata raptorial: coxa desce do tórax, fêmur com espinhos, tíbia dobrada como canivete
    st = ease(clamp01(strike))
    cx0, cy0 = 0.78, -0.82
    knee = (lerp(1.0, 1.3, st), lerp(-0.25, -0.55, st))          # coxa → fêmur
    fa = math.radians(lerp(-62, -8, st))                           # ângulo do fêmur
    fl = 0.62
    fe = (knee[0] + fl * math.cos(fa), knee[1] + fl * math.sin(fa))
    ta = fa + math.radians(lerp(160, 55, st))                       # tíbia volta dobrada; esticada no bote
    tl = 0.5
    ti = (fe[0] + tl * math.cos(ta), fe[1] + tl * math.sin(ta))
    leg = [(cx0, cy0), knee, fe, ti]
    ss.line(P(leg), INK, max(5, s * 0.15))
    ss.line(P(leg), body, max(3, s * 0.1))
    for k in range(5):
        u = 0.2 + 0.15 * k
        bx_, by_ = knee[0] + (fe[0] - knee[0]) * u, knee[1] + (fe[1] - knee[1]) * u
        nx, ny = -math.sin(fa), math.cos(fa)
        sp = [(bx_, by_), (bx_ + nx * 0.12 - math.cos(fa) * 0.04, by_ + ny * 0.12 - math.sin(fa) * 0.04)]
        ss.line(P(sp), INK, max(2, s * 0.035))
    return P([ti])[0], P([R(0.18, -0.16)])[0]


# ======================================================================= louva-a-deus de frente (para hook/capa)
def mantis_front(ss, x, y, s, t=0.0, tilt=0.0, glasses=1.0, arms=0.0):
    """origem = centro da cabeça. tilt em graus. arms 0 = patas postas "rezando"; 1 = abertas."""
    def P(pts): return A.xf(pts, x, y, s, tilt, 1)
    iw = max(3, s * 0.03)
    # pró-tórax (pescoço comprido)
    ss.poly(P([(-0.14, 0.3), (0.14, 0.3), (0.2, 2.6), (-0.2, 2.6)]), fill=MANT, ink=INK, w=iw)
    # patas de rezar
    for sg in (-1, 1):
        sh = (sg * 0.16, 0.95)
        kn = (sg * lerp(0.55, 1.1, arms), lerp(1.75, 1.3, arms))
        tip = (sg * lerp(0.12, 1.25, arms), lerp(0.95, 0.4, arms))
        ss.line(P([sh, kn, tip]), INK, max(8, s * 0.2))
        ss.line(P([sh, kn, tip]), MANT, max(5, s * 0.14))
        for k in range(4):
            u = 0.25 + 0.18 * k
            bx, by = kn[0] + (tip[0] - kn[0]) * u, kn[1] + (tip[1] - kn[1]) * u
            ss.line(P([(bx, by), (bx - sg * 0.1, by + 0.08)]), INK, max(2, s * 0.03))
    # cabeça triangular
    head = [(-0.95, -0.35), (0.95, -0.35), (0.6, 0.1), (0.12, 0.62), (-0.12, 0.62), (-0.6, 0.1)]
    ss.poly(P(A.spline(head, n=5)), fill=MANT, ink=INK, w=iw)
    ss.poly(P([(-0.2, 0.25), (0.2, 0.25), (0.1, 0.55), (-0.1, 0.55)]), fill=MANT_D)
    # antenas
    for sg in (-1, 1):
        wob = 0.08 * math.sin(t * 4 + sg)
        ss.line(P(A.spline([(sg * 0.15, -0.4), (sg * 0.45, -1.2 + wob), (sg * 0.95, -1.8 + wob)], n=6, closed=False)),
                INK, max(2, s * 0.03))
    # olhos grandes nos cantos
    for sg in (-1, 1):
        ex, ey = P([(sg * 0.82, -0.32)])[0]
        er = s * 0.36
        ss.circle(ex, ey, er, fill=EYE, ink=INK, w=iw)
        px, py = P([(sg * 0.74 + 0.04 * math.sin(t * 1.3), -0.28)])[0]
        ss.circle(px, py, er * 0.28, fill=PUP)
        hx, hy = P([(sg * 0.9, -0.45)])[0]
        ss.circle(hx, hy, er * 0.2, fill=(255, 255, 255, 230))
    if glasses > 0:
        al = int(255 * glasses)
        for sg, c in ((-1, BLUE), (1, GREEN)):
            ex, ey = P([(sg * 0.82, -0.32)])[0]
            ss.circle(ex, ey, s * 0.44, fill=(*c, int(150 * glasses)), ink=(*INK, al), w=iw * 2.2)
            gx, gy = P([(sg * 0.95, -0.5)])[0]
            ss.circle(gx, gy, s * 0.09, fill=(255, 255, 255, int(170 * glasses)))
        ss.line(P([(-0.4, -0.38), (0, -0.48), (0.4, -0.38)]), (*INK, al), iw * 2.2)
        # gotinha de cera
        wx, wy = P([(0, -0.5)])[0]
        ss.circle(wx, wy, s * 0.09, fill=(250, 210, 90, al), ink=(*INK, al), w=iw * 0.6)


# ======================================================================= fundos
def cinema_bg(key="cine", flick=0.0):
    def mk():
        im = A.vgrad(W, H, [(0, CIN0), (0.5, CIN1), (1, CIN0)])
        ss = SS(W, H, s=1)
        # tela gigante ao fundo
        ss.rect(40, 150, W - 40, 900, fill=SCREEN_D)
        ss.rect(70, 180, W - 70, 870, fill=SCREEN)
        # fileiras de poltronas (silhuetas)
        for r, yy in enumerate((1300, 1500, 1720)):
            for k in range(-1, 7):
                xx = k * 180 + (r % 2) * 90
                ss.rrect(xx, yy, xx + 160, yy + 260, 50, fill=A.mixc(SEAT, CIN0, 0.25 * r))
        im.alpha_composite(ss.get())
        g = A.rgrad(900, [(0, (*SCREEN, 90)), (1, (*SCREEN, 0))], w=W, h=H, cx=540, cy=520)
        im.alpha_composite(g)
        return im
    im = cached(key, mk).copy()
    if flick:
        ov = Image.new("RGBA", (W, H), (255, 255, 255, int(30 * flick)))
        im.alpha_composite(ov)
    return im


def garden_bg(key="garden"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (1, (150, 220, 200))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(31)
        for k in range(26):
            cx, cy = rng.uniform(-50, W + 50), rng.uniform(900, H + 100)
            ss.oval(cx, cy, rng.uniform(80, 160), rng.uniform(40, 70), rng.uniform(-1, 1), fill=LEAF if k % 2 else LEAF_L)
        for k in range(7):
            cx, cy, r = rng.uniform(40, W - 40), rng.uniform(1000, 1800), rng.uniform(50, 90)
            ss.circle(cx, cy, r, fill=ROSE_D)
            ss.circle(cx - r * 0.2, cy - r * 0.2, r * 0.7, fill=ROSE)
            ss.circle(cx, cy, r * 0.3, fill=ROSE_D)
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(10))
    return cached(key, mk).copy()


def lab_bg(key="lab"):
    def mk():
        im = A.vgrad(W, H, [(0, LAB0), (1, LAB1)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 120): ss.line([(k, 0), (k, H)], (255, 255, 255, 80), 2)
        ss.rect(0, 1500, W, 1580, fill=RULER)
        for k in range(0, W, 30):
            ss.line([(k, 1500), (k, 1500 + (40 if k % 150 == 0 else 20))], INK, 3)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def navy_bg(key="navy"):
    def mk():
        im = A.vgrad(W, H, [(0, NAVY), (1, (20, 30, 70))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(5)
        for k in range(30):
            ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(20, 70), fill=(30, 40, 80))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


# ======================================================================= cena 1: gancho (cinema, de óculos)
def hook_frame(t):
    img = cinema_bg(flick=0.5 + 0.5 * math.sin(t * 7))
    ss = SS(W, H, s=2)
    # mosca 3D na tela (dupla azul/verde)
    fx = 540 + 220 * math.sin(t * 1.7)
    fly(ss, fx - 18, 300, 60, t, col=BLUE, a=200)
    fly(ss, fx + 18, 300, 60, t, col=GREEN, a=200)
    mantis_front(ss, 540, 820, 280, t=t, tilt=8 * math.sin(t * 1.7), glasses=1.0)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=4 * math.sin(lt * 1.6))


# ======================================================================= cena 2: esperando na roseira
def wait(ctx, lt):
    img = garden_bg()
    ss = SS(W, H, s=2)
    sw = math.sin(lt * 2.2)
    ss.line(A.spline([(-40, 1680), (400, 1640), (800, 1600), (W + 60, 1560)], n=8, closed=False), STEM, 46)
    ss.line([(160, 1660), (120, 1450)], STEM, 20)
    ss.oval(110, 1420, 90, 40, -0.6, fill=LEAF_L, ink=INK, w=4)
    mantis(ss, 600 + 14 * sw, 1520, 210, t=lt, rot=-4 + 3 * sw, sway=sw, head=0.15 * math.sin(lt * 1.3))
    tm = ctx.wt("mosca")
    u = ease(clamp01((lt - tm + 0.8) / 0.8))
    fx = lerp(W + 100, 860, u) + 50 * math.sin(lt * 5); fy = 760 + 70 * math.sin(lt * 3.3)
    fly(ss, fx, fy, 46, lt)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.03 + 0.03 * lt / max(1, ctx.dur), dx=8 * sw)


# ======================================================================= cena 3: dois olhos, dois ângulos
def eyes(ctx, lt):
    img = garden_bg().filter(ImageFilter.GaussianBlur(6))
    img.alpha_composite(Image.new("RGBA", (W, H), (*NAVY, 150)))
    ss = SS(W, H, s=2)
    td = ctx.wt("diferentes")
    u = ease(clamp01(lt / 0.8)); v = ease(clamp01((lt - td + 0.6) / 0.6))
    # cabeça vista de cima (embaixo), olhos nos cantos
    hx, hy = 540, 1500
    ss.poly(A.spline([(hx - 300, hy - 40), (hx + 300, hy - 40), (hx + 160, hy + 140), (hx - 160, hy + 140)], n=5),
            fill=MANT, ink=INK, w=6)
    L = (hx - 260, hy - 50); Rr = (hx + 260, hy - 50)
    ss.circle(*L, 90, fill=EYE, ink=INK, w=6); ss.circle(*Rr, 90, fill=EYE, ink=INK, w=6)
    fx, fy = 600 + 80 * math.sin(lt * 1.5), 620
    for (ex, ey), c in ((L, BLUE), (Rr, GREEN)):
        x1, y1 = lerp(ex, fx, u), lerp(ey, fy, u)
        ss.line([(ex, ey), (x1, y1)], c, 14)
    if v > 0:
        # arco do ângulo entre as linhas
        ss.poly([(fx, fy), (lerp(fx, L[0], 0.22), lerp(fy, L[1], 0.22)), (lerp(fx, Rr[0], 0.22), lerp(fy, Rr[1], 0.22))],
                fill=(*GOLD, int(170 * v)))
    fly(ss, fx, fy, 60, lt)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.05 * u)


# ======================================================================= cena 4: Visão do Bicho (estéreo)
def vision(ctx, lt):
    img = navy_bg()
    ss = SS(W, H, s=2)
    tc = ctx.wt("compara"); td = ctx.wt("distância")
    m = easeio(clamp01((lt - tc) / 1.4))
    d = ease(clamp01((lt - td + 0.5) / 0.6))
    fx, fy = 540 + 40 * math.sin(lt * 1.2), 800
    off = 210 * (1 - m)
    fly(ss, fx - off, fy, 110, lt, col=BLUE, a=210)
    fly(ss, fx + off, fy, 110, lt, col=GREEN, a=210)
    if m > 0.95:
        fly(ss, fx, fy, 110, lt)
    # mira
    al = int(255 * m)
    ss.circle(fx, fy, 200, ink=(*GOLD, al), w=8)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ss.line([(fx + dx * 150, fy + dy * 150), (fx + dx * 250, fy + dy * 250)], (*GOLD, al), 8)
    # barra de distância
    if d > 0:
        ss.rrect(140, 1350, 940, 1420, 30, fill=(30, 40, 80, 230), ink=(255, 255, 255, int(255 * d)), w=5)
        ss.rrect(150, 1360, 150 + 780 * 0.72 * d, 1410, 25, fill=GOLD)
        ss.text((540, 1500), "NO ALCANCE", 90, "anton", fill=(*GOLD, int(255 * d)), stroke=7)
    # bordas dos olhos do louva-a-deus (POV)
    ss.ellipse(-120, 1880, 360, 300, fill=(*MANT_D, 230), ink=INK, w=8)
    ss.ellipse(W + 120, 1880, 360, 300, fill=(*MANT_D, 230), ink=INK, w=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.55), zoom=1.02 + 0.05 * m)


# ======================================================================= cena 5: a pata canivete
def legs(ctx, lt):
    img = garden_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (*LEAF, 120)))
    ss = SS(W, H, s=2)
    te = ctx.wt("espinhos")
    g = ease(clamp01((lt - te + 0.3) / 0.5))
    mantis(ss, 160, 1250, 520, t=lt, strike=0.04 * math.sin(lt * 3) + 0.04, head=0.05 * math.sin(lt))
    if g > 0:
        rng = np.random.default_rng(4)
        for k in range(6):
            x, y = 640 + rng.uniform(-120, 160), 810 + rng.uniform(-160, 120)
            r = 30 + 20 * math.sin(lt * 9 + k)
            ss.line([(x - r, y), (x + r, y)], (255, 255, 255, int(220 * g)), 6)
            ss.line([(x, y - r), (x, y + r)], (255, 255, 255, int(220 * g)), 6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.05 * lt / max(1, ctx.dur), cx=600, cy=850)


# ======================================================================= cena 6: o bote
def strike(ctx, lt):
    img = garden_bg()
    ss = SS(W, H, s=2)
    tb = ctx.wt("Disparo"); ts = ctx.wt("segundo")
    k = clamp01((lt - tb - 0.1) / 0.12)
    back = clamp01((lt - tb - 0.45) / 0.25)
    st = k * (1 - back)
    mx, my, s = 260, 1700, 300
    tip, _ = mantis(ss, mx, my, s, t=lt, strike=st)
    fx, fy = 780 + 30 * math.sin(lt * 5), 1260 + 20 * math.sin(lt * 4)
    if k > 0.5:
        fx, fy = tip
    if back < 1 or k < 1:
        fly(ss, fx, fy, 46, lt)
    else:
        fly(ss, tip[0], tip[1], 40, lt)
    if 0 < k and back < 0.8:
        A.speed_lines(ss, lt, 18, 700, 1280, 120, 520, (255, 255, 255, 180), w=5, seed=2, speed=3)
    # cronômetro
    u = ease(clamp01((lt - ts + 0.6) / 0.4))
    if u > 0:
        ss.rrect(260, 560, 820, 740, 40, fill=(20, 30, 60, 230), ink=(255, 255, 255), w=6)
        ss.text((540, 650), "< 0,1 s", 130, "anton", fill=GOLD, stroke=8)
    img.alpha_composite(ss.get())
    sh = 12 * math.sin(lt * 60) * (k * (1 - back))
    return A.cam(A.vignette(img, 0.35), zoom=1.04 + 0.08 * k * (1 - back), dx=sh)


# ======================================================================= cena 7: os óculos de cera
def glasses(ctx, lt):
    img = lab_bg()
    ss = SS(W, H, s=2)
    tc = ctx.wt("cera"); t0 = ctx.wt("2016")
    u = ease(clamp01((lt - 0.2) / 1.6))
    w = ease(clamp01((lt - tc + 0.3) / 0.5))
    mantis_front(ss, 540, 820, 300, t=lt, tilt=4 * math.sin(lt * 1.5), glasses=u)
    # pinça descendo
    py = lerp(-200, 540, u) if u < 1 else 540 - 400 * clamp01((lt - 2.0) / 0.8)
    ss.line([(520, py - 700), (520, py)], (170, 170, 185), 24)
    ss.line([(560, py - 700), (560, py)], (140, 140, 160), 24)
    if w > 0:
        ss.text((540, 1460), "CERA DE ABELHA", 96, "anton", fill=(250, 200, 70, int(255 * w)), stroke=8)
    a0 = ease(clamp01((lt - t0 + 0.3) / 0.4))
    ss.rrect(360, 1590, 720, 1750, 30, fill=(255, 255, 255, int(230 * a0)), ink=(*INK, int(255 * a0)), w=6)
    ss.text((540, 1672), "2016", 120, "anton", fill=(*INK, int(255 * a0)))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.02 + 0.06 * u)


# ======================================================================= cena 8: o bote na mosca que não existe
def cinema(ctx, lt):
    img = cinema_bg(flick=0.5 + 0.5 * math.sin(lt * 8))
    ss = SS(W, H, s=2)
    tb = ctx.wt("bote")
    u = clamp01(lt / max(0.1, tb - 0.2))
    # mosca "saindo" da tela: cresce e se aproxima
    fs = lerp(50, 130, ease(u)); fx = lerp(540, 800, u); fy = lerp(460, 1080, ease(u))
    sep = lerp(26, 6, u)
    fly(ss, fx - sep, fy, fs, lt, col=BLUE, a=200)
    fly(ss, fx + sep, fy, fs, lt, col=GREEN, a=200)
    k = clamp01((lt - tb + 0.05) / 0.12)
    mantis(ss, 330, 1760, 300, t=lt, strike=k * (1 - clamp01((lt - tb - 0.5) / 0.3)), glasses=1.0, head=-0.2)
    if k > 0:
        ss.text((880, 900), "?!", 150, "anton", fill=(*GOLD, int(255 * k)), stroke=10)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.05 * k, dx=8 * math.sin(lt * 55) * k * (1 - clamp01(lt - tb)))


# ======================================================================= cena 9: único inseto em 3D → início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.6) / (ctx.dur * 0.36)))
    base = hook_frame(tr)
    if k < 1:
        bg = navy_bg()
        ss = SS(W, H, s=2)
        t3 = ctx.wt("3D")
        u = ease(clamp01((lt - t3 + 0.6) / 0.5))
        # fila de insetos em cinza, só o louva-a-deus colorido
        for i, xx in enumerate((150, 380, 700, 930)):
            fly(ss, xx, 1720, 60, lt, col=(110, 110, 120), a=255)
        mantis(ss, 520, 1560, 210, t=lt, glasses=1.0)
        if u > 0:
            ss.rrect(150, 470, 930, 690, 50, fill=(*GOLD, int(255 * u)), ink=(*INK, int(255 * u)), w=8)
            ss.text((540, 580), "ÚNICO INSETO EM 3D", 92, "anton", fill=(*INK, int(255 * u)))
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.45), base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.0, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=4 * math.sin(tr * 1.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = cinema_bg(flick=0.6)
    ss = SS(W, H, s=2)
    fly(ss, 500, 430, 70, 0.3, col=BLUE, a=210)
    fly(ss, 540, 430, 70, 0.3, col=GREEN, a=210)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.3
    ss = SS(int(s * 3.2), int(s * 5.0), s=2)
    mantis_front(ss, s * 1.6, s * 2.0, s, t=0.0, glasses=1.0)
    return ss.get()
