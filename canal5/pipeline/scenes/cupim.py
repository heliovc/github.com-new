"""Dia 10B — "E se você fosse um cupim no cupinzeiro?" (formato CURTO; paleta: savana de fim de tarde, céu
pêssego-laranja, terra vermelho-tijolo, torre ocre, cupim creme com cabeça âmbar; raio-X marrom-café com ar em verde,
parede quente em vermelho e fria em azul; noite azul-petróleo com lua creme).

Cenas: hook (câmera rasteira: o cupim andando no pé da torre gigante, régua de 2 m), scale (a torre ao lado de um
prédio de 200 andares, contador subindo), crowd (galeria cheia de cupins, nuvens verdes de ar velho), vision (Visão do
Bicho: tela escura, cego; anéis de tremor do soldado batendo a cabeça e trilhas de cheiro; antenas na borda), nofan
(ventilador riscado), day (sol: canais de fora em vermelho, chaminé em azul), day2 (ar verde sobe por fora e desce no
meio), night (lua: canais azuis, fluxo invertido), breath (dia e noite rápidos, a torre "respira" pelos poros), loop
(prédio com chaminés no telhado, depois volta para o quadro inicial).
Fatos: King, Ocko & Mahadevan 2015 (PNAS); Eastgate Centre (Harare); Hager & Kirchner 2013 (alarme por tremor).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (255, 170, 110); SKY1 = (255, 220, 170); SOIL = (170, 70, 40); SOIL_D = (110, 40, 25)
MOUND = (200, 110, 60); MOUND_D = (150, 75, 40); MOUND_L = (225, 145, 90)
TBODY = (245, 230, 200); THEAD = (220, 140, 40); TDARK = (120, 70, 20)
XBG0 = (50, 30, 22); XBG1 = (24, 14, 10)
HOT = (240, 60, 50); COLD = (60, 140, 255); AIR = (90, 230, 120); OLD = (150, 160, 120)
NIGHT0 = (16, 40, 60); NIGHT1 = (8, 18, 30); YEL = (255, 222, 40)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def savanna_bg():
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.62, SKY1), (0.63, (200, 100, 55)), (1, SOIL_D)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(11)
        for k in range(5):  # acácias ao longe
            x = rng.uniform(0, W); y = 1190
            ss.line([(x, y), (x + 10, y - 90)], (90, 50, 50), 8)
            ss.ellipse(x + 10, y - 100, 90, 22, fill=(110, 60, 60))
        for k in range(120):
            x = rng.uniform(0, W); y = rng.uniform(1250, H)
            ss.circle(x, y, rng.uniform(3, 9), fill=(*SOIL, 180))
        im.alpha_composite(ss.get())
        return im
    return cached("cp_bg", mk).copy()


def xray_bg():
    def mk():
        im = A.vgrad(W, H, [(0, XBG0), (1, XBG1)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (90, 60, 40, 70), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (90, 60, 40, 70), 1)
        im.alpha_composite(ss.get()); return im
    return cached("cp_xr", mk).copy()


# ======================================================================= cupim (de lado)
def termite(ss, x, y, s, t=0.0, ang=0.0, flip=1, walk=1.0):
    """origem = tórax; cabeça para a direita; s ~ comprimento do tórax"""
    def P(pts): return A.xf(pts, x, y, s, ang, flip)
    iw = max(2, s * 0.06)
    for k in range(3):  # pernas
        bx = -0.3 + k * 0.35
        sw = 0.15 * walk * math.sin(t * 12 + k * 2.1)
        ss.line(P([(bx, 0.15), (bx + 0.25 + sw, 0.55), (bx + 0.1 + sw, 0.85)]), TDARK, max(2, s * 0.07))
    ss.poly(P(A.ell_pts(-1.1, 0.0, 0.95, 0.45, 0)), fill=TBODY, ink=INK, w=iw)  # abdômen
    for k in range(4):
        xx = -0.5 - k * 0.32
        ss.line(P([(xx, -0.35), (xx - 0.05, 0.38)]), (215, 195, 160), max(1, s * 0.04))
    ss.poly(P(A.ell_pts(0, 0, 0.38, 0.3, 0)), fill=TBODY, ink=INK, w=iw)  # tórax
    ss.poly(P(A.ell_pts(0.62, -0.02, 0.36, 0.3, 0)), fill=THEAD, ink=INK, w=iw)  # cabeça
    ss.poly(P([(0.9, 0.05), (1.2, 0.0), (1.12, 0.14)]), fill=TDARK, ink=INK, w=iw * 0.5)  # mandíbula
    for k in range(2):  # antenas de contas
        wob = 0.08 * math.sin(t * 6 + k * 1.3)
        pts = [(0.8, -0.2), (1.1 + k * 0.1, -0.6 + wob), (1.45 + k * 0.1, -0.7 + wob)]
        ss.line(P(pts), TDARK, max(2, s * 0.045))
        for j in range(5):
            u = j / 4; px = lerp(pts[1][0], pts[2][0], u); py = lerp(pts[1][1], pts[2][1], u)
            ss.circle(*P([(px, py)])[0], max(1, s * 0.04), fill=TDARK)


# ======================================================================= torre
def mound_pts(cx, by, h, w):
    pts = []
    n = 24
    for i in range(n + 1):
        u = i / n
        y = by - h * u
        half = w / 2 * (1 - u) ** 0.7 + w * 0.04
        bump = w * 0.03 * math.sin(u * 23)
        pts.append((cx - half - bump, y))
    right = [(2 * cx - x, y) for x, y in reversed(pts)]
    return pts + right


def mound(ss, cx, by, h, w, col=MOUND):
    pts = mound_pts(cx, by, h, w)
    ss.poly(pts, fill=col, ink=INK, w=6)
    rng = np.random.default_rng(int(h) % 97)
    for k in range(40):
        u = rng.uniform(0.02, 0.9); y = by - h * u
        half = w / 2 * (1 - u) ** 0.7
        x = cx + rng.uniform(-half * 0.8, half * 0.8)
        ss.circle(x, y, max(3, w * 0.012), fill=MOUND_D)
    ss.poly([(x, y) for x, y in pts[:len(pts) // 2]] + [(cx - w * 0.1, by - h), (cx - w * 0.15, by)], fill=(*MOUND_L, 90))


def mound_xray(ss, cx, by, h, w, t, mode="day", u=1.0, temps=1.0):
    """corte: chaminé no meio, canais finos perto da parede, ninho na base; mode: day/night (sentido do ar)"""
    pts = mound_pts(cx, by, h, w)
    ss.poly(pts, fill=(200, 120, 70, 70), ink=(255, 200, 150), w=6)
    # ninho
    ss.ellipse(cx, by - h * 0.12, w * 0.32, h * 0.09, fill=(90, 50, 30, 200), ink=(255, 200, 150), w=4)
    top = by - h * 0.85
    chim = [(cx, by - h * 0.2), (cx, top)]
    hot_out = mode == "day"
    c_out = HOT if hot_out else COLD; c_in = COLD if hot_out else HOT
    def canal(side):
        out = []
        for i in range(13):
            v = i / 12
            yy = lerp(by - h * 0.15, top + h * 0.05, v)
            half = w / 2 * (1 - (by - yy) / h) ** 0.7
            out.append((cx + side * (half - w * 0.07), yy))
        return out
    for side in (-1, 1):
        ss.line(canal(side), (*A.mixc((150, 120, 100), c_out, temps),), 22)
    ss.line(chim, A.mixc((150, 120, 100), c_in, temps), 46)
    # fluxo de ar (verde)
    if u > 0:
        for side in (-1, 1):
            path = canal(side)
            for k in range(6):
                ph = (t * 0.5 + k / 6) % 1
                ph = ph if hot_out else 1 - ph
                i = ph * (len(path) - 1); i0 = int(i); f = i - i0
                p0 = path[i0]; p1 = path[min(i0 + 1, len(path) - 1)]
                ss.circle(lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f), 13, fill=(*AIR, int(240 * u)))
        for k in range(6):
            ph = (t * 0.5 + k / 6) % 1
            ph = 1 - ph if hot_out else ph
            ss.circle(cx, lerp(chim[0][1], chim[1][1], ph), 15, fill=(*AIR, int(240 * u)))
        ay = by - h * 0.55
        d = -1 if hot_out else 1
        for side in (-1, 1):
            half = w / 2 * (1 - 0.55) ** 0.7
            A.arrow(ss, cx + side * (half - w * 0.07), ay - d * 70, cx + side * (half - w * 0.07), ay + d * 70, AIR, w=22)
        A.arrow(ss, cx, ay + d * 80, cx, ay - d * 80, AIR, w=26)


# ======================================================================= cena 1: gancho
def hook_frame(t):
    img = savanna_bg()
    ss = SS(W, H, s=2)
    mound(ss, 600, 1560, 1450, 860)
    # régua de 2 m
    rx = 1000
    ss.line([(rx, 1560), (rx, 110)], (255, 255, 255), 8)
    for k in range(9):
        y = lerp(1560, 110, k / 8)
        ss.line([(rx - 30, y), (rx, y)], (255, 255, 255), 6)
    ss.text((rx - 40, 160), "2 m", 70, "anton", fill=(255, 255, 255), anchor="rm", stroke=7)
    # chão em primeiro plano
    ss.rect(0, 1560, W, H, (150, 60, 35))
    rng = np.random.default_rng(5)
    for k in range(60):
        ss.circle(rng.uniform(0, W), rng.uniform(1580, H), rng.uniform(4, 14), fill=(120, 45, 28))
    # o cupim, rente ao chão, grande em primeiro plano
    x = 430 + 30 * (t % 6)
    termite(ss, x, 1700, 120, t=t, ang=-2)
    ss.circle(x - 20, 1700, 250, ink=(255, 255, 255, 190), w=6)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.8), dy=-8 * math.sin(lt * 0.6), rot=0.4 * math.sin(lt * 0.7))


# ======================================================================= cena 2: 200 andares
def scale(ctx, lt):
    img = A.vgrad(W, H, [(0, (255, 190, 140)), (1, (255, 230, 200))])
    ss = SS(W, H, s=2)
    u = ease(clamp01(lt / max(0.6, ctx.wt("andares") + 0.3)))
    by = 1720
    # prédio crescendo
    bh = 1450 * u
    ss.rect(560, by - bh, 900, by, (80, 90, 120))
    for j in range(int(bh // 40)):
        y = by - 20 - j * 40
        for i in range(5):
            ss.rect(580 + i * 64, y - 12, 620 + i * 64, y + 8, (255, 230, 150) if (i + j) % 3 else (60, 70, 100))
    ss.rect(540, by, 920, by + 20, (60, 60, 80))
    # cupinzeiro ao lado, mesmo tamanho na proporção
    mound(ss, 280, by, 1450 * u, 420)
    ss.rect(0, by, W, H, (170, 80, 45))
    n = int(200 * u)
    ss.text((730, max(340, by - bh - 80)), f"{n} andares", 80, "anton", fill=(255, 255, 255), stroke=8)
    ss.text((280, by + 90), "você: 5 mm", 46, "mont-Black", fill=(255, 255, 255))
    ss.text((730, by + 90), "você: 1,70 m", 46, "mont-Black", fill=(255, 255, 255))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: galeria cheia, ar pesado
def crowd(ctx, lt):
    img = A.vgrad(W, H, [(0, (110, 55, 30)), (1, (60, 28, 16))])
    ss = SS(W, H, s=2)
    # túnel
    ss.poly(A.spline([(-50, 700), (300, 560), (700, 640), (1130, 520), (1130, 1500), (700, 1380), (300, 1460), (-50, 1350)], n=8),
            fill=(170, 95, 55))
    rng = np.random.default_rng(9)
    for k in range(16):
        x = (rng.uniform(-200, 1200) + lt * rng.uniform(80, 160) * (1 if k % 2 else -1)) % 1400 - 150
        y = rng.uniform(800, 1300)
        termite(ss, x, y, 40, t=lt + k, flip=1 if k % 2 else -1)
    # nuvens de ar velho (cinza-esverdeado) acumulando
    tp = ctx.wt("pesado")
    g = clamp01((lt + 0.5) / max(1, tp + 0.5))
    for k in range(int(4 + 10 * g)):
        x = (k * 173 + lt * 30) % W; y = 650 + (k * 97) % 700
        ss.circle(x, y, 70 + 20 * math.sin(lt + k), fill=(*OLD, int(90 * g)))
        ss.text((x, y), "CO₂", 34, "mont-Black", fill=(255, 255, 255, int(200 * g)))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.04, dx=6 * math.sin(lt * 3) * g)


# ======================================================================= cena 4: Visão do Bicho — cego: cheiro e tremor
def vision(ctx, lt):
    img = A.vgrad(W, H, [(0, (14, 10, 12)), (1, (4, 3, 4))])
    ss = SS(W, H, s=2)
    # trilhas de cheiro (feromônio) — linhas pontilhadas âmbar
    tc = ctx.wt("cheiro")
    c = 0.35 + 0.65 * ease(clamp01((lt - tc + 0.2) / 0.5))
    for k, (y0, y1) in enumerate(((600, 900), (1100, 760), (500, 1250))):
        for j in range(18):
            v = j / 17
            if v > c: break
            x = lerp(-40, 1120, v); y = lerp(y0, y1, v) + 30 * math.sin(v * 8 + lt * 2 + k)
            ss.circle(x, y, 10, fill=(255, 170, 60, int(200 * (0.5 + 0.5 * math.sin(lt * 4 - v * 10)))))
    # soldado batendo a cabeça: anéis de tremor
    tt = ctx.wt("tremor")
    sx, sy = 540, 1000
    if lt > tt - 0.4:
        for k in range(5):
            r = ((lt - tt + 0.4) * 420 + k * 160) % 800
            ss.circle(sx, sy, r, ink=(255, 255, 255, int(220 * (1 - r / 800))), w=8)
        termite(ss, sx, sy, 50, t=lt, ang=10 * math.sin(lt * 30))
    ss.text((540, 640), "NÃO VEJO NADA", 90, "anton", fill=(255, 255, 255, 200), stroke=6)
    ss.circle(540, 1000, 160 + 20 * math.sin(lt * 3), ink=(255, 255, 255, 60), w=4)
    # antenas na borda (POV)
    for side in (-1, 1):
        wob = 30 * math.sin(lt * 5 + side)
        pts = [(540 + side * 100, H + 30), (540 + side * 260, 1650 + wob), (540 + side * 420, 1500 + wob)]
        ss.line(pts, TDARK, 22)
        for j in range(6):
            u = j / 5
            ss.circle(lerp(pts[1][0], pts[2][0], u), lerp(pts[1][1], pts[2][1], u), 16, fill=(160, 100, 40))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02, dx=(6 * math.sin(lt * 40) if lt > tt else 0))


# ======================================================================= cena 5: nenhum ventilador
def fan(ss, cx, cy, r, ang):
    ss.circle(cx, cy, r, fill=(230, 235, 240), ink=INK, w=8)
    for k in range(3):
        a = math.radians(ang + k * 120)
        ss.poly(A.ell_pts(cx + math.cos(a) * r * 0.45, cy + math.sin(a) * r * 0.45, r * 0.42, r * 0.18, math.degrees(a)),
                fill=(120, 170, 220), ink=INK, w=4)
    ss.circle(cx, cy, r * 0.12, fill=(80, 80, 90))


def nofan(ctx, lt):
    img = savanna_bg()
    ss = SS(W, H, s=2)
    mound(ss, 540, 1700, 1300, 820)
    tv = ctx.wt("ventilador")
    fan(ss, 540, 900, 260, lt * 400 * (1 - clamp01((lt - tv) / 0.6)))
    if lt > tv - 0.1:
        u = ease(clamp01((lt - tv + 0.1) / 0.3))
        ss.circle(540, 900, 300, ink=(230, 40, 40), w=26)
        ss.line([(540 - 210 * u, 900 - 210 * u), (540 + 210 * u, 900 + 210 * u)], (230, 40, 40), 26)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cenas 6–8: o ciclo dia/noite
def day(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    ts = ctx.wt("esquenta")
    temp = ease(clamp01((lt - ts + 0.4) / 0.8))
    # sol
    ss.circle(860, 330, 110, fill=(255, 210, 80))
    for j in range(10):
        a = j * math.pi / 5 + lt * 0.4
        ss.line([(860 + 140 * math.cos(a), 330 + 140 * math.sin(a)), (860 + 185 * math.cos(a), 330 + 185 * math.sin(a))], (255, 210, 80), 10)
    for k in range(4):  # raios de sol batendo na parede
        ph = (lt * 0.8 + k * 0.25) % 1
        ss.line([(lerp(800, 700, ph), lerp(420, 1000 + k * 100, ph)), (lerp(800, 700, ph) - 30, lerp(420, 1000 + k * 100, ph) - 60)], (255, 220, 100), 10)
    mound_xray(ss, 480, 1780, 1400, 860, lt, mode="day", u=0.0, temps=temp)
    ss.text((270, 1860), "fora: QUENTE", 46, "mont-Black", fill=HOT)
    ss.text((800, 1860), "meio: FRIO", 46, "mont-Black", fill=COLD)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


def day2(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    ss.circle(860, 330, 90, fill=(255, 210, 80))
    mound_xray(ss, 480, 1780, 1400, 860, lt, mode="day", u=ease(clamp01(lt / 0.5)))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.06 - 0.03 * lt / max(1, ctx.dur), cy=1100)


def night(ctx, lt):
    img = A.vgrad(W, H, [(0, NIGHT0), (1, NIGHT1)])
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(2)
    for k in range(40):
        ss.circle(rng.uniform(0, W), rng.uniform(150, 700), rng.uniform(2, 5), fill=(255, 255, 230, 200))
    ss.circle(860, 330, 90, fill=(250, 240, 200)); ss.circle(895, 305, 80, fill=NIGHT0)
    ti = ctx.wt("inverte")
    u = ease(clamp01((lt - ti + 0.2) / 0.5))
    mound_xray(ss, 480, 1780, 1400, 860, lt, mode="night" if lt > ti - 0.2 else "day", u=1.0 if lt > ti - 0.2 else 0.5,
               temps=clamp01(lt / 0.8))
    ss.text((270, 1860), "fora: FRIO", 46, "mont-Black", fill=COLD)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.05 * (1 - u) * (lt > ti - 0.2))


# ======================================================================= cena 9: a torre respira
def breath(ctx, lt):
    cyc = (math.sin(lt * 2.2) + 1) / 2  # 0 = noite, 1 = dia
    img = Image.blend(A.vgrad(W, H, [(0, NIGHT0), (1, NIGHT1)]), savanna_bg(), cyc)
    ss = SS(W, H, s=2)
    sc = 1 + 0.04 * math.sin(lt * 2.2)
    mound(ss, 540, 1700, 1300 * sc, 820 * sc)
    # poros soltando ar velho
    rng = np.random.default_rng(4)
    for k in range(14):
        u = rng.uniform(0.1, 0.8); side = 1 if k % 2 else -1
        half = 820 * sc / 2 * (1 - u) ** 0.7
        px, py = 540 + side * half, 1700 - 1300 * sc * u
        ph = (lt * 0.7 + k / 14) % 1
        ss.circle(px + side * ph * 160, py - ph * 120, 18 + ph * 40, fill=(*OLD, int(180 * (1 - ph))))
    # pulmão: setas que entram e saem
    A.arrow(ss, 540, 380 + 40 * cyc, 540, 240 - 40 * cyc, AIR, w=34)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.02 * math.sin(lt * 2.2))


# ======================================================================= cena 10: o prédio que copiou → loop
def building(ss, t):
    by = 1600
    ss.rect(120, 900, 960, by, (190, 180, 165))
    for j in range(7):
        for i in range(8):
            ss.rect(160 + i * 100, 940 + j * 90, 220 + i * 100, 990 + j * 90, (90, 100, 110))
    for i in range(6):  # chaminés no telhado
        x = 180 + i * 140
        ss.rect(x, 700, x + 60, 900, (170, 160, 150))
        ss.rect(x - 8, 690, x + 68, 710, (120, 110, 100))
        for k in range(3):
            ph = (t * 0.8 + k / 3 + i * 0.2) % 1
            ss.circle(x + 30, lerp(680, 420, ph), 14, fill=(*AIR, int(220 * (1 - ph))))
    ss.rect(0, by, W, H, (120, 110, 100))
    ss.text((540, 1720), "Harare, Zimbábue", 54, "mont-Black", fill=(255, 255, 255))


def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.6) / (ctx.dur * 0.35)))
    base = hook_frame(tr)
    if k < 1:
        bg = savanna_bg()
        ss = SS(W, H, s=2)
        building(ss, lt)
        bg.alpha_composite(ss.get())
        img = Image.blend(bg, base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.02, 1.05 + 0.02 * math.sin(tr * 0.8), k), dy=-8 * math.sin(tr * 0.6) * k,
                 rot=0.4 * math.sin(tr * 0.7) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = savanna_bg()
    ss = SS(W, H, s=2)
    mound(ss, 540, 1800, 1500, 900)
    ss.rect(0, 1800, W, H, (150, 60, 35))
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.24
    ss = SS(int(s * 4.6), int(s * 3.0), s=2)
    termite(ss, s * 2.7, s * 1.6, s, t=0.3, walk=0.4)
    return ss.get()
