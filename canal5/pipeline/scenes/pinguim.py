"""Dia 18A — "E se você fosse um pinguim-imperador?" (formato CURTO; paleta: crepúsculo polar, céu lilás → rosa-salmão
no horizonte, gelo branco-azulado com sombras lavanda, pinguim preto-azulado com barriga creme e mancha amarelo-ouro;
raio-X azul-noite com sangue quente em vermelho e frio em azul, ar das penas em verde; Visão do Bicho = mar
verde-petróleo, nítido × borrado).

Cenas: hook (câmera rasteira nos pés descalços no gelo, neve soprando de lado, termômetro em -40), inside (raio-X:
núcleo vermelho 37 °C × ar azul -40 °C), coat (close das penas com a camada de ar em verde), colder (câmera térmica:
o pinguim mais frio que o ar em volta), dive (o pinguim entra no mar), vision (tela dividida: você borrado × pinguim
nítido), feet (o pé no gelo com "?"), artery (raio-X da perna: artéria vermelha descendo colada na veia azul),
swap (o calor passa de um tubo para o outro antes do pé), cool (o pé frio, o calor voltando para o corpo), loop
(o pinguim se apoia nos calcanhares e levanta os dedos; volta ao quadro inicial).
Fatos: McCafferty et al. 2013 (Biol. Lett.); Hadden & Zhang 2023 (Vision); Sivak & Millodot 1977. Nada que ponha
animal em perigo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (92, 78, 150); SKY1 = (200, 150, 190); SKY2 = (250, 186, 160)
ICE = (226, 238, 250); ICE_D = (168, 182, 220); ICE_S = (140, 140, 200)
BLK = (26, 32, 48); BLK_L = (54, 64, 88); BELLY = (246, 240, 222); GOLD = (255, 196, 40); ORNG = (250, 140, 50)
FOOT = (52, 54, 66)
NAVY = (14, 22, 44); NAVY_L = (34, 48, 84)
RED = (235, 64, 56); BLUE = (80, 150, 255); GREEN = (90, 225, 150)
SEA0 = (40, 120, 130); SEA1 = (10, 52, 66)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= pinguim-imperador de lado (olhando p/ direita)
def penguin(ss, x, y, s, t=0.0, rot=0.0, toes=0.0, xray=0.0, flip=1, eye=1.0, feet=True):
    """(x, y) = calcanhar no chão; s = altura; rot = inclinação para trás (graus, + = para trás);
    toes = 0..1 (dedos levantados); xray = 0..1 (corpo translúcido)."""
    P = lambda pts: A.xf(pts, x, y, s, -rot * flip, flip)
    lw = max(2, s * 0.006)
    a = int(lerp(255, 120, xray))
    blk = (*A.mixc(BLK, NAVY_L, xray), a); bel = (*A.mixc(BELLY, (120, 150, 200), xray), a)
    ink = (200, 215, 240) if xray > 0.5 else INK
    br = 0.006 * math.sin(t * 2.4)
    # pés (atrás do corpo)
    if feet:
        tu = toes * 0.07
        for dx in (-0.02, 0.05):
            ss.poly(P([(dx - 0.05, -0.01), (dx + 0.02, -0.03), (dx + 0.15, -0.012 - tu), (dx + 0.16, 0.004 - tu),
                       (dx + 0.02, 0.008), (dx - 0.06, 0.006)]), fill=(*FOOT, a), ink=ink, w=lw)
            for k in range(3):
                cx, cy = P([(dx + 0.15 - k * 0.035, 0.0 - tu * (1 - k * 0.3))])[0]
                ss.circle(cx, cy, s * 0.008, fill=(20, 20, 26, a))
    # cauda
    ss.poly(P([(-0.16, -0.08), (-0.26, -0.01), (-0.22, 0.0), (-0.12, -0.05)]), fill=blk, ink=ink, w=lw)
    # corpo
    body = A.spline([(-0.17, -0.1), (-0.21, -0.35), (-0.18, -0.6), (-0.1, -0.78), (0.02, -0.84), (0.1, -0.74),
                     (0.17 + br, -0.5), (0.19 + br, -0.26), (0.14, -0.07), (0.02, -0.02), (-0.1, -0.03)], 8)
    ss.poly(P(body), fill=blk, ink=ink, w=lw)
    belly = A.spline([(0.0, -0.7), (0.1, -0.62), (0.16 + br, -0.44), (0.17 + br, -0.24), (0.12, -0.08),
                      (0.02, -0.04), (-0.04, -0.2), (-0.05, -0.45), (-0.03, -0.62)], 8)
    ss.poly(P(belly), fill=bel)
    # pescoço amarelo
    ss.poly(P(A.spline([(0.0, -0.76), (0.08, -0.72), (0.1, -0.62), (0.03, -0.6), (-0.01, -0.68)], 6)),
            fill=(*A.mixc(GOLD, (230, 220, 160), 0.15), a))
    # cabeça
    hx, hy = 0.03, -0.86
    ss.poly(P(A.ell_pts(hx, hy, 0.09, 0.085, 0, 30)), fill=blk, ink=ink, w=lw)
    ss.poly(P(A.spline([(-0.03, -0.83), (0.02, -0.8), (0.04, -0.75), (-0.02, -0.76), (-0.05, -0.8)], 6)),
            fill=(*GOLD, a))
    # bico
    ss.poly(P([(0.09, -0.885), (0.24, -0.84), (0.23, -0.83), (0.09, -0.845)]), fill=blk, ink=ink, w=lw)
    ss.line(P([(0.1, -0.85), (0.19, -0.84)]), (*ORNG, a), max(2, s * 0.009))
    # olho
    ex, ey = P([(0.06, -0.885)])[0]
    ss.circle(ex, ey, s * 0.016 * eye, fill=(240, 236, 220, a))
    ss.circle(ex + s * 0.003 * flip, ey, s * 0.011 * eye, fill=(10, 10, 14, a))
    ss.circle(ex + s * 0.006 * flip, ey - s * 0.005, s * 0.004 * eye, fill=(255, 255, 255, a))
    # nadadeira
    fl = 3 * math.sin(t * 1.7)
    ss.poly(P(A.spline([(-0.1, -0.6), (-0.05, -0.56), (-0.05, -0.32), (-0.1 + fl * 0.004, -0.2), (-0.15, -0.32),
                        (-0.15, -0.5)], 6)),
            fill=(*BLK_L, a), ink=ink, w=lw)
    return P


# ======================================================================= cenário
def ice_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.38, SKY1), (0.52, SKY2), (0.521, ICE_D), (0.62, ICE), (1, ICE)])
        ss = SS(W, H, s=1)
        # icebergs no horizonte
        ss.poly([(0, 1000), (120, 900), (220, 930), (330, 860), (420, 1000)], fill=(200, 196, 232, 255))
        ss.poly([(640, 1000), (760, 920), (880, 940), (1000, 880), (1080, 1000)], fill=(190, 184, 226, 255))
        # sol baixo
        ss.circle(800, 990, 70, fill=(255, 220, 180, 200))
        rng = np.random.default_rng(31)
        for k in range(60):   # rachaduras/sombras no gelo
            y = 1010 + (k / 60) ** 1.5 * 900
            x = rng.uniform(-100, W)
            ss.line([(x, y), (x + rng.uniform(80, 260), y + rng.uniform(-8, 8))], (*ICE_S, 120), 2 + k // 20)
        img.alpha_composite(ss.get())
        return img
    return cached("ice", mk).copy()


def blizzard(ss, t, n=70, seed=5, a=200, speed=520):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x0 = rng.uniform(0, W); y0 = rng.uniform(0, H); sp = speed * rng.uniform(0.7, 1.3)
        x = (x0 + sp * t) % (W + 200) - 100
        y = (y0 + 40 * t + 20 * math.sin(t * 2 + k)) % H
        r = rng.uniform(2, 6)
        ss.line([(x, y), (x - r * 5, y - r * 0.6)], (255, 255, 255, a), max(2, int(r)))


def thermo(ss, x, y, s, val, txt, col=BLUE):
    """termômetro: val 0..1 (altura do líquido)"""
    ss.rrect(x - s * 0.12, y - s, x + s * 0.12, y + s * 0.1, s * 0.12, fill=(240, 244, 255), ink=INK, w=5)
    ss.circle(x, y + s * 0.15, s * 0.2, fill=col, ink=INK, w=5)
    ss.rect(x - s * 0.06, y - s * 0.9 * val, x + s * 0.06, y + s * 0.1, (*col, 255))
    ss.text((x, y - s * 1.2), txt, int(s * 0.32), "anton", fill=(255, 255, 255), stroke=6)


def hook_frame(t, toes=0.0, rot=0.0):
    img = ice_bg()
    ss = SS(W, H, s=2)
    # pinguim gigante (câmera rasteira: só pés, barriga e bico lá em cima)
    sc = 1380 + 10 * t
    ss.ellipse(560, 1700, 360, 34, fill=(*ICE_S, 110))
    penguin(ss, 420, 1700, sc, t=t, rot=rot, toes=toes)
    blizzard(ss, t)
    thermo(ss, 920, 700, 240, 0.08, "-40 °C")
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.35)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.012 * math.sin(lt * 0.9), cy=1300, dx=6 * math.sin(lt * 1.3))


# ======================================================================= raio-X: núcleo quente
def xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, NAVY_L), (1, NAVY)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (44, 60, 100, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (44, 60, 100, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("xray", mk).copy()


def inside(ctx, lt):
    img = xray_bg()
    tg = ctx.wt("graus")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tg + 1.0) / 0.8))
    # ar frio em volta (azul)
    for k in range(5):
        f = ((lt * 0.4) + k / 5) % 1
        ss.circle(540, 1000, lerp(720, 520, f), ink=(*BLUE, int(150 * f)), w=6)
    penguin(ss, 470, 1500, 1180, t=lt, xray=1.0)
    # núcleo quente pulsando
    gl = A.glow(int(240 + 30 * math.sin(lt * 3) + 60 * u), RED, a=int(150 + 80 * u))
    img.alpha_composite(ss.get())
    img.alpha_composite(gl, (int(500 - gl.width / 2), int(920 - gl.height / 2)))
    s2 = SS(W, H, s=2)
    s2.text((500, 900), "37 °C", 110, "anton", fill=(255, 255, 255), stroke=8)
    s2.text((900, 520), "-40 °C", 74, "anton", fill=BLUE, stroke=6)
    s2.text((540, 1700), "QUENTE POR DENTRO", 64, "anton", fill=RED, stroke=6)
    img.alpha_composite(s2.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= penas = casaco de ar
def coat(ctx, lt):
    img = A.vgrad(W, H, [(0, (40, 46, 70)), (1, (20, 24, 40))])
    tc = ctx.wt("casaco")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tc + 1.2) / 0.8))
    # pele embaixo
    ss.rect(0, 1380, W, H, (240, 170, 160, 255))
    ss.line([(0, 1380), (W, 1380)], INK, 6)
    ss.text((540, 1560), "PELE", 60, "anton", fill=(255, 255, 255), stroke=6)
    # ar preso (verde) entre as penas
    ss.rect(0, 900, W, 1380, (*GREEN, int(110 * u)))
    for k in range(40):
        f = ((lt * 0.3) + k / 40) % 1
        x = (k * 97) % W + 10 * math.sin(lt * 2 + k)
        ss.circle(x, lerp(1360, 920, f), 9, fill=(*GREEN, int(200 * u)))
    # penas em camadas (escamas pretas curvas)
    for row in range(4):
        for col in range(9):
            x = col * 130 - 40 + (row % 2) * 65
            y = 820 + row * 40 - row * row * 6
            sw = 6 * math.sin(lt * 1.5 + col + row)
            ss.poly(A.spline([(x, y), (x + 70, y - 20 + sw), (x + 150, y + 30), (x + 120, y + 70), (x + 20, y + 60)], 5),
                    fill=BLK_L if row % 2 else BLK, ink=INK, w=3)
    # vento frio batendo de cima
    for k in range(6):
        f = ((lt * 0.8) + k / 6) % 1
        y = lerp(300, 780, f)
        A.arrow(ss, 120 + k * 150, y - 120, 120 + k * 150, y, BLUE, w=22)
    ss.text((540, 1320), "AR PRESO", 72, "anton", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.12, 1.02, ease(clamp01(lt / 1.2))), cy=1100)


# ======================================================================= câmera térmica: mais frio que o ar
def colder(ctx, lt):
    ta = ctx.wt("ar")
    base = ice_bg()
    ss = SS(W, H, s=2)
    penguin(ss, 470, 1640, 1300, t=lt)
    base.alpha_composite(ss.get())
    # falsa cor "ferro": ar em laranja, penas em roxo (mais frias), olho e pés amarelos
    g = np.asarray(base.convert("L"), np.float32) / 255.0
    lut = np.array([(30, 10, 70), (90, 20, 140), (200, 50, 110), (250, 130, 40), (255, 230, 120)], np.float32)
    v = np.clip(0.45 + 0.35 * (g - 0.5), 0, 1)   # o ar fica no meio da escala (laranja)
    # máscara do pinguim (escuro) vira roxo
    mask = SS(W, H, s=1)
    penguin(mask, 470, 1640, 1300, t=lt)
    m = np.asarray(mask.get().split()[3], np.float32) / 255.0
    u = ease(clamp01((lt - ta + 1.4) / 0.9))
    v = v * (1 - m) + m * lerp(0.55, 0.12, u)
    idx = v * (len(lut) - 1); i0 = np.floor(idx).astype(int).clip(0, len(lut) - 2); f = (idx - i0)[..., None]
    rgb = lut[i0] * (1 - f) + lut[i0 + 1] * f
    img = Image.fromarray(rgb.astype(np.uint8)).convert("RGBA")
    s2 = SS(W, H, s=2)
    # olho e pés quentes (amarelos)
    s2.circle(470 + 0.06 * 1300, 1640 - 0.885 * 1300, 22, fill=(255, 240, 150))
    s2.ellipse(560, 1640, 160, 24, fill=(255, 200, 90, 200))
    s2.text((820, 560), "AR", 80, "anton", fill=(255, 255, 255), stroke=7)
    s2.text((820, 650), "abaixo de zero", 50, "mont-Black", fill=(255, 210, 120), stroke=6)
    if u > 0.3:
        s2.text((300, 860), "PENAS", 76, "anton", fill=(255, 255, 255, int(255 * u)), stroke=7)
        s2.text((300, 945), "MAIS FRIAS", 64, "anton", fill=(200, 160, 255, int(255 * u)), stroke=6)
    # barra de escala térmica
    for k in range(20):
        c = lut[min(3, int(k / 19 * 4))]
        s2.rect(40, 1700 - (k + 1) * 22, 80, 1700 - k * 22, (*[int(x) for x in c], 255))
    img.alpha_composite(s2.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= mergulho
def sea_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY1), (0.18, SKY2), (0.181, SEA0), (1, SEA1)])
        ss = SS(W, H, s=1)
        for k in range(6):
            x = 80 + k * 180
            ss.poly([(x, 350), (x + 60, 350), (x + 240, 1900), (x + 140, 1900)], fill=(220, 255, 240, 22))
        # banquisa no alto
        ss.poly([(0, 300), (520, 300), (560, 360), (0, 380)], fill=(*ICE, 255))
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(2)))
        return img
    return cached("sea", mk).copy()


def fish(ss, x, y, s, t, col=(220, 230, 240)):
    w = math.sin(t * 9) * 0.1
    ss.poly(A.xf(A.ell_pts(0, 0, 0.5, 0.18, 0, 20), x, y, s), fill=col, ink=INK, w=3)
    ss.poly(A.xf([(-0.45, 0), (-0.75, -0.2 + w), (-0.75, 0.2 + w)], x, y, s), fill=col, ink=INK, w=3)
    ss.circle(*A.xf([(0.3, -0.04)], x, y, s)[0], s * 0.04, fill=INK)


def dive(ctx, lt):
    img = sea_bg()
    ss = SS(W, H, s=2)
    u = ease(clamp01(lt / max(0.8, ctx.dur * 0.9)))
    # bolhas
    rng = np.random.default_rng(8)
    for k in range(40):
        x = rng.uniform(100, 980); y0 = rng.uniform(400, 1900)
        y = (y0 - lt * 260) % 1600 + 360
        ss.circle(x + 8 * math.sin(lt * 3 + k), y, rng.uniform(5, 14), ink=(230, 255, 250, 180), w=3)
    # pinguim mergulhando de cabeça (gira 90° p/ baixo)
    px = lerp(380, 640, u); py = lerp(520, 1300, u)
    penguin(ss, px, py, 760, t=lt * 3, rot=-110, feet=True)
    for k in range(5):
        fish(ss, 760 + 40 * math.sin(lt + k) - k * 70, 1500 + k * 60, 110, lt + k)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.05 * u, cy=1000, rot=2 * math.sin(lt))


# ======================================================================= Visão do Bicho: nítido × borrado
def vision_world(t):
    img = A.vgrad(W, H, [(0, SEA0), (1, SEA1)])
    ss = SS(W, H, s=2)
    for k in range(9):
        fish(ss, 200 + (k * 150 + 40 * t) % 900, 700 + (k % 3) * 360 + 30 * math.sin(t + k), 150, t + k,
             col=(230, 236, 246) if k % 2 else (250, 200, 120))
    # krill
    rng = np.random.default_rng(4)
    for k in range(50):
        ss.circle(rng.uniform(0, W), (rng.uniform(300, 1800) - 30 * t) % 1600 + 300, 6, fill=(255, 140, 120))
    img.alpha_composite(ss.get())
    return img


def vision(ctx, lt):
    tn = ctx.wt("nítido")
    world = vision_world(lt)
    blur = world.filter(ImageFilter.GaussianBlur(22))
    blur = Image.blend(blur, Image.new("RGBA", (W, H), (*SEA1, 255)), 0.25)
    u = ease(clamp01((lt - tn + 0.9) / 0.6))
    split = int(lerp(W, W / 2, u))
    img = blur.copy()
    img.paste(world.crop((split, 0, W, H)), (split, 0))
    ss = SS(W, H, s=2)
    ss.line([(split, 0), (split, H)], (255, 255, 255), 8)
    ss.text((270, 1560), "VOCÊ", 72, "anton", fill=(255, 255, 255), stroke=7)
    ss.text((270, 1640), "borrado", 48, "mont-Black", fill=(200, 220, 230), stroke=5)
    if u > 0.2:
        ss.text((810, 1560), "EU", 72, "anton", fill=GOLD, stroke=7)
        ss.text((810, 1640), "nítido", 48, "mont-Black", fill=GOLD, stroke=5)
    # bico do pinguim na borda (POV)
    bob = 10 * math.sin(lt * 2)
    ss.poly([(1080, 1880 + bob), (760, 1830 + bob), (1080, 1760 + bob)], fill=BLK, ink=INK, w=5)
    ss.line([(1060, 1820 + bob), (840, 1822 + bob)], ORNG, 10)
    # córnea achatada (ícone)
    ss.circle(810, 1360, 70, fill=(240, 240, 250), ink=INK, w=5)
    ss.circle(820, 1360, 34, fill=(12, 12, 18))
    ss.line([(880, 1300), (884, 1420)], (140, 220, 255), 10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= o pé
def feet(ctx, lt):
    img = ice_bg()
    ss = SS(W, H, s=2)
    blizzard(ss, lt, n=40, a=160)
    # pé enorme no gelo, de perto (barriga de penas em cima, 3 dedos com unhas)
    ss.poly(A.spline([(-100, 300), (500, 260), (900, 520), (980, 900), (760, 1180), (200, 1260), (-100, 1200)], 6),
            fill=BLK, ink=INK, w=6)
    ss.poly(A.spline([(200, 520), (700, 560), (860, 900), (640, 1140), (220, 1180), (120, 900)], 6), fill=BELLY)
    for k, (tx, ty) in enumerate([(820, 1500), (940, 1430), (700, 1560)]):
        ss.poly([(160, 1300), (320, 1220), (tx, ty - 40), (tx + 40, ty), (tx, ty + 30), (260, 1520), (120, 1500)],
                fill=FOOT, ink=INK, w=6)
        for j in range(5):   # escamas
            jx = lerp(320, tx, j / 5); jy = lerp(1300, ty, j / 5)
            ss.line([(jx, jy - 30), (jx + 10, jy + 30)], (80, 84, 100), 4)
        ss.poly([(tx + 30, ty - 20), (tx + 110, ty + 10), (tx + 30, ty + 25)], fill=(20, 20, 26), ink=INK, w=3)
    # cristais de gelo crescendo
    for k in range(8):
        f = ((lt * 0.6) + k / 8) % 1
        x = 300 + k * 90
        ss.line([(x, 1540), (x + 20, 1540 - 60 * f)], (255, 255, 255, int(255 * (1 - f))), 5)
    ss.text((800, 760), "?", 260, "anton", fill=GOLD, stroke=10)
    ss.text((540, 1720), "PÉ PELADO", 80, "anton", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.14, 1.04, ease(clamp01(lt / 1.0))), cy=1400)


# ======================================================================= raio-X da perna: contracorrente
LEG = [(540, 300), (540, 700), (520, 1050), (540, 1400)]


def tubes(ss, lt, heat=1.0, show_swap=0.0, foot_cool=0.0):
    # contorno da perna e do pé
    ss.poly([(380, 240), (700, 240), (680, 1200), (720, 1420), (980, 1480), (980, 1560), (420, 1560), (380, 1200)],
            fill=(60, 80, 130, 140), ink=(200, 215, 240), w=5)
    # artéria (desce, esquerda) e veia (sobe, direita), coladas
    off = 34
    art = [(x - off, y) for x, y in LEG] + [(700, 1480), (940, 1500)]
    vei = [(x + off, y) for x, y in LEG] + [(700, 1530), (940, 1530)]
    # cor da artéria esfria descendo; veia esquenta subindo
    n = len(art) - 1
    for i in range(n):
        f = i / n
        ss.line([art[i], art[i + 1]], A.mixc(RED, BLUE, f * heat), 40)
        ss.line([vei[i], vei[i + 1]], A.mixc(RED, BLUE, f * heat), 40)
    # partículas: sangue descendo na artéria, subindo na veia
    for k in range(10):
        f = ((lt * 0.35) + k / 10) % 1
        pos = f * n; i = min(n - 1, int(pos)); g = pos - i
        ax = lerp(art[i][0], art[i + 1][0], g); ay = lerp(art[i][1], art[i + 1][1], g)
        ss.circle(ax, ay, 13, fill=A.mixc((255, 180, 170), (180, 210, 255), f * heat))
        fv = 1 - f; pos = fv * n; i = min(n - 1, int(pos)); g = pos - i
        vx = lerp(vei[i][0], vei[i + 1][0], g); vy = lerp(vei[i][1], vei[i + 1][1], g)
        ss.circle(vx, vy, 13, fill=A.mixc((255, 180, 170), (180, 210, 255), fv * heat))
    # setas de calor cruzando da artéria para a veia
    if show_swap > 0:
        for k in range(5):
            y = 420 + k * 200
            p = ((lt * 1.2) + k * 0.2) % 1
            A.arrow(ss, 470, y, 470 + 140 * p * show_swap + 1, y, (255, 120, 80), w=16)
    return art, vei


def artery(ctx, lt):
    img = xray_bg()
    tq = ctx.wt("quente"); tf = ctx.wt("frio")
    ss = SS(W, H, s=2)
    tubes(ss, lt, heat=ease(clamp01((lt - tq + 0.3) / 1.2)))
    ss.text((230, 520), "QUENTE", 56, "anton", fill=RED, stroke=6)
    ss.text((230, 590), "DESCE ↓", 44, "mont-Black", fill=(255, 255, 255), stroke=5)
    if lt > tf - 0.5:
        ss.text((860, 900), "FRIO", 56, "anton", fill=BLUE, stroke=6)
        ss.text((860, 970), "SOBE ↑", 44, "mont-Black", fill=(255, 255, 255), stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.06, lt / max(1, ctx.dur)), cy=900)


def swap(ctx, lt):
    img = xray_bg()
    tc = ctx.wt("calor")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tc + 0.4) / 0.6))
    tubes(ss, lt, heat=1.0, show_swap=u)
    ss.text((540, 1720), "TROCA DE CALOR", 74, "anton", fill=(255, 140, 90), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.0, ease(clamp01(lt / 1.0))), cy=900)


def cool(ctx, lt):
    img = ice_bg()
    tc = ctx.wt("corpo")
    ss = SS(W, H, s=2)
    penguin(ss, 420, 1700, 1400, t=lt)
    img.alpha_composite(ss.get())
    # meio raio-X: pé azul (gelado) e calor subindo de volta ao corpo
    s2 = SS(W, H, s=2)
    s2.ellipse(560, 1690, 220, 40, fill=(*BLUE, 150))
    u = ease(clamp01((lt - tc + 0.8) / 0.8))
    for k in range(4):
        f = ((lt * 0.7) + k / 4) % 1
        s2.circle(500, lerp(1600, 1050, f), 30, fill=(*RED, int(220 * (1 - f * 0.5))))
    gl = A.glow(int(180 + 120 * u), RED, a=int(100 + 100 * u))
    img.alpha_composite(gl, (int(470 - gl.width / 2), int(1060 - gl.height / 2)))
    s2.text((850, 1520), "PÉ GELADO", 54, "anton", fill=BLUE, stroke=6)
    s2.text((850, 1590), "mas vivo", 44, "mont-Black", fill=(255, 255, 255), stroke=5)
    s2.text((850, 760), "CALOR", 60, "anton", fill=RED, stroke=6)
    s2.text((850, 830), "FICA AQUI", 48, "mont-Black", fill=(255, 255, 255), stroke=5)
    img.alpha_composite(s2.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1100)


# ======================================================================= loop: calcanhares, dedos pra cima → início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    tl = ctx.wt("calcanhares")
    # inclina para trás e levanta os dedos, depois volta ao quadro inicial
    up = ease(clamp01((lt - tl + 0.5) / 0.7))
    down = easeio(clamp01((lt - (ctx.dur - 1.0)) / 0.9))
    k = up * (1 - down)
    img = hook_frame(tr, toes=k, rot=7 * k)
    if k > 0.3:
        ss = SS(W, H, s=2)
        A.arrow(ss, 720, 1690, 720, 1580, GOLD, w=26)
        ss.text((800, 1520), "DEDOS PRA CIMA", 58, "anton", fill=GOLD, stroke=6)
        img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.05 + 0.012 * math.sin(tr * 0.9), cy=1300, dx=6 * math.sin(tr * 1.3))


# ======================================================================= capa
def cover_bg(cv):
    img = ice_bg()
    ss = SS(W, H, s=2)
    blizzard(ss, 0.5, n=60)
    thermo(ss, 920, 560, 240, 0.08, "-40 °C")
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 1000)
    w, h = int(s * 0.62), int(s * 1.08)
    ss = SS(w, h, s=2)
    penguin(ss, w * 0.4, h * 0.97, s, t=0.6, eye=1.6)
    return ss.get()
