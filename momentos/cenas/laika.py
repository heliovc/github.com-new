"""M01 — "E se você fosse a Laika?" (curto; paleta: noite azul-petróleo + laranja do foguete; cabine creme; órbita azul).
Cenas: hook (Laika olhando o foguete), street, cabin (corte da cápsula), launch, heart (Visão: o próprio coração),
float, orbit, heat (termômetro; sem mostrar sofrimento), truth (1957 -> 2002), loop (volta ao quadro 0).
"""
import math
import numpy as np
from PIL import Image
import art as A
from art import W, H, SS, lerp, ease, easeio, clamp01, INK
from scenes.common import cached

COAT = (244, 236, 224); COAT_D = (206, 190, 172); HEAD = (120, 74, 46); HEAD_D = (78, 46, 30)
RED = (224, 58, 52); STEEL = (190, 200, 208); STEEL_D = (104, 118, 130); ORANGE = (255, 140, 40)


def laika(ss, x, y, s, t=0.0, eye=1.0, look=0.0, harness=True):
    """Laika sentada, de perfil (olha para a direita). Centro do corpo em x,y. look = inclinação da cabeça (graus)."""
    P = lambda pts: A.xf(pts, x, y, s)
    iw = max(2, s * 0.009); br = 0.008 * math.sin(t * 2.4)
    tl = A.bez((-0.28, 0.34), (-0.5, 0.36), (-0.6, 0.2), (-0.5 + 0.03 * math.sin(t * 5), 0.06), 14)
    ss.line(P(tl), INK, s * 0.085); ss.line(P(tl), COAT, s * 0.062)
    ss.poly(P(A.spline([(-0.3, 0.42), (-0.36, 0.12), (-0.22, -0.16 - br), (0.02, -0.26 - br), (0.2, -0.14), (0.23, 0.16), (0.16, 0.42)], 8)), fill=COAT, ink=INK, w=iw)
    ss.poly(P(A.spline([(-0.3, 0.06), (-0.2, -0.12), (-0.04, -0.16), (-0.04, 0.04), (-0.18, 0.16)], 6)), fill=HEAD)
    ss.poly(P(A.ell_pts(-0.15, 0.27, 0.2, 0.16, -10, 26)), fill=COAT, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(-0.01, 0.41, 0.12, 0.04, 0, 16)), fill=COAT_D, ink=INK, w=iw)
    ss.poly(P([(0.07, 0.0), (0.2, 0.0), (0.2, 0.4), (0.08, 0.4)]), fill=COAT, ink=INK, w=iw)
    ss.poly(P(A.ell_pts(0.17, 0.41, 0.09, 0.036, 0, 14)), fill=COAT, ink=INK, w=iw)
    ss.poly(P(A.spline([(-0.06, -0.18), (0.02, -0.42), (0.25, -0.42), (0.23, -0.1), (0.1, -0.06)], 6)), fill=COAT, ink=INK, w=iw)
    if harness:
        ss.poly(P([(-0.12, -0.2), (-0.03, -0.24), (0.06, 0.26), (-0.04, 0.3)]), fill=RED, ink=INK, w=iw)
        ss.poly(P([(-0.03, -0.2), (0.05, -0.24), (0.22, 0.0), (0.18, 0.08)]), fill=RED, ink=INK, w=iw)
    hx, hy = A.xf([(0.14, -0.46)], x, y, s)[0]
    HP = lambda pts: A.xf(pts, hx, hy, s, rot=-look)
    ss.poly(HP(A.spline([(-0.13, -0.1), (-0.15, -0.3), (-0.06, -0.36), (0.01, -0.26), (0.0, -0.12)], 6)), fill=HEAD_D, ink=INK, w=iw)
    ss.poly(HP(A.spline([(-0.17, 0.02), (-0.13, -0.15), (0.03, -0.2), (0.15, -0.12), (0.31, -0.03), (0.34, 0.05), (0.25, 0.12), (0.06, 0.16), (-0.12, 0.13)], 8)), fill=HEAD, ink=INK, w=iw)
    ss.poly(HP(A.spline([(0.1, -0.13), (0.2, -0.07), (0.31, -0.01), (0.32, 0.06), (0.24, 0.11), (0.1, 0.12), (0.12, 0.02)], 6)), fill=COAT)
    ss.poly(HP(A.spline([(0.0, -0.16), (0.02, -0.3), (0.1, -0.34), (0.17, -0.26), (0.12, -0.14)], 6)), fill=HEAD_D, ink=INK, w=iw)
    ss.poly(HP(A.spline([(0.12, -0.3), (0.2, -0.24), (0.2, -0.16), (0.14, -0.2)], 5)), fill=HEAD, ink=INK, w=iw * 0.8)
    nx, ny = HP([(0.325, -0.015)])[0]; ss.circle(nx, ny, s * 0.034, fill=(26, 20, 24), ink=INK, w=2)
    ss.line(HP(A.bez((0.32, 0.05), (0.28, 0.1), (0.22, 0.1), (0.17, 0.07), 6)), INK, max(2, s * 0.01))
    ex, ey = HP([(0.08, -0.05)])[0]; r = s * 0.042 * eye
    if t > 0 and (t % 3.1) > 2.98: ss.line([(ex - r, ey), (ex + r, ey)], INK, max(3, s * 0.014))
    else:
        ss.circle(ex, ey, r * 1.25, fill=(255, 250, 240), ink=INK, w=iw * 0.7)
        ss.circle(ex + r * 0.15, ey, r, fill=(44, 24, 16)); ss.circle(ex - r * 0.15, ey - r * 0.38, r * 0.36, fill=(255, 255, 255))


