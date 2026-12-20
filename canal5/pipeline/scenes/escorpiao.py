"""Dia 28A — "E se você fosse um escorpião no ralo?" (formato CURTO; paleta: quintal à noite, céu berinjela,
ladrilho hidráulico mostarda × vinho, ralo de grade prateada, escorpião amarelo-palha com cauda castanha e ferrão
âmbar; galeria de concreto ardósia com água verde-oliva e calor em vermelho; Visão do Bicho em grafite com rastros de
gosto magenta; maternidade lavanda-creme com filhotes brancos; luz ultravioleta violeta com o escorpião ciano-verde).

Cenas: hook (de cima: o escorpião saindo da grade do ralo no ladrilho, pinças primeiro), situ (corte da cidade à noite:
casas em cima, canos e galeria embaixo, baratas acendendo = bufê), sewer (dentro da galeria: o escorpião na parede,
baratas correndo, água verde e ar quente em vermelho), vision (Visão do Bicho: chão em grafite, rastros de gosto da
barata em magenta, os 2 pentes na borda de baixo acendendo), clone (a mãe; o símbolo de macho riscado; filhotes
brancos sobem nas costas), litter (contador 20, calendário 2×, cópias em fileira), uv (feixe de luz negra varre e o
escorpião acende ciano-verde), loop (o feixe da lanterna da equipe de zoonoses acha o ralo → volta ao início).
Fatos: partenogênese e ninhadas (Butantan; J. Arachnol. 49(2)); galerias e baratas (Unicamp/FCM; SES-SP); péctens =
gosto de contato (Gaffin & Brownell 1997); fluorescência UV da cutícula (Stachel et al. 1999).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

SKY0 = (58, 30, 70); SKY1 = (120, 60, 110)
TILE_Y = (214, 168, 60); TILE_V = (130, 40, 56); TILE_C = (236, 220, 186); GROUT = (70, 50, 50)
STEEL = (196, 204, 214); STEEL_D = (110, 118, 132)
SC = (236, 200, 96); SC_D = (176, 132, 52); SC_T = (130, 84, 40); SC_S = (60, 36, 20); SC_L = (255, 232, 150)
SLATE = (78, 90, 104); SLATE_D = (46, 54, 66); SLATE_L = (112, 126, 140); OLIVE = (110, 130, 60)
ROACH = (120, 64, 30); ROACH_L = (176, 104, 50)
HOT = (240, 70, 50); GREEN = (80, 236, 150)
GRAPH = (30, 30, 36); MAG = (255, 60, 190)
LAV0 = (226, 214, 244); LAV1 = (250, 236, 214); BABY = (252, 250, 244)
UV0 = (14, 4, 30); UVV = (150, 70, 255); GLOW = (90, 255, 220)
GOLD = (255, 210, 50)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


# ======================================================================= escorpião (visto de cima)
def scorpion(ss, x, y, s, t=0.0, ang=0.0, walk=1.0, curl=1.0, claw=0.3, eye=1.0, side=1, col=None, babies=0,
             glow=0.0, eyes=True):
    """origem = carapaça; cabeça para cima (−y local); s ~ meia-largura do corpo.
    curl = quanto a cauda dobra para o lado `side`; claw = abertura das pinças; babies = filhotes nas costas (0..1)."""
    body, dark, tail, sting = col or (SC, SC_D, SC_T, SC_S)
    if glow > 0:
        body = A.mixc(body, GLOW, glow); dark = A.mixc(dark, (40, 200, 170), glow)
        tail = A.mixc(tail, (60, 220, 190), glow); sting = A.mixc(sting, (30, 160, 140), glow)
    ink = A.mixc(INK, (10, 80, 70), glow)

    def P(pts): return A.xf(pts, x, y, s, ang)
    iw = max(2, s * 0.05)
    # pernas: 4 pares
    for k in range(4):
        by = -0.55 + k * 0.28
        for sgn in (-1, 1):
            ph = math.sin(t * 9 * walk + k * 1.6 + (0 if sgn > 0 else math.pi)) * walk
            kx, ky = sgn * (0.95 + 0.05 * k), by - 0.25 + k * 0.12 + 0.12 * ph
            fx, fy = sgn * (1.35 + 0.08 * k), by + 0.05 + k * 0.22 + 0.18 * ph
            pts = [(sgn * 0.4, by), (kx, ky), (fx, fy)]
            ss.line(P(pts), ink, max(3, s * 0.15))
            ss.line(P(pts), dark, max(2, s * 0.1))
    # cauda (metassoma, 5 segmentos + télson), dobrando para o lado
    px, py, a = 0.0, 1.45, math.pi / 2
    segs = []
    for k in range(5):
        L = 0.42 + 0.03 * k
        a -= side * curl * 0.42
        nx, ny = px + math.cos(a) * L, py + math.sin(a) * L
        segs.append(((px, py), (nx, ny), 0.24 - 0.012 * k))
        px, py = nx, ny
    for k, (p0, p1, r) in enumerate(segs):
        c = tail if k == 4 else A.mixc(body, tail, k / 6)
        ss.line(P([p0, p1]), ink, max(3, s * (r * 2 + 0.07)))
        ss.line(P([p0, p1]), c, max(2, s * r * 2))
        cx, cy = P([p1])[0]
        ss.circle(cx, cy, s * r * 0.85, fill=c, ink=ink, w=iw * 0.6)
    # télson: bulbo + ferrão curvo
    a -= side * curl * 0.42
    bx, by2 = px + math.cos(a) * 0.3, py + math.sin(a) * 0.3
    ss.poly(P(A.ell_pts(bx, by2, 0.26, 0.17, rot=math.degrees(a), n=20)), fill=tail, ink=ink, w=iw)
    a2 = a - side * 1.2
    tip = (bx + math.cos(a) * 0.25 + math.cos(a2) * 0.28, by2 + math.sin(a) * 0.25 + math.sin(a2) * 0.28)
    ss.poly(P([(bx + math.cos(a + 1.4) * 0.09, by2 + math.sin(a + 1.4) * 0.09),
               (bx + math.cos(a) * 0.3, by2 + math.sin(a) * 0.3), tip,
               (bx + math.cos(a - 1.4) * 0.09, by2 + math.sin(a - 1.4) * 0.09)]), fill=sting, ink=ink, w=iw * 0.5)
    # pedipalpos com pinças finas
    for sgn in (-1, 1):
        sw = 0.06 * math.sin(t * 2.2 + sgn) * walk
        sh, el, wr = (sgn * 0.3, -0.85), (sgn * (0.95 + sw), -1.25), (sgn * (0.62 + sw), -1.85)
        ss.line(P([sh, el, wr]), ink, max(3, s * 0.2))
        ss.line(P([sh, el, wr]), body, max(2, s * 0.14))
        hx, hy = sgn * (0.55 + sw), -2.05
        ss.poly(P(A.ell_pts(hx, hy, 0.27, 0.36, n=20)), fill=body, ink=ink, w=iw)
        o = 0.04 + 0.16 * claw
        for f in (-1, 1):
            ang_f = -math.pi / 2 + f * o
            fx2, fy2 = hx + f * 0.08 + math.cos(ang_f) * 0.45, hy - 0.15 + math.sin(ang_f) * 0.45
            ss.line(P([(hx + f * 0.08, hy - 0.2), ((hx + f * 0.08 + fx2) / 2 + f * 0.04, (hy - 0.2 + fy2) / 2), (fx2, fy2)]),
                    ink, max(3, s * 0.17))
            ss.line(P([(hx + f * 0.08, hy - 0.2), ((hx + f * 0.08 + fx2) / 2 + f * 0.04, (hy - 0.2 + fy2) / 2), (fx2, fy2)]),
                    body, max(2, s * 0.11))
    # mesossoma (7 segmentos)
    pts = [(-0.48, -0.25), (0.48, -0.25), (0.6, 0.3), (0.52, 1.0), (0.26, 1.5), (-0.26, 1.5), (-0.52, 1.0), (-0.6, 0.3)]
    ss.poly(P(A.spline(pts, n=6)), fill=body, ink=ink, w=iw)
    for k in range(1, 7):
        yy = -0.25 + k * 0.25
        hw = 0.58 - max(0, yy - 0.5) * 0.35
        ss.line(P([(-hw, yy), (hw, yy)]), dark, max(2, s * 0.04))
    ss.line(P([(0, -0.2), (0, 1.4)]), (*dark, 160), max(2, s * 0.05))
    # carapaça
    ss.poly(P([(-0.45, -0.95), (0.45, -0.95), (0.58, -0.22), (-0.58, -0.22)]), fill=A.mixc(body, dark, 0.25), ink=ink, w=iw)
    if babies > 0:
        rng = np.random.default_rng(5)
        n = int(20 * babies)
        for k in range(n):
            bxx, byy = rng.uniform(-0.45, 0.45), rng.uniform(-0.1, 1.25)
            bb = P([(bxx, byy)])[0]
            ss.oval(bb[0], bb[1], s * 0.11, s * 0.17, ang + rng.uniform(-40, 40), fill=BABY, ink=(150, 140, 130), w=max(1, iw * 0.4))
    if eyes:
        for sgn in (-1, 1):
            ex, ey = P([(sgn * 0.16, -0.62)])[0]
            ss.circle(ex, ey, s * 0.17 * eye, fill=(20, 14, 12), ink=ink, w=iw * 0.5)
            gx, gy = P([(sgn * 0.16 - 0.05, -0.68)])[0]
            ss.circle(gx, gy, s * 0.065 * eye, fill=(255, 255, 255))


def roach(ss, x, y, s, t=0.0, ang=0.0, lit=0.0):
    """barata de cima, cabeça para cima"""
    def P(pts): return A.xf(pts, x, y, s, ang)
    col = A.mixc(ROACH, (255, 200, 90), lit)
    for k in range(3):
        for sgn in (-1, 1):
            ph = 0.2 * math.sin(t * 20 + k * 2 + sgn)
            ss.line(P([(sgn * 0.3, -0.2 + k * 0.4), (sgn * 0.9, -0.4 + k * 0.6 + ph), (sgn * 1.1, 0.0 + k * 0.7 + ph)]), INK, max(2, s * 0.09))
    ss.poly(P(A.ell_pts(0, 0.35, 0.5, 0.95, n=24)), fill=col, ink=INK, w=max(1, s * 0.06))
    ss.line(P([(0, -0.3), (0, 1.25)]), A.mixc(ROACH_L, col, 0.5), max(1, s * 0.05))
    ss.poly(P(A.ell_pts(0, -0.55, 0.38, 0.25, n=16)), fill=A.mixc(ROACH_L, col, 0.5), ink=INK, w=max(1, s * 0.05))
    for sgn in (-1, 1):
        ss.line(P([(sgn * 0.1, -0.75), (sgn * 0.6, -1.6), (sgn * 1.1, -2.0)]), INK, max(1, s * 0.05))


# ======================================================================= fundos
def tiles_bg(key="tiles", dark=0.0):
    """quintal à noite visto de cima: ladrilho hidráulico mostarda × vinho, ralo redondo de grade no centro"""
    def mk():
        im = Image.new("RGBA", (W, H), TILE_C)
        ss = SS(W, H, s=1)
        T = 180
        for j in range(-1, H // T + 2):
            for i in range(-1, W // T + 2):
                x0, y0 = i * T - 30, j * T - 10
                ss.rect(x0, y0, x0 + T, y0 + T, fill=TILE_C)
                cx, cy = x0 + T / 2, y0 + T / 2
                ss.poly([(cx, y0 + 14), (x0 + T - 14, cy), (cx, y0 + T - 14), (x0 + 14, cy)], fill=TILE_V if (i + j) % 2 else TILE_Y)
                ss.circle(cx, cy, 26, fill=TILE_Y if (i + j) % 2 else TILE_V)
                for (qx, qy) in ((x0, y0), (x0 + T, y0), (x0, y0 + T), (x0 + T, y0 + T)):
                    ss.circle(qx, qy, 30, fill=TILE_V if (i + j) % 2 else TILE_Y)
                ss.rect(x0, y0, x0 + T, y0 + 4, fill=GROUT); ss.rect(x0, y0, x0 + 4, y0 + T, fill=GROUT)
        im.alpha_composite(ss.get())
        return im
    im = cached(key, mk).copy()
    # luz da noite: azul-violeta, com uma poça de luz quente de uma janela
    night = Image.new("RGBA", (W, H), (40, 20, 70, 150))
    im.alpha_composite(night)
    im.alpha_composite(A.rgrad(900, [(0, (255, 190, 120, 120)), (1, (255, 190, 120, 0))], W, H, 760, 380))
    return im


def drain(ss, x, y, R, open_=0.0):
    """ralo redondo de grade (de cima)"""
    ss.circle(x, y, R * 1.12, fill=STEEL_D, ink=INK, w=6)
    ss.circle(x, y, R, fill=(16, 12, 20))
    ss.circle(x, y, R, ink=STEEL, w=max(4, R * 0.1))
    for k in range(-3, 4):
        yy = y + k * R * 0.26
        hw = math.sqrt(max(0, R * R - (k * R * 0.26) ** 2)) * 0.92
        if hw > 4: ss.line([(x - hw, yy), (x + hw, yy)], STEEL, max(4, R * 0.075))
    ss.circle(x, y, R * 0.12, fill=STEEL, ink=STEEL_D, w=3)


def hook_frame(t):
    img = tiles_bg()
    ss = SS(W, H, s=2)
    drain(ss, 540, 1010, 200)
    # o escorpião saindo da grade, andando para cima e voltando (ciclo suave)
    u = 0.5 + 0.5 * math.sin(t * 0.7)
    scorpion(ss, 540 + 14 * math.sin(t * 1.1), 700 - 40 * u, 120, t=t, ang=4 * math.sin(t * 0.9), walk=1.0,
             curl=0.85 + 0.1 * math.sin(t * 1.3), claw=0.5 + 0.4 * math.sin(t * 3), eye=1.25, side=1)
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.5)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.02 * math.sin(lt * 0.9), dy=6 * math.sin(lt * 1.4), rot=0.4 * math.sin(lt * 0.6))


# ======================================================================= cena 2: corte da cidade
def city_bg(key="city"):
    def mk():
        im = A.vgrad(W, H, [(0, SKY0), (0.32, SKY1), (0.36, (60, 40, 40)), (1, (30, 20, 22))])
        ss = SS(W, H, s=1)
        rng = np.random.default_rng(3)
        ss.circle(860, 160, 60, fill=(255, 240, 210))
        x = -40
        while x < W:
            w = rng.uniform(140, 240); h = rng.uniform(180, 420)
            ss.rect(x, 680 - h, x + w, 690, fill=A.mixc((60, 36, 80), (90, 60, 110), rng.uniform()))
            for j in range(int(h // 60)):
                for i in range(int(w // 50)):
                    if rng.uniform() < 0.45:
                        ss.rect(x + 14 + i * 50, 700 - h + j * 60, x + 40 + i * 50, 730 - h + j * 60, fill=(255, 210, 120))
            x += w + 10
        ss.rect(-20, 680, W + 20, 720, fill=(70, 70, 80))  # rua
        for k in range(8): ss.rect(k * 150 + 20, 696, k * 150 + 90, 704, fill=(230, 220, 120))
        # terra em corte
        ss.rect(-20, 720, W + 20, H + 20, fill=(84, 58, 44))
        for k in range(60):
            ss.circle(rng.uniform(0, W), rng.uniform(740, H), rng.uniform(3, 10), fill=(110, 80, 60))
        # cano descendo do ralo até a galeria
        ss.rect(250, 690, 310, 1180, fill=STEEL_D)
        ss.rect(250, 1180, 700, 1240, fill=STEEL_D)
        # galeria (arco)
        ss.poly([(80, 1300), (1000, 1300), (1000, 1720), (80, 1720)], fill=SLATE_D)
        ss.oval(540, 1300, 460, 140, 0, fill=SLATE_D)
        ss.rect(80, 1640, 1000, 1720, fill=OLIVE)
        ss.poly([(80, 1300), (1000, 1300), (1000, 1720), (80, 1720)], ink=SLATE_L)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def situ(ctx, lt):
    img = city_bg()
    ss = SS(W, H, s=2)
    tb = ctx.wt("bufê")
    on = ease(clamp01((lt - tb + 0.2) / 0.4))
    rng = np.random.default_rng(9)
    for k in range(9):
        rx, ry = rng.uniform(160, 920), rng.uniform(1360, 1600)
        a = rng.uniform(0, 360) + 40 * math.sin(lt * 2 + k)
        roach(ss, rx + 30 * math.sin(lt * 1.5 + k), ry, 26, t=lt, ang=a, lit=on * (0.5 + 0.5 * math.sin(lt * 6 + k)))
        if on > 0:
            ss.circle(rx + 30 * math.sin(lt * 1.5 + k), ry, 60, ink=(*GOLD, int(200 * on)), w=5)
    # o escorpião descendo pelo cano
    u = ease(clamp01(lt / max(1.0, ctx.dur * 0.9)))
    if u < 0.5:
        sx, sy, a = 280, lerp(760, 1200, u * 2), 180
    else:
        sx, sy, a = lerp(300, 640, (u - 0.5) * 2), 1210, 90
    scorpion(ss, sx, sy, 34, t=lt, ang=a, walk=1.5, eye=1.3)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.3), zoom=1.0 + 0.1 * ease(clamp01(lt / max(1, ctx.dur))), cx=540, cy=1300)


# ======================================================================= cena 3: dentro da galeria
def tunnel_bg(key="tunnel"):
    def mk():
        im = A.vgrad(W, H, [(0, SLATE_D), (0.5, SLATE), (1, SLATE_D)])
        ss = SS(W, H, s=1)
        for j in range(12):
            for i in range(6):
                x0 = i * 200 - (100 if j % 2 else 0); y0 = j * 150
                ss.rect(x0 + 4, y0 + 4, x0 + 196, y0 + 146, fill=A.mixc(SLATE, SLATE_L, ((i * 7 + j * 3) % 5) / 10))
        ss.rect(-20, 1620, W + 20, H + 20, fill=OLIVE)
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def sewer(ctx, lt):
    img = tunnel_bg()
    ss = SS(W, H, s=2)
    tq = ctx.wt("quentinho"); tbr = ctx.wt("barata")
    # água correndo
    for k in range(10):
        x = ((lt * 180 + k * 130) % (W + 200)) - 100
        ss.line([(x, 1680 + (k % 3) * 60), (x + 90, 1680 + (k % 3) * 60)], (170, 200, 110, 200), 8)
    # ar quente subindo (vermelho)
    hot = ease(clamp01((lt - tq + 0.4) / 0.5))
    for k in range(6):
        ph = (lt * 0.5 + k / 6) % 1
        xx = 140 + k * 160
        pts = [(xx + 30 * math.sin(ph * 8 + j), 1600 - j * 60 - ph * 300) for j in range(6)]
        ss.line(pts, (*HOT, int(180 * hot * (1 - ph))), 10)
    # baratas correndo na parede
    rv = ease(clamp01((lt - tbr + 0.5) / 0.5))
    for k in range(7):
        ph = (lt * 0.25 + k / 7) % 1
        rx = lerp(-80, W + 80, ph) if k % 2 else lerp(W + 80, -80, ph)
        ry = 450 + k * 150
        roach(ss, rx, ry, 34, t=lt, ang=90 if k % 2 else -90, lit=0.0)
    # o escorpião na parede, pinças abrindo
    scorpion(ss, 540, 760 - 20 * math.sin(lt * 1.2), 100, t=lt, ang=-8 + 6 * math.sin(lt), walk=0.6,
             claw=0.4 + 0.6 * rv * (0.5 + 0.5 * math.sin(lt * 5)), eye=1.25, side=-1)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.5), zoom=1.03 + 0.05 * lt / max(1, ctx.dur))


# ======================================================================= cena 4: Visão do Bicho (gosto do chão)
def comb(ss, x, y, s, sgn, lit, t):
    """pente (pécten) visto de cima, na borda de baixo; os dentes acendem"""
    pts = [(x, y), (x + sgn * s * 3.2, y - s * 0.6)]
    ss.line(pts, (200, 170, 100), s * 0.5)
    for k in range(12):
        u = k / 11
        bx, by = lerp(x, x + sgn * s * 3.2, u), lerp(y, y - s * 0.6, u)
        l = lit * (0.5 + 0.5 * math.sin(t * 10 + k))
        c = A.mixc((200, 170, 100), MAG, l)
        ss.line([(bx, by), (bx + sgn * s * 0.1, by - s * 0.9)], c, s * 0.18)
        if l > 0.3: ss.circle(bx + sgn * s * 0.1, by - s * 0.9, s * 0.2, fill=(*MAG, int(160 * l)))


def vision(ctx, lt):
    img = Image.new("RGBA", (W, H), (*GRAPH, 255))
    ss = SS(W, H, s=2)
    tp = ctx.wt("provando"); tb = ctx.wt("barata")
    on = ease(clamp01((lt - tp + 0.3) / 0.5))
    # o mundo quase sem imagem: manchas cinzas desfocadas
    rng = np.random.default_rng(2)
    for k in range(14):
        ss.circle(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(60, 160), fill=(44, 44, 52))
    # rastro de gosto da barata (pegadas magenta) levando para cima
    for k in range(26):
        u = k / 25
        x = 540 + 160 * math.sin(u * 7 + 0.5); yy = lerp(1700, 600, u)
        a = int(255 * on * clamp01(1.3 - u + (lt - tp) * 0.4))
        if a > 0:
            ss.circle(x - 26, yy, 12, fill=(*MAG, a)); ss.circle(x + 26, yy + 30, 12, fill=(*MAG, a))
            ss.circle(x, yy + 15, 50, fill=(*MAG, a // 6))
    # a barata no fim do rastro (aparece em magenta, como "gosto")
    bv = ease(clamp01((lt - tb + 0.2) / 0.5))
    roach(ss, 540 + 160 * math.sin(7.5), 520, 60, t=lt, ang=10, lit=0.0)
    ss.circle(540 + 160 * math.sin(7.5), 550, 150, ink=(*MAG, int(255 * bv)), w=8)
    # pentes na borda de baixo (POV)
    comb(ss, 470, H - 90, 70, -1, on, lt)
    comb(ss, 610, H - 90, 70, 1, on, lt)
    img.alpha_composite(ss.get())
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    return A.cam(A.vignette(img, 0.55), zoom=1.02 + 0.05 * on, dy=-30 * on)


# ======================================================================= cena 5: sem pai
def nursery_bg(key="nursery"):
    def mk():
        im = A.vgrad(W, H, [(0, LAV0), (1, LAV1)])
        ss = SS(W, H, s=1)
        for k in range(14):
            ss.circle((k * 173) % W, (k * 331) % H, 90, fill=(255, 255, 255, 60))
        im.alpha_composite(ss.get())
        return im
    return cached(key, mk).copy()


def clone(ctx, lt):
    img = nursery_bg()
    ss = SS(W, H, s=2)
    tm = ctx.wt("macho"); tpp = ctx.wt("pai")
    bab = ease(clamp01((lt - tpp + 0.6) / 1.2))
    scorpion(ss, 540, 720, 115, t=lt, ang=2 * math.sin(lt), walk=0.2, claw=0.3, eye=1.3, babies=bab)
    # símbolo de macho riscado
    mv = ease(clamp01((lt - tm + 0.2) / 0.4))
    if mv > 0:
        cx, cy, r = 850, 1450, 90 * mv
        ss.circle(cx, cy, r, ink=(70, 110, 220), w=18)
        ss.line([(cx + r * 0.7, cy - r * 0.7), (cx + r * 1.5, cy - r * 1.5)], (70, 110, 220), 18)
        ss.line([(cx + r * 1.5, cy - r * 1.5), (cx + r * 0.95, cy - r * 1.5)], (70, 110, 220), 18)
        ss.line([(cx + r * 1.5, cy - r * 1.5), (cx + r * 1.5, cy - r * 0.95)], (70, 110, 220), 18)
        x = ease(clamp01((lt - tm - 0.3) / 0.3))
        if x > 0:
            ss.line([(cx - 150, cy + 150), (lerp(cx - 150, cx + 190, x), lerp(cy + 150, cy - 190, x))], (220, 40, 50), 26)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.25), zoom=1.02 + 0.06 * lt / max(1, ctx.dur))


# ======================================================================= cena 6: 20 por vez, cópias
def litter(ctx, lt):
    img = nursery_bg()
    ss = SS(W, H, s=2)
    t20 = ctx.wt("20"); tc = ctx.wt("cópias")
    n = int(20 * ease(clamp01((lt - t20 + 0.3) / 1.2)))
    for k in range(n):
        i, j = k % 5, k // 5
        scorpion(ss, 180 + i * 180, 490 + j * 160, 24, t=lt + k, ang=0, walk=0.6, eye=1.3,
                 col=(BABY, (200, 190, 180), (220, 210, 200), (170, 160, 150)))
    # calendário 2×
    cv = ease(clamp01((lt - ctx.wt("ano") + 0.4) / 0.4))
    if cv > 0:
        for k in range(2):
            x0 = 300 + k * 300
            ss.rrect(x0, 1400, x0 + 200, 1600, 20, fill=(255, 255, 255, int(255 * cv)), ink=INK, w=6)
            ss.rect(x0 + 3, 1403, x0 + 197, 1450, fill=(220, 60, 70, int(255 * cv)))
            ss.text((x0 + 100, 1530), "%d×" % (k + 1), 80, "anton", fill=(*INK, int(255 * cv)))
    # cópias: os filhotes ficam amarelos iguais à mãe
    cp = ease(clamp01((lt - tc + 0.2) / 0.6))
    if cp > 0:
        for k in range(20):
            i, j = k % 5, k // 5
            ss.circle(180 + i * 180, 490 + j * 160, 70 * cp, fill=(*GOLD, int(90 * cp)))
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.25), zoom=1.02 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 7: ultravioleta
def uv(ctx, lt):
    img = Image.new("RGBA", (W, H), (*UV0, 255))
    ss = SS(W, H, s=2)
    tu = ctx.wt("ultravioleta")
    sweep = clamp01((lt - tu + 0.6) / 1.2)
    bx = lerp(-300, 540, ease(sweep))
    # feixe violeta
    ss.poly([(bx - 80, -40), (bx + 80, -40), (bx + 380, H + 40), (bx - 380, H + 40)], fill=(*UVV, 70))
    g = ease(clamp01((lt - tu + 0.1) / 0.6))
    if g > 0:
        img2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        img2.alpha_composite(A.rgrad(520, [(0, (*GLOW, int(120 * g))), (1, (*GLOW, 0))], W, H, 540, 720))
        img.alpha_composite(img2)
    scorpion(ss, 540, 720, 115, t=lt, ang=-5 + 4 * math.sin(lt), walk=0.4, claw=0.5, eye=1.25, glow=g,
             col=((70, 60, 90), (40, 34, 56), (60, 50, 80), (30, 24, 40)), side=1)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.03 + 0.05 * g)


# ======================================================================= cena 8: lanterna UV → volta ao início
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.62) / (ctx.dur * 0.34)))
    base = hook_frame(tr)
    if k < 1:
        bg = tiles_bg()
        night = Image.new("RGBA", (W, H), (10, 4, 30, 170))
        bg.alpha_composite(night)
        ss = SS(W, H, s=2)
        drain(ss, 540, 1010, 200)
        ta = ctx.wt("agentes")
        sweep = clamp01((lt - ta) / max(1.0, ctx.dur * 0.5))
        cx = lerp(150, 540, ease(sweep)); cy = lerp(500, 760, ease(sweep))
        found = ease(clamp01((sweep - 0.75) / 0.25))
        ss.poly([(900, -60), (1100, -60), (cx + 260, cy + 220), (cx - 260, cy - 120)], fill=(*UVV, 60))
        ss.circle(cx, cy, 260, fill=(*UVV, 55))
        scorpion(ss, 540, 700, 120, t=tr, walk=0.3, eye=1.25, glow=found * 0.9,
                 col=((90, 80, 100), (60, 52, 72), (70, 60, 84), (40, 34, 50)))
        bg.alpha_composite(ss.get())
        img = Image.blend(A.vignette(bg, 0.5), base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.03, 1.05 + 0.02 * math.sin(tr * 0.9), k), dy=6 * math.sin(tr * 1.4) * k,
                 rot=0.4 * math.sin(tr * 0.6) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = tiles_bg()
    ss = SS(W, H, s=2)
    drain(ss, 540, 1300, 260)
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.2
    ss = SS(int(s * 4.6), int(s * 6.4), s=2)
    scorpion(ss, s * 2.3, s * 3.0, s, t=0.0, walk=0.0, claw=0.4, eye=1.5, curl=1.0, side=1)
    return ss.get()
