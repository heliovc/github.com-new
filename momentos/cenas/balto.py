"""M02 — "E se você fosse o Balto?" (curto; paleta: nevasca branco-gelo e azul-lavanda, sombras violeta, Balto preto
com peito e patas brancas, lanterna e soro em âmbar, trenó de madeira mel, cidade de Nome em vermelho-celeiro; mapa em
pergaminho creme com rota vermelha; estátua de bronze esverdeado em Nova York; Togo cinza-acastanhado).
Cenas: hook (Balto puxando o trenó de frente para a nevasca, neve riscando a tela), town (Nome, 1925: casinhas na neve,
a caixa do soro), plane (biplano coberto de neve com X), relay (mapa: 20 pontos acendendo de Nenana a Nome), dark
(de lado: a equipe no escuro, lanterna âmbar), vision (VISÃO: o faro — tudo branco, o rastro de cheiro em dourado no
chão, focinho na borda), arrive (amanhecer, luzes de Nome, contador de km), statue (a estátua no parque com prédios),
togo (barras: Balto 85 km × Togo 146 km), loop (volta ao quadro 0).
Fontes: HISTORY (Klein), NEH "Dog vs. Airplane", Smithsonian Magazine (Togo), Linda Hall Library (Balto).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

FUR = (38, 38, 50); FUR_L = (78, 80, 98); WHITE_F = (240, 240, 246)
TOGO = (132, 112, 96); TOGO_L = (196, 182, 166)
SNOW = (236, 242, 252); SNOW_S = (176, 180, 224); SKY0 = (150, 160, 214); SKY1 = (220, 228, 248)
NIGHT0 = (20, 22, 58); NIGHT1 = (70, 70, 130)
AMBER = (255, 176, 60); WOOD = (196, 140, 70); WOOD_D = (128, 84, 40); BARN = (178, 52, 44)
PARCH = (244, 230, 196); ROUTE = (210, 50, 50); BRONZE = (96, 128, 104); BRONZE_L = (150, 184, 150)


# ======================================================================= o cão correndo, de lado (cabeça para +x)
def dog(ss, x, y, s, t=0.0, run=1.0, flip=1, fur=FUR, fur_l=FUR_L, chest=WHITE_F, alpha=255, harness=True, eye=1.0):
    """(x, y) = centro do corpo; s = comprimento do corpo."""
    P = lambda pts: [(x + flip * px * s, y + py * s) for px, py in pts]
    ink = (*INK, alpha); iw = max(2, s * 0.012)
    ph = 2 * math.pi * 2.6 * t
    bob = 0.02 * run * math.sin(ph * 2)
    # patas (galope): traseiras e dianteiras
    def leg(bx, by, k, col):
        a = run * 0.55 * math.sin(ph + k)
        kx, ky = bx + 0.12 * math.sin(a), by + 0.18 * math.cos(a * 0.5)
        fx, fy = kx + 0.1 * math.sin(a + 0.6 * (1 if k < 2 else -1)), ky + 0.17
        ss.line(P([(bx, by + bob), (kx, ky + bob), (fx, fy + bob)]), ink, max(4, s * 0.075))
        ss.line(P([(bx, by + bob), (kx, ky + bob), (fx, fy + bob)]), (*col, alpha), max(3, s * 0.05))
        ss.poly(P(A.ell_pts(fx + 0.02, fy + bob + 0.01, 0.04, 0.022, 0, 10)), fill=(*WHITE_F, alpha), ink=ink, w=iw)
    leg(-0.32, 0.06, 0.0, fur); leg(0.24, 0.06, 1.6, fur)
    # cauda enrolada
    tl = A.bez((-0.38, -0.08 + bob), (-0.6, -0.2), (-0.56, -0.42), (-0.42 + 0.03 * math.sin(ph), -0.36 + bob), 12)
    ss.line(P(tl), ink, max(6, s * 0.11)); ss.line(P(tl), (*fur, alpha), max(4, s * 0.08))
    # corpo
    body = A.spline([(-0.42, -0.06), (-0.3, -0.16), (0.0, -0.16), (0.26, -0.2), (0.4, -0.1), (0.36, 0.08), (0.16, 0.12),
                     (-0.12, 0.1), (-0.38, 0.1)], 8)
    ss.poly(P([(px, py + bob) for px, py in body]), fill=(*fur, alpha), ink=ink, w=iw)
    ss.poly(P([(px, py + bob) for px, py in A.ell_pts(0.3, 0.02, 0.1, 0.09, 20, 16)]), fill=(*chest, alpha))
    if harness:
        ss.line(P([(-0.2, -0.15 + bob), (-0.18, 0.1 + bob)]), (*BARN, alpha), max(3, s * 0.03))
        ss.line(P([(0.24, -0.18 + bob), (0.3, 0.1 + bob)]), (*BARN, alpha), max(3, s * 0.03))
        ss.line(P([(-0.2, -0.02 + bob), (0.28, -0.02 + bob)]), (*BARN, alpha), max(3, s * 0.03))
    leg(-0.26, 0.06, 3.1, fur_l); leg(0.3, 0.06, 4.7, fur_l)
    # cabeça
    hx, hy = 0.44, -0.24 + bob
    H_ = lambda pts: P([(hx + px, hy + py) for px, py in pts])
    ss.poly(H_(A.spline([(-0.1, 0.0), (-0.06, -0.1), (0.06, -0.11), (0.13, -0.04), (0.24, 0.0), (0.25, 0.05), (0.16, 0.08),
                         (0.02, 0.1), (-0.09, 0.08)], 8)), fill=(*fur, alpha), ink=ink, w=iw)
    ss.poly(H_(A.spline([(0.12, 0.02), (0.24, 0.02), (0.24, 0.06), (0.14, 0.08), (0.04, 0.09)], 6)), fill=(*chest, alpha))
    for k, ex in enumerate((-0.04, 0.03)):
        ss.poly(H_([(ex - 0.04, -0.08), (ex + 0.0, -0.2), (ex + 0.04, -0.08)]), fill=(*(fur if k else fur_l), alpha), ink=ink, w=iw)
    nx, ny = H_([(0.245, 0.01)])[0]; ss.circle(nx, ny, s * 0.018, fill=(*INK, alpha))
    ex, ey = H_([(0.08, -0.03)])[0]; r = s * 0.02 * eye
    ss.circle(ex, ey, r * 1.3, fill=(255, 248, 232, alpha), ink=ink, w=max(1, iw * 0.6))
    ss.circle(ex + flip * r * 0.25, ey, r, fill=(70, 44, 24, alpha)); ss.circle(ex - flip * r * 0.1, ey - r * 0.4, r * 0.35, fill=(255, 255, 255, alpha))
    # língua
    if run > 0.4:
        ss.poly(H_([(0.14, 0.08), (0.18, 0.15 + 0.02 * math.sin(ph)), (0.11, 0.1)]), fill=(240, 110, 130, alpha), ink=ink, w=max(1, iw * 0.6))


def sled(ss, x, y, s, lantern=True, t=0.0):
    """trenó de madeira com o condutor de costas (só a roupa); (x, y) = pé do trenó, frente para +x."""
    P = lambda pts: [(x + px * s, y + py * s) for px, py in pts]
    ss.line(P([(-0.5, 0.0), (0.42, 0.0), (0.52, -0.08)]), INK, max(6, s * 0.03))
    ss.line(P([(-0.5, 0.0), (0.42, 0.0), (0.52, -0.08)]), WOOD_D, max(4, s * 0.018))
    for bx in (-0.35, 0.0, 0.3): ss.line(P([(bx, 0.0), (bx, -0.14)]), WOOD_D, max(4, s * 0.02))
    ss.poly(P([(-0.38, -0.14), (0.36, -0.14), (0.3, -0.3), (-0.3, -0.3)]), fill=WOOD, ink=INK, w=5)
    ss.rrect(*P([(-0.18, -0.42)])[0], *P([(0.12, -0.3)])[0], 10, fill=AMBER, ink=INK, w=5)   # caixa do soro
    ss.line(P([(-0.5, 0.0), (-0.5, -0.62)]), WOOD_D, max(5, s * 0.022))
    # condutor de costas: parka escura com capuz de pele
    ss.poly(P(A.spline([(-0.72, -0.02), (-0.78, -0.5), (-0.66, -0.86), (-0.5, -0.9), (-0.42, -0.6), (-0.44, -0.02)], 8)), fill=(74, 52, 60), ink=INK, w=5)
    ss.poly(P(A.ell_pts(-0.6, -0.98, 0.13, 0.12, 0, 20)), fill=(214, 196, 170), ink=INK, w=5)
    ss.poly(P(A.ell_pts(-0.58, -0.97, 0.08, 0.08, 0, 16)), fill=(56, 40, 46))
    ss.line(P([(-0.48, -0.62), (-0.5, -0.62)]), INK, 14)
    if lantern:
        lx, ly = P([(-0.5, -0.66)])[0]
        ss.circle(lx, ly, s * 0.035, fill=AMBER, ink=INK, w=4)


def snow_streaks(ss, t, n=110, seed=3, speed=1.0, ang=0.25, col=(255, 255, 255), a=220, L=60):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        z = rng.uniform(0.4, 1.6); x0 = rng.uniform(0, W * 1.4); y0 = rng.uniform(-100, H)
        x = (x0 - t * 1400 * z * speed) % (W * 1.4) - W * 0.2
        y = (y0 + t * 1400 * z * speed * ang) % (H + 200) - 100
        ss.line([(x, y), (x + L * z, y - L * z * ang)], (*col, int(a * min(1.0, z))), 4 * z)


# ======================================================================= gancho: de frente para a nevasca
def storm_bg(key="storm"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (0.6, SNOW), (1, SNOW_S)])
        ss = SS(W, H, s=1)
        for k in range(5):
            ss.oval(200 + k * 220, 1150 + 30 * (k % 2), 260, 50, 0, fill=(*SNOW_S, 160))
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(10))
    return cached(key, mk)


def hook_frame(t):
    img = storm_bg().copy()
    ss = SS(W, H, s=2)
    snow_streaks(ss, t, n=60, seed=8, speed=0.6, col=(255, 255, 255), a=150, L=40)
    # equipe (2 cães atrás, desfocados) e Balto na frente, grande
    dog(ss, 200, 1450, 300, t=t + 0.3, run=1.0, alpha=170)
    dog(ss, 500, 880, 700, t=t, run=1.0)
    snow_streaks(ss, t, n=70, seed=4, speed=1.0, a=230, L=90)
    img.alpha_composite(ss.get())
    img.alpha_composite(Image.new("RGBA", (W, H), (230, 236, 255, 40)))
    return A.vignette(img, 0.35)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.04 + 0.01 * math.sin(lt * 1.3), rot=1.5 * math.sin(lt * 0.9), cy=900)


# ======================================================================= Nome, 1925
def house(ss, x, y, w, h, col, roof=(240, 244, 252)):
    ss.rect(x - w / 2, y - h, x + w / 2, y, col)
    ss.poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], ink=INK, w=5)
    ss.poly([(x - w * 0.62, y - h), (x, y - h - w * 0.45), (x + w * 0.62, y - h)], fill=roof, ink=INK, w=5)
    ss.rrect(x - w * 0.18, y - h * 0.55, x + w * 0.18, y - h * 0.2, 6, fill=AMBER, ink=INK, w=4)


def town(ctx, lt):
    ty = ctx.wt("1925")
    u = A.back(clamp01((lt - ty + 0.2) / 0.4))
    img = cached("townbg", lambda: A.vgrad(W, H, [(0, (120, 120, 190)), (0.55, (226, 214, 232)), (0.56, SNOW), (1, SNOW_S)])).copy()
    ss = SS(W, H, s=2)
    o = 20 * lt
    for k, (hx, hw, hh, c) in enumerate([(120, 220, 180, BARN), (380, 260, 240, (120, 90, 70)), (650, 230, 200, BARN), (900, 260, 260, (90, 96, 120))]):
        house(ss, hx - o, 1060, hw, hh, c)
        sx, sy = hx - o + hw * 0.3, 1060 - hh - hw * 0.4
        for j in range(4):
            v = (lt * 0.4 + j / 4) % 1
            ss.circle(sx + 40 * v, sy - 220 * v, 20 + 30 * v, fill=(240, 240, 250, int(160 * (1 - v))))
    # placa NOME
    ss.line([(560, 1580), (560, 1400)], WOOD_D, 16)
    ss.rrect(380, 1330, 740, 1450, 14, fill=WOOD, ink=INK, w=7)
    ss.text((560, 1390), "NOME", 80, "anton", fill=(255, 248, 230), stroke=5, stroke_fill=INK)
    if u > 0:
        ss.rrect(300, 1530, 820, 1690, 30, fill=(255, 255, 255), ink=INK, w=7)
        ss.text((560, 1610), "1925", int(110 * u), "anton", fill=ROUTE)
    snow_streaks(ss, lt, n=50, seed=11, speed=0.25, ang=0.6, a=200, L=16)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.03 + 0.012 * lt, cy=1100)


# ======================================================================= avião não dá
def biplane(ss, x, y, s):
    P = lambda pts: [(x + px * s, y + py * s) for px, py in pts]
    ss.poly(P([(-0.5, -0.04), (0.38, -0.06), (0.5, 0.0), (0.38, 0.06), (-0.5, 0.03)]), fill=(150, 120, 80), ink=INK, w=6)
    ss.poly(P([(-0.5, -0.04), (-0.58, -0.2), (-0.44, -0.2), (-0.38, -0.04)]), fill=(150, 120, 80), ink=INK, w=5)
    for wy in (-0.2, 0.08):
        ss.rrect(*P([(-0.12, wy - 0.025)])[0], *P([(0.28, wy + 0.025)])[0], 8, fill=(196, 170, 120), ink=INK, w=5)
        ss.rrect(*P([(-0.12, wy - 0.025)])[0], *P([(0.28, wy - 0.005)])[0], 8, fill=SNOW)
    for sx in (-0.06, 0.22): ss.line(P([(sx, -0.18), (sx, 0.06)]), INK, 6)
    ss.line(P([(0.5, -0.14), (0.5, 0.14)]), INK, 8)
    for wx in (0.05, 0.3): ss.circle(*P([(wx, 0.16)])[0], s * 0.045, fill=(60, 60, 70), ink=INK, w=4)
    ss.rrect(*P([(-0.3, -0.07)])[0], *P([(0.3, -0.05)])[0], 6, fill=SNOW)


def plane(ctx, lt):
    tt = ctx.wt("trenó"); tn = ctx.wt("dá")
    x = A.back(clamp01((lt - tn + 0.1) / 0.4)); sl = ease(clamp01((lt - tt + 0.3) / 0.6))
    img = storm_bg().copy()
    ss = SS(W, H, s=2)
    biplane(ss, 540, 900, 820)
    if x > 0:
        r = 300 * x
        ss.line([(540 - r, 900 - r * 0.7), (540 + r, 900 + r * 0.7)], ROUTE, 40)
        ss.line([(540 - r, 900 + r * 0.7), (540 + r, 900 - r * 0.7)], ROUTE, 40)
    if sl > 0:
        sled(ss, lerp(-300, 700, sl), 1560, 380, lantern=False)
    snow_streaks(ss, lt, n=80, seed=5, speed=0.9, a=220, L=70)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.03 * ease(clamp01(lt / ctx.dur)), dx=6 * math.sin(lt * 23))


# ======================================================================= mapa do revezamento
ROUTE_PTS = [(220, 1420), (300, 1350), (380, 1320), (450, 1260), (520, 1230), (580, 1180), (640, 1110), (690, 1060), (720, 990),
             (760, 940), (790, 880), (800, 820), (770, 770), (720, 740), (660, 720), (600, 700), (540, 690), (480, 680),
             (420, 660), (360, 640)]


def map_bg(key="map"):
    def mk():
        im = A.vgrad(W, H, [(0, (70, 90, 140)), (1, (40, 54, 96))])
        ss = SS(W, H, s=1)
        ss.rrect(60, 480, 1020, 1660, 40, fill=(*PARCH, 255), ink=(*INK, 255), w=10)
        # costa e mar (Norton Sound) estilizados
        ss.poly([(860, 600), (1000, 560), (1000, 1100), (900, 1000), (840, 820)], fill=(150, 190, 220, 255))
        ss.poly([(80, 500), (300, 500), (250, 620), (80, 640)], fill=(150, 190, 220, 255))
        rng = np.random.default_rng(4)
        for k in range(30):
            x, y = rng.uniform(120, 960), rng.uniform(560, 1600)
            ss.poly([(x - 20, y), (x, y - 30), (x + 20, y)], fill=(200, 186, 150, 255))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def relay(ctx, lt):
    t20 = ctx.wt("20")
    u = easeio(clamp01((lt - t20 + 0.3) / max(0.8, ctx.dur - t20)))
    img = map_bg().copy()
    ss = SS(W, H, s=2)
    n = len(ROUTE_PTS)
    m = max(2, int(1 + (n - 1) * u))
    ss.line(ROUTE_PTS, (*ROUTE, 90), 10)
    ss.line(ROUTE_PTS[:m], ROUTE, 16)
    for k, (px, py) in enumerate(ROUTE_PTS):
        on = k < m
        ss.circle(px, py, 18 if on else 12, fill=AMBER if on else (210, 196, 166), ink=INK, w=4)
    ss.text((230, 1480), "NENANA", 46, "mont-Black", fill=INK)
    ss.text((360, 590), "NOME", 56, "mont-Black", fill=ROUTE)
    ss.rrect(560, 1430, 960, 1600, 26, fill=(255, 255, 255), ink=INK, w=6)
    ss.text((760, 1490), f"{int(round(lerp(0, 1085, u)))} km", 64, "anton", fill=INK)
    ss.text((760, 1560), f"{min(20, m)} condutores", 36, "mont-Black", fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.04 * ease(clamp01(lt / ctx.dur)), cy=1100)


# ======================================================================= o trecho final, de noite
def night_bg(key="night"):
    def mk():
        im = A.vgrad(W, H, [(0, NIGHT0), (0.55, NIGHT1), (0.6, (130, 136, 190)), (1, (70, 74, 130))])
        return im
    return cached(key, mk)


def team_scene(lt, zoom=1.0):
    img = night_bg().copy()
    ss = SS(W, H, s=2)
    snow_streaks(ss, lt, n=60, seed=21, speed=0.7, col=(200, 210, 255), a=150, L=50)
    gy = 1500
    sled(ss, 140, gy + 60, 300, t=lt)
    ss.line([(230, gy - 10), (900, gy - 30)], (120, 80, 50), 6)
    for k, x in enumerate((330, 500, 670)):
        dog(ss, x, gy - 40, 190, t=lt + k * 0.2, run=1.0, alpha=235)
    dog(ss, 860, gy - 60, 250, t=lt, run=1.0)
    img.alpha_composite(ss.get())
    A.paste_c(img, A.glow(160, AMBER, 170), 140 - 150, gy - 140)
    ss = SS(W, H, s=2)
    snow_streaks(ss, lt, n=90, seed=22, speed=1.1, col=(235, 240, 255), a=230, L=80)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=zoom, cx=560, cy=1150)


def dark(ctx, lt):
    return team_scene(lt, zoom=1.0 + 0.08 * ease(clamp01(lt / ctx.dur)))


# ======================================================================= VISÃO: o faro
def vision(ctx, lt):
    tf = ctx.wt("faro")
    f = ease(clamp01((lt - tf + 0.6) / 0.8))
    img = cached("wv", lambda: A.vgrad(W, H, [(0, (226, 230, 244)), (0.5, (244, 246, 252)), (1, (210, 214, 236))])).copy()
    ss = SS(W, H, s=2)
    snow_streaks(ss, lt, n=160, seed=31, speed=1.3, col=(255, 255, 255), a=240, L=120)
    img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(3)))
    ss = SS(W, H, s=2)
    # rastro de cheiro (dourado) no chão, indo para o fundo
    a = 0.35 + 0.65 * f
    for j in range(3):
        pts = []
        for v in np.linspace(0, 1, 40):
            yy = lerp(1900, 760, v); ww = lerp(160, 14, v)
            xx = 540 + ww * math.sin(v * 9 + lt * 3 + j * 2) * 0.6 + (j - 1) * ww * 0.5
            pts.append((xx, yy))
        ss.line(pts, (255, 190, 60, int(200 * a)), 18 - j * 4)
    for k in range(26):
        v = (lt * 0.5 + k / 26) % 1
        yy = lerp(1800, 800, v); xx = 540 + lerp(140, 10, v) * math.sin(k * 1.7 + lt)
        ss.circle(xx, yy, lerp(16, 4, v), fill=(255, 220, 120, int(220 * a * (1 - v * 0.6))))
    # focinho na borda de baixo (POV)
    ss.poly(A.spline([(300, H + 40), (360, 1760), (540, 1700), (720, 1760), (780, H + 40)], 8), fill=FUR, ink=INK, w=8)
    ss.poly(A.ell_pts(540, 1760, 70, 46, 0, 24), fill=(20, 20, 26), ink=INK, w=5)
    sn = 1 + 0.08 * math.sin(lt * 14)
    ss.circle(512, 1768, 14 * sn, fill=(70, 70, 80)); ss.circle(568, 1768, 14 * sn, fill=(70, 70, 80))
    img.alpha_composite(ss.get())
    return A.vignette(A.cam(img, zoom=1.03, rot=1.2 * math.sin(lt * 1.6)), 0.45)


# ======================================================================= chegada: amanhecer em Nome
def arrive(ctx, lt):
    tk = ctx.wt("85"); tc = ctx.wt("chegou")
    u = ease(clamp01((lt - tk + 0.4) / 0.9)); c = A.back(clamp01((lt - tc + 0.2) / 0.4))
    img = cached("dawn", lambda: A.vgrad(W, H, [(0, (90, 100, 170)), (0.35, (250, 170, 150)), (0.55, (255, 220, 170)), (0.56, SNOW), (1, (196, 190, 220))])).copy()
    ss = SS(W, H, s=2)
    for k, (hx, hw, hh, col) in enumerate([(160, 200, 160, BARN), (400, 240, 210, (120, 90, 70)), (700, 220, 180, BARN), (930, 220, 230, (90, 96, 120))]):
        house(ss, hx, 1060, hw * 0.8, hh * 0.8, col)
    dog(ss, 600, 1500, 460, t=lt * 0.6, run=0.5)
    ss.rrect(780, 1580, 1010, 1700, 22, fill=AMBER, ink=INK, w=6)
    ss.text((895, 1640), "SORO", 52, "anton", fill=INK)
    ss.rrect(90, 1280, 450, 1420, 30, fill=(255, 255, 255), ink=INK, w=6)
    ss.text((270, 1350), f"{int(round(85 * u))} km", 90, "anton", fill=INK)
    if c > 0:
        ss.circle(895, 1500, 60 * c, fill=(80, 200, 110), ink=INK, w=6)
        ss.line([(865, 1502), (888, 1525), (928, 1475)], (255, 255, 255), 14)
    img.alpha_composite(ss.get())
    A.paste_c(img, A.glow(300, (255, 230, 180), 110), 540, 1000)
    return A.cam(A.vignette(img, 0.3), zoom=1.03 + 0.012 * lt, cy=1200)


# ======================================================================= a estátua em Nova York
def statue(ctx, lt):
    tn = ctx.wt("Nova")
    u = ease(clamp01((lt - tn + 0.3) / 0.6))
    img = cached("park", lambda: A.vgrad(W, H, [(0, (150, 200, 240)), (0.6, (230, 240, 250)), (0.61, (130, 170, 100)), (1, (90, 130, 70))])).copy()
    ss = SS(W, H, s=2)
    for k in range(9):
        bx = 40 + k * 125; bh = 380 + 200 * ((k * 37) % 5) / 4
        ss.rect(bx, 1160 - bh, bx + 100, 1160, (150, 160, 190))
        for j in range(int(bh // 60)):
            ss.rect(bx + 18, 1160 - bh + 20 + j * 60, bx + 82, 1160 - bh + 40 + j * 60, (190, 206, 230))
    for k in range(7):
        ss.circle(60 + k * 170, 1180, 110, fill=(80, 140, 70), ink=INK, w=4)
    # pedra + estátua de bronze
    ss.poly(A.spline([(250, 1420), (300, 1200), (540, 1150), (800, 1200), (850, 1420)], 7), fill=(150, 146, 140), ink=INK, w=7)
    dog(ss, 560, 1010, 520, t=0.15, run=0.0, fur=BRONZE, fur_l=A.mixc(BRONZE, INK, 0.25), chest=BRONZE_L, harness=True, eye=0.0)
    ss.rrect(380, 1330, 720, 1400, 14, fill=(200, 170, 90), ink=INK, w=5)
    ss.text((550, 1365), "BALTO · 1925", 40, "mont-Black", fill=INK)
    img.alpha_composite(ss.get())
    A.paste_c(img, A.glow(420, (255, 255, 230), int(90 * u)), 560, 1000)
    return A.cam(img, zoom=lerp(1.12, 1.02, ease(clamp01(lt / ctx.dur))), cy=1100)


# ======================================================================= Togo
def togo(ctx, lt):
    tt = ctx.wt("Togo"); tl = ctx.wt("longo")
    u = ease(clamp01((lt - tl + 0.2) / 1.0)); g = A.back(clamp01((lt - tt + 0.2) / 0.5))
    img = map_bg().copy()
    ss = SS(W, H, s=2)
    ss.line(ROUTE_PTS, (*ROUTE, 70), 10)
    # trecho do Balto (final) e do Togo (o mais longo, atravessando o gelo)
    ss.line(ROUTE_PTS[-3:], (60, 60, 80), 16)
    ss.line(ROUTE_PTS[8:15], (*AMBER, 255), int(10 + 12 * u))
    # barras
    x0 = 150
    ss.text((x0 + 60, 1430), "BALTO", 44, "mont-Black", fill=INK, anchor="lm")
    ss.rrect(x0 + 240, 1405, x0 + 240 + 230, 1455, 14, fill=(60, 60, 80), ink=INK, w=4)
    ss.text((x0 + 500, 1430), "85 km", 44, "anton", fill=INK, anchor="lm")
    ss.text((x0 + 60, 1530), "TOGO", 44, "mont-Black", fill=INK, anchor="lm")
    ss.rrect(x0 + 240, 1505, x0 + 240 + max(30, 395 * u), 1555, 14, fill=AMBER, ink=INK, w=4)
    ss.text((x0 + 240 + max(30, 395 * u) + 20, 1530), f"{int(round(146 * u))} km", 44, "anton", fill=INK, anchor="lm")
    img.alpha_composite(ss.get())
    if g > 0:
        ss = SS(W, H, s=2)
        ss.circle(800, 880, 200 * min(1.0, g), fill=(255, 255, 255, 235), ink=INK, w=7)
        dog(ss, 790, 900, 300 * min(1.05, g), t=lt, run=0.6, fur=TOGO, fur_l=A.mixc(TOGO, INK, 0.25), chest=TOGO_L)
        img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.04 * ease(clamp01(lt / ctx.dur)), cy=1100)


# ======================================================================= loop: volta à nevasca do gancho
def loop(ctx, lt):
    k = easeio(clamp01((lt - ctx.dur * 0.45) / (ctx.dur * 0.5)))
    tr = lt - ctx.dur + 1 / 30.0
    base = A.cam(hook_frame(tr), zoom=1.04 + 0.01 * math.sin(tr * 1.3), rot=1.5 * math.sin(tr * 0.9), cy=900)
    if k >= 1:
        return base
    img = night_bg().copy()
    ss = SS(W, H, s=2)
    dog(ss, 520, 860, 560, t=lt * 0.4, run=0.3, fur=TOGO, fur_l=A.mixc(TOGO, INK, 0.25), chest=TOGO_L, alpha=int(255 * (1 - k)))
    ss.text((540, 1500), "?", 200, "anton", fill=(255, 220, 120), stroke=8, stroke_fill=INK)
    snow_streaks(ss, lt, n=70, seed=41, speed=0.8, col=(220, 230, 255), a=200, L=60)
    img.alpha_composite(ss.get())
    img = A.vignette(img, 0.5)
    return Image.blend(img.convert("RGBA"), base.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    img = storm_bg().copy()
    ss = SS(W, H, s=2)
    snow_streaks(ss, 0.4, n=110, seed=4, speed=1.0, a=200, L=90)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760)
    ww, hh = int(s * 1.5), int(s * 0.95)
    ss = SS(ww, hh, s=2)
    dog(ss, ww * 0.42, hh * 0.55, s, t=0.12, run=1.0, eye=1.4)
    return ss.get()
