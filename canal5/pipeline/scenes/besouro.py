"""Dia 30A — "E se você fosse um besouro-bombardeiro?" (formato CURTO; paleta: beira de lagoa ao entardecer, céu
tangerina → rosa-framboesa, água azul-petróleo, lama chocolate com musgo verde-garrafa; besouro com cabeça e
pescoço laranja-ferrugem e élitros preto-azulados com 4 manchas amarelo-ouro; sapo oliva-mostarda com verrugas e olho
dourado; raio-X azul-noite com líquido azul (frio), enzimas verde-menta e explosão em vermelho/amarelo; Visão do Bicho
em grafite com toque magenta; estômago do sapo vinho-rosado).

Cenas: hook (rente à lama: o sapo gigante em cima, o besouro embaixo dispara jatos pulsados na cara dele), swallow
(a língua pega o besouro, a boca fecha, o besouro aparece no raio-X da barriga do sapo), vision (Visão do Bicho: o
besouro visto de cima em grafite; a pata mordida acende em magenta e a ponta da barriga gira e mira nela), tanks
(raio-X: tanque de líquido azul + glândula de enzimas), valve (a válvula abre e o líquido entra na câmara de parede
grossa), boom (a câmara explode em vermelho, termômetro até 100 °C), pulses (dentro do estômago do sapo: jatinhos e
contador), vomit (o sapo abre a boca e o besouro sai voando e anda embora), loop (relógio até ~2 horas → volta ao
início).
Fatos: Arndt et al. 2015 (câmara, pulsos, ~100 °C); Eisner & Aneshansley 1999 (mira pelo toque); Sugiura & Sato 2018
(sapos vomitam o besouro de 12 a 107 min depois).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (255, 158, 84); SKY1 = (226, 84, 128); SKY2 = (120, 50, 110)
WATER = (24, 92, 104); WATER_L = (60, 150, 160)
MUD = (86, 56, 40); MUD_D = (54, 34, 26); MOSS = (36, 96, 58); MOSS_L = (70, 140, 80)
B_HEAD = (214, 96, 36); B_HEAD_D = (150, 60, 20); EL = (28, 34, 56); EL_L = (70, 84, 120); SPOT = (250, 200, 50)
TOAD = (150, 140, 60); TOAD_D = (98, 90, 38); TOAD_L = (196, 186, 100); TEYE = (230, 180, 50)
NAVY = (12, 20, 50); NAVY_L = (40, 60, 110); LIQ = (70, 150, 255); ENZ = (110, 240, 180)
HOT = (240, 70, 50); GOLD = (255, 210, 50); STEAM = (255, 246, 220)
GRAPH = (36, 36, 42); MAG = (255, 60, 170)
STOM0 = (120, 30, 56); STOM1 = (60, 12, 30); STOM_L = (190, 80, 110)
RED = (225, 45, 55)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= besouro (de lado, cabeça para +x)
def beetle(ss, x, y, s, t=0.0, rot=0.0, flip=1, aim=0.0, walk=0.0, eye=1.0, xray=0.0, legs=True):
    """origem = meio do corpo; comprimento ~3,4 s. aim = ângulo (graus) que a ponta da barriga levanta."""
    def P(pts): return A.xf(pts, x, y, s, rot, flip)
    el, ell, hd, hdd = EL, EL_L, B_HEAD, B_HEAD_D
    if xray > 0:
        el = A.mixc(el, NAVY_L, xray); ell = A.mixc(ell, (90, 120, 190), xray)
        hd = A.mixc(hd, (80, 110, 180), xray); hdd = A.mixc(hdd, NAVY_L, xray)
    ink = A.mixc(INK, (150, 200, 255), xray)
    iw = max(2, s * 0.05)
    if legs:
        for k, bx in enumerate((0.55, 0.05, -0.45)):
            ph = walk * 2 * math.pi + k * 2.1
            fx = bx + 0.35 + 0.18 * math.sin(ph)
            ly = 0.95 - 0.08 * max(0, math.cos(ph))
            pts = [(bx, 0.3), (bx + 0.2, 0.62), (fx, ly)]
            ss.line(P(pts), ink, max(3, s * 0.12))
            ss.line(P(pts), hdd, max(2, s * 0.07))
    # ponta da barriga (pode levantar = mira)
    a = math.radians(aim)
    tipx, tipy = -1.55, 0.18
    tx2 = tipx - 0.45 * math.cos(a); ty2 = tipy - 0.45 * math.sin(a)
    ss.line(P([(tipx + 0.2, tipy), (tipx, tipy), (tx2, ty2)]), ink, max(5, s * 0.3))
    ss.line(P([(tipx + 0.2, tipy), (tipx, tipy), (tx2, ty2)]), hdd, max(3, s * 0.2))
    # élitros (casco)
    elp = [(0.35, -0.5), (-0.6, -0.62), (-1.45, -0.42), (-1.75, 0.02), (-1.5, 0.32), (-0.5, 0.42), (0.35, 0.36)]
    ss.poly(P(A.spline(elp, n=6)), fill=el, ink=ink, w=iw)
    ss.poly(P(A.spline([(0.2, -0.42), (-0.6, -0.52), (-1.2, -0.38), (-0.5, -0.3)], n=5)), fill=ell)
    for (sx, sy, r) in ((-0.2, -0.12, 0.14), (-1.05, -0.1, 0.16)):
        ss.poly(P(A.ell_pts(sx, sy, r * 1.3, r, n=18)), fill=A.mixc(SPOT, (120, 160, 220), xray))
    # pescoço (pronoto) e cabeça
    pr = [(0.3, -0.38), (0.85, -0.42), (1.0, 0.0), (0.85, 0.3), (0.3, 0.32)]
    ss.poly(P(A.spline(pr, n=6)), fill=hd, ink=ink, w=iw)
    h = [(0.95, -0.3), (1.35, -0.28), (1.6, 0.0), (1.4, 0.26), (0.95, 0.24)]
    ss.poly(P(A.spline(h, n=6)), fill=hd, ink=ink, w=iw)
    # mandíbulas
    ss.line(P([(1.55, 0.05), (1.78, 0.12), (1.72, 0.22)]), ink, max(3, s * 0.07))
    # antenas
    for k, d in enumerate((-0.05, 0.08)):
        wob = 0.06 * math.sin(t * 6 + k)
        ss.line(P(A.spline([(1.45, -0.2), (1.85, -0.6 + d + wob), (2.3, -0.75 + d + wob)], n=6, closed=False)),
                ink, max(2, s * 0.045))
    # olho
    ex, ey = P([(1.28, -0.08)])[0]
    er = s * 0.16 * eye
    ss.circle(ex, ey, er, fill=(30, 20, 26), ink=ink, w=iw * 0.6)
    hx, hy = P([(1.33, -0.14)])[0]
    ss.circle(hx, hy, er * 0.4, fill=(255, 255, 255))
    return P([(tx2, ty2)])[0], math.degrees(math.atan2(-math.sin(a), -math.cos(a)))


def spray(ss, x0, y0, ang, t, n=7, L=520, r=46, a=235, hot=1.0, speed=3.0, seed=0):
    """jato pulsado: bolinhas de vapor saindo de (x0,y0) na direção ang (graus de tela)"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    rng = np.random.default_rng(seed)
    for k in range(n):
        ph = (t * speed + k / n) % 1
        d = L * ph
        jx = rng.uniform(-1, 1) * 30 * ph; jy = rng.uniform(-1, 1) * 30 * ph
        rr = r * (0.4 + 1.4 * ph)
        al = int(a * (1 - ph) ** 0.8)
        if al < 6: continue
        col = A.mixc(GOLD, STEAM, ph) if hot else STEAM
        cx, cy = x0 + ca * d + jx - sa * jy, y0 + sa * d + jy
        ss.circle(cx, cy, rr, fill=(*col, al))
        if ph < 0.35:
            ss.circle(cx, cy, rr * 0.5, fill=(*HOT, int(al * 0.8)))


