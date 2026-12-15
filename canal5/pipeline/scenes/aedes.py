"""Dia 23A — "E se você fosse um mosquito no ar-condicionado?" (formato CURTO; paleta: quarto de tarde quente,
parede lavanda, cortina coral, split branco-gelo com vento azul-claro; raio-X azul-noite com frio em azul e calor em
vermelho; lá fora muro de tijolo e céu laranja; Visão do Bicho em falsa cor de calor roxo → laranja → amarelo).

Cenas: hook (close: o mosquito pousado na aleta do split, o vento gelado soprando embaixo), who (retrato do Aedes
com as listras brancas, ponto de interrogação no aparelho), cold (raio-X da unidade de dentro: serpentina azul,
ar quente vermelho entra em cima, sai azul embaixo), out (corte da parede: o cano leva o calor vermelho até a caixa de
fora, o ventilador joga na rua), vision (POV com as pontas das antenas na borda: tudo escuro e só a pessoa brilha;
régua de 70 cm), sweat (macro da serpentina suando, gotas enchendo um copo-medidor até 3 L), nursery (a bandeja lá
fora com água parada, larvas se mexendo), loop (a mão vira a bandeja, calendário "toda semana" → volta ao quadro
inicial).
Fatos: Chandel et al. 2024 (Nature, IR até ~70 cm); Ministério da Saúde (bandeja do ar-condicionado como criadouro);
ciclo de refrigeração; ~300 ml/h em 12 mil BTU (estimativa). Nada que incentive maltratar animal: é prevenção.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached
from scenes.mosquito import mosquito

WALL0 = (214, 196, 236); WALL1 = (186, 164, 220); CURT = (244, 128, 112); CURT_D = (204, 90, 84)
UNIT = (246, 248, 252); UNIT_D = (200, 208, 222); UNIT_L = (255, 255, 255)
AIR = (150, 214, 255); COLD = (70, 170, 255); HOT = (240, 70, 60); GOLD = (255, 205, 40)
NAVY0 = (20, 30, 64); NAVY1 = (8, 12, 30)
BRICK = (178, 92, 66); BRICK_D = (132, 62, 48); SKYO0 = (255, 168, 92); SKYO1 = (255, 214, 140)
WATER = (120, 200, 190); WATER_D = (70, 150, 150); TRAY = (120, 124, 136)
GREEN = (60, 190, 90)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= o aparelho (unidade de dentro)
def split_unit(ss, cx, cy, w, t=0.0, flap=0.0):
    """unidade de parede: centro (cx, cy), largura w"""
    h = w * 0.3
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    ss.rrect(x0 + 8, y0 + 14, x1 + 8, y1 + 14, h * 0.18, fill=(60, 40, 90, 70))
    ss.rrect(x0, y0, x1, y1, h * 0.18, fill=UNIT, ink=INK, w=max(4, w * 0.006))
    ss.rrect(x0 + w * 0.03, y0 + h * 0.08, x1 - w * 0.03, y0 + h * 0.2, h * 0.05, fill=UNIT_L)
    # grade de entrada de ar em cima
    for k in range(18):
        x = x0 + w * (0.08 + 0.84 * k / 17)
        ss.line([(x, y0 + h * 0.26), (x, y0 + h * 0.42)], UNIT_D, max(2, w * 0.004))
    # visor com luzinha
    ss.rrect(cx + w * 0.3, y0 + h * 0.5, cx + w * 0.42, y0 + h * 0.62, 6, fill=(40, 50, 70))
    ss.text((cx + w * 0.36, y0 + h * 0.56), "18°", int(h * 0.1), "anton", fill=(120, 220, 255))
    ss.circle(cx + w * 0.26, y0 + h * 0.56, h * 0.025, fill=(80, 230, 120))
    # boca de saída + aleta
    ss.rrect(x0 + w * 0.05, y1 - h * 0.28, x1 - w * 0.05, y1 - h * 0.04, h * 0.06, fill=(60, 70, 90))
    a = 0.25 + 0.1 * flap
    ss.poly([(x0 + w * 0.05, y1 - h * 0.12), (x1 - w * 0.05, y1 - h * 0.12),
             (x1 - w * 0.07, y1 + h * a), (x0 + w * 0.07, y1 + h * a)], fill=UNIT, ink=INK, w=max(3, w * 0.005))
    return (x0, y0, x1, y1 + h * a)


def cold_wind(ss, t, x0, x1, ytop, ybot, n=14, col=AIR, a=200, w=10, seed=1):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = lerp(x0, x1, rng.uniform(0, 1)); ph = (t * 0.6 + rng.uniform(0, 1)) % 1
        y = lerp(ytop, ybot, ph); L = 120 + 80 * rng.uniform()
        pts = [(x + 30 * math.sin((y + j * 20) / 60 + t * 2 + k), y + j * L / 6) for j in range(7)]
        ss.line(pts, (*col, int(a * math.sin(ph * math.pi))), w)


def room_bg():
    def mk():
        img = A.vgrad(W, H, [(0, WALL0), (1, WALL1)])
        ss = SS(W, H, s=1)
        # cortina coral à esquerda, com dobras
        for k in range(5):
            x = -40 + k * 70
            ss.poly([(x, 0), (x + 80, 0), (x + 60 + 20 * math.sin(k), H), (x - 10, H)], fill=(*(CURT if k % 2 else CURT_D), 255))
        # cabeceira e travesseiro lá embaixo
        ss.rrect(300, 1560, 1180, 2100, 40, fill=(120, 84, 150, 255))
        ss.rrect(380, 1700, 980, 1900, 80, fill=(250, 246, 240, 255))
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(10)))
        return img
    return cached("aedes_room", mk).copy()


UX, UY, UW = 560, 700, 1100   # aparelho no gancho


def world(t, with_mos=True):
    img = room_bg()
    ss = SS(W, H, s=2)
    box = split_unit(ss, UX, UY, UW, t)
    cold_wind(ss, t, 120, 1000, box[3], 1500, n=16)
    if with_mos:
        # pousado na ponta da aleta, olhando para a câmera/direita
        mosquito(ss, 600, box[3] - 150, 420, t, rot=-6, flap=False)
    img.alpha_composite(ss.get())
    return img


def hook_cam(t):
    return A.cam(A.vignette(world(t), 0.25), zoom=1.1 + 0.03 * math.sin(t * 0.8), cy=900,
                 dx=6 * math.sin(t * 1.1), dy=4 * math.sin(t * 2.3))


def hook(ctx, lt):
    return hook_cam(lt)


# ======================================================================= quem sou: retrato do Aedes
def who(ctx, lt):
    td = ctx.wt("dengue"); ts = ctx.wt("segredo")
    img = A.rgrad(1300, [(0, (236, 224, 250, 255)), (1, (176, 150, 214, 255))], W, H, 540, 1000)
    ss = SS(W, H, s=2)
    split_unit(ss, 540, 330, 900, lt)
    u = ease(clamp01(lt / 0.6))
    mosquito(ss, lerp(380, 470, u), 1060, 620, lt, rot=lerp(8, -4, u), flap=True)
    # destaque nas listras brancas (marca do Aedes)
    g = ease(clamp01((lt - td + 0.1) / 0.4))
    if g > 0:
        for (x, y) in ((560, 990), (330, 1080), (180, 1090)):
            ss.circle(x, y, 70 + 10 * math.sin(lt * 6), ink=(*GOLD, int(255 * g)), w=10)
    q = ease(clamp01((lt - ts + 0.2) / 0.4))
    if q > 0:
        ss.text((900, 560), "?", int(lerp(60, 220, A.back(q))), "anton", fill=COLD, stroke=10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.0, ease(clamp01(lt / 1.2))), cy=1000, dx=5 * math.sin(lt * 1.7))


# ======================================================================= raio-X da unidade de dentro
def coil_path(x0, x1, y0, rows=6, dy=70):
    pts = []
    for r in range(rows):
        y = y0 + r * dy
        a, b = (x0, x1) if r % 2 == 0 else (x1, x0)
        pts += [(a, y), (b, y)]
    return pts


def path_pt(pts, u):
    L = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(L); d = (u % 1) * tot
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if d <= l:
            f = d / l; return (lerp(a[0], b[0], f), lerp(a[1], b[1], f))
        d -= l
    return pts[-1]


def cold(ctx, lt):
    tr = ctx.wt("rouba")
    img = A.rgrad(1300, [(0, (*NAVY0, 255)), (1, (*NAVY1, 255))], W, H, 540, 900)
    ss = SS(W, H, s=2)
    # contorno translúcido do aparelho
    ss.rrect(80, 520, 1000, 1240, 60, fill=(120, 160, 220, 40), ink=(160, 200, 255, 200), w=6)
    # ventilador (rolo) girando
    for k in range(10):
        a = lt * 9 + k * math.pi / 5
        ss.line([(540 + 380 * math.cos(a) * 0.0 - 360, 1110 + 40 * math.sin(a)),
                 (540 + 360, 1110 + 40 * math.sin(a))], (140, 170, 220, 90), 4)
    ss.ellipse(540, 1110, 380, 50, ink=(160, 200, 255, 180), w=5)
    # serpentina gelada
    pts = coil_path(170, 910, 640, rows=6, dy=64)
    glow = ease(clamp01((lt - tr + 0.6) / 0.6))
    ss.line(pts, (*COLD, int(110 + 120 * glow)), 34)
    ss.line(pts, (200, 236, 255, 255), 10)
    for k in range(26):
        x, y = path_pt(pts, lt * 0.18 + k / 26)
        ss.circle(x, y, 12, fill=(220, 245, 255))
    # ar quente entra em cima (vermelho) e sai frio embaixo (azul)
    for k in range(18):
        ph = (lt * 0.55 + k / 18) % 1
        x = 160 + (k * 97) % 760
        y = lerp(260, 1600, ph)
        hot = clamp01((1000 - y) / 300)
        c = A.mixc(COLD, HOT, hot)
        a = int(230 * math.sin(ph * math.pi))
        ss.circle(x + 20 * math.sin(lt * 3 + k), y, 22, fill=(*c, a))
    # setas de calor saindo das bolinhas para a serpentina
    if glow > 0:
        for k, x in enumerate((300, 540, 780)):
            A.arrow(ss, x, 510, x, lerp(510, 620, glow), HOT, w=24)
    ss.text((540, 1400), "AR FRIO", 64, "anton", fill=(200, 236, 255), stroke=7)
    ss.text((540, 470), "AR QUENTE DO QUARTO", 56, "anton", fill=(255, 170, 160), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.08, ease(clamp01(lt / max(1, ctx.dur)))), cy=900)


# ======================================================================= o calor vai lá pra fora
def out_bg():
    def mk():
        img = Image.new("RGBA", (W, H), (*WALL1, 255))
        sky = A.vgrad(560, H, [(0, SKYO0), (1, SKYO1)])
        img.alpha_composite(sky, (520, 0))
        ss = SS(W, H, s=1)
        # parede em corte (tijolos)
        ss.rect(440, 0, 540, H, (*BRICK, 255))
        for r in range(40):
            y = r * 50
            ss.line([(440, y), (540, y)], (*BRICK_D, 255), 5)
            x = 490 if r % 2 else 465
            ss.line([(x, y), (x, y + 50)], (*BRICK_D, 255), 5)
        # sol de fim de tarde
        ss.circle(900, 300, 120, fill=(255, 236, 170, 255))
        img.alpha_composite(ss.get())
        return img
    return cached("aedes_out", mk).copy()


def outdoor_unit(ss, cx, cy, s, t, hot=1.0):
    x0, y0, x1, y1 = cx - s * 0.6, cy - s * 0.45, cx + s * 0.6, cy + s * 0.45
    ss.rrect(x0, y0, x1, y1, s * 0.05, fill=(232, 232, 236), ink=INK, w=6)
    fx, fy, fr = cx - s * 0.12, cy, s * 0.34
    ss.circle(fx, fy, fr, fill=(60, 64, 76), ink=INK, w=5)
    for k in range(3):
        a = t * 14 + k * 2 * math.pi / 3
        ss.poly(A.ell_pts(fx + fr * 0.45 * math.cos(a), fy + fr * 0.45 * math.sin(a), fr * 0.48, fr * 0.16,
                          math.degrees(a), 20), fill=(150, 156, 170))
    ss.circle(fx, fy, fr * 0.14, fill=(200, 200, 210))
    for k in range(7):
        ss.line([(fx - fr, fy - fr + k * fr / 3), (fx + fr, fy - fr + k * fr / 3)], (40, 40, 48), 3)
    # compressor brilhando
    ss.rrect(cx + s * 0.28, cy - s * 0.2, cx + s * 0.52, cy + s * 0.38, 18, fill=A.mixc((150, 150, 160), HOT, 0.6 * hot),
             ink=INK, w=5)
    return (x0, y0, x1, y1)


def out(ctx, lt):
    tf = ctx.wt("fora"); tm = ctx.wt("motor")
    img = out_bg()
    ss = SS(W, H, s=2)
    split_unit(ss, 220, 480, 400, lt)
    # cano atravessando a parede
    pipe = [(380, 560), (470, 560), (470, 1180), (640, 1180)]
    ss.line(pipe, INK, 44); ss.line(pipe, (226, 160, 110), 32)
    run = ease(clamp01((lt - tf + 0.9) / 0.6))
    for k in range(12):
        u = (lt * 0.5 + k / 12) % 1
        if u > run: continue
        x, y = path_pt(pipe, u)
        ss.circle(x, y, 15, fill=HOT, ink=INK, w=3)
    hot = ease(clamp01((lt - tm + 0.3) / 0.5))
    box = outdoor_unit(ss, 820, 1230, 380, lt, hot)
    # ondas de calor saindo pra rua
    if hot > 0:
        for k in range(5):
            ph = (lt * 0.8 + k / 5) % 1
            x = lerp(900, 1100, ph)
            pts = [(x + 14 * math.sin(j * 1.3 + lt * 6), 1080 + j * 40) for j in range(8)]
            ss.line(pts, (*HOT, int(220 * hot * (1 - ph))), 12)
    # o mosquito voando atrás, pequeno
    mosquito(ss, lerp(240, 380, ease(clamp01(lt / ctx.dur))), 820, 130, lt, rot=-4)
    ss.text((780, 1560), "RUA", 90, "anton", fill=(255, 250, 230), stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.06, 1.0, ease(clamp01(lt / 1.5))), cy=1000, dx=3 * math.sin(lt * 2))


# ======================================================================= Visão do Bicho: calor a 70 cm
THERM = [(0.0, (20, 6, 40)), (0.35, (90, 20, 120)), (0.6, (220, 60, 60)), (0.8, (255, 150, 40)), (1.0, (255, 245, 170))]


def therm_col(v):
    v = clamp01(v)
    for (a, ca), (b, cb) in zip(THERM, THERM[1:]):
        if v <= b:
            return A.mixc(ca, cb, (v - a) / (b - a))
    return THERM[-1][1]


def sleeper_layer(lt):
    """pessoa dormindo de lado (cabeça no travesseiro, ombro, braço) em falsa cor de calor"""
    ss = SS(W, H, s=1)
    shapes = [(540, 1180, 420, 300, 0.25), (500, 1330, 330, 200, 0.55), (600, 930, 190, 210, 0.85),
              (620, 920, 120, 130, 1.0), (330, 1250, 160, 90, 0.75)]
    for x, y, rx, ry, v in shapes:
        ss.ellipse(x, y, rx, ry, fill=(*therm_col(v), 255))
    return ss.get().filter(ImageFilter.GaussianBlur(40))


def pov_antennae(ss, lt):
    for sgn in (-1, 1):
        sw = 10 * math.sin(lt * 3 + sgn)
        b = (540 + sgn * 120, H + 40); m = (540 + sgn * 260 + sw, 1500); tp = (540 + sgn * 330 + sw * 2, 1180)
        ss.line([b, m, tp], INK, 30); ss.line([b, m, tp], (64, 58, 78), 20)
        for u in (0.2, 0.4, 0.6, 0.8):
            px, py = lerp(m[0], tp[0], u), lerp(m[1], tp[1], u)
            ss.line([(px - 26, py + 6), (px + 26, py - 6)], (64, 58, 78), 6)
        # ponta que sente (acende)
        ss.circle(tp[0], tp[1], 22, fill=(255, 220, 90), ink=INK, w=4)
        ss.circle(tp[0], tp[1], 44 + 8 * math.sin(lt * 8), fill=(255, 220, 90, 90))


def vision(ctx, lt):
    tc = ctx.wt("calor"); ta = ctx.wt("antenas")
    on = ease(clamp01((lt - ta + 0.3) / 0.6))
    base = Image.new("RGBA", (W, H), (*therm_col(0.08), 255))
    sl = sleeper_layer(lt)
    dark = Image.new("RGBA", (W, H), (*therm_col(0.08), 255))
    dark.alpha_composite(sl)
    img = Image.blend(base, dark, 0.25 + 0.75 * on)
    ss = SS(W, H, s=2)
    # ondas de calor saindo da pessoa
    if on > 0:
        for k in range(5):
            ph = (lt * 0.7 + k / 5) % 1
            r = 120 + ph * 700
            ss.ellipse(600, 1000, r, r * 0.8, ink=(255, 190, 80, int(200 * (1 - ph) * on)), w=8)
    # régua de 70 cm do mosquito até a pessoa
    g = ease(clamp01((lt - tc + 0.1) / 0.4))
    if g > 0:
        ss.line([(540, 1640), (540, lerp(1640, 1180, g))], (255, 255, 255), 10)
        for k in range(8):
            y = 1640 - k * (460 / 7)
            if y >= lerp(1640, 1180, g): ss.line([(510, y), (570, y)], (255, 255, 255), 6)
        ss.text((760, 1420), "70 cm", int(lerp(60, 110, A.back(g))), "anton", fill=GOLD, stroke=8)
    pov_antennae(ss, lt)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.08, ease(clamp01(lt / max(1, ctx.dur)))), cy=1100, dy=6 * math.sin(lt * 9))


# ======================================================================= o ar gelado sua
def sweat(ctx, lt):
    ts = ctx.wt("sua"); tl = ctx.wt("litros")
    img = A.rgrad(1300, [(0, (200, 226, 246, 255)), (1, (120, 160, 210, 255))], W, H, 540, 700)
    ss = SS(W, H, s=2)
    # aletas da serpentina em macro (fundo de cima)
    for k in range(16):
        x = 20 + k * 68
        ss.rect(x, 200, x + 26, 860, (226, 236, 246))
        ss.line([(x, 200), (x, 860)], (150, 170, 200), 4)
    for r in range(3):
        y = 330 + r * 220
        ss.line([(-20, y), (W + 20, y)], INK, 60); ss.line([(-20, y), (W + 20, y)], COLD, 46)
        ss.line([(-20, y - 12), (W + 20, y - 12)], (200, 236, 255), 10)
    # gotas se formando e pingando
    on = clamp01((lt - ts + 0.4) / 0.4)
    rng = np.random.default_rng(5)
    for k in range(14):
        x = 60 + k * 72 + rng.uniform(-10, 10)
        ph = (lt * 0.7 + rng.uniform(0, 1)) % 1
        y = 880 + ph * ph * 700
        r = 16 + 10 * min(1, ph * 4)
        if on > 0:
            ss.poly(A.xf([(0, -1.6), (0.9, 0.1), (0.6, 0.85), (0, 1.0), (-0.6, 0.85), (-0.9, 0.1)], x, y, r),
                    fill=(170, 220, 255, int(240 * on)), ink=(*INK, int(200 * on)), w=3)
    # copo-medidor enchendo até 3 L
    lv = ease(clamp01((lt - ts) / max(0.6, tl - ts + 0.6)))
    x0, x1, y0, y1 = 340, 740, 1300, 1840
    ss.rrect(x0, y0, x1, y1, 30, fill=(255, 255, 255, 90), ink=INK, w=7)
    top = lerp(y1 - 20, y0 + 60, lv)
    ss.rrect(x0 + 12, top, x1 - 12, y1 - 12, 20, fill=(120, 200, 250, 220))
    for k in range(1, 4):
        y = lerp(y1 - 20, y0 + 60, k / 3)
        ss.line([(x1 - 80, y), (x1 - 12, y)], INK, 6)
        ss.text((x1 + 60, y), f"{k} L", 54, "anton", fill=GOLD if k == 3 else (255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.1, 1.0, ease(clamp01(lt / 1.4))), cy=1000)


# ======================================================================= berçário: água parada na bandeja
def larva_w(ss, x, y, s, t, k):
    sw = math.sin(t * 6 + k)
    pts = [(x + s * 0.5 * math.sin(sw + j * 0.7) * (j / 6), y + j * s * 0.25) for j in range(7)]
    ss.line(pts, INK, s * 0.18); ss.line(pts, (90, 80, 70), s * 0.12)
    ss.circle(pts[-1][0], pts[-1][1], s * 0.16, fill=(70, 60, 54), ink=INK, w=3)
    ss.line([pts[0], (pts[0][0] + s * 0.3, pts[0][1] - s * 0.3)], (90, 80, 70), s * 0.06)


def nursery_frame(lt, warn=0.0, tilt=0.0, water=1.0):
    img = A.vgrad(W, H, [(0, SKYO1), (0.45, SKYO0), (0.4501, (156, 150, 140)), (1, (112, 104, 96))])
    ss = SS(W, H, s=2)
    outdoor_unit(ss, 540, 520, 640, lt, 0.3)
    # mangueira do dreno pingando
    ss.line([(260, 760), (250, 980)], INK, 30); ss.line([(260, 760), (250, 980)], (230, 230, 230), 20)
    ph = (lt * 1.2) % 1
    ss.circle(250, lerp(1000, 1200, ph * ph), 14, fill=(170, 220, 255), ink=INK, w=3)
    # bandeja (perspectiva) inclinável
    P = lambda pts: A.xf(pts, 540, 1330, 1, tilt)
    ss.poly(P([(-420, -110), (420, -110), (380, 130), (-380, 130)]), fill=TRAY, ink=INK, w=8)
    if water > 0.02:
        ss.poly(P([(-390, -90 + 200 * (1 - water)), (390, -90 + 200 * (1 - water)), (360, 110), (-360, 110)]),
                fill=(*WATER, 235))
        for k in range(7):
            larva_w(ss, *P([(-300 + k * 100, -40 + 30 * (k % 2))])[0], 80, lt, k)
        for k in range(3):
            r = ((lt * 0.6 + k / 3) % 1)
            ss.ellipse(*P([(-150 + k * 150, 0)])[0], 40 + r * 120, 12 + r * 36, ink=(255, 255, 255, int(180 * (1 - r))), w=4)
    if warn > 0:
        ss.circle(540, 1330, 520 + 20 * math.sin(lt * 8), ink=(*HOT, int(255 * warn)), w=16)
    img.alpha_composite(ss.get())
    return img


def nursery(ctx, lt):
    tb = ctx.wt("berçário")
    w = ease(clamp01((lt - tb + 0.1) / 0.4))
    img = nursery_frame(lt, warn=w)
    ss = SS(W, H, s=2)
    # a fêmea chega e pousa na borda
    u = ease(clamp01(lt / 1.6))
    mosquito(ss, lerp(1180, 820, u), lerp(900, 1180, u), 200, lt, rot=-6, flap=u < 1)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.1, ease(clamp01(lt / max(1, ctx.dur)))), cy=1250)


# ======================================================================= loop: esvaziar → início
def calendar(ss, cx, cy, s, check):
    ss.rrect(cx - s, cy - s * 0.8, cx + s, cy + s * 0.8, 20, fill=(252, 250, 244), ink=INK, w=6)
    ss.rect(cx - s, cy - s * 0.8, cx + s, cy - s * 0.45, HOT)
    ss.text((cx, cy - s * 0.62), "TODA SEMANA", int(s * 0.22), "anton", fill=(255, 255, 255))
    for k in range(7):
        x = cx - s * 0.8 + k * s * 0.267; y = cy + s * 0.05
        ss.rrect(x - s * 0.1, y - s * 0.12, x + s * 0.1, y + s * 0.12, 6, fill=(236, 232, 224))
    if check > 0:
        x = cx - s * 0.8 + 6 * s * 0.267; y = cy + s * 0.05
        ss.line([(x - 30, y), (x - 6, y + 26), (x + 40 * check, y - 40 * check)], GREEN, 16)


def loop(ctx, lt):
    tse = ctx.wt("semana")
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - (ctx.dur - 1.1)) / 0.9))
    if k >= 1:
        return hook_cam(tr)
    pour = ease(clamp01(lt / 1.4))
    img = nursery_frame(lt, tilt=-18 * pour, water=1 - pour)
    ss = SS(W, H, s=2)
    # água caindo no ralo
    if 0.1 < pour < 0.98:
        for j in range(10):
            ss.circle(980 + 20 * math.sin(lt * 9 + j), 1400 + j * 40, 18, fill=(*WATER, 220))
    calendar(ss, 540, 1700 - 1000, 260, ease(clamp01((lt - tse + 0.2) / 0.5)))
    img.alpha_composite(ss.get())
    a = A.cam(img, zoom=1.04, cy=1100)
    if k <= 0:
        return a
    return Image.blend(a.convert("RGBA"), hook_cam(tr).convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    return world(0.4, with_mos=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 560)
    w, h = int(s * 1.75), int(s * 1.25)
    ss = SS(w, h, s=2)
    mosquito(ss, 0.8 * s, 0.45 * s, s, t=0.21, flap=False)
    return ss.get()
