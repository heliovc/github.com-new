"""Dia 10A — "E se você fosse uma abelha vendo ultravioleta?" (formato CURTO; paleta: manhã de campo, céu azul-cobalto
claro, grama verde-folha, flor amarelo-limão com miolo laranja, abelha âmbar com listras chocolate; a Visão do Bicho
usa falsa cor ciano-gelo × índigo (o ultravioleta aparece como o "alvo" escuro no centro da flor).

Cenas: hook (tela dividida: a flor como você vê × como a abelha vê, abelha pairando com as asas batendo), flower (flor
amarela de cima, olho humano), vision (Visão do Bicho: varredura que troca a flor amarela pela flor com alvo; antenas
na borda), sun (prisma: a luz do sol abre em arco-íris e sobra uma faixa antes do violeta), eyes (olho humano com 3
sensores R/G/B), eyes2 (olho composto da abelha: o vermelho sai, entra o UV), petal (corte da pétala: o UV bate na
ponta e volta; no centro, a tinta engole), runway (pista de pouso: setas e luzes até a gota de néctar), loop (papoula
vermelha some e brilha em UV; volta para o quadro inicial).
Fatos: fotorreceptores UV/azul/verde da abelha (PMC4001241); guias de néctar UV (PMC5389994, PMC9441241).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (70, 130, 220); SKY1 = (170, 210, 250); GRASS = (70, 150, 60); GRASS_D = (40, 100, 40)
PET = (255, 222, 40); PET_D = (230, 170, 20); DISC = (230, 120, 20); DISC_D = (150, 70, 10)
BEE = (240, 170, 30); BEE_D = (70, 40, 20); WING = (230, 245, 255)
UV_BG0 = (20, 30, 70); UV_BG1 = (40, 90, 120); UV_HI = (200, 245, 255); UV_LO = (30, 20, 90); UV_MID = (90, 200, 230)
UVV = (170, 80, 255)  # cor convencional do "ultravioleta" nos diagramas
YEL = (255, 222, 40); RED = (230, 40, 50); POP = (220, 30, 40)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def field_bg():
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (0.56, (120, 190, 90)), (1, GRASS_D)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(3)
        for k in range(160):
            x = rng.uniform(0, W); y = rng.uniform(1100, H); L = rng.uniform(40, 140)
            ss.line([(x, y), (x + rng.uniform(-20, 20), y - L)], (*GRASS, 200), 5)
        for k in range(18):  # florzinhas ao longe
            x = rng.uniform(0, W); y = rng.uniform(1080, 1300)
            ss.circle(x, y, 10, fill=(255, 240, 120))
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(3))
    return cached("ab_bg", mk).copy()


def uv_bg():
    return cached("ab_uvbg", lambda: A.vgrad(W, H, [(0, UV_BG0), (0.55, UV_BG1), (1, (10, 40, 50))])).copy()


# ======================================================================= flor (de cima)
def draw_flower(ss, cx, cy, R, t=0.0, uv=0.0, n=14, rot=0.0, col=PET, disc=DISC):
    """uv=0: como você vê (amarela); uv=1: como a abelha vê (ponta clara, centro escuro = alvo)"""
    for k in range(n):
        a = math.radians(rot) + 2 * math.pi * k / n + 0.03 * math.sin(t * 2 + k)
        px, py = cx + math.cos(a) * R * 0.55, cy + math.sin(a) * R * 0.55
        c_out = A.mixc(col, UV_HI, uv); ink = A.mixc(PET_D, (120, 200, 230), uv)
        ss.oval(px, py, R * 0.5, R * 0.17, math.degrees(a), fill=c_out, ink=INK, w=4)
        if uv > 0:  # metade de dentro escura (absorve UV)
            ix, iy = cx + math.cos(a) * R * 0.33, cy + math.sin(a) * R * 0.33
            ss.oval(ix, iy, R * 0.28, R * 0.13, math.degrees(a), fill=(*UV_LO, int(255 * uv)))
        ss.line([(cx + math.cos(a) * R * 0.25, cy + math.sin(a) * R * 0.25),
                 (cx + math.cos(a) * R * 0.85, cy + math.sin(a) * R * 0.85)], (*ink, 120), 3)
    ss.circle(cx, cy, R * 0.26, fill=A.mixc(disc, (16, 10, 50), uv), ink=INK, w=5)
    rng = np.random.default_rng(7)
    for k in range(40):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, R * 0.22)
        ss.circle(cx + math.cos(a) * r, cy + math.sin(a) * r, R * 0.018, fill=A.mixc(DISC_D, (60, 40, 140), uv))


# ======================================================================= abelha (de lado)
def bee(ss, x, y, s, t=0.0, ang=0.0, flip=1, wing=1.0):
    """origem = tórax; s ~ comprimento do tórax; cabeça para a direita (flip=-1 → esquerda)"""
    def P(pts): return A.xf(pts, x, y, s, ang, flip)
    iw = max(2, s * 0.05)
    # asas (batem rápido)
    fl = math.sin(t * 2 * math.pi * 9) * wing
    for k, (dx, L) in enumerate(((-0.1, 1.5), (-0.4, 1.1))):
        a = math.radians(-70 - 35 * fl - k * 18)
        tip = (dx + math.cos(a) * L * (1 if flip > 0 else 1), -0.3 + math.sin(a) * L)
        pts = A.spline([(dx, -0.3), (dx + (tip[0] - dx) * 0.5 - 0.25, (tip[1] - 0.3) * 0.5), tip,
                        (dx + (tip[0] - dx) * 0.5 + 0.25, (tip[1] - 0.3) * 0.5 + 0.1)], n=6)
        ss.poly(P(pts), fill=(*WING, 150), ink=(90, 110, 140), w=iw * 0.6)
    # pernas
    for k in range(3):
        bx = -0.25 + k * 0.3
        ss.line(P([(bx, 0.35), (bx - 0.2, 0.75), (bx - 0.1, 1.05)]), BEE_D, max(2, s * 0.07))
    # abdômen listrado
    ab = A.ell_pts(-1.05, 0.1, 0.85, 0.6, 15)
    ss.poly(P(ab), fill=BEE, ink=INK, w=iw)
    for k in range(3):
        cx0 = -0.75 - k * 0.32
        band = A.ell_pts(cx0, 0.1 + k * 0.03, 0.1, 0.55 - k * 0.06, 15)
        ss.poly(P(band), fill=BEE_D)
    ss.poly(P([(-1.85, 0.25), (-2.15, 0.35), (-1.85, 0.4)]), fill=BEE_D)  # ferrão
    # tórax peludo
    ss.poly(P(A.ell_pts(0, 0, 0.5, 0.48, 0)), fill=(200, 140, 40), ink=INK, w=iw)
    for k in range(10):
        a = math.pi * 1.1 + k * 0.18
        ss.line(P([(0.45 * math.cos(a), 0.45 * math.sin(a)), (0.6 * math.cos(a), 0.6 * math.sin(a))]), (230, 190, 90), max(1, s * 0.03))
    # cabeça
    hx = 0.72
    ss.poly(P(A.ell_pts(hx, 0.05, 0.34, 0.4, 0)), fill=BEE_D, ink=INK, w=iw)
    # olho composto grande
    ex, ey = P([(hx + 0.08, -0.02)])[0]
    ss.oval(ex, ey, s * 0.2, s * 0.3, math.radians(ang), fill=(30, 20, 20), ink=(120, 90, 60), w=iw * 0.6)
    gx, gy = P([(hx + 0.02, -0.14)])[0]
    ss.circle(gx, gy, s * 0.07, fill=(255, 255, 255))
    # antenas
    for k, d in enumerate((0, 0.12)):
        wob = 0.08 * math.sin(t * 5 + k)
        ss.line(P([(hx + 0.15, -0.3), (hx + 0.35 + d, -0.85 + wob), (hx + 0.7 + d, -0.95 + wob)]), BEE_D, max(2, s * 0.05))


# ======================================================================= cena 1: gancho (tela dividida)
def hook_frame(t):
    left = field_bg()
    ss = SS(W, H, s=2)
    draw_flower(ss, 540, 1180, 560, t=t, uv=0.0, rot=t * 6)
    left.alpha_composite(ss.get())
    right = uv_bg()
    ss = SS(W, H, s=2)
    draw_flower(ss, 540, 1180, 560, t=t, uv=1.0, rot=t * 6)
    right.alpha_composite(ss.get())
    sx = int(540 + 40 * math.sin(t * 1.3))
    img = left.copy()
    img.paste(right.crop((sx, 0, W, H)), (sx, 0))
    ss = SS(W, H, s=2)
    ss.line([(sx, 0), (sx, H)], (255, 255, 255), 8)
    ss.text((sx - 230, 520), "VOCÊ", 80, "anton", fill=(255, 255, 255), stroke=8)
    ss.text((sx + 230, 520), "EU", 80, "anton", fill=UV_HI, stroke=8)
    bee(ss, 560 + 30 * math.sin(t * 2.1), 820 + 20 * math.sin(t * 3.3), 120, t=t, ang=6 * math.sin(t * 2), flip=-1)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.04 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.4), rot=0.5 * math.sin(lt * 0.6))


# ======================================================================= cena 2: flor amarela (você)
def flower(ctx, lt):
    img = field_bg()
    ss = SS(W, H, s=2)
    draw_flower(ss, 540, 1250, 620 + 40 * lt / max(1, ctx.dur), t=lt, uv=0.0, rot=-lt * 8)
    # olho humano no topo
    ex, ey = 540, 520
    ss.ellipse(ex, ey, 190, 100, fill=(250, 246, 240), ink=INK, w=6)
    ss.circle(ex + 20 * math.sin(lt), ey, 70, fill=(110, 80, 50)); ss.circle(ex + 20 * math.sin(lt), ey, 32, fill=(10, 10, 10))
    ss.circle(ex - 10, ey - 25, 14, fill=(255, 255, 255))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.03 * lt / max(1, ctx.dur))




# ======================================================================= cena 3: Visão do Bicho (varredura UV)
def vision(ctx, lt):
    u = ease(clamp01((lt - 0.15) / max(0.6, ctx.wt("alvo") + 0.3)))
    a = field_bg(); ss = SS(W, H, s=2); draw_flower(ss, 540, 1180, 600, t=lt, uv=0.0, rot=lt * 4); a.alpha_composite(ss.get())
    b = uv_bg(); ss = SS(W, H, s=2); draw_flower(ss, 540, 1180, 600, t=lt, uv=1.0, rot=lt * 4)
    # anéis do alvo pulsando
    ta = ctx.wt("alvo")
    if lt > ta - 0.1:
        for k in range(3):
            r = 120 + ((lt - ta) * 260 + k * 120) % 360
            ss.circle(540, 1180, r, ink=(*UV_HI, int(200 * (1 - r / 480))), w=6)
    b.alpha_composite(ss.get())
    b = A.compound_eye(b, cell=26, amount=0.35)
    y = int(H * (1 - u))
    img = a.copy(); img.paste(b.crop((0, y, W, H)), (0, y))
    ss = SS(W, H, s=2)
    if 0 < u < 1: ss.line([(0, y), (W, y)], UV_HI, 10)
    # antenas na borda (POV)
    for sx, k in ((-1, 0), (1, 1)):
        wob = 30 * math.sin(lt * 4 + k)
        ss.line([(540 + sx * 120, H + 40), (540 + sx * 260, 1620 + wob), (540 + sx * 420, 1480 + wob)], BEE_D, 26)
        ss.circle(540 + sx * 420, 1480 + wob, 20, fill=BEE_D)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.45)


# ======================================================================= cena 4: prisma — a cor escondida
SPEC = [(130, 60, 220), (40, 90, 255), (40, 200, 230), (60, 210, 90), (250, 230, 40), (250, 140, 30), (230, 40, 40)]


def sun(ctx, lt):
    img = A.vgrad(W, H, [(0, (16, 22, 48)), (1, (6, 8, 20))])
    ss = SS(W, H, s=2)
    # sol
    sxy = (230, 560)
    ss.circle(*sxy, 110, fill=(255, 220, 90))
    for j in range(12):
        a = j * math.pi / 6 + lt * 0.5
        ss.line([(sxy[0] + 140 * math.cos(a), sxy[1] + 140 * math.sin(a)), (sxy[0] + 190 * math.cos(a), sxy[1] + 190 * math.sin(a))], (255, 220, 90), 10)
    # feixe branco até o prisma
    px, py = 540, 1000
    ss.poly([(sxy[0] + 60, sxy[1] + 60), (sxy[0] + 100, sxy[1] + 30), (px, py - 20), (px - 20, py + 10)], fill=(255, 255, 255, 200))
    ss.poly([(px, py - 200), (px - 200, py + 160), (px + 200, py + 160)], fill=(200, 230, 255, 70), ink=(230, 240, 255), w=6)
    # leque
    u = ease(clamp01(lt / 0.8))
    x0, x1 = 80, 1000
    yy = 1700
    n = len(SPEC)
    for k, c in enumerate(SPEC):
        xa = lerp(x0 + 240, x1, k / n); xb = lerp(x0 + 240, x1, (k + 1) / n)
        ss.poly([(px + 30, py + 60), (px + 50, py + 70), (lerp(px, xb, u), lerp(py, yy, u)), (lerp(px, xa, u), lerp(py, yy, u))], fill=(*c, 210))
    # faixa UV (antes do violeta)
    v = ease(clamp01((lt - ctx.wt("ultravioleta") + 0.2) / 0.6))
    if v > 0:
        xa, xb = x0, x0 + 240
        ss.poly([(px + 20, py + 60), (px + 30, py + 60), (lerp(px, xb, v), lerp(py, yy, v)), (lerp(px, xa, v), lerp(py, yy, v))], fill=(*UVV, int(140 * v)))
        for k in range(int(8 * v)):
            xx = xa + 20 + k * 28
            ss.line([(xx, yy - 80), (xx + 14, yy - 10)], (255, 255, 255, 160), 5)
        ss.text(((xa + xb) / 2, yy + 80), "UV", 80, "anton", fill=UV_HI, stroke=7)
    ss.text((640, yy + 80), "o que você vê", 50, "mont-Black", fill=(255, 255, 255))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 5: seu olho, 3 sensores
def sensor_dots(ss, cx, cy, cols, lit, labels, r=110):
    for k, (c, l, lb) in enumerate(zip(cols, lit, labels)):
        x = cx + (k - 1) * 300
        if l > 0: ss.circle(x, cy, r * 1.5, fill=(*c, int(90 * l)))
        ss.circle(x, cy, r, fill=A.mixc((40, 40, 50), c, 0.25 + 0.75 * l), ink=(255, 255, 255), w=6)
        ss.text((x, cy + r + 70), lb, 46, "mont-Black", fill=(255, 255, 255))


def eyes(ctx, lt):
    img = A.vgrad(W, H, [(0, (40, 30, 40)), (1, (16, 12, 18))])
    ss = SS(W, H, s=2)
    ex, ey = 540, 700
    ss.ellipse(ex, ey, 360, 190, fill=(250, 246, 240), ink=INK, w=8)
    ss.circle(ex, ey, 140, fill=(90, 130, 70)); ss.circle(ex, ey, 62, fill=(10, 10, 10)); ss.circle(ex - 40, ey - 50, 24, fill=(255, 255, 255))
    lit = [clamp01((lt - ctx.wt(w) + 0.1) / 0.2) for w in ("vermelho", "verde", "azul")]
    sensor_dots(ss, 540, 1350, [RED, (60, 210, 90), (40, 110, 255)], lit, ["vermelho", "verde", "azul"])
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.02 * math.sin(lt * 2))


# ======================================================================= cena 6: o olho da abelha troca o vermelho pelo UV
def eye_hex(ss, cx, cy, rx, ry, t):
    ss.ellipse(cx, cy, rx, ry, fill=(40, 26, 20), ink=(150, 110, 60), w=8)
    R = 34
    for j in range(-12, 13):
        for i in range(-8, 9):
            x = cx + i * R * 1.5; y = cy + j * R * 1.73 + (i % 2) * R * 0.87
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 > 0.85: continue
            sh = 0.5 + 0.5 * math.sin(t * 3 + i * 0.7 + j * 0.4)
            ss.poly([(x + R * 0.9 * math.cos(a), y + R * 0.9 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]],
                    fill=A.mixc((70, 45, 30), (140, 100, 60), sh), ink=(20, 12, 10), w=2)


def eyes2(ctx, lt):
    img = A.vgrad(W, H, [(0, (30, 26, 60)), (1, (10, 8, 24))])
    ss = SS(W, H, s=2)
    eye_hex(ss, 540, 650, 300, 380, lt)
    tt = ctx.wt("troca")
    tu = ctx.wt("ultravioleta")
    out = ease(clamp01((lt - tt) / 0.6))
    inn = ease(clamp01((lt - tu + 0.2) / 0.5))
    cy = 1380
    # vermelho saindo
    rx = 240 - out * 600; ry = cy - out * 300
    if out < 1:
        ss.circle(rx, ry, 110, fill=RED, ink=(255, 255, 255), w=6)
        if out > 0.2:
            ss.line([(rx - 80, ry - 80), (rx + 80, ry + 80)], (255, 255, 255), 14)
            ss.line([(rx - 80, ry + 80), (rx + 80, ry - 80)], (255, 255, 255), 14)
    ss.text((240, cy + 180), "vermelho" if out < 0.5 else "", 46, "mont-Black", fill=(255, 255, 255))
    # UV entrando
    if inn > 0:
        ux = lerp(-200, 240, inn)
        ss.circle(ux, cy, 165, fill=(*UVV, 90)); ss.circle(ux, cy, 110, fill=UVV, ink=(255, 255, 255), w=6)
        ss.text((ux, cy), "UV", 70, "anton", fill=(255, 255, 255), stroke=6)
        ss.text((ux, cy + 180), "ultravioleta", 46, "mont-Black", fill=UV_HI)
    for k, (c, lb) in enumerate((((40, 110, 255), "azul"), ((60, 210, 90), "verde"))):
        x = 540 + k * 300
        ss.circle(x, cy, 110, fill=c, ink=(255, 255, 255), w=6)
        ss.text((x, cy + 180), lb, 46, "mont-Black", fill=(255, 255, 255))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 7: a tinta que engole UV (corte da pétala)
def petal(ctx, lt):
    img = A.vgrad(W, H, [(0, (230, 240, 250)), (1, (190, 210, 235))])
    ss = SS(W, H, s=2)
    # pétala grande na horizontal: centro à esquerda, ponta à direita
    pts = A.spline([(60, 1250), (400, 1080), (900, 1120), (1060, 1250), (900, 1380), (400, 1420)], n=10)
    ss.poly(pts, fill=PET, ink=INK, w=8)
    ti = ctx.wt("tinta")
    v = ease(clamp01((lt - ti + 0.1) / 0.8))
    if v > 0:  # tinta escura invadindo a base
        cut = lerp(60, 520, v)
        base = [p for p in pts if p[0] <= cut] + [(cut, 1250)]
        if len(base) >= 3:
            ss.poly(A.spline([(60, 1250), (min(cut, 400), 1090), (cut, 1250), (min(cut, 400), 1410)], n=8), fill=(*UV_LO, 230))
        for k in range(4):
            yy = (lt * 300 + k * 120) % 500
            ss.circle(lerp(80, cut, 0.5) + 40 * math.sin(k), 700 + yy * 0.6, 22, fill=(*UV_LO, 200))
    ss.text((260, 1560), "centro", 54, "mont-Black", fill=INK)
    ss.text((860, 1560), "ponta", 54, "mont-Black", fill=INK)
    # raios UV descendo: na ponta voltam, no centro somem
    for k in range(6):
        x = 140 + k * 160
        ph = (lt * 0.9 + k * 0.17) % 1
        y = lerp(300, 1180, min(1, ph * 1.5))
        absorbed = x < 520 and v > 0.5
        if ph < 0.66:
            ss.line([(x, y - 140), (x, y)], (*UVV, 230), 12)
        elif not absorbed:
            yb = lerp(1180, 300, (ph - 0.66) / 0.34)
            ss.line([(x, yb), (x + 60, yb - 140)], (*UVV, 230), 12)
        else:
            ss.circle(x, 1200, 30 * (1 - (ph - 0.66) / 0.34), fill=(*UVV, 160))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03, dx=-10 * lt)


# ======================================================================= cena 8: pista de pouso até o néctar
def runway(ctx, lt):
    img = uv_bg()
    ss = SS(W, H, s=2)
    draw_flower(ss, 540, 1150, 760, t=lt, uv=1.0, rot=10)
    # setas de pouso convergindo para o centro
    for k in range(10):
        a = 2 * math.pi * k / 10 + 0.1
        ph = (lt * 1.2 + k * 0.1) % 1
        r = lerp(620, 230, ph)
        ss.circle(540 + math.cos(a) * r, 1150 + math.sin(a) * r, 16, fill=(*UV_HI, int(255 * (1 - ph))))
    tn = ctx.wt("néctar")
    g = ease(clamp01((lt - tn + 0.2) / 0.4))
    if g > 0:
        ss.circle(540, 1150, 120 * g, fill=(*YEL, 90)); ss.circle(540, 1150, 60 * g, fill=(255, 240, 160), ink=INK, w=5)
    # abelha descendo para o centro
    u = easeio(clamp01(lt / max(0.5, ctx.dur)))
    bee(ss, lerp(900, 600, u), lerp(420, 960, u), lerp(80, 150, u), t=lt, ang=20, flip=-1)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.12 * u, cy=1150)


# ======================================================================= cena 9: a papoula → loop
def poppy(ss, cx, cy, R, t, uv=0.0):
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2 + 0.03 * math.sin(t * 2 + k)
        c = A.mixc(POP, UVV, uv)
        ss.poly(A.ell_pts(cx + math.cos(a) * R * 0.45, cy + math.sin(a) * R * 0.45, R * 0.6, R * 0.52, math.degrees(a)),
                fill=c, ink=INK, w=5)
    if uv > 0:
        ss.circle(cx, cy, R * 1.25, fill=(*UVV, int(70 * uv)))
    ss.circle(cx, cy, R * 0.22, fill=(30, 30, 40), ink=INK, w=4)
    for k in range(10):
        a = k * math.pi / 5
        ss.line([(cx, cy), (cx + math.cos(a) * R * 0.2, cy + math.sin(a) * R * 0.2)], (200, 200, 220), 4)


def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.55) / (ctx.dur * 0.4)))
    base = hook_frame(tr)
    if k < 1:
        ts = ctx.wt("some")
        u = ease(clamp01((lt - ts + 0.1) / 0.6))
        bg = Image.blend(field_bg(), uv_bg(), u)
        ss = SS(W, H, s=2)
        poppy(ss, 540, 1150, 420, lt, uv=u)
        bg.alpha_composite(ss.get())
        img = Image.blend(bg, base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.02, 1.04 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.4) * k,
                 rot=0.5 * math.sin(tr * 0.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = field_bg()
    ss = SS(W, H, s=2)
    draw_flower(ss, 540, 1300, 640, t=0.3, uv=0.0, rot=5)
    img.alpha_composite(ss.get())
    right = uv_bg(); ss = SS(W, H, s=2); draw_flower(ss, 540, 1300, 640, t=0.3, uv=1.0, rot=5); right.alpha_composite(ss.get())
    img.paste(right.crop((540, 0, W, H)), (540, 0))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.26
    ss = SS(int(s * 5.2), int(s * 4.2), s=2)
    bee(ss, s * 2.9, s * 2.2, s, t=0.02, flip=1, wing=0.6)
    return ss.get()
