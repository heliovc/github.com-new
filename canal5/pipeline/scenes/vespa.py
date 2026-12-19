"""Dia 27A — "E se você fosse uma vespa que fabrica papel?" (formato CURTO; paleta: manhã embaixo do beiral, céu
pêssego → lilás-claro, tábuas do beiral verde-sálvia, parede terracota-rosada, ninho de papel cinza-perolado com
faixas bege, vespa preta-café com faixas amarelo-limão, antenas laranja e asas fumê; raio-X ameixa com saliva em verde
e fibras creme; Visão do Bicho em preto com rostos amarelos; flashback sépia 1719; caderno azul-claro pautado).

Cenas: hook (close do ninho visto de baixo de lado, a vespa na borda de um alvéolo esticando uma tira de papel que
clareia ao secar), situ (plano aberto: a casa, o beiral e o ninho pendurado num talo, a vespa chegando voando), scrape
(macro na cerca de madeira velha: a vespa raspa e deixa uma trilha clara, bolinha de fibra cresce na boca), chew
(raio-X da cabeça: mandíbulas mastigando, gotas verdes de saliva, fibras viram pasta), build (a tira molhada escura
vira papel claro na borda do alvéolo), vision (Visão do Bicho: grade de rostos de vespa, cada um com manchas
diferentes, a vizinha reconhecida acende; antenas na borda), history (sépia: folha com o desenho do ninho, pena e o
carimbo 1719), wood (tora → pasta → folha de papel), loop (caderno pautado se transforma no ninho → volta ao início).
Fatos: Réaumur 1719 (vespas fazem papel com fibras de madeira; sugere papel de madeira); pasta de fibra + saliva
(Espace pour la vie); reconhecimento de rostos em Polistes (Tibbetts 2002; Sheehan & Tibbetts 2011).
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageOps
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (250, 196, 160); SKY1 = (206, 190, 236)
EAVE = (132, 168, 140); EAVE_D = (92, 124, 102); EAVE_L = (170, 200, 172)
WALL = (214, 132, 110); WALL_D = (170, 96, 80)
PAPER = (196, 196, 204); PAPER_D = (140, 140, 152); PAPER_B = (214, 200, 172); WET = (110, 108, 118)
WASP = (40, 30, 30); WASP_Y = (250, 220, 40); WASP_O = (226, 128, 40); WING = (190, 170, 150)
WOOD = (176, 168, 156); WOOD_D = (120, 112, 104); WOOD_L = (236, 226, 204)
XR0 = (40, 14, 44); XR1 = (86, 34, 84); ICE = (250, 220, 250)
GREEN = (80, 236, 150); CREAM = (255, 244, 214); GOLD = (255, 210, 50)
SEP0 = (236, 214, 170); SEP1 = (176, 136, 90); SEPI = (92, 60, 34)
NOTE = (214, 232, 250); LINE = (120, 160, 220)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def hex_pts(x, y, R, rot=math.pi / 6):
    return [(x + R * math.cos(rot + k * math.pi / 3), y + R * math.sin(rot + k * math.pi / 3)) for k in range(6)]


# ======================================================================= vespa (de lado)
def wasp(ss, x, y, s, t=0.0, ang=0.0, flip=1, wing=0.0, eye=1.0, chew=0.0, legs=1.0, ball=0.0):
    """origem = tórax; s ~ comprimento do tórax; cabeça para a direita (flip=-1 → esquerda).
    wing = batida (0 = asas dobradas para trás); chew = abre/fecha mandíbula; ball = bolinha de fibra na boca"""
    def P(pts): return A.xf(pts, x, y, s, ang, flip)
    iw = max(2, s * 0.05)
    fl = math.sin(t * 2 * math.pi * 11) * wing
    # pernas (longas, laranja-amarelas, as de trás penduradas)
    for k, (bx, kx, fx) in enumerate(((0.3, 0.6, 0.9), (0.0, -0.1, 0.1), (-0.3, -0.8, -1.0))):
        sw = 0.06 * math.sin(t * 6 + k * 2) * legs
        pts = [(bx, 0.3), (kx + sw, 0.75), (fx + sw, 1.35 if k == 2 else 1.1)]
        ss.line(P(pts), WASP, max(2, s * 0.09))
        ss.line(P(pts[1:]), WASP_O, max(2, s * 0.06))
    # asas (fumê) — dobradas sobre o abdome ou batendo
    for k in range(2):
        a = math.radians(170 - 8 * k + (-80 - 30 * fl) * (1 if wing > 0 else 0))
        L = 1.9 - 0.3 * k
        tip = (0.1 + math.cos(a) * L, -0.35 + math.sin(a) * L)
        mid = (0.1 + math.cos(a) * L * 0.5, -0.35 + math.sin(a) * L * 0.5)
        n = (-math.sin(a) * 0.2, math.cos(a) * 0.2)
        pts = A.spline([(0.1, -0.35), (mid[0] + n[0], mid[1] + n[1]), tip, (mid[0] - n[0] * 0.6, mid[1] - n[1] * 0.6)], n=6)
        ss.poly(P(pts), fill=(*WING, 140), ink=(110, 90, 80), w=iw * 0.5)
    # cintura + abdome (fuso com faixas amarelas)
    ss.line(P([(-0.4, 0.05), (-0.75, 0.15)]), WASP, max(2, s * 0.14))
    ab = A.ell_pts(-1.55, 0.3, 0.85, 0.42, 14)
    ss.poly(P(ab), fill=WASP, ink=INK, w=iw)
    for k in range(4):
        c = -1.05 - k * 0.3
        band = A.ell_pts(c, 0.2 + k * 0.07, 0.07, 0.38 - k * 0.05, 14)
        ss.poly(P(band), fill=WASP_Y)
    ss.poly(P([(-2.35, 0.48), (-2.55, 0.6), (-2.33, 0.6)]), fill=WASP)  # ferrão (pequeno, escondido)
    # tórax
    ss.poly(P(A.ell_pts(0, 0, 0.48, 0.4, 0)), fill=WASP, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0.05, -0.28, 0.22, 0.07, 0)), fill=WASP_Y)
    ss.poly(P(A.ell_pts(-0.3, 0.05, 0.08, 0.16, 20)), fill=WASP_Y)
    # cabeça
    hx = 0.66
    ss.poly(P(A.ell_pts(hx, 0.05, 0.3, 0.36, 0)), fill=WASP, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(hx + 0.18, 0.18, 0.12, 0.14, 0)), fill=WASP_Y)  # rosto amarelo
    # olho grande em forma de rim (cobre metade da cabeça)
    ex, ey = P([(hx + 0.02, -0.03)])[0]
    ss.oval(ex, ey, s * 0.16 * eye, s * 0.28 * eye, ang, fill=(70, 40, 34), ink=(160, 110, 60), w=iw * 0.6)
    gx, gy = P([(hx - 0.01, -0.15)])[0]
    ss.circle(gx, gy, s * 0.07 * eye, fill=(255, 255, 255))
    ss.circle(gx + s * 0.05 * eye * flip, gy + s * 0.12 * eye, s * 0.028 * eye, fill=(255, 255, 255, 200))
    # mandíbulas
    o = 0.12 * chew
    for sgn in (-1, 1):
        ss.poly(P([(hx + 0.22, 0.3), (hx + 0.42, 0.34 + sgn * o), (hx + 0.34, 0.42 + sgn * o * 0.5)]), fill=WASP_O, ink=INK, w=iw * 0.5)
    if ball > 0:
        bx, by = P([(hx + 0.42, 0.42)])[0]
        ss.circle(bx, by, s * 0.16 * ball, fill=WOOD_L, ink=WOOD_D, w=iw * 0.5)
    # antenas (laranja, dobradas)
    for k, d in enumerate((0, 0.1)):
        wob = 0.06 * math.sin(t * 4 + k)
        ss.line(P([(hx + 0.1, -0.25), (hx + 0.35 + d, -0.75 + wob), (hx + 0.75 + d, -0.85 + wob)]), WASP_O, max(2, s * 0.05))


# ======================================================================= ninho (visto de baixo, de lado)
def nest(ss, x, y, R, cells=1.0, t=0.0, strip=None, seed=2):
    """ninho de papel: disco inclinado com alvéolos hexagonais abertos para baixo; R = raio do disco.
    strip = (u, dry) tira nova na borda de um alvéolo"""
    rng = np.random.default_rng(seed)
    # talo
    ss.line([(x, y - R * 0.55), (x - R * 0.05, y - R * 1.4)], PAPER_D, max(6, R * 0.12))
    # parte de cima (casca de papel com faixas)
    ss.oval(x, y - R * 0.12, R * 1.02, R * 0.5, 0, fill=PAPER, ink=INK, w=max(2, R * 0.02))
    for k in range(5):
        ss.oval(x, y - R * 0.12 - k * R * 0.06, R * (0.95 - k * 0.15), R * (0.42 - k * 0.07), 0, ink=PAPER_B, w=max(2, R * 0.025))
    # face de baixo com alvéolos (elipse achatada = perspectiva)
    ss.oval(x, y + R * 0.05, R, R * 0.62, 0, fill=PAPER_D, ink=INK, w=max(2, R * 0.02))
    r = R * 0.16
    for j in range(-4, 5):
        for i in range(-6, 7):
            cx = x + (i + (0.5 if j % 2 else 0)) * r * 1.75
            cy = y + R * 0.05 + j * r * 1.5 * 0.62
            if ((cx - x) / R) ** 2 + ((cy - y - R * 0.05) / (R * 0.62)) ** 2 > 0.8: continue
            pts = [(px, cy + (py - cy) * 0.62) for px, py in hex_pts(cx, cy, r * 0.95)]
            ss.poly(pts, fill=A.mixc(PAPER, PAPER_D, rng.uniform(0, 0.4)), ink=(110, 110, 122), w=max(2, r * 0.12))
            inner = [(px, cy + (py - cy) * 0.62) for px, py in hex_pts(cx, cy, r * 0.6)]
            ss.poly(inner, fill=(70, 66, 78))
            if rng.uniform() < 0.25 * cells:
                ss.oval(cx, cy, r * 0.3, r * 0.2, 0, fill=(250, 246, 236))  # ovo/larva branca
    if strip is not None:
        u, dry = strip
        cx, cy = x + r * 1.75 * 2, y + R * 0.05 + r * 1.5 * 0.62
        pts = [(px, cy + (py - cy) * 0.62) for px, py in hex_pts(cx, cy, r * 1.08)]
        n = max(2, int(len(pts) * u) + 1)
        ss.line((pts + pts[:1])[:n + 1], A.mixc(WET, PAPER_B, dry), max(6, r * 0.32))


# ======================================================================= fundos
def eave_bg(key="eave", blur=6):
    """embaixo do beiral: tábuas sálvia em cima, parede terracota, céu pêssego no fundo"""
    def mk():
        im = A.vgrad(W, H, [(0, SKY1), (0.6, SKY0), (1, (255, 226, 190))])
        ss = SS(W, H, s=1)
        ss.poly([(-20, 1250), (W + 20, 1100), (W + 20, H + 20), (-20, H + 20)], fill=WALL)
        for k in range(8):
            ss.line([(-20, 1290 + k * 90), (W + 20, 1140 + k * 90)], WALL_D, 4)
        ss.poly([(-20, -20), (W + 20, -20), (W + 20, 520), (-20, 620)], fill=EAVE)
        for k in range(10):
            x = k * 130
            ss.line([(x, -20), (x - 10, 620 - x * 0.09)], EAVE_D, 8)
            ss.line([(x + 10, -20), (x, 610 - x * 0.09)], EAVE_L, 3)
        ss.poly([(-20, 600), (W + 20, 500), (W + 20, 540), (-20, 650)], fill=EAVE_D)
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
    return cached(key + str(blur), mk).copy()


# ======================================================================= cena 1: gancho
def hook_frame(t):
    img = eave_bg(blur=10)
    ss = SS(W, H, s=2)
    nest(ss, 330, 640, 400, t=t, strip=(0.35 + 0.65 * ((t * 0.35) % 1), clamp01(((t * 0.35) % 1) * 1.4 - 0.3)))
    # a vespa agarrada na borda, cabeça para a tira
    wasp(ss, 780 + 8 * math.sin(t * 1.3), 820 + 6 * math.sin(t * 2.1), 200, t=t, ang=-22 + 4 * math.sin(t * 1.7),
         flip=-1, chew=0.5 + 0.5 * math.sin(t * 9), eye=1.35)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.4), rot=0.4 * math.sin(lt * 0.6))


# ======================================================================= cena 2: a casa e o ninho no beiral
def house_bg(key="house"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY1), (0.7, SKY0), (1, (255, 230, 196))])
        ss = SS(W, H, s=1)
        ss.circle(220, 300, 120, fill=(255, 246, 220))
        ss.circle(220, 300, 220, fill=(255, 246, 220, 50))
        # casa: telhado + beiral + parede
        ss.poly([(-60, 520), (700, 220), (W + 60, 460), (W + 60, 580), (-60, 640)], fill=(170, 84, 60))
        ss.poly([(-60, 640), (W + 60, 580), (W + 60, 660), (-60, 720)], fill=EAVE)
        ss.poly([(-60, 720), (W + 60, 660), (W + 60, H + 40), (-60, H + 40)], fill=WALL)
        ss.rrect(160, 1280, 460, 1700, 10, fill=(250, 236, 210), ink=INK, w=6)
        ss.rect(176, 1296, 444, 1684, fill=(150, 196, 220))
        ss.line([(310, 1296), (310, 1684)], (250, 236, 210), 10)
        ss.line([(176, 1490), (444, 1490)], (250, 236, 210), 10)
        ss.rect(-60, 1790, W + 60, H + 40, fill=(120, 160, 90))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def situ(ctx, lt):
    img = house_bg()
    ss = SS(W, H, s=2)
    tb = ctx.wt("beiral")
    nest(ss, 760, 820, 130, t=lt)
    on = ease(clamp01((lt - tb + 0.2) / 0.4))
    if on > 0:
        ss.circle(760, 800, 210 + 10 * math.sin(lt * 5), ink=(*GOLD, int(230 * on)), w=8)
    u = ease(clamp01(lt / max(1.0, ctx.dur * 0.8)))
    wx = lerp(-100, 560, u); wy = lerp(1500, 930, u) + 20 * math.sin(lt * 5)
    wasp(ss, wx, wy, 70, t=lt, ang=-10, flip=1, wing=1.0)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.0 + 0.12 * ease(clamp01(lt / max(1, ctx.dur))), cx=760, cy=820)


# ======================================================================= cena 3: raspando a cerca
def fence_bg(key="fence"):
    def mk():
        im = Image.new("RGBA", (W, H), WOOD)
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(11)
        for k in range(70):
            x = rng.uniform(-50, W + 50)
            ss.line([(x, -20), (x + rng.uniform(-40, 40), H + 20)], A.mixc(WOOD, WOOD_D, rng.uniform(0.2, 0.8)), rng.uniform(2, 7))
        for k in range(6):
            cx, cy = rng.uniform(100, W - 100), rng.uniform(200, H - 200)
            ss.oval(cx, cy, 40, 90, 0, ink=WOOD_D, w=5)
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(1.5))
    return cached(key, mk).copy()


def scrape(ctx, lt):
    img = fence_bg()
    ss = SS(W, H, s=2)
    tr = ctx.wt("raspo")
    u = clamp01((lt - tr + 0.3) / max(1.0, ctx.dur - tr))
    hy = lerp(1250, 700, u)
    # trilha clara raspada atrás da vespa
    ss.line([(560, 1300), (560, hy + 40)], (*WOOD_L, 240), 46)
    for k in range(6):
        ss.line([(548 + k * 5, 1300), (548 + k * 5, hy + 40)], (*WOOD, 120), 2)
    wasp(ss, 560 - 60, hy + 220, 190, t=lt, ang=-90, flip=1, chew=0.5 + 0.5 * math.sin(lt * 16), ball=0.4 + 0.6 * u, eye=1.2)
    # lascas voando
    for k in range(8):
        ph = (lt * 2 + k / 8) % 1
        ss.oval(560 + (k - 4) * 40 * ph, hy - 20 - 160 * ph + 300 * ph * ph, 10, 4, k * 30, fill=(*WOOD_L, int(255 * (1 - ph))))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.06 + 0.02 * math.sin(lt * 18), dy=0)


# ======================================================================= cena 4: raio-X da boca (saliva)
def xr_bg(key="xr"):
    def mk():
        im = A.vgrad(W, H, [(0, XR1), (1, XR0)])
        ss = SS(W, H, s=1)
        for k in range(20):
            ss.line([(0, k * 110), (W, k * 110)], (140, 80, 140, 50), 2)
            ss.line([(k * 110, 0), (k * 110, H)], (140, 80, 140, 40), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def chew(ctx, lt):
    img = xr_bg()
    ss = SS(W, H, s=2)
    ts = ctx.wt("saliva"); tp = ctx.wt("pasta")
    mix = ease(clamp01((lt - tp + 0.4) / 0.6))
    cx, cy = 540, 640
    # cabeça em contorno (raio-X)
    ss.oval(cx, cy - 180, 330, 380, 0, fill=(140, 70, 140, 70), ink=ICE, w=8)
    ss.oval(cx - 150, cy - 280, 120, 200, 0, ink=(*ICE, 160), w=5)  # olho
    ss.oval(cx + 150, cy - 280, 120, 200, 0, ink=(*ICE, 160), w=5)
    o = 50 + 40 * math.sin(lt * 14)
    for sgn in (-1, 1):
        ss.poly([(cx + sgn * 120, cy + 140), (cx + sgn * (o + 10), cy + 330), (cx + sgn * (o + 90), cy + 300)], fill=(240, 150, 60, 200), ink=ICE, w=5)
    # bolinha: fibras creme → pasta cinza
    R = 120
    ss.circle(cx, cy + 300, R, fill=(*A.mixc(WOOD_L, WET, mix), 255), ink=ICE, w=5)
    rng = np.random.default_rng(4)
    for k in range(18):
        a = rng.uniform(0, 6.28); L = rng.uniform(40, 110) * (1 - 0.7 * mix)
        x0 = cx + rng.uniform(-70, 70); y0 = cy + 300 + rng.uniform(-70, 70)
        ss.line([(x0, y0), (x0 + L * math.cos(a + lt * 2), y0 + L * math.sin(a + lt * 2))], (*CREAM, int(255 * (1 - mix * 0.8))), 6)
    # saliva verde pingando
    sv = clamp01((lt - ts + 0.2) / 0.4)
    for k in range(6):
        ph = (lt * 1.3 + k / 6) % 1
        x = cx + (k - 2.5) * 40
        y = lerp(cy + 40, cy + 260, ph)
        ss.oval(x, y, 14, 20, 0, fill=(*GREEN, int(230 * sv * (1 - ph * 0.5))))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur), dy=-20 * mix)


# ======================================================================= cena 5: a tira vira papel
def build(ctx, lt):
    img = eave_bg(blur=14)
    ss = SS(W, H, s=2)
    tpp = ctx.wt("papel"); te = ctx.wt("espalho")
    u = ease(clamp01((lt - te + 0.1) / max(0.8, tpp - te - 0.4)))
    dry = ease(clamp01((lt - tpp + 0.8) / 0.8))
    # um alvéolo gigante em close (de lado, aberto para baixo), parede de papel crescendo
    x0, x1, top, bot = 300, 780, 380, 820
    ss.poly([(x0, top), (x1, top), (x1 + 60, bot), (x0 - 60, bot)], fill=PAPER, ink=INK, w=6)
    for k in range(7):
        y = top + 30 + k * 70
        ss.line([(x0 - 10 - k * 8, y), (x1 + 10 + k * 8, y)], PAPER_B, 10)
    # tira nova embaixo (molhada → seca)
    bh = 90 * u
    col = A.mixc(WET, PAPER, dry)
    ss.poly([(x0 - 60, bot), (lerp(x0 - 60, x1 + 60, u), bot), (lerp(x0 - 60, x1 + 70, u), bot + bh), (x0 - 70, bot + bh)], fill=col, ink=INK, w=5)
    if dry > 0:
        for k in range(5):
            ss.circle(lerp(x0, x1, k / 4), bot + 45, 6, fill=(255, 255, 255, int(160 * dry)))
    wx = lerp(x0 - 20, x1 + 80, u)
    wasp(ss, wx, bot + bh + 40, 120, t=lt, ang=-20, flip=1, chew=0.5 + 0.5 * math.sin(lt * 10), eye=1.2)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.05 * lt / max(1, ctx.dur), dx=-20 * u)


# ======================================================================= cena 6: Visão do Bicho (rostos)
def face(ss, x, y, s, seed, lit=0.0):
    """rosto de vespa de frente; as manchas amarelas mudam com a semente"""
    rng = np.random.default_rng(seed)
    yel = A.mixc(WASP_Y, (255, 255, 200), lit)
    ss.poly(A.ell_pts(x, y, s * 0.62, s * 0.78), fill=WASP, ink=(*yel, int(100 + 155 * lit)), w=4 + 4 * lit)
    for sx in (-1, 1):
        ss.oval(x + sx * s * 0.42, y - s * 0.12, s * 0.2, s * 0.45, sx * 12, fill=(90, 54, 40))
        ss.line([(x + sx * s * 0.15, y - s * 0.6), (x + sx * s * 0.4, y - s * 1.05), (x + sx * s * 0.62, y - s * 1.2)], WASP_O, max(3, s * 0.06))
    # clípeo (escudo do rosto) com desenho próprio
    ss.poly([(x - s * 0.22, y + s * 0.05), (x + s * 0.22, y + s * 0.05), (x + s * 0.26, y + s * 0.45), (x, y + s * 0.6), (x - s * 0.26, y + s * 0.45)], fill=yel)
    for k in range(int(rng.integers(1, 4))):
        ss.oval(x + rng.uniform(-0.12, 0.12) * s, y + rng.uniform(0.18, 0.45) * s, s * rng.uniform(0.05, 0.11), s * rng.uniform(0.05, 0.1), 0, fill=WASP)
    if rng.uniform() < 0.6:
        ss.oval(x, y - s * 0.3, s * rng.uniform(0.06, 0.16), s * 0.08, 0, fill=yel)
    for sx in (-1, 1):
        if rng.uniform() < 0.5:
            ss.oval(x + sx * s * 0.3, y + s * 0.3, s * 0.06, s * 0.12, 0, fill=yel)


def vision(ctx, lt):
    img = Image.new("RGBA", (W, H), (14, 10, 12, 255))
    ss = SS(W, H, s=2)
    tc = ctx.wt("vizinha"); tu = ctx.wt("único")
    on = ease(clamp01((lt - tc + 0.3) / 0.5))
    k = 0
    for j in range(4):
        for i in range(3):
            x = 200 + i * 340 + (lt * 30 % 1) * 0
            y = 430 + j * 330
            lit = on if (i, j) == (1, 1) else 0.0
            sc = 1.0 + 0.15 * lit
            face(ss, x, y, 110 * sc, seed=17 + k * 7, lit=lit)
            if lit:
                ss.circle(x, y, 190, ink=(*GOLD, int(255 * on)), w=10)
            k += 1
    # scanner varrendo
    sy = 300 + ((lt * 500) % 1400)
    ss.rect(0, sy - 4, W, sy + 4, fill=(255, 220, 60, 70))
    # antenas na borda (POV)
    for sx in (-1, 1):
        ss.line([(540 + sx * 120, H + 20), (540 + sx * 260, H - 260 + 20 * math.sin(lt * 3 + sx)), (540 + sx * 420, H - 380)], WASP_O, 22)
    img.alpha_composite(ss.get())
    nm = clamp01((lt - tu + 0.2) / 0.3)
    if nm > 0:
        ss2 = SS(W, H, s=2)
        ss2.rrect(330, 1580, 750, 1680, 30, fill=(20, 14, 10, int(220 * nm)), ink=(*GOLD, int(255 * nm)), w=5)
        ss2.text((540, 1630), "VIZINHA Nº 5", 58, "mont-Black", fill=(*GOLD, int(255 * nm)))
        img.alpha_composite(ss2.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.02 + 0.04 * on)


# ======================================================================= cena 7: 1719, sépia
def history(ctx, lt):
    img = A.vgrad(W, H, [(0, SEP0), (1, SEP1)])
    ss = SS(W, H, s=2)
    ty = ctx.wt("1719"); tn = ctx.wt("ninho")
    # folha de caderno de anotações antigo com desenho do ninho
    ss.poly([(140, 300), (960, 340), (930, 1480), (120, 1440)], fill=(244, 230, 196), ink=SEPI, w=6)
    d = ease(clamp01((lt - 0.1) / 2.2))
    # desenho a pena do ninho (contorno aparecendo)
    pts = A.ell_pts(540, 860, 300 * d + 1, 180 * d + 1)
    ss.poly(pts, ink=SEPI, w=6)
    ss.line([(540, 680), (540, 520)], SEPI, 8)
    r = 46
    for j in range(-2, 3):
        for i in range(-3, 4):
            cx = 540 + (i + (0.5 if j % 2 else 0)) * r * 1.75; cy = 860 + j * r * 1.4
            if ((cx - 540) / 290) ** 2 + ((cy - 860) / 170) ** 2 > 0.9 * d: continue
            ss.poly(hex_pts(cx, cy, r * 0.9), ink=SEPI, w=4)
    for k in range(6):
        ss.line([(220, 1130 + k * 50), (lerp(220, 860, clamp01(d * 1.3 - k * 0.1)), 1134 + k * 50)], (*SEPI, 150), 4)
    # pena escrevendo
    px, py = lerp(220, 860, (lt * 0.5) % 1), 1130 + 50 * int((lt * 0.5) % 6)
    ss.line([(px, py), (px + 160, py - 300)], (250, 246, 236), 18)
    ss.line([(px, py), (px + 40, py - 75)], SEPI, 6)
    # carimbo 1719
    st = clamp01((lt - ty + 0.1) / 0.25)
    if st > 0:
        sc = lerp(1.6, 1.0, ease(st))
        ss.rrect(540 - 230 * sc, 1600 - 90 * sc, 540 + 230 * sc, 1600 + 90 * sc, 20, ink=(170, 40, 30, int(255 * st)), w=12)
        ss.text((540, 1600), "1719", int(130 * sc), "anton", fill=(170, 40, 30, int(255 * st)))
    # a vespa pousa na folha no "ninho"
    v = ease(clamp01((lt - tn + 0.6) / 0.6))
    wasp(ss, lerp(1200, 820, v), lerp(500, 640, v), 80, t=lt, ang=10, flip=-1, wing=1.0 - v)
    img.alpha_composite(ss.get())
    img = Image.blend(img, ImageOps.colorize(ImageOps.grayscale(img.convert("RGB")), SEPI, (250, 236, 206)).convert("RGBA"), 0.25)
    return A.cam(A.vignette(img, 0.5), zoom=1.02 + 0.04 * lt / max(1, ctx.dur), rot=0.6)


# ======================================================================= cena 8: madeira → papel
def wood(ctx, lt):
    img = A.vgrad(W, H, [(0, (250, 230, 200)), (1, (226, 190, 170))])
    ss = SS(W, H, s=2)
    tm = ctx.wt("madeira")
    u = ease(clamp01((lt - 0.1) / max(1.0, tm - 0.1)))
    # tora
    ss.rrect(80, 640, 420, 900, 120, fill=(150, 100, 60), ink=INK, w=6)
    ss.oval(380, 770, 70, 130, 0, fill=(226, 180, 120), ink=INK, w=5)
    for k in range(3): ss.oval(380, 770, 18 + k * 18, 34 + k * 32, 0, ink=(170, 120, 70), w=3)
    # pasta (balde)
    A.arrow(ss, 450, 770, 560, 770, (*GREEN, 255), w=26)
    ss.poly([(600, 660), (820, 660), (790, 900), (630, 900)], fill=(200, 200, 210), ink=INK, w=6)
    ss.oval(710, 680, 100, 26, 0, fill=WET)
    for k in range(5):
        ss.circle(650 + k * 30, 690 + 6 * math.sin(lt * 6 + k), 8, fill=(*CREAM, 200))
    # folha de papel saindo
    A.arrow(ss, 710, 930, 710, 1040, (*GREEN, int(255 * u)), w=26)
    sh = ease(clamp01((lt - tm + 0.5) / 0.6))
    if sh > 0:
        y0 = 1080
        ss.poly([(380, y0), (lerp(380, 1000, sh), y0 + 20), (lerp(380, 980, sh), y0 + 640 * sh + 20), (370, y0 + 640 * sh)], fill=(252, 252, 248), ink=INK, w=6)
    wasp(ss, 880 + 30 * math.sin(lt * 1.5), 470, 90, t=lt, ang=8, flip=-1, wing=1.0)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.02 + 0.06 * lt / max(1, ctx.dur))


# ======================================================================= cena 9: caderno → ninho (loop)
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.55) / (ctx.dur * 0.4)))
    base = hook_frame(tr)
    if k < 1:
        bg = A.vgrad(W, H, [(0, (236, 226, 246)), (1, (250, 214, 190))])
        ss = SS(W, H, s=2)
        tc = ctx.wt("caderno")
        # caderno pautado aberto
        ss.rrect(120, 420, 960, 1500, 24, fill=NOTE, ink=INK, w=6)
        for j in range(14):
            ss.line([(160, 520 + j * 68), (920, 520 + j * 68)], LINE, 4)
        ss.line([(250, 440), (250, 1480)], (236, 110, 120), 4)
        cp = ease(clamp01((lt - ctx.wt("copiou") + 0.3) / 0.6))
        # hexágonos de papel aparecendo por cima da página
        for j in range(-3, 4):
            for i in range(-3, 4):
                cx = 540 + (i + (0.5 if j % 2 else 0)) * 140; cy = 960 + j * 120
                if abs(cx - 540) > 380 or cp <= 0: continue
                ss.poly(hex_pts(cx, cy, 76 * cp), fill=(*PAPER, int(200 * cp)), ink=(*PAPER_D, int(255 * cp)), w=5)
        wasp(ss, 760, lerp(1700, 1240, ease(clamp01((lt - tc) / 1.0))), 120, t=lt, ang=-15, flip=-1, chew=0.5 + 0.5 * math.sin(lt * 9), eye=1.3)
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.35), base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.03, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.4) * k,
                 rot=0.4 * math.sin(tr * 0.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = eave_bg(blur=10)
    ss = SS(W, H, s=2)
    nest(ss, 360, 700, 380)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.25
    ss = SS(int(s * 5.4), int(s * 4.4), s=2)
    wasp(ss, s * 3.1, s * 1.9, s, t=0.0, flip=1, eye=1.4, chew=0.4, legs=0.0)
    return ss.get()
