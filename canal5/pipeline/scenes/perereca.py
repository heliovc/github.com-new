"""Dia 26A — "E se você fosse uma perereca no vaso sanitário?" (formato CURTO; paleta: banheiro à noite, azulejo
azul-cobalto com rejunte gelo, louça branca-pérola, água água-marinha, perereca verde-lima com barriga creme, discos
dos dedos laranja e olho dourado; raio-X azul-marinho com água em verde e ar em branco-menta; Visão do Bicho em cinza
com o que se mexe aceso em rosa-choque; telhado terracota sob céu ameixa).

Cenas: hook (de dentro da bacia: a perereca agarrada na louça, a água ondulando embaixo), situ (embaixo da borda,
língua pegando o mosquito), flush (a descarga escorrendo em cortinas e girando), siphon (raio-X: a água enche o cano
curvo e o sifão puxa tudo), air (bolhas de ar quebram o sifão: glu-glu), vision (Visão do Bicho: o parado some, o
mosquito que se mexe acende), vent (corte da parede: água descendo puxa ar; sem respiro, os ralos perdem a água),
roof (telhado à noite: o cano de respiro saindo, ar entrando), loop (a perereca entra no respiro → volta ao início).
Fatos: bacias de ~6 L com ação sifônica (NBR 15097/16727); ventilação do esgoto para não sifonar os fechos hídricos
(NBR 8160); sapos e pererecas chegam pelo tubo de ventilação sem tela (encanador, Olhar Digital); olho da rã responde
ao que se mexe (Lettvin et al. 1959).
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageOps
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

TILE = (38, 70, 150); TILE_D = (26, 48, 108); GROUT = (196, 214, 236)
PORC = (246, 244, 238); PORC_S = (204, 210, 222); PORC_D = (160, 170, 190)
WATER = (90, 206, 200); WATER_D = (34, 128, 140)
FROG = (126, 204, 64); FROG_D = (70, 140, 40); BELLY = (246, 238, 196); TOE = (255, 150, 60)
EYE = (250, 196, 40)
XR0 = (10, 18, 46); XR1 = (24, 40, 88); ICE = (196, 232, 255)
GREEN = (70, 230, 140); MINT = (210, 255, 236)
PINK = (255, 70, 170); RED = (236, 64, 56); GOLD = (255, 210, 50)
SKY0 = (58, 26, 70); SKY1 = (130, 60, 110); ROOF = (178, 84, 50); ROOF_D = (120, 50, 34)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= perereca (de frente, agarrada)
def frog(ss, x, y, s, t=0.0, rot=0.0, blink=0.0, throat=0.0, look=(0.0, 0.0), tongue=None, grip=1.0):
    """origem = centro do corpo; s ~ meia largura do corpo; agarrada numa parede, vista de frente"""
    def P(pts): return A.xf(pts, x, y, s, rot)
    iw = max(2, s * 0.035)
    # patas de trás (dobradas para os lados, embaixo)
    for sx in (-1, 1):
        leg = [(sx * 0.55, 0.55), (sx * 1.25, 0.75), (sx * 1.05, 1.25), (sx * 0.65, 1.3)]
        ss.line(P(leg), FROG_D, max(3, s * 0.3))
        ss.line(P(leg), FROG, max(2, s * 0.2))
        for k in range(4):
            a = math.radians(90 + sx * (10 + 25 * k))
            fx, fy = 0.65 + 0.0 * k, 1.3
            tip = (sx * fx + 0.38 * math.cos(a) * sx, fy + 0.3 * math.sin(a))
            ss.line(P([(sx * fx, fy), tip]), FROG_D, max(2, s * 0.06))
            ex, ey = P([tip])[0]
            ss.circle(ex, ey, s * 0.075 * grip, fill=TOE, ink=INK, w=iw * 0.6)
    # corpo
    ss.poly(P(A.ell_pts(0, 0.35, 0.78, 0.85, 0)), fill=FROG, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0, 0.55, 0.45, 0.55, 0)), fill=BELLY)
    # papo pulsando
    if throat > 0:
        ss.poly(P(A.ell_pts(0, -0.02, 0.34 * (0.6 + 0.5 * throat), 0.22 * (0.6 + 0.6 * throat), 0)), fill=(255, 246, 210), ink=(200, 180, 120), w=iw * 0.5)
    # braços com discos nos dedos
    for sx in (-1, 1):
        arm = [(sx * 0.5, 0.1), (sx * 1.0, 0.0), (sx * 1.15, -0.45)]
        ss.line(P(arm), FROG_D, max(3, s * 0.22))
        ss.line(P(arm), FROG, max(2, s * 0.14))
        for k in range(4):
            a = math.radians(-90 + sx * (-35 + 25 * k))
            tip = (sx * 1.15 + 0.3 * math.cos(a), -0.45 + 0.3 * math.sin(a))
            ss.line(P([(sx * 1.15, -0.45), tip]), FROG_D, max(2, s * 0.06))
            ex, ey = P([tip])[0]
            ss.circle(ex, ey, s * 0.08 * grip, fill=TOE, ink=INK, w=iw * 0.6)
    # cabeça
    ss.poly(P(A.ell_pts(0, -0.4, 0.82, 0.5, 0)), fill=FROG, ink=INK, w=iw)
    ss.line(P([(-0.5, -0.25), (-0.2, -0.17), (0.2, -0.17), (0.5, -0.25)]), INK, max(2, s * 0.03))
    ss.circle(*P([(-0.12, -0.55)])[0], s * 0.025, fill=INK)
    ss.circle(*P([(0.12, -0.55)])[0], s * 0.025, fill=INK)
    # olhos grandes
    for sx in (-1, 1):
        ex, ey = P([(sx * 0.5, -0.72)])[0]
        r = s * 0.3
        ss.circle(ex, ey, r * 1.12, fill=FROG, ink=INK, w=iw)
        ss.circle(ex, ey, r, fill=EYE, ink=INK, w=iw * 0.8)
        px, py = ex + look[0] * r * 0.25, ey + look[1] * r * 0.2
        ss.oval(px, py, r * 0.62, r * 0.34, rot, fill=(16, 12, 14))
        ss.circle(px - r * 0.3, py - r * 0.3, r * 0.17, fill=(255, 255, 255))
        if blink > 0:
            ss.poly(A.ell_pts(ex, ey - r * (1 - blink), r * 1.05, r * blink * 1.05, 0), fill=FROG_D, ink=INK, w=iw * 0.6)
    if tongue is not None:
        tx, ty, u = tongue
        mx, my = P([(0, -0.2)])[0]
        ex, ey = lerp(mx, tx, u), lerp(my, ty, u)
        ss.line([(mx, my), (ex, ey)], (240, 110, 130), max(4, s * 0.12))
        ss.circle(ex, ey, s * 0.11, fill=(250, 130, 150), ink=INK, w=iw * 0.5)


def mosquito(ss, x, y, s, t, col=(40, 36, 44), glow=None):
    if glow: ss.circle(x, y, s * 2.2, fill=glow)
    fl = math.sin(t * 2 * math.pi * 12)
    for sx in (-1, 1):
        ss.poly(A.ell_pts(x + sx * s * 0.5, y - s * 0.5 - fl * s * 0.2, s * 0.6, s * 0.25, sx * (30 + 20 * fl)), fill=(220, 236, 255, 150))
    ss.oval(x, y, s * 0.7, s * 0.22, 15, fill=col)
    ss.circle(x + s * 0.6, y - s * 0.1, s * 0.2, fill=col)
    for k in range(3):
        ss.line([(x - s * 0.2 + k * s * 0.3, y + s * 0.1), (x - s * 0.5 + k * s * 0.4, y + s * 0.8)], col, max(1, s * 0.06))
    ss.line([(x + s * 0.75, y), (x + s * 1.2, y + s * 0.25)], col, max(1, s * 0.06))


# ======================================================================= fundos
def tiles(key="tiles", dark=0.0, size=150):
    def mk():
        im = Image.new("RGBA", (W, H), TILE)
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(3)
        for j in range(H // size + 2):
            for i in range(W // size + 2):
                c = A.mixc(TILE, TILE_D, rng.uniform(0, 0.4))
                ss.rect(i * size + 4, j * size + 4, (i + 1) * size - 4, (j + 1) * size - 4, fill=c)
                ss.rect(i * size + 14, j * size + 12, i * size + 60, j * size + 22, fill=(120, 150, 220))
        for j in range(H // size + 2): ss.rect(0, j * size - 4, W, j * size + 4, fill=GROUT)
        for i in range(W // size + 2): ss.rect(i * size - 4, 0, i * size + 4, H, fill=GROUT)
        im.alpha_composite(ss.get())
        im = im.filter(ImageFilter.GaussianBlur(3))
        if dark > 0: im = Image.blend(im, Image.new("RGBA", (W, H), (6, 10, 30, 255)), dark)
        return im
    return cached(key, mk).copy()


def bowl_view(t, key="bowl"):
    """de dentro da bacia: louça branca em curva, borda em cima, azulejo além, água embaixo"""
    def mk():
        im = tiles("tiles_bowl", dark=0.25)
        ss = SS(W, H, s=1)
        # parede interna da bacia: grande forma clara com sombreado
        pts = [(-60, 420)] + [(x, 420 + 50 * math.sin(x / W * math.pi)) for x in range(0, W + 1, 60)] + [(W + 60, 420), (W + 60, H + 60), (-60, H + 60)]
        ss.poly(pts, fill=PORC)
        im.alpha_composite(ss.get())
        g = A.vgrad(W, H, [(0, (*PORC, 0)), (0.3, (*PORC, 0)), (0.6, (*PORC_S, 180)), (1, (*PORC_D, 255))])
        im.alpha_composite(g)
        ss = SS(W, H, s=1)
        ss.rect(-10, 380, W + 10, 470, fill=PORC_S)  # borda (aba) vista de dentro
        ss.rect(-10, 455, W + 10, 480, fill=(120, 130, 150))
        im.alpha_composite(ss.get())
        return im
    img = cached(key, mk).copy()
    ss = SS(W, H, s=2)
    # água ao fundo, com ondinhas
    top = 1560
    ss.poly([(-20, top)] + [(x, top + 10 * math.sin(x / 90 + t * 3)) for x in range(0, W + 41, 40)] + [(W + 20, H + 20), (-20, H + 20)], fill=(*WATER, 230))
    for k in range(4):
        r = ((t * 120 + k * 110) % 440)
        ss.oval(540, 1720, r * 1.3, r * 0.3, 0, ink=(255, 255, 255, int(160 * (1 - r / 440))), w=5)
    # reflexo de luz na louça
    ss.oval(820, 800, 60, 220, -12, fill=(255, 255, 255, 120))
    img.alpha_composite(ss.get())
    return img


# ======================================================================= cena 1: gancho
def hook_frame(t):
    img = bowl_view(t)
    ss = SS(W, H, s=2)
    # gota caindo da borda
    ph = (t * 0.8) % 1
    ss.oval(300, lerp(480, 1560, ph ** 2), 14, 22, 0, fill=(*WATER, 220))
    bl = clamp01(1 - abs(((t + 0.6) % 3.2) - 0.12) / 0.12)
    frog(ss, 540 + 8 * math.sin(t * 0.9), 1080 + 6 * math.sin(t * 1.3), 300, t=t, rot=math.radians(2 * math.sin(t * 0.7)),
         blink=bl, throat=0.5 + 0.5 * math.sin(t * 5), look=(0.3 * math.sin(t * 0.8), 0.3))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.4), rot=0.4 * math.sin(lt * 0.6))


# ======================================================================= cena 2: embaixo da borda, mosquito
def situ(ctx, lt):
    img = tiles("tiles_lit", dark=0.05, size=180)
    ss = SS(W, H, s=2)
    # luz quente da lâmpada
    ss.circle(860, 220, 260, fill=(255, 220, 150, 60))
    ss.circle(860, 220, 70, fill=(255, 240, 200))
    # vaso em corte de lado (grande, embaixo)
    ss.poly([(-40, 1180), (900, 1180), (900, 1260), (780, 1300), (700, 1700), (520, 1960), (-40, 1960)], fill=PORC, ink=PORC_D, w=6)
    ss.rect(-40, 1150, 940, 1190, fill=PORC_S)  # assento/aba
    # perereca de cabeça para baixo agarrada embaixo da aba, mais ou menos
    tm = ctx.wt("mosquito")
    u = clamp01((lt - tm + 0.1) / 0.25); back_ = clamp01((lt - tm - 0.25) / 0.25)
    mx = 760 + 160 * math.sin(lt * 1.7); my = 760 + 120 * math.sin(lt * 2.3)
    caught = lt > tm + 0.2
    tongue = (mx, my, u * (1 - back_)) if u > 0 and back_ < 1 else None
    if not caught or back_ < 0.5:
        mosquito(ss, mx if not caught else lerp(mx, 470, back_), my if not caught else lerp(my, 1080, back_), 55, lt)
    frog(ss, 440, 1000, 170, t=lt, rot=math.radians(-12), look=(0.8, -0.4), throat=0.4 + 0.4 * math.sin(lt * 5), tongue=tongue)
    # gotículas de umidade
    for k in range(10):
        ss.circle(80 + k * 100, 300 + (k * 137) % 600, 6 + k % 3 * 3, fill=(220, 240, 255, 140))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.03 + 0.04 * lt / max(1, ctx.dur), dx=-20 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: a descarga
def flush(ctx, lt):
    img = bowl_view(lt * 3, key="bowl")
    ss = SS(W, H, s=2)
    td = ctx.wt("descarga")
    u = ease(clamp01((lt - td + 0.2) / 0.6))
    # cortinas de água saindo da borda
    for k in range(14):
        x = 40 + k * 76
        L = (300 + 900 * u) * (0.8 + 0.2 * math.sin(k * 1.7))
        for j in range(3):
            off = ((lt * 900 + k * 70 + j * 240) % 600)
            y0 = 470 + off * u
            ss.line([(x + 6 * math.sin(k + j), y0), (x + 20 * math.sin(k * 0.7), min(470 + L, y0 + 160))], (*WATER, int(200 * u)), 12)
    # redemoinho na água
    for k in range(6):
        a0 = lt * 6 + k * 1.05
        pts = [(540 + (60 + 70 * q) * math.cos(a0 + q * 0.9) * 2.4, 1700 + (60 + 70 * q) * math.sin(a0 + q * 0.9) * 0.4) for q in np.linspace(0, 4, 20)]
        ss.line(pts, (255, 255, 255, int(170 * u)), 8)
    # perereca segurando firme (treme)
    sh = 10 * u * math.sin(lt * 40)
    frog(ss, 540 + sh, 1060, 260, t=lt, rot=math.radians(sh * 0.4), blink=0.55 * u, look=(0, -0.6), grip=1 + 0.35 * u)
    # contador de litros
    tl = ctx.wt("litros")
    lit = 6 * ease(clamp01((lt - td) / max(0.5, tl - td + 0.2)))
    if lt > td:
        ss.rrect(330, 1290, 750, 1450, 36, fill=(10, 30, 60, 220), ink=WATER, w=6)
        ss.text((540, 1370), "%d L" % round(lit), 110, "anton", fill=WATER)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.04 + 0.02 * math.sin(lt * 9) * u)


# ======================================================================= raio-X do vaso (lado)
def toilet_xray(ss, fill_u=0.0, pull=0.0, t=0.0, bubbles=0.0, ox=0, oy=0, sc=1.0):
    def p(x, y): return (ox + x * sc, oy + y * sc)
    # contorno da bacia
    bowl = [p(160, 760), p(840, 760), p(800, 900), p(690, 1100), p(560, 1180), p(450, 1180), p(330, 1020), p(220, 880)]
    ss.poly(bowl, fill=(60, 100, 180, 70), ink=ICE, w=8)
    ss.rrect(*p(700, 380), *p(960, 760), 20 * sc, fill=(60, 100, 180, 50), ink=ICE, w=6)  # caixa
    ss.poly([p(250, 1180), p(820, 1180), p(860, 1560), p(210, 1560)], ink=(*ICE, 120), w=5)  # pé
    # cano curvo (trapway): sobe atrás e desce para o esgoto
    path = [p(520, 1180), p(560, 1260), p(660, 1290), p(740, 1230), p(760, 1160), p(820, 1150), p(870, 1250), p(880, 1600), p(880, 1900)]
    ss.line(path, (*ICE, 255), 82 * sc)
    ss.line(path, XR0, 60 * sc)
    # água: preenche ao longo do caminho
    n = len(path) - 1
    seg = []
    for i in range(n):
        seg.append(math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]))
    total = sum(seg)
    base = 0.33  # sempre tem água até o "joelho" (fecho hídrico)
    upto = (base + (1 - base) * fill_u) * total
    acc = 0; pts = [path[0]]
    for i in range(n):
        if acc + seg[i] <= upto:
            pts.append(path[i + 1]); acc += seg[i]
        else:
            r = (upto - acc) / seg[i]
            pts.append((lerp(path[i][0], path[i + 1][0], r), lerp(path[i][1], path[i + 1][1], r))); break
    ss.line(pts, (*GREEN, 230), 54 * sc)
    # água da bacia
    lvl = lerp(980, 1150, pull)
    wpts = [q for q in bowl if q[1] >= oy + lvl * sc]
    xl = lerp(268, 470, pull); xr = lerp(740, 560, pull)
    ss.poly([p(xl, lvl), p(xr, lvl)] + [q for q in [p(690, 1100), p(560, 1180), p(450, 1180), p(330, 1020)] if q[1] > oy + lvl * sc][::1], fill=(*GREEN, 170))
    # setas de puxar
    if pull > 0:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            x, y = path[2 + k]
            A.arrow(ss, x - 60 * sc, y - 110 * sc + 60 * ph, x - 10 * sc, y - 20 * sc + 60 * ph, (*GREEN, int(255 * pull)), w=22 * sc)
    for k in range(int(bubbles * 9)):
        ph = (t * 1.2 + k * 0.13) % 1
        bx, by = lerp(path[1][0], path[5][0], (k / 9 + ph * 0.3) % 1), lerp(1260, 1180, ph) * sc + oy - 0 * sc
        ss.circle(bx, by + 30 * math.sin(k), (14 + 10 * (k % 3)) * sc, fill=(*MINT, 220), ink=(255, 255, 255), w=3)


def xr_bg(key="xr"):
    def mk():
        im = A.vgrad(W, H, [(0, XR1), (1, XR0)])
        ss = SS(W, H, s=1)
        for k in range(14):
            ss.line([(0, k * 150), (W, k * 150)], (60, 90, 160, 60), 2)
            ss.line([(k * 90, 0), (k * 90, H)], (60, 90, 160, 40), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def siphon(ctx, lt):
    img = xr_bg()
    ss = SS(W, H, s=2)
    te = ctx.wt("enche"); tp = ctx.wt("puxa")
    fu = ease(clamp01((lt - te + 0.1) / max(0.6, tp - te)))
    pu = ease(clamp01((lt - tp + 0.1) / 0.6))
    toilet_xray(ss, fill_u=fu, pull=pu, t=lt, ox=-40, oy=-230)
    # perereca pequenininha na borda, olhando
    frog(ss, 600, 490, 48, t=lt, look=(0.8, 0.6))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.08 * ease(clamp01(lt / max(1, ctx.dur))), dx=-30 * fu, dy=-60 * fu)


def air(ctx, lt):
    img = xr_bg()
    ss = SS(W, H, s=2)
    tg = ctx.wt("glu")
    b = ease(clamp01((lt - 0.1) / 0.4))
    toilet_xray(ss, fill_u=1.0 - 0.6 * clamp01((lt - tg) / 0.6), pull=1.0, t=lt, bubbles=b, ox=-500, oy=-1000, sc=1.9)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * math.sin(lt * 14) * clamp01((lt - tg + 0.2) / 0.3))


# ======================================================================= cena 6: Visão do Bicho (só o que se mexe)
def vision(ctx, lt):
    base = tiles("tiles_lit", dark=0.05, size=180)
    ss0 = SS(W, H, s=1)
    ss0.poly([(-40, 1180), (900, 1180), (900, 1260), (780, 1300), (700, 1700), (520, 1960), (-40, 1960)], fill=PORC)
    ss0.circle(860, 220, 70, fill=(255, 240, 200))
    base.alpha_composite(ss0.get())
    tm = ctx.wt("mexe")
    on = ease(clamp01((lt - tm + 0.5) / 0.5))
    gray = ImageOps.grayscale(base.convert("RGB")).convert("RGBA")
    gray = gray.filter(ImageFilter.GaussianBlur(2 + 10 * on))
    img = Image.blend(gray, Image.new("RGBA", (W, H), (20, 20, 26, 255)), 0.35 + 0.35 * on)
    ss = SS(W, H, s=2)
    # mosquito se mexendo: acende em rosa com rastro
    for k in range(8, -1, -1):
        tt = lt - k * 0.05
        mx = 540 + 300 * math.sin(tt * 1.6); my = 720 + 220 * math.sin(tt * 2.4 + 0.5)
        if k:
            ss.circle(mx, my, 34 - k * 2, fill=(*PINK, int(110 * on * (1 - k / 9))))
        else:
            mosquito(ss, mx, my, 64, lt, col=A.mixc((60, 60, 66), (255, 220, 240), on), glow=(*PINK, int(120 * on)))
            ss.circle(mx, my, 120, ink=(*PINK, int(220 * on)), w=6)
    # mira travando
    # olhos da perereca na borda (POV)
    for sx in (-1, 1):
        ss.circle(540 + sx * 420, H + 40, 230, fill=FROG, ink=INK, w=8)
        ss.circle(540 + sx * 420, H + 40, 180, fill=EYE, ink=INK, w=6)
        ss.oval(540 + sx * 420, H + 10, 120, 60, 0, fill=(16, 12, 14))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.03 + 0.01 * math.sin(lt * 2))


# ======================================================================= cena 7: corte da parede (água puxa ar)
def vent(ctx, lt):
    img = xr_bg("xr2")
    ss = SS(W, H, s=2)
    td = ctx.wt("descendo"); ts = ctx.wt("sugaria")
    # coluna de esgoto vertical
    X = 620
    ss.rect(X - 70, 0, X + 70, H, fill=(40, 60, 120, 120))
    ss.line([(X - 70, 0), (X - 70, H)], ICE, 6); ss.line([(X + 70, 0), (X + 70, H)], ICE, 6)
    # ramal do ralo com sifão (à esquerda)
    rx, ry = 200, 760
    ss.poly([(rx - 90, ry - 40), (rx + 90, ry - 40), (rx + 60, ry), (rx - 60, ry)], fill=(70, 90, 140), ink=ICE, w=5)  # grelha
    trap = [(rx, ry), (rx, ry + 170), (rx + 120, ry + 210), (rx + 200, ry + 150), (X - 70, ry + 160)]
    ss.line(trap, ICE, 66); ss.line(trap, XR0, 46)
    su = ease(clamp01((lt - ts + 0.1) / 0.7))
    lvl = lerp(0.0, 1.0, su)
    seal = [(rx, ry + 90 + 90 * lvl), (rx, ry + 170), (rx + 120, ry + 210), (rx + 200, ry + 150 + 40 * lvl)]
    if lvl < 0.95:
        ss.line(seal, (*GREEN, 230), 40)
    if su > 0:
        A.arrow(ss, rx + 220, ry + 160, X - 90, ry + 160, (*RED, int(255 * su)), w=24)
        ss.text((rx + 10, ry - 120), "sem água", 54, "mont-Black", fill=(*RED, int(255 * su)), stroke=6)
    # bolão de água descendo (verde) puxando ar (menta) atrás
    u = ease(clamp01((lt - td + 0.2) / 1.4))
    wy = lerp(-150, 1700, u)
    ss.rrect(X - 62, wy - 110, X + 62, wy + 110, 50, fill=(*GREEN, 230))
    for k in range(6):
        y = wy - 180 - k * 120
        if y < -60: break
        A.arrow(ss, X, y - 70, X, y, (*MINT, 200), w=18)
    # ar sendo puxado do ralo
    for k in range(3):
        ph = (lt * 1.2 + k / 3) % 1
        x = lerp(rx + 40, X - 80, ph); y = ry + 160 - 40 * math.sin(ph * math.pi)
        ss.circle(x, y, 12, fill=(*MINT, int(220 * su)))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.05 * lt / max(1, ctx.dur), dy=-40 * su)


# ======================================================================= cena 8: telhado e o respiro
def roof_bg(key="roof"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.55, SKY1), (1, (220, 120, 120))])
        ss = SS(W, H, s=1)
        ss.circle(820, 330, 90, fill=(255, 240, 210))
        ss.circle(820, 330, 160, fill=(255, 240, 210, 40))
        rng = np.random.default_rng(7)
        for k in range(40):
            ss.circle(rng.uniform(0, W), rng.uniform(0, 700), rng.uniform(1.5, 3.5), fill=(255, 240, 230, 200))
        # telhado inclinado
        ss.poly([(-40, 1100), (W + 40, 900), (W + 40, H + 40), (-40, H + 40)], fill=ROOF)
        for j in range(12):
            y0 = 1100 + j * 90
            ss.line([(-40, y0), (W + 40, y0 - 200)], ROOF_D, 8)
            for i in range(10):
                x = i * 120 + (60 if j % 2 else 0)
                yy = y0 - 200 * (x + 40) / (W + 80)
                ss.line([(x, yy), (x, yy + 86)], ROOF_D, 5)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def vent_pipe(ss, x, y, s=1.0):
    ss.rect(x - 70 * s, y, x + 70 * s, y + 420 * s, fill=(200, 200, 196))
    ss.rect(x - 70 * s, y, x - 40 * s, y + 420 * s, fill=(232, 232, 228))
    ss.rrect(x - 84 * s, y - 20 * s, x + 84 * s, y + 24 * s, 10 * s, fill=(176, 176, 172), ink=INK, w=5)
    ss.oval(x, y - 6 * s, 64 * s, 16 * s, 0, fill=(20, 14, 22))
    ss.line([(x - 70 * s, y + 24 * s), (x - 70 * s, y + 420 * s)], INK, 5)
    ss.line([(x + 70 * s, y + 24 * s), (x + 70 * s, y + 420 * s)], INK, 5)


def roof(ctx, lt):
    img = roof_bg()
    ss = SS(W, H, s=2)
    tr = ctx.wt("respiro")
    vent_pipe(ss, 540, 760)
    on = ease(clamp01((lt - tr + 0.2) / 0.4))
    for k in range(3):
        ph = (lt * 0.9 + k / 3) % 1
        A.arrow(ss, 540 + 140 - 40 * ph, 420 + 280 * ph, 540 + 40 - 30 * ph, 500 + 280 * ph, (*MINT, int(230 * (0.3 + 0.7 * on))), w=24)
    if on > 0:
        ss.circle(540, 760, 180 * on, ink=(*GOLD, int(230 * on)), w=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.02 + 0.06 * lt / max(1, ctx.dur), dy=30 * lt / max(1, ctx.dur))


# ======================================================================= cena 9: desci por aqui → loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.55) / (ctx.dur * 0.4)))
    base = hook_frame(tr)
    if k < 1:
        bg = roof_bg()
        ss = SS(W, H, s=2)
        vent_pipe(ss, 540, 900, 1.6)
        td = ctx.wt("desci")
        d = ease(clamp01((lt - td + 0.3) / 1.0))
        # perereca descendo de cabeça pela boca do cano
        frog(ss, 540, lerp(700, 980, d), 150, t=lt, rot=math.radians(180 * d), look=(0, 0.6), throat=0.5)
        ss2 = SS(W, H, s=2)  # aba do cano por cima dela quando entra
        if d > 0.6:
            ss2.rrect(540 - 135, 870, 540 + 135, 940, 16, fill=(176, 176, 172), ink=INK, w=5)
        ss.im.alpha_composite(ss2.im)
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.35), base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.03, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.4) * k,
                 rot=0.4 * math.sin(tr * 0.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    return bowl_view(0.3)


def cover_sprite(cv):
    s = cv.get("sprite_s", 720) * 0.3
    ss = SS(int(s * 3.2), int(s * 3.4), s=2)
    frog(ss, s * 1.6, s * 1.75, s, t=0.0, throat=0.6, look=(0.1, 0.3))
    return ss.get()