def stars(seed=1, n=170, top=(6, 12, 30), bot=(20, 44, 78)):
    def mk():
        im = A.vgrad(W, H, [(0, top), (1, bot)]); ss = SS(W, H, s=1); r = np.random.default_rng(seed)
        for _ in range(n):
            q = r.uniform(1.2, 3.6); ss.circle(r.uniform(0, W), r.uniform(0, H), q, fill=(255, 250, 230, int(r.uniform(90, 255))))
        im.alpha_composite(ss.get()); return im
    return cached(("st", seed, top, bot), mk).copy()


def rocket(ss, cx, base, h, flame=0.0, t=0.0):
    """família R-7: corpo central + blocos laterais cônicos"""
    w = h * 0.11
    if flame > 0:
        for k, (c, m) in enumerate(((RED, 1.0), (ORANGE, 0.72), ((255, 240, 150), 0.42))):
            L = h * 0.75 * flame * m * (1 + 0.1 * math.sin(t * 47 + k))
            for dx in (-w * 1.05, 0, w * 1.05):
                ss.poly([(cx + dx - w * 0.5 * m, base), (cx + dx + w * 0.5 * m, base), (cx + dx + w * 0.1, base + L)], fill=c)
    for sg in (-1, 1):
        ss.poly([(cx + sg * w * 1.75, base), (cx + sg * w * 0.5, base), (cx + sg * w * 0.45, base - h * 0.52), (cx + sg * w * 0.6, base - h * 0.52)], fill=STEEL, ink=INK, w=5)
        ss.poly([(cx + sg * w * 1.75, base), (cx + sg * w * 1.2, base), (cx + sg * w * 0.6, base - h * 0.5)], fill=STEEL_D)
    ss.poly([(cx - w * 0.5, base), (cx + w * 0.5, base), (cx + w * 0.62, base - h * 0.6), (cx + w * 0.5, base - h * 0.78), (cx, base - h), (cx - w * 0.5, base - h * 0.78), (cx - w * 0.62, base - h * 0.6)], fill=(226, 230, 230), ink=INK, w=5)
    ss.poly([(cx + w * 0.1, base), (cx + w * 0.5, base), (cx + w * 0.62, base - h * 0.6), (cx + w * 0.5, base - h * 0.78), (cx, base - h)], fill=STEEL)
    ss.line([(cx - w * 0.6, base - h * 0.6), (cx + w * 0.6, base - h * 0.6)], RED, 12)


