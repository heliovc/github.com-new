"""Dia 9B — "E se você fosse uma aranha no controle remoto?" (formato CURTO; paleta: mesa de madeira cor de mel à luz
da TV, controle grafite com botões cinza-pérola, aranha-saltadora preta com faixas brancas e quelíceras verde-metálico,
luz da TV ciano; o infravermelho aparece em vermelho-rubi (raio-X: amarelo = eletricidade).

Cenas: hook (de cima: a aranha em cima de um botão do mesmo tamanho dela), tip (o bico do controle, o LED escuro e o
feixe pontilhado que ninguém vê), vision (Visão do Bicho: o rosto com 8 olhos; cone estreito de zoom + leque de
vigia em volta), chip (raio-X: botão → chip → LED, código em barras), infra (arco-íris e a faixa depois do vermelho),
blink (o LED pisca 38 mil vezes por segundo, onda quadrada), tv (o olho da TV deixa passar só o ritmo certo; sol e
lâmpada batem e voltam), decode (pulsos curtos e longos → número do canal muda), loop (a tela do celular mostra o LED
aceso e volta para o quadro inicial).
Fatos: SparkFun e Adafruit (IR 38 kHz, ~940 nm); Land 1969 e UMass 2015 (olhos da aranha-saltadora).
"""
import math
import numpy as np
from PIL import Image, ImageFilter
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

WOOD = (196, 140, 80); WOOD_D = (150, 100, 56); WOOD_L = (226, 178, 116)
REM = (46, 48, 56); REM_D = (28, 30, 36); REM_L = (78, 82, 94)
BTN = (214, 214, 222); BTN_D = (160, 160, 172)
SP = (24, 22, 26); SP_L = (60, 56, 64); STRIPE = (240, 240, 236); CHEL = (60, 200, 150)
TVC = (60, 220, 240); IR = (230, 30, 70); IR_L = (255, 110, 140)
YEL = (255, 222, 40); BG0 = (24, 20, 40); BG1 = (44, 34, 70)
CTX = {}


def setup(S, T, ctxs):
    for c in ctxs: CTX[c.sc["id"]] = c


def room_bg():
    return cached("ar_bg", lambda: A.vgrad(W, H, [(0, BG1), (1, BG0)])).copy()


# ======================================================================= aranha-saltadora (vista de cima)
def spider_top(ss, x, y, s, t=0.0, ang=0.0, walk=0.0):
    """origem = centro do cefalotórax; s ~ comprimento do cefalotórax; cabeça para cima (ang em graus)"""
    def P(pts): return A.xf(pts, x, y, s, ang)
    iw = max(2, s * 0.04)
    # pernas (4 de cada lado), a 1ª par mais grossa
    for side in (-1, 1):
        for k in range(4):
            base = (side * 0.35, -0.25 + k * 0.2)
            sw = walk * 0.12 * math.sin(t * 10 + k * 1.7 + (side > 0) * 3)
            a = math.radians(-60 + k * 38) if side > 0 else math.radians(-120 - k * 38)
            kx, ky = base[0] + math.cos(a) * 0.8, base[1] + math.sin(a) * 0.8 + sw
            fx, fy = kx + math.cos(a + side * 0.5) * 0.8, ky + math.sin(a + side * 0.5) * 0.8 + sw
            ww = s * (0.16 if k == 0 else 0.11)
            ss.line(P([base, (kx, ky), (fx, fy)]), SP, max(2, ww))
            for j in range(3):  # pelinhos brancos
                u = 0.3 + 0.25 * j
                ss.circle(*P([(lerp(kx, fx, u), lerp(ky, fy, u))])[0], max(1, ww * 0.25), fill=STRIPE)
    # abdômen
    ss.oval(*P([(0, 1.05)])[0], s * 0.55, s * 0.72, math.radians(ang), fill=SP_L, ink=INK, w=iw)
    for k in range(3):
        ss.oval(*P([(0, 0.8 + k * 0.28)])[0], s * (0.36 - k * 0.07), s * 0.06, math.radians(ang), fill=STRIPE)
    # cefalotórax
    ss.oval(*P([(0, 0)])[0], s * 0.55, s * 0.5, math.radians(ang), fill=SP, ink=INK, w=iw)
    # quelíceras verde-metálico
    for sx in (-0.16, 0.16):
        ss.oval(*P([(sx, -0.52)])[0], s * 0.12, s * 0.16, math.radians(ang), fill=CHEL, ink=INK, w=iw * 0.6)
    # olhos grandes (frente)
    for sx in (-0.2, 0.2):
        ex, ey = P([(sx, -0.36)])[0]
        ss.circle(ex, ey, s * 0.15, fill=(10, 10, 14), ink=(90, 90, 110), w=max(1, s * 0.02))
        ss.circle(ex - s * 0.04, ey - s * 0.05, s * 0.05, fill=(255, 255, 255))