# ======================================================================= sapo (de lado, cabeça para +x)
def toad(ss, x, y, s, t=0.0, flip=1, mouth=0.0, squint=0.0, xray=0.0, puff=0.0):
    def P(pts): return A.xf(pts, x, y, s, 0, flip)
    col = A.mixc(TOAD, (60, 70, 110), xray); dark = A.mixc(TOAD_D, NAVY, xray); light = A.mixc(TOAD_L, (110, 130, 190), xray)
    ink = A.mixc(INK, (150, 200, 255), xray)
    iw = max(3, s * 0.04)
    br = 1.0 + 0.03 * math.sin(t * 5) + 0.08 * puff
    # pata de trás
    ss.poly(P(A.spline([(-1.0, 0.2), (-1.5, 0.75), (-0.9, 1.0), (-0.2, 0.95), (-0.4, 0.5)], n=6)), fill=dark, ink=ink, w=iw)
    # corpo
    body = [(-1.4, 0.1), (-1.0, -0.62 * br), (0.0, -0.85 * br), (0.9, -0.7), (1.5, -0.3), (1.65, 0.1), (1.3, 0.55),
            (0.2, 0.85 * br), (-0.9, 0.7)]
    ss.poly(P(A.spline(body, n=7)), fill=col, ink=ink, w=iw)
    ss.poly(P(A.spline([(-0.6, 0.55), (0.6, 0.7), (1.3, 0.4), (0.6, 0.85), (-0.4, 0.78)], n=5)), fill=light)
    rng = np.random.default_rng(3)
    for k in range(16):
        wx, wy = rng.uniform(-1.1, 1.0), rng.uniform(-0.7, 0.2)
        ss.poly(P(A.ell_pts(wx, wy, 0.07, 0.05, n=10)), fill=dark)
    # boca (abre como uma fenda)
    mo = mouth
    if mo > 0.02:
        ss.poly(P([(1.62, 0.1), (0.75, 0.12 - 0.25 * mo), (0.75, 0.12 + 0.2 * mo)]), fill=(150, 40, 60), ink=ink, w=iw)
    else:
        ss.line(P([(1.62, 0.12), (1.1, 0.2), (0.7, 0.14)]), ink, iw * 1.2)
    # pata da frente
    ss.line(P([(0.9, 0.4), (1.1, 0.85), (1.35, 0.95)]), ink, max(5, s * 0.16))
    ss.line(P([(0.9, 0.4), (1.1, 0.85), (1.35, 0.95)]), col, max(3, s * 0.1))
    # glândula atrás do olho
    ss.poly(P(A.ell_pts(0.35, -0.6, 0.35, 0.13, n=20)), fill=dark, ink=ink, w=iw * 0.7)
    # olho saltado, pupila horizontal
    ex, ey = P([(1.0, -0.62)])[0]
    er = s * 0.22
    ss.circle(ex, ey, er, fill=A.mixc(TEYE, (120, 160, 230), xray), ink=ink, w=iw)
    ph = er * 0.35 * (1 - 0.8 * squint)
    ss.ellipse(ex + er * 0.1 * flip, ey, er * 0.7, max(2, ph), fill=(20, 14, 10))
    if squint > 0.3:
        ss.line([(ex - er, ey - er * 0.2), (ex + er, ey - er * 0.2)], ink, iw * 1.3)