def pad_scene(t, dog=True):
    img = stars(3, top=(8, 20, 44), bot=(210, 108, 62))
    A.paste_c(img, A.glow(620, ORANGE, 150), 760, 1500)
    ss = SS(W, H, s=2)
    for x in (560, 960): # torres
        ss.line([(x, 1640), (x + (30 if x < 700 else -30), 760)], (40, 34, 50), 18)
        for k in range(8): ss.line([(x - 22, 1600 - k * 100), (x + 46, 1550 - k * 100)], (40, 34, 50), 8)
    rocket(ss, 760, 1600, 1080)
    ss.poly([(0, 1580), (W, 1600), (W, H), (0, H)], fill=(34, 26, 44))
    img.alpha_composite(ss.get())
    for k in range(7):
        u = (t * 0.28 + k / 7) % 1
        A.paste_c(img, A.glow(150, (255, 226, 200), int(110 * math.sin(math.pi * u))), 760 + (k - 3) * 85 + 60 * u, 1610 - 170 * u)
    if dog:
        ss = SS(W, H, s=2); laika(ss, 340, 1265, 820, t=t, look=14 + 2 * math.sin(t * 1.4), eye=1.15); img.alpha_composite(ss.get())
    return img


def hook(ctx, lt):
    return A.cam(pad_scene(lt), zoom=1.03 + 0.012 * lt, cx=560, cy=1100)


def street(ctx, lt):
    img = cached("street", lambda: A.vgrad(W, H, [(0, (28, 40, 78)), (0.65, (110, 122, 160)), (1, (226, 232, 244))])).copy()
    ss = SS(W, H, s=2); o = 26 * lt
    for bx, bh, r in ((120, 760, 90), (330, 980, 120), (560, 700, 84)):
        x = bx - o * 0.4
        ss.rect(x - r * 0.7, 1500 - bh + r, x + r * 0.7, 1500, (54, 58, 98))
        ss.poly(A.spline([(x - r * 0.75, 1500 - bh + r), (x - r, 1500 - bh + r * 0.2), (x, 1500 - bh - r * 1.3), (x + r, 1500 - bh + r * 0.2), (x + r * 0.75, 1500 - bh + r)], 7), fill=(70, 74, 120))
    ss.rect(720 - o, 560, 1300, 1560, (92, 56, 60))
    for j in range(5):
        for i in range(3):
            c = (255, 214, 120) if (i + j) % 3 == 0 else (52, 38, 54)
            ss.rrect(775 + i * 140 - o, 620 + j * 170, 855 + i * 140 - o, 730 + j * 170, 8, fill=c, ink=INK, w=5)
    ss.poly([(0, 1530), (W, 1500), (W, H), (0, H)], fill=(232, 238, 248))
    ss.line([(150, 1560), (150, 640), (260, 610)], INK, 20); img.alpha_composite(ss.get())
    A.paste_c(img, A.glow(330, (255, 214, 130), 190), 270, 640)
    ss = SS(W, H, s=2); laika(ss, 480, 1240, 760, t=lt, harness=False, look=-6)
    r = np.random.default_rng(5)
    for _ in range(90):
        z = r.uniform(0.4, 1.4); ss.circle((r.uniform(0, W) + 40 * math.sin(lt * 2 + z * 9)) % W, (r.uniform(0, H) + lt * 330 * z) % H, 7 * z, fill=(255, 255, 255, 220))
    img.alpha_composite(ss.get()); return A.cam(img, zoom=1.02 + 0.015 * lt)