def spider_face(ss, cx, cy, R, t=0.0, look=0.0):
    """rosto de frente: 2 olhões + 2 laterais + 4 em cima"""
    ss.ellipse(cx, cy, R * 1.25, R, fill=SP, ink=INK, w=6)
    for k in range(18):  # pelos
        a = math.pi + math.pi * k / 17
        ss.line([(cx + math.cos(a) * R * 1.2, cy + math.sin(a) * R * 0.95),
                 (cx + math.cos(a) * R * 1.38, cy + math.sin(a) * R * 1.12)], STRIPE, 6)
    for sx in (-1, 1):
        ex = cx + sx * R * 0.42
        ss.circle(ex, cy + R * 0.1, R * 0.36, fill=(8, 8, 12), ink=(110, 110, 140), w=6)
        ss.circle(ex + R * 0.1 * look, cy + R * 0.1, R * 0.16, fill=(40, 30, 50))
        ss.circle(ex - R * 0.12, cy - R * 0.06, R * 0.1, fill=(255, 255, 255))
        ss.circle(cx + sx * R * 0.98, cy + R * 0.02, R * 0.14, fill=(8, 8, 12), ink=(110, 110, 140), w=4)
        ss.circle(cx + sx * R * 0.98 - R * 0.04, cy - R * 0.03, R * 0.04, fill=(255, 255, 255))
        for j in (0.55, 0.9):
            ss.circle(cx + sx * R * j * 0.9, cy - R * 0.62, R * 0.07, fill=(8, 8, 12), ink=(110, 110, 140), w=3)
    for sx in (-1, 1):  # quelíceras
        ss.oval(cx + sx * R * 0.25, cy + R * 0.85, R * 0.2, R * 0.3, 0, fill=CHEL, ink=INK, w=5)


# ======================================================================= controle remoto
def remote(ss, x0, y0, s, press=-1, lit=0.0):
    """controle de cima; (x0, y0) = centro; s = escala (largura ~ 2s); bico para cima"""
    ss.rrect(x0 - s, y0 - 4.2 * s, x0 + s, y0 + 4.2 * s, s * 0.5, fill=REM, ink=INK, w=6)
    ss.rrect(x0 - s * 0.9, y0 - 4.1 * s, x0 + s * 0.9, y0 + 4.1 * s, s * 0.45, ink=REM_L, w=3)
    # LED no bico
    ss.ellipse(x0, y0 - 4.05 * s, s * 0.25, s * 0.12, fill=A.mixc((60, 20, 30), IR, lit), ink=INK, w=3)
    ss.circle(x0 + s * 0.55, y0 - 3.2 * s, s * 0.22, fill=(200, 50, 60), ink=INK, w=3)
    k = 0
    for r in range(4):
        for c in range(3):
            n = (r * 3 + c + 1) % 10 if r < 3 else [None, 0, None][c]
            bx = x0 + (c - 1) * s * 0.6; by = y0 - 1.6 * s + r * s * 0.7
            if n is None: continue
            down = (n == press)
            ss.rrect(bx - s * 0.24, by - s * 0.2 + (3 if down else 0), bx + s * 0.24, by + s * 0.2 + (3 if down else 0), s * 0.1,
                     fill=BTN_D if down else BTN, ink=INK, w=3)
            ss.text((bx, by + (3 if down else 0)), str(n), int(s * 0.22), "mont-Black", fill=REM_D)
            k += 1


