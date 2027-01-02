"""Dia 41A — "E se você fosse um alfaiate, o inseto que anda na água?" (formato CURTO; paleta: riacho no fim da tarde
visto de cima, água âmbar-dourada com reflexos rosa-salmão, pedrinhas siena, oliva e ameixa no fundo, sombras redondas
das patas no leito; alfaiate chocolate com listra creme e olhos cor de cobre; cortes da água em verde-azulado (verde =
ar/água) com ar preso em branco-menta; Visão do Bicho em água ardósia quase preta com ondinhas magenta).

Cenas: hook (de cima: o alfaiate parado na água, as 6 patas afundando covinhas que viram sombras redondas no fundo),
legs (macro na pata: milhares de pelinhos aparecendo), air (corte: ar preso entre os pelos, uma gota rola e não molha),
dimple (de lado: a água afunda como cama elástica e devolve), weight (1 pata × 15 alfaiates contados um a um), row (de
cima: as patas do meio remam), vortex (redemoinhos verdes saindo para trás a cada remada), speed (régua de corpos e
contador até ~100), vision (POV: patas nas bordas, ondinhas magenta chegando), signal (um mosquito cai, as ondas se
abrem e o alfaiate vira e corre), loop (dois alfaiates trocando recados em ondas → volta o quadro do gancho).
Fatos: Gao & Jiang 2004 (Nature 432); Hu, Chan & Bush 2003 (Nature 424); Wilcox 1979 (Science 206); Murphey 1971.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

AMB0 = (246, 196, 112); AMB1 = (226, 146, 86); AMB2 = (150, 86, 80); ROSE = (255, 172, 150)
PEB = [(170, 96, 60), (128, 122, 60), (112, 70, 96), (196, 138, 84), (90, 70, 54)]
BODY = (74, 46, 34); BODY_D = (44, 28, 24); BODY_L = (132, 92, 64); STRIPE = (246, 226, 180); LEG = (60, 38, 30)
EYE = (214, 120, 60); WHITE = (255, 255, 255)
WAT = (60, 170, 160); WAT_D = (24, 96, 104); AIR = (214, 255, 236)
SL0 = (30, 36, 44); SL1 = (16, 20, 28); MAG = (255, 60, 190)
FLY = (40, 40, 48)
HX, HY, HS = 540, 1000, 880
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def P_(x, y, s, rot=0.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in pts]


# ======================================================================= o alfaiate visto de cima (cabeça para -y)
def leg_pts(side, kind, row=0.0, ls=1.0):
    """pontos (corpo → joelho → pé) em unidades do corpo; side = ±1; row = -1..1 (remada das patas do meio)."""
    if kind == "front":
        return [(side * 0.035, -0.15), (side * 0.10, -0.22), (side * 0.13 * ls, -0.33 * ls)]
    if kind == "mid":
        ang = math.radians(-12 + 38 * row)  # + = pé vai para trás
        L = 0.52 * ls
        kx, ky = side * 0.19, -0.11
        return [(side * 0.045, -0.05), (kx, ky), (kx + side * L * math.cos(ang), ky + L * math.sin(ang))]
    return [(side * 0.04, 0.03), (side * 0.15, 0.10), (side * 0.36 * ls, 0.52 * ls)]


def feet(x, y, s, rot=0.0, row=0.0, ls=1.0):
    P = P_(x, y, s, rot)
    out = []
    for side in (-1, 1):
        for kind in ("front", "mid", "hind"):
            out.append(P([leg_pts(side, kind, row, ls)[-1]])[0])
    return out


def strider(ss, x, y, s, rot=0.0, t=0.0, row=0.0, ls=1.0, eye_s=1.0, look=(0.0, -0.4), glow=None):
    P = P_(x, y, s, rot)
    lw = max(3, s * 0.012)
    for side in (-1, 1):
        for kind in ("front", "mid", "hind"):
            pts = P(leg_pts(side, kind, row, ls))
            ss.line(pts, INK, lw + max(3, s * 0.006))
            ss.line(pts, LEG, lw)
            fx, fy = pts[-1]
            ss.circle(fx, fy, lw * 0.9, fill=BODY_L)
    # corpo comprido
    body = A.ell_pts(0, 0.02, 0.075, 0.23, 0, 40)
    ss.poly(P(body), fill=BODY, ink=INK, w=max(3, s * 0.006))
    ss.poly(P(A.ell_pts(-0.02, 0.0, 0.03, 0.17, 0, 24)), fill=BODY_L)
    ss.line(P([(0, -0.14), (0, 0.2)]), STRIPE, max(2, s * 0.008))
    # cabeça, antenas e olhos
    ss.poly(P(A.ell_pts(0, -0.24, 0.05, 0.055, 0, 24)), fill=BODY, ink=INK, w=max(3, s * 0.006))
    for side in (-1, 1):
        ss.line(P([(side * 0.02, -0.28), (side * 0.05, -0.36), (side * 0.07, -0.44 - 0.01 * math.sin(t * 5 + side))]), INK, max(2, s * 0.006))
        ex, ey = P([(side * 0.05, -0.245)])[0]
        r = s * 0.03 * eye_s
        ss.circle(ex, ey, r * 1.15, fill=INK)
        ss.circle(ex, ey, r, fill=EYE)
        ss.circle(ex + look[0] * r * 0.4, ey + look[1] * r * 0.4, r * 0.55, fill=INK)
        ss.circle(ex - r * 0.3, ey - r * 0.35, r * 0.28, fill=WHITE)
    if glow:
        for (fx, fy) in feet(x, y, s, rot, row, ls):
            ss.circle(fx, fy, s * 0.03, fill=(*glow, 200))
    return P


def dimples(ss, pts, s, t=0.0, sh=(70, 110), depth=1.0):
    """covinhas na água: anel brilhante em volta do pé + sombra redonda no fundo (deslocada pela luz)."""
    for k, (fx, fy) in enumerate(pts):
        r = s * 0.05 * depth * (1 + 0.05 * math.sin(t * 3 + k))
        ss.circle(fx + sh[0], fy + sh[1], r * 1.25, fill=(40, 20, 24, 150), ink=(255, 240, 200, 170), w=max(3, r * 0.18))
    for k, (fx, fy) in enumerate(pts):
        r = s * 0.05 * depth
        ss.circle(fx, fy, r, ink=(255, 250, 235, 200), w=max(2, r * 0.14))


def ripples(ss, cx, cy, t, n=3, speed=180.0, period=1.2, rmax=600, col=(255, 250, 235), w=5, a=180):
    for j in range(n):
        ph = ((t / period) + j / n) % 1.0
        r = 20 + ph * rmax * (period * speed / rmax)
        ss.circle(cx, cy, r, ink=(*col, int(a * (1 - ph))), w=w)


# ======================================================================= cenário (de cima)
def stream_bg(key="stream"):
    def mk():
        im = A.vgrad(W, H, [(0, AMB0), (0.55, AMB1), (1, AMB2)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(41)
        for k in range(120):
            x = rng.uniform(-40, W + 40); y = rng.uniform(-40, H + 40)
            r = rng.uniform(20, 70); c = PEB[k % len(PEB)]
            ss.poly(A.ell_pts(x, y, r, r * rng.uniform(0.6, 0.9), rng.uniform(0, 3), 20), fill=(*A.mixc(c, AMB1, 0.35), 255))
        for k in range(5):  # reflexo rosa do céu
            y0 = -200 + k * 480
            ss.poly([(-50, y0), (W + 50, y0 + 300), (W + 50, y0 + 420), (-50, y0 + 120)], fill=(*ROSE, 40))
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(14))
    return cached(key, mk)


def caustics(ss, t, n=9, a=70, dy=0.0):
    for k in range(n):
        y0 = (k * 230 + t * 40 + dy) % (H + 200) - 100
        pts = [(x, y0 + 30 * math.sin(x / 140 + t * 1.3 + k)) for x in range(-40, W + 60, 60)]
        ss.line(pts, (255, 246, 200, a), 6)


def scroll_bg(dy):
    """fundo rolando (o alfaiate anda para cima)."""
    bg = stream_bg()
    dy = int(dy) % H
    im = Image.new("RGBA", (W, H))
    im.paste(bg.crop((0, H - dy, W, H)), (0, 0))
    im.paste(bg.crop((0, 0, W, H - dy)), (0, dy))
    return im


def hook_frame(t, with_bug=True):
    img = stream_bg().copy()
    ss = SS(W, H, s=2)
    caustics(ss, t)
    rot = 6 * math.sin(t * 0.8)
    x, y = HX + 10 * math.sin(t * 0.6), HY - 14 * t
    if with_bug:
        fp = feet(x, y, HS, rot)
        dimples(ss, fp, HS, t)
        for k, (fx, fy) in enumerate(fp[1::3]):
            ripples(ss, fx, fy, t + k * 0.4, n=2, rmax=300, a=120, w=4)
        strider(ss, x, y, HS, rot=rot, t=t, look=(0.2 * math.sin(t), -0.5))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.36)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 - 0.01 * lt / max(1, ctx.dur), rot=0.5 * math.sin(lt * 0.7), cy=960)


# ======================================================================= cena 2: milhares de pelinhos
def hairy_leg(ss, t, grow, x0=-100, y0=1500, x1=1180, y1=520, thick=130, n=260, sway=0.0):
    ss.line([(x0, y0), (x1, y1)], INK, thick + 14)
    ss.line([(x0, y0), (x1, y1)], LEG, thick)
    ss.line([(x0, y0 - thick * 0.25), (x1, y1 - thick * 0.25)], BODY_L, thick * 0.22)
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    rng = np.random.default_rng(7)
    m = int(n * grow)
    for k in range(m):
        u = rng.uniform(0, 1); side = rng.choice([-1, 1]); off = rng.uniform(0.1, 0.5) * thick
        bx, by = x0 + ux * L * u + nx * off * side, y0 + uy * L * u + ny * off * side
        ln = rng.uniform(40, 80) * min(1, grow * 2)
        ex = bx + (ux * 0.8 + nx * side * 0.6) * ln + sway * math.sin(t * 3 + k)
        ey = by + (uy * 0.8 + ny * side * 0.6) * ln
        ss.line([(bx, by), (ex, ey)], (240, 212, 160), 5)
    return (ux, uy, nx, ny)


def legs(ctx, lt):
    tm = ctx.wt("milhares")
    g = ease(clamp01((lt - tm + 0.6) / 1.0))
    img = stream_bg().copy()
    img = img.filter(ImageFilter.GaussianBlur(10))
    ss = SS(W, H, s=2)
    caustics(ss, lt, a=50)
    hairy_leg(ss, lt, 0.15 + 0.85 * g, x0=-160, y0=1620, x1=1240, y1=380, thick=230, n=520, sway=2.0)
    # lupa
    ss.circle(760, 700, 190, ink=(255, 255, 255, 235), w=14)
    ss.line([(890, 840), (1010, 980)], (255, 255, 255, 235), 26)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.12 * ease(clamp01(lt / ctx.dur)), cx=700, cy=900)


# ======================================================================= cena 3: ar preso entre os pelos
def water_bg(key="water_cut"):
    def mk():
        im = A.vgrad(W, H, [(0, (255, 214, 160)), (0.42, (250, 190, 140)), (0.4201, WAT), (1, WAT_D)])
        return im
    return cached(key, mk)


def air(ctx, lt):
    ta = ctx.wt("=ar"); tm = ctx.wt("molha")
    a = ease(clamp01((lt - ta + 0.3) / 0.6))
    img = water_bg().copy()
    ss = SS(W, H, s=2)
    sy = 806  # linha da água
    # a pata deitada na água (corte)
    ss.rrect(-60, sy - 260, W + 60, sy - 110, 70, fill=LEG, ink=INK, w=8)
    ss.rrect(-60, sy - 240, W + 60, sy - 210, 14, fill=BODY_L)
    # pelos
    for k in range(34):
        x = 10 + k * 32 + 4 * math.sin(lt * 2 + k)
        ss.line([(x, sy - 115), (x + 22, sy + 40)], (232, 200, 150), 7)
    # colchão de ar (branco-menta) entre os pelos
    if a > 0:
        for k in range(60):
            x = 20 + (k * 53) % (W - 40); y = sy - 90 + (k * 37) % 120
            ss.circle(x, y, 10 + 4 * math.sin(lt * 4 + k), fill=(*AIR, int(220 * a)))
        ss.line([(0, sy + 44), (W, sy + 44)], (*AIR, int(255 * a)), 10)
    # a água (verde) empurrada para baixo, sem entrar
    for j in range(6):
        ph = (lt * 0.8 + j / 6) % 1.0
        x = lerp(80, W - 80, (j + 0.5) / 6)
        A.arrow(ss, x, sy + 260 - 60 * ph, x, sy + 90, (170, 255, 230), w=20)
    # gota que rola e não molha
    u = clamp01((lt - tm + 1.2) / 1.4)
    gx = lerp(-80, W + 100, ease(u)); gy = sy - 300 - 20 * abs(math.sin(u * 9))
    ss.circle(gx, gy, 62, fill=(140, 220, 240, 220), ink=INK, w=6)
    ss.circle(gx - 20, gy - 22, 14, fill=WHITE)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.38), zoom=1.03 + 0.03 * math.sin(lt), cy=900)


# ======================================================================= cena 4: cama elástica (de lado)
def side_bug(ss, x, y, s, t, lift=0.0):
    """alfaiate de perfil: corpo baixinho e patas compridas tocando a água."""
    P = P_(x, y - lift, s)
    lw = max(3, s * 0.014)
    footx = [-0.55, -0.15, 0.30, 0.62]
    for fx in footx:
        kx = fx * 0.55
        pts = P([(fx * 0.18, 0.0), (kx, -0.16), (fx, 0.10 + lift / s)])
        ss.line(pts, INK, lw + 6); ss.line(pts, LEG, lw)
    ss.poly(P(A.ell_pts(0, -0.02, 0.32, 0.07, -4, 36)), fill=BODY, ink=INK, w=6)
    ss.line(P([(-0.24, -0.05), (0.24, -0.07)]), STRIPE, max(2, s * 0.01))
    ss.circle(*P([(0.33, -0.05)])[0], s * 0.055, fill=BODY, ink=INK, w=5)
    ex, ey = P([(0.35, -0.07)])[0]
    ss.circle(ex, ey, s * 0.032, fill=EYE, ink=INK, w=4)
    ss.circle(ex + s * 0.01, ey, s * 0.016, fill=INK)
    ss.line(P([(0.37, -0.09), (0.5, -0.2), (0.6, -0.16)]), INK, 5)
    return [P([(fx, 0.10 + lift / s)])[0] for fx in footx]


def surface(ss, y, dips, depth, w_=8):
    pts = []
    for x in range(-40, W + 41, 10):
        d = 0.0
        for fx in dips:
            d += depth * math.exp(-((x - fx) / 70.0) ** 2)
        pts.append((x, y + d))
    ss.poly(pts + [(W + 40, H + 40), (-40, H + 40)], fill=(*WAT, 235))
    ss.line(pts, (225, 255, 245), w_)
    return pts


def dimple(ctx, lt):
    tc = ctx.wt("cama")
    b = max(0.0, lt - tc + 0.2)
    bounce = 60 * math.exp(-b * 1.6) * math.sin(b * 9) if b > 0 else 0.0
    img = A.vgrad(W, H, [(0, (255, 206, 150)), (1, (240, 150, 120))])
    ss = SS(W, H, s=2)
    sy = 1080
    x, s = 560, 1100
    lift = max(0, bounce * 0.6)
    fts = side_bug(SS(W, H, s=1), x, sy - 110, s, lt, lift)  # só para achar os pés
    depth = 46 + max(0.0, -bounce) + 20 * (1 - clamp01(lt / 0.8))
    surface(ss, sy, [f[0] for f in fts], depth)
    side_bug(ss, x, sy - 110 + depth * 0.6, s, lt, lift)
    # tensão da superfície segurando (setas brancas para cima)
    for f in fts:
        A.arrow(ss, f[0], sy + depth + 180, f[0], sy + depth + 40, WHITE, w=18)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.36), zoom=1.04, cy=1000 - bounce * 0.3)


# ======================================================================= cena 5: 1 pata aguenta 15 vezes o peso
def mini_sprite():
    def mk():
        ss = SS(240, 300, s=2)
        strider(ss, 120, 150, 230, ls=0.55, eye_s=1.3)
        return ss.get()
    return cached("mini", mk)


def weight(ctx, lt):
    t15 = ctx.wt("15")
    img = stream_bg().copy()
    ss = SS(W, H, s=2)
    caustics(ss, lt, a=50)
    # a pata na água, embaixo
    px, py = 540, 1640
    ss.line([(-60, 1840), (px, py)], INK, 64); ss.line([(-60, 1840), (px, py)], LEG, 50)
    ss.circle(px + 60, py + 90, 120, fill=(40, 20, 24, 140), ink=(255, 240, 200, 170), w=10)
    ss.circle(px, py, 100, ink=(255, 250, 235, 220), w=10)
    ss.text((px + 230, py - 20), "1 PATA", 70, "anton", fill=WHITE, stroke=7, stroke_fill=INK)
    img.alpha_composite(ss.get())
    # 15 alfaiates aparecendo um a um (grade 5 × 3) até a palavra "15"
    n = int(clamp01((lt + 0.2) / max(0.6, t15 + 0.2)) * 15 + 0.001)
    sp = mini_sprite()
    for k in range(n):
        cx = 150 + (k % 5) * 195; cy = 430 + (k // 5) * 260
        A.paste_t(img, sp, cx, cy, scale=0.78, rot=8 * math.sin(lt * 3 + k))
    ss2 = SS(W, H, s=2)
    if n > 0:
        ss2.text((540, 1400), f"{n}×", 170, "anton", fill=(255, 220, 70), stroke=10, stroke_fill=INK)
    img.alpha_composite(ss2.get())
    return A.cam(A.vignette(img, 0.36), zoom=1.02 + 0.03 * ease(clamp01(lt / ctx.dur)), cy=960)


# ======================================================================= cena 6: remo com as patas do meio
def rowing(t, f=1.4):
    ph = (t * f) % 1.0
    return math.sin(ph * 2 * math.pi), ph


def row(ctx, lt):
    tm = ctx.wt("meio")
    hi = ease(clamp01((lt - tm + 0.3) / 0.5))
    r, ph = rowing(lt)
    dy = lt * 260 + 60 * math.sin(lt * 1.4 * 2 * math.pi)
    img = scroll_bg(dy).copy()
    ss = SS(W, H, s=2)
    caustics(ss, lt, a=60, dy=dy)
    x, y, s = 540, 1050, 1050
    fp = feet(x, y, s, 0, r)
    dimples(ss, fp, s, lt)
    glow = None
    strider(ss, x, y, s, row=r, t=lt, look=(0, -0.6))
    if hi > 0:
        for fx, fy in (fp[1], fp[4]):
            ss.circle(fx, fy, 90 + 10 * math.sin(lt * 6), ink=(255, 220, 70, int(240 * hi)), w=12)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.38), zoom=1.03, cy=980)


# ======================================================================= cena 7: redemoinhos para trás
def swirl(ss, cx, cy, r, spin, col, a):
    pts = [(cx + r * (u / 18) * math.cos(spin + u * 0.6), cy + r * (u / 18) * math.sin(spin + u * 0.6)) for u in range(19)]
    ss.line(pts, (*col, a), 12)


def vortex(ctx, lt):
    r, ph = rowing(lt, 1.2)
    img = A.vgrad(W, H, [(0, (240, 180, 110)), (1, (170, 100, 90))])
    ss = SS(W, H, s=2)
    caustics(ss, lt, a=40)
    x, y, s = 540, 1000, 800
    # redemoinhos verdes (água) soltos a cada remada, descendo
    for j in range(6):
        age = (lt * 1.2 - j) % 6 + ph
        if age < 0: continue
        vy = y + 120 + age * 190
        a = int(230 * max(0, 1 - age / 5))
        for side in (-1, 1):
            vx = x + side * (380 + 30 * age)
            swirl(ss, vx - 40, vy, 60 + 14 * age, lt * 5 * side, (110, 240, 170), a)
            swirl(ss, vx + 40, vy, 60 + 14 * age, -lt * 5 * side, (110, 240, 170), a)
    fp = feet(x, y, s, 0, r)
    dimples(ss, fp, s, lt)
    strider(ss, x, y, s, row=r, t=lt)
    A.arrow(ss, x, y - 420, x, y - 560, WHITE, w=30)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.38), zoom=1.02 + 0.02 * math.sin(lt * 2), cy=960)


# ======================================================================= cena 8: 1 metro por segundo
def speed(ctx, tl):
    lt = tl
    tn = ctx.wt("100")
    dy = lt * 1400
    img = scroll_bg(dy).copy().filter(ImageFilter.GaussianBlur(6))
    ss = SS(W, H, s=2)
    A.speed_lines(ss, lt, 40, 540, 900, 300, 1100, (255, 250, 230, 200), w=4, speed=2.0)
    r, _ = rowing(lt, 2.2)
    x, y, s = 540, 1000, 760
    strider(ss, x, y, s, row=r, t=lt)
    # régua de corpos
    for k in range(12):
        yy = (k * 170 + dy * 0.5) % (H + 170) - 85
        ss.line([(120, yy), (200, yy)], WHITE, 8)
    n = int(100 * ease(clamp01((lt + 0.2) / max(0.5, tn + 0.3))))
    ss.text((540, 620), f"{n} CORPOS / s", 96, "anton", fill=(255, 220, 70), stroke=9, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02, dx=3 * math.sin(lt * 40), cy=960)


# ======================================================================= cena 9: Visão do Bicho (ondas pelos pés)
def pov_legs(ss, t, hit):
    """as 6 patas saindo do corpo (embaixo, fora da tela) até as bordas; pontas acendem quando a onda chega."""
    tips = [(-40, 380), (1120, 380), (-40, 1200), (1120, 1200), (140, 2000), (940, 2000)]
    base = (540, 2100)
    for k, (tx, ty) in enumerate(tips):
        kx = lerp(base[0], tx, 0.55) + (120 if tx < 540 else -120); ky = lerp(base[1], ty, 0.6)
        ss.line([base, (kx, ky), (tx, ty)], INK, 46); ss.line([base, (kx, ky), (tx, ty)], LEG, 34)
    return tips


def vision(ctx, lt):
    to = ctx.wt("ondinhas")
    img = A.vgrad(W, H, [(0, SL0), (1, SL1)])
    ss = SS(W, H, s=2)
    src = (880, 260)
    rr = []
    for j in range(4):
        ph = ((lt * 0.55) + j / 4) % 1.0
        R = 60 + ph * 1800
        rr.append(R)
        ss.circle(*src, R, ink=(*MAG, int(240 * (1 - ph))), w=12)
    tips = pov_legs(ss, lt, 0)
    for (tx, ty) in tips:
        d = math.hypot(tx - src[0], ty - src[1])
        hit = max([max(0.0, 1 - abs(R - d) / 160) for R in rr])
        cx, cy = min(max(tx, 40), W - 40), min(max(ty, 40), H - 40)
        ss.circle(cx, cy, 60 + 60 * hit, fill=(*MAG, int(60 + 180 * hit)))
        ss.circle(cx, cy, 30 + 30 * hit, fill=(255, 220, 240, int(120 + 135 * hit)))
    # a seta aponta de onde veio
    k = ease(clamp01((lt - to + 0.2) / 0.6))
    if k > 0:
        A.arrow(ss, 540, 1100, lerp(540, 800, k), lerp(1100, 420, k), WHITE, w=28)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.02 * math.sin(lt * 2), cy=960)


# ======================================================================= cena 10: o inseto cai, as ondas contam onde
def mosquito(ss, x, y, s, t, a=255):
    for side in (-1, 1):
        ss.poly(A.ell_pts(x + side * s * 0.5, y - s * 0.1, s * 0.5, s * 0.18, side * 25, 20), fill=(235, 245, 255, int(a * 0.6)), ink=(*INK, a), w=3)
    ss.poly(A.ell_pts(x, y, s * 0.14, s * 0.5, 0, 20), fill=(*FLY, a), ink=(*INK, a), w=3)
    for k in range(3):
        for side in (-1, 1):
            ss.line([(x, y - s * 0.1 + k * s * 0.15), (x + side * s * 0.7, y + k * s * 0.3 - s * 0.2)], (*INK, a), 3)


def signal(ctx, tl):
    lt = tl
    tc = ctx.wt("cai"); to = ctx.wt("onde")
    img = stream_bg().copy()
    ss = SS(W, H, s=2)
    caustics(ss, lt)
    fx, fy = 300, 520
    if lt < tc:
        mosquito(ss, fx, fy - 260 * (1 - lt / max(0.2, tc)), 80 + 40 * (1 - lt / max(0.2, tc)), lt)
    else:
        b = lt - tc
        for j in range(4):
            R = 30 + (b - j * 0.25) * 420
            if R > 20:
                ss.circle(fx, fy, R, ink=(255, 250, 235, int(max(0, 230 - R * 0.2))), w=7)
        ss.circle(fx, fy, 70, ink=(255, 250, 235, 220), w=6)
        mosquito(ss, fx, fy, 80, lt)
    # o alfaiate vira e corre até lá
    k = ease(clamp01((lt - to + 0.3) / (ctx.dur - to + 0.3)))
    turn = ease(clamp01((lt - tc - 0.2) / 0.5))
    bx, by = lerp(760, 470, k), lerp(1400, 760, k)
    ang = lerp(0, -30, turn)
    r, _ = rowing(lt, 1.8 if k > 0 else 0.3)
    s = 720
    fp = feet(bx, by, s, ang, r)
    dimples(ss, fp, s, lt)
    strider(ss, bx, by, s, rot=ang, t=lt, row=r, look=(-0.5, -0.5))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.36), zoom=1.02, cy=960)


# ======================================================================= cena 11: recado em ondas → volta ao gancho
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.5) / (ctx.dur * 0.45)))
    z = A.cam(hook_frame(tr), zoom=1.05, rot=0.5 * math.sin(tr * 0.7), cy=960)
    if k >= 1:
        return z
    img = stream_bg().copy()
    ss = SS(W, H, s=2)
    caustics(ss, lt)
    # outro alfaiate lá em cima batendo as patas: anéis chegando
    ox, oy = 820, 360
    for j in range(4):
        ph = (lt * 0.9 + j / 4) % 1.0
        ss.circle(ox, oy, 40 + ph * 900, ink=(255, 250, 235, int(200 * (1 - ph))), w=7)
    fp2 = feet(ox, oy, 380, 160)
    dimples(ss, fp2, 380, lt)
    strider(ss, ox, oy, 380, rot=160, t=lt, row=0.4 * math.sin(lt * 14))
    x, y = HX, HY - 14 * tr
    fp = feet(x, y, HS, 6 * math.sin(tr * 0.8))
    dimples(ss, fp, HS, lt)
    strider(ss, x, y, HS, rot=6 * math.sin(tr * 0.8), t=lt, look=(0.4, -0.6))
    img.alpha_composite(ss.get())
    img = A.cam(A.vignette(img, 0.36), zoom=1.05, cy=960)
    return Image.blend(img.convert("RGBA"), z.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_bug=False)
    ss = SS(W, H, s=2)
    for j in range(4):
        ss.circle(540, 1150, 240 + j * 170, ink=(255, 250, 235, 150 - j * 30), w=8)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900)
    ww, hh = int(s * 1.0), int(s * 1.08)
    ss = SS(ww, hh, s=2)
    strider(ss, ww * 0.5, hh * 0.47, s, ls=0.82, eye_s=1.9, look=(0.0, 0.2))
    return ss.get()