def cabin_img(t, float_=0.0, hot=0.0):
    img = stars(9)
    ss = SS(W, H, s=2)
    ss.rrect(90, 520, 990, 1800, 200, fill=STEEL_D, ink=INK, w=10)
    ss.rrect(150, 580, 930, 1740, 160, fill=A.mixc((232, 222, 196), (250, 140, 90), hot * 0.75), ink=INK, w=8)
    for k in range(8):
        a = k * math.pi / 4; ss.circle(540 + 415 * math.cos(a), 1160 + 590 * math.sin(a), 13, fill=STEEL, ink=INK, w=4)
    ss.rrect(230, 660, 470, 850, 20, fill=(70, 88, 96), ink=INK, w=6)   # painel
    for k in range(3): ss.circle(285 + k * 65, 755, 22, fill=((80, 220, 140), (255, 210, 70), RED)[k], ink=INK, w=5)
    ss.rrect(640, 660, 850, 830, 20, fill=(70, 88, 96), ink=INK, w=6)
    for k in range(5): ss.line([(665, 690 + k * 27), (825, 690 + k * 27)], (140, 160, 170), 8)
    ss.rrect(165, 1545, 915, 1640, 24, fill=(150, 126, 100), ink=INK, w=6)
    dy = -70 * float_ + 18 * float_ * math.sin(t * 1.5)
    x, y = 440, 1225 + dy
    for px in (190, 890):   # correntes que a prendiam
        ss.line(A.bez((px, 1400), (px + (90 if px < 500 else -90), 1430 - 80 * float_), (x - 40, y + 90), (x - 40, y + 20), 12), INK, 13)
    laika(ss, x, y, 760, t=t, look=4 * math.sin(t * 1.1), eye=1.1)
    if float_ > 0:
        r = np.random.default_rng(8)
        for _ in range(16):
            ss.circle(r.uniform(210, 870) + 30 * math.sin(t + r.uniform(0, 6)), r.uniform(880, 1640) - 40 * float_ * math.sin(t * 0.8 + r.uniform(0, 6)), r.uniform(6, 13), fill=(190, 130, 70), ink=INK, w=3)
    img.alpha_composite(ss.get()); return img


def cabin(ctx, lt):
    return A.cam(cabin_img(lt), zoom=lerp(1.0, 1.14, easeio(lt / max(1, ctx.dur))), cy=1200)


def launch(ctx, lt):
    img = stars(4, top=(8, 18, 44), bot=(250, 130, 60))
    u = (lt / max(1, ctx.dur)) ** 1.7; y = 1560 - 420 * u
    A.paste_c(img, A.glow(700, ORANGE, 220), 540, y + 220)
    ss = SS(W, H, s=2); rocket(ss, 540, y, 980, flame=0.7 + 0.5 * u, t=lt); img.alpha_composite(ss.get())
    for k in range(12):
        v = (lt * 0.8 + k / 12) % 1
        A.paste_c(img, A.glow(210, (255, 236, 214), int(210 * (1 - v))), 540 + (k - 5.5) * 130 * (0.4 + v), 1800 - 90 * v)
    return A.cam(img, zoom=1.06, dx=9 * math.sin(lt * 61), dy=8 * math.cos(lt * 53))