# ======================================================================= cena 1: gancho
def hook_frame(t):
    ss = SS(W, H, s=2)
    # close no teclado (botões enormes)
    bs = 300
    for r in range(3):
        for c in range(3):
            bx = 200 + c * 340; by = 760 + r * 380
            ss.rrect(bx - bs / 2 + 10, by - bs * 0.42 + 18, bx + bs / 2 + 10, by + bs * 0.42 + 18, 50, fill=(0, 0, 0, 90))
            ss.rrect(bx - bs / 2, by - bs * 0.42, bx + bs / 2, by + bs * 0.42, 50, fill=BTN, ink=INK, w=8)
            ss.text((bx, by), str(r * 3 + c + 1), 120, "mont-Black", fill=(120, 120, 132))
    ss.rect(-10, 500, 26, 1900, REM)
    img2 = Image.new("RGBA", (W, H), (*REM, 255)); img2.alpha_composite(ss.get())
    img = img2
    ss = SS(W, H, s=2)
    spider_top(ss, 540 + 6 * math.sin(t * 2), 770, 130, t=t, ang=4 * math.sin(t * 1.3), walk=0.6)
    img.alpha_composite(ss.get())
    img.alpha_composite(A.vgrad(W, H, [(0, (*TVC, 70)), (0.45, (*TVC, 0)), (1, (0, 0, 0, 60))]))
    return A.vignette(img, 0.4)


def hook(ctx, lt):
    return A.cam(hook_frame(lt), zoom=1.05 + 0.015 * math.sin(lt * 1.1), dx=8 * math.sin(lt * 0.7), rot=0.6 * math.sin(lt * 0.5))


# ======================================================================= cena 2: o bico e a luz invisível
def tip(ctx, lt):
    img = room_bg()
    ss = SS(W, H, s=2)
    remote(ss, 540, 2300, 220, lit=0.0)
    spider_top(ss, 400, 1500, 90, t=lt, ang=10, walk=0.3)
    # feixe pontilhado "fantasma"
    u = clamp01((lt - ctx.wt("luz") + 0.2) / 0.5)
    for k in range(16):
        v = (lt * 1.2 + k / 16) % 1
        y = lerp(1380, 560, v)
        ss.circle(540 + 10 * math.sin(k), y, 14 + 10 * v, ink=(255, 255, 255, int(150 * u * (1 - v))), w=3)
    ss.text((540, 800), "?", 260, "anton", fill=(255, 255, 255, int(220 * u)), stroke=10)
    img.alpha_composite(ss.get())
    return A.cam(A.vignette(img, 0.4), zoom=1.02 + 0.04 * lt / max(1, ctx.dur))


# ======================================================================= cena 3: Visão do Bicho — 8 olhos
def vision(ctx, lt):
    img = A.vgrad(W, H, [(0, (40, 20, 70)), (1, (12, 8, 30))])
    ss = SS(W, H, s=2)
    cx, cy = 540, 1420
    tz = ctx.wt("zoom"); tv = ctx.wt("vigia")
    # leque de vigia (6 olhos menores): quase 360°
    v = ease(clamp01((lt - tv + 0.3) / 0.6))
    if v > 0:
        for k in range(36):
            a0 = math.radians(-90 - 170 * v + k * (340 * v) / 36)
            a1 = a0 + math.radians(340 * v / 36)
            ss.poly([(cx, cy), (cx + 900 * math.cos(a0), cy + 900 * math.sin(a0)), (cx + 900 * math.cos(a1), cy + 900 * math.sin(a1))],
                    fill=(150, 80, 230, 60 if k % 2 else 90))
        # mosquinha passando na lateral (movimento)
        mx = 120 + 40 * math.sin(lt * 3); my = 1100 + 200 * math.sin(lt * 1.5)
        ss.circle(mx, my, 16, fill=(250, 250, 250)); ss.circle(mx, my, 40, ink=(255, 255, 255, 200), w=4)
    # cone estreito de zoom (2 olhões)
    u = ease(clamp01((lt - tz + 0.3) / 0.5))
    if u > 0:
        a = math.radians(5)
        L = 700 * u
        ss.poly([(cx, cy - 200), (cx - L * math.tan(a * 2.5), cy - 200 - L), (cx + L * math.tan(a * 2.5), cy - 200 - L)],
                fill=(255, 222, 40, 120), ink=YEL, w=4)
        ss.circle(cx, cy - 200 - L * 0.85, 46, ink=YEL, w=6)
        ss.text((cx + 160, cy - 200 - L * 0.85), "ZOOM", 60, "anton", fill=YEL, anchor="lm", stroke=6)
    spider_face(ss, cx, cy, 240, t=lt, look=math.sin(lt * 2))
    img.alpha_composite(ss.get())
    return A.vignette(img, 0.4)


