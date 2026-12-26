"""Dia 34A — "E se você fosse um poraquê, o peixe-elétrico?" (formato CURTO; paleta: rio amazônico barrento,
caramelo turvo → café, raios de sol âmbar, poraquê cinza-oliva com garganta laranja, eletricidade amarelo-limão;
Visão do Bicho em verde-petróleo quase preto com o campo elétrico em amarelo; raio-X azul-noite com as células em
amarelo; Volta e a pilha em sépia-pergaminho com cobre e zinco).

Cenas: hook (o poraquê atravessando a tela na diagonal, faíscas correndo pelo corpo), river (close no olhinho, água
barrenta embaçando tudo), vision (Visão do Bicho: o campo elétrico fraco em linhas amarelas; a pedra e o peixinho
entortam as linhas e acendem), cells (raio-X: o rabo cheio de células empilhadas acendendo em fila), cell (uma célula
sozinha e o medidor quase parado em 0,15 V), series (fila de pilhas acendendo e o contador subindo), boom (o choque:
clarão, raios e o medidor em 860 V), volta (pergaminho de 1800: Volta e os desenhos da raia-torpedo e do poraquê),
pile (discos de cobre e zinco empilhando e a faísca no topo), loop (VOLTA → VOLTAI → volta ao início).
Fatos: de Santana et al. 2019 (E. voltai, 860 V); eletrócitos em série (~0,15 V cada); Volta 1800 ("órgão elétrico
artificial", comparado à raia-torpedo e ao poraquê); eletrolocalização em água turva (órgão de Sachs).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

MUD_T = (196, 150, 86); MUD_M = (132, 92, 48); MUD_B = (58, 38, 22); SUN = (255, 196, 96)
EEL = (78, 84, 66); EEL_D = (52, 56, 44); EEL_L = (120, 128, 100); BELLY = (238, 132, 52); FIN = (150, 140, 104)
ELEC = (255, 232, 50); ELEC_L = (255, 252, 200)
VIS0 = (4, 18, 22); VIS1 = (10, 44, 48)
XR0 = (10, 16, 44); XR1 = (28, 44, 96)
PAPER = (240, 220, 178); PAPER_D = (196, 160, 104); SEPIA = (96, 64, 36)
COPPER = (214, 120, 64); ZINC = (176, 182, 190); CLOTH = (150, 112, 70)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= o poraquê de lado (cabeça em +x)
def _center(u, t, amp):
    return -u, amp * (u ** 1.2) * math.sin(7 * u - 3.2 * t)


def eel(ss, x, y, L, t=0.0, rot=0.0, flip=1, spark=0.0, amp=0.045, eye_s=1.0, col=EEL, alpha=255, xray=False):
    """origem = ponta do focinho; o corpo vai para -x (comprimento L px). spark 0..1 = faíscas em volta."""
    P = lambda q: A.xf(q, x, y, L, rot, flip)
    us = np.linspace(0.0, 1.0, 90)
    cs = [_center(u, t, amp) for u in us]
    top, bot = [], []
    for i, u in enumerate(us):
        a = cs[max(0, i - 1)]; b = cs[min(len(cs) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        hw = 0.052 * math.sqrt(min(1.0, u / 0.07)) * (1 - 0.86 * u ** 1.3) + 0.003
        top.append((cs[i][0] + nx * hw, cs[i][1] + ny * hw))
        bot.append((cs[i][0] - nx * hw, cs[i][1] - ny * hw))
    ink = (*INK, alpha)
    iw = max(2, L * 0.004)
    # nadadeira anal: fita ondulante embaixo, da garganta até a cauda
    fin = []
    for i in range(14, 90):
        u = us[i]
        fh = 0.026 * (1 - u) ** 0.4 * (0.75 + 0.25 * math.sin(26 * u - 9 * t))
        fin.append((bot[i][0], bot[i][1] + fh))
    finc = (*FIN, int(alpha * (0.55 if xray else 0.85)))
    ss.poly(P(bot[14:] [::-1] + fin), fill=finc, ink=ink, w=iw * 0.7)
    for i in range(16, 88, 4):
        ss.line(P([bot[i], fin[i - 14]]), (*A.mixc(FIN, INK, 0.3), int(alpha * 0.6)), max(1, L * 0.0015))
    body = top + bot[::-1]
    c = (*col, alpha)
    ss.poly(P(body), fill=c, ink=ink, w=iw)
    if not xray:
        # costas mais escuras e garganta laranja
        back = top[2:80] + [(p[0] * 0.5 + q[0] * 0.5, p[1] * 0.7 + q[1] * 0.3) for p, q in zip(top[2:80], bot[2:80])][::-1]
        ss.poly(P(back), fill=(*EEL_D, int(alpha * 0.7)))
        thr = [(p[0] * 0.45 + q[0] * 0.55, p[1] * 0.45 + q[1] * 0.55) for p, q in zip(top[3:26], bot[3:26])]
        ss.poly(P(thr + bot[3:26][::-1]), fill=(*BELLY, alpha))
        # linha lateral: pontinhos
        for i in range(10, 84, 3):
            mx = (top[i][0] + bot[i][0]) / 2; my = (top[i][1] * 0.6 + bot[i][1] * 0.4)
            ss.circle(*P([(mx, my)])[0], max(1.5, L * 0.0028), fill=(*EEL_L, int(alpha * 0.8)))
    # boca e olho
    ss.line(P([(-0.004, 0.012), (-0.045, 0.02)]), ink, max(2, L * 0.0035))
    ex, ey = P([(-0.032, -0.016)])[0]
    er = max(3, L * 0.0085 * eye_s)
    ss.circle(ex, ey, er, fill=(*(250, 236, 200), alpha), ink=ink, w=iw * 0.6)
    ss.circle(ex + er * 0.15 * flip, ey + er * 0.1, er * 0.62, fill=(*(20, 16, 20), alpha))
    ss.circle(ex - er * 0.15 * flip, ey - er * 0.3, er * 0.25, fill=(255, 255, 255, alpha))
    # faíscas
    if spark > 0:
        rng = np.random.default_rng(int(t * 30) % 997)
        for k in range(int(6 + 10 * spark)):
            i = int(rng.integers(20, 86))
            side = top if rng.random() < 0.5 else bot
            p0 = side[i]
            dirn = -1 if side is top else 1
            pts = [p0]
            for j in range(4):
                pts.append((pts[-1][0] + rng.uniform(-0.03, 0.03), pts[-1][1] + dirn * rng.uniform(0.01, 0.035)))
            PP = P(pts)
            ss.line(PP, (*ELEC, int(230 * spark)), max(3, L * 0.007))
            ss.line(PP, (*ELEC_L, int(255 * spark)), max(1.5, L * 0.0028))
    return P([(-0.032, -0.016)])[0], P, top, bot


# ======================================================================= o rio barrento
def river_bg(key="river"):
    def mk():
        im = A.vgrad(W, H, [(0, MUD_T), (0.45, MUD_M), (1, MUD_B)])
        ss = SS(W, H, s=1)
        # raios de sol
        for k, (x0, wd) in enumerate([(160, 120), (420, 70), (700, 160), (960, 90)]):
            ss.poly([(x0 - wd, -10), (x0 + wd, -10), (x0 + wd * 2.5 - 300, H), (x0 - wd * 2.5 - 300, H)], fill=(*SUN, 34))
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(24)))
        ss = SS(W, H, s=2)
        # fundo: raízes e folhas
        for k in range(7):
            bx = -60 + k * 190
            pts = [(bx, H + 40), (bx + 40, 1640 - 60 * (k % 3)), (bx + 120, 1520 - 40 * (k % 2)), (bx + 220, 1400 + 30 * (k % 3))]
            ss.line(A.spline(pts, n=8, closed=False), (*(46, 30, 18), 230), 34 - 3 * (k % 3))
        rng = np.random.default_rng(34)
        for k in range(16):
            x0, y0 = rng.uniform(0, W), rng.uniform(1700, 1920)
            ss.oval(x0, y0, rng.uniform(40, 80), rng.uniform(14, 24), rng.uniform(-30, 30),
                    fill=(*A.mixc((120, 96, 40), (70, 50, 24), rng.random()), 255), ink=(30, 20, 14), w=3)
        ss.poly([(-20, 1820), (300, 1760), (700, 1800), (1100, 1740), (1100, 1940), (-20, 1940)], fill=(44, 30, 18))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def particles(ss, t, n=50, seed=3, col=(232, 200, 140), a=150):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x0, y0 = rng.uniform(0, W), rng.uniform(0, H)
        sp = rng.uniform(10, 40)
        x = (x0 + sp * t + 30 * math.sin(t * 0.7 + k)) % W
        y = (y0 - sp * 0.6 * t) % H
        ss.circle(x, y, rng.uniform(3, 9), fill=(*col, int(a * rng.uniform(0.4, 1))))


# ======================================================================= cena 1: gancho
def hook_frame(t, with_eel=True):
    img = river_bg()
    ss = SS(W, H, s=2)
    particles(ss, t)
    if with_eel:
        sp = 0.55 + 0.45 * abs(math.sin(t * 5.3))
        hx = 880 + 20 * math.sin(t * 0.8); hy = 760 + 16 * math.sin(t * 1.1)
        glow = A.rgrad(520, [(0, (*ELEC, int(110 * sp))), (1, (*ELEC, 0))])
        img.alpha_composite(glow, (int(hx - 400 - 520), int(hy + 240 - 520)))
        eel(ss, hx, hy, 1550, t=t, rot=-30, spark=sp, eye_s=1.4)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.42)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.04 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.3))


# ======================================================================= cena 2: enxergo mal, água barrenta
def river(ctx, lt):
    b = clamp01(lt / max(1.0, ctx.dur))
    tb = ctx.wt("barrenta")
    g = ease(clamp01((lt - tb + 0.6) / 0.8))
    img = river_bg().filter(ImageFilter.GaussianBlur(float(6 + 10 * g)))
    ss = SS(W, H, s=2)
    particles(ss, lt, n=80, seed=8, a=200)
    # peixinho e pedra longe, sumindo na lama
    ss.oval(300 + 30 * math.sin(lt), 640, 70, 30, 0, fill=(150, 150, 120, int(200 * (1 - g))))
    ss.oval(240, 1500, 160, 90, 0, fill=(80, 70, 56, int(220 * (1 - g * 0.8))))
    img.alpha_composite(ss.get())
    img.alpha_composite(Image.new("RGBA", (W, H), (*MUD_M, int(60 + 120 * g))))
    s2 = SS(W, H, s=2)
    eel(s2, 960, 1000, 2300, t=lt * 0.6, rot=6, eye_s=1.5, amp=0.02)
    img.alpha_composite(s2.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.03 + 0.06 * ease(b), cx=820, cy=1000)


# ======================================================================= cena 3: Visão do Bicho (campo elétrico)
def vision(ctx, lt):
    img = A.vgrad(W, H, [(0, VIS0), (0.5, VIS1), (1, VIS0)])
    ss = SS(W, H, s=2)
    tc = ctx.wt("choque"); ts = ctx.wt("sinto")
    on = ease(clamp01((lt - tc + 0.4) / 0.5)); se = ease(clamp01((lt - ts + 0.3) / 0.5))
    cx, cy = 540, 1000
    rock = (250, 620, 110); fish = (820, 1420)
    fx = fish[0] + 40 * math.sin(lt * 1.5); fy = fish[1]
    # linhas de campo de um dipolo (cabeça + / cauda −), entortadas pelos objetos
    for j in range(1, 9):
        for sg in (-1, 1):
            pts = []
            for v in np.linspace(0, 1, 60):
                a = math.pi * v
                r = 90 * j
                px = cx + 360 * math.cos(a) * (0.6 + 0.12 * j)
                py = cy + sg * r * math.sin(a) * (1 + 0.04 * j)
                # objetos puxam as linhas
                for ox, oy, st in ((rock[0], rock[1], 1.0), (fx, fy, 0.8)):
                    d = math.hypot(px - ox, py - oy)
                    pull = st * 90 * math.exp(-(d / 180) ** 2) * se
                    if d > 1: px += (ox - px) / d * pull; py += (oy - py) / d * pull
                pts.append((px, py))
            ph = 0.5 + 0.5 * math.sin(lt * 7 - j * 0.6)
            ss.line(pts, (*ELEC, int(on * (60 + 120 * ph) * (1 - j / 11))), 5)
    # objetos sentidos acendem
    if se > 0:
        img.alpha_composite(A.rgrad(220, [(0, (*ELEC, int(140 * se))), (1, (*ELEC, 0))]), (rock[0] - 220, rock[1] - 220))
        img.alpha_composite(A.rgrad(180, [(0, (*ELEC, int(140 * se))), (1, (*ELEC, 0))]), (int(fx) - 180, int(fy) - 180))
    ss.oval(rock[0], rock[1], rock[2], rock[2] * 0.7, 10, ink=(*ELEC_L, int(255 * se)), w=8)
    ss.poly([(fx - 80, fy), (fx - 10, fy - 36), (fx + 60, fy), (fx - 10, fy + 36)], ink=(*ELEC_L, int(255 * se)), w=7)
    ss.poly([(fx - 80, fy), (fx - 120, fy - 34), (fx - 120, fy + 34)], ink=(*ELEC_L, int(255 * se)), w=7)
    img.alpha_composite(ss.get())
    s2 = SS(W, H, s=2)
    eel(s2, cx + 400, cy, 800, t=lt, col=(30, 70, 70), amp=0.03)
    img.alpha_composite(s2.get())
    return A.cam(A.vignette(img, 0.55), zoom=1.02 + 0.04 * se)


# ======================================================================= cena 4: raio-X, o rabo é bateria
def xray_bg(key="xray"):
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (0.5, XR1), (1, XR0)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 90): ss.line([(k, 0), (k, H)], (120, 150, 220, 40), 2)
        for k in range(0, H, 90): ss.line([(0, k), (W, k)], (120, 150, 220, 40), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def cells(ctx, lt):
    img = xray_bg()
    lay = SS(W, H, s=2)
    L = 1500
    _, P, top, bot = eel(lay, 1000, 760, L, t=lt * 0.5, rot=24, col=(150, 180, 230), amp=0.025, xray=True)
    a = np.array(lay.get()); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a))
    ss = SS(W, H, s=2)
    tm = ctx.wt("milhares")
    g = clamp01((lt - tm + 0.6) / 1.4)
    n = 0
    for i in range(16, 84, 2):
        for r in range(3):
            v0 = 0.18 + r * 0.24; v1 = v0 + 0.2
            q = [(lerp(top[i][0], bot[i][0], v0), lerp(top[i][1], bot[i][1], v0)),
                 (lerp(top[i + 2][0], bot[i + 2][0], v0), lerp(top[i + 2][1], bot[i + 2][1], v0)),
                 (lerp(top[i + 2][0], bot[i + 2][0], v1), lerp(top[i + 2][1], bot[i + 2][1], v1)),
                 (lerp(top[i][0], bot[i][0], v1), lerp(top[i][1], bot[i][1], v1))]
            lit = clamp01(g * 40 - n * 0.4)
            ss.poly(P(q), fill=(*A.mixc((70, 90, 150), ELEC, lit), 230), ink=(*INK, 200), w=2)
            n += 1
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.02 + 0.05 * ease(clamp01(lt / ctx.dur)), cx=560, cy=1120)


# ======================================================================= cena 5: uma célula, 0,15 V
def meter(ss, x, y, val, vmax=900, label=None, r=230):
    ss.rrect(x - r - 30, y - r - 40, x + r + 30, y + 150, 50, fill=(250, 248, 238), ink=INK, w=8)
    for k in range(11):
        a = math.radians(200 - 220 * k / 10)
        ss.line([(x + (r - 30) * math.cos(a), y - (r - 30) * math.sin(a)), (x + r * math.cos(a), y - r * math.sin(a))], INK, 6)
    a = math.radians(200 - 220 * clamp01(val / vmax))
    ss.line([(x, y), (x + (r - 20) * math.cos(a), y - (r - 20) * math.sin(a))], (220, 40, 40), 14)
    ss.circle(x, y, 24, fill=INK)
    ss.text((x, y + 90), label or f"{val:.0f} V", 78, "anton", fill=INK)


def cell_shape(ss, x, y, s, lit, t=0.0):
    ss.rrect(x - s, y - s * 0.32, x + s, y + s * 0.32, s * 0.18, fill=A.mixc((80, 100, 160), ELEC, lit), ink=INK, w=8)
    ss.text((x - s * 0.7, y), "+", s * 0.35, "anton", fill=INK)
    ss.text((x + s * 0.7, y), "−", s * 0.35, "anton", fill=INK)


def cell(ctx, lt):
    img = xray_bg()
    tn = ctx.wt("nada")
    tv = ctx.wt("0,15")
    g = ease(clamp01((lt - tv + 0.2) / 0.4)); d = ease(clamp01((lt - tn + 0.2) / 0.5))
    lit = 0.3 + 0.5 * g * (1 - 0.6 * d) + 0.1 * math.sin(lt * 9)
    img.alpha_composite(A.rgrad(260, [(0, (*ELEC, int(80 * lit))), (1, (*ELEC, 0))]), (540 - 260, 760 - 260))
    ss = SS(W, H, s=2)
    cell_shape(ss, 540, 760, 260, lit)
    meter(ss, 540, 1380, 0.15 * g, label="0,15 V")
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.0 + 0.05 * g, dx=6 * math.sin(lt * 30) * d * 0.2)


# ======================================================================= cena 6: pilhas em série
def battery(ss, x, y, s, lit):
    ss.rrect(x - s * 0.5, y - s * 0.2, x + s * 0.5, y + s * 0.2, s * 0.08, fill=A.mixc((60, 70, 100), ELEC, lit), ink=INK, w=5)
    ss.rrect(x + s * 0.5, y - s * 0.08, x + s * 0.6, y + s * 0.08, 4, fill=(200, 200, 200), ink=INK, w=4)
    ss.rect(x - s * 0.5 + 6, y - s * 0.2 + 5, x - s * 0.2, y + s * 0.2 - 5, fill=(*INK, 90))


def series(ctx, lt):
    img = xray_bg()
    td = ctx.wt("disparam"); tsm = ctx.wt("somadas")
    g = clamp01((lt - td + 0.2) / max(0.6, tsm - td + 0.4))
    ss = SS(W, H, s=2)
    N = 24
    for k in range(N):
        r, c = divmod(k, 4)
        x = 170 + c * 250; y = 330 + r * 190
        lit = clamp01(g * N * 1.1 - k)
        if lit > 0.5:
            img.alpha_composite(A.rgrad(110, [(0, (*ELEC, 70)), (1, (*ELEC, 0))]), (int(x) - 110, int(y) - 110))
        battery(ss, x, y, 200, lit)
        if c < 3: ss.line([(x + 120, y), (x + 130, y)], ELEC if lit > 0.5 else INK, 10)
    v = 860 * ease(g)
    ss.rrect(220, 1560, 860, 1780, 50, fill=(250, 248, 238), ink=INK, w=8)
    ss.text((540, 1672), f"{v:,.0f} V".replace(",", "."), 120, "anton", fill=(220, 40, 40) if g > 0.95 else INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.02 + 0.03 * g)


# ======================================================================= cena 7: o choque, 860 V
def bolt(ss, x0, y0, x1, y1, rng, w=16):
    pts = [(x0, y0)]
    for j in range(1, 8):
        v = j / 8
        pts.append((lerp(x0, x1, v) + rng.uniform(-60, 60), lerp(y0, y1, v) + rng.uniform(-60, 60)))
    pts.append((x1, y1))
    ss.line(pts, ELEC, w); ss.line(pts, ELEC_L, w * 0.4)


def boom(ctx, lt):
    t8 = ctx.wt("860")
    f = clamp01(1 - abs(lt - t8 - 0.15) / 0.5)
    img = river_bg()
    img.alpha_composite(Image.new("RGBA", (W, H), (*VIS0, 120)))
    ss = SS(W, H, s=2)
    rng = np.random.default_rng(int(lt * 15))
    sp = 0.5 + 0.5 * f
    img.alpha_composite(A.rgrad(700, [(0, (*ELEC, int(160 * sp))), (1, (*ELEC, 0))]), (540 - 700, 820 - 700))
    _, P, top, bot = eel(ss, 980, 700, 1150, t=lt * 1.6, rot=-12, spark=1.0, amp=0.07, eye_s=1.4)
    for k in range(int(4 + 8 * f)):
        a = rng.uniform(0, 2 * math.pi)
        bolt(ss, 520, 780, 520 + 900 * math.cos(a), 780 + 900 * math.sin(a), rng, w=10 + 10 * f)
    meter(ss, 540, 1480, 860 * ease(clamp01((lt - t8 + 0.3) / 0.6)), label="860 V", r=200)
    img.alpha_composite(ss.get())
    if f > 0:
        img = Image.blend(img, Image.new("RGBA", (W, H), (*ELEC_L, 255)), 0.45 * f)
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.05 * f, dx=14 * math.sin(lt * 40) * f, dy=10 * math.cos(lt * 37) * f)


# ======================================================================= cena 8: Volta, 1800
def paper_bg(key="paper"):
    def mk():
        im = A.vgrad(W, H, [(0, PAPER), (1, PAPER_D)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(1800)
        for k in range(60):
            ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(10, 60), fill=(*PAPER_D, 40))
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(8)))
        return A.vignette(im, 0.55)
    return cached(key, mk).copy()


def volta_head(ss, x, y, s, col=SEPIA):
    """busto de perfil (olhando para a direita), cabelo cacheado de 1800, gola alta"""
    ss.poly([(x - 1.1 * s, y + 2.2 * s), (x - 0.9 * s, y + 0.9 * s), (x + 0.6 * s, y + 0.8 * s), (x + 1.0 * s, y + 2.2 * s)],
            fill=(*A.mixc(col, INK, 0.3), 255), ink=INK, w=6)
    ss.poly([(x - 0.3 * s, y + 0.6 * s), (x + 0.4 * s, y + 0.6 * s), (x + 0.3 * s, y + 1.3 * s), (x - 0.25 * s, y + 1.25 * s)],
            fill=(248, 240, 220), ink=INK, w=5)
    ss.ellipse(x, y, 0.62 * s, 0.75 * s, fill=(236, 200, 160), ink=INK, w=6)
    ss.poly([(x + 0.55 * s, y - 0.05 * s), (x + 0.78 * s, y + 0.2 * s), (x + 0.56 * s, y + 0.28 * s)], fill=(236, 200, 160), ink=INK, w=5)
    for k in range(9):
        a = math.radians(110 + k * 22)
        ss.circle(x - 0.1 * s + 0.6 * s * math.cos(a), y - 0.15 * s - 0.6 * s * math.sin(a) * 0.9, 0.24 * s,
                  fill=(*A.mixc(col, (60, 40, 30), 0.4), 255), ink=INK, w=4)
    ss.circle(x + 0.34 * s, y - 0.12 * s, 0.06 * s, fill=INK)
    ss.line([(x + 0.36 * s, y + 0.42 * s), (x + 0.5 * s, y + 0.4 * s)], INK, 5)


def ray_sketch(ss, x, y, s, al):
    ss.ellipse(x, y, s, s * 0.85, fill=(*PAPER_D, int(al * 0.5)), ink=(*SEPIA, al), w=5)
    ss.poly([(x - s * 0.9, y + s * 0.2), (x - s * 2.0, y + s * 0.1), (x - s * 2.0, y + s * 0.4), (x - s * 0.9, y + s * 0.35)],
            ink=(*SEPIA, al), w=5)
    for sg in (-1, 1):
        ss.ellipse(x - s * 0.1, y + sg * s * 0.4, s * 0.25, s * 0.2, ink=(*SEPIA, al), w=4)
        for j in range(4):
            ss.line([(x - s * 0.25 + j * s * 0.1, y + sg * s * 0.3), (x - s * 0.25 + j * s * 0.1, y + sg * s * 0.5)], (*SEPIA, al), 3)


def volta(ctx, lt):
    img = paper_bg()
    ss = SS(W, H, s=2)
    ti = ctx.wt("italiano"); te = ctx.wt("elétricos")
    g = ease(clamp01((lt - ti + 0.3) / 0.5)); e = ease(clamp01((lt - te + 0.6) / 0.6))
    ss.text((780, 640), "1800", 200, "anton", fill=(*SEPIA, 230))
    volta_head(ss, 300, 760 + 40 * (1 - g), 190)
    ray_sketch(ss, 860, 1380, 110, int(255 * e))
    lay = SS(W, H, s=2)
    eel(lay, 1000, 1700, 640, t=lt * 0.6, rot=-6, col=PAPER_D, amp=0.04, alpha=int(255 * e))
    img.alpha_composite(ss.get())
    a = np.array(lay.get()); a[..., :3] = (a[..., :3] * 0.7 + np.array(SEPIA) * 0.3).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a))
    if e > 0:
        A.paste_c(img, A.sticker("RAIA-TORPEDO", size=40, fg=SEPIA, bg=PAPER), 820, 1500, alpha=e)
        A.paste_c(img, A.sticker("PORAQUÊ", size=40, fg=SEPIA, bg=PAPER), 760, 1830, alpha=e)
    return A.cam(img, zoom=1.02 + 0.04 * ease(clamp01(lt / ctx.dur)), cx=540, cy=900)


# ======================================================================= cena 9: a pilha de discos
def pile(ctx, lt):
    td = ctx.wt("discos"); tp = ctx.wt("pilha")
    g = clamp01((lt - td + 0.3) / max(0.6, tp - td + 0.2))
    c = ease(clamp01((lt - tp + 0.2) / 0.5))
    paper = paper_bg()
    col = A.vgrad(W, H, [(0, (34, 30, 64)), (1, (16, 14, 34))])
    img = Image.blend(paper, col, 0.85 * c)
    ss = SS(W, H, s=2)
    n = int(1 + 17 * g)
    base = 1600
    for k in range(n):
        kind = k % 3
        y = base - k * 40
        drop = clamp01((g * 18 - k)) if k == n - 1 else 1
        y -= 120 * (1 - ease(drop))
        colk = (COPPER, ZINC, CLOTH)[kind]
        ss.ellipse(540, y, 220, 44, fill=A.mixc(colk, (60, 40, 30), 0.25), ink=INK, w=5)
        ss.ellipse(540, y - 12, 220, 44, fill=colk, ink=INK, w=5)
    top = base - n * 40 - 30
    for x0 in (300, 780):
        ss.rrect(x0 - 16, top, x0 + 16, base + 60, 10, fill=(170, 130, 80), ink=INK, w=5)
    if c > 0:
        rng = np.random.default_rng(int(lt * 20))
        wire_l = [(320, top - 20), (360, top - 220), (500, top - 260)]
        wire_r = [(760, top - 20), (720, top - 220), (580, top - 260)]
        ss.line(wire_l, (200, 90, 50), 12); ss.line(wire_r, (200, 90, 50), 12)
        img.alpha_composite(A.rgrad(160, [(0, (*ELEC, int(200 * c))), (1, (*ELEC, 0))]), (540 - 160, int(top - 260) - 160))
        bolt(ss, 500, top - 260, 580, top - 260, rng, w=14)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.04 * c, cy=1200)


# ======================================================================= cena 10: VOLTA → VOLTAI → início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.8) / (ctx.dur * 0.18)))
    base = hook_frame(tr)
    if k >= 1:
        return A.cam(base, zoom=1.04 + 0.02 * math.sin(tr * 0.9), dy=6 * math.sin(tr * 1.3))
    tv = ctx.wt("voltai")
    u = ease(clamp01((lt - tv + 0.2) / 0.4))
    bg = river_bg()
    bg.alpha_composite(Image.new("RGBA", (W, H), (20, 14, 8, 150)))
    ss = SS(W, H, s=2)
    ss.rrect(120, 560, 960, 1000, 60, fill=(250, 244, 226), ink=INK, w=10)
    ss.text((540, 650), "Electrophorus", 70, "mont-ExtraBold", fill=SEPIA)
    word = "VOLTAI" if u > 0.5 else "VOLTA"
    ss.text((540, 830), word, int(170 + 30 * u), "anton", fill=A.mixc(SEPIA, (230, 170, 0), u), stroke=6, stroke_fill=INK)
    if u > 0:
        img_g = A.rgrad(300, [(0, (*ELEC, int(140 * u))), (1, (*ELEC, 0))])
        bg.alpha_composite(img_g, (540 - 300, 830 - 300))
    eel(ss, 1000, 1400, 900, t=lt, rot=-8, spark=0.5 * u, eye_s=1.3)
    bg.alpha_composite(ss.get())
    img = Image.blend(A.vignette(bg, 0.42), base, k)
    return A.cam(img, zoom=lerp(1.02, 1.04 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.3) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_eel=False)
    img.alpha_composite(A.rgrad(600, [(0, (*ELEC, 120)), (1, (*ELEC, 0))]), (540 - 600, 1150 - 600))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900)
    ww, hh = int(s * 1.2), int(s * 1.2)
    ss = SS(ww, hh, s=2)
    # corpo enrolado em S para caber inteiro
    eel(ss, ww * 0.9, hh * 0.22, s * 1.05, t=0.15, rot=-40, spark=0.0, amp=0.12, eye_s=2.6)
    return ss.get()