def heart(ctx, lt):
    """Visão: por dentro — ela só escuta o próprio coração"""
    img = cached("hb", lambda: A.vgrad(W, H, [(0, (44, 6, 22)), (0.5, (110, 12, 34)), (1, (30, 4, 18))])).copy()
    ph = (lt * 4) % 1; p = math.exp(-ph * 5)      # 240 bpm = 4 batidas por segundo
    for k in range(3): 
        ss = SS(W, H, s=1); r = 260 + 480 * ((lt * 1.3 + k / 3) % 1); ss.circle(540, 820, r, ink=(255, 110, 110, int(130 * (1 - (r - 260) / 480))), w=12); img.alpha_composite(ss.get())
    s = 15.5 * (1 + 0.13 * p)
    pts = [(540 + s * 16 * math.sin(a) ** 3, 800 - s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in np.linspace(0, 2 * math.pi, 70)[:-1]]
    ss = SS(W, H, s=2); ss.poly(pts, fill=RED, ink=(255, 236, 226), w=12)
    n = int(lerp(103, 240, ease((lt + 0.1) / max(0.5, ctx.wt("240") + 0.2))))
    ss.text((540, 790), str(n), 190, "anton", stroke=10)
    line = []
    for x in range(0, W + 1, 9):
        q = ((x / 270) - lt * 4) % 1; yy = 1500
        if q < 0.06: yy -= 170 * q / 0.06
        elif q < 0.12: yy += lerp(-170, 110, (q - 0.06) / 0.06)
        elif q < 0.17: yy += lerp(110, 0, (q - 0.12) / 0.05)
        line.append((x, yy))
    ss.line(line, (255, 220, 120), 12); img.alpha_composite(ss.get())
    return A.vignette(A.cam(img, zoom=1.02 + 0.03 * p), 0.6)


def float(ctx, lt):
    return A.cam(cabin_img(lt, float_=ease(lt / 0.8)), zoom=1.16, rot=3 * math.sin(lt * 0.9), cy=1200)


def earth(R=760):
    def mk():
        n = 2 * R; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); d = np.hypot(xx - R, yy - R) / R
        v = np.sin(xx / 91 + 1.3 * np.sin(yy / 120)) + np.sin(yy / 73 + 1.7 * np.cos(xx / 140)) + 0.4 * np.sin((xx + yy) / 31)
        c = np.where((v > 0.62)[..., None], np.array([84, 164, 96]), np.array([34, 108, 200])).astype(np.float32)
        cl = np.sin(xx / 60 + 2 * np.sin(yy / 47)) * np.sin(yy / 26 + np.sin(xx / 90)); c[cl > 0.66] = (240, 246, 255)
        c *= np.clip(1.15 - ((xx - R * 0.6) ** 2 + (yy - R * 0.4) ** 2) ** 0.5 / (R * 2.1), 0.2, 1.1)[..., None]
        a = np.clip((1 - d) * R / 2, 0, 1) * 255
        return Image.fromarray(np.dstack([np.clip(c, 0, 255), a]).astype(np.uint8), "RGBA")
    return cached(("earth", R), mk)


def sputnik(ss, x, y, s, rot):
    P = lambda p: A.xf(p, x, y, s, rot)
    for dx in (-0.3, 0.3): ss.line(P([(dx, 0.4), (dx * 2.6, 1.3)]), STEEL, max(3, s * 0.05))
    ss.poly(P([(-0.48, 0.55), (0.48, 0.55), (0.12, -0.7), (-0.12, -0.7)]), fill=STEEL, ink=INK, w=5)
    ss.poly(P([(0.1, 0.55), (0.48, 0.55), (0.12, -0.7), (0.0, -0.7)]), fill=STEEL_D)
    ss.circle(*P([(0, -0.7)])[0], s * 0.15, fill=(255, 226, 150), ink=INK, w=4)


def orbit(ctx, lt):
    img = stars(6); A.paste_c(img, A.glow(960, (90, 170, 255), 150), 540, 1500)
    A.paste_t(img, earth(), 540, 1500, rot=-9 * lt)
    ss = SS(W, H, s=2); u = lt / max(1, ctx.dur); a = lerp(-2.45, -0.75, u)
    pt = lambda b: (540 + 860 * math.cos(b), 1500 + 860 * math.sin(b))
    tr = [pt(b) for b in np.linspace(-2.7, a, 30)]
    ss.line(tr, (255, 222, 40, 210), 9); x, y = pt(a); sputnik(ss, x, y, 120, math.degrees(a) + 180)
    img.alpha_composite(ss.get()); return img