# ======================================================================= fundos
def pond_bg(key="pond"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY2), (0.25, SKY1), (0.5, SKY0), (0.56, WATER_L), (0.66, WATER), (0.68, MUD), (1, MUD_D)])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(30)
        # sol baixo
        ss.circle(760, 1010, 120, fill=(255, 220, 150, 220))
        # juncos na outra margem
        for k in range(40):
            xx = rng.uniform(-20, W + 20); hh = rng.uniform(120, 300)
            ss.line([(xx, 1090), (xx + rng.uniform(-30, 30), 1090 - hh)], (70, 40, 70), rng.uniform(6, 12))
        for k in range(10):
            ss.line([(rng.uniform(0, W), 1130 + k * 14), (rng.uniform(0, W), 1130 + k * 14)], (*WATER_L, 120), 4)
        # lama e musgo
        for k in range(40):
            ss.circle(rng.uniform(0, W), rng.uniform(1330, H), rng.uniform(30, 90), fill=MOSS if k % 3 else MOSS_L)
        for k in range(90):
            ss.circle(rng.uniform(0, W), rng.uniform(1310, H), rng.uniform(4, 12), fill=(120, 84, 60))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def xray_bg(key="xray"):
    def mk():
        im = A.vgrad(W, H, [(0, NAVY), (1, (24, 36, 80))])
        ss = SS(W, H, s=1)
        for k in range(0, W, 90): ss.line([(k, 0), (k, H)], (40, 60, 120, 90), 2)
        for k in range(0, H, 90): ss.line([(0, k), (W, k)], (40, 60, 120, 90), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def stomach_bg(key="stom"):
    def mk():
        im = A.vgrad(W, H, [(0, STOM1), (0.5, STOM0), (1, STOM1)])
        ss = SS(W, H, s=1)
        for k in range(14):
            yy = 120 + k * 130
            ss.line(A.spline([(-20, yy), (300, yy + 40), (700, yy - 30), (W + 20, yy + 20)], n=8, closed=False),
                    (*STOM_L, 110), 22)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


# ======================================================================= cena 1: gancho
def hook_frame(t):
    img = pond_bg()
    ss = SS(W, H, s=2)
    toad(ss, 760, 980, 330, t=t, flip=-1, mouth=0.25, squint=0.5 + 0.3 * math.sin(t * 9))
    tip, ang = beetle(ss, 700, 1580, 150, t=t, flip=1, aim=55 + 4 * math.sin(t * 20), walk=0, eye=1.2)
    spray(ss, tip[0], tip[1], -112, t, n=8, L=640, r=52, speed=2.6)
    spray(ss, tip[0], tip[1], -118, t + 0.17, n=6, L=580, r=38, speed=2.6, seed=2)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.35)


