"""Dia 11A — "E se você fosse uma cobra que vê calor?" (formato CURTO; paleta: chão de mata sem lua, verde-musgo quase
preto, folhas oliva escuras, jararaca castanho-areia com triângulos chocolate; a Visão do Bicho usa falsa cor térmica
"ferro" (roxo-escuro = frio → vermelho → laranja → amarelo-branco = quente). Raio-X: vermelho = calor, verde = ar,
amarelo = sinal elétrico no nervo.

Cenas: hook (close da cabeça da jararaca de lado, língua saindo, a fosseta pulsa e ondas de calor chegam do rato lá
no fundo), dark (o mesmo chão no breu, quase nada se vê; olho humano com interrogação), vision (Visão do Bicho:
varredura troca o breu pela imagem térmica, o rato brilha; focinho na borda inferior), pits (cabeça grande com setas
olho · fosseta · narina), membrane (corte da fosseta: funil, membrana fina, câmara de ar verde atrás), heat (raios
vermelhos do rato até a membrana, que passa de azul a vermelho), sensor (membrana com nervos, pulsos amarelos e
termômetro 0,001 °C), brain (imagem dos olhos + mapa de calor se encaixam), loop (cobra de venda nos olhos dá o bote
num alvo quente; volta ao quadro inicial).
Fatos: Gracheva et al. 2010 (TRPA1); Bakken & Krochmal 2007 (milésimos de grau); Noble & Schmidt 1937 (olhos tapados).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

BG0 = (8, 18, 16); BG1 = (18, 34, 28); LEAF = (40, 58, 34); LEAF_D = (26, 38, 24)
SN = (176, 140, 92); SN_D = (78, 52, 34); SN_B = (226, 210, 168); EYE = (196, 160, 40)
RAT = (120, 110, 104)
HEATC = (255, 70, 40); AIR = (60, 220, 130); ELEC = (255, 222, 40); COLD = (60, 120, 255)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def iron(v):
    """falsa cor térmica: 0 frio (roxo escuro) → 1 quente (amarelo-branco)"""
    stops = [(0, (14, 6, 40)), (0.3, (90, 20, 120)), (0.55, (220, 40, 60)), (0.75, (255, 130, 20)), (0.9, (255, 220, 60)),
             (1, (255, 255, 230))]
    v = clamp01(v)
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        if v <= p1: return A.mixc(c0, c1, (v - p0) / max(1e-6, p1 - p0))
    return stops[-1][1]


# ======================================================================= cenário (chão de mata)
def floor_bg(dark=1.0):
    def mk():
        im = A.vgrad(W, H, [(0, (4, 10, 14)), (0.45, BG0), (1, BG1)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(11)
        for k in range(40):  # troncos ao fundo
            x = rng.uniform(-50, W + 50); w = rng.uniform(30, 90)
            ss.rect(x, 0, x + w, rng.uniform(700, 1000), (14, 26, 24))
        for k in range(260):  # folhas no chão
            x = rng.uniform(-40, W + 40); y = rng.uniform(900, H + 40); r = rng.uniform(26, 70)
            ss.oval(x, y, r, r * 0.42, rng.uniform(0, 180), fill=LEAF if rng.random() < 0.5 else LEAF_D, ink=(12, 20, 12), w=2)
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(2))
    return cached("cb_bg", mk).copy()


def thermal_bg():
    def mk():
        im = A.vgrad(W, H, [(0, iron(0.02)), (0.5, iron(0.1)), (1, iron(0.2))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(11)
        for k in range(40):
            x = rng.uniform(-50, W + 50); w = rng.uniform(30, 90)
            ss.rect(x, 0, x + w, rng.uniform(700, 1000), (*iron(0.13), 255))
        for k in range(260):
            x = rng.uniform(-40, W + 40); y = rng.uniform(900, H + 40); r = rng.uniform(26, 70)
            ss.oval(x, y, r, r * 0.42, rng.uniform(0, 180), fill=iron(rng.uniform(0.14, 0.26)))
        im.alpha_composite(ss.get())
        return im.filter(ImageFilter.GaussianBlur(5))
    return cached("cb_tbg", mk).copy()


# ======================================================================= rato
def rat(ss, x, y, s, t=0.0, fill=RAT, ink=INK, flip=1, hot=None):
    """origem = centro do corpo; s ~ comprimento do corpo; cabeça para a direita (flip=-1 → esquerda).
    hot=(cor do corpo, cor do centro) desenha em falsa cor térmica."""
    def P(pts): return A.xf(pts, x, y, s, 0, flip)
    iw = max(2, s * 0.03)
    tail = [(-0.5, 0.15), (-0.9, 0.25 + 0.05 * math.sin(t * 3)), (-1.3, 0.1 + 0.08 * math.sin(t * 3 + 1)),
            (-1.6, 0.2 + 0.06 * math.sin(t * 3 + 2))]
    tc = hot[0] if hot else (170, 130, 130)
    ss.line(P(tail), tc, max(2, s * 0.05))
    c_body = hot[0] if hot else fill
    ss.poly(P(A.ell_pts(0, 0, 0.55, 0.3, 0)), fill=c_body, ink=None if hot else ink, w=iw)
    ss.poly(P(A.ell_pts(0.55, -0.05 + 0.02 * math.sin(t * 8), 0.28, 0.2, 10)), fill=c_body, ink=None if hot else ink, w=iw)
    ss.poly(P(A.ell_pts(0.42, -0.25, 0.1, 0.12, 0)), fill=hot[1] if hot else (210, 160, 160), ink=None if hot else ink, w=iw)
    if hot:
        ss.poly(P(A.ell_pts(0.05, 0, 0.36, 0.18, 0)), fill=hot[1])
        ss.poly(P(A.ell_pts(0.6, -0.05, 0.14, 0.1, 10)), fill=hot[1])
    else:
        ex, ey = P([(0.66, -0.1)])[0]; ss.circle(ex, ey, s * 0.035, fill=(10, 10, 10))
    for k in range(2):
        bx = -0.25 + k * 0.5
        ss.line(P([(bx, 0.22), (bx + 0.05, 0.34)]), hot[0] if hot else (170, 130, 130), max(2, s * 0.04))


def hot_rat(img, x, y, s, t=0.0, flip=1, heat=1.0):
    """rato em falsa cor térmica com brilho"""
    A.paste_c(img, A.glow(int(s * 1.3), iron(0.8), int(160 * heat)), x, y)
    ss = SS(W, H, s=2)
    rat(ss, x, y, s, t, flip=flip, hot=(iron(0.55 + 0.25 * heat), iron(0.8 + 0.2 * heat)))
    img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(3)))


# ======================================================================= cobra
def snake_head(ss, x, y, s, t=0.0, flip=1, ang=0.0, tongue=1.0, pit_glow=0.0, blind=False, col=SN, dark=SN_D, neck=True):
    """cabeça de jararaca de lado. origem = centro da cabeça; s ~ comprimento da cabeça; focinho para a direita"""
    def P(pts): return A.xf(pts, x, y, s, ang, flip)
    iw = max(2, s * 0.03)
    # língua bífida (sai e volta)
    tg = max(0.0, math.sin(t * 7)) * tongue
    if tg > 0.05:
        L = 0.35 + 0.45 * tg
        ss.line(P([(0.55, 0.12), (0.55 + L, 0.14)]), (200, 30, 60), max(2, s * 0.035))
        ss.line(P([(0.55 + L, 0.14), (0.65 + L, 0.05)]), (200, 30, 60), max(2, s * 0.028))
        ss.line(P([(0.55 + L, 0.14), (0.65 + L, 0.24)]), (200, 30, 60), max(2, s * 0.028))
    # pescoço
    if neck: ss.poly(P([(-0.4, -0.3), (-1.4, -0.32), (-1.4, 0.38), (-0.4, 0.34)]), fill=col)
    for k in range(3 if neck else 0):
        cx = -0.75 - k * 0.5
        ss.poly(P([(cx - 0.18, -0.3), (cx + 0.18, -0.3), (cx, 0.05)]), fill=dark)
    if neck: ss.poly(P([(-1.4, 0.2), (-0.35, 0.18), (-0.35, 0.36), (-1.4, 0.38)]), fill=SN_B)
    # cabeça triangular
    head = A.spline([(-0.55, -0.32), (0.0, -0.4), (0.5, -0.24), (0.68, 0.0), (0.56, 0.2), (0.0, 0.3), (-0.55, 0.34)],
                    n=8)
    ss.poly(P(head), fill=col, ink=INK, w=iw)
    ss.poly(P(A.spline([(-0.5, 0.2), (0.0, 0.18), (0.5, 0.13), (0.55, 0.2), (0.0, 0.3), (-0.5, 0.33)], n=6)), fill=SN_B)
    # faixa escura atrás do olho
    ss.poly(P([(-0.05, -0.02), (-0.55, 0.05), (-0.55, 0.16), (-0.05, 0.06)]), fill=dark)
    # olho grande, pupila vertical
    ex, ey = P([(0.12, -0.1)])[0]
    ss.circle(ex, ey, s * 0.12, fill=EYE, ink=INK, w=iw)
    ss.ellipse(ex, ey, s * 0.03, s * 0.1, fill=(12, 8, 6))
    ss.circle(ex - s * 0.04, ey - s * 0.05, s * 0.025, fill=(255, 255, 255))
    if blind:
        ss.poly(P([(0.25, -0.38), (-0.05, -0.38), (-0.05, 0.12), (0.25, 0.12)]), fill=(240, 236, 226), ink=INK, w=iw)
    # fosseta (entre o olho e a narina)
    px, py = P([(0.4, 0.02)])[0]
    if pit_glow > 0:
        ss.circle(px, py, s * 0.11, fill=(*HEATC, int(120 * pit_glow)))
    ss.circle(px, py, s * 0.045, fill=(20, 10, 8), ink=INK, w=iw * 0.6)
    nx, ny = P([(0.6, -0.08)])[0]
    ss.circle(nx, ny, s * 0.02, fill=(20, 10, 8))
    # escama acima do olho
    ss.poly(P([(-0.05, -0.27), (0.28, -0.3), (0.3, -0.22), (0.0, -0.2)]), fill=dark)


def snake_body(ss, pts, w, col=SN, dark=SN_D, ink=INK):
    """corpo grosso ao longo dos pontos, com triângulos escuros"""
    ss.line(pts, ink, w + 8)
    ss.line(pts, col, w)
    for k in range(1, len(pts) - 1, 2):
        (x0, y0), (x1, y1) = pts[k - 1], pts[k + 1]
        a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a), math.cos(a)
        cx, cy = pts[k]
        ss.poly([(cx - math.cos(a) * w * 0.35 - nx * w * 0.48, cy - math.sin(a) * w * 0.35 - ny * w * 0.48),
                 (cx + math.cos(a) * w * 0.35 - nx * w * 0.48, cy + math.sin(a) * w * 0.35 - ny * w * 0.48),
                 (cx + nx * w * 0.1, cy + ny * w * 0.1)], fill=dark)


# ======================================================================= cena 1: gancho
def hook_frame(t):
    img = floor_bg()
    # rato quente lá no fundo (um tom acima do breu, só um vulto) + ondas de calor
    A.paste_c(img, A.glow(150, (255, 120, 60), 70), 840, 900)
    ss = SS(W, H, s=2)
    rat(ss, 840, 900, 150, t, fill=(60, 54, 50), ink=(20, 16, 14), flip=-1)
    for k in range(4):
        ph = (t * 0.6 + k * 0.25) % 1
        cx, cy = lerp(800, 580, ph), lerp(910, 1400, ph)
        ss.circle(cx, cy, 40 + 90 * ph, ink=(*HEATC, int(200 * (1 - ph))), w=8)
    # corpo enrolado embaixo + cabeça grande
    sway = 12 * math.sin(t * 1.6)
    body = [(-80, 1790), (200, 1880), (500, 1840), (640, 1720), (520, 1610), (300, 1580 + sway * 0.5)]
    snake_body(ss, body, 120)
    snake_head(ss, 400, 1480 + sway, 420, t=t, ang=-12, pit_glow=0.6 + 0.4 * math.sin(t * 5))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.5)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.8), dx=8 * math.sin(lt * 0.9), rot=0.4 * math.sin(lt * 0.7))


# ======================================================================= cena 2: breu (como você vê)
def dark(ctx, lt):
    img = floor_bg()
    ss = SS(W, H, s=2)
    rat(ss, 600, 1000, 170, lt, fill=(38, 36, 34), ink=(16, 14, 12), flip=-1)
    img.alpha_composite(ss.get())
    img = Image.blend(img, Image.new("RGBA", (W, H), (2, 4, 6, 255)), 0.72)
    ss = SS(W, H, s=2)
    ex, ey = 540, 560
    blink = 1 - 0.9 * max(0, math.sin(lt * 3.0)) ** 30
    ss.ellipse(ex, ey, 230, 120 * blink, fill=(220, 216, 210), ink=(255, 255, 255), w=6)
    ss.circle(ex + 30 * math.sin(lt * 2.2), ey, 80 * min(1, blink * 1.3), fill=(70, 90, 110))
    ss.circle(ex + 30 * math.sin(lt * 2.2), ey, 40 * min(1, blink * 1.3), fill=(8, 8, 8))
    q = ease(clamp01((lt - ctx.wt("breu")) / 0.4))
    if q > 0:
        ss.text((ex + 300, ey - 140), "?", int(160 * q) + 1, "anton", fill=(255, 255, 255), stroke=8)
        ss.text((ex - 310, ey - 120), "?", int(110 * q) + 1, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.6), zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: Visão do Bicho (térmica)
def vision(ctx, lt):
    u = ease(clamp01((lt - 0.1) / max(0.6, ctx.wt("brilha") + 0.2)))
    a = floor_bg()
    ss = SS(W, H, s=2); rat(ss, 600, 1000, 190, lt, fill=(38, 36, 34), ink=(16, 14, 12), flip=-1); a.alpha_composite(ss.get())
    a = Image.blend(a, Image.new("RGBA", (W, H), (2, 4, 6, 255)), 0.72)
    b = thermal_bg()
    hot_rat(b, 600 + 20 * math.sin(lt * 1.5), 1000, 190, lt, flip=-1, heat=0.85 + 0.15 * math.sin(lt * 4))
    tq = ctx.wt("quente")
    if lt > tq - 0.1:
        ss = SS(W, H, s=2)
        ss.text((600, 760), "QUENTE", 70, "anton", fill=iron(0.95), stroke=7)
        ss.text((540, 1560), "frio", 60, "anton", fill=(150, 120, 255), stroke=6)
        b.alpha_composite(ss.get())
    x = int(W * u)
    img = b.copy(); img.paste(a.crop((x, 0, W, H)), (x, 0))
    ss = SS(W, H, s=2)
    if 0 < u < 1: ss.line([(x, 0), (x, H)], iron(0.9), 10)
    # focinho na borda inferior (POV) com a língua
    snake_head(ss, 540, 1930, 620, t=lt, ang=-90, tongue=1.0, col=A.mixc(SN, iron(0.35), u), dark=A.mixc(SN_D, iron(0.25), u))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.45), zoom=1.0 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 4: os dois buracos
def pits(ctx, lt):
    img = A.vgrad(W, H, [(0, (24, 40, 34)), (1, (8, 16, 14))])
    ss = SS(W, H, s=2)
    hx, hy, hs = 430, 800, 620
    snake_head(ss, hx, hy, hs, t=lt, tongue=0.6, pit_glow=0.5 + 0.5 * math.sin(lt * 5))
    ex, ey = hx + 0.12 * hs, hy - 0.1 * hs
    px, py = hx + 0.4 * hs, hy + 0.02 * hs
    nx, ny = hx + 0.6 * hs, hy - 0.08 * hs
    to, tn, tb = ctx.wt("olho"), ctx.wt("nariz"), ctx.wt("buracos")
    if lt > to - 0.1:
        A.arrow(ss, ex - 120, ey - 320, ex - 20, ey - 110, (255, 255, 255), w=18, iw=4)
        ss.text((ex - 140, ey - 370), "olho", 56, "mont-Black", fill=(255, 255, 255), stroke=5)
    if lt > tn - 0.1:
        A.arrow(ss, nx + 120, ny - 330, nx + 10, ny - 40, (255, 255, 255), w=18, iw=4)
        ss.text((nx + 120, ny - 380), "narina", 56, "mont-Black", fill=(255, 255, 255), stroke=5)
    g = ease(clamp01((lt - tb + 0.15) / 0.4))
    if g > 0:
        ss.circle(px, py, 80 + 20 * math.sin(lt * 6), ink=(*ELEC, int(255 * g)), w=10)
        A.arrow(ss, px + 40, py + 360, px + 10, py + 100, ELEC, w=22, iw=4)
        ss.text((px + 40, py + 420), "fosseta", 64, "anton", fill=ELEC, stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.1 * ease(clamp01(lt / max(0.5, ctx.dur))), cx=px, cy=py)


# ======================================================================= cena 5: corte da fosseta
def pit_cut(ss, cx, cy, mem_col, air=1.0, t=0.0):
    """funil visto em corte: abertura à esquerda, membrana no meio, câmara de ar atrás (direita)"""
    tissue = (150, 112, 76)
    ss.rect(cx - 520, cy - 420, cx + 520, cy + 420, tissue)
    # cavidade: funil abrindo para a esquerda
    ss.poly([(cx - 520, cy - 300), (cx - 40, cy - 170), (cx - 40, cy + 170), (cx - 520, cy + 300)], fill=(20, 26, 30))
    # câmara de ar
    ss.poly(A.ell_pts(cx + 160, cy, 190, 170, 0), fill=(*AIR, int(110 * air)), ink=(*AIR, 255), w=5)
    for k in range(6):
        ph = (t * 0.5 + k / 6) % 1
        ss.circle(cx + 160 + 120 * math.cos(k * 1.1 + t), cy + lerp(130, -130, ph), 10, fill=(200, 255, 220, int(200 * (1 - ph))))
    # membrana
    wob = 6 * math.sin(t * 4)
    ss.line([(cx - 30, cy - 200), (cx - 30 + wob, cy), (cx - 30, cy + 200)], mem_col, 14)


def membrane(ctx, lt):
    img = A.vgrad(W, H, [(0, (40, 30, 24)), (1, (16, 12, 10))])
    ss = SS(W, H, s=2)
    cx, cy = 540, 1000
    pit_cut(ss, cx, cy, (230, 200, 190), air=ease(clamp01((lt - ctx.wt("ar") + 0.2) / 0.5)), t=lt)
    tp = ctx.wt("papel")
    g = ease(clamp01((lt - tp + 0.1) / 0.4))
    if g > 0:  # folha de papel comparada (mais grossa)
        ss.rrect(cx - 360, cy + 470, cx - 300, cy + 680, 6, fill=(250, 248, 240), ink=INK, w=4)
        ss.rrect(cx - 40, cy + 470, cx - 34, cy + 680, 2, fill=(230, 200, 190))
        ss.text((cx - 330, cy + 740), "papel", 46, "mont-Black", fill=(255, 255, 255))
        ss.text((cx - 37, cy + 740), "pele", 46, "mont-Black", fill=(255, 255, 255))
    ss.text((cx + 160, cy - 260), "ar", 70, "anton", fill=AIR, stroke=6)
    A.arrow(ss, cx - 240, cy - 440, cx - 50, cy - 230, (255, 255, 255), w=18, iw=4)
    ss.text((cx - 260, cy - 480), "membrana", 54, "mont-Black", fill=(255, 255, 255), stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), dx=-8 * lt)


# ======================================================================= cena 6: o calor chega como luz invisível
def heat(ctx, lt):
    img = A.vgrad(W, H, [(0, (30, 24, 20)), (1, (12, 10, 8))])
    ss = SS(W, H, s=2)
    rat(ss, 240, 720, 260, lt, flip=1)
    te = ctx.wt("esquenta")
    v = ease(clamp01((lt - te + 0.1) / 0.8))
    mem = A.mixc(COLD, HEATC, v)
    pit_cut(ss, 640, 1300, mem, t=lt)
    for k in range(6):  # raios ondulados do rato até a membrana
        ph = (lt * 0.8 + k / 6) % 1
        x0, y0, x1, y1 = 330, 780, 610, 1300
        pts = []
        for j in range(12):
            u = j / 11 * ph
            px, py = lerp(x0, x1, u), lerp(y0, y1, u)
            off = 18 * math.sin(u * 30 + k)
            pts.append((px + off, py - off * 0.4 + (k - 2.5) * 22))
        ss.line(pts, (*HEATC, int(230 * (1 - 0.5 * ph))), 9)
    if v > 0:
        ss.circle(610, 1300, 120 * v, fill=(*HEATC, int(90 * v)))
    ss.text((760, 720), "infravermelho", 56, "mont-Black", fill=HEATC, stroke=5)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 7: sensor de milésimos de grau
def sensor(ctx, lt):
    img = A.vgrad(W, H, [(0, (20, 16, 30)), (1, (6, 6, 12))])
    ss = SS(W, H, s=2)
    # membrana grande na vertical, com nervos saindo para a direita
    tm = ctx.wt("milésimos")
    hv = 0.5 + 0.5 * clamp01((lt - tm + 0.4) / 0.8)
    ss.rrect(150, 420, 230, 1500, 30, fill=A.mixc(COLD, HEATC, hv), ink=INK, w=4)
    for k in range(5):
        y = 520 + k * 230
        pts = [(230, y), (420, y + 30 * math.sin(k)), (620, y - 40), (820, 1350), (1000, 1350)]
        ss.line(pts, (210, 190, 170), 10)
        ph = (lt * 1.6 + k * 0.21) % 1
        n = len(pts) - 1; i = min(n - 1, int(ph * n)); f = ph * n - i
        qx, qy = lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)
        ss.circle(qx, qy, 26, fill=(*ELEC, 120)); ss.circle(qx, qy, 14, fill=ELEC)
    # termômetro
    tx, ty = 840, 560
    ss.rrect(tx - 40, ty - 300, tx + 40, ty + 200, 40, fill=(240, 240, 250), ink=INK, w=5)
    ss.circle(tx, ty + 240, 80, fill=HEATC, ink=INK, w=5)
    lvl = lerp(ty + 190, ty + 120, hv)
    ss.rect(tx - 18, lvl, tx + 18, ty + 200, HEATC)
    for k in range(6):
        ss.line([(tx + 40, ty - 260 + k * 80), (tx + 70, ty - 260 + k * 80)], INK, 4)
    if lt > tm - 0.1:
        ss.text((tx - 20, ty + 420), "+0,001 °C", 72, "anton", fill=ELEC, stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * math.sin(lt * 2))


# ======================================================================= cena 8: cérebro junta calor + olhos
def brain(ctx, lt):
    tj = ctx.wt("junta")
    u = easeio(clamp01((lt - tj) / 1.0))
    # imagem dos olhos (cinza, fraca) e mapa de calor (borrado), lado a lado → se encaixam
    eyes_img = floor_bg()
    ss = SS(W, H, s=2); rat(ss, 540, 1080, 220, lt, fill=(70, 66, 62), flip=-1); eyes_img.alpha_composite(ss.get())
    eyes_img = Image.blend(eyes_img, Image.new("RGBA", (W, H), (10, 12, 14, 255)), 0.5).convert("L").convert("RGBA")
    th = thermal_bg(); hot_rat(th, 540, 1080, 220, lt, flip=-1)
    th = th.filter(ImageFilter.GaussianBlur(10))
    pw, ph = 500, 890
    img = A.vgrad(W, H, [(0, (16, 12, 26)), (1, (6, 4, 10))])
    a = eyes_img.resize((pw, ph)); b = th.resize((pw, ph))
    lx = int(lerp(30, 290, u)); rx = int(lerp(550, 290, u)); yy = 760
    img.paste(a, (lx, yy))
    if u < 1:
        b2 = b.copy(); b2.putalpha(int(255 * lerp(1, 0.55, u)))
        img.alpha_composite(b2, (rx, yy))
    else:
        b2 = b.copy(); b2.putalpha(140); img.alpha_composite(b2, (rx, yy))
    ss = SS(W, H, s=2)
    ss.rrect(lx, yy, lx + pw, yy + ph, 20, ink=(255, 255, 255), w=6)
    ss.rrect(rx, yy, rx + pw, yy + ph, 20, ink=iron(0.85), w=6)
    if u < 0.5:
        ss.text((lx + pw / 2, yy - 50), "olhos", 56, "mont-Black", fill=(255, 255, 255), stroke=5)
        ss.text((rx + pw / 2, yy - 50), "fossetas", 56, "mont-Black", fill=iron(0.85), stroke=5)
    # cérebro estilizado no topo
    bx, by = 540, 470
    ss.poly(A.ell_pts(bx, by, 190, 120, 0), fill=(230, 160, 180), ink=INK, w=5)
    for k in range(4):
        ss.line([(bx - 140 + k * 90, by - 80), (bx - 110 + k * 90, by), (bx - 150 + k * 90, by + 70)], (180, 100, 130), 6)
    if u > 0:
        ss.circle(bx, by, 220 + 30 * math.sin(lt * 8), ink=(*ELEC, int(200 * u)), w=8)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * u)


# ======================================================================= cena 9: olhos tapados, bote → loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.58) / (ctx.dur * 0.37)))
    base = hook_frame(tr)
    if k < 1:
        ta = ctx.wt("alvo")
        st = ease(clamp01((lt - ta + 0.2) / 0.35))
        bg = thermal_bg()
        A.paste_c(bg, A.glow(170, iron(0.9), 200), 860, 760)
        ss = SS(W, H, s=2)
        ss.circle(860, 760, 90, fill=iron(0.85), ink=(255, 255, 255), w=6)
        ss.circle(860, 760, 50, fill=iron(1.0))
        hx = lerp(330, 640, st); hy = lerp(1200, 860, st)
        snake_body(ss, [(-80, 1750), (200, 1700), (300, 1500), (lerp(160, 420, st), lerp(1330, 1020, st)), (hx - 200, hy + 60)], 110,
                   col=A.mixc(SN, iron(0.4), 0.5), dark=A.mixc(SN_D, iron(0.3), 0.5))
        snake_head(ss, hx, hy, 340, t=lt, ang=lerp(-15, -30, st), blind=True, tongue=1 - st, col=A.mixc(SN, iron(0.4), 0.5),
                   dark=A.mixc(SN_D, iron(0.3), 0.5))
        if st > 0.6:
            for j in range(8):
                a = j * math.pi / 4
                ss.line([(860 + 120 * math.cos(a), 760 + 120 * math.sin(a)), (860 + 180 * math.cos(a), 760 + 180 * math.sin(a))],
                        (255, 255, 255), 8)
        bg.alpha_composite(ss.get())
        img = Image.blend(bg, base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.02, 1.05 + 0.02 * math.sin(tr * 0.8), k), dx=8 * math.sin(tr * 0.9) * k,
                 rot=0.4 * math.sin(tr * 0.7) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = floor_bg()
    th = thermal_bg(); hot_rat(th, 840, 1500, 230, 0.3, flip=-1)
    img = Image.blend(img, th, 0.55)
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.5
    ss = SS(int(s * 3.3), int(s * 2.3), s=2)
    hx, hy, ang = s * 1.75, s * 0.75, -14
    bx, by = A.xf([(-0.35, 0.02)], hx, hy, s, ang, 1)[0]
    snake_body(ss, [(s * 0.2, s * 2.0), (s * 0.75, s * 2.1), (s * 1.35, s * 1.95), (s * 1.5, s * 1.6),
                    (s * 1.05, s * 1.45), (s * 0.7, s * 1.25), (bx - s * 0.5, by + s * 0.2), (bx, by)], s * 0.42)
    snake_head(ss, hx, hy, s, t=0.15, ang=ang, tongue=1.0, pit_glow=1.0, neck=False)
    return ss.get()
