"""Dia 17A — "E se você fosse um tubarão-martelo?" (formato CURTO; paleta: mar raso de fim de tarde, água verde-jade
escura → âmbar no alto, areia rosa-salmão, tubarão cinza-chumbo com barriga creme, raia areia-caramelo; eletricidade
sempre em amarelo; raio-X azul-noite; Visão do Bicho = mundo azul-escuro e só o halo elétrico da raia aceso).

Cenas: hook (o martelo vindo de frente, rente à areia, varrendo; olhos da raia enterrada no primeiro plano), buried
(corte da areia com a raia enterrada), leak (raio-X da raia: coração e guelras vazando linhas amarelas), conduct (o
pulso atravessa a água salgada, com o batimento), vision (POV: bordas do martelo no alto, areia apagada, a raia
brilhando como farol), pores (close da parte de baixo do martelo, cheia de poros), gel (corte da pele: poro → tubo
de gel → sensor → nervo), volt (pilha de 1,5 V × 0,000000005 V), sweep (o martelo varrendo a areia como detector de
metal), test (o peixe coberto por plástico fino: o sinal não passa), loop (o tubarão passa reto; volta ao quadro
inicial).
Fatos: Kalmijn 1971 e 1982; Kajiura & Holland 2002. Nada que ponha animal em perigo.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SEA0 = (226, 170, 92); SEA1 = (40, 110, 104); SEA2 = (14, 52, 56)
SAND = (232, 160, 140); SAND_D = (190, 116, 104); SAND_L = (248, 196, 178)
SHARK = (96, 108, 118); SHARK_D = (66, 76, 86); BELLY = (238, 228, 206)
RAY = (198, 140, 80); RAY_D = (150, 100, 56)
YEL = (255, 214, 40)
NAVY = (14, 22, 44); NAVY_L = (34, 48, 84)
RED = (235, 70, 60); BLUE = (80, 150, 255)
GEL = (190, 170, 240)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def beat(t, per=1.1):
    """batimento: pico curto e decaimento"""
    f = (t % per) / per
    return math.exp(-f * 6.0)


# ======================================================================= tubarão-martelo de frente
def shark_front(ss, x, y, s, t=0.0, rot=0.0, pores=0.0, eye=1.0):
    """s = largura do martelo"""
    P = lambda pts: A.xf(pts, x, y, s, rot)
    lw = max(2, s * 0.006)
    # nadadeira dorsal (atrás da cabeça)
    ss.poly(P([(-0.06, -0.02), (0.06, -0.02), (0.03, -0.28), (-0.01, -0.3)]), fill=SHARK_D, ink=INK, w=lw)
    # corpo
    ss.poly(P(A.ell_pts(0, 0.06, 0.15, 0.17, 0, 30)), fill=SHARK, ink=INK, w=lw)
    ss.poly(P(A.ell_pts(0, 0.13, 0.1, 0.09, 0, 24)), fill=BELLY)
    # peitorais
    fl = math.sin(t * 1.6) * 0.03
    for sg in (-1, 1):
        ss.poly(P([(sg * 0.1, 0.12), (sg * 0.3, 0.3 + fl), (sg * 0.26, 0.34 + fl), (sg * 0.1, 0.22)]),
                fill=SHARK_D, ink=INK, w=lw)
    # o martelo
    top = A.spline([(-0.52, -0.01), (-0.3, -0.07), (0, -0.09), (0.3, -0.07), (0.52, -0.01), (0.53, 0.04),
                    (0.3, 0.07), (0, 0.08), (-0.3, 0.07), (-0.53, 0.04)], 8)
    ss.poly(P(top), fill=SHARK, ink=INK, w=lw)
    ss.poly(P(A.spline([(-0.5, 0.025), (-0.3, 0.035), (0, 0.04), (0.3, 0.035), (0.5, 0.025), (0.3, 0.068),
                        (0, 0.078), (-0.3, 0.068)], 6)), fill=BELLY)
    ss.line(P([(-0.4, -0.03), (-0.1, -0.06), (0.1, -0.06), (0.4, -0.03)]), (130, 142, 152), max(2, s * 0.008))
    # poros embaixo do martelo
    if pores > 0.01:
        rng = np.random.default_rng(7)
        for k in range(60):
            px = rng.uniform(-0.46, 0.46); py = rng.uniform(0.035, 0.07)
            ss.circle(*P([(px, py)])[0], s * 0.006, fill=(*YEL, int(255 * pores)))
    # boca
    ss.line(P([(-0.06, 0.2), (0, 0.215), (0.06, 0.2)]), INK, max(2, s * 0.008))
    # narinas
    for sg in (-1, 1):
        ss.line(P([(sg * 0.2, 0.05), (sg * 0.28, 0.045)]), INK, max(2, s * 0.006))
    # olhos nas pontas
    for sg in (-1, 1):
        ex, ey = P([(sg * 0.515, 0.012)])[0]
        ss.circle(ex, ey, s * 0.036, fill=(240, 236, 220), ink=INK, w=lw)
        ss.circle(ex, ey, s * 0.026 * eye, fill=(18, 18, 22))
        ss.circle(ex - s * 0.008, ey - s * 0.01, s * 0.009, fill=(255, 255, 255))


# ======================================================================= cenário
def sea_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SEA0), (0.3, SEA1), (0.62, SEA2), (1, SEA2)])
        ss = SS(W, H, s=1)
        # fundo de areia em perspectiva
        ss.poly([(0, 1180), (W, 1120), (W, H), (0, H)], fill=(*SAND, 255))
        rng = np.random.default_rng(17)
        for k in range(40):   # ondinhas da areia
            y = 1180 + (k / 40) ** 1.6 * 760
            ss.line([(0, y + rng.uniform(-6, 6)), (W / 2, y - 18), (W, y - 40 * (1 - k / 40))],
                    (*SAND_D, 160), max(1, int(1 + k / 10)))
        img.alpha_composite(ss.get())
        # neblina azulada no horizonte
        fog = A.vgrad(W, 300, [(0, (*SEA1, 0)), (0.5, (*SEA1, 180)), (1, (*SEA1, 0))])
        img.alpha_composite(fog, (0, 1010))
        # raios de luz
        rays = SS(W, H, s=1)
        for k in range(6):
            x = 120 + k * 180
            rays.poly([(x, 0), (x + 70, 0), (x + 260, 1100), (x + 160, 1100)], fill=(255, 230, 170, 28))
        img.alpha_composite(rays.get().filter(ImageFilter.GaussianBlur(10)))
        return img
    return cached("sea", mk).copy()


def particles(ss, t, n=26, seed=3, col=(255, 240, 210), a=110):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x0 = rng.uniform(0, W); y0 = rng.uniform(0, H); sp = rng.uniform(10, 30)
        x = (x0 + 12 * math.sin(t * 0.6 + k)) % W
        y = (y0 - sp * t) % H
        ss.circle(x, y, rng.uniform(2, 5), fill=(*col, a))


def ray_eyes(ss, x, y, s, t):
    """só os olhos e o espiráculo da raia aparecendo na areia"""
    ss.ellipse(x, y, s * 1.0, s * 0.22, fill=(*SAND_D, 120))
    for sg in (-1, 1):
        ss.ellipse(x + sg * s * 0.18, y - s * 0.03, s * 0.07, s * 0.05, fill=RAY_D, ink=INK, w=3)
        ss.circle(x + sg * s * 0.18, y - s * 0.035, s * 0.03, fill=(20, 16, 14))
    o = 0.5 + 0.5 * math.sin(t * 3)
    for sg in (-1, 1):
        ss.ellipse(x + sg * s * 0.3, y, s * 0.04, s * 0.012 + s * 0.02 * o, fill=(60, 40, 30))


def rings(ss, x, y, t, r0=40, r1=320, n=3, a=200, per=1.1, w=6, sy=0.35):
    for k in range(n):
        f = ((t / per) + k / n) % 1
        r = lerp(r0, r1, f)
        ss.ellipse(x, y, r, r * sy, ink=(*YEL, int(a * (1 - f))), w=w)


def hook_frame(t):
    img = sea_bg()
    ss = SS(W, H, s=2)
    particles(ss, t)
    sw = 9 * math.sin(t * 1.4)
    sc = 760 + 30 * t
    shark_front(ss, 540 + 40 * math.sin(t * 0.7), 780 + 6 * math.sin(t * 1.1), sc, t=t, rot=sw)
    rings(ss, 540, 1640, t, r0=60, r1=420, a=150)
    ray_eyes(ss, 540, 1640, 420, t)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.015 * math.sin(lt * 0.9), cy=1000)


# ======================================================================= corte da areia com a raia
def section_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SEA1), (0.55, SEA2), (0.551, SAND_L), (1, SAND_D)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(5)
        for k in range(900):
            x = rng.uniform(0, W); y = rng.uniform(1062, H)
            ss.circle(x, y, rng.uniform(2, 5), fill=(*A.mixc(SAND_D, SAND_L, rng.uniform(0, 1)), 255))
        img.alpha_composite(ss.get())
        return img
    return cached("section", mk).copy()


def ray_side(ss, x, y, s, t, xray=0.0):
    """raia vista de lado (disco achatado), cauda para a direita"""
    breathe = 0.02 * math.sin(t * 3)
    body = A.spline([(-0.5, 0.02), (-0.3, -0.09 - breathe), (0.0, -0.13 - breathe), (0.3, -0.08), (0.5, 0.0),
                     (0.3, 0.05), (0.0, 0.06), (-0.3, 0.05)], 8)
    col = A.mixc(RAY, NAVY_L, xray)
    ss.poly(A.xf(body, x, y, s), fill=(*col, int(lerp(255, 200, xray))), ink=INK, w=4)
    ss.line(A.xf([(0.48, 0.0), (0.75, 0.02), (1.0, 0.06)], x, y, s), INK, max(3, s * 0.012))
    ss.circle(*A.xf([(-0.2, -0.12)], x, y, s)[0], s * 0.025, fill=(20, 16, 14))


def buried(ctx, lt):
    img = section_bg()
    ss = SS(W, H, s=2)
    particles(ss, lt, n=12, a=80)
    ray_side(ss, 480, 1180, 640, lt)
    # areia que cobre (por cima do corpo, deixando só o olho)
    rng = np.random.default_rng(9)
    for k in range(260):
        x = rng.uniform(200, 840); y = rng.uniform(1068, 1150)
        if abs(x - 352) < 30 and y < 1110: continue
        ss.circle(x, y, rng.uniform(3, 6), fill=(*A.mixc(SAND_D, SAND_L, rng.uniform(0, 1)), 255))
    # grãos caindo
    for k in range(10):
        f = (lt * 0.7 + k / 10) % 1
        ss.circle(260 + k * 60, lerp(980, 1080, f), 5, fill=(*SAND_L, int(255 * (1 - f))))
    ss.text((540, 1520), "PARADA E INVISÍVEL", 70, "anton", fill=(255, 255, 255), stroke=7)
    ss.circle(352, 1105, 70, ink=(255, 255, 255, 200), w=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.18, 1.04, ease(clamp01(lt / 1.4))), cy=1150)


# ======================================================================= raio-X da raia: vaza eletricidade
def xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, NAVY_L), (1, NAVY)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (44, 60, 100, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (44, 60, 100, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("xray", mk).copy()


def ray_top(ss, x, y, s, t, xray=1.0, heart=True):
    """raia vista de cima (losango arredondado), raio-X com coração e guelras"""
    flap = 0.03 * math.sin(t * 2)
    body = A.spline([(0, -0.42), (0.28, -0.2), (0.52 + flap, 0.02), (0.2, 0.22), (0, 0.3), (-0.2, 0.22),
                     (-0.52 - flap, 0.02), (-0.28, -0.2)], 8)
    ss.poly(A.xf(body, x, y, s), fill=(*A.mixc(RAY, (90, 120, 170), xray), int(lerp(255, 150, xray))),
            ink=(200, 215, 240) if xray > 0.5 else INK, w=5)
    ss.line(A.xf([(0, 0.3), (0, 0.9)], x, y, s), (200, 215, 240) if xray > 0.5 else INK, max(3, s * 0.015))
    if xray > 0.5 and heart:
        b = beat(t)
        hx, hy = A.xf([(0, -0.05)], x, y, s)[0]
        ss.circle(hx, hy, s * (0.05 + 0.02 * b), fill=RED, ink=INK, w=3)
        for sg in (-1, 1):   # guelras
            for k in range(5):
                gx, gy = A.xf([(sg * (0.1 + 0.03 * k), 0.02 + 0.03 * k)], x, y, s)[0]
                ss.line([(gx - s * 0.03, gy), (gx + s * 0.03, gy)], (120, 230, 190), max(3, s * 0.008))
    else:
        for sg in (-1, 1):
            ss.circle(*A.xf([(sg * 0.1, -0.2)], x, y, s)[0], s * 0.025, fill=(20, 16, 14))


def field_lines(ss, x, y, s, t, a=1.0, n=7):
    """linhas de campo de um dipolo (coração/guelras), em amarelo, com pulso"""
    b = 0.4 + 0.6 * beat(t)
    for k in range(1, n + 1):
        r = s * 0.16 * k
        pts = []
        for i in range(61):
            th = math.pi * i / 60
            rr = r * math.sin(th) ** 2
            pts.append((x + rr * math.sin(th) * 2.0, y - rr * math.cos(th) * 1.4))
        col = (*YEL, int(220 * a * b * (1 - k / (n + 2))))
        ss.line(pts, col, 5)
        ss.line([(2 * x - px, py) for px, py in pts], col, 5)


def leak(ctx, lt):
    img = xray_bg()
    te = ctx.wt("eletricidade")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - te + 1.0) / 0.9))
    ray_top(ss, 540, 860, 760, lt)
    if u > 0: field_lines(ss, 540, 820, 760, lt, a=u)
    ss.text((540, 1560), "CORPO VIVO = SINAL", 72, "anton", fill=YEL, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur), cy=900)


def conduct(ctx, lt):
    img = xray_bg()
    tc = ctx.wt("conduz")
    ss = SS(W, H, s=2)
    # sal na água
    rng = np.random.default_rng(11)
    for k in range(34):
        x = rng.uniform(60, W - 60); y = rng.uniform(380, 1050)
        lab = "Na⁺" if k % 2 else "Cl⁻"
        ss.text((x + 8 * math.sin(lt * 2 + k), y), lab, 34, "mont-Black", fill=(150, 200, 255, 160))
    u = ease(clamp01((lt - tc + 0.8) / 0.8))
    ray_top(ss, 540, 760, 420, lt)
    for k in range(4):   # pulsos atravessando a água
        f = ((lt / 1.1) + k / 4) % 1
        r = lerp(80, 620 + 200 * u, f)
        ss.circle(540, 740, r, ink=(*YEL, int(230 * (1 - f))), w=8)
    # eletrocardiograma
    y0 = 1560
    pts = []
    for i in range(160):
        x = 80 + i * 5.8
        tt = lt - (160 - i) * 0.012
        v = beat(tt) ** 3
        pts.append((x, y0 - 160 * v + 8 * math.sin(i * 0.5)))
    ss.line(pts, RED, 7)
    ss.text((540, y0 + 110), "TUM… TUM… TUM…", 54, "anton", fill=(255, 255, 255), stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= Visão do Bicho: sentido elétrico
def vision(ctx, lt):
    base = sea_bg()
    g = base.convert("L").convert("RGBA")
    g = Image.blend(g, Image.new("RGBA", (W, H), (*NAVY, 255)), 0.58)
    tf = ctx.wt("farol")
    ss = SS(W, H, s=2)
    u = ease(clamp01(lt / 0.8))
    f = ease(clamp01((lt - tf + 0.6) / 0.5))
    cx, cy = 560, 1460
    # halo elétrico da raia escondida
    img = g
    gl = A.glow(int(260 + 120 * f + 40 * beat(lt)), YEL, a=int(120 + 100 * f))
    img.alpha_composite(gl, (int(cx - gl.width / 2), int(cy - gl.height / 2)))
    rings(ss, cx, cy, lt, r0=80, r1=560, n=4, a=230, sy=0.4, w=8)
    # o contorno da raia "aparece" em amarelo
    body = A.spline([(-0.5, 0.0), (-0.25, -0.15), (0, -0.2), (0.25, -0.15), (0.5, 0.0), (0.25, 0.15), (0, 0.2),
                     (-0.25, 0.15)], 8)
    ss.poly(A.xf(body, cx, cy, 420), ink=(*YEL, int(255 * u)), w=6)
    # bordas do martelo na tela (POV)
    sw = 14 * math.sin(lt * 1.2)
    for sg in (-1, 1):
        ss.poly([(540 + sg * 160, 250), (540 + sg * 700, 250), (540 + sg * 700, 420 + sw * sg),
                 (540 + sg * 420, 370 + sw * sg * 0.5), (540 + sg * 160, 320)], fill=(110, 124, 140), ink=INK, w=5)
        ss.circle(540 + sg * 470, 380 + sw * sg * 0.6, 34, fill=(18, 18, 22), ink=INK, w=4)
    particles(ss, lt, n=16, col=(140, 160, 220), a=60)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.05 * lt / max(1, ctx.dur), cy=1100)


# ======================================================================= poros e o tubo de gel
def pores(ctx, lt):
    img = A.vgrad(W, H, [(0, SEA1), (1, SEA2)])
    tp = ctx.wt("poros")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tp + 0.6) / 0.6))
    # a parte de baixo do martelo, bem de perto (preenche a tela)
    ss.poly(A.spline([(-80, 420), (300, 330), (780, 330), (1160, 420), (1160, 1480), (780, 1560), (300, 1560),
                      (-80, 1480)], 6), fill=BELLY, ink=INK, w=6)
    rng = np.random.default_rng(23)
    for k in range(150):
        x = rng.uniform(40, W - 40); y = rng.uniform(440, 1460)
        r = rng.uniform(7, 13)
        ss.circle(x, y, r, fill=(40, 40, 46))
        if u > 0: ss.circle(x, y, r * (1.6 + 0.4 * math.sin(lt * 4 + k)), ink=(*YEL, int(200 * u)), w=3)
    # olho na ponta, à esquerda
    ss.circle(-10, 900, 90, fill=(240, 236, 220), ink=INK, w=6)
    ss.circle(10, 900, 60, fill=(18, 18, 22))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.16, ease(clamp01(lt / max(1, ctx.dur)))), cy=950)


def gel(ctx, lt):
    img = xray_bg()
    ts = ctx.wt("sensor")
    ss = SS(W, H, s=2)
    # pele (camada) em cima
    ss.rect(0, 360, W, 470, (*BELLY, 255))
    ss.line([(0, 360), (W, 360)], INK, 6)
    ss.text((540, 300), "PELE", 58, "anton", fill=(255, 255, 255), stroke=6)
    # canal de gel
    path = [(540, 360), (540, 600), (500, 820), (560, 1040), (540, 1220)]
    ss.line(path, (*GEL, 255), 70)
    ss.line(path, (255, 255, 255, 90), 18)
    ss.text((800, 760), "GEL", 66, "anton", fill=GEL, stroke=6)
    # ampola (sensor)
    ss.ellipse(540, 1300, 170, 120, fill=(110, 90, 170), ink=(220, 210, 255), w=6)
    for k in range(7):
        a = math.pi * (0.15 + 0.7 * k / 6)
        ss.circle(540 - math.cos(a) * 120, 1300 + math.sin(a) * 70, 26, fill=(230, 180, 255), ink=INK, w=3)
    # nervo
    ss.line([(540, 1420), (540, 1560), (620, 1700), (640, 1900)], (240, 200, 120), 20)
    # o sinal descendo pelo gel (amarelo) e o nervo disparando
    u = clamp01(lt / max(0.6, ts))
    seg = len(path) - 1
    pos = u * seg; i = min(seg - 1, int(pos)); f = pos - i
    sx = lerp(path[i][0], path[i + 1][0], f); sy = lerp(path[i][1], path[i + 1][1], f)
    ss.circle(sx, sy, 42, fill=(*YEL, 240))
    ss.circle(sx, sy, 80, fill=(*YEL, 70))
    if lt > ts - 0.2:
        for k in range(3):
            fy = ((lt * 2 + k / 3) % 1)
            ss.circle(lerp(540, 640, fy), lerp(1440, 1880, fy), 22, fill=YEL)
        ss.ellipse(540, 1300, 220, 160, ink=(*YEL, 220), w=8)
    ss.text((300, 1300), "SENSOR", 54, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= o número
def battery(ss, x, y, s):
    ss.rrect(x - s * 0.22, y - s * 0.5, x + s * 0.22, y + s * 0.5, s * 0.06, fill=(40, 40, 44), ink=INK, w=6)
    ss.rrect(x - s * 0.22, y - s * 0.5, x + s * 0.22, y - s * 0.1, s * 0.06, fill=(230, 150, 40), ink=INK, w=6)
    ss.rect(x - s * 0.08, y - s * 0.58, x + s * 0.08, y - s * 0.5, (190, 190, 200, 255))
    ss.text((x, y + s * 0.18), "1,5 V", int(s * 0.16), "anton", fill=(255, 255, 255))


def volt(ctx, lt):
    img = xray_bg()
    tb = ctx.wt("bilionésimos"); tv = ctx.wt("volt")
    ss = SS(W, H, s=2)
    battery(ss, 270, 820, 520)
    ss.text((270, 1160), "PILHA", 56, "anton", fill=(255, 255, 255), stroke=6)
    # o número sendo "digitado"
    s = "0,000000005"
    n = int(round(len(s) * clamp01((lt - tb + 1.0) / 1.0)))
    ss.text((760, 700), "EU SINTO", 58, "anton", fill=(255, 255, 255), stroke=6)
    ss.text((760, 840), s[:max(1, n)], 92, "anton", fill=YEL, stroke=7)
    ss.text((760, 960), "VOLT", 70, "anton", fill=YEL, stroke=6)
    # faísca minúscula
    if lt > tv - 0.3:
        for k in range(6):
            a = k * math.pi / 3 + lt * 3
            ss.line([(760, 1040), (760 + math.cos(a) * 34, 1040 + math.sin(a) * 34)], YEL, 5)
    ss.text((540, 1560), "POR CENTÍMETRO DE ÁGUA", 60, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= detector de metal
def detector(ss, x, y, s, rot):
    P = lambda pts: A.xf(pts, x, y, s, rot)
    ss.line(P([(0, -1.0), (0, 0.0)]), (200, 200, 210), max(6, s * 0.05))
    ss.poly(P(A.ell_pts(0, 0.08, 0.32, 0.1, 0, 30)), fill=(60, 60, 70), ink=INK, w=5)
    ss.rrect(*P([(-0.1, -0.7)])[0], *P([(0.1, -0.5)])[0], 8, fill=(240, 120, 40), ink=INK, w=4)


def sweep(ctx, lt):
    img = sea_bg()
    tm = ctx.wt("metal")
    ss = SS(W, H, s=2)
    particles(ss, lt, n=14)
    sw = 22 * math.sin(lt * 2.2)
    # faixa varrida na areia
    ss.poly([(540 - 470, 1500), (540 + 470, 1500), (540 + 360, 1250), (540 - 360, 1250)], fill=(*YEL, 40))
    shark_front(ss, 540, 820, 820, t=lt, rot=sw, pores=0.7)
    # o detector no canto, varrendo junto
    detector(ss, 900, 1560, 260, sw * 1.4)
    if lt > tm - 0.4:
        rings(ss, 420, 1420, lt, r0=40, r1=260, a=230, sy=0.35)
        ss.text((420, 1640), "ACHEI!", 64, "anton", fill=YEL, stroke=6)
    img.alpha_composite(ss.get())
    return A.vignette(A.cam(img, zoom=1.04 + 0.04 * lt / max(1, ctx.dur), cy=1000), 0.35)


# ======================================================================= o teste com plástico
def test(ctx, lt):
    img = section_bg()
    tc = ctx.wt("cobriram"); tf = ctx.wt("fino")
    ss = SS(W, H, s=2)
    ray_side(ss, 540, 1180, 560, lt)
    u = ease(clamp01((lt - tc + 0.2) / 0.9))
    if u < 1:
        rings(ss, 540, 1150, lt, r0=60, r1=480, n=3, a=int(220 * (1 - u)), sy=0.6)
    # filme plástico descendo sobre a raia
    y = lerp(500, 1060, u)
    ss.poly([(150, y + 40), (540, y - 10), (930, y + 40), (930, y + 56), (540, y + 6), (150, y + 56)],
            fill=(190, 230, 255, 150), ink=(230, 245, 255), w=3)
    if u > 0.9:
        for k in range(3):   # o sinal batendo no plástico e parando
            f = ((lt / 0.9) + k / 3) % 1
            ss.ellipse(540, 1150, 120 + 260 * f, 40 + 30 * f, ink=(*YEL, int(160 * (1 - f))), w=5)
        ss.text((540, 760), "SINAL BLOQUEADO", 74, "anton", fill=(255, 255, 255), stroke=7)
    ss.text((540, 1600), "PLÁSTICO", 70, "anton", fill=(190, 230, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1050)


# ======================================================================= loop: passa reto, volta ao início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.7)))
    img = hook_frame(tr)
    if u < 0.98:
        ov = sea_bg()
        ss = SS(W, H, s=2)
        ray_eyes(ss, 540, 1640, 420, lt)
        ss.poly([(240, 1630), (540, 1590), (840, 1630), (840, 1650), (540, 1610), (240, 1650)],
                fill=(190, 230, 255, 150), ink=(230, 245, 255), w=3)
        # o tubarão passa por cima e vai embora para a direita
        px = lerp(380, 1250, ease(clamp01(lt / max(0.8, ctx.dur * 0.6))))
        shark_front(ss, px, 800, 620, t=lt, rot=-10)
        ss.text((540, 1880 - 140), "?", 120, "anton", fill=(255, 255, 255), stroke=8)
        ov.alpha_composite(ss.get())
        ov = A.vignette(ov, 0.4)
        img = Image.blend(ov, img, u)
    return A.cam(img, zoom=lerp(1.1, 1.05 + 0.015 * math.sin(tr * 0.9), u), cy=1000)


# ======================================================================= capa
def cover_bg(cv):
    img = sea_bg()
    ss = SS(W, H, s=2)
    rings(ss, 540, 1640, 0.4, r0=60, r1=420, a=170)
    ray_eyes(ss, 540, 1640, 420, 0.4)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.95
    w, h = int(s * 1.15), int(s * 0.9)
    ss = SS(w, h, s=2)
    shark_front(ss, w * 0.5, h * 0.5, s, t=1.0, eye=1.25)
    return ss.get()
