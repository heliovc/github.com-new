"""Dia 29A — "E se você fosse uma cigarra cantando?" (formato CURTO; paleta: tarde de verão, céu ciano-claro →
branco-limão, tronco cinza-canela com liquens verde-menta, folhas verde-jade, flores rosa-ipê; cigarra verde-oliva
com olho vermelho-tijolo e asas de vidro com nervuras verdes; raio-X azul-noite com ar em verde, músculo em vermelho e
estalo em amarelo; som em anéis brancos/ciano; Visão do Bicho em grafite com anéis ciano chegando nos tímpanos;
subsolo café com raízes creme).

Cenas: hook (close de lado: a cigarra no tronco cantando, anéis de som gigantes saindo da barriga, folhas tremendo),
myth (a barriga infla como balão até "estourar" → carimbo MENTIRA), tymbal (raio-X: as 2 placas do timbal com
costelas acendendo), click (tela dividida: fundo de lata estalando × costelas dobrando), rate (contador até 300 e
onda de estalos), box (raio-X da barriga: saco de ar verde, os estalos ecoam e saem maiores), db (medidor 0–110 dB
com régua de 50 cm), vision (Visão do Bicho: mundo cinza, o canto dos vizinhos chega em anéis ciano e acende os
tímpanos na borda de baixo), shell (a casca vazia da ninfa no tronco, rachada nas costas), loop (a ninfa embaixo da
terra numa raiz → sobe → volta ao início).
Fatos: timbal e ressonador (Bennet-Clark & Young, JEB); 106,7 dB a 50 cm (UF Book of Insect Records); mito do
estouro e exúvia (UFMG Ciência no Ar).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (120, 214, 232); SKY1 = (246, 250, 214)
BARK = (128, 112, 98); BARK_D = (86, 72, 62); BARK_L = (168, 150, 130); LICHEN = (170, 226, 196)
LEAF = (40, 150, 110); LEAF_D = (24, 100, 80); PINK = (240, 120, 180)
CI = (110, 140, 60); CI_D = (64, 84, 36); CI_L = (170, 196, 96); EYE = (190, 70, 50)
WING = (220, 250, 240, 90); VEIN = (40, 110, 80)
NAVY = (14, 22, 52); NAVY_L = (40, 60, 110); AIR = (80, 236, 150); MUSC = (240, 80, 70); ZAP = (255, 220, 50)
SOUND = (220, 250, 255); CYAN = (90, 230, 255)
GRAPH = (34, 36, 42); SOIL = (92, 62, 42); SOIL_D = (62, 40, 28); ROOT = (236, 220, 180)
CAN = (200, 206, 214); CAN_D = (120, 128, 140)
GOLD = (255, 210, 50); RED = (225, 45, 55)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= cigarra (de lado, cabeça para +x)
def cicada(ss, x, y, s, t=0.0, rot=0.0, flip=1, sing=0.0, eye=1.0, xray=0.0, air=0.0, rib=0.0, body=None,
           wings=True, legs=True, glow_tymp=0.0, eye_col=None):
    """origem = meio do tórax; comprimento ~4,6 s. sing = barriga pulsando; xray = corpo translúcido azul;
    air = saco de ar verde; rib = costelas do timbal acesas (amarelo); glow_tymp = tímpanos acesos (ciano)."""
    def P(pts): return A.xf(pts, x, y, s, rot, flip)
    col, dark, light = body or (CI, CI_D, CI_L)
    if xray > 0:
        col = A.mixc(col, NAVY_L, xray); dark = A.mixc(dark, NAVY, xray); light = A.mixc(light, (90, 120, 190), xray)
    ink = A.mixc(INK, (150, 200, 255), xray)
    iw = max(2, s * 0.05)
    pulse = 1.0 + 0.06 * sing * math.sin(t * 40)
    # pernas (3, do lado de baixo, agarradas na superfície em y ≈ 1.05)
    if legs:
        for k, (bx, fx) in enumerate(((0.85, 1.25), (0.45, 0.35), (0.05, -0.65))):
            pts = [(bx, 0.42), (bx + (fx - bx) * 0.4, 0.95), (fx, 1.05)]
            ss.line(P(pts), ink, max(3, s * 0.13))
            ss.line(P(pts), dark, max(2, s * 0.08))
    # barriga
    ab = [(-0.25, -0.48), (-1.0, -0.52 * pulse), (-1.8, -0.38 * pulse), (-2.35, 0.0), (-1.8, 0.42 * pulse),
          (-1.0, 0.52 * pulse), (-0.25, 0.5)]
    ss.poly(P(A.spline(ab, n=6)), fill=col, ink=ink, w=iw)
    for k in range(1, 6):
        xx = -0.25 - k * 0.36
        hh = 0.5 * pulse * (1 - max(0, (k - 3)) * 0.25)
        ss.line(P([(xx, -hh * 0.95), (xx + 0.08, 0), (xx, hh * 0.95)]), dark, max(2, s * 0.035))
    if air > 0:
        sac = [(-0.4, -0.36), (-1.2, -0.42 * pulse), (-1.95, -0.2), (-1.95, 0.2), (-1.2, 0.4 * pulse), (-0.4, 0.34)]
        ss.poly(P(A.spline(sac, n=6)), fill=(*AIR, int(150 * air)), ink=(*AIR, int(230 * air)), w=iw)
    # timbal (placa com costelas, na base da barriga)
    tx, ty = -0.42, -0.12
    tc = A.mixc(light, ZAP, rib)
    ss.poly(P(A.ell_pts(tx, ty, 0.2, 0.28, n=24)), fill=A.mixc(dark, (60, 50, 20), rib * 0.5), ink=ink, w=iw * 0.7)
    for k in range(4):
        yy = ty - 0.2 + k * 0.13
        bend = 0.05 * math.sin(t * 40 + k) * (sing + rib)
        ss.line(P([(tx - 0.13, yy), (tx + bend, yy + 0.02), (tx + 0.13, yy)]), tc, max(2, s * 0.045))
    # tímpano (ouvido) embaixo da barriga
    tg = A.mixc(light, CYAN, glow_tymp)
    ss.poly(P(A.ell_pts(-0.6, 0.36, 0.2, 0.1, n=20)), fill=tg, ink=ink, w=iw * 0.6)
    # tórax (corcunda) e cabeça
    th = [(-0.3, -0.5), (0.15, -0.82), (0.8, -0.72), (1.12, -0.32), (1.08, 0.36), (0.3, 0.55), (-0.3, 0.5)]
    ss.poly(P(A.spline(th, n=6)), fill=col, ink=ink, w=iw)
    ss.line(P(A.spline([(0.1, -0.72), (0.5, -0.5), (0.9, -0.62)], n=6, closed=False)), dark, max(2, s * 0.05))
    ss.poly(P(A.spline([(0.25, -0.7), (0.55, -0.62), (0.4, -0.45)], n=4)), fill=light)
    hd = [(1.0, -0.45), (1.42, -0.42), (1.68, -0.05), (1.6, 0.32), (1.05, 0.42)]
    ss.poly(P(A.spline(hd, n=6)), fill=A.mixc(col, dark, 0.2), ink=ink, w=iw)
    # bico (rostro) por baixo
    ss.line(P([(1.45, 0.3), (1.0, 0.62), (0.55, 0.72)]), ink, max(3, s * 0.08))
    ss.line(P([(1.45, 0.3), (1.0, 0.62), (0.55, 0.72)]), dark, max(2, s * 0.05))
    # olho grande
    ex, ey = P([(1.4, -0.22)])[0]
    er = s * 0.26 * eye
    ss.circle(ex, ey, er, fill=A.mixc(eye_col or EYE, (120, 160, 230), xray), ink=ink, w=iw)
    gx, gy = P([(1.48, -0.3)])[0]
    ss.circle(gx, gy, er * 0.55, fill=(30, 14, 12))
    hx, hy = P([(1.52, -0.36)])[0]
    ss.circle(hx, hy, er * 0.24, fill=(255, 255, 255))
    # antena
    ss.line(P([(1.62, -0.25), (1.85, -0.45)]), ink, max(2, s * 0.03))
    # asas de vidro (dobradas em telhado)
    if wings:
        wa = 0.04 * sing * math.sin(t * 13)
        wg = [(0.7, -0.66), (-0.6, -0.72 - wa), (-2.3, -0.5 - wa), (-3.05, -0.12), (-2.8, 0.12), (-1.2, -0.06), (0.4, -0.3)]
        ss.poly(P(A.spline(wg, n=5)), fill=WING, ink=(*VEIN, 220), w=iw * 0.7)
        for v in ((0.5, -0.5, -2.8, -0.2), (0.3, -0.4, -2.2, 0.0), (-0.4, -0.62, -2.9, -0.05)):
            ss.line(P([(v[0], v[1]), ((v[0] + v[2]) / 2, (v[1] + v[3]) / 2 - 0.08), (v[2], v[3])]), (*VEIN, 200),
                    max(2, s * 0.03))
        for k in range(4):
            xx = -2.0 - k * 0.22
            ss.line(P([(xx, -0.45 + k * 0.05), (xx - 0.2, 0.02)]), (*VEIN, 160), max(1, s * 0.022))


def rings(ss, cx, cy, t, n=4, r0=60, r1=620, speed=0.9, col=SOUND, w=12, a=220, start=-70, end=70, rot=0.0):
    """anéis (arcos) de som saindo de (cx, cy) na direção rot (graus; 0 = para a direita)"""
    for k in range(n):
        ph = (t * speed + k / n) % 1
        r = lerp(r0, r1, ph)
        al = int(a * (1 - ph) ** 1.2)
        if al <= 4: continue
        pts = A.ell_pts(cx, cy, r, r, a0=math.radians(rot + start), a1=math.radians(rot + end), n=30)
        ss.line(pts, (*col, al), max(3, w * (1 - 0.5 * ph)), cap=True)


# ======================================================================= fundos
def tree_bg(key="tree"):
    """tarde de verão: céu ciano → branco-limão, tronco à direita com liquens, folhas e flores rosa no alto"""
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.7, SKY1), (1, (220, 236, 190))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(29)
        # árvores distantes
        for k in range(7):
            cx = rng.uniform(-100, W + 100); cy = rng.uniform(1350, 1650)
            ss.circle(cx, cy, rng.uniform(160, 260), fill=(150, 200, 170))
        ss.rect(-20, 1650, W + 20, H + 20, fill=(170, 200, 140))
        # tronco
        ss.poly([(640, -20), (1100, -20), (1100, H + 20), (600, H + 20)], fill=BARK)
        for k in range(26):
            xx = rng.uniform(650, 1080); yy = rng.uniform(0, H)
            ss.line([(xx, yy), (xx + rng.uniform(-14, 14), yy + rng.uniform(120, 300))], BARK_D, rng.uniform(6, 12))
        for k in range(12):
            ss.circle(rng.uniform(660, 1060), rng.uniform(0, H), rng.uniform(16, 40), fill=LICHEN)
        ss.line([(640, -20), (600, H + 20)], BARK_L, 10)
        # copa
        for k in range(22):
            ss.circle(rng.uniform(-80, W + 80), rng.uniform(-120, 300), rng.uniform(70, 150),
                      fill=LEAF if k % 3 else LEAF_D)
        for k in range(16):
            ss.circle(rng.uniform(0, W), rng.uniform(0, 320), rng.uniform(16, 28), fill=PINK)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def leaves_fg(ss, t, shake=0.0):
    rng = np.random.default_rng(7)
    for k in range(9):
        bx, by = rng.uniform(-60, W + 60), rng.uniform(-40, 220)
        dx = 10 * shake * math.sin(t * 30 + k)
        ss.oval(bx + dx, by, 90, 40, rng.uniform(-40, 40), fill=LEAF_D, ink=INK, w=3)


def hook_frame(t):
    img = tree_bg()
    ss = SS(W, H, s=2)
    leaves_fg(ss, t, 1.0)
    cx, cy, s = 470, 980, 175
    # anéis de som saindo da barriga (embaixo, cabeça para cima)
    rings(ss, cx - 10, cy + 380, t, n=5, r0=80, r1=760, speed=0.8, rot=180, start=-80, end=80, w=20, a=250)
    rings(ss, cx - 10, cy + 380, t + 0.1, n=5, r0=80, r1=760, speed=0.8, rot=0, start=-80, end=80, w=20, a=250)
    cicada(ss, cx, cy, s, t=t, rot=-90, sing=1.0, eye=1.1)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.35)


def hook(ctx, lt):
    sh = 4 * math.sin(lt * 37)
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dx=sh, dy=6 * math.sin(lt * 1.4))


# ======================================================================= cena 2: estoura? mentira
def myth(ctx, lt):
    img = tree_bg().filter(ImageFilter.GaussianBlur(6))
    ss = SS(W, H, s=2)
    te = ctx.wt("estourar"); tm = ctx.wt("mentira"); tb = ctx.wt("barulho")
    inf = ease(clamp01(lt / max(0.3, te)))
    pop_ = clamp01((lt - te) / 0.35)
    calm = ease(clamp01((lt - tm) / 0.4))
    big = inf * (1 - calm)
    # balão da barriga (cartoon): barriga inflando
    cx, cy, s = 540, 960, 170
    cicada(ss, cx, cy, s, t=lt, rot=-90, sing=0.4 + 0.6 * calm, eye=1.1 + 0.3 * big)
    if big > 0.02:
        r = s * (0.6 + 0.9 * big)
        ss.circle(cx, cy + s * 1.3, r, fill=(*A.mixc(CI_L, (255, 240, 200), 0.3), int(200 * (1 - pop_ * 0.6))), ink=INK, w=6)
        ss.text((cx, cy + s * 1.3), "?", int(120 + 60 * big), "anton", fill=INK)
    if 0 < pop_ < 1 and calm < 1:
        for k in range(12):
            a = k * math.pi / 6
            r0, r1 = 160 + 200 * pop_, 260 + 320 * pop_
            ss.line([(cx + math.cos(a) * r0, cy + 220 + math.sin(a) * r0), (cx + math.cos(a) * r1, cy + 220 + math.sin(a) * r1)],
                    (*GOLD, int(255 * (1 - pop_))), 18)
    # carimbo MENTIRA
    if calm > 0:
        sc = lerp(1.6, 1.0, calm)
        ss.rrect(540 - 330 * sc, 1460 - 80 * sc, 540 + 330 * sc, 1460 + 80 * sc, 24, fill=(*RED, int(235 * calm)), ink=(255, 255, 255, int(255 * calm)), w=10)
        ss.text((540, 1460), "MENTIRA", int(120 * sc), "anton", fill=(255, 255, 255, int(255 * calm)))
    if lt > tb - 0.2:
        rings(ss, cx, cy + 320, lt, n=4, r0=80, r1=700, rot=180, start=-80, end=80, w=14)
        rings(ss, cx, cy + 320, lt, n=4, r0=80, r1=700, rot=0, start=-80, end=80, w=14)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.0 + 0.06 * big + 0.03 * lt / max(1, ctx.dur), dx=8 * math.sin(lt * 31) * calm)


# ======================================================================= raio-X (fundo)
def xray_bg(key="xray"):
    def mk():
        im = A.vgrad(W, H, [(0, NAVY), (1, (24, 36, 80))])
        ss = SS(W, H, s=1)
        for k in range(0, W, 90): ss.line([(k, 0), (k, H)], (40, 60, 120, 90), 2)
        for k in range(0, H, 90): ss.line([(0, k), (W, k)], (40, 60, 120, 90), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def tymbal(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    tp = ctx.wt("placas"); tc = ctx.wt("costelas")
    r = ease(clamp01((lt - tc + 0.3) / 0.5))
    z = ease(clamp01((lt - tp + 0.2) / 0.8))
    # a cigarra de lado em raio-X, a câmera chega na base da barriga
    cicada(ss, 640, 980, 190, t=lt, rot=0, xray=1.0, rib=r, eye=1.0)
    # setas indicando as 2 placas (uma de cada lado)
    pv = ease(clamp01((lt - tp + 0.1) / 0.4))
    if pv > 0:
        tx, ty = A.xf([(-0.42, -0.12)], 640, 980, 190)[0]
        A.arrow(ss, tx + 40, ty + 330, tx + 5, ty + 60, (*ZAP, int(255 * pv)), w=26)
        ss.text((tx + 60, ty + 390), "2 PLACAS", 74, "anton", fill=(*ZAP, int(255 * pv)), stroke=6)
    img.alpha_composite(ss.get())
    tx, ty = A.xf([(-0.42, -0.12)], 640, 980, 190)[0]
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.5 * z, cx=tx, cy=ty + 60 * z)


# ======================================================================= cena 4: lata × timbal
def plate(ss, cx, cy, R, buck, col, ink, ribcol, n=5, rib=True):
    """placa vista de frente que dobra (buck 0..1): as costelas entortam e o centro afunda"""
    ss.oval(cx, cy, R, R * 1.25, 0, fill=col, ink=ink, w=8)
    ss.oval(cx, cy, R * (0.85 - 0.25 * buck), R * (1.05 - 0.3 * buck), 0, fill=A.mixc(col, (40, 40, 50), 0.3 * buck))
    if rib:
        for k in range(n):
            yy = cy - R * 0.9 + k * R * 1.8 / (n - 1)
            hw = R * 0.85 * math.sqrt(max(0, 1 - ((yy - cy) / (R * 1.2)) ** 2))
            ss.line([(cx - hw, yy), (cx + (hw * 0.3) * (1 - 2 * buck), yy + 26 * buck), (cx + hw, yy)], ribcol, 14)


def click(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    tm = ctx.wt("músculo"); te = ctx.wt("estalam"); tl = ctx.wt("lata")
    pull = ease(clamp01((lt - tm) / 0.6))
    b = 0.0
    if lt > te - 0.1:
        b = 0.5 + 0.5 * math.sin((lt - te) * 18)  # estalando
    # esquerda: fundo de lata
    ss.rrect(80, 560, 500, 1360, 40, fill=CAN_D, ink=INK, w=8)
    lv = ease(clamp01((lt - tl + 0.4) / 0.4))
    plate(ss, 290, 960, 170, b * lv, CAN, INK, CAN_D, rib=False)
    ss.text((290, 1460), "LATA", 80, "anton", fill=(*CAN, 255), stroke=6)
    # direita: timbal com músculo vermelho puxando
    plate(ss, 790, 960, 170, b, A.mixc(CI_L, NAVY_L, 0.4), INK, ZAP)
    my = lerp(1260, 1320, pull)
    ss.line([(790, 960 + 40 * b), (790, my)], MUSC, 46)
    ss.circle(790, my, 50, fill=MUSC, ink=INK, w=6)
    ss.text((790, 1460), "TIMBAL", 80, "anton", fill=ZAP, stroke=6)
    # estalos
    if b > 0.85:
        for cx in (290, 790):
            for k in range(8):
                a = k * math.pi / 4
                ss.line([(cx + math.cos(a) * 220, 960 + math.sin(a) * 260), (cx + math.cos(a) * 280, 960 + math.sin(a) * 320)], GOLD, 12)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.05 * pull, dy=6 * b)


# ======================================================================= cena 5: 300 por segundo
def rate(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    t3 = ctx.wt("300")
    u = clamp01((lt - t3 + 0.2) / 1.2)
    n = int(300 * ease(u))
    ss.text((540, 760), "%d" % n, 300, "anton", fill=GOLD, stroke=12)
    ss.text((540, 960), "ESTALOS / SEGUNDO", 70, "anton", fill=(255, 255, 255), stroke=6)
    # onda de estalos (pulsos amarelos correndo)
    for k in range(60):
        x = (k * 22 - lt * 900) % (W + 40) - 20
        h = 160 * (0.4 + 0.6 * abs(math.sin(k * 1.7))) * (0.3 + 0.7 * ease(u))
        ss.line([(x, 1300 - h), (x, 1300 + h)], ZAP, 8)
    ss.line([(0, 1300), (W, 1300)], (*ZAP, 120), 4)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.0 + 0.04 * u + 0.01 * math.sin(lt * 50) * u)


# ======================================================================= cena 6: caixa de som
def box(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    to = ctx.wt("oca"); tc = ctx.wt("caixa")
    air = ease(clamp01((lt - to + 0.3) / 0.5))
    loud = ease(clamp01((lt - tc + 0.2) / 0.5))
    cx, cy, s = 650, 900, 210
    cicada(ss, cx, cy, s, t=lt, rot=0, xray=1.0, air=air, rib=1.0, sing=1.0)
    # eco dentro da barriga (pequenos anéis) e saindo grande
    ax, ay = A.xf([(-1.1, 0.0)], cx, cy, s)[0]
    rings(ss, ax, ay, lt, n=3, r0=20, r1=120, speed=2.0, col=AIR, w=8, start=-180, end=180)
    if loud > 0:
        rings(ss, ax, ay + s * 0.5, lt, n=5, r0=140, r1=900, speed=0.9, col=SOUND, w=18, a=int(240 * loud), rot=90,
              start=-70, end=70)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.06 * loud, dx=6 * math.sin(lt * 35) * loud)


# ======================================================================= cena 7: 106 decibéis
def db(ctx, lt):
    img = A.vgrad(W, H, [(0, (40, 30, 70)), (1, (16, 22, 50))])
    ss = SS(W, H, s=2)
    tm = ctx.wt("metro"); t1 = ctx.wt("106")
    rv = ease(clamp01((lt - tm + 0.4) / 0.5))
    lv = ease(clamp01((lt - t1 + 0.6) / 1.0))
    # medidor vertical 0–110
    x0, x1, y0, y1 = 620, 820, 1560, 420
    ss.rrect(x0 - 10, y1 - 20, x1 + 10, y0 + 10, 30, fill=(20, 20, 30), ink=(255, 255, 255), w=6)
    top = lerp(y0, y1 + (y0 - y1) * (1 - 106 / 110), lv)
    nseg = 22
    for k in range(nseg):
        ya = lerp(y0, y1, k / nseg); yb = lerp(y0, y1, (k + 1) / nseg) + 6
        if yb >= top - 1:
            c = A.mixc((80, 220, 120), (255, 210, 50), k / nseg) if k < nseg * 0.7 else A.mixc(GOLD, RED, (k - nseg * 0.7) / (nseg * 0.3))
            ss.rect(x0 + 8, yb, x1 - 8, ya - 4, fill=c)
    for v, lab in ((60, "conversa"), (90, "liquidificador")):
        yy = lerp(y0, y1, v / 110)
        ss.line([(x0 - 30, yy), (x0 - 5, yy)], (255, 255, 255), 6)
        ss.text((x0 - 50, yy), "%d %s" % (v, lab), 44, "mont-ExtraBold", fill=(220, 220, 235), anchor="rm")
    if lv > 0.6:
        ss.text((x1 + 30, top), "106", 110, "anton", fill=GOLD, anchor="lm", stroke=8)
    # cigarra pequena embaixo com régua de 50 cm
    cicada(ss, 260, 1760, 34, t=lt, rot=-90, sing=1.0, legs=False)
    if rv > 0:
        ss.line([(300, 1760), (lerp(300, 600, rv), 1760)], (255, 255, 255), 6)
        ss.text((450, 1700), "50 cm", 56, "anton", fill=(255, 255, 255, int(255 * rv)), stroke=4)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.0 + 0.05 * lv, dx=5 * math.sin(lt * 40) * lv)


# ======================================================================= cena 8: Visão do Bicho (ouvido na barriga)
def vision(ctx, lt):
    img = Image.new("RGBA", (W, H), (*GRAPH, 255))
    ss = SS(W, H, s=2)
    to = ctx.wt("ouvidos"); tb = ctx.wt("barriga")
    on = ease(clamp01((lt - to + 0.4) / 0.5))
    rng = np.random.default_rng(4)
    # mundo cinza, borrado: árvores
    for k in range(9):
        x = rng.uniform(0, W)
        ss.rect(x - 40, 300, x + 40, H, fill=(52, 54, 60))
        ss.circle(x, 300, rng.uniform(140, 220), fill=(58, 60, 66))
    # vizinhas cantando: pontos que emitem anéis ciano rumo à borda de baixo
    for k, (vx, vy) in enumerate(((200, 520), (860, 420), (540, 260), (900, 900))):
        ss.circle(vx, vy, 22, fill=(*CYAN, int(120 + 120 * on)))
        rings(ss, vx, vy, lt + k * 0.3, n=4, r0=30, r1=700, speed=0.7, col=CYAN, w=10, a=int(200 * on),
              start=-180, end=180)
    # borda de baixo: a barriga vista de cima, com os 2 tímpanos acendendo
    hit = ease(clamp01((lt - tb + 0.3) / 0.4))
    ss.oval(540, H + 40, 420, 260, 0, fill=A.mixc(CI, (70, 72, 80), 0.5), ink=INK, w=8)
    for sgn in (-1, 1):
        g = clamp01(0.3 * on + 0.7 * hit * (0.6 + 0.4 * math.sin(lt * 14 + sgn)))
        ss.oval(540 + sgn * 170, H - 110, 110, 60, sgn * 12, fill=A.mixc((110, 116, 124), CYAN, g), ink=INK, w=6)
        if g > 0.3:
            ss.oval(540 + sgn * 170, H - 110, 150, 90, sgn * 12, ink=(*CYAN, int(200 * g)), w=6)
    img.alpha_composite(ss.get())
    img = img.filter(ImageFilter.GaussianBlur(0.5))
    return A.cam(A.vignette(img, 0.55), zoom=1.02 + 0.04 * on, dy=-20 * hit)


# ======================================================================= cena 9: a casca vazia
def shell(ctx, lt):
    img = tree_bg()
    ss = SS(W, H, s=2)
    tc = ctx.wt("casca"); tr = ctx.wt("roupa")
    z = ease(clamp01((lt - tc + 0.3) / 0.8))
    # exúvia (marrom, translúcida, rachada nas costas), agarrada no tronco
    cx, cy, s = 600, 1050, 130
    cicada(ss, cx, cy, s, t=0, rot=-90, body=((176, 120, 60), (120, 78, 36), (214, 170, 110)), wings=False, eye=0.8, eye_col=(150, 100, 50))
    # rachadura nas costas
    pts = A.xf([(0.9, -0.75), (0.5, -0.6), (0.1, -0.72), (-0.3, -0.55)], cx, cy, s, -90)
    ss.line(pts, (40, 24, 12), 14)
    # a adulta voando para fora do quadro (verde)
    rv = ease(clamp01((lt - tr + 0.2) / 0.8))
    if rv > 0:
        cicada(ss, lerp(380, 220, rv), lerp(700, 380, rv), 70, t=lt, rot=-60, sing=0.5)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.05 + 0.25 * z, cx=cx, cy=cy - 100)


# ======================================================================= cena 10: anos embaixo da terra → início
def soil_bg(key="soil"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.18, SKY1), (0.2, SOIL), (1, SOIL_D)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(12)
        ss.poly([(640, -20), (1100, -20), (1100, 400), (600, 400)], fill=BARK)
        for k in range(90):
            ss.circle(rng.uniform(0, W), rng.uniform(420, H), rng.uniform(4, 14), fill=(120, 86, 60))
        for k in range(5):
            x0 = 700 + k * 80
            ss.line(A.spline([(x0, 390), (x0 - 120 - k * 40, 900), (x0 - 300 - k * 50, 1400), (x0 - 200, H + 40)], n=8, closed=False),
                    ROOT, 26 - k * 3)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.6) / (ctx.dur * 0.36)))
    base = hook_frame(tr)
    if k < 1:
        bg = soil_bg()
        ss = SS(W, H, s=2)
        tp = ctx.wt("pele")
        up = ease(clamp01((lt - tp + 0.6) / 1.4))
        # ninfa (marrom, sem asas, patas da frente grossas) na raiz, depois subindo
        ny = lerp(1250, 450, up)
        cicada(ss, 520, ny, 80, t=lt, rot=-90, body=((176, 120, 60), (120, 78, 36), (214, 170, 110)), wings=False,
               eye=0.9)
        for j in range(5):
            ss.circle(520 + 30 * math.sin(lt * 3 + j), ny + 200 + j * 60, 8, fill=(140, 100, 70, 160))
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.35), base, k)
    else:
        img = base
    sh = 4 * math.sin(tr * 37) * k
    return A.cam(img, zoom=lerp(1.02, 1.05 + 0.02 * math.sin(tr * 0.9), k), dx=sh, dy=6 * math.sin(tr * 1.4) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = tree_bg()
    ss = SS(W, H, s=2)
    rings(ss, 540, 1250, 0.3, n=5, r0=200, r1=900, speed=1.0, rot=180, start=-70, end=70, w=20)
    rings(ss, 540, 1250, 0.3, n=5, r0=200, r1=900, speed=1.0, rot=0, start=-70, end=70, w=20)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.2
    ss = SS(int(s * 5.4), int(s * 2.8), s=2)
    cicada(ss, s * 3.2, s * 1.2, s, t=0.0, rot=0, sing=0.0, eye=1.35)
    return ss.get()
