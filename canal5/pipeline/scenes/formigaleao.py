"""Dia 37A — "E se você fosse uma formiga-leão?" (formato CURTO; paleta: tarde seca embaixo do beiral, areia
rosa-pêssego com sombras lavanda, grãos creme e terracota, larva cinza-café com pelinhos e mandíbulas ferrugem,
formiga preto-vinho; corte da areia em camadas pêssego → cacau; Visão do Bicho em sépia apagada com ondas de passo
creme; raio-X azul-petróleo com saliva roxa e suco âmbar; calendário creme; adulto de asas de vidro contra o céu
lilás).

Cenas: hook (de cima, dentro do funil: a formiga escorrega pela borda, as mandíbulas abrem no centro), dig (de cima:
a larva anda de ré em espiral e a areia voa para fora, o funil cresce), angle (corte: o cone no ângulo de deslize,
um grão a mais e escorre), wait (corte: a larva enterrada no fundo, só as mandíbulas de fora), vision (Visão do Bicho:
imagem borrada e escura, os passos chegam como ondas pela areia), sand (corte: a formiga escorrega, a larva joga areia,
avalanche), jaws (raio-X: mandíbula oca = canudo, saliva roxa entra, suco âmbar volta), anus (raio-X do corpo: o
intestino termina fechado), years (calendário 1 → 2 → 3 anos, a bolinha guardada cresce), loop (o adulto de asas sai
voando; a câmera desce de novo para dentro do funil → volta ao gancho).
Fatos: Fertin & Casas 2006/2007 (J. Exp. Biol.), Büsse et al. 2021 (J. Exp. Biol.), Science News (intestino fechado).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SAND = (240, 200, 166); SAND_L = (252, 228, 200); SAND_D = (196, 146, 128); SHAD = (150, 118, 160); SHAD_D = (96, 72, 116)
GRAIN = [(255, 244, 222), (214, 120, 92), (170, 130, 150), (236, 186, 140)]
LAY = [(238, 196, 160), (214, 160, 130), (168, 118, 100), (120, 82, 74), (80, 54, 52)]
LARVA = (146, 120, 96); LARVA_D = (96, 74, 60); LARVA_L = (196, 172, 140); JAW = (150, 64, 34); JAW_D = (92, 36, 20)
ANT = (60, 26, 30); ANT_L = (120, 60, 60)
XR0 = (12, 44, 56); XR1 = (24, 78, 92); SALIVA = (176, 90, 255); JUICE = (255, 176, 50)
SKY0 = (186, 164, 226); SKY1 = (250, 214, 200)
TOP, BOT, HALF = 1000, 1330, 490
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def P_(x, y, s, rot=0.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in pts]


# ======================================================================= a larva vista de cima (cabeça para -y)
def larva_top(ss, x, y, s, t=0.0, rot=0.0, jaw=0.5, walk=0.0, alpha=255, eye=True):
    """s = comprimento do corpo sem as mandíbulas. jaw: 0 = fechadas, 1 = bem abertas."""
    P = P_(x, y, s, rot)
    ink = (*INK, alpha); iw = max(2, s * 0.012)
    ph = 2 * math.pi * 3 * t
    # patas (3 pares, curtas, perto da cabeça)
    for sg in (-1, 1):
        for k, by in enumerate((-0.2, -0.1, 0.0)):
            w_ = walk * 0.04 * math.sin(ph + k * 2 + (sg > 0) * 3)
            ss.line(P([(sg * 0.1, by), (sg * 0.24, by + 0.02 + w_), (sg * 0.3, by + 0.1 + w_)]), ink, max(2, s * 0.03))
            ss.line(P([(sg * 0.1, by), (sg * 0.24, by + 0.02 + w_), (sg * 0.3, by + 0.1 + w_)]), (*LARVA_D, alpha), max(1, s * 0.015))
    # abdômen gordo (pera)
    body = A.spline([(0, -0.12), (0.2, -0.06), (0.3, 0.16), (0.27, 0.38), (0.14, 0.52), (0, 0.56), (-0.14, 0.52), (-0.27, 0.38),
                     (-0.3, 0.16), (-0.2, -0.06)], n=10)
    ss.poly(P(body), fill=(*LARVA, alpha), ink=ink, w=iw)
    for k in range(5):
        yy = 0.02 + k * 0.1
        ww = 0.27 - abs(yy - 0.2) * 0.35
        ss.line(P([(-ww, yy), (-ww * 0.3, yy + 0.02), (ww * 0.3, yy + 0.02), (ww, yy)]), (*LARVA_D, int(alpha * 0.7)), max(1, iw * 0.7))
    for (px, py, rr) in [(-0.12, 0.1, 0.05), (0.1, 0.22, 0.05), (-0.06, 0.34, 0.04), (0.14, 0.4, 0.035), (-0.16, 0.28, 0.03), (0.04, 0.12, 0.03)]:
        ss.poly(P(A.ell_pts(px, py, rr, rr * 0.8, 0, 12)), fill=(*LARVA_D, int(alpha * 0.55)))
    ss.poly(P(A.ell_pts(-0.1, 0.04, 0.08, 0.05, -20, 16)), fill=(*LARVA_L, int(alpha * 0.6)))
    # pelinhos
    rng = np.random.default_rng(7)
    for k in range(26):
        a = rng.uniform(0, 2 * math.pi); r0 = 0.24
        bx, by = 0.27 * math.cos(a), 0.2 + 0.34 * math.sin(a)
        ss.line(P([(bx, by), (bx * 1.18, by + 0.05 * math.sin(a))]), (*LARVA_D, alpha), max(1, iw * 0.5))
    # pescoço + cabeça achatada
    ss.poly(P(A.ell_pts(0, -0.15, 0.1, 0.06, 0, 18)), fill=(*LARVA_D, alpha), ink=ink, w=iw)
    head = [(-0.13, -0.18), (0.13, -0.18), (0.15, -0.3), (0.1, -0.36), (-0.1, -0.36), (-0.15, -0.3)]
    ss.poly(P(head), fill=(*A.mixc(LARVA, JAW, 0.25), alpha), ink=ink, w=iw)
    if eye:
        for sg in (-1, 1):
            ss.poly(P(A.ell_pts(sg * 0.12, -0.3, 0.028, 0.028, 0, 10)), fill=(*INK, alpha))
            ss.poly(P(A.ell_pts(sg * 0.12 - 0.008, -0.308, 0.009, 0.009, 0, 8)), fill=(255, 255, 255, alpha))
    # mandíbulas em foice com 3 dentes
    op = lerp(4, 34, jaw)
    for sg in (-1, 1):
        a0 = math.radians(sg * op)
        pts = []
        for v in np.linspace(0, 1, 14):
            px = sg * (0.07 + 0.2 * math.sin(v * 1.9) * 0.9) ; py = -0.34 - 0.42 * v
            # gira pela abertura em torno da base
            bx, by = sg * 0.07, -0.34
            dx, dy = px - bx, py - by
            pts.append((bx + dx * math.cos(a0) - dy * math.sin(a0), by + dx * math.sin(a0) + dy * math.cos(a0)))
        # curva para dentro na ponta
        tipx, tipy = pts[-1]
        hook_ = (tipx - sg * 0.09 * math.cos(a0), tipy - 0.03)
        line = pts + [hook_]
        ss.line(P(line), ink, max(3, s * 0.05))
        ss.line(P(line), (*JAW, alpha), max(2, s * 0.032))
        for j in (5, 8, 11):
            px, py = pts[j]
            ss.line(P([(px, py), (px - sg * 0.05, py - 0.01)]), ink, max(2, s * 0.02))
        ss.line(P(pts[:8]), (*A.mixc(JAW, (255, 200, 150), 0.35), alpha), max(1, s * 0.01))
    return P


# ======================================================================= formiga vista de cima (cabeça para -y)
def ant_top(ss, x, y, s, t=0.0, rot=0.0, walk=1.0, flail=0.0, alpha=255):
    P = P_(x, y, s, rot)
    ink = (*INK, alpha)
    ph = 2 * math.pi * (4 + 6 * flail) * t
    for sg in (-1, 1):
        for k, (by, ex, ey) in enumerate([(-0.08, 0.36, -0.3), (0.0, 0.42, 0.02), (0.06, 0.36, 0.34)]):
            w_ = (walk * 0.05 + flail * 0.12) * math.sin(ph + k * 2.1 + (sg > 0) * 3.1)
            ss.line(P([(sg * 0.04, by), (sg * ex * 0.6, by + (ey - by) * 0.3 + w_), (sg * ex, ey + w_)]), ink, max(2, s * 0.035))
        a = flail * 0.2 * math.sin(ph * 1.3 + sg)
        ss.line(P([(sg * 0.04, -0.3), (sg * 0.14, -0.46 + a), (sg * 0.26, -0.5 + a)]), ink, max(2, s * 0.03))
    ss.poly(P(A.ell_pts(0, 0.28, 0.13, 0.19, 0, 24)), fill=(*ANT, alpha), ink=ink, w=max(1, s * 0.015))
    ss.poly(P(A.ell_pts(0, 0.0, 0.06, 0.1, 0, 16)), fill=(*ANT, alpha), ink=ink, w=max(1, s * 0.015))
    ss.poly(P(A.ell_pts(0, -0.22, 0.1, 0.1, 0, 20)), fill=(*ANT, alpha), ink=ink, w=max(1, s * 0.015))
    ss.poly(P(A.ell_pts(-0.04, 0.22, 0.04, 0.08, 0, 12)), fill=(*ANT_L, int(alpha * 0.6)))


# ======================================================================= o funil visto de cima
def funnel_bg(key="funnel", R=520, cx=W / 2, cy=1060):
    def mk():
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.hypot(xx - cx, yy - cy)
        rng = np.random.default_rng(37)
        nz = np.asarray(Image.fromarray((rng.random((H // 6 + 1, W // 6 + 1)) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32) / 255
        u = np.clip(d / R, 0, 1.6)
        # parede do funil: luz vindo de cima-esquerda
        ang = np.arctan2(yy - cy, xx - cx)
        lit = 0.5 + 0.5 * np.cos(ang + 2.4)
        inside = np.clip(1 - u, 0, 1)
        base = np.array(SAND, np.float32)
        col = base[None, None, :] * np.ones((H, W, 1), np.float32)
        wall = np.array(SAND_L, np.float32) * lit[..., None] + np.array(SHAD, np.float32) * (1 - lit[..., None])
        k = np.clip((1.04 - u) * 6, 0, 1)[..., None]
        col = col * (1 - k) + wall * k
        deep = np.clip(1 - u / 0.22, 0, 1)[..., None]
        col = col * (1 - deep * 0.6) + np.array(SHAD_D, np.float32) * deep * 0.6
        col *= (0.9 + 0.2 * nz)[..., None]
        # estrias radiais (grãos que escorreram)
        st = (np.sin(ang * 46 + nz * 4) * 0.5 + 0.5) * inside * 0.12
        col *= (1 - st)[..., None]
        im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
        ss = SS(W, H, s=1)
        for i in range(2600):
            r = R * 1.6 * math.sqrt(rng.uniform(0, 1)); a = rng.uniform(0, 2 * math.pi)
            px, py = cx + r * math.cos(a), cy + r * math.sin(a)
            c = GRAIN[rng.integers(0, 4)]
            ss.circle(px, py, rng.uniform(1.5, 4.5), fill=(*c, int(rng.uniform(120, 230))))
        # borda (crista) do funil
        ss.ellipse(cx, cy, R, R, ink=(255, 240, 220, 120), w=6)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def hook_frame(t, with_bugs=True):
    img = funnel_bg().copy()
    ss = SS(W, H, s=2)
    cx, cy = W / 2, 1060
    # grãos rolando para o centro
    rng = np.random.default_rng(3)
    for k in range(26):
        a0 = rng.uniform(0, 2 * math.pi); sp = rng.uniform(0.25, 0.5)
        v = (t * sp + rng.uniform(0, 1)) % 1
        r = 520 * (1 - v); a = a0 + v * 0.8
        ss.circle(cx + r * math.cos(a), cy + r * math.sin(a), 5 + 3 * rng.uniform(), fill=(*GRAIN[k % 4], 230))
    if with_bugs:
        # formiga escorrega em espiral (posição de 0,0 a ~0,6 em 2 s, frame 0 já no meio do caminho)
        v = 0.22 + 0.16 * t
        a = math.radians(-120) + v * 1.6
        r = 520 * (1.02 - v)
        ax, ay = cx + r * math.cos(a), cy + r * math.sin(a)
        heading = math.degrees(math.atan2(cy - ay, cx - ax)) + 90 + 30 * math.sin(t * 7)
        ant_top(ss, ax, ay, 150, t=t, rot=heading, walk=1.0, flail=0.8)
        # rastro de areia escorrendo atrás dela
        for j in range(8):
            vv = v - 0.02 * j
            rr = 520 * (1.02 - vv); aa = math.radians(-120) + vv * 1.6
            ss.circle(cx + rr * math.cos(aa), cy + rr * math.sin(aa), 7 - 0.6 * j, fill=(*SAND_L, 200 - 20 * j))
        # mandíbulas saindo do fundo do funil, abrindo e fechando
        jaw = 0.6 + 0.4 * math.sin(t * 5)
        ss.circle(cx, cy + 10, 60, fill=(*SHAD_D, 200))
        for sg in (-1, 1):
            op = math.radians(sg * lerp(8, 40, jaw))
            pts = []
            for v in np.linspace(0, 1, 12):
                px, py = sg * (18 + 90 * math.sin(v * 1.9)), -190 * v
                pts.append((cx + px * math.cos(op) - py * math.sin(op), cy + 30 + px * math.sin(op) + py * math.cos(op)))
            pts.append((pts[-1][0] - sg * 40 * math.cos(op), pts[-1][1] + 14))
            ss.line(pts, INK, 30); ss.line(pts, JAW, 18)
            for j in (4, 7, 10):
                px, py = pts[j]
                ss.line([(px, py), (px - sg * 26, py - 4)], INK, 10)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.06 + 0.02 * math.sin(lt * 0.9), rot=3 * math.sin(lt * 0.5), cy=1060)


# ======================================================================= cena 2: cavando de ré, em espiral (de cima)
def flat_sand(key="flat"):
    def mk():
        rng = np.random.default_rng(12)
        nz = np.asarray(Image.fromarray((rng.random((H // 8 + 1, W // 8 + 1)) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32) / 255
        col = np.array(SAND, np.float32)[None, None, :] * (0.92 + 0.14 * nz)[..., None]
        im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
        ss = SS(W, H, s=1)
        for i in range(3000):
            ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4.5), fill=(*GRAIN[rng.integers(0, 4)], int(rng.uniform(110, 220))))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def dig(ctx, lt):
    tf = ctx.wt("funil")
    u = clamp01(lt / max(1.0, ctx.dur))
    f = ease(clamp01((lt - tf + 0.3) / 0.8))
    cx, cy = W / 2, 1000
    img = flat_sand().copy()
    R = lerp(260, 470, ease(u))
    # o funil crescendo (sombra em anel)
    ring = A.rgrad(int(R), [(0, (*SHAD_D, 200)), (0.5, (*SHAD, 140)), (1, (*SAND_L, 0))])
    A.paste_c(img, ring, cx, cy)
    ss = SS(W, H, s=2)
    # espiral (rastro) de ré
    pts = []
    for v in np.linspace(0, 0.6 + u * 2.6, 120):
        r = R * (1 - v / 3.6)
        pts.append((cx + r * math.cos(v * 2 * math.pi * 0.9), cy + r * math.sin(v * 2 * math.pi * 0.9)))
    if len(pts) > 2:
        ss.line(pts, (255, 236, 200, 170), 10)
    # a larva: anda de ré (cabeça para fora)
    v = 0.6 + u * 2.6
    r = R * (1 - v / 3.6)
    a = v * 2 * math.pi * 0.9
    lx, ly = cx + r * math.cos(a), cy + r * math.sin(a)
    tang = math.degrees(a) + 90
    larva_top(ss, lx, ly, 230, t=lt, rot=tang + 90 + 180, jaw=0.3, walk=1.0)
    # areia voando para fora (arremessada pela cabeça)
    rng = np.random.default_rng(int(lt * 30) % 7)
    for k in range(14):
        ph = (lt * 2.6 + k / 14.0) % 1
        aa = a + rng.uniform(-0.4, 0.4)
        d0 = r + 40; d1 = r + 260 + 180 * rng.uniform()
        dd = lerp(d0, d1, ph)
        hh = 120 * math.sin(ph * math.pi)
        ss.circle(cx + dd * math.cos(aa), cy + dd * math.sin(aa) - hh, 9, fill=(*GRAIN[k % 4], int(255 * (1 - ph * 0.6))), ink=(*INK, 120), w=2)
    if f > 0:
        A.arrow(ss, 860, 1560, lerp(860, 700, f), lerp(1560, 1340, f), (255, 222, 40), w=26)
        ss.text((820, 1640), "FUNIL", 64, "anton", fill=(255, 222, 40, int(255 * f)), stroke=6, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.1 + 0.04 * u, cy=1000)


# ======================================================================= corte da areia (cone)
def section_bg(key="sec", top=TOP, depth=BOT - TOP, half=HALF, cx=W / 2):
    """corte lateral: superfície em y=top, cone com fundo em y=top+depth e borda em ±half."""
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.45, SKY1), (1, SKY1)])
        ss = SS(W, H, s=2)
        # beiral escuro no alto (sombra da casa)
        ss.poly([(-20, -20), (W + 20, -20), (W + 20, 120), (-20, 260)], fill=(110, 86, 120))
        ss.rect(-20, -20, W + 20, 40, fill=(80, 60, 90))
        # camadas de areia
        bot = top + depth
        for k, c in enumerate(LAY):
            y0 = top + k * (H - top) / len(LAY)
            ss.rect(0, y0, W, H, fill=c)
        # cone (ar) cortado na areia
        ss.poly([(cx - half, top), (cx + half, top), (cx, bot), ], fill=(*SKY1, 255))
        # parede do cone com faixa de areia solta
        for sg in (-1, 1):
            ss.poly([(cx + sg * half, top), (cx, bot), (cx + sg * 30, bot - 4), (cx + sg * (half + 60), top + 4)], fill=(*SAND_L, 255))
            ss.line([(cx + sg * half, top), (cx, bot)], (*SAND_D, 255), 6)
        ss.line([(0, top), (cx - half, top)], (*SAND_D, 255), 6)
        ss.line([(cx + half, top), (W, top)], (*SAND_D, 255), 6)
        rng = np.random.default_rng(9)
        for i in range(900):
            px, py = rng.uniform(0, W), rng.uniform(top, H)
            # fora do cone
            if py < bot and abs(px - cx) < half * (1 - (py - top) / depth) + 10: continue
            ss.circle(px, py, rng.uniform(2, 6), fill=(*GRAIN[rng.integers(0, 4)], int(rng.uniform(100, 220))))
        # pedrinhas e um graveto na superfície
        for (px, r) in [(80, 26), (150, 16), (960, 22), (1030, 30)]:
            ss.oval(px, top - r * 0.5, r * 1.3, r, 0, fill=(180, 150, 150), ink=INK, w=4)
        ss.line([(880, top - 8), (1060, top - 40)], (120, 80, 60), 12)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def larva_side(ss, x, y, s, t=0.0, rot=0.0, flip=1, jaw=0.5, alpha=255, buried=False):
    """larva de lado (cabeça para +x). origem = centro do abdômen."""
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    P = lambda pts: [(x + (px * flip * c - py * sn) * s, y + (px * flip * sn + py * c) * s) for px, py in pts]
    ink = (*INK, alpha); iw = max(2, s * 0.012)
    body = A.spline([(-0.5, 0.02), (-0.4, -0.2), (-0.1, -0.3), (0.2, -0.22), (0.32, -0.08), (0.3, 0.1), (0.0, 0.16), (-0.35, 0.14)], n=10)
    ss.poly(P(body), fill=(*LARVA, alpha), ink=ink, w=iw)
    for k in range(5):
        xx = -0.36 + k * 0.14
        ss.line(P([(xx, -0.24 + abs(xx) * 0.1), (xx + 0.03, 0.12)]), (*LARVA_D, int(alpha * 0.6)), max(1, iw * 0.7))
    for k in range(3):
        lx = 0.14 + k * 0.07
        ss.line(P([(lx, 0.1), (lx + 0.04, 0.22), (lx + 0.1, 0.24)]), ink, max(2, s * 0.025))
    ss.poly(P([(0.3, -0.1), (0.44, -0.12), (0.46, 0.0), (0.3, 0.06)]), fill=(*A.mixc(LARVA, JAW, 0.25), alpha), ink=ink, w=iw)
    ss.poly(P(A.ell_pts(0.4, -0.07, 0.022, 0.022, 0, 10)), fill=(*INK, alpha))
    op = lerp(0, 40, jaw)
    a0 = math.radians(-op)
    pts = []
    for v in np.linspace(0, 1, 12):
        px, py = 0.44 + 0.38 * v, -0.06 - 0.12 * math.sin(v * 2.2)
        dx, dy = px - 0.44, py + 0.06
        pts.append((0.44 + dx * math.cos(a0) - dy * math.sin(a0), -0.06 + dx * math.sin(a0) + dy * math.cos(a0)))
    pts.append((pts[-1][0] - 0.03, pts[-1][1] + 0.08))
    ss.line(P(pts), ink, max(3, s * 0.045))
    ss.line(P(pts), (*JAW, alpha), max(2, s * 0.028))
    for j in (4, 7, 9):
        px, py = pts[j]
        ss.line(P([(px, py), (px - 0.01, py + 0.05)]), ink, max(2, s * 0.018))
    return P


def angle(ctx, lt):
    tg = ctx.wt("grão"); td = ctx.wt("desliza")
    g = clamp01((lt - tg + 0.2) / 0.8); d = ease(clamp01((lt - td + 0.2) / 0.8))
    img = section_bg().copy()
    ss = SS(W, H, s=2)
    cx, top, bot, half = W / 2, TOP, BOT, HALF
    # transferidor no canto esquerdo da parede
    px, py = cx - half + 20, top
    ang = math.degrees(math.atan2(bot - top, half))
    ss.line([(px, py), (px + 340, py)], (255, 255, 255, 230), 8)
    arc = [(px + 260 * math.cos(math.radians(a)), py + 260 * math.sin(math.radians(a))) for a in np.linspace(0, ang * ease(clamp01(lt / 1.2)), 20)]
    if len(arc) > 1: ss.line(arc, (255, 222, 40), 12)
    ss.text((px + 190, py - 120), "LIMITE", 54, "mont-Black", fill=(255, 222, 40), stroke=5, stroke_fill=INK)
    # grãos parados na parede direita; um grão cai do alto e começa a escorrer
    for k in range(9):
        v = 0.1 + k * 0.09
        sx, sy = lerp(cx + half, cx, v), lerp(top, bot, v)
        slide = d * (0.3 + 0.05 * k) * (lt - td + 0.2)
        vv = min(0.98, v + max(0, slide) * 0.25)
        sx, sy = lerp(cx + half, cx, vv), lerp(top, bot, vv)
        ss.circle(sx, sy - 14, 13, fill=GRAIN[k % 4], ink=INK, w=3)
    gy = lerp(500, top - 18, ease(g))
    ss.circle(cx + half - 30, gy, 18, fill=(255, 222, 40), ink=INK, w=4)
    if d > 0:
        for k in range(6):
            yy = lerp(top + 60, bot - 60, k / 5)
            xx = cx + half * (1 - (yy - top) / (bot - top)) + 40
            A.arrow(ss, xx + 30, yy - 50, xx - 20, yy + 20, (255, 255, 255, int(220 * d)), w=14)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.35), zoom=1.04 + 0.04 * ease(clamp01(lt / ctx.dur)), cy=1100)


# ======================================================================= cena 4: enterrada no fundo
def wait(ctx, lt):
    te = ctx.wt("enterro"); tf = ctx.wt("fora")
    e = ease(clamp01((lt - te + 0.2) / 0.9)); f = ease(clamp01((lt - tf + 0.3) / 0.6))
    img = section_bg().copy()
    ss = SS(W, H, s=2)
    cx, bot = W / 2, BOT
    y = lerp(bot - 60, bot + 160, e)
    larva_side(ss, cx - 40, y, 360, t=lt, rot=-28, flip=1, jaw=0.5 + 0.5 * f + 0.1 * math.sin(lt * 4))
    img.alpha_composite(ss.get())
    # a areia por cima (enterrando): repinta a camada abaixo do fundo do cone com transparência
    if e > 0:
        cover = section_bg().crop((0, bot - 10, W, H))
        mask = Image.new("L", (W, H - bot + 10), 0)
        ms = SS(W, H - bot + 10, s=1)
        ms.rect(0, 0, W, H, fill=(255, 255, 255, int(255 * 0.8 * e)))
        img.alpha_composite(Image.composite(cover, Image.new("RGBA", cover.size, (0, 0, 0, 0)), ms.get().split()[3]), (0, bot - 10))
        s2 = SS(W, H, s=2)
        larva_side(s2, cx - 40, y, 360, t=lt, rot=-28, flip=1, jaw=0.5 + 0.5 * f, alpha=int(90 * e))
        img.alpha_composite(s2.get())
        # as mandíbulas por cima da areia
        s3 = SS(W, H, s=2)
        P = larva_side(SS(8, 8, s=1), cx - 40, y, 360, rot=-28)
        hx, hy = P([(0.6, -0.12)])[0]
        jaw = 0.5 + 0.5 * f + 0.1 * math.sin(lt * 4)
        for sg in (-1, 1):
            a = math.radians(-90 + sg * lerp(10, 34, jaw))
            pts = [(cx + sg * 14 + 150 * v * math.cos(a) - sg * 40 * math.sin(v * 3) * (1 - v), bot - 6 + 150 * v * math.sin(a)) for v in np.linspace(0, 1, 10)]
            pts.append((pts[-1][0] - sg * 30, pts[-1][1] + 10))
            s3.line(pts, INK, 20); s3.line(pts, JAW, 12)
        img.alpha_composite(s3.get())
    s4 = SS(W, H, s=2)
    if f > 0:
        A.arrow(s4, 820, 1180, lerp(820, 640, f), lerp(1180, 1330, f), (255, 222, 40), w=26)
    img.alpha_composite(s4.get())
    return A.cam(A.vignette(img, 0.38), zoom=1.12 + 0.06 * e, cy=1300)


# ======================================================================= cena 5: Visão do Bicho (passos pela areia)
def vision(ctx, lt):
    tp = ctx.wt("passos"); ta = ctx.wt("areia")
    p = clamp01((lt - tp + 0.4) / 1.0); a = ease(clamp01((lt - ta + 0.3) / 0.6))
    base = cached("vis_base", lambda: funnel_bg().filter(ImageFilter.GaussianBlur(30)))
    arr = np.asarray(base.convert("RGB"), np.float32)
    gr = arr.mean(axis=2, keepdims=True)
    arr = (arr * 0.25 + gr * 0.75) * np.array([0.62, 0.5, 0.42]) * 0.75
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    ss = SS(W, H, s=2)
    # passos (pontinhos) no alto à esquerda e ondas saindo deles
    src = [(250 + 60 * k, 420 + 40 * k) for k in range(6)]
    for k, (sx, sy) in enumerate(src):
        t0 = k * 0.45
        if lt < t0 - 0.6: continue
        ss.circle(sx, sy, 12, fill=(255, 240, 210, 220))
        for j in range(3):
            age = lt - t0 - j * 0.35
            if age < 0 or age > 2.4: continue
            r = 60 + age * 520
            al = int(200 * (1 - age / 2.4) * (0.5 + 0.5 * p))
            ss.ellipse(sx, sy, r, r * 0.9, ink=(255, 236, 190, al), w=8)
    if a > 0:
        A.arrow(ss, 300, 520, lerp(300, 500, a), lerp(520, 1250, a), (255, 222, 40), w=30)
        ss.text((720, 820), "ELA ESTÁ ALI", 56, "mont-Black", fill=(255, 236, 120, int(255 * a)), stroke=5, stroke_fill=INK)
    # mandíbulas na borda de baixo (POV)
    for sg in (-1, 1):
        pts = [(540 + sg * (120 + 260 * math.sin(v * 1.6)), H + 40 - 620 * v) for v in np.linspace(0, 1, 14)]
        pts.append((pts[-1][0] - sg * 90, pts[-1][1] + 30))
        ss.line(pts, INK, 56); ss.line(pts, JAW_D, 38)
        for j in (6, 9, 12):
            px, py = pts[j]
            ss.line([(px, py), (px - sg * 60, py - 10)], INK, 22)
    ss.poly([(-20, H + 20), (-20, 1800), (300, 1760), (540, 1790), (780, 1760), (1100, 1800), (1100, H + 20)], fill=A.mixc(LARVA_D, (0, 0, 0), 0.4), ink=INK, w=8)
    img.alpha_composite(ss.get())
    img = A.cam(img, zoom=1.03, rot=1.5 * math.sin(lt * 1.3))
    return A.vignette(img, 0.6)


# ======================================================================= cena 6: avalanche
def sand(ctx, lt):
    te = ctx.wt("escorrega"); tj = ctx.wt("jogo"); tv = ctx.wt("avalanche")
    s_ = ease(clamp01((lt - te + 0.2) / 1.2)); j = clamp01((lt - tj + 0.1) / 1.2); v = ease(clamp01((lt - tv + 0.2) / 0.6))
    img = section_bg().copy()
    ss = SS(W, H, s=2)
    cx, top, bot, half = W / 2, TOP, BOT, HALF
    # formiga na parede direita, escorregando
    u = lerp(0.25, 0.72, s_) + 0.2 * v
    ax, ay = lerp(cx + half, cx, u), lerp(top, bot, u) - 40
    ant_top(ss, ax, ay, 150, t=lt, rot=-56 + 25 * math.sin(lt * 9), walk=0.3, flail=1.0)
    # avalanche: faixa de grãos descendo
    if v > 0:
        rng = np.random.default_rng(4)
        for k in range(50):
            ph = (lt * 1.2 + rng.uniform()) % 1
            w_ = lerp(0.1, 0.95, ph)
            gx, gy = lerp(cx + half, cx, w_) + rng.uniform(-20, 40), lerp(top, bot, w_) - rng.uniform(5, 40)
            ss.circle(gx, gy, rng.uniform(6, 13), fill=(*GRAIN[k % 4], int(230 * v)))
    # larva no fundo jogando areia com a cabeça
    larva_side(ss, cx - 70, bot + 70, 300, t=lt, rot=-40, jaw=0.9)
    for k in range(12):
        ph = (j * 2.2 + k / 12.0) % 1
        if j <= 0: break
        x0, y0 = cx + 10, bot - 20
        x1 = x0 + 120 + 40 * (k % 4)
        gx = lerp(x0, x1 + 200, ph); gy = y0 - 520 * math.sin(ph * math.pi * 0.8) * (0.6 + 0.1 * (k % 4))
        ss.circle(gx, gy, 11, fill=(*GRAIN[k % 4], 255), ink=(*INK, 150), w=2)
    img.alpha_composite(ss.get())
    shake = 6 * v * math.sin(lt * 40)
    return A.cam(A.vignette(img, 0.38), zoom=1.1 + 0.04 * v, cy=1180, dx=shake, dy=shake * 0.5)


# ======================================================================= cena 7: raio-X (mandíbula = canudo)
def xr_bg(key="xr"):
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (1, XR1)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 60): ss.line([(k, 0), (k, H)], (60, 140, 160, 40), 2)
        for k in range(0, H, 60): ss.line([(0, k), (W, k)], (60, 140, 160, 40), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


def jaws(ctx, lt):
    tc = ctx.wt("canudos"); ti = ctx.wt("Injeto"); td = ctx.wt("dentro")
    c = ease(clamp01((lt - tc + 0.3) / 0.6)); i = clamp01((lt - ti + 0.1) / 1.0); d = clamp01((lt - td + 0.4) / 1.0)
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    # mandíbula grande, diagonal: base embaixo à esquerda, ponta em cima à direita, dentro da formiga
    base = (170, 1500); tip = (820, 640)
    pts = [(lerp(base[0], tip[0], v) - 120 * math.sin(v * math.pi), lerp(base[1], tip[1], v)) for v in np.linspace(0, 1, 30)]
    ss.line(pts, (180, 230, 240, 255), 92)
    ss.line(pts, XR0, 64)
    # formiga (silhueta raio-X) espetada na ponta
    ss.oval(880, 560, 170, 110, -20, fill=(200, 230, 240, 60), ink=(200, 230, 240), w=6)
    ss.oval(700, 600, 70, 60, 0, fill=(200, 230, 240, 60), ink=(200, 230, 240), w=6)
    for k in range(3):
        ss.line([(860 + k * 50, 620), (820 + k * 70, 760)], (200, 230, 240, 200), 6)
        ss.line([(860 + k * 50, 500), (840 + k * 80, 380)], (200, 230, 240, 200), 6)
    # saliva roxa subindo pelo canudo e espalhando
    if i > 0:
        n = int(len(pts) * min(1, i))
        for k in range(0, n, 2):
            ph = (k / len(pts) - lt * 1.6) % 0.2
            ss.circle(pts[k][0] + 8, pts[k][1], 16 + 10 * (ph < 0.1), fill=(*SALIVA, 230))
        if i >= 1:
            ss.oval(880, 560, 110 * min(1, i - 0.6), 70 * min(1, i - 0.6), -20, fill=(*SALIVA, 120))
    # suco âmbar voltando
    if d > 0:
        for k in range(14):
            v = (lt * 0.9 + k / 14.0) % 1
            v = 1 - v
            if v > d * 1.2: continue
            q = pts[min(len(pts) - 1, int(v * (len(pts) - 1)))]
            ss.circle(q[0] - 10, q[1], 20, fill=(*JUICE, 240), ink=(*INK, 150), w=3)
        A.arrow(ss, 560, 1220, 380, 1460, (*JUICE, int(255 * min(1, d * 2))), w=28)
    if c > 0:
        ss.text((640, 1660), "OCA", int(110 * c) + 1, "anton", fill=(255, 222, 40), stroke=7, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.04 * ease(clamp01(lt / ctx.dur)), cy=1000)


# ======================================================================= cena 8: o intestino sem saída
def gut_scene(lt, fill=0.0, xmark=1.0, zoom=1.0):
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    cx, cy, s = 560, 1040, 900
    # contorno da larva (de cima, cabeça para cima), translúcido
    larva_top(ss, cx, cy - 120, s, t=lt, jaw=0.4, alpha=70, eye=False)
    # intestino: da boca até o fim, que termina fechado
    P = P_(cx, cy - 120, s)
    gut = [(0, -0.3), (0, -0.16), (0.05, -0.05), (-0.06, 0.06), (0.06, 0.18), (-0.04, 0.3), (0.0, 0.38)]
    ss.line(P(A.spline(gut, n=8, closed=False)), (120, 255, 200, 230), 26)
    ex, ey = P([(0, 0.4)])[0]
    ss.circle(ex, ey + 10, 70 + 120 * fill, fill=(120, 80, 50, 230), ink=(255, 230, 200), w=6)
    for k in range(int(5 * fill) + 1):
        ss.circle(ex - 30 + 20 * k, ey + 10 + 18 * math.sin(k), 14 + 6 * fill, fill=(90, 56, 34))
    if xmark > 0:
        bx, by = ex, ey + 140 + 120 * fill
        ss.circle(bx, by, 80 * xmark, fill=(255, 255, 255, 240), ink=INK, w=6)
        r = 44 * xmark
        ss.line([(bx - r, by - r), (bx + r, by + r)], (230, 50, 60), 20)
        ss.line([(bx - r, by + r), (bx + r, by - r)], (230, 50, 60), 20)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=zoom, cy=1250)


def anus(ctx, lt):
    ta = ctx.wt("ânus")
    x = A.back(clamp01((lt - ta + 0.15) / 0.45))
    img = gut_scene(lt, fill=0.0, xmark=x, zoom=1.0 + 0.08 * ease(clamp01(lt / ctx.dur)))
    if x > 0.3:
        ss = SS(W, H, s=2)
        ss.text((820, 1560), "FECHADO", 70, "anton", fill=(255, 222, 40), stroke=6, stroke_fill=INK)
        img.alpha_composite(ss.get())
    return img


# ======================================================================= cena 9: 1, 2, 3 anos
def years(ctx, lt):
    t1 = ctx.wt("1"); t2 = ctx.wt("2"); t3 = ctx.wt("anos")
    n = 1 if lt < t2 - 0.1 else (2 if lt < t3 - 0.2 else 3)
    fill = clamp01(lt / ctx.dur)
    img = gut_scene(lt, fill=fill, xmark=0.0, zoom=0.92)
    ss = SS(W, H, s=2)
    # calendário no alto à direita
    x0, y0 = 640, 260
    ss.rrect(x0, y0, x0 + 360, y0 + 380, 26, fill=(250, 244, 230), ink=INK, w=8)
    ss.rrect(x0, y0, x0 + 360, y0 + 110, 26, fill=(230, 70, 70), ink=INK, w=8)
    for k in range(2):
        ss.circle(x0 + 100 + 160 * k, y0, 18, fill=(80, 80, 90), ink=INK, w=4)
    flip = ease(clamp01(((lt - (t2 if n == 2 else t3 if n == 3 else t1)) + 0.25) / 0.25))
    ss.text((x0 + 180, y0 + 58), "ANOS", 54, "mont-Black", fill=(255, 255, 255))
    ss.text((x0 + 180, y0 + 250), str(n), int(200 + 30 * (1 - flip)), "anton", fill=INK)
    img.alpha_composite(ss.get())
    return img


# ======================================================================= cena 10: asas → volta ao funil
def adult(ss, x, y, s, t=0.0, alpha=255):
    P = P_(x, y, s)
    flap = math.sin(t * 22) * 0.12
    for sg in (-1, 1):
        for k, (dy, ln) in enumerate([(-0.05, 0.9), (0.08, 0.8)]):
            wing = A.ell_pts(sg * (0.05 + ln / 2), dy - flap * sg * 0, ln / 2, 0.08, sg * (8 + k * 10) + flap * 60 * sg, 24)
            ss.poly(P(wing), fill=(230, 240, 255, int(alpha * 0.5)), ink=(*INK, alpha), w=4)
    ss.line(P([(0, -0.2), (0, 0.9)]), (*INK, alpha), max(4, s * 0.05))
    ss.line(P([(0, -0.2), (0, 0.9)]), (*LARVA_D, alpha), max(2, s * 0.03))
    ss.poly(P(A.ell_pts(0, -0.18, 0.06, 0.06, 0, 14)), fill=(*LARVA_D, alpha), ink=(*INK, alpha), w=3)
    for sg in (-1, 1):
        ss.line(P([(sg * 0.02, -0.22), (sg * 0.1, -0.45)]), (*INK, alpha), 4)
        ss.circle(*P([(sg * 0.1, -0.46)])[0], 7, fill=(*INK, alpha))


def loop(ctx, lt):
    tw = ctx.wt("asas")
    w = ease(clamp01((lt - tw + 0.2) / 0.8))
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.62) / (ctx.dur * 0.34)))
    base = hook_frame(tr)
    if k >= 1:
        return A.cam(base, zoom=1.06 + 0.02 * math.sin(tr * 0.9), rot=3 * math.sin(tr * 0.5), cy=1060)
    img = section_bg("sec_loop", top=1300, depth=330).copy()
    ss = SS(W, H, s=2)
    # casulo de areia aberto
    ss.circle(540, 1300, 90, fill=(214, 170, 130), ink=INK, w=6)
    ss.circle(540, 1280, 50, fill=(120, 90, 80))
    yy = lerp(1240, 520, w)
    adult(ss, 540 + 60 * math.sin(lt * 2) * w, yy, 520, t=lt)
    img.alpha_composite(ss.get())
    img = A.vignette(img, 0.38)
    z = lerp(1.03, 1.06 + 0.02 * math.sin(tr * 0.9), k)
    out = Image.blend(img, base, k)
    return A.cam(out, zoom=z, cy=1060)


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_bugs=False)
    img.alpha_composite(A.rgrad(560, [(0, (255, 236, 200, 120)), (1, (255, 236, 200, 0))]), (540 - 560, 1060 - 560))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 620)
    ww, hh = int(s * 1.0), int(s * 1.45)
    ss = SS(ww, hh, s=2)
    larva_top(ss, ww / 2, hh * 0.6, s, t=0.0, jaw=0.85)
    return ss.get()
