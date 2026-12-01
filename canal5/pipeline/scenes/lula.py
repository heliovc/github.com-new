"""Dia 9A — "E se você fosse uma lula-gigante com o maior olho do mundo?" (formato CURTO; paleta: abismo tinta-índigo
quase preto, lula carmim com manchas vinho, olho prata-dourado, plâncton ciano-elétrico, cachalote cinza-ardósia).

Cenas: hook (close no olho gigante, a pupila respirando, braços balançando na borda), human (olho humano × olho da lula ×
bola de futebol, régua), deep (a luz some na descida: régua de profundidade até 700 m), pupil (raio-X: luz entrando pela
pupila de 9 cm × pupila humana), vision (Visão do Bicho: o breu humano × o olho da lula juntando a luz fraquinha — pontos
azuis aparecem), plankton (o cachalote nadando e o plâncton acendendo em volta), whale (régua de 120 m entre a lula e o
contorno brilhante do cachalote), escape (a lula dispara a jato para o escuro), loop (volta ao close do olho).
Nada de perigo provocado por gente: é a natureza (o cachalote é o predador natural).
Fatos: Nilsson et al. 2012 (Current Biology) e 2013 (BMC Evol. Biol.).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

ABY0 = (6, 8, 26); ABY1 = (14, 18, 52); ABY2 = (26, 30, 80)
RED = (196, 38, 58); RED_D = (128, 20, 44); RED_L = (236, 96, 100); SPOT = (110, 16, 40)
IRIS = (210, 190, 120); IRIS_D = (150, 120, 60); SILVER = (220, 226, 236)
CYAN = (80, 240, 255); CYAN_D = (30, 150, 210)
WHALE = (70, 80, 96); WHALE_D = (44, 50, 64); WHALE_L = (110, 120, 136)
YEL = (255, 222, 40)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def abyss(seed=0, top=ABY1):
    def mk():
        return A.vgrad(W, H, [(0, top), (0.55, ABY1), (1, ABY0)])
    return cached(("abyss", top), mk).copy()


def snow(img, t, n=70, seed=1, a=120, speed=40, size=3.0):
    """neve marinha caindo devagar"""
    rng = np.random.default_rng(seed)
    xs = rng.uniform(0, W, n); ys = rng.uniform(0, H, n); rs = rng.uniform(0.6, 1.4, n)
    ss = SS(W, H, s=1)
    for x, y, r in zip(xs, ys, rs):
        yy = (y + t * speed * r) % H; xx = x + 14 * math.sin(t * 0.7 + y)
        ss.circle(xx, yy, size * r, fill=(200, 210, 240, int(a * r / 1.4)))
    img.alpha_composite(ss.get())


# ======================================================================= o olho e a lula
def big_eye(ss, cx, cy, R, pupil=0.45, t=0.0, look=(0, 0)):
    """olho da lula visto de lado (R = raio do globo)"""
    ss.circle(cx, cy, R * 1.12, fill=RED_D)
    ss.circle(cx, cy, R, fill=SILVER, ink=INK, w=max(3, R * 0.02))
    lx, ly = look
    ix, iy = cx + lx * R * 0.12, cy + ly * R * 0.12
    ss.circle(ix, iy, R * 0.78, fill=IRIS, ink=IRIS_D, w=max(2, R * 0.03))
    for k in range(28):  # estrias da íris
        a = 2 * math.pi * k / 28
        ss.line([(ix + math.cos(a) * R * 0.5, iy + math.sin(a) * R * 0.5),
                 (ix + math.cos(a) * R * 0.74, iy + math.sin(a) * R * 0.74)], (*IRIS_D, 140), max(1, R * 0.015))
    pr = R * pupil
    ss.circle(ix, iy, pr, fill=(4, 4, 12))
    ss.circle(ix - pr * 0.35, iy - pr * 0.4, pr * 0.22, fill=(255, 255, 255, 230))
    ss.circle(ix + pr * 0.3, iy + pr * 0.35, pr * 0.08, fill=(255, 255, 255, 160))


def squid(ss, x, y, s, t=0.0, ang=0.0, eye=1.0, alpha=255, arms=True, reach=1.0):
    """lula-gigante de lado, cabeça para a esquerda; origem = olho; s = escala (manto ~ 3s)"""
    a = alpha; iw = max(2, s * 0.03)
    def P(pts): return A.xf(pts, x, y, s, ang)
    # manto (para a direita) e nadadeiras na ponta
    ss.poly(P(A.spline([(0.1, -0.45), (1.2, -0.5), (2.4, -0.32), (3.2, -0.08), (3.35, 0.0), (3.2, 0.08), (2.4, 0.32),
                        (1.2, 0.5), (0.1, 0.45)], n=8)), fill=(*RED, a), ink=(*INK, a), w=iw)
    fl = 0.12 * math.sin(t * 3)
    ss.poly(P([(2.6, -0.25), (3.0, -0.75 - fl), (3.45, -0.05), (3.0, 0.75 + fl), (2.6, 0.25)]), fill=(*RED_L, a), ink=(*INK, a), w=iw)
    rng = np.random.default_rng(5)
    for k in range(14):
        px, py = rng.uniform(0.4, 2.8), rng.uniform(-0.3, 0.3)
        ss.circle(*P([(px, py)])[0], s * rng.uniform(0.03, 0.07), fill=(*SPOT, int(a * 0.7)))
    # cabeça
    ss.poly(P(A.spline([(-0.45, -0.38), (0.3, -0.5), (0.35, 0.5), (-0.45, 0.38), (-0.6, 0.0)], n=6)), fill=(*RED_L, a), ink=(*INK, a), w=iw)
    # braços (8) + 2 tentáculos longos, ondulando para a esquerda
    if arms:
        for k in range(10):
            longk = k in (3, 6)
            L = (3.6 if longk else 1.9) * reach
            yo = -0.3 + 0.6 * k / 9
            pts = []
            for j in range(12):
                u = j / 11
                xx = -0.55 - L * u
                yy = yo * (1 + 0.6 * u) + 0.22 * u * math.sin(t * 2.2 + k * 0.9 + u * 4)
                pts.append((xx, yy))
            ww = s * (0.07 if not longk else 0.045)
            ss.line(P(pts), (*(RED if k % 2 else RED_D), a), max(2, ww))
            if longk:
                ss.oval(*P([pts[-1]])[0], s * 0.16, s * 0.07, math.radians(ang), fill=(*RED, a))
    ex, ey = P([(0.0, 0.0)])[0]
    big_eye(ss, ex, ey, s * 0.3 * eye, pupil=0.5, t=t)


# ======================================================================= cena 1: close no olho
EX, EY = 540, 1060


def hook_frame(t, show=True):
    img = abyss()
    if show:
        ss = SS(W, H, s=2)
        # pele do manto em volta
        ss.poly(A.spline([(-100, 520), (500, 470), (1180, 560), (1180, 1640), (500, 1700), (-100, 1600)], n=8), fill=RED_D)
        rng = np.random.default_rng(9)
        for k in range(40):
            ss.circle(rng.uniform(-50, 1130), rng.uniform(520, 1650), rng.uniform(10, 34), fill=(*SPOT, 150))
        pulse = 0.46 + 0.05 * math.sin(t * 1.6)
        big_eye(ss, EX, EY, 400, pupil=pulse, t=t, look=(math.sin(t * 0.5) * 0.4, math.cos(t * 0.4) * 0.2))
        # braços na borda de baixo (POV)
        for k in range(5):
            bx = 120 + k * 210
            pts = [(bx + 40 * math.sin(t * 2 + k + j * 0.6), 1980 - j * 40) for j in range(8)]
            ss.line(pts, RED if k % 2 else RED_L, 70 - k * 3)
        img.alpha_composite(ss.get())
        # régua de 27 cm
        ss = SS(W, H, s=2)
        ss.line([(140, 620), (940, 620)], (255, 255, 255), 7)
        for xx in (140, 940): ss.line([(xx, 595), (xx, 645)], (255, 255, 255), 7)
        ss.text((540, 570), "27 cm", 64, "anton", fill=(255, 255, 255), stroke=7)
        img.alpha_composite(ss.get())
    snow(img, t, a=90)
    return A.vignette(img, 0.45)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.06 + 0.02 * math.sin(lt * 0.8), dx=10 * math.sin(lt * 0.6), rot=0.5 * math.sin(lt * 0.5))


# ======================================================================= cena 2: olho humano × lula × bola
def human(ctx, lt):
    img = abyss(top=ABY2)
    snow(img, lt + 5, a=70)
    tb = ctx.wt("bola")
    ss = SS(W, H, s=2)
    # olho da lula gigante (entra crescendo)
    u = ease(clamp01(lt / 0.7))
    big_eye(ss, 540, 1050, 380 * u, pupil=0.45, t=lt)
    # olho humano minúsculo
    hx, hy = 540, 560
    ss.ellipse(hx, hy, 70, 40, fill=(250, 246, 240), ink=INK, w=4)
    ss.circle(hx, hy, 30, fill=(110, 80, 50)); ss.circle(hx, hy, 13, fill=(10, 10, 10))
    ss.text((hx + 140, hy), "O SEU: 2,4 cm", 46, "anton", fill=(255, 255, 255), anchor="lm", stroke=6)
    # bola de futebol (contorno) atravessando
    v = ease(clamp01((lt - tb + 0.2) / 0.5))
    if v > 0:
        bx = lerp(-300, 540, v); br = 380 * 22 / 27
        ss.circle(bx, 1050, br, ink=(255, 255, 255, 230), w=10)
        for k in range(5):
            a = 2 * math.pi * k / 5 - math.pi / 2
            ss.poly(A.ell_pts(bx + math.cos(a) * br * 0.62, 1050 + math.sin(a) * br * 0.62, br * 0.18, br * 0.18, a, 5),
                    fill=(255, 255, 255, 140))
        ss.text((540, 1530), "BOLA: 22 cm", 54, "anton", fill=(255, 255, 255, int(255 * v)), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: descida até 700 m
def deep(ctx, lt):
    u = easeio(clamp01(lt / max(1.0, ctx.dur * 0.85)))
    top = A.mixc((70, 150, 210), ABY0, u)
    img = A.vgrad(W, H, [(0, top), (1, A.mixc((20, 60, 120), ABY0, u))])
    # raios de sol sumindo
    ss = SS(W, H, s=1)
    for k in range(6):
        x = 120 + k * 180 + 30 * math.sin(lt + k)
        ss.poly([(x, -10), (x + 60, -10), (x + 260, H), (x + 120, H)], fill=(255, 255, 230, int(60 * (1 - u))))
    img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(14)))
    snow(img, lt * 3, a=int(60 + 60 * u), speed=-120)
    ss = SS(W, H, s=2)
    # régua de profundidade
    d = int(700 * u)
    ss.line([(900, 280), (900, 1700)], (255, 255, 255, 200), 6)
    for k in range(8):
        yk = 280 + k * 200
        ss.line([(880, yk), (920, yk)], (255, 255, 255, 200), 5)
        ss.text((860, yk), f"{k * 100} m", 34, "mont-Bold", fill=(255, 255, 255, 200), anchor="rm")
    my = 280 + 1400 * u
    ss.poly([(930, my), (970, my - 22), (970, my + 22)], fill=YEL, ink=INK, w=3)
    ss.text((540, 1520), f"{d} m", 120, "anton", fill=YEL, stroke=9)
    # a lula descendo no centro
    squid(ss, 360, 880 + 30 * math.sin(lt * 1.2), 120, t=lt, ang=-10, alpha=255)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.5)


# ======================================================================= cena 4: raio-X da pupila
def pupil(ctx, lt):
    img = abyss()
    ss = SS(W, H, s=2)
    # dois cortes: olho humano (em cima, pequeno) e da lula (embaixo, grande)
    for (cx, cy, R, pr, lab) in ((540, 600, 120, 0.25, "você"), (540, 1250, 360, 0.5, "eu")):
        ss.circle(cx, cy, R, fill=(30, 40, 80, 220), ink=(140, 200, 255), w=5)
        ss.circle(cx, cy, R * 0.92, ink=(60, 120, 200, 200), w=4)
        # lente
        ss.ellipse(cx - R * 0.72, cy, R * 0.16, R * pr, fill=(160, 220, 255, 180), ink=(200, 240, 255), w=3)
        # retina
        pts = A.ell_pts(cx, cy, R * 0.9, R * 0.9, 0, 40, -math.pi * 0.6, math.pi * 0.6)
        ss.line(pts, (255, 140, 90), max(4, R * 0.05))
        ss.text((cx - R - 40, cy - R * 0.85), lab, 44, "mont-Black", fill=(255, 255, 255), anchor="rm")
        # fótons chegando (bolinhas amarelo-claras) — quantidade ∝ pupila²
        n = 4 if R < 200 else 26
        rng = np.random.default_rng(int(R))
        for k in range(n):
            ph = rng.uniform(0, 1); oy = rng.uniform(-1, 1) * R * pr * 0.9
            v = (lt * 0.7 + ph) % 1
            if v < 0.5:
                px = lerp(cx - R - 320, cx - R * 0.72, v / 0.5); py = cy + oy
            else:
                w = (v - 0.5) / 0.5
                px = lerp(cx - R * 0.72, cx + R * 0.86, w); py = cy + oy * (1 - w)
            ss.circle(px, py, 9 if R > 200 else 7, fill=(255, 250, 200, 230))
    ss.text((900, 1250 + 410), "pupila 9 cm", 50, "anton", fill=YEL, anchor="rm", stroke=6)
    img.alpha_composite(ss.get())
    snow(img, lt, a=50)
    return A.cam(img, zoom=1.02 + 0.03 * math.sin(lt * 0.6))


# ======================================================================= plâncton e cachalote
def whale_shape(ss, x, y, s, t=0.0, col=WHALE, ink=INK, w=4, alpha=255):
    """cachalote de lado, cabeça para a esquerda; origem = centro; s = comprimento/2"""
    def P(pts): return A.xf(pts, x, y, s, 0)
    tail = 0.12 * math.sin(t * 2.2)
    body = A.spline([(-1.0, -0.12), (-0.95, -0.28), (-0.5, -0.32), (0.2, -0.26), (0.7, -0.12), (0.95, -0.04 + tail),
                     (0.95, 0.04 + tail), (0.7, 0.1), (0.2, 0.2), (-0.5, 0.22), (-0.95, 0.12)], n=8)
    ss.poly(P(body), fill=(*col, alpha) if col else None, ink=(*ink[:3], alpha) if ink else None, w=w)
    ss.poly(P([(0.9, tail), (1.15, -0.2 + tail), (1.05, tail), (1.15, 0.2 + tail)]), fill=(*col, alpha) if col else None,
            ink=(*ink[:3], alpha) if ink else None, w=w)
    if col:
        ss.line(P([(-0.92, 0.16), (-0.55, 0.18)]), (*WHALE_D, alpha), max(2, s * 0.02))
        ss.circle(*P([(-0.5, 0.0)])[0], max(2, s * 0.012), fill=(10, 10, 10, alpha))


def plankton_field(ss, t, wx, wy, s, n=260, seed=3, glow=1.0, base=0):
    """pontinhos de plâncton; acendem perto do corpo do cachalote (wx, wy)"""
    rng = np.random.default_rng(seed)
    xs = rng.uniform(-60, W + 60, n); ys = rng.uniform(200, 1800, n); ph = rng.uniform(0, 6, n)
    for x, y, p in zip(xs, ys, ph):
        xx = x + 10 * math.sin(t * 0.6 + p)
        d = math.hypot((xx - wx) / (s * 1.25), (y - wy) / (s * 0.5))
        lit = clamp01(1.3 - d) * glow
        if lit > 0.02:
            ss.circle(xx, y, 5 + 9 * lit, fill=(*CYAN, int(255 * lit)))
            ss.circle(xx, y, 16 + 20 * lit, fill=(*CYAN_D, int(70 * lit)))
        elif base:
            ss.circle(xx, y, 3, fill=(120, 140, 200, base))


# ======================================================================= cena 5: Visão do Bicho
def vision(ctx, lt):
    t = lt + 2
    wx = lerp(1300, 700, clamp01(lt / ctx.dur))
    scene = abyss()
    ss = SS(W, H, s=2)
    whale_shape(ss, wx, 980, 520, t=t, col=(18, 22, 40), ink=None)
    plankton_field(ss, t, wx, 980, 520, glow=0.55, base=90)
    scene.alpha_composite(ss.get())
    snow(scene, t, a=60)
    # visão humana = breu; visão da lula = luz amplificada dentro do círculo que abre
    u = easeio(clamp01((lt - 0.3) / 1.4))
    dark = Image.new("RGBA", (W, H), (2, 2, 6, 255))
    hum = Image.blend(scene, dark, 0.93)
    bright = A.cam(scene, zoom=1.0)
    arr = np.asarray(bright, dtype=np.float32)
    arr[..., :3] = np.clip(arr[..., :3] * 1.9 + 8, 0, 255)
    bright = Image.fromarray(arr.astype(np.uint8), "RGBA")
    R = u * 1500
    m = Image.new("L", (W, H), 0)
    if R > 1:
        ms = SS(W, H, s=1); ms.circle(540, 1000, R, fill=(255, 255, 255, 255))
        m = ms.get().split()[3].filter(ImageFilter.GaussianBlur(30))
    img = Image.composite(bright, hum, m)
    ss = SS(W, H, s=2)
    if R > 1: ss.circle(540, 1000, R, ink=(*CYAN, int(200 * (1 - u) + 40)), w=8)
    ss.text((540, 560), "você: nada" if u < 0.5 else "eu: tudo isso", 56, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


# ======================================================================= cena 6: o plâncton acende em volta do cachalote
def plankton(ctx, lt):
    t = lt + 4
    img = abyss()
    ta = ctx.wt("acende")
    wx = lerp(1150, 380, clamp01(lt / ctx.dur))
    ss = SS(W, H, s=2)
    plankton_field(ss, t, wx, 1000, 460, glow=clamp01((lt - ta + 0.6) / 0.6), base=70)
    whale_shape(ss, wx, 1000, 460, t=t, col=WHALE, ink=INK)
    for k in range(5):  # rastro
        v = (lt * 0.9 + k / 5) % 1
        ss.circle(wx + 420 + 300 * v, 1000 + 30 * math.sin(k), 18 * (1 - v) + 4, fill=(*CYAN, int(200 * (1 - v))))
    img.alpha_composite(ss.get())
    snow(img, t, a=60)
    return A.cam(A.vignette(img, 0.4), zoom=1.04, dx=-20 * lt)


# ======================================================================= cena 7: a 120 m
def whale(ctx, lt):
    t = lt + 6
    img = abyss()
    snow(img, t, a=60)
    ss = SS(W, H, s=2)
    wx = 820 + 20 * math.sin(lt * 0.5)
    plankton_field(ss, t, wx, 760, 210, n=220, glow=1.0)
    whale_shape(ss, wx, 760, 210, t=t, col=None, ink=(*CYAN, 230), w=5)
    # régua de 120 m
    u = ease(clamp01((lt - ctx.wt("120") + 0.3) / 0.6))
    x0, y0, x1, y1 = 300, 1420, 760, 860
    ss.line([(x0, y0), (lerp(x0, x1, u), lerp(y0, y1, u))], YEL, 8)
    if u > 0.9:
        ss.text((400, 1040), "120 m", 96, "anton", fill=YEL, stroke=8)
    squid(ss, 240, 1460, 70, t=lt, ang=-25, eye=1.6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.02 * lt / max(1, ctx.dur))


# ======================================================================= cena 8: fuga a jato
def escape(ctx, lt):
    img = abyss()
    u = ease(clamp01((lt - ctx.wt("sumir") + 0.2) / 1.0))
    ss = SS(W, H, s=2)
    A.speed_lines(ss, lt, 40, 540, 1000, 120, 1100, (160, 190, 255, 140), w=4, seed=8, speed=1.6)
    # lula de frente para a esquerda: nada de ré (manto primeiro) para a direita, ficando pequena e escura
    sx = lerp(420, 1000, u); s = lerp(150, 40, u)
    squid(ss, sx, 1020, s, t=lt * 2, ang=-8, alpha=int(255 * (1 - 0.85 * u)))
    for k in range(6):  # jato de água
        v = (lt * 2 + k / 6) % 1
        ss.circle(sx - s * 0.8 - 160 * v, 1020 + 20 * math.sin(k), 26 * (1 - v) + 4, fill=(180, 200, 255, int(140 * (1 - v))))
    img.alpha_composite(ss.get())
    dark = Image.new("RGBA", (W, H), (2, 2, 8, int(170 * u)))
    img.alpha_composite(dark)
    snow(img, lt * 2, a=60)
    return A.vignette(img, 0.5)


# ======================================================================= cena 9: loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.6)))
    img = hook_frame(tr)
    return A.cam(img, zoom=lerp(1.2, 1.06 + 0.02 * math.sin(tr * 0.8), u), dx=10 * math.sin(tr * 0.6) * u,
                 rot=0.5 * math.sin(tr * 0.5) * u)


# ======================================================================= capa
def cover_bg(cv):
    img = abyss(top=ABY2)
    ss = SS(W, H, s=2)
    whale_shape(ss, 760, 1500, 420, col=None, ink=(*CYAN, 160), w=5)
    plankton_field(ss, 1.0, 760, 1500, 420, glow=0.8, base=60)
    img.alpha_composite(ss.get())
    snow(img, 0.5, a=90)
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 800) * 0.2
    w, h = int(s * 6.4), int(s * 2.6)
    ss = SS(w, h, s=2)
    squid(ss, s * 2.75, h / 2, s, t=0.6, ang=0, eye=2.4, reach=0.55)
    return ss.get()