def hook(ctx, lt):
    sh = 5 * math.sin(lt * 41)
    return A.cam(hook_frame(lt), zoom=1.06 + 0.02 * math.sin(lt * 0.9), dx=sh, dy=4 * math.sin(lt * 1.6))


# ======================================================================= cena 2: engolido
def swallow(ctx, lt):
    img = pond_bg().filter(ImageFilter.GaussianBlur(3))
    ss = SS(W, H, s=2)
    te = ctx.wt("engolir"); td = ctx.wt("dele")
    grab = ease(clamp01((lt - te + 0.6) / 0.5))
    shut = ease(clamp01((lt - te) / 0.3))
    xr = ease(clamp01((lt - td + 0.6) / 0.5))
    tx, ty, ts = 560, 820, 380
    toad(ss, tx, ty, ts, t=lt, flip=-1, mouth=max(0, 0.9 * (1 - shut) if lt < te + 0.3 else 0), xray=xr, puff=xr)
    mx, my = A.xf([(1.62, 0.1)], tx, ty, ts, 0, -1)[0]
    if shut < 1:
        bx = lerp(lerp(150, 120, grab * 0), mx, grab); by = lerp(1640, my, grab)
        if grab > 0.01:
            ss.line([(mx, my), (bx, by)], (230, 110, 140), 30)
        beetle(ss, bx, by, 70 * (1 - 0.4 * grab), t=lt, flip=-1, aim=40)
    if xr > 0:
        gx, gy = A.xf([(0.1, 0.15)], tx, ty, ts, 0, -1)[0]
        ss.circle(gx, gy, 140, fill=(*NAVY, int(150 * xr)))
        beetle(ss, gx, gy, 55, t=lt, flip=-1, aim=50, xray=0.0, eye=1.4)
        ss.circle(gx, gy, 140, ink=(*GOLD, int(220 * xr)), w=8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.0 + 0.08 * shut + 0.06 * xr, dy=10 * math.sin(lt * 30) * shut * (1 - xr))


