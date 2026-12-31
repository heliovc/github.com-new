"""Dia 39A — "E se você fosse um pica-pau?" (formato CURTO; paleta: mata de manhã com céu azul-cerúleo → verde-menta,
tronco cinza-prata com liquens verde-claros e laranja, pica-pau preto-azulado com faixa branca, crista vermelho-vivo e
barriga creme listrada; raio-X azul-noite com o crânio em ciano e a força em amarelo; cérebro rosa; Visão do Bicho com a
terceira pálpebra em véu branco-azulado translúcido).

Cenas: hook (close de lado: o pica-pau martelando o tronco, lascas voando), tree (corte do tronco: túneis com larvas
creme, o buraco avançando), tail (pés + rabo duro formando um tripé amarelo), hammer (o corpo inteiro balança, fantasmas
do movimento, estrela de impacto), vision (POV: a casca bem perto, o bico na borda de baixo e a terceira pálpebra
varrendo a tela a cada batida), myth (raio-X do crânio com molas/esponja e um "?"), truth (esponja riscada, a força
amarela passa reto até a madeira), brain (cérebro do pica-pau × cérebro humano em escala, 700×), human (cabeça humana
de perfil, o cérebro balança e acende em vermelho), loop (o pica-pau tira uma larva e volta ao quadro do gancho).
Fatos: Van Wassenbergh et al. 2022 (Current Biology); Missouri Department of Conservation, "Woodpecker Superpowers".
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (120, 196, 236); SKY1 = (196, 236, 214); FOL = (52, 120, 92); FOL_D = (28, 78, 64); FOL_L = (110, 176, 120)
BARK = (150, 152, 150); BARK_D = (92, 94, 98); BARK_L = (196, 198, 194); LICH = (196, 222, 150); LICH_O = (236, 160, 70)
WOOD = (226, 196, 140); WOOD_D = (178, 140, 90); GRUB = (250, 238, 206)
BLACK = (30, 34, 48); BLACK_L = (70, 80, 104); WHITE = (246, 244, 236); RED = (232, 40, 44); CREAM = (236, 222, 184)
BEAK = (120, 120, 116); BEAK_L = (190, 190, 180); EYE = (250, 236, 200)
XR0 = (8, 20, 52); XR1 = (22, 44, 96); CYAN = (120, 220, 255); YEL = (255, 222, 40); PINK = (246, 150, 170)
TX = 700           # superfície do tronco no gancho
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def P_(x, y, s, rot=0.0, flip=1):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(x + (flip * px * c - py * sn) * s, y + (flip * px * sn + py * c) * s) for px, py in pts]


def peck_angle(t, f=5.0):
    """ângulo do corpo (graus): 0 = bico encostado na madeira, -12 = recuado. Batida rápida, volta mais devagar."""
    ph = (t * f) % 1.0
    if ph < 0.7:
        return -12 * (1 - math.exp(-ph * 9))
    return -12 * (1 - ease((ph - 0.7) / 0.3))


def hit_k(t, f=5.0):
    ph = (t * f) % 1.0
    return math.exp(-ph * 14)


# ======================================================================= o pica-pau de lado (bico para +x)
def bird(ss, x, y, s, ang=0.0, flip=1, alpha=255, blink=0.0, eye=True):
    """(x, y) = pés na superfície do tronco; tronco para +x. ang = inclinação para o tronco (0 = bico na madeira)."""
    P = P_(x, y, s, ang, flip)
    ink = (*INK, alpha); iw = max(2, s * 0.008)
    a = lambda c, k=1.0: (*c, int(alpha * k))
    # rabo duro (apoiado no tronco)
    ss.poly(P([(-0.24, -0.08), (-0.12, -0.02), (-0.005, 0.34), (-0.06, 0.35)]), fill=a(BLACK), ink=ink, w=iw)
    ss.line(P([(-0.16, -0.04), (-0.03, 0.33)]), a(BLACK_L), max(2, s * 0.006))
    # corpo
    ss.poly(P(A.ell_pts(-0.21, -0.27, 0.13, 0.27, -10, 36)), fill=a(BLACK), ink=ink, w=iw)
    # barriga creme listrada (lado do tronco)
    belly = A.ell_pts(-0.13, -0.22, 0.06, 0.18, -12, 24)
    ss.poly(P(belly), fill=a(CREAM))
    for k in range(6):
        yy = -0.34 + k * 0.045
        ss.line(P([(-0.17, yy), (-0.09, yy + 0.012)]), a(BLACK, 0.7), max(2, s * 0.006))
    # asa
    ss.poly(P(A.ell_pts(-0.27, -0.26, 0.09, 0.22, -6, 28)), fill=a(BLACK_L), ink=ink, w=iw)
    for k in range(3):
        ss.line(P([(-0.3 + k * 0.025, -0.12), (-0.33 + k * 0.03, 0.0)]), a(BLACK), max(2, s * 0.006))
    # pescoço
    ss.poly(P([(-0.28, -0.46), (-0.14, -0.5), (-0.11, -0.4), (-0.25, -0.36)]), fill=a(BLACK))
    # faixa branca do bico até o ombro
    ss.line(P([(-0.16, -0.58), (-0.2, -0.5), (-0.24, -0.4), (-0.27, -0.3)]), a(WHITE), max(3, s * 0.022))
    # cabeça
    ss.poly(P(A.ell_pts(-0.21, -0.6, 0.09, 0.085, 0, 30)), fill=a(BLACK), ink=ink, w=iw)
    # crista vermelha (para trás)
    crest = [(-0.27, -0.6), (-0.3, -0.67), (-0.36, -0.7), (-0.27, -0.71), (-0.2, -0.69), (-0.14, -0.64), (-0.2, -0.62)]
    ss.poly(P(crest), fill=a(RED), ink=ink, w=iw)
    # bico (cinza, comprido)
    ss.poly(P([(-0.14, -0.625), (0.0, -0.598), (-0.14, -0.57)]), fill=a(BEAK), ink=ink, w=iw)
    ss.line(P([(-0.13, -0.6), (-0.02, -0.599)]), a(BEAK_L), max(2, s * 0.005))
    # olho
    if eye:
        ex, ey = P([(-0.19, -0.61)])[0]
        r = s * 0.022
        ss.circle(ex, ey, r * 1.25, fill=a(WHITE))
        ss.circle(ex, ey, r, fill=a(EYE), ink=ink, w=max(2, s * 0.004))
        ss.circle(ex + r * 0.15, ey, r * 0.55, fill=a(INK))
        ss.circle(ex + r * 0.35, ey - r * 0.3, r * 0.22, fill=a(WHITE))
        if blink > 0:  # terceira pálpebra (véu translúcido da frente para trás)
            ss.circle(ex, ey, r * 1.05, fill=(210, 230, 255, int(alpha * 0.85 * blink)))
    # pés agarrados (2 dedos para frente, 2 para trás)
    for fy in (0.0, -0.07):
        ss.line(P([(-0.14, fy - 0.08), (-0.03, fy - 0.02), (0.0, fy)]), a(BEAK), max(3, s * 0.016))
        ss.line(P([(-0.03, fy - 0.02), (0.005, fy - 0.06)]), a(BEAK), max(2, s * 0.01))
    return P


# ======================================================================= cenário do gancho
def forest_bg(key="forest"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (1, (160, 210, 170))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(39)
        for k in range(14):   # copas desfocadas
            ss.circle(rng.uniform(-100, 760), rng.uniform(-60, 520), rng.uniform(120, 260), fill=(*[FOL, FOL_L, FOL_D][k % 3], 255))
        for k in range(4):    # troncos ao fundo
            x = 80 + k * 190
            ss.rect(x, 300, x + 46 + 10 * k, H, (*A.mixc(BARK_D, SKY1, 0.45), 255))
        for k in range(10):
            ss.circle(rng.uniform(-100, 700), rng.uniform(1500, 2100), rng.uniform(140, 260), fill=(*[FOL_D, FOL][k % 2], 255))
        im.alpha_composite(ss.get())
        im = im.filter(ImageFilter.GaussianBlur(24))
        return im
    return cached(key, mk)


def trunk_layer(key, tx):
    def mk():
        ss = SS(W, H, s=1)
        ss.rect(tx, -50, W + 50, H + 50, (*BARK, 255))
        rng = np.random.default_rng(int(tx))
        for k in range(46):  # sulcos da casca
            x = rng.uniform(tx + 20, W + 20); y = rng.uniform(-100, H)
            pts = [(x, y)]
            for j in range(5):
                x += rng.uniform(-14, 14); y += rng.uniform(40, 90)
                pts.append((x, y))
            ss.line(pts, (*BARK_D, 255), rng.uniform(5, 11))
        for k in range(26):
            x = rng.uniform(tx + 30, W); y = rng.uniform(0, H)
            ss.circle(x, y, rng.uniform(14, 40), fill=(*[LICH, LICH_O, BARK_L][k % 3], 230))
        ss.rect(tx, -50, tx + 26, H + 50, (*BARK_D, 255))
        ss.line([(tx, -50), (tx, H + 50)], (*INK, 255), 8)
        return ss.get()
    return cached(key, mk)


def chips(ss, t, hx, hy, f=5.0, n=8, seed=3, scale=1.0):
    """lascas de madeira saindo do ponto da batida."""
    rng = np.random.default_rng(seed)
    base = math.floor(t * f)
    for b in range(3):
        tb = (t * f - (base - b)) / f  # tempo desde a batida
        r2 = np.random.default_rng(abs(seed * 1000 + base - b) + 7)
        for k in range(n):
            vx = -r2.uniform(250, 700) * scale; vy = -r2.uniform(-200, 500) * scale
            px = hx + vx * tb; py = hy + vy * tb + 1400 * tb * tb * scale
            al = int(255 * clamp01(1 - tb / 0.6))
            if al <= 0: continue
            rr = r2.uniform(6, 14) * scale
            ss.oval(px, py, rr * 1.6, rr * 0.7, r2.uniform(0, 180) + 400 * tb, fill=(*WOOD, al), ink=(*INK, al), w=2)


def hook_frame(t, with_bird=True):
    img = forest_bg().copy()
    img.alpha_composite(trunk_layer("trunk_h", TX))
    ss = SS(W, H, s=2)
    x, y, s = TX, 1180, 900
    if with_bird:
        ang = peck_angle(t)
        P = bird(ss, x, y, s, ang=ang)
        hx, hy = P([(0.0, -0.6)])[0]
        # buraco na madeira
        ss.ellipse(TX + 14, 1180 - 0.6 * 900 + 4, 22, 30, fill=(*WOOD_D, 255), ink=(*INK, 255), w=4)
        chips(ss, t, TX - 6, hy)
        k = hit_k(t)
        if k > 0.15:
            for j in range(7):
                a = math.radians(110 + j * 22)
                r0, r1 = 40, 40 + 90 * k
                ss.line([(TX + r0 * math.cos(a), hy + r0 * math.sin(a)), (TX + r1 * math.cos(a), hy + r1 * math.sin(a))], (255, 250, 220, int(255 * k)), 8)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.38)


def hook(ctx, lt):
    sh = 6 * hit_k(lt)
    return A.cam(hook_frame(lt), zoom=1.06, dx=sh, rot=0.6 * math.sin(lt * 0.8), cx=600, cy=760)


# ======================================================================= cena 2: corte do tronco com larvas
def grub(ss, x, y, s, t, alpha=255):
    for k in range(6):
        px = x + (k - 2.5) * s * 0.16; py = y + s * 0.04 * math.sin(t * 4 + k)
        ss.circle(px, py, s * (0.12 - abs(k - 2.5) * 0.012), fill=(*GRUB, alpha), ink=(*INK, alpha), w=3)
    ss.circle(x + 2.9 * s * 0.16, y, s * 0.07, fill=(150, 90, 50, alpha), ink=(*INK, alpha), w=3)


def tree(ctx, lt):
    tl = ctx.wt("larvas")
    u = ease(clamp01((lt - tl + 0.4) / 0.6))
    img = A.vgrad(W, H, [(0, SKY0), (1, SKY1)])
    ss = SS(W, H, s=2)
    # corte do tronco (madeira com anéis)
    E = 300
    ss.rect(E, -40, 1100, H + 40, WOOD)
    for k in range(9):
        xx = 1100 - k * 70
        pts = [(xx + 14 * math.sin(yy / 160 + k), yy) for yy in np.linspace(-40, H + 40, 30)]
        ss.line(pts, WOOD_D, 5)
    ss.rect(E, -40, E + 50, H + 40, BARK_D)
    ss.line([(E, -40), (E, H + 40)], INK, 8)
    # túneis com larvas
    tunnels = [(470, 640, 960, 700), (420, 1080, 860, 1020), (560, 1420, 1040, 1480)]
    for i, (x0, y0, x1, y1) in enumerate(tunnels):
        ss.line([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 30), (x1, y1)], (120, 84, 50), 70)
        gx = lerp(x0, x1, 0.55); gy = lerp(y0, y1, 0.55) + 14
        sc = 1.0 + 0.25 * u * (i == 1)
        grub(ss, gx, gy, 120 * sc, lt + i)
    # buraco do bico avançando até o túnel do meio
    d = lerp(60, 200, ease(clamp01(lt / ctx.dur)))
    ss.poly([(E, 1040), (E + d, 1060), (E, 1080)], fill=(70, 46, 30))
    # o pica-pau pequeno do lado de fora
    bird(ss, E, 1290, 380, ang=peck_angle(lt, 4.0) * 0.6)
    chips(ss, lt, E - 10, 1290 - 0.6 * 380, f=4.0, n=6, seed=7, scale=0.6)
    if u > 0:
        A.arrow(ss, 980, 1820, lerp(980, 660, u), lerp(1820, 1150, u), YEL, w=30)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.0 + 0.06 * ease(clamp01(lt / ctx.dur)), cx=540, cy=1060)


# ======================================================================= cena 3: o tripé
def tail(ctx, lt):
    tp = ctx.wt("pés"); tr = ctx.wt("rabo"); tt = ctx.wt("tripé")
    p = ease(clamp01((lt - tp + 0.2) / 0.4)); r = ease(clamp01((lt - tr + 0.2) / 0.4)); k = ease(clamp01((lt - tt + 0.3) / 0.5))
    img = forest_bg().copy()
    tx = 640
    img.alpha_composite(trunk_layer("trunk_t", tx))
    ss = SS(W, H, s=2)
    x, y, s = tx, 1120, 1000
    P = bird(ss, x, y, s, ang=-6 + 2 * math.sin(lt * 2))
    f1 = P([(0.0, 0.0)])[0]; f2 = P([(0.0, -0.07)])[0]; tl = P([(-0.02, 0.34)])[0]
    if p > 0:
        ss.circle(*f1, 40 * A.back(p), ink=YEL, w=12)
    if r > 0:
        ss.circle(*tl, 46 * A.back(r), ink=YEL, w=12)
    if k > 0:
        apex = (lerp(f1[0], f1[0] - 330, k), lerp(f1[1], f1[1] + 130, k))
        ss.line([f2, apex, tl], (*YEL, int(255 * k)), 14)
        ss.line([f2, tl], (*YEL, int(255 * k)), 14)
        for q in (f2, tl, apex):
            ss.circle(*q, 18, fill=YEL, ink=INK, w=4)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.38), zoom=1.12 + 0.04 * ease(clamp01(lt / ctx.dur)), cx=560, cy=1180)


# ======================================================================= cena 4: corpo inteiro = martelo
def hammer(ctx, lt):
    tc = ctx.wt("corpo"); tm = ctx.wt("martelo")
    c = ease(clamp01((lt - tc + 0.1) / 0.6)); m = clamp01((lt - tm + 0.1) / 0.35)
    img = forest_bg().copy()
    tx = 760
    img.alpha_composite(trunk_layer("trunk_m", tx))
    ss = SS(W, H, s=2)
    x, y, s = tx, 1250, 1000
    f = 2.2
    ang = peck_angle(lt, f)
    # fantasmas do movimento
    for j in range(3, 0, -1):
        bird(ss, x, y, s, ang=peck_angle(lt - j * 0.03, f), alpha=int(60 * c / j), eye=False)
    P = bird(ss, x, y, s, ang=ang)
    # arco do movimento (seta)
    if c > 0:
        arc = [(x + math.sin(math.radians(a)) * 0.62 * s * 1.05 - 0.2 * s * math.cos(math.radians(a)),
                y - math.cos(math.radians(a)) * 0.62 * s * 1.05 - 0.2 * s * math.sin(math.radians(a)))
               for a in np.linspace(-26, -26 + 22 * c, 12)]
        ss.line(arc, (*YEL, 230), 18)
    k = hit_k(lt, f)
    hx, hy = tx, P([(0.0, -0.6)])[0][1]
    if k > 0.1:
        pts = []
        for j in range(16):
            a = j * math.pi / 8; rr = (130 if j % 2 == 0 else 60) * (0.5 + k)
            pts.append((hx - 10 + rr * math.cos(a) * 0.7, hy + rr * math.sin(a)))
        ss.poly(pts, fill=(255, 250, 210, int(230 * k)), ink=(*INK, int(255 * k)), w=5)
    chips(ss, lt, tx - 6, hy, f=f, n=10, seed=11)
    # selo martelo
    if m > 0:
        bx, by = 250, 560
        sc = A.back(m)
        ss.circle(bx, by, 150 * sc, fill=(255, 255, 255, 240), ink=INK, w=8)
        ss.poly([(bx - 20 * sc, by - 20 * sc), (bx + 20 * sc, by - 20 * sc), (bx + 20 * sc, by + 100 * sc), (bx - 20 * sc, by + 100 * sc)], fill=WOOD_D, ink=INK, w=5)
        ss.rrect(bx - 90 * sc, by - 80 * sc, bx + 90 * sc, by - 10 * sc, 12, fill=BEAK, ink=INK, w=6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.38), zoom=1.08, dx=7 * k, cx=620, cy=1000)


# ======================================================================= cena 5: Visão do Bicho (terceira pálpebra)
def bark_close(key="bark_close"):
    def mk():
        im = A.vgrad(W, H, [(0, BARK_L), (1, BARK)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(5)
        for k in range(40):
            x = rng.uniform(-50, W + 50); y = -100
            pts = [(x, y)]
            while y < H + 100:
                x += rng.uniform(-30, 30); y += rng.uniform(80, 160)
                pts.append((x, y))
            ss.line(pts, (*BARK_D, 255), rng.uniform(12, 30))
        for k in range(18):
            ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(40, 110), fill=(*[LICH, LICH_O][k % 2], 220))
        # o buraco no centro
        ss.ellipse(540, 900, 150, 190, fill=(*WOOD, 255), ink=(*BARK_D, 255), w=20)
        ss.ellipse(540, 910, 95, 130, fill=(*WOOD_D, 255))
        ss.ellipse(540, 920, 45, 70, fill=(70, 46, 30, 255))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def vision(ctx, lt):
    f = 3.0
    ph = (lt * f) % 1.0
    k = hit_k(lt, f)
    near = 1.0 - 0.12 * (1 - math.exp(-ph * 9)) if ph < 0.7 else 0.88 + 0.12 * ease((ph - 0.7) / 0.3)
    img = A.cam(bark_close(), zoom=lerp(1.0, 1.25, near), dy=10 * k, cy=900)
    ss = SS(W, H, s=2)
    chips(ss, lt, 540, 940, f=f, n=12, seed=21, scale=1.6)
    # bico na borda de baixo (POV)
    tip_y = lerp(1250, 1000, near)
    ss.poly([(340, H + 40), (540, tip_y), (740, H + 40)], fill=BEAK, ink=INK, w=10)
    ss.line([(540, tip_y + 40), (540, H + 40)], BEAK_L, 10)
    img.alpha_composite(ss.get())
    # terceira pálpebra: véu translúcido varrendo da frente (direita) para trás, fechado na batida
    cover = clamp01(1.0 - ph / 0.35) if ph < 0.35 else 0.0
    pre = clamp01((ph - 0.82) / 0.18)
    cv = max(cover, pre)
    if cv > 0:
        edge = int(lerp(W + 60, -60, ease(cv)))
        veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        vs = SS(W, H, s=1)
        vs.rect(edge, 0, W + 10, H, (214, 232, 255, 190))
        vs.line([(edge, 0), (edge, H)], (255, 255, 255, 230), 18)
        veil.alpha_composite(vs.get())
        veil = veil.filter(ImageFilter.GaussianBlur(10))
        img.alpha_composite(veil)
    return A.vignette(img, 0.55)


# ======================================================================= crânio em raio-X (cenas 6 e 7)
def xr_bg(key="xr"):
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (1, XR1)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 60): ss.line([(k, 0), (k, H)], (70, 110, 190, 40), 2)
        for k in range(0, H, 60): ss.line([(0, k), (W, k)], (70, 110, 190, 40), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def skull(ss, cx, cy, s, sponge=0.0, squash=0.0, alpha=255):
    """crânio de pica-pau em raio-X, bico para +x; sponge = molas/esponja em volta do cérebro."""
    P = P_(cx, cy, s)
    ss.poly(P(A.ell_pts(0, 0, 0.32, 0.27, 0, 40)), fill=(*CYAN, int(alpha * 0.16)), ink=(*CYAN, alpha), w=8)
    ss.poly(P([(0.25, -0.1), (0.95, 0.0), (0.25, 0.1)]), fill=(*CYAN, int(alpha * 0.22)), ink=(*CYAN, alpha), w=8)
    ss.circle(*P([(0.12, -0.03)])[0], s * 0.07, ink=(*CYAN, alpha), w=6)  # órbita do olho
    bx = -0.07 + 0.02 * squash
    ss.poly(P(A.ell_pts(bx, -0.02, 0.15 * (1 - 0.1 * squash), 0.14, 0, 30)), fill=(*PINK, alpha), ink=(*INK, alpha), w=5)
    for j in range(3):
        ss.line(P([(bx - 0.1 + j * 0.06, -0.1), (bx - 0.07 + j * 0.06, 0.0), (bx - 0.1 + j * 0.06, 0.08)]), (200, 100, 130, alpha), 4)
    if sponge > 0:
        for j in range(10):
            a = j * 2 * math.pi / 10
            p0 = (bx + 0.16 * math.cos(a), -0.02 + 0.15 * math.sin(a)); p1 = (0.3 * math.cos(a), 0.25 * math.sin(a))
            pts = []
            for q in range(9):
                u = q / 8
                off = 0.015 * (1 if q % 2 else -1) if 0 < q < 8 else 0
                pts.append((lerp(p0[0], p1[0], u) - off * math.sin(a), lerp(p0[1], p1[1], u) + off * math.cos(a)))
            ss.line(P(pts), (*YEL, int(alpha * sponge)), 5)
    return P


def myth(ctx, lt):
    ta = ctx.wt("amortecia")
    a = ease(clamp01((lt - ta + 0.4) / 0.6))
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    bounce = math.sin(lt * 7) * a
    P = skull(ss, 420, 960, 900, sponge=a, squash=0.6 * max(0, bounce))
    if a > 0:
        ss.text((880, 780), "?", int(260 * A.back(clamp01(a))), "anton", fill=YEL, stroke=8, stroke_fill=INK)
    # golpe chegando no bico
    tip = P([(0.95, 0.0)])[0]
    ss.ellipse(tip[0] + 60, tip[1], 40, 300, fill=(*WOOD, 255), ink=INK, w=6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.04 * ease(clamp01(lt / ctx.dur)), cy=960)


def truth(ctx, lt):
    td = ctx.wt("duro"); tn = ctx.wt("Não"); tf = ctx.wt("força")
    x = clamp01((lt - tn + 0.05) / 0.35); dk = ease(clamp01((lt - td + 0.2) / 0.5)); fk = ease(clamp01((lt - tf + 0.6) / 0.8))
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    P = skull(ss, 380, 960, 860, sponge=1.0 - x)
    # o crânio "endurece": contorno grosso branco
    if dk > 0:
        ss.poly(P(A.ell_pts(0, 0, 0.32, 0.27, 0, 40)), ink=(255, 255, 255, int(255 * dk)), w=16)
    # força amarela passando reto até a madeira
    tip = P([(0.95, 0.0)])[0]
    ss.ellipse(tip[0] + 60, tip[1], 40, 300, fill=(*WOOD, 255), ink=INK, w=6)
    if fk > 0:
        A.arrow(ss, 120, 960, lerp(120, tip[0] + 70, fk), 960, YEL, w=44)
        for j in range(5):
            yy = 960 + (j - 2) * 70
            ss.line([(tip[0] + 70, 960), (tip[0] + 70 + 120 * fk, yy)], (*YEL, 200), 10)
    if x > 0 and x < 1:
        r = 220 * A.back(x)
    else:
        r = 220 * x
    if r > 0:
        ss.line([(380 - r, 960 - r), (380 + r, 960 + r)], (230, 50, 60, 230), 26)
        ss.line([(380 - r, 960 + r), (380 + r, 960 - r)], (230, 50, 60, 230), 26)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.04, dx=5 * math.sin(lt * 40) * fk * (1 - fk), cy=960)


# ======================================================================= cena 8: cérebros em escala
def brain_shape(ss, cx, cy, r, alpha=255, col=PINK):
    ss.poly(A.ell_pts(cx, cy, r, r * 0.78, 0, 48), fill=(*col, alpha), ink=(*INK, alpha), w=max(3, r * 0.03))
    for j in range(7):
        a0 = -2.6 + j * 0.75
        pts = [(cx + r * (0.62 + 0.06 * math.sin(q * 1.3)) * math.cos(a0 + q * 0.1), cy + r * (0.5 + 0.06 * math.sin(q * 1.3)) * math.sin(a0 + q * 0.1)) for q in range(7)]
        ss.line(pts, (200, 100, 130, alpha), max(2, r * 0.03))
    ss.line([(cx - r * 0.9, cy), (cx + r * 0.9, cy - r * 0.05)], (200, 100, 130, alpha), max(2, r * 0.02))


def brain(ctx, lt):
    tc = ctx.wt("cérebro"); tm = ctx.wt("menor")
    c = ease(clamp01((lt - tc + 0.3) / 0.5)); m = ease(clamp01((lt - tm + 0.4) / 0.7))
    img = A.vgrad(W, H, [(0, (232, 246, 240)), (1, (196, 226, 212))])
    ss = SS(W, H, s=2)
    R = 430  # cérebro humano; 700× em volume ≈ 8,9× no tamanho
    r = R / 700 ** (1 / 3)
    hx = lerp(1500, 760, m)
    if m > 0:
        brain_shape(ss, hx, 1050, R)
        ss.text((hx, 1050 - R * 0.95), "HUMANO", 64, "mont-Black", fill=(255, 255, 255), stroke=6, stroke_fill=INK)
    # pica-pau: cérebro pequeno com a cabeça em volta
    bx, by = lerp(540, 250, m), 820
    if c > 0.02:
      ss.circle(bx, by, r * 2.4 * A.back(c), fill=(*BLACK, 255), ink=INK, w=5)
      ss.poly([(bx - r * 1.6, by - r * 1.5), (bx - r * 3.6, by - r * 2.6), (bx - r * 0.4, by - r * 2.3)], fill=RED, ink=INK, w=4)
      ss.poly([(bx + r * 2.0, by - r * 0.4), (bx + r * 5.2, by + r * 0.1), (bx + r * 2.0, by + r * 0.6)], fill=BEAK, ink=INK, w=4)
      brain_shape(ss, bx, by, r * 1.25 * A.back(c))
    ss.text((bx, by + r * 4.6), "PICA-PAU", 54, "mont-Black", fill=(255, 255, 255, int(255 * c)), stroke=5, stroke_fill=INK)
    if m > 0.3:
        ss.text((bx + 20, by - r * 5.2), "×700", int(120 * A.back(clamp01((m - 0.3) / 0.7))), "anton", fill=YEL, stroke=8, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.0 + 0.04 * math.sin(lt * 0.8), cy=1050)


# ======================================================================= cena 9: cabeça humana de perfil
def human(ctx, lt):
    tp = ctx.wt("pancada"); tc = ctx.wt("concussão")
    p = clamp01((lt - tp + 0.05) / 0.3); c = ease(clamp01((lt - tc + 0.3) / 0.6))
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    hit = math.exp(-max(0.0, lt - tp) * 3) if lt >= tp - 0.05 else 0.0
    sh = 30 * hit * math.sin(lt * 50)
    cx, cy = 480 + sh, 980
    # perfil da cabeça (olhando para a direita)
    prof = [(cx - 300, cy - 80), (cx - 260, cy - 300), (cx - 80, cy - 400), (cx + 140, cy - 360), (cx + 260, cy - 200), (cx + 280, cy - 40),
            (cx + 350, cy + 60), (cx + 290, cy + 90), (cx + 300, cy + 170), (cx + 250, cy + 260), (cx + 140, cy + 300),
            (cx + 100, cy + 420), (cx - 150, cy + 420), (cx - 200, cy + 260), (cx - 300, cy + 120)]
    ss.poly(A.spline(prof, n=8), fill=(*CYAN, 40), ink=(*CYAN, 255), w=10)
    bshift = -40 * hit * math.sin(lt * 30)
    col = A.mixc(PINK, (255, 70, 70), c)
    brain_shape(ss, cx - 30 + bshift, cy - 140, 230, col=col)
    if c > 0:
        for j in range(5):
            a = lt * 3 + j * 2 * math.pi / 5
            sx, sy = cx - 30 + 300 * math.cos(a), cy - 420 + 60 * math.sin(a)
            pts = [(sx + (34 if q % 2 == 0 else 14) * math.cos(q * math.pi / 5), sy + (34 if q % 2 == 0 else 14) * math.sin(q * math.pi / 5)) for q in range(10)]
            ss.poly(pts, fill=(*YEL, int(255 * c)), ink=(*INK, int(255 * c)), w=3)
    if p > 0:  # a mesma pancada chegando pela frente
        A.arrow(ss, 1060, cy - 140, lerp(1060, cx + 300, ease(p)), cy - 140, YEL, w=40)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.42), zoom=1.03, cy=960)


# ======================================================================= cena 10: larva de prêmio → volta ao gancho
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.5) / (ctx.dur * 0.45)))
    z = A.cam(hook_frame(tr), zoom=1.06, dx=6 * hit_k(tr), rot=0.6 * math.sin(tr * 0.8), cx=600, cy=760)
    if k >= 1:
        return z
    img = forest_bg().copy()
    img.alpha_composite(trunk_layer("trunk_h", TX))
    ss = SS(W, H, s=2)
    P = bird(ss, TX, 1180, 900, ang=-10 + 3 * math.sin(lt * 3))
    bx, by = P([(0.0, -0.6)])[0]
    grub(ss, bx + 20, by + 30, 60, lt)
    img.alpha_composite(ss.get())
    img = A.cam(A.vignette(img, 0.38), zoom=1.06, cx=600, cy=760)
    return Image.blend(img.convert("RGBA"), z.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_bird=False)
    img.alpha_composite(A.rgrad(560, [(0, (255, 244, 200, 110)), (1, (255, 244, 200, 0))]), (540 - 560, 1000 - 560))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 700)
    ww, hh = int(s * 0.75), int(s * 1.15)
    ss = SS(ww, hh, s=2)
    bird(ss, ww * 0.62, hh * 0.68, s, ang=-6)
    return ss.get()