def heat(ctx, lt):
    u = ease(lt / max(0.8, ctx.wt("40")))
    img = cabin_img(lt, float_=1.0, hot=u); img = A.cam(img, zoom=1.12, cx=430, cy=1250)
    img.alpha_composite(Image.new("RGBA", (W, H), (255, 70, 20, int(70 * u))))
    ss = SS(W, H, s=2)
    ss.rrect(890, 480, 1010, 960, 60, fill=(255, 255, 255), ink=INK, w=8); ss.circle(950, 950, 92, fill=(255, 255, 255), ink=INK, w=8)
    ss.circle(950, 950, 66, fill=RED); ss.rrect(922, lerp(840, 540, u), 978, 950, 26, fill=RED)
    ss.text((540, 1760), f"{int(lerp(20, 40, u))}°C", 150, "anton", fill=(255, 240, 120), stroke=10)
    img.alpha_composite(ss.get()); return img


def truth(ctx, lt):
    img = cached("tr", lambda: A.vgrad(W, H, [(0, (38, 46, 60)), (1, (16, 20, 30))])).copy()
    t0 = ctx.beat_t(1) if len(ctx.sc["beats"]) > 1 else ctx.dur * 0.5
    ss = SS(W, H, s=2)
    if lt < t0:
        th = ctx.wt("horas"); w = ease((lt - 0.1) / 0.8)
        ss.text((540, 590), "O QUE DISSERAM", 54, "mont-ExtraBold", fill=(200, 210, 224))
        for k in range(6): ss.rrect(135 + k * 138, 640, 255 + k * 138, 780, 16, fill=(240, 232, 214) if w * 6 > k else (70, 78, 92), ink=INK, w=5)
        for k in range(6): ss.text((195 + k * 138, 712), str(k + 1), 74, "anton", fill=INK)
        ss.text((540, 860), "dias", 64, "anton", fill=(240, 232, 214))
        v = back = ease((lt - th + 0.15) / 0.25)
        ss.text((540, 1400), "O QUE ACONTECEU", 54, "mont-ExtraBold", fill=(200, 210, 224, int(255 * v)))
        ss.circle(540, 1590, 130, fill=(255, 255, 255, int(255 * v)), ink=(*RED, int(255 * v)), w=16)
        for an, L in ((-math.pi / 2, 90), (-math.pi / 2 + lt * 2.2, 62)): ss.line([(540, 1590), (540 + L * math.cos(an), 1590 + L * math.sin(an))], (*INK, int(255 * v)), 14)
    else:
        u = easeio((lt - t0) / max(0.5, ctx.wt("2002") - t0 + 0.15)); y = int(lerp(1957, 2002, u))
        ss.rrect(170, 560, 910, 1050, 40, fill=(246, 240, 226), ink=INK, w=10); ss.rrect(170, 560, 910, 670, 40, fill=RED, ink=INK, w=10)
        for x in (320, 760): ss.rrect(x - 16, 520, x + 16, 610, 12, fill=STEEL, ink=INK, w=5)
        ss.text((540, 860), str(y), 280, "anton", fill=INK)
        ss.text((540, 1500), f"{y - 1957} ANOS", 150, "anton", fill=A.YELLOW, stroke=10); ss.text((540, 1630), "DEPOIS", 70, "anton", stroke=6)
    img.alpha_composite(ss.get()); return A.cam(img, zoom=1.0 + 0.012 * lt)


def loop(ctx, lt):
    tb = ctx.dur - 0.95
    if lt < tb:
        u = lt / tb; img = stars(6); A.paste_c(img, A.glow(700, (90, 170, 255), 130), 540, 2050); A.paste_t(img, earth(), 540, 2150, rot=-5 * lt)
        ss = SS(W, H, s=2); sputnik(ss, lerp(420, 660, u), lerp(980, 720, u), lerp(230, 120, u), 25 + 10 * lt); img.alpha_composite(ss.get()); return img
    k = lt - ctx.dur + 1 / 30
    return A.cam(pad_scene(k), zoom=1.03 + 0.012 * k, cx=560, cy=1100)


def cover_bg(cv): return pad_scene(1.0, dog=False)


def cover_sprite(cv):
    s = cv.get("sprite_s", 820); ss = SS(int(1.25 * s), int(1.45 * s), s=2); laika(ss, 0.66 * s, 0.92 * s, s, t=0.4, eye=1.45, look=10); return ss.get()
