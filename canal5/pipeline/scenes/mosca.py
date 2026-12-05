"""Dia 13A — "E se você fosse uma mosca vendo em câmera lenta?" (formato CURTO; paleta: cozinha de manhã, parede
amarelo-manteiga, toalha xadrez vermelho-tomate e creme, mosca cinza-chumbo com olhos vermelho-tijolo e asas
translúcidas; mão em pele pêssego; raio-X azul-noite com o sinal do nervo em amarelo (eletricidade)).

Cenas: hook (POV rente à toalha: a mão gigante descendo devagar sobre a mosca), count (60 × 200 quadros por segundo,
duas fitas de filme), vision (Visão do Bicho: a cozinha em câmera lenta com a lâmpada piscando, olho composto, patas na
borda), eyes (close do olho: milhares de olhinhos), nerve (raio-X: sinal do olho ao cérebro, você × mosca), shadow (de
cima: a sombra da mão cresce sobre a mosca), legs (as pernas se ajeitam e ela pula para o lado contrário, 0,2 s),
clocks (relógios: bicho pequeno e acelerado vê o mundo mais devagar), loop (volta à mão descendo).
Nada de maltratar a mosca: a mão nunca chega.
Fatos: Card & Dickinson 2008; Healy et al. 2013; Autrum 1950 / Smallegange 2003.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

WALL0 = (255, 232, 150); WALL1 = (240, 196, 96)
RED = (214, 52, 48); CREAM = (255, 244, 226); RED_D = (150, 30, 34)
BODY = (78, 80, 90); BODY_D = (44, 44, 52); BODY_L = (150, 152, 162)
EYE = (186, 46, 34); EYE_D = (110, 20, 18); EYE_L = (255, 140, 110)
WING = (220, 236, 255)
SKIN = (240, 182, 146); SKIN_D = (196, 128, 98)
XR0 = (10, 16, 44); XR1 = (24, 40, 90); XRL = (140, 200, 255)
YEL = (255, 222, 40)
TABLE_Y = 1080
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= a mosca (de lado, cabeça para a esquerda)
def fly(ss, x, y, s, t=0.0, ang=0.0, alpha=255, eye=1.0, crouch=0.0, wing=None, ink=INK):
    """origem = centro do tórax; s = meio comprimento; crouch 0..1 = pernas dobradas para o pulo"""
    a = alpha; iw = max(2, s * 0.03); ink_c = (*ink[:3], a)
    def P(pts): return A.xf(pts, x, y, s, ang)
    # pernas (atrás do corpo), 3 visíveis
    for k, (bx, fx) in enumerate([(-0.25, -0.62), (0.0, 0.05), (0.22, 0.7)]):
        knee_y = lerp(0.42, 0.25, crouch); foot_y = lerp(0.78, 0.6, crouch)
        kx = bx + (fx - bx) * 0.45 + 0.04 * math.sin(t * 3 + k)
        pts = P([(bx, 0.18), (kx, knee_y - 0.18), (fx, foot_y)])
        ss.line(pts, (*BODY_D, a), max(3, s * 0.05))
        for j in range(3):
            px, py = P([(lerp(bx, kx, 0.5 + 0.2 * j), lerp(0.18, knee_y - 0.18, 0.5 + 0.2 * j))])[0]
            ss.line([(px, py), (px + s * 0.04, py - s * 0.05)], (*BODY_D, a), max(1, s * 0.012))
    # abdômen
    ss.poly(P(A.spline([(0.1, -0.22), (0.5, -0.26), (0.92, -0.08), (0.95, 0.06), (0.6, 0.26), (0.15, 0.24)], n=6)),
            fill=(*BODY, a), ink=ink_c, w=iw)
    for k in range(3):
        xx = 0.35 + k * 0.18
        ss.line(P([(xx, -0.22 + 0.04 * k), (xx + 0.02, 0.2 - 0.02 * k)]), (*BODY_D, a), max(2, s * 0.025))
    # tórax com listras
    ss.oval(*P([(-0.12, -0.02)])[0], s * 0.3, s * 0.27, math.radians(ang), fill=(*BODY_L, a), ink=ink_c, w=iw)
    for k in range(4):
        ss.line(P([(-0.3 + k * 0.1, -0.24), (-0.26 + k * 0.1, 0.05)]), (*BODY_D, a), max(2, s * 0.035))
    # cerdas
    for k in range(10):
        px, py = P([(-0.35 + k * 0.12, -0.27 + 0.04 * math.sin(k * 2.1))])[0]
        ss.line([(px, py), (px + s * 0.02, py - s * 0.09)], (*INK, a), max(1, s * 0.012))
    # cabeça e olho grande
    hx, hy = P([(-0.5, 0.02)])[0]
    ss.circle(hx, hy, s * 0.24, fill=(*BODY_D, a), ink=ink_c, w=iw)
    ex, ey = P([(-0.52, -0.02)])[0]
    r = s * 0.22 * eye
    ss.oval(ex, ey, r, r * 1.08, math.radians(ang), fill=(*EYE, a), ink=ink_c, w=iw)
    for k in range(5):  # facetas sugeridas
        ss.line(A.ell_pts(ex, ey, r * (0.25 + 0.15 * k), r * (0.27 + 0.16 * k), math.radians(ang), 24,
                          -2.4, -0.7), (*EYE_D, int(a * 0.55)), max(1, s * 0.01))
    ss.circle(ex - r * 0.32, ey - r * 0.38, r * 0.2, fill=(*EYE_L, int(a * 0.9)))
    ss.circle(ex - r * 0.1, ey - r * 0.55, r * 0.08, fill=(255, 255, 255, a))
    # tromba
    ss.line(P([(-0.62, 0.22), (-0.66, 0.4)]), (*BODY_D, a), max(3, s * 0.05))
    ss.oval(*P([(-0.67, 0.42)])[0], s * 0.06, s * 0.03, 0, fill=(*BODY_D, a))
    # asas (vibram)
    ph = math.sin(t * 50) if wing is None else wing
    for k, off in enumerate((0.0, 0.1)):
        lift = 0.12 * ph + off
        wing_pts = A.spline([(-0.1, -0.22), (0.4, -0.42 - lift), (1.05, -0.34 - lift * 0.5), (1.1, -0.22),
                             (0.6, -0.16), (0.05, -0.16)], n=6)
        ss.poly(P(wing_pts), fill=(*WING, int(a * 0.42)), ink=(*BODY_D, int(a * 0.7)), w=max(1, s * 0.012))
        ss.line(P([(-0.05, -0.2), (0.5, -0.32 - lift * 0.8), (1.0, -0.28 - lift * 0.5)]), (*BODY_D, int(a * 0.5)),
                max(1, s * 0.01))


def fly_top(ss, x, y, s, t=0.0, ang=0.0, alpha=255, spread=0.0):
    """mosca vista de cima (cabeça para cima); s = meio comprimento"""
    a = alpha
    def P(pts): return A.xf(pts, x, y, s, ang)
    for sgn in (-1, 1):
        for k, (by, fy) in enumerate([(-0.2, -0.55), (0.0, 0.05), (0.18, 0.6)]):
            fx = sgn * (0.55 + 0.15 * spread)
            ss.line(P([(sgn * 0.12, by), (sgn * 0.4, (by + fy) / 2 - 0.05), (fx, fy)]), (*BODY_D, a), max(3, s * 0.05))
    ss.oval(*P([(0, 0.4)])[0], s * 0.24, s * 0.4, math.radians(ang), fill=(*BODY, a), ink=INK, w=max(2, s * 0.03))
    ss.oval(*P([(0, -0.1)])[0], s * 0.25, s * 0.24, math.radians(ang), fill=(*BODY_L, a), ink=INK, w=max(2, s * 0.03))
    for k in (-1, 0, 1):
        ss.line(P([(k * 0.08, -0.3), (k * 0.08, 0.08)]), (*BODY_D, a), max(2, s * 0.035))
    for sgn in (-1, 1):
        ss.oval(*P([(sgn * 0.14, -0.42)])[0], s * 0.14, s * 0.12, math.radians(ang), fill=(*EYE, a), ink=INK,
                w=max(2, s * 0.03))
        wv = 0.06 * math.sin(t * 50)
        ss.poly(P(A.spline([(sgn * 0.1, -0.1), (sgn * (0.55 + wv), 0.2), (sgn * (0.45 + wv), 0.85), (sgn * 0.1, 0.4)],
                           n=6)), fill=(*WING, int(a * 0.45)), ink=(*BODY_D, int(a * 0.6)), w=max(1, s * 0.012))


# ======================================================================= a mão gigante
def hand(ss, cx, cy, s, alpha=255, ang=0.0):
    """palma aberta vista de baixo, dedos para cima; s = meia largura da palma"""
    a = alpha
    def P(pts): return A.xf(pts, cx, cy, s, ang)
    for k, (fx, ln) in enumerate([(-0.72, 1.1), (-0.25, 1.35), (0.22, 1.28), (0.66, 1.0)]):
        ss.poly(P(A.spline([(fx - 0.2, -0.6), (fx - 0.2, -0.6 - ln), (fx, -0.75 - ln), (fx + 0.2, -0.6 - ln),
                            (fx + 0.2, -0.6)], n=5)), fill=(*SKIN, a), ink=(*INK, a), w=max(4, s * 0.03))
        for j in (0.45, 0.85):
            ss.line(P([(fx - 0.12, -0.6 - ln * j), (fx + 0.12, -0.6 - ln * j)]), (*SKIN_D, a), max(3, s * 0.018))
    ss.poly(P(A.spline([(-0.95, -0.7), (0.9, -0.7), (1.0, 0.3), (0.6, 0.95), (-0.5, 1.0), (-1.0, 0.4)], n=6)),
            fill=(*SKIN, a), ink=(*INK, a), w=max(4, s * 0.03))
    # polegar
    ss.poly(P(A.spline([(0.85, 0.2), (1.5, -0.2), (1.7, -0.05), (1.2, 0.55), (0.8, 0.7)], n=5)),
            fill=(*SKIN, a), ink=(*INK, a), w=max(4, s * 0.03))
    # linhas da palma
    ss.line(P(A.spline([(-0.8, -0.25), (-0.2, -0.1), (0.5, -0.3)], n=6, closed=False)), (*SKIN_D, a), max(3, s * 0.02))
    ss.line(P(A.spline([(-0.75, 0.05), (0.0, 0.2), (0.6, 0.5)], n=6, closed=False)), (*SKIN_D, a), max(3, s * 0.02))


# ======================================================================= cenário
def kitchen_bg():
    def mk():
        img = A.vgrad(W, H, [(0, WALL0), (TABLE_Y / H - 0.001, WALL1), (TABLE_Y / H, RED), (1, RED_D)])
        ss = SS(W, H, s=1)
        # azulejos na parede
        for y in range(80, TABLE_Y - 40, 150):
            ss.line([(0, y), (W, y)], (230, 180, 90, 120), 4)
        for x in range(0, W, 150):
            ss.line([(x, 40), (x, TABLE_Y - 40)], (230, 180, 90, 90), 4)
        # janela com luz da manhã
        ss.rrect(660, 160, 1040, 640, 20, fill=(200, 236, 255), ink=(255, 255, 255), w=16)
        ss.line([(850, 160), (850, 640)], (255, 255, 255), 14); ss.line([(660, 400), (1040, 400)], (255, 255, 255), 14)
        img.alpha_composite(ss.get())
        # toalha xadrez em perspectiva
        tb = Image.new("RGBA", (W, H - TABLE_Y), (0, 0, 0, 0))
        arr = np.zeros((H - TABLE_Y, W, 4), np.uint8)
        yy, xx = np.mgrid[0:H - TABLE_Y, 0:W].astype(np.float32)
        z = 1.0 / (yy / (H - TABLE_Y) * 3.0 + 0.25)  # profundidade
        u = (xx - W / 2) * z / 140.0; v = z * 3.2
        cu = (np.floor(u) % 2); cv = (np.floor(v) % 2)
        col = np.where((cu + cv)[..., None] == 1, np.array([*RED, 255], np.float32),
                       np.where((cu * cv)[..., None] == 1, np.array([*RED_D, 255], np.float32),
                                np.array([*CREAM, 255], np.float32)))
        shade = (0.75 + 0.25 * (yy / (H - TABLE_Y)))[..., None]
        col[..., :3] *= shade
        arr[:] = np.clip(col, 0, 255).astype(np.uint8)
        tb = Image.fromarray(arr, "RGBA")
        img.paste(tb, (0, TABLE_Y))
        return img
    return cached("kit", mk).copy()


def hand_y(t):
    return 230 + 70 * t  # descida lenta (nunca chega)


def hook_frame(t):
    img = kitchen_bg()
    hy = hand_y(t)
    # sombra da mão crescendo na toalha
    sh = SS(W, H, s=1)
    k = clamp01((hy - 100) / 500)
    sh.ellipse(560, 1560, 260 + 200 * k, 70 + 50 * k, fill=(30, 0, 0, int(60 + 70 * k)))
    img.alpha_composite(sh.get().filter(ImageFilter.GaussianBlur(30)))
    # poeira brilhando na luz
    ss = SS(W, H, s=1)
    rng = np.random.default_rng(5)
    for j in range(40):
        x = (rng.uniform(0, W) + 12 * t * rng.uniform(-1, 1)) % W
        y = (rng.uniform(100, 1100) + 6 * t) % 1100
        ss.circle(x, y, rng.uniform(2, 5), fill=(255, 255, 240, 150))
    img.alpha_composite(ss.get())
    # a mão (com leve desfoque de movimento)
    ss = SS(W, H, s=2)
    hand(ss, 560, hy, 300, ang=-6)
    hi = ss.get().filter(ImageFilter.GaussianBlur(2.5))
    img.alpha_composite(hi)
    # a mosca na toalha
    ss = SS(W, H, s=2)
    fly(ss, 540, 1450, 250, t=t, eye=1.15)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.38)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.06 + 0.015 * math.sin(lt * 0.8), dy=-6 * math.sin(lt * 0.6),
                 rot=0.5 * math.sin(lt * 0.5))


# ======================================================================= cena 2: 60 × 200
def strip(ss, y, n_vis, speed, lt, col, label, num, numcol):
    fw = 1080 / n_vis
    off = (lt * speed) % fw
    ss.rect(0, y - 120, W, y + 120, (30, 26, 30, 235))
    for k in range(-1, n_vis + 2):
        x0 = k * fw - off
        ss.rrect(x0 + 6, y - 92, x0 + fw - 6, y + 92, 10, fill=(*col, 255), ink=INK, w=3)
        # o mesmo quadro: uma mão que desce de pouquinho em pouquinho
        hx = x0 + fw / 2; frac = ((k + lt * speed / fw) % 12) / 12
        ss.circle(hx, y - 50 + 90 * frac, min(fw * 0.25, 30), fill=(*SKIN, 255))
    for x in range(0, W, 46):
        ss.rect(x + 10, y - 114, x + 30, y - 102, (230, 230, 230, 255))
        ss.rect(x + 10, y + 102, x + 30, y + 114, (230, 230, 230, 255))
    ss.text((40, y + 185), label, 70, "anton", fill=(255, 255, 255), anchor="lm", stroke=7)
    ss.text((1040, y + 185), num, 110, "anton", fill=numcol, anchor="rm", stroke=8)


def count(ctx, lt):
    img = A.vgrad(W, H, [(0, (255, 214, 120)), (1, (226, 90, 60))])
    t200 = ctx.wt("200")
    ss = SS(W, H, s=2)
    strip(ss, 560, 4, 160, lt, (255, 240, 220), "VOCÊ", "60", (255, 255, 255))
    u = ease(clamp01((lt - t200 + 0.6) / 0.6))
    if u > 0:
        strip(ss, 1390, int(lerp(4, 14, u)), 900, lt, (255, 230, 200), "EU", "200+", YEL)
    ss.text((540, 1740), "imagens por segundo", 60, "mont-Black", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: Visão do Bicho (câmera lenta)
def vision(ctx, lt):
    img = kitchen_bg()
    tp = ctx.wt("pisca")
    # lâmpada no teto que pisca (devagar, como a mosca vê)
    on = 0.5 + 0.5 * math.cos(2 * math.pi * lt * 3.0)
    flick = clamp01((lt - tp + 0.4) / 0.4)
    level = 1 - flick * (1 - on)
    ss = SS(W, H, s=2)
    ss.line([(330, 0), (330, 400)], (40, 40, 40), 8)
    ss.poly([(250, 400), (410, 400), (450, 480), (210, 480)], fill=(60, 60, 70), ink=INK, w=5)
    ss.circle(330, 500, 50, fill=(255, 255, int(200 + 55 * level)))
    img.alpha_composite(A.glow(420, (255, 250, 210), int(60 + 190 * level)), (330 - 420, 500 - 420))
    # gota da torneira quase parada no ar
    ss.rrect(860, 520, 1100, 560, 16, fill=(190, 196, 206), ink=INK, w=5)
    ss.rrect(860, 520, 900, 640, 12, fill=(190, 196, 206), ink=INK, w=5)
    gy = 690 + 25 * lt
    ss.poly(A.spline([(880, gy - 46), (902, gy), (880, gy + 20), (858, gy)], n=6), fill=(170, 220, 255, 230),
            ink=(80, 140, 200), w=4)
    img.alpha_composite(ss.get())
    # a mão parada lá em cima, descendo quase nada
    ss = SS(W, H, s=2)
    hand(ss, 800, 120 + 18 * lt, 230, ang=-10)
    img.alpha_composite(ss.get())
    # escurece no "apagado" da lâmpada
    img.alpha_composite(Image.new("RGBA", (W, H), (20, 10, 40, int(170 * (1 - level)))))
    # patas e tromba na borda de baixo (POV)
    ss = SS(W, H, s=2)
    for sgn in (-1, 1):
        ss.line([(540 + sgn * 220, H + 40), (540 + sgn * 330, 1700), (540 + sgn * 470, 1760)], BODY_D, 34)
        for j in range(6):
            px = 540 + sgn * (240 + j * 18); py = H - j * 40
            ss.line([(px, py), (px + sgn * 26, py - 20)], INK, 5)
    ss.line([(540, H + 20), (540, 1720)], BODY_D, 40)
    ss.oval(540, 1710, 60, 26, 0, fill=BODY_D)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.04 + 0.02 * math.sin(lt * 1.5), dx=5 * math.sin(lt * 2))


# ======================================================================= cena 4: milhares de olhinhos
def eyes(ctx, lt):
    img = A.vgrad(W, H, [(0, (60, 30, 30)), (1, (20, 8, 10))])
    to = ctx.wt("olhinhos")
    z = lerp(1.0, 1.6, easeio(clamp01(lt / max(1.0, ctx.dur))))
    ss = SS(W, H, s=2)
    ex, ey = 520, 860
    R = 520 * z
    ss.circle(ex, ey, R + 18, fill=INK)
    ss.circle(ex, ey, R, fill=EYE)
    # facetas hexagonais (acendem em onda a partir de "olhinhos")
    r = 34
    wave = clamp01((lt - to + 0.5) / 1.2)
    for j in range(-22, 23):
        for i in range(-20, 21):
            cx = ex + i * r * 1.5 * z
            cy = ey + (j + 0.5 * (i % 2)) * r * 1.732 * z
            d = math.hypot(cx - ex, cy - ey)
            if d > R - r * z: continue
            lit = clamp01(wave * 1.6 - d / R)
            col = A.mixc(EYE, EYE_L, 0.25 + 0.6 * lit)
            pts = [(cx + r * z * 0.92 * math.cos(math.pi / 3 * k), cy + r * z * 0.92 * math.sin(math.pi / 3 * k))
                   for k in range(6)]
            ss.poly(pts, fill=col, ink=EYE_D, w=max(2, 3 * z))
    # brilho
    ss.oval(ex - R * 0.35, ey - R * 0.45, R * 0.22, R * 0.12, -0.6, fill=(255, 255, 255, 110))
    img.alpha_composite(ss.get())
    ss = SS(W, H, s=2)
    ss.text((540, 1520), "~4 mil por olho", 80, "anton", fill=YEL, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), rot=2 * math.sin(lt * 0.8))


# ======================================================================= cena 5: o sinal chega mais rápido
def xray_bg():
    return cached("xr", lambda: A.vgrad(W, H, [(0, XR1), (1, XR0)])).copy()


def grid(img, a=36):
    ss = SS(W, H, s=1)
    for x in range(0, W, 90): ss.line([(x, 0), (x, H)], (*XRL, a), 2)
    for y in range(0, H, 90): ss.line([(0, y), (W, y)], (*XRL, a), 2)
    img.alpha_composite(ss.get())


def lane(ss, y, label, period, lt, col_lbl):
    ss.text((90, y - 140), label, 66, "anton", fill=col_lbl, anchor="lm", stroke=6)
    # olho -> nervo -> cérebro
    ss.circle(150, y, 70, fill=(255, 255, 255, 230), ink=XRL, w=6)
    ss.circle(170, y, 30, fill=(20, 30, 60))
    ss.oval(920, y, 110, 90, 0, fill=(255, 170, 200, 200), ink=(255, 220, 230), w=6)
    for k in range(5):
        ss.line(A.ell_pts(920, y, 40 + k * 14, 30 + k * 11, 0, 20, 0.3, 2.8), (200, 100, 140, 200), 4)
    ss.line([(220, y), (810, y)], (*XRL, 200), 14)
    v = (lt / period) % 1
    n = 6 if period < 0.5 else 1
    for k in range(n):
        x = lerp(220, 810, (v + k / n) % 1)
        ss.circle(x, y, 26, fill=(*YEL, 255))


def nerve(ctx, lt):
    img = xray_bg(); grid(img)
    tr = ctx.wt("rápido")
    ss = SS(W, H, s=2)
    lane(ss, 560, "VOCÊ", 1.2, lt, (255, 255, 255))
    if lt > max(0.0, tr - 1.2):
        lane(ss, 1480, "EU", 0.18, lt, YEL)
    img.alpha_composite(ss.get())
    # brilho dos pulsos
    gl = SS(W, H, s=1)
    gl.line([(220, 1480), (810, 1480)], (*YEL, 70 if lt > tr - 1.2 else 0), 50)
    img.alpha_composite(gl.get().filter(ImageFilter.GaussianBlur(18)))
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 6: a sombra cresce (de cima)
def table_top():
    def mk():
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        cu = np.floor(xx / 180) % 2; cv = np.floor(yy / 180) % 2
        col = np.where((cu + cv)[..., None] == 1, np.array(RED, np.float32),
                       np.where((cu * cv)[..., None] == 1, np.array(RED_D, np.float32), np.array(CREAM, np.float32)))
        # textura de tecido
        col += (np.sin(xx * 0.9) * np.sin(yy * 0.9) * 6)[..., None]
        return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
    return cached("tt", mk).copy()


def shadow(ctx, lt):
    img = table_top()
    u = easeio(clamp01(lt / max(1.0, ctx.dur)))
    sh = SS(W, H, s=1)
    r = lerp(200, 820, u)
    sh.ellipse(560, 960, r, r * 0.9, fill=(20, 0, 10, int(90 + 110 * u)))
    img.alpha_composite(sh.get().filter(ImageFilter.GaussianBlur(40 - 20 * u)))
    ss = SS(W, H, s=2)
    fly_top(ss, 540, 960, 240, t=lt)
    # anéis de alerta saindo dos olhos
    for k in range(3):
        v = (lt * 1.5 + k / 3) % 1
        ss.line(A.ell_pts(540, 860, 120 + 300 * v, 120 + 300 * v, 0, 40), (255, 255, 255, int(160 * (1 - v))), 6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.08 * u, dx=4 * math.sin(lt * 11) * u)


# ======================================================================= cena 7: pulo para o lado contrário
def legs(ctx, lt):
    img = kitchen_bg()
    tj = ctx.wt("pulei")
    ss = SS(W, H, s=2)
    # a mão chegando pela esquerda (lenta)
    hand(ss, -120 + 50 * lt, 900, 300, ang=-80)
    img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(2)))
    crouch = ease(clamp01(lt / max(0.4, tj - 0.1)))
    j = clamp01((lt - tj) / 0.6)
    jx = 540 + 360 * ease(j); jy = 1420 - 560 * math.sin(math.pi * 0.5 * ease(j))
    ss = SS(W, H, s=2)
    if j > 0:
        for k in range(6):  # rastro
            uu = max(0.0, ease(j) - k * 0.06)
            ss.circle(540 + 360 * uu, 1420 - 560 * math.sin(math.pi * 0.5 * uu), 50 - 6 * k,
                      fill=(255, 255, 255, 90 - 14 * k))
    fly(ss, jx, jy, 220, t=lt, eye=1.1, crouch=crouch * (1 - j), ang=-25 * ease(j))
    if j <= 0:
        A.arrow(ss, 640, 1240, 900, 1000, (255, 255, 255, int(230 * crouch)), w=34)
    img.alpha_composite(ss.get())
    # cronômetro
    ss = SS(W, H, s=2)
    sec = min(0.2, lt / max(0.4, tj + 0.2) * 0.2)
    ss.circle(860, 1620, 120, fill=(255, 255, 255), ink=INK, w=8)
    a = -math.pi / 2 + 2 * math.pi * sec / 0.2
    ss.line([(860, 1620), (860 + 90 * math.cos(a), 1620 + 90 * math.sin(a))], RED, 12)
    ss.text((620, 1620), f"{sec:.1f} s".replace(".", ","), 90, "anton", fill=YEL, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.03 + 0.02 * lt)


# ======================================================================= cena 8: relógios
def clock(ss, cx, cy, r, speed, lt, label, col):
    ss.circle(cx, cy, r, fill=(255, 250, 240), ink=INK, w=8)
    for k in range(12):
        a = 2 * math.pi * k / 12
        ss.line([(cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82),
                 (cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95)], INK, 5)
    a = -math.pi / 2 + lt * speed
    ss.line([(cx, cy), (cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8)], col, 12)
    ss.circle(cx, cy, 14, fill=INK)
    ss.text((cx, cy + r + 70), label, 56, "anton", fill=(255, 255, 255), stroke=6)


def clocks(ctx, lt):
    img = A.vgrad(W, H, [(0, (120, 40, 60)), (1, (40, 14, 30))])
    td = ctx.wt("devagar")
    ss = SS(W, H, s=2)
    clock(ss, 300, 600, 180, 2 * math.pi / 3, lt, "VOCÊ", (60, 60, 60))
    clock(ss, 780, 600, 180, 2 * math.pi * 1.2, lt, "EU", RED)
    # embaixo: a mesma bolinha caindo, vista por você (1 borrão) e por mim (vários quadros)
    ss.rrect(80, 1290, 520, 1800, 30, fill=(255, 255, 255, 40), ink=(255, 255, 255), w=5)
    ss.rrect(560, 1290, 1000, 1800, 30, fill=(255, 255, 255, 40), ink=(255, 255, 255), w=5)
    v = (lt * 0.7) % 1
    ss.rrect(285, 1320 + 360 * v, 315, 1380 + 360 * v + 60, 15, fill=(255, 200, 160, 200))
    u = ease(clamp01((lt - td + 0.8) / 0.6))
    for k in range(12):
        yy = 1330 + k * 36
        if yy > 1330 + 430 * v: break
        ss.circle(780, yy, 26, fill=(255, 200, 160, int(255 * (0.25 + 0.75 * u if k == int(v * 12) else 0.25 * u + 0.1))))
    ss.circle(780, 1330 + 430 * v, 30, fill=SKIN, ink=INK, w=4)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * math.sin(lt))


# ======================================================================= cena 9: loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.6)))
    img = hook_frame(tr)
    return A.cam(img, zoom=lerp(1.25, 1.06 + 0.015 * math.sin(tr * 0.8), u), dy=-6 * math.sin(tr * 0.6) * u,
                 rot=0.5 * math.sin(tr * 0.5) * u)


# ======================================================================= capa
def cover_bg(cv):
    img = kitchen_bg()
    ss = SS(W, H, s=2)
    hand(ss, 560, 260, 330, ang=-6)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 820) * 0.5
    w, h = int(s * 2.3), int(s * 1.9)
    ss = SS(w, h, s=2)
    fly(ss, w * 0.52, h * 0.5, s, t=0.3, eye=1.35, wing=0.6)
    return ss.get()
