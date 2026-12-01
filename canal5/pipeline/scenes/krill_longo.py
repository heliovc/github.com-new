"""Longo ORIGINAL 02/12/2026 — "E se você fosse um krill?" (16:9, 1920x1080, modo horizontal do motor).

Paleta: Oceano Austral — azul-gelo na superfície, azul-cobalto no meio, azul-noite no fundo; krill coral translúcido;
gelo marinho branco-azulado com algas verde-oliva; baleia-azul ardósia; raio-X azul-noite (verde = água, amarelo =
energia, vermelho = calor não aparece). Reaproveita o krill e a baleia de scenes/krill.py (Dia 3A).

Sistemas (cada um com uma Visão do Bicho): 1 o enxame (olho composto azul) · 2 comer (antenas: rastro químico das
algas) · 3 a viagem de todo dia (luz própria dos vizinhos) · 4 a baleia e a fuga (pelos que sentem a onda) · 5 o cocô e
o clima (neve escura caindo) · 6 encolher sem comida (payoff).
Uma função por tipo de cena; o "v" no script.json escolhe a variação (enquadramento/momento).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, mixc, INK
from scenes.common import cached
from scenes.krill import krill, mini, whale_side, KR, KR_L, KR_D, PHOTO, WH, WH_D, WH_L

YEL = (255, 222, 40); GREEN = (80, 230, 150); ALGA = (120, 190, 80); ALGA_D = (70, 130, 50)
ICE = (226, 240, 250); ICE_D = (170, 200, 225)
CYAN = (110, 230, 255); POOP = (90, 60, 40); IRON = (200, 90, 50)
NIGHT = (6, 12, 36)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def V(ctx):
    return ctx.p.get("v", 0)


# ======================================================================= fundos
def sea(dark=0.0):
    def mk():
        im = A.vgrad(W, H, [(0, (150, 215, 240)), (0.2, (50, 140, 210)), (0.6, (20, 70, 160)), (1, (8, 28, 90))])
        A.paste_c(im, A.glow(900, (220, 245, 255), 120), W * 0.5, -200)
        return im
    im = cached("kl_sea", mk).copy()
    if dark > 0: im.alpha_composite(Image.new("RGBA", (W, H), (*NIGHT, int(235 * clamp01(dark)))))
    return im


def xbg():
    def mk():
        im = A.vgrad(W, H, [(0, (12, 26, 66)), (1, (4, 10, 32))])
        ss = SS(W, H, s=1)
        for x in range(0, W, 64): ss.line([(x, 0), (x, H)], (40, 80, 150, 70), 1)
        for y in range(0, H, 64): ss.line([(0, y), (W, y)], (40, 80, 150, 70), 1)
        im.alpha_composite(ss.get()); return im
    return cached("kl_x", mk).copy()


def rays(img, t, a=55):
    ss = SS(W, H, s=1)
    for k in range(9):
        x = 100 + k * 220 + 50 * math.sin(t * 0.4 + k)
        w = 70 + 30 * math.sin(t * 0.6 + k * 2)
        ss.poly([(x - w, -10), (x + w, -10), (x + w * 2 + 240, H), (x - w + 240, H)],
                fill=(225, 250, 255, int(a * (0.5 + 0.5 * math.sin(t * 0.8 + k * 1.3)) ** 2)))
    img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(20)))


def specks(img, t, n=80, seed=4, a=100, speed=22):
    rng = np.random.default_rng(seed); ss = SS(W, H, s=1)
    for _ in range(n):
        x = rng.uniform(0, W); y0 = rng.uniform(0, H); r = rng.uniform(1.5, 4)
        y = (y0 - t * speed * r) % H
        ss.circle(x + 8 * math.sin(t + y0), y, r, fill=(230, 250, 255, int(a * rng.uniform(0.4, 1))))
    img.alpha_composite(ss.get())


def kswarm(img, t, n, seed, box, size=(20, 46), drift=(40, 10), alpha=1.0, dark=0.0):
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    base = mini(s=60)
    for k in range(n):
        bx, by = rng.uniform(x0, x1), rng.uniform(y0, y1)
        sz = int(rng.uniform(*size)); ph = rng.uniform(0, 6.28)
        x = bx + drift[0] * math.sin(t * 0.6 + ph) + t * 8 * (1 if k % 2 else 0.6)
        y = by + drift[1] * math.sin(t * 1.2 + ph * 1.7)
        x = x0 + (x - x0) % max(1, (x1 - x0))
        sp = base.resize((int(sz * 1.7), int(sz * 0.75)), Image.BILINEAR)
        if k % 3 == 0: sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
        A.paste_c(img, sp, x, y, alpha * (0.55 + 0.45 * rng.random()) * (1 - 0.6 * dark))


def big_krill(t, x=W * 0.5, y=H * 0.5, s=520, rot=0.0, flip=1, eye=1.0):
    ss = SS(W, H, s=2)
    krill(ss, x, y, s, t=t, rot=rot, flip=flip, eye=eye)
    return ss.get()


def drift_cam(img, lt, z=1.03, amp=10):
    return A.cam(img, zoom=z + 0.015 * math.sin(lt * 0.35), dx=amp * math.sin(lt * 0.27), dy=amp * 0.5 * math.sin(lt * 0.31))


def caption_safe(img):
    """faixa escura discreta embaixo, para a legenda ler bem"""
    img.alpha_composite(cached("kl_cs", lambda: A.vgrad(W, H, [(0, (0, 0, 0, 0)), (0.72, (0, 0, 0, 0)), (1, (0, 0, 0, 120))])))
    return img


def big_text(ss, x, y, txt, size, col=(255, 255, 255), anchor="mm"):
    ss.text((x, y), txt, size, "anton", fill=col, anchor=anchor, stroke=max(6, size // 14))


# ======================================================================= abertura
def hook_frame(t, u=0.5):
    img = sea(0.15)
    rays(img, t, 45)
    ss = SS(W, H, s=2)
    whale_side(ss, W - (1180 - 160 * u), 520, 560, mouth_u=0.25 + 0.6 * u, pouch=0.3 * u)
    img.alpha_composite(ss.get().transpose(Image.FLIP_LEFT_RIGHT))
    kswarm(img, t, 60, 2, (0, 200, W, 900), size=(12, 26))
    specks(img, t)
    sp = big_krill(t, 420, 620, 460, rot=-4, eye=1.3)
    img.alpha_composite(sp)
    return caption_safe(A.vignette(img, 0.4))


def hook(ctx, lt):
    u = clamp01(lt / ctx.dur)
    return A.cam(hook_frame(lt, u), zoom=1.04 + 0.05 * u, dx=-30 * u)


def title(ctx, lt):
    v = V(ctx)
    img = sea(0.35 if v == 0 else 0.55)
    rays(img, lt + 3, 40)
    kswarm(img, lt, 140, 7 + v, (-50, 120, W + 50, 980), size=(16, 40))
    ss = SS(W, H, s=2)
    u = A.back(clamp01(lt / 0.5))
    if v == 0:
        ss.rrect(W / 2 - 600, 250, W / 2 + 600, 560, 40, fill=(10, 20, 50, 190), ink=YEL, w=6)
        big_text(ss, W / 2, 340, "UM DIA NA PELE DE", int(70 * u + 1))
        big_text(ss, W / 2, 460, "UM KRILL", int(150 * u + 1), YEL)
    else:
        icons = ["COMER", "BRILHAR", "FUGIR", "CLIMA", "???"]
        for k, ic in enumerate(icons):
            a = clamp01((lt - 0.4 * k) / 0.4)
            if a <= 0: continue
            x = 260 + k * 350
            ss.circle(x, 450, 130 * A.back(a), fill=(10, 20, 50, 200), ink=YEL if ic != "???" else (255, 120, 110), w=6)
            big_text(ss, x, 450, ic, int(46 * a) + 1, YEL if ic != "???" else (255, 140, 130))
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt))


def chapter(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    u = A.back(clamp01(lt / 0.45))
    num = ctx.p.get("num", "1"); ttl = ctx.p.get("title", "")
    ss.circle(W / 2, 400, 150 * u + 1, fill=YEL, ink=INK, w=8)
    ss.text((W / 2, 400), num, int(190 * u) + 1, "anton", fill=INK)
    big_text(ss, W / 2, 660, ttl, int(110 * clamp01((lt - 0.2) / 0.4)) + 1)
    img.alpha_composite(ss.get())
    kswarm(img, lt, 14, 31, (0, 820, W, 1000), size=(18, 30), alpha=0.8)
    return A.cam(img, zoom=1.0 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= 1 · corpo, frio, ovo, olho, enxame, massa
def body(ctx, lt):
    v = V(ctx)
    img = sea(0.2)
    rays(img, lt, 35)
    specks(img, lt)
    x, y, s = (W * 0.46, H * 0.46, 1150) if v == 0 else (W * 0.40, H * 0.5, 1500)
    img.alpha_composite(big_krill(lt, x, y, s, rot=-3))
    ss = SS(W, H, s=2)
    if v == 0:  # régua de 6 cm e peso
        y0 = y - s * 0.30
        x0, x1 = x - s * 0.53, x + s * 0.47
        u = ease(clamp01((lt - ctx.wt("6") + 0.2) / 0.6))
        ss.line([(x0, y0), (lerp(x0, x1, u), y0)], (255, 255, 255), 6)
        for xx in (x0, lerp(x0, x1, u)): ss.line([(xx, y0 - 22), (xx, y0 + 22)], (255, 255, 255), 6)
        if u > 0.9: big_text(ss, (x0 + x1) / 2, y0 - 55, "6 cm", 60)
        g = clamp01((lt - ctx.wt("gramas") + 0.3) / 0.4)
        if g > 0:
            ss.rrect(1480, 200, 1820, 380, 26, fill=(255, 255, 255, int(230 * g)), ink=INK, w=5)
            ss.text((1650, 290), "2 g", 90, "anton", fill=INK)
    else:  # comida verde por dentro
        tv = ctx.wt("verde")
        g = clamp01((lt - tv + 0.3) / 0.5)
        if g > 0:
            ss.circle(x + s * 0.18, y + s * 0.025, s * 0.11 * (1 + 0.1 * math.sin(lt * 4)), ink=(*GREEN, int(255 * g)), w=8)
            A.arrow(ss, x + s * 0.18 + 260, y - 260, x + s * 0.18 + 70, y - 60, YEL, w=24)
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt, 1.02, 8))


def cold(ctx, lt):
    img = A.vgrad(W, H, [(0, (200, 230, 245)), (0.25, (90, 160, 210)), (1, (20, 50, 110))])
    ss = SS(W, H, s=2)
    # gelo flutuando na superfície
    for k in range(6):
        x = (k * 380 + lt * 20) % (W + 400) - 200
        ss.poly([(x, 150), (x + 260, 140), (x + 300, 200), (x + 20, 215)], fill=ICE, ink=ICE_D, w=4)
    # termômetro
    ss.rrect(1600, 250, 1680, 800, 40, fill=(255, 255, 255, 220), ink=INK, w=5)
    ss.circle(1640, 830, 70, fill=(80, 160, 255), ink=INK, w=5)
    ss.rect(1622, 690, 1658, 830, (80, 160, 255))
    big_text(ss, 1740, 690, "0 °C", 80, anchor="lm")
    # mapa simples da Antártida (contorno)
    pts = [(560 + 260 * math.cos(a) * (1 + 0.12 * math.sin(3 * a)), 520 + 200 * math.sin(a) * (1 + 0.1 * math.cos(5 * a)))
           for a in np.linspace(0, 2 * math.pi, 60)]
    ss.poly(pts, fill=ICE, ink=ICE_D, w=5)
    ss.text((560, 520), "ANTÁRTIDA", 50, "anton", fill=(60, 90, 130))
    rr = 340 + 20 * math.sin(lt * 2)
    ss.ellipse(560, 520, rr * 1.25, rr, ink=(255, 140, 120, 200), w=6)
    img.alpha_composite(ss.get())
    kswarm(img, lt, 26, 11, (900, 500, 1500, 900), size=(16, 30))
    specks(img, lt, 60)
    return caption_safe(drift_cam(img, lt))


def egg(ctx, lt):
    v = V(ctx)
    img = A.vgrad(W, H, [(0, (60, 150, 215)), (0.4, (18, 60, 150)), (1, (4, 10, 34))])
    ss = SS(W, H, s=2)
    # régua de profundidade
    for k in range(6):
        y = 120 + k * 150
        ss.line([(1700, y), (1740, y)], (255, 255, 255, 200), 4)
        ss.text((1680, y), f"{k * 200} m", 30, "mont-Bold", fill=(255, 255, 255, 200), anchor="rm")
    ss.line([(1720, 120), (1720, 870)], (255, 255, 255, 200), 4)
    if v == 0:  # ovinhos soltos perto da superfície
        rng = np.random.default_rng(3)
        for k in range(40):
            x = rng.uniform(300, 1500); y = 160 + rng.uniform(0, 120) + 20 * lt * rng.uniform(0.5, 1)
            ss.circle(x, y, 9, fill=(255, 200, 170), ink=(255, 255, 255), w=2)
        ss.circle(960, 420, 120, fill=(255, 200, 170, 230), ink=(255, 255, 255), w=6)
        ss.circle(990, 400, 40, fill=(255, 230, 210))
        big_text(ss, 960, 620, "≈ 0,6 mm", 64)
    elif v == 1:  # o ovo afundando
        u = clamp01(lt / ctx.dur)
        y = lerp(160, 820, u)
        ss.circle(960, y, 34, fill=(255, 200, 170), ink=(255, 255, 255), w=4)
        for k in range(6):
            ss.circle(960, y - 60 - k * 40, 6 - k * 0.8, fill=(255, 255, 255, 140 - 20 * k))
        ss.poly([(1750, lerp(120, 870, u * 0.67 + 0.33 * u)), (1790, lerp(120, 870, u) - 20), (1790, lerp(120, 870, u) + 20)], fill=YEL)
    else:  # larvas subindo
        rng = np.random.default_rng(9)
        for k in range(30):
            ph = rng.uniform(0, 1); x = rng.uniform(300, 1500)
            y = 870 - ((lt * 0.08 + ph) % 1) * 750
            ss.ellipse(x, y, 10, 14, fill=(255, 180, 150), ink=(255, 255, 255), w=2)
            ss.line([(x - 10, y), (x - 22, y + 8 * math.sin(lt * 8 + k))], (255, 220, 200), 3)
            ss.line([(x + 10, y), (x + 22, y + 8 * math.sin(lt * 8 + k))], (255, 220, 200), 3)
        A.arrow(ss, 200, 820, 200, 220, YEL, w=36)
    img.alpha_composite(ss.get())
    specks(img, lt, 50)
    return caption_safe(drift_cam(img, lt))


def eyeview(ctx, lt):
    """Visão do Bicho: olho composto, puxado pro azul, olhando para cima; sombras passam"""
    v = V(ctx)
    img = A.vgrad(W, H, [(0, (200, 240, 255)), (0.45, (60, 150, 230)), (1, (10, 40, 120))])
    A.paste_c(img, A.glow(700, (255, 255, 255), 200), W / 2, 0)
    rays(img, lt, 60)
    kswarm(img, lt, 40, 21, (0, 450, W, 1000), size=(30, 60))
    ss = SS(W, H, s=2)
    if v == 2:  # silhuetas passando lá em cima
        for k, (kind, ph) in enumerate((("peng", 0.0), ("seal", 0.33), ("whale", 0.66))):
            x = ((lt * 0.12 + ph) % 1) * (W + 900) - 450
            if kind == "whale": ss.oval(x, 160, 420, 80, 0, fill=(20, 40, 80, 200))
            elif kind == "seal": ss.oval(x, 230, 160, 40, 0.1, fill=(20, 40, 80, 200))
            else:
                ss.oval(x, 200, 60, 26, 0, fill=(20, 40, 80, 210))
                ss.poly([(x - 20, 190), (x - 70, 160), (x - 40, 205)], fill=(20, 40, 80, 210))
    img.alpha_composite(ss.get())
    u = clamp01(lt / 0.5) if v == 0 else 1.0
    out = A.compound_eye(img, cell=30, amount=u, tint=(0.55, 0.85, 1.25))
    if v == 0:  # o krill vendo: olho grande na lateral
        ss = SS(W, H, s=2)
        k = 1 - clamp01((lt - 0.2) / 0.8)
        if k > 0:
            krill(ss, 360, 760, 1200, t=lt, eye=1.2)
            sp = ss.get(); sp.putalpha(sp.split()[3].point(lambda a: int(a * k)))
            out.alpha_composite(sp)
    return caption_safe(drift_cam(out, lt, 1.03, 6))


def swarm(ctx, lt):
    v = V(ctx)
    img = sea(0.3 if v != 1 else 0.1)
    rays(img, lt, 40)
    if v == 0:
        kswarm(img, lt, 260, 5, (-60, 120, W + 60, 960), size=(18, 40))
        ss = SS(W, H, s=2)
        c = 260; cx, cy = 960, 500
        u = ease(clamp01((lt - 0.5) / 0.6))
        for (dx, dy) in ((0, 0), (90, -70)):
            ss.rrect(cx - c + dx, cy - c + dy, cx + c + dx, cy + c + dy, 4, ink=(255, 255, 255, int(220 * u)), w=5)
        for a, b in (((-c, -c), (-c + 90, -c - 70)), ((c, -c), (c + 90, -c - 70)), ((c, c), (c + 90, c - 70)), ((-c, c), (-c + 90, c - 70))):
            ss.line([(cx + a[0], cy + a[1]), (cx + b[0], cy + b[1])], (255, 255, 255, int(220 * u)), 5)
        big_text(ss, cx + 380, cy + 260, "1 m³", 70, anchor="lm")
        img.alpha_composite(ss.get())
    elif v == 1:  # mancha vermelha vista de cima, quilômetros
        ss = SS(W, H, s=2)
        for k in range(12):
            x = 300 + k * 120 + 40 * math.sin(lt * 0.4 + k); y = 520 + 120 * math.sin(k * 1.3)
            ss.oval(x, y, 240, 110, k * 0.4, fill=(210, 70, 70, 70))
        ss.line([(300, 760), (1620, 760)], (255, 255, 255), 6)
        big_text(ss, 960, 720, "QUILÔMETROS", 54)
        img.alpha_composite(ss.get())
        kswarm(img, lt, 120, 8, (200, 350, 1700, 700), size=(10, 18), alpha=0.8)
    else:  # o peixe confuso
        kswarm(img, lt * 1.5, 220, 6, (-60, 150, W + 60, 950), size=(20, 44))
        ss = SS(W, H, s=2)
        fx = 300 + 40 * math.sin(lt * 2)
        ss.poly(A.spline([(fx - 160, 540), (fx, 470), (fx + 150, 520), (fx + 170, 545), (fx, 610)], n=6), fill=(120, 140, 160), ink=INK, w=5)
        ss.poly([(fx - 150, 540), (fx - 240, 480), (fx - 230, 610)], fill=(120, 140, 160), ink=INK, w=5)
        ss.circle(fx + 100, 525, 14, fill=(255, 255, 255)); ss.circle(fx + 104, 525, 7, fill=INK)
        for k in range(3):
            big_text(ss, fx + 60 + k * 50, 420 - 20 * math.sin(lt * 3 + k), "?", 70, YEL)
        img.alpha_composite(ss.get())
    specks(img, lt)
    return caption_safe(drift_cam(img, lt, 1.03, 12))


def mass(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    tilt = 0.02 * math.sin(lt * 1.2)
    cx, cy = 960, 330
    ss.poly([(cx - 40, 860), (cx + 40, 860), (cx + 10, cy), (cx - 10, cy)], fill=(180, 190, 210))
    L = 640
    a = (cx - L * math.cos(tilt), cy - L * math.sin(tilt)); b = (cx + L * math.cos(tilt), cy + L * math.sin(tilt))
    ss.line([a, b], (220, 230, 245), 14)
    for (px, py), side in ((a, 0), (b, 1)):
        ss.line([(px, py), (px - 160, py + 220)], (200, 210, 230), 4); ss.line([(px, py), (px + 160, py + 220)], (200, 210, 230), 4)
        ss.ellipse(px, py + 230, 220, 40, fill=(60, 80, 120), ink=(200, 210, 230), w=4)
    img.alpha_composite(ss.get())
    # pilha de krill (esquerda) e pessoas (direita)
    rng = np.random.default_rng(2)
    base = mini(s=60).resize((54, 24), Image.BILINEAR)
    for k in range(110):
        x = a[0] + rng.uniform(-190, 190) * (1 - k / 160); y = a[1] + 210 - (k // 14) * 22 - rng.uniform(0, 10)
        A.paste_c(img, base, x, y)
    ss = SS(W, H, s=2)
    for k in range(48):
        x = b[0] - 190 + (k % 12) * 34; y = b[1] + 200 - (k // 12) * 46
        ss.circle(x, y - 22, 10, fill=(240, 200, 170)); ss.rrect(x - 11, y - 12, x + 11, y + 18, 6, fill=(90, 150, 230))
    big_text(ss, a[0], 215, "TODO O KRILL", 60, (255, 160, 140))
    big_text(ss, b[0], 215, "TODAS AS PESSOAS", 60, (150, 200, 255))
    big_text(ss, 960, 760, "≈", 120, YEL)
    img.alpha_composite(ss.get())
    return caption_safe(A.cam(img, zoom=1.02 + 0.02 * lt / max(1, ctx.dur)))


# ======================================================================= 2 · comer
def basket(ctx, lt):
    v = V(ctx)
    img = xbg()
    ss = SS(W, H, s=2)
    cx, cy = 980, 470
    # cesto: 6 patas com cerdas, formando uma gaiola
    op = 0.5 + 0.5 * math.sin(lt * 1.8) if v != 0 else 0.6
    if v == 2: op = 0.15 + 0.1 * math.sin(lt * 3)
    for k in range(6):
        x = cx - 300 + k * 120
        tip = (x + 120 * op, cy + 260)
        ss.line([(x, cy - 160), tip], (*KR_L, 255), 18)
        for j in range(14):
            u = j / 13
            px, py = lerp(x, tip[0], u), lerp(cy - 160, tip[1], u)
            ss.line([(px, py), (px + 70, py - 20)], (255, 230, 210, 220), 3)
    # água verde entrando, algas verdes
    rng = np.random.default_rng(4)
    for k in range(60):
        ph = rng.uniform(0, 1); y = rng.uniform(cy - 140, cy + 240)
        p = (lt * 0.35 + ph) % 1
        if v == 2:  # a água sai pelos lados, a alga fica
            x = lerp(cx - 50, cx + 600, p) if k % 3 else cx - 120 + 30 * math.sin(k)
        else:
            x = lerp(80, cx + 100, p)
        if k % 3:
            ss.circle(x, y, 8, fill=(*GREEN, 160))
        else:
            ss.circle(x, y, 16, fill=ALGA, ink=ALGA_D, w=3); ss.line([(x - 12, y), (x + 12, y)], ALGA_D, 3)
    img.alpha_composite(ss.get())
    if v == 0:
        ss = SS(W, H, s=2)
        ss.circle(340, 330, 150, fill=(255, 255, 255, 30), ink=(255, 255, 255), w=5)
        for k in range(5):
            ss.oval(300 + k * 22, 300 + k * 16, 40, 14, k, fill=ALGA, ink=ALGA_D, w=3)
        ss.line([(200, 470), (480, 470)], (255, 255, 255), 4)
        ss.text((340, 510), "fio de cabelo", 36, "mont-Bold", fill=(255, 255, 255))
        img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt, 1.02, 6))


def smell(ctx, lt):
    v = V(ctx)
    img = sea(0.45)
    ss = SS(W, H, s=2)
    # nuvem de algas à direita e rastro químico (verde = água/química)
    ax, ay = 1550, 420
    for k in range(40):
        a = k * 2.4; r = 60 + (k * 37) % 160
        ss.circle(ax + r * math.cos(a), ay + r * 0.6 * math.sin(a), 14, fill=(*ALGA, 220))
    for k in range(70):
        p = (lt * 0.25 + k / 70) % 1
        x = lerp(ax, 200, p); y = ay + 180 * math.sin(p * 6 + k) * p
        ss.circle(x, y, 10 + 30 * p, fill=(*GREEN, int(150 * (1 - p))))
    img.alpha_composite(ss.get())
    kx = 420 + (200 * clamp01(lt / ctx.dur) if v == 1 else 0)
    img.alpha_composite(big_krill(lt, kx, 470, 520, rot=-6))
    # antenas acesas
    ss = SS(W, H, s=2)
    ss.circle(kx + 520 * 1.0, 470 - 520 * 0.3, 40 + 8 * math.sin(lt * 5), ink=(*GREEN, 220), w=6)
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt))


def ice(ctx, lt):
    v = V(ctx)
    img = A.vgrad(W, H, [(0, (40, 90, 80)), (0.35, (20, 60, 90)), (1, (6, 16, 40))])
    ss = SS(W, H, s=2)
    # teto de gelo com algas embaixo
    pts = [(x, 260 + 30 * math.sin(x * 0.01) + 20 * math.sin(x * 0.033)) for x in range(-20, W + 40, 40)]
    ss.poly([(-20, -10), (W + 40, -10)] + pts[::-1], fill=ICE, ink=ICE_D, w=6)
    for x, y in pts[::2]:
        ss.oval(x, y + 14, 34, 16, 0, fill=(*ALGA, 230))
    img.alpha_composite(ss.get())
    # luz fraquinha esverdeada passando
    glow = Image.new("RGBA", (W, H), (120, 200, 140, int(30 + 15 * math.sin(lt))))
    img.alpha_composite(glow)
    if v == 0:
        kswarm(img, lt, 50, 13, (0, 360, W, 900), size=(24, 50))
    else:
        for k, x in enumerate((520, 1100, 1500)):
            img.alpha_composite(big_krill(lt + k, x, 380, 280, rot=-70, eye=1.1))
        ss = SS(W, H, s=2)
        for k in range(20):
            p = (lt * 0.5 + k / 20) % 1
            ss.circle(560 + 60 * math.sin(k) , 300 + 300 * p, 6, fill=(*ALGA, int(220 * (1 - p))))
        img.alpha_composite(ss.get())
    specks(img, lt, 40)
    return caption_safe(drift_cam(img, lt))


def sunset(ctx, lt):
    u = clamp01(lt / ctx.dur)
    top = mixc((255, 170, 110), (30, 40, 90), u)
    img = A.vgrad(W, H, [(0, top), (0.3, mixc((90, 130, 200), (14, 24, 70), u)), (1, NIGHT)])
    ss = SS(W, H, s=2)
    sy = lerp(60, 260, u)
    ss.circle(1500, sy, 90, fill=(255, 220, 120, int(255 * (1 - u))))
    ss.rect(0, 250, W, 270, (255, 255, 255, 60))
    img.alpha_composite(ss.get())
    kswarm(img, lt, 80, 17, (0, 500, W, 950), size=(16, 34), dark=u)
    if u > 0.5:
        ss = SS(W, H, s=2)
        for k in range(30):
            ss.circle(100 + k * 60, 600 + 200 * math.sin(k * 1.7), 6, fill=(*PHOTO, int(255 * (u - 0.5) * 2)))
        img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt))


# ======================================================================= 3 · migração, luz, casca
def dvm(ctx, lt):
    v = V(ctx)
    day = v == 0
    img = A.vgrad(W, H, [(0, (120, 200, 240) if day else (20, 30, 70)), (0.3, (30, 100, 190) if day else (10, 20, 60)), (1, NIGHT)])
    ss = SS(W, H, s=2)
    if day:
        ss.circle(1700, 80, 60, fill=(255, 230, 120))
        for k in range(3):  # predadores na superfície
            x = 300 + k * 450 + 40 * math.sin(lt + k)
            ss.oval(x, 200, 90, 30, 0, fill=(30, 40, 60)); ss.circle(x + 80, 188, 18, fill=(30, 40, 60))
    else:
        ss.circle(1700, 80, 50, fill=(240, 240, 220)); ss.circle(1720, 70, 46, fill=(20, 30, 70))
    for k in range(5):
        y = 150 + k * 180
        ss.line([(60, y), (100, y)], (255, 255, 255, 200), 4)
        ss.text((120, y), f"{k * 100} m", 30, "mont-Bold", fill=(255, 255, 255, 200), anchor="lm")
    img.alpha_composite(ss.get())
    u = easeio(clamp01(lt / max(1.0, ctx.dur * 0.8)))
    y0, y1 = (260, 760) if day else (760, 320)
    yc = lerp(y0, y1, u)
    kswarm(img, lt, 110, 23, (400, yc - 90, 1500, yc + 90), size=(22, 42))
    ss = SS(W, H, s=2)
    A.arrow(ss, 1650, lerp(y0, y1, 0) , 1650, lerp(y0, y1, max(0.15, u)), YEL, w=34)
    if not day:
        ss.text((1650, 900), "≈ 3 km pra você", 46, "anton", fill=YEL, stroke=5)
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt, 1.02, 6))


def glow(ctx, lt):
    v = V(ctx)
    img = Image.new("RGBA", (W, H), (*NIGHT, 255))
    A.paste_c(img, A.glow(900, (30, 60, 120), 120), W / 2, -100)
    if v == 0:
        sp = big_krill(lt, 900, 520, 1000, rot=-3)
        dark = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dark.alpha_composite(sp)
        arr = np.asarray(dark, dtype=np.float32); arr[..., :3] *= 0.35
        img.alpha_composite(Image.fromarray(arr.astype(np.uint8), "RGBA"))
        ss = SS(W, H, s=2)
        for (px, py) in ((0.42, -0.035), (0.30, 0.07), (0.08, 0.07), (-0.1, 0.08), (-0.25, 0.11)):
            x, y = 900 + px * 1000, 520 + py * 1000
            p = 0.6 + 0.4 * math.sin(lt * 3 + px * 10)
            ss.circle(x, y, 60 * p, fill=(*PHOTO, 70)); ss.circle(x, y, 20, fill=(220, 250, 255))
        img.alpha_composite(ss.get())
    else:
        rng = np.random.default_rng(5)
        ss = SS(W, H, s=2)
        n = 160 if v == 1 else 320
        for k in range(n):
            x = rng.uniform(0, W); y = rng.uniform(80, 1000); ph = rng.uniform(0, 6)
            x += 30 * math.sin(lt * 0.4 + ph)
            p = 0.5 + 0.5 * math.sin(lt * 2 + ph)
            r = rng.uniform(3, 7)
            ss.circle(x, y, r * 3, fill=(*PHOTO, int(50 * p))); ss.circle(x, y, r, fill=(200, 245, 255, int(120 + 135 * p)))
        img.alpha_composite(ss.get())
        if v == 1:
            img = A.compound_eye(img, cell=28, amount=clamp01(lt / 0.6) * 0.8, tint=(0.6, 0.9, 1.2))
    return caption_safe(drift_cam(img, lt, 1.03, 8))


def molt(ctx, lt):
    img = sea(0.4)
    specks(img, lt)
    u = ease(clamp01((lt - 0.8) / 2.0))
    # casca vazia (contorno) fica parada; o krill sai nadando para a direita
    ss = SS(W, H, s=2)
    krill(ss, 820, 520, 900, t=0.0, eye=0.9)
    shell = ss.get()
    arr = np.asarray(shell, dtype=np.float32); arr[..., 3] *= 0.35; arr[..., :3] = arr[..., :3] * 0.4 + 140
    img.alpha_composite(Image.fromarray(arr.astype(np.uint8), "RGBA"))
    img.alpha_composite(big_krill(lt, 820 + 520 * u, 520 - 60 * u, 900, rot=-4 * u))
    return caption_safe(drift_cam(img, lt))


# ======================================================================= 4 · baleia, fuga, foca
def whale(ctx, lt):
    v = V(ctx)
    img = sea(0.15)
    rays(img, lt, 40)
    ss = SS(W, H, s=2)
    if v == 0:
        x = lerp(2300, 1500, ease(clamp01(lt / ctx.dur)))
        whale_side(ss, x, 520, 520, mouth_u=0.1)
        ss.line([(x - 3.2 * 520 + 400, 190), (x, 190)], (255, 255, 255, 200), 6)
        ss.text((x - 900, 150), "25 m", 54, "anton", fill=(255, 255, 255), stroke=6)
        img.alpha_composite(ss.get())
        kswarm(img, lt, 60, 3, (0, 300, 900, 800), size=(12, 24))
    elif v == 1:
        u = ease(clamp01(lt / (ctx.dur * 0.7)))
        whale_side(ss, 1500, 420, 560, mouth_u=0.9 * u, pouch=u, xray=0.6, water=u)
        img.alpha_composite(ss.get())
        kswarm(img, lt, 80, 4, (1100, 300, 1700, 800), size=(10, 20))
    else:
        u = ease(clamp01(lt / (ctx.dur * 0.6)))
        whale_side(ss, 1500, 420, 560, mouth_u=0.9 * (1 - u), pouch=1 - 0.7 * u, xray=1.0, water=1 - u, tongue=u)
        for k in range(30):  # água verde saindo pelas barbatanas
            p = (lt * 0.8 + k / 30) % 1
            ss.circle(1300 + 400 * p, 470 + 160 * math.sin(k) * p, 10, fill=(*GREEN, int(200 * (1 - p) * u)))
        img.alpha_composite(ss.get())
    specks(img, lt)
    return caption_safe(drift_cam(img, lt, 1.02, 8))


def gulp16(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    n = int(16 * clamp01((lt - ctx.wt("16") + 0.2) / 2.0))
    for k in range(16):
        x = 380 + (k % 8) * 150; y = 560 - (k // 8) * 150
        if k < n:
            ss.rrect(x - 62, y - 62, x + 62, y + 62, 12, fill=(255, 140, 120), ink=INK, w=5)
            ss.text((x, y), "1 t", 46, "anton", fill=INK)
        else:
            ss.rrect(x - 62, y - 62, x + 62, y + 62, 12, ink=(255, 255, 255, 80), w=3)
    big_text(ss, 960, 200, f"{n} t", 120, YEL)
    if lt > ctx.wt("milhões") - 0.1:
        big_text(ss, 960, 780, "≈ 8.000.000 de krill", 80, (255, 180, 160))
    img.alpha_composite(ss.get())
    return caption_safe(A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur)))


def pressure(ctx, lt):
    v = V(ctx)
    img = sea(0.35)
    img.alpha_composite(big_krill(lt, 1100, 520, 900, rot=-2))
    ss = SS(W, H, s=2)
    # pelos sensores (cerdas) sobre o corpo
    for k in range(18):
        x = 650 + k * 40; y = 470 + 8 * math.sin(k)
        bend = (0.35 if v == 1 else 0.1) * math.sin(lt * 4 + k * 0.3)
        ss.line([(x, y), (x - 30 - 60 * bend, y - 70)], (255, 240, 220), 4)
    # ondas de pressão (verde = água) chegando da esquerda
    for k in range(5):
        p = (lt * 0.5 + k / 5) % 1
        x = lerp(-100, 900, p)
        pts = [(x + 60 * math.sin(yy * 0.01), yy) for yy in range(80, 1000, 30)]
        ss.line(pts, (*GREEN, int(220 * (1 - p))), 8)
    if v == 1:  # sombra grande à esquerda
        ss.oval(-200, 520, 500, 300, 0, fill=(10, 20, 40, 160))
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt))


def flip(ctx, lt):
    v = V(ctx)
    img = sea(0.25)
    ss = SS(W, H, s=2)
    A.speed_lines(ss, lt, 50, 1400, 540, 100, 1500, (255, 255, 255, 120), w=4, seed=3, speed=1.8)
    img.alpha_composite(ss.get())
    tj = ctx.wt("disparo") if v == 0 else 0.0
    u = ease(clamp01((lt - tj) / 0.6))
    x = lerp(1300, 500, u) if v == 0 else 600 + 30 * math.sin(lt * 6)
    rot = -25 * math.sin(clamp01((lt - tj) / 0.3) * math.pi) if v == 0 else -10 * math.sin(lt * 8)
    img.alpha_composite(big_krill(lt * 2, x, 520, 700, rot=rot))
    ss = SS(W, H, s=2)
    if v == 1:  # régua de corpos
        n = int(17 * clamp01(lt / 1.5))
        for k in range(n):
            ss.rrect(200 + k * 90, 760, 270 + k * 90, 800, 8, fill=(255, 140, 120), ink=INK, w=3)
        big_text(ss, 1500, 220, f"{n} corpos / s", 80, YEL)
    elif v == 2:  # boca de baleia × peixe
        ss.oval(1650, 300, 260, 200, 0, fill=(30, 40, 60, 200))
        ss.text((1650, 300), "baleia", 50, "anton", fill=(255, 255, 255))
        ss.oval(1600, 780, 140, 60, 0, fill=(120, 140, 160), ink=INK, w=4)
        ss.text((1600, 780), "peixe", 40, "anton", fill=INK)
    else:
        big_text(ss, 1500, 200, "57 cm/s", 110, YEL)
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt, 1.02, 6))


def seal(ctx, lt):
    img = sea(0.2)
    rays(img, lt, 35)
    ss = SS(W, H, s=2)
    x = 760 + 40 * math.sin(lt * 0.8)
    body = A.spline([(x - 700, 560), (x - 300, 430), (x + 200, 420), (x + 520, 470), (x + 600, 540), (x + 480, 610),
                     (x + 100, 650), (x - 400, 640)], n=8)
    ss.poly(body, fill=(190, 180, 170), ink=INK, w=6)
    ss.poly([(x - 680, 560), (x - 900, 470), (x - 880, 660)], fill=(170, 160, 150), ink=INK, w=6)
    ss.circle(x + 440, 480, 18, fill=INK)
    # boca com dentes de várias pontas
    ss.poly([(x + 600, 540), (x + 450, 560), (x + 470, 590)], fill=(80, 40, 50))
    img.alpha_composite(ss.get())
    # detalhe do dente (zoom)
    ss = SS(W, H, s=2)
    cx, cy = 1500, 260
    ss.circle(cx, cy, 190, fill=(20, 30, 60, 230), ink=(255, 255, 255), w=6)
    for k in range(3):
        bx = cx - 110 + k * 110
        ss.poly([(bx - 40, cy + 90), (bx - 30, cy - 10), (bx - 15, cy - 60), (bx, cy - 20), (bx + 15, cy - 70), (bx + 30, cy - 10), (bx + 40, cy + 90)],
                fill=(245, 240, 230), ink=INK, w=4)
    for k in range(10):
        p = (lt * 0.6 + k / 10) % 1
        ss.circle(cx - 180 + 360 * p, cy + 20 * math.sin(k), 7, fill=(*GREEN, int(200 * (1 - p))))
    ss.line([(x + 560, 530), (cx - 140, cy + 130)], (255, 255, 255, 200), 4)
    img.alpha_composite(ss.get())
    kswarm(img, lt, 50, 41, (0, 700, W, 1000), size=(12, 24))
    return caption_safe(drift_cam(img, lt))


def tease(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    u = A.back(clamp01(lt / 0.5))
    big_text(ss, 960, 380, "COCÔ  →  CLIMA ?", int(130 * u) + 1, YEL)
    img.alpha_composite(ss.get())
    img.alpha_composite(big_krill(lt, 960, 700, 420))
    return caption_safe(A.cam(img, zoom=1.0 + 0.05 * lt / max(1, ctx.dur)))


# ======================================================================= 5 · cocô e clima
def poop(ctx, lt):
    v = V(ctx)
    img = A.vgrad(W, H, [(0, (110, 190, 235)), (0.3, (30, 90, 180)), (1, (4, 10, 30))])
    ss = SS(W, H, s=2)
    if v == 0:  # carbono (CO2) do ar entrando nas algas
        for k in range(20):
            p = (lt * 0.4 + k / 20) % 1
            x = 200 + k * 80; y = lerp(-20, 260, p)
            ss.text((x, y), "CO₂", 28, "mont-Black", fill=(255, 255, 255, int(220 * (1 - p))))
        for k in range(30):
            ss.circle(150 + k * 55, 290 + 20 * math.sin(k), 12, fill=ALGA)
    else:
        for k in range(5):
            y = 150 + k * 180
            ss.line([(1760, y), (1800, y)], (255, 255, 255, 200), 4)
            ss.text((1740, y), f"{k * 100} m", 30, "mont-Bold", fill=(255, 255, 255, 200), anchor="rm")
    rng = np.random.default_rng(12)
    for k in range(40 if v else 14):
        ph = rng.uniform(0, 1); x = rng.uniform(300, 1600)
        p = (lt * (0.25 if v else 0.1) + ph) % 1
        y = lerp(360, 1050, p)
        ss.rrect(x - 6, y - 26, x + 6, y + 26, 6, fill=POOP)
    img.alpha_composite(ss.get())
    kswarm(img, lt, 40, 51, (200, 330, 1700, 480), size=(14, 26))
    return caption_safe(drift_cam(img, lt))


def snow(ctx, lt):
    img = Image.new("RGBA", (W, H), (*NIGHT, 255))
    A.paste_c(img, A.glow(800, (40, 90, 160), 140), W / 2, -60)
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(14)
    for k in range(220):
        ph = rng.uniform(0, 1); x = rng.uniform(0, W)
        y = ((lt * 0.12 + ph) % 1) * (H + 100) - 50
        ss.rrect(x - 4, y - 16, x + 4, y + 16, 4, fill=(60, 44, 34, 230))
        if k % 5 == 0: ss.poly([(x - 20, y), (x, y - 26), (x + 20, y), (x, y + 26)], ink=(200, 220, 255, 120), w=2)
    img.alpha_composite(ss.get())
    img = A.compound_eye(img, cell=26, amount=clamp01(lt / 0.6) * 0.85, tint=(0.6, 0.85, 1.25))
    ss = SS(W, H, s=2)
    t40 = ctx.wt("40")
    if lt > t40 - 0.2:
        big_text(ss, 960, 300, "≈ 40.000.000 t de carbono", 84, YEL)
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt, 1.02, 6))


def pump(ctx, lt):
    v = V(ctx)
    img = sea(0.1)
    ss = SS(W, H, s=2)
    # ciclo: baleia (topo) → ferro → algas (dir.) → krill (baixo) → baleia
    nodes = [(960, 230, "BALEIA"), (1500, 500, "ALGAS"), (960, 760, "KRILL"), (420, 500, "FERRO")]
    order = [0, 3, 1, 2, 0]
    k_on = len(order) - 1 if v == 2 else (1 if v == 0 else 3)
    for i in range(len(order) - 1):
        a, b = nodes[order[i]], nodes[order[i + 1]]
        if i < k_on:
            A.arrow(ss, lerp(a[0], b[0], 0.2), lerp(a[1], b[1], 0.2), lerp(a[0], b[0], 0.8), lerp(a[1], b[1], 0.8), YEL, w=24)
    for i, (x, y, t) in enumerate(nodes):
        col = (255, 255, 255) if i != 3 else IRON
        ss.circle(x, y, 100, fill=(10, 30, 70, 210), ink=col, w=6)
        ss.text((x, y), t, 44, "anton", fill=col)
    if v >= 1:  # nuvem de ferro da superfície
        for k in range(20):
            p = (lt * 0.3 + k / 20) % 1
            ss.circle(420 + 140 * math.cos(k) * p, 500 + 100 * math.sin(k) * p, 10, fill=(*IRON, int(200 * (1 - p))))
    img.alpha_composite(ss.get())
    return caption_safe(drift_cam(img, lt, 1.02, 6))


def web(ctx, lt):
    img = sea(0.15)
    ss = SS(W, H, s=2)
    names = ["PINGUIM", "FOCA", "PEIXE", "LULA", "AVE", "BALEIA"]
    for k, nm in enumerate(names):
        a = -math.pi / 2 + 2 * math.pi * k / 6
        x, y = 960 + 640 * math.cos(a), 510 + 290 * math.sin(a)
        u = A.back(clamp01((lt - 0.4 * k) / 0.4))
        if u <= 0: continue
        A.arrow(ss, 960 + 180 * math.cos(a), 520 + 120 * math.sin(a), x - 150 * math.cos(a), y - 100 * math.sin(a), YEL, w=18)
        ss.circle(x, y, 80 * u, fill=(10, 30, 70, 220), ink=(255, 255, 255), w=5)
        ss.text((x, y), nm, int(38 * u) + 1, "anton", fill=(255, 255, 255))
    img.alpha_composite(ss.get())
    img.alpha_composite(big_krill(lt, 960, 520, 360))
    shake = 6 * math.sin(lt * 30) if lt > ctx.wt("balança") else 0
    return caption_safe(A.cam(img, zoom=1.02, dx=shake))


def fish(ctx, lt):
    img = sea(0.1)
    ss = SS(W, H, s=2)
    x = lerp(2200, -400, clamp01(lt / ctx.dur))
    ss.poly([(x, 120), (x + 700, 120), (x + 640, 260), (x + 60, 260)], fill=(200, 60, 50), ink=INK, w=6)
    ss.rect(x + 200, 40, x + 360, 120, (240, 240, 240))
    ss.line([(x + 520, 200), (x + 300, 800)], (230, 230, 230), 3)
    ss.poly([(x + 120, 800), (x + 480, 800), (x + 300, 960)], ink=(230, 230, 230), w=3)
    for k in range(4):
        ss.ellipse(1450 + k * 90, 820, 30, 18, fill=(255, 200, 60), ink=INK, w=3)
    ss.text((1580, 900), "ômega-3", 40, "anton", fill=(255, 255, 255), stroke=5)
    img.alpha_composite(ss.get())
    kswarm(img, lt, 80, 61, (0, 500, W, 900), size=(14, 28))
    return caption_safe(drift_cam(img, lt))


# ======================================================================= 6 · encolher (payoff)
def starve(ctx, lt):
    v = V(ctx)
    img = A.vgrad(W, H, [(0, (160, 190, 210)), (0.3, (40, 70, 120)), (1, (6, 12, 34))])
    ss = SS(W, H, s=2)
    pts = [(x, 140 + 20 * math.sin(x * 0.01)) for x in range(-20, W + 40, 40)]
    ss.poly([(-20, -10), (W + 40, -10)] + pts[::-1], fill=ICE, ink=ICE_D, w=5)
    img.alpha_composite(ss.get())
    if v == 0:
        img.alpha_composite(big_krill(lt, 960, 560, 800))
        ss = SS(W, H, s=2)
        big_text(ss, 1600, 300, "0 algas", 70, (255, 140, 120))
        img.alpha_composite(ss.get())
    else:
        u = clamp01(lt / ctx.dur) if v == 1 else 1.0
        d = int(211 * u) if v == 1 else 211
        sc = lerp(800, 600, ease(u)) if v == 1 else 600 - 30 * math.sin(lt)
        ss = SS(W, H, s=2)
        krill(ss, 960, 560, 800, t=0.0)
        ghost = ss.get(); ghost.putalpha(ghost.split()[3].point(lambda a: int(a * 0.25)))
        img.alpha_composite(ghost)
        img.alpha_composite(big_krill(lt, 960, 560, sc))
        ss = SS(W, H, s=2)
        big_text(ss, 1620, 300, f"dia {d}", 90, YEL)
        if v == 2 and lt > ctx.wt("encolho") - 0.05:
            big_text(ss, 760, 250, "EU ENCOLHO", int(120 * A.back(clamp01((lt - ctx.wt("encolho")) / 0.3))) + 1, YEL)
        img.alpha_composite(ss.get())
    specks(img, lt, 40)
    return caption_safe(drift_cam(img, lt, 1.02, 6))


def rank(ctx, lt):
    img = xbg()
    ss = SS(W, H, s=2)
    items = ["PENEIRA NAS PATAS", "LUZ PRÓPRIA", "FUGA A 100 KM/H", "CARBONO NO FUNDO", "ENCOLHER PRA VIVER"]
    for k, it in enumerate(items):
        a = clamp01((lt - 0.7 * k) / 0.4)
        if a <= 0: continue
        y = 210 + k * 128
        ss.rrect(360, y - 52, 1560, y + 52, 24, fill=(10, 30, 70, 220), ink=YEL if k == 4 else (255, 255, 255), w=5)
        ss.text((430, y), f"{k + 1}", 70, "anton", fill=YEL, anchor="mm")
        ss.text((520, y), it, int(58 * A.back(a)) + 1, "anton", fill=(255, 255, 255), anchor="lm")
    img.alpha_composite(ss.get())
    kswarm(img, lt, 30, 71, (0, 880, W, 1000), size=(16, 30), alpha=0.9)
    return A.cam(img, zoom=1.0 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= miniatura 16:9
def cover_bg(cv):
    img = sea(0.15)
    rays(img, 1.0, 50)
    ss = SS(W, H, s=2)
    whale_side(ss, W - 1250, 480, 640, mouth_u=0.9, pouch=0.6)
    img.alpha_composite(ss.get().transpose(Image.FLIP_LEFT_RIGHT))
    kswarm(img, 0.5, 80, 2, (900, 200, W, 900), size=(12, 24))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900)
    ss = SS(int(s * 1.7), int(s * 0.75), s=2)
    krill(ss, s * 0.62, s * 0.38, s, t=0.4, eye=1.4)
    return ss.get()
