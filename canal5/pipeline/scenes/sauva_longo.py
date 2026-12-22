"""Longo ORIGINAL 23/12/2026 — "E se você fosse uma saúva?" (16:9, 1920x1080, modo horizontal do motor).

Paleta: manhã de cerrado dourada (céu damasco → creme, folhagem verde-musgo desfocada, trilha terracota), subsolo
terracota → café com salas iluminadas em âmbar, horta de fungo creme com bolinhas amarelo-manteiga, raio-X índigo
(zinco prateado, bactéria branca, antibiótico azul-claro), Visões do Bicho em grafite (cheiro magenta, lixo
marrom-oliva, gás carbônico verde-menta, céu da içá em azul), revoada sob céu de chuva lilás.
Reaproveita a saúva, o pedaço de folha, a horta de fungo, a larva e o relógio de scenes/sauva.py (Dia 22A).

Sistemas (cada um com uma Visão do Bicho): 1 quem sou eu (castas; olhos fracos) · 2 trilha e corte (estrada de
cheiro; zinco; carona contra a mosca) · 3 a horta (o fungo escolhe o cardápio) · 4 remédio e lixo (cheiro do lixo)
· 5 a cidade (antenas sentem o gás carbônico) · 6 a revoada (olhos de içá; payoff: a bolinha de fungo na boca).
Uma função por tipo de cena; o "v" no script.json escolhe a variação.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached
import scenes.sauva as S0
from scenes.sauva import sauva, leaf_piece, fungus_blob, larva, clock

YEL = (255, 210, 40); WHITE = (255, 255, 255)
SKY0 = (255, 196, 128); SKY1 = (255, 236, 196); FOL = (92, 140, 60); FOL_D = (48, 92, 44)
PATH = (196, 110, 64); PATH_D = (150, 78, 46); GRASS = (120, 160, 70)
SOIL0 = (168, 96, 58); SOIL1 = (82, 46, 30); ROOM = (52, 30, 22); LAMP = (255, 190, 110)
IND0 = (16, 20, 58); IND1 = (30, 34, 92); IND_L = (70, 90, 170)
GRAPH = (38, 38, 44); MAG = (255, 70, 190); MINT = (110, 240, 170); TRASH = (128, 120, 60)
ANT = S0.ANT; QUEEN = (150, 60, 32); MALE = (60, 40, 36)
FUN = S0.FUN; GONG = S0.GONG; POIS = S0.POIS; LEAF = S0.LEAF; LEAF_D = S0.LEAF_D
MOLD = (120, 140, 110); MOLD_D = (70, 90, 70); BACT = (250, 250, 250); ANTI = (120, 210, 255)
RAIN0 = (120, 110, 160); RAIN1 = (210, 190, 210)
RED = (236, 60, 52)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def V(ctx):
    return ctx.p.get("v", 0)


def U(ctx, lt, a=0.0, d=0.6):
    return ease(clamp01((lt - a) / d))


def UW(ctx, lt, word, pre=0.3, d=0.5):
    return U(ctx, lt, ctx.wt(word) - pre, d)


def big_text(ss, x, y, txt, size, col=WHITE, anchor="mm"):
    ss.text((x, y), txt, max(1, int(size)), "anton", fill=col, anchor=anchor, stroke=max(6, int(size) // 14))


def caption_safe(img):
    img.alpha_composite(cached("sl_cs", lambda: A.vgrad(W, H, [(0, (0, 0, 0, 0)), (0.72, (0, 0, 0, 0)), (1, (0, 0, 0, 120))])))
    return img


def fin(img, lt, z=1.03, amp=10, cx=W / 2, cy=H / 2):
    img = A.vignette(img, 0.35)
    return caption_safe(A.cam(img, zoom=z + 0.015 * math.sin(lt * 0.35), dx=amp * math.sin(lt * 0.27),
                              dy=amp * 0.5 * math.sin(lt * 0.31), cx=cx, cy=cy))


# ======================================================================= fundos
def mata():
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (0.62, (200, 210, 150)), (1, PATH_D)])
        A.paste_c(im, A.glow(360, (255, 250, 220), 170), W * 0.2, H * 0.3)
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(23)
        for k in range(40):
            x, y = rng.uniform(-80, W + 80), rng.uniform(120, 640)
            r = rng.uniform(60, 170)
            ss.ellipse(x, y, r, r * 0.7, fill=(*[FOL, FOL_D, GRASS][k % 3], int(rng.uniform(120, 220))))
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(18)))
        ss = SS(W, H, s=1)
        ss.poly([(-20, 720), (W + 20, 690), (W + 20, H + 20), (-20, H + 20)], fill=(*PATH, 255))
        for k in range(120):
            ss.circle(rng.uniform(0, W), rng.uniform(720, H), rng.uniform(3, 9), fill=(*PATH_D, 255))
        im.alpha_composite(ss.get())
        return im
    return cached("sl_mata", mk).copy()


def under(top=140):
    def mk():
        im = A.vgrad(W, H, [(0, (200, 226, 240)), (top / H, (230, 236, 220)), (top / H + 0.001, SOIL0), (1, SOIL1)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(5)
        for k in range(60):
            x = rng.uniform(0, W); ss.line([(x, top), (x + rng.uniform(-10, 10), top - rng.uniform(20, 50))], GRASS, 6)
        for k in range(160):
            ss.circle(rng.uniform(0, W), rng.uniform(top + 10, H), rng.uniform(3, 10), fill=(*A.mixc(SOIL0, (60, 30, 20), rng.uniform(0, 1)), 200))
        im.alpha_composite(ss.get())
        return im
    return cached("sl_under%d" % top, mk).copy()


def room_bg():
    def mk():
        im = A.vgrad(W, H, [(0, SOIL1), (1, (40, 22, 16))])
        ss = SS(W, H, s=1)
        ss.ellipse(W / 2, H * 0.52, 900, 440, fill=(*ROOM, 255))
        im.alpha_composite(ss.get())
        A.paste_c(im, A.glow(520, LAMP, 70), W / 2, H * 0.45)
        return im
    return cached("sl_room", mk).copy()


def xbg():
    def mk():
        im = A.vgrad(W, H, [(0, IND0), (1, IND1)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 64): ss.line([(x, 0), (x, H)], (*IND_L, 70), 1)
        for y in range(0, H, 64): ss.line([(0, y), (W, y)], (*IND_L, 70), 1)
        im.alpha_composite(ss.get()); return im
    return cached("sl_x", mk).copy()


def gbg():
    return Image.new("RGBA", (W, H), (*GRAPH, 255))


def rain_bg():
    def mk():
        im = A.vgrad(W, H, [(0, RAIN0), (0.7, RAIN1), (0.71, (120, 150, 90)), (1, (80, 100, 60))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(9)
        for k in range(12):
            ss.ellipse(rng.uniform(0, W), rng.uniform(40, 260), rng.uniform(200, 380), rng.uniform(60, 110), fill=(160, 150, 190, 150))
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(14)))
        return im
    return cached("sl_rain", mk).copy()


# ======================================================================= peças
def queen(ss, x, y, s, t=0.0, wings=1.0, flip=1, walk=0.0, eye=1.4, col=QUEEN, flap=0.0, rot=0.0):
    """içá / rainha: saúva grande, barriga enorme e (opcional) 4 asas"""
    P = lambda pts: A.xf(pts, x, y, s, rot, flip)
    if wings > 0:
        fl = 0.25 * math.sin(t * 40) * flap
        for k, (ln, a) in enumerate(((2.3, -0.32 - fl), (1.7, -0.12 - fl))):
            tip = (0.1 - ln * math.cos(a), -0.24 + ln * math.sin(a) - 0.25)
            pts = A.spline([(0.1, -0.22), (tip[0] + 0.5, tip[1] - 0.25), tip, (tip[0] + 0.6, tip[1] + 0.12)], n=6)
            ss.poly(P(pts), fill=(235, 240, 255, int(150 * wings)), ink=(*INK, int(200 * wings)), w=max(2, s * 0.02))
    sauva(ss, x, y, s, t, flip=flip, walk=walk, leaf=False, eye=eye, col=col, rot=rot)
    ss.poly(P(A.ell_pts(-1.05, 0.0, 0.62, 0.42, -12, 40)), fill=col, ink=INK, w=max(2, s * 0.024))
    for k in range(3):
        ss.line(P([(-0.75 - k * 0.22, -0.36), (-0.8 - k * 0.22, 0.36)]), A.mixc(col, (0, 0, 0), 0.35), max(2, s * 0.02))
    ss.poly(P(A.ell_pts(-1.15, -0.2, 0.3, 0.1, -12, 20)), fill=A.mixc(col, (255, 220, 180), 0.35))


def fly(ss, x, y, s, t, flip=1):
    """mosquinha forídea (corcunda)"""
    P = lambda pts: A.xf(pts, x, y, s, 0, flip)
    w = 0.3 * math.sin(t * 50)
    for d in (0, 0.2):
        ss.poly(P([(-0.1, -0.3), (-1.1, -0.9 - w + d), (-1.3, -0.5 + d), (-0.3, -0.1)]), fill=(220, 230, 240, 150), ink=INK, w=2)
    ss.poly(P(A.spline([(-0.9, 0.1), (-0.4, -0.45), (0.3, -0.5), (0.6, -0.1), (0.2, 0.35), (-0.6, 0.35)], n=6)), fill=(60, 50, 40), ink=INK, w=3)
    ss.circle(*P([(0.62, -0.05)])[0], s * 0.22, fill=(170, 40, 30), ink=INK, w=3)
    for k in range(3):
        ss.line(P([(-0.2 + k * 0.25, 0.3), (-0.3 + k * 0.3, 0.8)]), INK, 3)


def elephant(ss, x, y, s, col=(150, 150, 160)):
    ss.ellipse(x, y, s, s * 0.62, fill=col, ink=INK, w=4)
    for dx in (-0.6, -0.25, 0.25, 0.6):
        ss.rect(x + dx * s - s * 0.12, y + s * 0.3, x + dx * s + s * 0.12, y + s * 0.95, fill=col)
    ss.circle(x + s * 0.95, y - s * 0.2, s * 0.45, fill=col, ink=INK, w=4)
    ss.line([(x + s * 1.3, y - s * 0.1), (x + s * 1.45, y + s * 0.5), (x + s * 1.3, y + s * 0.8)], col, s * 0.16)
    ss.ellipse(x + s * 0.75, y - s * 0.2, s * 0.3, s * 0.4, fill=A.mixc(col, (0, 0, 0), 0.15), ink=INK, w=3)
    ss.circle(x + s * 1.1, y - s * 0.32, s * 0.06, fill=INK)


def mound_section(ss, cx, top, t=0.0, rooms=12, depth=620, seed=3, lit=1.0, gardens=True, trash=0.0, cement=0.0):
    """corte do formigueiro: monte de terra, túneis e salas com horta (creme) e lixo (oliva)"""
    rng = np.random.default_rng(seed)
    ss.poly(A.spline([(cx - 420, top + 8), (cx - 200, top - 70), (cx, top - 95), (cx + 200, top - 70), (cx + 420, top + 8)], n=8, closed=False)
            + [(cx + 420, top + 10), (cx - 420, top + 10)], fill=A.mixc(SOIL0, (220, 150, 100), 0.3))
    pts = []
    for k in range(rooms):
        a = rng.uniform(-1, 1); d = rng.uniform(0.12, 1.0)
        pts.append((cx + a * 640 * (0.4 + 0.6 * d), top + 40 + d * depth))
    col_t = A.mixc((40, 22, 16), (200, 200, 205), cement)
    for (px, py) in pts:
        ss.line(A.spline([(cx + (px - cx) * 0.2, top - 40), ((px + cx) / 2, (py + top) / 2), (px, py)], n=8, closed=False), col_t, 14)
    for i, (px, py) in enumerate(pts):
        r = rng.uniform(46, 80)
        if cement > 0:
            ss.ellipse(px, py, r, r * 0.68, fill=A.mixc((40, 22, 16), (210, 210, 214), cement), ink=(*INK, int(255 * cement)), w=3)
            continue
        ss.ellipse(px, py, r, r * 0.68, fill=ROOM, ink=(30, 16, 10), w=3)
        is_trash = (i % 5 == 4) and py > top + depth * 0.6
        if is_trash:
            ss.ellipse(px, py + r * 0.2, r * 0.8, r * 0.4, fill=A.mixc(TRASH, (255, 230, 120), 0.4 * trash))
        elif gardens:
            ss.ellipse(px, py + r * 0.1, r * 0.75, r * 0.5, fill=A.mixc(ROOM, FUN, lit))
    return pts


# ======================================================================= abertura
def hook_frame(t):
    img = mata()
    ss = SS(W, H, s=2)
    for k in range(9):   # fila no fundo
        x = ((k * 230 - t * 70) % (W + 300)) - 150
        sauva(ss, x, 650 - 0.02 * x, 42, t + k * 0.6, flip=-1, walk=1.0)
    sauva(ss, 900, 600, 250, t, flip=1, walk=1.0, mand=t * 3, eye=1.3)
    img.alpha_composite(ss.get())
    return img


def hook(ctx, lt):
    v = V(ctx)
    if v == 0:
        return fin(hook_frame(lt), lt, z=1.06, amp=6, cy=520)
    img = under(150)
    ss = SS(W, H, s=2)
    u = UW(ctx, lt, "fundo", 0.8, 1.2)
    mound_section(ss, 900, 150, lt, rooms=22, depth=560 * (0.3 + 0.7 * u), seed=7)
    # régua de 7 m
    ss.line([(1620, 150), (1620, 150 + 600 * u)], WHITE, 8)
    for k in range(8):
        y = 150 + k * 600 / 7
        if y < 150 + 600 * u + 1: ss.line([(1600, y), (1640, y)], WHITE, 6)
    if u > 0.9: big_text(ss, 1720, 760, "7 m", 90, YEL)
    tt = UW(ctx, lt, "toneladas", 0.4, 0.6)
    if tt > 0:
        ss.rrect(1240, 200, 1840, 360, 30, fill=(30, 20, 14, 220), ink=YEL, w=6)
        big_text(ss, 1540, 280, "40 TONELADAS", 92 * A.back(tt) + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt, z=1.02)


def title(ctx, lt):
    v = V(ctx)
    img = mata()
    ss = SS(W, H, s=2)
    x = (lt * 60) % 2400 - 300
    sauva(ss, x, 640, 150, lt, flip=1, walk=1.0, mand=lt * 3)
    u = A.back(clamp01(lt / 0.5))
    if v == 0:
        ss.rrect(W / 2 - 620, 150, W / 2 + 620, 470, 40, fill=(60, 30, 20, 215), ink=YEL, w=6)
        big_text(ss, W / 2, 240, "UM DIA NA PELE DE", 70 * u)
        big_text(ss, W / 2, 380, "UMA SAÚVA", 150 * u, YEL)
    else:
        icons = ["TRILHA", "CORTE", "HORTA", "REMÉDIO", "CIDADE"]
        for k, ic in enumerate(icons):
            a = clamp01((lt - 0.35 * k) / 0.4)
            if a <= 0: continue
            xx = 240 + k * 360
            ss.circle(xx, 360, 150 * A.back(a), fill=(60, 30, 20, 220), ink=YEL, w=6)
            big_text(ss, xx, 360, ic, 54 * a + 1, YEL if k != 3 else ANTI)
        ar = UW(ctx, lt, "arroz", 0.4, 0.5)
        if ar > 0:
            ss.circle(W / 2, 600, 26 * A.back(ar), fill=FUN, ink=INK, w=4)
            big_text(ss, W / 2, 680, "MENOR QUE UM GRÃO DE ARROZ", 46 * ar + 1)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def chapter(ctx, lt):
    img = under(820)
    ss = SS(W, H, s=2)
    u = A.back(clamp01(lt / 0.45))
    ss.circle(W / 2, 330, 150 * u + 1, fill=YEL, ink=INK, w=8)
    ss.text((W / 2, 330), ctx.p.get("num", "1"), int(190 * u) + 1, "anton", fill=INK)
    big_text(ss, W / 2, 590, ctx.p.get("title", ""), 104 * clamp01((lt - 0.2) / 0.4) + 1)
    x = 200 + lt * 140
    sauva(ss, x, 770, 90, lt, flip=1, walk=1.0)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= 1 · quem sou eu
def brasil_pts(cx, cy, s):
    p = [(-0.2, -1.0), (0.3, -0.9), (0.6, -0.6), (1.0, -0.45), (0.95, -0.1), (0.6, 0.15), (0.45, 0.55), (0.1, 0.9),
         (-0.15, 1.05), (-0.2, 0.7), (-0.5, 0.35), (-0.85, 0.15), (-1.0, -0.3), (-0.7, -0.6)]
    return A.spline([(cx + x * s, cy + y * s) for x, y in p], n=6)


def castes(ctx, lt):
    v = V(ctx)
    if v == 0:
        img = mata()
        ss = SS(W, H, s=2)
        u = UW(ctx, lt, "canto", 0.6, 0.8)
        ss.poly(brasil_pts(1450, 380, 260), fill=(80, 150, 70, int(220 * u)), ink=(*INK, int(255 * u)), w=5)
        rng = np.random.default_rng(2)
        for k in range(int(30 * u)):
            ss.circle(1450 + rng.uniform(-200, 200), 380 + rng.uniform(-220, 220), 9, fill=RED)
        m = UW(ctx, lt, "milhões", 0.4, 1.2)
        for k in range(int(10 + 50 * m)):
            x = ((k * 97 - lt * 120) % (W + 200)) - 100; y = 720 + (k * 37 % 120)
            sauva(ss, x, y, 28, lt + k, flip=1, walk=1.0, leaf=(k % 2 == 0))
        sauva(ss, 560, 560, 210, lt, flip=1, walk=0.5, mand=lt * 2, eye=1.3)
        img.alpha_composite(ss.get())
        return fin(img, lt)
    img = room_bg()
    ss = SS(W, H, s=2)
    queen(ss, 960, 470, 170, lt, wings=0, walk=0.1)
    g = UW(ctx, lt, "gigante", 0.6, 0.6); mn = UW(ctx, lt, "minúscula", 0.5, 0.5)
    sauva(ss, 380, 700, 40 + 0 * mn, lt, flip=1, walk=1.0 * mn, leaf=False)
    if mn > 0: big_text(ss, 380, 610, "MINÚSCULA", 44 * mn + 1)
    if g > 0:
        sauva(ss, 1560, 620, 150 * A.back(g) + 1, lt, flip=-1, walk=0.2, leaf=False, eye=1.2, col=(150, 46, 28))
        big_text(ss, 1560, 330, "GIGANTE", 60 * g + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def bus(ss, x, y, s):
    ss.rrect(x, y - s * 0.9, x + s * 3, y, s * 0.12, fill=(250, 196, 40), ink=INK, w=5)
    for k in range(6): ss.rect(x + s * (0.2 + k * 0.45), y - s * 0.75, x + s * (0.5 + k * 0.45), y - s * 0.45, fill=(150, 210, 240))
    for k in (0.5, 2.4): ss.circle(x + s * k, y, s * 0.22, fill=INK)


def person(ss, x, y, s, col=(60, 70, 120)):
    ss.circle(x, y - s * 0.88, s * 0.12, fill=(230, 180, 140), ink=INK, w=3)
    ss.line([(x, y - s * 0.75), (x, y - s * 0.35)], col, s * 0.16)
    ss.line([(x, y - s * 0.38), (x - s * 0.1, y)], col, s * 0.08); ss.line([(x, y - s * 0.38), (x + s * 0.1, y)], col, s * 0.08)


def sizes(ctx, lt):
    img = mata()
    ss = SS(W, H, s=2)
    u = UW(ctx, lt, "8", 0.8, 1.0)
    szs = [20, 45, 80, 130, 190]
    x = 160
    for k, s in enumerate(szs):
        a = clamp01(u * 5 - k)
        if a > 0:
            sauva(ss, x + s * 1.2, 620, s * A.back(a) + 1, lt + k, flip=1, walk=0.2, leaf=False, eye=1.2,
                  col=A.mixc(ANT, (140, 40, 24), k / 4))
        x += s * 2.6 + 40
    if u > 0.9:
        ss.line([(160, 760), (x, 760)], WHITE, 6)
        big_text(ss, 300, 820, "0,6 mm", 50); big_text(ss, x - 200, 820, "5 mm", 50, YEL)
    b = UW(ctx, lt, "ônibus", 0.5, 0.6)
    if b > 0:
        ss.rrect(1180, 150, 1860, 470, 30, fill=(255, 255, 255, int(230 * b)), ink=INK, w=5)
        person(ss, 1290, 430, 220)
        bus(ss, 1380, 430, 150 * A.back(b) + 1)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def jobs(ctx, lt):
    img = room_bg()
    ss = SS(W, H, s=2)
    a1 = UW(ctx, lt, "horta", 0.4); a2 = UW(ctx, lt, "carregam", 0.5); a3 = UW(ctx, lt, "soldados", 0.4)
    for k, (a, xx, lab) in enumerate(((a1, 330, "HORTA"), (a2, 960, "CORTA E CARREGA"), (a3, 1590, "SOLDADO"))):
        ss.rrect(xx - 290, 170, xx + 290, 780, 30, fill=(30, 18, 12, 200), ink=(*YEL, int(255 * max(0.3, a))), w=5)
        big_text(ss, xx, 230, lab, 50, YEL if a > 0.5 else (200, 180, 160))
    fungus_blob(ss, 330, 600, 170, lt, gong=0.5)
    sauva(ss, 330, 470, 40, lt, flip=1, walk=0.6 * a1, leaf=False)
    larva(ss, 280, 700, 40, lt)
    sauva(ss, 960, 560, 110, lt, flip=1, walk=1.0 * a2, mand=lt * 3)
    sauva(ss, 1590, 560, 150, lt, flip=-1, walk=0.1, leaf=False, eye=1.1, col=(150, 46, 28), mand=lt * 4 * a3)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def blur(ctx, lt):
    base = hook_frame(lt)
    m = UW(ctx, lt, "mal", 0.2, 0.5)
    img = base.filter(ImageFilter.GaussianBlur(2 + 22 * m))
    img = A.compound_eye(img, cell=int(18 + 30 * m), amount=m) if m > 0 else img
    gray = img.convert("L").convert("RGBA")
    img = Image.blend(img, gray, 0.6 * m)
    d = UW(ctx, lt, "terra", 0.3, 0.8)
    if d > 0:
        dark = gbg()
        ss = SS(W, H, s=2)
        c = UW(ctx, lt, "cheiro", 0.3, 0.6)
        for k in range(7):
            ph = (lt * 0.4 + k / 7) % 1
            x = lerp(200, 1700, ph); y = 500 + 120 * math.sin(ph * 6 + k)
            ss.circle(x, y, 40 + 60 * c, fill=(*MAG, int(160 * c * (1 - abs(ph - 0.5)))))
        sauva(ss, 960, 620, 130, lt, flip=1, walk=0.5, leaf=False, eye=0.6)
        dark.alpha_composite(ss.get())
        img = Image.blend(img, dark, d)
    return fin(img, lt)


# ======================================================================= 2 · trilha e corte
def trail(ctx, lt):
    img = mata()
    ss = SS(W, H, s=2)
    # estrada limpa vista de cima e em perspectiva
    ss.poly([(880, 560), (1040, 560), (1500, 880), (420, 880)], fill=(226, 150, 96))
    for k in range(18):
        ph = (k / 18 + lt * 0.06) % 1
        y = lerp(560, 860, ph ** 1.6); s = lerp(10, 70, ph ** 1.6)
        x = lerp(960, 960 + (k % 2 * 2 - 1) * 200, ph ** 1.6)
        sauva(ss, x, y, s, lt + k, flip=1 if k % 2 else -1, walk=1.0, leaf=(k % 2 == 1))
    u = UW(ctx, lt, "cem", 0.4, 0.8)
    if u > 0:
        ss.line([(1500, 300), (1500, 300 + 360 * u)], WHITE, 8)
        big_text(ss, 1640, 420, "+100 m", 80 * A.back(u) + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt, z=1.04)


def scent(ctx, lt):
    img = gbg()
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(11)
    for k in range(40):
        ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(20, 60), fill=(50, 50, 58))
    g = UW(ctx, lt, "brilha", 0.3, 0.8)
    path = A.spline([(-40, 760), (400, 640), (800, 700), (1200, 560), (1600, 600), (W + 40, 480)], n=12, closed=False)
    ss.line(path, (*MAG, int(60 + 150 * g)), int(40 + 50 * g))
    ss.line(path, (255, 200, 240, int(200 * g)), 10)
    f = UW(ctx, lt, "ferrão", 0.3, 0.6)
    t0 = (lt * 0.08) % 1
    i = int(len(path) * (0.25 + 0.5 * t0)); px, py = path[min(i, len(path) - 1)]
    sauva(ss, px, py - 60, 100, lt, flip=-1, walk=1.0, leaf=False, eye=0.6, rot=0)
    if f > 0:
        tx = px + 100; ss.circle(tx, py - 40, 30 * f, fill=(*MAG, 200))
    q = UW(ctx, lt, "seguir", 0.4, 0.6)
    for k in range(int(6 * max(g, q))):
        j = int(len(path) * ((k * 0.13 + lt * 0.05) % 1))
        x2, y2 = path[min(j, len(path) - 1)]
        sauva(ss, x2, y2 - 30, 40, lt + k, flip=1, walk=1.0, leaf=False, eye=0.6)
    img.alpha_composite(ss.get())
    return fin(A.vignette(img, 0.5), lt)


def leaf_big(ss, cx, cy, r, cut=0.0, col=LEAF):
    """folha inteira grande com um pedaço em meia-lua saindo da borda de baixo"""
    pts = A.spline([(cx - r * 1.6, cy), (cx - r, cy - r * 0.7), (cx, cy - r * 0.85), (cx + r, cy - r * 0.6),
                    (cx + r * 1.7, cy), (cx + r, cy + r * 0.6), (cx, cy + r * 0.75), (cx - r, cy + r * 0.6)], n=8)
    ss.poly(pts, fill=col, ink=INK, w=6)
    ss.line([(cx - r * 1.6, cy), (cx + r * 1.7, cy)], LEAF_D, 10)


def cut(ctx, lt):
    v = V(ctx)
    img = mata().filter(ImageFilter.GaussianBlur(5))
    ss = SS(W, H, s=2)
    leaf_big(ss, 960, 400, 300)
    cx, cy, R = 1040, 560, 170
    if v == 0:
        u = UW(ctx, lt, "meia", 1.8, 2.0)
    else:
        u = 0.6 + 0.2 * clamp01(lt / max(1, ctx.dur))
    a1 = math.pi * (1 - u)
    arc = A.ell_pts(cx, cy, R, R, a0=math.pi, a1=math.pi + math.pi * u, n=40)
    ss.line(arc, (40, 60, 30), 10)
    # a formiga com a perna de compasso no centro, cabeça girando no arco
    ax, ay = cx + R * math.cos(math.pi + math.pi * u), cy + R * math.sin(math.pi + math.pi * u)
    ss.line([(cx, cy), (ax, ay)], (*YEL, 150), 6)
    ss.circle(cx, cy, 14, fill=YEL, ink=INK, w=4)
    ang = math.degrees(math.pi + math.pi * u) + 90
    sauva(ss, (cx + ax) / 2, (cy + ay) / 2, 100, lt, flip=1, walk=0.3, leaf=False, rot=ang, mand=lt * 8)
    if v == 1:
        b = UW(ctx, lt, "vibro", 0.2, 0.5)
        for k in range(4):
            r = 60 + ((lt * 1.5 + k / 4) % 1) * 420
            ss.circle(ax, ay, r, ink=(*MINT, int(220 * b * (1 - r / 480))), w=8)
        e = UW(ctx, lt, "elétrica", 0.4, 0.5)
        if e > 0: big_text(ss, 1600, 760, "SERRA", 90 * A.back(e) + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt, z=1.03, amp=6)


def mandible(ss, x, y, s, worn=0.0, zinc=0.0, xray=1.0):
    """mandíbula (de cima): lâmina curva com dentes; zinc acende a ponta em prata"""
    body = A.spline([(0, 0), (0.6, -0.35), (1.3, -0.25), (1.75, 0.2), (1.5, 0.3), (0.8, 0.1), (0.2, 0.35)], n=8)
    P = lambda pts: [(x + px * s, y + py * s) for px, py in pts]
    ss.poly(P(body), fill=(60, 70, 140) if xray else ANT, ink=(180, 200, 255), w=6)
    for k in range(5):
        tx = 0.55 + k * 0.22
        hgt = 0.16 * (1 - worn * (0.4 + 0.6 * (k > 2)))
        ss.poly(P([(tx - 0.08, 0.15 + 0.05 * k * 0.2), (tx, 0.15 + hgt + 0.03 * k), (tx + 0.08, 0.15 + 0.05 * k * 0.2)]),
                fill=A.mixc((90, 100, 170), (230, 236, 245), zinc), ink=(180, 200, 255), w=4)
    tipc = A.mixc((90, 100, 170), (230, 236, 245), zinc)
    ss.poly(P([(1.35, -0.18), (1.75 - 0.25 * worn, 0.2), (1.45, 0.25)]), fill=tipc, ink=(180, 200, 255), w=4)
    if zinc > 0:
        ss.circle(x + 1.6 * s, y + 0.1 * s, s * 0.35, ink=(*WHITE, int(200 * zinc)), w=6)


def zinc(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    z = UW(ctx, lt, "zinco", 0.3, 0.6)
    mandible(ss, 360, 420, 520, zinc=z)
    if z > 0:
        ss.circle(1540, 300, 120 * A.back(z) + 1, fill=(200, 206, 220), ink=INK, w=6)
        big_text(ss, 1540, 300, "Zn", 110 * z + 1, INK if False else (40, 40, 60))
    d = UW(ctx, lt, "duro", 0.3, 0.6)
    if d > 0: big_text(ss, 1540, 560, "FIO MAIS DURO", 70 * d + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def worn(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    g = UW(ctx, lt, "gasta", 0.3, 1.0)
    mandible(ss, 120, 300, 300, worn=0.0, zinc=1.0)
    mandible(ss, 1000, 300, 300, worn=g, zinc=1.0)
    big_text(ss, 380, 200, "NOVA", 64, MINT); big_text(ss, 1260, 200, "GASTA", 64, RED)
    vv = UW(ctx, lt, "velocidade", 0.6, 1.0)
    ss.rrect(140, 560, 140 + 560 * vv, 620, 20, fill=MINT)
    ss.rrect(1020, 560, 1020 + 280 * vv, 620, 20, fill=RED)
    c = UW(ctx, lt, "carregadoras", 0.5, 0.8)
    if c > 0:
        sauva(ss, lerp(1700, 1500, c), 760, 70, lt, flip=-1, walk=1.0, mand=lt * 3)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def carry(ctx, lt):
    img = mata()
    ss = SS(W, H, s=2)
    u = UW(ctx, lt, "8", 0.6, 1.0)
    sauva(ss, 560, 600, 200, lt, flip=1, walk=0.8, mand=lt * 3)
    # balança: formiga × 8 formigas
    ss.rrect(1100, 180, 1820, 470, 30, fill=(255, 255, 255, 220), ink=INK, w=5)
    for k in range(int(8 * u + 0.01)):
        sauva(ss, 1180 + (k % 4) * 150, 290 + (k // 4) * 110, 26, lt, flip=1, walk=0, leaf=False)
    big_text(ss, 1460, 430, "%d×" % int(round(8 * u)), 70, (200, 60, 40))
    c = UW(ctx, lt, "costas", 0.6, 0.6)
    if c > 0:
        ss.rrect(1100, 500, 1820, 800, 30, fill=(255, 255, 255, int(220 * c)), ink=INK, w=5)
        person(ss, 1300, 780, 230)
        ss.rrect(1200, 470, 1420, 600, 18, fill=(150, 150, 160), ink=INK, w=4)
        big_text(ss, 1310, 535, "500 kg", 44)
        big_text(ss, 1620, 650, "LADEIRA", 60, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def hitch(ctx, lt):
    v = V(ctx)
    img = mata()
    ss = SS(W, H, s=2)
    cx, cy = 820, 620
    sauva(ss, cx, cy, 230, lt, flip=1, walk=0.8, mand=lt * 3)
    lx, ly = A.xf([(-0.05, -1.1)], cx, cy, 230)[0]
    top = (lx - 30, ly + 230 * 0.72 - 230 * 0.95)
    h = UW(ctx, lt, "carona", 0.3, 0.5) if v == 0 else 1.0
    if h > 0:
        sauva(ss, top[0], top[1] - 22, 30 * A.back(h) + 1, lt, flip=1, walk=0.0, leaf=False, eye=1.4)
        ss.circle(top[0], top[1] - 40, 70, ink=(*YEL, int(200 * h)), w=6)
    if v == 1:
        m = UW(ctx, lt, "mosca", 0.4, 1.4); e = UW(ctx, lt, "espanta", 0.2, 0.8)
        fx = lerp(1700, top[0] + 160, m) + 600 * e; fy = lerp(200, top[1] - 80, m) - 300 * e
        fly(ss, fx + 20 * math.sin(lt * 9), fy + 14 * math.cos(lt * 11), 40, lt, flip=-1)
        if e > 0 and e < 1:
            for k in range(6):
                a = k * math.pi / 3
                ss.line([(top[0] + 60 * math.cos(a), top[1] - 40 + 60 * math.sin(a)),
                         (top[0] + 100 * math.cos(a), top[1] - 40 + 100 * math.sin(a))], YEL, 8)
    img.alpha_composite(ss.get())
    return fin(img, lt, z=1.03, cx=820, cy=420)


def tease(ctx, lt):
    v = V(ctx)
    if v == 0:   # a folha some no buraco
        img = mata()
        ss = SS(W, H, s=2)
        ss.ellipse(1400, 760, 120, 40, fill=(30, 16, 10))
        u = clamp01(lt / max(1, ctx.dur))
        sauva(ss, lerp(500, 1380, u), lerp(700, 740, u), lerp(120, 60, u), lt, flip=1, walk=1.0)
        big_text(ss, 960, 230, "?", 220 * A.back(clamp01(lt / 0.5)) + 1, YEL)
        img.alpha_composite(ss.get())
        return fin(img, lt)
    if v == 1:   # praga
        img = room_bg()
        ss = SS(W, H, s=2)
        u = U(ctx, lt, 0.3, 1.6)
        fungus_blob(ss, 960, 520, 360, lt, sick=0.3 * u)
        rng = np.random.default_rng(4)
        for k in range(int(20 * u)):
            ss.circle(960 + rng.uniform(-300, 300), 520 + rng.uniform(-200, 200), rng.uniform(20, 50), fill=(*MOLD, 220))
        img.alpha_composite(ss.get())
        return fin(img, lt)
    if v == 2:   # descer
        img = under(-400 + 0)
        ss = SS(W, H, s=2)
        u = clamp01(lt / max(1, ctx.dur))
        sauva(ss, 960, lerp(200, 700, u), 90, lt, flip=1, walk=1.0, leaf=False, rot=70)
        img.alpha_composite(ss.get())
        return fin(img, lt, z=1.02 + 0.1 * u)
    img = rain_bg()   # v3: içá voando
    ss = SS(W, H, s=2)
    u = clamp01(lt / max(1, ctx.dur))
    queen(ss, lerp(300, 1500, u), lerp(700, 260, u), 90, lt, wings=1.0, flap=1.0, rot=-15)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 3 · a horta
def nest(ctx, lt):
    v = V(ctx)
    img = under(150)
    ss = SS(W, H, s=2)
    if v == 0:
        pts = mound_section(ss, 960, 150, lt, rooms=10, depth=520, seed=3, lit=0.6)
        px, py = pts[2]
        u = clamp01(lt / max(1, ctx.dur * 0.6))
        path = A.spline([(960 + (px - 960) * 0.2, 110), ((px + 960) / 2, (py + 150) / 2), (px, py)], n=20, closed=False)
        i = min(len(path) - 1, int(u * (len(path) - 1)))
        sauva(ss, path[i][0], path[i][1], 30, lt, flip=1, walk=1.0)
        b = UW(ctx, lt, "branca", 0.6, 0.8)
        if b > 0:
            ss.circle(1600, 380, 200 * A.back(b) + 1, fill=ROOM, ink=YEL, w=8)
            fungus_blob(ss, 1600, 400, 150 * b + 1, lt)
        img.alpha_composite(ss.get())
        return fin(img, lt)
    u = UW(ctx, lt, "salas", 0.8, 1.5)
    mound_section(ss, 900, 150, lt, rooms=int(8 + 40 * u), depth=640, seed=12)
    n = UW(ctx, lt, "8", 0.4, 1.0)
    if n > 0:
        ss.rrect(1420, 190, 1880, 420, 30, fill=(30, 20, 14, 220), ink=YEL, w=6)
        big_text(ss, 1650, 260, "1.149 a", 56)
        big_text(ss, 1650, 350, "7.864 SALAS", 72 * n + 1, YEL)
    a = UW(ctx, lt, "andares", 0.8, 0.8)
    if a > 0:
        ss.rect(1560, 790 - 640 * a, 1760, 790, fill=(230, 220, 200, 230))
        for k in range(2):
            for j in range(3):
                ss.rect(1580 + j * 60, 790 - 640 * a + 60 + k * 300, 1620 + j * 60, 790 - 640 * a + 160 + k * 300, fill=(120, 170, 210))
        big_text(ss, 1660, 820, "~7 m", 60, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def lettuce(ss, cx, cy, s):
    rng = np.random.default_rng(8)
    for k in range(10):
        a = k * 0.63
        ss.ellipse(cx + math.cos(a) * s * 0.4, cy + math.sin(a) * s * 0.25, s * 0.5, s * 0.35, fill=(130, 210, 90), ink=INK, w=4)
    ss.ellipse(cx, cy, s * 0.4, s * 0.3, fill=(190, 240, 140), ink=INK, w=4)


def garden(ctx, lt):
    v = V(ctx)
    img = room_bg()
    ss = SS(W, H, s=2)
    if v == 0:
        fungus_blob(ss, 760, 520, 330, lt, gong=0.2)
        sauva(ss, 760, 300, 50, lt, flip=1, walk=0.6, leaf=False)
        a = UW(ctx, lt, "alface", 0.4, 0.6)
        if a > 0:
            lettuce(ss, 1500, 400, 200 * A.back(a) + 1)
        f = UW(ctx, lt, "futebol", 0.4, 0.6)
        if f > 0:
            ss.circle(1500, 700, 110 * A.back(f) + 1, fill=WHITE, ink=INK, w=5)
            for k in range(5):
                aa = k * 2 * math.pi / 5
                ss.circle(1500 + 60 * math.cos(aa), 700 + 60 * math.sin(aa), 22 * f, fill=INK)
        d = UW(ctx, lt, "adubo", 0.4, 0.6)
        if d > 0: big_text(ss, 760, 170, "FOLHA = ADUBO", 80 * A.back(d) + 1, YEL)
    elif v == 1:
        p = UW(ctx, lt, "pasta", 1.2, 1.4)
        fungus_blob(ss, 1100, 560, 300, lt)
        rng = np.random.default_rng(3)
        for k in range(int(4 + 18 * p)):
            ss.circle(1100 + rng.uniform(-200, 200), 330 + rng.uniform(-30, 30), 14 + 10 * (1 - p), fill=A.mixc(LEAF, (80, 140, 40), p), ink=INK, w=2)
        leaf_piece(ss, 520, 430, 200 * (1 - 0.8 * p) + 1, 10, flut=math.sin(lt * 4))
        sauva(ss, 520, 600, 70, lt, flip=1, walk=0.2, leaf=False, mand=lt * 10)
        sauva(ss, 1100, 280, 40, lt, flip=-1, walk=0.3, leaf=False)
        c = UW(ctx, lt, "cocô", 0.3, 0.5)
        if c > 0:
            for k in range(5):
                ss.circle(980 + k * 60, 300 + 40 * ((lt * 1.2 + k * 0.2) % 1), 12, fill=(150, 100, 50))
        e = UW(ctx, lt, "enzimas", 0.3, 0.6)
        if e > 0:
            for k in range(14):
                aa = k * 0.45 + lt
                ss.circle(1100 + 260 * math.cos(aa), 560 + 170 * math.sin(aa), 9 * e, fill=(*MINT, 230))
    else:
        g = UW(ctx, lt, "bolinhas", 0.3, 1.5)
        fungus_blob(ss, 760, 520, 330, lt, gong=g)
        l = UW(ctx, lt, "larvas", 0.4, 0.6)
        if l > 0:
            larva(ss, 1500, 560, 90 * l + 1, lt)
            ss.circle(1620, 520, 30, fill=GONG, ink=INK, w=4)
        s2 = UW(ctx, lt, "seiva", 0.4, 0.6)
        if s2 > 0:
            leaf_piece(ss, 1450, 330, 150, 0)
            sauva(ss, 1580, 380, 60, lt, flip=-1, walk=0, leaf=False, mand=lt * 6)
            for k in range(4):
                ss.circle(1520 - k * 10, 360 + ((lt * 1.5 + k * 0.25) % 1) * 30, 8, fill=(170, 230, 120))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def ancient(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    ss.line([(160, 520), (1760, 520)], WHITE, 10)
    if v == 0:
        u = UW(ctx, lt, "milhões", 0.6, 1.4)
        x = lerp(1760, 220, u)
        ss.rect(x, 470, 1760, 570, fill=(*FUN, 200))
        big_text(ss, 260, 420, "50 MILHÕES DE ANOS", 56 * clamp01(u * 2) + 1, YEL, anchor="lm")
        fungus_blob(ss, 300, 680, 90, lt)
        g = UW(ctx, lt, "gente", 0.4, 0.5)
        if g > 0:
            ss.line([(1740, 470), (1740, 570)], RED, 12)
            person(ss, 1740, 460, 200 * g + 1)
            big_text(ss, 1560, 650, "VOCÊS: ~300 MIL", 44 * g + 1, RED)
        n = UW(ctx, lt, "formigueiro", 0.4, 0.5)
        if n > 0: big_text(ss, 960, 780, "SÓ DENTRO DO FORMIGUEIRO", 50 * n + 1)
    else:
        a = UW(ctx, lt, "1928", 0.3, 0.6)
        ss.line([(1500, 470), (1500, 570)], ANTI, 12)
        big_text(ss, 1500, 420, "1928", 70 * A.back(a) + 1, ANTI)
        m = UW(ctx, lt, "milhões", 0.5, 1.0)
        ss.rect(lerp(1500, 200, m), 490, 1500, 550, fill=(*BACT, 160))
        big_text(ss, 520, 640, "FORMIGAS: MILHÕES DE ANOS", 56 * clamp01(m * 2) + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def warn(ctx, lt):
    v = V(ctx)
    if v == 0:
        img = gbg()
        ss = SS(W, H, s=2)
        p = UW(ctx, lt, "mal", 0.3, 0.6); q = UW(ctx, lt, "químico", 0.3, 0.8)
        fungus_blob(ss, 960, 560, 330, lt, col=(200, 200, 200), dark=(140, 140, 140), sick=0.5 * p)
        leaf_piece(ss, 960, 380, 130 * (0.4 + 0.6 * p) + 1, 0, col=POIS, dark=S0.POIS_L)
        for k in range(4):
            r = 120 + ((lt * 0.8 + k / 4) % 1) * 700
            ss.circle(960, 520, r, ink=(*POIS, int(220 * q * (1 - r / 820))), w=10)
        c = UW(ctx, lt, "cardápio", 0.3, 0.5)
        if c > 0:
            ss.rrect(80, 160, 520, 600, 24, fill=(250, 246, 230), ink=INK, w=5)
            big_text(ss, 300, 220, "CARDÁPIO", 52, INK if False else (90, 50, 30))
            for k, (txt, ok) in enumerate((("MANGA", 1), ("ROSA", 1), ("?", 0))):
                ss.text((150, 320 + k * 90), txt, 46, "mont-ExtraBold", fill=(60, 40, 30), anchor="lm")
                ss.text((470, 320 + k * 90), "SIM" if ok else "NÃO", 40, "mont-ExtraBold", fill=(40, 160, 60) if ok else RED, anchor="mm")
        img.alpha_composite(ss.get())
        return fin(A.vignette(img, 0.45), lt)
    img = mata()
    ss = SS(W, H, s=2)
    h = 10 * UW(ctx, lt, "10", 0.6, 1.6)
    clock(ss, 1600, 330, 190, h)
    big_text(ss, 1600, 600, "%d h" % int(h), 80, YEL)
    sw = UW(ctx, lt, "planta", 0.3, 1.0)
    S0.plant(ss, 380, 760, 260, A.mixc(LEAF, POIS, 0.7), A.mixc(LEAF_D, POIS, 0.7), lt)
    S0.plant(ss, 1100, 760, 260, LEAF, LEAF_D, lt)
    for k in range(6):
        ph = (lt * 0.15 + k / 6) % 1
        x = lerp(lerp(380, 1100, sw), 760, ph)
        sauva(ss, x, 780, 34, lt + k, flip=-1, walk=1.0, leaf=True)
    if sw > 0.5:
        ss.line([(300, 400), (460, 560)], RED, 16); ss.line([(460, 400), (300, 560)], RED, 16)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 4 · remédio e lixo
def mold(ctx, lt):
    img = room_bg()
    ss = SS(W, H, s=2)
    i = UW(ctx, lt, "inimigo", 0.3, 2.0); t2 = UW(ctx, lt, "inteira", 0.8, 1.2)
    fungus_blob(ss, 960, 540, 380, lt, sick=0.5 * max(i * 0.4, t2))
    rng = np.random.default_rng(6)
    n = int(6 + 40 * max(i * 0.5, t2))
    for k in range(n):
        x = 960 + rng.uniform(-340, 340); y = 540 + rng.uniform(-220, 220)
        r = rng.uniform(18, 46)
        ss.circle(x, y, r, fill=(*MOLD, 230), ink=MOLD_D, w=3)
        for j in range(3):
            aa = rng.uniform(0, 6.28)
            ss.line([(x, y), (x + math.cos(aa) * r * 1.6, y + math.sin(aa) * r * 1.6)], MOLD_D, 4)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def bact(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    w_ = UW(ctx, lt, "branco", 0.3, 0.8)
    sauva(ss, 620, 560, 280, lt, flip=1, walk=0.0, leaf=False, col=A.mixc(ANT, (90, 100, 170), 0.6))
    rng = np.random.default_rng(1)
    for k in range(int(60 * w_)):
        x, y = A.xf([(rng.uniform(-0.2, 0.3), rng.uniform(-0.2, 0.1))], 620, 560, 280)[0]
        ss.circle(x, y, rng.uniform(5, 11), fill=(*BACT, 230))
    b = UW(ctx, lt, "bactérias", 0.3, 0.6)
    if b > 0:
        ss.circle(1250, 330, 170 * A.back(b) + 1, fill=(20, 24, 70), ink=WHITE, w=6)
        for k in range(10):
            aa = k * 0.62 + lt * 0.3
            cx, cy = 1250 + 100 * math.cos(aa) * b, 330 + 100 * math.sin(aa) * b
            ss.oval(cx, cy, 40 * b + 1, 14 * b + 1, math.degrees(aa), fill=BACT, ink=INK, w=3)
    a = UW(ctx, lt, "antibiótico", 0.3, 1.0)
    if a > 0:
        fungus_blob(ss, 1600, 700, 150, lt)
        for k in range(6):
            ss.circle(1600 + 120 * math.cos(k) , 700 + 60 * math.sin(k), 26 * (1 - a), fill=(*MOLD, 230))
        for k in range(8):
            ph = (lt * 0.7 + k / 8) % 1
            ss.circle(lerp(1250, 1600, ph), lerp(420, 650, ph), 12, fill=(*ANTI, 230))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def trash(ctx, lt):
    v = V(ctx)
    if v == 0:
        img = under(150)
        ss = SS(W, H, s=2)
        mound_section(ss, 700, 150, lt, rooms=14, depth=600, seed=21)
        u = UW(ctx, lt, "lixo", 0.3, 0.8)
        ss.circle(1480, 520, 260 * A.back(u) + 1, fill=ROOM, ink=TRASH, w=10)
        rng = np.random.default_rng(2)
        for k in range(30):
            ss.circle(1480 + rng.uniform(-180, 180), 600 + rng.uniform(-60, 80), rng.uniform(14, 30) * u, fill=A.mixc(TRASH, (90, 70, 40), rng.uniform(0, 1)))
        o = UW(ctx, lt, "velhas", 0.3, 0.6)
        if o > 0:
            sauva(ss, 1480 + 60 * math.sin(lt), 440, 60, lt, flip=-1, walk=0.6, leaf=False, col=(110, 70, 40))
            big_text(ss, 1480, 220, "LIXEIRAS", 64 * o + 1, TRASH)
        img.alpha_composite(ss.get())
        return fin(img, lt)
    img = gbg()
    ss = SS(W, H, s=2)
    fungus_blob(ss, 1500, 560, 260, lt, col=(220, 220, 220), dark=(160, 160, 160))
    c = UW(ctx, lt, "cheiro", 0.3, 0.6); e = UW(ctx, lt, "expulsam", 0.3, 0.8)
    x = lerp(500, 980, clamp01(lt / max(1, ctx.wt("expulsam")))) - 700 * e
    for k in range(5):
        r = 70 + ((lt * 0.9 + k / 5) % 1) * 160
        ss.circle(x, 560, r, ink=(*TRASH, int(220 * c * (1 - r / 240))), w=12)
    sauva(ss, x, 600, 90, lt, flip=1, walk=1.0, leaf=False, col=(150, 140, 120))
    for k in range(3):
        gx = 1200 - 60 * e + k * 60
        sauva(ss, gx, 450 + k * 120, 70, lt, flip=-1, walk=0.5, leaf=False, col=(220, 220, 225), mand=lt * 8 * e)
    q = UW(ctx, lt, "quarentena", 0.3, 0.6)
    if q > 0: big_text(ss, 960, 200, "QUARENTENA", 100 * A.back(q) + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(A.vignette(img, 0.45), lt)


# ======================================================================= 5 · a cidade
def cement(ctx, lt):
    img = under(150)
    ss = SS(W, H, s=2)
    c = UW(ctx, lt, "cimento", 0.3, 1.2)
    d = UW(ctx, lt, "pedra", 1.4, 1.6)
    if d > 0:   # terra retirada: fundo claro onde já cavaram
        ss.rect(0, 150 + (1 - d) * 700, W, H, fill=(232, 226, 210, int(255 * d)))
    mound_section(ss, 960, 150, lt, rooms=30, depth=620, seed=12, gardens=False, cement=max(c, d))
    if c > 0 and d < 0.5:
        ss.rect(900, 0, 1020, 100, fill=(200, 200, 205))
        for k in range(6):
            ss.circle(960 + 20 * math.sin(lt * 5 + k), 100 + ((lt * 1.2 + k / 6) % 1) * 80, 18, fill=(200, 200, 205))
    t2 = UW(ctx, lt, "toneladas", 0.3, 0.6)
    if t2 > 0 and d < 0.4:
        big_text(ss, 1550, 260, "~10 t DE CIMENTO", 56 * t2 + 1, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def earth(ctx, lt):
    img = mata()
    ss = SS(W, H, s=2)
    g = UW(ctx, lt, "grão", 0.3, 1.2)
    sauva(ss, 420, 650, 150, lt, flip=1, walk=0.6, leaf=False, mand=lt * 3)
    ss.circle(*A.xf([(1.2, 0.08)], 420, 650, 150)[0], 18, fill=SOIL0, ink=INK, w=3)
    hgt = 80 + 300 * g
    ss.poly([(780, 760), (1100, 760 - hgt), (1420, 760)], fill=SOIL0, ink=INK, w=5)
    e = UW(ctx, lt, "elefantes", 0.6, 1.0)
    for k in range(8):
        a = clamp01(e * 8 - k)
        if a > 0:
            elephant(ss, 1380 + (k % 4) * 130, 240 + (k // 4) * 150, 50 * A.back(a) + 1)
    if e > 0.9:
        big_text(ss, 1580, 560, "= 40 t", 80, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def wind(ctx, lt):
    img = under(420)
    ss = SS(W, H, s=2)
    ss.poly(A.spline([(400, 428), (700, 300), (960, 260), (1220, 300), (1520, 428)], n=10, closed=False) + [(1520, 430), (400, 430)], fill=(200, 130, 86))
    for x in (960,):
        ss.line([(x, 262), (x, 820)], (40, 22, 16), 40)
    for x in (520, 1400):
        ss.line([(x, 410), ((x + 960) / 2, 760), (960, 820)], (40, 22, 16), 30)
    fungus_blob(ss, 960, 800, 120, lt)
    w_ = UW(ctx, lt, "vento", 0.3, 0.8)
    for k in range(6):
        x = ((lt * 500 + k * 360) % (W + 400)) - 200
        A.arrow(ss, x, 160 + 20 * math.sin(k), x + 160, 160 + 20 * math.sin(k), (*WHITE, int(220 * w_)), w=18)
    o = UW(ctx, lt, "meio", 0.3, 0.8)
    for k in range(5):
        ph = (lt * 0.6 + k / 5) % 1
        if o > 0: ss.circle(960, lerp(800, 220, ph), 18, fill=(*RED, int(200 * o)))
        n = UW(ctx, lt, "lados", 0.3, 0.8)
        if n > 0:
            for x in (520, 1400):
                p = (ph + 0.3) % 1
                ss.circle(lerp(x, 960, p), lerp(410, 800, p), 16, fill=(*MINT, int(220 * n)))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def co2(ctx, lt):
    img = gbg()
    ss = SS(W, H, s=2)
    a = UW(ctx, lt, "antenas", 0.3, 0.6)
    # antenas na borda de baixo
    for sg in (-1, 1):
        sw = math.sin(lt * 2.4 + sg)
        ss.line([(960 + sg * 120, H + 20), (960 + sg * 200, 900), (960 + sg * (330 + 30 * sw), 760 - 40 * sw)], (120, 60, 40), 34)
    g = UW(ctx, lt, "carbônico", 0.3, 0.8)
    rng = np.random.default_rng(4)
    rooms = [(380, 300, 0.9), (960, 260, 0.3), (1540, 320, 0.6), (650, 560, 0.15), (1300, 560, 0.75)]
    for (x, y, c) in rooms:
        ss.ellipse(x, y, 170, 110, fill=(60, 60, 68), ink=(110, 110, 120), w=4)
        for k in range(int(30 * c * g)):
            ss.circle(x + rng.uniform(-140, 140), y + rng.uniform(-80, 80), rng.uniform(6, 14), fill=(*MINT, 200))
    h = UW(ctx, lt, "horta", 0.6, 1.0)
    if h > 0:
        x, y = rooms[3][:2]
        fungus_blob(ss, x, y, 110 * h + 1, lt, col=(230, 230, 220), dark=(180, 180, 170))
        ss.ellipse(x, y, 190, 130, ink=(*YEL, int(255 * h)), w=8)
    img.alpha_composite(ss.get())
    return fin(A.vignette(img, 0.45), lt)


# ======================================================================= 6 · a revoada
def flight(ctx, lt):
    v = V(ctx)
    if v == 0:
        img = rain_bg()
        ss = SS(W, H, s=2)
        ss.poly(A.spline([(500, 770), (800, 640), (960, 620), (1120, 640), (1420, 770)], n=10, closed=False) + [(1420, 780), (500, 780)], fill=(180, 110, 70))
        o = UW(ctx, lt, "portas", 0.3, 0.8)
        n = UW(ctx, lt, "asas", 0.3, 1.5)
        for k in range(int(3 + 14 * n)):
            ph = ((lt * 0.12 + k * 0.137) % 1)
            x = 960 + (k % 7 - 3) * 160 * ph + 40 * math.sin(lt + k)
            y = lerp(620, 80, ph)
            queen(ss, x, y, 30 if k % 3 else 20, lt + k, wings=1.0, flap=1.0, rot=-20, col=QUEEN if k % 3 else MALE)
        d = UW(ctx, lt, "dezembro", 0.6, 0.6)
        if d > 0: big_text(ss, 1580, 230, "SET → DEZ", 70 * A.back(d) + 1, YEL)
        img.alpha_composite(ss.get())
        return fin(img, lt)
    # v1: Visão do Bicho — olhos de içá
    img = rain_bg()
    m = UW(ctx, lt, "maiores", 0.4, 0.8)
    if m > 0: img = A.compound_eye(img, cell=26, amount=0.6 * m)
    ss = SS(W, H, s=2)
    queen(ss, 640, 520, 190, lt, wings=1.0, flap=0.3, eye=2.6 * (0.6 + 0.4 * m))
    r = UW(ctx, lt, "machos", 0.3, 0.8)
    for k in range(int(5 * r)):
        aa = k * 1.25 + lt * 0.8
        queen(ss, 1300 + 300 * math.cos(aa), 420 + 200 * math.sin(aa), 50, lt + k, wings=1.0, flap=1.0, col=MALE, eye=1.6)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def sperm(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    queen(ss, 820, 500, 230, lt, wings=0.6, col=A.mixc(QUEEN, (90, 100, 170), 0.6))
    b = UW(ctx, lt, "bolsinha", 0.3, 0.6)
    px, py = A.xf([(-1.0, 0.05)], 820, 500, 230)[0]
    ss.circle(px, py, 40 * b + 1, fill=(*ANTI, 220), ink=WHITE, w=4)
    n = UW(ctx, lt, "465", 0.8, 1.6)
    if n > 0:
        big_text(ss, 1500, 330, "%d" % int(465 * n), 170, YEL)
        big_text(ss, 1500, 470, "MILHÕES", 80)
    i = UW(ctx, lt, "inteira", 0.3, 0.6)
    if i > 0: big_text(ss, 1500, 650, "PRA VIDA TODA", 70 * i + 1, ANTI)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def land(ctx, lt):
    img = under(560)
    ss = SS(W, H, s=2)
    a = UW(ctx, lt, "asas", 0.2, 0.8)
    dg = UW(ctx, lt, "buraco", 0.3, 1.5)
    queen(ss, 760, 470 + 120 * dg, 150, lt, wings=1 - a, walk=0.3, rot=30 * dg)
    if a > 0:
        for k in range(2):
            ss.poly([(900 + k * 90, 520 + 40 * a), (1150 + k * 90, 470 + 60 * a), (1180 + k * 90, 520 + 60 * a)], fill=(235, 240, 255, 160), ink=INK, w=3)
    if dg > 0:
        ss.ellipse(760, 600, 160 * dg + 1, 60 * dg + 1, fill=(50, 28, 20))
    b = UW(ctx, lt, "bolinha", 0.3, 0.6)
    if b > 0:
        ss.circle(1450, 340, 170 * A.back(b) + 1, fill=ROOM, ink=YEL, w=8)
        ss.circle(1450, 340, 34 * b + 1, fill=FUN, ink=INK, w=4)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def pellet(ctx, lt):
    img = room_bg()
    ss = SS(W, H, s=2)
    m = UW(ctx, lt, "mãe", 0.3, 0.6)
    queen(ss, 760, 500, 160, lt, wings=0, walk=0.1)
    hx, hy = A.xf([(1.2, 0.1)], 760, 500, 160)[0]
    p = UW(ctx, lt, "planta", 0.3, 1.5)
    fungus_blob(ss, hx + 120, hy + 120, 20 + 120 * p, lt)
    if m > 0:
        ss.rrect(1340, 170, 1860, 400, 30, fill=(30, 18, 12, 220), ink=YEL, w=6)
        big_text(ss, 1600, 240, "BOLSA DA BOCA", 52 * m + 1)
        big_text(ss, 1600, 330, "FUNGO DA MÃE", 60 * m + 1, YEL)
    f = UW(ctx, lt, "filhas", 0.4, 0.8)
    for k in range(int(4 * f)):
        sauva(ss, 1350 + k * 110, 720, 30, lt + k, flip=-1, walk=0.6, leaf=False)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def odds(ctx, lt):
    img = rain_bg()
    ss = SS(W, H, s=2)
    m = UW(ctx, lt, "morrem", 0.3, 1.0)
    for k in range(12):
        x = 160 + k * 140; y = 600 + 30 * math.sin(k)
        dead = k > 0 and m * 12 > k
        queen(ss, x, y, 34, lt + k, wings=0.3, col=(100, 90, 90) if dead else QUEEN)
        if dead: ss.line([(x - 50, y - 50), (x + 50, y + 30)], RED, 8)
    p = UW(ctx, lt, "passarinho", 0.2, 0.6)
    if p > 0:
        bx = lerp(1900, 1200, p)
        ss.ellipse(bx, 260, 110, 70, fill=(90, 70, 60), ink=INK, w=4)
        ss.circle(bx - 110, 230, 50, fill=(90, 70, 60), ink=INK, w=4)
        ss.poly([(bx - 160, 230), (bx - 210, 245), (bx - 160, 255)], fill=YEL, ink=INK, w=3)
        ss.circle(bx - 120, 220, 10, fill=INK)
    t2 = UW(ctx, lt, "tradicional", 0.3, 0.6)
    if t2 > 0: big_text(ss, 600, 250, "IÇÁ TORRADA", 80 * A.back(t2) + 1, YEL)
    a = UW(ctx, lt, "ano", 0.3, 0.6)
    if a > 0:
        ss.circle(160, 600, 80, ink=(*YEL, int(255 * a)), w=10)
        big_text(ss, 600, 400, "POUQUÍSSIMAS SOBREVIVEM", 54 * a + 1)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def qlong(ctx, lt):
    img = room_bg()
    ss = SS(W, H, s=2)
    y = UW(ctx, lt, "15", 1.0, 1.4)
    queen(ss, 760, 500, 200, lt, wings=0, walk=0.1)
    ex, ey = A.xf([(-1.6, 0.1)], 760, 500, 200)[0]
    for k in range(6):
        ph = (lt * 0.8 + k / 6) % 1
        ss.ellipse(ex - ph * 220, ey + 30 + ph * 60, 14, 20, fill=(250, 246, 236), ink=INK, w=2)
    if y > 0: big_text(ss, 1500, 300, "10 A 15 ANOS", 100 * A.back(y) + 1, YEL)
    f = UW(ctx, lt, "filhas", 0.6, 1.2)
    for k in range(int(30 * f)):
        sauva(ss, 1150 + (k % 10) * 70, 600 + (k // 10) * 70, 16, lt + k, flip=-1, walk=1.0, leaf=False)
    if f > 0.5: big_text(ss, 1500, 470, "MILHÕES DE FILHAS", 56)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= final
def rank(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    items = ["ESTRADA DE CHEIRO", "MANDÍBULA DE ZINCO", "CARONA GUARDA-COSTAS", "HORTA QUE ESCOLHE O CARDÁPIO",
             "BACTÉRIA QUE FAZ REMÉDIO", "CIDADE DE 40 TONELADAS"]
    keys = ["estrada", "zinco", "carona", "horta", "bactérias", "cidade"]
    lo, hi = (0, 3) if v == 0 else (0, 6)
    for k in range(lo, hi):
        if v == 0 or k < 3:
            a = U(ctx, lt, ctx.wt(keys[k]) - 0.2, 0.4) if v == 0 else 1.0
        else:
            a = U(ctx, lt, ctx.wt(keys[k]) - 0.2, 0.4)
        if a <= 0: continue
        yy = 190 + k * 108
        ss.rrect(330, yy - 48, 1590, yy + 48, 24, fill=(40, 26, 20, 230), ink=WHITE, w=5)
        ss.text((400, yy), f"{k + 1}", 60, "anton", fill=YEL, anchor="mm")
        ss.text((480, yy), items[k], int(50 * A.back(a)) + 1, "anton", fill=WHITE, anchor="lm")
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.03 * lt / max(1, ctx.dur))


def payoff(ctx, lt):
    img = under(150)
    ss = SS(W, H, s=2)
    g = U(ctx, lt, ctx.wt("rainha") - 0.2, 2.0)
    if g < 0.05:
        ss.circle(960, 470, 60, fill=FUN, ink=INK, w=5)
        A.paste_c(img, A.glow(220, (255, 240, 200), 150), 960, 470)
        ss.circle(960, 470, 120 + 20 * math.sin(lt * 4), ink=YEL, w=8)
        big_text(ss, 1380, 330, "< 1 GRÃO DE ARROZ", 60, YEL)
    else:
        mound_section(ss, 960, 150, lt, rooms=int(1 + 34 * g), depth=640 * g + 10, seed=12)
    img.alpha_composite(ss.get())
    return fin(img, lt, z=1.02)


def end(ctx, lt):
    img = hook_frame(lt)
    ss = SS(W, H, s=2)
    ss.rrect(W / 2 - 560, 170, W / 2 + 560, 380, 40, fill=(60, 30, 20, 225), ink=YEL, w=6)
    big_text(ss, W / 2, 240, "QUAL DESSAS VOCÊ QUERIA TER?", 66)
    big_text(ss, W / 2, 330, "ESCREVE NOS COMENTÁRIOS", 50, YEL)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04, cy=480)


# ======================================================================= miniatura 16:9
def cover_bg(cv):
    img = under(300)
    ss = SS(W, H, s=2)
    mound_section(ss, 1250, 300, 0.3, rooms=26, depth=700, seed=12)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 520) * 0.62
    w, h = int(s * 3.2), int(s * 3.0)
    ss = SS(w, h, s=2)
    sauva(ss, s * 1.3, s * 2.1, s, 0.4, flip=1, walk=0.3, eye=1.6)
    return ss.get()