# ======================================================================= cena 3: Visão do Bicho (o toque mira)
def top_beetle(ss, cx, cy, s, glow_leg=-1, g=0.0, aim=0.0):
    """besouro visto de cima, cabeça para cima; aim = ângulo (graus) da ponta da barriga (0 = para baixo)"""
    legs = [(-1, -0.3), (-1, 0.15), (-1, 0.6), (1, -0.3), (1, 0.15), (1, 0.6)]
    for i, (sg, ly) in enumerate(legs):
        pts = [(cx + sg * s * 0.35, cy + ly * s), (cx + sg * s * 0.85, cy + (ly - 0.15) * s),
               (cx + sg * s * 1.15, cy + (ly + 0.25) * s)]
        lit = (i == glow_leg)
        ss.line(pts, A.mixc((90, 92, 100), MAG, g if lit else 0), 22)
        if lit and g > 0:
            for k in range(3):
                rr = 40 + ((k * 0.33 + g * 2) % 1) * 160
                ss.circle(pts[2][0], pts[2][1], rr, ink=(*MAG, int(220 * (1 - rr / 200))), w=8)
    a = math.radians(aim)
    ex, ey = cx + math.sin(a) * s * 1.6, cy + s * 0.9 + math.cos(a) * s * 0.7
    ss.line([(cx, cy + s * 0.9), (ex, ey)], (110, 112, 120), 46)
    ss.ellipse(cx, cy + 0.2 * s, s * 0.45, s * 0.75, fill=(70, 72, 80), ink=(150, 152, 160), w=6)
    ss.line([(cx, cy - 0.5 * s), (cx, cy + 0.9 * s)], (40, 40, 46), 5)
    ss.ellipse(cx, cy - 0.68 * s, s * 0.28, s * 0.2, fill=(84, 86, 94), ink=(150, 152, 160), w=6)
    ss.ellipse(cx, cy - 0.95 * s, s * 0.2, s * 0.15, fill=(84, 86, 94), ink=(150, 152, 160), w=6)
    return ex, ey


def vision(ctx, lt):
    img = Image.new("RGBA", (W, H), (*GRAPH, 255))
    ss = SS(W, H, s=2)
    tm = ctx.wt("mordida"); ta = ctx.wt("miro")
    g = ease(clamp01((lt - tm + 0.3) / 0.4))
    aim_u = easeio(clamp01((lt - ta + 0.5) / 0.6))
    rng = np.random.default_rng(8)
    for k in range(30):
        ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(20, 70), fill=(48, 48, 56))
    cx, cy, s = 540, 820, 280
    # pata do meio à direita foi mordida: a ponta gira até apontar para ela
    leg_tip = (cx + s * 1.15, cy + 0.4 * s)
    target = math.degrees(math.atan2(leg_tip[0] - cx, leg_tip[1] - (cy + s * 0.9)))
    ex, ey = top_beetle(ss, cx, cy, s, glow_leg=4, g=g, aim=lerp(0, target, aim_u))
    # "mandíbula" do sapo aparece na borda direita mordendo a pata
    if g > 0:
        ss.oval(W + 60 - 80 * g, cy + 0.4 * s, 200, 120, 0, fill=(*TOAD_D, int(220 * g)))
    if aim_u > 0.6:
        spray(ss, ex, ey, math.degrees(math.atan2(leg_tip[1] - ey, leg_tip[0] - ex)), lt, n=6, L=320, r=34, speed=3)
        ss.circle(leg_tip[0], leg_tip[1], 90, ink=(*GOLD, 230), w=8)
        ss.line([(leg_tip[0] - 120, leg_tip[1]), (leg_tip[0] + 120, leg_tip[1])], (*GOLD, 200), 5)
        ss.line([(leg_tip[0], leg_tip[1] - 120), (leg_tip[0], leg_tip[1] + 120)], (*GOLD, 200), 5)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.55), zoom=1.03 + 0.05 * g, dx=-40 * aim_u)


