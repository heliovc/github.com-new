"""Dia 21A — "E se você fosse um gato na caixa-d'água?" (formato CURTO; paleta: anoitecer azul-petróleo → turquesa →
damasco no horizonte, lua creme, telhas terracota, caixa-d'água azul-royal, gato laranja rajado com barriga creme e olho
verde-limão; raio-X azul-noite com água em verde; Visão do Bicho = enxergar com pouca luz).

Cenas: hook (contra-plongée do telhado: o gato deitado na tampa da caixa azul, rabo balançando, lua atrás), tank
(raio-X: a caixa enche até 1.000 L e uma gangorra equilibra a caixa com um carro), float (a água da rua entra e a boia
sobe), valve (close da torneira de boia fechando sozinha), overflow (a boia trava e a água sai pelo ladrão), gravity
(corte da casa: cano da caixa até o chuveiro, seta da gravidade), pressure (coluna de 10 m e o manômetro chegando em
1 atm), vision (POV do gato no telhado escuro: cinza para a pessoa, cor para ele), mirror (close do olho: a luz bate no
espelho de trás e volta; o olho brilha), loop (chuveiro forte → volta ao quadro inicial).
Fatos: boia/extravasor (Olhar Digital/SAMAE, NBR 5626), 10 m.c.a. ≈ 1 kgf/cm², gato ~6× menos luz (VIN/Slatter;
Cat senses). Nada que incentive pôr animal em perigo (a descrição lembra de manter a tampa fechada).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (22, 52, 78); SKY1 = (44, 112, 126); SKY2 = (238, 168, 112)
MOON = (255, 244, 214); STAR = (255, 250, 230)
TILE = (198, 92, 58); TILE_D = (148, 62, 40); TILE_L = (224, 126, 84)
NEIGH = (30, 70, 92); NEIGH_D = (20, 50, 70); WINL = (255, 214, 130)
CONC = (176, 170, 160); CONC_D = (130, 124, 116)
TANK = (36, 104, 200); TANK_D = (22, 70, 150); TANK_L = (90, 150, 230)
ORANGE = (238, 148, 60); STRIPE = (186, 94, 34); CREAM = (252, 228, 192); PINK = (240, 140, 150)
EYE = (184, 226, 70); EYE_D = (110, 160, 40)
XR0 = (14, 26, 52); XR1 = (8, 14, 32); GRID = (30, 48, 86)
WATER = (70, 220, 150); WATER_D = (36, 150, 100)
GOLD = (255, 205, 40); RED = (240, 70, 60)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= o gato (deitado, de lado, olhando p/ a esquerda)
def cat(ss, x, y, s, t=0.0, tail=0.0, blink=0.0, glow=0.0, head=1.0, flip=1, look=0.0):
    """(x, y) = base do corpo no meio; s = comprimento do corpo. Devolve o centro da cabeça."""
    P = lambda pts: A.xf(pts, x, y, s, 0, flip)
    lw = max(2.0, s * 0.011)
    # rabo pendurado pela borda (balança com `tail`)
    tp = A.spline([(0.42, -0.14), (0.62, -0.1), (0.7 + 0.04 * tail, 0.12), (0.66 + 0.12 * tail, 0.36),
                   (0.56 + 0.22 * tail, 0.52)], 8, closed=False)
    tps = P(tp)
    ss.line(tps, INK, s * 0.12)
    ss.line(tps, ORANGE, s * 0.1)
    for k in (3, 6, 9, 12, 15):
        if k < len(tps) - 1:
            (ax, ay), (bx, by) = tps[k], tps[k + 1]
            L = math.hypot(bx - ax, by - ay) or 1
            nx, ny = -(by - ay) / L, (bx - ax) / L
            ss.line([(ax + nx * s * 0.045, ay + ny * s * 0.045), (ax - nx * s * 0.045, ay - ny * s * 0.045)],
                    STRIPE, s * 0.025)
    ss.circle(*tps[-1], s * 0.05, fill=STRIPE, ink=INK, w=lw)
    # corpo (pão)
    body = A.spline([(-0.52, 0.0), (-0.54, -0.22), (-0.34, -0.4), (0.06, -0.44), (0.4, -0.38), (0.56, -0.18),
                     (0.52, 0.0)], 10)
    ss.poly(P(body), fill=ORANGE, ink=INK, w=lw)
    ss.poly(P(A.ell_pts(-0.18, -0.06, 0.26, 0.08, 0, 24)), fill=CREAM)
    for k in range(5):   # listras
        u = -0.18 + k * 0.14
        ss.line(P([(u, -0.43 + 0.01 * k), (u + 0.04, -0.3), (u + 0.02, -0.2)]), STRIPE, s * 0.03)
    # patinhas da frente
    for dx in (-0.5, -0.36):
        ss.poly(P(A.ell_pts(dx, -0.02, 0.08, 0.045, 0, 16)), fill=CREAM, ink=INK, w=lw)
    # cabeça
    hk = head
    hx, hy = -0.46, -0.5
    r = 0.24 * hk
    for ex in (-1, 1):   # orelhas
        bx = hx + ex * 0.13 * hk
        ear = [(bx - 0.09 * hk, hy - 0.12 * hk), (bx + ex * 0.06 * hk, hy - 0.36 * hk), (bx + 0.09 * hk, hy - 0.14 * hk)]
        ss.poly(P(ear), fill=ORANGE, ink=INK, w=lw)
        ear_in = [(bx - 0.045 * hk, hy - 0.15 * hk), (bx + ex * 0.045 * hk, hy - 0.29 * hk),
                  (bx + 0.045 * hk, hy - 0.16 * hk)]
        ss.poly(P(ear_in), fill=PINK)
    ss.poly(P(A.ell_pts(hx, hy, r * 1.1, r * 0.95, 0, 36)), fill=ORANGE, ink=INK, w=lw)
    for k in (-1, 0, 1):   # listras da testa
        ss.line(P([(hx + k * 0.05 * hk, hy - 0.2 * hk), (hx + k * 0.035 * hk, hy - 0.11 * hk)]), STRIPE, s * 0.022 * hk)
    ss.poly(P(A.ell_pts(hx, hy + 0.1 * hk, 0.13 * hk, 0.09 * hk, 0, 24)), fill=CREAM)
    # olhos grandes (pupila em fenda)
    ey = hy - 0.02 * hk
    op = 1.0 - clamp01(blink)
    for ex in (-1, 1):
        cx = hx + ex * 0.1 * hk + look * 0.02 * hk
        ex_r = 0.068 * hk
        if glow > 0:
            ss.circle(*P([(cx, ey)])[0], s * ex_r * (2.2 + glow), fill=(*EYE, int(90 * glow)))
        if op > 0.08:
            ss.poly(P(A.ell_pts(cx, ey, ex_r, ex_r * op, 0, 24)), fill=A.mixc(EYE, (240, 255, 160), glow), ink=INK, w=lw)
            px = cx + look * 0.025 * hk
            ss.poly(P(A.ell_pts(px, ey, ex_r * 0.22, ex_r * 0.85 * op, 0, 16)), fill=(16, 14, 18))
            hx2, hy2 = P([(px + 0.02 * hk, ey - 0.03 * hk * op)])[0]
            ss.circle(hx2, hy2, s * 0.016 * hk, fill=(255, 255, 255))
        else:
            ss.line(P([(cx - ex_r, ey), (cx + ex_r, ey)]), INK, lw * 1.5)
    # nariz, boca e bigodes
    ss.poly(P([(hx - 0.03 * hk, hy + 0.07 * hk), (hx + 0.03 * hk, hy + 0.07 * hk), (hx, hy + 0.11 * hk)]), fill=PINK,
            ink=INK, w=lw * 0.7)
    ss.line(P([(hx, hy + 0.11 * hk), (hx - 0.035 * hk, hy + 0.15 * hk)]), INK, lw * 0.8)
    ss.line(P([(hx, hy + 0.11 * hk), (hx + 0.035 * hk, hy + 0.15 * hk)]), INK, lw * 0.8)
    for ex in (-1, 1):
        for k in range(3):
            a = (k - 1) * 0.06 + 0.02 * math.sin(t * 2 + k)
            ss.line(P([(hx + ex * 0.08 * hk, hy + 0.1 * hk), (hx + ex * 0.34 * hk, hy + (0.06 + a) * hk)]),
                    (255, 255, 255), lw * 0.7)
    return P([(hx, hy)])[0]


# ======================================================================= caixa-d'água azul
def draw_tank(ss, cx, top, w, h, lid=True):
    """top = borda de cima do corpo; a tampa fica acima. Devolve o y do topo da tampa."""
    lw = max(3, w * 0.008)
    body = [(cx - w / 2, top), (cx + w / 2, top), (cx + w * 0.4, top + h), (cx - w * 0.4, top + h)]
    ss.poly(body, fill=TANK, ink=INK, w=lw)
    ss.poly([(cx - w / 2, top), (cx - w * 0.3, top), (cx - w * 0.24, top + h), (cx - w * 0.4, top + h)], fill=TANK_D)
    ss.poly([(cx + w * 0.12, top), (cx + w * 0.2, top), (cx + w * 0.17, top + h), (cx + w * 0.1, top + h)],
            fill=TANK_L)
    for k in range(1, 4):   # nervuras
        f = k / 4; y = top + h * f; hw = lerp(w / 2, w * 0.4, f)
        ss.line([(cx - hw, y), (cx + hw, y)], TANK_D, lw * 1.2)
    if not lid: return top
    lt = top - h * 0.14
    ss.poly([(cx - w * 0.53, top + 6), (cx - w * 0.46, lt), (cx + w * 0.46, lt), (cx + w * 0.53, top + 6)],
            fill=TANK_L, ink=INK, w=lw)
    ss.line([(cx - w * 0.5, top), (cx + w * 0.5, top)], TANK_D, lw * 1.5)
    return lt


# ======================================================================= cenário do telhado (sem o gato)
def sky_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (0.8, SKY2), (1, SKY2)])
        ss = SS(W, H, s=1)
        ss.circle(800, 380, 260, fill=(*MOON, 40))
        ss.circle(800, 380, 130, fill=(*MOON, 255))
        ss.circle(760, 350, 26, fill=(236, 222, 190, 255)); ss.circle(840, 420, 18, fill=(236, 222, 190, 255))
        # vizinhança
        rng = np.random.default_rng(7)
        x = -40
        while x < W + 40:
            w = rng.uniform(130, 240); h = rng.uniform(120, 330)
            ss.rect(x, 1300 - h, x + w, 1500, (*NEIGH, 255))
            ss.poly([(x - 10, 1300 - h), (x + w / 2, 1300 - h - 70), (x + w + 10, 1300 - h)], fill=(*NEIGH_D, 255))
            for j in range(int(h // 80)):
                if rng.uniform() < 0.6:
                    wx = x + rng.uniform(20, w - 60); wy = 1300 - h + 30 + j * 80
                    ss.rect(wx, wy, wx + 36, wy + 40, (*WINL, 255))
            x += w + rng.uniform(10, 40)
        img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(1.5)))
        return img
    return cached("sky", mk).copy()


def roof(ss, t=0.0):
    # telhado em primeiro plano (fileiras de telha)
    ss.poly([(-20, 1560), (W + 20, 1400), (W + 20, H + 20), (-20, H + 20)], fill=TILE_D)
    for r in range(9):
        y0 = 1560 + r * 48 - 160 * 0
        for k in range(14):
            x = -40 + k * 84 + (r % 2) * 42
            yy = y0 - x / W * 160
            ss.ellipse(x + 42, yy + 24, 44, 28, fill=TILE if (k + r) % 5 else TILE_L, ink=TILE_D, w=3)
    # laje de concreto onde a caixa fica
    ss.poly([(150, 1470), (930, 1430), (950, 1520), (130, 1560)], fill=CONC, ink=INK, w=5)
    ss.poly([(130, 1560), (950, 1520), (950, 1560), (130, 1600)], fill=CONC_D, ink=INK, w=4)


def stars(ss, t):
    rng = np.random.default_rng(3)
    for k in range(40):
        x, y = rng.uniform(0, W), rng.uniform(80, 900)
        tw = 0.5 + 0.5 * math.sin(t * rng.uniform(1.5, 4) + k)
        ss.circle(x, y, 2 + 2.5 * tw, fill=(*STAR, int(120 + 120 * tw)))


T_CX, T_TOP, T_W, T_H = 540, 1020, 700, 440


def world(t, with_cat=True):
    img = sky_bg()
    ss = SS(W, H, s=2)
    stars(ss, t)
    roof(ss, t)
    # cano da rua subindo até a caixa
    ss.line([(880, 1520), (880, 1060), (820, 1060)], (200, 200, 210), 22)
    ss.line([(880, 1520), (880, 1060), (820, 1060)], INK, 4)
    lid = draw_tank(ss, T_CX, T_TOP, T_W, T_H)
    if with_cat:
        sw = math.sin(t * 2.1)
        blink = 1.0 if t > 0.5 and (t % 3.1) > 2.95 else 0.0
        cat(ss, 520, lid + 4, 520, t, tail=sw, blink=blink, head=1.25, look=0.5 * math.sin(t * 0.7))
    img.alpha_composite(ss.get())
    return img


def hook_frame(t):
    return A.vignette(world(t), 0.3)


def hook_cam(t):
    return A.cam(hook_frame(t), zoom=1.06 + 0.015 * math.sin(t * 0.8), cy=1050, dx=6 * math.sin(t * 1.1))


def hook(ctx, lt):
    return hook_cam(lt)


# ======================================================================= raio-X
def xray_bg():
    def mk():
        img = A.vgrad(W, H, [(0, XR0), (1, XR1)])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (*GRID, 255), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (*GRID, 255), 1)
        img.alpha_composite(ss.get())
        return img
    return cached("xray", mk).copy()


def tank_xray(ss, cx, top, w, h, level, t=0.0, waves=True):
    """caixa translúcida com a água verde até `level` (0..1)"""
    lw = 6
    body = [(cx - w / 2, top), (cx + w / 2, top), (cx + w * 0.4, top + h), (cx - w * 0.4, top + h)]
    ss.poly(body, fill=(*TANK, 70), ink=TANK_L, w=lw)
    if level > 0.01:
        y = top + h * (1 - level)
        hw = lerp(w * 0.4, w / 2, level) - 8
        pts = [(cx - hw, y)]
        if waves:
            for k in range(1, 20):
                xx = cx - hw + 2 * hw * k / 20
                pts.append((xx, y + 7 * math.sin(k * 0.9 + t * 5)))
        pts += [(cx + hw, y), (cx + w * 0.4 - 8, top + h - 6), (cx - w * 0.4 + 8, top + h - 6)]
        ss.poly(pts, fill=(*WATER, 170))
        ss.line(pts[:-2], (200, 255, 220), 5, cap=True)
    ss.poly([(cx - w * 0.53, top + 6), (cx - w * 0.46, top - h * 0.14), (cx + w * 0.46, top - h * 0.14),
             (cx + w * 0.53, top + 6)], fill=(*TANK_L, 60), ink=TANK_L, w=lw)




def car(ss, cx, by, s, col=(230, 80, 70)):
    """carro popular de lado; (cx, by) = meio da base das rodas"""
    lw = max(3, s * 0.012)
    body = [(-0.5, -0.1), (-0.5, -0.27), (-0.22, -0.3), (-0.1, -0.48), (0.24, -0.48), (0.36, -0.3), (0.5, -0.26),
            (0.5, -0.1)]
    ss.poly(A.xf(body, cx, by, s), fill=col, ink=INK, w=lw)
    ss.poly(A.xf([(-0.06, -0.44), (0.07, -0.44), (0.07, -0.31), (-0.17, -0.31)], cx, by, s), fill=(190, 230, 250),
            ink=INK, w=lw * 0.7)
    ss.poly(A.xf([(0.11, -0.44), (0.22, -0.44), (0.31, -0.31), (0.11, -0.31)], cx, by, s), fill=(190, 230, 250),
            ink=INK, w=lw * 0.7)
    for wx in (-0.3, 0.3):
        px, py = A.xf([(wx, -0.1)], cx, by, s)[0]
        ss.circle(px, py, s * 0.1, fill=(40, 40, 46), ink=INK, w=lw)
        ss.circle(px, py, s * 0.045, fill=(190, 190, 200))


# ======================================================================= mil litros = um carro
def tank(ctx, lt):
    tl = ctx.wt("litros"); tc = ctx.wt("carro")
    img = xray_bg()
    ss = SS(W, H, s=2)
    lvl = ease(clamp01(lt / max(0.6, tl + 0.6)))
    # gangorra
    u = ease(clamp01((lt - tc + 0.5) / 0.5))
    ang = lerp(-12, 0, ease(clamp01((lt - tc + 0.2) / 0.5)))
    ss.poly([(500, 1560), (580, 1560), (540, 1450)], fill=(120, 130, 150), ink=INK, w=5)
    beam = A.xf([(-440, -12), (440, -12), (440, 12), (-440, 12)], 540, 1440, 1, ang)
    ss.poly(beam, fill=(150, 160, 180), ink=INK, w=5)
    lx, ly = A.xf([(-260, -14)], 540, 1440, 1, ang)[0]
    rx, ry = A.xf([(260, -14)], 540, 1440, 1, ang)[0]
    tank_xray(ss, lx, ly - 330, 360, 300, lvl, lt)
    if u > 0:
        car(ss, rx, ry + 2, 380 * lerp(0.6, 1.0, A.back(u)))
    ss.text((lx, ly - 520), "1.000 L", 96, "anton", fill=WATER, stroke=8)
    if u > 0:
        ss.text((rx, ly - 520), "= 1 CARRO", 84, "anton", fill=(255, 255, 255, int(255 * u)), stroke=8)
    ss.text((540, 1700), "1 LITRO = 1 kg", 70, "anton", fill=GOLD, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.1, 1.0, ease(clamp01(lt / 1.0))), cy=1200)


# ======================================================================= boia subindo
BX, BT, BW, BH = 540, 760, 900, 900   # caixa grande em corte


def valve_rig(ss, level, t, closed=0.0, stuck=False, flow=1.0):
    """torneira de boia no alto à esquerda + braço + bola. level 0..1 dentro da caixa grande."""
    vx, vy = 200, BT + 90
    # cano da rua chegando pela esquerda
    ss.line([(-20, vy), (vx, vy)], (190, 196, 210), 40)
    ss.line([(-20, vy), (vx, vy)], (90, 96, 110), 6)
    ss.rrect(vx - 10, vy - 40, vx + 70, vy + 40, 12, fill=(210, 210, 220), ink=INK, w=5)
    # bola: segue a água até o limite
    wy = BT + BH * (1 - level)
    by = max(wy - 10, BT + 250) if not stuck else BT + 520
    pivot = (vx + 60, vy + 20)
    bx = pivot[0] + 330
    ss.line([pivot, (bx, by)], (230, 230, 236), 14)
    ss.line([pivot, (bx, by)], INK, 3)
    ss.circle(bx, by, 70, fill=(250, 140, 60) if not stuck else (200, 90, 80), ink=INK, w=6)
    ss.circle(bx - 22, by - 24, 16, fill=(255, 220, 190))
    # jato de água saindo da torneira
    fw = 34 * flow * (1 - closed)
    if fw > 1.5:
        for k in range(8):
            ph = (t * 1.6 + k / 8) % 1
            yy = lerp(vy + 40, wy, ph)
            ss.circle(vx + 40 + 6 * math.sin(k + t * 9), yy, fw * 0.55, fill=(*WATER, 230))
        ss.line([(vx + 40, vy + 40), (vx + 40, wy)], (*WATER, 140), fw)
    return (bx, by), (vx + 30, vy)


def big_tank(ss, level, t):
    tank_xray(ss, BX, BT, BW, BH, level, t)


def rise(ctx, lt):
    tb = ctx.wt("boia")
    img = xray_bg()
    ss = SS(W, H, s=2)
    level = lerp(0.18, 0.55, ease(clamp01(lt / max(1.0, ctx.dur))))
    big_tank(ss, level, lt)
    (bx, by), _ = valve_rig(ss, level, lt)
    u = ease(clamp01((lt - tb + 0.2) / 0.4))
    if u > 0:
        ss.circle(bx, by, 70 + 40 * u, ink=(255, 255, 255, int(220 * u)), w=8)
        A.arrow(ss, bx + 170, by + 120, bx + 170, by - 60, GOLD, w=30)
    ss.text((300, 600), "ÁGUA DA RUA", 60, "anton", fill=(255, 255, 255), stroke=6)
    A.arrow(ss, 80, 690, 180, 830, (255, 255, 255), w=18)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.08, ease(clamp01(lt / 2))), cy=1050, dx=-20)


# ======================================================================= a torneira fecha sozinha
def valve(ctx, lt):
    ts = ctx.wt("sozinha")
    img = xray_bg()
    ss = SS(W, H, s=2)
    level = lerp(0.55, 0.72, ease(clamp01(lt / max(0.5, ts))))
    closed = ease(clamp01((lt - ts + 0.4) / 0.4))
    big_tank(ss, level, lt)
    (bx, by), (vx, vy) = valve_rig(ss, level, lt, closed=closed)
    # pistão dentro da torneira, empurrado pelo braço
    ss.rrect(vx - 8, vy - 26, vx + 30, vy + 26, 6, fill=(255, 255, 255))
    ss.rect(vx + 2, vy - 22 + 40 * (1 - closed), vx + 20, vy + 22, (*RED, 230))
    img.alpha_composite(ss.get())
    # zoom forte na torneira
    out = A.cam(img, zoom=lerp(1.25, 1.5, ease(clamp01(lt / max(1, ctx.dur)))), cx=360, cy=1000, dx=180)
    if closed > 0.5:
        s2 = SS(W, H, s=2)
        s2.rrect(190, 760, 890, 900, 30, fill=(10, 20, 40, 220), ink=WATER, w=6)
        s2.text((540, 830), "FECHOU SOZINHA", 80, "anton", fill=WATER)
        out.alpha_composite(s2.get())
    return out


# ======================================================================= o ladrão
def overflow(ctx, lt):
    tl = ctx.wt("ladrão")
    img = xray_bg()
    ss = SS(W, H, s=2)
    level = lerp(0.8, 0.9, ease(clamp01(lt / max(0.6, tl))))
    big_tank(ss, level, lt)
    valve_rig(ss, level, lt, stuck=True, flow=1.0)
    # X vermelho na boia travada
    bx, by = 590, BT + 520
    ss.line([(bx - 60, by - 60), (bx + 60, by + 60)], RED, 22)
    ss.line([(bx - 60, by + 60), (bx + 60, by - 60)], RED, 22)
    # cano do ladrão à direita, um pouco abaixo da borda
    oy = BT + 120
    ox = BX + BW / 2 - 14
    ss.line([(ox - 40, oy), (W + 40, oy), ], (190, 196, 210), 44)
    ss.line([(ox - 40, oy), (W + 40, oy)], INK, 4)
    u = ease(clamp01((lt - tl + 0.8) / 0.6))
    if u > 0:
        ss.line([(ox - 40, oy), (lerp(ox, W + 40, u), oy)], (*WATER, 230), 28)
        for k in range(6):
            ph = (lt * 1.4 + k / 6) % 1
            ss.ellipse(1040 + 10 * k % 30, lerp(oy + 30, 1900, ph), 12, 18, fill=(*WATER, 230), ink=INK, w=2)
        ss.text((860, oy - 110), "LADRÃO", 90, "anton", fill=WATER, stroke=8)
    # pata do gato na borda de baixo (ele olhando)
    for k, dx in enumerate((-120, 120)):
        px = 540 + dx; py = 1900 - 20 * math.sin(lt * 2 + k)
        ss.poly(A.ell_pts(px, py, 110, 80, 0, 24), fill=ORANGE, ink=INK, w=6)
        for j in (-1, 0, 1):
            ss.line([(px + j * 36, py - 70), (px + j * 36, py - 30)], STRIPE, 10)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.06, ease(clamp01(lt / 2))), cy=1000, dx=10 * math.sin(lt))


# ======================================================================= gravidade: caixa → chuveiro
def house_cut(ss, t, flow=1.0, show_cat=True):
    # telhado e caixa no alto
    ss.poly([(60, 700), (540, 420), (1020, 700)], fill=TILE, ink=INK, w=6)
    ss.rect(110, 700, 970, 1800, (236, 226, 206))
    ss.rect(110, 1240, 970, 1260, (180, 168, 150))   # laje entre andares
    ss.rect(110, 1780, 970, 1800, (180, 168, 150))
    draw_tank(ss, 540, 560, 260, 150)
    if show_cat:
        cat(ss, 540, 560 - 150 * 0.14 + 2, 170, t, tail=math.sin(t * 2), head=1.3)
    # cano descendo até o chuveiro no térreo (verde = água)
    path = [(640, 700), (640, 1330), (420, 1330), (420, 1380)]
    ss.line(path, (190, 196, 210), 30)
    ss.line(path, (*WATER, 230), 16)
    for k in range(12):   # bolhas descendo
        ph = (t * 0.9 * flow + k / 12) % 1
        L1 = 630; L2 = 220
        d = ph * (L1 + L2)
        p = (640, 700 + d) if d < L1 else (640 - (d - L1), 1330)
        ss.circle(*p, 11, fill=(220, 255, 235))
    # chuveiro e água caindo
    ss.rrect(360, 1380, 480, 1410, 10, fill=(200, 200, 210), ink=INK, w=4)
    for k in range(14):
        ph = (t * 2.0 + k / 14) % 1
        x = 370 + (k % 7) * 17 + ph * (k % 7 - 3) * 14
        ss.line([(x, 1415 + ph * 300), (x, 1440 + ph * 300)], (*WATER, int(230 * (1 - ph * 0.5))), 6)
    ss.rrect(330, 1730, 520, 1780, 8, fill=(200, 210, 220))


def gravity(ctx, lt):
    tg = ctx.wt("gravidade")
    img = A.vgrad(W, H, [(0, SKY0), (1, SKY1)])
    ss = SS(W, H, s=2)
    house_cut(ss, lt)
    u = ease(clamp01((lt - tg + 0.3) / 0.5))
    A.arrow(ss, 850, 760, 850, lerp(800, 1450, u), GOLD, w=50)
    ss.text((850, 1540), "g", 120, "anton", fill=GOLD, stroke=8)
    ss.text((400, 900), "SEM BOMBA", 72, "anton", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.12, 1.0, ease(clamp01(lt / 1.5))), cy=1000)


# ======================================================================= 10 m = 1 atmosfera
def gauge(ss, cx, cy, r, val):
    ss.circle(cx, cy, r, fill=(245, 245, 240), ink=INK, w=8)
    for k in range(11):
        a = math.radians(225 - k * 27)
        ss.line([(cx + r * 0.78 * math.cos(a), cy - r * 0.78 * math.sin(a)),
                 (cx + r * 0.92 * math.cos(a), cy - r * 0.92 * math.sin(a))], INK, 6)
    ss.text((cx, cy + r * 0.45), "atm", int(r * 0.22), "anton", fill=INK)
    ss.text((cx - r * 0.55, cy + r * 0.62), "0", int(r * 0.2), "anton", fill=INK)
    ss.text((cx + r * 0.55, cy + r * 0.62), "2", int(r * 0.2), "anton", fill=INK)
    ss.text((cx, cy - r * 0.6), "1", int(r * 0.22), "anton", fill=RED)
    a = math.radians(225 - val * 135)
    ss.line([(cx, cy), (cx + r * 0.75 * math.cos(a), cy - r * 0.75 * math.sin(a))], RED, 14)
    ss.circle(cx, cy, r * 0.1, fill=INK)


def pressure(ctx, lt):
    tm = ctx.wt("metros"); tp = ctx.wt("pressão")
    img = xray_bg()
    ss = SS(W, H, s=2)
    fill = ease(clamp01((lt - 0.1) / max(0.8, tp - 0.1)))
    top, bot = 720, 1740
    # coluna de água
    ss.rect(300, top, 520, bot, (*TANK, 60))
    ss.rect(300, lerp(bot, top, fill), 520, bot, (*WATER, 190))
    ss.line([(300, top), (300, bot)], TANK_L, 8); ss.line([(520, top), (520, bot)], TANK_L, 8)
    # régua
    for k in range(11):
        y = lerp(bot, top, k / 10)
        ss.line([(200, y), (280 if k % 5 else 300, y)], (255, 255, 255), 6)
    ss.text((190, top - 50), "10 m", 64, "anton", fill=(255, 255, 255), stroke=6, anchor="mm")
    ss.text((160, bot), "0", 56, "anton", fill=(255, 255, 255), stroke=6)
    # cano até o manômetro
    ss.line([(520, 1640), (760, 1640), (760, 1420)], (190, 196, 210), 30)
    ss.line([(520, 1640), (760, 1640), (760, 1420)], (*WATER, 220), 14)
    gauge(ss, 760, 1200, 230, fill)
    u = ease(clamp01((lt - tp + 0.4) / 0.5))
    if u > 0:
        ss.text((760, 900), "+1 ATMOSFERA", int(lerp(50, 84, u)), "anton", fill=GOLD, stroke=8)
    # o gato lá em cima da coluna, olhando para baixo
    cat(ss, 410, top - 2, 200, lt, tail=math.sin(lt * 2.4), head=1.3, look=0.8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.0, 1.05, ease(clamp01(lt / 2))), cy=1000, dx=4 * math.sin(lt * 1.3))


# ======================================================================= Visão do Bicho: pouca luz
def night_world(t):
    img = A.vgrad(W, H, [(0, (40, 60, 110)), (0.6, (60, 110, 130)), (1, (90, 90, 110))])
    ss = SS(W, H, s=2)
    stars(ss, t)
    # telhados da vizinhança e um rato... não: uma mariposa voando perto da antena
    rng = np.random.default_rng(11)
    for k in range(6):
        x = -60 + k * 210; h = rng.uniform(300, 600)
        ss.poly([(x, 1300), (x + 110, 1300 - h * 0.4), (x + 220, 1300)], fill=TILE_D, ink=INK, w=4)
        ss.rect(x + 10, 1300, x + 210, 1500, (150, 140, 160))
        ss.rect(x + 70, 1360, x + 130, 1420, WINL)
    ss.line([(800, 1180), (800, 700)], (200, 200, 210), 10)
    for k in range(4):
        ss.line([(720 + k * 10, 760 + k * 60), (880 - k * 10, 760 + k * 60)], (200, 200, 210), 8)
    mx = 620 + 140 * math.sin(t * 1.7); my = 820 + 80 * math.sin(t * 2.9)
    for fl in (1, -1):
        wing = 0.5 + 0.5 * math.sin(t * 20)
        ss.poly([(mx, my), (mx + fl * 60, my - 40 * wing), (mx + fl * 50, my + 20)], fill=(230, 210, 170), ink=INK, w=3)
    ss.circle(mx, my, 10, fill=(170, 140, 100))
    # telhas perto (o chão do gato) e as patas na borda
    ss.poly([(-20, 1500), (W + 20, 1500), (W + 20, H + 20), (-20, H + 20)], fill=TILE_D)
    for r in range(5):
        for k in range(14):
            x = -40 + k * 84 + (r % 2) * 42
            ss.ellipse(x + 42, 1530 + r * 80, 44, 34, fill=TILE, ink=TILE_D, w=3)
    for k, dx in enumerate((-230, 230)):
        px = 540 + dx; py = 1880 - 14 * math.sin(t * 2.5 + k * 3)
        ss.poly(A.ell_pts(px, py, 130, 100, 0, 24), fill=ORANGE, ink=INK, w=6)
        for j in (-1, 0, 1):
            ss.line([(px + j * 40, py - 90), (px + j * 40, py - 40)], STRIPE, 12)
    img.alpha_composite(ss.get())
    return img


def vision(ctx, lt):
    tl = ctx.wt("luz")
    img = night_world(lt)
    u = ease(clamp01((lt - 0.4) / max(0.6, tl - 0.2)))
    out = A.night_reveal(img, u, 540, 1000, human_dark=0.2)
    ss = SS(W, H, s=2)
    ss.text((270, 560), "VOCÊ", 70, "anton", fill=(170, 170, 180), stroke=6)
    ss.text((820, 560), "EU", 70, "anton", fill=EYE, stroke=6)
    v = ease(clamp01((lt - tl + 0.2) / 0.4))
    if v > 0:
        ss.text((540, 900), "6× MENOS LUZ", int(lerp(60, 96, v)), "anton", fill=GOLD, stroke=8)
    out.alpha_composite(ss.get())
    return A.cam(out, zoom=lerp(1.0, 1.07, lt / max(1, ctx.dur)), cy=1000, dx=8 * math.sin(lt * 0.9))


# ======================================================================= o espelho do olho
def mirror(ctx, lt):
    te = ctx.wt("espelho"); tb = ctx.wt("brilha")
    img = A.vgrad(W, H, [(0, (10, 16, 30)), (1, (20, 30, 50))])
    ss = SS(W, H, s=2)
    cx, cy, R = 560, 1020, 360
    g = ease(clamp01((lt - tb + 0.3) / 0.5))
    # pelo laranja em volta
    ss.circle(cx, cy, R * 1.9, fill=ORANGE)
    for k in range(10):
        a = k * 0.63
        ss.line([(cx + R * 1.25 * math.cos(a), cy + R * 1.25 * math.sin(a)),
                 (cx + R * 1.85 * math.cos(a + 0.12), cy + R * 1.85 * math.sin(a + 0.12))], STRIPE, 40)
    if g > 0:
        ss.circle(cx, cy, R * (1.25 + 0.5 * g), fill=(*EYE, int(110 * g)))
    ss.circle(cx, cy, R * 1.04, fill=INK)
    # espelho (tapetum) atrás: faixa turquesa brilhante no fundo do olho
    u = ease(clamp01((lt - te + 0.3) / 0.5))
    ss.poly(A.ell_pts(cx, cy, R, R, 0, 60), fill=A.mixc(EYE, (240, 255, 170), g), ink=INK, w=8)
    ss.poly(A.ell_pts(cx, cy, R * 0.22, R * 0.9, 0, 30), fill=(12, 10, 16))
    if u > 0:
        ss.poly(A.ell_pts(cx, cy, R * 0.18, R * 0.82, 0, 30), fill=(60, 230, 220, int(220 * u)))
    ss.circle(cx - R * 0.35, cy - R * 0.45, R * 0.12, fill=(255, 255, 255))
    # raios de luz: entram (amarelo) e voltam
    for k in range(3):
        y0 = cy - 200 + k * 200
        ph = (lt * 0.9 + k / 3) % 1
        A.arrow(ss, -40, y0 - 300 + k * 80, lerp(-40, cx - 20, min(1, ph * 2)), lerp(y0 - 300 + k * 80, y0, min(1, ph * 2)),
                GOLD, w=18)
        if u > 0 and ph > 0.5:
            q = (ph - 0.5) * 2
            A.arrow(ss, cx - 20, y0, lerp(cx - 20, -40, q), lerp(y0, y0 + 300 - k * 80, q), (255, 250, 200), w=14)
    ss.text((cx, 1640), "ESPELHO ATRÁS DA RETINA", 56, "anton", fill=(60, 230, 220), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.05, 1.15, ease(clamp01(lt / max(1, ctx.dur)))), cx=cx, cy=cy)


# ======================================================================= loop: chuveiro forte → início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - (ctx.dur - 1.2)) / 1.0))
    hk = hook_cam(tr)
    if k >= 1:
        return hk
    img = A.vgrad(W, H, [(0, SKY0), (1, SKY1)])
    ss = SS(W, H, s=2)
    house_cut(ss, lt, flow=1.6)
    A.arrow(ss, 860, 1200, 860, 640, GOLD, w=40)
    img.alpha_composite(ss.get())
    a = A.cam(img, zoom=lerp(1.35, 1.0, ease(clamp01(lt / max(1, ctx.dur - 1.2)))), cx=420, cy=1400)
    if k <= 0:
        return a
    return Image.blend(a.convert("RGBA"), hk.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    return world(0.4, with_cat=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 860)
    w, h = int(s * 1.6), int(s * 1.3)
    ss = SS(w, h, s=2)
    cat(ss, s * 0.85, h * 0.7, s * 0.9, 0.6, tail=0.4, head=1.6, look=0.3)
    return ss.get()
