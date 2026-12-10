"""Corte do longo do krill (02/12) — "E se você fosse um krill que encolhe?" (Short extra, formato CURTO; paleta:
inverno embaixo do gelo, teto de gelo verde-água e branco, mar azul-petróleo quase preto, krill coral; algas em
verde-limão; raio-X/laboratório em azul-noite com o número em amarelo; Visão do Bicho = olho composto com o azul
fraco que atravessa o gelo).

Cenas: hook (o krill grande embaixo do teto de gelo, as últimas algas apagando), ice (o gelo fecha o mar e as algas
somem), dark (meses no escuro: o cesto de patas filtra água vazia), drain (bicho comum: a bateria da reserva
esvaziando), vision (POV: olho composto, azul fraco pelo gelo), molt (troca de casca: a casca velha fica, a nova é
menor), lab (aquário do laboratório: dia 0 → 211, o krill encolhendo), weight (balança: quase metade do peso),
spring (menor, gastando pouco, esperando o sol voltar), loop ("EU ENCOLHO" e volta ao quadro inicial).
Fatos: Ikeda & Dixon (1982), J. Exp. Mar. Biol. Ecol. 62: 143–151; Tarling et al. (2016). Reaproveita o desenho do
krill de scenes/krill.py.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached
from scenes.krill import krill, swarm, pov_antennae, KR, KR_D, KR_L

ICE0 = (230, 250, 250); ICE1 = (150, 215, 215); ICE_D = (90, 160, 170)
SEA0 = (24, 90, 110); SEA1 = (8, 34, 52); SEA2 = (4, 14, 26)
ALG = (190, 240, 80)
NAVY = (12, 22, 46); NAVY_L = (30, 46, 86)
YEL = (255, 214, 40); RED = (235, 70, 60); BLUE = (80, 150, 255); GREEN = (80, 230, 150)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= fundos
def under_ice(cover=1.0):
    """mar embaixo do gelo; cover = quanto do teto está fechado (0..1)"""
    key = ("ui", round(cover, 2))
    def mk():
        im = A.vgrad(W, H, [(0, SEA0), (0.45, SEA1), (1, SEA2)])
        ss = SS(W, H, s=1)
        x1 = cover * (W + 80)
        rng = np.random.default_rng(3)
        pts = [(-40, 0), (x1, 0)]
        xs = np.linspace(x1, -40, 24)
        for i, x in enumerate(xs):
            pts.append((x, 300 + 60 * math.sin(i * 1.3) + rng.uniform(-30, 30)))
        ss.poly(pts, fill=(*ICE1, 255), ink=(*ICE_D, 255), w=6)
        ss.poly([(p[0], p[1] * 0.55) for p in pts], fill=(*ICE0, 255))
        # luz fraca atravessando o gelo
        for k in range(6):
            x = 100 + k * 180
            if x < x1:
                ss.poly([(x, 320), (x + 50, 320), (x + 160, 1500), (x + 80, 1500)], fill=(170, 240, 230, 18))
            else:
                ss.poly([(x, 0), (x + 80, 0), (x + 240, 1700), (x + 120, 1700)], fill=(230, 255, 240, 40))
        im.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(3)))
        return im
    return cached(key, mk).copy()


def algae(ss, t, a=1.0, n=90, seed=12, y0=330, y1=900):
    if a <= 0.01: return
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = rng.uniform(0, W); y = rng.uniform(y0, y1)
        r = rng.uniform(4, 9)
        ss.circle(x + 6 * math.sin(t + k), y + 4 * math.cos(t * 0.8 + k), r, fill=(*ALG, int(220 * a)))


def big(ss, t, x=540, y=1000, s=900, rot=-6, eye=1.3):
    krill(ss, x, y, s, t=t, rot=rot, eye=eye)


def caption_dim(img):
    return img


# ======================================================================= gancho
def hook_frame(t, food=0.35):
    img = under_ice(1.0)
    ss = SS(W, H, s=2)
    algae(ss, t, a=food * (0.6 + 0.4 * math.sin(t * 2.2)) + 0.1, n=40)
    big(ss, t, 520 + 14 * math.sin(t * 0.9), 1000 + 10 * math.sin(t * 1.4), 720)
    img.alpha_composite(ss.get())
    swarm(img, t, 14, 5, (0, 1350, W, 1800), size=(20, 36), alpha=0.6)
    s2 = SS(W, H, s=2)
    s2.rrect(640, 1560, 1020, 1680, 26, fill=(0, 0, 0, 150), ink=(255, 255, 255), w=4)
    s2.text((830, 1620), "COMIDA: 0", 62, "anton", fill=RED)
    img.alpha_composite(s2.get())
    return A.vignette(img, 0.45)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.015 * math.sin(lt * 0.8), cy=1000)


# ======================================================================= o gelo fecha
def ice(ctx, lt):
    u = ease(clamp01(lt / max(0.8, ctx.dur * 0.85)))
    img = under_ice(round(0.25 + 0.75 * u, 2))
    ss = SS(W, H, s=2)
    algae(ss, lt, a=1 - u, n=120, y0=420, y1=1100)
    krill(ss, 300, 1450, 360, t=lt * 2, rot=-8)
    # seta do gelo avançando
    A.arrow(ss, 140, 560, 140 + 760 * u + 40, 560, (255, 255, 255), w=24)
    ss.text((540, 1700), "ALGAS: " + str(int(round(100 * (1 - u)))) + "%", 72, "anton", fill=ALG, stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.04 * lt / max(1, ctx.dur), cy=900)


# ======================================================================= meses no escuro
def dark(ctx, lt):
    img = under_ice(1.0)
    img.alpha_composite(Image.new("RGBA", (W, H), (2, 6, 16, 150)))
    tf = ctx.wt("filtrar")
    ss = SS(W, H, s=2)
    months = ["JUN", "JUL", "AGO", "SET", "OUT"]
    k = min(len(months) - 1, int(lt / max(0.4, ctx.dur / len(months))))
    ss.rrect(700, 520, 1000, 760, 24, fill=(240, 240, 235), ink=INK, w=6)
    ss.rect(700, 520, 1000, 590, (210, 60, 60, 255))
    ss.text((850, 680), months[k], 96, "anton", fill=INK)
    # o krill filtrando água vazia (cesto aberto, setas verdes de água passando)
    krill(ss, 470, 1180, 1000, t=lt * 1.5, rot=-4, eye=1.2)
    u = ease(clamp01((lt - tf + 1.0) / 0.6))
    for j in range(5):
        p = ((lt * 0.8) + j / 5) % 1
        y = lerp(1700, 1260, p)
        ss.circle(700 + 40 * math.sin(j), y, 12, ink=(*GREEN, int(220 * (1 - p))), w=4)
    if u > 0.1:
        ss.text((540, 1650), "NADA PRA FILTRAR", 64, "anton", fill=(255, 255, 255, int(255 * u)), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.02, ease(clamp01(lt / 1.2))), cy=1050)


# ======================================================================= bicho comum: a reserva acaba
def drain(ctx, lt):
    img = A.vgrad(W, H, [(0, NAVY_L), (1, NAVY)])
    tm = ctx.wt("morrer")
    ss = SS(W, H, s=2)
    u = clamp01(lt / max(0.6, tm + 0.2))
    lvl = 1 - u
    # bateria
    ss.rrect(290, 560, 790, 1500, 40, fill=(30, 34, 50), ink=(230, 230, 240), w=10)
    ss.rect(450, 520, 630, 560, (230, 230, 240, 255))
    col = A.mixc(RED, GREEN, clamp01(lvl * 1.6))
    top = lerp(1470, 590, lvl)
    if lvl > 0.01: ss.rect(320, top, 760, 1470, (*col, 255))
    ss.text((540, 1600), "RESERVA", 76, "anton", fill=(255, 255, 255), stroke=7)
    ss.text((540, 820), f"{int(round(100 * lvl))}%", 120, "anton", fill=(255, 255, 255), stroke=8)
    # um "bicho qualquer" (silhueta de peixinho) ficando cinza
    fx = 860; fy = 380
    fc = A.mixc((140, 150, 160), (250, 160, 90), lvl)
    ss.poly(A.xf(A.ell_pts(0, 0, 0.5, 0.2, 0, 20), fx, fy, 260), fill=fc, ink=INK, w=5)
    ss.poly(A.xf([(-0.45, 0), (-0.8, -0.25), (-0.8, 0.25)], fx, fy, 260), fill=fc, ink=INK, w=5)
    ss.circle(fx + 80, fy - 10, 12, fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= Visão do Bicho: olho composto embaixo do gelo
def vision(ctx, lt):
    img = under_ice(1.0)
    ss = SS(W, H, s=1)
    for k in range(8):   # o azul fraco atravessando o gelo
        x = 60 + k * 140 + 30 * math.sin(lt * 0.5 + k)
        ss.poly([(x, 300), (x + 60, 300), (x + 200, H), (x + 100, H)], fill=(120, 200, 255, 30))
    img.alpha_composite(ss.get().filter(ImageFilter.GaussianBlur(14)))
    swarm(img, lt, 22, 9, (40, 600, 1040, 1400), size=(22, 40), alpha=0.7)
    pov_antennae(img, lt)
    rgb = np.asarray(img.convert("RGB"), np.float32)
    rgb[..., 0] *= 0.45; rgb[..., 1] *= 0.85; rgb[..., 2] = np.minimum(255, rgb[..., 2] * 1.15)
    img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    return A.cam(img, zoom=1.03 + 0.02 * math.sin(lt * 0.8), dx=8 * math.sin(lt * 1.3))


# ======================================================================= troca de casca menor
def molt(ctx, lt):
    img = A.vgrad(W, H, [(0, SEA0), (1, SEA2)])
    tm = ctx.wt("menor")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tm + 1.3) / 1.2))
    # casca velha (contorno translúcido) fica parada
    g = SS(W, H, s=2)
    krill(g, 540, 900, 900, t=0.0, rot=-4)
    ghost = g.get(); ghost.putalpha(ghost.split()[3].point(lambda a: int(a * 0.3)))
    img.alpha_composite(ghost)
    # o krill novo sai para baixo e menor
    sc = lerp(900, 720, u)
    krill(ss, lerp(540, 520, u), lerp(900, 1380, u), sc, t=lt * 2, rot=-4 + 6 * u, eye=1.2)
    ss.text((820, 560), "CASCA VELHA", 54, "anton", fill=(220, 240, 240), stroke=6)
    if u > 0.5:
        ss.text((540, 1720), "CASCA NOVA: MENOR", 64, "anton", fill=YEL, stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur), cy=1100)


# ======================================================================= laboratório: 211 dias
def tank_bg():
    def mk():
        im = A.vgrad(W, H, [(0, (40, 44, 58)), (1, (20, 22, 30))])
        ss = SS(W, H, s=1)
        ss.rrect(90, 420, 990, 1560, 30, fill=(30, 90, 120, 255), ink=(200, 230, 240, 255), w=10)
        ss.rect(100, 430, 980, 500, (200, 240, 250, 90))
        ss.rect(60, 1560, 1020, 1620, (90, 80, 70, 255))
        for x in range(160, 960, 100): ss.line([(x, 1100), (x, 1550)], (60, 140, 170, 120), 2)
        im.alpha_composite(ss.get())
        return im
    return cached("tank", mk).copy()


def lab(ctx, lt):
    img = tank_bg()
    td = ctx.wt("dias")
    ss = SS(W, H, s=2)
    u = clamp01(lt / max(0.6, td + 0.2))
    d = int(round(211 * ease(u)))
    sc = lerp(820, 640, ease(u))
    krill(ss, 540, 1000, sc, t=lt * 1.2, rot=-4)
    # régua
    ss.line([(150, 1380), (930, 1380)], (255, 255, 255), 5)
    for k in range(14):
        x = 150 + k * 60
        ss.line([(x, 1380), (x, 1350 if k % 2 else 1330)], (255, 255, 255), 4)
    ss.rrect(330, 520, 750, 660, 26, fill=(0, 0, 0, 170), ink=YEL, w=6)
    ss.text((540, 590), f"DIA {d}", 100, "anton", fill=YEL)
    ss.text((540, 1700), "SEM COMIDA", 70, "anton", fill=(255, 255, 255), stroke=7)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.04 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= balança
def weight(ctx, lt):
    img = A.vgrad(W, H, [(0, NAVY_L), (1, NAVY)])
    tp = ctx.wt("peso")
    ss = SS(W, H, s=2)
    u = ease(clamp01((lt - tp + 1.2) / 1.0))
    pct = lerp(100, 55, u)
    # balança de ponteiro
    cx, cy = 540, 820
    ss.circle(cx, cy, 330, fill=(240, 240, 235), ink=INK, w=10)
    for k in range(11):
        a = math.radians(210 - k * 24)
        ss.line([(cx + 260 * math.cos(a), cy - 260 * math.sin(a)), (cx + 300 * math.cos(a), cy - 300 * math.sin(a))], INK, 6)
    a = math.radians(210 - (pct / 100) * 240)
    ss.line([(cx, cy), (cx + 250 * math.cos(a), cy - 250 * math.sin(a))], RED, 14)
    ss.circle(cx, cy, 24, fill=INK)
    ss.text((cx, cy - 120), f"{int(round(pct))}%", 90, "anton", fill=INK)
    # o krill em cima do prato
    krill(ss, 560, 1400, lerp(420, 330, u), t=lt, rot=-4)
    ss.text((540, 1600), "QUASE METADE", 84, "anton", fill=YEL, stroke=7)
    ss.text((540, 1700), "DO PESO", 70, "anton", fill=(255, 255, 255), stroke=6)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=lerp(1.08, 1.02, ease(clamp01(lt / 1.0))), cy=1000)


# ======================================================================= esperando a primavera
def spring(ctx, lt):
    tp = ctx.wt("primavera")
    u = ease(clamp01((lt - tp + 0.6) / 0.8))
    img = under_ice(round(1.0 - 0.6 * u, 2))
    ss = SS(W, H, s=2)
    algae(ss, lt, a=u, n=110, y0=380, y1=1000)
    krill(ss, 540, 1220, 560, t=lt * 0.6, rot=-4, eye=1.2)   # pequeno e calmo
    # medidor de gasto de energia, baixinho
    ss.rrect(140, 1500, 940, 1560, 26, fill=(0, 0, 0, 150), ink=(255, 255, 255), w=4)
    ss.rrect(146, 1506, 146 + 160, 1554, 22, fill=(*GREEN, 255))
    ss.text((540, 1640), "GASTO MÍNIMO", 60, "anton", fill=GREEN, stroke=6)
    if u > 0.2:
        gl = A.glow(int(160 + 80 * u), (255, 240, 170), a=int(160 * u))
        img.alpha_composite(gl, (int(860 - gl.width / 2), int(160 - gl.height / 2)))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.03 * lt / max(1, ctx.dur), cy=1000)


# ======================================================================= loop: EU ENCOLHO → quadro inicial
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    te = ctx.wt("encolho")
    img = hook_frame(tr)
    k = clamp01((lt - te + 0.1) / 0.3) * (1 - easeio(clamp01((lt - (ctx.dur - 0.8)) / 0.7)))
    if k > 0.01:
        ss = SS(W, H, s=2)
        ss.text((540, 560), "EU ENCOLHO", int(130 * A.back(clamp01(k))) + 1, "anton", fill=YEL, stroke=9)
        img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.05 + 0.015 * math.sin(tr * 0.8), cy=1000)


# ======================================================================= capa
def cover_bg(cv):
    img = under_ice(1.0)
    ss = SS(W, H, s=2)
    algae(ss, 0.5, a=0.3, n=40)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 900)
    w, h = int(s * 1.25), int(s * 0.62)
    ss = SS(w, h, s=2)
    krill(ss, w * 0.48, h * 0.42, s, t=0.4, rot=-4, eye=1.5)
    return ss.get()
