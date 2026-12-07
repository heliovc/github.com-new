"""Dia 15A — "E se você fosse um polvo com 3 corações?" (formato CURTO; paleta: recife raso ao meio-dia, água
turquesa, areia marfim, pedras ardósia, polvo terracota com ventosas pêssego; raio-X do manto em azul-petróleo com o
sangue em azul-elétrico (cor real da hemocianina com oxigênio), brânquias e água em verde (verde = água); Visão do
Bicho = luz polarizada em falsa cor cinza com listras de polarização e o caranguejo brilhando).

Cenas: hook (o polvo andando nos braços pela areia, o manto em raio-X com os 3 corações batendo), den (a toca de pedra
no fundo do mar, o olho espiando), vision (Visão do Bicho: o mundo em cinza, listras de polarização, a casca do
caranguejo acende), shine (POV: braço do polvo na borda, o caranguejo brilhando), blood (gota azul "Cu" × gota
vermelha "Fe"), copper (oxigênio: o seu sangue leva mais bolinhas que o meu), gills (raio-X: 2 corações empurrando o
sangue pelas brânquias, a água verde passando), main (o coração do meio manda o sangue azul pelos 8 braços), stop (o
nado a jato, o eletro do coração vira linha reta), why (o manto espreme e aperta o coração), loop (volta a andar =
quadro inicial).
Fatos: Smithsonian / Live Science (K. Onthank) — 2 corações branquiais + 1 sistêmico; o sistêmico para no nado a
jato; hemocianina (cobre) leva menos oxigênio que a hemoglobina (ferro). Visão: polvos não distinguem cores (1 tipo de
fotorreceptor) e enxergam a polarização da luz. Nada que ponha animal em perigo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SEA0 = (70, 200, 210); SEA1 = (14, 96, 128)
SAND = (242, 230, 196); SAND_D = (206, 190, 150)
ROCK = (84, 96, 116); ROCK_D = (52, 60, 78); ROCK_L = (120, 134, 154)
OCT = (214, 96, 60); OCT_D = (160, 60, 36); OCT_L = (240, 140, 96); SUCK = (252, 206, 176)
XR = (18, 58, 78); XR_L = (40, 100, 120)
BLUE = (40, 150, 255); BLUE_L = (150, 220, 255); PALE = (200, 214, 222)
GILL = (90, 210, 130); WATER = (110, 240, 170)
HEART = (240, 110, 130); HEART_D = (180, 60, 84)
RED = (220, 40, 50)
CRAB = (230, 120, 40); CRAB_D = (170, 70, 20)
YEL = (255, 222, 40)
GY = 1500   # linha da areia
OX, OY, OS = 540, 800, 300   # polvo na cena de abertura (centro do manto, escala)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= peças
def taper(ss, pts, w0, w1, fill, ink=INK, iw=3):
    """braço afinando: polígono pelas normais de uma polilinha"""
    n = len(pts)
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(0, i - 1)]; x1, y1 = pts[min(n - 1, i + 1)]
        dx, dy = x1 - x0, y1 - y0; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = lerp(w0, w1, i / (n - 1)) / 2
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    ss.poly(L + R[::-1], fill=fill, ink=ink, w=iw)
    return L, R


def arm_pts(bx, by, ang, length, curl, t, ph, walk, n=16):
    pts = []
    x, y, a = bx, by, ang
    seg = length / n
    for i in range(n):
        pts.append((x, y))
        k = i / n
        a += curl * k * 0.22 + 0.16 * math.sin(t * 3.2 + ph + k * 4.0) * (0.6 + walk)
        x += seg * math.cos(a); y += seg * math.sin(a)
    pts.append((x, y))
    return pts


def octo(ss, x, y, s, t=0.0, walk=0.0, xray=0.0, beat=None, eye=1.0, ang=0.0, squeeze=0.0, arm_blue=0.0,
         stop=False):
    """origem = centro do manto; s = raio do manto. walk 0..1 = braços pisando o chão. xray 0..1 mostra os corações."""
    # braços (atrás do corpo): base na "saia" embaixo da cabeça
    base_y = y + s * 1.05
    arms = []
    for k in range(8):
        u = (k + 0.5) / 8
        a = math.radians(lerp(160, 20, u)) + math.radians(ang)
        bx = x + s * 0.7 * math.cos(math.radians(lerp(200, -20, u)))
        L = s * (2.3 + 0.25 * math.sin(k * 1.7))
        curl = (1 if u < 0.5 else -1) * (0.9 - walk * 0.6)
        ph = k * 0.9
        pts = arm_pts(bx, base_y, a, L, curl, t, ph, walk)
        if walk > 0:   # pisando: puxa a ponta para o chão
            lift = max(0.0, math.sin(t * 5 + k * math.pi / 2)) * 40 * walk
            gy = y + s * 3.0 - lift
            pts = [(px, min(py, gy) if i > 5 else py) for i, (px, py) in enumerate(pts)]
        arms.append(pts)
    for k in (0, 7, 1, 6, 2, 5, 3, 4):
        pts = arms[k]
        col = OCT_D if k in (0, 7, 3, 4) else OCT
        taper(ss, pts, s * 0.42, s * 0.05, col, iw=max(2, int(s * 0.012)))
        for i in range(2, len(pts) - 2, 2):
            r = s * 0.06 * (1 - i / len(pts)) + 2
            ss.circle(pts[i][0], pts[i][1] + r * 0.6, r, fill=SUCK)
        if arm_blue > 0:   # sangue azul descendo pelo braço
            m = int(len(pts) * min(1.0, arm_blue))
            if m > 1: ss.line(pts[:m], (*BLUE_L, 230), max(3, s * 0.05))
    # manto (cabeça-saco), espremido pelo nado
    sq = 1.0 - 0.18 * squeeze
    mantle = A.ell_pts(x, y - s * 0.15, s * 0.95 * sq, s * 1.25, 0, 50)
    ss.poly(mantle, fill=OCT, ink=INK, w=max(3, s * 0.02))
    ss.poly(A.ell_pts(x - s * 0.35 * sq, y - s * 0.65, s * 0.28, s * 0.4, -20, 24), fill=OCT_L)
    for k in range(9):   # pintas
        px = x + s * 0.6 * math.cos(k * 2.3) * sq; py = y - s * 0.2 + s * 0.8 * math.sin(k * 1.7)
        ss.circle(px, py, s * 0.05, fill=OCT_D)
    if xray > 0:
        a = int(255 * xray)
        ss.poly(A.ell_pts(x, y - s * 0.05, s * 0.78 * sq, s * 0.98, 0, 44), fill=(*XR, a), ink=(*XR_L, a), w=4)
        beat = t if beat is None else beat
        # brânquias (verde) nos dois lados
        for side in (-1, 1):
            gx = x + side * s * 0.48 * sq
            for j in range(6):
                yy = y - s * 0.35 + j * s * 0.13
                ss.line([(gx, yy), (gx + side * s * 0.2, yy + s * 0.04)], (*GILL, a), max(3, s * 0.035))
        # corações branquiais (2) e sistêmico (1)
        for side, ph in ((-1, 0.0), (1, 0.0)):
            p = 1 + 0.18 * max(0, math.sin(beat * 6 + ph)) ** 3
            hx = x + side * s * 0.4 * sq
            heart(ss, hx, y + s * 0.38, s * 0.15 * p, a)
        pm = 1 + 0.2 * (0 if stop else max(0, math.sin(beat * 6 + 1.5)) ** 3)
        heart(ss, x, y - s * 0.4, s * 0.24 * pm, a)
        if squeeze > 0:
            for side in (-1, 1):
                A.arrow(ss, x + side * s * 0.95, y - s * 0.25, x + side * s * 0.45, y - s * 0.25,
                        (255, 255, 255), w=max(10, s * 0.08))
        # vasos com sangue azul (pontinhos correndo)
        for side in (-1, 1):
            path = [(x + side * s * 0.4 * sq, y + s * 0.3), (x + side * s * 0.55 * sq, y - s * 0.1),
                    (x + side * s * 0.2, y - s * 0.45), (x, y - s * 0.4)]
            ss.line(path, (*BLUE, a), max(3, s * 0.03))
            if not stop:
                for k in range(3):
                    f = (beat * 0.8 + k / 3) % 1
                    i = min(2, int(f * 3)); fu = f * 3 - i
                    px = lerp(path[i][0], path[i + 1][0], fu); py = lerp(path[i][1], path[i + 1][1], fu)
                    ss.circle(px, py, s * 0.035, fill=(*BLUE_L, a))
    # olhos (grandes, na base do manto)
    for side in (-1, 1):
        ex, ey = x + side * s * 0.62 * sq, y + s * 0.82
        ss.ellipse(ex, ey, s * 0.24 * eye, s * 0.2 * eye, fill=(250, 236, 200), ink=INK, w=max(2, s * 0.015))
        ss.ellipse(ex + side * s * 0.02, ey + s * 0.02, s * 0.15 * eye, s * 0.06 * eye, fill=(20, 16, 24))
        ss.circle(ex - s * 0.06, ey - s * 0.07, s * 0.04 * eye, fill=(255, 255, 255))
    # sifão
    ss.poly(A.ell_pts(x + s * 0.2, y + s * 1.0, s * 0.12, s * 0.08, 20, 16), fill=OCT_D, ink=INK, w=2)


def heart(ss, x, y, r, a=255):
    pts = []
    for i in range(40):
        th = 2 * math.pi * i / 40
        px = 16 * math.sin(th) ** 3
        py = -(13 * math.cos(th) - 5 * math.cos(2 * th) - 2 * math.cos(3 * th) - math.cos(4 * th))
        pts.append((x + px * r / 16, y + py * r / 16))
    ss.poly(pts, fill=(*HEART, a), ink=(*HEART_D, a), w=max(2, r * 0.1))


def crab(ss, x, y, s, t=0.0, shine=0.0):
    for side in (-1, 1):
        for k in range(3):
            a = math.radians(20 + k * 22) if side > 0 else math.radians(160 - k * 22)
            p0 = (x + side * s * 0.6, y + s * 0.1)
            p1 = (p0[0] + s * 0.6 * math.cos(a), p0[1] - s * 0.15)
            p2 = (p1[0] + side * s * 0.15, p1[1] + s * 0.5 + 0.05 * s * math.sin(t * 8 + k))
            ss.line([p0, p1, p2], CRAB_D, max(3, s * 0.08))
        cx = x + side * s * 0.95
        ss.ellipse(cx, y - s * 0.45, s * 0.3, s * 0.2, fill=CRAB, ink=INK, w=3)
    ss.ellipse(x, y, s, s * 0.6, fill=CRAB, ink=INK, w=max(3, s * 0.04))
    ss.ellipse(x - s * 0.3, y - s * 0.2, s * 0.35, s * 0.15, fill=(255, 180, 120))
    for side in (-1, 1):
        ss.line([(x + side * s * 0.25, y - s * 0.5), (x + side * s * 0.3, y - s * 0.8)], INK, 4)
        ss.circle(x + side * s * 0.3, y - s * 0.85, s * 0.08, fill=(20, 16, 24))
    if shine > 0:
        for k in range(4):
            ss.ellipse(x, y, s * (1.2 + 0.4 * k), s * (0.8 + 0.3 * k), fill=(255, 255, 255, int(70 * shine / (k + 1))))
        ss.ellipse(x - s * 0.2, y - s * 0.15, s * 0.6, s * 0.25, fill=(255, 255, 255, int(255 * shine)))


def reef_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SEA0), (GY / H - 0.02, SEA1), (GY / H, SAND_D), (1, SAND)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(15)
        for k in range(9):   # raios de sol na água
            x = rng.uniform(-100, W)
            ss.poly([(x, 0), (x + 80, 0), (x + 300, GY), (x + 200, GY)], fill=(255, 255, 255, 26))
        for k in range(5):   # pedras ao fundo
            x = rng.uniform(0, W); r = rng.uniform(120, 260)
            ss.ellipse(x, GY, r, r * 0.6, fill=(*ROCK_D, 255))
        for k in range(300):
            x, y = rng.uniform(0, W), rng.uniform(GY, H)
            ss.circle(x, y, rng.uniform(2, 6), fill=(*SAND_D, 255))
        for k in range(40):   # bolhas paradas (fundo)
            ss.circle(rng.uniform(0, W), rng.uniform(0, GY - 100), rng.uniform(3, 9), ink=(220, 255, 255, 120), w=2)
        img.alpha_composite(ss.get())
        return img
    return cached("reef", mk).copy()


def bubbles(ss, t, n=14, seed=1, x0=0, x1=W, y1=GY):
    rng = np.random.default_rng(seed)
    for k in range(n):
        bx = rng.uniform(x0, x1); sp = rng.uniform(80, 200); ph = rng.uniform(0, 10)
        by = y1 - ((t * sp + ph * 100) % y1)
        ss.circle(bx + 10 * math.sin(t * 2 + k), by, rng.uniform(5, 12), ink=(230, 255, 255, 170), w=3)


# ======================================================================= cena 1: andando com os 3 corações
def hook_frame(t):
    img = reef_bg()
    ss = SS(W, H, s=2)
    bubbles(ss, t)
    dx = 30 * math.sin(t * 0.8)
    octo(ss, OX + dx, OY + 8 * math.sin(t * 5), OS, t=t, walk=1.0, xray=1.0, eye=1.1)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.35)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.08 + 0.015 * math.sin(lt * 0.9), cy=900)


# ======================================================================= cena 2: a toca de pedra
def den(ctx, lt):
    img = reef_bg()
    ss = SS(W, H, s=2)
    bubbles(ss, lt, seed=4)
    # peixinhos passando
    for k in range(4):
        fx = (lt * 160 + k * 300) % (W + 300) - 150; fy = 520 + k * 90
        ss.ellipse(fx, fy, 40, 18, fill=(255, 214, 60), ink=INK, w=3)
        ss.poly([(fx - 40, fy), (fx - 70, fy - 18), (fx - 70, fy + 18)], fill=(255, 214, 60), ink=INK, w=3)
    # pedra grande com a toca
    ss.poly(A.spline([(60, GY + 60), (120, 980), (380, 760), (720, 740), (980, 900), (1040, GY + 60)], 8, False)
            + [(1040, GY + 120), (60, GY + 120)], fill=ROCK, ink=INK, w=6)
    ss.poly(A.spline([(200, 900), (420, 800), (700, 820)], 6, False) + [(700, 860), (200, 950)], fill=ROCK_L)
    ss.ellipse(560, 960, 300, 200, fill=(16, 22, 34), ink=INK, w=6)
    # o polvo espiando de dentro
    u = ease(clamp01(lt / 1.2))
    ss2 = SS(W, H, s=2)
    octo(ss2, 560, 800 + 140 * (1 - u), 190, t=lt, walk=0.0, eye=1.2)
    sp = ss2.get()
    mask = Image.new("L", (W, H), 0)
    mm = SS(W, H, s=1)
    mm.ellipse(560, 960, 296, 196, fill=(255, 255, 255, 255))
    mask = mm.get().split()[3]
    img.alpha_composite(ss.get())
    img.paste(sp, (0, 0), Image.composite(sp.split()[3], Image.new("L", (W, H), 0), mask))
    return A.cam(A.vignette(img, 0.4), zoom=1.15 - 0.08 * ease(clamp01(lt / ctx.dur)), cy=1000)


# ======================================================================= cena 3: Visão do Bicho (polarizada)
def pol_world(t, shine):
    img = reef_bg()
    ss = SS(W, H, s=2)
    ss.poly(A.spline([(-40, GY + 40), (200, 1100), (520, 1040), (760, 1200), (1120, GY + 40)], 8, False)
            + [(1120, GY + 100), (-40, GY + 100)], fill=ROCK, ink=INK, w=5)
    crab(ss, 560, GY - 40, 150, t, shine=0.0)
    img.alpha_composite(ss.get())
    g = img.convert("L").convert("RGBA")
    # listras de polarização (diagonais, mudando de ângulo)
    st = SS(W, H, s=1)
    a = math.radians(30 + 20 * math.sin(t * 1.5))
    c, s = math.cos(a), math.sin(a)
    for k in range(-30, 30):
        d = k * 70 + (t * 60) % 70
        x0, y0 = W / 2 + d * c - 2000 * s, H / 2 + d * s + 2000 * c
        x1, y1 = W / 2 + d * c + 2000 * s, H / 2 + d * s - 2000 * c
        st.line([(x0, y0), (x1, y1)], (0, 0, 0, 46), 22)
    g.alpha_composite(st.get())
    ss = SS(W, H, s=2)
    crab_glow = SS(W, H, s=2)
    crab(crab_glow, 560, GY - 40, 150, t, shine=shine)
    gg = crab_glow.get()
    gl = gg.convert("L").convert("RGBA"); gl.putalpha(gg.split()[3])
    g.alpha_composite(gl)
    if shine > 0:
        for k in range(3):
            ss.ellipse(560, GY - 40, 260 + 60 * k + 20 * math.sin(t * 6), 170 + 40 * k, ink=(255, 255, 255, int(200 * shine / (k + 1))), w=6)
    g.alpha_composite(ss.get())
    return g


def vision(ctx, lt):
    tp = ctx.wt("polarizada")
    u = ease(clamp01((lt - tp + 0.3) / 0.6))
    img = pol_world(lt, u)
    ss = SS(W, H, s=2)
    ss.text((540, 640), "SEM CORES", 110, "anton", fill=(255, 255, 255), stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.04 + 0.04 * lt / max(1, ctx.dur), rot=0.5 * math.sin(lt))


# ======================================================================= cena 4: POV, o caranguejo brilha
def shine(ctx, lt):
    img = pol_world(lt + 3, 1.0)
    img = A.cam(img, zoom=1.35, cy=GY - 120)
    ss = SS(W, H, s=2)
    # braço do polvo entrando pela borda (POV)
    reach = ease(clamp01(lt / max(0.8, ctx.dur * 0.7)))
    pts = []
    for i in range(18):
        k = i / 17
        pts.append((lerp(-60, 260 + 180 * reach, k), lerp(1950, 1500 - 180 * reach, k) + 40 * math.sin(lt * 3 + k * 5)))
    gray = (150, 150, 150)
    taper(ss, pts, 190, 20, gray, iw=4)
    for i in range(1, 16, 2):
        r = 22 * (1 - i / 18) + 4
        ss.circle(pts[i][0] + 30, pts[i][1] + 20, r, fill=(210, 210, 210))
    img.alpha_composite(ss.get())
    return img


# ======================================================================= cena 5: sangue azul (cobre × ferro)
def drop(ss, x, y, r, col, label, t):
    pts = [(x, y - r * 1.6)] + A.ell_pts(x, y, r, r, 0, 30, -math.pi * 0.15, math.pi * 1.15)
    ss.poly(pts, fill=col, ink=INK, w=6)
    ss.ellipse(x - r * 0.35, y - r * 0.3, r * 0.2, r * 0.32, fill=(255, 255, 255, 170))
    ss.text((x, y + r * 0.15), label, int(r * 0.7), "anton", fill=(255, 255, 255), stroke=6)


def blood(ctx, lt):
    img = A.vgrad(W, H, [(0, XR_L), (1, XR)])
    tc = ctx.wt("cobre"); tf = ctx.wt("ferro")
    ss = SS(W, H, s=2)
    u1 = A.back(clamp01((lt + 0.4) / 0.5)); u2 = A.back(clamp01((lt - tf + 0.5) / 0.5))
    bob = 12 * math.sin(lt * 3)
    if u1 > 0: drop(ss, 330, 900 + bob, 190 * u1 + 1, BLUE, "Cu", lt)
    if u2 > 0: drop(ss, 760, 980 - bob, 150 * u2 + 1, RED, "Fe", lt)
    ss.text((330, 1560), "EU: COBRE", 76, "anton", fill=BLUE_L, stroke=7)
    if u2 > 0.5: ss.text((760, 1560), "VOCÊ: FERRO", 66, "anton", fill=(255, 140, 140), stroke=7)
    v = ease(clamp01((lt - tc + 0.3) / 0.4))
    if v > 0: ss.circle(330, 900 + bob, 260, ink=(*YEL, int(255 * v)), w=10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 6: menos oxigênio
def copper(ctx, lt):
    img = A.vgrad(W, H, [(0, XR_L), (1, XR)])
    to = ctx.wt("oxigênio")
    ss = SS(W, H, s=2)
    for j, (cx, col, n, lab) in enumerate(((300, BLUE, 3, "EU"), (780, RED, 7, "VOCÊ"))):
        cy = 940
        ss.circle(cx, cy, 170, fill=col, ink=INK, w=6)
        ss.text((cx, cy), lab, 70, "anton", fill=(255, 255, 255), stroke=6)
        u = clamp01((lt - to + 0.6) / 1.0)
        for k in range(n):
            if k / n > u + 0.05: continue
            a = k * 2 * math.pi / n + lt * 0.8
            ox, oy = cx + 240 * math.cos(a), cy + 240 * math.sin(a)
            ss.circle(ox - 22, oy, 26, fill=WATER, ink=INK, w=3)
            ss.circle(ox + 22, oy, 26, fill=WATER, ink=INK, w=3)
    ss.text((540, 1560), "O₂ = bolinhas verdes", 56, "mont-Black", fill=WATER, stroke=6)
    ss.text((540, 1680), "MENOS OXIGÊNIO", 92, "anton", fill=(255, 255, 255), stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.03 * math.sin(lt * 1.2))


# ======================================================================= cena 7: 2 corações nas brânquias
def body_xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, (26, 80, 100)), (1, XR)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (40, 110, 130, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (40, 110, 130, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("bxr", mk).copy()


def gills(ctx, lt):
    img = body_xray_bg()
    ss = SS(W, H, s=2)
    cx, cy = 540, 720
    for side in (-1, 1):
        gx = cx + side * 260
        # brânquia em pena (verde) com água passando
        for j in range(9):
            yy = cy - 260 + j * 64
            ss.line([(gx, yy), (gx + side * 170, yy + 30)], GILL, 16)
        for k in range(8):
            f = (lt * 0.7 + k / 8) % 1
            ss.circle(gx + side * lerp(260, 20, f), cy - 300 + 600 * ((k * 0.37) % 1), 12, fill=(*WATER, 200))
        # coração branquial
        p = 1 + 0.22 * max(0, math.sin(lt * 6 + (0 if side < 0 else 0.4))) ** 3
        hx = cx + side * 110
        heart(ss, hx, cy + 250, 90 * p)
        # sangue: entra pálido, sai azul
        path = [(hx, cy + 190), (gx, cy + 200), (gx, cy - 300), (cx + side * 40, cy - 380)]
        for i in range(3):
            col = PALE if i == 0 else BLUE
            ss.line(path[i:i + 2], col, 14)
        for k in range(5):
            f = (lt * 0.6 + k / 5) % 1
            i = min(2, int(f * 3)); fu = f * 3 - i
            px = lerp(path[i][0], path[i + 1][0], fu); py = lerp(path[i][1], path[i + 1][1], fu)
            ss.circle(px, py, 15, fill=PALE if i == 0 else BLUE_L, ink=INK, w=2)
    ss.text((540, 1560), "2 CORAÇÕES", 100, "anton", fill=HEART, stroke=8)
    ss.text((540, 1690), "só para as brânquias", 56, "mont-Black", fill=GILL, stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 8: o coração do meio, pro corpo todo
def main(ctx, lt):
    img = reef_bg()
    ss = SS(W, H, s=2)
    u = clamp01(lt / max(1.0, ctx.dur * 0.8))
    octo(ss, 540, 760, 260, t=lt + 2, walk=0.2, xray=1.0, arm_blue=u, eye=1.0)
    img.alpha_composite(ss.get())
    img = A.vignette(img, 0.35)
    ss = SS(W, H, s=2)
    ss.text((540, 1760), "1 CORAÇÃO → O CORPO TODO", 64, "anton", fill=BLUE_L, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.06 * ease(u), cy=900)


# ======================================================================= cena 9: nado a jato, o coração para
def ecg(ss, x0, y0, w, t, flat_at):
    pts = []
    for i in range(200):
        x = x0 + i * w / 199
        tt = t - (199 - i) * 0.012
        v = 0.0
        if tt < flat_at:
            ph = (tt * 1.6) % 1
            v = 1.0 if 0.45 < ph < 0.5 else (-0.4 if 0.5 <= ph < 0.55 else 0.0)
        pts.append((x, y0 - 120 * v))
    ss.line(pts, (120, 255, 160), 8)


def stop(ctx, lt):
    tp = ctx.wt("para")
    img = reef_bg()
    ss = SS(W, H, s=2)
    sw = clamp01(lt / max(1.0, ctx.dur))
    x = lerp(300, 700, ease(sw)); y = lerp(1000, 760, ease(sw))
    # jato de água (verde) saindo para trás
    for k in range(10):
        f = (lt * 2 + k / 10) % 1
        ss.circle(x - 140 - 380 * f, y + 300 + 200 * f, 20 + 40 * f, fill=(*WATER, int(180 * (1 - f))))
    octo(ss, x, y, 200, t=lt * 0.5, walk=0.0, xray=1.0, ang=-40, squeeze=0.6, stop=lt > tp, eye=1.0)
    img.alpha_composite(ss.get())
    img = A.vignette(img, 0.4)
    ss = SS(W, H, s=2)
    ss.rrect(100, 1480, 980, 1760, 30, fill=(10, 20, 24, 220), ink=(120, 255, 160), w=5)
    ecg(ss, 140, 1660, 800, lt, tp)
    if lt > tp:
        ss.text((540, 1550), "PAROU", 80, "anton", fill=(255, 90, 90), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04, rot=-1.0 * sw)


# ======================================================================= cena 10: o aperto do jato
def why(ctx, lt):
    img = body_xray_bg()
    ss = SS(W, H, s=2)
    sq = 0.5 + 0.5 * math.sin(lt * 4)
    octo(ss, 540, 700, 300, t=lt, walk=0.0, xray=1.0, squeeze=sq, stop=True, eye=1.0)
    img.alpha_composite(ss.get())
    ss = SS(W, H, s=2)
    ss.text((540, 1760), "APERTO DO JATO", 92, "anton", fill=(255, 255, 255), stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.05 * sq, cy=900)


# ======================================================================= cena 11: loop (andar = quadro inicial)
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.6)))
    img = hook_frame(tr)
    ss = SS(W, H, s=2)
    if u < 0.98:
        ss.text((540, 1760), "ANDAR CANSA MENOS", 80, "anton", fill=YEL, stroke=7)
        tx = ss.get(); tx.putalpha(tx.split()[3].point(lambda v: int(v * (1 - u))))
        img.alpha_composite(tx)
    return A.cam(img, zoom=lerp(1.35, 1.08 + 0.015 * math.sin(tr * 0.9), u), cy=900)


# ======================================================================= capa
def cover_bg(cv):
    img = reef_bg()
    ss = SS(W, H, s=2)
    bubbles(ss, 0.5, n=20)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.25
    w, h = int(s * 6.2), int(s * 5.6)
    ss = SS(w, h, s=2)
    octo(ss, w * 0.5, h * 0.28, s, t=0.4, walk=0.0, xray=1.0, eye=1.4)
    return ss.get()
