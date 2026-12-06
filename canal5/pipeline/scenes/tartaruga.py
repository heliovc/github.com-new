"""Dia 14A — "E se você fosse uma tartaruga marinha sem mapa?" (formato CURTO; paleta: praia de lua cheia, areia
lavanda-prateada, mar índigo com espuma branca, filhote de tartaruga-cabeçuda castanho-oliva com barriga creme;
Visão do Bicho = campo magnético em linhas magenta-rosa sobre o breu azul-noite; mapa do Atlântico em azul-petróleo).

Cenas: hook (rente à areia: o filhote correndo para o mar sob a lua, a seta do giro do Atlântico no céu), egg (corte
do ninho na areia: ovos e o filhote saindo), vision (Visão do Bicho: a Terra com as linhas do campo magnético, o
filhote sentindo), angle (2 lugares do mar, 2 bússolas de inclinação com ângulo e força diferentes), address (mapa:
linhas de força × linhas de ângulo se cruzam = endereço; seta "vira"), memory (a praia de nascença ganha um selo com
a assinatura magnética), back (a tartaruga adulta voltando à mesma praia, contador 20+ anos), fridge (ímã de
geladeira × campo da Terra, 100×), loop (volta ao filhote na praia: os filhotes dela).
Fatos: Lohmann et al. (2001, 2011, 2012); Brothers & Lohmann (2015, 2018); campo da Terra 25–65 µT × ímã de
geladeira ~5 mT. Nada que ponha animal em perigo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (18, 20, 58); SKY1 = (66, 62, 128)
SEA = (34, 44, 110); SEA_D = (18, 24, 70); FOAM = (236, 240, 255)
SAND = (178, 166, 196); SAND_D = (128, 116, 150); SAND_L = (214, 206, 228)
MOON = (255, 248, 222)
SHELL = (118, 92, 52); SHELL_D = (78, 58, 32); SHELL_L = (170, 140, 86)
SKIN = (96, 84, 62); BELLY = (232, 220, 186)
MAG = (255, 80, 190); MAG_L = (255, 180, 230)
NIGHT = (10, 12, 36)
OCEAN = (26, 70, 100); LAND = (60, 120, 92)
YEL = (255, 222, 40)
HOR = 980   # linha do mar na cena da praia
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= a tartaruga (de lado, cabeça à direita)
def turtle(ss, x, y, s, t=0.0, crawl=1.0, ang=0.0, adult=False, eye=1.0, alpha=255):
    """origem = centro do casco; s = meio comprimento do casco. crawl = amplitude da remada das nadadeiras"""
    a = alpha
    P = lambda pts: A.xf(pts, x, y, s, ang)
    sw = math.sin(t * 7.0) * crawl
    # nadadeira de trás (atrás do corpo)
    fr = [(-0.55, 0.15), (-0.95 - 0.12 * sw, 0.38 + 0.1 * sw), (-1.05 - 0.1 * sw, 0.55), (-0.62, 0.38)]
    ss.poly(P(A.spline(fr, 6)), fill=(*SKIN, a), ink=(*INK, a), w=max(2, s * 0.025))
    # nadadeira da frente (grande, remando)
    ff = [(0.35, 0.18), (0.62 + 0.25 * sw, 0.55 + 0.08 * sw), (0.48 + 0.35 * sw, 0.95 - 0.05 * sw),
          (0.32 + 0.2 * sw, 0.85), (0.12, 0.4)]
    ss.poly(P(A.spline(ff, 6)), fill=(*SKIN, a), ink=(*INK, a), w=max(2, s * 0.025))
    # cabeça
    hx, hy = 1.12, -0.02 + 0.03 * math.sin(t * 7.0) * crawl
    head = [(0.78, -0.18), (1.05, -0.32), (1.32, -0.26), (1.45, -0.06), (1.36, 0.12), (1.06, 0.18), (0.8, 0.16)]
    head = [(px, py + hy) for px, py in head]
    ss.poly(P(A.spline(head, 6)), fill=(*SKIN, a), ink=(*INK, a), w=max(2, s * 0.025))
    # barriga (plastrão)
    belly = A.ell_pts(0, 0.12, 0.95, 0.2, 0, 30, 0, math.pi)
    ss.poly(P(belly + [(-0.95, 0.12)]), fill=(*BELLY, a), ink=(*INK, a), w=max(2, s * 0.02))
    # casco (meia elipse)
    dome = A.ell_pts(0, 0.12, 1.0, 0.72 if not adult else 0.6, 0, 36, math.pi, 2 * math.pi)
    ss.poly(P(dome + [(1.0, 0.12)]), fill=(*SHELL, a), ink=(*INK, a), w=max(2, s * 0.03))
    # placas do casco
    for k, cx in enumerate((-0.55, 0.0, 0.55)):
        pts = A.ell_pts(cx, -0.22, 0.26, 0.22, 0, 6)
        ss.poly(P(pts), fill=(*SHELL_L, a), ink=(*SHELL_D, a), w=max(1, s * 0.015))
    ss.line(P([(-0.95, 0.06), (0.95, 0.06)]), (*SHELL_D, a), max(2, s * 0.03))
    # olho (grande e expressivo)
    ex, ey = P([(1.2, -0.12 + hy)])[0]
    r = s * 0.1 * eye
    ss.circle(ex, ey, r, fill=(20, 16, 24, a))
    ss.circle(ex + r * 0.35, ey - r * 0.35, r * 0.38, fill=(255, 255, 255, a))
    # boquinha
    ss.line(P([(1.3, 0.05 + hy), (1.42, 0.0 + hy)]), (*INK, a), max(1, s * 0.018))


# ======================================================================= praia de lua
def beach_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.36, SKY1), (HOR / H - 0.08, SEA_D), (HOR / H, SEA),
                             (HOR / H + 0.0001, SAND_D), (1, SAND)])
        A.paste_c(img, A.glow(260, MOON, 120), 780, 360)
        ss = SS(W, H, s=2)
        ss.circle(780, 360, 110, fill=MOON)
        ss.circle(740, 330, 22, fill=(236, 226, 196)); ss.circle(810, 400, 14, fill=(236, 226, 196))
        rng = np.random.default_rng(4)
        for k in range(70):
            ss.circle(rng.uniform(0, W), rng.uniform(0, 600), rng.uniform(1.5, 4), fill=(255, 255, 255, 200))
        # reflexo da lua no mar
        for k in range(10):
            y = 700 + k * 26
            ss.rect(780 - 120 + k * 6, y, 780 + 120 - k * 6, y + 8, (255, 250, 220, 150 - k * 10))
        img.alpha_composite(ss.get())
        ss = SS(W, H, s=1)
        for k in range(260):  # grãos de areia
            ss.circle(rng.uniform(0, W), rng.uniform(HOR + 40, H), rng.uniform(2, 5), fill=(*SAND_L, 130))
        img.alpha_composite(ss.get())
        return img
    return cached("beach", mk).copy()


def waves(img, t, y0=HOR):
    ss = SS(W, H, s=2)
    for k in range(3):
        ph = (t * 0.35 + k / 3) % 1
        yy = y0 - 10 + 70 * ph
        pts = [(x, yy + 10 * math.sin(x / 70 + t * 2 + k)) for x in range(-20, W + 40, 40)]
        ss.line(pts, (*FOAM, int(230 * (1 - ph))), 10)
    img.alpha_composite(ss.get())


def tracks(ss, x0, y0, x1, y1, n=12):
    for k in range(n):
        u = k / n
        x, y = lerp(x0, x1, u), lerp(y0, y1, u)
        for j in (-1, 1):
            ss.ellipse(x + j * 18, y + j * 26 * ((k % 2) * 2 - 1) * 0.3, 10, 6, fill=(*SAND_D, 200))


def hook_frame(t):
    img = beach_bg()
    waves(img, t)
    ss = SS(W, H, s=2)
    # seta tracejada do giro do Atlântico no céu
    pts = A.ell_pts(540, 470, 360, 180, -8, 60, math.pi * 0.95, math.pi * 2.75)
    m = len(pts)
    for i in range(0, m - 1, 2):
        if (i // 2 + int(t * 6)) % 3 == 0: continue
        ss.line([pts[i], pts[i + 1]], (*MAG_L, 220), 10)
    A.arrow(ss, pts[-2][0], pts[-2][1], pts[-1][0] + 20, pts[-1][1] + 6, (*MAG_L, 240), w=16)
    tracks(ss, 40, 1820, 420, 1560)
    # outros filhotes lá longe
    for k, (x, y) in enumerate([(220, 1120), (900, 1080), (640, 1040)]):
        turtle(ss, x + 30 * ((t * 0.4 + k * 0.3) % 1), y, 34, t=t + k, ang=-8)
    turtle(ss, 560 + 40 * math.sin(t * 0.6), 1500 - 10 * abs(math.sin(t * 7)), 260, t=t, ang=-10)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.38)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.06 + 0.015 * math.sin(lt * 0.8), dx=8 * math.sin(lt * 0.5))


# ======================================================================= cena 2: saindo do ovo
def egg(ctx, lt):
    img = A.vgrad(W, H, [(0, SKY0), (0.28, SKY1), (0.2801, SAND), (0.33, SAND_D), (1, (70, 58, 86))])
    ss = SS(W, H, s=2)
    A.paste_c(img, A.glow(180, MOON, 90), 860, 200)
    ss.circle(860, 200, 70, fill=MOON)
    # câmara do ninho
    ss.ellipse(540, 1430, 380, 300, fill=(92, 80, 108))
    rng = np.random.default_rng(5)
    for k in range(22):
        ex, ey = 540 + rng.uniform(-290, 290), 1500 + rng.uniform(-170, 170)
        ss.ellipse(ex, ey, 62, 58, fill=(246, 240, 226), ink=INK, w=3)
        ss.ellipse(ex - 16, ey - 18, 16, 12, fill=(255, 255, 255))
    # filhote subindo pela areia rumo à superfície
    u = easeio(clamp01(lt / max(1.0, ctx.dur)))
    yy = lerp(1180, 760, u)
    ss.line([(540, 1200), (540, yy + 60)], (110, 98, 126, 200), 120)  # túnel
    turtle(ss, 540, yy, 170, t=lt, ang=-70, crawl=1.2)
    # cascas quebradas
    ss.poly([(380, 1250), (440, 1200), (470, 1270)], fill=(246, 240, 226), ink=INK, w=3)
    ss.poly([(640, 1240), (700, 1210), (690, 1290)], fill=(246, 240, 226), ink=INK, w=3)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.04 * u, cx=540, cy=900)


# ======================================================================= cena 3: Visão do Bicho (campo magnético)
def field_lines(ss, cx, cy, R, t, a=230, n=7):
    """linhas de um dipolo em volta da Terra (magenta), com pulsos correndo"""
    for k in range(1, n + 1):
        L = 1.25 + 0.5 * k
        for side in (-1, 1):
            pts = []
            for i in range(61):
                th = lerp(0.12, math.pi - 0.12, i / 60)
                r = L * math.sin(th) ** 2
                if r < 1.0: continue
                pts.append((cx + side * r * R * math.sin(th), cy - r * R * math.cos(th)))
            if len(pts) > 2:
                ss.line(pts, (*MAG, a), 6)
                ph = (t * 0.5 + k * 0.17) % 1
                px, py = pts[int(ph * (len(pts) - 1))]
                ss.circle(px, py, 10, fill=(*MAG_L, a))


def vision(ctx, lt):
    img = Image.new("RGBA", (W, H), (*NIGHT, 255))
    tm = ctx.wt("magnético")
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(7)
    for k in range(80):
        ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 3.5), fill=(200, 200, 255, 140))
    cx, cy, R = 540, 820, 230
    u = ease(clamp01((lt - tm + 0.6) / 0.7))
    field_lines(ss, cx, cy, R, lt, a=int(240 * max(0.25, u)))
    # Terra
    ss.circle(cx, cy, R, fill=OCEAN, ink=(*MAG_L, 255), w=6)
    ss.poly([(cx - 140, cy - 150), (cx - 40, cy - 190), (cx - 10, cy - 80), (cx - 90, cy + 10), (cx - 70, cy + 140),
             (cx - 150, cy + 60)], fill=LAND)
    ss.poly([(cx + 60, cy - 160), (cx + 170, cy - 120), (cx + 150, cy + 20), (cx + 90, cy + 150), (cx + 50, cy + 20)],
            fill=LAND)
    img.alpha_composite(ss.get())
    # filhote embaixo, "sentindo": anéis magenta saindo da cabeça
    ss = SS(W, H, s=2)
    for k in range(3):
        w = (lt * 0.9 + k / 3) % 1
        ss.circle(700, 1500, 60 + 260 * w, ink=(*MAG_L, int(200 * (1 - w) * u)), w=6)
    turtle(ss, 520, 1540, 190, t=lt, ang=-6)
    ss.text((540, 1820), "CAMPO MAGNÉTICO", 72, "anton", fill=MAG_L, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.03 * math.sin(lt * 1.1), rot=0.5 * math.sin(lt))


# ======================================================================= cena 4: força e ângulo diferentes
def gauge(ss, x, y, r, ang, strength, col, a=255):
    """bússola de inclinação: semicírculo + agulha mergulhando; barra de força embaixo"""
    ss.circle(x, y, r, fill=(20, 26, 60, a), ink=(*col, a), w=6)
    ss.line([(x - r, y), (x + r, y)], (255, 255, 255, int(a * 0.6)), 4)
    th = math.radians(ang)
    ss.line([(x - r * 0.8 * math.cos(th), y - r * 0.8 * math.sin(th)), (x + r * 0.8 * math.cos(th),
             y + r * 0.8 * math.sin(th))], (*col, a), 16)
    ss.circle(x, y, 14, fill=(255, 255, 255, a))
    ss.text((x, y - r - 50), f"{int(ang)}°", 70, "anton", fill=(255, 255, 255, a), stroke=6)
    ss.rrect(x - r, y + r + 40, x + r, y + r + 80, 18, fill=(255, 255, 255, int(a * 0.25)))
    ss.rrect(x - r, y + r + 40, x - r + 2 * r * strength, y + r + 80, 18, fill=(*col, a))
    ss.text((x, y + r + 130), "força", 44, "mont-Black", fill=(255, 255, 255, a), stroke=5)


def angle(ctx, lt):
    img = A.vgrad(W, H, [(0, (14, 30, 64)), (1, (6, 14, 36))])
    td = ctx.wt("diferentes")
    ss = SS(W, H, s=2)
    # faixa de mar com 2 pontos
    ss.rect(0, 560, W, 800, (*OCEAN, 255))
    for k in range(10):
        xx = (lt * 80 + k * 120) % (W + 120) - 60
        ss.line([(xx, 610 + 15 * (k % 3) * 4), (xx + 60, 610 + 15 * (k % 3) * 4)], (120, 190, 220, 160), 5)
    ss.circle(270, 680, 30, fill=MAG, ink=INK, w=4); ss.text((270, 760), "A", 50, "anton", fill=(255, 255, 255), stroke=5)
    ss.circle(810, 680, 30, fill=(90, 220, 255), ink=INK, w=4); ss.text((810, 760), "B", 50, "anton", fill=(255, 255, 255), stroke=5)
    u = ease(clamp01(lt / 0.8)); v = ease(clamp01((lt - td + 0.6) / 0.6))
    gauge(ss, 270, 1500, 150, lerp(10, 58, u), lerp(0.2, 0.85, u), MAG)
    gauge(ss, 810, 1500, 150, lerp(10, 22 + 4 * v, u), lerp(0.2, 0.45, u), (90, 220, 255))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 5: o endereço (mapa)
def atlantic(ss, ox=0, oy=0, s=1.0, a=255):
    """mapa simplificado do Atlântico Norte (Américas à esquerda, Europa/África à direita)"""
    def T(pts): return [(ox + x * s, oy + y * s) for x, y in pts]
    ss.poly(T([(0, 300), (260, 320), (330, 520), (290, 700), (380, 860), (300, 1000), (160, 1060), (0, 1080)]),
            fill=(*LAND, a), ink=(*INK, a), w=4)
    ss.poly(T([(1080, 280), (840, 330), (800, 520), (870, 640), (760, 820), (820, 1000), (960, 1100), (1080, 1100)]),
            fill=(*LAND, a), ink=(*INK, a), w=4)


def address(ctx, lt):
    img = A.vgrad(W, H, [(0, (24, 70, 104)), (1, (14, 44, 74))])
    tv = ctx.wt("virar")
    ss = SS(W, H, s=2)
    atlantic(ss, 0, 260)
    u = ease(clamp01(lt / 1.0))
    # linhas de força (curvas suaves) × linhas de ângulo (outra inclinação): grade cruzada
    for k in range(6):
        y0 = 560 + k * 140
        ss.line([(x, y0 + 60 * math.sin(x / 300) + 0.25 * x) for x in range(0, int(W * u) + 1, 30)], (*MAG, 200), 6)
    for k in range(6):
        x0 = 200 + k * 140
        ss.line([(x0 + 0.3 * y - 120 + 40 * math.sin(y / 250), y) for y in range(400, int(400 + 1000 * u) + 1, 30)],
                (90, 220, 255, 200), 6)
    # tartaruguinha no cruzamento + seta "vira"
    tx, ty = 560, 820
    ss.circle(tx, ty, 50 + 8 * math.sin(lt * 6), ink=(*YEL, 255), w=8)
    turtle(ss, tx, ty, 60, t=lt, ang=-20)
    v = ease(clamp01((lt - tv + 0.5) / 0.5))
    if v > 0:
        A.arrow(ss, tx + 40, ty + 30, lerp(tx + 40, tx + 120, v), lerp(ty + 30, ty + 220, v), (*YEL, 255), w=30)
    ss.text((540, 1700), "= ENDEREÇO", 110, "anton", fill=YEL, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.04 * lt / max(1, ctx.dur), cx=tx, cy=ty)


# ======================================================================= cena 6: grava a praia na memória
def memory(ctx, lt):
    img = beach_bg()
    waves(img, lt + 3)
    tmem = ctx.wt("memória")
    ss = SS(W, H, s=2)
    # selo/pino magenta na praia com a "assinatura" (ângulo + força)
    u = A.back(clamp01((lt - tmem + 0.9) / 0.5))
    if u > 0:
        cx, cy = 780, 1760
        ss.circle(cx, cy - 300 * u, 110 * u, fill=(*MAG, 240), ink=INK, w=6)
        ss.text((cx, cy - 300 * u), "51° · 47", int(50 * max(0.1, u)), "anton", fill=(255, 255, 255), stroke=5)
        ss.poly([(cx - 60 * u, cy - 220 * u), (cx + 60 * u, cy - 220 * u), (cx, cy)], fill=(*MAG, 240), ink=INK, w=6)
    turtle(ss, 330 + 60 * lt / max(1, ctx.dur), 1560, 190, t=lt, ang=-12)
    ss.text((540, 1800), "minha praia", 66, "mont-Black", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.05 - 0.03 * lt / max(1, ctx.dur), cx=540, cy=1000)


# ======================================================================= cena 7: volta 20+ anos depois
def back(ctx, lt):
    img = A.vgrad(W, H, [(0, (30, 60, 120)), (0.45, (24, 84, 130)), (1, (10, 30, 70))])
    to = ctx.wt("ovos")
    ss = SS(W, H, s=2)
    # raios de luz
    for k in range(5):
        x = 140 + k * 220 + 30 * math.sin(lt + k)
        ss.poly([(x, 0), (x + 90, 0), (x + 260, 1300), (x + 130, 1300)], fill=(180, 230, 255, 30))
    # praia lá na frente (direita)
    ss.poly([(820, 1920), (1080, 1300), (1080, 1920)], fill=SAND)
    # anos passando
    n = min(20, int(20 * ease(clamp01(lt / max(0.5, to - 0.4)))))
    ss.text((540, 720), f"+{n} ANOS", 140, "anton", fill=YEL, stroke=9)
    # tartaruga adulta nadando rumo à praia
    x = lerp(300, 560, easeio(clamp01(lt / max(1, ctx.dur))))
    turtle(ss, x, 1430 + 20 * math.sin(lt * 1.4), 330, t=lt * 0.4, crawl=0.8, ang=-6, adult=True)
    for k in range(8):
        bx = 900 + 30 * math.sin(lt * 2 + k); by = (1500 - (lt * 180 + k * 90) % 700)
        ss.circle(bx - 300, by, 8 + k % 3 * 3, ink=(220, 240, 255, 180), w=3)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 8: ímã de geladeira × Terra
def fridge(ctx, lt):
    img = A.vgrad(W, H, [(0, (236, 236, 244)), (1, (196, 200, 214))])
    tg = ctx.wt("geladeira")
    ss = SS(W, H, s=2)
    # porta da geladeira
    ss.rrect(80, 360, 1000, 1880, 40, fill=(248, 248, 252), ink=(150, 150, 170), w=6)
    ss.rrect(920, 900, 950, 1300, 12, fill=(180, 180, 196))
    # ímã de geladeira (morango)
    ss.ellipse(300, 760, 110, 120, fill=(230, 60, 70), ink=INK, w=5)
    ss.poly([(240, 660), (300, 610), (360, 660), (300, 695)], fill=(70, 170, 80), ink=INK, w=4)
    u = ease(clamp01(lt / 0.8)); v = ease(clamp01((lt - tg + 0.6) / 0.5))
    # barras: geladeira enorme × Terra minúscula
    ss.rrect(220, 1320, 380, 1760, 20, fill=(230, 230, 240))
    ss.rrect(220, 1760 - 440 * u, 380, 1760, 20, fill=(230, 60, 70), ink=INK, w=5)
    ss.rrect(620, 1320, 780, 1760, 20, fill=(230, 230, 240))
    ss.rrect(620, 1754 - 5 * u, 780, 1760, 4, fill=MAG, ink=INK, w=3)
    ss.text((300, 1820), "ÍMÃ", 60, "anton", fill=(40, 40, 50))
    ss.text((700, 1820), "TERRA", 60, "anton", fill=(40, 40, 50))
    if v > 0:
        ss.text((700, 1500), "100×", int(150 * (0.6 + 0.4 * v)), "anton", fill=(255, 255, 255, int(255 * v)), stroke=10)
        ss.text((700, 1610), "mais fraco", 50, "mont-Black", fill=(40, 40, 50, int(255 * v)))
    turtle(ss, 760, 760, 140, t=lt, ang=-10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur), rot=0.4)


# ======================================================================= cena 9: loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.6)))
    img = hook_frame(tr)
    return A.cam(img, zoom=lerp(1.3, 1.06 + 0.015 * math.sin(tr * 0.8), u), dx=8 * math.sin(tr * 0.5) * u,
                 cx=540, cy=1500)


# ======================================================================= capa
def cover_bg(cv):
    img = beach_bg()
    waves(img, 0.5)
    ss = SS(W, H, s=2)
    pts = A.ell_pts(540, 470, 360, 180, -8, 60, math.pi * 0.95, math.pi * 2.75)
    ss.line(pts, (*MAG_L, 200), 10)
    A.arrow(ss, pts[-2][0], pts[-2][1], pts[-1][0] + 20, pts[-1][1] + 6, (*MAG_L, 240), w=16)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.36
    w, h = int(s * 3.2), int(s * 2.2)
    ss = SS(w, h, s=2)
    turtle(ss, w * 0.42, h * 0.5, s, t=0.15, ang=-8, eye=1.35)
    return ss.get()