# ======================================================================= cena 4: raio-X botão → chip → LED
def xray_bg():
    def mk():
        im = A.vgrad(W, H, [(0, (10, 22, 60)), (1, (4, 10, 30))])
        ss = SS(W, H, s=1)
        for x in range(0, W, 60): ss.line([(x, 0), (x, H)], (40, 70, 140, 90), 1)
        for y in range(0, H, 60): ss.line([(0, y), (W, y)], (40, 70, 140, 90), 1)
        im.alpha_composite(ss.get()); return im
    return cached("ar_xray", mk).copy()


def code_bars(ss, x0, y, t, n=16, seed=5, w=40, col=IR, prog=1.0):
    rng = np.random.default_rng(seed)
    bits = rng.integers(0, 2, n)
    x = x0
    for k, b in enumerate(bits):
        if k / n > prog: break
        L = w * (2.2 if b else 1.0)
        ss.rect(x, y - 50, x + w * 0.8, y + 50, (*col, 255))
        x += w * 0.8 + L
    return x


def chip(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    # contorno do controle translúcido
    ss.rrect(300, 260, 780, 1800, 80, fill=(120, 170, 255, 40), ink=(140, 200, 255), w=5)
    # botão
    tp = ctx.wt("piscar")
    press = clamp01((lt - 0.3) / 0.2)
    ss.rrect(440, 1420 + 10 * press, 640, 1540 + 10 * press, 30, fill=(200, 220, 255, 200), ink=(255, 255, 255), w=5)
    ss.text((540, 1480 + 10 * press), "5", 80, "mont-Black", fill=(40, 60, 120))
    # chip
    ss.rrect(430, 900, 650, 1100, 18, fill=(30, 30, 40), ink=(200, 200, 220), w=5)
    for k in range(6):
        ss.line([(430, 920 + k * 32), (400, 920 + k * 32)], (200, 200, 220), 5)
        ss.line([(650, 920 + k * 32), (680, 920 + k * 32)], (200, 200, 220), 5)
    ss.text((540, 1000), "CHIP", 56, "anton", fill=(220, 220, 240))
    # trilhas com eletricidade (amarelo)
    for (a, b) in (((540, 1410), (540, 1110)), ((540, 890), (540, 380))):
        ss.line([a, b], (90, 90, 120), 10)
        for k in range(5):
            v = (lt * 1.6 + k / 5) % 1
            if lt > 0.4:
                ss.circle(lerp(a[0], b[0], v), lerp(a[1], b[1], v), 13, fill=YEL)
    # LED no topo, piscando o código
    on = (int(lt * 6) % 2 == 0) and lt > tp - 0.2
    ss.ellipse(540, 340, 60, 34, fill=IR if on else (90, 30, 40), ink=(255, 255, 255), w=4)
    if on: ss.circle(540, 340, 110, fill=(*IR, 70))
    # código em barras
    prog = clamp01((lt - tp + 0.3) / max(0.5, ctx.dur - tp))
    code_bars(ss, 90, 640, lt, n=18, w=36, prog=prog)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03)


# ======================================================================= cena 5: espectro
def infra(ctx, lt):
    img = A.vgrad(W, H, [(0, (18, 14, 30)), (1, (8, 6, 16))])
    ss = SS(W, H, s=2)
    x0, x1, y0, y1 = 60, 1020, 1330, 1530
    cols = [(130, 60, 220), (40, 90, 255), (40, 200, 230), (60, 210, 90), (250, 230, 40), (250, 140, 30), (230, 40, 40)]
    vis_end = lerp(x0, x1, 0.62)
    n = 60
    for k in range(n):
        u = k / n; xa = lerp(x0, vis_end, u); xb = lerp(x0, vis_end, (k + 1) / n)
        f = u * (len(cols) - 1); i = int(f)
        c = A.mixc(cols[i], cols[min(i + 1, len(cols) - 1)], f - i)
        ss.rect(xa, y0, xb + 1, y1, c)
    # faixa infravermelha (aparece)
    v = ease(clamp01((lt - ctx.wt("infravermelha") + 0.2) / 0.6))
    ss.rect(vis_end, y0, lerp(vis_end, x1, v), y1, (90, 10, 30))
    for k in range(int(10 * v)):
        xx = vis_end + 30 + k * 36
        ss.line([(xx, y0 + 20), (xx + 16, y1 - 20)], (*IR, 160), 6)
    ss.rrect(x0 - 6, y0 - 6, x1 + 6, y1 + 6, 20, ink=(255, 255, 255), w=5)
    # rótulos
    ss.text(((x0 + vis_end) / 2, y1 + 80), "o que você vê", 52, "mont-Black", fill=(255, 255, 255))
    if v > 0.3:
        ss.text(((vis_end + x1) / 2, y1 + 80), "infra", 52, "mont-Black", fill=IR_L)
        A.arrow(ss, (vis_end + x1) / 2, y0 - 300, (vis_end + x1) / 2, y0 - 30, IR_L, w=26)
        ss.text(((vis_end + x1) / 2, y0 - 360), "CONTROLE", 56, "anton", fill=IR_L, stroke=6)
    # olho humano em cima do visível
    ex, ey = (x0 + vis_end) / 2, y0 - 420
    ss.ellipse(ex, ey, 110, 60, fill=(250, 246, 240), ink=INK, w=5)
    ss.circle(ex, ey, 44, fill=(90, 130, 70)); ss.circle(ex, ey, 20, fill=(10, 10, 10))
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.03 * lt / max(1, ctx.dur))


