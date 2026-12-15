"""Longo ORIGINAL 16/12/2026 — "E se você fosse um camaleão?" (16:9, 1920x1080, modo horizontal do motor).

Paleta: floresta de Madagascar ao entardecer (céu violeta → damasco, folhagem verde-azulada desfocada, galho
cinza-prata), camaleão-pantera turquesa com faixas vermelho-tomate (vira laranja/vermelho agitado e cinza-oliva
quando perde), raio-X índigo (colágeno rosa, músculo coral, osso marfim), ultravioleta em violeta-escuro com
pontos azul-elétrico, estação seca ocre (camaleão de Labord). Reaproveita o camaleão e o grilo de scenes/camaleao.py
(Dia 19A), trocando as cores do corpo em tempo de desenho.

Sistemas (cada um com uma Visão do Bicho): 1 quem sou eu (pinça e cauda) · 2 os olhos (cada olho num lado; o foco
mede a distância) · 3 a língua de mola (os dois olhos na mira) · 4 a cor de cristal (as cores da briga) · 5 ossos
que brilham (ultravioleta) · 6 a vida curta do camaleão de Labord (payoff: 8 meses só como ovo).
Uma função por tipo de cena; o "v" no script.json escolhe a variação.
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached
import scenes.camaleao as C
from scenes.camaleao import cricket, finger

YEL = (255, 222, 40); WHITE = (255, 255, 255)
SKY0 = (96, 70, 140); SKY1 = (255, 150, 120); SKY2 = (255, 206, 150)
FOL = (36, 116, 118); FOL_D = (18, 70, 80); FOL_L = (90, 170, 140)
BR = (176, 168, 160); BR_D = (104, 98, 96)
IND0 = (40, 34, 92); IND1 = (16, 14, 44); IND_L = (80, 70, 150)
UV0 = (40, 10, 70); UV1 = (10, 4, 24); UVB = (80, 180, 255); UVV = (170, 90, 255)
DRY0 = (250, 200, 120); DRY1 = (200, 130, 70); DRYG = (150, 92, 52)
COLL = (255, 196, 220); MUSC = (255, 120, 96); BONE = (240, 232, 214)
TONGUE = (250, 120, 160); TONGUE_D = (200, 70, 120)
CALM = ((40, 186, 168), (20, 118, 118), (255, 236, 120), (236, 74, 70))
HOT = ((246, 122, 48), (176, 62, 30), (255, 232, 90), (204, 36, 70))
DULL = ((104, 104, 88), (60, 60, 52), (150, 150, 120), (84, 76, 64))
DARK = ((50, 86, 74), (26, 50, 44), (120, 150, 100), (80, 40, 40))
PALE = ((170, 216, 196), (110, 160, 150), (240, 240, 200), (240, 170, 160))
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def V(ctx):
    return ctx.p.get("v", 0)


def U(ctx, lt, a=0.0, d=0.6):
    return ease(clamp01((lt - a) / d))


def pal_mix(p1, p2, u):
    return tuple(A.mixc(a, b, u) for a, b in zip(p1, p2))


def cham(ss, x, y, s, pal=CALM, **kw):
    """camaleão de lado do Dia 19A com as cores do camaleão-pantera (troca as cores do módulo na hora)"""
    C.BODY, C.BODY_D, C.CREST, C.SPOT = pal
    return C.chameleon(ss, x, y, s, **kw)


# ======================================================================= fundos e utilidades
def forest():
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.45, SKY1), (1, SKY2)])
        A.paste_c(im, A.glow(420, (255, 240, 200), 150), W * 0.72, H * 0.42)
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(31)
        for k in range(22):
            cx, cy = rng.uniform(-100, W + 100), rng.choice([rng.uniform(-60, 260), rng.uniform(760, H + 60)])
            r = rng.uniform(120, 260)
            ss.poly(A.ell_pts(cx, cy, r, r * 0.42, rng.uniform(0, 3.1), 30),
                    fill=(*A.mixc(FOL, SKY1, rng.uniform(0.15, 0.5)), 255))
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(16)))
        return im
    return cached("cl_for", mk).copy()


def xbg():
    def mk():
        im = A.vgrad(W, H, [(0, IND0), (1, IND1)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 64): ss.line([(x, 0), (x, H)], (*IND_L, 70), 1)
        for y in range(0, H, 64): ss.line([(0, y), (W, y)], (*IND_L, 70), 1)
        im.alpha_composite(ss.get()); return im
    return cached("cl_x", mk).copy()


def uvbg():
    def mk():
        im = A.vgrad(W, H, [(0, UV0), (1, UV1)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(8)
        for k in range(14):
            cx, cy = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(140, 260)
            ss.poly(A.ell_pts(cx, cy, r, r * 0.4, rng.uniform(0, 3), 30), fill=(60, 30, 100, 255))
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(20)))
        return im
    return cached("cl_uv", mk).copy()


def drybg():
    def mk():
        im = A.vgrad(W, H, [(0, (255, 226, 170)), (0.55, DRY0), (0.56, DRY1), (1, DRYG)])
        A.paste_c(im, A.glow(300, (255, 250, 220), 200), W * 0.8, H * 0.2)
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(4)
        for k in range(9):   # arbustos secos e baobás ao longe
            x = rng.uniform(0, W); y = H * 0.56
            if k % 3 == 0:
                ss.rect(x - 22, y - 190, x + 22, y, (150, 100, 80, 255))
                for a in (-0.6, -0.2, 0.2, 0.6):
                    ss.line([(x, y - 190), (x + 70 * math.sin(a), y - 240)], (150, 100, 80), 10)
            else:
                ss.ellipse(x, y - 20, 70, 30, fill=(170, 120, 70, 255))
        im.alpha_composite(ss.get())
        return im
    return cached("cl_dry", mk).copy()


def caption_safe(img):
    img.alpha_composite(cached("cl_cs", lambda: A.vgrad(W, H, [(0, (0, 0, 0, 0)), (0.72, (0, 0, 0, 0)), (1, (0, 0, 0, 120))])))
    return img


def fin(img, lt, z=1.03, amp=10):
    img = A.vignette(img, 0.35)
    return caption_safe(A.cam(img, zoom=z + 0.015 * math.sin(lt * 0.35), dx=amp * math.sin(lt * 0.27),
                              dy=amp * 0.5 * math.sin(lt * 0.31)))


def big_text(ss, x, y, txt, size, col=WHITE, anchor="mm"):
    ss.text((x, y), txt, max(1, int(size)), "anton", fill=col, anchor=anchor, stroke=max(6, int(size) // 14))


def branch(ss, x0, y0, x1, y1, w=46):
    ss.line([(x0, y0), (x1, y1)], BR_D, w + 10)
    ss.line([(x0, y0), (x1, y1)], BR, w)
    n = int(abs(x1 - x0) / 140)
    for k in range(n):
        f = (k + 0.5) / max(1, n)
        x = lerp(x0, x1, f); y = lerp(y0, y1, f)
        ss.line([(x, y - w * 0.15), (x + 40, y - w * 0.1)], BR_D, 3)


def leaf(ss, cx, cy, r, ang, col=FOL, t=0.0, k=0):
    sw = 0.06 * math.sin(t * 1.3 + k)
    ss.poly(A.ell_pts(cx, cy, r, r * 0.4, ang + sw, 30), fill=col, ink=INK, w=4)
    ss.line([(cx - r * math.cos(ang + sw) * 0.9, cy - r * math.sin(ang + sw) * 0.9),
             (cx + r * math.cos(ang + sw) * 0.9, cy + r * math.sin(ang + sw) * 0.9)], FOL_D, 4)


def leaves(ss, t, seed=2, n=5):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = rng.choice([rng.uniform(-40, 380), rng.uniform(1540, W + 40)]); y = rng.uniform(40, 760)
        leaf(ss, x, y, rng.uniform(110, 190), rng.uniform(-0.8, 0.8), FOL if k % 2 else FOL_L, t, k)


def eye_turret(ss, ex, ey, R, ang, pal=CALM, look=0.45, pr=0.26):
    """olho-torre de frente/lado: cone de pele com anéis e o furinho da pupila apontando para ang"""
    body, dark, crest, _ = pal
    ss.circle(ex, ey, R, fill=body, ink=INK, w=max(2, R * 0.05))
    for j in range(3):
        ss.circle(ex + math.cos(ang) * R * 0.1 * (j + 1), ey + math.sin(ang) * R * 0.1 * (j + 1),
                  R * (0.82 - j * 0.2), ink=dark, w=max(2, R * 0.035))
    px, py = ex + math.cos(ang) * R * look, ey + math.sin(ang) * R * look
    ss.circle(px, py, R * pr, fill=crest)
    ss.circle(px, py, R * pr * 0.6, fill=(10, 10, 14))
    ss.circle(px + R * 0.05, py - R * 0.06, R * pr * 0.2, fill=WHITE)


def head_front(ss, x, y, s, a1, a2, pal=CALM, mouth=0.0):
    """cabeça de frente: capacete no alto e um olho-torre de cada lado, cada um olhando para um ângulo"""
    body, dark, crest, spot = pal
    lw = max(3, s * 0.012)
    ss.poly(A.spline([(x - s * 0.55, y + s * 0.05), (x - s * 0.35, y - s * 0.45), (x, y - s * 0.85),
                      (x + s * 0.35, y - s * 0.45), (x + s * 0.55, y + s * 0.05), (x + s * 0.3, y + s * 0.45),
                      (x, y + s * 0.55), (x - s * 0.3, y + s * 0.45)], 8), fill=body, ink=INK, w=lw)
    ss.line([(x, y - s * 0.8), (x, y - s * 0.2)], crest, s * 0.03)
    for k in range(4):
        ss.circle(x + (k - 1.5) * s * 0.18, y + s * 0.12, s * 0.04, fill=spot)
    ss.line([(x - s * 0.3, y + s * 0.3), (x, y + s * 0.38 + mouth * s * 0.1), (x + s * 0.3, y + s * 0.3)], INK, lw * 1.4)
    eye_turret(ss, x - s * 0.55, y - s * 0.1, s * 0.3, a1, pal)
    eye_turret(ss, x + s * 0.55, y - s * 0.1, s * 0.3, a2, pal)


def gauge(ss, x, y, w, h, f, col, label, sub=""):
    ss.rrect(x, y, x + w, y + h, h / 2, fill=(20, 20, 40, 200), ink=WHITE, w=4)
    ss.rrect(x + 6, y + 6, x + 6 + (w - 12) * clamp01(f), y + h - 6, (h - 12) / 2, fill=col)
    ss.text((x - 20, y + h / 2), label, 44, "anton", fill=WHITE, anchor="rm", stroke=5)
    if sub: ss.text((x + w + 20, y + h / 2), sub, 44, "anton", fill=col, anchor="lm", stroke=5)


# ======================================================================= abertura
def hook_frame(t, tongue=0.0, pal=CALM, rays=0.0):
    img = forest()
    ss = SS(W, H, s=2)
    leaves(ss, t, 2, 6)
    branch(ss, -60, 720, W + 60, 650, 54)
    if rays > 0:
        for k in range(6):
            a = -1.2 + k * 0.18
            x0 = 1300 + k * 40
            ss.poly([(x0, -20), (x0 + 50, -20), (900 + 300 * math.cos(a), 600), (860 + 300 * math.cos(a), 600)],
                    fill=(255, 250, 220, int(60 * rays)))
    cs = 620
    cham(ss, 780, 690, cs, pal, t=t, eye=0.9 * math.sin(t * 1.6), tongue=tongue, tang=0.06)
    cricket(ss, 1620, 660, 130, t)
    img.alpha_composite(ss.get())
    return caption_safe(A.vignette(img, 0.32))


def hook(ctx, lt):
    v = V(ctx)
    if v == 0:
        tm = ctx.wt("minha")
        if lt < tm:   # de frente, cada olho para um lado
            img = forest()
            ss = SS(W, H, s=2)
            leaves(ss, lt, 5, 6)
            a1 = math.pi + 1.2 * math.sin(lt * 1.7)
            a2 = 0.9 * math.sin(lt * 2.3 + 1.0) - 0.5
            head_front(ss, 960, 560, 430, a1, a2)
            img.alpha_composite(ss.get())
            return A.cam(caption_safe(A.vignette(img, 0.3)), zoom=1.1 - 0.05 * lt / max(0.5, tm), cy=480)
        tp = ctx.wt("piscar")
        u = ease(clamp01((lt - tp + 0.15) / 0.12)); back = ease(clamp01((lt - tp - 0.35) / 0.4))
        tg = u * (1 - back) * 1.2
        img = hook_frame(lt, tongue=tg)
        if 0 < u < 1 or 0 < lt - tp < 0.5:
            ss = SS(W, H, s=1)
            A.speed_lines(ss, lt, 20, 1300, 450, 200, 700, (255, 255, 255, 150), w=4, seed=3, speed=3)
            img.alpha_composite(ss.get())
        return A.cam(img, zoom=1.06, cy=480, dx=8 * math.sin(lt * 50) * u * (1 - back))
    # v1: a cor muda com a luz
    u = easeio(clamp01(lt / max(1.0, ctx.dur - 0.5)))
    MID = ((150, 206, 60), (90, 140, 40), (255, 240, 120), (230, 90, 40))
    pal = pal_mix(CALM, MID, u * 2) if u < 0.5 else pal_mix(MID, HOT, (u - 0.5) * 2)
    return A.cam(hook_frame(lt, pal=pal, rays=0.4 + 0.6 * u), zoom=1.12 - 0.05 * u, cy=460, dx=-30 * u)


def title(ctx, lt):
    v = V(ctx)
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 820, W + 60, 780, 40)
    walk = (lt * 40) % 2600 - 300
    cham(ss, walk, 810 - 0.02 * walk, 200, t=lt, eye=0.3 * math.sin(lt * 2))
    u = A.back(clamp01(lt / 0.5))
    if v == 0:
        ss.rrect(W / 2 - 600, 170, W / 2 + 600, 500, 40, fill=(30, 20, 60, 210), ink=YEL, w=6)
        big_text(ss, W / 2, 260, "UM DIA NA PELE DE", 70 * u)
        big_text(ss, W / 2, 400, "UM CAMALEÃO", 150 * u, YEL)
    else:
        icons = ["OLHOS", "LÍNGUA", "COR", "ULTRAVIOLETA", "OVO"]
        for k, ic in enumerate(icons):
            a = clamp01((lt - 0.4 * k) / 0.4)
            if a <= 0: continue
            x = 240 + k * 360
            col = YEL if k < 3 else (UVB if k == 3 else (255, 150, 120))
            ss.circle(x, 400, 150 * A.back(a), fill=(30, 20, 60, 215), ink=col, w=6)
            big_text(ss, x, 400, ic, (40 if len(ic) > 8 else 62) * a + 1, col)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def chapter(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    u = A.back(clamp01(lt / 0.45))
    ss.circle(W / 2, 340, 150 * u + 1, fill=YEL, ink=INK, w=8)
    ss.text((W / 2, 340), ctx.p.get("num", "1"), int(190 * u) + 1, "anton", fill=INK)
    big_text(ss, W / 2, 600, ctx.p.get("title", ""), 110 * clamp01((lt - 0.2) / 0.4) + 1)
    branch(ss, -60, 860, W + 60, 840, 30)
    x = 300 + lt * 120
    cham(ss, x, 852, 170, t=lt, eye=0.4 * math.sin(lt * 3))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= 1 · quem sou eu
def madagascar_pts(cx, cy, s):
    pts = [(0.15, -1.0), (0.35, -0.75), (0.42, -0.4), (0.5, -0.1), (0.38, 0.3), (0.28, 0.7), (0.05, 1.0),
           (-0.25, 0.9), (-0.38, 0.5), (-0.32, 0.1), (-0.42, -0.25), (-0.15, -0.55), (0.0, -0.85)]
    return [(cx + x * s * 0.5, cy + y * s) for x, y in A.spline(pts, 6)]


def africa_pts(cx, cy, s):
    pts = [(-0.6, -0.9), (0.0, -1.0), (0.45, -0.75), (0.75, -0.35), (0.6, -0.05), (0.45, 0.35), (0.2, 0.8),
           (0.0, 1.0), (-0.15, 0.7), (-0.2, 0.2), (-0.55, -0.05), (-0.9, -0.3), (-0.85, -0.7)]
    return [(cx + x * s, cy + y * s) for x, y in A.spline(pts, 6)]


def mapsc(ctx, lt):
    v = V(ctx)
    img = A.vgrad(W, H, [(0, (40, 110, 170)), (1, (20, 60, 110))])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(3)
    for k in range(40):
        y = rng.uniform(0, H); x = (rng.uniform(0, W) + lt * 20) % W
        ss.line([(x, y), (x + 40, y)], (255, 255, 255, 60), 3)
    if v == 0:
        z = ease(clamp01(lt / 2.5))
        ax, ay, asz = lerp(760, 300, z), 420, lerp(360, 520, z)
        ss.poly(africa_pts(ax, ay, asz), fill=(214, 186, 120), ink=INK, w=5)
        mx, my, ms = lerp(1180, 1250, z), lerp(560, 440, z), lerp(150, 360, z)
        ss.poly(madagascar_pts(mx, my, ms), fill=(90, 190, 120), ink=INK, w=5)
        big_text(ss, ax, ay - 40, "ÁFRICA", 60, (255, 240, 200))
        a = U(ctx, lt, ctx.wt("madagascar") - 0.2, 0.5)
        if a > 0:
            ss.circle(mx, my, ms * 1.1, ink=(*YEL, int(255 * a)), w=8)
            cham(ss, mx + ms * 0.95, my + ms * 0.25, 240 * a + 1, t=lt, eye=-0.3)
        tc = ctx.wt("centímetros")
        r = U(ctx, lt, tc - 0.6, 0.5)
        if r > 0:
            ss.rrect(1380, 120, 1840, 260, 30, fill=(20, 20, 40, 210), ink=YEL, w=5)
            big_text(ss, 1610, 190, "45 cm", 90 * A.back(r), YEL)
    elif v == 1:
        tt = ctx.wt("metade")
        n = 200
        cols = 25
        for k in range(n):
            a = clamp01(lt * 2.2 - k / 60)
            if a <= 0: continue
            x = 330 + (k % cols) * 52; y = 190 + (k // cols) * 62
            mad = k < 90 and lt > tt - 0.3
            ss.circle(x, y, 20 * A.back(a), fill=(90, 190, 120) if mad else (214, 186, 120), ink=INK, w=3)
        big_text(ss, W / 2, 740, "200+", 120 * U(ctx, lt, 0.2, 0.5) + 1, YEL)
        if lt > tt - 0.3:
            ss.rrect(1460, 640, 1860, 820, 30, fill=(20, 20, 40, 210), ink=(90, 190, 120), w=5)
            big_text(ss, 1660, 730, "QUASE METADE: MADAGASCAR", 34, (150, 240, 170))
    else:   # sudoeste: Labord
        mx, my, ms = 960, 440, 400
        ss.poly(madagascar_pts(mx, my, ms), fill=(214, 170, 100), ink=INK, w=5)
        a = U(ctx, lt, 0.4, 0.8)
        ss.circle(mx - 60, my + 170, 120 * a + 1, fill=(255, 120, 60, 120), ink=(255, 120, 60), w=6)
        big_text(ss, mx - 60, my + 170, "SUDOESTE", 40 * a + 1, WHITE)
        tc = ctx.wt("contados")
        c = U(ctx, lt, tc - 1.5, 1.2)
        if c > 0:
            ss.rrect(1340, 150, 1840, 420, 30, fill=(20, 20, 40, 210), ink=YEL, w=5)
            big_text(ss, 1590, 230, f"{int(400 * c)} BICHOS", 70, YEL)
            big_text(ss, 1590, 340, "5 TEMPORADAS", 54, WHITE)
        ts = ctx.wt("seca")
        if lt > ts - 0.2:
            big_text(ss, 420, 260, "SECA LONGA", 70, (255, 200, 120))
            big_text(ss, 420, 360, "CHUVA CURTA", 70, (140, 210, 255))
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=6)


def seed_sprite(ss, x, y, s):
    ss.poly(A.spline([(x - s * 0.25, y), (x, y - s), (x + s * 0.25, y), (x, y + s * 0.15)], 8), fill=(60, 50, 46), ink=INK, w=3)
    for k in range(3):
        ss.line([(x - s * 0.1 + k * s * 0.1, y - s * 0.8), (x - s * 0.1 + k * s * 0.1, y - s * 0.05)], (220, 220, 210), 4)


def sizes(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 720, W + 60, 700, 50)
    tg = ctx.wt("girassol"); tm = ctx.wt("metro")
    a = U(ctx, lt, tg - 1.0, 0.6)
    # o pequenininho e a semente (lado esquerdo, em lupa)
    ss.circle(420, 400, 260, fill=(255, 255, 255, 60), ink=WHITE, w=8)
    seed_sprite(ss, 330, 520, 150 * a + 1)
    cham(ss, 480, 520, 190 * a + 1, pal=((150, 110, 70), (100, 70, 40), (200, 170, 110), (120, 90, 60)), t=lt)
    if a > 0.5: big_text(ss, 420, 150, "~2 cm", 60, YEL)
    ss.line([(420 + 180, 600), (700, 700)], WHITE, 6)
    b = U(ctx, lt, tm - 1.2, 0.8)
    if b > 0:
        cham(ss, 1340, 705, 640 * b + 1, pal=((80, 140, 70), (50, 96, 50), (230, 220, 120), (200, 120, 60)), t=lt, eye=0.2)
        ss.line([(1000, 160), (1700, 160)], WHITE, 6)
        big_text(ss, 1350, 110, "+ de 50 cm", 60, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def foot(ss, x, y, s, close=1.0, pal=CALM, back=False):
    """pé em pinça visto de lado, abraçando o galho (centro do galho em x,y; s = raio do galho)"""
    body, dark, _, _ = pal
    ss.line([(x, y - s * 2.6), (x, y - s * 1.1)], dark, s * 0.7)
    ss.line([(x, y - s * 2.6), (x, y - s * 1.1)], body, s * 0.55)
    for side, n in ((-1, 2 if not back else 3), (1, 3 if not back else 2)):
        ang0 = -math.pi / 2 + side * 0.3
        ang1 = ang0 + side * lerp(0.5, 2.0, close)
        pts = []
        for k in range(14):
            f = k / 13
            a = lerp(ang0, ang1, f)
            r = s * 1.15
            pts.append((x + math.cos(a) * r, y + math.sin(a) * r))
        ss.line(pts, dark, s * (0.42 + 0.08 * n))
        ss.line(pts, body, s * (0.3 + 0.08 * n))
        ex, ey = pts[-1]
        ss.circle(ex, ey, s * 0.1, fill=(250, 240, 220))
        big_text(ss, x + side * s * 1.9, y - s * 1.6, str(n), s * 0.6, YEL)


def hand(ctx, lt):
    v = V(ctx)
    if v == 0:
        img = forest()
        ss = SS(W, H, s=2)
        bx, by, r = 960, 480, 130
        ss.line([(-60, by), (W + 60, by)], BR_D, r * 2 + 12)
        ss.line([(-60, by), (W + 60, by)], BR, r * 2)
        cl = U(ctx, lt, ctx.wt("pinça") - 0.4, 1.0)
        cl2 = U(ctx, lt, ctx.wt("abraço") - 0.3, 0.4)
        foot(ss, bx, by, r, close=lerp(0.2, 1.0, max(cl * 0.6, cl2)))
        img.alpha_composite(ss.get())
        return fin(img, lt, z=1.04)
    img = A.vgrad(W, H, [(0, (60, 40, 70)), (1, (30, 20, 40))])
    ss = SS(W, H, s=2)
    ss.circle(700, 430, 330, fill=(236, 200, 170), ink=WHITE, w=10)
    rng = np.random.default_rng(6)
    for k in range(70):
        a = rng.uniform(0, 2 * math.pi); r = 300 * math.sqrt(rng.uniform(0, 1))
        x, y = 700 + math.cos(a) * r, 430 + math.sin(a) * r
        h = 18 + 6 * math.sin(lt * 3 + k)
        ss.poly([(x - 9, y + 8), (x, y - h), (x + 9, y + 8)], fill=(200, 150, 120), ink=(120, 80, 60), w=2)
    big_text(ss, 700, 820, "SOLA (MICROSCÓPIO)", 50)
    a = U(ctx, lt, ctx.wt("atrito") - 0.2, 0.5)
    for k in range(3):
        y = 260 + k * 160
        A.arrow(ss, 1500, y, 1500 - 300 * a, y, (255, 150, 80), w=26)
    big_text(ss, 1480, 760, "ATRITO", 80 * a + 1, (255, 150, 80))
    tc = ctx.wt("cola")
    if lt > tc - 0.2:
        ss.rrect(1180, 100, 1800, 190, 30, fill=(20, 20, 40, 220), ink=(255, 90, 90), w=5)
        big_text(ss, 1490, 145, "SEM COLA (≠ LAGARTIXA)", 44, (255, 160, 160))
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=6)


def tail(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 620, 760, 600, 50)
    branch(ss, 1160, 520, W + 60, 500, 50)
    ts = ctx.wt("atravesso")
    u = ease(clamp01((lt - ts + 0.3) / 2.0))
    x = lerp(560, 1060, u); y = lerp(600, 560, u)
    cham(ss, x, y, 460, t=lt, eye=-0.2)
    # cauda enrolada no galho de trás
    a = U(ctx, lt, ctx.wt("enrola") - 0.4, 0.8)
    cx, cy = 520, 610
    pts = [(cx + math.cos(k * 0.35) * 40, cy + math.sin(k * 0.35) * 40) for k in range(int(18 * a) + 2)]
    ss.line([(x - 0.4 * 460, y - 0.2 * 460), (cx + 40, cy)], CALM[1], 34)
    ss.line([(x - 0.4 * 460, y - 0.2 * 460), (cx + 40, cy)], CALM[0], 24)
    ss.line(pts, CALM[0], 24)
    if a > 0.5:
        ss.circle(cx, cy, 90, ink=YEL, w=6)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def sway(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    sw = math.sin(lt * 2.2)
    for k in range(7):
        leaf(ss, 160 + k * 270, 230 + 40 * (k % 2), 150, 0.3 + 0.25 * sw, FOL if k % 2 else FOL_L, 0, k)
    branch(ss, -60, 700, W + 60, 670, 46)
    x = 500 + lt * 60 + 40 * sw
    cham(ss, x, 690, 520, t=lt, eye=0.2 * sw)
    A.arrow(ss, x - 120, 300, x + 120, 300, WHITE, w=18) if sw > 0 else A.arrow(ss, x + 120, 300, x - 120, 300, WHITE, w=18)
    tp = ctx.wt("problema")
    a = U(ctx, lt, tp - 1.4, 0.5)
    if a > 0:
        for k, ic in enumerate(["OLHO", "LÍNGUA", "COR"]):
            f = A.back(clamp01(a * 2 - k * 0.4))
            ss.circle(1300 + k * 200, 440, 85 * f + 1, fill=(30, 20, 60, 220), ink=YEL, w=5)
            big_text(ss, 1300 + k * 200, 440, ic, 36 * f + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 2 · os olhos
def eye(ctx, lt):
    v = V(ctx)
    if v == 0:
        img = forest()
        ss = SS(W, H, s=2)
        tl = ctx.wt("lado")
        sweep = U(ctx, lt, tl - 1.4, 1.6)
        ang = math.pi + lerp(0.2, -0.9, 0.5 + 0.5 * math.sin(lt * 1.4)) if sweep < 0.01 else \
            math.pi * (1 - 0.5 * (1 + math.sin(lt * 2.0)) * sweep) + 0.0
        eye_turret(ss, 960, 440, 330, ang, look=0.5, pr=0.13)
        tp = ctx.wt("pupila")
        a = U(ctx, lt, tp - 0.3, 0.5)
        if a > 0 and sweep < 0.3:
            px, py = 960 + math.cos(ang) * 165, 440 + math.sin(ang) * 165
            A.arrow(ss, px + 260, py - 240, px + 60, py - 50, YEL, w=20)
            big_text(ss, px + 330, py - 290, "FURINHO", 54, YEL)
        if sweep > 0:
            for s_ in (-1, 1):
                pts = [(960 + math.cos(a_) * 420, 440 + math.sin(a_) * 420) for a_ in np.linspace(math.pi * 0.5 - s_ * 0.2, math.pi * 0.5 - s_ * 1.5, 20)]
            pts = [(960 + math.cos(a_) * 430, 440 + math.sin(a_) * 430) for a_ in np.linspace(-math.pi * 0.95, -math.pi * 0.05, 30)]
            ss.line(pts[:max(2, int(30 * sweep))], YEL, 10)
            big_text(ss, 1500, 220, "~180°", 90 * sweep + 1, YEL)
        img.alpha_composite(ss.get())
        return fin(img, lt, z=1.02, amp=4)
    # v1: visto de cima, campos de visão
    img = A.vgrad(W, H, [(0, (40, 90, 80)), (1, (20, 50, 46))])
    ss = SS(W, H, s=2)
    cx, cy = 960, 430
    a = U(ctx, lt, 0.2, 1.2)
    for side in (-1, 1):
        base = math.pi if side < 0 else 0.0
        span = lerp(0.3, 1.0, a) * math.pi * 0.95
        pts = [(cx + side * 60, cy)] + [(cx + side * 60 + math.cos(base + t_) * 600, cy + math.sin(base + t_) * 600)
                                        for t_ in np.linspace(-span, span, 40)]
        ss.poly(pts, fill=((255, 210, 80, 70) if side < 0 else (120, 220, 255, 70)))
    # cabeça vista de cima
    ss.poly(A.spline([(cx, cy - 170), (cx + 70, cy - 40), (cx + 60, cy + 120), (cx, cy + 160), (cx - 60, cy + 120), (cx - 70, cy - 40)], 8),
            fill=CALM[0], ink=INK, w=5)
    ss.circle(cx - 70, cy - 30, 40, fill=CALM[0], ink=INK, w=4); ss.circle(cx + 70, cy - 30, 40, fill=CALM[0], ink=INK, w=4)
    ss.poly([(cx - 30, cy + 200), (cx + 30, cy + 200), (cx, cy + 600)], fill=(0, 0, 0, 120))
    tm = ctx.wt("mosca")
    if lt > tm - 0.6:
        fx, fy = cx + 200 * math.sin(lt * 3), cy + 420
        ss.ellipse(fx, fy, 22, 14, fill=(30, 30, 30)); ss.ellipse(fx - 10, fy - 14, 16, 8, fill=(220, 230, 255, 200))
        ss.circle(fx, fy, 50, ink=(255, 80, 80), w=5)
    big_text(ss, cx, 950 - 120, "", 10)
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def view_sky(t, w, h):
    img = A.vgrad(w, h, [(0, (110, 170, 236)), (1, (220, 236, 250))])
    ss = SS(w, h, s=2)
    for k in range(3):
        ss.ellipse((100 + k * 220 + 30 * t) % (w + 200) - 100, 150 + k * 100, 120, 40, fill=(255, 255, 255, 220))
    bx, by = w / 2 + 60 * math.sin(t * 0.7), h * 0.45
    ss.poly([(bx - 160, by + 14), (bx - 44, by - 8), (bx, by - 22), (bx + 44, by - 8), (bx + 160, by + 14),
             (bx + 36, by + 14), (bx, by + 36), (bx - 36, by + 14)], fill=(40, 40, 50))
    img.alpha_composite(ss.get()); return img


def view_leaves(t, w, h, found=0.0, lock=0.0, book=False):
    img = A.vgrad(w, h, [(0, (150, 200, 170)), (1, (60, 120, 100))])
    ss = SS(w, h, s=2)
    rng = np.random.default_rng(12)
    for k in range(9):
        leaf(ss, rng.uniform(0, w) + 40 * math.sin(t * 0.8) * (1 - found), rng.uniform(0, h), rng.uniform(80, 140),
             rng.uniform(-1, 1), FOL if k % 2 else FOL_L, t, k)
    if book:
        ss.rrect(w / 2 - 170, h / 2 - 120, w / 2 + 170, h / 2 + 120, 12, fill=(250, 246, 230), ink=INK, w=5)
        ss.line([(w / 2, h / 2 - 120), (w / 2, h / 2 + 120)], INK, 4)
        for k in range(7):
            yy = h / 2 - 90 + k * 28 - (t * 30) % 28
            ss.line([(w / 2 - 150, yy), (w / 2 - 20, yy)], (120, 120, 130), 5)
            ss.line([(w / 2 + 20, yy), (w / 2 + 150, yy)], (120, 120, 130), 5)
    if found > 0:
        cricket(ss, w / 2 + 20, h / 2 + 40, 190 * A.back(found), t)
    if lock > 0:
        r = lerp(300, 150, lock)
        ss.circle(w / 2, h / 2, r, ink=(255, 70, 70), w=8)
        for q in range(4):
            a = q * math.pi / 2
            ss.line([(w / 2 + math.cos(a) * (r - 40), h / 2 + math.sin(a) * (r - 40)),
                     (w / 2 + math.cos(a) * (r + 40), h / 2 + math.sin(a) * (r + 40))], (255, 70, 70), 8)
    img.alpha_composite(ss.get()); return img


def circle_cut(src, r):
    w, h = src.size
    c = src.crop((w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r))
    m = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    out = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0)); out.paste(c, (0, 0), m)
    return out


def twoeyes(ctx, lt):
    v = V(ctx)
    img = A.vgrad(W, H, [(0, (30, 70, 70)), (1, (12, 34, 36))])
    r = 300
    if v == 0:
        left = view_sky(lt, 700, 700); right = view_leaves(lt, 700, 700)
        t1 = ctx.wt("céu"); t2 = ctx.wt("comida")
        hl1 = U(ctx, lt, t1 - 0.2, 0.3) * (1 - U(ctx, lt, t2 - 0.6, 0.3)); hl2 = U(ctx, lt, t2 - 0.3, 0.3)
    elif v == 1:
        left = view_leaves(lt, 700, 700, book=True); right = view_leaves(lt + 3, 700, 700, book=True)
        hl1 = hl2 = 0.5 + 0.5 * math.sin(lt * 4)
    else:
        tj = ctx.wt("junto")
        found = U(ctx, lt, ctx.wt("grilo") - 0.2, 0.4)
        sync = U(ctx, lt, tj - 0.4, 0.9)
        right = view_leaves(lt, 700, 700, found=found, lock=sync)
        left = view_sky(lt, 700, 700) if sync < 0.5 else view_leaves(lt, 700, 700, found=found, lock=sync)
        hl1 = hl2 = sync
    merge = U(ctx, lt, ctx.wt("sincronizam") - 0.3, 0.8) if v == 2 else 0.0
    xl = lerp(560, 760, merge); xr = lerp(1360, 1160, merge)
    img.alpha_composite(circle_cut(left, r), (int(xl - r), 380 - r))
    img.alpha_composite(circle_cut(right, r), (int(xr - r), 380 - r))
    ss = SS(W, H, s=2)
    ss.circle(xl, 380, r, ink=A.mixc(WHITE, YEL, hl1), w=10)
    ss.circle(xr, 380, r, ink=A.mixc(WHITE, YEL, hl2), w=10)
    lab = ("OLHO 1: CÉU", "OLHO 2: COMIDA") if v == 0 else (("OLHO 1", "OLHO 2") if v == 1 else ("OLHO 1", "OLHO 2: GRILO"))
    big_text(ss, xl, 380 + r + 50, lab[0], 50); big_text(ss, xr, 380 + r + 50, lab[1], 50, YEL)
    # as duas torres na borda de baixo (POV)
    a1 = math.pi + 0.6 * math.sin(lt * 2.1) if v != 2 else lerp(math.pi + 0.5, -0.6, U(ctx, lt, ctx.wt("junto") - 0.4, 0.9))
    a2 = -0.4 + 0.5 * math.sin(lt * 1.6 + 1)
    eye_turret(ss, 120, 1000, 190, a1 - 0.6, look=0.45)
    eye_turret(ss, 1800, 1000, 190, a2 - 0.6, look=0.45)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.02, ease(clamp01(lt / 0.8))), cy=500)


def focus(ctx, lt):
    v = V(ctx)
    if v == 0:
        img = xbg()
        ss = SS(W, H, s=2)
        tx, ty = 960, 220
        cricket(ss, tx, ty + 40, 160, lt)
        # você: 2 olhos, triângulo
        a = U(ctx, lt, ctx.wt("você") - 0.2, 0.5)
        hx = 500
        ss.circle(hx, 640, 170, fill=(236, 186, 156), ink=INK, w=5)
        for ex in (hx - 60, hx + 60):
            ss.circle(ex, 610, 26, fill=WHITE, ink=INK, w=3); ss.circle(ex + 6, 600, 12, fill=INK)
            ss.line([(ex, 590), (lerp(ex, tx, a), lerp(590, ty, a))], (*YEL, 220), 5)
        big_text(ss, hx, 860, "2 OLHOS", 60)
        b = U(ctx, lt, ctx.wt("só") - 0.4, 0.5)
        if b > 0:
            cx = 1420
            eye_turret(ss, cx, 640, 140, -2.0, look=0.4)
            for k in range(3):
                rr = 160 + k * 40 + 10 * math.sin(lt * 4 + k)
                ss.circle(cx, 640, rr, ink=(*UVB, 200 - k * 50), w=5)
            ss.line([(cx - 40, 560), (lerp(cx, tx, b), lerp(560, ty, b))], (*UVB, 230), 6)
            big_text(ss, cx, 860, "1 OLHO", 60, UVB)
        img.alpha_composite(ss.get())
        return fin(img, lt, amp=4)
    # v1: Visão do Bicho — o foco
    tn = ctx.wt("nítido")
    f = U(ctx, lt, tn - 1.5, 1.6)
    src = A.vgrad(W, H, [(0, (150, 200, 170)), (1, (70, 130, 110))])
    ss = SS(W, H, s=2)
    leaf(ss, 960, 470, 380, -0.1, FOL_L, lt, 1)
    cricket(ss, 960, 420, 300, lt)
    src.alpha_composite(ss.get())
    img = src.filter(ImageFilter.GaussianBlur(lerp(26, 0.1, f)))
    ss = SS(W, H, s=2)
    # anel do foco e distância
    ss.circle(960, 440, 380, ink=WHITE, w=6)
    for k in range(24):
        a = k / 24 * 2 * math.pi + f * 3
        ss.line([(960 + math.cos(a) * 380, 440 + math.sin(a) * 380), (960 + math.cos(a) * 410, 440 + math.sin(a) * 410)], WHITE, 5)
    ss.rrect(1420, 120, 1840, 260, 30, fill=(20, 20, 40, 210), ink=YEL, w=5)
    d = lerp(40, 16, f)
    big_text(ss, 1630, 190, f"{d:.0f} cm" if f < 0.98 else "16 cm", 80, YEL if f > 0.98 else WHITE)
    tp = ctx.wt("tapado")
    p = U(ctx, lt, tp - 0.3, 0.5)
    if p > 0:   # tapa-olho: só um olho aberto
        ss.rrect(140, 120, 560, 330, 30, fill=(20, 20, 40, 220), ink=WHITE, w=5)
        ss.circle(260, 225, 60, fill=(30, 30, 30), ink=WHITE, w=4)
        eye_turret(ss, 440, 225, 70, 0.0, look=0.4)
        big_text(ss, 350, 380, "ACERTOU!" if lt > ctx.wt("alvo") - 0.1 else "", 54, (120, 255, 140))
    img.alpha_composite(ss.get())
    return caption_safe(A.cam(img, zoom=1.02 + 0.02 * f))


def lens(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    tj = ctx.wt("juntar")
    # sua lente (convergente) à esquerda
    lx, ly = 520, 380
    ss.poly(A.ell_pts(lx, ly, 40, 200, 0, 40), fill=(180, 220, 255, 160), ink=WHITE, w=4)
    a = U(ctx, lt, 0.3, 1.0)
    for k in (-1, -0.5, 0.5, 1):
        y0 = ly + k * 150
        ss.line([(lx - 380, y0), (lx, y0)], (*YEL, 220), 5)
        ss.line([(lx, y0), (lerp(lx, lx + 320, a), lerp(y0, ly, a))], (*YEL, 220), 5)
    big_text(ss, lx, 700, "SUA LENTE: JUNTA", 54)
    b = U(ctx, lt, tj - 0.6, 1.0)
    rx = 1380
    pts = [(rx - 70, ly - 200), (rx + 70, ly - 200), (rx + 20, ly), (rx + 70, ly + 200), (rx - 70, ly + 200), (rx - 20, ly)]
    ss.poly(A.spline(pts, 6), fill=(120, 255, 200, 160 if b > 0 else 60), ink=WHITE, w=4)
    for k in (-1, -0.5, 0.5, 1):
        y0 = ly + k * 120
        ss.line([(rx - 380, y0), (rx, y0)], (*UVB, 230), 5)
        ss.line([(rx, y0), (rx + 340 * b, y0 + k * 160 * b)], (*UVB, 230), 5)
    big_text(ss, rx, 700, "A MINHA: ESPALHA", 54, (120, 255, 200))
    tt = ctx.wt("teleobjetiva")
    c = U(ctx, lt, tt - 0.3, 0.5)
    if c > 0:   # câmera com teleobjetiva
        ss.rrect(820, 160 - 40, 1080, 300 - 40, 20, fill=(40, 40, 50), ink=WHITE, w=4)
        ss.rrect(1080, 175 - 40, 1080 + 200 * c, 285 - 40, 14, fill=(70, 70, 80), ink=WHITE, w=4)
        ss.circle(950, 190, 40, fill=(30, 60, 90), ink=WHITE, w=3)
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def tease(ctx, lt):
    v = V(ctx)
    if v == 0:   # mira travada
        img = forest()
        ss = SS(W, H, s=2)
        branch(ss, -60, 640, W + 60, 600, 46)
        cricket(ss, 1500, 600, 170, lt)
        cham(ss, 520, 630, 520, t=lt, eye=0.05)
        r = lerp(320, 130, U(ctx, lt, 0.3, 1.5))
        ss.circle(1500, 540, r, ink=(255, 70, 70), w=8)
        big_text(ss, 960, 160, "3… 2… 1…", 90 * clamp01(lt / 0.6) + 1, YEL)
        img.alpha_composite(ss.get())
        return A.cam(caption_safe(A.vignette(img, 0.4)), zoom=1.02 + 0.06 * lt / max(1, ctx.dur), cx=1300, cy=520)
    if v == 1:   # ossos
        img = forest()
        ss = SS(W, H, s=2)
        branch(ss, -60, 700, W + 60, 680, 46)
        u = U(ctx, lt, ctx.wt("ossos") - 0.6, 0.8)
        cham(ss, 960, 690, 640, pal=pal_mix(CALM, ((60, 40, 120), (30, 20, 70), (160, 120, 255), (60, 40, 120)), u), t=lt, xray=u * 0.8)
        if u > 0:
            rng = np.random.default_rng(5)
            for k in range(14):
                x = 960 + 640 * rng.uniform(0.32, 0.6); y = 690 - 640 * rng.uniform(0.5, 0.68)
                ss.circle(x, y, 10 * u, fill=(*UVB, int(255 * u)))
            big_text(ss, 960, 140, "?", 160 * u + 1, UVB)
        img.alpha_composite(ss.get())
        return fin(img, lt)
    # v2: um ovo na terra seca
    img = drybg()
    ss = SS(W, H, s=2)
    ss.rect(0, 620, W, H, (150, 92, 52, 255))
    u = U(ctx, lt, 0.4, 1.0)
    for k in range(5):
        ss.ellipse(560 + k * 200, 760, 46, 62, fill=(250, 240, 220), ink=INK, w=4)
    big_text(ss, 960, 220, "MAIS RÁPIDO QUE TODOS", 70 * u + 1, (255, 120, 60))
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 3 · a língua
def xhead(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    s = 1000
    cham(ss, 520, 1020, s, pal=((90, 80, 170), (50, 44, 110), (190, 170, 255), (90, 80, 170)), t=lt, xray=1.0)
    mx, my = 520 + 0.6 * s, 1020 - 0.4 * s
    a = U(ctx, lt, ctx.wt("osso") - 0.3, 0.6)
    ss.line([(mx - 520, my + 70), (lerp(mx - 520, mx - 60, a), my + 20)], BONE, 18)
    t = U(ctx, lt, ctx.wt("enrolada") - 0.3, 0.6)
    if t > 0:
        for k in range(10):
            x = mx - 470 + k * 42
            ss.ellipse(x, my + 50 - k * 3, 26, 46 * t, fill=(*TONGUE, 230), ink=TONGUE_D, w=3)
    c = U(ctx, lt, ctx.wt("colágeno") - 0.3, 0.8)
    if c > 0:
        for j in range(3):
            pts = [(mx - 500 + f * 440, my + 46 + (34 + j * 16) * math.sin(f * 30 + j + lt * 2)) for f in np.linspace(0, 1, 120)]
            ss.line(pts[:max(2, int(120 * c))], COLL, 5)
    big_text(ss, 1400, 260, "OSSO", 60 * a + 1, BONE)
    big_text(ss, 1400, 380, "LÍNGUA", 60 * t + 1, TONGUE)
    big_text(ss, 1400, 500, "COLÁGENO", 60 * c + 1, COLL)
    tt = ctx.wt("tendões")
    if lt > tt - 0.3:
        big_text(ss, 1400, 620, "= SEUS TENDÕES", 46, WHITE)
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def springs(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    te = ctx.wt("estica")
    st = ease(clamp01((lt - te + 0.3) / 1.6))
    y = 420
    ss.rrect(160, y - 36, 1300, y + 36, 36, fill=BONE, ink=INK, w=5)
    L = lerp(520, 1080, st)
    for j, amp in enumerate((100, 140, 180)):
        pts = [(180 + f * L, y + amp * math.sin(f * 14 * 2 * math.pi + j)) for f in np.linspace(0, 1, 260)]
        ss.line(pts, (*A.mixc(COLL, (255, 90, 170), st), 255 - j * 40), 7 - j)
    sq = 1 - 0.25 * st * (0.6 + 0.4 * math.sin(lt * 8))
    mx = lerp(380, 300, st)
    ss.ellipse(mx, y, 80, 250 * sq, ink=MUSC, w=24)
    big_text(ss, mx, 110, "MÚSCULO", 50, MUSC)
    # estilingue à direita
    sx, sy = 1620, 560
    ss.line([(sx, sy + 260), (sx, sy + 40)], (150, 96, 58), 30)
    ss.line([(sx, sy + 40), (sx - 110, sy - 150)], (150, 96, 58), 26)
    ss.line([(sx, sy + 40), (sx + 110, sy - 150)], (150, 96, 58), 26)
    py = sy - 150 + lerp(0, 260, st)
    ss.line([(sx - 110, sy - 150), (sx, py)], COLL, 10); ss.line([(sx + 110, sy - 150), (sx, py)], COLL, 10)
    ss.circle(sx, py, 30, fill=TONGUE, ink=INK, w=5)
    gauge(ss, 520, 720, 700, 60, st, YEL, "ENERGIA", f"{int(100 * st)}%")
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def lockv(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    leaf(ss, 960, 470, 360, -0.1, FOL_L, lt, 1)
    cricket(ss, 960, 430, 260, lt)
    tj = ctx.wt("juntos")
    u = U(ctx, lt, tj - 1.2, 1.2)
    # duas miras chegando dos lados e virando uma só
    for side in (-1, 1):
        cx = 960 + side * lerp(520, 0, u)
        r = lerp(220, 170, u)
        ss.circle(cx, 400, r, ink=(255, 70, 70) if u > 0.95 else (255, 255, 255), w=8)
    eye_turret(ss, 150, 960, 200, -0.5 + 0.5 * u - 0.2, look=0.45)
    eye_turret(ss, 1770, 960, 200, math.pi + 0.5 - 0.5 * u + 0.2, look=0.45)
    if u > 0.95: big_text(ss, 960, 110, "TRAVADO", 80, (255, 90, 90))
    img.alpha_composite(ss.get())
    return A.cam(caption_safe(img), zoom=1.06 - 0.04 * u, cy=480)


def shot(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 660, W + 60, 640, 46)
    ts = ctx.wt("solto") + 0.2
    u = ease(clamp01((lt - ts) / 0.22))
    back = ease(clamp01((lt - ctx.wt("segundo") - 0.2) / 0.5))
    s = 420
    reach = 1.65 * s
    (mx, my), (tx, ty) = cham(ss, 360, 650, s, t=lt, eye=0.0, tongue=u * (1 - back) * 1.65, tang=0.0)
    cricket(ss, 360 + 0.63 * s + reach + 60 - 600 * back, 650 - 0.42 * s + 30, 130, lt * (1 - back))
    if 0 < lt - ts < 0.5:
        A.speed_lines(ss, lt, 24, 1300, 380, 150, 700, (255, 255, 255, 160), w=4, seed=2, speed=3)
    m = U(ctx, lt, ctx.wt("vez") - 0.2, 0.6)
    if m > 0:   # régua: corpo × língua
        y = 820 - 140
        x0 = 360 - 0.48 * s; x1 = 360 + 0.64 * s
        ss.line([(x0, y), (x1, y)], WHITE, 8); big_text(ss, (x0 + x1) / 2, y - 40, "CORPO", 40)
        ss.line([(mx, y - 100), (mx + reach * m, y - 100)], TONGUE, 10)
        big_text(ss, mx + reach * m / 2, y - 140, "LÍNGUA 1,5×", 44, TONGUE)
    img.alpha_composite(ss.get())
    shake = 12 * max(0.0, 1 - abs(lt - ts - 0.1) * 5)
    return A.cam(caption_safe(img), zoom=1.03, dx=shake * math.sin(lt * 60), dy=shake * math.cos(lt * 50))


def pygmy(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    ss.line([(-60, 600), (W + 60, 560)], BR_D, 60); ss.line([(-60, 600), (W + 60, 560)], BR, 50)
    finger(ss, 760, 760, 1300, 200)
    tg = ctx.wt("dispara")
    u = ease(clamp01((lt - tg) / 0.18)); back = ease(clamp01((lt - tg - 2.2) / 0.5))
    cs = 330
    cham(ss, 420, 585, cs, pal=((150, 116, 72), (100, 74, 44), (210, 190, 120), (120, 90, 60)), t=lt, eye=0.1,
         tongue=u * (1 - back) * 2.3, tang=0.0)
    cricket(ss, 420 + 0.63 * cs + 2.3 * cs + 30, 585 - 0.42 * cs + 30, 90, lt)
    ts_ = ctx.wt("menor")
    a = U(ctx, lt, ts_ - 0.3, 0.5)
    if a > 0:
        big_text(ss, 1400, 160, "MENOR = TIRO MAIS FORTE", 54 * a + 1, YEL)
    g = U(ctx, lt, ctx.wt("264") - 0.2, 0.4)
    if g > 0:
        big_text(ss, 1400, 330, "264 G", 170 * A.back(g), YEL)
    big_text(ss, 1300, 860 - 60, "SEU DEDO", 46, (255, 236, 200))
    img.alpha_composite(ss.get())
    return A.cam(caption_safe(img), zoom=1.03, dx=10 * math.sin(lt * 50) * u * (1 - back))


def astro(ctx, lt):
    img = A.vgrad(W, H, [(0, (20, 30, 70)), (1, (60, 40, 90))])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(7)
    for k in range(80):
        ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), fill=(255, 255, 255, 180))
    x0 = 420
    u3 = U(ctx, lt, ctx.wt("3") - 0.4, 0.5)
    ss.rect(x0, 260, x0 + 3 / 264 * 1300 * u3 + 6, 380, (120, 190, 255, 255))
    big_text(ss, x0 - 30, 320, "ASTRONAUTA", 50, (200, 230, 255), anchor="rm")
    big_text(ss, x0 + 40, 320, "3 G", 60 * u3 + 1, (200, 230, 255), anchor="lm")
    w = 1300 * ease(clamp01(lt / 0.9))
    ss.rect(x0, 500, x0 + w, 620, (*TONGUE, 255))
    big_text(ss, x0 - 30, 560, "LÍNGUA", 50, TONGUE, anchor="rm")
    big_text(ss, x0 + w - 20, 560, "264 G", 80, YEL, anchor="rm")
    big_text(ss, 960, 780 - 40, "88 VEZES MAIS", 80 * U(ctx, lt, ctx.wt("3") + 0.3, 0.5) + 1, YEL)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.06, 1.0, ease(clamp01(lt / 1.0))))


def cold(ctx, lt):
    img = A.vgrad(W, H, [(0, (190, 210, 230)), (1, (120, 150, 170))])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(9)
    for k in range(60):
        x = (rng.uniform(0, W) + 20 * lt) % W; y = (rng.uniform(0, H) + 40 * lt * rng.uniform(0.5, 1.5)) % H
        ss.circle(x, y, rng.uniform(2, 5), fill=(255, 255, 255, 200))
    branch(ss, -60, 640, W + 60, 620, 46)
    tf = ctx.wt("fria")
    tn = ctx.wt("não")
    u = ease(clamp01((lt - tn + 0.1) / 0.18)); back = ease(clamp01((lt - tn - 0.6) / 0.4))
    cham(ss, 400 + 10 * lt, 630, 420, pal=DARK, t=lt * 0.3, eye=0.05, tongue=u * (1 - back) * 1.6, tang=0.0)
    cricket(ss, 400 + 0.63 * 420 + 1.6 * 420 + 40, 630 - 0.42 * 420 + 30, 110, lt)
    # termômetro
    ss.rrect(1680, 120, 1740, 520, 30, fill=WHITE, ink=INK, w=4)
    ss.circle(1710, 550, 50, fill=(90, 160, 255), ink=INK, w=4)
    ss.rect(1696, 380, 1724, 540, (90, 160, 255, 255))
    big_text(ss, 1580, 330, "FRIO", 60, (60, 120, 220))
    a = U(ctx, lt, ctx.wt("corpo") - 0.2, 0.4)
    if a > 0:
        gauge(ss, 460, 120, 600, 54, 0.2, (120, 140, 160), "CORPO", "LENTO")
    if u > 0:
        gauge(ss, 460, 210, 600, 54, 1.0, TONGUE, "LÍNGUA", "RÁPIDA")
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def sticky(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    leaf(ss, 1100, 600, 420, -0.12, FOL_L, lt, 1)
    tg = ctx.wt("gruda"); tv = ctx.wt("volta")
    back = ease(clamp01((lt - tv) / 1.2))
    hit = ease(clamp01((lt - tg + 0.4) / 0.3))
    cx = lerp(1100, -300, back); cy = 520
    cricket(ss, cx, cy, 380, lt * (1 - back))
    tipx = lerp(-200, cx + 120, hit) if back == 0 else cx + 120
    ss.line([(-100, 420), (tipx, cy - 60)], TONGUE_D, 90); ss.line([(-100, 420), (tipx, cy - 60)], TONGUE, 70)
    ss.ellipse(tipx, cy - 60, 120, 100, fill=TONGUE, ink=INK, w=6)
    if hit > 0.5:
        for k in range(6):
            a = -1.2 + k * 0.5
            x1, y1 = tipx + math.cos(a) * 130, cy - 60 + math.sin(a) * 110 + 30 * math.sin(lt * 4 + k)
            ss.line([(tipx + math.cos(a) * 90, cy - 60 + math.sin(a) * 80), (x1, y1)], (255, 220, 240, 220), 8)
            ss.circle(x1, y1, 12, fill=(255, 230, 245, 230))
    s4 = U(ctx, lt, ctx.wt("400") - 0.2, 0.5) * (1 - back)
    if s4 > 0:   # gotas: sua saliva × a minha
        ss.circle(1500, 180, 40, fill=(200, 230, 255, 200), ink=WHITE, w=3)
        big_text(ss, 1500, 260, "SUA", 40)
        ss.circle(1720, 180, 70, fill=(255, 200, 230, 240), ink=WHITE, w=4)
        big_text(ss, 1720, 290, "400×", 54, YEL)
    cam_ = U(ctx, lt, ctx.wt("quadros") - 0.5, 0.5)
    if cam_ > 0:
        ss.rrect(1380, 380, 1840, 520, 26, fill=(20, 20, 40, 220), ink=YEL, w=5)
        big_text(ss, 1610, 450, "MILHARES DE QUADROS/s", 38, YEL)
        ss.circle(1410, 410, 10, fill=(255, 60, 60) if int(lt * 3) % 2 else (120, 20, 20))
    img.alpha_composite(ss.get())
    return A.cam(caption_safe(img), zoom=1.04 + 0.04 * hit, dx=-30 * back)


# ======================================================================= 4 · a cor
def myth(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 680, W + 60, 650, 46)
    tc = ctx.wt("conversar")
    u = U(ctx, lt, ctx.wt("esconder") - 0.3, 0.6)
    # o mito: camaleão xadrez em cima de uma toalha xadrez
    if lt < tc - 0.4:
        for i in range(8):
            for j in range(4):
                if (i + j) % 2: ss.rect(560 + i * 100, 140 + j * 100, 660 + i * 100, 240 + j * 100, (230, 60, 60, int(200 * u)))
        cham(ss, 960, 660, 560, pal=pal_mix(CALM, ((230, 60, 60), (150, 30, 30), (255, 255, 255), (255, 255, 255)), u * 0.7), t=lt)
        if lt > ctx.wt("assim") - 0.2:
            ss.line([(560, 140), (1360, 540)], (255, 60, 60), 18); ss.line([(1360, 140), (560, 540)], (255, 60, 60), 18)
            big_text(ss, 960, 90, "MITO", 70, (255, 90, 90))
    else:
        c = U(ctx, lt, tc - 0.4, 0.6)
        cham(ss, 700, 660, 520, pal=pal_mix(CALM, HOT, c), t=lt, eye=0.0)
        cham(ss, 1460, 660, 420, pal=CALM, t=lt, eye=0.0, flip=-1)
        ss.rrect(860, 200, 1300, 330, 40, fill=WHITE, ink=INK, w=5)
        ss.poly([(940, 325), (900, 400), (1000, 328)], fill=WHITE)
        big_text(ss, 1080, 265, "OI!", 80 * c + 1, (220, 70, 50))
        th = ctx.wt("calor")
        if lt > th - 0.3:
            ss.rrect(1400, 80, 1840, 200, 30, fill=(20, 20, 40, 210), ink=(255, 150, 80), w=5)
            big_text(ss, 1620, 140, "+ CALOR", 60, (255, 150, 80))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def skin(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 700, W + 60, 680, 46)
    cham(ss, 360, 690, 470, t=lt)
    z = U(ctx, lt, ctx.wt("dentro") - 0.5, 0.8)
    if z > 0:
        cx, cy, r = 1120, 430, 330 * A.back(z) + 1
        ss.line([(420, 440), (cx - r * 0.7, cy + r * 0.3)], WHITE, 6)
        ss.circle(cx, cy, r + 8, fill=WHITE)
        ri = r
        # camadas da pele (de cima para baixo)
        lays = [((250, 230, 200), "PELE"), ((255, 220, 60), "PIGMENTO AMARELO"), ((110, 200, 255), "CRISTAIS"),
                ((200, 190, 220), "CAMADA FUNDA")]
        img.alpha_composite(ss.get()); ss = SS(W, H, s=2)
        disc = Image.new("RGBA", (int(2 * ri) + 2, int(2 * ri) + 2), (0, 0, 0, 0))
        dss = SS(disc.size[0], disc.size[1], s=2)
        hh = disc.size[1] / 4
        for k, (col, nm) in enumerate(lays):
            dss.rect(0, k * hh, disc.size[0], (k + 1) * hh, (*col, 255))
            if k == 2:
                c = U(ctx, lt, ctx.wt("cristais") - 0.3, 0.6)
                for i in range(18):
                    for j in range(3):
                        dss.circle(10 + i * 40 + (j % 2) * 20, k * hh + 18 + j * 26, 7 * c, fill=(240, 250, 255))
        m = Image.new("L", disc.size, 0); ImageDraw.Draw(m).ellipse((0, 0, disc.size[0] - 1, disc.size[1] - 1), fill=255)
        dd = dss.get(); out = Image.new("RGBA", disc.size, (0, 0, 0, 0)); out.paste(dd, (0, 0), m)
        img.alpha_composite(out, (int(cx - ri), int(cy - ri)))
        if z > 0.9:
            for k, (col, nm) in enumerate(lays):
                big_text(ss, cx + ri + 40, cy - ri + (k + 0.5) * hh, nm, 46, col, anchor="lm")
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def lattice(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    if v == 0:
        sp = lerp(70, 44, U(ctx, lt, ctx.wt("pertinho") - 0.6, 0.8)); out = (80, 150, 255)
        rf = U(ctx, lt, ctx.wt("azul") - 0.5, 0.5)
    elif v == 1:
        sp = 44; out = (80, 150, 255); rf = 1.0
    else:
        sp = lerp(44, 70, U(ctx, lt, ctx.wt("afastam") - 0.6, 1.0))
        k = U(ctx, lt, ctx.wt("amarelo") - 0.2, 1.6)
        out = A.mixc((80, 150, 255), (255, 200, 40), min(1, k * 2)) if k < 0.5 else A.mixc((255, 200, 40), (240, 50, 40), (k - 0.5) * 2)
        rf = 1.0
    # grade triangular de cristais
    cx0, cy0 = 520, 420
    for i in range(-5, 6):
        for j in range(-4, 5):
            x = cx0 + i * sp + (j % 2) * sp / 2; y = cy0 + j * sp * 0.87
            ss.poly(A.ell_pts(x, y, sp * 0.3, sp * 0.18, 0.3, 12), fill=(230, 245, 255), ink=(140, 170, 220), w=2)
    ss.rrect(cx0 - 340, cy0 - 300, cx0 + 340, cy0 + 300, 30, ink=WHITE, w=5)
    big_text(ss, cx0, 790 - 40, "GRADE DE CRISTAIS", 50)
    # luz branca entrando e cor saindo
    A.arrow(ss, 1000, 130, cx0 + 260, cy0 - 120, WHITE, w=22)
    big_text(ss, 1080, 100, "LUZ DO SOL", 40)
    if rf > 0:
        A.arrow(ss, cx0 + 300, cy0, cx0 + 300 + 480 * rf, cy0 - 80, out, w=30)
    # amostra de cor resultante e o camaleão com essa cor
    if v == 1:
        a = U(ctx, lt, ctx.wt("amarelo") - 0.2, 0.5); g = U(ctx, lt, ctx.wt("verde") - 0.3, 0.5)
        ss.circle(1280, 300, 110, fill=(80, 150, 255), ink=WHITE, w=5)
        big_text(ss, 1430, 300, "+", 90)
        ss.circle(1580, 300, 110 * A.back(a) + 1, fill=(255, 220, 40), ink=WHITE, w=5)
        if g > 0:
            big_text(ss, 1430, 480, "=", 90)
            cham(ss, 1430, 760 - 30, 380, pal=CALM, t=lt)
    else:
        body = out if v == 2 else (60, 170, 200)
        pal = (body, A.mixc(body, (0, 0, 0), 0.4), (255, 236, 120), A.mixc(body, (200, 30, 60), 0.5))
        cham(ss, 1450, 760 - 30, 380, pal=pal if (v == 2 or rf > 0) else CALM, t=lt)
        if v == 2:
            y = U(ctx, lt, ctx.wt("2015") - 0.3, 0.5)
            if y > 0:
                ss.rrect(1220, 100, 1760, 230, 30, fill=(20, 20, 40, 220), ink=YEL, w=5)
                big_text(ss, 1490, 165, "DESCOBERTO EM 2015", 46 * y + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def heat(ctx, lt):
    img = A.vgrad(W, H, [(0, (255, 210, 140)), (1, (230, 140, 90))])
    ss = SS(W, H, s=2)
    A.paste_c(img, A.glow(260, (255, 250, 200), 230), 220, 160)
    ss.circle(220, 160, 90, fill=(255, 240, 150))
    # corte da pele: 3 faixas
    ys = [(560, 620, (250, 230, 200)), (620, 690, (110, 200, 255)), (690, 790, (200, 190, 220))]
    for y0, y1, col in ys:
        ss.rect(0, y0, W, y1, (*col, 255))
    big_text(ss, 1840, 742, "CAMADA FUNDA", 60, (80, 60, 120), anchor="rm")
    a = U(ctx, lt, ctx.wt("infravermelho") - 0.6, 0.8)
    for k in range(5):
        x = 500 + k * 260
        f = clamp01(a * 1.5 - k * 0.12)
        if f <= 0: continue
        down = min(1.0, f * 2); up = max(0.0, f * 2 - 1)
        ss.line([(x - 200, 120), (lerp(x - 200, x, down), lerp(120, 700, down))], (255, 60, 40), 10)
        if up > 0:
            A.arrow(ss, x, 700, lerp(x, x + 200, up), lerp(700, 120, up), (255, 60, 40), w=16)
    big_text(ss, 960, 500, "INFRAVERMELHO", 80 * a + 1, (220, 30, 30))
    p = U(ctx, lt, ctx.wt("protetor") - 0.3, 0.5)
    if p > 0:
        ss.rrect(620, 220, 1300, 370, 30, fill=(255, 255, 255, 230), ink=INK, w=5)
        big_text(ss, 960, 295, "PROTETOR DE CALOR?", 64 * p + 1, (200, 60, 40))
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def rival(ctx, lt):
    v = V(ctx)
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 680, W + 60, 680, 46)
    if v == 0:
        a = U(ctx, lt, ctx.wt("macho") - 0.4, 0.8)
        x2 = lerp(2200, 1400, a)
        b = U(ctx, lt, ctx.wt("claro") - 0.3, 1.4)
        cham(ss, 600, 680, lerp(480, 560, U(ctx, lt, ctx.wt("encho") - 0.2, 0.6)), pal=pal_mix(CALM, HOT, b), t=lt, eye=0.0)
        cham(ss, x2, 680, 480, pal=pal_mix(CALM, HOT, b * 0.6), t=lt, eye=0.0, flip=-1)
        if b > 0.2:
            for k in range(8):
                ang = k * math.pi / 4 + lt
                ss.line([(600 + math.cos(ang) * 340, 450 + math.sin(ang) * 300),
                         (600 + math.cos(ang) * 400, 450 + math.sin(ang) * 350)], (*YEL, int(200 * b)), 8)
        img.alpha_composite(ss.get())
        return fin(img, lt)
    # v1: Visão do Bicho — cores saturadas, quem perde escurece
    te = ctx.wt("embora")
    lose = U(ctx, lt, ctx.wt("perde") - 0.3, 1.0)
    go = U(ctx, lt, te - 0.2, 1.4)
    cham(ss, 600, 680, 560, pal=HOT, t=lt, eye=0.0)
    cham(ss, lerp(1400, 2300, go), 680, 480, pal=pal_mix(HOT, DULL, lose), t=lt, eye=0.0, flip=-1 if go < 0.05 else 1)
    ex = U(ctx, lt, ctx.wt("exibe") - 1.6, 0.8)
    if ex > 0:
        bars = [(0.9, "MUDA MUITO"), (0.3, "MUDA POUCO")]
        for k, (f, nm) in enumerate(bars):
            gauge(ss, 1000, 170 + k * 90, 420, 54, f * ex, YEL if k == 0 else (150, 150, 150), "", nm)
    img.alpha_composite(ss.get())
    im = Image.fromarray(np.clip((np.asarray(img.convert("RGB")).astype(np.float32) - 128) * 1.25 + 128, 0, 255).astype(np.uint8)).convert("RGBA")
    from PIL import ImageEnhance
    im = ImageEnhance.Color(im.convert("RGB")).enhance(1.6).convert("RGBA")
    return fin(im, lt)


def bask(ctx, lt):
    img = A.vgrad(W, H, [(0, (255, 200, 160)), (1, (180, 150, 170))])
    A.paste_c(img, A.glow(300, (255, 250, 210), 220), 1600, 140)
    ss = SS(W, H, s=2)
    ss.circle(1600, 140, 80, fill=(255, 244, 170))
    branch(ss, -60, 680, W + 60, 650, 46)
    d = U(ctx, lt, ctx.wt("escuro") - 0.4, 1.0)
    cham(ss, 760, 670, 560, pal=pal_mix(CALM, DARK, d), t=lt * 0.4)
    for k in range(5):
        x = 1500 - k * 120
        f = (lt * 0.8 + k * 0.2) % 1
        ss.line([(lerp(x + 100, 900, f), lerp(200, 400, f)), (lerp(x + 100, 900, f) - 50, lerp(200, 400, f) + 25)], (255, 220, 120), 8)
    ss.rrect(200, 120, 260, 520, 30, fill=WHITE, ink=INK, w=4)
    ss.circle(230, 550, 50, fill=(255, 80, 60), ink=INK, w=4)
    h = lerp(80, 340, ease(clamp01(lt / ctx.dur)))
    ss.rect(216, 540 - h, 244, 540, (255, 80, 60, 255))
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 5 · o brilho
def uvsun(ctx, lt):
    img = A.vgrad(W, H, [(0, (30, 30, 50)), (1, (10, 10, 20))])
    ss = SS(W, H, s=2)
    x0, x1, y0, y1 = 560, 1760, 260, 420
    cols = [(255, 40, 40), (255, 150, 30), (255, 240, 40), (60, 220, 80), (40, 140, 255), (120, 60, 230)]
    n = 60
    a = U(ctx, lt, 0.2, 1.2)
    for k in range(n):
        f = k / (n - 1)
        idx = f * (len(cols) - 1); i = int(idx); c = A.mixc(cols[i], cols[min(i + 1, len(cols) - 1)], idx - i)
        xa = lerp(x1, x0, f) if True else 0
        if f > a: continue
        ss.rect(xa - (x1 - x0) / n - 1, y0, xa, y1, (*c, 255))
    u = U(ctx, lt, ctx.wt("ultravioleta") - 0.4, 0.6)
    if u > 0:
        for k in range(8):
            xx = x0 - 30 - k * 26
            ss.rect(xx - 22, y0, xx, y1, (*UVV, int(200 * u * (1 - k / 9))))
        ss.line([(x0 - 10, y0 - 60), (x0 - 10, y1 + 60)], WHITE, 6)
        big_text(ss, x0 - 120, y1 + 120, "ULTRAVIOLETA", 50, UVV)
        big_text(ss, (x0 + x1) / 2, y1 + 120, "O QUE VOCÊ VÊ", 50)
        # seu olho com X no UV
        ss.ellipse(x0 - 120, 640, 70, 40, fill=WHITE, ink=INK, w=4); ss.circle(x0 - 120, 640, 22, fill=INK)
        ss.line([(x0 - 190, 580), (x0 - 50, 700)], (255, 60, 60), 10); ss.line([(x0 - 50, 580), (x0 - 190, 700)], (255, 60, 60), 10)
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


TUB = [(0.34, -0.6), (0.38, -0.66), (0.43, -0.69), (0.48, -0.67), (0.52, -0.6), (0.4, -0.56), (0.55, -0.52),
       (0.3, -0.54), (0.36, -0.5), (0.58, -0.46)]


def skull(ctx, lt):
    v = V(ctx)
    s = 1300; x, y = 160, 1320
    if v == 0:
        img = forest()
        ss = SS(W, H, s=2)
        a = U(ctx, lt, ctx.wt("osso") - 0.4, 0.8)
        cham(ss, x, y, s, pal=pal_mix(CALM, ((90, 80, 170), (50, 44, 110), (190, 170, 255), (90, 80, 170)), a), t=lt, xray=a * 0.9)
        for k, (px, py) in enumerate(TUB):
            ss.circle(x + px * s, y + py * s, 16 * a + 1, fill=(*BONE, int(255 * a)), ink=INK, w=2)
        j = U(ctx, lt, ctx.wt("janela") - 0.3, 0.5)
        if j > 0:
            px, py = x + TUB[2][0] * s, y + TUB[2][1] * s
            ss.circle(px, py, 60, ink=YEL, w=6)
            A.arrow(ss, px + 320, py - 200, px + 70, py - 40, YEL, w=20)
            big_text(ss, px + 420, py - 240, "PELE FININHA", 50, YEL)
        img.alpha_composite(ss.get())
        return fin(img, lt, amp=4)
    img = uvbg()
    ss = SS(W, H, s=2)
    g = U(ctx, lt, ctx.wt("azul") - 0.6, 0.6)
    cham(ss, x, y, s, pal=((60, 40, 110), (34, 20, 70), (110, 80, 180), (60, 40, 110)), t=lt)
    # lanterna UV entrando pela esquerda de cima
    ss.poly([(1900, -20), (1900, 120), (x + 0.45 * s, y - 0.4 * s), (x + 0.45 * s, y - 0.8 * s)], fill=(*UVV, 50))
    for k, (px, py) in enumerate(TUB):
        X, Y = x + px * s, y + py * s
        f = clamp01(g * 1.5 - k * 0.05)
        if f > 0:
            img.alpha_composite(A.glow(int(50 + 10 * math.sin(lt * 3 + k)), UVB, int(200 * f)), (int(X - 60), int(Y - 60))) if False else None
            ss.circle(X, Y, 34 * f, fill=(*UVB, int(120 * f)))
            ss.circle(X, Y, 16 * f, fill=(220, 245, 255, int(255 * f)))
    m = U(ctx, lt, ctx.wt("negra") - 0.6, 0.5)
    if m > 0:   # marca-texto
        ss.rrect(1300, 120, 1700, 200, 30, fill=(210, 255, 60), ink=INK, w=5)
        ss.rrect(1700, 135, 1800, 185, 14, fill=(40, 40, 40), ink=INK, w=4)
        img2 = A.glow(220, (210, 255, 60), int(140 * m)); A.paste_c(img, img2, 1500, 160)
        big_text(ss, 1550, 270, "MARCA-TEXTO", 44, (210, 255, 60))
    img.alpha_composite(ss.get())
    return caption_safe(A.cam(img, zoom=1.02 + 0.02 * math.sin(lt * 0.5)))


def jar(ss, x, y, s, glow, t):
    ss.rrect(x - s * 0.5, y - s, x + s * 0.5, y + s * 0.2, s * 0.1, fill=(140, 200, 220, 90), ink=WHITE, w=4)
    ss.rect(x - s * 0.55, y - s * 1.12, x + s * 0.55, y - s * 0.98, (90, 80, 100, 255))
    ss.circle(x, y - s * 0.4, s * 0.25, fill=(60, 40, 110))
    for k in range(5):
        a = k * 1.2
        px, py = x + math.cos(a) * s * 0.14, y - s * 0.48 + math.sin(a) * s * 0.08
        ss.circle(px, py, s * 0.05 * glow + 0.1, fill=(220, 245, 255, int(255 * glow)))


def lab(ctx, lt):
    img = uvbg()
    ss = SS(W, H, s=2)
    ss.rect(0, 640, W, 700, (60, 40, 80, 255))
    g = U(ctx, lt, ctx.wt("acesos") - 1.0, 0.8)
    for k in range(12):
        x = 140 + k * 150
        glow_ = g if k not in (2, 6, 9, 11) else 0.0
        jar(ss, x, 640, 120, glow_ * clamp01(g * 3 - k * 0.15), lt)
    c = U(ctx, lt, ctx.wt("8") - 0.3, 0.6)
    if c > 0:
        big_text(ss, 960, 180, "8 DE 12 GRUPOS", 90 * A.back(c), UVB)
    p = U(ctx, lt, ctx.wt("primeira") - 0.3, 0.5)
    if p > 0:
        ss.rrect(560, 270, 1360, 380, 30, fill=(20, 10, 40, 220), ink=YEL, w=5)
        big_text(ss, 960, 325, "1ª VEZ: OSSO BRILHANDO PRA FORA", 40 * p + 1, YEL)
    # lanterna UV varrendo
    lx = 960 + 700 * math.sin(lt * 0.8)
    ss.poly([(960, -40), (1000, -40), (lx + 140, 640), (lx - 140, 640)], fill=(*UVV, 40))
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def uvview(ctx, lt):
    img = uvbg()
    ss = SS(W, H, s=2)
    branch(ss, -60, 720, W + 60, 700, 40)
    def glowcham(x, s_, n, flip):
        cham(ss, x, 710, s_, pal=((70, 50, 120), (40, 26, 80), (120, 90, 200), (70, 50, 120)), t=lt, eye=0.0, flip=flip)
        for k in range(n):
            px, py = TUB[k % len(TUB)]
            X = x + flip * px * s_; Y = 710 + py * s_
            ss.circle(X, Y, s_ * 0.03, fill=(*UVB, 140)); ss.circle(X, Y, s_ * 0.014, fill=(230, 250, 255))
    f = U(ctx, lt, ctx.wt("fêmeas") - 1.5, 0.8)
    glowcham(560, 560, 10, 1)
    if f > 0:
        glowcham(lerp(2300, 1400, f), 480, 4, -1)
        big_text(ss, 560, 200, "MACHO: MAIS PONTOS", 54, UVB)
        big_text(ss, 1400, 200, "FÊMEA: MENOS", 54, (200, 170, 255))
    r = U(ctx, lt, ctx.wt("recado") - 0.3, 0.5) * (1 - f)
    if r > 0:
        ss.rrect(1200, 260, 1700, 390, 40, fill=(230, 240, 255), ink=INK, w=5)
        big_text(ss, 1450, 325, "RECADO?", 70 * r + 1, (80, 40, 160))
    e = U(ctx, lt, ctx.wt("espécie") - 0.3, 0.5)
    if e > 0:
        ss.rrect(660, 280, 1260, 390, 30, fill=(20, 10, 40, 220), ink=YEL, w=5)
        big_text(ss, 960, 335, "SOU DA SUA ESPÉCIE?", 46 * e + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 6 · a vida curta
def egg(ss, x, y, s, crack=0.0, wob=0.0):
    ss.ellipse(x + wob, y, s * 0.75, s, fill=(250, 240, 220), ink=INK, w=4)
    if crack > 0:
        pts = [(x - s * 0.7 + wob, y - s * 0.1)] + [(x - s * 0.7 + wob + k * s * 0.2, y - s * 0.1 + (s * 0.15 if k % 2 else -s * 0.05)) for k in range(int(8 * crack))]
        if len(pts) > 1: ss.line(pts, INK, 4)


def ground(ss, y=600):
    ss.rect(0, y, W, H, (140, 86, 50, 255))
    rng = np.random.default_rng(2)
    for k in range(90):
        ss.circle(rng.uniform(0, W), rng.uniform(y + 10, H), rng.uniform(2, 6), fill=(110, 66, 38, 200))


def hatch(ctx, lt):
    img = A.vgrad(W, H, [(0, (120, 130, 150)), (0.55, (180, 190, 190)), (0.56, (140, 86, 50)), (1, (100, 60, 34))])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(1)
    rain = U(ctx, lt, ctx.wt("chuva") - 0.3, 0.6)
    for k in range(int(120 * rain)):
        x = rng.uniform(0, W); y = (rng.uniform(0, 600) + lt * 900) % 600
        ss.line([(x, y), (x - 6, y + 30)], (200, 220, 255, 200), 3)
    ground(ss, 600)
    o = U(ctx, lt, ctx.wt("abrem") - 0.6, 0.8)
    for k in range(6):
        x = 340 + k * 250; y = 760
        wob = 6 * math.sin(lt * 9 + k) * rain * (1 - o)
        if o < 0.6:
            egg(ss, x, y, 60, crack=o * 1.6, wob=wob)
        else:
            ss.ellipse(x, y + 40, 50, 30, fill=(250, 240, 220), ink=INK, w=3)
            cham(ss, x - 30, y + 10 - 200 * (o - 0.6), 120, pal=((140, 190, 110), (90, 130, 70), (220, 230, 150), (140, 110, 70)), t=lt + k)
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


def grow(ctx, lt):
    img = forest()
    ss = SS(W, H, s=2)
    branch(ss, -60, 680, W + 60, 650, 44)
    g = ease(clamp01(lt / max(1.0, ctx.wt("adultos"))))
    pl = ((120, 170, 90), (80, 110, 60), (220, 230, 140), (190, 110, 60))
    cham(ss, 640, 670, lerp(120, 460, g), pal=pl, t=lt, eye=0.1)
    m = int(lerp(0, 2, g) * 30)
    ss.rrect(1380, 120, 1840, 260, 30, fill=(20, 20, 40, 210), ink=YEL, w=5)
    big_text(ss, 1610, 190, f"{m} DIAS" if m < 60 else "2 MESES", 70, YEL)
    p = U(ctx, lt, ctx.wt("namoram") - 0.4, 0.8)
    if p > 0:
        cham(ss, lerp(2200, 1300, p), 665, 400, pal=((90, 160, 120), (60, 110, 80), (230, 200, 120), (150, 80, 160)), t=lt, eye=0.0, flip=-1)
        ss.circle(960, 300, 40 * A.back(p), fill=(255, 90, 120))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def die(ctx, lt):
    img = drybg()
    ss = SS(W, H, s=2)
    branch(ss, -60, 520, W + 60, 500, 36)
    d = U(ctx, lt, ctx.wt("morrem") - 0.4, 1.4)
    for k, (x, s_) in enumerate([(380, 300), (900, 260), (1400, 280)]):
        a = int(255 * (1 - d))
        if a > 4:
            cham(ss, x, 510, s_, pal=pal_mix(((120, 170, 90), (80, 110, 60), (220, 230, 140), (190, 110, 60)), DULL, d), t=lt * (1 - d), eye=0.0)
    if d > 0.5:   # véu da seca por cima
        ss.rect(0, 0, W, H, (240, 200, 140, int(160 * (d - 0.5) * 2)))
    # linha do tempo: 4–5 meses fora do ovo
    m = U(ctx, lt, ctx.wt("meses") - 1.2, 1.0)
    if m > 0:
        x0, x1 = 260, 1660
        ss.line([(x0, 660 - 40), (x1, 660 - 40)], WHITE, 6)
        for k in range(13):
            x = lerp(x0, x1, k / 12); ss.line([(x, 640 - 40), (x, 680 - 40)], WHITE, 4)
        ss.rrect(x0, 590 - 40, lerp(x0, lerp(x0, x1, 4.5 / 12), m), 650 - 40, 14, fill=(120, 220, 120))
        big_text(ss, lerp(x0, x1, 2.25 / 12), 470, "4–5 MESES", 80 * m + 1, (160, 255, 160))
    r = U(ctx, lt, ctx.wt("patas") - 0.8, 0.6)
    if r > 0:
        ss.rrect(460, 220, 1460, 350, 30, fill=(20, 20, 40, 220), ink=YEL, w=5)
        big_text(ss, 960, 285, "A VIDA MAIS CURTA DE 4 PATAS", 52 * r + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def eggs(ctx, lt):
    img = drybg()
    ss = SS(W, H, s=2)
    ground(ss, 420)
    rng = np.random.default_rng(13)
    for k in range(9):
        egg(ss, 220 + k * 185, 600 + 40 * (k % 2), 44, wob=0)
    tm = ctx.wt("meses")
    m = clamp01((lt - tm + 0.5) / 4.0)
    months = ["ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV"]
    i = min(len(months) - 1, int(m * len(months)))
    ss.rrect(1460, 80, 1840, 220, 30, fill=(20, 20, 40, 220), ink=YEL, w=5)
    big_text(ss, 1650, 150, months[i] if m > 0 else "ABR", 80, YEL)
    a = U(ctx, lt, ctx.wt("ovo") - 0.3, 0.6)
    if a > 0:
        big_text(ss, 760, 290, "SÓ OVOS", 150 * A.back(a), WHITE)
    rain = U(ctx, lt, ctx.wt("chuva", n=1, default=ctx.dur - 2) - 0.6, 1.0)
    if rain > 0:
        for k in range(int(80 * rain)):
            x = rng.uniform(0, W); y = (rng.uniform(0, 420) + lt * 800) % 420
            ss.line([(x, y), (x - 6, y + 30)], (200, 220, 255, 220), 3)
        ss.rect(0, 0, W, 420, (120, 130, 160, int(120 * rain)))
    img.alpha_composite(ss.get())
    return fin(img, lt, amp=4)


# ======================================================================= final
def rank(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    items = ["OLHOS QUE GIRAM SOZINHOS", "LÍNGUA DE MOLA: 264 G", "COR FEITA DE CRISTAIS",
             "OSSOS QUE BRILHAM NO UV", "O PRIMO QUE VIVE COMO OVO"]
    keys = [("olhos", 0), ("língua", 0), ("cristais", 0), ("ossos", 0), ("primo", 0)]
    show = 2 if v == 0 else 5
    for k in range(show):
        if v == 0:
            a = U(ctx, lt, ctx.wt(keys[k][0]) - 0.2, 0.4) if k < 2 else 0
        else:
            a = 1.0 if k < 2 else U(ctx, lt, ctx.wt(keys[k][0]) - 0.2, 0.4)
        if a <= 0: continue
        y = 240 + k * 118
        ss.rrect(360, y - 52, 1560, y + 52, 24, fill=(30, 26, 70, 230), ink=YEL if k == 4 else WHITE, w=5)
        ss.text((430, y), f"{k + 1}", 64, "anton", fill=YEL, anchor="mm")
        ss.text((520, y), items[k], int(54 * A.back(a)) + 1, "anton", fill=WHITE, anchor="lm")
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.03 * lt / max(1, ctx.dur))


def end(ctx, lt):
    img = hook_frame(lt)
    ss = SS(W, H, s=2)
    ss.rrect(W / 2 - 540, 130, W / 2 + 540, 340, 40, fill=(30, 20, 60, 225), ink=YEL, w=6)
    big_text(ss, W / 2, 200, "QUAL DESSAS VOCÊ QUERIA TER?", 66)
    big_text(ss, W / 2, 290, "ESCREVE NOS COMENTÁRIOS", 50, YEL)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04, cy=480)


# ======================================================================= miniatura 16:9
def cover_bg(cv):
    img = forest()
    ss = SS(W, H, s=2)
    leaves(ss, 0.3, 2, 6)
    branch(ss, -60, 860, W + 60, 820, 60)
    # objeto gigante: o grilo enorme do lado direito, a língua chegando nele
    cricket(ss, 1500, 560, 560, 0.4)
    ss.line([(560, 560), (1240, 470)], TONGUE_D, 64); ss.line([(560, 560), (1240, 470)], TONGUE, 48)
    ss.ellipse(1250, 468, 70, 60, fill=TONGUE, ink=INK, w=6)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 520)
    w, h = int(s * 1.6), int(s * 1.0)
    ss = SS(w, h, s=2)
    cham(ss, s * 0.85, h * 0.92, s, pal=HOT, t=0.6, eye=-0.1, eye_r=1.4, tongue=0.06, tang=0.1, tip=1.1)
    return ss.get()
