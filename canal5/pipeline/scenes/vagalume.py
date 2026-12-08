"""Dia 16A — "E se você fosse um vaga-lume?" (formato CURTO; paleta: noite de mato ameixa-escuro → vinho, capim
azul-ardósia em silhueta, vaga-lume preto-café com escudo laranja e mancha rosa, lanterna verde-limão; Visão do Bicho
= o mundo em cinza-azulado e só o verde-amarelo aceso (olho afinado na cor da própria luz); raio-X grafite com
oxigênio em verde-água e luz em verde-limão).

Cenas: hook (close lateral do vaga-lume numa folha de capim, a lanterna pulsando, outros piscas desfocados no fundo),
vision / vision2 (Visão do Bicho: curva do olho × cor da luz, depois o mato em cinza com só os piscas verdes nítidos),
chem (lanterna × lâmpada de fio quente), molecule (luciferina + O2 se juntando), cold (a enzima "tesoura" faz a reação
e sai o fóton; termômetro parado), valve (raio-X da lanterna: os tubinhos de ar com a porta fechada), flash (o gás abre
a porta, o O2 entra, a lanterna acende), code (pisca do macho, linha do tempo, resposta da fêmea 2 s depois), species
(3 ritmos diferentes em faixas), loop (a imitadora no capim; volta ao quadro inicial).
Fatos: Ando et al. 2008; Trimmer et al. 2001; Lloyd 1975; Cronin et al. 2000. Nada que ponha animal em perigo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (34, 18, 48); SKY1 = (70, 30, 64)
GRASS = (44, 62, 86); GRASS_D = (26, 36, 54)
BODY = (40, 30, 28); ELY = (58, 44, 36); ELY_L = (96, 76, 60)
SHIELD = (240, 140, 50); PINK = (232, 96, 120)
LIME = (196, 255, 70); LIME_D = (120, 190, 30)
GRAPH = (30, 34, 42); GRAPH_L = (52, 58, 70)
AQUA = (80, 230, 200)
RED = (235, 70, 60); BLUE = (80, 150, 255)
YEL = (255, 222, 40)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def pulse(t, per=2.4, on=0.5):
    """pisca do vaga-lume: sobe rápido, apaga devagar"""
    f = (t % per) / on
    if f > 1: return 0.0
    return math.sin(math.pi * f) ** 0.7


# ======================================================================= o vaga-lume (de lado, cabeça à esquerda)
def firefly(ss, x, y, s, t=0.0, glow=1.0, tilt=0.0, wings=0.0, flip=1, halo=1.0):
    P = lambda pts: A.xf(pts, x, y, s, tilt, flip)
    lw = max(2, s * 0.025)
    # patas
    for k, px in enumerate((-0.25, 0.0, 0.25)):
        ph = math.sin(t * 6 + k * 2) * 0.05
        ss.line(P([(px, 0.12), (px - 0.12 + ph, 0.32), (px - 0.2 + ph, 0.4)]), BODY, max(2, s * 0.03))
    # lanterna (ponta do abdome) com brilho
    gx, gy = P([(0.62, 0.05)])[0]
    if glow > 0.02 and halo > 0:
        for k in range(5):
            ss.circle(gx, gy, s * (0.35 + 0.35 * k) * (0.6 + 0.4 * glow), fill=(*LIME, int(70 * glow / (k + 1))))
    ss.poly(P(A.ell_pts(0.5, 0.06, 0.26, 0.16, 0, 30)), fill=A.mixc((150, 150, 110), LIME, glow), ink=INK, w=lw)
    for k in range(2):
        ss.line(P([(0.42 + k * 0.12, -0.08), (0.42 + k * 0.12, 0.2)]), A.mixc((120, 120, 90), LIME_D, glow), max(1, s * 0.012))
    # asa membranosa (quando voa)
    if wings > 0.01:
        a = math.sin(t * 40) * 0.5 + 0.5
        ss.poly(P([(-0.05, -0.12), (0.5, -0.5 - 0.3 * a * wings), (0.75, -0.25 * wings), (0.3, -0.05)]),
                fill=(220, 230, 255, 110), ink=(200, 210, 240, 160), w=max(1, s * 0.01))
    # élitro (asa dura)
    ss.poly(P(A.spline([(-0.12, -0.1), (0.2, -0.2), (0.5, -0.12), (0.42, 0.06), (0.0, 0.08), (-0.15, 0.02)], 8)),
            fill=ELY, ink=INK, w=lw)
    ss.line(P([(0.0, -0.12), (0.4, -0.12)]), ELY_L, max(2, s * 0.02))
    # escudo (pronoto) laranja com mancha rosa
    ss.poly(P(A.ell_pts(-0.2, -0.04, 0.14, 0.13, 0, 28)), fill=SHIELD, ink=INK, w=lw)
    ss.circle(*P([(-0.2, -0.06)])[0], s * 0.045, fill=PINK)
    ss.circle(*P([(-0.19, -0.08)])[0], s * 0.02, fill=INK)
    # cabeça escondida + olho grande
    ss.poly(P(A.ell_pts(-0.36, 0.02, 0.08, 0.08, 0, 20)), fill=BODY, ink=INK, w=lw)
    ex, ey = P([(-0.39, 0.0)])[0]
    ss.circle(ex, ey, s * 0.055, fill=(20, 16, 20))
    ss.circle(ex - s * 0.015 * flip, ey - s * 0.02, s * 0.02, fill=(255, 255, 255))
    # antenas
    for k, ln in enumerate((0.42, 0.36)):
        sw = math.sin(t * 2.3 + k) * 0.05
        ss.line(P([(-0.42, -0.04), (-0.6, -0.18 + sw), (-0.42 - ln, -0.26 + sw)]), BODY, max(2, s * 0.02))


# ======================================================================= mato à noite
def night_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.6, SKY1), (1, (40, 22, 40))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(16)
        for k in range(46):   # capim de fundo em silhueta
            x = rng.uniform(-40, W + 40); h = rng.uniform(500, 1100); bend = rng.uniform(-120, 120)
            ss.poly([(x - 14, H), (x + 14, H), (x + bend, H - h)], fill=(*A.mixc(GRASS_D, SKY1, 0.35), 255))
        img.alpha_composite(ss.get())
        return img.filter(ImageFilter.GaussianBlur(6))
    return cached("night", mk).copy()


BOKEH = [(140, 420, 0.0), (880, 300, 0.8), (760, 620, 1.6), (260, 820, 2.0), (960, 900, 0.4), (420, 230, 1.2),
         (620, 980, 2.2)]


def bokeh(ss, t, sharp=False, a=1.0):
    for k, (bx, by, ph) in enumerate(BOKEH):
        g = pulse(t + ph, per=2.0 + 0.3 * (k % 3))
        if g < 0.02: continue
        dx = 20 * math.sin(t * 0.4 + k); dy = 14 * math.cos(t * 0.5 + k)
        r = 34 if sharp else 46
        ss.circle(bx + dx, by + dy, r * 2.4, fill=(*LIME, int(50 * g * a)))
        ss.circle(bx + dx, by + dy, r, fill=(*LIME, int(200 * g * a)))


def blade(ss, x0, y0, x1, y1, w=60, col=GRASS):
    ss.poly([(x0 - w / 2, y0), (x0 + w / 2, y0), (x1 + 6, y1), (x1 - 6, y1)], fill=col, ink=INK, w=4)
    ss.line([(x0, y0), (x1, y1)], A.mixc(col, (255, 255, 255), 0.15), 3)


def hook_frame(t):
    img = night_bg()
    ss = SS(W, H, s=2)
    bokeh(ss, t)
    blade(ss, 300, H + 20, 820, 900, w=120)
    firefly(ss, 560 + 6 * math.sin(t * 0.8), 1080 + 4 * math.sin(t * 1.3), 560, t=t, glow=0.25 + 0.75 * pulse(t + 0.9),
            tilt=-24)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.06 + 0.015 * math.sin(lt * 0.9), cy=1050)


# ======================================================================= Visão do Bicho
def vision(ctx, lt):
    img = A.vgrad(W, H, [(0, (18, 18, 26)), (1, (8, 8, 14))])
    ss = SS(W, H, s=2)
    # espectro de cores + curva do olho com pico no verde-amarelo
    x0, x1, yb = 120, 960, 1300
    for i in range(84):
        u = i / 83
        hue = [(110, 60, 220), (40, 120, 255), (40, 220, 140), (196, 255, 70), (255, 200, 40), (240, 60, 50)]
        k = min(4, int(u * 5)); f = u * 5 - k
        ss.rect(x0 + i * 10, yb, x0 + i * 10 + 10, yb + 60, (*A.mixc(hue[k], hue[k + 1], f), 255))
    u = ease(clamp01(lt / max(0.8, ctx.dur * 0.7)))
    pts = []
    for i in range(int(84 * u) + 1):
        xx = i / 83
        pts.append((x0 + i * 10, yb - 20 - 620 * math.exp(-((xx - 0.6) / 0.11) ** 2)))
    if len(pts) > 1: ss.line(pts, (255, 255, 255), 12)
    # o pisca do próprio vaga-lume, em cima do pico
    g = pulse(lt + 0.2, per=1.6)
    ss.circle(x0 + 0.6 * 840, yb - 760, 60 + 30 * g, fill=(*LIME, int(120 + 120 * g)))
    ss.text((x0 + 0.6 * 840, yb - 880), "MINHA LUZ", 60, "anton", fill=LIME, stroke=6)
    ss.text((540, yb + 160), "o que o olho mais sente", 52, "mont-Black", fill=(255, 255, 255), stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur), cy=900)


def vision2(ctx, lt):
    base = night_bg()
    g = base.convert("L").convert("RGBA")   # mundo apagado, cinza-azulado
    g = Image.blend(g, Image.new("RGBA", (W, H), (96, 108, 130, 255)), 0.45)
    ss = SS(W, H, s=2)
    blade(ss, 240, H + 20, 700, 1000, w=110, col=(70, 76, 90))
    bokeh(ss, lt * 1.3, sharp=True)
    for k, (bx, by, ph) in enumerate(BOKEH):   # anéis de "mira" nos piscas
        gg = pulse(lt * 1.3 + ph, per=2.0 + 0.3 * (k % 3))
        if gg > 0.3: ss.circle(bx, by, 90, ink=(*LIME, int(220 * gg)), w=6)
    firefly(ss, 560, 1500, 300, t=lt, glow=0.3 + 0.7 * pulse(lt + 0.4, per=1.5), tilt=-20)
    g.alpha_composite(ss.get())
    return A.compound_eye(A.cam(g, zoom=1.05 + 0.05 * lt / max(1, ctx.dur)), cell=26, amount=0.55)


# ======================================================================= química × fio quente
def lab_bg():
    def mk():
        img = A.vgrad(W, H, [(0, GRAPH_L), (1, GRAPH)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 54): ss.line([(x, 0), (x, H)], (64, 70, 84, 255), 1)
        for y in range(0, H, 54): ss.line([(0, y), (W, y)], (64, 70, 84, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("lab", mk).copy()


def bulb(ss, x, y, r, heat):
    ss.circle(x, y, r * 2.2, fill=(255, 160, 60, int(60 * heat)))
    ss.circle(x, y, r, fill=(255, 240, 200, 160), ink=INK, w=5)
    pts = [(x - r * 0.4 + k * r * 0.1, y + (r * 0.12 if k % 2 else -r * 0.12)) for k in range(9)]
    ss.line(pts, (255, 120, 40), 8)
    ss.rrect(x - r * 0.4, y + r * 0.85, x + r * 0.4, y + r * 1.3, 8, fill=(160, 160, 170), ink=INK, w=4)


def thermo(ss, x, y, h, level, col):
    ss.rrect(x - 26, y - h, x + 26, y, 26, fill=(240, 240, 245), ink=INK, w=5)
    ss.circle(x, y, 46, fill=col, ink=INK, w=5)
    ss.rrect(x - 12, y - 30 - (h - 60) * level, x + 12, y, 10, fill=col)


def chem(ctx, lt):
    img = lab_bg()
    ss = SS(W, H, s=2)
    u = ease(clamp01(lt / 1.2))
    bulb(ss, 280, 820, 170, u)
    thermo(ss, 280, 1500, 360, 0.15 + 0.75 * u, RED)
    ss.text((280, 1640), "FIO QUENTE", 60, "anton", fill=(255, 160, 80), stroke=6)
    firefly(ss, 800, 820, 380, t=lt, glow=0.4 + 0.6 * pulse(lt, per=1.4), tilt=-10)
    thermo(ss, 800, 1500, 360, 0.15, BLUE)
    ss.text((800, 1640), "QUÍMICA", 60, "anton", fill=LIME, stroke=6)
    ss.line([(540, 560), (540, 1700)], (255, 255, 255, 90), 4)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1000)


def luciferin(ss, x, y, s, a=255):
    pts = A.xf([(-1, 0), (-0.5, -0.6), (0.2, -0.6), (0.6, 0), (0.2, 0.6), (-0.5, 0.6)], x, y, s)
    ss.poly(pts, fill=(250, 210, 90, a), ink=INK, w=5)
    pts2 = A.xf([(0.6, 0), (1.0, -0.5), (1.5, -0.3), (1.5, 0.3), (1.0, 0.5)], x, y, s)
    ss.poly(pts2, fill=(240, 180, 70, a), ink=INK, w=5)


def oxygen(ss, x, y, s):
    ss.circle(x - s * 0.45, y, s * 0.55, fill=AQUA, ink=INK, w=5)
    ss.circle(x + s * 0.45, y, s * 0.55, fill=AQUA, ink=INK, w=5)
    ss.text((x, y), "O₂", int(s * 0.7), "anton", fill=INK)


def molecule(ctx, lt):
    img = lab_bg()
    to = ctx.wt("oxigênio")
    ss = SS(W, H, s=2)
    luciferin(ss, 380, 760 + 10 * math.sin(lt * 2), 130)
    ss.text((400, 560), "LUCIFERINA", 58, "anton", fill=(250, 210, 90), stroke=6)
    u = ease(clamp01((lt - to + 0.8) / 0.9))
    ox = lerp(880, 720, u); oy = lerp(1500, 740, u)
    oxygen(ss, ox, oy, 110)
    ss.text((ox, oy - 120), "OXIGÊNIO", 48, "anton", fill=AQUA, stroke=5)
    if u > 0.95:
        ss.circle(600, 750, 260, ink=(*LIME, 200), w=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.04 * lt / max(1, ctx.dur), cy=760)


def cold(ctx, lt):
    img = lab_bg()
    tf = ctx.wt("fria")
    ss = SS(W, H, s=2)
    luciferin(ss, 420, 900, 110)
    oxygen(ss, 640, 900, 80)
    # enzima: "boca" em C que abraça as duas
    ang = 0.35 + 0.25 * math.sin(lt * 4)
    arc = A.ell_pts(520, 900, 330, 260, 0, 40, ang, 2 * math.pi - ang)
    ss.line(arc, (170, 120, 230), 50)
    ss.text((520, 560), "ENZIMA", 64, "anton", fill=(200, 160, 255), stroke=6)
    u = ease(clamp01((lt - tf + 1.0) / 0.8))
    if u > 0:   # sai o fóton
        for k in range(3):
            f = (lt * 1.2 + k / 3) % 1
            px = 850 + 260 * f; py = 900 - 120 * math.sin(f * 6)
            ss.circle(px, py, 40 * u, fill=(*LIME, int(230 * (1 - f) * u)))
        ss.circle(860, 900, 140 * u, fill=(*LIME, int(60 * u)))
    thermo(ss, 540, 1560, 300, 0.12, BLUE)
    ss.text((540, 1700), "QUASE SEM CALOR", 56, "anton", fill=(170, 210, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= raio-X da lanterna
def lantern_xray(ss, t, open_u, glow, cx=540, cy=960):
    ss.rrect(cx - 420, cy - 360, cx + 420, cy + 360, 120, fill=(40, 48, 60, 230), ink=(160, 170, 190), w=6)
    # células da lanterna
    for i in range(5):
        for j in range(3):
            x = cx - 300 + i * 150; y = cy - 160 + j * 160
            ss.circle(x, y, 62, fill=A.mixc((70, 80, 70), LIME, glow), ink=INK, w=3)
            if glow > 0.1: ss.circle(x, y, 100, fill=(*LIME, int(70 * glow)))
    # tubinho de ar vindo de cima com a "porta"
    ss.rect(cx - 30, cy - 700, cx + 30, cy - 360, (120, 210, 200, 255))
    door_y = cy - 420
    w = lerp(60, 6, open_u)
    ss.rect(cx - 70, door_y - 14, cx - 70 + (70 - w / 2), door_y + 14, (220, 225, 235, 255))
    ss.rect(cx + w / 2 + 0, door_y - 14, cx + 70, door_y + 14, (220, 225, 235, 255))
    if open_u < 0.2:
        ss.rect(cx - 70, door_y - 14, cx + 70, door_y + 14, (220, 225, 235, 255))
    # bolinhas de O2 descendo pelo tubo
    for k in range(7):
        f = (t * 0.9 + k / 7) % 1
        y = cy - 700 + f * 340
        if y > door_y and open_u < 0.3: y = door_y - 30 - k * 4
        ss.circle(cx, y, 18, fill=AQUA, ink=INK, w=2)
    if open_u > 0.3:
        for k in range(10):
            f = (t * 0.8 + k / 10) % 1
            a = k * 0.6
            ss.circle(cx + math.cos(a) * 340 * f, cy - 300 + f * 420, 14, fill=(*AQUA, int(255 * (1 - f))))


def valve(ctx, lt):
    img = A.vgrad(W, H, [(0, (34, 38, 48)), (1, (14, 16, 22))])
    ss = SS(W, H, s=2)
    lantern_xray(ss, lt, 0.0, 0.05, cy=1000)
    ss.text((540, 1600), "PORTA DO AR: FECHADA", 66, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.25, 1.03, ease(clamp01(lt / 1.2))), cy=900)


def flash(ctx, lt):
    img = A.vgrad(W, H, [(0, (34, 38, 48)), (1, (14, 16, 22))])
    tp = ctx.wt("passagem"); ta = ctx.wt("acendo")
    ss = SS(W, H, s=2)
    ou = ease(clamp01((lt - tp + 0.2) / 0.5))
    gl = ease(clamp01((lt - ta + 0.5) / 0.4))
    # o gás (óxido nítrico) chega pela lateral
    gx = lerp(-80, 470, ease(clamp01((lt - tp + 1.2) / 1.0)))
    for k in range(4):
        ss.circle(gx - k * 50, 680 + 14 * math.sin(lt * 5 + k), 22, fill=(255, 170, 230), ink=INK, w=2)
    ss.text((200, 600), "GÁS", 52, "anton", fill=(255, 170, 230), stroke=5)
    lantern_xray(ss, lt, ou, gl, cy=1100)
    img.alpha_composite(ss.get())
    if gl > 0.5:
        img.alpha_composite(Image.new("RGBA", (W, H), (*LIME, int(50 * gl))))
    return A.cam(img, zoom=1.03 + 0.04 * gl, cy=1000)


# ======================================================================= o código
def code(ctx, lt):
    img = night_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (10, 6, 16, 120)))
    tr = ctx.wt("responde"); td = ctx.wt("depois")
    ss = SS(W, H, s=2)
    gm = pulse(lt - 0.1, per=99, on=0.5)
    gf = pulse(lt - max(0.6, td - 0.3), per=99, on=0.5)
    firefly(ss, 300, 600, 300, t=lt, glow=0.2 + 0.8 * gm, wings=1.0, tilt=-6)
    ss.text((300, 800), "MACHO", 56, "anton", fill=(255, 255, 255), stroke=5)
    blade(ss, 760, H + 20, 820, 1060, w=80)
    firefly(ss, 800, 1120, 280, t=lt, glow=0.2 + 0.8 * gf, tilt=-70)
    ss.text((800, 1360), "FÊMEA", 56, "anton", fill=(255, 255, 255), stroke=5)
    # linha do tempo
    y = 1600
    ss.line([(120, y), (960, y)], (255, 255, 255), 6)
    u = clamp01(lt / max(1.0, td + 0.3))
    ss.circle(lerp(160, 920, u), y, 16, fill=YEL)
    ss.circle(160, y, 30, fill=LIME, ink=INK, w=3)
    if u > 0.95: ss.circle(920, y, 30, fill=LIME, ink=INK, w=3)
    ss.text((540, y + 80), "2 SEGUNDOS", 70, "anton", fill=YEL, stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1000)


def species(ctx, lt):
    img = night_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (10, 6, 16, 140)))
    ss = SS(W, H, s=2)
    pats = [("ESPÉCIE 1", [0.0, 2.0]), ("ESPÉCIE 2", [0.0, 0.35, 0.7, 2.0]), ("ESPÉCIE 3", [0.0, 0.25, 1.2, 1.45])]
    for r, (name, ons) in enumerate(pats):
        y = [660, 960, 1520][r]
        ss.text((540, y - 100), name, 52, "anton", fill=(255, 255, 255), stroke=5)
        ss.line([(120, y), (960, y)], (255, 255, 255, 80), 4)
        per = 2.6
        for o in ons:
            x = 160 + (o / per) * 760
            ph = (lt - o) % per
            g = 1.0 if ph < 0.18 else max(0.0, 1 - (ph - 0.18) * 4)
            ss.circle(x, y, 34, fill=A.mixc((70, 80, 60), LIME, g), ink=INK, w=3)
            if g > 0.1: ss.circle(x, y, 80, fill=(*LIME, int(90 * g)))
        hx = 160 + ((lt % per) / per) * 760
        ss.line([(hx, y - 60), (hx, y + 60)], (*YEL, 200), 5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03, cy=1000)


# ======================================================================= loop: a imitadora
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.7)))
    img = hook_frame(tr)
    if u < 0.98:
        ov = night_bg()
        ss = SS(W, H, s=2)
        tj = ctx.wt("janta")
        blade(ss, 820, H + 20, 760, 980, w=90)
        firefly(ss, 760, 1060, 360, t=lt, glow=0.2 + 0.8 * pulse(lt, per=1.1), tilt=-80, flip=-1)
        ss.text((760, 1360), "IMITADORA", 60, "anton", fill=RED, stroke=6)
        # um macho chegando
        mx = lerp(120, 560, ease(clamp01(lt / max(0.5, tj))))
        firefly(ss, mx, 700, 220, t=lt, glow=0.3 + 0.7 * pulse(lt + 0.5, per=1.1), wings=1.0)
        if lt > tj - 0.2:
            ss.circle(700, 900, 260, ink=(*RED, 220), w=12)
        ov.alpha_composite(ss.get())
        ov = A.vignette(ov, 0.4)
        img = Image.blend(ov, img, u)
    return A.cam(img, zoom=lerp(1.12, 1.06 + 0.015 * math.sin(tr * 0.9), u), cy=1050)


# ======================================================================= capa
def cover_bg(cv):
    img = night_bg()
    ss = SS(W, H, s=2)
    bokeh(ss, 0.3)
    blade(ss, 300, H + 20, 820, 900, w=120)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.62
    w, h = int(s * 1.7), int(s * 1.15)
    ss = SS(w, h, s=2)
    firefly(ss, w * 0.47, h * 0.42, s, t=1.0, glow=1.0, tilt=-8, halo=0)
    return ss.get()
