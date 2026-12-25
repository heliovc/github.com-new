"""Dia 33A — "E se você fosse um ácaro no travesseiro?" (formato CURTO; paleta: quarto de madrugada azul-marinho com
luz âmbar de abajur, fronha listrada mostarda × verde-água sobre tecido marfim, ácaro creme-pêssego translúcido,
escamas de pele rosadas; Visão do Bicho em preto com o toque em magenta e o cheiro em laranja; raio-X ameixa com o
vapor em verde (ar/água); ar seco em ocre-deserto; microscópio com fundo lilás-gelo e bolinhas de cocô café).

Cenas: hook (macro na trama da fronha: o ácaro andando entre fios gigantes, um fio de cabelo cruzando a tela), skin
(escamas de pele caindo como neve; o ácaro agarra uma), vision (Visão do Bicho: tudo preto, as pontas das patas e os
pelos na borda; cada toque acende anéis magenta e a escama brilha em laranja pelo cheiro), drink (gota de água com X;
vapor verde entrando no ácaro), breath (a pessoa dormindo de perfil, o bafo verde e o medidor de umidade subindo),
gland (raio-X: duas glândulas perto das patas da frente sugando vapor verde), dry (medidor cai abaixo de 50%, cor
vira ocre e o ácaro murcha), poop (microscópio: o ácaro deixando bolinhas de cocô; "ALERGIA = COCÔ"), pollen (bolinha
× grão de pólen do mesmo tamanho → lençol sacudido e partículas no feixe do abajur), loop (fronha limpa, termômetro
60 °C → volta ao início).
Fatos: Arlian 1992 (água do vapor do ar, 65–70%, glândulas supracoxais); StatPearls (Der p 1 nas fezes, dieta de
escamas de pele); fezes de 10–40 µm (pólen); ATS 2007 (lavar a 60 °C mata todos).
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

NAVY0 = (16, 22, 58); NAVY1 = (34, 48, 104); LAMP = (255, 178, 82); LAMP_L = (255, 222, 150)
FAB = (240, 232, 212); FAB_D = (206, 196, 172); MUST = (226, 176, 52); TEAL = (104, 196, 182)
MITE = (248, 218, 190); MITE_D = (216, 172, 142); MITE_L = (255, 240, 222); HAIR = (120, 84, 54)
FLAKE = (252, 222, 206); FLAKE_D = (230, 186, 170)
MAG = (255, 70, 176); ORNG = (255, 150, 50)
XR0 = (30, 12, 40); XR1 = (70, 32, 86); VAP = (90, 232, 160)
OCHRE0 = (196, 138, 52); OCHRE1 = (238, 196, 110)
MIC0 = (226, 222, 246); POOP = (124, 82, 50); POLL = (250, 200, 40)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= ácaro visto de cima (frente para -y)
def mite(ss, x, y, s, t=0.0, rot=0.0, walk=1.0, col=MITE, shrink=0.0, alpha=255, legs=True):
    """origem = centro do corpo. shrink 0..1 murcha (ar seco)."""
    P = lambda q: A.xf(q, x, y, s, rot, 1)
    iw = max(2, s * 0.03)
    ink = (*INK, alpha)
    bx, by = 0.56 * (1 - 0.18 * shrink), 0.74 * (1 - 0.1 * shrink)
    c = (*col, alpha); cd = (*MITE_D, alpha) if col == MITE else (*A.mixc(col, INK, 0.2), alpha)
    if legs:
        # 4 pares de patas: 2 para a frente, 2 para trás; 3 segmentos, passo alternado
        for k, (ay, a0, ln, bend) in enumerate([(-0.42, -0.95, 0.66, -0.5), (-0.2, -0.35, 0.62, -0.45),
                                                (0.2, 0.35, 0.6, 0.45), (0.42, 0.9, 0.62, 0.5)]):
            for sg in (-1, 1):
                ph = t * 9 * walk + k * 1.6 + (0 if sg > 0 else math.pi)
                a = a0 + 0.2 * math.sin(ph) * walk
                ax = sg * bx * math.sqrt(max(0.0, 1 - (ay / by) ** 2)) * 0.92
                pts = [(ax, ay)]
                for j, L in enumerate((ln * 0.42, ln * 0.34, ln * 0.28)):
                    pts.append((pts[-1][0] + sg * math.cos(a) * L, pts[-1][1] + math.sin(a) * L))
                    a += bend
                PP = P(pts)
                ss.line(PP, ink, s * 0.11)
                ss.line(PP, cd, s * 0.07)
                for q in PP[1:-1]: ss.circle(*q, s * 0.045, fill=c, ink=ink, w=iw * 0.6)
                # pelinho na ponta (pulvilo)
                ss.circle(*PP[-1], s * 0.04, fill=(*MITE_L, alpha), ink=ink, w=iw * 0.5)
    # pelos longos de trás
    for sg in (-1, 1):
        for k, (ox, L) in enumerate(((0.18, 0.9), (0.36, 0.7))):
            wob = 0.05 * math.sin(t * 4 + k + sg)
            ss.line(P([(sg * ox, by * 0.9), (sg * (ox + 0.1) + wob, by + L)]), ink, max(2, s * 0.022))
    # gnatossomo (boquinha) na frente
    ss.ellipse(*P([(0, -by - 0.1)])[0], s * 0.2, s * 0.17, fill=cd, ink=ink, w=iw)
    for sg in (-1, 1):
        ss.line(P([(sg * 0.07, -by - 0.18), (sg * 0.1, -by - 0.3)]), ink, max(2, s * 0.04))
    # corpo
    pts = A.ell_pts(0, 0, bx, by, 0, n=48)
    if shrink > 0:
        pts = [(px * (1 + 0.06 * shrink * math.sin(i * 1.7)), py * (1 + 0.05 * shrink * math.cos(i * 2.3)))
               for i, (px, py) in enumerate(pts)]
    ss.poly(P(pts), fill=c, ink=ink, w=iw)
    # estrias da cutícula (impressão digital)
    for k in range(-4, 5):
        yy = k * by * 0.18
        ww = bx * math.sqrt(max(0.0, 1 - (yy / by) ** 2)) * 0.82
        if ww < 0.05: continue
        arc = [(lerp(-ww, ww, v), yy + 0.05 * math.sin(v * math.pi) * (1 + shrink)) for v in np.linspace(0, 1, 9)]
        ss.line(P(arc), (*MITE_D, int(alpha * 0.55)), max(1, s * 0.018))
    # brilho translúcido
    ss.ellipse(*P([(-bx * 0.32, -by * 0.42)])[0], s * bx * 0.28, s * by * 0.22, fill=(255, 255, 255, int(alpha * 0.45)))
    # pelos curtos dos lados
    for sg in (-1, 1):
        for k in range(4):
            yy = -0.5 + k * 0.33
            xx = sg * bx * math.sqrt(max(0.0, 1 - (yy / by) ** 2))
            ss.line(P([(xx, yy), (xx + sg * 0.16, yy - 0.05)]), ink, max(1, s * 0.016))
    return P([(0, -by - 0.25)])[0]


# ======================================================================= tecido da fronha (macro)
def fabric_bg(key="fab"):
    """trama de fios gigantes, listras mostarda × verde-água, luz âmbar do abajur."""
    def mk():
        im = Image.new("RGBA", (W, H), (*NAVY0, 255))
        ss = SS(W, H, s=1)
        P = 120
        for r in range(-1, H // P + 2):
            for c in range(-1, W // P + 2):
                x0, y0 = c * P, r * P
                stripe = (c // 3) % 2
                col = MUST if stripe else TEAL
                if (r + c) % 2:
                    ss.rrect(x0 + 6, y0 + 22, x0 + P - 6, y0 + P - 22, 40, fill=col, ink=INK, w=4)
                    for j in range(3):
                        ss.line([(x0 + 18, y0 + 40 + j * 20), (x0 + P - 18, y0 + 40 + j * 20)],
                                A.mixc(col, (255, 255, 255), 0.35), 4)
                else:
                    ss.rrect(x0 + 22, y0 + 6, x0 + P - 22, y0 + P - 6, 40, fill=A.mixc(col, FAB, 0.45), ink=INK, w=4)
                    for j in range(3):
                        ss.line([(x0 + 40 + j * 20, y0 + 18), (x0 + 40 + j * 20, y0 + P - 18)],
                                A.mixc(col, (255, 255, 255), 0.55), 4)
        im.alpha_composite(ss.get())
        im.alpha_composite(A.rgrad(1100, [(0, (*LAMP, 120)), (1, (*LAMP, 0))], w=W, h=H, cx=900, cy=250))
        im.alpha_composite(Image.new("RGBA", (W, H), (*NAVY0, 50)))
        return im
    return cached(key, mk).copy()


def flake(ss, x, y, s, rot=0.0, col=FLAKE, alpha=255):
    pts = [(math.cos(a) * (1 + 0.25 * math.sin(a * 3 + rot)), 0.7 * math.sin(a) * (1 + 0.2 * math.cos(a * 5)))
           for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
    ss.poly(A.xf(pts, x, y, s, rot * 40, 1), fill=(*col, alpha), ink=(*INK, alpha), w=max(2, s * 0.06))
    ss.line(A.xf([(-0.5, -0.1), (0.4, 0.15)], x, y, s, rot * 40, 1), (*FLAKE_D, alpha), max(2, s * 0.08))


def hairline(ss, t, y0=300):
    pts = [(lerp(-80, W + 80, v), y0 + 260 * v + 30 * math.sin(v * 4 + t * 0.8)) for v in np.linspace(0, 1, 20)]
    ss.line(pts, INK, 74)
    ss.line(pts, HAIR, 60)
    ss.line([(x, y - 14) for x, y in pts], (190, 140, 96), 12)


# ======================================================================= cena 1: gancho
def hook_frame(t, with_mite=True):
    img = fabric_bg()
    ss = SS(W, H, s=2)
    hairline(ss, t)
    rng = np.random.default_rng(33)
    for k in range(6):
        flake(ss, rng.uniform(80, W - 80), rng.uniform(1380, 1820), rng.uniform(40, 80), rng.uniform(0, 6))
    if with_mite:
        mite(ss, 540 + 18 * math.sin(t * 0.7), 840, 340, t=t, rot=6 * math.sin(t * 0.8))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.4))


# ======================================================================= cena 2: escamas de pele caindo
def skin(ctx, lt):
    img = fabric_bg()
    img.alpha_composite(A.vgrad(W, H, [(0, (250, 206, 186, 210)), (0.3, (250, 206, 186, 0)), (1, (0, 0, 0, 0))]))
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(7)
    for k in range(16):
        x0 = rng.uniform(0, W); sp = rng.uniform(250, 420); ph = rng.uniform(0, 2000)
        yy = (ph + lt * sp) % (H + 300) - 200
        flake(ss, x0 + 50 * math.sin(lt * 1.5 + k), yy, rng.uniform(40, 90), lt * 0.8 + k)
    tb = ctx.wt("banquete")
    g = ease(clamp01((lt - tb + 0.3) / 0.5))
    mx, my = mite(ss, 540, 860, 320, t=lt, walk=1 - 0.7 * g)
    flake(ss, mx, my - 40 * (1 - g) - 20, 110, 0.3)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.05 * g, cy=900)


# ======================================================================= cena 3: Visão do Bicho (sem olhos)
def vision(ctx, lt):
    img = Image.new("RGBA", (W, H), (6, 4, 10, 255))
    ss = SS(W, H, s=2)
    tt = ctx.wt("toque"); tc = ctx.wt("cheiro")
    # anéis de toque onde as patas pisam
    for k, (px, py) in enumerate([(220, 1500), (860, 1500), (160, 1100), (920, 1120), (300, 1750), (780, 1760)]):
        ph = (lt * 1.3 + k * 0.37) % 1.0
        for j in range(3):
            r = 40 + 260 * ((ph + j / 3) % 1.0)
            al = int(220 * (1 - ((ph + j / 3) % 1.0)) * clamp01((lt - tt + 1.0) / 0.6))
            ss.ellipse(px, py, r, r * 0.5, ink=(*MAG, al), w=8)
        # trama sentida pelo toque, em magenta
        if k < 4:
            ss.rrect(px - 90, py - 26, px + 90, py + 26, 26, ink=(*MAG, int(120 * clamp01((lt - tt + 0.8) / 0.6))), w=5)
    # escama lá na frente acendendo pelo cheiro
    g = ease(clamp01((lt - tc + 0.6) / 0.6))
    img.alpha_composite(A.rgrad(300, [(0, (*ORNG, int(200 * g))), (1, (*ORNG, 0))]), (540 - 300, 640 - 300))
    flake(ss, 540, 640, 120, 0.4, col=A.mixc((40, 30, 30), ORNG, g))
    for k in range(4):
        ph = lt * 1.6 + k * 1.5
        pts = [(540 + (k - 1.5) * 60 * v + 50 * math.sin(v * 6 + ph) * v, lerp(700, 1500, v)) for v in np.linspace(0, 1, 30)]
        ss.line(pts, (*ORNG, int(150 * g * (0.5 + 0.5 * math.sin(ph)))), 20)
    # patas da frente e pelos na borda de baixo (POV)
    for sg in (-1, 1):
        wob = 30 * math.sin(lt * 6 + sg)
        leg = [(540 + sg * 160, H + 60), (540 + sg * 300, 1650 + wob), (540 + sg * 360, 1450 + wob)]
        ss.line(leg, INK, 60); ss.line(leg, MITE_D, 44)
        ss.circle(*leg[1], 30, fill=MITE, ink=INK, w=5)
        ss.circle(*leg[2], 24, fill=A.mixc(MITE_L, MAG, 0.5 + 0.5 * math.sin(lt * 6 + sg)), ink=INK, w=5)
        for j in range(3):
            ss.line([leg[2], (leg[2][0] + sg * (30 + 25 * j), leg[2][1] - 60 + 10 * j)], (*MITE_L, 220), 5)
    ss.ellipse(540, H + 40, 200, 140, fill=MITE_D, ink=INK, w=6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.6), zoom=1.02 + 0.04 * g)


# ======================================================================= cena 4: não bebe água
def drink(ctx, lt):
    img = fabric_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (*NAVY0, 120)))
    ss = SS(W, H, s=2)
    ta = ctx.wt("água"); tu = ctx.wt("umidade")
    x = ease(clamp01((lt - ta) / 0.3)); v = ease(clamp01((lt - tu + 0.3) / 0.6))
    # gota de água (azul) com X
    dx, dy = 840, 680
    ss.poly([(dx, dy - 150), (dx + 95, dy + 10), (dx + 80, dy + 80), (dx, dy + 120), (dx - 80, dy + 80), (dx - 95, dy + 10)],
            fill=(110, 180, 255), ink=INK, w=6)
    ss.circle(dx - 30, dy + 20, 22, fill=(230, 245, 255))
    if x > 0:
        al = int(255 * x)
        ss.line([(dx - 150, dy - 150), (dx + 150, dy + 150)], (230, 40, 40, al), 34)
        ss.line([(dx + 150, dy - 150), (dx - 150, dy + 150)], (230, 40, 40, al), 34)
    # vapor verde entrando no ácaro
    mx, my = 420, 900
    for k in range(12):
        ph = (lt * 0.6 + k / 12) % 1.0
        a = k * 2.4
        r = lerp(620, 60, ph)
        px, py = mx + r * math.cos(a + ph * 2), my + r * 0.8 * math.sin(a + ph * 2)
        ss.circle(px, py, lerp(30, 8, ph), fill=(*VAP, int(200 * v * (1 - ph * 0.6))))
    mite(ss, mx, my, 320, t=lt, walk=0.4)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.04 * v, cx=mx, cy=my)


# ======================================================================= cena 5: pessoa dormindo, bafo úmido
def gauge(ss, x, y, val, col_hi=VAP, label="UMIDADE"):
    ss.rrect(x - 150, y - 360, x + 150, y + 120, 40, fill=(255, 255, 255, 235), ink=INK, w=6)
    ss.rrect(x - 50, y - 300, x + 50, y + 20, 40, fill=(220, 220, 230), ink=INK, w=5)
    hh = 320 * clamp01(val / 100)
    ss.rrect(x - 44, y + 14 - hh, x + 44, y + 14, 36, fill=col_hi)
    ss.line([(x - 60, y + 20 - 320 * 0.5), (x + 60, y + 20 - 320 * 0.5)], INK, 5)
    ss.text((x, y + 72), f"{int(round(val))}%", 62, "anton", fill=INK)


def breath(ctx, lt):
    img = A.vgrad(W, H, [(0, NAVY0), (0.6, NAVY1), (1, NAVY0)])
    img.alpha_composite(A.rgrad(800, [(0, (*LAMP, 140)), (1, (*LAMP, 0))], w=W, h=H, cx=W, cy=300))
    ss = SS(W, H, s=2)
    b = clamp01(lt / max(1.0, ctx.dur))
    # travesseiro listrado
    ss.rrect(-60, 1180, 1140, 1640, 160, fill=FAB, ink=INK, w=8)
    for k in range(-1, 8):
        ss.line([(k * 170, 1200), (k * 170 + 60, 1620)], (*(MUST if k % 2 else TEAL), 200), 46)
    # cabeça dormindo de perfil (rosto para a direita)
    hx, hy = 400, 1060
    ss.ellipse(hx, hy, 260, 220, fill=(236, 180, 146), ink=INK, w=7)
    ss.ellipse(hx - 110, hy - 70, 220, 190, fill=(70, 44, 36), ink=INK, w=6)
    ss.poly([(hx + 240, hy - 30), (hx + 300, hy + 30), (hx + 236, hy + 50)], fill=(236, 180, 146), ink=INK, w=6)
    ss.line([(hx + 120, hy - 40), (hx + 180, hy - 34)], INK, 8)
    ss.line([(hx + 200, hy + 100), (hx + 240, hy + 96)], INK, 7)
    # bafo verde saindo
    for k in range(6):
        ph = (lt * 0.5 + k / 6) % 1.0
        cx = hx + 280 + 420 * ph; cy = hy + 100 + 60 * math.sin(ph * 6 + k)
        ss.circle(cx, cy, 30 + 70 * ph, ink=(*VAP, int(220 * (1 - ph))), w=10)
    # zZz
    for k in range(3):
        ph = (lt * 0.4 + k / 3) % 1.0
        ss.text((hx + 60 + 60 * k + 40 * ph, hy - 300 - 200 * ph), "z", 70 + 20 * k, "anton",
                fill=(255, 255, 255, int(255 * (1 - ph))))
    # ácaro pequenininho no travesseiro (escala)
    mite(ss, 860, 1420, 30, t=lt)
    ss.circle(860, 1420, 70, ink=(255, 255, 255, 220), w=6)
    gauge(ss, 890, 640, lerp(48, 78, ease(b)))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.03 * b)


# ======================================================================= cena 6: raio-X das glândulas
def xray_bg(key="xray"):
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (0.5, XR1), (1, XR0)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 90): ss.line([(k, 0), (k, H)], (170, 110, 190, 45), 2)
        for k in range(0, H, 90): ss.line([(0, k), (W, k)], (170, 110, 190, 45), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def gland(ctx, lt):
    img = xray_bg()
    lay = SS(W, H, s=2)
    mx, my, s = 540, 860, 460
    mite(lay, mx, my, s, t=lt, walk=0.25, col=(200, 170, 230))
    a = np.array(lay.get()); a[..., 3] = (a[..., 3] * 0.5).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a))
    ss = SS(W, H, s=2)
    tv = ctx.wt("vapor")
    u = ease(clamp01(lt / 0.6)); f = ease(clamp01((lt - tv + 0.8) / 0.6))
    for sg in (-1, 1):
        gx, gy = mx + sg * 0.42 * s, my - 0.38 * s
        pulse = 1 + 0.08 * math.sin(lt * 6 + sg)
        ss.circle(gx, gy, 56 * pulse * u, fill=(*VAP, 230), ink=INK, w=6)
        ss.circle(gx - 14, gy - 16, 16 * u, fill=(230, 255, 240, 220))
        # tubinho até a boca
        ss.line(A.spline([(gx, gy), (mx + sg * 60, my - 0.62 * s), (mx, my - 0.8 * s)], n=8, closed=False),
                (*VAP, int(200 * u)), 16)
        # vapor de fora sendo sugado
        for k in range(10):
            ph = (lt * 0.8 + k / 10) % 1.0
            ang = -math.pi / 2 + sg * (0.6 + 0.9 * (k % 5) / 5)
            r = lerp(420, 40, ph)
            ss.circle(gx + r * math.cos(ang) * sg * 0 + sg * r * abs(math.cos(ang)), gy + r * math.sin(ang) * 0.6,
                      lerp(22, 6, ph), fill=(*VAP, int(220 * (0.4 + 0.6 * f) * (1 - ph * 0.5))))
    if f > 0:
        A.paste_c(img, A.sticker("GLÂNDULAS SUPRACOXAIS", size=48, fg=INK, bg=(220, 255, 236)), 540, 1560, alpha=f)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.0 + 0.05 * u)


# ======================================================================= cena 7: ar seco
def dry(ctx, lt):
    ts = ctx.wt("seco"); ta = ctx.wt("abaixo")
    d = ease(clamp01((lt - ta + 0.2) / max(0.5, ts - ta + 0.4)))
    base = fabric_bg()
    warm = A.vgrad(W, H, [(0, OCHRE1), (1, OCHRE0)])
    img = Image.blend(base, warm, 0.25 + 0.5 * d)
    ss = SS(W, H, s=2)
    # rachaduras de secura
    if d > 0.2:
        rng = np.random.default_rng(5)
        for k in range(9):
            x0, y0 = rng.uniform(0, W), rng.uniform(1400, 1900)
            pts = [(x0, y0)]
            for j in range(5):
                pts.append((pts[-1][0] + rng.uniform(-80, 80), pts[-1][1] + rng.uniform(-60, 20)))
            ss.line(pts, (*(120, 70, 30), int(200 * d)), 6)
    col = A.mixc(MITE, (200, 186, 160), d)
    mite(ss, 430, 860, 330 * (1 - 0.15 * d), t=lt, walk=1 - d, col=col, shrink=d)
    # gotinhas saindo do corpo
    for k in range(6):
        ph = (lt * 0.9 + k / 6) % 1.0
        a = k * 1.05
        ss.circle(430 + (160 + 260 * ph) * math.cos(a), 860 + (200 + 260 * ph) * math.sin(a), 16 * (1 - ph),
                  fill=(110, 180, 255, int(220 * d * (1 - ph))))
    gauge(ss, 880, 1640, lerp(72, 38, d), col_hi=A.mixc(VAP, (230, 90, 40), d))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.04 * d, dx=8 * math.sin(lt * 20) * d * 0.3)


# ======================================================================= cena 8: microscópio, cocô
def micro_bg(key="micro"):
    def mk():
        im = Image.new("RGBA", (W, H), (*NAVY0, 255))
        disc = A.rgrad(500, [(0, (*MIC0, 255)), (0.85, (*A.mixc(MIC0, (170, 160, 210), 0.5), 255)), (1, (60, 50, 90, 255))])
        im.alpha_composite(disc, (540 - 500, 860 - 500))
        return im
    return cached(key, mk).copy()


def poop(ctx, lt):
    img = micro_bg()
    ss = SS(W, H, s=2)
    tc = ctx.wt("cocô"); ta = ctx.wt("alergia")
    g = ease(clamp01((lt - tc + 0.3) / 0.4))
    b = clamp01(lt / max(1.0, ctx.dur))
    # trilha de bolinhas
    mx = lerp(360, 640, ease(b)); my = lerp(960, 720, ease(b))
    for k in range(9):
        v = k / 8
        px = lerp(150, mx - 60, v); py = lerp(1210, my + 230, v) + 20 * math.sin(k * 1.7)
        if math.hypot(px - 540, py - 860) < 470:
            ss.circle(px, py, 24 + 8 * g, fill=POOP, ink=INK, w=4)
            ss.circle(px - 8, py - 8, 7, fill=(190, 140, 100))
    mite(ss, mx, my, 240, t=lt, rot=35, walk=0.9)
    # nariz espirrando (canto): só quando fala "alergia"
    s0 = ease(clamp01((lt - ta) / 0.4))
    if s0 > 0:
        A.paste_c(img, A.sticker("AAATCHIM!", size=64, fg=(230, 40, 60), bg=(255, 255, 255)), 540, 1560, alpha=s0)
    # régua 0,3 mm
    ss.line([(640, 1180), (880, 1180)], INK, 10)
    ss.text((760, 1236), "0,3 mm", 46, "anton", fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.08 * g, cx=mx - 100, cy=my + 100)


# ======================================================================= cena 9: pólen e lençol sacudido
def pollen_grain(ss, x, y, r, t=0.0):
    ss.circle(x, y, r, fill=POLL, ink=INK, w=5)
    for k in range(14):
        a = k * 2 * math.pi / 14 + t * 0.3
        ss.line([(x + r * math.cos(a), y + r * math.sin(a)), (x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a))], INK, 8)
        ss.circle(x + 0.55 * r * math.cos(a * 1.3), y + 0.55 * r * math.sin(a * 1.3), r * 0.08, fill=(220, 160, 20))


def pollen(ctx, lt):
    tp = ctx.wt("pólen"); ts = ctx.wt("sacode")
    sw = ease(clamp01((lt - ts + 0.4) / 0.4))
    # parte 1: comparação
    img1 = micro_bg()
    ss = SS(W, H, s=2)
    g = ease(clamp01((lt - tp + 0.4) / 0.4))
    ss.circle(360, 830, 140, fill=POOP, ink=INK, w=6)
    ss.circle(320, 790, 40, fill=(190, 140, 100))
    if g > 0:
        pollen_grain(ss, 740, 830, 140 * g, lt)
        ss.text((540, 830), "=", 140, "anton", fill=(*INK, int(255 * g)))
    ss.text((360, 1040), "COCÔ", 60, "anton", fill=INK)
    if g > 0: ss.text((740, 1040), "PÓLEN", 60, "anton", fill=(*INK, int(255 * g)))
    ss.text((540, 560), "10–40 µm", 64, "anton", fill=(*INK, 230))
    img1.alpha_composite(ss.get())
    if sw <= 0:
        return A.cam(A.vignette(img1, 0.35), zoom=1.02 + 0.03 * g)
    # parte 2: quarto, lençol sacudido, partículas no feixe do abajur
    img2 = A.vgrad(W, H, [(0, NAVY0), (1, NAVY1)])
    beam = SS(W, H, s=1)
    beam.poly([(W - 60, 180), (W + 60, 260), (300, H), (-200, H)], fill=(*LAMP_L, 70))
    img2.alpha_composite(beam.get().filter(ImageFilter.GaussianBlur(30)))
    s2 = SS(W, H, s=2)
    ss2t = lt - ts
    wave = [(lerp(-60, W + 60, v), 1400 + 160 * math.sin(v * 5 + ss2t * 9) * math.exp(-ss2t * 0.6)) for v in np.linspace(0, 1, 30)]
    s2.poly(wave + [(W + 60, H + 60), (-60, H + 60)], fill=FAB, ink=INK, w=8)
    for k in range(-1, 8):
        s2.line([(k * 170 + 20, H), (wave[min(29, max(0, int((k * 170 + 60) / W * 29)))][0], wave[min(29, max(0, int((k * 170 + 60) / W * 29)))][1] + 40)],
                (*(MUST if k % 2 else TEAL), 180), 40)
    rng = np.random.default_rng(9)
    for k in range(70):
        x0 = rng.uniform(0, W); sp = rng.uniform(60, 200)
        y = 1400 - sp * ss2t * 2 - rng.uniform(0, 500) + 20 * math.sin(lt * 2 + k)
        x = x0 + 40 * math.sin(lt * 1.3 + k)
        if y < 0: continue
        inb = clamp01(1 - abs((x - lerp(W, 50, (y - 200) / (H - 200)))) / 500)
        s2.circle(x, y, rng.uniform(4, 10), fill=(*A.mixc((180, 170, 200), LAMP_L, inb), int(120 + 135 * inb)))
    img2.alpha_composite(s2.get())
    img2 = A.vignette(img2, 0.4)
    return A.cam(Image.blend(A.vignette(img1, 0.35), img2, clamp01(sw * 1.5)), zoom=1.03)


# ======================================================================= cena 10: 60 °C → início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.6) / (ctx.dur * 0.36)))
    base = hook_frame(tr)
    if k >= 1:
        return A.cam(base, zoom=1.05 + 0.02 * math.sin(tr * 0.9), dy=6 * math.sin(tr * 1.4))
    bg = A.vgrad(W, H, [(0, (250, 232, 210)), (1, (240, 200, 170))])
    ss = SS(W, H, s=2)
    tg = ctx.wt("graus")
    u = ease(clamp01((lt - tg + 0.3) / 0.5))
    # fronha limpa dobrada, com vapor
    for j in range(3):
        y0 = 1450 - j * 110
        ss.rrect(200, y0, 880, y0 + 120, 40, fill=A.mixc(FAB, (255, 255, 255), 0.3), ink=INK, w=6)
        for q in range(4):
            ss.line([(250 + q * 170, y0 + 10), (300 + q * 170, y0 + 110)], (*(MUST if (q + j) % 2 else TEAL), 200), 34)
    for q in range(4):
        ph = (lt * 0.6 + q / 4) % 1.0
        pts = [(300 + q * 160 + 40 * math.sin(v * 6 + lt * 2), 1180 - 400 * v * (0.4 + ph)) for v in np.linspace(0, 1, 12)]
        ss.line(pts, (255, 255, 255, int(200 * (1 - ph))), 22)
    # termômetro
    tx, ty = 820, 740
    ss.rrect(tx - 50, ty - 360, tx + 50, ty + 120, 50, fill=(255, 255, 255), ink=INK, w=6)
    ss.circle(tx, ty + 130, 80, fill=(230, 50, 40), ink=INK, w=6)
    hh = lerp(80, 420, u)
    ss.rrect(tx - 26, ty + 120 - hh, tx + 26, ty + 130, 26, fill=(230, 50, 40))
    ss.text((540, 640), "60 °C", int(130 + 40 * u), "anton", fill=(230, 50, 40), stroke=8, stroke_fill=(255, 255, 255))
    bg.alpha_composite(ss.get())
    img = Image.blend(A.vignette(bg, 0.3), base, k)
    return A.cam(img, zoom=lerp(1.02, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.4) * k)


# ======================================================================= capa
def cover_bg(cv):
    return hook_frame(0.4, with_mite=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.48
    ss = SS(int(s * 2.8), int(s * 3.4), s=2)
    mite(ss, s * 1.4, s * 1.75, s, t=0.3, walk=0.6)
    return ss.get()