# ======================================================================= cena 6: 38 mil por segundo
def blink(ctx, lt):
    img = A.vgrad(W, H, [(0, (30, 8, 20)), (1, (10, 4, 10))])
    ss = SS(W, H, s=2)
    # bico do controle grande, de frente
    ss.rrect(240, 1250, 840, 2000, 120, fill=REM, ink=INK, w=8)
    on = (int(lt * 30) % 2 == 0)
    ss.ellipse(540, 1330, 120, 70, fill=IR if on else (70, 20, 30), ink=(255, 255, 255), w=6)
    if on:
        ss.circle(540, 1330, 260, fill=(*IR, 80)); ss.circle(540, 1330, 170, fill=(*IR_L, 90))
    # onda quadrada rolando
    yb, yt = 900, 700
    pts = []
    per = 70
    off = (lt * 900) % (2 * per)
    x = -2 * per + off
    while x < W + 2 * per:
        pts += [(x, yb), (x, yt), (x + per, yt), (x + per, yb)]
        x += 2 * per
    ss.line(pts, IR_L, 8)
    # contador
    n = int(38000 * clamp01((lt - ctx.wt("38") + 0.1) / 1.0))
    ss.text((540, 520), f"{n:,}".replace(",", ".") + " /s", 120, "anton", fill=YEL, stroke=9)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.03 + 0.01 * math.sin(lt * 20))


# ======================================================================= cena 7: o olho da TV
def tv(ctx, lt):
    img = room_bg()
    ss = SS(W, H, s=2)
    # TV em cima, com o receptor
    ss.rrect(80, 220, 1000, 760, 30, fill=(14, 16, 22), ink=(90, 90, 110), w=8)
    ss.rrect(110, 250, 970, 700, 16, fill=(*TVC, 255))
    ss.rrect(80, 760, 1000, 820, 14, fill=(40, 42, 50))
    ss.ellipse(870, 790, 34, 20, fill=(60, 0, 20), ink=(200, 200, 220), w=3)
    ss.text((870, 860), "olho da TV", 40, "mont-Black", fill=(255, 255, 255), anchor="mm")
    # três fontes: sol (esq), lâmpada (meio) e controle (dir, baixo)
    ti = ctx.wt("ignora")
    srcs = [((140, 1500), (255, 210, 60), "sol"), ((420, 1650), (255, 240, 180), "lâmpada"), ((860, 1650), IR, "controle")]
    for k, ((sx, sy), col, nm) in enumerate(srcs):
        if nm == "sol":
            ss.circle(sx, sy, 80, fill=col); [ss.line([(sx + 100 * math.cos(a), sy + 100 * math.sin(a)), (sx + 140 * math.cos(a), sy + 140 * math.sin(a))], col, 8) for a in [j * math.pi / 4 for j in range(8)]]
        elif nm == "lâmpada":
            ss.circle(sx, sy, 70, fill=col, ink=INK, w=4); ss.rect(sx - 30, sy + 60, sx + 30, sy + 110, (150, 150, 160))
        else:
            ss.rrect(sx - 60, sy - 40, sx + 60, sy + 240, 30, fill=REM, ink=INK, w=4)
            ss.ellipse(sx, sy - 30, 26, 14, fill=IR)
        ss.text((sx, sy + 170 if nm != "controle" else sy + 290), nm, 42, "mont-Black", fill=(255, 255, 255))
        # raios indo até o olho
        for j in range(5):
            v = (lt * 1.1 + j / 5 + k * 0.13) % 1
            if nm == "controle":
                px, py = lerp(sx, 870, v), lerp(sy - 40, 800, v)
                if (j + int(lt * 8)) % 2 == 0: ss.circle(px, py, 14, fill=IR_L)
            else:
                if lt < ti - 0.2 or v < 0.7:
                    px, py = lerp(sx, 870, min(v, 0.7) / 0.7 * 0.92), lerp(sy, 800, min(v, 0.7) / 0.7 * 0.92)
                    ss.circle(px, py, 10, fill=(*col, 200))
        if nm != "controle" and lt > ti - 0.1:
            mx, my = lerp(sx, 870, 0.5), lerp(sy, 800, 0.5)
            ss.line([(mx - 40, my - 40), (mx + 40, my + 40)], (255, 60, 60), 12)
            ss.line([(mx - 40, my + 40), (mx + 40, my - 40)], (255, 60, 60), 12)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.02 * lt / max(1, ctx.dur))


