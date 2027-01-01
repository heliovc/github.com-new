"""Dia 40A — "E se você fosse um cavalo-marinho?" (formato CURTO; paleta: prado de capim-marinho com água verde-jade no
alto → azul-petróleo → ameixa no fundo, raios de luz creme, capim verde-oliva e lima, areia bege-rosada; cavalo-marinho
amarelo-manga com anéis ocre, pintas brancas e olho de íris castanha; fêmea coral; raio-X ameixa com ovos laranja, vasos
vermelhos e oxigênio verde (ar/água); Visão do Bicho em dois "olhos" recortados, um para cima e outro para baixo).

Cenas: hook (o cavalo-marinho em pé, agarrado no capim pelo rabo, a barbatana das costas vibrando), fin (close na
barbatana com fantasmas do movimento e a água empurrada em verde), slow (um peixe passa voando e o cavalo-marinho quase
não sai do lugar; velocímetro quase no zero), grip (close do rabo enrolado no capim contra a correnteza verde), eyes
(a cabeça de perfil e dois olhos gigantes girando cada um para um lado), vision (POV em dois olhos: em cima o predador
chegando, embaixo o camarãozinho na mira), dad (a fêmea coral e o macho com a bolsa acendendo), pouch (a fêmea passa os
ovos laranja para a bolsa dele), care (raio-X da bolsa: ovos virando embriões, vasos vermelhos e oxigênio verde),
birth (o pai solta nuvens de filhotes que enchem a tela), loop (os filhotes sobem e volta o quadro do gancho).
Fatos: Ashley-Ross 2002 (J. Exp. Biol.); Animal Diversity Web (Hippocampus); The Conversation / Project Seahorse.
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

WAT0 = (74, 196, 170); WAT1 = (30, 112, 128); WAT2 = (62, 40, 92); RAY = (255, 246, 214)
SAND = (222, 196, 166); SAND_D = (170, 136, 130)
GR0 = (112, 162, 58); GR1 = (70, 122, 52); GR2 = (170, 204, 80); GR_F = (48, 96, 80)
MANGO = (252, 190, 44); MANGO_D = (206, 130, 24); MANGO_L = (255, 228, 120); POUCH = (255, 232, 150)
CORAL = (244, 120, 104); CORAL_D = (196, 74, 70); CORAL_L = (255, 178, 150)
IRIS = (92, 54, 30); EYEW = (252, 246, 226); WHITE = (255, 255, 255)
XR0 = (36, 12, 44); XR1 = (84, 30, 84); EGG = (255, 150, 50); VES = (230, 60, 70); OXY = (120, 240, 150)
FISH = (150, 184, 214); FISH_D = (84, 110, 146); PRED = (46, 58, 78); PREY = (255, 150, 170)
HX, HY, HS = 470, 1120, 900      # cavalo-marinho do gancho
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def P_(x, y, s, rot=0.0, flip=1):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(x + (flip * px * c - py * sn) * s, y + (flip * px * sn + py * c) * s) for px, py in pts]


# ======================================================================= o cavalo-marinho (de perfil, focinho para +x)
BODY = [(0.30, -0.70, 0.028, 0), (0.12, -0.742, 0.032, 0), (0.05, -0.765, 0.062, 0), (0.0, -0.78, 0.092, 0),
        (-0.035, -0.70, 0.078, 1), (-0.045, -0.60, 0.10, 1), (-0.02, -0.48, 0.13, 1), (0.02, -0.36, 0.145, 1),
        (0.03, -0.25, 0.125, 1), (0.01, -0.15, 0.09, 1), (-0.01, -0.06, 0.065, 1), (-0.02, 0.02, 0.05, 1)]


def centerline(curl=1.0):
    pts = list(BODY)
    cx, cy = 0.08, 0.10
    n = 18
    for i in range(n + 1):
        u = i / n
        th = math.pi - u * 2 * math.pi * 0.85 * curl
        rho = 0.10 * (1 - 0.62 * u * curl)
        pts.append((cx + rho * math.cos(th), cy + rho * math.sin(th), 0.046 * (1 - u) + 0.013, 1))
    out = []
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); r = max(0.012, min(a[2], b[2]))
        k = max(1, int(L / (r * 0.5)))
        for i in range(k):
            u = i / k
            out.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), a[3] and b[3]))
    out.append(pts[-1])
    return out


_CL = {}


def cl(curl):
    k = round(curl, 2)
    if k not in _CL: _CL[k] = centerline(k)
    return _CL[k]


def dorsal(ss, P, t, s, alpha=255, amp=1.0, col=(255, 236, 170)):
    """barbatana das costas: leque translúcido com borda ondulando rápido (~35 batidas/s)."""
    base = [(-0.10, -0.47), (-0.115, -0.40), (-0.125, -0.33), (-0.12, -0.26)]
    outer = []
    for k in range(9):
        u = k / 8
        y = lerp(-0.47, -0.25, u)
        w = 0.11 * math.sin(math.pi * (0.15 + 0.8 * u)) + 0.02
        x = -0.12 - w - 0.022 * amp * math.sin(t * 61 + u * 7.0)
        outer.append((x, y))
    pts = base + outer[::-1]
    ss.poly(P(pts), fill=(*col, int(alpha * 0.82)), ink=(*INK, int(alpha * 0.8)), w=max(2, s * 0.004))
    for k in range(1, 8, 2):
        b = (lerp(-0.105, -0.122, k / 8), lerp(-0.47, -0.26, k / 8))
        ss.line(P([b, outer[k]]), (*MANGO_D, int(alpha * 0.7)), max(2, s * 0.003))


def horse(ss, x, y, s, t=0.0, flip=1, rot=0.0, col=MANGO, dark=MANGO_D, light=MANGO_L, pouch=0.0, male=True,
          eye_dir=(0.6, 0.0), eye_s=1.0, curl=1.0, fin=1.0):
    """(x, y) = base do rabo; cabeça em ~(0, -0.78); altura total ~1.1 s."""
    P = P_(x, y, s, rot, flip)
    iw = max(2.5, s * 0.007)
    dorsal(ss, P, t, s, amp=fin)
    # peitoral atrás da cabeça
    pf = [(-0.07, -0.69), (-0.13 - 0.01 * math.sin(t * 40), -0.72), (-0.135 - 0.01 * math.sin(t * 40 + 1), -0.65), (-0.08, -0.64)]
    ss.poly(P(pf), fill=(255, 240, 200, 150), ink=(*INK, 190), w=max(2, s * 0.003))
    pts = cl(curl)
    Q = [(P([(px, py)])[0], r * s, ring) for px, py, r, ring in pts]
    for (qx, qy), r, _ in Q: ss.circle(qx, qy, r + iw, fill=INK)
    for (qx, qy), r, _ in Q: ss.circle(qx, qy, r, fill=col)
    # sombra nas costas e brilho na frente
    for i, (px, py, r, ring) in enumerate(pts):
        if i % 2: continue
        bx, by = P([(px - 0.45 * r, py)])[0]
        ss.circle(bx, by, r * s * 0.42, fill=A.mixc(col, dark, 0.55))
    for i, (px, py, r, ring) in enumerate(pts):
        if i % 2: continue
        lx, ly = P([(px + 0.38 * r, py - 0.1 * r)])[0]
        ss.circle(lx, ly, r * s * 0.3, fill=light)
    # anéis do corpo
    acc = 0.0
    for i in range(1, len(pts)):
        px, py, r, ring = pts[i]
        acc += math.hypot(px - pts[i - 1][0], py - pts[i - 1][1])
        if ring and acc > 0.045:
            acc = 0.0
            tx, ty = px - pts[i - 1][0], py - pts[i - 1][1]
            L = math.hypot(tx, ty) or 1; nx, ny = -ty / L, tx / L
            ss.line(P([(px + nx * r * 0.92, py + ny * r * 0.92), (px - nx * r * 0.92, py - ny * r * 0.92)]), dark, max(2, s * 0.007))
    # bolsa (só o macho)
    if male:
        g = 1 + 0.5 * pouch
        ss.poly(P(A.ell_pts(0.075 + 0.02 * pouch, -0.24, 0.07 * g, 0.095 * (1 + 0.3 * pouch), -8, 30)), fill=POUCH, ink=INK, w=iw)
        ss.line(P([(0.11 + 0.03 * pouch, -0.17), (0.125 + 0.03 * pouch, -0.145)]), dark, max(2, s * 0.008))
    # pintas
    for (sx, sy, rr, c) in [(0.0, -0.52, 0.012, WHITE), (-0.03, -0.42, 0.01, WHITE), (0.05, -0.33, 0.009, WHITE),
                            (-0.02, -0.30, 0.008, INK), (0.03, -0.46, 0.008, INK), (-0.01, -0.62, 0.01, WHITE),
                            (0.02, -0.12, 0.008, WHITE), (-0.06, -0.55, 0.007, INK)]:
        ss.circle(*P([(sx, sy)])[0], rr * s, fill=c)
    # coroa
    cr = [(-0.06, -0.85), (-0.05, -0.905), (-0.025, -0.86), (-0.005, -0.915), (0.015, -0.862), (0.035, -0.895), (0.04, -0.84)]
    ss.poly(P(cr), fill=col, ink=INK, w=iw)
    # boca
    ss.circle(*P([(0.305, -0.70)])[0], s * 0.02, fill=dark, ink=INK, w=max(2, s * 0.004))
    # olho
    ex, ey = P([(0.005, -0.79)])[0]
    r = s * 0.036 * eye_s
    for k in range(8):
        a = k * math.pi / 4
        ss.line([(ex + r * 1.1 * math.cos(a), ey + r * 1.1 * math.sin(a)), (ex + r * 1.55 * math.cos(a), ey + r * 1.55 * math.sin(a))], dark, max(2, s * 0.005))
    ss.circle(ex, ey, r * 1.12, fill=INK)
    ss.circle(ex, ey, r, fill=EYEW)
    dx, dy = eye_dir[0] * flip, eye_dir[1]
    ss.circle(ex + dx * r * 0.35, ey + dy * r * 0.35, r * 0.62, fill=IRIS)
    ss.circle(ex + dx * r * 0.42, ey + dy * r * 0.42, r * 0.34, fill=INK)
    ss.circle(ex + dx * r * 0.2 - r * 0.22, ey + dy * r * 0.2 - r * 0.28, r * 0.2, fill=WHITE)
    return P


def female(ss, x, y, s, t=0.0, flip=1, rot=0.0, **k):
    return horse(ss, x, y, s, t=t, flip=flip, rot=rot, col=CORAL, dark=CORAL_D, light=CORAL_L, male=False, **k)


# ======================================================================= cenário
def meadow_bg(key="meadow"):
    def mk():
        im = A.vgrad(W, H, [(0, WAT0), (0.5, WAT1), (1, WAT2)])
        ss = SS(W, H, s=1)
        for k in range(6):  # raios de luz
            x0 = -100 + k * 240
            ss.poly([(x0, -20), (x0 + 110, -20), (x0 + 380, H), (x0 + 200, H)], fill=(*RAY, 34))
        rng = np.random.default_rng(40)
        for k in range(38):  # capim ao fundo
            x = rng.uniform(-40, W + 40); h = rng.uniform(500, 1000); w = rng.uniform(18, 34)
            c = A.mixc(GR_F, WAT1, 0.45)
            ss.poly([(x - w / 2, H), (x + w / 2, H), (x + w * 0.2 + 30, H - h), (x - w * 0.2 + 30, H - h)], fill=(*c, 255))
        # areia
        ss.poly([(-20, 1680), (300, 1650), (700, 1690), (1100, 1655), (1100, H + 20), (-20, H + 20)], fill=(*SAND, 255))
        for k in range(60):
            ss.circle(rng.uniform(0, W), rng.uniform(1700, H), rng.uniform(3, 8), fill=(*SAND_D, 255))
        im.alpha_composite(ss.get())
        im = im.filter(ImageFilter.GaussianBlur(10))
        return im
    return cached(key, mk)


def blade(ss, x0, y0, h, t, ph, col, w, amp=40.0, lean=0.0):
    L, R = [], []
    n = 12
    for i in range(n + 1):
        u = i / n
        sway = (amp * math.sin(t * 1.3 + ph) + lean) * u * u
        x = x0 + sway; y = y0 - h * u
        ww = w * (1 - 0.7 * u) / 2
        L.append((x - ww, y)); R.append((x + ww, y))
    ss.poly(L + R[::-1], fill=col, ink=INK, w=3)


def fg_grass(ss, t, seed=1, n=9, lean=0.0):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = rng.uniform(-30, W + 30)
        blade(ss, x, H + 30, rng.uniform(420, 820), t, rng.uniform(0, 6), [GR0, GR1, GR2][k % 3], rng.uniform(34, 52), lean=lean)


def particles(ss, t, n=40, seed=5, col=(255, 250, 230), up=False):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x0 = rng.uniform(0, W); y0 = rng.uniform(0, H); v = rng.uniform(20, 60)
        y = (y0 + (-v if up else v * 0.5) * t) % H
        x = x0 + 14 * math.sin(t * 0.8 + k)
        ss.circle(x, y, rng.uniform(2, 5), fill=(*col, int(rng.uniform(90, 190))))


def bubbles(ss, t, x, y, n=6, seed=2):
    rng = np.random.default_rng(seed)
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1.0
        bx = x + 18 * math.sin(ph * 9 + k) + rng.uniform(-10, 10)
        by = y - ph * 520
        r = 6 + 10 * ph
        ss.circle(bx, by, r, ink=(255, 255, 255, int(220 * (1 - ph))), w=3)


def hook_frame(t, with_horse=True):
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, t)
    bob = 14 * math.sin(t * 1.6)
    tx = HX + 0.08 * HS
    blade(ss, tx, H + 40, 1300, t, 0.4, GR1, 64, amp=12)
    if with_horse:
        horse(ss, HX, HY + bob, HS, t=t, rot=2.5 * math.sin(t * 1.3), pouch=0.15, eye_dir=(0.7, 0.2 * math.sin(t)))
        bubbles(ss, t, HX + 0.32 * HS, HY - 0.72 * HS)
    fg_grass(ss, t, seed=11, n=6)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.36)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.04 + 0.01 * math.sin(lt * 0.9), rot=0.4 * math.sin(lt * 0.7), cy=900)


# ======================================================================= cena 2: close na barbatana
def fin(ctx, lt):
    t35 = ctx.wt("35")
    k = ease(clamp01((lt - t35 + 0.3) / 0.5))
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, lt, n=26, seed=8)
    s = 2200
    x, y = 560 + 0.2 * s, 900 + 0.36 * s
    P = P_(x, y, s)
    # fantasmas da barbatana (o movimento rápido)
    for j in (3, 2, 1):
        dorsal(ss, P, lt - j * 0.011, s, alpha=int(70 / j), amp=1.6)
    horse(ss, x, y, s, t=lt, fin=1.6)
    # água empurrada (verde = água)
    for j in range(5):
        ph = (lt * 1.6 + j / 5) % 1.0
        yy = 640 + j * 70
        x0 = 300 - ph * 280
        ss.line([(x0, yy), (x0 - 120, yy + 10 * math.sin(ph * 6))], (*OXY, int(230 * (1 - ph))), 14)
    # arcos de vibração
    for j in range(3):
        rr = 90 + j * 46 + 18 * math.sin(lt * 50 + j)
        pts = [(260 + rr * math.cos(a), 760 + rr * math.sin(a)) for a in np.linspace(2.3, 4.0, 10)]
        ss.line(pts, (255, 255, 255, int(200 * (0.5 + 0.5 * k))), 8)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.0 + 0.05 * ease(clamp01(lt / ctx.dur)), dx=3 * math.sin(lt * 57), cx=480, cy=820)


# ======================================================================= cena 3: um dos mais lentos
def fish(ss, x, y, s, col=FISH, dark=FISH_D, flip=1, t=0.0):
    P = P_(x, y, s, 0, flip)
    wag = 0.08 * math.sin(t * 14)
    ss.poly(P([(-0.45, 0), (-0.75, -0.25 + wag), (-0.7, 0), (-0.75, 0.25 + wag)]), fill=dark, ink=INK, w=4)
    ss.poly(P(A.ell_pts(0, 0, 0.5, 0.22, 0, 36)), fill=col, ink=INK, w=5)
    ss.poly(P([(-0.1, -0.2), (0.15, -0.34), (0.2, -0.18)]), fill=dark, ink=INK, w=4)
    ss.line(P([(-0.3, 0.02), (0.25, 0.04)]), (255, 255, 255), max(2, s * 0.02))
    ex, ey = P([(0.32, -0.05)])[0]
    ss.circle(ex, ey, s * 0.06, fill=WHITE, ink=INK, w=3)
    ss.circle(ex + flip * s * 0.015, ey, s * 0.032, fill=INK)


def slow(ctx, lt):
    tl = ctx.wt("lentos")
    k = ease(clamp01((lt - tl + 0.3) / 0.5))
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, lt, n=30, seed=9)
    # o peixe passa voando (2 vezes)
    for j, (yy, ph) in enumerate([(700, 0.0), (1380, 0.55)]):
        u = ((lt / 1.6) + ph) % 1.0
        fx = lerp(-300, W + 300, u)
        for q in range(6):
            ss.line([(fx - 200 - q * 50, yy - 40 + q * 16), (fx - 420 - q * 60, yy - 40 + q * 16)], (255, 255, 255, 150), 6)
        fish(ss, fx, yy, 300, t=lt)
    # o cavalo-marinho quase parado
    hx = 380 + 30 * ease(clamp01(lt / ctx.dur))
    horse(ss, hx, 1320, 560, t=lt, rot=4 * math.sin(lt * 1.2), pouch=0.15, eye_dir=(0.5, -0.4))
    # velocímetro quase no zero
    gx, gy, R = 800, 470, 150
    ss.circle(gx, gy, R + 10, fill=(255, 255, 255, 235), ink=INK, w=7)
    for q in range(11):
        a = math.radians(200 + q * 14)
        ss.line([(gx + R * 0.78 * math.cos(a), gy + R * 0.78 * math.sin(a)), (gx + R * 0.95 * math.cos(a), gy + R * 0.95 * math.sin(a))], INK, 5)
    a = math.radians(200 + 4 + 3 * math.sin(lt * 5) + 6 * (1 - k))
    ss.line([(gx, gy), (gx + R * 0.8 * math.cos(a), gy + R * 0.8 * math.sin(a))], CORAL_D, 12)
    ss.circle(gx, gy, 18, fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.36), zoom=1.03, cy=960)


# ======================================================================= cena 4: o rabo segura no capim
def grip(ctx, lt):
    tr = ctx.wt("rabo")
    r = A.back(clamp01((lt - tr + 0.2) / 0.5))
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    s = 1500
    cx, cy = 560, 1000
    x, y = cx - 0.08 * s, cy - 0.10 * s
    blade(ss, cx, H + 40, 2400, lt, 0.2, GR1, 96, amp=8)
    # correnteza (verde = água)
    for j in range(7):
        ph = (lt * 0.9 + j / 7) % 1.0
        yy = 300 + j * 220
        x0 = lerp(-200, W + 100, ph)
        A.arrow(ss, x0, yy, x0 + 220, yy, OXY, w=22)
    fg_grass(ss, lt, seed=21, n=4, lean=60)
    horse(ss, x, y, s, t=lt, rot=-3 + 3 * math.sin(lt * 2.2), pouch=0.15, curl=1.0)
    if r > 0:
        ss.circle(cx, cy, 230 * r, ink=(255, 255, 255, 240), w=16)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.03 * ease(clamp01(lt / ctx.dur)), cy=1000)


# ======================================================================= cena 5: olhos que giram separados
def big_eye(ss, x, y, r, d):
    ss.circle(x, y, r * 1.18, fill=MANGO, ink=INK, w=8)
    for k in range(12):
        a = k * math.pi / 6
        ss.line([(x + r * 1.02 * math.cos(a), y + r * 1.02 * math.sin(a)), (x + r * 1.16 * math.cos(a), y + r * 1.16 * math.sin(a))], MANGO_D, 7)
    ss.circle(x, y, r, fill=EYEW, ink=INK, w=6)
    ss.circle(x + d[0] * r * 0.38, y + d[1] * r * 0.38, r * 0.6, fill=IRIS)
    ss.circle(x + d[0] * r * 0.45, y + d[1] * r * 0.45, r * 0.32, fill=INK)
    ss.circle(x + d[0] * r * 0.2 - r * 0.22, y + d[1] * r * 0.2 - r * 0.25, r * 0.16, fill=WHITE)


def eyes(ctx, lt):
    tg = ctx.wt("gira")
    g = ease(clamp01((lt - tg + 0.2) / 0.5))
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, lt, n=24, seed=12)
    s = 2200
    horse(ss, 380, 1340 + 0.78 * s, s, t=lt, eye_dir=(0.6 * math.cos(lt * 2.1), 0.6 * math.sin(lt * 2.1)))
    a1 = lt * 2.6 * g; a2 = -lt * 1.7 * g + 1.4
    d1 = (0.85 * math.cos(a1), 0.85 * math.sin(a1)); d2 = (0.85 * math.cos(a2), 0.85 * math.sin(a2))
    sc = A.back(clamp01((lt - 0.1) / 0.5))
    if sc > 0:
        for (ex, ey, d) in ((300, 650, d1), (780, 650, d2)):
            big_eye(ss, ex, ey, 160 * sc, d)
            A.arrow(ss, ex + d[0] * 180 * sc, ey + d[1] * 180 * sc, ex + d[0] * 300 * sc, ey + d[1] * 300 * sc, WHITE, w=18)
        ss.text((300, 880), "ESQUERDO", 46, "mont-Black", fill=WHITE, stroke=5, stroke_fill=INK)
        ss.text((780, 880), "DIREITO", 46, "mont-Black", fill=WHITE, stroke=5, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02, cy=900)


# ======================================================================= cena 6: Visão do Bicho (um olho para cada lado)
def vision(ctx, lt):
    tc = ctx.wt("comer")
    c = ease(clamp01((lt - tc + 0.6) / 0.8))
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    top = A.vgrad(W, H // 2, [(0, (120, 200, 230)), (1, (40, 100, 140))])
    bot = A.vgrad(W, H // 2, [(0, (60, 140, 110)), (1, (30, 80, 70))])
    st = SS(W, H // 2, s=2)
    for k in range(5):
        x0 = -80 + k * 260
        st.poly([(x0, 0), (x0 + 90, 0), (x0 + 240, H // 2), (x0 + 120, H // 2)], fill=(*RAY, 40))
    # o predador vindo de cima
    px = lerp(980, 560, ease(clamp01(lt / ctx.dur))); py = 430
    ps = lerp(360, 620, c)
    fish(st, px, py, ps, col=PRED, dark=(30, 38, 52), flip=-1, t=lt)
    rr = 170 + 20 * math.sin(lt * 6)
    st.circle(px - ps * 0.1, py, rr * (ps / 360), ink=(255, 90, 90, 230), w=8)
    top.alpha_composite(st.get())
    sb = SS(W, H // 2, s=2)
    for k in range(9):
        blade(sb, 60 + k * 120, H // 2 + 20, 600, lt, k, [GR0, GR1, GR2][k % 3], 50, amp=20)
    rng = np.random.default_rng(3)
    for k in range(10):
        qx = rng.uniform(80, 1000) + 30 * math.sin(lt * 3 + k); qy = rng.uniform(120, 860) + 20 * math.cos(lt * 4 + k)
        sb.ellipse(qx, qy, 9, 6, fill=(*PREY, 200))
    tx = 540 + 160 * math.sin(lt * 1.7); ty = 480 + 90 * math.sin(lt * 2.9)
    sb.ellipse(tx, ty, 26, 16, fill=PREY, ink=INK, w=3)
    sb.line([(tx + 20, ty - 4), (tx + 60, ty - 30)], INK, 3)
    for rr2 in (70, 110):
        sb.circle(tx, ty, rr2, ink=(255, 255, 255, 220), w=6)
    sb.line([(tx - 140, ty), (tx - 80, ty)], WHITE, 6); sb.line([(tx + 80, ty), (tx + 140, ty)], WHITE, 6)
    bot.alpha_composite(sb.get())
    img.alpha_composite(top, (0, 0)); img.alpha_composite(bot, (0, H // 2))
    # máscara de 2 olhos
    m = Image.new("L", (W, H), 235)
    ms = SS(W, H, s=1, bg=(0, 0, 0, 0))
    ms.ellipse(540, 480, 560, 440, fill=(255, 255, 255, 255))
    ms.ellipse(540, 1440, 560, 440, fill=(255, 255, 255, 255))
    hole = ms.get().split()[3].filter(ImageFilter.GaussianBlur(30))
    m = Image.fromarray(np.clip(np.asarray(m, np.int16) - np.asarray(hole, np.int16), 0, 255).astype(np.uint8))
    dark = Image.new("RGBA", (W, H), (20, 14, 30, 255)); dark.putalpha(m)
    img.alpha_composite(dark)
    ss = SS(W, H, s=2)
    ss.text((540, 960), "OLHO 1   ·   OLHO 2", 46, "mont-Black", fill=WHITE, stroke=5, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.0 + 0.02 * math.sin(lt * 2), cy=960)


# ======================================================================= cena 7: o pai fica grávido
def dad(ctx, lt):
    tg = ctx.wt("grávido"); tp = ctx.wt("pai")
    g = ease(clamp01((lt - tg + 0.3) / 0.7)); p = A.back(clamp01((lt - tp + 0.2) / 0.4))
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, lt, n=30, seed=14)
    fg_grass(ss, lt, seed=31, n=5)
    female(ss, 300, 1380 + 12 * math.sin(lt * 1.5), 620, t=lt, rot=4, eye_dir=(0.8, 0.0))
    P = horse(ss, 800, 1340 + 12 * math.sin(lt * 1.5 + 1), 720, t=lt, flip=-1, rot=-4, pouch=0.15 + 0.6 * g, eye_dir=(0.8, 0.1))
    bx, by = P([(0.09, -0.24)])[0]
    if g > 0:
        ss.circle(bx, by, 80 + 70 * g + 8 * math.sin(lt * 6), ink=(255, 255, 255, int(230 * g)), w=10)
    if p > 0:
        ss.text((860, 560), "PAI", int(120 * p), "anton", fill=MANGO_L, stroke=8, stroke_fill=INK)
        ss.text((300, 620), "MÃE", int(100 * p), "anton", fill=CORAL_L, stroke=8, stroke_fill=INK)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.36), zoom=1.02 + 0.03 * g, cx=700, cy=1000)


# ======================================================================= cena 8: os ovos vão para a bolsa
def pouch(ctx, lt):
    to = ctx.wt("ovos"); tb = ctx.wt("bolsa")
    o = clamp01((lt - to + 0.2) / (ctx.dur * 0.7))
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, lt, n=30, seed=15, up=True)
    rise = -50 * ease(clamp01(lt / ctx.dur))
    Pf = female(ss, 380, 1330 + rise, 680, t=lt, rot=10, eye_dir=(0.8, -0.3))
    Pm = horse(ss, 700, 1330 + rise, 720, t=lt, flip=-1, rot=-10, pouch=0.2 + 0.5 * o, eye_dir=(0.8, -0.3))
    a = Pf([(0.09, -0.2)])[0]; b = Pm([(0.11, -0.2)])[0]
    n = int(36 * o)
    for k in range(n):
        u = ((k / 36) * 1.8 + lt * 0.8) % 1.0
        ex = lerp(a[0], b[0], u); ey = lerp(a[1], b[1], u) - 80 * math.sin(math.pi * u)
        ss.circle(ex, ey, 14, fill=EGG, ink=INK, w=3)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.36), zoom=1.06, cx=540, cy=1050)


# ======================================================================= cena 9: raio-X da bolsa
def xr_bg(key="xr"):
    def mk():
        im = A.vgrad(W, H, [(0, XR0), (1, XR1)])
        ss = SS(W, H, s=1)
        for k in range(0, W, 60): ss.line([(k, 0), (k, H)], (160, 90, 170, 36), 2)
        for k in range(0, H, 60): ss.line([(0, k), (W, k)], (160, 90, 170, 36), 2)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk)


EGGS = [(540 + 300 * math.sqrt(q) * math.cos(q * 2.4 * 17), 1000 + 360 * math.sqrt(q) * math.sin(q * 2.4 * 17)) for q in np.linspace(0.02, 0.92, 34)]


def care(ctx, lt):
    tx = ctx.wt("oxigênio")
    x = ease(clamp01((lt - tx + 0.3) / 0.6))
    grow = ease(clamp01(lt / ctx.dur))
    img = xr_bg().copy()
    ss = SS(W, H, s=2)
    cx, cy = 540, 1000
    ss.ellipse(cx, cy, 420, 500, fill=(255, 180, 200, 50), ink=(255, 200, 220), w=10)
    # vasos de sangue na parede (vermelho)
    for j in range(14):
        a0 = j * 2 * math.pi / 14
        pts = [(cx + (430 - q * 16) * math.cos(a0 + 0.08 * math.sin(q + lt)), cy + (510 - q * 19) * math.sin(a0 + 0.08 * math.sin(q + lt))) for q in range(6)]
        ss.line(pts, VES, 9)
    # oxigênio (verde) indo para os ovos
    if x > 0:
        rng = np.random.default_rng(4)
        for k in range(44):
            a0 = rng.uniform(0, 2 * math.pi); ph = (lt * 0.7 + rng.uniform(0, 1)) % 1.0
            rr = 1 - 0.6 * ph
            ss.circle(cx + 420 * rr * math.cos(a0), cy + 500 * rr * math.sin(a0), 8, fill=(*OXY, int(230 * x * (1 - ph))))
    for i, (ex, ey) in enumerate(EGGS):
        ex += 6 * math.sin(lt * 2 + i); ey += 6 * math.cos(lt * 2 + i)
        ss.circle(ex, ey, 30, fill=EGG, ink=INK, w=4)
        if grow > 0.15:  # embrião: olhinho e rabinho enrolado
            gg = clamp01((grow - 0.15) / 0.6)
            ss.circle(ex + 6, ey - 8, 6 * gg + 1, fill=INK)
            ss.line([(ex - 12 + 10 * math.cos(q), ey + 6 + 10 * math.sin(q)) for q in np.linspace(0, 4 * gg + 0.5, 8)], (120, 60, 20), 4)
    # relógio de semanas
    gx, gy = 880, 330
    ss.circle(gx, gy, 110, fill=(255, 255, 255, 40), ink=(255, 200, 220), w=8)
    arc = [(gx + 90 * math.cos(a), gy + 90 * math.sin(a)) for a in np.linspace(-math.pi / 2, -math.pi / 2 + 2 * math.pi * grow, 30)]
    ss.line(arc, OXY, 18)
    for q in range(4):
        a = -math.pi / 2 + q * math.pi / 2
        ss.circle(gx + 90 * math.cos(a), gy + 90 * math.sin(a), 10, fill=WHITE)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.42), zoom=1.0 + 0.05 * grow, cy=1000)


# ======================================================================= cena 10: o parto
def baby_sprite():
    def mk():
        ss = SS(170, 210, s=2)
        horse(ss, 70, 165, 160, pouch=0.0, eye_s=1.5, male=False)
        return ss.get()
    return cached("baby", mk)


BABIES = [(np.random.default_rng(100 + i).uniform(-1, 1, 4)) for i in range(220)]


def babies(img, t0, lt, ox, oy, n, spread=1.0, up=0.0):
    sp = baby_sprite()
    for i in range(n):
        r = BABIES[i]
        born = t0 + (i / 220) * 2.4
        age = lt - born
        if age < 0: continue
        e = 1 - math.exp(-age * 1.6)
        dx = r[0] * 560 * spread * e + 20 * math.sin(lt * 2 + i)
        dy = -abs(r[1]) * 900 * spread * e - 160 * e + r[2] * 200 * e - up * age * 120
        sc = 0.5 + 0.25 * r[3]
        A.paste_t(img, sp, ox + dx, oy + dy, scale=sc, rot=20 * r[2] + 10 * math.sin(lt * 3 + i))


def birth(ctx, lt):
    tl = ctx.wt("luz"); tm = ctx.wt("mil")
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, lt, n=24, seed=16)
    pulse = max(0.0, math.sin(lt * 7)) if lt > tl - 0.2 else 0.0
    P = horse(ss, 520, 1560, 900, t=lt, rot=-8 + 3 * pulse, pouch=0.8 - 0.25 * pulse, eye_dir=(0.7, -0.2))
    ox, oy = P([(0.14, -0.16)])[0]
    if pulse > 0.3:
        for j in range(6):
            a = -0.8 + j * 0.3
            ss.line([(ox + 40 * math.cos(a), oy + 40 * math.sin(a)), (ox + (80 + 60 * pulse) * math.cos(a), oy + (80 + 60 * pulse) * math.sin(a))], (255, 255, 255, 200), 7)
    img.alpha_composite(ss.get())
    n = int(clamp01((lt - tl + 0.2) / max(0.5, tm - tl + 0.6)) * 220)
    babies(img, tl - 0.2, lt, ox, oy, n)
    return A.cam(A.vignette(img, 0.36), zoom=1.02 + 0.02 * math.sin(lt), cy=1000)


# ======================================================================= cena 11: os filhotes sobem → volta ao gancho
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.45) / (ctx.dur * 0.5)))
    z = A.cam(hook_frame(tr), zoom=1.04 + 0.01 * math.sin(tr * 0.9), rot=0.4 * math.sin(tr * 0.7), cy=900)
    if k >= 1:
        return z
    img = meadow_bg().copy()
    ss = SS(W, H, s=2)
    particles(ss, lt, up=True)
    tx = HX + 0.08 * HS
    blade(ss, tx, H + 40, 1300, lt, 0.4, GR1, 64, amp=12)
    horse(ss, HX, HY, HS, t=lt, rot=2 * math.sin(lt), pouch=0.3 * (1 - lt / ctx.dur) + 0.15, eye_dir=(0.6, -0.5))
    img.alpha_composite(ss.get())
    babies(img, -3.0, lt + 3.0, HX + 0.15 * HS, HY - 0.1 * HS, 60, spread=1.1, up=1.0)
    ss2 = SS(W, H, s=2)
    fg_grass(ss2, lt, seed=11, n=6)
    img.alpha_composite(ss2.get())
    img = A.cam(A.vignette(img, 0.36), zoom=1.04, cy=900)
    return Image.blend(img.convert("RGBA"), z.convert("RGBA"), k)


# ======================================================================= capa
def cover_bg(cv):
    img = hook_frame(0.4, with_horse=False)
    img.alpha_composite(A.rgrad(560, [(0, (255, 246, 210, 120)), (1, (255, 246, 210, 0))]), (540 - 560, 1000 - 560))
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 800)
    ww, hh = int(s * 0.72), int(s * 1.2)
    ss = SS(ww, hh, s=2)
    horse(ss, ww * 0.42, hh * 0.78, s, t=0.3, pouch=0.5, eye_s=1.35, eye_dir=(0.7, 0.0))
    return ss.get()
