"""Dia 32A — "E se você fosse um bicho-da-seda?" (formato CURTO; paleta: amanhecer lilás-rosado → damasco, folhas de
amoreira verde-oliva-limão, lagarta branco-pérola com marcas cinza-café, seda dourada; Visão do Bicho em cinza borrado
com plumas de cheiro verde-limão; raio-X azul-petróleo com as glândulas de seda douradas e o ar em verde; casulo
creme-dourado com céu passando de dia para noite; final com tecido de seda carmim e carretel de madeira).

Cenas: hook (a lagarta erguida na borda da folha, um fio dourado saindo da boca em laços enormes que sobem pela tela),
eat (close de lado comendo a folha: a borda some em mordidas, contador de dias), vision (Visão do Bicho: mundo cinza e
borrado, só as plumas de cheiro da amoreira em verde chegando nas antenas), gland (raio-X: duas glândulas com a seda
líquida correndo para a boca), pull (a gota na boca: o ar não seca — X — e, puxada, vira fio), eight (de frente: a
cabeça desenhando um 8, o rastro dourado ficando no ar), cocoon (o casulo fechando em 3 dias, céu dia/noite), silk
(o fio saindo do casulo para o carretel e virando tecido carmim, 5 mil anos), loop (a mariposa branca batendo as asas
sem sair do chão → volta ao início).
Fatos: Tanaka et al. 2009 (cis-jasmona); FAO (fio de 600–1.500 m); Laity & Holland 2016 (endurece esticada, no canal);
FAPESP (3 dias tecendo); Max Planck 2013 (mariposa domesticada não voa).
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (176, 150, 214); SKY1 = (246, 186, 170); SKY2 = (255, 214, 160)
LEAF = (120, 168, 52); LEAF_D = (78, 124, 34); LEAF_L = (176, 210, 90); VEIN = (200, 228, 130)
WORM = (242, 238, 226); WORM_D = (204, 198, 186); MARK = (120, 100, 84); HEAD = (214, 206, 196)
SILK = (255, 206, 80); SILK_L = (255, 238, 170); COCO = (250, 232, 178)
XR0 = (8, 36, 48); XR1 = (18, 70, 86); AIR = (90, 230, 140); LIME = (190, 255, 70)
CRIM = (176, 24, 48); CRIM_L = (222, 60, 76); WOOD = (150, 96, 52); NIGHT = (30, 34, 84)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= lagarta de lado (cabeça para +x)
def worm(ss, x, y, s, t=0.0, flip=1, rot=0.0, rear=0.0, crawl=1.0, chew=0.0, eye=True):
    """origem = cauda no chão. rear 0..1 ergue a parte da frente. Devolve (boca_x, boca_y)."""
    n = 11; L = 0.3
    pts = [(0.0, 0.0)]; a = 0.0
    for i in range(1, n):
        a = 0.06 * crawl * math.sin(t * 5 - i * 0.9)
        if i >= 6: a -= rear * 0.33 * (i - 5)
        px, py = pts[-1]
        pts.append((px + L * math.cos(a), py + L * math.sin(a)))
    head_a = a
    P = lambda q: A.xf(q, x, y, s, rot, flip)
    rad = [0.2, 0.24, 0.28, 0.31, 0.32, 0.32, 0.31, 0.3, 0.28, 0.26, 0.24]
    iw = max(2, s * 0.025)
    # patinhas (falsas patas embaixo do meio, patas verdadeiras perto da cabeça)
    for i in (2, 3, 4, 5, 9):
        bx, by = pts[i]
        ft = 0.04 * math.sin(t * 5 - i * 0.9)
        ss.ellipse(*P([(bx, by + rad[i] * 0.9 + ft)])[0], s * 0.07, s * 0.06, fill=WORM_D, ink=INK, w=iw * 0.6)
    # chifrinho da cauda
    ss.line(P([(pts[1][0], pts[1][1] - 0.18), (pts[0][0] - 0.05, pts[0][1] - 0.38)]), INK, max(3, s * 0.05))
    ss.line(P([(pts[1][0], pts[1][1] - 0.18), (pts[0][0] - 0.05, pts[0][1] - 0.38)]), MARK, max(2, s * 0.03))
    for i in range(n):
        cx, cy = P([pts[i]])[0]
        ss.circle(cx, cy, rad[i] * s, fill=WORM, ink=INK, w=iw)
        sx, sy = P([(pts[i][0] - 0.03, pts[i][1] + 0.08)])[0]
        ss.circle(sx, sy, rad[i] * s * 0.7, fill=(*WORM_D, 70))
        hx, hy = P([(pts[i][0] + 0.02, pts[i][1] - rad[i] * 0.45)])[0]
        ss.circle(hx, hy, rad[i] * s * 0.32, fill=(255, 255, 255, 150))
    # marcas em lua crescente (2º e 5º segmentos do tórax/abdômen)
    for i in (7, 4):
        mx, my = P([(pts[i][0], pts[i][1] - rad[i] * 0.35)])[0]
        ss.oval(mx, my, s * 0.12, s * 0.05, math.radians(rot) * flip, fill=MARK)
    # cabeça
    hx, hy = pts[-1][0] + 0.2 * math.cos(head_a), pts[-1][1] + 0.2 * math.sin(head_a)
    cb = chew * 0.03 * math.sin(t * 22)
    hc = P([(hx, hy + cb)])[0]
    ss.circle(*hc, s * 0.2, fill=HEAD, ink=INK, w=iw)
    if eye:
        ex, ey = P([(hx + 0.02, hy - 0.05 + cb)])[0]
        ss.circle(ex, ey, s * 0.095, fill=(255, 255, 255), ink=INK, w=iw * 0.7)
        px, py = P([(hx + 0.05, hy - 0.04 + cb)])[0]
        ss.circle(px, py, s * 0.055, fill=INK)
        gx, gy = P([(hx + 0.035, hy - 0.08 + cb)])[0]
        ss.circle(gx, gy, s * 0.02, fill=(255, 255, 255))
    mouth = P([(hx + 0.18 * math.cos(head_a + 0.6), hy + 0.18 * math.sin(head_a + 0.6) + cb)])[0]
    ss.circle(*mouth, s * 0.04, fill=MARK)
    # anteninhas
    for d in (-0.3, 0.1):
        a0 = head_a - 0.9 + d
        ss.line(P([(hx + 0.15 * math.cos(a0), hy + 0.15 * math.sin(a0)),
                   (hx + 0.26 * math.cos(a0), hy + 0.26 * math.sin(a0))]), INK, max(2, s * 0.025))
    return mouth


# ======================================================================= lagarta de frente (cabeça move em 8)
def worm_front(ss, x, y, s, t=0.0, dx=0.0, dy=0.0, look=0.0):
    """origem = base do corpo. (dx, dy) = deslocamento da cabeça em unidades de s. Devolve a boca."""
    n = 6; iw = max(3, s * 0.03)
    hx, hy = x + dx * s, y - 2.2 * s + dy * s
    cs = []
    for k in range(n):
        u = k / (n - 1)
        cx = lerp(x, hx, u ** 1.6); cy = lerp(y, hy + 0.35 * s, u)
        r = s * lerp(0.62, 0.42, u)
        cs.append((cx, cy, r))
    for k, (cx, cy, r) in enumerate(cs[:3]):
        for sg in (-1, 1):
            ss.ellipse(cx + sg * r * 0.95, cy + r * 0.45, r * 0.18, r * 0.14, fill=WORM_D, ink=INK, w=iw * 0.6)
    for k, (cx, cy, r) in enumerate(cs):
        ss.circle(cx, cy, r, fill=WORM, ink=INK, w=iw)
        ss.circle(cx - r * 0.3, cy - r * 0.3, r * 0.3, fill=(255, 255, 255, 140))
        if k in (1, 3):
            for sg in (-1, 1):
                ss.oval(cx + sg * r * 0.42, cy - r * 0.35, r * 0.2, r * 0.09, sg * 0.5, fill=MARK)
    hr = s * 0.48
    ss.circle(hx, hy, hr, fill=HEAD, ink=INK, w=iw)
    for sg in (-1, 1):
        a0 = -math.pi / 2 + sg * 0.55
        ss.line([(hx + hr * 0.85 * math.cos(a0), hy + hr * 0.85 * math.sin(a0)),
                 (hx + hr * 1.25 * math.cos(a0), hy + hr * 1.25 * math.sin(a0))], INK, max(3, s * 0.05))
        ex, ey = hx + sg * hr * 0.42, hy - hr * 0.12
        ss.circle(ex, ey, hr * 0.33, fill=(255, 255, 255), ink=INK, w=iw * 0.8)
        ss.circle(ex + hr * 0.08 * look, ey + hr * 0.04, hr * 0.19, fill=INK)
        ss.circle(ex + hr * 0.08 * look - hr * 0.07, ey - hr * 0.06, hr * 0.07, fill=(255, 255, 255))
    ss.ellipse(hx, hy + hr * 0.45, hr * 0.28, hr * 0.12, fill=MARK)
    return (hx, hy + hr * 0.55)


# ======================================================================= folha de amoreira
def leaf(ss, x, y, s, rot=0.0, bite=0.0, col=LEAF, seed=0):
    """folha em forma de coração, borda serrilhada; bite 0..1 come a borda da direita em mordidas."""
    pts = []
    for k in range(120):
        a = 2 * math.pi * k / 120
        r = 1.0 - 0.32 * abs(math.sin(a / 2)) ** 6 + 0.04 * (k % 4 == 0)
        r *= 1.0 + 0.25 * math.cos(a)
        px, py = r * math.cos(a), 0.8 * r * math.sin(a)
        if bite > 0 and -1.2 < a - 0.0 < 1.2 or (bite > 0 and a > 2 * math.pi - 1.2):
            aa = a if a < math.pi else a - 2 * math.pi
            w = max(0.0, 1 - abs(aa) / 1.2)
            dep = bite * 0.55 * w * (0.7 + 0.3 * abs(math.sin(aa * 9)))
            px *= 1 - dep; py *= 1 - dep * 0.3
        pts.append((px, py))
    P = A.xf(pts, x, y, s, rot, 1)
    ss.poly(P, fill=col, ink=INK, w=max(3, s * 0.015))
    ss.line(A.xf([(-1.0, 0), (1.0 - 0.6 * bite, 0)], x, y, s, rot, 1), VEIN, max(3, s * 0.02))
    for k in range(-2, 3):
        if k == 0: continue
        for sg in (-1, 1):
            bx = 0.25 * k
            if bx > 0.9 - 0.7 * bite: continue
            ss.line(A.xf([(bx, 0), (bx + 0.25, sg * 0.45)], x, y, s, rot, 1), VEIN, max(2, s * 0.012))


def thread(ss, pts, w=8, col=SILK):
    ss.line(pts, INK, w + 5)
    ss.line(pts, col, w)
    ss.line(pts, (*SILK_L, 200), max(2, w * 0.35))


# ======================================================================= fundos
def dawn_bg(key="dawn"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (1, SKY2)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(32)
        for k in range(20):
            leaf(ss, rng.uniform(-80, W + 80), rng.uniform(200, H), rng.uniform(110, 220), rng.uniform(-60, 60),
                 col=LEAF_D if k % 2 else LEAF)
        im.alpha_composite(ss.get())
        im = im.filter(ImageFilter.GaussianBlur(14))
        im.alpha_composite(A.rgrad(700, [(0, (255, 240, 200, 120)), (1, (255, 240, 200, 0))], w=W, h=H, cx=760, cy=380))
        return im
    return cached(key, mk).copy()


def xray_bg(key="xray"):
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (0.5, XR1), (1, XR0)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 90): ss.line([(k, 0), (k, H)], (60, 140, 160, 50), 2)
        for k in range(0, H, 90): ss.line([(0, k), (W, k)], (60, 140, 160, 50), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def crim_bg(key="crim"):
    def mk():
        im = A.vgrad(W, H, [(0, (90, 10, 26)), (0.6, CRIM), (1, (70, 8, 20))])
        ss = SS(W, H, s=1)
        for k in range(14):
            yy = 120 * k
            ss.line(A.spline([(-50, yy), (300, yy + 40), (700, yy - 30), (W + 50, yy + 20)], n=8, closed=False),
                    (255, 120, 120, 30), 30)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


# ======================================================================= cena 1: gancho (fio em laços)
def hook_frame(t, with_worm=True):
    img = dawn_bg()
    ss = SS(W, H, s=2)
    leaf(ss, 480, 1640, 520, rot=-8, col=LEAF)
    if with_worm:
        mouth = worm(ss, 160, 1560, 230, t=t, rear=0.85, crawl=0.6)
    else:
        mouth = (560, 1180)
    mx, my = mouth
    pts = []
    for k in range(90):
        v = k / 89
        sw = 1 - math.exp(-v * 4)
        pts.append((mx + 330 * sw * math.sin(v * 9 + t * 1.6) + 80 * v, my - v * 1080 - 40 * math.sin(v * 9 + t * 1.6)))
    thread(ss, pts, w=12)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.35)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=5 * math.sin(lt * 1.5))


# ======================================================================= cena 2: comendo amoreira
def eat(ctx, lt):
    img = dawn_bg()
    ss = SS(W, H, s=2)
    b = clamp01(lt / max(1.0, ctx.dur))
    leaf(ss, 760, 1300, 560, rot=180, bite=0.15 + 0.7 * b)
    worm(ss, -260, 1600, 330, t=lt, rear=0.55, crawl=0.4, chew=1.0)
    rng = np.random.default_rng(int(lt * 6))
    for k in range(5):
        cx, cy = 400 + rng.uniform(-60, 80), 1420 + rng.uniform(0, 250)
        ss.circle(cx, cy + (lt * 300 % 200), 10, fill=LEAF_L, ink=INK, w=2)
    day = 1 + int(27 * ease(b))
    ss.rrect(700, 500, 1000, 720, 30, fill=(255, 255, 255, 235), ink=INK, w=6)
    ss.rrect(700, 500, 1000, 560, 30, fill=CRIM_L)
    ss.text((850, 650), f"DIA {day}", 76, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.03 + 0.04 * b, cx=500, cy=1350)


# ======================================================================= cena 3: Visão do Bicho (cheiro)
def vision(ctx, lt):
    base = dawn_bg().filter(ImageFilter.GaussianBlur(18))
    base = ImageEnhance.Color(base).enhance(0.05)
    base = ImageEnhance.Brightness(base).enhance(0.55)
    img = base.convert("RGBA")
    ss = SS(W, H, s=2)
    tc = ctx.wt("cheiro")
    g = ease(clamp01((lt - tc + 0.8) / 0.8))
    # folha de amoreira lá longe (só um borrão que acende)
    lx, ly = 820, 520
    gl = A.rgrad(260, [(0, (*LIME, int(80 + 150 * g))), (1, (*LIME, 0))])
    img.alpha_composite(gl, (lx - 260, ly - 260))
    leaf(ss, lx, ly, 120, rot=20, col=A.mixc((120, 120, 120), LIME, g))
    # plumas de cheiro
    for k in range(5):
        ph = lt * 1.4 + k * 1.3
        pts = []
        for i in range(40):
            v = i / 39
            x = lerp(lx, 540 + (k - 2) * 70, v) + 70 * math.sin(v * 7 + ph) * v
            y = lerp(ly, 1700, v)
            pts.append((x, y))
        ss.line(pts, (*LIME, int(70 + 120 * (0.5 + 0.5 * math.sin(ph)))), 22 + 6 * k % 3)
    # pontas das antenas na borda de baixo
    for sg in (-1, 1):
        wob = 10 * math.sin(lt * 3 + sg)
        ss.line([(540 + sg * 200, H + 40), (540 + sg * 260 + wob, 1700)], INK, 34)
        ss.line([(540 + sg * 200, H + 40), (540 + sg * 260 + wob, 1700)], HEAD, 22)
        ss.circle(540 + sg * 260 + wob, 1700, 22, fill=A.mixc(HEAD, LIME, g), ink=INK, w=5)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.6), zoom=1.02 + 0.04 * g)


# ======================================================================= cena 4: raio-X das glândulas
def gland(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    tl = ctx.wt("líquida")
    u = ease(clamp01(lt / 0.8)); f = ease(clamp01((lt - tl + 0.6) / 0.6))
    # contorno translúcido da lagarta
    lay = SS(W, H, s=2)
    mouth = worm(lay, -40, 1400, 270, t=lt, rear=0.0, crawl=0.3, eye=False)
    im2 = lay.get()
    a = np.array(im2); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a))
    # duas glândulas (tubos) indo para a boca
    for k, off in enumerate((-28, 28)):
        pts = A.spline([(220, 1400 + off), (420, 1400 + off * 1.3 + 12 * math.sin(lt * 3)), (640, 1400 + off),
                        (840, 1400 + off * 0.5), mouth], n=10, closed=False)
        ss.line(pts, (*SILK, int(120 + 135 * u)), 34 - 6 * k)
        ss.line(pts, (*SILK_L, int(160 * u)), 16)
        # gotas correndo para a boca
        for j in range(8):
            v = ((lt * 0.5 + j / 8 + k * 0.06) % 1.0)
            i = int(v * (len(pts) - 1))
            ss.circle(*pts[i], 16, fill=(255, 255, 255, int(220 * f)))
    if f > 0:
        A.paste_c(img, A.sticker("FIBROÍNA + SERICINA", size=52, fg=INK, bg=SILK_L), 540, 820, alpha=f)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.0 + 0.05 * u)


# ======================================================================= cena 5: puxou, virou fio
def pull(ctx, lt):
    img = dawn_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (60, 40, 90, 90)))
    ss = SS(W, H, s=2)
    ta = ctx.wt("ar"); tp = ctx.wt("puxo")
    x_in = ease(clamp01((lt - ta) / 0.3)) * (1 - clamp01((lt - tp + 0.3) / 0.3))
    p = ease(clamp01((lt - tp + 0.25) / 0.7))
    mouth = worm(ss, -620, 1800, 520, t=lt, rear=0.6, crawl=0.2)
    mx, my = mouth
    # vento verde passando (o ar não endurece a seda)
    for k in range(4):
        y0 = 560 + 110 * k
        xx = (lt * 700 + k * 260) % (W + 600) - 300
        ss.line(A.spline([(xx - 260, y0), (xx - 120, y0 - 20), (xx, y0)], n=6, closed=False), (*AIR, 160), 10)
    # gota → fio
    drop = 70 * (1 - p) + 18
    ex = lerp(mx + 40, W + 80, p)
    if p > 0:
        thread(ss, [(mx, my), (lerp(mx, ex, 0.5), my - 10 * math.sin(lt * 6) * (1 - p)), (ex, my)], w=lerp(30, 9, p))
    ss.circle(mx + 30, my, drop, fill=(*SILK, 230), ink=INK, w=5)
    ss.circle(mx + 30 - drop * 0.3, my - drop * 0.3, drop * 0.3, fill=(255, 255, 255, 180))
    if x_in > 0:
        al = int(255 * x_in)
        ss.line([(600, 560), (900, 860)], (230, 40, 40, al), 34)
        ss.line([(900, 560), (600, 860)], (230, 40, 40, al), 34)
        ss.text((750, 960), "SECAR NO AR", 70, "anton", fill=(255, 255, 255, al), stroke=7)
    if p > 0.2:
        A.arrow(ss, 520, my + 180, 940, my + 180, SILK, w=30)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.05 * p, dx=-20 * p)


# ======================================================================= cena 6: cabeça em 8
def eight(ctx, lt):
    img = dawn_bg()
    ss = SS(W, H, s=2)
    s = 260
    bx, by = 540, 2000
    trail = []
    for i in range(70):
        tt = lt - i * 0.03
        if tt < 0: break
        trail.append((bx + 0.9 * s * math.sin(tt * 2.6), by - 2.2 * s + 0.45 * s * math.sin(tt * 5.2) + 0.55 * s))
    if len(trail) > 2:
        thread(ss, trail, w=10)
    dx = 0.9 * math.sin(lt * 2.6); dy = 0.45 * math.sin(lt * 5.2)
    worm_front(ss, bx, by, s, t=lt, dx=dx, dy=dy, look=-dx)
    to = ctx.wt("oito")
    k = ease(clamp01((lt - to + 0.2) / 0.4))
    if k > 0:
        ss.text((540, 560), "8", int(300 * (0.6 + 0.4 * k)), "anton", fill=(*SILK, int(255 * k)), stroke=12)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.03 + 0.02 * math.sin(lt))


# ======================================================================= cena 7: casulo em 3 dias
def cocoon_shape(ss, x, y, s, prog, t=0.0, seed=7):
    """prog 0..1: fios vão cobrindo; o casulo fica opaco."""
    rng = np.random.default_rng(seed)
    nth = int(10 + 220 * prog)
    ss.ellipse(x, y, s * 0.62, s, fill=(*COCO, int(255 * clamp01(prog * 1.3 - 0.3))), ink=(*INK, int(255 * prog)),
               w=max(3, s * 0.02))
    for k in range(nth):
        a0 = rng.uniform(0, 2 * math.pi); da = rng.uniform(0.6, 1.6)
        rx, ry = s * rng.uniform(0.3, 0.6), s * rng.uniform(0.6, 0.98)
        pts = A.ell_pts(x, y, rx, ry, rng.uniform(-0.3, 0.3), n=12, a0=a0, a1=a0 + da)
        ss.line(pts, (*SILK, 160), 4)


def cocoon(ctx, lt):
    b = clamp01(lt / max(1.0, ctx.dur))
    day = 0.5 - 0.5 * math.cos(b * 2 * math.pi * 3)
    img = A.vgrad(W, H, [(0, A.mixc(SKY0, NIGHT, day)), (1, A.mixc(SKY2, (60, 50, 110), day))])
    ss = SS(W, H, s=2)
    # sol/lua
    ang = b * 2 * math.pi * 3
    sx, sy = 540 + 380 * math.cos(ang + math.pi), 600 + 260 * math.sin(ang + math.pi)
    ss.circle(sx, sy, 70, fill=(255, 230, 150) if day < 0.5 else (230, 230, 255))
    ss.line([(140, 520), (940, 520)], WOOD, 26)
    ss.line([(540, 520), (540, 800)], (*SILK, 200), 6)
    if b < 0.7:
        worm(ss, 470, 1150, 170, t=lt * 3, rear=0.9, crawl=1.0, rot=-80)
    cocoon_shape(ss, 540, 1080, 300, ease(b))
    nd = 1 + min(2, int(b * 3))
    ss.rrect(330, 1500, 750, 1680, 40, fill=(255, 255, 255, 235), ink=INK, w=6)
    ss.text((540, 1592), f"DIA {nd} DE 3", 82, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.05 * b)


# ======================================================================= cena 8: carretel e tecido
def silk(ctx, lt):
    img = crim_bg()
    ss = SS(W, H, s=2)
    ta = ctx.wt("anos")
    u = ease(clamp01((lt - ta + 0.4) / 0.5))
    # casulo à esquerda, fio para o carretel à direita
    cocoon_shape(ss, 230, 820, 150, 1.0)
    rx, ry, rr = 800, 760, 190
    thread(ss, [(300, 780), (550, 740 + 10 * math.sin(lt * 4)), (rx - rr * 0.2, ry - rr + 20)], w=6)
    ss.circle(rx, ry, rr, fill=WOOD, ink=INK, w=8)
    ss.circle(rx, ry, rr * 0.78, fill=(*SILK, 240), ink=INK, w=5)
    for k in range(6):
        a = lt * 3 + k * math.pi / 3
        ss.line([(rx, ry), (rx + rr * math.cos(a), ry + rr * math.sin(a))], (110, 66, 30), 12)
    ss.circle(rx, ry, 30, fill=WOOD, ink=INK, w=5)
    # tecido carmim ondulando embaixo
    wave = []
    for i in range(30):
        v = i / 29
        wave.append((lerp(-40, W + 40, v), 1380 + 40 * math.sin(v * 8 + lt * 3)))
    ss.poly(wave + [(W + 40, H + 40), (-40, H + 40)], fill=CRIM_L, ink=INK, w=6)
    for j in range(4):
        sh = [(x, y + 90 * (j + 1)) for x, y in wave]
        ss.line(sh, (255, 170, 170, 90), 10)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.03 * math.sin(lt))


# ======================================================================= cena 9: mariposa que não voa → início
def moth(ss, x, y, s, t=0.0):
    flap = 0.5 + 0.5 * math.sin(t * 16)
    for sg in (-1, 1):
        wp = [(0, -0.1), (sg * (0.7 + 0.15 * flap), -0.6 - 0.3 * flap), (sg * 0.95, -0.15), (sg * 0.45, 0.25)]
        ss.poly([(x + px * s, y + py * s) for px, py in A.spline(wp, n=6)], fill=(250, 246, 236), ink=INK, w=5)
        ss.line([(x + sg * 0.2 * s, y - 0.2 * s), (x + sg * 0.75 * s, y - 0.4 * s)], (*MARK, 120), 5)
    ss.ellipse(x, y + 0.25 * s, 0.26 * s, 0.55 * s, fill=(250, 248, 240), ink=INK, w=5)
    for k in range(4):
        ss.line([(x - 0.22 * s, y + (0.1 + 0.15 * k) * s), (x + 0.22 * s, y + (0.1 + 0.15 * k) * s)], (*WORM_D, 200), 4)
    ss.circle(x, y - 0.25 * s, 0.2 * s, fill=(250, 248, 240), ink=INK, w=5)
    for sg in (-1, 1):
        ss.circle(x + sg * 0.1 * s, y - 0.27 * s, 0.06 * s, fill=INK)
        base = (x + sg * 0.06 * s, y - 0.42 * s); tip = (x + sg * 0.35 * s, y - 0.75 * s)
        ss.line([base, tip], INK, 5)
        for k in range(6):
            v = (k + 1) / 7
            px, py = lerp(base[0], tip[0], v), lerp(base[1], tip[1], v)
            ss.line([(px, py), (px + sg * 0.08 * s, py + 0.02 * s)], INK, 3)


def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.62) / (ctx.dur * 0.34)))
    base = hook_frame(tr)
    if k < 1:
        bg = dawn_bg()
        ss = SS(W, H, s=2)
        leaf(ss, 540, 1700, 560, rot=0)
        hop = 18 * abs(math.sin(lt * 8))
        moth(ss, 540, 1350 - hop, 300, t=lt)
        tv = ctx.wt("voa")
        u = ease(clamp01((lt - tv + 0.3) / 0.4))
        if u > 0:
            ss.rrect(250, 560, 830, 730, 40, fill=(255, 255, 255, int(235 * u)), ink=(*INK, int(255 * u)), w=6)
            ss.text((540, 645), "NÃO VOA", 110, "anton", fill=(*CRIM, int(255 * u)))
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.35), base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.0, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=5 * math.sin(tr * 1.5) * k)


# ======================================================================= capa
def cover_bg(cv):
    return hook_frame(0.4, with_worm=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.36
    ss = SS(int(s * 2.6), int(s * 3.9), s=2)
    worm_front(ss, s * 1.3, s * 3.15, s, t=0.0, dx=0.15, dy=0.0, look=0.3)
    return ss.get()