# ======================================================================= cena 8: decodifica e troca de canal
def decode(ctx, lt):
    img = xray_bg()
    ss = SS(W, H, s=2)
    tc = ctx.wt("canal")
    prog = clamp01(lt / max(0.5, tc))
    end = code_bars(ss, 60, 1500, lt, n=20, w=34, col=IR_L, prog=prog)
    ss.text((540, 1650), "curto = 0 · longo = 1", 50, "mont-Black", fill=(255, 255, 255))
    # TV com o número do canal
    ss.rrect(140, 300, 940, 860, 30, fill=(14, 16, 22), ink=(90, 90, 110), w=8)
    ch = 7 if lt < tc else 8
    u = ease(clamp01((lt - tc) / 0.25))
    ss.rrect(170, 330, 910, 830, 16, fill=A.mixc((*TVC,), (255, 120, 160), u * 0.6))
    ss.text((540, 590), f"CANAL {ch}", 150, "anton", fill=(255, 255, 255), stroke=10)
    A.arrow(ss, 540, 1400, 540, 900, YEL, w=30)
    img.alpha_composite(ss.get())
    return A.cam(img, zoom=1.02 + 0.06 * (1 - u) * (lt > tc))


# ======================================================================= cena 9: a câmera do celular → loop
def loop(ctx, lt):
    tr = lt - ctx.dur + 1 / 30.0
    k = easeio(clamp01((lt - ctx.dur * 0.45) / (ctx.dur * 0.45)))
    base = hook_frame(tr)
    if k < 1:
        ph = room_bg()
        ss = SS(W, H, s=2)
        ss.rrect(150, 250, 930, 1750, 80, fill=(10, 10, 12), ink=(120, 120, 130), w=10)
        ss.rrect(190, 330, 890, 1670, 40, fill=(40, 34, 30))
        remote(ss, 540, 1500, 170, lit=0.0)
        on = int(lt * 10) % 2 == 0
        if on:
            ss.circle(540, 1500 - 4.05 * 170, 120, fill=(200, 120, 255, 120))
            ss.circle(540, 1500 - 4.05 * 170, 50, fill=(250, 220, 255))
        ss.circle(540, 290, 14, fill=(40, 40, 50))
        ph.alpha_composite(ss.get())
        img = Image.blend(ph, base, k)
    else:
        img = base
    return A.cam(img, zoom=lerp(1.0, 1.05 + 0.015 * math.sin(tr * 1.1), k), dx=8 * math.sin(tr * 0.7) * k,
                 rot=0.6 * math.sin(tr * 0.5) * k)


# ======================================================================= capa
def cover_bg(cv):
    img = room_bg()
    ss = SS(W, H, s=2)
    remote(ss, 540, 1300, 200, lit=1.0)
    ss.circle(540, 1300 - 4.05 * 200, 160, fill=(*IR, 90))
    img.alpha_composite(ss.get())
    return img


def cover_sprite(cv):
    s = cv.get("sprite_s", 760) * 0.3
    ss = SS(int(s * 4.2), int(s * 4.2), s=2)
    spider_top(ss, s * 2.1, s * 1.75, s, t=0.4, walk=0.0)
    return ss.get()
