"""Dia 12A — "E se você fosse um cachalote mergulhando 2 km?" (formato CURTO; paleta: pôr do sol magenta e dourado
sobre o mar, água verde-petróleo que escurece até o breu, cachalote cinza-chumbo com rugas, cliques em rosa-choque e
branco; raio-X azul-noite com oxigênio verde (ar), sangue vermelho e pressão em setas brancas).

Cenas: hook (a cauda gigante sai da água contra o pôr do sol, pingando, e o corpo afunda de cabeça), dark (descida:
régua de profundidade até 2.000 m, a cor some, setas de pressão), vision (Visão do Bicho: no breu, os cliques saem da
cabeça em arcos e acendem o que tocam), echo (o eco volta e a lula aparece desenhada em pontos), muscle (raio-X: pulmão
pequeno, músculo cheio de oxigênio verde), meat (músculo humano × músculo do cachalote, barra 1 × 10), lung (costelas e
pulmão murchando com a pressão), protect (alvéolo murcho: o ar vai para a traqueia e as bolhas não entram no sangue),
loop (volta à cauda saindo da água).
Nada de perigo provocado por gente.
Fatos: Ponganis 2011; tabela de mioglobina (cachalote ~5 g/100 g × humano ~0,44); Møhl et al. 2003; Univ. do Havaí.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (60, 30, 90); SKY1 = (220, 70, 130); SKY2 = (255, 170, 80); SUN = (255, 236, 170)
SEA0 = (20, 90, 100); SEA1 = (8, 50, 64); SEA2 = (2, 10, 16)
WH = (84, 82, 92); WH_D = (52, 50, 60); WH_L = (130, 128, 140); JAW = (200, 196, 204)
PINK = (255, 90, 160); PINK_L = (255, 190, 220)
XR0 = (10, 18, 46); XR1 = (24, 44, 96); XRL = (140, 200, 255)
O2 = (70, 230, 120); BLOOD = (210, 40, 50); BLOOD_D = (120, 16, 30); MEAT_H = (214, 90, 96); MEAT_W = (52, 14, 22)
YEL = (255, 222, 40)
WL = 760  # linha d'água no gancho
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= o cachalote
def whale(ss, x, y, s, t=0.0, ang=0.0, alpha=255, col=WH, ink=INK, eye=1.0, xray=False, w=None):
    """cachalote de lado, cabeça para a esquerda; origem = centro; s = meio comprimento"""
    a = alpha; iw = w or max(2, s * 0.012)
    def P(pts): return A.xf(pts, x, y, s, ang)
    tl = 0.05 * math.sin(t * 1.8)
    body = A.spline([(-1.0, -0.06), (-0.99, -0.2), (-0.9, -0.27), (-0.5, -0.28), (-0.2, -0.25), (0.15, -0.21),
                     (0.3, -0.24), (0.42, -0.18), (0.6, -0.13), (0.8, -0.07 + tl), (0.95, -0.03 + tl * 1.5),
                     (0.95, 0.03 + tl * 1.5), (0.78, 0.06 + tl), (0.45, 0.15), (0.0, 0.21), (-0.5, 0.2),
                     (-0.85, 0.15), (-0.98, 0.08)], n=6)
    fill = (*col, a) if col else None
    ink_c = (*ink[:3], a) if ink else None
    # cauda (nadadeira caudal) vista de lado/inclinada
    fk = [(0.9, tl * 1.5), (1.08, -0.16 + tl * 2), (1.16, -0.12 + tl * 2), (1.02, tl * 1.5),
          (1.16, 0.12 + tl * 2), (1.08, 0.16 + tl * 2)]
    ss.poly(P(fk), fill=fill, ink=ink_c, w=iw)
    ss.poly(P(body), fill=fill, ink=ink_c, w=iw)
    if xray:
        return
    if col:
        # barriga mais clara e mandíbula fina
        ss.poly(P(A.spline([(-0.5, 0.17), (0.0, 0.18), (0.4, 0.13), (0.0, 0.205), (-0.5, 0.195)], n=4)),
                fill=(*WH_L, int(a * 0.7)))
        ss.line(P([(-0.93, 0.12), (-0.75, 0.15), (-0.5, 0.17)]), (*JAW, a), max(2, s * 0.022))
        # rugas
        for k in range(9):
            xx = -0.1 + k * 0.085
            ss.line(P([(xx, -0.18 + 0.02 * (k % 2)), (xx + 0.03, -0.05), (xx - 0.01, 0.08)]), (*WH_D, int(a * 0.8)),
                    max(1, s * 0.007))
        # bossas do dorso
        for k in range(4):
            ss.circle(*P([(0.47 + k * 0.08, -0.17 + k * 0.025)])[0], s * 0.018, fill=(*WH_D, a))
        # nadadeira peitoral
        ss.oval(*P([(-0.42, 0.2)])[0], s * 0.09, s * 0.035, math.radians(ang + 25), fill=(*WH_D, a), ink=ink_c, w=iw)
        # olho
        ex, ey = P([(-0.55, 0.06)])[0]
        r = max(3, s * 0.022 * eye)
        ss.circle(ex, ey, r * 1.25, fill=(*WH_D, a))
        ss.circle(ex, ey, r, fill=(240, 236, 230, a))
        ss.circle(ex + r * 0.15, ey + r * 0.05, r * 0.62, fill=(14, 10, 14, a))
        ss.circle(ex - r * 0.2, ey - r * 0.25, r * 0.22, fill=(255, 255, 255, a))
        # espiráculo (na ponta da cabeça, puxado para a esquerda)
        ss.line(P([(-0.97, -0.21), (-0.93, -0.23)]), (*WH_D, a), max(2, s * 0.01))


def fluke(ss, x, y, s, flex=0.0, col=WH, ink=INK, alpha=255):
    """cauda erguida, vista de trás (origem = base do pedúnculo na água; s = meia envergadura)"""
    a = alpha; iw = max(3, s * 0.014)
    def P(pts): return [(x + px * s, y + py * s) for px, py in pts]
    stalk = [(-0.12, 0.2), (-0.09, -0.55), (0.09, -0.55), (0.12, 0.2)]
    ss.poly(P(stalk), fill=(*WH_D, a), ink=(*ink, a), w=iw)
    f = flex
    lobe = A.spline([(0.0, -0.5), (-0.35, -0.62 - f), (-0.8, -0.78 - f * 1.4), (-1.0, -0.98 - f * 1.6),
                     (-0.72, -0.9 - f), (-0.3, -0.84), (0.0, -0.74), (0.3, -0.84), (0.72, -0.9 - f),
                     (1.0, -0.98 - f * 1.6), (0.8, -0.78 - f * 1.4), (0.35, -0.62 - f)], n=6)
    ss.poly(P(lobe), fill=(*col, a), ink=(*ink, a), w=iw)
    # entalhe do meio e marcas claras na parte de baixo
    ss.line(P([(0.0, -0.74), (0.0, -0.6)]), (*WH_D, a), max(2, s * 0.012))
    for k, (px, py) in enumerate([(-0.55, -0.72), (0.5, -0.74), (-0.25, -0.66), (0.78, -0.86)]):
        ss.oval(*P([(px, py)])[0], s * 0.06, s * 0.02, 0.2 * k, fill=(*WH_L, int(a * 0.6)))


# ======================================================================= cenário
def surface_bg():
    def mk():
        img = A.vgrad(W, H, [(0, SKY0), (0.22, SKY1), (WL / H - 0.01, SKY2), (WL / H, SEA0), (0.75, SEA1), (1, SEA2)])
        img.alpha_composite(A.glow(330, SUN, 230), (540 - 330 + 180, WL - 330 - 40))
        ss = SS(W, H, s=1)
        ss.circle(720, WL - 40, 120, fill=(*SUN, 255))
        img.alpha_composite(ss.get())
        # mar acima do sol cortado pela água
        sea = A.vgrad(W, H - WL, [(0, SEA0), (0.5, SEA1), (1, SEA2)])
        img.paste(sea, (0, WL))
        return img
    return cached("surf", mk).copy()


def waves(img, t, a=200):
    ss = SS(W, H, s=1)
    for k in range(14):
        y = WL + 6 + k * k * 3.5
        xs = [(x, y + 6 * math.sin(x * 0.012 + t * 1.6 + k)) for x in range(-20, W + 40, 40)]
        col = (255, 200, 140, int(a * (1 - k / 14))) if k < 6 else (140, 220, 220, int(60 * (1 - k / 14)))
        ss.line(xs, col, 4 if k < 4 else 3)
    # brilho do sol na água
    for k in range(10):
        yy = WL + 14 + k * 18
        ww = 140 - k * 10 + 30 * math.sin(t * 2 + k)
        ss.line([(720 - ww, yy), (720 + ww, yy)], (255, 230, 170, int(200 * (1 - k / 10))), 6)
    img.alpha_composite(ss.get())


def hook_frame(t):
    img = surface_bg()
    # corpo afundando sob a água (silhueta escura e translúcida)
    ss = SS(W, H, s=2)
    whale(ss, 470 - 10 * t, 1330 + 14 * t, 470, t=t, ang=-62, col=(30, 50, 60), ink=None, alpha=200)
    img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(4)))
    waves(img, t)
    # a cauda erguida
    ss = SS(W, H, s=2)
    flex = 0.06 * math.sin(t * 1.3)
    fy = WL + 30 - 30 * math.sin(t * 0.9)
    fluke(ss, 560, fy, 400, flex=flex)
    # gotas caindo da borda
    rng = np.random.default_rng(4)
    for k in range(40):
        px = rng.uniform(-0.95, 0.95); ph = rng.uniform(0, 1)
        v = (t * 0.9 + ph) % 1
        y0 = fy - 400 * (0.95 - 0.25 * abs(px))
        ss.circle(560 + px * 400, y0 + 520 * v * v, 7 + 5 * (1 - v), fill=(230, 245, 255, int(230 * (1 - v))))
    # espuma na base
    for k in range(12):
        ss.circle(560 + (k - 6) * 22 + 6 * math.sin(t * 3 + k), WL + 34 + 6 * math.sin(k + t * 2), 20 + 8 * (k % 3),
                  fill=(255, 255, 255, 170))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.7), dx=8 * math.sin(lt * 0.5),
                 rot=0.6 * math.sin(lt * 0.6))


# ======================================================================= cena 2: descida até 2 km
def dark(ctx, lt):
    u = easeio(clamp01(lt / max(1.0, ctx.dur * 0.8)))
    top = A.mixc(SEA0, (2, 6, 12), u); bot = A.mixc(SEA1, (0, 0, 2), u)
    img = A.vgrad(W, H, [(0, top), (1, bot)])
    ss = SS(W, H, s=1)
    rng = np.random.default_rng(2)
    for k in range(90):  # partículas subindo (a câmera desce)
        x = rng.uniform(0, W); y = (rng.uniform(0, H) - lt * 260 * rng.uniform(0.6, 1.4)) % H
        ss.circle(x, y, rng.uniform(2, 4), fill=(190, 230, 230, int(120 * (1 - 0.5 * u))))
    img.alpha_composite(ss.get())
    ss = SS(W, H, s=2)
    whale(ss, 470, 980 + 20 * math.sin(lt), 360, t=lt * 2, ang=-70, alpha=255)
    # régua de profundidade
    d = int(round(2000 * u / 50) * 50)
    ss.line([(940, 300), (940, 1660)], (255, 255, 255, 200), 6)
    for k in range(5):
        yk = 300 + k * 340
        ss.line([(915, yk), (965, yk)], (255, 255, 255, 200), 5)
        ss.text((900, yk), f"{k * 500} m", 36, "mont-Bold", fill=(255, 255, 255, 210), anchor="rm")
    my = 300 + 1360 * u
    ss.poly([(975, my), (1020, my - 24), (1020, my + 24)], fill=PINK, ink=INK, w=3)
    ss.text((540, 1560), f"{d:,} m".replace(",", "."), 130, "anton", fill=PINK_L, stroke=9)
    # setas de pressão (aparecem no "200")
    p = ease(clamp01((lt - ctx.wt("200") + 0.3) / 0.5))
    if p > 0:
        for k in range(8):
            a = 2 * math.pi * k / 8 + 0.2
            r0 = 520 - 80 * p; r1 = r0 - 150
            cx, cy = 470, 980
            A.arrow(ss, cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * r1, cy + math.sin(a) * r1,
                    (230, 240, 255, int(230 * p)), w=22)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.5)


# ======================================================================= lula simples (contorno em pontos)
def squid_pts(x, y, s, t=0.0):
    """pontos do contorno de uma lula (cabeça para a esquerda)"""
    out = A.spline([(0.0, -0.3), (1.2, -0.35), (2.2, -0.12), (2.5, 0.0), (2.2, 0.12), (1.2, 0.35), (0.0, 0.3)], n=8)
    pts = [(x + px * s, y + py * s) for px, py in out]
    arms = []
    for k in range(8):
        yo = -0.25 + 0.5 * k / 7
        arms.append([(x - (0.1 + 1.6 * j / 9) * s, y + (yo * (1 + 0.5 * j / 9) + 0.15 * math.sin(t * 2 + k + j * 0.5)) * s)
                     for j in range(10)])
    return pts, arms


def clicks(ss, cx, cy, lt, period=0.42, rmax=1100, spread=0.55, col=PINK, w=10, n=4):
    """arcos de clique saindo da cabeça para a direita"""
    for k in range(n):
        v = ((lt / period) + k / n) % 1
        r = 60 + rmax * v
        pts = A.ell_pts(cx, cy, r, r, 0, 30, -spread, spread)
        ss.line(pts, (*col, int(240 * (1 - v))), max(3, w * (1 - 0.6 * v)), cap=True)


# ======================================================================= cena 3: Visão do Bicho
def vision(ctx, lt):
    img = Image.new("RGBA", (W, H), (2, 4, 10, 255))
    hx, hy = 150, 1100
    ss = SS(W, H, s=2)
    # alvos escondidos que acendem quando o arco passa
    targets = [(760, 760, "squid"), (640, 1380, "fish"), (930, 1180, "fish"), (520, 560, "fish")]
    period = 0.42
    for (tx, ty, kind) in targets:
        d = math.hypot(tx - hx, ty - hy)
        best = 0
        for k in range(4):
            v = ((lt / period) + k / 4) % 1
            r = 60 + 1100 * v
            best = max(best, clamp01(1 - abs(r - d) / 140))
        lit = max(best, 0.18 if lt > 0.8 else 0)
        if kind == "squid":
            pts, arms = squid_pts(tx, ty, 90, lt)
            ss.line(pts + pts[:1], (*PINK_L, int(255 * lit)), 7)
            for arm in arms: ss.line(arm, (*PINK_L, int(255 * lit)), 5)
        else:
            body = A.ell_pts(tx, ty, 60, 22, 0, 24)
            ss.line(body + body[:1], (*PINK_L, int(230 * lit)), 5)
            ss.line([(tx + 60, ty), (tx + 95, ty - 22), (tx + 95, ty + 22), (tx + 60, ty)], (*PINK_L, int(230 * lit)), 5)
    clicks(ss, hx, hy, lt, period=period, spread=0.75)
    img.alpha_composite(ss.get())
    # a cabeça do cachalote na borda esquerda (POV)
    ss = SS(W, H, s=2)
    whale(ss, hx + 520, hy + 70, 620, t=lt, ang=0, alpha=255, col=(40, 40, 50), ink=(90, 90, 110))
    img.alpha_composite(ss.get())
    ss = SS(W, H, s=2)
    ss.text((540, 1650), "230 dB", 110, "anton", fill=PINK_L, stroke=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.02 * math.sin(lt * 3), dx=4 * math.sin(lt * 9))


# ======================================================================= cena 4: o eco desenha a lula
def echo(ctx, lt):
    img = Image.new("RGBA", (W, H), (4, 6, 16, 255))
    tl = ctx.wt("lula")
    sx, sy = 640, 820
    ss = SS(W, H, s=2)
    # ecos voltando (arcos menores, para a esquerda, em direção à cabeça)
    for k in range(3):
        v = ((lt / 0.5) + k / 3) % 1
        r = 40 + 700 * v
        ss.line(A.ell_pts(sx, sy, r, r, 0, 24, math.pi - 0.5, math.pi + 0.5), (255, 255, 255, int(200 * (1 - v))), 6)
    # a lula se desenha ponto a ponto
    u = ease(clamp01((lt - 0.1) / max(0.6, tl + 0.4)))
    pts, arms = squid_pts(sx, sy, 150, lt)
    allp = pts + [p for arm in arms for p in arm]
    n = int(len(allp) * u)
    for i, (px, py) in enumerate(allp[:n]):
        ss.circle(px, py, 9, fill=(*PINK_L, 255))
        ss.circle(px, py, 20, fill=(*PINK, 70))
    img.alpha_composite(ss.get())
    ss = SS(W, H, s=2)
    whale(ss, 300, 1500, 560, t=lt, ang=-18, col=(40, 40, 50), ink=(90, 90, 110))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.03 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= raio-X
def xray_bg():
    return cached("xr", lambda: A.vgrad(W, H, [(0, XR1), (1, XR0)])).copy()


def grid(img, a=40):
    ss = SS(W, H, s=1)
    for x in range(0, W, 90): ss.line([(x, 0), (x, H)], (*XRL, a), 2)
    for y in range(0, H, 90): ss.line([(0, y), (W, y)], (*XRL, a), 2)
    img.alpha_composite(ss.get())


def muscle(ctx, lt):
    img = xray_bg(); grid(img)
    tm = ctx.wt("músculo")
    cx, cy, s = 600, 800, 460
    ss = SS(W, H, s=2)
    whale(ss, cx, cy, s, t=lt, ang=-8, col=(40, 70, 130), ink=XRL, alpha=170, xray=True, w=6)
    def P(pts): return A.xf(pts, cx, cy, s, -8)
    # pulmão (pequeno, rosa)
    lx, ly = P([(-0.35, -0.02)])[0]
    ss.oval(lx, ly, s * 0.13, s * 0.07, math.radians(-8), fill=(255, 150, 170, 170), ink=(255, 200, 210), w=4)
    ss.text((lx, ly - 150), "pulmão", 46, "mont-Black", fill=(255, 200, 210), stroke=6)
    # faixa de músculo ao longo do dorso
    band = A.spline([(-0.25, -0.2), (0.3, -0.19), (0.8, -0.05), (0.75, 0.0), (0.3, -0.07), (-0.25, -0.1)], n=5)
    ss.poly(P(band), fill=(150, 30, 50, 200), ink=(255, 120, 130), w=4)
    # oxigênio: poucos no pulmão, muitos no músculo (depois de "músculo")
    rng = np.random.default_rng(7)
    for k in range(6):
        ox, oy = P([(-0.35 + rng.uniform(-0.08, 0.08), -0.02 + rng.uniform(-0.04, 0.04))])[0]
        ss.circle(ox + 6 * math.sin(lt * 3 + k), oy, 11, fill=(*O2, 230))
    m = ease(clamp01((lt - tm + 0.4) / 0.8))
    for k in range(int(60 * m)):
        fu = rng.uniform(0, 1)
        bx = lerp(-0.2, 0.72, fu); by = lerp(-0.16, -0.08, rng.uniform(0, 1)) + 0.1 * max(0, fu - 0.6)
        ox, oy = P([(bx, by)])[0]
        ss.circle(ox, oy + 4 * math.sin(lt * 4 + k), 10, fill=(*O2, 240))
    if m > 0.3:
        mx, my = P([(0.3, -0.2)])[0]
        ss.text((mx, my - 120), "músculo", 52, "mont-Black", fill=(255, 140, 150), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.04 + 0.03 * lt / max(1, ctx.dur), dx=-10 * lt)


def meat_block(ss, cx, cy, wd, ht, col, n_o2, lt, seed):
    ss.rrect(cx - wd / 2, cy - ht / 2, cx + wd / 2, cy + ht / 2, 30, fill=col, ink=INK, w=6)
    for k in range(6):  # fibras
        yy = cy - ht / 2 + ht * (k + 1) / 7
        ss.line([(cx - wd / 2 + 20, yy), (cx + wd / 2 - 20, yy + 10 * math.sin(k))], (*A.mixc(col, (0, 0, 0), 0.3), 200), 5)
    rng = np.random.default_rng(seed)
    for k in range(n_o2):
        ss.circle(cx + rng.uniform(-wd / 2 + 30, wd / 2 - 30), cy + rng.uniform(-ht / 2 + 30, ht / 2 - 30)
                  + 5 * math.sin(lt * 3 + k), 12, fill=(*O2, 240))


def meat(ctx, lt):
    img = xray_bg(); grid(img, 30)
    t10 = ctx.wt("10"); tp = ctx.wt("preta")
    ss = SS(W, H, s=2)
    # bloco humano (rosado) e do cachalote (escurece até quase preto)
    meat_block(ss, 290, 760, 360, 440, MEAT_H, 3, lt, 1)
    v = ease(clamp01((lt - tp + 0.5) / 0.6))
    meat_block(ss, 790, 740, 400, 540, A.mixc((170, 40, 50), MEAT_W, v), 30, lt, 2)
    ss.text((290, 480), "VOCÊ", 70, "anton", fill=(255, 255, 255), stroke=7)
    ss.text((790, 410), "EU", 70, "anton", fill=PINK_L, stroke=7)
    # barras 1 × 10
    u = ease(clamp01((lt - t10 + 0.3) / 0.8))
    ss.rrect(130, 1360, 130 + 80, 1400, 12, fill=O2, ink=INK, w=4)
    ss.rrect(130, 1460, 130 + 80 + 720 * u, 1500, 12, fill=O2, ink=INK, w=4)
    ss.text((240, 1380), "1×", 50, "anton", fill=(255, 255, 255), anchor="lm", stroke=6)
    if u > 0.2: ss.text((130 + 100 + 720 * u, 1480), "10×", 60, "anton", fill=YEL, anchor="lm", stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * math.sin(lt * 0.8))


# ======================================================================= cena 7: o pulmão murcha
def lung(ctx, lt):
    img = xray_bg(); grid(img, 30)
    tm = ctx.wt("murcha")
    u = easeio(clamp01((lt - 0.2) / max(0.6, tm + 0.3)))
    cx, cy = 540, 780
    ss = SS(W, H, s=2)
    # pulmão (dois lobos) encolhendo
    k = lerp(1.0, 0.22, u)
    for sgn in (-1, 1):
        ss.oval(cx + sgn * 150 * lerp(1, 0.6, u), cy, 140 * k + 20, 300 * k + 30, 0, fill=(255, 150, 170, 200),
                ink=(255, 210, 220), w=5)
    # traqueia
    ss.line([(cx, cy - 480), (cx, cy - 260 * k - 40)], (255, 210, 220), 26)
    # costelas dobrando para dentro
    for j in range(6):
        yy = cy - 300 + j * 120
        for sgn in (-1, 1):
            bend = lerp(0, 120, u)
            ss.line(A.spline([(cx, yy), (cx + sgn * (380 - bend), yy + 40), (cx + sgn * (430 - bend * 1.3), yy + 140)],
                             n=6, closed=False), (220, 230, 255, 220), 14)
    # setas de pressão de todos os lados
    for j in range(10):
        a = 2 * math.pi * j / 10
        r0 = 700 - 60 * math.sin(lt * 4 + j) * 0.3 - 100 * u; r1 = r0 - 160
        A.arrow(ss, cx + math.cos(a) * r0, cy + math.sin(a) * r0 * 0.9, cx + math.cos(a) * r1, cy + math.sin(a) * r1 * 0.9,
                (230, 240, 255, 230), w=22)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * u, dx=6 * math.sin(lt * 7) * u)


# ======================================================================= cena 8: o gás não entra no sangue
def protect(ctx, lt):
    img = xray_bg(); grid(img, 30)
    tp = ctx.wt("protege")
    u = easeio(clamp01((lt - tp + 0.2) / 0.8))
    ss = SS(W, H, s=2)
    # vaso de sangue (embaixo)
    vy = 1320
    ss.rrect(-20, vy - 90, W + 20, vy + 90, 60, fill=(*BLOOD_D, 230), ink=(255, 120, 120), w=6)
    for k in range(10):
        x = (k * 130 + lt * 260) % (W + 200) - 100
        ss.oval(x, vy + 20 * math.sin(k), 46, 26, 0.2, fill=(*BLOOD, 255), ink=(255, 150, 150), w=3)
    # alvéolo (em cima), murchando
    ax, ay = 540, 860
    r = lerp(260, 70, u)
    ss.circle(ax, ay, r, fill=(255, 150, 170, 190), ink=(255, 210, 220), w=6)
    ss.line([(ax, ay - r), (ax, 260)], (255, 210, 220), 40)
    # bolhas de gás: antes, descem para o sangue; depois, sobem para a traqueia
    rng = np.random.default_rng(3)
    for k in range(14):
        ph = rng.uniform(0, 1); ox = rng.uniform(-0.6, 0.6)
        v = (lt * 0.8 + ph) % 1
        if u < 0.5:
            px, py = ax + ox * r, lerp(ay, vy, v)
        else:
            px, py = ax + ox * 30, lerp(ay, 260, v)
        ss.circle(px, py, 16, fill=(*O2, 230))
    if u > 0.7:
        ss.circle(860, 1110, 70, fill=(40, 200, 90), ink=INK, w=6)
        ss.line([(825, 1110), (850, 1140), (900, 1080)], (255, 255, 255), 16)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 9: loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    u = easeio(clamp01(lt / max(0.6, ctx.dur * 0.6)))
    img = hook_frame(tr)
    return A.cam(img, zoom=lerp(1.25, 1.05 + 0.02 * math.sin(tr * 0.7), u), dx=8 * math.sin(tr * 0.5) * u,
                 rot=0.6 * math.sin(tr * 0.6) * u)


# ======================================================================= capa
def cover_bg(cv):
    img = surface_bg()
    waves(img, 0.5)
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900) * 0.5
    w, h = int(s * 2.4), int(s * 0.75)
    ss = SS(w, h, s=2)
    whale(ss, w * 0.47, h * 0.5, s, t=0.4, ang=0, eye=2.6)
    return ss.get()