# ======================================================================= raio-X da barriga
def abdomen(ss, cx, cy, liq=1.0, valve=0.0, flow=0.0, enz=1.0, boom=0.0, t=0.0):
    """corte da ponta da barriga: tanque (esq.), válvula, câmara blindada (dir.) com saída"""
    # tanque
    ss.ellipse(cx - 260, cy, 220, 300, fill=(30, 50, 100), ink=(150, 200, 255), w=8)
    lv = cy + 300 - 560 * liq
    ss.poly([(cx - 470, max(lv, cy - 280)), (cx - 50, max(lv, cy - 280)), (cx - 60, cy + 250), (cx - 260, cy + 296),
             (cx - 460, cy + 250)], fill=(*LIQ, 200))
    for k in range(6):
        ss.circle(cx - 360 + (k * 47) % 200, cy + 150 - (k * 83 + t * 120) % 300, 10, fill=(200, 230, 255, 160))
    # glândula de enzimas (em cima da câmara)
    ss.ellipse(cx + 220, cy - 300, 110, 80, fill=(30, 70, 70), ink=ENZ, w=6)
    rng = np.random.default_rng(1)
    for k in range(9):
        ss.circle(cx + 220 + rng.uniform(-70, 70), cy - 300 + rng.uniform(-45, 45), 12, fill=(*ENZ, int(255 * enz)))
    # câmara blindada
    cc = A.mixc((50, 60, 90), HOT, boom)
    ss.rrect(cx + 60, cy - 200, cx + 400, cy + 200, 70, fill=cc, ink=(200, 205, 215), w=26)
    for k in range(8):
        a = k * math.pi / 4
        ss.circle(cx + 230 + math.cos(a) * 185, cy + math.sin(a) * 210, 9, fill=(220, 224, 232))
    # válvula
    vy = cy - 40 * (1 - valve)
    ss.rect(cx - 50, cy - 60, cx + 70, cy + 60, fill=(24, 36, 70))
    ss.rect(cx - 40, vy - 50, cx + 60, vy - 50 + 100 * (1 - valve) + 8, fill=(200, 205, 215))
    if flow > 0:
        for k in range(10):
            ph = (t * 2.2 + k / 10) % 1
            if ph < flow:
                ss.circle(lerp(cx - 120, cx + 220, ph), cy + 20 * math.sin(k), 18, fill=(*LIQ, 230))
    # saída
    ss.rect(cx + 390, cy - 34, cx + 480, cy + 34, fill=(200, 205, 215))


