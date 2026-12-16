"""Extra x02 — "E se você fosse a rainha dos cupins?" (Short CURTO cortado do longo de 09/12, trecho da rainha;
paleta: câmara real vinho-escuro com luz âmbar e rainha creme de listras caramelo; noite de chuva índigo com poste
âmbar; chão café molhado; flashback em sépia rosada).

Cenas: hook (a rainha gigante deitada na câmara, operários cuidando e ovos saindo em fila), who (flashback: a mesma
rainha quando era um cupim alado), flight (a revoada saindo da torre na chuva, rodando o poste), vision (Visão do
Bicho: olho composto do alado voando para a luz; asas na borda), pair (no chão: sapo pega um, ela larga as asas, o
casal cava), grow (a barriga estica e um dedo aparece do lado para comparar), eggs (contador até 20.000 + relógio de
4 s), loop (barras: operário 2 meses × rainha 20 anos → volta ao quadro inicial).
Reaproveita `queen`, `alate` de scenes/cupim_longo.py e `termite`, `mound` de scenes/cupim.py.
Fatos: Séité et al. 2022; Kaib/Freiburg (20 mil ovos/dia, ~20 anos; operário ~56 dias).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached
from scenes.cupim import termite, mound
from scenes.cupim_longo import queen, alate

WINE0 = (92, 26, 44); WINE1 = (36, 8, 20); AMB = (255, 186, 90); WALL = (130, 48, 58)
IND0 = (26, 30, 78); IND1 = (10, 12, 34); LAMP = (255, 196, 110)
MUD = (74, 46, 34); MUD_D = (46, 28, 22)
SEP0 = (250, 214, 196); SEP1 = (214, 160, 150)
EGG = (255, 250, 235); YEL = (255, 222, 40); FROG = (96, 150, 70); FROG_D = (60, 100, 46)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= câmara real
def chamber_bg():
    def mk():
        img = A.vgrad(W, H, [(0, WINE1), (0.5, WINE0), (1, WINE1)])
        ss = SS(W, H, s=1)
        ss.ellipse(540, 800, 640, 520, fill=(*WALL, 255))
        ss.ellipse(540, 810, 590, 470, fill=(*WINE1, 255))
        rng = np.random.default_rng(4)
        for k in range(160):
            a = rng.uniform(0, 6.28); r = rng.uniform(0.92, 1.0)
            ss.circle(540 + 620 * r * math.cos(a), 800 + 500 * r * math.sin(a), rng.uniform(4, 10),
                      fill=(*A.mixc(WALL, AMB, rng.uniform(0, 0.3)), 255))
        img.alpha_composite(ss.get())
        img.alpha_composite(A.glow(560, AMB, 60), (540 - 560, 700 - 560))
        return img
    return cached("rq_ch", mk).copy()


QX, QY, QS = 880, 760, 68


def chamber(t, grow=1.0, eggs=True, workers=True, with_queen=True):
    img = chamber_bg()
    ss = SS(W, H, s=2)
    if eggs:   # fila de ovos saindo e sendo levados
        for k in range(10):
            f = (t * 0.25 + k / 10) % 1
            x = lerp(QX - QS * 12.4, 80, f); y = 1040 + 30 * math.sin(k * 1.7)
            ss.ellipse(x, y, 14, 20, fill=EGG, ink=INK, w=2)
    if with_queen: queen(ss, QX, QY, QS, t=t, grow=grow)
    if workers:
        for k in range(5):
            x = 180 + k * 160 + 30 * math.sin(t * 0.8 + k)
            termite(ss, x, 1020 + (k % 2) * 40, 26, t=t + k, walk=0.8)
        termite(ss, QX + 130, QY - 120, 26, t=t, ang=0.4, flip=-1, walk=0.3)   # dando comida na boca
        termite(ss, QX - 400, QY - 160, 26, t=t + 2, ang=-0.2, walk=0.5)
    img.alpha_composite(ss.get())
    return img


def hook_cam(t):
    return A.cam(A.vignette(chamber(t), 0.3), zoom=1.06 + 0.015 * math.sin(t * 0.9), cy=960,
                 dx=8 * math.sin(t * 0.7))


def hook(ctx, lt):
    return hook_cam(lt)


# ======================================================================= antes: um cupim alado
def who(ctx, lt):
    ta = ctx.wt("asas")
    img = A.vgrad(W, H, [(0, SEP0), (1, SEP1)])
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - ta + 0.6) / 0.5))
    wings = u
    alate(ss, 640, 960, 170, t=lt * (0.3 + 0.7 * u), wings=max(0.35, wings))
    ss.text((540, 560), "ANTES", 110, "anton", fill=(120, 60, 60), stroke=0)
    img.alpha_composite(ss.get())
    img = A.vignette(img, 0.4)
    return A.cam(img, zoom=lerp(1.12, 1.0, ease(clamp01(lt / 1.6))), cy=980, dy=-8 * math.sin(lt * 2))


# ======================================================================= a revoada na chuva
def night_bg():
    def mk():
        img = A.vgrad(W, H, [(0, IND1), (0.7, IND0), (1, (40, 34, 50))])
        ss = SS(W, H, s=1)
        ss.rect(0, 1500, W, H, (*MUD_D, 255))
        ss.rect(860, 300, 880, 1500, (60, 60, 70, 255))      # poste
        ss.line([(870, 300), (760, 300)], (60, 60, 70, 255), 14)
        img.alpha_composite(ss.get())
        img.alpha_composite(A.glow(380, LAMP, 120), (760 - 380, 330 - 380))
        s2 = SS(W, H, s=1)
        s2.ellipse(760, 330, 60, 30, fill=(255, 240, 200, 255))
        img.alpha_composite(s2.get())
        return img
    return cached("rq_night", mk).copy()


def rain(ss, t, n=70, seed=1, a=150):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x0 = rng.uniform(-100, W); sp = rng.uniform(900, 1400); ph = rng.uniform(0, 1)
        y = ((t * sp / H + ph) % 1) * (H + 200) - 100
        x = x0 + y * 0.12
        ss.line([(x, y), (x + 8, y + 50)], (190, 200, 255, a), 3)


def flight(ctx, lt):
    tv = ctx.wt("voando")
    img = night_bg()
    ss = SS(W, H, s=2)
    mound(ss, 300, 1520, 760, 520, col=(120, 70, 50))
    rain(ss, lt)
    go = clamp01((lt - tv + 1.2) / 1.5)
    n = int(40 * go)
    for k in range(n):
        f = clamp01((lt - (tv - 1.2) - k * 0.03) / 1.6)
        a = lt * (1.4 + 0.15 * (k % 5)) + k
        r = 80 + 26 * (k % 7)
        lx, ly = 760 + math.cos(a) * r, 330 + math.sin(a) * r * 0.6
        sx, sy = 300 + 40 * math.sin(k), 780
        x = lerp(sx, lx, ease(f)) + 60 * math.sin(a) * (1 - f); y = lerp(sy, ly, ease(f))
        alate(ss, x, y, 20, t=lt + k, flip=1 if math.cos(a) > 0 else -1)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.1, ease(clamp01(lt / max(1, ctx.dur)))), cy=900, dx=10 * math.sin(lt))


# ======================================================================= Visão do Bicho: olhos compostos, rumo à luz
def vision(ctx, lt):
    tl = ctx.wt("luz")
    img = A.vgrad(W, H, [(0, IND1), (1, IND0)])
    u = ease(clamp01(lt / max(1.0, tl + 0.4)))
    R = lerp(220, 520, u)
    img.alpha_composite(A.glow(int(R * 1.6), LAMP, 200), (540 - int(R * 1.6), 820 - int(R * 1.6)))
    ss = SS(W, H, s=2)
    ss.ellipse(540, 820, R * 0.4, R * 0.22, fill=(255, 246, 214))
    rain(ss, lt, n=50, seed=4, a=110)
    for k in range(10):   # outros alados voando em volta
        a = lt * 1.6 + k * 0.63
        r = R * 0.6 + 40 * (k % 3)
        alate(ss, 540 + math.cos(a) * r, 820 + math.sin(a) * r * 0.6, 34, t=lt + k, flip=1 if math.sin(a) > 0 else -1)
    for fl in (-1, 1):   # as minhas asas na borda (POV)
        fla = 40 * math.sin(lt * 26)
        ss.poly([(540 + fl * 380, 1950), (540 + fl * 620, 1400 + fla), (540 + fl * 700, 1460 + fla), (540 + fl * 480, 1950)],
                fill=(230, 220, 200, 170), ink=(160, 140, 110), w=3)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.08, u), cy=900, rot=2 * math.sin(lt * 1.3))


# ======================================================================= no chão: o sapo, as asas e o casal
def frog(ss, x, y, s, tongue=0.0, tx=0, ty=0):
    ss.poly(A.ell_pts(x, y, s, s * 0.6, 0, 30), fill=FROG, ink=INK, w=5)
    for ex in (-0.45, 0.25):
        ss.circle(x + ex * s, y - s * 0.55, s * 0.24, fill=FROG, ink=INK, w=5)
        ss.circle(x + ex * s + 6, y - s * 0.55, s * 0.12, fill=INK)
    ss.line([(x + s * 0.55, y - s * 0.05), (x + s * 0.95, y + s * 0.05)], INK, 5)
    if tongue > 0:
        ex, ey = lerp(x + s * 0.9, tx, tongue), lerp(y, ty, tongue)
        ss.line([(x + s * 0.9, y), (ex, ey)], (236, 110, 130), 16)
        ss.circle(ex, ey, 14, fill=(236, 110, 130))


def pair(ctx, lt):
    ts = ctx.wt("sapo"); ta = ctx.wt("asas"); tr = ctx.wt("rei"); tc = ctx.wt("cavamos")
    img = A.vgrad(W, H, [(0, IND1), (0.4, IND0), (0.41, MUD), (1, MUD_D)])
    ss = SS(W, H, s=2)
    rain(ss, lt, n=30, seed=7, a=90)
    for k in range(9):   # poças
        ss.ellipse(80 + k * 130, 860 + 90 * (k % 3), 70, 14, fill=(90, 100, 150, 150))
    g = math.sin(clamp01((lt - ts + 0.6) / 0.6) * math.pi)
    frog(ss, 170, 950, 130, tongue=g, tx=380, ty=910)
    if lt < ts:
        alate(ss, 380, 910, 40, t=lt, wings=1.0)
    w = 1 - ease(clamp01((lt - ta + 0.3) / 0.5))
    alate(ss, 640, 940, 70, t=lt * (0.2 + w), wings=w)
    for k in range(4):   # asas largadas no chão
        if w < 0.7:
            ss.poly([(560 + k * 70, 1030), (660 + k * 70, 1000), (670 + k * 70, 1020)], fill=(230, 220, 200, 170))
    r = ease(clamp01((lt - tr + 0.4) / 0.5))
    if r > 0:
        alate(ss, lerp(1200, 900, r), 940, 62, t=lt, wings=0, flip=-1)
    d = ease(clamp01((lt - tc + 0.4) / 0.6))
    if d > 0:
        ss.ellipse(780, 1030, 220 * d, 60 * d, fill=(24, 12, 8), ink=INK, w=3)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.12, 1.2, lt / max(1, ctx.dur)), cy=920, dx=40 * ease(clamp01(lt / 3)))


# ======================================================================= a barriga estica até o tamanho de um dedo
def finger(ss, x, y, L, a=1.0):
    ss.rrect(x, y - 80, x + L, y + 80, 80, fill=(236, 186, 150, int(255 * a)), ink=INK, w=6)
    ss.rrect(x + L - 140, y - 60, x + L - 20, y + 50, 40, fill=(250, 214, 200, int(255 * a)), ink=INK, w=4)
    for k in range(2):
        xx = x + L * (0.35 + 0.25 * k)
        ss.line([(xx, y - 40), (xx, y + 40)], (190, 130, 110, int(255 * a)), 5)


def grow(ctx, lt):
    tb = ctx.wt("barriga"); td = ctx.wt("dedo")
    img = chamber_bg()
    ss = SS(W, H, s=2)
    g = ease(clamp01((lt - tb + 0.2) / max(0.8, td - tb)))
    queen(ss, QX, QY, QS, t=lt, grow=lerp(0.05, 1.0, g))
    termite(ss, 230, 1040, 26, t=lt, walk=0.6)
    f = ease(clamp01((lt - td + 0.4) / 0.5))
    if f > 0:
        finger(ss, QX - QS * 12.6, 1000, QS * 12.9, f)
        ss.text((540, 1460), "~10 cm", int(lerp(50, 92, f)), "anton", fill=YEL, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.1, 1.0, ease(clamp01(lt / 1.5))), cy=960, dx=6 * math.sin(lt))


# ======================================================================= 20 mil ovos: 1 a cada 4 s
def eggs(ctx, lt):
    tm = ctx.wt("mil"); ts = ctx.wt("segundos")
    img = chamber(lt * 2.5, workers=False)
    ss = SS(W, H, s=2)
    c = int(lerp(0, 20000, ease(clamp01((lt - 0.2) / max(0.6, tm + 0.3)))))
    ss.rrect(190, 470, 890, 630, 34, fill=(30, 10, 18, 230), ink=YEL, w=6)
    ss.text((540, 550), f"{c:,} OVOS/DIA".replace(",", "."), 84, "anton", fill=YEL)
    u = ease(clamp01((lt - ts + 0.8) / 0.4))
    if u > 0:
        cx, cy, R = 540, 1580, 150 * A.back(u)
        ss.circle(cx, cy, R, fill=(250, 250, 250), ink=INK, w=8)
        a = -math.pi / 2 + ((lt % 4.0) / 4.0) * 2 * math.pi
        ss.line([(cx, cy), (cx + R * 0.8 * math.cos(a), cy + R * 0.8 * math.sin(a))], (230, 60, 50), 10)
        ss.text((cx, cy + R + 60), "4 s", 70, "anton", fill=YEL, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.06, lt / max(1, ctx.dur)), cy=1000)


# ======================================================================= loop: 2 meses × 20 anos → início
def bars(t, dur):
    img = A.vgrad(W, H, [(0, WINE0), (1, WINE1)])
    ss = SS(W, H, s=2)
    tm = CTX["loop"].wt("meses") if "loop" in CTX else 0.8
    ta = CTX["loop"].wt("anos") if "loop" in CTX else 2.0
    u = ease(clamp01((t - tm + 0.6) / 0.5))
    termite(ss, 200, 720, 40, t=t)
    ss.rrect(330, 690, 330 + max(30, 660 * (2 / 240) * 8) * u + 20, 760, 16, fill=(210, 200, 210))
    ss.text((330, 620), "OPERÁRIO: 2 MESES", 56, "anton", fill=(255, 255, 255), anchor="lm", stroke=6)
    g = ease(clamp01((t - ta + 0.9) / 0.9))
    queen(ss, 270, 1500, 14, t=t, grow=1.0)
    ss.rrect(330, 1470, 330 + 680 * g + 20, 1540, 16, fill=YEL)
    ss.text((330, 1400), "RAINHA: ATÉ 20 ANOS", 56, "anton", fill=YEL, anchor="lm", stroke=6)
    img.alpha_composite(ss.get())
    return img


def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - (ctx.dur - 1.0)) / 0.9))
    hk = hook_cam(tr)
    if k >= 1:
        return hk
    a = A.cam(bars(lt, ctx.dur), zoom=lerp(1.0, 1.04, lt / max(1, ctx.dur)), cy=1000)
    if k <= 0:
        return a
    return Image.blend(a.convert("RGBA"), hk.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    return chamber(0.3, eggs=True, workers=True, with_queen=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 600)
    w, h = int(s * 1.7), int(s * 0.8)
    ss = SS(w, h, s=2)
    qs = s * 0.105
    queen(ss, w - qs * 2.4, h * 0.5, qs, t=0.4, grow=1.0)
    return ss.get()
