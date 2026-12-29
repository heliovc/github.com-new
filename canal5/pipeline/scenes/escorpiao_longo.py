"""Longo ORIGINAL 30/12/2026 — "E se você fosse um escorpião?" (16:9, 1920x1080, modo horizontal do motor).

Tema: o Short de maior % visualizada da semana anterior (28A escorpião no ralo, 65,2%).
Paleta: noite na cidade (céu azul-marinho → berinjela, ladrilho hidráulico mostarda × vinho do Dia 28A, poça de luz
âmbar de janela), galeria de concreto ardósia com água verde-oliva, raio-X azul-petróleo (veneno amarelo-limão,
nervos vermelho-coral), Visões do Bicho em grafite (estrelas creme, vento ciano, gosto magenta, tremor laranja,
toque rosa, lua branca), ultravioleta violeta com o escorpião ciano-verde.
Reaproveita o escorpião, a barata, o ralo e o pente de scenes/escorpiao.py (Dia 28A).

Sistemas (cada um com uma Visão do Bicho): 1 quem sou eu (olhos de noite) · 2 caçar sem ver (pelos que sentem o ar)
· 3 os pentes (mapa de gosto) · 4 o ferrão (o chão tremendo; o que fazer numa picada) · 5 fome e filhos sem pai
(o toque da mãe) · 6 o brilho (o corpo sente a lua; payoff: caçado pela própria luz).
Uma função por tipo de cena; o "v" no script.json escolhe a variação.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached
import scenes.escorpiao as E0
from scenes.escorpiao import scorpion, roach, drain, comb

YEL = (255, 210, 40); WHITE = (255, 255, 255)
NAVY = (18, 22, 58); BERI = (70, 34, 80); AMBER = (255, 190, 110)
SLATE = (78, 90, 104); SLATE_D = (46, 54, 66); SLATE_L = (112, 126, 140); OLIVE = (100, 120, 56)
XR0 = (10, 40, 52); XR1 = (20, 70, 86); VEN = (220, 255, 80); NERVE = (255, 110, 90)
GRAPH = (30, 30, 38); CYAN = (90, 230, 255); MAG = (255, 60, 190); ORANGE = (255, 150, 50); PINK = (255, 140, 190)
UV0 = (14, 4, 30); UVV = (150, 70, 255); GLOW = (90, 255, 220)
GREY_SC = ((90, 80, 100), (60, 52, 72), (70, 60, 84), (40, 34, 50))
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def V(ctx): return ctx.p.get("v", 0)
def U(ctx, lt, a=0.0, d=0.6): return ease(clamp01((lt - a) / d))
def UW(ctx, lt, word, pre=0.3, d=0.5): return U(ctx, lt, ctx.wt(word) - pre, d)
def P01(ctx, lt): return clamp01(lt / max(0.5, ctx.dur))


def big_text(ss, x, y, txt, size, col=WHITE, anchor="mm"):
    ss.text((x, y), txt, max(1, int(size)), "anton", fill=col, anchor=anchor, stroke=max(6, int(size) // 14))


def panel(ss, x0, y0, x1, y1, col=(24, 18, 40, 225), ink=YEL):
    ss.rrect(x0, y0, x1, y1, 34, fill=col, ink=ink, w=6)


def caption_safe(img):
    img.alpha_composite(cached("cs", lambda: A.vgrad(W, H, [(0, (0, 0, 0, 0)), (0.72, (0, 0, 0, 0)), (1, (0, 0, 0, 120))])))
    return img


def fin(img, lt, z=1.03, amp=10, cx=W / 2, cy=H / 2, vig=0.35):
    img = A.vignette(img, vig)
    return caption_safe(A.cam(img, zoom=z + 0.015 * math.sin(lt * 0.35), dx=amp * math.sin(lt * 0.27),
                              dy=amp * 0.5 * math.sin(lt * 0.31), cx=cx, cy=cy))


# ======================================================================= fundos
def tiles():
    return E0.tiles_bg("tiles_long").copy()


def gallery():
    def mk():
        im = A.vgrad(W, H, [(0, SLATE_D), (0.5, SLATE), (1, SLATE_D)])
        ss = SS(W, H, s=1)
        for j in range(8):
            for i in range(11):
                x0 = i * 200 - (100 if j % 2 else 0); y0 = j * 120
                ss.rect(x0 + 4, y0 + 4, x0 + 196, y0 + 116, fill=A.mixc(SLATE, SLATE_L, ((i * 7 + j * 3) % 5) / 10))
        ss.rect(-20, 880, W + 20, H + 20, fill=OLIVE)
        for k in range(30):
            x = (k * 137) % W
            ss.line([(x, 900 + (k % 5) * 30), (x + 80, 900 + (k % 5) * 30)], (150, 170, 90, 140), 4)
        im.alpha_composite(ss.get())
        im.alpha_composite(Image.new("RGBA", (W, H), (20, 10, 40, 70)))
        return im
    return cached("gallery", mk).copy()


def xbg():
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (1, XR1)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 64): ss.line([(k, 0), (k, H)], (60, 140, 160, 40), 2)
        for k in range(0, H, 64): ss.line([(0, k), (W, k)], (60, 140, 160, 40), 2)
        im.alpha_composite(ss.get())
        return im
    return cached("xbg", mk).copy()


def gbg():
    def mk():
        im = A.vgrad(W, H, [(0, (40, 40, 50)), (1, (20, 20, 26))])
        rng = np.random.default_rng(5)
        ss = SS(W, H, s=1)
        for k in range(700):
            c = int(rng.uniform(40, 80))
            ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 9), fill=(c, c, c + 6, 160))
        im.alpha_composite(ss.get())
        return im
    return cached("gbg", mk).copy()


def uvbg():
    return Image.new("RGBA", (W, H), (*UV0, 255))


def sky_city():
    def mk():
        im = A.vgrad(W, H, [(0, NAVY), (0.55, BERI), (0.75, (150, 70, 90)), (1, (40, 20, 40))])
        ss = SS(W, H, s=2)
        rng = np.random.default_rng(8)
        for k in range(160):
            ss.circle(rng.uniform(0, W), rng.uniform(0, 500), rng.uniform(1, 3), fill=(255, 250, 230, int(rng.uniform(80, 220))))
        ss.circle(1560, 180, 70, fill=(250, 244, 220))
        x = 0
        while x < W:
            w_ = rng.uniform(120, 260); h_ = rng.uniform(200, 460)
            ss.rect(x, 760 - h_, x + w_, 800, fill=(30, 24, 52))
            for yy in range(int(760 - h_ + 30), 740, 60):
                for xx in range(int(x + 20), int(x + w_ - 30), 50):
                    if rng.random() < 0.35: ss.rect(xx, yy, xx + 22, yy + 30, fill=(*AMBER, 220))
            x += w_ + rng.uniform(10, 40)
        ss.rect(0, 790, W, H, fill=(40, 34, 48))
        im.alpha_composite(ss.get())
        return im
    return cached("skyc", mk).copy()


def sc(ss, x, y, s, t, **k):
    k.setdefault("walk", 0.6); k.setdefault("eye", 1.25)
    scorpion(ss, x, y, s, t=t, **k)


# ======================================================================= abertura
def hook_frame(t):
    img = tiles()
    ss = SS(W, H, s=2)
    drain(ss, 960, 720, 230)
    u = 0.5 + 0.5 * math.sin(t * 0.7)
    sc(ss, 960 + 14 * math.sin(t * 1.1), 430 - 30 * u, 110, t, ang=4 * math.sin(t * 0.9), walk=1.0,
       curl=0.85 + 0.1 * math.sin(t * 1.3), claw=0.5 + 0.4 * math.sin(t * 3), side=1)
    img.alpha_composite(ss.get())
    return img


def hook(ctx, lt):
    if V(ctx) == 0:
        img = hook_frame(lt)
        ss = SS(W, H, s=2)
        c = UW(ctx, lt, "comer", 0.3, 0.5)
        if c > 0:
            panel(ss, 1340, 160, 1820, 420)
            big_text(ss, 1580, 250, "+ DE 1 ANO", 80 * A.back(c), YEL)
            big_text(ss, 1580, 350, "SEM COMER", 60 * c)
        f = UW(ctx, lt, "filhos", 0.3, 0.5)
        if f > 0:
            panel(ss, 100, 160, 580, 420)
            big_text(ss, 340, 250, "FILHOS", 80 * A.back(f), YEL)
            big_text(ss, 340, 350, "SEM PAI", 60 * f)
        img.alpha_composite(ss.get())
        return fin(img, lt, z=1.05, amp=6, cy=540)
    img = uvbg()
    ss = SS(W, H, s=2)
    sw = U(ctx, lt, 0.2, 1.6)
    bx = lerp(-400, 960, sw)
    ss.poly([(bx - 100, -40), (bx + 100, -40), (bx + 520, H + 40), (bx - 520, H + 40)], fill=(*UVV, 70))
    g = UW(ctx, lt, "brilha", 0.6, 0.8)
    if g > 0:
        img.alpha_composite(A.rgrad(600, [(0, (*GLOW, int(120 * g))), (1, (*GLOW, 0))], W, H, 960, 470))
    sc(ss, 960, 400, 110, lt, walk=0.3, claw=0.5, glow=g, col=GREY_SC)
    q = UW(ctx, lt, "porquê", 0.3, 0.5)
    if q > 0: big_text(ss, 1500, 420, "?", 260 * A.back(q), GLOW)
    img.alpha_composite(ss.get())
    return fin(img, lt, z=1.03 + 0.04 * g)


def title(ctx, lt):
    v = V(ctx)
    img = sky_city()
    ss = SS(W, H, s=2)
    x = (lt * 70) % 2300 - 200
    sc(ss, x, 900, 50, lt, ang=90, walk=1.0)
    u = A.back(clamp01(lt / 0.5))
    if v == 0:
        panel(ss, W / 2 - 640, 150, W / 2 + 640, 480, col=(30, 16, 40, 220))
        big_text(ss, W / 2, 240, "UMA NOITE NA PELE DE", 70 * u)
        big_text(ss, W / 2, 385, "UM ESCORPIÃO", 150 * u, YEL)
    else:
        icons = ["CAÇA", "PENTES", "FERRÃO", "FOME", "BRILHO"]
        for k, ic in enumerate(icons):
            a = clamp01((lt - 0.4 * k) / 0.4)
            if a <= 0: continue
            xx = 240 + k * 360
            ss.circle(xx, 380, 150 * A.back(a), fill=(30, 16, 40, 225), ink=YEL if k != 4 else GLOW, w=6)
            big_text(ss, xx, 380, ic, 54 * a + 1, YEL if k != 4 else GLOW)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def chapter(ctx, lt):
    img = tiles()
    img.alpha_composite(Image.new("RGBA", (W, H), (14, 8, 30, 170)))
    ss = SS(W, H, s=2)
    u = A.back(clamp01(lt / 0.45))
    ss.circle(W / 2, 330, 150 * u + 1, fill=YEL, ink=INK, w=8)
    ss.text((W / 2, 330), ctx.p.get("num", "1"), int(190 * u) + 1, "anton", fill=INK)
    big_text(ss, W / 2, 590, ctx.p.get("title", ""), 104 * clamp01((lt - 0.2) / 0.4) + 1)
    sc(ss, 200 + lt * 160, 780, 45, lt, ang=90, walk=1.0)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= 1 · quem sou eu
def tag(ss, x0, y0, x1, y1, txt, a, col=YEL):
    if a <= 0: return
    ss.line([(x0, y0), (x1, y1)], (255, 255, 255, int(230 * a)), 6)
    ss.circle(x0, y0, 12, fill=(255, 255, 255, int(255 * a)))
    big_text(ss, x1, y1 - 10, txt, 58 * a + 1, col, anchor="mm")


def body(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    sc(ss, 960, 470, 120, lt, walk=0.3, claw=0.4 + 0.2 * math.sin(lt * 2))
    a = UW(ctx, lt, "aracn", 0.3, 0.6)
    if a > 0:
        panel(ss, 80, 140, 620, 330)
        big_text(ss, 350, 210, "ARACNÍDEO", 70 * a, YEL)
        big_text(ss, 350, 285, "≠ INSETO", 48 * a)
    tag(ss, 1080, 560, 1500, 700, "8 PATAS", UW(ctx, lt, "patas", 0.2, 0.5))
    tag(ss, 900, 260, 520, 520, "PINÇAS", UW(ctx, lt, "pinças", 0.2, 0.5))
    tag(ss, 1080, 230, 1540, 260, "FERRÃO", UW(ctx, lt, "ferrão", 0.2, 0.5), (255, 120, 90))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def armor(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    s_ = UW(ctx, lt, "sair", 0.3, 1.6)
    # casca velha (cinza, translúcida) fica; o escorpião novo sai para a direita, mais pálido e maior
    sc(ss, 760, 470, 100, 0.0, walk=0.0, col=((190, 200, 210), (150, 160, 170), (170, 180, 190), (120, 130, 140)))
    if s_ > 0:
        sc(ss, lerp(760, 1240, s_), 470, lerp(100, 116, s_), lt, walk=0.8, col=((250, 240, 200), (220, 200, 150), (230, 210, 160), (190, 160, 110)))
    n = UW(ctx, lt, "5", 0.3, 0.5)
    if n > 0:
        for k in range(5):
            ss.circle(560 + k * 200, 860, 50 * A.back(clamp01(n * 5 - k)), fill=YEL, ink=INK, w=5)
            ss.text((560 + k * 200, 862), str(k + 1), 56, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def ancient(ctx, lt):
    img = A.vgrad(W, H, [(0, (40, 70, 90)), (1, (20, 30, 40))])
    ss = SS(W, H, s=2)
    # linha do tempo
    u = U(ctx, lt, 0.2, 2.0)
    ss.line([(140, 640), (1780, 640)], WHITE, 10)
    marks = [(140, "430 mi", "ESCORPIÕES", YEL, "430"), (560, "385 mi", "ÁRVORES", (120, 220, 120), "árvores"),
             (1060, "230 mi", "DINOSSAUROS", (255, 140, 90), "dinossauros"), (1780, "HOJE", "VOCÊ", WHITE, None)]
    for x, t1, t2, col, w in marks:
        a = UW(ctx, lt, w, 0.4, 0.5) if w else U(ctx, lt, ctx.dur - 1.5, 0.5)
        if a <= 0: continue
        ss.circle(x, 640, 26 * A.back(a), fill=col, ink=INK, w=5)
        big_text(ss, x, 560, t1, 54 * a, col)
        big_text(ss, x, 730, t2, 46 * a)
    sc(ss, 140 + 30 * math.sin(lt), 380, 60, lt, walk=0.5)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def brasil(ss, cx, cy, s, fill, ink=INK):
    pts = [(-0.2, -0.95), (0.25, -0.8), (0.55, -0.55), (0.95, -0.35), (0.85, 0.0), (0.55, 0.3), (0.35, 0.65), (0.05, 0.95),
           (-0.1, 0.7), (-0.25, 0.45), (-0.55, 0.25), (-0.9, 0.1), (-0.95, -0.25), (-0.6, -0.55)]
    ss.poly(A.spline([(cx + px * s, cy + py * s) for px, py in pts], n=6), fill=fill, ink=ink, w=6)


def species(ctx, lt):
    img = A.vgrad(W, H, [(0, NAVY), (1, BERI)])
    ss = SS(W, H, s=2)
    brasil(ss, 520, 470, 330, (70, 140, 90))
    rng = np.random.default_rng(16)
    n = int(160 * U(ctx, lt, 0.2, 2.2))
    for k in range(n):
        ss.circle(520 + rng.uniform(-260, 260), 470 + rng.uniform(-260, 260), 7, fill=(250, 230, 180, 200))
    big_text(ss, 520, 860, f"{n} ESPÉCIES", 60, YEL)
    p = UW(ctx, lt, "perigosa", 0.3, 0.6)
    if p > 0:
        sc(ss, 1380, 470, 110 * (0.6 + 0.4 * A.back(p)), lt, walk=0.3, claw=0.6)
    sr = UW(ctx, lt, "serrinha", 0.3, 0.6)
    if sr > 0:
        ss.circle(1640, 260, 110 * sr, ink=YEL, w=8)
        for k in range(6):
            ss.line([(1580 + k * 22, 280), (1592 + k * 22, 240)], YEL, 8)
        big_text(ss, 1640, 420, "SERRILHADO", 46 * sr, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def city(ctx, lt):
    img = sky_city()
    ss = SS(W, H, s=2)
    # corte: chão e canos embaixo
    ss.rect(0, 640, W, H, fill=(52, 40, 46))
    for y in (720, 860):
        ss.rect(0, y, W, y + 70, fill=SLATE_D)
        ss.rect(0, y + 10, W, y + 60, fill=(26, 26, 34))
    hide = ["ralo", "entulho", "muro", "esgoto"]
    for k, w in enumerate(hide):
        a = UW(ctx, lt, w, 0.2, 0.4)
        if a <= 0: continue
        x = 300 + k * 440
        ss.circle(x, 600, 60 * A.back(a), fill=(30, 16, 40, 230), ink=YEL, w=5)
        big_text(ss, x, 600, w.upper(), 40 * a + 1, YEL)
    b = UW(ctx, lt, "barata", 0.3, 0.8)
    rng = np.random.default_rng(3)
    for k in range(int(26 * b)):
        x = (rng.uniform(0, W) + lt * 140 * (1 if k % 2 else -1)) % W
        roach(ss, x, 755 if k % 2 else 895, 18, t=lt + k, ang=90 if k % 2 else -90)
    sc(ss, 960, 760 + 0 * lt, 40, lt, ang=90, walk=1.0)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def night(ctx, lt):
    u = UW(ctx, lt, "põe", 0.5, 1.6)
    day = cached("day", lambda: A.vgrad(W, H, [(0, (120, 190, 240)), (1, (250, 230, 180))]))
    img = Image.blend(day, sky_city(), u)
    ss = SS(W, H, s=2)
    ss.rect(0, 640, W, H, fill=(52, 40, 46))
    ss.rect(780, 640, 1140, 900, fill=(26, 20, 30))  # fresta
    sx = lerp(960, 1300, UW(ctx, lt, "saio", 0.3, 1.0))
    sc(ss, sx, 760, 48, lt, ang=90, walk=1.0 * u)
    if u < 1:
        ss.circle(1600, lerp(200, 760, u), 90, fill=(255, 220, 90))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def eyes(ctx, lt):
    img = cached("eyes_bg", lambda: sky_city().filter(ImageFilter.GaussianBlur(28)))
    arr = np.asarray(img.convert("RGB"), np.float32)
    g = arr.mean(axis=2, keepdims=True)
    s_ = UW(ctx, lt, "estrelas", 0.3, 1.0)
    arr = g * (0.35 + 0.35 * s_) * np.array([0.9, 0.95, 1.1])
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    ss = SS(W, H, s=2)
    # bolhas de luz (estrelas viram manchas creme)
    rng = np.random.default_rng(2)
    for k in range(40):
        ss.circle(rng.uniform(0, W), rng.uniform(0, 560), rng.uniform(10, 26), fill=(255, 245, 220, int(120 * s_)))
    c = UW(ctx, lt, "claridade", 0.3, 0.8)
    if c > 0:
        big_text(ss, 520, 380, "SOMBRA", 90 * c, (160, 160, 180))
        big_text(ss, 1400, 380, "CLARIDADE", 90 * c, (255, 245, 210))
    # borda da carapaça e olhos (POV)
    ss.poly([(-20, H + 20), (-20, 940), (600, 900), (960, 880), (1320, 900), (1940, 940), (1940, H + 20)], fill=(60, 50, 30), ink=INK, w=8)
    img2 = out
    img2.alpha_composite(ss.get())
    a = UW(ctx, lt, "bordas", 0.3, 0.6)
    if a > 0:
        s2 = SS(W, H, s=2)
        for x in (900, 1020):
            s2.circle(x, 930, 30 * a, fill=(20, 16, 10), ink=YEL, w=5)
        for x in (300, 360, 1560, 1620):
            s2.circle(x, 950, 16 * a, fill=(20, 16, 10), ink=YEL, w=4)
        img2.alpha_composite(s2.get())
    return fin(img2, lt, vig=0.55)


# ======================================================================= 2 · caçar sem ver
def ambush(ctx, lt):
    img = gallery()
    ss = SS(W, H, s=2)
    ss.ellipse(960, 520, 300, 300, fill=(12, 10, 18), ink=SLATE_L, w=12)
    sc(ss, 960, 470, 90, lt, walk=0.0, claw=0.85 + 0.05 * math.sin(lt * 2))
    p = UW(ctx, lt, "passar", 0.6, 1.4)
    if p > 0: roach(ss, lerp(1900, 1350, p), 760, 40, t=lt, ang=-90)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.5)


def clock(ss, x, y, r, t):
    ss.circle(x, y, r, fill=(250, 244, 230), ink=INK, w=6)
    for k in range(12):
        a = k * math.pi / 6
        ss.line([(x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a)), (x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a))], INK, 5)
    ss.line([(x, y), (x + r * 0.5 * math.cos(t * 0.6 - 1.5), y + r * 0.5 * math.sin(t * 0.6 - 1.5))], INK, 10)
    ss.line([(x, y), (x + r * 0.8 * math.cos(t * 6 - 1.5), y + r * 0.8 * math.sin(t * 6 - 1.5))], (220, 60, 60), 6)


def wait(ctx, lt):
    img = gallery()
    ss = SS(W, H, s=2)
    sc(ss, 760, 470, 90, lt, walk=0.0, claw=0.8)
    o = UW(ctx, lt, "ouro", 0.3, 0.6)
    if o > 0:
        ss.rrect(1180, 230, 1560, 400, 20, fill=(30, 30, 40), ink=WHITE, w=6)
        ss.rrect(1560, 285, 1590, 345, 6, fill=WHITE)
        ss.rrect(1200, 250, 1200 + 340 * 0.25, 380, 12, fill=(255, 200, 40))
        big_text(ss, 1380, 470, "ECONOMIA", 56 * o, YEL)
    e = UW(ctx, lt, "espero", 0.3, 0.6)
    if e > 0: clock(ss, 1380, 700, 120 * e, lt * 4)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.5)


def hairs(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    # pinça gigante com pelos
    ss.poly(A.spline([(300, 820), (420, 380), (760, 250), (1240, 300), (1500, 420), (1240, 520), (900, 520), (640, 640), (520, 860)], n=8),
            fill=(236, 200, 96), ink=INK, w=8)
    wind = UW(ctx, lt, "sopro", 0.3, 0.6)
    rng = np.random.default_rng(1)
    for k in range(18):
        bx = 520 + k * 50; by = 330 + 60 * math.sin(k * 0.6) + (k > 12) * 30
        sway = (0.15 + 0.6 * wind) * math.sin(lt * 9 + k)
        ss.line([(bx, by), (bx + 160 * math.sin(sway), by - 170 * math.cos(sway))], INK, 5)
        ss.circle(bx, by, 9, fill=(250, 240, 210), ink=INK, w=3)
    if wind > 0:
        for k in range(6):
            x = (lt * 500 + k * 340) % (W + 400) - 200
            ss.line([(x - 200, 160 + k * 30), (x, 150 + k * 30)], (*CYAN, 160), 6)
    a = UW(ctx, lt, "andando", 0.4, 1.0)
    if a > 0: roach(ss, lerp(1900, 1650, a), 760, 40, t=lt, ang=-90)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def airvis(ctx, lt):
    img = gbg()
    ss = SS(W, H, s=2)
    # ondas de vento vindas da direita (barata invisível)
    for j in range(6):
        age = (lt * 0.8 + j / 6) % 1
        r = 100 + age * 1200
        ss.ellipse(1800, 420, r, r * 0.8, ink=(*CYAN, int(200 * (1 - age))), w=10)
    d = UW(ctx, lt, "direção", 0.3, 0.6)
    if d > 0:
        A.arrow(ss, 760, 520, lerp(760, 1280, d), lerp(520, 440, d), YEL, w=36)
        big_text(ss, 1060, 330, "ALI!", 90 * A.back(d), YEL)
    # pinças na borda de baixo com pelos acesos
    for sg in (-1, 1):
        x0 = 960 + sg * 520
        ss.poly([(x0 - 260, H + 20), (x0 - 160, 900), (x0 + 120, 860), (x0 + 260, 920), (x0 + 200, H + 20)], fill=(70, 66, 54), ink=INK, w=8)
        for k in range(7):
            bx = x0 - 140 + k * 50
            sw = 0.5 * math.sin(lt * 8 + k)
            ss.line([(bx, 890), (bx + 70 * math.sin(sw) + 30, 790)], (*CYAN, 230), 5)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.55)


def grab(ctx, lt):
    img = gallery()
    ss = SS(W, H, s=2)
    e = UW(ctx, lt, "estalo", 0.2, 0.25)
    rx = lerp(1500, 1110, U(ctx, lt, 0, max(0.5, ctx.wt("estalo") - 0.2)))
    roach(ss, rx, 500, 45, t=lt * (1 - e), ang=-90)
    sc(ss, 760, 490, 100, lt, ang=90, walk=0.0, claw=lerp(0.95, 0.05, e))
    if e > 0.5:
        for k in range(10):
            a = k * math.pi / 5
            ss.line([(1060 + 90 * math.cos(a), 500 + 90 * math.sin(a)), (1060 + 150 * math.cos(a), 500 + 150 * math.sin(a))], YEL, 8)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.5, amp=4 + 16 * e * (1 - P01(ctx, lt)))


def thin(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    a = UW(ctx, lt, "finas", 0.3, 0.6)
    b = UW(ctx, lt, "fraco", 0.6, 0.6)
    sc(ss, 560, 500, 100, lt, walk=0.2, claw=0.5)
    big_text(ss, 560, 860, "PINÇA FINA", 60 * a, YEL)
    if b > 0:
        # escorpião de pinça grossa (desenho simples)
        ss.ellipse(1360, 520, 70, 110, fill=(70, 50, 40), ink=INK, w=6)
        for sg in (-1, 1):
            ss.ellipse(1360 + sg * 150, 330, 80, 55, fill=(90, 66, 50), ink=INK, w=6)
            ss.line([(1360 + sg * 40, 440), (1360 + sg * 120, 370)], INK, 18)
        ss.line([(1360, 620), (1360, 760), (1400, 820)], INK, 22)
        big_text(ss, 1360, 860, "PINÇA GROSSA", 60 * b, (200, 200, 210))
        big_text(ss, 560, 230, "VENENO FORTE", 54 * b, (255, 120, 90))
        big_text(ss, 1360, 230, "VENENO FRACO", 54 * b, (180, 200, 220))
    t = UW(ctx, lt, "time", 0.3, 0.5)
    if t > 0: ss.circle(560, 500, 300, ink=YEL, w=12)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def eat(ctx, lt):
    img = gallery()
    ss = SS(W, H, s=2)
    sc(ss, 820, 520, 90, lt, ang=90, walk=0.0, claw=0.2)
    l = UW(ctx, lt, "suco", 0.2, 1.4)
    roach(ss, 1110, 520, 40, t=0, ang=-90, lit=0.3 * l)
    for k in range(int(10 * l)):
        ss.circle(1060 + 40 * math.sin(k * 1.7 + lt), 520 + 30 * math.cos(k * 2.1 + lt), 12, fill=(255, 190, 80, 200))
    o = UW(ctx, lt, "grilos", 0.3, 0.6)
    if o > 0:
        for k, w in enumerate(["GRILO", "ARANHA", "CUPIM", "ESCORPIÃO"]):
            big_text(ss, 1560, 200 + k * 110, w, 56 * clamp01(o * 4 - k), YEL if k == 3 else WHITE)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.5)


# ======================================================================= 3 · os pentes
def belly(ss, cx, cy, s, t, lit=0.0):
    """o escorpião visto por baixo: barriga creme com os 2 pentes"""
    ss.ellipse(cx, cy, s * 1.1, s * 1.9, fill=(236, 214, 150), ink=INK, w=6)
    for k in range(4):
        for sg in (-1, 1):
            ss.line([(cx + sg * s * 0.6, cy - s * 0.9 + k * s * 0.4), (cx + sg * s * 1.8, cy - s * 1.2 + k * s * 0.55), (cx + sg * s * 2.3, cy - s * 0.6 + k * s * 0.6)], INK, s * 0.12)
    for sg in (-1, 1):
        comb(ss, cx + sg * s * 0.15, cy + s * 0.4, s * 0.22, sg, lit, t)
    for k in range(5):
        ss.ellipse(cx, cy + s * 2.0 + k * s * 0.55, s * 0.32, s * 0.3, fill=(200, 150, 70), ink=INK, w=5)


def combs(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    p = UW(ctx, lt, "pentes", 0.3, 0.6)
    belly(ss, 700, 330, 110, lt, lit=p * 0.6)
    if p > 0:
        ss.circle(700, 380, 190, ink=YEL, w=10)
    v = UW(ctx, lt, "vassourinhas", 0.4, 0.6)
    if v > 0:
        ss.rect(1200, 640, 1820, 660, fill=(150, 130, 120))
        x = 1260 + (lt * 160) % 400
        for k in range(10):
            ss.line([(x + k * 14, 600), (x + k * 14 - 20, 640)], MAG, 6)
        big_text(ss, 1510, 520, "ARRASTA NO CHÃO", 54 * v, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def taste(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    # um dente do pente, ampliado, com os pontinhos
    ss.poly(A.spline([(780, 900), (760, 400), (860, 180), (1060, 180), (1160, 400), (1140, 900)], n=8, closed=True), fill=(220, 190, 120), ink=INK, w=8)
    g = UW(ctx, lt, "gosto", 0.3, 0.8)
    rng = np.random.default_rng(11)
    for k in range(70):
        x, y = rng.uniform(820, 1100), rng.uniform(220, 860)
        l = g * (0.5 + 0.5 * math.sin(lt * 6 + k))
        ss.circle(x, y, 10, fill=A.mixc((180, 150, 90), MAG, l), ink=INK, w=2)
    t = UW(ctx, lt, "língua", 0.3, 0.6)
    if t > 0:
        big_text(ss, 1500, 400, "UMA LÍNGUA", 70 * t, YEL)
        big_text(ss, 1500, 500, "NA BARRIGA", 70 * t, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def pair(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    l = UW(ctx, lt, "lisinho", 0.3, 0.6)
    ss.rect(0, 720, 960, 800, fill=(150, 120, 100)); ss.rect(960, 720, W, 800, fill=(200, 200, 205))
    rng = np.random.default_rng(3)
    for k in range(40):
        ss.circle(rng.uniform(0, 940), rng.uniform(700, 730), rng.uniform(8, 20), fill=(120, 96, 80), ink=INK, w=2)
    big_text(ss, 480, 880, "ÁSPERO", 60, (200, 170, 150))
    big_text(ss, 1440, 880, "LISINHO", 60 * max(0.4, l), YEL)
    sc(ss, lerp(600, 1300, l), 560, 70, lt, ang=90, walk=1.0 - 0.8 * l)
    if l > 0: ss.circle(1440, 700, 60 * l, ink=YEL, w=8)
    p = UW(ctx, lt, "parte", 0.3, 0.5)
    if p > 0:
        big_text(ss, 960, 260, "EU PULO ESSA PARTE", 76 * A.back(p), (255, 140, 190))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def combvis(ctx, lt):
    img = gbg()
    ss = SS(W, H, s=2)
    m = UW(ctx, lt, "mapa", 0.3, 1.0)
    trails = [("barata", MAG, [(1900, 300), (1500, 420), (1200, 360), (900, 520), (600, 480)]),
              ("caminho", (255, 220, 120), [(960, 1100), (940, 800), (980, 600), (1000, 420)]),
              ("escorpião", (120, 255, 200), [(0, 200), (300, 260), (500, 180), (800, 240)])]
    for w, col, pts in trails:
        a = UW(ctx, lt, w, 0.3, 1.0) if w != "barata" else max(m, UW(ctx, lt, w, 0.3, 1.0))
        if a <= 0: continue
        sp = A.spline(pts, n=10, closed=False)
        n = max(2, int(len(sp) * a))
        for k in range(0, n - 1, 2):
            ss.line([sp[k], sp[k + 1]], (*col, 220), 22)
    ps = UW(ctx, lt, "passou", 0.3, 0.6)
    if ps > 0: big_text(ss, 600, 640, "PASSOU POR AQUI", 64 * ps, MAG)
    for sg in (-1, 1):
        comb(ss, 960 + sg * 120, 1010, 50, sg, 0.8, lt)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.55)


def tease(ctx, lt):
    if V(ctx) == 0:
        img = Image.new("RGBA", (W, H), (8, 6, 16, 255))
        ss = SS(W, H, s=2)
        g = 0.25 + 0.2 * math.sin(lt * 3)
        sc(ss, 960, 470, 110, lt, walk=0.2, glow=g, col=GREY_SC)
        big_text(ss, 1560, 420, "?", 260 * A.back(clamp01(lt / 0.5)), GLOW)
        img.alpha_composite(ss.get())
        return fin(img, lt, vig=0.6)
    img = hook_frame(lt)
    d = UW(ctx, lt, "luz", 0.2, 0.4)
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(240 * d))))
    return fin(img, lt)


# ======================================================================= 4 · o ferrão
def telson(ss, cx, cy, s, ven=0.0, t=0.0):
    """o ferrão em raio-X: bolsa (com 2 glândulas) + agulha curva para a direita"""
    ss.ellipse(cx, cy, s, s * 0.7, fill=(200, 230, 240, 50), ink=(200, 230, 240), w=6)
    for sg in (-1, 1):
        ss.ellipse(cx - s * 0.1, cy + sg * s * 0.28, s * 0.6, s * 0.22, fill=(*VEN, int(60 + 160 * ven)), ink=(200, 230, 240), w=4)
    nd = A.spline([(cx + s * 0.8, cy - s * 0.2), (cx + s * 1.6, cy - s * 0.3), (cx + s * 2.1, cy + s * 0.2)], n=10, closed=False)
    ss.line(nd, (200, 230, 240), s * 0.22)
    ss.line(nd, XR0, s * 0.12)
    return nd


def sting(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    v = UW(ctx, lt, "tubinhos", 0.3, 1.2)
    nd = telson(ss, 700, 460, 260, ven=0.4 + 0.6 * v, t=lt)
    if v > 0:
        for k in range(10):
            ph = (lt * 0.9 + k / 10) % 1
            if ph > v: continue
            q = nd[min(len(nd) - 1, int(ph * (len(nd) - 1)))]
            ss.circle(q[0], q[1], 16, fill=VEN, ink=INK, w=3)
    tag(ss, 640, 360, 420, 180, "VENENO", UW(ctx, lt, "veneno", 0.2, 0.5), VEN)
    tag(ss, 1200, 420, 1500, 220, "AGULHA", UW(ctx, lt, "agulha", 0.2, 0.5))
    e = UW(ctx, lt, "economizo", 0.6, 0.8)
    if e > 0:
        ss.rrect(1340, 560, 1440, 880, 20, ink=WHITE, w=6)
        lvl = lerp(0.1, 1.0, clamp01((lt - ctx.wt("dias")) / 3)) if lt > ctx.wt("dias") else 0.1
        ss.rrect(1352, 868 - 300 * lvl, 1428, 868, 14, fill=VEN)
        big_text(ss, 1640, 720, "DIAS", 70 * e, VEN)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def venom(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    # nervo: linha com pulsos
    p = UW(ctx, lt, "parar", 0.8, 0.6)
    rate = 0.8 + 6 * p
    ss.line([(120, 420), (1800, 420)], (200, 230, 240), 18)
    for k in range(int(3 + 9 * p)):
        x = (lt * 300 * rate / 3 + k * 1700 / (3 + 9 * p)) % 1700 + 120
        ss.circle(x, 420, 26, fill=NERVE, ink=INK, w=3)
    big_text(ss, 960, 260, "NERVO", 60, (200, 230, 240))
    for k, w in enumerate(["paralisa", "dor", "suor", "vômito"]):
        a = UW(ctx, lt, w, 0.2, 0.4)
        if a <= 0: continue
        x = 330 + k * 420
        ss.rrect(x - 180, 620, x + 180, 760, 26, fill=(30, 16, 40, 230), ink=NERVE if k else YEL, w=5)
        big_text(ss, x, 690, ("BARATA: " if k == 0 else "") + w.upper(), 46 * a, YEL if k == 0 else WHITE)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def danger(ctx, lt):
    img = A.vgrad(W, H, [(0, NAVY), (1, BERI)])
    ss = SS(W, H, s=2)
    g = UW(ctx, lt, "grave", 0.3, 0.6)
    if g > 0:
        for k, (w, x) in enumerate([("CRIANÇAS", 480), ("IDOSOS", 1440)]):
            ss.circle(x, 380, 140 * A.back(g), fill=(220, 60, 60, 230), ink=WHITE, w=8)
            big_text(ss, x, 380, "!", 140 * g)
            big_text(ss, x, 590, w, 60 * g, YEL)
    n = UW(ctx, lt, "200", 0.3, 1.4)
    if n > 0:
        panel(ss, 560, 170, 1360, 640)
        big_text(ss, 960, 330, f"{int(200 * n)} MIL", 150, YEL)
        big_text(ss, 960, 470, "ACIDENTES POR ANO", 60)
        c = UW(ctx, lt, "cresce", 0.3, 0.6)
        if c > 0:
            pts = [(700 + k * 110, 600 - k * 14 - 6 * math.sin(k)) for k in range(6)]
            ss.line(pts, (255, 120, 90), 10)
            A.arrow(ss, pts[-1][0], pts[-1][1], pts[-1][0] + 80 * c, pts[-1][1] - 40 * c, (255, 120, 90), w=20)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def what(ctx, lt):
    img = sky_city()
    ss = SS(W, H, s=2)
    h = UW(ctx, lt, "hospital", 0.3, 0.6)
    if h > 0:
        ss.rect(660, 260, 1260, 790, fill=(236, 236, 244))
        ss.rect(660, 260, 1260, 330, fill=(220, 60, 60))
        ss.rect(920, 380, 1000, 560, fill=(220, 60, 60)); ss.rect(870, 430, 1050, 510, fill=(220, 60, 60))
        for k in range(4): ss.rect(700 + k * 140, 620, 780 + k * 140, 700, fill=(*AMBER, 255))
    s_ = UW(ctx, lt, "soro", 0.3, 0.6)
    if s_ > 0:
        ss.rrect(1400, 380, 1520, 720, 30, fill=(240, 250, 255), ink=INK, w=6)
        ss.rect(1410, 520, 1510, 710, fill=(150, 220, 255))
        big_text(ss, 1460, 800, "SORO", 60 * s_, YEL)
    x = UW(ctx, lt, "cortar", 0.3, 0.5)
    if x > 0:
        for k, w in enumerate(["CORTAR", "AMARRAR", "CHUPAR"]):
            y = 330 + k * 160
            ss.rrect(80, y - 60, 560, y + 60, 24, fill=(30, 16, 40, 235), ink=(220, 60, 60), w=5)
            big_text(ss, 320, y, w, 54 * clamp01(x * 3 - k))
            ss.line([(110, y + 40), (530, y - 40)], (220, 60, 60), 12)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def drug(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    # cérebro (contorno) com um tumor que acende quando a molécula gruda
    ss.poly(A.spline([(560, 620), (520, 420), (640, 250), (900, 190), (1180, 220), (1380, 330), (1420, 520), (1300, 660), (1000, 700), (760, 690)], n=8),
            fill=(240, 190, 200, 70), ink=(240, 190, 200), w=8)
    for k in range(5):
        ss.line(A.spline([(640 + k * 150, 260 + 20 * k), (700 + k * 150, 420), (650 + k * 150, 600)], n=6, closed=False), (240, 190, 200, 120), 5)
    t = UW(ctx, lt, "tumor", 0.6, 1.0)
    for k in range(10):
        ph = (lt * 0.6 + k / 10) % 1
        if ph > t: continue
        x, y = lerp(140, 1100, ph), lerp(860, 470, ph) + 30 * math.sin(k)
        ss.circle(x, y, 14, fill=(*GLOW, 230), ink=INK, w=3)
    c = UW(ctx, lt, "cérebro", 0.4, 0.8)
    ss.circle(1100, 470, 70, fill=A.mixc((200, 120, 140), GLOW, c), ink=INK, w=5)
    if c > 0:
        img.alpha_composite(A.rgrad(260, [(0, (*GLOW, int(140 * c))), (1, (*GLOW, 0))], W, H, 1100, 470))
        big_text(ss, 1600, 300, "TUMOR", 70 * c, GLOW)
        big_text(ss, 1600, 390, "ACESO", 70 * c, GLOW)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def feet(ctx, lt):
    img = gbg()
    ss = SS(W, H, s=2)
    # passos (pegadas) chegando e anéis de tremor laranja
    for k in range(6):
        t0 = k * 0.9
        if lt < t0: continue
        x, y = 1800 - k * 160, 260 + (k % 2) * 120
        ss.ellipse(x, y, 60, 100, fill=(80, 80, 96))
        for j in range(3):
            age = lt - t0 - j * 0.3
            if 0 < age < 2.0:
                ss.ellipse(x, y, 80 + age * 500, 60 + age * 380, ink=(*ORANGE, int(200 * (1 - age / 2))), w=8)
    a = UW(ctx, lt, "apertado", 0.3, 0.6)
    if a > 0:
        big_text(ss, 640, 330, "SÓ PICO", 80 * a, YEL)
        big_text(ss, 640, 440, "SE APERTADO", 80 * a, YEL)
    for k, w in enumerate(["sapato", "toalha", "lençol"]):
        b = UW(ctx, lt, w, 0.2, 0.4)
        if b > 0: big_text(ss, 360 + k * 420, 640, w.upper(), 56 * b)
    # patas na borda de baixo, fendas acesas
    tr = 0.5 + 0.5 * math.sin(lt * 10)
    for k in range(4):
        for sg in (-1, 1):
            x0 = 960 + sg * (200 + k * 200)
            pts = [(x0, H + 20), (x0 + sg * 60, 930), (x0 + sg * 140, 880)]
            ss.line(pts, INK, 40); ss.line(pts, (200, 170, 100), 26)
            ss.line([(x0 + sg * 30, 980), (x0 + sg * 50, 950)], (*ORANGE, int(255 * tr)), 8)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.55)


def tips(ctx, lt):
    img = tiles()
    ss = SS(W, H, s=2)
    items = [("sacuda", "SACUDA O SAPATO"), ("ralo", "TAMPE O RALO"), ("lixo", "SEM LIXO NEM ENTULHO")]
    for k, (w, txt) in enumerate(items):
        a = UW(ctx, lt, w, 0.3, 0.5)
        if a <= 0: continue
        x = 340 + k * 620
        ss.circle(x, 400, 190 * A.back(a), fill=(30, 16, 40, 235), ink=YEL, w=8)
        if k == 0:
            ang = 20 * math.sin(lt * 12)
            ss.oval(x, 400, 120, 60, ang, fill=(140, 60, 50), ink=INK, w=6)
        elif k == 1:
            drain(ss, x, 400, 100); ss.circle(x, 400, 110, fill=(200, 210, 220, 230), ink=INK, w=6)
        else:
            ss.rrect(x - 70, 330, x + 70, 480, 16, fill=(90, 120, 100), ink=INK, w=6); ss.rect(x - 85, 320, x + 85, 345, fill=(70, 90, 80))
        big_text(ss, x, 680, txt, 46 * a, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 5 · fome e filhos sem pai
def calendar(ss, x, y, s, n, col=(230, 70, 70)):
    ss.rrect(x - s, y - s * 1.1, x + s, y + s, 24, fill=(250, 244, 230), ink=INK, w=8)
    ss.rrect(x - s, y - s * 1.1, x + s, y - s * 0.55, 24, fill=col, ink=INK, w=8)
    ss.text((x, y - s * 0.82), "DIAS", int(s * 0.3), "mont-Black", fill=WHITE)
    ss.text((x, y + s * 0.25), str(n), int(s * 0.8), "anton", fill=INK)


def hunger(ctx, lt):
    img = gallery()
    ss = SS(W, H, s=2)
    sc(ss, 620, 480, 90, lt, walk=0.0, claw=0.3)
    n = UW(ctx, lt, "400", 0.4, 2.0)
    calendar(ss, 1360, 430, 230, int(400 * n))
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.5)


def slow(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    # bateria quase não gasta + gota d'água
    ss.rrect(300, 300, 800, 560, 30, ink=WHITE, w=8); ss.rrect(800, 380, 840, 480, 8, fill=WHITE)
    ss.rrect(320, 320, 320 + 460 * (0.92 - 0.02 * P01(ctx, lt)), 540, 20, fill=(120, 230, 120))
    big_text(ss, 550, 660, "GASTO MÍNIMO", 56, (120, 230, 120))
    a = UW(ctx, lt, "água", 0.3, 0.6)
    if a > 0:
        dx, dy, r = 1360, 470, 170 * A.back(a)
        ss.poly([(dx, dy - r * 1.6), (dx + r * 0.9, dy), (dx, dy + r), (dx - r * 0.9, dy)], fill=(80, 236, 150), ink=INK, w=8)
        ss.circle(dx, dy + r * 0.05, r * 0.95, fill=(80, 236, 150))
        big_text(ss, 1360, 800, "ÁGUA É VIDA", 56 * a, (80, 236, 150))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def nursery():
    return cached("nurs", lambda: A.vgrad(W, H, [(0, (226, 214, 244)), (1, (250, 236, 214))])).copy()


def clone(ctx, lt):
    img = nursery()
    ss = SS(W, H, s=2)
    m = UW(ctx, lt, "macho", 0.2, 0.5)
    if m > 0:
        x, y = 1440, 420
        ss.circle(x, y, 110, ink=(60, 80, 160), w=18)
        ss.line([(x + 78, y - 78), (x + 170, y - 170)], (60, 80, 160), 18)
        ss.line([(x + 110, y - 170), (x + 170, y - 170), (x + 170, y - 110)], (60, 80, 160), 18)
        ss.line([(x - 180, y + 180), (x + 220, y - 220)], (220, 60, 60), 24 * m)
    sc(ss, 620, 500, 100, lt, walk=0.2)
    p = UW(ctx, lt, "partenog", 0.3, 1.0)
    if p > 0:
        for k in range(5):
            ss.circle(560 + k * 30, 560, 16 * clamp01(p * 3 - k * 0.3), fill=(255, 250, 240), ink=INK, w=3)
        big_text(ss, 960, 860 - 40, "PARTENOGÊNESE", 66 * p, (120, 60, 160))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def litter(ctx, lt):
    img = nursery()
    ss = SS(W, H, s=2)
    n = UW(ctx, lt, "20", 0.3, 1.4)
    k20 = int(20 * n)
    for k in range(k20):
        x, y = 260 + (k % 10) * 150, 300 + (k // 10) * 170
        sc(ss, x, y, 22, lt + k, walk=0.6)
    big_text(ss, 960, 680, f"{k20} FILHOTES", 70, (120, 60, 160))
    c = UW(ctx, lt, "cópias", 0.3, 0.6)
    if c > 0: big_text(ss, 960, 790, "TODAS FÊMEAS · TODAS CÓPIAS", 52 * c, (200, 80, 140))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def starve(ctx, lt):
    img = gallery()
    ss = SS(W, H, s=2)
    n = UW(ctx, lt, "209", 0.5, 1.6)
    calendar(ss, 600, 430, 230, int(209 * n), col=(150, 80, 200))
    b = UW(ctx, lt, "comer", 0.0, 0.8)
    sc(ss, 1360, 480, 90, lt, walk=0.1, babies=b)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.5)


def babies(ctx, lt):
    v = UW(ctx, lt, "toque", 1.2, 0.8)
    if v < 1:
        img = nursery()
        ss = SS(W, H, s=2)
        b = UW(ctx, lt, "sobem", 0.3, 1.6)
        sc(ss, 960, 470, 130, lt, walk=0.15, babies=b)
        if b < 1:
            for k in range(8):
                ss.ellipse(700 + k * 70, 860 - 40 * b, 22, 30, fill=(252, 250, 244, int(255 * (1 - b))), ink=(*INK, int(200 * (1 - b))), w=3)
        p = UW(ctx, lt, "pele", 0.3, 0.6)
        if p > 0: big_text(ss, 1560, 300, "ATÉ A 1ª MUDA", 54 * p, (120, 60, 160))
        img.alpha_composite(ss.get())
        img = fin(img, lt)
        if v <= 0: return img
    # Visão do Bicho do filhote: escuro, só o toque (pontos rosa onde as patas da mãe se mexem)
    img2 = gbg()
    s2 = SS(W, H, s=2)
    for k in range(9):
        x = 400 + (k % 3) * 560; y = 230 + (k // 3) * 260
        r = 40 + 30 * (0.5 + 0.5 * math.sin(lt * 4 + k))
        s2.circle(x, y, r, fill=(*PINK, 140))
        s2.circle(x, y, r * 0.5, fill=(*PINK, 220))
    img2.alpha_composite(s2.get())
    img2 = fin(img2, lt, vig=0.6)
    return img2 if v >= 1 else Image.blend(img, img2, v)


def familia(ctx, lt):
    img = tiles()
    ss = SS(W, H, s=2)
    drain(ss, 960, 470, 200)
    g = U(ctx, lt, 0.3, max(1, ctx.dur - 0.8))
    rng = np.random.default_rng(9)
    n = int(1 + 60 * g * g)
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(240, 700)
        sc(ss, 960 + r * math.cos(a) * 1.3, 470 + r * math.sin(a) * 0.6, 20, lt + k, ang=math.degrees(a) + 90, walk=0.8)
    sc(ss, 960, 470, 50, lt, walk=0.3)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def why(ctx, lt):
    img = sky_city()
    ss = SS(W, H, s=2)
    a = UW(ctx, lt, "sozinho", 0.3, 0.6)
    if a > 0:
        for k in range(3):
            sc(ss, 300 + k * 160, 860, 30 + 10 * k, lt, ang=90, walk=0.8)
        big_text(ss, 460, 720, "~1 ANO = ADULTO", 50 * a, YEL)
    p = UW(ctx, lt, "corujas", 0.6, 0.6)
    if p > 0:
        for k, w in enumerate(["GALINHA", "SAPO", "LAGARTO", "CORUJA"]):
            big_text(ss, 1050 + (k % 2) * 400, 260 + (k // 2) * 110, w, 54 * p, (200, 200, 210))
        s_ = UW(ctx, lt, "serviço", 0.3, 0.5)
        if s_ > 0:
            ss.line([(860, 380), (1640, 160)], (220, 60, 60), 14)
            big_text(ss, 1250, 470, "NA CIDADE: QUASE NINGUÉM", 50 * s_, (255, 120, 90))
    v = UW(ctx, lt, "vizinho", 0.6, 0.8)
    if v > 0:
        ss.poly([(1180, 900), (1480, 900), (1480, 640), (1330, 560), (1180, 640)], fill=(60, 50, 80), ink=INK, w=6)
        sc(ss, lerp(900, 1330, v), 900, 30, lt, ang=90, walk=1.0)
    img.alpha_composite(ss.get())
    return fin(img, lt)


# ======================================================================= 6 · o brilho
def uvon(ctx, lt):
    img = uvbg()
    ss = SS(W, H, s=2)
    u = UW(ctx, lt, "ultravioleta", 0.6, 1.2)
    bx = lerp(-400, 960, u)
    ss.poly([(bx - 100, -40), (bx + 100, -40), (bx + 520, H + 40), (bx - 520, H + 40)], fill=(*UVV, 70))
    g = UW(ctx, lt, "verde", 0.4, 0.8)
    if g > 0: img.alpha_composite(A.rgrad(600, [(0, (*GLOW, int(110 * g))), (1, (*GLOW, 0))], W, H, 960, 470))
    sc(ss, 960, 430, 120, lt, walk=0.3, claw=0.5, glow=g, col=GREY_SC)
    c = UW(ctx, lt, "casca", 0.3, 0.6)
    if c > 0: tag(ss, 1060, 400, 1500, 220, "NA CASCA", c, GLOW)
    w = UW(ctx, lt, "mundo", 0.3, 0.8)
    for k in range(int(8 * w)):
        x = 180 + k * 220
        sc(ss, x if k < 4 else x + 120, 820, 22, lt + k, walk=0.6, glow=1.0, col=GREY_SC)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def molt(ctx, lt):
    img = uvbg()
    ss = SS(W, H, s=2)
    e = UW(ctx, lt, "endurece", 0.4, 2.0)
    img.alpha_composite(A.rgrad(500, [(0, (*GLOW, int(100 * e))), (1, (*GLOW, 0))], W, H, 1300, 470))
    sc(ss, 600, 470, 90, 0.0, walk=0.0, glow=0.9, col=GREY_SC)   # a casca velha brilha
    sc(ss, 1300, 470, 100, lt, walk=0.4, glow=e, col=((200, 200, 210), (150, 150, 160), (170, 170, 180), (120, 120, 130)))
    big_text(ss, 600, 820, "CASCA VELHA", 50, GLOW)
    big_text(ss, 1300, 820, "CASCA NOVA", 50, (int(lerp(180, 90, e)), int(lerp(180, 255, e)), int(lerp(190, 220, e))))
    img.alpha_composite(ss.get())
    return fin(img, lt)


def eyebody(ctx, lt):
    img = uvbg()
    ss = SS(W, H, s=2)
    o = UW(ctx, lt, "olho", 0.3, 0.6)
    sc(ss, 960, 470, 110, lt, walk=0.2, glow=0.8, col=GREY_SC)
    if o > 0:
        ss.ellipse(960, 470, 560 * A.back(o), 330 * A.back(o), ink=YEL, w=10)
        ss.circle(960, 470, 40 * o, ink=YEL, w=8)
    t = UW(ctx, lt, "transforma", 0.3, 1.0)
    if t > 0:
        for k in range(6):
            ph = (lt * 0.7 + k / 6) % 1
            x = lerp(80, 660, ph)
            ss.line([(x, 200 + k * 20), (x + 60, 220 + k * 20)], (*UVV, 230), 10)
            x2 = lerp(1260, 1840, ph)
            ss.line([(x2, 700 + k * 20), (x2 + 60, 720 + k * 20)], (*GLOW, 230), 10)
        big_text(ss, 360, 140, "UV", 70 * t, UVV)
        big_text(ss, 1560, 900, "VERDE-AZULADO", 54 * t, GLOW)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def uvvis(ctx, lt):
    img = gbg()
    l = UW(ctx, lt, "lua", 0.3, 0.8)
    img.alpha_composite(A.rgrad(700, [(0, (255, 255, 255, int(120 * l))), (1, (255, 255, 255, 0))], W, H, 1500, 160))
    ss = SS(W, H, s=2)
    ss.circle(1500, 160, 90 * l, fill=(250, 250, 240, int(255 * l)))
    # pedacinhos do corpo (borda) acendendo onde a luz bate
    for k in range(12):
        x = 80 + k * 160
        on = l * (0.5 + 0.5 * math.sin(lt * 5 + k))
        ss.poly([(x, H + 20), (x + 20, 900), (x + 120, 890), (x + 150, H + 20)], fill=A.mixc((60, 54, 40), GLOW, on), ink=INK, w=6)
    s_ = UW(ctx, lt, "sombra", 0.3, 0.8)
    if s_ > 0:
        ss.poly([(0, 0), (900 * s_, 0), (600 * s_, H), (0, H)], fill=(0, 0, 0, 200))
        A.arrow(ss, 1100, 560, lerp(1100, 500, s_), 560, YEL, w=36)
        big_text(ss, 300, 420, "SOMBRA", 80 * s_, YEL)
    img.alpha_composite(ss.get())
    return fin(img, lt, vig=0.55)


def hunters(ctx, lt):
    img = tiles()
    img.alpha_composite(Image.new("RGBA", (W, H), (10, 4, 30, 180)))
    ss = SS(W, H, s=2)
    sw = U(ctx, lt, 0.5, max(1.5, ctx.wt("longe") - 0.3))
    cx, cy = lerp(300, 1250, ease(sw)), lerp(260, 520, ease(sw))
    ss.poly([(1700, -60), (1900, -60), (cx + 240, cy + 200), (cx - 240, cy - 120)], fill=(*UVV, 60))
    ss.circle(cx, cy, 240, fill=(*UVV, 55))
    found = ease(clamp01((sw - 0.8) / 0.2))
    rng = np.random.default_rng(21)
    for k in range(6):
        x, y = rng.uniform(200, 1700), rng.uniform(200, 850)
        g = clamp01(1 - math.hypot(x - cx, y - cy) / 300)
        sc(ss, x, y, 26, lt + k, walk=0.2, glow=g, col=GREY_SC)
    sc(ss, 1250, 520, 60, lt, walk=0.2, glow=found, col=GREY_SC)
    c = UW(ctx, lt, "cemitério", 0.5, 0.8)
    if c > 0:
        for k, w in enumerate(["GALERIA", "TERRENO BALDIO", "CEMITÉRIO"]):
            big_text(ss, 360 + k * 600, 200, w, 50 * c, GLOW)
    img.alpha_composite(ss.get())
    return fin(img, lt)


def rank(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    items = ["OLHOS DE NOITE", "PELOS QUE SENTEM O VENTO", "PENTES QUE PROVAM O CHÃO", "UM FERRÃO DE VERDADE",
             "400 DIAS SEM COMER", "FILHOS SEM PAI"]
    keys = ["noite", "vento", "chão", "ferrão", "400", "pai"]
    for k in range(6):
        a = U(ctx, lt, ctx.wt(keys[k]) - 0.2, 0.4)
        if a <= 0: continue
        yy = 240 + k * 100
        ss.rrect(330, yy - 42, 1590, yy + 42, 24, fill=(20, 30, 40, 230), ink=WHITE, w=5)
        ss.text((400, yy), f"{k + 1}", 60, "anton", fill=YEL, anchor="mm")
        ss.text((480, yy), items[k], int(50 * A.back(a)) + 1, "anton", fill=WHITE, anchor="lm")
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.03 * lt / max(1, ctx.dur))


def payoff(ctx, lt):
    v = UW(ctx, lt, "agora", 0.3, 1.2)
    img = uvbg() if v > 0 else A.vgrad(W, H, [(0, (40, 70, 90)), (1, (20, 30, 40))])
    ss = SS(W, H, s=2)
    if v <= 0:
        big_text(ss, 960, 260, "430 MILHÕES DE ANOS", 90 * U(ctx, lt, 0.1, 0.6), YEL)
        r = UW(ctx, lt, "ralo", 0.3, 0.6)
        if r > 0: drain(ss, 960, 620, 150)
        sc(ss, 960, 560 if r > 0 else 600, 70, lt, walk=0.5)
    else:
        ss.poly([(1700, -60), (1900, -60), (1200, 700), (720, 300)], fill=(*UVV, int(70 * v)))
        img.alpha_composite(A.rgrad(500, [(0, (*GLOW, int(110 * v))), (1, (*GLOW, 0))], W, H, 960, 470))
        sc(ss, 960, 470, 110, lt, walk=0.2, glow=v, col=GREY_SC)
    img.alpha_composite(ss.get())
    return fin(img, lt, z=1.02)


def end(ctx, lt):
    img = hook_frame(lt)
    ss = SS(W, H, s=2)
    ss.rrect(W / 2 - 600, 600, W / 2 + 600, 820, 40, fill=(30, 16, 40, 230), ink=YEL, w=6)
    big_text(ss, W / 2, 670, "QUAL DESSAS VOCÊ QUERIA TER?", 66)
    big_text(ss, W / 2, 760, "ESCREVE NOS COMENTÁRIOS", 50, YEL)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04, cy=540)


# ======================================================================= miniatura 16:9 (bicho grande + ralo gigante)
def cover_bg(cv):
    img = tiles()
    ss = SS(W, H, s=2)
    drain(ss, 1450, 560, 420)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 470) * 0.2
    ss = SS(int(s * 4.6), int(s * 6.4), s=2)
    scorpion(ss, s * 2.3, s * 3.0, s, t=0.0, walk=0.0, claw=0.4, eye=1.5, curl=1.0, side=1)
    return ss.get()