def tanks(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    tl = ctx.wt("líquido"); to = ctx.wt("outro")
    u1 = ease(clamp01((lt - tl + 0.3) / 0.6)); u2 = ease(clamp01((lt - to + 0.4) / 0.5))
    beetle(ss, 760, 470, 120, t=lt, xray=1.0, aim=10, legs=True)
    ss.rect(80, 600, 1000, 620, fill=(*NAVY_L, 160))
    abdomen(ss, 560, 1120, liq=0.2 + 0.6 * u1, enz=u2, t=lt)
    if u1 > 0:
        ss.text((300, 1520), "LÍQUIDO", 74, "anton", fill=(*LIQ, int(255 * u1)), stroke=6)
    if u2 > 0:
        ss.text((780, 720), "ENZIMAS", 74, "anton", fill=(*ENZ, int(255 * u2)), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.06 * lt / max(1, ctx.dur))


def valve(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    tv = ctx.wt("válvula"); tc = ctx.wt("câmara")
    v = ease(clamp01((lt - tv + 0.1) / 0.4))
    f = clamp01((lt - tv) / 1.2)
    arm = ease(clamp01((lt - tc + 0.3) / 0.5))
    abdomen(ss, 470, 960, liq=0.8 - 0.3 * f, valve=v, flow=f, t=lt)
    if arm > 0:
        A.arrow(ss, 700, 1380, 700, 1200, (*GOLD, int(255 * arm)), w=24)
        ss.text((700, 1450), "PAREDE GROSSA", 64, "anton", fill=(*GOLD, int(255 * arm)), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.15 + 0.08 * f, cx=650, cy=960)


def boom(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    te = ctx.wt("explodir"); t1 = ctx.wt("100")
    b = clamp01((lt - te + 0.1) / 0.25)
    th = ease(clamp01((lt - t1 + 0.6) / 0.8))
    abdomen(ss, 500, 700, liq=0.45, valve=1, flow=0.6 * (1 - b), boom=b * (0.7 + 0.3 * math.sin(lt * 40)), t=lt)
    if b > 0:
        spray(ss, 500 + 480, 700, 0, lt, n=8, L=380, r=40, speed=3.5)
        for k in range(10):
            a = k * math.pi / 5
            r0 = 220 + 60 * b
            ss.line([(730 + math.cos(a) * r0, 700 + math.sin(a) * r0), (730 + math.cos(a) * (r0 + 80), 700 + math.sin(a) * (r0 + 80))],
                    (*GOLD, int(220 * b)), 12)
    # termômetro
    x0, y0, y1 = 540, 1720, 1300
    ss.rrect(x0 - 300, y1 - 40, x0 + 300, y0 + 60, 40, fill=(20, 24, 40, 220), ink=(255, 255, 255), w=5)
    ss.rrect(x0 - 230, y0 - 30, x0 + 230, y0 + 10, 20, fill=(60, 64, 80))
    ss.rrect(x0 - 230, y0 - 30, x0 - 230 + 460 * th, y0 + 10, 20, fill=A.mixc(GOLD, HOT, th))
    ss.text((x0, y1 + 150), "%d °C" % int(100 * th), 200, "anton", fill=A.mixc((255, 255, 255), HOT, th), stroke=10)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.04 * b, dx=10 * math.sin(lt * 47) * b, dy=8 * math.sin(lt * 53) * b)


# ======================================================================= cena 7: dentro do sapo
def pulses(ctx, lt):
    img = stomach_bg()
    ss = SS(W, H, s=2)
    tc = ctx.wt("centenas"); ts = ctx.wt("sapo")
    u = ease(clamp01((lt - tc + 0.2) / 1.0))
    inside = ease(clamp01((lt - ts + 0.3) / 0.5))
    # paredes pulsando
    sq = 0.5 + 0.5 * math.sin(lt * 22)
    ss.oval(-120, 960, 260 + 40 * sq * u, 900, 0, fill=(*STOM_L, 200))
    ss.oval(W + 120, 960, 260 + 40 * sq * u, 900, 0, fill=(*STOM_L, 200))
    tip, _ = beetle(ss, 600, 1460, 150, t=lt, rot=0, flip=1, aim=-20 + 15 * math.sin(lt * 3), eye=1.2)
    spray(ss, tip[0], tip[1], 200, lt, n=9, L=520, r=46, speed=4)
    spray(ss, tip[0], tip[1], 160, lt + 0.3, n=7, L=480, r=40, speed=4, seed=3)
    # trem de pulsos no topo
    for k in range(40):
        x = (k * 30 - lt * 1200) % (W + 40) - 20
        hgt = 70 * (0.5 + 0.5 * abs(math.sin(k * 2.3))) * u
        ss.line([(x, 860 - hgt), (x, 860 + hgt)], GOLD, 10)
    ss.text((540, 650), "PÁ-PÁ-PÁ-PÁ", 96, "anton", fill=(*GOLD, int(255 * u)), stroke=8)
    if inside > 0:
        ss.text((540, 1760), "DENTRO DO SAPO", 80, "anton", fill=(255, 255, 255, int(255 * inside)), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.03 + 0.03 * u, dx=8 * math.sin(lt * 37) * u, dy=6 * math.sin(lt * 29) * u)


# ======================================================================= cena 8: vomitou
def vomit(ctx, lt):
    img = pond_bg()
    ss = SS(W, H, s=2)
    tv = ctx.wt("vomitar"); ta = ctx.wt("andando")
    m = ease(clamp01((lt - tv + 0.15) / 0.3))
    fly = clamp01((lt - tv) / 0.8)
    wk = clamp01((lt - ta + 0.2) / 1.6)
    tx, ty, ts = 700, 1060, 340
    toad(ss, tx, ty, ts, t=lt, flip=-1, mouth=m * (1 - wk * 0.8), squint=m, puff=1 - m)
    mx, my = A.xf([(1.62, 0.1)], tx, ty, ts, 0, -1)[0]
    if lt >= tv:
        if fly < 1:
            bx = lerp(mx, 260, fly); by = lerp(my, 1560, fly) - 300 * math.sin(fly * math.pi)
            beetle(ss, bx, by, 100, t=lt, rot=-720 * fly, flip=-1)
        else:
            beetle(ss, lerp(300, 170, wk), 1590, 115, t=lt, flip=-1, walk=lt * 3, eye=1.1)
        if m > 0.2:
            spray(ss, mx - 40, my, 190, lt, n=5, L=200, r=30, a=180, hot=0)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.04 + 0.04 * m, dx=8 * math.sin(lt * 40) * m * (1 - fly))


# ======================================================================= cena 9: quase 2 horas → início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.62) / (ctx.dur * 0.34)))
    base = hook_frame(tr)
    if k < 1:
        bg = stomach_bg()
        ss = SS(W, H, s=2)
        th = ctx.wt("horas")
        u = ease(clamp01((lt - th + 0.8) / 1.0))
        cx, cy, R = 540, 760, 280
        ss.circle(cx, cy, R, fill=(250, 240, 230), ink=INK, w=14)
        mins = 107 * u
        a1 = -math.pi / 2 + 2 * math.pi * min(1, mins / 60)
        ss.poly([(cx, cy)] + A.ell_pts(cx, cy, R - 20, R - 20, a0=-math.pi / 2, a1=a1, n=40), fill=(*GOLD, 200))
        if mins > 60:
            ss.poly([(cx, cy)] + A.ell_pts(cx, cy, R - 70, R - 70, a0=-math.pi / 2,
                                           a1=-math.pi / 2 + 2 * math.pi * (mins - 60) / 60, n=40), fill=(*HOT, 200))
        ss.line([(cx, cy), (cx + math.cos(a1) * (R - 40), cy + math.sin(a1) * (R - 40))], INK, 14)
        ss.text((cx, 1440), "%d min" % int(mins), 120, "anton", fill=(255, 255, 255), stroke=8)
        beetle(ss, 540, 1680, 110, t=lt, flip=-1, eye=1.2, walk=lt * 2)
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.45), base, k)
    else:
        img = base
    sh = 5 * math.sin(tr * 41) * k
    return A.cam(img, zoom=lerp(1.02, 1.06 + 0.02 * math.sin(tr * 0.9), k), dx=sh, dy=4 * math.sin(tr * 1.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = pond_bg()
    ss = SS(W, H, s=2)
    toad(ss, 640, 760, 360, t=0.2, flip=-1, mouth=0.35, squint=0.6)
    spray(ss, 700, 1300, -112, 0.35, n=8, L=640, r=60, speed=1.0)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.22
    ss = SS(int(s * 4.8), int(s * 2.6), s=2)
    beetle(ss, s * 2.3, s * 1.25, s, t=0.0, aim=35, eye=1.6)
    return ss.get()
