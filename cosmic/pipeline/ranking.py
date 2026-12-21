"""Cosmic Scale — Shorts de ranking "Top 5" (vertical nativo 1080x1920 30fps).
Uso: python3 -I ranking.py rankXX_algo.py out/rankXX [--preview]
Roteiro: TITLE, THEME {accent, accent2, star_col}, HOOK {say, top, sub}, ITEMS [{rank, name, num, unit, source, say, vis{...}}], OUTRO {say}
Visual por item:
  vis.type == "orbits": desenho do Sistema Solar (órbitas em escala) com a estrela crescendo no lugar do Sol até raio vis.au (UA);
                        vis.note = texto curto sobre o que ela engole.
  vis.type == "bignum": só o número grande animado.
  vis.type == "speed": raias de velocidade em escala log (1 km/s -> luz); vis.kms = km/s; item.short = rótulo curto (rank02).
THEME.hook == "streaks": gancho com rastros de velocidade em vez da estrela gigante (rank02).
  vis.type == "moons": lua atual grande em escala + contorno tracejado de Mercúrio + fila das 5 em escala (não reveladas = silhueta "?"); vis.moon, vis.km (rank03).
vis.type == "horizons" / THEME.hook/outro == "horizons": horizontes de eventos em escala fixa contra o Sistema Solar e a Voyager 1 (rank05).
vis.type == "thermo" / THEME.hook == "thermo": termômetro vertical 0–6.000 °C com marcas de referência + planeta brilhando na cor da temperatura (rank04).
THEME.hook == "moons": silhueta "?" do nº 1 dentro do contorno de Mercúrio + as 5 luas orbitando (rank03).
vis.type == "lightyears" / THEME.hook/outro == "lightyears": régua vertical em anos-luz (Sol embaixo, 0–9 a.l.), pulso de luz descendo, estrela grande
  + "a luz que você vê hoje saiu em AAAA" (rank07). HOOK.big = número grande no 1º frame.
vis.type == "glow" / THEME.hook/outro == "glow": horizonte noturno com a estrela no brilho aparente (magnitude) + régua log "quão potente é de verdade" (× Sol);
  vis.lum, vis.ly, vis.col (rank08).
vis.type == "daylight" / THEME.hook/outro == "daylight": planeta com dia/noite e Sol girando em volta (1 volta = 1 dia solar) + contador de dias terrestres + régua linear 0–180 dias com os mundos revelados (rank06).
vis.type == "kelvin" / THEME.hook/outro == "kelvin": régua Kelvin 0–60 K com parede de gelo no zero absoluto e a linha de 2,7 K do espaço vazio;
  o lugar desliza até a sua temperatura e o objeto congela (vis.kind = planet | crater | nebula; vis.k, vis.col) (rank09).
vis.type == "peaks" / THEME.hook/outro == "peaks": régua vertical 0–26 km com Everest e a linha dos aviões (11 km); o perfil da montanha sobe
  da base (vis.kind = shield | central | ridge | block | ocean; vis.km, vis.sea = nível do mar em km, vis.world, vis.world_col) (rank10).
vis.type == "spin" / THEME.hook/outro == "spin": objeto girando (vis.kind = gas | dwarf | rock | pulsar) numa velocidade visível vis.vis_rps,
  com selo "REAL SPEED" / "sped up N×" / "slowed down N×" calculado contra a real (vis.rps = voltas por segundo) + régua log de voltas por
  segundo (1 por dia -> 1.000/s, Terra de referência) (rank11).
vis.type == "wind" / THEME.hook/outro == "wind": planeta com faixas e nuvens correndo numa velocidade visível (log da real) + régua log
  de vento 100–50.000 km/h com marcas de referência (furacão cat. 5, avião, som); vis.kmh, vis.col, vis.r, vis.earth, vis.note (rank12).
vis.type == "crater" / THEME.hook/outro == "crater": cratera vista de cima EM ESCALA (4 px/km) sobre chão rochoso; um rastro cai, a cratera
  abre com flash, borda e anel central (vis.erosion 0–1 apaga a borda das antigas) + barra de uma maratona (42 km) como régua; outro = as 5
  bordas concêntricas em escala com cores vis.ring (rank13).
vis.type == "orbityear" / THEME.hook/outro == "orbityear": órbita do mundo EM ESCALA em volta de um Sol minúsculo (órbita da Terra na mesma escala),
  uma volta com tempo de Kepler (lento longe do Sol) + contador de anos terrestres + "sped up N×" + régua log 1–20.000 anos; vis.a (UA), vis.e,
  vis.yr, vis.col, vis.ang; outro = as 5 órbitas na mesma escala (rank14).
vis.type == "probes" / THEME.hook/outro == "probes": sonda desenhada por código (vis.kind = voyager | pioneer | horizons) + "a luz leva N horas"
  + selo STILL TALKING / SILENT SINCE + trilha Sol -> 180 UA em escala de raiz quadrada (Netuno, fim da bolha do Sol) com a sonda saindo
  do Sol até vis.au; gancho = pulso de luz correndo na trilha até um "?"; outro = as 5 na mesma trilha (rank15).
vis.type == "rocks" / THEME.hook/outro == "rocks": asteroide desenhado por código (contorno irregular por harmônicos vis.lump, crateras,
  vis.spot = manchas claras de Ceres) EM ESCALA (0,72 px/km) girando devagar + barra de 100 km + "dar a volta de carro a 100 km/h: N h";
  gancho = silhueta escura de Ceres com "?"; outro = os 5 lado a lado na mesma escala (rank16).
vis.type == "weigh" / THEME.hook/outro == "weigh": balança: o objeto no prato esquerdo (vis.kind = sun | gas | ringed | ice, vis.col, vis.r)
  contra uma pilha de Terras no direito, o braço nivela enquanto o contador sobe até vis.earths + régua log 1–1.000.000 massas terrestres;
  gancho = Terra sozinha num prato contra "?"; outro = as 5 na régua (rank17).
vis.type == "gravity" / THEME.hook/outro == "gravity": bonequinho numa balança de banheiro sobre a superfície curva do mundo (vis.kind =
  sun | gas | ringed | ice | earth, vis.col), o visor sobe de 70 kg até 70 × g/9,80 e os joelhos dobram (log) + régua log "× gravidade da
  Terra" (½× – 30×) com Vênus/Urano de fora; vis.g em m/s²; gancho = visor piscando "? ? ?" sobre chão escuro; outro = as 5 na régua (rank18).
vis.type == "litre" / THEME.hook/outro == "litre": 1 litro do material médio do planeta despejado num pote de vidro sobre uma balança de
  cozinha (visor sobe até vis.kgl kg) ao lado de uma garrafa de água de 1,00 kg + barra 0–6 kg/L com a linha da água e Saturno (0,69,
  boiaria); gancho = pote vazio com "?" e visor correndo; outro = os 5 potes em fila, cada um na sua balança (rank19).
vis.type == "beads" / THEME.hook/outro == "beads": o planeta numa ESCALA COMUM (raio de Júpiter = 430 px; vis.km = diâmetro equatorial,
  vis.kind = jupiter | ringed | earth | outro, vis.col) e Terras na mesma escala caindo uma a uma num fio sobre o equador, contador até
  vis.earths + contorno tracejado do tamanho do #1; Vênus ao lado da Terra no #5; gancho = disco "?" do tamanho de Júpiter com 11 Terras
  enfileiradas; outro = os 5 lado a lado numa escala menor (rank20).
vis.type == "tilt" / THEME.hook/outro == "tilt": inclinação do eixo. Planeta com faixas girado pela obliquidade (vis.deg) sobre a linha do
  plano da órbita, linha tracejada "reto para cima" + arco transferidor que varre até o eixo com contador de graus + eixo fantasma da
  Terra (23,4°); marcador na superfície mostra o sentido da rotação (vis.retro = gira ao contrário); vis.kind = gas | ice | rock | ringed;
  gancho = planeta "?" com o eixo virando até ficar de cabeça para baixo; outro = os 5 em fila, cada um na sua inclinação (rank21).
vis.type == "equator" / THEME.hook/outro == "equator": velocidade do chão no equador (2π R / dia sideral); planeta em escala de raiz
  quadrada, ponto correndo no equador com velocidade na tela ∝ km/h + barra 0–50.000 km/h com avião e estação espacial (rank28).
vis.type == "lux" / THEME.hook/outro == "lux": coisas mais brilhantes do nosso céu; painel de céu que clareia com log(brilho) (noite -> crepúsculo
  -> luar -> dia), objeto desenhado por código (vis.kind = jupiter | venus | iss | moon | sun; vis.f = × Sirius) com brilho/raios crescendo;
  a estação espacial cruza o céu em arco com rastro + esboço (treliça + painéis); barra log "× mais brilhante que Sirius" 1 -> 10^11 (rank30).
vis.type == "heatlog" / THEME.hook/outro == "heatlog": lugares mais quentes já medidos; barra log 100 °C -> 10 milhões °C colorida como metal em brasa
  (lead 327 / ferro 1.538 de referência, núcleo do Sol tracejado), marcador desliza em log; lugar desenhado por código (vis.kind = mercury | venus |
  io (fonte de lava) | surface | corona (disco escuro de eclipse com raios)) + linhas de calor que tremem mais quanto mais quente; vis.c em °C (rank29).
vis.type == "storm" / THEME.hook/outro == "storm": tempestade vista de cima EM ESCALA com a Terra (vis.km, vis.kind = spiral | oval | hex | band,
  vis.on_earth = desenhada sobre a Terra, vis.planet_km para band) + régua log 1.000 -> 1.000.000 km; gancho = espiral "?"; outro = as 5 (rank26).
vis.type == "pair" / THEME.hook/outro == "pair": a lua do lado do SEU planeta, com o planeta sempre do mesmo tamanho (raio 300 px) e a lua
  em escala com ele (vis.ratio = diâmetro da lua / diâmetro do planeta); a lua sai de trás do planeta e para ao lado, contador "% da
  largura" + barra 0–60%; vis.kind = gas | ringed | earth | ice | dwarf, vis.col (planeta), vis.mcol (lua), vis.pname / vis.mname;
  gancho = planeta escuro com uma lua "?" da metade do tamanho; outro = os 5 pares em fila, planetas iguais (rank22).
vis.type == "swarm" / THEME.hook/outro == "swarm": cada lua conhecida = um ponto girando em volta do planeta (órbitas ilustrativas: internas
  rápidas, externas lentas, algumas inclinadas/ao contrário); os pontos aparecem enquanto o número sobe até vis.n; vis.kind = ringed |
  jupiter | ice | rock, vis.col, vis.r; vis.names = [(nome, raio relativo)] para poucos pontos rotulados (Marte); gancho = planeta escuro
  "?" com 285 pontos; outro = um quadradinho por lua, um bloco por planeta + "todos os outros juntos" (rank23).
vis.type == "touchdown" / THEME.hook/outro == "touchdown": menores mundos já tocados por uma sonda; corpo desenhado por código (vis.shape) em escala com
  um marco (Burj Khalifa / Everest), sonda pousa com poeira + régua log 100 m – 100 km (rank40).
vis.type == "golfball" / THEME.hook/outro == "golfball": coisas mais densas; uma bolinha de golfe (40,7 cm³) do material cai numa balança de
  plataforma, o visor sobe (log) até a massa + "pesa tanto quanto" desenhado por código (vis.eq = sugar | bottle | bowling | cars | pyramids,
  vis.eqn, vis.eqlab) + barra log de densidade 1 -> 10^15 g/cm³ com a água; vis.rho, vis.col, vis.glow; outro = as 5 bolinhas com as massas (rank38).
vis.type == "oval" / THEME.hook/outro == "oval": órbitas mais ovais (excentricidade NASA), cada órbita no MESMO tamanho (semieixo 400 px) na forma real
  sobre um círculo tracejado, Sol no foco, planeta pela equação de Kepler; mais perto / mais longe + variação de luz solar; barra 0–0,22 (rank45).
vis.type == "squash" / THEME.hook/outro == "squash": planetas mais achatados (elipticidade NASA); cada planeta na MESMA largura (raio 300 px)
  e no formato REAL (polar = 300·(1−f)) sobre um círculo tracejado perfeito, superfície girando; lupa no polo norte com zoom até o vão ter
  ~30 px; barra linear 0–10% com a Terra 0,34%; vis.kind = saturn | jupiter | uranus | neptune | mars, vis.spin_h, vis.gap_km (rank44).
vis.type == "dwarfs" / THEME.hook/outro == "dwarfs": cada planeta anão oficial EM ESCALA (0,15 px/km) dentro do contorno tracejado da nossa
  Lua (vis.kind = ceres | makemake | haumea (ovo girando + anel) | eris | pluto (coração), vis.km, vis.col) + faixa em raiz quadrada da
  distância média ao Sol (vis.au) com "a luz do Sol leva N h"; gancho = mundo escuro "?" do tamanho de Plutão dentro da Lua; outro = os 5 em
  fila na mesma escala ao lado da Lua (rank24).
vis.type == "pressure" / THEME.hook/outro == "pressure": manômetro analógico com mostrador LOG (10 µbar -> 100 bar, 7 décadas em 270°, faixa
  verde perto de 1 bar e vermelha acima de 10), o ponteiro varre até a pressão na superfície (vis.bar) com os ponteiros anteriores em
  sombra + faixa do chão do mundo (vis.col) sob um céu cuja névoa segue o log da pressão (vis.sky) e um bonequinho; vis.eq = equivalente
  do dia a dia; gancho = ponteiro se debatendo sobre "? ? ?"; outro = os 5 ponteiros no mesmo mostrador (rank25).
vis.type == "lap" / THEME.hook/outro == "lap": velocidade orbital. Órbitas vistas de cima (inclinadas, raio ∝ raiz de UA); o planeta corre a volta com
  rastro, velocidade LINEAR na tela proporcional aos km/s reais (vis.kms, vis.au, vis.col, vis.r, vis.ph; vis.you = "YOU ARE HERE"); fantasmas dos
  já revelados nas suas raias + barra 0–50 km/s (bala ~1, estação espacial 7,7) + "Nova York -> Londres em N min"; gancho = 5 "?" correndo em volta
  de um Sol minúsculo; outro = os 5 correndo juntos com km/h (rank27).
vis.type == "ages" / THEME.hook/outro == "ages": coisas mais antigas já encontradas; linha do tempo Big Bang -> hoje (bilhões de anos, linear,
  com "Earth forms" 4,54) e marcador que volta no tempo até vis.gyr; objeto desenhado por código (vis.kind = zircon | meteorite | oldstar |
  galaxy | cmb); gancho = mapa oval escuro "?"; outro = os 5 ícones sobre a linha do tempo (rank32).
vis.type == "web" / THEME.hook/outro == "web": maiores estruturas do universo; painel de teia cósmica desenhado por código (fbm em cristas +
  galáxias) com a estrutura traçada por cima (vis.kind = basin (Laniakea, linhas de fluxo + "YOU ARE HERE") | wall | arc | quasars (73) | grb
  (clarões)) + régua linear 0–12 bilhões de anos-luz com a linha "grande demais" ~1,2 (Yadav 2010) e seta "93" do universo visível; vis.gly;
  gancho = teia escura "?"; outro = as 5 barras empilhadas na régua + "WHICH ONE IS REAL?" (rank33).
vis.type == "lake" / THEME.hook/outro == "lake": maiores lagos do Sistema Solar (Terra x Titã); lago desenhado por código numa ESCALA COMUM de
  área sobre terreno (vis.world = earth | titan, vis.stretch, vis.rot, vis.seed), lagos anteriores tracejados + barra 0–420 mil km² (rank35).
vis.type == "rings" / THEME.hook/outro == "rings": maiores sistemas de anéis (alcance a partir do planeta); disco de anéis inclinado desenhado
  por código em escala própria (vis.r0/r1/rp em km, vis.gaps, vis.kind = main | dust | many, vis.tilt2 = inclinação extra do anel de Febe,
  vis.unseen = corpo "?") + órbita da Lua tracejada NA MESMA ESCALA quando cabe + régua log 50 mil -> 200 milhões de km com Lua,
  Sol->Mercúrio e Sol->Terra; gancho = anéis escuros com "?"; outro = os 5 alcances empilhados (rank34).
vis.type == "albedo" / THEME.hook/outro == "albedo": luas mais brilhantes (albedo geométrico, Hubble/Verbiscer 2007); lua gelada com brilho ∝ albedo
  (mesma exposição), feixe de sol entrando e feixe refletido de largura ∝ albedo, nossa Lua (12%) pequena ao lado + barra linear 0–140% com a linha de 100% (rank43).
vis.type == "eyepiece" / THEME.hook/outro == "eyepiece": maiores planetas NO NOSSO CÉU (diâmetro aparente máximo, NASA); planeta numa ocular
  de telescópio com a MESMA ampliação (Vênus 66″ = 400 px) na fase em que parece maior + borda da Lua cheia na mesma escala + barra 0–70″ (rank42).
vis.type == "basin" / THEME.hook/outro == "basin": maiores bacias de impacto do Sistema Solar; o mundo (vis.world = mercury | moon | mars) numa
  ESCALA COMUM (0,11 px/km), meteoro + clarão + anéis abrindo até a corda projetada 2R·sen(D/2R) (vis.buried = borda tracejada, Utopia);
  barra linear 0–3.600 km com a largura da Lua inteira; outro = as 5 bordas planas na mesma escala dentro da Lua tracejada (rank41).
Tudo desenhado por código; narração Kokoro (VOICE, padrão af_heart); legenda grande queimada.
vis.type == "plume" / THEME.hook/outro == "plume": vista lateral do chão + eixo de altura LOG 1–20.000 km (Everest, estação espacial, largura da
  Terra); pluma de partículas por vis.kind = column | mushroom | spray | umbrella | fan, vis.col, vis.ground, vis.r_km (inset do mundo EM ESCALA
  com a pluma); plumas anteriores tracejadas; outro = 5 barras no mesmo eixo (rank36).
vis.type == "nova" / THEME.hook/outro == "nova": supernovas mais brilhantes já vistas; painel de céu desenhado por código (vis.site = pagoda |
  tower | dome no horizonte), a "estrela nova" acende com brilho de magnitude vis.mag ao lado de Sírius e Vênus na MESMA regra de brilho
  (raio ~ fluxo^0,18); vis.day = o céu clareia para dia e ela continua visível; barra de magnitude +6 -> −8 (Polaris, Sírius, Vênus);
  vis.date / vis.where no canto; outro = as 5 lado a lado + na barra (rank37).
"""
import sys, os, re, math, json, subprocess, importlib.util, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render as R

W, H, FPS = 1080, 1920, 30
HANDLE = "@universeinscale"
F, ease, easeio, mix, lerp = R.F, R.ease, R.easeio, R.mix, R.lerp
ORB = [("Mercury", 0.387), ("Venus", 0.723), ("Earth", 1.0), ("Mars", 1.524), ("Jupiter", 5.203), ("Saturn", 9.537)]
CX, CY, PX_AU = W / 2, 860, 42.0

def load(path):
    spec = importlib.util.spec_from_file_location("rk", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

_bg = None
def bg(t, theme):
    global _bg
    if _bg is None:
        im = R.make_starfield(W, H + 200, 2600, 33).convert("RGBA")
        g = np.zeros((H + 200, W, 4), np.uint8); yy = np.linspace(0, 1, H + 200)[:, None]
        c = np.array(theme.get("tint", (90, 20, 40)), np.float32)
        g[..., :3] = c; g[..., 3] = (np.clip(1 - np.abs(yy - 0.5) * 2, 0, 1) * 70).astype(np.uint8)
        im.alpha_composite(Image.fromarray(g, "RGBA")); _bg = im
    oy = int(t * 8) % 200
    return _bg.crop((0, oy, W, oy + H))

_star = {}
def star_sprite(r, col):
    r = max(2, int(r)); key = (r, col)
    if key not in _star:
        size = int(r * 2.8) + 8
        c0 = tuple(min(255, int(v * 1.25 + 40)) for v in col)
        spr = R.radial(size, [(0, c0 + (255,)), (0.55 / 1.4, col + (255,)), (0.98 / 1.4, tuple(int(v * 0.7) for v in col) + (255,)),
                              (1.0 / 1.4, tuple(int(v * 0.7) for v in col) + (255,)), (1.08 / 1.4, col + (110,)), (1.0, col + (0,))])
        if r > 30:  # convective cells
            rng = np.random.default_rng(r); n = Image.fromarray((rng.random((44, 44)) * 255).astype(np.uint8)).resize((size, size), Image.BICUBIC).filter(ImageFilter.GaussianBlur(max(1, size // 120)))
            a = np.asarray(spr, np.float32); nz = np.asarray(n, np.float32)[..., None] / 255
            yy, xx = np.mgrid[0:size, 0:size]; inside = (np.hypot(xx - size / 2, yy - size / 2) < r)[..., None]
            a[..., :3] = np.where(inside, a[..., :3] * (0.86 + 0.24 * nz), a[..., :3])
            spr = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
        _star[key] = spr
    return _star[key]

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(img, xy, s, size, col, w="Black", a=1.0, anchor="mm", stroke=0):
    if a <= 0: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((xy[0] + 4, xy[1] + 6), s, font=F(size, w), fill=(0, 0, 0, int(170 * a)), anchor=anchor)
    d.text(xy, s, font=F(size, w), fill=tuple(col) + (int(255 * a),), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))
    img.alpha_composite(lay)

def orbits(img, star_au, prog, col, accent, t):
    d = ImageDraw.Draw(img)
    rs = star_au * PX_AU * ease(prog)
    for name, au in ORB:
        rr = au * PX_AU; eaten = rs >= rr
        oc = (150, 60, 50) if eaten else (90, 110, 160)
        for k in range(0, 360, 4 if au > 2 else 8):
            d.arc([CX - rr, CY - rr, CX + rr, CY + rr], k, k + 2.5, fill=oc, width=2)
    # asteroid belt
    rng = random.Random(5)
    for _ in range(260):
        a = rng.uniform(0, 6.283); au = rng.uniform(2.2, 3.3); x, y = CX + au * PX_AU * math.cos(a), CY + au * PX_AU * math.sin(a)
        d.point((x, y), fill=(120, 110, 100))
    if rs > 1: R.paste_c(img, star_sprite(rs, col), CX, CY)
    else: R.paste_c(img, R.sun_sprite(6), CX, CY)
    d = ImageDraw.Draw(img)
    for i, (name, au) in enumerate(ORB):
        rr = au * PX_AU; ang = -2.2 + i * 0.95 + t * 0.15 / max(0.4, au)
        x, y = CX + rr * math.cos(ang), CY + rr * math.sin(ang)
        eaten = rs >= rr
        if not eaten:
            R.paste_c(img, R.planet_sprite(max(4, R.PRAD[name] // 3), R.PCOL[name], light=(math.cos(ang + math.pi), math.sin(ang + math.pi)), earth=(name == "Earth")), x, y)
        d = ImageDraw.Draw(img)
        if au >= 1.5 or not eaten:
            lab = name + (" (inside)" if eaten else "")
            if au >= 5:
                d.text((CX + rr * 0.72 + 4, CY - rr * 0.72 - 6), lab, font=F(30, "Bold"), fill=(255, 120, 100) if eaten else (200, 210, 235), anchor="lm")
        if eaten and au < 2:
            pass
    # little "Sun" reference marker
    d.text((W - 60, 430), "orbits to scale", font=F(26, "SemiBold"), fill=(150, 160, 190), anchor="rm")

ALL_ITEMS = []
C_KMS = 299792.458
def speed_lanes(img, it, th, t, dur):
    acc = tuple(th["accent"]); acc2 = tuple(th["accent2"])
    x0, x1 = 120, W - 110
    lx = lambda kms: x0 + (x1 - x0) * math.log10(max(1, kms)) / math.log10(C_KMS)
    d = ImageDraw.Draw(img)
    # light line
    d.line([(x1, 450), (x1, 1200)], fill=(255, 240, 160), width=4)
    d.text((x1, 425), "LIGHT", font=F(30, "Black"), fill=(255, 240, 160), anchor="rm")
    for k, lab in [(1, "1 km/s"), (100, "100"), (10000, "10,000")]:
        xx = lx(k); d.line([(xx, 1200), (xx, 1215)], fill=(120, 140, 170), width=2)
        d.text((xx, 1232), lab, font=F(24, "SemiBold"), fill=(120, 140, 170), anchor="mm")
    d.text((W / 2, 1268), "log scale: each tick = 100x faster", font=F(24, "SemiBold"), fill=(120, 140, 170), anchor="mm")
    for o in sorted(ALL_ITEMS, key=lambda x: x["rank"]):
        r = o["rank"]
        if r < it["rank"]: continue
        y = 510 + (r - 1) * 145; cur = r == it["rank"]
        tgt = lx(o["vis"]["kms"])
        p = ease((t - 0.4) / 1.6) if cur else 1.0
        xe = lerp(x0, tgt, p)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay)
        d2.rounded_rectangle([x0, y - 20, x1, y + 20], 20, fill=(20, 40, 70, 150))
        col = acc if cur else (70, 110, 150)
        d2.rounded_rectangle([x0, y - 20, max(x0 + 40, xe), y + 20], 20, fill=col + (255 if cur else 190,))
        if cur:
            for k in range(10):
                xx = xe - 26 * k
                if xx > x0: d2.ellipse([xx - 9, y - 9, xx + 9, y + 9], fill=(255, 255, 255, int(220 * (1 - k / 10))))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img)
        d.text((x0 + 10, y - 46), f"#{r}  {o.get('short', o['name'])}", font=F(32 if cur else 28, "ExtraBold" if cur else "Bold"), fill=(255, 255, 255) if cur else (150, 170, 200), anchor="lm")


# ---------- rank03: moons to scale ----------
MOON_LOOK = {  # base colour, spot colour, spot count, spot size range, style
 "Moon": ((150, 150, 155), (95, 95, 105), 26, (0.05, 0.22), "maria"),
 "Io": ((225, 200, 95), (160, 70, 30), 60, (0.02, 0.08), "volcano"),
 "Callisto": ((95, 80, 65), (210, 205, 195), 140, (0.01, 0.05), "craters"),
 "Titan": ((215, 150, 60), (190, 120, 45), 0, (0, 0), "haze"),
 "Ganymede": ((140, 128, 112), (185, 175, 160), 40, (0.04, 0.18), "grooves"),
}
_moon = {}
def moon_sprite(name, r, dim=False):
    r = max(4, int(r)); key = (name, r, dim)
    if key in _moon: return _moon[key]
    base, spot, n, (s0, s1), style = MOON_LOOK[name]
    pad = int(r * 0.25) + 4; size = 2 * r + 2 * pad
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    nx, ny = (xx - size / 2) / r, (yy - size / 2) / r
    rr = nx ** 2 + ny ** 2; inside = rr <= 1; nz = np.sqrt(np.clip(1 - rr, 0, 1))
    shade = np.clip((nx * -0.7 + ny * -0.45 + nz * 0.6) / 1.04, 0, 1) * 0.9 + 0.1
    rgb = np.zeros((size, size, 3), np.float32); rgb[:] = base
    rng = np.random.default_rng(len(name) * 7 + 3)
    lo = Image.fromarray((rng.random((24, 24)) * 255).astype(np.uint8)).resize((size, size), Image.BICUBIC)
    noise = np.asarray(lo, np.float32)[..., None] / 255
    rgb *= 0.82 + 0.3 * noise
    for _ in range(n):
        cx, cy = rng.uniform(-0.9, 0.9, 2); s = rng.uniform(s0, s1)
        dd = np.hypot(nx - cx, ny - cy)
        if style == "craters":
            m = np.clip(1 - dd / s, 0, 1) ** 0.6; rgb = rgb * (1 - m[..., None] * 0.8) + np.array(spot) * m[..., None] * 0.8
        elif style == "volcano":
            m = np.clip(1 - dd / s, 0, 1); col = spot if rng.random() < 0.6 else (40, 30, 25)
            rgb = rgb * (1 - m[..., None]) + np.array(col) * m[..., None]
        elif style == "grooves":
            m = np.clip(1 - dd / s, 0, 1) ** 1.5; rgb = rgb * (1 - m[..., None] * 0.55) + np.array(spot) * m[..., None] * 0.55
        else:
            m = np.clip(1 - dd / s, 0, 1) ** 1.2; rgb = rgb * (1 - m[..., None] * 0.6) + np.array(spot) * m[..., None] * 0.6
    if style == "haze":
        band = (np.sin(ny * 9 + noise[..., 0] * 2) * 0.5 + 0.5)[..., None]
        rgb = rgb * (0.9 + 0.12 * band)
    rgb = rgb * shade[..., None]
    a = np.where(inside, 255, 0).astype(np.float32)
    if style == "haze":  # thick atmosphere halo
        dd = np.sqrt(rr); gl = np.clip((1.12 - dd) / 0.12, 0, 1) * (dd > 1)
        rgb = np.where((dd > 1)[..., None], np.array((235, 170, 80), np.float32), rgb); a = np.maximum(a, gl * 150)
    if dim: rgb = rgb * 0.0 + 18; a = np.where(inside, 255, 0).astype(np.float32)
    img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA")
    _moon[key] = img; return img

MERCURY_KM = 4879
def dashed_circle(d, cx, cy, r, col, w=3, step=6):
    for k in range(0, 360, step): d.arc([cx - r, cy - r, cx + r, cy + r], k, k + step * 0.55, fill=col, width=w)

def moons_vis(img, it, th, t, dur):
    acc = tuple(th["accent"]); acc2 = tuple(th["accent2"])
    km = it["vis"]["km"]; KM1 = max(o["vis"]["km"] for o in ALL_ITEMS)
    # big moon (radius proportional to its true size) + Mercury dashed outline as reference
    cx, cy = W / 2, 700; R1 = 255
    rr = R1 * km / KM1 * (0.85 + 0.15 * ease((t - 0.2) / 1.2))
    R.paste_c(img, moon_sprite(it["vis"]["moon"], rr), cx, cy, ease(t / 0.4))
    d = ImageDraw.Draw(img)
    rm = R1 * MERCURY_KM / KM1; q = ease((t - 1.0) / 0.6)
    if q > 0:
        dashed_circle(d, cx, cy, rm, mix((5, 7, 15), (255, 255, 255), q * 0.85), 3)
        d.text((cx + rm * 0.72 + 14, cy - rm * 0.72 - 14), "Mercury", font=F(30, "Bold"), fill=mix((5, 7, 15), (230, 230, 240), q), anchor="lb")
    # lineup to scale (unrevealed = silhouettes with "?")
    order = sorted(ALL_ITEMS, key=lambda o: o["vis"]["km"]); tot = sum(o["vis"]["km"] for o in order); gap = 34
    s = (W - 140 - gap * (len(order) - 1)) / tot; x = 70
    for o in order:
        r = o["vis"]["km"] * s / 2; xc = x + r; yc = 1190 - r; x += 2 * r + gap
        revealed = o["rank"] >= it["rank"]; cur = o["rank"] == it["rank"]
        R.paste_c(img, moon_sprite(o["vis"]["moon"], r, dim=not revealed), xc, yc)
        d = ImageDraw.Draw(img)
        if not revealed:
            d.ellipse([xc - r, yc - r, xc + r, yc + r], outline=(90, 100, 120), width=2)
            d.text((xc, yc), "?", font=F(int(r * 0.9), "Black"), fill=(110, 120, 140), anchor="mm")
        if cur: d.ellipse([xc - r - 8, yc - r - 8, xc + r + 8, yc + r + 8], outline=acc, width=5)
        d.text((xc, 1222), o.get("short", o["name"]) if revealed else f"#{o['rank']}", font=F(26, "ExtraBold" if cur else "Bold"),
               fill=acc if cur else ((200, 205, 220) if revealed else (110, 120, 140)), anchor="mm")
    d.line([(70, 1192), (W - 70, 1192)], fill=(70, 80, 100), width=2)

# ---- 07/11: vis "thermo" (vertical thermometer 0–6,000 °C with reference marks + glowing planet) ----
TH_MAX = 6000
TH_REF = [(327, "lead melts"), (1200, "lava"), (1538, "iron melts"), (5500, "Sun's surface")]
def temp_col(c):
    stops = [(0, (120, 60, 40)), (500, (230, 90, 40)), (2000, (255, 150, 50)), (3500, (255, 220, 140)), (5000, (230, 240, 255))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if c <= b: return mix(ca, cb, (c - a) / (b - a))
    return stops[-1][1]

def thermo(img, temp, th, t, revealed=(), show_q=False):
    acc = tuple(th["accent"]); x, y0, y1 = 190, 1240, 480
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 34, y1 - 30, x + 34, y0 + 20], 34, fill=(25, 22, 30), outline=(200, 200, 215), width=4)
    d.ellipse([x - 62, y0 - 20, x + 62, y0 + 104], fill=(25, 22, 30), outline=(200, 200, 215), width=4)
    yt = lerp(y0, y1, min(1, temp / TH_MAX))
    for k in range(int(y0) + 40, int(yt), -6):
        c = temp_col(lerp(0, TH_MAX, (y0 - k) / (y0 - y1))); d.rectangle([x - 20, k - 6, x + 20, k], fill=c)
    d.ellipse([x - 46, y0 - 4, x + 46, y0 + 88], fill=temp_col(temp))
    for c, lab in TH_REF:
        yy = lerp(y0, y1, c / TH_MAX); d.line([(x + 40, yy), (x + 70, yy)], fill=(160, 165, 185), width=3)
        d.text((x + 80, yy), f"{lab} · {c:,} °C", font=F(26, "SemiBold"), fill=(170, 175, 195), anchor="lm")
    for name, c in revealed:
        yy = lerp(y0, y1, c / TH_MAX); d.line([(x - 70, yy), (x - 40, yy)], fill=acc, width=4)
    return yt

def planet_glow(img, cx, cy, r, temp, t):
    col = temp_col(temp)
    R.paste_c(img, R.radial(int(r * 3.2), [(0, col + (110,)), (0.5, col + (40,)), (1, col + (0,))]), cx, cy)
    spr = R.planet_sprite(int(r), col, light=(-0.9, -0.5))
    R.paste_c(img, spr, cx, cy)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(int(temp))
    for i in range(10):  # heat bands
        yy = cy - r + (i + 0.5) * 2 * r / 10 + 4 * math.sin(t * 2 + i)
        hw = math.sqrt(max(0, r * r - (yy - cy) ** 2))
        d.line([(cx - hw, yy), (cx + hw, yy)], fill=mix(col, (255, 255, 255), 0.4) + (40,), width=3)
    img.alpha_composite(lay)

def thermo_vis(img, it, th, t, dur):
    temp = it["vis"]["c"] * easeio((t - 0.4) / 1.6)
    rev = [(o["short"], o["vis"]["c"]) for o in ALL_ITEMS if o["rank"] > it["rank"]]
    yt = thermo(img, temp, th, t, rev)
    d = ImageDraw.Draw(img)
    d.line([(234, yt), (420, yt)], fill=tuple(th["accent"]), width=3)
    planet_glow(img, 760, 820, it["vis"].get("r", 190), it["vis"]["c"], t)
    if it["vis"].get("note"):
        for i, l in enumerate(wrap(it["vis"]["note"], F(36, "ExtraBold"), 440)):
            text(img, (800, 1085 + i * 46), l, 36, (255, 225, 200), w="ExtraBold", a=ease((t - 1.5) / 0.5))

# ---- rank05: event horizons to one fixed scale vs the Solar System ----
HZ_CX, HZ_CY, HZ_PX = W / 2, 850, 375 / 1974.0
_bhring = {}
def bh_disk(img, cx, cy, r, t, a=1.0, col=(255, 170, 90), acc=(185, 140, 255)):
    r = max(3, r); k = int(r)
    if k not in _bhring:
        size = int(r * 2.9) + 8
        _bhring[k] = R.radial(size, [(0, (0, 0, 0, 255)), (0.98 / 1.45, (0, 0, 0, 255)), (1.0 / 1.45, (255, 235, 200, 255)),
                                      (1.06 / 1.45, col + (230,)), (1.25 / 1.45, acc + (90,)), (1.0, acc + (0,))])
    R.paste_c(img, _bhring[k], cx, cy, a)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(3):  # shimmering photon-ring arcs
        st = (t * 60 + i * 120) % 360
        d.arc([cx - r * 1.03, cy - r * 1.03, cx + r * 1.03, cy + r * 1.03], st, st + 50, fill=(255, 250, 235, int(200 * a)), width=max(2, int(r * 0.03)))
    img.alpha_composite(lay)

def solar_ref(img, t, a=1.0, labels=True, cy=None):
    d = ImageDraw.Draw(img); cx, cy = HZ_CX, (cy or HZ_CY)
    rv = 171 * HZ_PX; rn = 30 * HZ_PX
    for k in range(0, 360, 10): d.arc([cx - rv, cy - rv, cx + rv, cy + rv], k, k + 5, fill=(120, 230, 255, int(255 * a)), width=3)
    d.ellipse([cx - rn, cy - rn, cx + rn, cy + rn], fill=(255, 200, 90))
    if labels:
        d.line([(cx + rv * 0.7, cy - rv * 0.7), (cx + 230, cy - 210)], fill=(120, 230, 255), width=2)
        d.text((cx + 240, cy - 230), "Voyager 1 · 49 years of flight", font=F(30, "Bold"), fill=(120, 230, 255), anchor="lm")
        d.line([(cx, cy + rn), (cx - 200, cy + 230)], fill=(255, 200, 90), width=2)
        d.text((cx - 200, cy + 255), "our whole solar system", font=F(30, "Bold"), fill=(255, 210, 120), anchor="mm")

def horizons_vis(img, it, th, t, dur):
    acc = tuple(th["accent"]); d = ImageDraw.Draw(img)
    prev = sorted([o for o in ALL_ITEMS if o["rank"] > it["rank"]], key=lambda o: o["vis"]["au"])
    r = it["vis"]["au"] * HZ_PX * easeio((t - 0.4) / 1.6)
    if r > 3: bh_disk(img, HZ_CX, HZ_CY, r, t, col=tuple(th["star_col"]), acc=acc)
    d = ImageDraw.Draw(img)
    for o in prev:
        r = o["vis"]["au"] * HZ_PX
        for k in range(0, 360, 6): d.arc([HZ_CX - r, HZ_CY - r, HZ_CX + r, HZ_CY + r], k, k + 3, fill=(170, 150, 220), width=3)
        d.text((HZ_CX, HZ_CY - r + 22), o["short"], font=F(24, "Bold"), fill=(200, 185, 245), anchor="mm")
    solar_ref(img, t, labels=(it["rank"] >= 4 or t < 3))
    if it["vis"].get("note"):
        for i, l in enumerate(wrap(it["vis"]["note"], F(40, "ExtraBold"), W - 160)):
            text(img, (W / 2, 1300 + i * 50 - 40), l, 40, (235, 225, 255), w="ExtraBold", a=ease((t - 1.8) / 0.5))


# ---------------- rank06: "daylight" (length of a solar day) ----------------
_tex = {}
def world_tex(name, r, col):
    key = (name, int(r))
    if key not in _tex:
        r = int(r); size = 2 * r + 4
        yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
        nx, ny = (xx - size / 2) / r, (yy - size / 2) / r; rr = nx ** 2 + ny ** 2
        rng = np.random.default_rng(sum(map(ord, name)))
        def noise(n, blur):
            im = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((size, size), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
            return np.asarray(im, np.float32) / 255 - 0.5
        base = np.zeros((size, size, 3), np.float32); base[:] = col
        if name == "Venus":   # cloud bands
            band = np.sin(ny * 9 + noise(8, 3) * 5) * 0.12
            base *= (1 + band)[..., None]
        elif name == "Iapetus":  # two-tone: dark leading half
            dark = (nx + noise(10, 4) * 0.6) < -0.1
            base[dark] = (52, 40, 30)
        else:  # cratered rock / ice
            n2 = noise(24, 1.5) * 0.35 + noise(8, 4) * 0.25
            base *= (1 + n2)[..., None]
            for _ in range(int(r / 6)):
                cx, cy, cr = rng.uniform(-0.8, 0.8), rng.uniform(-0.8, 0.8), rng.uniform(0.03, 0.12)
                m = ((nx - cx) ** 2 + (ny - cy) ** 2) < cr ** 2; base[m] *= 0.82
        nz = np.sqrt(np.clip(1 - rr, 0, 1))
        _tex[key] = (np.clip(base, 0, 255), nx, ny, nz, rr <= 1)
    return _tex[key]

def day_planet(img, name, cx, cy, r, col, ang, a=1.0):
    """planet lit by a Sun at angle ang (radians, screen plane, slightly from the viewer) -> day/night terminator"""
    base, nx, ny, nz, inside = world_tex(name, r, col)
    lx, ly, lz = math.cos(ang), math.sin(ang), 0.25; ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    sh = np.clip((nx * lx + ny * ly + nz * lz) / ln, 0, 1)
    sh = np.clip(sh * 1.6, 0, 1) ** 0.7 * 0.94 + 0.06
    rgb = base * sh[..., None]
    al = np.where(inside, 255 * a, 0)
    spr = Image.fromarray(np.dstack([rgb, al]).astype(np.uint8), "RGBA")
    img.alpha_composite(spr, (int(cx - spr.width / 2), int(cy - spr.height / 2)))

DL_CX, DL_CY, DL_R = W / 2, 760, 230
DL_X0, DL_X1, DL_Y, DL_MAX = 110, W - 110, 1215, 180.0

def day_ruler(img, th, cur=None, prog=1.0, a=1.0):
    d = ImageDraw.Draw(img); acc = tuple(th["accent"])
    d.line([(DL_X0, DL_Y), (DL_X1, DL_Y)], fill=(110, 118, 130), width=4)
    for k in range(0, 181, 30):
        x = lerp(DL_X0, DL_X1, k / DL_MAX); d.line([(x, DL_Y - 10), (x, DL_Y + 10)], fill=(140, 148, 160), width=3)
        d.text((x, DL_Y + 34), f"{k}", font=F(26, "Bold"), fill=(150, 158, 170), anchor="mm")
    d.text((DL_X1, DL_Y - 34), "Earth days", font=F(26, "Bold"), fill=(150, 158, 170), anchor="rm")
    for j, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["vis"]["days"])):
        if cur is not None and o["rank"] < cur["rank"]: continue
        v = o["vis"]; days = v["days"] * (prog if o is cur else 1)
        x = lerp(DL_X0, DL_X1, days / DL_MAX); c = tuple(v["col"]) if o is cur else (150, 158, 170)
        d.rounded_rectangle([DL_X0, DL_Y - 7, x, DL_Y + 7], 7, fill=c if o is cur else None)
        d.ellipse([x - 13, DL_Y - 13, x + 13, DL_Y + 13], fill=c, outline=(20, 22, 26), width=3)
        if o is not cur: d.text((x, DL_Y - 34 - 28 * (j % 2)), o["short"], font=F(22, "Bold"), fill=(170, 176, 188), anchor="mm")

def sun_around(img, ang, rad, a=1.0):
    sx, sy = DL_CX + rad * math.cos(ang), DL_CY + rad * math.sin(ang)
    R.paste_c(img, R.sun_sprite(16), sx, sy, a)
    return sx, sy

def daylight_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"])
    p = easeio((t - 0.5) / max(1.5, dur * 0.7))          # one full Sun loop = one solar day, over the segment
    ang = -math.pi / 2 + p * 2 * math.pi
    d = ImageDraw.Draw(img); orb = DL_R + 95
    for k in range(0, 360, 8): d.arc([DL_CX - orb, DL_CY - orb, DL_CX + orb, DL_CY + orb], k, k + 4, fill=(90, 96, 110), width=2)
    d.arc([DL_CX - orb, DL_CY - orb, DL_CX + orb, DL_CY + orb], -90, -90 + 360 * p, fill=acc, width=6)
    sun_around(img, ang, orb)
    day_planet(img, it["short"], DL_CX, DL_CY, DL_R, tuple(v["col"]), ang)
    d = ImageDraw.Draw(img)
    d.text((DL_CX, DL_CY - orb - 46), "sunrise → sunrise", font=F(30, "Bold"), fill=(205, 210, 220), anchor="mm")
    day_ruler(img, th, it, prog=p)
    if v.get("note"):
        text(img, (W / 2, 1300), v["note"], 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.6) / 0.5))


# ---- rank07: "lightyears" — vertical light-year ruler from the Sun (bottom) up to 9 ly; light pulse climbing; year the light left
LY_X, LY_Y0, LY_Y1, LY_MAX = 250, 1190, 480, 9.0
def ly_y(d): return lerp(LY_Y0, LY_Y1, d / LY_MAX)
def ly_ruler(img, th, shown, cur=None, t=0.0, pulse=None, labels=True):
    acc = tuple(th["accent"]); d = ImageDraw.Draw(img)
    d.line([(LY_X, LY_Y0), (LY_X, LY_Y1 - 20)], fill=(110, 120, 150), width=4)
    for k in range(0, 10):
        y = ly_y(k); d.line([(LY_X - 18, y), (LY_X, y)], fill=(110, 120, 150), width=3)
        d.text((LY_X - 30, y), f"{k}", font=F(30, "Bold"), fill=(150, 160, 190), anchor="rm")
    d.text((LY_X - 30, LY_Y1 - 60), "light-years", font=F(28, "Bold"), fill=(150, 160, 190), anchor="lm")
    R.paste_c(img, R.sun_sprite(14), LY_X, LY_Y0)
    d = ImageDraw.Draw(img)
    if labels: d.text((LY_X + 40, LY_Y0 + 4), "the Sun (you are here)", font=F(30, "Bold"), fill=(255, 220, 160), anchor="lm")
    if pulse is not None:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); y = ly_y(pulse)
        for k in range(16): dl.ellipse([LY_X - 9, y + k * 9 - 9, LY_X + 9, y + k * 9 + 9], fill=acc + (int(220 * (1 - k / 16)),))
        img.alpha_composite(lay)
    for o in shown:
        y = ly_y(o["vis"]["ly"]); c = tuple(o["vis"]["col"]); big = cur is not None and o is cur
        d = ImageDraw.Draw(img); d.line([(LY_X, y), (LY_X + 60, y)], fill=c, width=3)
        R.paste_c(img, star_sprite(13 if big else 8, c), LY_X + 80, y)
        d = ImageDraw.Draw(img); ly = o["vis"]["ly"]; yo = 16 if 4.2 < ly < 4.3 else (-14 if 4.3 <= ly < 4.4 else 0)
        if labels: d.text((LY_X + 110, y + yo), f'{o["short"]}  {o["vis"]["ly"]:g}', font=F(34 if big else 28, "ExtraBold" if big else "Bold"), fill=acc if big else (200, 205, 220), anchor="lm")

def lightyears_vis(img, it, th, t, dur):
    v = it["vis"]; order = sorted(ALL_ITEMS, key=lambda o: -o["rank"])
    shown = order[:order.index(it) + 1]
    p = easeio((t - 0.4) / max(1.2, dur * 0.6))
    ly_ruler(img, th, shown, cur=it, t=t, pulse=v["ly"] * (1 - p))
    cx, cy = 850, 760; rr = v.get("r", 120) * (0.97 + 0.03 * math.sin(t * 3))
    R.paste_c(img, star_sprite(int(rr), tuple(v["col"])), cx, cy)
    if v.get("pair"):
        cx -= 50; R.paste_c(img, star_sprite(int(rr * 0.75), tuple(v["pair"])), cx + rr * 0.95, cy + rr * 0.75)
    yr = 2026.86 - v["ly"]
    text(img, (cx, cy + 260), "the light you see tonight", 34, (205, 210, 225), w="Bold", a=ease((t - 1.0) / 0.4))
    text(img, (cx, cy + 320), f"left it in {int(yr)}", 58, tuple(th["accent"]), a=ease((t - 1.2) / 0.4))
    if v.get("note"): text(img, (W / 2, 1300), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.8) / 0.5))

# ---- rank08: "glow" — night horizon with the star shining at its apparent brightness + two meters: LOOKS (magnitude) vs REALLY IS (× Sun, log)
GL_LMAX = 5.0  # log10 of 100,000 × Sun
def horizon(img, t, col=(14, 12, 30)):
    d = ImageDraw.Draw(img)
    pts = [(0, H)] + [(x, 1120 - 40 * math.sin(x / 170 + 1.2) - 18 * math.sin(x / 61)) for x in range(0, W + 30, 30)] + [(W, H)]
    d.polygon(pts, fill=col)
    for tx in (140, 175, 930):
        d.polygon([(tx, 1110), (tx - 22, 1110), (tx - 11, 1020)], fill=col)
def lum_meter(img, th, items, cur=None, prog=1.0, y=1220, a=1.0):
    d = ImageDraw.Draw(img); x0, x1 = 90, W - 90
    d.rounded_rectangle([x0, y - 14, x1, y + 14], 14, fill=(40, 44, 70))
    for k in range(0, 6):
        x = lerp(x0, x1, k / GL_LMAX); d.line([(x, y + 18), (x, y + 34)], fill=(150, 160, 190), width=3)
        d.text((x, y + 56), ["1", "10", "100", "1,000", "10,000", "100,000"][k] + ("× Sun" if k == 0 else ""), font=F(26, "Bold"), fill=(150, 160, 190), anchor="mm")
    for o in items:
        L = o["vis"]["lum"] if o is not cur else 10 ** (math.log10(o["vis"]["lum"]) * prog)
        x = lerp(x0, x1, max(0, math.log10(L)) / GL_LMAX); c = tuple(o["vis"]["col"]); big = o is cur
        d.ellipse([x - (20 if big else 12), y - (20 if big else 12), x + (20 if big else 12), y + (20 if big else 12)], fill=c, outline=(255, 255, 255) if big else None, width=3)
        if not big: d.text((x, y - 36), o["short"], font=F(24, "Bold"), fill=(200, 205, 220), anchor="mm")
    d.text((x0, y - 60), "HOW POWERFUL IT REALLY IS", font=F(30, "ExtraBold"), fill=tuple(th["accent2"]), anchor="lm")
def glow_vis(img, it, th, t, dur):
    v = it["vis"]; order = sorted(ALL_ITEMS, key=lambda o: -o["rank"]); shown = order[:order.index(it) + 1]
    horizon(img, t)
    flux = 10 ** (-0.4 * (it["num"] - 0.03))   # relative to Vega
    rr = 30 + 46 * flux ** 0.5; tw = 1 + 0.05 * math.sin(t * 7) + 0.03 * math.sin(t * 11.3)
    halo = R.radial(int(rr * 8), [(0, tuple(v["col"]) + (120,)), (0.3, tuple(v["col"]) + (40,)), (1, tuple(v["col"]) + (0,))])
    R.paste_c(img, halo, W / 2, 720); R.paste_c(img, star_sprite(int(rr * tw), tuple(v["col"])), W / 2, 720)
    d = ImageDraw.Draw(img)
    for k in range(4):
        ang = math.pi / 4 * k * 2 + math.pi / 4; L = rr * 3.2 * tw
        d.line([(W / 2 - L * math.cos(ang), 720 - L * math.sin(ang)), (W / 2 + L * math.cos(ang), 720 + L * math.sin(ang))], fill=tuple(v["col"]), width=2)
    text(img, (W / 2, 470), f'{v["ly"]:g} light-years away', 42, (220, 225, 240), w="ExtraBold", a=ease((t - 0.6) / 0.4))
    p = easeio((t - 1.0) / max(1.2, dur * 0.5))
    lum_meter(img, th, shown, cur=it, prog=p)
    text(img, (W / 2, 1060), f'{v["lum"] * 1:,.0f}× the Sun' if p > 0.98 else "", 60, tuple(th["accent"]), a=ease((t - 1.0 - dur * 0.5) / 0.3))

# ---- rank09: "kelvin" — Kelvin ruler 0–60 K with an ice wall at absolute zero and the 2.7 K line of empty space (CMB);
# the current place slides down to its temperature; the object (planet / shadowed crater / bow-tie nebula) frosts over as it gets colder.
KV_X0, KV_X1, KV_MAX = 120, 980, 60.0
def kv_x(k): return lerp(KV_X0, KV_X1, k / KV_MAX)
_kfrost = {}
def kv_frost(q):
    q = round(max(0, min(1, q)), 1)
    if q not in _kfrost:
        if "b" not in _kfrost:
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            e = np.clip(1 - np.minimum(np.minimum(xx, W - xx) / 300, np.minimum(yy, H - yy) / 420), 0, 1) ** 2
            rng = np.random.default_rng(9); n = Image.fromarray((rng.random((H // 10, W // 10)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
            _kfrost["b"] = e * (0.55 + 0.45 * np.asarray(n, np.float32) / 255)
        im = Image.new("RGBA", (W, H), (215, 240, 255, 0)); im.putalpha(Image.fromarray((_kfrost["b"] * 150 * q).astype(np.uint8)))
        _kfrost[q] = im
    return _kfrost[q]
def kv_ruler(img, th, shown, cur=None, curk=None, y=1150, labels=True, cmb=True, q=None):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); d = ImageDraw.Draw(img)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i in range(10): dl.rectangle([KV_X0 - 46 + i * 3, y - 120, KV_X0 - 16, y + 60], fill=(200, 235, 255, 40 + i * 18))
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    d.text((KV_X0 - 30, y - 150), "ABSOLUTE ZERO", font=F(26, "Black"), fill=(220, 240, 255), anchor="lm")
    d.rounded_rectangle([KV_X0, y - 10, KV_X1, y + 10], 10, fill=(45, 55, 85))
    for k in range(0, 61, 10):
        x = kv_x(k); d.line([(x, y + 14), (x, y + 32)], fill=(150, 165, 200), width=3)
        d.text((x, y + 54), f"{k} K" if k in (0, 60) else f"{k}", font=F(26, "Bold"), fill=(150, 165, 200), anchor="mm")
    if cmb:
        x = kv_x(2.725)
        for yy in range(int(y - 110), int(y + 10), 14): d.line([(x, yy), (x, yy + 7)], fill=acc2, width=3)
        d.text((x + 10, y - 124), "empty space: 2.7 K", font=F(26, "ExtraBold"), fill=acc2, anchor="lm")
    for j, o in enumerate(shown):
        k = curk if (o is cur and curk is not None) else o["vis"]["k"]; x = kv_x(k); c = tuple(o["vis"]["col"]); big = o is cur
        r = 18 if big else 11
        d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline=(255, 255, 255) if big else None, width=3)
        if labels:
            yo = {5: -44, 4: 92, 3: -84, 2: 92, 1: -44}.get(o["rank"], -44)
            d.text((x, y + yo), o["short"], font=F(26 if not big else 30, "ExtraBold"), fill=c if not big else acc, anchor="mm")
    if q is not None:
        x = kv_x(1.0); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=acc); d.text((x, y - 50), "?", font=F(54, "Black"), fill=acc, anchor="mm")
def kv_object(img, v, cx, cy, r, t, q):
    kind = v.get("kind", "planet"); c = tuple(v["col"])
    if kind == "planet":
        R.paste_c(img, R.planet_sprite(int(r), c, light=(-0.8, -0.4), glow=tuple(min(255, x + 40) for x in c)), cx, cy)
        if v.get("ring"):
            d = ImageDraw.Draw(img); d.ellipse([cx - r * 0.25, cy - r * 1.25, cx + r * 0.25, cy + r * 1.25], outline=c + (160,), width=3)
    elif kind == "crater":
        R.paste_c(img, R.planet_sprite(int(r), (175, 175, 180), light=(-0.2, -1.0)), cx, cy)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for (dx, dy, rr) in [(-0.35, -0.55, 0.28), (0.25, -0.62, 0.2), (0.0, -0.3, 0.16)]:
            dl.ellipse([cx + dx * r - rr * r, cy + dy * r - rr * r * 0.7, cx + dx * r + rr * r, cy + dy * r + rr * r * 0.7], fill=(10, 12, 22, 235))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img); d.line([(cx - 0.35 * r, cy - 0.55 * r), (cx + 120, cy - r - 40)], fill=(220, 240, 255), width=3)
        d.text((cx + 130, cy - r - 40), "never sees the Sun", font=F(30, "ExtraBold"), fill=(220, 240, 255), anchor="lm")
    else:  # bow-tie nebula
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(26):
            f = 1 - i / 26; w_ = r * 1.25 * f; h_ = r * 0.55 * f; sp = math.sin(t * 0.8 + i) * 4
            col = R.mix((60, 110, 220), (190, 230, 255), 1 - f) + (int(26 + 30 * (1 - f)),)
            for sgn in (-1, 1): dl.ellipse([cx + sgn * w_ * 0.85 - w_ * 0.75, cy - h_ + sp, cx + sgn * w_ * 0.85 + w_ * 0.75, cy + h_ + sp], fill=col)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
        R.paste_c(img, star_sprite(16, (255, 245, 230)), cx, cy)
    if q > 0.05:
        d = ImageDraw.Draw(img); rng = random.Random(int(r))
        for i in range(int(40 * q)):  # ice sparkles
            a = rng.uniform(0, 2 * math.pi); rr = r * rng.uniform(0.3, 1.25); x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
            s = 3 + 3 * math.sin(t * 5 + i); d.line([(x - s, y), (x + s, y)], fill=(230, 245, 255), width=2); d.line([(x, y - s), (x, y + s)], fill=(230, 245, 255), width=2)
def kelvin_vis(img, it, th, t, dur):
    v = it["vis"]; order = sorted(ALL_ITEMS, key=lambda o: -o["rank"]); shown = order[:order.index(it) + 1]
    p = easeio((t - 0.4) / max(1.2, dur * 0.55)); k = lerp(KV_MAX, v["k"], p); q = 1 - k / KV_MAX
    img.alpha_composite(kv_frost(0.25 + 0.75 * q))
    kv_object(img, v, W / 2, 700, v.get("r", 220), t, q)
    kv_ruler(img, th, shown, cur=it, curk=k, cmb=it["rank"] <= 2)
    text(img, (W / 2, 950), f"{k:,.0f} K above absolute zero" if v["k"] >= 2 else f"{k:,.1f} K above absolute zero", 40, (220, 235, 255), w="ExtraBold", a=ease((t - 0.6) / 0.4))
    if v.get("note"): text(img, (W / 2, 1290), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.8) / 0.5))

# ---- rank10: "peaks" — heights TO SCALE on a vertical km ruler (0–26 km), Everest + airliner cruising line as references;
# the mountain's profile rises from its base (shield | central | ridge | block | ocean); its world as a small sphere in the corner.
PK_Y0, PK_Y1, PK_MAX, PK_X = 1290, 470, 26.0, 120
def pk_y(km): return lerp(PK_Y0, PK_Y1, km / PK_MAX)
def pk_profile(kind, u):
    """u in [-1, 1] -> height fraction 0..1"""
    a = abs(u)
    if kind == "shield":  # broad gentle dome with escarpment cliffs at the base
        return max(0.0, 0.78 * (1 - a ** 1.6) + (0.22 if a < 0.92 else 0.22 * max(0, (1 - a) / 0.08)))
    if kind == "central":  # crater floor, rim walls at the edges, central peak
        rim = 0.32 * math.exp(-((a - 0.95) / 0.06) ** 2)
        return max(0.0, math.exp(-(u / 0.22) ** 2) * 1.0 + rim)
    if kind == "ridge":  # sharp equatorial ridge
        return max(0.0, 1 - a / 0.42) ** 1.2
    if kind == "block":  # tilted tectonic block: steep on one side
        return max(0.0, min(1.0, (u + 0.8) / 0.95) if u < 0.15 else max(0.0, 1 - (u - 0.15) / 0.35))
    return max(0.0, 1 - a ** 1.1)  # ocean: cone from the sea floor
def pk_mountain(img, kind, km, col, prog, x0=200, x1=930, sea=None):
    pts = [(x0, PK_Y0)]
    for i in range(121):
        u = -1 + 2 * i / 120; x = lerp(x0, x1, i / 120)
        pts.append((x, pk_y(km * prog * pk_profile(kind, u))))
    pts.append((x1, PK_Y0))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.polygon(pts, fill=col + (255,))
    mid = (x0 + x1) / 2
    dl.polygon([(mid, pk_y(km * prog * pk_profile(kind, 0)))] + [p for p in pts if p[0] >= mid], fill=tuple(int(c * 0.72) for c in col) + (255,))
    if sea is not None:
        dl.rectangle([x0 - 60, pk_y(sea), x1 + 60, PK_Y0], fill=(40, 110, 200, 150))
        dl.line([(x0 - 60, pk_y(sea)), (x1 + 60, pk_y(sea))], fill=(120, 200, 255, 255), width=3)
    img.alpha_composite(lay)
def pk_ruler(img, th, a=1.0):
    d = ImageDraw.Draw(img); c = (150, 160, 190)
    d.line([(PK_X, PK_Y0), (PK_X, PK_Y1)], fill=c, width=4)
    for k in range(0, 27, 5):
        y = pk_y(k); d.line([(PK_X, y), (PK_X + 22, y)], fill=c, width=3)
        d.text((PK_X - 14, y), f"{k}", font=F(28, "Bold"), fill=c, anchor="rm")
    d.text((PK_X - 14, PK_Y1 - 40), "km", font=F(28, "Bold"), fill=c, anchor="rm")
    d.line([(PK_X - 30, PK_Y0), (W - 40, PK_Y0)], fill=(90, 96, 120), width=3)
def pk_refs(img, th, a=1.0):
    d = ImageDraw.Draw(img); y = pk_y(11)
    for x in range(PK_X + 30, W - 40, 26): d.line([(x, y), (x + 12, y)], fill=(170, 180, 210), width=2)
    d.text((W - 50, y - 22), "airliners cruise ≈ 11 km", font=F(26, "Bold"), fill=(170, 180, 210), anchor="rm")
    ex0, ex1 = 960, 1050; pts = [(ex0, PK_Y0), (ex0 + 30, pk_y(6)), (ex0 + 44, pk_y(8.849)), (ex0 + 58, pk_y(7)), (ex1, PK_Y0)]
    d.polygon(pts, fill=(205, 215, 235)); d.polygon([(ex0 + 44, pk_y(8.849)), (ex0 + 36, pk_y(7.6)), (ex0 + 52, pk_y(7.6))], fill=(255, 255, 255))
    d.text(((ex0 + ex1) / 2, PK_Y0 + 30), "Everest", font=F(26, "ExtraBold"), fill=(205, 215, 235), anchor="mm")
def peaks_vis(img, it, th, t, dur):
    v = it["vis"]; col = tuple(v["col"]); p = easeio((t - 0.4) / max(1.2, dur * 0.55))
    R.paste_c(img, R.planet_sprite(70, tuple(v.get("world_col", col)), light=(-0.8, -0.5)), W - 130, 470)
    text(img, (W - 130, 570), v.get("world", ""), 30, (230, 232, 240), w="ExtraBold")
    pk_ruler(img, th); pk_refs(img, th)
    pk_mountain(img, v["kind"], v["km"], col, p, sea=v.get("sea"))
    d = ImageDraw.Draw(img); top = pk_y(v["km"] * p)
    d.line([(PK_X, top), (PK_X + 70, top)], fill=tuple(th["accent"]), width=5)
    if v.get("note"): text(img, (W / 2, 412), v["note"], 36, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.8) / 0.5))

# ---- rank11: spin ----
SP_LO, SP_HI = -5.5, 3.3   # log10 spins per second on the meter
SP_X0, SP_X1 = 90, W - 90
def sp_x(rps): return lerp(SP_X0, SP_X1, (math.log10(rps) - SP_LO) / (SP_HI - SP_LO))
def spin_meter(img, th, shown, cur=None, y=1160, a=1.0):
    d = ImageDraw.Draw(img); acc = tuple(th["accent"]); acc2 = tuple(th["accent2"])
    d.rounded_rectangle([SP_X0, y - 12, SP_X1, y + 12], 12, fill=(20, 26, 50), outline=(70, 90, 140), width=2)
    for e, lab in [(-5, "1 per day"), (-2, ""), (0, "1 per second"), (2, ""), (3, "1,000 / s")]:
        x = sp_x(10 ** e) if e != -5 else sp_x(1 / 86400)
        d.line([(x, y - 26), (x, y + 26)], fill=(110, 125, 170), width=3)
        if lab: d.text((x, y + 52), lab, font=F(26, "Bold"), fill=(150, 160, 195), anchor="mm")
    d.text((sp_x(1 / 86400) - 6, y + 52), "", font=F(26, "ExtraBold"), fill=(140, 190, 255), anchor="mm")
    xe = sp_x(1 / 86400); d.ellipse([xe - 9, y - 9, xe + 9, y + 9], fill=(140, 190, 255)); d.text((xe, y + 88), "(Earth)", font=F(24, "ExtraBold"), fill=(140, 190, 255), anchor="mm")
    for o in shown:
        x = sp_x(o["vis"]["rps"]); c = acc if (cur is not None and o is cur) else acc2
        rr = 18 if o is cur else 12
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=c, outline=(255, 255, 255), width=3)
        d.text((x, y - 48 - (12 if o is cur else 0) - (30 if o["rank"] == 1 and cur is None else 0)), f'#{o["rank"]}', font=F(30 if o is cur else 24, "Black"), fill=c, anchor="mm")
    d.text((W / 2, y - 100), "SPINS PER SECOND (log scale)", font=F(28, "ExtraBold"), fill=(200, 205, 225), anchor="mm")

def spin_obj(img, kind, cx, cy, r, ang, col):
    d = ImageDraw.Draw(img)
    if kind == "gas":
        R.paste_c(img, R.planet_sprite(r, col, light=(-0.7, -0.3)), cx, cy); d = ImageDraw.Draw(img)
        for k, dy in enumerate((-0.55, -0.25, 0.1, 0.4, 0.62)):
            w_ = r * math.sqrt(1 - dy * dy); d.line([(cx - w_, cy + dy * r), (cx + w_, cy + dy * r)], fill=mix(col, (120, 70, 40), 0.5), width=max(3, r // 18))
        for off, sc_, c2 in ((0, 1.0, (200, 90, 60)), (2.1, 0.6, (240, 230, 210)), (4.0, 0.5, (150, 90, 60))):
            a_ = ang * 2 * math.pi + off; z = math.cos(a_)
            if z > 0:
                x = cx + r * 0.95 * math.sin(a_); w_ = r * 0.22 * sc_ * (0.3 + 0.7 * z); yy = cy + r * 0.22
                d.ellipse([x - w_, yy - r * 0.09 * sc_, x + w_, yy + r * 0.09 * sc_], fill=c2)
    elif kind == "dwarf":
        R.paste_c(img, R.radial(int(r * 3), [(0, (255, 255, 255, 255)), (0.3, (220, 235, 255, 255)), (0.34, (170, 200, 255, 160)), (1, (90, 140, 255, 0))]), cx, cy)
        d = ImageDraw.Draw(img)
        for off in (0, math.pi):
            a_ = ang * 2 * math.pi + off; z = math.cos(a_)
            if z > -0.1:
                x = cx + r * 0.42 * math.sin(a_); w_ = r * 0.12 * (0.3 + 0.7 * max(0, z))
                d.ellipse([x - w_, cy - r * 0.2 - w_, x + w_, cy - r * 0.2 + w_], fill=(255, 190, 120))
    elif kind == "rock":
        a_ = ang * 2 * math.pi; pts = []
        rng = random.Random(24)
        rad = [0.75 + 0.35 * rng.random() for _ in range(14)]
        for k in range(14):
            th_ = a_ + 2 * math.pi * k / 14; rr = r * rad[k] * (1.35 if k in (0, 7) else 1.0)
            pts.append((cx + rr * math.cos(th_), cy + rr * 0.8 * math.sin(th_)))
        d.polygon(pts, fill=(120, 108, 96), outline=(200, 185, 165)); 
        for k in (2, 5, 10):
            x, y = pts[k]; d.ellipse([lerp(cx, x, 0.5) - 10, lerp(cy, y, 0.5) - 8, lerp(cx, x, 0.5) + 10, lerp(cy, y, 0.5) + 8], fill=(85, 76, 68))
    elif kind == "pulsar":
        a_ = ang * 2 * math.pi
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for off in (0, math.pi):
            b = a_ + off; L = 520
            p1 = (cx + L * math.cos(b - 0.12), cy + L * math.sin(b - 0.12)); p2 = (cx + L * math.cos(b + 0.12), cy + L * math.sin(b + 0.12))
            dl.polygon([(cx, cy), p1, p2], fill=col + (120,))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
        R.paste_c(img, R.radial(int(r * 4), [(0, (255, 255, 255, 255)), (0.22, (200, 225, 255, 255)), (0.25, (150, 190, 255, 150)), (1, (90, 120, 255, 0))]), cx, cy)

def spin_vis(img, it, th, t, dur):
    v = it["vis"]; ang = t * v.get("vis_rps", 0.5)
    spin_obj(img, v["kind"], W / 2, 760, v.get("r", 230), ang, tuple(v.get("col", (200, 200, 220))))
    f = v["vis_rps"] / v["rps"]
    lab = "REAL SPEED" if 0.7 < f < 1.4 else (f"sped up {f:,.0f}×" if f > 1 else f"slowed down {1 / f:,.0f}×")
    text(img, (W / 2, 450), lab, 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.5) / 0.4))
    if v.get("note"): text(img, (W / 2, 990), v["note"], 38, (235, 235, 245), w="ExtraBold", a=ease((t - 1.6) / 0.5))
    shown = [o for o in ALL_ITEMS if o["rank"] >= it["rank"]]
    spin_meter(img, th, shown, cur=it, a=1.0)


# ---- rank12: wind (planet with streaming cloud bands + log wind gauge 100–50,000 km/h with reference marks) ----
WD_LO, WD_HI, WD_X0, WD_X1 = 2.0, math.log10(50000), 110, W - 110
WD_REFS = [(252, "Cat 5 hurricane"), (900, "airliner"), (1235, "speed of sound")]
def wd_x(kmh): return lerp(WD_X0, WD_X1, (math.log10(kmh) - WD_LO) / (WD_HI - WD_LO))
def wind_meter(img, th, shown, cur=None, y=1180, a=1.0, prog=1.0):
    d = ImageDraw.Draw(img); acc = tuple(th["accent"]); acc2 = tuple(th["accent2"])
    d.rounded_rectangle([WD_X0, y - 12, WD_X1, y + 12], 12, fill=(30, 34, 50))
    for k in (100, 1000, 10000):
        x = wd_x(k); d.line([(x, y - 26), (x, y + 26)], fill=(120, 130, 160), width=3)
        d.text((x, y + 50), f"{k:,} km/h", font=F(26, "Bold"), fill=(150, 160, 190), anchor="mm")
    for kmh, lab in WD_REFS:
        x = wd_x(kmh); d.line([(x, y - 60), (x, y - 14)], fill=(200, 200, 215), width=2)
        d.text((x, y - 74 - (30 if lab == "airliner" else 0)), lab, font=F(24, "SemiBold"), fill=(200, 205, 220), anchor="mm")
    for o in shown:
        v = o["vis"]; col = tuple(v["col"]); x = wd_x(v["kmh"] * (prog if o is cur else 1.0) if (o is not cur or prog >= 0.01) else 100)
        r = 20 if o is cur else 13
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(255, 255, 255), width=3)
        if o is not cur: d.text((x, y + 86 + (34 if o["rank"] % 2 == 0 else 0)), o["short"], font=F(24, "ExtraBold"), fill=col, anchor="mm")

def wind_planet(img, cx, cy, r, col, speed, t, a=1.0, earth=False):
    """banded planet; cloud streaks race along the bands at a visible speed (log of real speed)"""
    if earth: R.paste_c(img, R.earth_sprite(int(r), glow=None), cx, cy)
    else: R.paste_c(img, R.planet_sprite(int(r), col, light=(-0.7, -0.35)), cx, cy)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rng = random.Random(int(r) + 7)
    vis = 0.15 + 0.22 * (math.log10(max(100, speed)) - 2)
    for i in range(26):
        lat = rng.uniform(-0.85, 0.85); hw = math.sqrt(1 - lat * lat) * r; y = cy + lat * r
        L = rng.uniform(0.15, 0.45) * hw * (0.6 + vis); ph = (rng.random() + t * vis * rng.uniform(0.7, 1.3)) % 1.0
        x = cx - hw + ph * 2 * hw
        x0_, x1_ = max(cx - hw, x - L), min(cx + hw, x)
        if x1_ > x0_: dl.line([(x0_, y), (x1_, y)], fill=(255, 255, 255, int(150 * a)), width=rng.choice([3, 4, 6]))
    img.alpha_composite(lay)

def wind_vis(img, it, th, t, dur):
    v = it["vis"]; prog = easeio((t - 0.4) / 1.6)
    wind_planet(img, W / 2, 800, v.get("r", 250), tuple(v["col"]), v["kmh"], t, earth=v.get("earth", False))
    wind_meter(img, th, [o for o in ALL_ITEMS if o["rank"] > it["rank"]] + [it], cur=it, prog=max(0.01, prog))
    if v.get("note"): text(img, (W / 2, 470), v["note"], 40, (230, 232, 240), w="ExtraBold", a=ease((t - 1.2) / 0.5))

# ---- rank13: crater (top-down crater TO SCALE on rocky ground: a streak hits, the crater opens with rim + peak ring; marathon bar for scale;
#      old craters are eroded = fainter rim) ----
CR_K = 4.0  # px per km (160 km = 640 px)
_cr_ground = None
def cr_ground():
    global _cr_ground
    if _cr_ground is None:
        rng = np.random.default_rng(13); acc = np.zeros((900, W), np.float32)
        for k in range(5):
            n = 4 * 2 ** k
            lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((W, 900), Image.BICUBIC)
            acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.6 ** k)
        base = np.array([96, 82, 66], np.float32); rgb = base[None, None, :] * (1 + acc[..., None] * 0.9)
        yy = np.linspace(-1, 1, 900)[:, None]; xx = np.linspace(-1, 1, W)[None, :]
        a = np.clip(1.25 - np.sqrt(xx ** 2 * 0.9 + yy ** 2) * 1.0, 0, 1) * 255
        _cr_ground = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA")
    return _cr_ground

def cr_crater(img, cx, cy, km, q, erosion=0.0, col=(255, 150, 70)):
    """crater of km diameter at progress q (0..1), erosion 0..1 fades the rim"""
    r = km / 2 * CR_K * ease(q)
    if r < 2: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    n = 24
    for i in range(n):
        f = 1 - i / n; rr = r * f
        sh = int(40 + 60 * (1 - f))
        dl.ellipse([cx - rr, cy - rr * 0.92, cx + rr, cy + rr * 0.92], fill=(sh, int(sh * 0.86), int(sh * 0.72), 255))
    rimw = max(3, int(r * 0.07)); ra = int(230 * (1 - 0.6 * erosion))
    dl.ellipse([cx - r, cy - r * 0.92, cx + r, cy + r * 0.92], outline=(200, 175, 140, ra), width=rimw)
    dl.arc([cx - r, cy - r * 0.92, cx + r, cy + r * 0.92], 200, 340, fill=(240, 220, 190, ra), width=max(2, rimw // 2))
    pr = r * 0.42
    dl.ellipse([cx - pr, cy - pr * 0.92, cx + pr, cy + pr * 0.92], outline=(170, 150, 120, int(200 * (1 - 0.5 * erosion))), width=max(2, rimw // 2))
    img.alpha_composite(lay)

def cr_scene(img, cx, cy, km, t, col, erosion=0.0, hit_t=0.5, label=True):
    img.alpha_composite(cr_ground(), (0, int(cy - 450)))
    q = (t - hit_t) / 1.0
    if q < 0:
        p = ease((t + 0.3) / (hit_t + 0.3)); x0, y0 = cx + 700, cy - 900
        d = ImageDraw.Draw(img); x, y = lerp(x0, cx, p), lerp(y0, cy, p)
        for j in range(16):
            u = j / 16; d.line([(lerp(x, x0, u * 0.3), lerp(y, y0, u * 0.3)), (lerp(x, x0, (u + 0.06) * 0.3), lerp(y, y0, (u + 0.06) * 0.3))], fill=(255, int(200 - 80 * u), 120), width=max(2, int(14 * (1 - u))))
        R.paste_c(img, R.radial(80, [(0, (255, 250, 220, 255)), (1, (255, 160, 60, 0))]), x, y)
        return
    cr_crater(img, cx, cy, km, min(1, q), erosion, col)
    if q < 1.2:
        fl = max(0.0, 1 - q / 1.2)
        R.paste_c(img, R.radial(int(km * CR_K * 1.6), [(0, (255, 245, 210, int(255 * fl))), (0.4, (255, 150, 60, int(160 * fl))), (1, (255, 100, 30, 0))]), cx, cy)
    d = ImageDraw.Draw(img)
    if label and q > 0.8:
        r = km / 2 * CR_K
        d.line([(cx - r, cy + r * 0.92 + 40), (cx + r, cy + r * 0.92 + 40)], fill=(255, 255, 255), width=4)
        for s in (-1, 1): d.line([(cx + s * r, cy + r * 0.92 + 28), (cx + s * r, cy + r * 0.92 + 52)], fill=(255, 255, 255), width=4)

def cr_marathon(img, x, y, th):
    d = ImageDraw.Draw(img); L = 42.195 * CR_K
    d.rounded_rectangle([x, y - 8, x + L, y + 8], 6, fill=tuple(th["accent2"]))
    d.text((x, y - 34), "a marathon, 42 km", font=F(28, "ExtraBold"), fill=tuple(th["accent2"]), anchor="lm")

def crater_vis(img, it, th, t, dur):
    v = it["vis"]; cy = 860
    cr_scene(img, W / 2, cy, v["km"], t, tuple(th["accent"]), erosion=v.get("erosion", 0.0))
    cr_marathon(img, 90, 470, th)
    if v.get("note"): text(img, (W / 2, 1260), v["note"], 40, (240, 232, 220), w="ExtraBold", a=ease((t - 1.6) / 0.5))


# ---- rank14: orbityear (one full "year" of a far world: its orbit TO SCALE around a tiny Sun, Earth's orbit drawn at the same scale,
#      the world laps once with Kepler timing (slow far out), an Earth-years counter + "sped up N×"; log ruler 1 -> 20,000 years) ----
OY_X0, OY_X1, OY_LO, OY_HI = 110, 970, 0.0, math.log10(20000)
OY_REFS = [(1, "Earth"), (11.9, "Jupiter"), (164.8, "Neptune")]
def oy_x(yr): return lerp(OY_X0, OY_X1, (math.log10(yr) - OY_LO) / (OY_HI - OY_LO))
def oy_ruler(img, th, shown, cur=None, y=1120, prog=1.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([OY_X0, y - 10, OY_X1, y + 10], 10, fill=(34, 30, 52))
    for k in (1, 10, 100, 1000, 10000):
        x = oy_x(k); d.line([(x, y - 22), (x, y + 22)], fill=(120, 125, 160), width=3)
        d.text((x, y + 46), f"{k:,} yr", font=F(24, "Bold"), fill=(150, 155, 190), anchor="mm")
    for yr, lab in OY_REFS:
        x = oy_x(yr); d.line([(x, y - 56), (x, y - 12)], fill=(200, 200, 215), width=2)
        d.text((x, y - 72), lab, font=F(24, "SemiBold"), fill=(200, 205, 220), anchor="mm")
    for o in shown:
        v = o["vis"]; col = tuple(v["col"]); yr = v["yr"] if o is not cur else max(1.0, v["yr"] ** max(0.0, min(1.0, prog)))
        x = oy_x(yr); r = 19 if o is cur else 12
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(255, 255, 255), width=3)
        if o is not cur: d.text((x, y + 82 + {5: 0, 4: 30, 3: 60, 2: 90}.get(o["rank"], 0)), o["short"], font=F(24, "ExtraBold"), fill=col, anchor="mm")

def oy_kepler(M, e):
    E = M
    for _ in range(12): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E

def oy_orbit(img, cx, cy, a_au, e, frac, col, span=820, tilt=0.42, earth=True, label=True, trail=True, ang=0.5, a=1.0, at_sun=False, k=None):
    """ellipse with the Sun at a focus; frac = fraction of the orbit done (0..1, mean anomaly). Returns the world's (x, y)"""
    k = k or span / (2 * a_au); b_au = a_au * math.sqrt(1 - e * e)
    cosA, sinA = math.cos(ang), math.sin(ang)
    def P(E):
        x, y = a_au * (math.cos(E) - e), b_au * math.sin(E)
        xr, yr = x * cosA - y * sinA, x * sinA + y * cosA
        return cx + xr * k, cy + yr * k * tilt
    # centre the drawing on the ellipse centre, not the Sun
    ox = a_au * e * cosA * k; oy = a_au * e * sinA * k * tilt
    if at_sun: ox, oy = 0.0, 0.0
    def Pc(E): x, y = P(E); return x + ox, y + oy
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    pts = [Pc(2 * math.pi * j / 240) for j in range(241)]
    for j in range(0, 240, 2): dl.line([pts[j], pts[j + 1]], fill=col + (int(110 * a),), width=3)
    if trail and frac > 0:
        Ecur = oy_kepler(2 * math.pi * frac, e); n = max(2, int(120 * Ecur / (2 * math.pi)) + 2)
        tp = [Pc(Ecur * j / (n - 1)) for j in range(n)]
        dl.line(tp, fill=col + (int(235 * a),), width=6)
    img.alpha_composite(lay)
    R.paste_c(img, R.sun_sprite(5), cx + ox, cy + oy, a)
    d = ImageDraw.Draw(img); sx, sy = cx + ox, cy + oy
    if earth:
        er = max(1.5, 1.0 * k)
        d.ellipse([sx - er, sy - er * tilt, sx + er, sy + er * tilt], outline=(110, 170, 255), width=2)
        if label:
            sg = -1 if sx > W / 2 else 1
            d.line([(sx + 8 * sg, sy + 10), (sx + 70 * sg, sy + 80)], fill=(140, 190, 255), width=2)
            d.text((sx + 76 * sg, sy + 92), "Sun + Earth's orbit", font=F(26, "Bold"), fill=(150, 195, 255), anchor="lm" if sg > 0 else "rm")
    E = oy_kepler(2 * math.pi * (frac % 1.0), e); wx, wy = Pc(E)
    R.paste_c(img, R.planet_sprite(16, col, light=(-0.8, -0.3)), wx, wy, a)
    return wx, wy

def orbityear_vis(img, it, th, t, dur):
    v = it["vis"]; col = tuple(v["col"]); lap = max(2.5, dur - 1.6)
    frac = min(1.0, max(0.0, (t - 0.5) / lap))
    oy_orbit(img, W / 2, 760, v["a"], v["e"], frac, col, span=v.get("span", 860), ang=v.get("ang", 0.5))
    yrs = v["yr"] * frac
    text(img, (W / 2, 470), f"{yrs:,.0f} Earth years", 54, (255, 255, 255), a=ease((t - 0.3) / 0.4))
    sped = v["yr"] * 365.25 * 86400 / lap
    big = f"{sped / 1e9:,.0f} billion" if sped >= 1e9 else f"{sped / 1e6:,.0f} million"
    text(img, (W / 2, 528), f"one full year, sped up about {big} times", 30, (180, 185, 210), w="Bold", a=ease((t - 0.5) / 0.4))
    oy_ruler(img, th, [o for o in ALL_ITEMS if o["rank"] > it["rank"]] + [it], cur=it, prog=max(0.0, min(1.0, frac * 1.3)))
    if v.get("note"): text(img, (W / 2, 1010), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.4) / 0.5))

# ---- rank15: farthest human-made objects ----
PR_X0, PR_X1, PR_MAX = 110, 970, 180.0
def pr_x(au): return lerp(PR_X0, PR_X1, math.sqrt(max(0.0, au) / PR_MAX))
def pr_icon(img, kind, x, y, s=1.0, ang=0.0, a=1.0):
    if kind == "voyager":
        R.voyager15(img, x, y, s, ang=ang - 0.3, a=a); return
    lay = Image.new("RGBA", (int(300 * s) + 40, int(300 * s) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = lay.width / 2
    def P(px, py):
        ca, sa = math.cos(ang), math.sin(ang); return (c + (px * ca - py * sa) * s, c + (px * sa + py * ca) * s)
    A = int(255 * a)
    if kind == "pioneer":
        d.line([P(0, 10), P(-110, 70)], fill=(160, 160, 170, A), width=max(2, int(4 * s))); d.line([P(0, 10), P(110, 70)], fill=(160, 160, 170, A), width=max(2, int(4 * s)))
        for sx_ in (-1, 1):
            q = P(sx_ * 96, 62); r = 9 * s; d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=(120, 110, 100, A))
        hexa = [P(22 * math.cos(k * math.pi / 3), 22 + 14 * math.sin(k * math.pi / 3)) for k in range(6)]; d.polygon(hexa, fill=(200, 170, 90, A))
        dish = [P(78 * math.cos(u), -2 + 16 * math.sin(u)) for u in [i * math.pi / 20 for i in range(41)]]; d.polygon(dish, fill=(238, 238, 245, A))
        d.line([P(0, -2), P(0, -46)], fill=(225, 225, 235, A), width=max(1, int(2 * s)))
    else:  # new horizons
        tri = [P(-46, 40), P(46, 40), P(0, -30)]; d.polygon(tri, fill=(214, 176, 80, A))
        dish = [P(44 * math.cos(u), -34 + 10 * math.sin(u)) for u in [i * math.pi / 20 for i in range(41)]]; d.polygon(dish, fill=(240, 240, 248, A))
        d.line([P(30, 30), P(80, 50)], fill=(80, 80, 90, A), width=max(3, int(10 * s)))
    img.alpha_composite(lay, (int(x - c), int(y - c)))
def pr_track(img, th, shown, cur=None, prog=1.0, y=1000, a=1.0):
    d = ImageDraw.Draw(img); acc2 = tuple(th["accent2"])
    d.line([(PR_X0, y), (PR_X1, y)], fill=(60, 70, 110), width=6)
    R.paste_c(img, R.sun_sprite(9), PR_X0, y); d = ImageDraw.Draw(img)
    for au, lab in [(30.1, "Neptune"), (121, "Sun's bubble ends")]:
        x = pr_x(au); d.line([(x, y - 70), (x, y + 70)], fill=(120, 125, 160), width=3)
        d.text((x, y + 92), lab, font=F(24, "Bold"), fill=(160, 165, 195), anchor="mm")
    for au in (1, 10, 50, 100, 150):
        x = pr_x(au); d.line([(x, y - 12), (x, y + 12)], fill=(110, 115, 150), width=2)
        d.text((x, y - 32), f"{au} AU", font=F(20, "SemiBold"), fill=(120, 125, 160), anchor="mm")
    for o in shown:
        v = o["vis"]; au = v["au"] * (prog if o is cur else 1.0); x = pr_x(au); col = tuple(v["col"])
        r = 16 if o is cur else 10; d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(255, 255, 255), width=3)
        if o is not cur: d.text((x, y + 124 + {5: 0, 4: 26, 3: 52, 2: 78}.get(o["rank"], 0)), o["short"], font=F(24, "ExtraBold"), fill=col, anchor="mm")
    d.text((PR_X1, y - 70), "square-root scale", font=F(22, "SemiBold"), fill=(120, 125, 160), anchor="rm")
def probes_vis(img, it, th, t, dur):
    v = it["vis"]; col = tuple(v["col"]); acc2 = tuple(th["accent2"])
    prog = easeio((t - 0.4) / max(1.2, dur * 0.6))
    pr_icon(img, v["kind"], W / 2, 590, 1.9, ang=0.15 * math.sin(t * 0.8))
    lt = v["au"] * prog * 499.0 / 3600
    text(img, (W / 2, 790), f"light needs {lt:.1f} hours to get there", 38, (255, 255, 255), w="ExtraBold", a=ease((t - 0.4) / 0.4))
    alive = v.get("alive", True)
    pill = "STILL TALKING TO EARTH" if alive else v.get("silent", "SILENT")
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    w_ = F(30, "Black").getlength(pill) + 60; pc = (90, 230, 150) if alive else (150, 150, 165)
    dl.rounded_rectangle([W / 2 - w_ / 2, 850, W / 2 + w_ / 2, 905], 28, fill=pc + (60,), outline=pc + (255,), width=3); img.alpha_composite(lay)
    text(img, (W / 2, 878), pill, 30, pc)
    pr_track(img, th, [o for o in ALL_ITEMS if o["rank"] > it["rank"]] + [it], cur=it, prog=prog, y=1000)
    if v.get("note"): text(img, (W / 2, 1300), v["note"], 36, acc2, w="ExtraBold", a=ease((t - 1.4) / 0.5))

# ---- rank16: biggest asteroids ----
RK_K = 0.72  # px per km
_rk = {}
def rk_rock(km, lump, col, seed, spot=False):
    """lumpy asteroid sprite EM ESCALA (RK_K px/km): noisy outline + lit shading + craters; spot = Ceres' bright Occator spots"""
    key = (km, lump, col, seed, spot)
    if key in _rk: return _rk[key]
    r = km / 2 * RK_K; S = int(r * 2.6) + 8; c = S / 2
    rng = random.Random(seed); harm = [(rng.uniform(0, 6.283), rng.uniform(0.4, 1.0) / (k ** 1.2)) for k in range(2, 7)]
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); dx, dy = xx - c, yy - c; ang = np.arctan2(dy, dx); d = np.sqrt(dx * dx + dy * dy)
    rad = np.ones_like(ang)
    for k, (ph, am) in enumerate(harm, start=2): rad += lump * am * np.cos(k * ang + ph)
    rr = r * rad; inside = d <= rr
    nz = np.clip(-(dx / r) * 0.6 - (dy / r) * 0.5 + 0.55, 0.15, 1.2)
    base = np.array(col, np.float32)
    out = np.zeros((S, S, 4), np.float32); out[..., :3] = base * nz[..., None]; out[..., 3] = inside * 255
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA"); dd = ImageDraw.Draw(im)
    for i in range(int(14 + r / 12)):
        a_ = rng.uniform(0, 6.283); q = rng.uniform(0, 0.8) * r; cr = rng.uniform(0.03, 0.14) * r
        x, y = c + q * math.cos(a_), c + q * math.sin(a_)
        dd.ellipse([x - cr, y - cr, x + cr, y + cr], fill=tuple(int(v * 0.6) for v in col) + (150,), outline=tuple(min(255, int(v * 1.25)) for v in col) + (120,), width=max(1, int(cr * 0.15)))
    if spot:
        dd.ellipse([c - r * 0.05, c - r * 0.25, c + r * 0.05, c - r * 0.15], fill=(255, 255, 250, 255)); dd.ellipse([c + r * 0.07, c - r * 0.2, c + r * 0.11, c - r * 0.16], fill=(240, 240, 235, 255))
    al = np.array(im.getchannel("A")); al[~inside] = 0; im.putalpha(Image.fromarray(al))
    _rk[key] = im; return im

def rocks_vis(img, it, th, t, dur):
    v = it["vis"]; acc2 = tuple(th["accent2"])
    g = ease((t - 0.2) / 0.8)
    spr = rk_rock(v["km"], v["lump"], tuple(v["col"]), v.get("seed", 1), v.get("spot", False))
    rot = spr.rotate(t * 6, resample=Image.BICUBIC)
    R.paste_c(img, rot, W / 2, 740, g)
    d = ImageDraw.Draw(img); r = v["km"] / 2 * RK_K
    # 100 km scale bar
    d.line([(W - 120 - 100 * RK_K, 470), (W - 120, 470)], fill=(230, 230, 240), width=6); d.text((W - 120 - 50 * RK_K, 440), "100 km", font=F(28, "Bold"), fill=(230, 230, 240), anchor="mm")
    hrs = math.pi * v["km"] / 100 * ease((t - 0.6) / max(1.0, dur * 0.5))
    text(img, (W / 2, 1140), f"driving around it at 100 km/h: {hrs:.0f} h", 40, (255, 255, 255), w="ExtraBold", a=ease((t - 0.5) / 0.4), stroke=3)
    if v.get("note"): text(img, (W / 2, 1290), v["note"], 38, acc2, w="ExtraBold", a=ease((t - 1.2) / 0.5), stroke=3)


# ---------- rank17: "weigh" (balance beam in Earth masses) ----------
WG_LOG = (0, 6)  # log10 Earth masses on the ruler: 1 -> 1,000,000
def wg_body(img, kind, col, cx, cy, r, t):
    if kind == "sun": R.paste_c(img, R.sun_sprite(int(r / 1.0)).resize((int(r * 4), int(r * 4))), cx, cy); return
    R.paste_c(img, R.planet_sprite(int(r), tuple(col), light=(-0.9, -0.4)), cx, cy)
    d = ImageDraw.Draw(img)
    if kind == "gas":  # a few bands
        for k in (-0.45, -0.15, 0.2, 0.5):
            w = r * math.sqrt(max(0, 1 - k * k)) * 0.95; d.line([(cx - w, cy + k * r), (cx + w, cy + k * r)], fill=tuple(max(0, int(c * 0.78)) for c in col), width=max(2, int(r * 0.08)))
    if kind == "ringed":
        d.ellipse([cx - r * 2.0, cy - r * 0.42, cx + r * 2.0, cy + r * 0.42], outline=(230, 210, 160), width=max(3, int(r * 0.09)))
def wg_ruler(img, th, items, cur=None, y=1200):
    x0, x1 = 110, W - 110; d = ImageDraw.Draw(img)
    def X(m): return lerp(x0, x1, (math.log10(max(1, m)) - WG_LOG[0]) / (WG_LOG[1] - WG_LOG[0]))
    d.line([(x0, y), (x1, y)], fill=(90, 95, 130), width=6)
    for e in range(WG_LOG[0], WG_LOG[1] + 1):
        x = X(10 ** e); d.line([(x, y - 12), (x, y + 12)], fill=(150, 155, 185), width=3)
        d.text((x, y + 40), f"{10 ** e:,}", font=F(24, "Bold"), fill=(150, 155, 185), anchor="mm")
    R.paste_c(img, R.earth_sprite(14, glow=None), X(1), y - 40); d = ImageDraw.Draw(img)
    d.text((x1, y + 78), "Earth masses (log scale)", font=F(26, "SemiBold"), fill=(150, 155, 185), anchor="rm")
    for o in items:
        v = o["vis"]; x = X(v["earths"]); on = cur is None or o is cur
        if cur is not None and o["rank"] < cur["rank"]: continue
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=tuple(v["col"]) if on else (110, 110, 130))
        d.text((x, y - 44 - (34 if o["rank"] % 2 == 0 else 0)), f"#{o['rank']}", font=F(30, "Black"), fill=tuple(v["col"]) if on else (130, 130, 150), anchor="mm")
def wg_balance(img, th, left, right_n, t, bp, cy=760, label=None):
    """left = (kind, col, r) body on the left pan; right pan = stack of Earth tokens up to right_n (shown as count); beam levels as bp -> 1"""
    cx = W / 2; L = 380; tilt = 0.32 * (1 - easeio(bp)) + 0.015 * math.sin(t * 3) * (1 - bp)
    lx, ly = cx - L * math.cos(tilt), cy + L * math.sin(tilt); rx, ry = cx + L * math.cos(tilt), cy - L * math.sin(tilt)
    d = ImageDraw.Draw(img)
    d.polygon([(cx, cy), (cx - 60, cy + 470), (cx + 60, cy + 470)], fill=(60, 66, 100)); d.line([(lx, ly), (rx, ry)], fill=(215, 220, 245), width=12)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 255, 255))
    for x, y in ((lx, ly), (rx, ry)):
        d.line([(x, y), (x - 120, y + 160)], fill=(170, 175, 200), width=3); d.line([(x, y), (x + 120, y + 160)], fill=(170, 175, 200), width=3)
        d.arc([x - 140, y + 120, x + 140, y + 200], 0, 180, fill=(215, 220, 245), width=8)
    kind, col, r = left; wg_body(img, kind, col, lx, ly + 160 - r * (0.6 if kind != "sun" else 0.5), r, t)
    n = (right_n ** easeio(bp) if right_n > 1000 else right_n * easeio(bp)); shown = min(28, max(1, int(round(n)) if n < 28 else 28))
    for k in range(shown):
        row, colk = divmod(k, 7); ex = rx - 105 + colk * 35; ey = ry + 150 - row * 32
        R.paste_c(img, R.earth_sprite(15, glow=None), ex, ey)
    text(img, (min(rx, W - 250), ry - 70), f"{n:,.0f} Earths" if n >= 10 else f"{n:,.1f} Earths", 54, tuple(th["accent2"]), stroke=4)
    if label: text(img, (lx, ly + 260), label, 34, (235, 235, 245), w="Bold", stroke=3)
def weigh_vis(img, it, th, t, dur):
    v = it["vis"]; bp = (t - 0.4) / max(1.2, dur * 0.6)
    wg_balance(img, th, (v["kind"], v["col"], v.get("r", 80)), v["earths"], t, max(0, min(1, bp)), cy=600, label=v.get("label"))
    wg_ruler(img, th, ALL_ITEMS, cur=it, y=1170)
    if v.get("note"): text(img, (W / 2, 1290), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.2) / 0.5), stroke=3)

# ---------- rank18: "gravity" (a person on a bathroom scale standing on each world) ----------
GV_LOG = (-0.5, 1.6)  # log10 of × Earth's gravity on the ruler: 0.32 -> 40
GV_EARTH = 9.80
def gv_surface(img, kind, col, t, top=1060, a=1.0):
    """the world's surface as a huge curved horizon (radius 1500 px) fading out before the number block"""
    lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); Rr = 1500; cy = Rr
    c = tuple(int(v * 0.55) for v in col)
    d.ellipse([W / 2 - Rr, 0, W / 2 + Rr, 2 * Rr], fill=c + (255,))
    if kind == "gas" or kind == "ringed" or kind == "ice":
        for k in range(6):
            yy = 30 + k * 48 + 6 * math.sin(t * 0.8 + k); d.arc([W / 2 - Rr - 40, yy, W / 2 + Rr + 40, yy + 2 * Rr], 200, 340, fill=tuple(int(v * (0.42 + 0.1 * (k % 2))) for v in col) + (255,), width=18)
    if kind == "sun":
        rng = np.random.default_rng(int(t * 3)); 
        for _ in range(90):
            x, y = rng.uniform(0, W), rng.uniform(20, 380); r = rng.uniform(6, 16)
            if (x - W / 2) ** 2 + (y - cy) ** 2 < Rr ** 2: d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 120, 120))
    if kind == "earth":
        for x0, w in ((60, 260), (560, 380)): d.ellipse([x0, 40, x0 + w, 120], fill=(50, 110, 60, 255))
    al = np.asarray(lay.getchannel("A"), np.float32) * (np.clip((300 - np.arange(420)) / 120, 0, 1)[:, None]) * a
    lay.putalpha(Image.fromarray(al.astype(np.uint8))); img.alpha_composite(lay, (0, top))
    if kind == "sun": R.paste_c(img, R.radial(1400, [(0, (255, 200, 90, 90)), (1, (255, 140, 40, 0))]), W / 2, top + 80, a)
def gv_person(img, x, foot_y, squash, col=(240, 240, 250), lcd="70 kg", lcd_col=(120, 255, 160)):
    """stick person on a bathroom scale; squash 0..1 bends the knees and lowers the body"""
    d = ImageDraw.Draw(img); sw = 230
    d.rounded_rectangle([x - sw / 2, foot_y - 34, x + sw / 2, foot_y + 6], 14, fill=(230, 232, 240), outline=(90, 95, 120), width=3)
    d.rounded_rectangle([x - 52, foot_y - 28, x + 52, foot_y - 6], 5, fill=(20, 30, 26))
    d.text((x, foot_y - 17), lcd, font=F(18, "Black"), fill=lcd_col, anchor="mm")
    fy = foot_y - 36; leg = 120 * (1 - 0.35 * squash); knee_dx = 30 * squash
    hip = fy - leg; d.line([(x - 30, fy), (x - 30 - knee_dx, fy - leg / 2), (x - 12, hip)], fill=col, width=14, joint="curve")
    d.line([(x + 30, fy), (x + 30 + knee_dx, fy - leg / 2), (x + 12, hip)], fill=col, width=14, joint="curve")
    torso = 115 * (1 - 0.12 * squash); sh = hip - torso
    d.line([(x, hip), (x, sh)], fill=col, width=18)
    arm_y = sh + 15 + 40 * squash
    d.line([(x, sh + 12), (x - 55, arm_y + 70)], fill=col, width=12); d.line([(x, sh + 12), (x + 55, arm_y + 70)], fill=col, width=12)
    d.ellipse([x - 32, sh - 70 + 12 * squash, x + 32, sh - 6 + 12 * squash], fill=col)
def gv_ruler(img, th, items, cur=None, y=1290, labels=True, a=1.0):
    x0, x1 = 110, W - 110
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, y - 150, W - 60, y + 100], 24, fill=(6, 8, 18, 190)); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    def X(g): return lerp(x0, x1, (math.log10(g / GV_EARTH) - GV_LOG[0]) / (GV_LOG[1] - GV_LOG[0]))
    d.line([(x0, y), (x1, y)], fill=(110, 115, 150), width=6)
    for v, lab in ((0.5, "½×"), (1, "1×"), (2, "2×"), (5, "5×"), (10, "10×"), (30, "30×")):
        x = X(v * GV_EARTH); d.line([(x, y - 12), (x, y + 12)], fill=(160, 165, 195), width=3)
        d.text((x, y + 36), lab, font=F(26, "Bold"), fill=(160, 165, 195), anchor="mm")
    x = X(8.87); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(110, 110, 130))
    if labels: d.text((x - 16, y + 68), "Venus, Uranus", font=F(22, "Bold"), fill=(130, 130, 150), anchor="rm")
    for o in items:
        if cur is not None and o["rank"] < cur["rank"]: continue
        v = o["vis"]; x = X(v["g"]); on = cur is None or o is cur
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=tuple(v["col"]) if on else (120, 120, 140))
        dy, dx = {5: (-44, -34), 4: (-82, 0), 3: (-120, 34)}.get(o["rank"], (-44, 0))
        d.text((x + dx, y + dy), f"#{o['rank']}", font=F(30, "Black"), fill=tuple(v["col"]) if on else (140, 140, 160), anchor="mm")
    d.text((x1, y + 74), "gravity, × Earth's (log scale)", font=F(24, "SemiBold"), fill=(150, 155, 185), anchor="rm")
def gravity_vis(img, it, th, t, dur):
    v = it["vis"]; bp = max(0.0, min(1.0, (t - 0.4) / max(1.2, dur * 0.55))); r = v["g"] / GV_EARTH
    gv_surface(img, v["kind"], tuple(v["col"]), t)
    kg = 70 * (1 + (r - 1) * easeio(bp))
    sq = min(1.0, math.log10(1 + (r - 1) * easeio(bp)) / math.log10(28)) if r > 1 else 0.0
    gv_person(img, W / 2, 1078, sq, lcd=f"{kg:,.0f} kg")
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([W / 2 - 250, 430, W / 2 + 250, 560], 24, fill=(14, 22, 18, 230), outline=(120, 255, 160, 200), width=4); img.alpha_composite(lay)
    text(img, (W / 2, 495), f"{kg:,.0f} kg", 96, (120, 255, 160))
    text(img, (W / 2, 600), "a 70 kg person on the scale", 34, (220, 225, 240), w="Bold", stroke=3)
    if v.get("note"): text(img, (W / 2, 660), v["note"], 36, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.2) / 0.5), stroke=3)
    gv_ruler(img, th, ALL_ITEMS, cur=it, y=1250)

# ---------- rank19: "litre" (one litre of each planet, poured into a jar on a kitchen scale) ----------
LT_MAX = 6.0  # kg per litre on the bar
def lt_jar(img, cx, base_y, fill_col, fill=1.0, t=0.0, w=230, h=300, label=None, a=1.0, swirl=True):
    """code-drawn glass jar (1 litre) on a scale plate; filled with the planet's average stuff (banded layers)"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, x1, y1 = cx - w / 2, cx + w / 2, base_y; y0 = y1 - h
    top = y1 - h * 0.92 * max(0.0, min(1.0, fill))
    if fill > 0 and top < y1 - 30:
        c = tuple(fill_col)
        d.rounded_rectangle([x0 + 10, top, x1 - 10, y1 - 8], 18, fill=c + (int(240 * a),))
        for k in range(6):  # strata / swirls inside the jar
            yy = top + (y1 - top) * (k + 0.5) / 6 + (5 * math.sin(t * 1.3 + k) if swirl else 0)
            if yy < top + 6: continue
            cc = tuple(int(v * (0.72 if k % 2 else 1.15)) for v in c); cc = tuple(min(255, v) for v in cc)
            d.line([(x0 + 14, yy), (x1 - 14, yy + 6 * math.sin(k))], fill=cc + (int(170 * a),), width=10)
    d.rounded_rectangle([x0, y0, x1, y1], 26, outline=(220, 235, 255, int(230 * a)), width=6)
    d.rectangle([x0 + 20, y0 - 30, x1 - 20, y0 + 4], fill=(150, 160, 190, int(255 * a)))  # lid
    d.line([(x0 + 22, y0 + 30), (x0 + 22, y1 - 40)], fill=(255, 255, 255, int(110 * a)), width=8)  # glass glint
    img.alpha_composite(lay)
    if label: text(img, (cx, y0 - 70), label, 40, (240, 240, 250), w="ExtraBold", a=a, stroke=3)
def lt_scale(img, cx, y, lcd, lcd_col=(120, 255, 160), w=360, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + 110], 22, fill=(225, 228, 238, int(255 * a)), outline=(90, 95, 120, int(255 * a)), width=4)
    d.rounded_rectangle([cx - w * 0.3, y + 28, cx + w * 0.3, y + 92], 10, fill=(20, 28, 24, int(255 * a)))
    img.alpha_composite(lay)
    text(img, (cx, y + 61), lcd, 50 if w > 300 else 34, lcd_col, a=a)
def lt_bar(img, th, items, cur=None, y=1215, a=1.0, labels=True):
    x0, x1 = 120, W - 120
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, y - 120, W - 60, y + 95], 24, fill=(6, 8, 18, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    def X(v): return lerp(x0, x1, v / LT_MAX)
    d.line([(x0, y), (x1, y)], fill=(110, 115, 150), width=6)
    for v in range(0, 7):
        d.line([(X(v), y - 10), (X(v), y + 10)], fill=(160, 165, 195), width=3); d.text((X(v), y + 34), f"{v}", font=F(26, "Bold"), fill=(160, 165, 195), anchor="mm")
    xw = X(1.0); d.line([(xw, y - 60), (xw, y + 10)], fill=(90, 160, 255), width=4)
    if labels: d.text((xw + 10, y - 68), "water", font=F(24, "Bold"), fill=(110, 170, 255), anchor="lm")
    xs = X(0.687); d.ellipse([xs - 8, y - 8, xs + 8, y + 8], fill=(225, 200, 150))
    if labels: d.text((xs, y + 66), "Saturn", font=F(22, "Bold"), fill=(225, 200, 150), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] < cur["rank"]: continue
        v = o["vis"]; x = X(v["kgl"]); on = cur is None or o is cur
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=tuple(v["col"]) if on else (120, 120, 140))
        dy = {5: -44, 4: -92, 3: -44, 2: -92, 1: -44}.get(o["rank"], -44)
        d.text((x, y + dy), f"#{o['rank']}", font=F(28, "Black"), fill=tuple(v["col"]) if on else (140, 140, 160), anchor="mm")
    d.text((x1, y + 72), "kilograms per litre, planet average", font=F(24, "SemiBold"), fill=(150, 155, 185), anchor="rm")
def litre_vis(img, it, th, t, dur):
    v = it["vis"]; bp = max(0.0, min(1.0, (t - 0.3) / max(1.2, dur * 0.5)))
    jx, base = W / 2 + 130, 880
    # pour stream from above while filling
    if bp < 1:
        d = ImageDraw.Draw(img); d.line([(jx, 430), (jx, base - 300 * 0.92 * easeio(bp))], fill=tuple(v["col"]), width=22)
    lt_jar(img, jx, base, v["col"], easeio(bp), t, label="1 litre of " + it["name"])
    lt_scale(img, jx, base + 6, f"{v['kgl'] * easeio(bp):.2f} kg")
    # reference: a 1-litre bottle of water, always 1.00 kg
    bx = 210
    lt_jar(img, bx, base, (70, 130, 230), 1.0, t, w=140, h=210, label="1 litre of water", swirl=False)
    lt_scale(img, bx, base + 6, "1.00 kg", lcd_col=(140, 190, 255), w=220)
    if v.get("note"): text(img, (W / 2, 1035), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.0) / 0.5), stroke=3)
    lt_bar(img, th, ALL_ITEMS, cur=it, y=1180, labels=False)


# ---------- rank20: "beads" (Earths strung like beads across each planet's diameter, one common scale) ----------
BD_K = 430 / 71492  # px per km: Jupiter's equatorial radius = 430 px; every item uses this same scale
_bd = {}
def bd_body(kind, r, col):
    key = (kind, int(r), tuple(col))
    if key not in _bd:
        if kind == "jupiter":
            base = R.jup10(500, 0.0); k = r / 500.0; _bd[key] = base.resize((int(base.width * k), int(base.height * k)), Image.BILINEAR)
        elif kind == "earth": _bd[key] = R.earth_sprite(max(3, int(r)))
        else: _bd[key] = R.planet_sprite(max(3, int(r)), tuple(col))
    return _bd[key]
def bd_planet(img, kind, col, cx, cy, r, a=1.0):
    if kind == "ringed":  # back half of the rings, planet, front half
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(5):
            rr = r * (1.35 + k * 0.12); d.arc([cx - rr, cy - rr * 0.28, cx + rr, cy + rr * 0.28], 180, 360, fill=(220, 200, 160, int(170 * a)), width=7)
        img.alpha_composite(lay)
    R.paste_c(img, bd_body(kind, r, col), cx, cy, a)
    if kind == "ringed":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(5):
            rr = r * (1.35 + k * 0.12); d.arc([cx - rr, cy - rr * 0.28, cx + rr, cy + rr * 0.28], 0, 180, fill=(235, 215, 170, int(200 * a)), width=7)
        img.alpha_composite(lay)
def beads_vis(img, it, th, t, dur):
    """the planet TO A COMMON SCALE (Jupiter r = 430 px), then Earths (same scale, 37.8 px wide... r = 38 px) drop in one by one along a
    string across its equator; the counter climbs to vis.earths; a ghost outline of Jupiter shows how far the smaller ones are from #1"""
    v = it["vis"]; acc = tuple(th["accent"]); cx, cy = W / 2, 820
    r = v["km"] / 2 * BD_K; er = 12756 / 2 * BD_K
    d = ImageDraw.Draw(img)
    rj = 71492 * BD_K
    if v["km"] < 140000:
        for k in range(0, 360, 8): d.arc([cx - rj, cy - rj, cx + rj, cy + rj], k, k + 4, fill=(120, 120, 150), width=3)
        d.text((cx, cy - rj - 22), "#1's size", font=F(26, "Bold"), fill=(140, 140, 170), anchor="mm")
    bd_planet(img, v["kind"], v["col"], cx, cy, r, ease(t / 0.4))
    p = max(0.0, min(1.0, (t - 0.7) / max(1.0, dur * 0.55))); n = v["earths"] * p
    d = ImageDraw.Draw(img); d.line([(cx - r, cy), (cx + r, cy)], fill=(255, 255, 255), width=3)
    full = int(n); whole = int(v["earths"] + 1e-6)
    for i in range(min(whole, full + 1) if v.get("kind") != "earth" else 0):
        x = cx - r + er + i * 2 * er; drop = 0 if i < full else (1 - (n - full)) * 160
        R.paste_c(img, bd_body("earth", er, (0, 0, 0)), x, cy - drop)
    if v.get("kind") == "earth":
        vr = 12104 / 2 * BD_K; d = ImageDraw.Draw(img)
        d.ellipse([cx + 160 - vr, cy - vr, cx + 160 + vr, cy + vr], fill=(220, 190, 130)); d.text((cx + 160, cy + vr + 30), "Venus", font=F(30, "Bold"), fill=(230, 200, 150), anchor="mm")
        R.paste_c(img, bd_body("earth", er, (0, 0, 0)), cx, cy); d = ImageDraw.Draw(img)
        d.text((cx, cy + er + 30), "Earth", font=F(30, "Bold"), fill=(140, 190, 255), anchor="mm")
    text(img, (W / 2, 1220), f"{n:.2f} Earths wide" if v["earths"] > 1.01 else "1 Earth wide", 54, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.6) / 0.3), stroke=4)
    if v.get("note"): text(img, (W / 2, 1290), v["note"], 36, (235, 235, 245), w="Bold", a=ease((t - 1.2) / 0.4), stroke=3)

# ---- rank21: "tilt" — axial tilt. The planet (banded, rotated by its obliquity) sits on a horizontal orbit-plane line; a dashed vertical
# line = "straight up" (0°), a protractor arc sweeps from vertical to the spin axis while the degree counter climbs; Earth's 23.4° is a
# ghost axis for reference; vis.retro = spins backward (curved arrow flips); vis.kind = gas | ice | rock | ringed.
_tl = {}
def tl_body(kind, r, col):
    key = (kind, int(r), tuple(col))
    if key not in _tl:
        spr = R.planet_sprite(max(4, int(r)), tuple(col), light=(-0.7, -0.5)).copy()
        w, h = spr.size; cx, cy = w / 2, h / 2
        band = Image.new("RGBA", spr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(band)
        nb = {"gas": 9, "ringed": 7, "ice": 3, "rock": 0}.get(kind, 4)
        for i in range(nb):
            y = cy - r + (i + 0.6) * 2 * r / (nb + 0.4)
            dark = tuple(int(c * (0.72 if i % 2 else 1.12)) for c in col)
            d.rectangle([0, y - r * 0.06, w, y + r * 0.06], fill=tuple(min(255, c) for c in dark) + (110,))
        m = Image.new("L", spr.size, 0); ImageDraw.Draw(m).ellipse([cx - r + 2, cy - r + 2, cx + r - 2, cy + r - 2], fill=255)
        bb = Image.new("RGBA", spr.size, (0, 0, 0, 0)); bb.paste(band, (0, 0), m); spr.alpha_composite(bb)
        if kind == "rock":  # polar cap
            dd = ImageDraw.Draw(spr); dd.ellipse([cx - r * 0.35, cy - r * 0.98, cx + r * 0.35, cy - r * 0.78], fill=(245, 245, 250, 220))
        _tl[key] = spr
    return _tl[key]
def tl_planet(img, kind, col, cx, cy, r, deg, spin, a=1.0, axis=True, retro=False):
    """planet tilted by deg (clockwise from straight up), spin = phase for the moving surface marker"""
    big = Image.new("RGBA", (int(r * 4.2), int(r * 4.2)), (0, 0, 0, 0)); bc = big.width / 2
    d = ImageDraw.Draw(big)
    if kind == "ringed":
        for k in range(4):
            rr = r * (1.4 + k * 0.13); d.arc([bc - rr, bc - rr * 0.22, bc + rr, bc + rr * 0.22], 180, 360, fill=(225, 205, 160, 190), width=max(2, int(r * 0.05)))
    if axis: d.line([(bc, bc - r * 1.75), (bc, bc + r * 1.75)], fill=(255, 255, 255, 230), width=max(3, int(r * 0.04)))
    spr = tl_body(kind, r, col); big.alpha_composite(spr, (int(bc - spr.width / 2), int(bc - spr.height / 2)))
    d = ImageDraw.Draw(big)
    # moving surface marker shows the spin direction (sped up)
    ph = (spin * (-1 if retro else 1)) % 1.0; x = bc + r * 0.85 * math.sin(2 * math.pi * ph)
    if math.cos(2 * math.pi * ph) > 0: d.ellipse([x - r * 0.08, bc - r * 0.08, x + r * 0.08, bc + r * 0.08], fill=(255, 255, 255, 200))
    if kind == "ringed":
        for k in range(4):
            rr = r * (1.4 + k * 0.13); d.arc([bc - rr, bc - rr * 0.22, bc + rr, bc + rr * 0.22], 0, 180, fill=(240, 220, 175, 220), width=max(2, int(r * 0.05)))
    if axis:
        d.line([(bc, bc - r * 1.75), (bc, bc - r * 1.02)], fill=(255, 255, 255, 240), width=max(3, int(r * 0.04)))
        d.polygon([(bc, bc - r * 1.92), (bc - r * 0.1, bc - r * 1.72), (bc + r * 0.1, bc - r * 1.72)], fill=(255, 255, 255, 240))
        d.text((bc + r * 0.14, bc - r * 1.8), "N", font=F(max(18, int(r * 0.18)), "Black"), fill=(255, 255, 255, 230), anchor="lm")
    big = big.rotate(-deg, resample=Image.BICUBIC)
    R.paste_c(img, big, cx, cy, a)
def tl_arc(img, cx, cy, rad, deg, col, a=1.0, label=True):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(0, 40):  # dashed vertical "straight up" reference
        y0 = cy - rad * 1.15 + k * rad * 2.3 / 40
        if k % 2 == 0: d.line([(cx, y0), (cx, y0 + rad * 2.3 / 80)], fill=(200, 205, 230, int(160 * a)), width=3)
    if deg > 0.3: d.arc([cx - rad, cy - rad, cx + rad, cy + rad], -90, -90 + deg, fill=col + (int(255 * a),), width=10)
    img.alpha_composite(lay)
def tl_ghost(img, cx, cy, L, deg, col=(120, 190, 255), a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s, c = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    for k in range(16):
        f0, f1 = -1 + k * 2 / 16, -1 + (k + 0.5) * 2 / 16
        d.line([(cx + s * L * f0, cy - c * L * f0), (cx + s * L * f1, cy - c * L * f1)], fill=col + (int(200 * a),), width=4)
    img.alpha_composite(lay)
    text(img, (cx - s * L - 20, cy + c * L + 10), "Earth 23.4°", 30, col, w="Bold", a=a, anchor="rm", stroke=3)
def tilt_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"]); cx, cy = W / 2, 830; r = v.get("r", 230)
    d = ImageDraw.Draw(img)
    d.line([(60, cy), (W - 60, cy)], fill=(150, 160, 200), width=3)
    d.text((W - 70, cy + 26), "orbit plane", font=F(26, "SemiBold"), fill=(150, 160, 200), anchor="rm")
    p = easeio((t - 0.5) / max(1.2, dur * 0.5)); deg = v["deg"] * p
    tl_arc(img, cx, cy, r * 1.55, deg, acc)
    if v["deg"] > 30 or v.get("ghost"): tl_ghost(img, cx, cy, r * 1.6, 23.44, a=ease((t - 0.3) / 0.4))
    tl_planet(img, v["kind"], tuple(v["col"]), cx, cy, r, deg, t * 0.35, ease(t / 0.35), retro=v.get("retro", False))
    text(img, (W - 190, 470), f"{deg:.1f}°", 72, acc, a=ease((t - 0.4) / 0.3), stroke=4)
    text(img, (W - 190, 525), "from straight up", 26, (200, 205, 230), w="SemiBold", a=ease((t - 0.4) / 0.3), stroke=2)
    if v.get("note"): text(img, (W / 2, 1265), v["note"], 38, (235, 235, 245), w="Bold", a=ease((t - 1.4) / 0.4), stroke=3)

# ---- rank22: "pair" — each moon next to its own planet; the planet is always the same size, so the moon's size IS the ratio.
PA_R = 300
_pa = {}
def pa_body(kind, r, col):
    key = (kind, int(r), tuple(col))
    if key not in _pa:
        if kind == "gas": _pa[key] = tl_body("gas", r, col)
        elif kind == "ringed": _pa[key] = tl_body("ringed", r, col)
        elif kind == "earth": _pa[key] = R.earth_sprite(max(3, int(r)), glow=None)
        elif kind == "ice": _pa[key] = tl_body("ice", r, col)
        elif kind == "moon": _pa[key] = R.moon8(max(4, int(r)))
        else: _pa[key] = R.planet_sprite(max(3, int(r)), tuple(col), light=(-0.7, -0.5))
    return _pa[key]
def pa_pair(img, v, cx, cy, rp, q, t, a=1.0, label=True):
    """planet of radius rp at (cx, cy); moon slides out to its right by q (0..1)"""
    rm = rp * v["ratio"]
    mx = lerp(cx + rp * 0.2, cx + rp + rm + rp * 0.18, q); my = cy + (1 - q) * rp * 0.1
    if q < 0.5: R.paste_c(img, pa_body(v.get("mkind", "rock"), rm, tuple(v.get("mcol", (190, 185, 180)))), mx, my, a * ease(q * 4))
    if v["kind"] == "ringed": bd_planet(img, "ringed", tuple(v["col"]), cx, cy, rp, a) if rp > 200 else R.paste_c(img, pa_body("ringed", rp, tuple(v["col"])), cx, cy, a)
    else: R.paste_c(img, pa_body(v["kind"], rp, tuple(v["col"])), cx, cy, a)
    if q >= 0.5: R.paste_c(img, pa_body(v.get("mkind", "rock"), rm, tuple(v.get("mcol", (190, 185, 180)))), mx, my, a)
    return mx, my, rm
def pa_bar(img, th, items, cur=None, y=1200, a=1.0):
    d = ImageDraw.Draw(img); x0, x1 = 110, W - 110; mx_ = 0.6
    d.line([(x0, y), (x1, y)], fill=(150, 160, 200), width=4)
    for pc in (0, 10, 20, 30, 40, 50, 60):
        x = lerp(x0, x1, pc / 100 / mx_); d.line([(x, y - 10), (x, y + 10)], fill=(150, 160, 200), width=2)
        d.text((x, y + 34), f"{pc}%", font=F(26, "SemiBold"), fill=(150, 160, 200), anchor="mm")
    for o in items:
        v = o["vis"]; x = lerp(x0, x1, v["ratio"] / mx_); c = tuple(v.get("mcol", th["accent"])) if o is not cur else tuple(th["accent"])
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=c)
        d.text((x + {5: -22, 4: 0, 3: 22}.get(o["rank"], 0), y - 40 - {5: 0, 4: 30, 3: 0}.get(o["rank"], 0)), f"#{o['rank']}", font=F(30, "Black"), fill=c, anchor="mm")
def pair_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"]); cx, cy = 400, 790
    q = easeio((t - 0.4) / max(1.0, dur * 0.45))
    mx, my, rm = pa_pair(img, v, cx, cy, PA_R, q, t, ease(t / 0.35))
    d = ImageDraw.Draw(img)
    d.line([(cx - PA_R, cy + PA_R + 40), (cx + PA_R, cy + PA_R + 40)], fill=tuple(v["col"]), width=5)
    d.text((cx, cy + PA_R + 78), v.get("pname", ""), font=F(34, "ExtraBold"), fill=tuple(v["col"]), anchor="mm")
    if q > 0.5:
        d.line([(mx - rm, my + PA_R + 40), (mx + rm, my + PA_R + 40)], fill=acc, width=5)
        text(img, (mx, my - rm - 46), v.get("mname", ""), 38, acc, w="ExtraBold", stroke=3)
    pa_bar(img, th, [o for o in ALL_ITEMS if o["rank"] >= it["rank"]], cur=it, y=1240, a=ease((t - 0.8) / 0.4))
    if v.get("note"): text(img, (W / 2, 560), v["note"], 36, (235, 235, 245), w="Bold", a=ease((t - 1.6) / 0.4), stroke=3)

# ---- rank23: "swarm" — every known moon as a dot circling its planet (orbits illustrative, not to scale: inner moons fast, outer slow,
# many tilted / backward like the real irregular moons). The dots appear one by one while the big number counts up.
def sw_orbits(n, seed, r):
    rng = random.Random(seed); out = []
    for i in range(n):
        a = r * (1.35 + 2.0 * rng.random() ** 0.7); e = rng.uniform(0.0, 0.35); tilt = rng.uniform(-0.9, 0.9)
        ph = rng.uniform(0, 2 * math.pi); sp = (r / a) ** 1.5 * rng.choice([1, 1, 1, -1]) * 1.6
        out.append((a, e, tilt, ph, sp, rng.uniform(2.5, 5.5)))
    return out
def sw_draw(img, cx, cy, orbs, shown, t, col, a=1.0, flat=0.55):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (ra, e, tilt, ph, sp, s) in enumerate(orbs):
        if i >= shown: break
        th_ = ph + sp * t; x0 = ra * math.cos(th_); y0 = ra * (1 - e) * math.sin(th_) * flat
        x = cx + x0 * math.cos(tilt) - y0 * math.sin(tilt); y = cy + x0 * math.sin(tilt) * 0.5 + y0 * math.cos(tilt)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col + (int(235 * a),))
    img.alpha_composite(lay)
def sw_planet(img, v, cx, cy, r, a=1.0):
    k = v["kind"]
    if k in ("ringed", "jupiter", "earth"): bd_planet(img, k, tuple(v["col"]), cx, cy, r, a)
    else: R.paste_c(img, tl_body("ice" if k == "ice" else "rock", r, tuple(v["col"])), cx, cy, a)
def swarm_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"]); cx, cy = W / 2, 830; r = v.get("r", 150)
    n = v["n"]; p = easeio((t - 0.5) / 1.6); shown = int(round(n * p))
    orbs = sw_orbits(n, 23 + n, r)
    sw_planet(img, v, cx, cy, r, ease(t / 0.35))
    if v.get("names"):  # few moons: big labelled dots on visible orbits
        d = ImageDraw.Draw(img)
        for j, (nm, ra) in enumerate(v["names"]):
            rr = r * ra; d.ellipse([cx - rr, cy - rr * 0.35, cx + rr, cy + rr * 0.35], outline=(150, 160, 200), width=2)
            if j < shown:
                th_ = t * (1.3 if j == 0 else 0.5) + j * 2.0; x = cx + rr * math.cos(th_); y = cy + rr * 0.35 * math.sin(th_)
                d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=acc); d.text((x, y - 34), nm, font=F(32, "ExtraBold"), fill=acc, anchor="mm")
    else:
        sw_draw(img, cx, cy, orbs, shown, t, acc)
    if v.get("note"): text(img, (W / 2, 1270), v["note"], 36, (235, 235, 245), w="Bold", a=ease((t - 1.6) / 0.4), stroke=3)
def sw_waffle(img, th, items, t, a=1.0, x0=110, y0=430, step=19, cols=30):
    """outro: every moon as one square, one block per planet, largest first; + the 'all the others combined' line"""
    acc = tuple(th["accent"]); y = y0
    for o in sorted(items, key=lambda o: o["rank"]):
        v = o["vis"]; n = v["n"]; rows = (n + cols - 1) // cols
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        q = easeio((t - 0.2 * (o["rank"] - 1)) / 1.2); m = int(n * q)
        for i in range(m):
            cx_ = x0 + 170 + (i % cols) * step; cy_ = y + (i // cols) * step
            d.rectangle([cx_, cy_, cx_ + step - 5, cy_ + step - 5], fill=tuple(v["col"]) + (int(255 * a),))
        img.alpha_composite(lay)
        text(img, (x0, y + 8), o["name"], 30, tuple(v["col"]), w="ExtraBold", a=a, stroke=3, anchor="lm")
        text(img, (x0, y + 42), f"{n}", 34, (255, 255, 255), a=a, stroke=3, anchor="lm")
        y += max(rows * step, 72) + 28
    return y

# ---- rank24: "dwarfs" — each official dwarf planet TO SCALE inside a dashed outline of our Moon (0.15 px/km) + a square-root strip of
# its average distance from the Sun with "sunlight takes N h"
DW_K = 0.15
DW_STRIP = (110, W - 110, 1150, 70.0)
_dw = {}
def dw_body(kind, r, ang=0.0):
    key = (kind, int(r), round(ang, 1) if kind == "haumea" else 0)
    if key in _dw: return _dw[key]
    r = max(4, int(r))
    if kind == "ceres":
        im = R.planet_sprite(r, (150, 148, 145), light=(-0.7, -0.5)).copy(); d = ImageDraw.Draw(im); c = im.width / 2
        for (ox, oy, s) in ((0.25, -0.1, 0.07), (0.32, -0.05, 0.04)): d.ellipse([c + ox * r - s * r, c + oy * r - s * r, c + ox * r + s * r, c + oy * r + s * r], fill=(245, 245, 240, 255))
        for (ox, oy, s) in ((-0.3, 0.3, 0.16), (0.1, 0.45, 0.1), (-0.5, -0.2, 0.12)): d.ellipse([c + ox * r - s * r, c + oy * r - s * r, c + ox * r + s * r, c + oy * r + s * r], outline=(110, 108, 106, 255), width=2)
    elif kind == "makemake": im = R.planet_sprite(r, (190, 120, 90), light=(-0.7, -0.5))
    elif kind == "eris": im = R.planet_sprite(r, (225, 225, 230), light=(-0.7, -0.5))
    elif kind == "pluto":
        im = R.planet_sprite(r, (200, 160, 120), light=(-0.7, -0.5)).copy(); d = ImageDraw.Draw(im); c = im.width / 2
        hx, hy, hs = c + 0.15 * r, c + 0.2 * r, 0.32 * r
        d.ellipse([hx - hs, hy - hs * 0.9, hx, hy + hs * 0.3], fill=(245, 238, 225, 235)); d.ellipse([hx - hs * 0.2, hy - hs * 0.8, hx + hs * 0.8, hy + hs * 0.3], fill=(245, 238, 225, 235))
        d.polygon([(hx - hs, hy - hs * 0.1), (hx + hs * 0.75, hy - hs * 0.1), (hx, hy + hs * 1.0)], fill=(245, 238, 225, 235))
    else:  # haumea: elongated egg, stretched along a rotating axis (ang)
        sx = 2322 / 1585.0; sy = 1026 / 1585.0 * 1.0
        base = R.planet_sprite(r, (235, 235, 240), light=(-0.7, -0.5))
        k = abs(math.cos(ang)); wx = lerp(1704 / 1585.0, sx, k)
        im = base.resize((max(4, int(base.width * wx)), max(4, int(base.height * 1704 / 1585.0 * 0.9))), Image.LANCZOS)
    if len(_dw) > 200: _dw.clear()
    _dw[key] = im; return im
def dw_x(au):
    x0, x1, y, mx = DW_STRIP; return lerp(x0, x1, math.sqrt(au / mx))
def dw_strip(img, th, items, cur=None, prog=1.0, a=1.0):
    x0, x1, y, mx = DW_STRIP; d = ImageDraw.Draw(img); acc = tuple(th["accent"])
    d.line([(x0, y), (x0 + (x1 - x0) * prog, y)], fill=(150, 160, 200), width=4)
    R.paste_c(img, R.sun_sprite(9), x0, y, a); d = ImageDraw.Draw(img)
    for au, lab in ((1, "Earth"), (30.07, "Neptune")):
        x = dw_x(au); d.line([(x, y - 12), (x, y + 12)], fill=(150, 160, 200), width=3); d.text((x, y + 36), lab, font=F(24, "SemiBold"), fill=(150, 160, 200), anchor="mm")
    for o in items:
        v = o["vis"]; x = dw_x(v["au"]); c = acc if o is cur else tuple(v["col"])
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=c)
        d.text((x, y - 36 - {4: 30, 1: 60}.get(o["rank"], 0)), f"#{o['rank']}", font=F(28, "Black"), fill=c, anchor="mm")
    d.text((x1, y + 66), "average distance from the Sun · square-root scale", font=F(24, "SemiBold"), fill=(150, 160, 200), anchor="rm")
def dw_moon(img, cx, cy, a=1.0):
    rm = 3474.8 / 2 * DW_K; d = ImageDraw.Draw(img); n = 72
    for k in range(0, n, 2):
        a0 = 2 * math.pi * k / n; a1 = 2 * math.pi * (k + 1) / n
        d.line([(cx + rm * math.cos(a0), cy + rm * math.sin(a0)), (cx + rm * math.cos(a1), cy + rm * math.sin(a1))], fill=(200, 205, 230), width=4)
    d.text((cx + rm * 0.72 + 10, cy - rm * 0.72 - 14), "our Moon", font=F(30, "Bold"), fill=(200, 205, 230), anchor="lm")
    return rm
def dwarfs_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"]); cx, cy = W / 2 - 30, 760
    dw_moon(img, cx, cy)
    r = v["km"] / 2 * DW_K * easeio((t - 0.3) / 1.0)
    if r > 3: R.paste_c(img, dw_body(v["kind"], r, t * 1.6), cx, cy)
    d = ImageDraw.Draw(img)
    if v.get("note"): text(img, (W / 2, 470), v["note"], 36, (235, 235, 245), w="Bold", a=ease((t - 1.4) / 0.4), stroke=3)
    if v["kind"] == "haumea" and r > 20:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        rr = 2287 / 2 * DW_K; dl.ellipse([cx - rr, cy - rr * 0.18, cx + rr, cy + rr * 0.18], outline=(220, 220, 235, 150), width=3); img.alpha_composite(lay)
    hours = v["au"] * 8.317 / 60
    dw_strip(img, th, [o for o in ALL_ITEMS if o["rank"] >= it["rank"]], cur=it, prog=1.0, a=ease((t - 0.6) / 0.4))
    text(img, (W / 2, 1300), f"sunlight takes {hours:.1f} h to get there" if hours >= 1 else f"sunlight takes {hours * 60:.0f} min to get there", 34, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.0) / 0.4), stroke=3)

# ---- rank25: "pressure" — an analog pressure gauge on a LOG dial (10 microbar -> 100 bar, 7 decades over 270°) whose needle sweeps to the
# world's surface pressure, above a strip of that world's ground under a sky whose haze thickness follows the log pressure; vis.bar (bar),
# vis.col (ground), vis.sky (sky tint), vis.note, vis.eq (an everyday equivalent). Hook = needle thrashing over "? ? ?"; outro = all 5 needles.
PG_C, PG_R = (W / 2, 800), 270
PG_LO, PG_HI, PG_A0, PG_SPAN = -5.0, 2.0, 135.0, 270.0  # angles in degrees, screen coords (0 = right, clockwise)
def pg_ang(bar):
    f = (math.log10(max(bar, 1e-6)) - PG_LO) / (PG_HI - PG_LO); return math.radians(PG_A0 + PG_SPAN * min(1.05, max(-0.03, f)))
def pg_dial(img, th, a=1.0):
    cx, cy = PG_C; r = PG_R; lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26], fill=(70, 74, 92, int(255 * a)))
    d.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14], fill=(150, 156, 176, int(255 * a)))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(238, 234, 222, int(255 * a)))
    # red zone above 10 bar
    a10, a100 = math.degrees(pg_ang(10)), math.degrees(pg_ang(100))
    d.arc([cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18], a10, a100, fill=(220, 60, 50, int(255 * a)), width=22)
    a_e0, a_e1 = math.degrees(pg_ang(0.5)), math.degrees(pg_ang(2))
    d.arc([cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18], a_e0, a_e1, fill=(70, 170, 110, int(255 * a)), width=22)
    labs = {-5: "10µ", -4: "100µ", -3: "0.001", -2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}
    for k in range(-5, 3):
        an = pg_ang(10 ** k)
        d.line([(cx + (r - 48) * math.cos(an), cy + (r - 48) * math.sin(an)), (cx + (r - 6) * math.cos(an), cy + (r - 6) * math.sin(an))], fill=(30, 30, 40, int(255 * a)), width=6)
        d.text((cx + (r - 84) * math.cos(an), cy + (r - 84) * math.sin(an)), labs[k], font=F(30, "Black"), fill=(30, 30, 40, int(255 * a)), anchor="mm")
        if k < 2:
            for s in (2, 3, 5, 7):
                an2 = pg_ang(s * 10 ** k)
                d.line([(cx + (r - 24) * math.cos(an2), cy + (r - 24) * math.sin(an2)), (cx + (r - 6) * math.cos(an2), cy + (r - 6) * math.sin(an2))], fill=(60, 60, 70, int(255 * a)), width=3)
    d.text((cx, cy + 70), "BAR", font=F(40, "Black"), fill=(40, 40, 50, int(255 * a)), anchor="mm")
    d.text((cx, cy + 106), "log scale", font=F(22, "SemiBold"), fill=(90, 90, 100, int(255 * a)), anchor="mm")
    img.alpha_composite(lay)
def pg_needle(img, ang, col, a=1.0, w=12, hub=True):
    cx, cy = PG_C; L = PG_R - 40; lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tip = (cx + L * math.cos(ang), cy + L * math.sin(ang)); back = (cx - 50 * math.cos(ang), cy - 50 * math.sin(ang))
    nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
    d.polygon([(back[0] + nx, back[1] + ny), tip, (back[0] - nx, back[1] - ny)], fill=tuple(col) + (int(255 * a),))
    if hub: d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(40, 40, 50, int(255 * a))); d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(200, 200, 210, int(255 * a)))
    img.alpha_composite(lay)
def pg_ground(img, v, q, t, y0=1110, y1=1290, a=1.0):
    """sky over the world's ground; haze opacity follows log pressure (thin air = black sky with stars, thick = glowing murk)"""
    f = (math.log10(max(v["bar"], 1e-6)) - PG_LO) / (PG_HI - PG_LO) * q
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); sky = tuple(v.get("sky", (120, 170, 230)))
    for y in range(y0, y1 - 46, 3):
        k = (y - y0) / (y1 - 46 - y0); al = int(255 * a * min(1.0, f * (0.25 + 0.95 * k)))
        d.line([(90, y), (W - 90, y)], fill=sky + (al,), width=3)
    col = tuple(v["col"]); pts = [(90, y1)]
    for i in range(0, 41):
        x = lerp(90, W - 90, i / 40); pts.append((x, y1 - 46 + 10 * math.sin(i * 1.3 + v["bar"]) + 6 * math.sin(i * 0.4)))
    pts.append((W - 90, y1)); d.polygon(pts, fill=col + (int(255 * a),))
    # a little astronaut / person standing on it
    px = W / 2 + 200; py = y1 - 46
    d.ellipse([px - 9, py - 62, px + 9, py - 44], fill=(245, 245, 250, int(255 * a))); d.line([(px, py - 44), (px, py - 18)], fill=(245, 245, 250, int(255 * a)), width=6)
    d.line([(px, py - 18), (px - 9, py)], fill=(245, 245, 250, int(255 * a)), width=5); d.line([(px, py - 18), (px + 9, py)], fill=(245, 245, 250, int(255 * a)), width=5)
    d.line([(px - 14, py - 38), (px + 14, py - 38)], fill=(245, 245, 250, int(255 * a)), width=5)
    d.rounded_rectangle([90, y0, W - 90, y1], 18, outline=(150, 160, 200, int(200 * a)), width=3)
    img.alpha_composite(lay)
def pressure_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"])
    pg_dial(img, th, ease(t / 0.3))
    q = easeio((t - 0.4) / max(1.0, dur * 0.45))
    wob = 0.04 * math.sin(t * 9) * (1 - q) if q < 1 else 0.004 * math.sin(t * 7)
    ang = lerp(pg_ang(1e-5) - 0.05, pg_ang(v["bar"]), q) + wob
    for o in ALL_ITEMS:
        if o["rank"] > it["rank"]: pg_needle(img, pg_ang(o["vis"]["bar"]), tuple(o["vis"]["col"]), 0.45, w=8, hub=False)
    pg_needle(img, ang, acc)
    pg_ground(img, v, q, t)
    if v.get("note"): text(img, (W / 2, 470), v["note"], 36, (235, 235, 245), w="Bold", a=ease((t - 1.4) / 0.4), stroke=3)
    if v.get("eq"): text(img, (W / 2, 1150), v["eq"], 36, (255, 255, 255), w="ExtraBold", a=ease((t - 1.8) / 0.4), stroke=4)

# ---- rank26: "storm" — a code-drawn storm seen from above, spinning, TO SCALE with an Earth disc at the same km/px (scale chosen per item
# so the bigger of the two fills ~640 px); vis.km = storm width, vis.kind = spiral | oval | hex | band (band = a white belt wrapped around
# Saturn at 35°N, vis.planet_km), vis.col; bottom: log width bar 1,000 -> 1,000,000 km with revealed storms ticked.
# Hook = a grey "?" spiral spinning under the big number; outro = the five widths on the bar + five mini-storms.
_stc = {}
def st_sprite(kind, col, S=520):
    key = (kind, tuple(col))
    if key in _stc: return _stc[key]
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); c = S / 2
    if kind == "oval":
        nx, ny = (xx - c) / c, (yy - c) / (c * 0.6)
    else:
        nx, ny = (xx - c) / c, (yy - c) / c
    r = np.sqrt(nx ** 2 + ny ** 2) + 1e-4; th = np.arctan2(ny, nx)
    arms = (0.5 + 0.5 * np.cos(3 * th + 5.0 * np.log(r))) ** 2
    if kind == "oval": arms = (0.5 + 0.5 * np.cos(2 * th + 3.0 * np.log(r))) ** 1.5
    body = np.clip(1 - r, 0, 1) ** 0.6
    eye = 1 - np.exp(-(r / 0.07) ** 2) * (0.9 if kind == "spiral" else 0.3)
    lum = (0.35 + 0.65 * arms) * body * eye
    col = np.array(col, np.float32)
    rgb = np.clip(col * (0.55 + 0.6 * lum[..., None]) + 40 * lum[..., None], 0, 255)
    a = np.clip(lum * 330, 0, 255) * (r < 1)
    img_ = Image.fromarray(np.dstack([rgb, a]).astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(1.5))
    _stc[key] = img_
    return img_

def st_draw(img, kind, col, cx, cy, dpx, t, a=1.0):
    dpx = max(6, int(dpx))
    if kind == "hex":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = dpx / 2; rot = t * 0.15
        for k_ in range(10):
            f = 1 - k_ * 0.08
            pts = [(cx + rr * f * math.cos(rot + i * math.pi / 3), cy + rr * f * math.sin(rot + i * math.pi / 3)) for i in range(6)]
            d.polygon(pts, outline=tuple(col) + (int(255 * a * (1 - k_ / 10)),), width=max(2, int(dpx / 70)))
        img.alpha_composite(lay)
        spr = st_sprite("spiral", col).rotate(-t * 40, resample=Image.BILINEAR).resize((int(dpx * 0.12) + 4, int(dpx * 0.12) + 4))
        R.paste_c(img, spr, cx, cy, a)
        return
    spr = st_sprite(kind, col).rotate(-t * (40 if kind == "spiral" else 18), resample=Image.BILINEAR)
    R.paste_c(img, spr.resize((dpx, dpx), Image.BILINEAR), cx, cy, a)

def st_x(km, x0=110, x1=W - 110): return lerp(x0, x1, (math.log10(km) - 3) / 3)
def st_bar(img, th, items, cur=None, y=1250, a=1.0):
    d = ImageDraw.Draw(img)
    d.line([(110, y), (W - 110, y)], fill=(150, 160, 200), width=5)
    for k_, lab in ((3, "1,000 km"), (4, "10,000"), (5, "100,000"), (6, "1 million")):
        x = st_x(10 ** k_); d.line([(x, y - 14), (x, y + 14)], fill=(150, 160, 200), width=4)
        d.text((x, y + 40), lab, font=F(26, "Bold"), fill=(170, 180, 210), anchor="mm")
    xe = st_x(12742); d.line([(xe, y - 30), (xe, y)], fill=(110, 170, 255), width=4); d.text((xe, y - 46), "Earth", font=F(26, "ExtraBold"), fill=(110, 170, 255), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] < cur: continue
        x = st_x(o["vis"]["km"]); c = tuple(o["vis"]["col"]); big = (o["rank"] == cur)
        d.ellipse([x - (13 if big else 9), y - (13 if big else 9), x + (13 if big else 9), y + (13 if big else 9)], fill=c, outline=(0, 0, 0), width=3)

def storm_vis(img, it, th, t, dur):
    v = it["vis"]; col = tuple(v["col"]); km = v["km"]; a = ease(t / 0.3)
    q = easeio((t - 0.3) / max(1.0, dur * 0.4))
    if v["kind"] == "band":
        kpx = 620.0 / v["planet_km"]; cx, cy = W / 2 + 60, 780
        pr = v["planet_km"] / 2 * kpx
        R.paste_c(img, R.planet_sprite(int(pr), (215, 195, 150), light=(-0.7, -0.4)), cx, cy, a)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        yb = cy - pr * math.sin(math.radians(35)); hw = pr * math.cos(math.radians(35))
        xe = lerp(cx - hw, cx + hw, q)
        pts = [(x, yb + 0.10 * pr * (1 - ((x - cx) / hw) ** 2)) for x in np.linspace(cx - hw, xe, 40)]
        for (x, y) in pts: d.ellipse([x - 26, y - 20, x + 26, y + 20], fill=(252, 252, 240, int(200 * a)))
        lay = lay.filter(ImageFilter.GaussianBlur(5))
        mask = Image.new("L", img.size, 0); ImageDraw.Draw(mask).ellipse([cx - pr, cy - pr, cx + pr, cy + pr], fill=255)
        clip = Image.new("RGBA", img.size, (0, 0, 0, 0)); clip.paste(lay, (0, 0), mask); img.alpha_composite(clip)
        er = 12742 / 2 * kpx; ex, ey = 110 + er, 1100 - er
        R.paste_c(img, R.earth_sprite(max(3, int(er))), ex, ey, a)
        text(img, (ex + 10, ey - er - 28), "Earth, same scale", 28, (130, 185, 255), w="ExtraBold", a=a, stroke=3)
    elif v.get("on_earth"):
        kpx = 620.0 / 12742; cx, cy = W / 2, 780
        R.paste_c(img, R.earth_sprite(310), cx, cy, a)
        st_draw(img, v["kind"], col, cx + 60, cy - 70, km * kpx * lerp(0.3, 1.0, q), t, a)
        text(img, (cx, cy + 350), "drawn to scale on Earth", 30, (130, 185, 255), w="ExtraBold", a=a, stroke=3)
    else:
        ref = max(km, 12742); kpx = (520.0 if km < 25000 else 620.0) / ref
        sr = km / 2 * kpx; er = 12742 / 2 * kpx
        if km < 14000:  # about Earth-sized: storm inside an Earth outline
            cx, cy = W / 2, 780
            st_draw(img, v["kind"], col, cx, cy, 2 * sr * lerp(0.2, 1.0, q), t, a)
            d = ImageDraw.Draw(img); d.ellipse([cx - er, cy - er, cx + er, cy + er], outline=(110, 170, 255), width=4)
            text(img, (cx, cy + er + 34), "Earth's outline, same scale", 30, (130, 185, 255), w="ExtraBold", a=a, stroke=3)
        else:
            sx = W - 60 - sr; ex = 60 + er; cy = 800
            st_draw(img, v["kind"], col, sx, cy, 2 * sr * lerp(0.2, 1.0, q), t, a)
            R.paste_c(img, R.earth_sprite(max(3, int(er))), ex, cy + (sr - er) if km > 25000 else cy, a)
            text(img, (ex, (cy + (sr - er) if km > 25000 else cy) - er - 30), "Earth, same scale", 28, (130, 185, 255), w="ExtraBold", a=a, stroke=3)
    st_bar(img, th, ALL_ITEMS, cur=it["rank"], a=a)
    if v.get("note"): text(img, (W / 2, 445), v["note"], 38, (240, 240, 250), w="Bold", a=ease((t - 1.2) / 0.4), stroke=3)

# ---- rank27: "lap" — orbital speed. A top-down (tilted) view of the orbits, radius ∝ sqrt(AU) so Mercury and Jupiter both fit; the
# item's planet runs its lap with a fading trail, its LINEAR speed on screen proportional to the real km/s (LP_PX px/s per km/s), so the
# inner planets visibly race; ghosts of the planets already revealed keep running in their own lanes. Below: a speed bar 0–50 km/s with
# the space station (7.7 km/s) and a rifle bullet (~1 km/s) as references + "New York -> London: N min" (5,570 km / speed).
# Hook = five "?" dots racing around a tiny Sun; outro = all five lapping at once, labelled with km/h.
LP_C = (W / 2, 800); LP_SQ = 0.46; LP_K = 198.0; LP_PX = 9.0
LP_X0, LP_X1, LP_MAX = 110, 970, 50.0
def lp_r(au): return LP_K * math.sqrt(au)
def lp_pos(au, ang):
    r = lp_r(au); return LP_C[0] + r * math.cos(ang), LP_C[1] + r * LP_SQ * math.sin(ang)
def lp_ang(au, kms, t, ph=0.0):
    r = lp_r(au); circ = 2 * math.pi * r * (1 + LP_SQ) / 2
    return ph + 2 * math.pi * (kms * LP_PX * t) / circ
def lp_orbit(img, au, col, a=1.0, w=3):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = lp_r(au)
    d.ellipse([LP_C[0] - r, LP_C[1] - r * LP_SQ, LP_C[0] + r, LP_C[1] + r * LP_SQ], outline=tuple(col) + (int(110 * a),), width=w)
    img.alpha_composite(lay)
def lp_runner(img, au, kms, t, col, rad, a=1.0, ph=0.0, trail=True, label=None, q=False):
    ang = lp_ang(au, kms, t, ph)
    if trail:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        n = 26; span = min(2.6, kms / 14.0)
        for k in range(n):
            x, y = lp_pos(au, ang - span * k / n); rr = rad * (1 - k / n) * 0.9
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=tuple(col) + (int(150 * (1 - k / n) * a),))
        img.alpha_composite(lay)
    x, y = lp_pos(au, ang)
    if q:
        d = ImageDraw.Draw(img); d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=(40, 40, 60), outline=tuple(col), width=4)
        text(img, (x, y), "?", int(rad * 1.6), tuple(col), a=a, stroke=2)
    else:
        R.paste_c(img, R.planet_sprite(max(4, int(rad)), tuple(col), light=(LP_C[0] - x, LP_C[1] - y)), x, y, a)
    if label: text(img, (x, y - rad - 30), label, 30, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
    return x, y
def lp_sun(img, a=1.0): R.paste_c(img, R.sun_sprite(26), LP_C[0], LP_C[1], a)
def lp_x(kms): return lerp(LP_X0, LP_X1, min(kms, LP_MAX) / LP_MAX)
def lp_bar(img, th, items, cur=None, prog=1.0, y=1205, a=1.0):
    acc = tuple(th["accent"]); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([LP_X0 - 10, y - 16, LP_X1 + 10, y + 16], 16, fill=(20, 24, 40, int(220 * a)), outline=(120, 130, 170, int(200 * a)), width=2)
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for kv in range(0, 51, 10):
        x = lp_x(kv); d.line([(x, y + 18), (x, y + 30)], fill=(150, 160, 190), width=2)
        d.text((x, y + 48), f"{kv}", font=F(24, "Bold"), fill=(150, 160, 190), anchor="mm")
    d.text((LP_X1 + 4, y + 78), "km per second", font=F(24, "Bold"), fill=(150, 160, 190), anchor="rm")
    for ref, lab in ((1.0, "bullet"), (7.66, "space station")):
        x = lp_x(ref); d.line([(x, y - 34), (x, y - 16)], fill=(200, 200, 210), width=3)
        d.text((x, y - 50), lab, font=F(22, "Bold"), fill=(200, 200, 210), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] < cur: continue
        v = o["vis"]; k = v["kms"] * (prog if o["rank"] == cur else 1.0); x = lp_x(k); c = tuple(v["col"])
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=c, outline=(255, 255, 255) if o["rank"] == cur else (0, 0, 0), width=3)
        if o["rank"] != cur and cur is not None:
            d.text((x, y - 82), o.get("short", o["name"]), font=F(22, "ExtraBold"), fill=c, anchor="mm")
def lap_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"]); q = easeio((t - 0.3) / max(1.0, dur * 0.4))
    lp_sun(img)
    for o in ALL_ITEMS:
        lp_orbit(img, o["vis"]["au"], tuple(o["vis"]["col"]) if o["rank"] >= it["rank"] else (110, 115, 140), 1.0 if o is it else 0.6)
    for o in ALL_ITEMS:
        if o["rank"] > it["rank"]:
            vv = o["vis"]; lp_runner(img, vv["au"], vv["kms"], t, tuple(vv["col"]), 9, a=0.55, ph=vv.get("ph", 0), trail=False)
    lp_runner(img, v["au"], v["kms"], t, tuple(v["col"]), v.get("r", 22), ph=v.get("ph", 0), label=it.get("short"))
    if v.get("you"):
        x, y = lp_pos(v["au"], lp_ang(v["au"], v["kms"], t, v.get("ph", 0)))
        text(img, (x, y + 52), "YOU ARE HERE", 30, acc, a=ease((t - 1.0) / 0.4), stroke=3)
    trip = 5570 / v["kms"] / 60
    text(img, (W / 2, 1045), f"New York to London in {trip:.0f} minutes" if trip >= 2.5 else f"New York to London in {trip * 60:.0f} seconds",
         40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.2) / 0.4), stroke=4)
    lp_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)
    if v.get("note"): text(img, (W / 2, 450), v["note"], 36, (235, 235, 245), w="Bold", a=ease((t - 1.6) / 0.4), stroke=3)

# ---- rank28: "equator" — how fast the ground at each planet's equator moves as it spins (2π × equatorial radius / sidereal day).
# Planets drawn on one square-root size scale (Jupiter r = 330 px); an equator line wraps the front of the disc and a glowing "runner"
# rides it at an on-screen speed proportional to the real km/h (EQ_PX px/s at 45,000 km/h); revealed planets leave a dot on a speed bar
# 0–50,000 km/h with an airliner (900) and the space station (27,600) as references. Hook = dark "?" planet with a runner racing;
# outro = the five spinning side by side with their speeds.
EQ_C = (W / 2, 790); EQ_MAX = 50000.0; EQ_X0, EQ_X1 = 110, 970
def eq_r(km_r): return 260 * math.sqrt(km_r / 71492)
def eq_runner(img, cx, cy, r, kmh, t, col, a=1.0, trail=True):
    """runner on the front half of the equator (an ellipse squashed to 0.16 r); speed on screen ∝ kmh"""
    pxs = 60 + 900 * kmh / 45300; half = math.pi * r
    s = (pxs * t) % (2 * half)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.arc([cx - r, cy - r * 0.16, cx + r, cy + r * 0.16], 0, 180, fill=(255, 255, 255, int(120 * a)), width=3)
    n = 22 if trail else 1
    for k in range(n):
        ss = s - k * pxs * 0.012
        if ss < 0 or ss > half: continue
        th_ = math.pi - ss / r  # left -> right across the front
        x, y = cx + r * math.cos(th_), cy + r * 0.16 * math.sin(th_)
        rr = 13 * (1 - k / n) + 3
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=tuple(col) + (int(255 * (1 - k / n) * a),))
    img.alpha_composite(lay)
def eq_x(kmh): return lerp(EQ_X0, EQ_X1, min(kmh, EQ_MAX) / EQ_MAX)
def eq_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([EQ_X0 - 10, y - 16, EQ_X1 + 10, y + 16], 16, fill=(20, 24, 40, int(220 * a)), outline=(120, 130, 170, int(200 * a)), width=2)
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for kv in range(0, 50001, 10000):
        x = eq_x(kv); d.line([(x, y + 18), (x, y + 30)], fill=(150, 160, 190), width=2)
        d.text((x, y + 48), f"{kv // 1000}k", font=F(24, "Bold"), fill=(150, 160, 190), anchor="mm")
    d.text((EQ_X1 + 4, y + 80), "km/h at the equator", font=F(24, "Bold"), fill=(150, 160, 190), anchor="rm")
    for ref, lab in ((900, "airliner"), (27600, "space station")):
        x = eq_x(ref); d.line([(x, y - 34), (x, y - 16)], fill=(200, 200, 210), width=3)
        d.text((x + (14 if ref < 5000 else 0), y - 50), lab, font=F(22, "Bold"), fill=(200, 200, 210), anchor="lm" if ref < 5000 else "mm")
    for o in items:
        if cur is not None and o["rank"] < cur: continue
        v = o["vis"]; k = v["kmh"] * (prog if o["rank"] == cur else 1.0); x = eq_x(k); c = tuple(v["col"])
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=c, outline=(255, 255, 255) if o["rank"] == cur else (0, 0, 0), width=3)
        if o["rank"] != cur and cur is not None:
            d.text((x, y - 84 - (30 if o["rank"] in (2, 4) else 0)), o.get("short", o["name"]), font=F(22, "ExtraBold"), fill=c, anchor="mm")
def eq_planet(img, kind, col, cx, cy, r, a=1.0):
    if kind == "earth": R.paste_c(img, R.earth_sprite(max(4, int(r))), cx, cy, a); return
    if kind == "ringed":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(4):
            rr = r * (1.35 + k * 0.12); d.arc([cx - rr, cy - rr * 0.2, cx + rr, cy + rr * 0.2], 180, 360, fill=(225, 205, 160, int(190 * a)), width=max(2, int(r * 0.05)))
        img.alpha_composite(lay)
    R.paste_c(img, tl_body("gas" if kind == "ringed" else kind, r, col), cx, cy, a)
    if kind == "ringed":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(4):
            rr = r * (1.35 + k * 0.12); d.arc([cx - rr, cy - rr * 0.2, cx + rr, cy + rr * 0.2], 0, 180, fill=(240, 220, 175, int(220 * a)), width=max(2, int(r * 0.05)))
        img.alpha_composite(lay)
def equator_vis(img, it, th, t, dur):
    v = it["vis"]; acc = tuple(th["accent"]); q = easeio((t - 0.3) / max(1.0, dur * 0.4)); a = ease(t / 0.35)
    r = eq_r(v["km_r"]); cx, cy = EQ_C
    eq_planet(img, v["kind"], tuple(v["col"]), cx, cy, r, a)
    eq_runner(img, cx, cy, r, v["kmh"], t, acc, a)
    if v.get("you"): text(img, (cx, cy + r + 50), "YOU ARE ON THIS LINE", 34, acc, a=ease((t - 1.0) / 0.4), stroke=3)
    text(img, (W / 2, 505), f"one spin: {v['day']}", 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.1) / 0.4), stroke=4)
    eq_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)
    if v.get("note"): text(img, (W / 2, 440), v["note"], 36, (235, 235, 245), w="Bold", a=ease((t - 1.6) / 0.4), stroke=3)

# ---- rank29: "heatlog" — hottest measured places. A log heat bar 100 °C -> 10 million °C (HL_X0..HL_X1) filled like glowing metal
# (dark red -> orange -> yellow -> white -> blue-white); a marker slides in log space to the item's °C, earlier items stay as dots, with
# references (lead melts 327 °C, iron melts 1,538 °C) and the Sun's core (15 million °C, calculated) as a dashed ghost. The place is drawn by
# code at HL_C (vis.kind = mercury | venus | io | surface | corona) with heat-shimmer lines whose wobble grows with log(°C).
# Hook = eclipse-like dark disc with a "?" and corona streamers; outro = the five icons on the bar + the core ghost.
HL_C = (W / 2, 790); HL_X0, HL_X1 = 110, 970
def hl_x(c): return lerp(HL_X0, HL_X1, (math.log10(max(100, c)) - 2) / 5)
def hl_heat(lg):
    stops = [(2, (90, 10, 6)), (2.7, (200, 40, 10)), (3.2, (255, 130, 20)), (3.7, (255, 225, 120)), (4.3, (255, 250, 235)), (6, (205, 222, 255)), (7, (160, 190, 255))]
    for (a0, c0), (a1, c1) in zip(stops, stops[1:]):
        if lg <= a1: return mix(c0, c1, (lg - a0) / (a1 - a0))
    return stops[-1][1]
def hl_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0, labels=True):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in range(HL_X0, HL_X1, 3):
        lg = 2 + 5 * (x - HL_X0) / (HL_X1 - HL_X0); d.rectangle([x, y - 14, x + 3, y + 14], fill=hl_heat(lg) + (int(235 * a),))
    d.rounded_rectangle([HL_X0 - 8, y - 18, HL_X1 + 8, y + 18], 14, outline=(255, 255, 255, int(150 * a)), width=2)
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for c, lab in ((100, "100°"), (1000, "1,000°"), (10000, "10,000°"), (100000, "100k°"), (1000000, "1M°"), (10000000, "10M°")):
        x = hl_x(c); d.line([(x, y + 20), (x, y + 32)], fill=(170, 160, 160), width=2)
        d.text((x, y + 52), lab, font=F(24, "Bold"), fill=(185, 175, 175), anchor="mm")
    for c, lab in ((327, "lead melts"), (1538, "iron melts")):
        x = hl_x(c); d.line([(x, y - 36), (x, y - 18)], fill=(220, 215, 215), width=3)
        d.text((x, y - 52), lab, font=F(22, "Bold"), fill=(220, 215, 215), anchor="mm")
    x = hl_x(15e6); K_ = ImageDraw.Draw(img)
    for yy in range(int(y - 30), int(y + 30), 10): K_.line([(x, yy), (x, yy + 5)], fill=(180, 200, 255), width=3)
    d.text((x - 4, y - 52), "core?", font=F(22, "Bold"), fill=(180, 200, 255), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] < cur: continue
        v = o["vis"]; c = 10 ** (2 + (math.log10(v["c"]) - 2) * (prog if o["rank"] == cur else 1.0)); x = hl_x(c)
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=tuple(v["col"]), outline=(255, 255, 255) if o["rank"] == cur else (0, 0, 0), width=4)
        if labels and cur is not None and o["rank"] != cur:
            d.text((x, y - 90 - (32 if o["rank"] in (4, 2) else 0)), o["short"], font=F(22, "ExtraBold"), fill=tuple(v["col"]), anchor="mm")
def hl_shimmer(img, cx, top, wdt, c, t, a=1.0):
    k = max(0.0, (math.log10(max(100, c)) - 2) / 5); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(7):
        x0 = cx - wdt / 2 + wdt * (i + 0.5) / 7; pts = []
        for j in range(26):
            yy = top - j * 9 - (t * 60 % 9); pts.append((x0 + (6 + 22 * k) * math.sin(j * 0.55 + t * (3 + 4 * k) + i), yy))
        d.line(pts, fill=hl_heat(2 + 5 * k) + (int(70 * a * (0.4 + k)),), width=3)
    img.alpha_composite(lay)
def hl_place(img, kind, cx, cy, r, t, a=1.0):
    if kind == "mercury":
        R.paste_c(img, R.planet_sprite(int(r), (150, 146, 142), light=(-1, -0.1)), cx, cy, a)
        rng = random.Random(29); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for _ in range(16):
            ang = rng.uniform(0, 2 * math.pi); rr = r * math.sqrt(rng.random()) * 0.85; cr = r * rng.uniform(0.04, 0.12)
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang); d.ellipse([x - cr, y - cr, x + cr, y + cr], outline=(95, 92, 90, int(170 * a)), width=3)
        img.alpha_composite(lay)
        R.paste_c(img, R.radial(int(r * 1.2), [(0, (255, 120, 40, 120)), (1, (255, 80, 20, 0))]), cx - r * 0.55, cy, a)
        R.paste_c(img, R.sun_sprite(70), 40, cy - 60, a)
    elif kind == "venus":
        R.paste_c(img, R.radial(int(r * 1.3), [(0, (255, 210, 140, 90)), (1, (255, 180, 90, 0))]), cx, cy, a)
        R.paste_c(img, R.planet_sprite(int(r), (225, 195, 130), light=(-0.8, -0.3)), cx, cy, a)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(9):
            yy = cy - r + (k + 0.5) * 2 * r / 9; hw = math.sqrt(max(0, r * r - (yy - cy) ** 2))
            pts = [(cx - hw + u * 2 * hw / 30, yy + 8 * math.sin(u * 0.6 + t * 0.8 + k)) for u in range(31)]
            d.line(pts, fill=(250, 235, 190, int(80 * a)), width=10)
        img.alpha_composite(lay)
    elif kind == "io":
        R.paste_c(img, R.planet_sprite(int(r), (225, 200, 95), light=(-0.8, -0.4)), cx, cy, a)
        rng = random.Random(9); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for _ in range(14):
            ang = rng.uniform(0, 2 * math.pi); rr = r * math.sqrt(rng.random()) * 0.8; cr = r * rng.uniform(0.04, 0.1)
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
            d.ellipse([x - cr, y - cr, x + cr, y + cr], fill=(60, 30, 20, int(200 * a))); d.ellipse([x - cr * 0.45, y - cr * 0.45, x + cr * 0.45, y + cr * 0.45], fill=(255, 90 + int(60 * (0.5 + 0.5 * math.sin(t * 4 + x))), 30, int(255 * a)))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img)  # lava fountain on the limb
        bx, by = cx + r * math.cos(-2.2), cy + r * math.sin(-2.2)
        for k in range(60):
            u = (t * 0.6 + k / 60) % 1.0; vx = (-60 + 120 * ((k * 37) % 60) / 60) * r / 200; h = 1.15 * r
            x = bx + vx * u; y = by - h * (2 * u - u * u) * 1.0; s_ = (6 * (1 - u) + 2) * max(0.5, r / 200)
            d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=mix((255, 240, 160), (230, 60, 20), u))
    elif kind == "surface":
        R.paste_c(img, star_sprite(r, (255, 190, 70)), cx, cy, a)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(5):
            ang = t * 0.2 + k * 1.3; rr = r * (0.3 + 0.12 * k); x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.6
            d.ellipse([x - 10, y - 7, x + 10, y + 7], fill=(90, 30, 10, int(160 * a)))
        img.alpha_composite(lay)
    elif kind == "corona":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(48):
            ang = k * 2 * math.pi / 48 + 0.07 * math.sin(t * 0.7 + k); L = r * (1.5 + 0.9 * abs(math.sin(k * 1.7))) * (1 + 0.04 * math.sin(t * 2 + k))
            for s_ in range(8):
                u0, u1 = s_ / 8, (s_ + 1) / 8
                d.line([(cx + (r + (L - r) * u0) * math.cos(ang), cy + (r + (L - r) * u0) * math.sin(ang)),
                        (cx + (r + (L - r) * u1) * math.cos(ang), cy + (r + (L - r) * u1) * math.sin(ang))], fill=(220, 232, 255, int(150 * (1 - u0) * a)), width=max(2, int(r * 0.07 * (1 - u0))))
        img.alpha_composite(lay)
        R.paste_c(img, R.radial(int(r * 1.6), [(0, (255, 255, 255, 230)), (0.6, (210, 225, 255, 120)), (1, (200, 220, 255, 0))]), cx, cy, a)
        d = ImageDraw.Draw(img); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(6, 6, 12))
def heatlog_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.45)); a = ease(t / 0.35); cx, cy = HL_C
    r = {"mercury": 200, "venus": 230, "io": 200, "surface": 250, "corona": 170}[v["kind"]]
    hl_place(img, v["kind"], cx, cy, r, t, a)
    hl_shimmer(img, cx, cy - r - 10, r * 1.6, 10 ** (2 + (math.log10(v["c"]) - 2) * q), t, a)
    hl_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)

# ---- rank30: "lux" — brightest things in our sky. A sky panel (LX_P) whose colour brightens with log(brightness): night -> dusk -> twilight
# -> moonlit -> daylight; the object is drawn by code (vis.kind = jupiter | venus | iss | moon | sun) with a glow that grows with log; the ISS
# crosses the panel on an arc with a trail + an inset sketch (truss + solar panels). Below: a log bar "× brighter than Sirius" 1 -> 10^11
# (LX_X0..LX_X1) from deep navy to white-gold, earlier items stay as dots. Hook = night panel, a moving dot with "?"; outro = the 5 icons.
LX_P = (60, 410, 1020, 1120); LX_X0, LX_X1 = 110, 970
LX_SKY = {"jupiter": ((4, 6, 22), (14, 18, 46)), "venus": ((10, 14, 44), (150, 80, 60)), "iss": ((10, 16, 52), (70, 60, 110)),
          "moon": ((22, 32, 70), (50, 64, 110)), "sun": ((60, 120, 215), (170, 210, 245)), "night": ((4, 6, 22), (14, 18, 46))}
def lx_x(f): return lerp(LX_X0, LX_X1, min(1.0, math.log10(max(1, f)) / 11))
def lx_col(lg):
    stops = [(0, (40, 50, 110)), (2, (110, 120, 200)), (5, (210, 215, 240)), (8, (255, 240, 190)), (11, (255, 220, 120))]
    for (a0, c0), (a1, c1) in zip(stops, stops[1:]):
        if lg <= a1: return mix(c0, c1, (lg - a0) / (a1 - a0))
    return stops[-1][1]
def lx_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0, labels=True):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in range(LX_X0, LX_X1, 3):
        d.rectangle([x, y - 14, x + 3, y + 14], fill=lx_col(11 * (x - LX_X0) / (LX_X1 - LX_X0)) + (int(235 * a),))
    d.rounded_rectangle([LX_X0 - 8, y - 18, LX_X1 + 8, y + 18], 14, outline=(255, 255, 255, int(150 * a)), width=2)
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for e, lab in ((0, "1× Sirius"), (2, "100×"), (4, "10,000×"), (6, "1M×"), (8, "100M×"), (10, "10B×")):
        x = lx_x(10 ** e); d.line([(x, y + 20), (x, y + 32)], fill=(170, 175, 200), width=2)
        d.text((x, y + 52), lab, font=F(24, "Bold"), fill=(185, 190, 210), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] < cur: continue
        v = o["vis"]; f = 10 ** (math.log10(v["f"]) * (prog if o["rank"] == cur else 1.0)); x = lx_x(f)
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=tuple(v["col"]), outline=(255, 255, 255) if o["rank"] == cur else (0, 0, 0), width=4)
        if labels and cur is not None and o["rank"] != cur:
            d.text((x, y - 40 - {4: 24, 3: 48}.get(o["rank"], 0)), o["short"], font=F(20, "ExtraBold"), fill=tuple(v["col"]), anchor="mm")
def lx_panel(img, kind, t, q=1.0, a=1.0, box=LX_P):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    top0, hor0 = LX_SKY["night"]; top1, hor1 = LX_SKY[kind]
    top, hor = mix(top0, top1, q), mix(hor0, hor1, q)
    yy = np.linspace(0, 1, h)[:, None, None]
    g = (np.array(top, np.float32) * (1 - yy) + np.array(hor, np.float32) * yy) * np.ones((1, w, 1))
    sky = np.concatenate([g, np.full((h, w, 1), 255 * a, np.float32)], 2).astype(np.uint8)
    lay = Image.fromarray(sky, "RGBA")
    dl = ImageDraw.Draw(lay); rng = random.Random(30); sb = max(0.0, 1 - (sum(top) / 3 - 4) / 40)
    for _ in range(140):  # stars fade as the sky brightens
        sx, sy = rng.uniform(0, w), rng.uniform(0, h * 0.75); s_ = rng.choice((1, 1, 2)); tw = 0.6 + 0.4 * math.sin(t * 3 + sx)
        if sb * tw * a > 0.05: dl.ellipse([sx - s_, sy - s_, sx + s_, sy + s_], fill=mix(top, (255, 255, 255), sb * tw) + (int(255 * a),))
    hills = [(0, h)] + [(u, h - 70 - 40 * math.sin(u * 0.009 + 1) - 22 * math.sin(u * 0.031)) for u in range(0, w + 1, 12)] + [(w, h)]
    dl.polygon(hills, fill=mix((4, 5, 10), (40, 60, 40), q if kind == "sun" else 0) + (int(255 * a),))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=255)
    lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay)[..., 3], np.asarray(m))))
    img.alpha_composite(lay, (x0, y0))
    ImageDraw.Draw(img).rounded_rectangle([x0, y0, x1, y1], 34, outline=(255, 255, 255, 90), width=2)
def lx_glow(img, x, y, f, col, a=1.0):
    lg = math.log10(max(1, f)); rad = int(18 + 26 * lg)
    R.paste_c(img, R.radial(rad * 2, [(0, (255, 255, 255, 255)), (0.12, col + (230,)), (0.4, col + (90,)), (1, col + (0,))]), x, y, a)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(4):  # diffraction spikes
        ang = k * math.pi / 4; L = rad * 1.3
        d.line([(x - L * math.cos(ang), y - L * math.sin(ang)), (x + L * math.cos(ang), y + L * math.sin(ang))], fill=col + (int(110 * a),), width=3)
    img.alpha_composite(lay)
def lx_iss(img, x, y, s=1.0, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle([x - 120 * s, y - 5 * s, x + 120 * s, y + 5 * s], fill=(200, 200, 210, int(255 * a)))
    for k in (-1, 1):
        for j in (0.55, 0.95):
            px = x + k * j * 120 * s
            d.rectangle([px - 14 * s, y - 70 * s, px + 14 * s, y - 10 * s], fill=(70, 90, 170, int(255 * a)), outline=(230, 190, 90, int(255 * a)))
            d.rectangle([px - 14 * s, y + 10 * s, px + 14 * s, y + 70 * s], fill=(70, 90, 170, int(255 * a)), outline=(230, 190, 90, int(255 * a)))
    d.rounded_rectangle([x - 34 * s, y - 16 * s, x + 34 * s, y + 16 * s], 8 * s, fill=(225, 225, 230, int(255 * a)))
    img.alpha_composite(lay)
def lx_object(img, kind, f, t, q, a=1.0, box=LX_P):
    x0, y0, x1, y1 = box; ff = 10 ** (math.log10(f) * q)
    if kind == "jupiter":
        x, y = x0 + 0.62 * (x1 - x0), y0 + 0.35 * (y1 - y0); lx_glow(img, x, y, ff, (255, 230, 190), a)
        d = ImageDraw.Draw(img)
        for k, dx in enumerate((-70, -46, 40, 78)): d.ellipse([x + dx - 3, y - 3, x + dx + 3, y + 3], fill=(230, 230, 240))
        text(img, (x, y + 70), "4 moons in binoculars", 26, (210, 215, 235), w="Bold", a=ease((t - 1.0) / 0.5), stroke=3)
    elif kind == "venus":
        x, y = x0 + 0.3 * (x1 - x0), y0 + 0.6 * (y1 - y0); lx_glow(img, x, y, ff, (255, 250, 225), a)
        text(img, (x, y + 90), "evening sky", 26, (240, 220, 210), w="Bold", a=ease((t - 1.0) / 0.5), stroke=3)
    elif kind == "iss":
        u = ((t * 0.12) % 1.0); x = lerp(x0 + 60, x1 - 60, u); y = y0 + 0.58 * (y1 - y0) - 260 * math.sin(math.pi * u)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(40):
            uu = u - k * 0.004
            if uu < 0: break
            xx = lerp(x0 + 60, x1 - 60, uu); yy = y0 + 0.58 * (y1 - y0) - 260 * math.sin(math.pi * uu)
            d.ellipse([xx - 4, yy - 4, xx + 4, yy + 4], fill=(255, 250, 230, int(160 * (1 - k / 40) * a)))
        img.alpha_composite(lay); lx_glow(img, x, y, ff, (255, 245, 220), a)
        lx_iss(img, x0 + 190, y1 - 170, 0.75, a * ease((t - 0.8) / 0.5))
        text(img, (x0 + 190, y1 - 70), "solar panels = mirrors", 26, (230, 230, 245), w="Bold", a=ease((t - 1.0) / 0.5), stroke=3)
    elif kind == "moon":
        x, y = x0 + 0.66 * (x1 - x0), y0 + 0.33 * (y1 - y0)
        R.paste_c(img, R.radial(int(200 + 120 * q), [(0, (240, 244, 255, 230)), (0.45, (220, 228, 255, 110)), (1, (200, 210, 255, 0))]), x, y, a)
        R.paste_c(img, R.moon8(100, light=(0, 0)), x, y, a)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([x - 100, y - 100, x + 100, y + 100], fill=(255, 255, 255, int(70 * a))); img.alpha_composite(lay)
    elif kind == "sun":
        x, y = x0 + 0.5 * (x1 - x0), y0 + 0.36 * (y1 - y0)
        R.paste_c(img, R.radial(int(260 + 160 * q), [(0, (255, 255, 240, 255)), (0.25, (255, 245, 200, 200)), (1, (255, 240, 200, 0))]), x, y, a)
        R.paste_c(img, R.sun_sprite(70), x, y, a)
def lux_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.45)); a = ease(t / 0.35)
    lx_panel(img, v["kind"], t, q, a)
    lx_object(img, v["kind"], v["f"], t, q, a)
    lx_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)

# ---- rank31: "magnet" — planetary magnets (dipole moment, Earth = 1). The planet drawn by code at MG_C with dipole field lines
# r = L sin²θ, tilted by the dipole tilt (vis.tilt) and offset (vis.off, in planet radii), whose reach grows with log(moment); charged
# particles stream along the lines and auroras glow at the poles; a compass needle swings in the corner. A log bar 0.1 -> 100,000 × Earth
# (MG_X0..MG_X1) keeps earlier items as dots. Hook = dark "?" planet with field lines + big number; outro = the five planets on the bar.
MG_C = (W / 2, 780); MG_X0, MG_X1 = 110, 970
def mg_x(m): return lerp(MG_X0, MG_X1, (math.log10(max(0.1, m)) + 1) / 6)
def mg_lines(img, cx, cy, r, moment, tilt, col, t, a=1.0, off=0.0, prog=1.0):
    k = (0.9 + 0.32 * math.log10(max(1, moment))) * prog
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ang = math.radians(tilt); ca, sa = math.cos(ang), math.sin(ang)
    ox, oy = cx + off * r * ca, cy + off * r * sa
    Ls = [1.5, 2.0, 2.7, 3.6]
    for i, L0 in enumerate(Ls):
        L = 1 + (L0 - 1) * k
        for side in (1, -1):
            pts = []
            for j in range(0, 181, 3):
                th_ = math.radians(j); rr = L * math.sin(th_) ** 2
                if rr < 1.0 and 8 < j < 172: pass
                x = side * rr * math.sin(th_); y = -rr * math.cos(th_)
                X = ox + r * (x * ca - y * sa); Y = oy + r * (x * sa + y * ca)
                if (X - cx) ** 2 + (Y - cy) ** 2 > (r * 0.98) ** 2: pts.append((X, Y))
                elif pts: 
                    if len(pts) > 1: d.line(pts, fill=col + (int(150 * a),), width=3)
                    pts = []
            if len(pts) > 1: d.line(pts, fill=col + (int(150 * a),), width=3)
            # particles
            for p_ in range(3):
                u = (t * 0.25 + p_ / 3 + i * 0.17) % 1.0; th_ = math.radians(10 + 160 * u); rr = L * math.sin(th_) ** 2
                if rr <= 1.02: continue
                x = side * rr * math.sin(th_); y = -rr * math.cos(th_)
                X = ox + r * (x * ca - y * sa); Y = oy + r * (x * sa + y * ca)
                d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=(255, 255, 255, int(220 * a)))
    img.alpha_composite(lay)
    for s_ in (1, -1):  # auroral glow at the magnetic poles
        px, py = ox - s_ * r * 0.92 * sa * -1, oy - s_ * r * 0.92 * ca
        R.paste_c(img, R.radial(int(r * 0.9), [(0, (140, 255, 170, 200)), (0.5, (120, 255, 160, 70)), (1, (120, 255, 160, 0))]), px, py, a * (0.6 + 0.4 * math.sin(t * 4 + s_)))
def mg_compass(img, x, y, t, swing, col, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(20, 22, 30, int(230 * a)), outline=(220, 220, 230, int(220 * a)), width=5)
    for k in range(8):
        ang = k * math.pi / 4; d.line([(x + 54 * math.cos(ang), y + 54 * math.sin(ang)), (x + 64 * math.cos(ang), y + 64 * math.sin(ang))], fill=(200, 200, 210, int(255 * a)), width=3)
    ang = -math.pi / 2 + swing * math.sin(t * 5) * math.exp(-t * 0.9)
    tip = (x + 50 * math.cos(ang), y + 50 * math.sin(ang)); tail = (x - 50 * math.cos(ang), y - 50 * math.sin(ang)); sd = (-math.sin(ang) * 10, math.cos(ang) * 10)
    d.polygon([tip, (x + sd[0], y + sd[1]), (x - sd[0], y - sd[1])], fill=(240, 70, 60, int(255 * a)))
    d.polygon([tail, (x + sd[0], y + sd[1]), (x - sd[0], y - sd[1])], fill=(230, 230, 240, int(255 * a)))
    img.alpha_composite(lay)
def mg_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0, labels=True):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in range(MG_X0, MG_X1, 3):
        u = (x - MG_X0) / (MG_X1 - MG_X0); d.rectangle([x, y - 14, x + 3, y + 14], fill=mix((40, 70, 160), (120, 255, 170), u) + (int(235 * a),))
    d.rounded_rectangle([MG_X0 - 8, y - 18, MG_X1 + 8, y + 18], 14, outline=(255, 255, 255, int(150 * a)), width=2)
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for e, lab in ((0, "1× Earth"), (1, "10×"), (2, "100×"), (3, "1,000×"), (4, "10,000×"), (5, "100,000×")):
        x = mg_x(10 ** e); d.line([(x, y + 20), (x, y + 32)], fill=(170, 175, 200), width=2)
        d.text((x, y + 52), lab, font=F(22, "Bold"), fill=(185, 190, 210), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] < cur: continue
        v = o["vis"]; m = 10 ** (math.log10(max(1, v["m"])) * (prog if o["rank"] == cur else 1.0)); x = mg_x(m)
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=tuple(v["col"]), outline=(255, 255, 255) if o["rank"] == cur else (0, 0, 0), width=4)
        if labels and cur is not None and o["rank"] != cur:
            d.text((x, y - 40 - (26 if o["rank"] in (3,) else 0)), o["short"], font=F(20, "ExtraBold"), fill=tuple(v["col"]), anchor="mm")
def magnet_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.45)); a = ease(t / 0.35)
    r = v.get("r", 110); cx, cy = MG_C
    mg_lines(img, cx, cy, r, v["m"], v.get("tilt", 0), tuple(th["accent"]), t, a, off=v.get("off", 0.0), prog=0.3 + 0.7 * q)
    eq_planet(img, v["kind"], tuple(v["col"]), cx, cy, r, a)
    mg_compass(img, 930, 500, t, 1.2, tuple(th["accent"]), a)
    if v.get("note"): text(img, (W / 2, 1110), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.0) / 0.4), stroke=4)
    mg_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)
# ---- rank32: "ages" — oldest things ever found. Cosmic timeline bar (AG_X0 = Big Bang, AG_X1 = today, linear in billions of years) with
# Earth's birth (4.54) marked; the marker slides back in time to vis.gyr (age / light-travel time). Object drawn by code at AG_C
# (vis.kind = zircon (crystal) | meteorite (rock with white inclusions) | oldstar | galaxy (red smudge in a pixel frame) | cmb (mottled
# oval sky map)). Hook = dark oval "?" with the big number; outro = the five icons pinned on the timeline.
AG_C = (W / 2, 790); AG_X0, AG_X1 = 110, 970
def ag_x(gyr): return lerp(AG_X1, AG_X0, gyr / 13.8)
_cmb = {}
def ag_cmb(rx, ry, dark=False):
    key = (rx, ry, dark)
    if key not in _cmb:
        w, h = 2 * rx, 2 * ry; rg = np.random.default_rng(32); acc = np.zeros((h, w), np.float32)
        for k in range(5):
            n = 6 * 2 ** k
            lo = Image.fromarray((rg.random((max(2, n * h // w), n)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
            acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.5 ** k)
        u = np.clip(acc * 1.6 + 0.5, 0, 1)[..., None]
        cold, hot = np.array((40, 90, 220), np.float32), np.array((255, 150, 60), np.float32)
        rgb = cold * (1 - u) + hot * u
        if dark: rgb = rgb * 0.18
        yy, xx = np.mgrid[0:h, 0:w]; inside = ((xx - rx) / rx) ** 2 + ((yy - ry) / ry) ** 2 <= 1
        _cmb[key] = Image.fromarray(np.dstack([rgb, inside * 255]).astype(np.uint8), "RGBA")
    return _cmb[key]
def ag_object(img, kind, cx, cy, s, t, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if kind == "zircon":
        L, Wd = 260 * s, 80 * s; ang = 0.35 + 0.05 * math.sin(t)
        ca, sa = math.cos(ang), math.sin(ang)
        def P(u, v_): return (cx + u * ca - v_ * sa, cy + u * sa + v_ * ca)
        body = [P(-L * 0.6, -Wd), P(L * 0.6, -Wd), P(L, 0), P(L * 0.6, Wd), P(-L * 0.6, Wd), P(-L, 0)]
        d.polygon(body, fill=(205, 120, 150, int(235 * a)), outline=(255, 210, 225, int(255 * a)))
        d.polygon([P(-L * 0.6, -Wd), P(L * 0.6, -Wd), P(L * 0.6, -Wd * 0.2), P(-L * 0.6, -Wd * 0.2)], fill=(240, 175, 200, int(200 * a)))
        d.line([P(-L, 0), P(L, 0)], fill=(150, 70, 100, int(200 * a)), width=2)
        img.alpha_composite(lay)
        sp = (t * 0.7) % 1.0; R.paste_c(img, R.radial(int(90 * s), [(0, (255, 255, 255, 255)), (0.2, (255, 230, 240, 160)), (1, (255, 230, 240, 0))]), *P(lerp(-L, L, sp), -Wd * 0.6), a=a * math.sin(sp * math.pi))
        return
    if kind == "meteorite":
        pts = []
        for k in range(80):
            th_ = k / 80 * 2 * math.pi; rr = 230 * s * (1 + 0.12 * math.sin(3 * th_ + 1) + 0.07 * math.sin(5 * th_) + 0.04 * math.sin(9 * th_))
            pts.append((cx + rr * math.cos(th_) * 1.15, cy + rr * math.sin(th_)))
        d.polygon(pts, fill=(52, 50, 54, int(255 * a)))
        rg = random.Random(4)
        for _ in range(22):
            u, v_ = rg.uniform(-0.75, 0.75), rg.uniform(-0.65, 0.65); r = rg.uniform(4, 13) * s
            d.ellipse([cx + u * 230 * s - r, cy + v_ * 210 * s - r, cx + u * 230 * s + r, cy + v_ * 210 * s + r], fill=(120, 115, 110, int(255 * a)))
        for u, v_, r in ((-0.35, -0.2, 34), (0.3, 0.25, 26), (0.1, -0.45, 18)):
            x, y = cx + u * 230 * s, cy + v_ * 210 * s; r *= s
            d.polygon([(x + r * (1 + 0.3 * math.sin(4 * k)) * math.cos(k * 0.7), y + r * (1 + 0.3 * math.sin(4 * k)) * math.sin(k * 0.7)) for k in range(9)], fill=(245, 240, 225, int(255 * a)))
        img.alpha_composite(lay)
        if s > 0.6:
            text(img, (cx + 0.3 * 230 * s + 150 * s, cy + 0.25 * 210 * s + 80 * s), "the white bits", 30, (245, 240, 225), w="ExtraBold", a=a, stroke=3)
        return
    if kind == "oldstar":
        R.paste_c(img, star_sprite(int(140 * s), (255, 170, 90)), cx, cy, a); return
    if kind == "galaxy":
        box = 250 * s; d.rectangle([cx - box, cy - box, cx + box, cy + box], outline=(200, 205, 225, int(160 * a)), width=3)
        n = 12; c = box * 2 / n
        for i in range(n):
            for j in range(n):
                x, y = cx - box + (i + 0.5) * c, cy - box + (j + 0.5) * c; r = math.hypot(i - n / 2 + 0.5, j - n / 2 + 0.5)
                v_ = max(0, 1 - r / 3.2) * (0.85 + 0.15 * math.sin(i * 3 + j * 5))
                if v_ > 0.03: d.rectangle([x - c / 2, y - c / 2, x + c / 2, y + c / 2], fill=(int(255 * v_), int(90 * v_), int(40 * v_), int(255 * a)))
        img.alpha_composite(lay); return
    if kind == "cmb":
        R.paste_c(img, ag_cmb(int(380 * s), int(190 * s)), cx, cy, a); return
def ag_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in range(AG_X0, AG_X1, 3):
        u = (x - AG_X0) / (AG_X1 - AG_X0); d.rectangle([x, y - 12, x + 3, y + 12], fill=mix((255, 140, 60), (90, 120, 255), u) + (int(230 * a),))
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for g, lab in ((13.8, "Big Bang"), (10, "10"), (4.54, "Earth forms"), (0, "today")):
        x = ag_x(g); d.line([(x, y + 16), (x, y + 30)], fill=(190, 195, 215), width=2)
        d.text((x, y + 50), lab, font=F(24, "Bold"), fill=(195, 200, 220), anchor="mm")
    d.text((W / 2, y - 44), "billions of years ago", font=F(24, "Bold"), fill=(170, 175, 200), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] < cur: continue
        v = o["vis"]; g = v["gyr"] * (prog if o["rank"] == cur else 1.0); x = ag_x(g)
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=tuple(v["col"]), outline=(255, 255, 255) if o["rank"] == cur else (0, 0, 0), width=4)
def ages_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.5)); a = ease(t / 0.35)
    ag_object(img, v["kind"], AG_C[0], AG_C[1], 1.0, t, a)
    if v.get("note"): text(img, (W / 2, 1090), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.0) / 0.4), stroke=4)
    ag_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)

# ---- rank33: "web" — biggest structures in the universe. A code-drawn cosmic web panel (ridged fbm filaments + galaxy dots, cached
# once, slow drift) with the item's structure traced on top in its own shape (vis.kind = basin (Laniakea: flow lines into one point +
# "you are here") | wall (band of bright galaxies) | arc (thin arc of dots) | quasars (73 blue quasar points) | grb (gamma-ray-burst flashes
# in a huge band)); linear ruler 0–12 billion light-years with the ~1.2 Gly "too big?" line (Yadav et al. 2010) and an arrow to the
# observable universe (93 Gly); hook = dark web with "?"; outro = the five bars stacked on the same ruler + "WHICH ONE IS REAL?".
WB_BOX = (60, 470, W - 60, 1055); WB_X0, WB_X1, WB_MAX = 110, 900, 12.0
def wb_x(gly): return lerp(WB_X0, WB_X1, min(gly, WB_MAX) / WB_MAX)
_web = {}
def wb_layer(dark=False):
    if dark in _web: return _web[dark]
    w, h = WB_BOX[2] - WB_BOX[0] + 160, WB_BOX[3] - WB_BOX[1]
    rg = np.random.default_rng(3300); acc = np.zeros((h, w), np.float32)
    for k in range(5):
        n = 5 * 2 ** k
        lo = Image.fromarray((rg.random((max(2, n * h // w), n)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.8 ** k)
    ridge = np.clip(1 - np.abs(acc) * 5.0, 0, 1) ** 3
    base = np.array((14, 8, 30), np.float32); fil = np.array((120, 60, 170), np.float32)
    rgb = base + ridge[..., None] * fil * (0.35 if dark else 0.8)
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im); prob = ridge ** 2
    ys, xs = np.nonzero(prob > 0.05); r2 = random.Random(33)
    for _ in range(2600):
        i = r2.randrange(len(xs))
        if r2.random() < prob[ys[i], xs[i]]:
            b = r2.uniform(0.4, 1.0) * (0.35 if dark else 1.0); c = mix((200, 170, 255), (255, 235, 210), r2.random())
            rr = 1.6 if r2.random() < 0.85 else 2.6
            d.ellipse([xs[i] - rr, ys[i] - rr, xs[i] + rr, ys[i] + rr], fill=tuple(int(v * b) for v in c) + (255,))
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=255)
    im.putalpha(mask); _web[dark] = im; return im
def wb_panel(img, t, dark=False, a=1.0):
    lay = wb_layer(dark); ox = int(80 + 60 * math.sin(t * 0.25))
    crop = lay.crop((ox, 0, ox + WB_BOX[2] - WB_BOX[0], lay.height))
    mask = Image.new("L", crop.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, crop.width - 1, crop.height - 1], 40, fill=int(255 * a))
    crop.putalpha(mask); img.alpha_composite(crop, (WB_BOX[0], WB_BOX[1]))
    d = ImageDraw.Draw(img); d.rounded_rectangle(WB_BOX, 40, outline=(150, 110, 220), width=3)
def wb_shape(img, kind, col, q, t, a=1.0):
    cx, cy = (WB_BOX[0] + WB_BOX[2]) / 2, (WB_BOX[1] + WB_BOX[3]) / 2
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r2 = random.Random(hash(kind) % 999)
    A = lambda k: int(k * a)
    if kind == "basin":
        for k in range(26):
            ang = k / 26 * 2 * math.pi; R0 = r2.uniform(220, 300); pts = []
            for s in range(30):
                u = s / 29
                if u > q: break
                rr = R0 * (1 - u); th_ = ang + 1.2 * u * (1 if k % 2 else -1) * 0.6
                pts.append((cx + rr * math.cos(th_) * 1.35, cy + rr * math.sin(th_)))
            if len(pts) > 1: d.line(pts, fill=col + (A(200),), width=3)
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=col + (A(255),))
        yx, yy = cx - 190, cy + 60; pulse = 8 + 4 * math.sin(t * 4)
        d.ellipse([yx - pulse, yy - pulse, yx + pulse, yy + pulse], outline=(255, 255, 255, A(255)), width=4)
        img.alpha_composite(lay); text(img, (yx, yy + 50), "YOU ARE HERE", 30, (255, 255, 255), w="ExtraBold", a=a, stroke=3); return
    if kind == "wall":
        n = int(220 * q)
        for i in range(n):
            u = i / 220; x = lerp(WB_BOX[0] + 90, WB_BOX[2] - 90, u); y = cy + 70 * math.sin(u * 5.5) + r2.gauss(0, 22)
            rr = r2.choice([3, 3, 4, 6]); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col + (A(255),))
        lay = lay.filter(ImageFilter.GaussianBlur(1.2)) if False else lay
    if kind == "arc":
        n = int(160 * q)
        for i in range(n):
            u = i / 160; ang = math.radians(lerp(200, 340, u)); rr0 = 380
            x = cx + rr0 * math.cos(ang) * 1.05 + r2.gauss(0, 8); y = cy + 260 + rr0 * math.sin(ang) * 1.0 + r2.gauss(0, 8)
            rr = r2.choice([3, 4, 5]); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col + (A(255),))
    if kind == "quasars":
        for i in range(73):
            if i / 73 > q: break
            x = max(WB_BOX[0] + 30, min(WB_BOX[2] - 30, cx + r2.gauss(0, 190) * 1.4)); y = max(WB_BOX[1] + 30, min(WB_BOX[3] - 30, cy + r2.gauss(0, 110))); g = 0.6 + 0.4 * math.sin(t * 3 + i)
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=col + (A(60 * g),)); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(235, 245, 255, A(255)))
    if kind == "grb":
        for i in range(31):
            if i / 31 > q: break
            x = lerp(WB_BOX[0] + 60, WB_BOX[2] - 60, r2.random()); y = max(WB_BOX[1] + 50, min(WB_BOX[3] - 50, cy + r2.gauss(0, 120)))
            fl = max(0.0, math.sin(t * 2.2 + i * 1.7)); s = 10 + 26 * fl
            d.line([(x - s, y), (x + s, y)], fill=col + (A(255 * (0.4 + 0.6 * fl)),), width=4)
            d.line([(x, y - s), (x, y + s)], fill=col + (A(255 * (0.4 + 0.6 * fl)),), width=4)
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 255, 255, A(255)))
        d.rounded_rectangle([WB_BOX[0] + 16, WB_BOX[1] + 16, WB_BOX[2] - 16, WB_BOX[3] - 16], 34, outline=col + (A(160 * q),), width=4)
    img.alpha_composite(lay)
def wb_bar(img, th, items, cur=None, prog=1.0, y=1165, a=1.0, stacked=False):
    d = ImageDraw.Draw(img); acc2 = tuple(th["accent2"])
    d.line([(WB_X0, y + 30), (WB_X1, y + 30)], fill=(200, 200, 225), width=3)
    for g in range(0, 13, 2):
        x = wb_x(g); d.line([(x, y + 24), (x, y + 38)], fill=(200, 200, 225), width=3)
        d.text((x, y + 62), str(g), font=F(26, "Bold"), fill=(205, 205, 225), anchor="mm")
    d.text((WB_X0 - 6, y + 98), "billion light-years", font=F(24, "Bold"), fill=(170, 170, 200), anchor="lm")
    xl = wb_x(1.2)
    for yy in range(int(y - (200 if stacked else 30)), int(y + 112), 14): d.line([(xl, yy), (xl, yy + 7)], fill=(255, 210, 90), width=3)
    d.text((xl + 10, y + 128), "\"too big\" line ~1.2", font=F(26, "Bold"), fill=(255, 210, 90), anchor="lm")
    ax = WB_X1 + 20; d.polygon([(ax, y + 18), (ax + 34, y + 30), (ax, y + 42)], fill=acc2)
    d.text((ax + 40, y + 4), "93", font=F(30, "Black"), fill=acc2, anchor="lm"); d.text((ax + 40, y + 52), "whole\nview", font=F(20, "Bold"), fill=acc2, anchor="lm")
    shown = [o for o in items if cur is None or o["rank"] >= cur]
    for k, o in enumerate(sorted(shown, key=lambda o: -o["rank"])):
        v = o["vis"]; g = v["gly"] * (prog if o["rank"] == cur else 1.0)
        yy = (y - 175 + k * 38) if stacked else y
        if not stacked and o["rank"] != cur: continue
        d.rounded_rectangle([WB_X0, yy - 13, max(WB_X0 + 8, wb_x(g)), yy + 13], 8, fill=tuple(v["col"]))
        if stacked: d.text((max(WB_X0 + 8, wb_x(g)) + 12, yy), o["short"], font=F(24, "ExtraBold"), fill=tuple(v["col"]), anchor="lm")
def web_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.5)); a = ease(t / 0.35)
    wb_panel(img, t, a=a); wb_shape(img, v["kind"], tuple(v["col"]), q, t, a)
    if v.get("note"): text(img, (W / 2, 1098), v["note"], 36, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.0) / 0.4), stroke=4)
    wb_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)

# ---- rank34: "rings" — biggest ring systems, ranked by how far the rings reach from their planet. Top-down-ish tilted ring disk drawn
# by code at a per-item scale (outer edge = RN_R px): many thin translucent ellipses from vis.r0 to vis.r1 (km) with vis.gaps, planet in
# the middle at the same scale (min 5 px + circle marker when it shrinks to a dot), vis.kind = main (sharp bands) | dust (diffuse glow:
# gossamer, E, Phoebe; vis.tilt2 = extra tilt for the Phoebe ring, 27°) | many (J1407b: 37 dark rings with gaps, unseen body "?");
# the Moon's orbit around Earth drawn dashed AT THE SAME SCALE when it fits (vis.moon_ref) + "N × Earth–Moon distance";
# log ruler 50,000 km -> 200 million km with Moon (384,400 km), Sun->Mercury (57.9 M km) and Sun->Earth (149.6 M km) ticks.
# Hook = dark tilted ring outline with "?"; outro = the five reaches stacked on the same ruler.
RN_C = (W / 2, 790); RN_R = 440; RN_T = 0.34; RN_X0, RN_X1 = 110, 970
def rn_x(km): return lerp(RN_X0, RN_X1, (math.log10(max(5e4, km)) - math.log10(5e4)) / (math.log10(2e8) - math.log10(5e4)))
def rn_disk(img, v, q, t, a=1.0, dark=False):
    cx, cy = RN_C; r1 = v["r1"]; s = RN_R / r1; col = tuple(v["col"]); kind = v.get("kind", "main")
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tilt = RN_T * v.get("squash", 1.0); rg = random.Random(int(r1) % 9973)
    rr0 = v["r0"] * s; rmax = lerp(rr0, RN_R, q)
    gaps = [(g0 * s, g1 * s) for g0, g1 in v.get("gaps", [])]
    n = 90 if kind != "many" else 140
    for i in range(n):
        u = i / (n - 1); rr = lerp(rr0, RN_R, u)
        if rr > rmax: break
        if any(g0 <= rr <= g1 for g0, g1 in gaps): continue
        if kind == "main": al = 150 + 80 * math.sin(u * 23 + 1.3) * math.sin(u * 7)
        elif kind == "dust": al = 70 * math.sin(math.pi * u) ** 0.7 + 10
        else: al = 150 + 90 * math.sin(u * 61) * math.sin(u * 13 + 0.5)
        al = max(0, min(255, al)) * (0.35 if dark else 1.0) * a
        c = mix(col, (255, 255, 255), 0.25 * math.sin(u * 9) ** 2)
        d.ellipse([cx - rr, cy - rr * tilt, cx + rr, cy + rr * tilt], outline=tuple(int(x) for x in c) + (int(al),), width=3 if kind != "dust" else 5)
    if kind == "dust": lay = lay.filter(ImageFilter.GaussianBlur(4))
    if v.get("tilt2"):
        lay = lay.rotate(v["tilt2"], center=RN_C, resample=Image.BICUBIC)
    img.alpha_composite(lay)
    # planet at the same scale (front half of the rings is not re-drawn: thin disks, fine at this size)
    pr = v["rp"] * s
    if v.get("unseen"):
        text(img, (cx, cy), "?", 90, col, a=a, stroke=4)
    elif pr >= 5:
        R.paste_c(img, R.planet_sprite(int(pr), tuple(v.get("pcol", col)), light=(-0.8, -0.4)), cx, cy, a)
    else:
        dd = ImageDraw.Draw(img); dd.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=tuple(v.get("pcol", col)))
        dd.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=(255, 255, 255), width=3)
        text(img, (cx + 34, cy - 40), v.get("pname", ""), 30, (255, 255, 255), w="ExtraBold", a=a, stroke=3, anchor="lm")
    return s
def rn_moonref(img, s, th, q, a=1.0):
    mr = 384400 * s
    if mr > RN_R * 1.02 or mr < 120: return False
    cx, cy = RN_C; d = ImageDraw.Draw(img); acc2 = tuple(th["accent2"]); k = int(72 * q)
    for i in range(0, k):
        if i % 2: continue
        d.arc([cx - mr, cy - mr * RN_T, cx + mr, cy + mr * RN_T], i * 5, i * 5 + 4, fill=acc2, width=4)
    return True
def rn_bar(img, th, items, cur=None, prog=1.0, y=1205, a=1.0, stacked=False):
    d = ImageDraw.Draw(img)
    d.line([(RN_X0, y + 30), (RN_X1, y + 30)], fill=(200, 210, 225), width=3)
    for km, lab in ((1e5, "100 thousand"), (1e6, "1 million"), (1e7, "10 million"), (1e8, "100 million")):
        x = rn_x(km); d.line([(x, y + 24), (x, y + 38)], fill=(200, 210, 225), width=3)
        d.text((x, y + 60), lab, font=F(22, "Bold"), fill=(200, 205, 225), anchor="mm")
    d.text((RN_X0 - 6, y + 92), "km from the planet (log scale)", font=F(22, "Bold"), fill=(165, 175, 200), anchor="lm")
    for km, lab, c in ((384400, "Moon", tuple(th["accent2"])), (57.9e6, "Mercury", (255, 200, 120)), (149.6e6, "Earth", (120, 190, 255))):
        x = rn_x(km)
        for yy in range(int(y - (210 if stacked else 34)), int(y + 26), 12): d.line([(x, yy), (x, yy + 6)], fill=c, width=3)
        d.text((x, y - (226 if stacked else 52)), lab, font=F(22, "ExtraBold"), fill=c, anchor="mm")
    shown = sorted([o for o in items if cur is None or o["rank"] == cur], key=lambda o: -o["rank"])
    for k, o in enumerate(shown):
        v = o["vis"]; r1 = v["r1"] * (prog if o["rank"] == cur else 1.0) if prog < 1 else v["r1"]
        x1 = rn_x(max(5e4, 5e4 * (v["r1"] / 5e4) ** (prog if o["rank"] == cur else 1.0)))
        yy = (y - 180 + k * 38) if stacked else y
        d.rounded_rectangle([RN_X0, yy - 12, max(RN_X0 + 8, x1), yy + 12], 8, fill=tuple(v["col"]))
        if stacked: d.text((max(RN_X0 + 8, x1) + 10, yy), o["short"], font=F(22, "ExtraBold"), fill=tuple(v["col"]), anchor="lm")
def rings_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.45)); a = ease(t / 0.35)
    s = rn_disk(img, v, q, t, a)
    if rn_moonref(img, s, th, ease((t - 1.2) / 1.0)):
        mr = 384400 * s; a2 = ease((t - 1.6) / 0.4)
        if mr > 120: text(img, (RN_C[0], RN_C[1] + mr * RN_T + 34), "Moon's orbit around Earth, same scale", 28, tuple(th["accent2"]), w="ExtraBold", a=a2, stroke=3)
        else:
            text(img, (RN_C[0] - 40, RN_C[1] + 70), "tiny dashed loop = Moon's orbit", 28, tuple(th["accent2"]), w="ExtraBold", a=a2, stroke=3, anchor="mm")
            text(img, (RN_C[0] - 40, RN_C[1] + 104), "around Earth, same scale", 28, tuple(th["accent2"]), w="ExtraBold", a=a2, stroke=3, anchor="mm")
    if v.get("note"): text(img, (W / 2, 1110), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.2) / 0.4), stroke=4)
    rn_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q)

# ---- rank35: "lake" — biggest lakes in the Solar System (Earth vs Titan). Each lake drawn by code as a noisy outline at ONE COMMON
# scale (equal-area radius LK_K px per sqrt(km²)) inside a terrain panel: vis.world = earth (blue water, green-brown shore) | titan
# (dark methane, orange haze, tan dunes); vis.stretch = elongation (Caspian N-S, Superior E-W), vis.seed; the previous lakes are
# dashed outlines at the same scale; glints drift on the surface. Bar 0 -> 420,000 km² with Earth/Titan colours.
# Hook = dark Titan lake with "?"; outro = the five side by side at a smaller common scale.
LK_C = (W / 2, 768); LK_BOX = (70, 400, W - 70, 1135); LK_K = 280 / math.sqrt(400000); LK_X0, LK_X1 = 110, 970
_lkcache = {}
def lk_poly(area, stretch, seed, k=LK_K, cx=None, cy=None, rot=0.0):
    cx = LK_C[0] if cx is None else cx; cy = LK_C[1] if cy is None else cy
    rg = random.Random(seed); comps = [(n, rg.uniform(0.03, 0.12) / (1 + n * 0.25), rg.uniform(0, 6.283)) for n in range(2, 14)]
    pts = []
    for i in range(240):
        th = 2 * math.pi * i / 240
        r = 1 + sum(a * math.sin(n * th + p) for n, a, p in comps)
        pts.append((r * math.cos(th), r * math.sin(th)))
    ar = 0.5 * abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts))))
    req = k * math.sqrt(area); s = req / math.sqrt(ar / math.pi)
    sx, sy = s / math.sqrt(stretch), s * math.sqrt(stretch); cr, sr = math.cos(rot), math.sin(rot)
    return [(cx + (x * sx) * cr - (y * sy) * sr, cy + (x * sx) * sr + (y * sy) * cr) for x, y in pts]
def lk_ground(world, dark=False):
    key = (world, dark)
    if key in _lkcache: return _lkcache[key]
    x0, y0, x1, y1 = LK_BOX; w, h = int(x1 - x0), int(y1 - y0)
    rng = np.random.default_rng(35 if world == "earth" else 36); acc = np.zeros((h, w), np.float32)
    for o in range(5):
        n = 4 * 2 ** o; lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.8 ** o)
    if world == "earth": c0, c1 = np.array((52, 92, 50), np.float32), np.array((128, 118, 82), np.float32)
    else:
        c0, c1 = np.array((120, 80, 40), np.float32), np.array((196, 140, 78), np.float32)
        yy = np.arange(h)[:, None]; acc += 0.12 * np.sin(yy / 9.0 + acc * 6)  # dune streaks
    u = np.clip(acc + 0.5, 0, 1)[..., None]; rgb = c0 * (1 - u) + c1 * u
    if dark: rgb *= 0.35
    a = np.full((h, w, 1), 255, np.float32)
    im = Image.fromarray(np.concatenate([rgb, a], 2).clip(0, 255).astype(np.uint8), "RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=255); im.putalpha(m)
    _lkcache[key] = im
    return im
def lk_water(img, pts, world, t, q=1.0, a=1.0, dark=False):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    col = (40, 110, 200) if world == "earth" else (28, 22, 20)
    shore = (200, 225, 255) if world == "earth" else (255, 170, 90)
    if dark: col, shore = (14, 12, 12), (120, 80, 50)
    d.polygon(pts, fill=col + (int(255 * a * q),))
    d.line(pts + [pts[0]], fill=shore + (int(220 * a * q),), width=4)
    img.alpha_composite(lay)
    if dark or q < 0.5: return
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(gl); rg = random.Random(7)
    for k in range(40):
        gx = rg.uniform(min(xs), max(xs)) + (t * 18 + k * 7) % 60 - 30; gy = rg.uniform(min(ys), max(ys))
        gc = (220, 240, 255) if world == "earth" else (255, 190, 120)
        dg.line([(gx - 14, gy), (gx + 14, gy)], fill=gc + (int(90 * a),), width=2)
    z = Image.new("RGBA", img.size, (0, 0, 0, 0)); z.paste(gl, (0, 0), m); img.alpha_composite(z)
def lk_dash(img, pts, col, a=1.0):
    d = ImageDraw.Draw(img); n = len(pts)
    for i in range(0, n, 4): d.line([pts[i], pts[(i + 2) % n]], fill=tuple(int(c * a) for c in col), width=3)
def lk_x(km2): return lerp(LK_X0, LK_X1, min(km2, 420000) / 420000)
def lk_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    d = ImageDraw.Draw(img)
    d.line([(LK_X0, y + 30), (LK_X1, y + 30)], fill=(200, 210, 225), width=3)
    for v_, lab in ((0, "0"), (100000, "100k"), (200000, "200k"), (300000, "300k"), (400000, "400k km²")):
        x = lk_x(v_); d.line([(x, y + 24), (x, y + 38)], fill=(200, 210, 225), width=3)
        d.text((x, y + 60), lab, font=F(22, "Bold"), fill=(200, 205, 225), anchor="mm")
    for o in [o for o in items if cur is None or o["rank"] >= cur]:
        v = o["vis"]; area = o["num"] * (prog if o["rank"] == cur else 1.0)
        col = (90, 160, 255) if v["world"] == "earth" else (255, 150, 70)
        yy = y - 6 - (0 if o["rank"] == cur else 0)
        if o["rank"] == cur: d.rounded_rectangle([LK_X0, y - 4, max(LK_X0 + 8, lk_x(area)), y + 18], 8, fill=col)
        else:
            x = lk_x(area); d.line([(x, y - 14), (x, y + 24)], fill=col, width=4)
            if cur is not None and o["rank"] == cur + 1: d.text((x, y - 30), o["short"], font=F(20, "ExtraBold"), fill=col, anchor="mm")
    d.text((LK_X1, y + 92), "blue = Earth · orange = Titan", font=F(22, "Bold"), fill=(170, 180, 205), anchor="rm")
def lake_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.4)); a = ease(t / 0.35)
    img.alpha_composite(lk_ground(v["world"]), (int(LK_BOX[0]), int(LK_BOX[1])))
    if v["world"] == "titan":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle(LK_BOX, 36, fill=(255, 150, 60, 40)); img.alpha_composite(lay)
    for o in ALL_ITEMS:
        if o["rank"] > it["rank"]:
            vv = o["vis"]; lk_dash(img, lk_poly(o["num"], vv.get("stretch", 1.0), vv["seed"], rot=vv.get("rot", 0.0)), (255, 255, 255), 0.75)
    pts = lk_poly(it["num"] * max(0.02, q), v.get("stretch", 1.0), v["seed"], rot=v.get("rot", 0.0))
    lk_water(img, pts, v["world"], t, 1.0, a)
    prev = [o for o in ALL_ITEMS if o["rank"] == it["rank"] + 1]
    if prev and q > 0.95:
        text(img, (LK_X0 + 30, LK_BOX[1] + 40), "dashed = the smaller lakes, same scale", 28, (255, 255, 255), w="ExtraBold", a=ease((t - dur * 0.45) / 0.4), stroke=3, anchor="lm")
    text(img, (LK_BOX[2] - 30, LK_BOX[3] - 36), "ON EARTH" if v["world"] == "earth" else "ON TITAN", 34, (200, 230, 255) if v["world"] == "earth" else (255, 190, 120), w="Black", a=a, stroke=3, anchor="rm")
    if v.get("note"): text(img, (W / 2, 1165), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.2) / 0.4), stroke=4)
    lk_bar(img, th, ALL_ITEMS, cur=it["rank"], prog=q, y=1235)

# ---- rank36: "plume" — tallest plumes and geysers in the Solar System. Side view of the ground with a LOG height axis 1 -> 20,000 km
# (Everest 8.8 km, airliners 11 km, ISS 400 km, Earth's width 12,742 km as references); the plume is a particle fountain whose shape
# follows vis.kind = column (Triton: thin stem + cloud drifting sideways) | mushroom (Tonga: ash umbrella) | spray (Europa: faint
# vapour, flagged tentative) | umbrella (Io: ballistic arcs falling back in a ring) | fan (Enceladus: icy curtain spreading out of the
# panel top); vis.col, vis.ground. Earlier plumes = dashed lines with short names. Top-right inset = the world TO SCALE with its plume.
# Hook = dark panel with "?" + big number; outro = 5 bars on the same log axis.
PL_BOX = (70, 400, W - 70, 1130); PL_G = 1070; PL_TOP = 450; PL_MAX = 20000.0
def pl_y(km): return PL_G - (PL_G - PL_TOP) * max(0.0, math.log10(max(1.0, km))) / math.log10(PL_MAX)
_plc = {}
def pl_panel(img, ground, dark=False, a=1.0):
    key = (ground, dark)
    if key not in _plc:
        x0, y0, x1, y1 = PL_BOX; w, h = x1 - x0, y1 - y0
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        top = (6, 8, 22) if not dark else (3, 3, 8)
        for yy in range(h):
            u = yy / h; d.line([(0, yy), (w, yy)], fill=tuple(int(c * (0.6 + 0.4 * u)) for c in top) + (235,))
        gc = {"triton": (190, 160, 160), "earth": (70, 75, 80), "europa": (205, 190, 170), "io": (215, 190, 80), "enceladus": (225, 235, 245)}.get(ground, (120, 120, 130))
        if dark: gc = tuple(int(c * 0.3) for c in gc)
        gy = PL_G - y0; pts = [(xx, gy + 12 * ((xx - w / 2) / (w / 2)) ** 2) for xx in range(0, w + 10, 10)]
        d.polygon(pts + [(w, h), (0, h)], fill=gc + (255,))
        rg = random.Random(36)
        for _ in range(60):
            xx = rg.uniform(0, w); yy = gy + 14 + rg.uniform(0, h - gy - 14); s = rg.uniform(2, 6)
            d.ellipse([xx - s, yy - s * 0.5, xx + s, yy + s * 0.5], fill=tuple(max(0, c - 40) for c in gc) + (160,))
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=255)
        al = np.minimum(np.asarray(im.getchannel("A")), np.asarray(m)); im.putalpha(Image.fromarray(al)); _plc[key] = im
    R.paste_c(img, _plc[key], (PL_BOX[0] + PL_BOX[2]) / 2, (PL_BOX[1] + PL_BOX[3]) / 2, a)
def pl_axis(img, a=1.0, refs=True):
    d = ImageDraw.Draw(img); x = PL_BOX[0] + 18
    for km, lab in ((1, "1 km"), (10, "10"), (100, "100"), (1000, "1,000"), (10000, "10,000 km")):
        y = pl_y(km); d.line([(x, y), (x + 16, y)], fill=(200, 205, 225), width=3)
        d.text((x + 24, y), lab, font=F(24, "Bold"), fill=(200, 205, 225), anchor="lm")
    if refs:
        for km, lab in ((8.8, "Everest 8.8"), (400, "space station 400"), (12742, "Earth's width 12,742")):
            y = pl_y(km)
            for xx in range(PL_BOX[2] - 330, PL_BOX[2] - 20, 18): d.line([(xx, y), (xx + 8, y)], fill=(120, 200, 150), width=2)
            d.text((PL_BOX[2] - 24, y - 16), lab, font=F(22, "Bold"), fill=(140, 220, 170), anchor="rm")
    d.text((PL_BOX[0] + 30, PL_BOX[1] + 26), "height · log scale", font=F(22, "Bold"), fill=(170, 175, 200), anchor="lm")
def pl_particles(img, kind, km, col, t, q=1.0, cx=W / 2, a=1.0):
    """particle fountain; heights in km (linear physics) mapped to the log axis; q = growth 0..1 (top grows on the log axis)"""
    top = 10 ** (math.log10(max(1.0, km)) * q)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rg = random.Random(hash(kind) % 1000)
    n = {"column": 260, "mushroom": 420, "spray": 260, "umbrella": 520, "fan": 700}[kind]
    for i in range(n):
        ph = (t * rg.uniform(0.18, 0.32) + rg.random()) % 1.0; sd = rg.uniform(-1, 1); sz = rg.uniform(2, 5)
        if kind == "column":
            hk = top * ph ** 0.8
            drift = max(0, (hk - top * 0.8) / (top * 0.2)) * 180 * rg.random() if hk > top * 0.8 else 0
            x = cx + sd * 10 + drift; al = 200
        elif kind == "mushroom":
            u = ph; hk = top * min(1.0, u * 1.25) ** 0.6
            spread = 14 + (max(0, u - 0.6) / 0.4) * 300 * abs(sd) ** 0.7
            x = cx + math.copysign(spread, sd); sz *= 1.6; al = 170
        elif kind == "spray":
            hk = top * ph ** 0.6; x = cx + sd * (20 + 60 * ph); al = int(90 * (1 - ph) + 30)
        elif kind == "umbrella":
            vx = sd * 230; hk = top * (1 - (2 * ph - 1) ** 2); x = cx + vx * ph * 1.4; al = int(200 * (1 - 0.6 * ph))
        else:  # fan
            hk = top * ph ** 0.5 * rg.uniform(0.6, 1.0); x = cx + sd * (40 + 420 * ph ** 1.3); al = int(160 * (1 - ph) + 20); sz *= 1.3
        y = pl_y(max(1.0, hk))
        if hk < 1.0: y = PL_G - hk * 6
        if y < PL_BOX[1] + 6 or x < PL_BOX[0] + 6 or x > PL_BOX[2] - 6: continue
        d.ellipse([x - sz, y - sz, x + sz, y + sz], fill=tuple(col) + (int(al * a),))
    lay = lay.filter(ImageFilter.GaussianBlur(1.6)); img.alpha_composite(lay)
    # vent glow
    R.paste_c(img, R.radial(90, [(0, tuple(col) + (220,)), (1, tuple(col) + (0,))]), cx, PL_G, a)
def pl_inset(img, v, km, th, a=1.0):
    """the world TO SCALE with its plume (top-right box)"""
    bx0, by0, bx1, by1 = PL_BOX[0] + 200, PL_BOX[1] + 70, PL_BOX[0] + 420, PL_BOX[1] + 290
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([bx0, by0, bx1, by1], 20, fill=(0, 0, 0, int(190 * a)), outline=(200, 205, 225, int(150 * a)), width=2); img.alpha_composite(lay)
    Rk = v["r_km"]; s = min(60.0 / Rk, 150.0 / (2 * Rk + km)); cx = (bx0 + bx1) / 2; cy = by1 - 18 - Rk * s
    r = max(3, int(Rk * s)); R.paste_c(img, R.planet_sprite(r, tuple(v.get("body", (180, 180, 190)))), cx, cy, a)
    d = ImageDraw.Draw(img); h = max(2.5, km * s)
    d.line([(cx, cy - r), (cx, cy - r - h)], fill=tuple(v["col"]), width=4)
    if km * s > 20: d.polygon([(cx, cy - r), (cx - h * 0.25, cy - r - h), (cx + h * 0.25, cy - r - h)], fill=tuple(v["col"]))
    d.text((cx, by0 + 22), "to scale", font=F(22, "ExtraBold"), fill=(220, 225, 240), anchor="mm")
def plume_vis(img, it, th, t, dur):
    v = it["vis"]; q = easeio((t - 0.3) / max(1.0, dur * 0.45)); a = ease(t / 0.35)
    pl_panel(img, v["ground"], a=a); pl_axis(img, a=a)
    d = ImageDraw.Draw(img)
    for o in ALL_ITEMS:
        if o["rank"] > it["rank"]:
            y = pl_y(o["vis"]["km"])
            for xx in range(PL_BOX[0] + 140, PL_BOX[2] - 340, 22): d.line([(xx, y), (xx + 11, y)], fill=(255, 255, 255), width=2)
            d.text((PL_BOX[0] + 140, y - 16), o["short"], font=F(22, "ExtraBold"), fill=(235, 235, 245), anchor="lm")
    pl_particles(img, v["kind"], v["km"], v["col"], t, q, a=a)
    y = pl_y(10 ** (math.log10(v["km"]) * q)); d = ImageDraw.Draw(img)
    d.line([(W / 2 - 150, y), (W / 2 + 150, y)], fill=tuple(th["accent"]), width=4)
    pl_inset(img, v, v["km"], th, a=ease((t - 1.0) / 0.4))
    if v.get("note"): text(img, (W / 2, 1180), v["note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.2) / 0.4), stroke=4)


# ---- rank37: "nova" — brightest supernovae ever seen from Earth. Sky panel drawn by code (gradient + seeded stars + hill silhouette
# with a small landmark by vis.site = pagoda | tower | dome); the "guest star" flares up at its peak magnitude (glow radius grows
# ~ flux^0.18) next to Sirius and Venus drawn with the SAME rule; vis.day = the sky turns to daylight and the star stays visible.
# Below: magnitude bar +6 (faintest naked-eye) -> -8, references Polaris +2.0 / Sirius -1.5 / Venus -4.6, marker slides to vis.mag;
# earlier items as small ticks. Panel stamp: vis.date + vis.where. Hook = dark sky with a huge flare and "?"; outro = the 5 on the bar.
NV_BOX = (70, 400, W - 70, 1130); NV_X0, NV_X1 = 150, W - 150; NV_STAR = (690, 640)
def nv_r(mag): return 8 * 1.18 ** (6 - mag)
def nv_x(mag): return lerp(NV_X0, NV_X1, (6 - mag) / 14.0)
_nvc = {}
def nv_sky(day):
    """sky panel; day 0 = night, 1 = daylight (cached in 11 steps)"""
    key = round(day, 1)
    if key in _nvc: return _nvc[key]
    x0, y0, x1, y1 = NV_BOX; w, h = x1 - x0, y1 - y0
    yy = np.linspace(0, 1, h)[:, None, None]
    n_top, n_bot = np.array((4, 6, 20), np.float32), np.array((20, 26, 60), np.float32)
    d_top, d_bot = np.array((60, 120, 210), np.float32), np.array((170, 205, 240), np.float32)
    top = n_top * (1 - key) + d_top * key; bot = n_bot * (1 - key) + d_bot * key
    rgb = np.repeat(top * (1 - yy) + bot * yy, w, axis=1)
    im = Image.fromarray(np.concatenate([rgb, np.full((h, w, 1), 245, np.float32)], 2).clip(0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im); rg = random.Random(37)
    if key < 0.9:
        for _ in range(260):
            x, y = rg.uniform(0, w), rg.uniform(0, h * 0.8); s = rg.choice((1, 1, 1, 2)); b = int(rg.uniform(120, 255) * (1 - key))
            if b > 10: d.ellipse([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=(b, b, min(255, b + 20), 255))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=255)
    al = np.minimum(np.asarray(im.getchannel("A")), np.asarray(m)); im.putalpha(Image.fromarray(al))
    _nvc[key] = im; return im
def nv_ground(img, site, day=0.0, a=1.0):
    x0, y0, x1, y1 = NV_BOX; gy = y1 - 120
    col = mix((10, 12, 20), (40, 70, 50), day)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = [(x0, y1)] + [(x, gy + 28 * math.sin((x - x0) / 140) + 16 * math.sin((x - x0) / 47 + 1)) for x in range(x0, x1 + 1, 10)] + [(x1, y1)]
    d.polygon(pts, fill=col + (int(255 * a),))
    bx, by = x0 + 220, gy + 8; c = col + (int(255 * a),)
    if site == "pagoda":
        for k in range(4):
            wd = 90 - k * 18; yb = by - k * 46
            d.polygon([(bx - wd, yb), (bx + wd, yb), (bx + wd * 0.6, yb - 20), (bx - wd * 0.6, yb - 20)], fill=c)
            d.rectangle([bx - wd * 0.45, yb - 46, bx + wd * 0.45, yb - 20], fill=c)
        d.line([(bx, by - 184), (bx, by - 220)], fill=c, width=5)
    elif site == "tower":
        d.rectangle([bx - 34, by - 190, bx + 34, by + 10], fill=c)
        d.polygon([(bx - 46, by - 190), (bx + 46, by - 190), (bx, by - 250)], fill=c)
        d.rectangle([bx + 34, by - 70, bx + 140, by + 10], fill=c); d.polygon([(bx + 30, by - 70), (bx + 144, by - 70), (bx + 87, by - 110)], fill=c)
    else:  # dome
        d.rectangle([bx - 70, by - 60, bx + 70, by + 10], fill=c); d.pieslice([bx - 70, by - 130, bx + 70, by + 10], 180, 360, fill=c)
        d.rectangle([bx - 8, by - 130, bx + 8, by - 64], fill=mix((40, 50, 80), (120, 150, 190), day) + (int(255 * a),))
    img.alpha_composite(lay)
def nv_star(img, x, y, mag, col=(255, 250, 235), q=1.0, a=1.0, spikes=True, t=0.0):
    r = max(2.0, nv_r(mag) * q)
    tw = 1.0 + 0.04 * math.sin(t * 9 + x)
    R.paste_c(img, R.radial(int(r * 2.6 * tw) + 2, [(0, col + (255,)), (0.12, col + (255,)), (0.35, col + (120,)), (1, col + (0,))]), x, y, a)
    if spikes and r > 14:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); L = r * 2.0 * tw
        for ang in (0, 90):
            dx, dy = math.cos(math.radians(ang)) * L, math.sin(math.radians(ang)) * L
            d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=col + (int(150 * a),), width=3)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
def nv_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 92, W - 40, y + 92], 26, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for k in range(60):  # gradient bar: dim -> blinding
        u0, u1 = k / 60, (k + 1) / 60; c = mix((60, 70, 110), (255, 250, 220), u0)
        d.rectangle([lerp(NV_X0, NV_X1, u0), y - 8, lerp(NV_X0, NV_X1, u1) + 1, y + 8], fill=c)
    for mg in (6, 3, 0, -3, -6):
        x = nv_x(mg); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3)
        d.text((x, y + 40), f"{mg:+d}".replace("+0", "0").replace("-", "−"), font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    for mg, lab in ((2.0, "Polaris"), (-1.46, "Sirius"), (-4.6, "Venus")):
        x = nv_x(mg); d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(140, 220, 170))
        d.text((x, y + 72), lab, font=F(22, "ExtraBold"), fill=(140, 220, 170), anchor="mm")
    d.text((NV_X0 - 10, y - 70), "faint", font=F(24, "Bold"), fill=(170, 175, 200), anchor="lm")
    d.text((NV_X1 + 10, y - 70), "blinding", font=F(24, "Bold"), fill=(255, 240, 200), anchor="rm")
    d.text((W / 2, y - 70), "peak brightness (magnitude)", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = nv_x(o["vis"]["mag"]); d.polygon([(x, y - 12), (x - 9, y - 28), (x + 9, y - 28)], fill=(255, 255, 255))
        d.text((x, y - 36), o["short"], font=F(20, "ExtraBold"), fill=(235, 235, 245), anchor="mb")
    if cur is not None:
        x = lerp(nv_x(6), nv_x(cur["vis"]["mag"]), prog)
        d.polygon([(x, y - 12), (x - 14, y - 36), (x + 14, y - 36)], fill=tuple(th["accent"]))
def nova_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); q = easeio((t - 0.4) / max(1.0, dur * 0.35))
    day = easeio((t - dur * 0.55) / 1.2) if v.get("day") else 0.0
    R.paste_c(img, nv_sky(day), (NV_BOX[0] + NV_BOX[2]) / 2, (NV_BOX[1] + NV_BOX[3]) / 2, a)
    # Sirius and Venus on the same brightness rule (fade in daylight)
    nv_star(img, 300, 560, -1.46, (220, 235, 255), a=a * (1 - day), t=t)
    text(img, (300, 560 + 52), "Sirius", 24, (200, 215, 240), w="ExtraBold", stroke=3, a=a * (1 - day))
    nv_star(img, 860, 900, -4.6, (255, 245, 215), a=a * (1 - 0.6 * day), t=t)
    text(img, (860, 900 + 66), "Venus", 24, (255, 240, 210), w="ExtraBold", stroke=3, a=a * (1 - 0.6 * day))
    nv_ground(img, v.get("site", "dome"), day, a)
    nv_star(img, NV_STAR[0], NV_STAR[1], v["mag"], tuple(v.get("col", (255, 250, 235))), q=q, a=a, t=t)
    d = ImageDraw.Draw(img)
    d.text((NV_BOX[0] + 30, NV_BOX[1] + 36), v["date"], font=F(34, "Black"), fill=(255, 255, 255), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((NV_BOX[0] + 30, NV_BOX[1] + 78), "seen from " + v["where"], font=F(24, "Bold"), fill=(215, 220, 240), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0))
    if v.get("day") and day > 0.05:
        text(img, (NV_STAR[0], NV_STAR[1] + 170), "visible in daylight", 34, (20, 30, 60), w="Black", a=day)
    nv_bar(img, th, ALL_ITEMS, cur=it, prog=q, a=a)
    if v.get("note"): text(img, (W / 2, 1085), v["note"], 36, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.2) / 0.4), stroke=3)


# ---- rank38: "golfball" — densest things we know. One golf ball (42.67 mm, 40.7 cm³) of each material sits on a code-drawn platform
# scale; the LCD counts up (log) to its mass; on the right, what it weighs as much as, drawn by code (vis.eq = sugar | bottle | bowling |
# cars | pyramids, vis.eqn = how many). Below: LOG density bar 1 -> 10^15 g/cm³ with water (1) and earlier items as ticks.
# Hook = glowing golf ball + flickering "? ? ?" LCD; outro = the five balls in a row with their masses.
GB_X0, GB_X1 = 150, W - 150; GB_V = 40.7  # cm³
def gb_x(rho): return lerp(GB_X0, GB_X1, math.log10(max(1.0, rho)) / 15.0)
def gb_fmt(g):
    if g >= 1e15: return f"{g / 1e15:,.0f} billion t"
    if g >= 1e12: return f"{g / 1e12:,.0f} million t"
    if g >= 1e6: return f"{g / 1e6:,.0f} t"
    if g >= 1e3: return f"{g / 1e3:,.1f} kg"
    return f"{g:,.0f} g"
_gbs = {}
def gb_ball(r, col, glow=False):
    key = (int(r), col, glow)
    if key in _gbs: return _gbs[key]
    r = int(r); pad = int(r * (0.9 if glow else 0.15)) + 2; s = 2 * (r + pad)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); nx, ny = (xx - s / 2) / r, (yy - s / 2) / r; rr = nx * nx + ny * ny
    nz = np.sqrt(np.clip(1 - rr, 0, 1)); shade = np.clip(nx * -0.5 + ny * -0.6 + nz * 0.65, 0, 1) * 0.85 + 0.15
    rng = np.random.default_rng(38); dim = np.zeros((s, s), np.float32)
    for _ in range(110):  # dimples
        u, w2 = rng.uniform(-1, 1), rng.uniform(0, 2 * math.pi); px, py = math.sqrt(1 - u * u) * math.cos(w2), u
        if math.sqrt(1 - u * u) * math.sin(w2) < 0: continue
        dim += np.exp(-((nx - px) ** 2 + (ny - py) ** 2) / (2 * 0.06 ** 2))
    shade = shade * (1 - 0.25 * np.clip(dim, 0, 1))
    rgb = np.array(col, np.float32)[None, None, :] * shade[..., None] + 40 * (shade[..., None] ** 8)
    a = (rr <= 1).astype(np.float32) * 255
    if glow:
        d = np.sqrt(rr); g = np.clip((1.9 - d) / 0.9, 0, 1) ** 2 * (d > 1)
        rgb = np.where((d > 1)[..., None], np.array(col, np.float32), rgb); a = np.maximum(a, g * 150)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA"); _gbs[key] = im; return im
def gb_scale(img, cx, base_y, lcd, acc, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([cx - 230, base_y, cx + 230, base_y + 40], 12, fill=(150, 156, 170, int(255 * a)))
    d.rounded_rectangle([cx - 250, base_y + 40, cx + 250, base_y + 200], 22, fill=(52, 56, 70, int(255 * a)))
    d.rounded_rectangle([cx - 190, base_y + 75, cx + 190, base_y + 165], 12, fill=(20, 34, 26, int(255 * a)))
    img.alpha_composite(lay)
    text(img, (cx, base_y + 120), lcd, 56 if len(lcd) < 13 else 44, (150, 255, 170), w="Black", a=a)
def gb_eq(img, kind, n, cx, cy, q, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); al = int(255 * a)
    if kind == "sugar":
        d.rounded_rectangle([cx - 70, cy - 110, cx + 70, cy + 90], 18, fill=(235, 235, 240, al)); d.rectangle([cx - 70, cy - 40, cx + 70, cy + 10], fill=(70, 140, 220, al))
        d.text((cx, cy - 15), "SUGAR", font=F(30, "Black"), fill=(255, 255, 255, al), anchor="mm")
    elif kind == "bottle":
        d.rounded_rectangle([cx - 55, cy - 80, cx + 55, cy + 120], 26, fill=(140, 200, 255, int(170 * a))); d.rectangle([cx - 22, cy - 140, cx + 22, cy - 80], fill=(140, 200, 255, int(170 * a)))
        d.rectangle([cx - 26, cy - 160, cx + 26, cy - 138], fill=(40, 110, 220, al)); d.text((cx, cy + 20), "1 L", font=F(40, "Black"), fill=(255, 255, 255, al), anchor="mm")
    elif kind == "bowling":
        d.ellipse([cx - 110, cy - 110, cx + 110, cy + 110], fill=(70, 40, 120, al))
        for ox, oy in ((-25, -50), (20, -55), (-2, -10)): d.ellipse([cx + ox - 13, cy + oy - 13, cx + ox + 13, cy + oy + 13], fill=(20, 10, 30, al))
    elif kind == "cars":
        shown = int(n * q)
        for k in range(shown):
            x = cx - 230 + (k % 10) * 46; y = cy - 150 + (k // 10) * 46
            d.rounded_rectangle([x, y + 8, x + 38, y + 26], 6, fill=(230, 80, 70, al)); d.rounded_rectangle([x + 8, y, x + 30, y + 12], 4, fill=(230, 80, 70, al))
            d.ellipse([x + 4, y + 22, x + 14, y + 32], fill=(20, 20, 20, al)); d.ellipse([x + 24, y + 22, x + 34, y + 32], fill=(20, 20, 20, al))
    elif kind == "pyramids":
        shown = int(n * q); per = 70; cols = per; sz = 7
        for k in range(min(shown, 4600)):
            x = cx - 240 + (k % cols) * sz * 1.0; y = cy - 170 + (k // cols) * sz * 0.72
            d.polygon([(x, y + sz * 0.7), (x + sz / 2, y), (x + sz, y + sz * 0.7)], fill=(225, 190, 120, al))
    img.alpha_composite(lay)
def gb_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 92, W - 40, y + 92], 26, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for k in range(60):
        u0, u1 = k / 60, (k + 1) / 60; c = mix((90, 120, 160), (255, 90, 160), u0)
        d.rectangle([lerp(GB_X0, GB_X1, u0), y - 8, lerp(GB_X0, GB_X1, u1) + 1, y + 8], fill=c)
    for e in (0, 3, 6, 9, 12, 15):
        x = gb_x(10 ** e); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3)
        d.text((x, y + 42), "1" if e == 0 else f"10{''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(c)] for c in str(e))}", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    x = gb_x(1); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(120, 200, 255)); d.text((x + 14, y - 30), "water", font=F(22, "ExtraBold"), fill=(120, 200, 255), anchor="lm")
    d.text((W / 2, y - 70), "density, grams per cm³ (log scale)", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = gb_x(o["vis"]["rho"]); d.polygon([(x, y - 12), (x - 9, y - 28), (x + 9, y - 28)], fill=(255, 255, 255))
        d.text((x + {5: -40, 4: 0, 3: 40}.get(o["rank"], 0), y - 34 - (22 if o["rank"] == 4 else 0)), o["short"], font=F(20, "ExtraBold"), fill=(235, 235, 245), anchor="mb")
    if cur is not None:
        x = gb_x(10 ** (math.log10(cur["vis"]["rho"]) * prog))
        d.polygon([(x, y - 12), (x - 14, y - 36), (x + 14, y - 36)], fill=tuple(th["accent"]))
def golfball_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); q = easeio((t - 0.4) / max(1.0, dur * 0.45)); acc = tuple(th["accent"])
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 410, W - 60, 1100], 30, fill=(10, 12, 28, int(200 * a))); img.alpha_composite(lay)
    cx, by = 300, 840
    drop = ease((t - 0.2) / 0.5); r = 80
    R.paste_c(img, gb_ball(r, tuple(v["col"]), glow=v.get("glow", False)), cx, lerp(450, by - r, drop), a)
    g = 10 ** (math.log10(v["rho"] * GB_V) * q) if q > 0 else 0
    gb_scale(img, cx, by, gb_fmt(g) if q > 0 else "0 g", acc, a)
    text(img, (cx, 470), "one golf ball of it", 30, (215, 220, 240), w="ExtraBold", a=a, stroke=3)
    qq = ease((t - dur * 0.45) / 0.6)
    text(img, (760, 470), "weighs as much as", 30, (215, 220, 240), w="ExtraBold", a=qq, stroke=3)
    gb_eq(img, v["eq"], v.get("eqn", 1), 760, 760, ease((t - dur * 0.45) / max(0.8, dur * 0.35)), a=qq)
    text(img, (760, 1040), v["eqlab"], 34, acc, w="Black", a=qq, stroke=3)
    gb_bar(img, th, ALL_ITEMS, cur=it, prog=q, a=a)

# ---- rank39: "lookback" — farthest things you can see with the naked eye. Top panel: night sky over a code-drawn hill with a stargazer;
# the object (vis.kind = cluster | cloud | spiral; vis.tilt, vis.col) glows high in the sky and a pulse of light travels down to the
# stargazer's eye; on the right, a "when this light left" card with a code-drawn icon (vis.era = cave | human | tool | lucy) and a counter
# of years. Below: LOG light-year bar 1,000 -> 10,000,000 ly with earlier items as ticks. Hook = sky with a faint smudge and "?" + a pulse;
# outro = the five objects in a row with their distances on the bar.
LB_X0, LB_X1 = 150, W - 150; LB_BOX = (60, 410, W - 60, 1100)
def lb_x(ly): return lerp(LB_X0, LB_X1, (math.log10(max(1e3, ly)) - 3) / 4.0)
_lbo = {}
def lb_object(kind, s, col, tilt=0.0, seed=39):
    key = (kind, int(s), col, tilt)
    if key in _lbo: return _lbo[key]
    s = int(s); n = 2 * s; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); x, y = (xx - s) / s, (yy - s) / s
    rng = np.random.default_rng(seed); c = np.array(col, np.float32)
    if kind == "cluster":
        r = np.hypot(x, y); lum = np.exp(-(r / 0.28) ** 2) * 0.9
        for _ in range(900):
            rr = abs(rng.normal(0, 0.33)); a = rng.uniform(0, 2 * math.pi); px, py = rr * math.cos(a), rr * math.sin(a)
            lum += 0.9 * np.exp(-((x - px) ** 2 + (y - py) ** 2) / (2 * 0.012 ** 2))
    elif kind == "cloud":
        lo = Image.fromarray((rng.random((12, 12)) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)
        nz = np.asarray(lo, np.float32) / 255
        ca, sa = math.cos(tilt), math.sin(tilt); u, v = x * ca + y * sa, -x * sa + y * ca
        lum = np.exp(-(u / 0.62) ** 2 - (v / 0.32) ** 2) * (0.4 + 0.9 * nz) + 0.6 * np.exp(-(u / 0.35) ** 2 - (v / 0.08) ** 2)
        for _ in range(260):
            px, py = rng.normal(0, 0.35), rng.normal(0, 0.18); px, py = px * ca - py * sa, px * sa + py * ca
            lum += 0.5 * np.exp(-((x - px) ** 2 + (y - py) ** 2) / (2 * 0.01 ** 2))
    else:  # spiral, seen tilted
        ca, sa = math.cos(tilt), math.sin(tilt); u, v = x * ca + y * sa, (-x * sa + y * ca) / 0.38
        r = np.hypot(u, v) + 1e-6; th = np.arctan2(v, u)
        arm = np.cos(2 * (th - 2.6 * np.log(r + 0.05))) * 0.5 + 0.5
        lum = np.exp(-(r / 0.16) ** 2) * 1.2 + np.exp(-r / 0.38) * (0.25 + 0.55 * arm ** 3) * (r < 1)
    lum = np.clip(lum, 0, 1.4)
    rgb = c[None, None, :] * np.clip(lum, 0, 1)[..., None] + 255 * np.clip(lum - 0.9, 0, 0.5)[..., None]
    al = np.clip(lum * 1.6, 0, 1) * 255
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8), "RGBA")
    _lbo[key] = im; return im
def lb_sky(img, a=1.0, ground=True, person=True):
    x0, y0, x1, y1 = LB_BOX
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x0, y0, x1, y1], 34, fill=(4, 6, 20, int(225 * a)), outline=(80, 110, 170, int(120 * a)), width=2)
    rg = random.Random(39)
    for _ in range(170):
        x, y = rg.uniform(x0 + 20, x1 - 20), rg.uniform(y0 + 20, y1 - 140); b = int(rg.uniform(90, 230))
        s = rg.choice((1, 1, 2)); d.ellipse([x - s, y - s, x + s, y + s], fill=(b, b, min(255, b + 25), int(255 * a)))
    if ground:
        gy = y1 - 95
        pts = [(x0, y1)] + [(x, gy + 22 * math.sin((x - x0) / 160) + 10 * math.sin((x - x0) / 41)) for x in range(x0, x1 + 1, 10)] + [(x1, y1)]
        d.polygon(pts, fill=(10, 14, 22, int(255 * a)))
        if person:  # stargazer looking up (left)
            px, py = 230, gy + 2; c = (10, 14, 22, int(255 * a))
            d.ellipse([px - 16, py - 118, px + 16, py - 86], fill=(30, 36, 52, int(255 * a)))
            d.line([(px, py - 86), (px - 4, py - 30)], fill=(30, 36, 52, int(255 * a)), width=14)
            d.line([(px - 4, py - 30), (px - 18, py + 4)], fill=(30, 36, 52, int(255 * a)), width=11)
            d.line([(px - 4, py - 30), (px + 12, py + 4)], fill=(30, 36, 52, int(255 * a)), width=11)
    img.alpha_composite(lay)
LB_EYE = (238, LB_BOX[3] - 200)
def lb_pulse(img, src, q, col, a=1.0):
    """light pulse from the object (src) down to the stargazer's eye; q = 0..1 along the path"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sx, sy = src; ex, ey = LB_EYE
    for k in range(0, 40):
        u = k / 40
        if u > q: break
        d.point((lerp(sx, ex, u), lerp(sy, ey, u)), fill=col + (int(90 * a),))
    d.line([(sx, sy), (lerp(sx, ex, q), lerp(sy, ey, q))], fill=col + (int(70 * a),), width=2)
    hx, hy = lerp(sx, ex, q), lerp(sy, ey, q)
    for k in range(10):
        u = max(0, q - k * 0.012); r = 11 - k
        d.ellipse([lerp(sx, ex, u) - r, lerp(sy, ey, u) - r, lerp(sx, ex, u) + r, lerp(sy, ey, u) + r], fill=col + (int(230 * (1 - k / 10) * a),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
def lb_icon(img, era, cx, cy, q=1.0, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); al = int(255 * a)
    if era == "cave":  # cave wall + a painted animal (bison-ish blobs) + hand stencil
        d.rounded_rectangle([cx - 150, cy - 95, cx + 150, cy + 95], 30, fill=(120, 84, 56, al))
        c = (60, 26, 16, al)
        d.ellipse([cx - 95, cy - 40, cx + 25, cy + 25], fill=c); d.ellipse([cx + 5, cy - 50, cx + 60, cy - 5], fill=c)
        for lx in (-80, -45, -5, 15): d.line([(cx + lx, cy + 15), (cx + lx, cy + 55)], fill=c, width=8)
        d.line([(cx + 40, cy - 45), (cx + 62, cy - 66)], fill=c, width=5)
        hx, hy = cx + 105, cy + 20; hc = (200, 90, 50, int(200 * a))
        d.ellipse([hx - 22, hy - 18, hx + 22, hy + 30], fill=hc)
        for k, (fx, fy) in enumerate(((-20, -40), (-8, -52), (5, -54), (17, -46), (28, -10))): d.line([(hx + fx * 0.4, hy - 8), (hx + fx, hy + fy)], fill=hc, width=9)
    elif era == "human":  # two modern humans by a fire
        for k, x in enumerate((cx - 70, cx + 70)):
            c = (215, 190, 160, al); d.ellipse([x - 18, cy - 92, x + 18, cy - 56], fill=c)
            d.line([(x, cy - 56), (x, cy + 10)], fill=c, width=16); d.line([(x, cy + 10), (x - 16, cy + 70)], fill=c, width=12); d.line([(x, cy + 10), (x + 16, cy + 70)], fill=c, width=12)
            d.line([(x, cy - 40), (x + (30 if k == 0 else -30), cy - 5)], fill=c, width=10)
        fl = 0.8 + 0.2 * math.sin(q * 40)
        d.polygon([(cx - 26, cy + 70), (cx, cy + 70 - 70 * fl), (cx + 26, cy + 70)], fill=(255, 150, 40, al))
        d.polygon([(cx - 12, cy + 70), (cx, cy + 70 - 40 * fl), (cx + 12, cy + 70)], fill=(255, 235, 140, al))
    elif era == "tool":  # a knapped stone flake
        pts = [(cx - 90, cy + 50), (cx - 60, cy - 60), (cx + 10, cy - 85), (cx + 85, cy - 30), (cx + 95, cy + 40), (cx + 10, cy + 75)]
        d.polygon(pts, fill=(150, 140, 125, al), outline=(220, 210, 190, al), width=4)
        for k in range(6):
            x0_ = cx - 70 + k * 28; d.line([(x0_, cy - 40 + k * 6), (x0_ + 30, cy + 30)], fill=(105, 98, 88, al), width=5)
    else:  # lucy: small upright hominin footprints
        c = (210, 175, 130, al)
        for k in range(4):
            x = cx - 105 + k * 70; y = cy + (30 if k % 2 else -20)
            d.ellipse([x - 16, y - 34, x + 16, y + 30], fill=c)
            for j in range(5): d.ellipse([x - 16 + j * 7, y - 50, x - 9 + j * 7, y - 40], fill=c)
    img.alpha_composite(lay)
def lb_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 92, W - 40, y + 92], 26, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for k in range(60):
        u0, u1 = k / 60, (k + 1) / 60; c = mix((255, 210, 140), (110, 150, 255), u0)
        d.rectangle([lerp(LB_X0, LB_X1, u0), y - 8, lerp(LB_X0, LB_X1, u1) + 1, y + 8], fill=c)
    for e, lab in ((3, "1,000"), (4, "10,000"), (5, "100,000"), (6, "1 million"), (7, "10 million")):
        x = lb_x(10 ** e); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3)
        d.text((x, y + 42), lab, font=F(22, "Bold"), fill=(200, 205, 225), anchor="mm")
    x = lb_x(1e5); d.text((x, y + 72), "our galaxy's width", font=F(20, "ExtraBold"), fill=(140, 220, 170), anchor="mm")
    d.text((W / 2, y - 70), "distance in light-years (log scale)", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = lb_x(o["vis"]["ly"]); d.polygon([(x, y - 12), (x - 9, y - 28), (x + 9, y - 28)], fill=(255, 255, 255))
        d.text((x + {4: -30, 3: 30, 2: -60, 1: 60}.get(o["rank"], 0), y - 34), o["short"], font=F(20, "ExtraBold"), fill=(235, 235, 245), anchor="mb")
    if cur is not None:
        x = lb_x(10 ** (3 + (math.log10(cur["vis"]["ly"]) - 3) * prog))
        d.polygon([(x, y - 12), (x - 14, y - 36), (x + 14, y - 36)], fill=tuple(th["accent"]))
LB_OBJ = (560, 600)
def lookback_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); q = easeio((t - 0.4) / max(1.0, dur * 0.5)); acc = tuple(th["accent"])
    lb_sky(img, a)
    s = v.get("size", 150) * (0.85 + 0.15 * ease(t / 1.2))
    R.paste_c(img, lb_object(v["kind"], s, tuple(v["col"]), v.get("tilt", 0.0)), *LB_OBJ, a)
    text(img, (LB_OBJ[0], LB_OBJ[1] + s * 0.75 + 30), v.get("label", it["short"]), 30, (220, 225, 245), w="ExtraBold", stroke=3, a=a)
    lb_pulse(img, LB_OBJ, min(1.0, q * 1.05), (255, 245, 200), a)
    # "when this light left" card
    qq = ease((t - dur * 0.4) / 0.6)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([640, 760, W - 80, 1080], 26, fill=(14, 18, 34, int(235 * qq)), outline=acc + (int(150 * qq),), width=3); img.alpha_composite(lay)
    text(img, (840, 795), "when this light set off", 26, (200, 205, 225), w="ExtraBold", a=qq)
    lb_icon(img, v["era"], 840, 920, t, a=qq)
    text(img, (840, 1045), v["eralab"], 26, acc, w="Black", a=qq, stroke=2)
    text(img, (360, 470), f"light takes {v['ly']:,.0f} years" if v["ly"] < 1e6 else f"light takes {v['ly'] / 1e6:g} million years", 30, (255, 240, 200), w="ExtraBold", a=a, stroke=3)
    lb_bar(img, th, ALL_ITEMS, cur=it, prog=q, a=a)



# ---- rank40: "touchdown" — smallest worlds a spacecraft has touched. Each body is drawn by code from its shape type (vis.shape =
# banana | duck | top | peanut) at a per-item scale, next to a same-scale landmark (vis.ref = burj 828 m | everest 8,849 m) standing on
# a ground line; a spacecraft (not to scale) descends and touches with a dust puff; mission card (vis.craft, vis.year). Below: LOG
# length bar 100 m -> 100 km with earlier items as ticks. Hook = dark Itokawa silhouette with "?" beside the Burj; outro = five bodies.
TD_X0, TD_X1 = 150, W - 150; TD_GY = 1060
def td_x(m): return lerp(TD_X0, TD_X1, (math.log10(max(100.0, m)) - 2) / 3.0)
_tdr = {}
def td_rock(shape, L, col, seed=40):
    L = max(16, int(L)); key = (shape, L, col)
    if key in _tdr: return _tdr[key]
    S = int(L * 1.15) + 8; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); x, y = (xx - S / 2) / L, (yy - S / 2) / L
    def ell(cx, cy, rx, ry): return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
    if shape == "peanut": m = ell(-0.22, 0.02, 0.28, 0.2) | ell(0.24, -0.02, 0.25, 0.17) | ell(0.0, 0.0, 0.2, 0.12)
    elif shape == "top": m = (np.abs(x) / 0.5) ** 1.35 + (np.abs(y) / 0.44) ** 1.35 <= 1
    elif shape == "duck": m = ell(-0.17, 0.08, 0.33, 0.27) | ell(0.3, -0.14, 0.2, 0.18) | ell(0.08, -0.04, 0.15, 0.12)
    else: m = ((x / 0.5) ** 2 + ((y + 0.11 * (1 - 4 * x * x)) / 0.16) ** 2) <= 1  # banana
    rng = np.random.default_rng(seed)
    nz = np.asarray(Image.fromarray((rng.random((24, 24)) * 255).astype(np.uint8)).resize((S, S), Image.BICUBIC), np.float32) / 255
    sh = np.clip(0.75 - x * 0.7 - y * 0.9, 0.2, 1.15) * (0.8 + 0.35 * nz)
    out = np.zeros((S, S, 4), np.float32); out[..., :3] = np.array(col, np.float32) * sh[..., None]; out[..., 3] = m * 255
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA"); d = ImageDraw.Draw(im); r2 = random.Random(seed)
    for _ in range(40):
        px, py = r2.uniform(0.1, 0.9) * S, r2.uniform(0.25, 0.75) * S; rr = r2.uniform(0.006, 0.025) * L
        if 0 <= int(py) < S and 0 <= int(px) < S and m[int(py), int(px)]:
            d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=tuple(int(c * 0.55) for c in col) + (200,))
    al = np.array(im.getchannel("A")); al[~m] = 0; im.putalpha(Image.fromarray(al))
    _tdr[key] = im; return im
def td_ref(img, kind, k, x, a=1.0):
    """same-scale landmark standing on the ground line; k = px per metre"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); al = int(255 * a); c = (150, 165, 200, al)
    if kind == "burj":
        h = 828 * k; w0 = max(6, 0.12 * h)
        steps = [(0.0, 1.0), (0.3, 0.75), (0.55, 0.5), (0.75, 0.3), (0.88, 0.14)]
        for (f0, wf), (f1, _) in zip(steps, steps[1:] + [(1.0, 0)]):
            d.rectangle([x - w0 * wf / 2, TD_GY - h * f1, x + w0 * wf / 2, TD_GY - h * f0], fill=c)
        d.line([(x, TD_GY - h), (x, TD_GY - h * 1.0 - 4)], fill=c, width=2)
        lab, top = "Burj Khalifa · 828 m", TD_GY - h
    else:
        h = 8849 * k
        d.polygon([(x - h * 1.3, TD_GY), (x - h * 0.2, TD_GY - h * 0.75), (x, TD_GY - h), (x + h * 0.35, TD_GY - h * 0.7), (x + h * 1.4, TD_GY)], fill=c)
        d.polygon([(x - h * 0.13, TD_GY - h * 0.85), (x, TD_GY - h), (x + h * 0.12, TD_GY - h * 0.86)], fill=(240, 245, 255, al))
        lab, top = "Mount Everest · 8,849 m", TD_GY - h
    d.line([(80, TD_GY), (W - 80, TD_GY)], fill=(120, 130, 160, al), width=3)
    img.alpha_composite(lay)
    text(img, (max(150, x), top - 34), lab, 28, (200, 210, 235), w="ExtraBold", a=a, stroke=3)
def td_craft(img, x, y, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); al = int(255 * a)
    d.rectangle([x - 70, y - 14, x - 22, y + 6], fill=(70, 110, 210, al)); d.rectangle([x + 22, y - 14, x + 70, y + 6], fill=(70, 110, 210, al))
    d.rounded_rectangle([x - 20, y - 22, x + 20, y + 14], 5, fill=(220, 200, 120, al)); d.line([(x, y + 14), (x, y + 40)], fill=(220, 220, 230, al), width=4)
    img.alpha_composite(lay)
def td_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 92, W - 40, y + 92], 26, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for kk in range(60):
        u0, u1 = kk / 60, (kk + 1) / 60
        d.rectangle([lerp(TD_X0, TD_X1, u0), y - 8, lerp(TD_X0, TD_X1, u1) + 1, y + 8], fill=mix((120, 200, 255), (255, 170, 90), u0))
    for m, lab in ((100, "100 m"), (1000, "1 km"), (10000, "10 km"), (100000, "100 km")):
        x = td_x(m); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3); d.text((x, y + 42), lab, font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    d.text((W / 2, y - 70), "longest length (log scale)", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = td_x(o["vis"]["m"]); d.polygon([(x, y - 12), (x - 9, y - 28), (x + 9, y - 28)], fill=(255, 255, 255))
        d.text((x + {1: -46, 2: 4, 3: 52}.get(o["rank"], 0), y - 34), o["short"], font=F(20, "ExtraBold"), fill=(235, 235, 245), anchor="mb")
    if cur is not None:
        x = td_x(10 ** lerp(5.0, math.log10(cur["vis"]["m"]), prog))
        d.polygon([(x, y - 12), (x - 14, y - 36), (x + 14, y - 36)], fill=tuple(th["accent"]))
def touchdown_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); acc = tuple(th["accent"])
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 410, W - 60, 1100], 30, fill=(8, 12, 26, int(205 * a))); img.alpha_composite(lay)
    refm = 828 if v["ref"] == "burj" else 8849
    k = min(600 / refm, 480 / v["m"]); Lpx = v["m"] * k
    g = ease((t - 0.2) / 0.7)
    td_ref(img, v["ref"], k, 190, a)
    rc = (640, 800)
    rot = td_rock(v["shape"], Lpx, tuple(v["col"]), v.get("seed", 40)).rotate(v.get("rot", 0) + t * 2, resample=Image.BICUBIC, expand=True)
    R.paste_c(img, rot, rc[0], rc[1], g)
    d = ImageDraw.Draw(img); half = Lpx / 2
    d.line([(rc[0] - half, 1035), (rc[0] + half, 1035)], fill=acc, width=4)
    for xx in (rc[0] - half, rc[0] + half): d.line([(xx, 1022), (xx, 1048)], fill=acc, width=4)
    # spacecraft descent
    q = easeio((t - 0.5) / max(1.0, dur * 0.45)); top = rc[1] - v.get("toph", 0.22) * Lpx
    cx, cy = lerp(W - 200, rc[0] + 40, q), lerp(470, top - 40, q)
    td_craft(img, cx, cy, a)
    if q >= 0.99:
        pf = ease((t - 0.5 - dur * 0.45) / 0.6)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rng = random.Random(4)
        for _ in range(30):
            an = rng.uniform(math.pi, 2 * math.pi); r_ = rng.uniform(10, 70) * pf
            dl.ellipse([cx + r_ * math.cos(an) - 4, top + r_ * math.sin(an) * 0.4 - 4, cx + r_ * math.cos(an) + 4, top + r_ * math.sin(an) * 0.4 + 4], fill=(220, 210, 190, int(200 * (1 - pf * 0.7))))
        img.alpha_composite(lay)
        text(img, (W - 110, 990), "TOUCHDOWN", 44, acc, w="Black", a=pf, stroke=4, anchor="rm")
    text(img, (W - 110, 460), f"{v['craft']} · {v['year']}", 34, (255, 255, 255), w="Black", a=a, stroke=3, anchor="rm")
    text(img, (W - 110, 505), "spacecraft not to scale", 24, (170, 180, 205), w="Bold", a=a, anchor="rm")
    td_bar(img, th, ALL_ITEMS, cur=it, prog=easeio((t - 0.4) / 1.5), a=a)
# ---- rank41: "basin" — biggest impact basins in the Solar System. The host world is drawn by code (vis.world = mercury | moon | mars)
# at ONE common scale (BS_K px per km, Mars = 746 px wide); an impactor streaks in, flashes, and the basin's rings open to the true
# projected size (chord = 2R·sin(D/2R)); vis.buried = only a faint dashed rim (Utopia, found from topography and gravity). Below:
# LINEAR width bar 0–3,600 km with the Moon's whole width marked (3,475 km) and earlier items as ticks. Hook = dark Mars with a "?"
# ring; outro = the five rims as flat circles at one scale inside a dashed outline of the whole Moon.
BS_K = 0.11; BS_C = (540, 760); BS_X0, BS_X1 = 120, W - 120
BS_WORLD = {"mercury": (4879, (150, 140, 128)), "moon": (3474.8, (178, 178, 182)), "mars": (6779, (190, 98, 62))}
def bs_x(km): return lerp(BS_X0, BS_X1, km / 3600.0)
def bs_ring(img, cx, cy, r, col, buried=False, a=1.0, q=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); al = int(255 * a)
    r = max(3, r * q)
    if buried:
        for k in range(0, 360, 10): d.arc([cx - r, cy - r, cx + r, cy + r], k, k + 6, fill=col + (al,), width=5)
        d.ellipse([cx - r * 0.9, cy - r * 0.9, cx + r * 0.9, cy + r * 0.9], fill=col + (int(40 * a),))
    else:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(int(c * 0.55) for c in col) + (int(150 * a),))
        d.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72], fill=tuple(int(c * 0.75) for c in col) + (int(130 * a),))
        for f, w in ((1.0, 7), (1.22, 3), (0.72, 3)):
            d.ellipse([cx - r * f, cy - r * f, cx + r * f, cy + r * f], outline=col + (int(al * (1.0 if f == 1.0 else 0.55)),), width=w)
    img.alpha_composite(lay)
def bs_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 92, W - 40, y + 92], 26, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    d.rectangle([BS_X0, y - 8, BS_X1, y + 8], fill=(70, 75, 95))
    for km in (0, 1000, 2000, 3000):
        x = bs_x(km); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3); d.text((x, y + 42), f"{km:,} km", font=F(22, "Bold"), fill=(200, 205, 225), anchor="mm")
    xm = bs_x(3474.8); d.line([(xm, y - 30), (xm, y + 24)], fill=(235, 235, 245), width=3)
    d.text((xm, y + 66), "the whole Moon", font=F(20, "ExtraBold"), fill=(235, 235, 245), anchor="mm")
    d.text((BS_X0 - 30, y - 70), "rim to rim", font=F(22, "Bold"), fill=(200, 205, 225), anchor="lm")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = bs_x(o["num"]); d.polygon([(x, y - 12), (x - 9, y - 28), (x + 9, y - 28)], fill=(255, 255, 255))
        yl = y - 34 if o["rank"] % 2 else y - 60
        if o["rank"] % 2 == 0: d.line([(x, y - 30), (x, yl)], fill=(200, 205, 225), width=2)
        d.text((x, yl), o["short"], font=F(20, "ExtraBold"), fill=(235, 235, 245), anchor="mb")
    if cur is not None:
        x = bs_x(cur["num"] * prog); d.rectangle([BS_X0, y - 8, x, y + 8], fill=tuple(th["accent"]))
        d.polygon([(x, y - 12), (x - 14, y - 36), (x + 14, y - 36)], fill=tuple(th["accent"]))
def bs_panel(img, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 400, W - 60, 1110], 30, fill=(6, 8, 18, int(200 * a))); img.alpha_composite(lay)
def basin_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); acc = tuple(th["accent"])
    bs_panel(img, a)
    Dw, col = BS_WORLD[v["world"]]; Rw = Dw / 2 * BS_K
    R.paste_c(img, R.planet_sprite(int(Rw), col, light=(-0.5, -0.45)), *BS_C, a)
    rkm = Dw / 2 * math.sin(it["num"] / Dw); rp = rkm * BS_K
    # impactor streak -> flash -> rings open
    ti = (t - 0.3) / 0.5
    if 0 <= ti < 1:
        x0, y0 = W - 80, 420; x = lerp(x0, BS_C[0], ease(ti)); y = lerp(y0, BS_C[1], ease(ti))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.line([(lerp(x0, x, 0.6), lerp(y0, y, 0.6)), (x, y)], fill=(255, 230, 180, 200), width=8); img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    q = ease((t - 0.8) / 1.0)
    if t > 0.8: bs_ring(img, *BS_C, rp, tuple(v.get("col", acc)), buried=v.get("buried", False), a=a, q=q)
    fl = max(0.0, 1 - abs(t - 0.85) / 0.25)
    if fl > 0: R.paste_c(img, R.radial(int(rp * 2.2) + 40, [(0, (255, 250, 230, int(240 * fl))), (1, (255, 200, 120, 0))]), *BS_C)
    text(img, (BS_C[0], BS_C[1] + Rw + 34 if BS_C[1] + Rw + 34 < 1095 else 1085), f"{v['wname']} · {Dw:,.0f} km wide · same scale for all 5", 28, (215, 220, 240), w="ExtraBold", stroke=3, a=a)
    if v.get("note"): text(img, (W / 2, 450), v["note"], 34, tuple(th["accent2"]), w="Black", stroke=3, a=ease((t - 1.6) / 0.5))
    bs_bar(img, th, ALL_ITEMS, cur=it, prog=easeio((t - 0.6) / 1.4), a=a)
def basin_hook(img, sc, th, t):
    bs_panel(img)
    Dw, col = BS_WORLD["mars"]; Rw = Dw / 2 * BS_K
    R.paste_c(img, R.planet_sprite(int(Rw), (60, 38, 32), light=(-0.5, -0.45)), *BS_C)
    rp = Dw / 2 * math.sin(3300 / Dw) * BS_K
    bs_ring(img, *BS_C, rp, tuple(th["accent"]), buried=True, a=0.6 + 0.4 * math.sin(t * 5) ** 2)
    text(img, BS_C, "?", 150, (255, 255, 255), stroke=5)
    ti = (t * 0.9) % 1.0
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); x = lerp(W - 80, 200, ti); y = lerp(420, 1100, ti)
    dl.line([(x + 90, y - 85), (x, y)], fill=(255, 230, 180, 220), width=7); img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    text(img, (W / 2, 220), sc.get("big", ""), 120, tuple(th["accent"]), stroke=3)
    text(img, (W / 2, 335), sc["top"].upper(), 46, (255, 255, 255))
    text(img, (W / 2, 1155), sc["sub"], 38, tuple(th["accent2"]), w="ExtraBold", stroke=3)
    bs_bar(img, th, [], cur=None, y=1290)
def basin_outro(img, sc, th, t, dur):
    a = ease(t / 0.5); bs_panel(img, a); k = 0.16; c = (540, 740)
    rm = 3474.8 / 2 * k; d = ImageDraw.Draw(img)
    for kk in range(0, 360, 6): d.arc([c[0] - rm, c[1] - rm, c[0] + rm, c[1] + rm], kk, kk + 3, fill=(235, 235, 245), width=3)
    text(img, (c[0], c[1] - rm - 30), "the whole Moon (dashed), same scale", 28, (235, 235, 245), w="ExtraBold", stroke=3, a=a)
    for k2, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
        q = ease((t - 0.2 - k2 * 0.15) / 0.5); r = o["num"] / 2 * k
        cc = tuple(o["vis"].get("col", th["accent"])); dd = ImageDraw.Draw(img)
        if q > 0.05:
            dd.ellipse([c[0] - r * q, c[1] - r * q, c[0] + r * q, c[1] + r * q], outline=cc, width=5)
            th_ = math.radians([-90, -30, 30, 150, 210][k2]); lx, ly = c[0] + (r + 6) * math.cos(th_), c[1] + (r + 6) * math.sin(th_)
            text(img, (lx, ly), o["short"], 24, cc, w="Black", stroke=4, a=q * a)
    bs_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1180)
    text(img, (W / 2, 1310), "WHICH SCAR SHOULD", 66, (255, 255, 255), a=ease((t - 0.3) / 0.5))
    text(img, (W / 2, 1390), "WE MEASURE NEXT?", 66, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
    text(img, (W / 2, 1475), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))

# ---- rank42: "eyepiece" — biggest planets in OUR sky (largest apparent diameter, NASA NSSDC fact sheets, arcseconds). Each planet is
# drawn in a telescope eyepiece at ONE common magnification (EP_K px per arcsecond, Venus 66″ = 400 px) at the phase it has when it
# looks biggest (Venus / Mercury = thin crescents near inferior conjunction, the outer planets full at opposition); the Moon's limb
# (1,865″ wide at this scale = 11,300 px) curves across the eyepiece edge for comparison. Below: LINEAR bar 0–70″ with earlier items
# as ticks. Hook = eyepiece with a "?" crescent; outro = the five side by side at the same scale + the Moon's edge.
EP_K = 400 / 66.0; EP_C = (540, 745); EP_R = 330
EP_X0, EP_X1 = 120, W - 120
def ep_x(arc): return lerp(EP_X0, EP_X1, arc / 70.0)
def ep_eyepiece(img, a=1.0, moon=True):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); cx, cy = EP_C
    d.rectangle([0, 395, W, 1110], fill=(0, 0, 0, int(225 * a)))
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([cx - EP_R, cy - EP_R, cx + EP_R, cy + EP_R], fill=255)
    inner = Image.new("RGBA", img.size, (10, 14, 30, int(255 * a)))
    if moon:  # the Moon's limb at the same magnification: a circle of radius 932.5″ × EP_K px, centre far to the lower right
        rm = 932.5 * EP_K; mx, my = cx + EP_R * 0.55 + rm * 0.7071, cy + EP_R * 0.55 + rm * 0.7071
        ImageDraw.Draw(inner).ellipse([mx - rm, my - rm, mx + rm, my + rm], fill=(150, 150, 156, int(255 * a)))
    lay.paste(inner, (0, 0), m)
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - EP_R - 14, cy - EP_R - 14, cx + EP_R + 14, cy + EP_R + 14], outline=(60, 64, 80, int(255 * a)), width=20)
    d.ellipse([cx - EP_R, cy - EP_R, cx + EP_R, cy + EP_R], outline=(120, 125, 145, int(255 * a)), width=3)
    img.alpha_composite(lay)
    if moon: text(img, (cx + EP_R * 0.62, cy + EP_R * 0.95), "edge of the full Moon", 24, (220, 220, 230), w="Black", stroke=3, a=a)
def ep_planet(img, kind, arc, cx, cy, phase=-1.0, a=1.0):
    r = max(3, int(arc / 2 * EP_K)); spr = R.gas28(r, kind)
    if phase > -0.99: spr = R.phase28(spr, phase)
    if kind == "saturn": R.rings28(img, cx, cy, r, 22, False, a)
    R.paste_c(img, spr, cx, cy, a)
    if kind == "saturn": R.rings28(img, cx, cy, r, 22, True, a)
def ep_bar(img, th, items, cur=None, prog=1.0, y=1215, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 92, W - 40, y + 92], 26, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    d.rectangle([EP_X0, y - 8, EP_X1, y + 8], fill=(70, 75, 95))
    for s_ in (0, 20, 40, 60):
        x = ep_x(s_); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3); d.text((x, y + 42), f"{s_}″", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    d.text((EP_X0 - 30, y - 70), "widest it ever looks, arcseconds (the Moon: ~1,865″)", font=F(22, "Bold"), fill=(200, 205, 225), anchor="lm")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = ep_x(o["num"]); d.polygon([(x, y - 12), (x - 9, y - 28), (x + 9, y - 28)], fill=(255, 255, 255))
        d.text((x, y - 34), o["short"], font=F(20, "ExtraBold"), fill=(235, 235, 245), anchor="mb")
    if cur is not None:
        x = ep_x(cur["num"] * prog); d.rectangle([EP_X0, y - 8, x, y + 8], fill=tuple(th["accent"]))
        d.polygon([(x, y - 12), (x - 14, y - 36), (x + 14, y - 36)], fill=tuple(th["accent"]))
def eyepiece_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35)
    ep_eyepiece(img, a)
    q = ease((t - 0.3) / 0.9)
    ep_planet(img, v["kind"], it["num"], EP_C[0] - 40, EP_C[1] - 40, v.get("phase", -1.0), a * q)
    if v.get("ring_arc"):
        d = ImageDraw.Draw(img); rr = v["ring_arc"] / 2 * EP_K; y = EP_C[1] - 40 + 70
        text(img, (EP_C[0] - 40, EP_C[1] + 90), f"rings: {v['ring_arc']:.0f}″", 30, tuple(th["accent2"]), w="Black", stroke=3, a=ease((t - 1.4) / 0.5))
    text(img, (W / 2, 440), v.get("note", ""), 32, tuple(th["accent2"]), w="Black", stroke=3, a=ease((t - 1.2) / 0.5))
    text(img, (EP_C[0], 1090), "same magnification for all 5 · drawn by code", 24, (200, 205, 225), w="Bold", stroke=3, a=a)
    ep_bar(img, th, ALL_ITEMS, cur=it, prog=easeio((t - 0.6) / 1.4), a=a)
def eyepiece_hook(img, sc, th, t):
    ep_eyepiece(img)
    spr = R.phase28(R.gas28(200, "venus"), 0.8)
    a_ = np.asarray(spr, np.float32).copy(); a_[..., :3] *= 0.25; R.paste_c(img, Image.fromarray(a_.astype(np.uint8), "RGBA"), EP_C[0] - 40, EP_C[1] - 40)
    text(img, (EP_C[0] - 40, EP_C[1] - 40), "?", 150, (255, 255, 255), stroke=5)
    text(img, (W / 2, 220), sc.get("big", ""), 130, tuple(th["accent"]), stroke=3)
    text(img, (W / 2, 335), sc["top"].upper(), 46, (255, 255, 255))
    text(img, (W / 2, 1150), sc["sub"], 36, tuple(th["accent2"]), w="ExtraBold", stroke=3)
    ep_bar(img, th, [], cur=None, y=1290)
def eyepiece_outro(img, sc, th, t, dur):
    global EP_K
    a = ease(t / 0.5)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, 400, W - 40, 1060], 30, fill=(8, 10, 24, int(215 * a))); img.alpha_composite(lay)
    rm = 932.5 * EP_K * 0.62
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([W / 2 - rm, 1000 - 30, W / 2 + rm, 1000 - 30 + 2 * rm], fill=(150, 150, 156, int(255 * a)))
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle([40, 400, W - 40, 1060], 30, fill=255)
    img.paste(lay, (0, 0), Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m))))
    text(img, (W / 2, 1030), "the full Moon's edge, same scale", 26, (30, 30, 40), w="Black", a=a)
    its = sorted(ALL_ITEMS, key=lambda o: -o["rank"]); xs = [120, 285, 455, 655, 900]
    k0 = EP_K; EP_K = k0 * 0.62
    for k2, o in enumerate(its):
        q = ease((t - 0.2 - k2 * 0.15) / 0.5)
        ep_planet(img, o["vis"]["kind"], o["num"], xs[k2], 700, o["vis"].get("phase", -1.0), q * a)
        text(img, (xs[k2], 820), o["short"], 26, (235, 235, 245), w="ExtraBold", stroke=3, a=q * a)
    EP_K = k0
    text(img, (W / 2, 470), th.get("outro_note", ""), 34, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
    text(img, (W / 2, 1180), "WHICH PLANET WOULD", 66, (255, 255, 255), a=ease((t - 0.3) / 0.5))
    text(img, (W / 2, 1260), "YOU PUT HERE?", 66, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
    text(img, (W / 2, 1345), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))

# ---- rank43: "albedo" — the shiniest moons (geometric albedo at opposition, Hubble, Verbiscer et al. 2007): Enceladus 1.375, Tethys
# 1.229, Dione 0.998, Mimas 0.962, Rhea 0.949; our Moon 0.12 (NASA). Geometric albedo compares a world with a perfectly white FLAT disc of
# the same size seen face-on; above 100% = it throws light back toward the Sun better than that disc (strong backscatter of fresh frost).
# The moon is an icy sphere whose brightness follows its albedo (one common exposure), a sunbeam comes in from the upper left and a
# reflected beam leaves toward the viewer with a width ∝ albedo; below, a LINEAR bar 0–140% with our Moon (12%) and the 100% line.
AL_C = (540, 760); AL_R = 220; AL_X0, AL_X1 = 110, W - 110; AL_Y = 1200
def al_x(p): return lerp(AL_X0, AL_X1, p / 140.0)
_al_cache = {}
def al_moon(r, alb, kind="plain"):
    key = (int(r), round(alb, 3), kind)
    if key in _al_cache: return _al_cache[key]
    g = min(255, 40 + 190 * alb / 1.0)  # one exposure: 100% -> 223, above -> clips toward pure white
    col = (int(min(255, g * 0.97)), int(min(255, g)), int(min(255, g * 1.03 + 6)))
    spr = R.planet_sprite(int(r), col, light=(-0.25, -0.2)).copy(); d = ImageDraw.Draw(spr); c = spr.width / 2
    if kind == "mimas":   # the giant crater (Herschel, ~1/3 of its width)
        cx, cy, rr = c + r * 0.25, c - r * 0.05, r * 0.33
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=tuple(int(v * 0.6) for v in col) + (255,), width=max(2, int(r * 0.04)))
        d.ellipse([cx - rr * 0.15, cy - rr * 0.15, cx + rr * 0.15, cy + rr * 0.15], fill=tuple(int(v * 0.75) for v in col) + (255,))
    if kind == "enceladus":  # tiger stripes near the south pole
        for k in range(4):
            y = c + r * (0.55 + k * 0.08); d.arc([c - r * 0.5, y - r * 0.2, c + r * 0.5, y + r * 0.2], 200, 340, fill=(150, 190, 220, 255), width=max(2, int(r * 0.025)))
    if kind == "moon":
        rng = random.Random(4)
        for _ in range(9):
            x, y, rr = c + rng.uniform(-0.6, 0.5) * r, c + rng.uniform(-0.6, 0.4) * r, rng.uniform(0.1, 0.25) * r
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(30, 30, 34, 160))
    if kind == "tethys":   # Ithaca Chasma, a long canyon
        d.arc([c - r * 0.9, c - r * 0.7, c + r * 0.6, c + r * 1.1], 230, 320, fill=tuple(int(v * 0.7) for v in col) + (255,), width=max(2, int(r * 0.04)))
    if kind == "dione":    # the wispy cliffs
        for k in range(3): d.line([(c + r * 0.2, c - r * (0.5 - k * 0.25)), (c + r * 0.75, c - r * (0.3 - k * 0.25))], fill=(255, 255, 255, 200), width=max(2, int(r * 0.03)))
    _al_cache[key] = spr; return spr
def al_glow(img, cx, cy, r, alb, a=1.0):
    if alb > 0.9: R.paste_c(img, R.radial(int(r * 3.4), [(0, (255, 255, 255, 0)), (0.28, (230, 245, 255, int(140 * min(1, (alb - 0.9) / 0.5)))), (1, (200, 230, 255, 0))]), cx, cy, a)
def al_beams(img, alb, t, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); cx, cy = AL_C
    sx, sy = 60, 430; w_in = 70
    d.polygon([(sx, sy - w_in / 2), (sx, sy + w_in / 2), (cx - AL_R * 0.6, cy - AL_R * 0.2), (cx - AL_R * 0.3, cy - AL_R * 0.75)], fill=(255, 235, 170, int(70 * a)))
    w_out = 14 + 70 * alb  # reflected beam toward the viewer (down-right), width ∝ albedo
    ex, ey = W - 40, 1030
    d.polygon([(cx + AL_R * 0.55, cy + AL_R * 0.45), (cx + AL_R * 0.2, cy + AL_R * 0.8), (ex - w_out, ey), (ex, ey - w_out)], fill=(230, 245, 255, int(90 * a * min(1.0, alb))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
    text(img, (150, 395), "sunlight in", 26, (255, 225, 160), w="Black", stroke=3, a=a)
    text(img, (W - 150, 1060), "bounced back", 26, (220, 240, 255), w="Black", stroke=3, a=a)
def al_bar(img, th, items, cur=None, prog=1.0, a=1.0, y=AL_Y):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 95, W - 40, y + 85], 26, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    d.rectangle([AL_X0, y - 9, AL_X1, y + 9], fill=(60, 66, 90))
    for p in (0, 50, 100):
        x = al_x(p); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3); d.text((x, y + 42), f"{p}%", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    x100 = al_x(100)
    for yy in range(int(y - 80), int(y + 30), 12): d.line([(x100, yy), (x100, yy + 6)], fill=(255, 255, 255), width=3)
    d.text((x100 + 10, y - 72), "perfect white disc", font=F(22, "ExtraBold"), fill=(255, 255, 255), anchor="lm")
    xm = al_x(12); d.polygon([(xm, y - 12), (xm - 9, y - 30), (xm + 9, y - 30)], fill=(170, 170, 180)); d.text((xm, y - 36), "our Moon 12%", font=F(22, "ExtraBold"), fill=(190, 190, 200), anchor="mb")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = al_x(o["num"]); d.polygon([(x, y + 12), (x - 8, y + 28), (x + 8, y + 28)], fill=(235, 235, 245))
    if cur is not None:
        x = al_x(cur["num"] * prog); d.rectangle([AL_X0, y - 9, x, y + 9], fill=tuple(th["accent"]))
        d.polygon([(x, y - 12), (x - 14, y - 38), (x + 14, y - 38)], fill=tuple(th["accent"]))
def albedo_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); alb = it["num"] / 100.0; q = ease((t - 0.2) / 0.8)
    al_beams(img, alb, t, a * q)
    al_glow(img, *AL_C, AL_R, alb, a * q)
    R.paste_c(img, al_moon(AL_R, alb, v.get("kind", "plain")).rotate(math.sin(t * 0.5) * 3, resample=Image.BICUBIC), *AL_C, a)
    # our Moon at the same exposure, small, for comparison
    R.paste_c(img, al_moon(70, 0.12, "moon"), 150, 1000, a)
    text(img, (150, 1090), "our Moon, same light", 22, (200, 200, 210), w="Bold", stroke=3, a=a)
    text(img, (W / 2, 450), v.get("note", ""), 32, tuple(th["accent2"]), w="Black", stroke=3, a=ease((t - 1.0) / 0.5))
    al_bar(img, th, ALL_ITEMS, cur=it, prog=easeio((t - 0.5) / 1.4), a=a)
def albedo_hook(img, sc, th, t):
    al_beams(img, 1.375, t)
    al_glow(img, *AL_C, AL_R, 1.375 + 0.1 * math.sin(t * 4))
    R.paste_c(img, al_moon(AL_R, 1.375, "plain"), *AL_C)
    text(img, AL_C, "?", 200, (40, 60, 90), stroke=0)
    R.paste_c(img, al_moon(70, 0.12, "moon"), 150, 1000)
    text(img, (150, 1090), "our Moon, same light", 22, (200, 200, 210), w="Bold", stroke=3)
    text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
    text(img, (W / 2, 335), sc["top"].upper(), 48, (255, 255, 255))
    text(img, (W / 2, 1360), sc["sub"], 38, tuple(th["accent2"]), w="ExtraBold", stroke=3)
    al_bar(img, th, [], cur=None)
def albedo_outro(img, sc, th, t, dur):
    a = ease(t / 0.5)
    its = sorted(ALL_ITEMS, key=lambda o: -o["rank"]) ; xs = [140, 300, 460, 620, 780, 940]
    rows = [("Moon", 12.0, "moon")] + [(o["short"], o["num"], o["vis"].get("kind", "plain")) for o in its]
    for k2, (nm, p, kind) in enumerate(rows):
        q = ease((t - 0.2 - k2 * 0.12) / 0.5); x = xs[k2]
        al_glow(img, x, 720, 70, p / 100.0, q * a)
        R.paste_c(img, al_moon(70, p / 100.0, kind), x, 720, q * a)
        text(img, (x, 820), nm, 26, (235, 235, 245), w="ExtraBold", stroke=3, a=q * a)
        text(img, (x, 860), f"{p:.0f}%", 30, tuple(th["accent"]) if k2 else (190, 190, 200), w="Black", stroke=3, a=q * a)
    text(img, (W / 2, 480), th.get("outro_note", ""), 34, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
    text(img, (W / 2, 560), "all six at the same exposure · drawn by code", 24, (200, 205, 225), w="Bold", a=a, stroke=3)
    text(img, (W / 2, 1180), "WHICH MOON SHOULD", 66, (255, 255, 255), a=ease((t - 0.3) / 0.5))
    text(img, (W / 2, 1260), "WE MEASURE NEXT?", 66, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
    text(img, (W / 2, 1345), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))

# ---- rank44: "squash" — the most flattened planets (NASA NSSDC fact sheets, ellipticity = (equatorial − polar radius) / equatorial):
# Saturn 9.80% (60,268 vs 54,364 km), Jupiter 6.49%, Uranus 2.29%, Neptune 1.71%, Mars 0.59% — Earth 0.34% is 6th. Each planet is drawn
# at the SAME equatorial width (radius 300 px) and its TRUE shape (polar radius 300·(1 − f)), never exaggerated, over a dashed perfect
# circle; the planet's own surface turns (features slide along longitude). A magnifier on the north pole zooms until the gap is ~30 px
# (label "×N zoom"); below, a LINEAR bar 0–10% with Earth's 0.34% marked. Spin period label (NASA): faster spin + lower density = more bulge.
SQ_C = (540, 830); SQ_R = 280; SQ_BY = 1250
def sq_x(p): return lerp(110, W - 110, p / 10.0)
_sq_cache = {}
SQ_STYLE = {"saturn": [(232, 206, 150), (205, 170, 110), (240, 222, 175)], "jupiter": [(222, 190, 150), (170, 110, 75), (238, 225, 200)],
            "uranus": [(170, 225, 230), (150, 210, 220), (185, 235, 238)], "neptune": [(70, 110, 220), (50, 85, 190), (95, 140, 235)],
            "mars": [(196, 100, 60), (150, 70, 45), (215, 130, 85)], "earth": [(60, 110, 200), (60, 130, 75), (240, 245, 250)],
            "dark": [(40, 46, 70), (32, 36, 58), (52, 58, 86)]}
def sq_disc(a, b, kind):
    """ellipse with semi-axes a (horizontal) b (vertical): latitude bands + limb shading; cached"""
    key = (int(a), round(b, 2), kind)
    if key in _sq_cache: return _sq_cache[key]
    size = int(2 * a + 8); yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    nx, ny = (xx - size / 2) / a, (yy - size / 2) / b; rr = nx ** 2 + ny ** 2; inside = rr <= 1
    c0, c1, c2 = [np.array(c, np.float32) for c in SQ_STYLE[kind]]
    lat = ny
    if kind in ("saturn", "jupiter"):
        w = 0.5 + 0.5 * np.sin(lat * (19 if kind == "jupiter" else 26) + np.sin(lat * 7) * 1.3)
        w2 = np.clip(np.sin(lat * 9 + 1.0), 0, 1) ** 3
        rgb = c0 * (1 - w[..., None]) + c1 * w[..., None]; rgb = rgb * (1 - w2[..., None] * 0.5) + c2 * w2[..., None] * 0.5
    elif kind in ("uranus", "neptune"):
        w = 0.5 + 0.5 * np.sin(lat * 6); rgb = c0 * (1 - w[..., None] * 0.4) + c1 * w[..., None] * 0.4
    else:
        rng = np.random.default_rng(44); n = Image.fromarray((rng.random((18, 18)) * 255).astype(np.uint8)).resize((size, size), Image.BICUBIC)
        nz = np.asarray(n, np.float32)[..., None] / 255; rgb = c0 * (1 - nz * 0.6) + c1 * nz * 0.6
        if kind == "mars": rgb = np.where((np.abs(ny) > 0.9)[..., None], np.array((245, 240, 235), np.float32), rgb)
    nzz = np.sqrt(np.clip(1 - rr, 0, 1)); shade = 0.25 + 0.75 * np.clip(nzz * 0.8 + (-nx * 0.35 - ny * 0.15), 0, 1)
    rgb = rgb * shade[..., None]
    img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.where(inside, 255, 0)]).astype(np.uint8), "RGBA")
    _sq_cache[key] = img; return img
def sq_planet(img, cx, cy, a, f, kind, t, al=1.0, spin_h=10.0):
    b = a * (1 - f); spr = sq_disc(a, b, kind); R.paste_c(img, spr, cx, cy, al)
    # surface features turning with the planet (one visible turn every ~6 s × spin_h/10)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    feats = {"jupiter": [(0.38, (190, 90, 60), 0.16, 0.09)], "neptune": [(-0.3, (25, 40, 110), 0.12, 0.07)],
             "saturn": [(0.75, (250, 240, 215), 0.08, 0.04)], "mars": [(0.1, (110, 50, 35), 0.22, 0.10), (-0.35, (120, 60, 40), 0.14, 0.08)],
             "earth": [(0.2, (60, 140, 70), 0.25, 0.18)], "uranus": [], "dark": []}.get(kind, [])
    for k, (lat, col, sw, sh) in enumerate(feats):
        lon = t * 2 * math.pi / (6.0 * spin_h / 10.0) + k * 2.2
        for rep in range(2):
            L = lon + rep * math.pi
            if math.cos(L) < 0.15: continue
            x = cx + a * math.sqrt(max(0, 1 - lat * lat)) * math.sin(L); y = cy - b * lat; wv = a * sw * math.cos(L)
            d.ellipse([x - wv, y - b * sh, x + wv, y + b * sh], fill=col + (int(200 * al * min(1, (math.cos(L) - 0.15) * 4)),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    if kind == "saturn":  # thin rings, nearly edge-on, front half over the planet
        d = ImageDraw.Draw(img)
        for rr_, w_, c_ in ((2.2, 10, (215, 190, 140)), (1.85, 16, (235, 215, 170)), (1.5, 8, (180, 160, 120))):
            box = [cx - a * rr_, cy - a * rr_ * 0.07, cx + a * rr_, cy + a * rr_ * 0.07]
            d.arc(box, 0, 180, fill=mix((5, 7, 15), c_, al), width=w_)
def sq_lens(img, f, kind, th, a=1.0, cx=905, cy=525, lr=112):
    """magnifier on the north pole: dashed circle top vs planet top, zoomed so the gap is ~30 px"""
    gap = SQ_R * f; Z = max(1.0, min(60.0, 30.0 / max(gap, 1e-6))); Zr = round(Z)
    if Z < 1.6: return
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([cx - lr, cy - lr, cx + lr, cy + lr], fill=255)
    lay = Image.new("RGBA", img.size, (6, 8, 18, 255)); d = ImageDraw.Draw(lay)
    col = SQ_STYLE[kind][0]; top = cy - 15; bt = top + gap * Z  # circle top at `top`, planet top at `bt`
    pts = []
    for u in range(-lr, lr + 1, 4):
        x = u / Z; pts.append((cx + u, bt + Z * (SQ_R * (1 - f)) * (x * x) / (2 * SQ_R * SQ_R)))
    d.polygon(pts + [(cx + lr, cy + lr), (cx - lr, cy + lr)], fill=col + (255,))
    for u in range(-lr, lr, 14):
        y0 = top + Z * ((u / Z) ** 2) / (2 * SQ_R); y1 = top + Z * (((u + 7) / Z) ** 2) / (2 * SQ_R)
        d.line([(cx + u, y0), (cx + u + 7, y1)], fill=(255, 255, 255), width=4)
    d.line([(cx, top + 3), (cx, bt - 3)], fill=tuple(th["accent"]), width=4)
    img.paste(lay, (0, 0), Image.fromarray((np.asarray(m) * a).astype(np.uint8)))
    d = ImageDraw.Draw(img); d.ellipse([cx - lr, cy - lr, cx + lr, cy + lr], outline=mix((5, 7, 15), (230, 235, 250), a), width=5)
    d.line([(SQ_C[0] + 14, SQ_C[1] - SQ_R * (1 - f) - 6), (cx - lr * 0.8, cy + lr * 0.55)], fill=mix((5, 7, 15), (200, 205, 225), a), width=3)
    text(img, (cx, cy + lr + 32), f"north pole ×{Zr} zoom", 26, (230, 235, 250), w="Black", stroke=3, a=a)
def sq_bar(img, th, items, cur=None, prog=1.0, a=1.0, y=SQ_BY):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 80, W - 40, y + 70], 26, fill=(0, 0, 0, int(185 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img); x0, x1 = sq_x(0), sq_x(10)
    d.rectangle([x0, y - 9, x1, y + 9], fill=(60, 66, 90))
    for p in (0, 2, 4, 6, 8, 10):
        x = sq_x(p); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3); d.text((x, y + 40), f"{p}%", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    xe = sq_x(0.335); d.polygon([(xe, y - 12), (xe - 9, y - 30), (xe + 9, y - 30)], fill=(120, 180, 255))
    d.text((xe - 10, y - 36), "Earth 0.34%", font=F(22, "ExtraBold"), fill=(140, 190, 255), anchor="lb")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = sq_x(o["num"]); d.polygon([(x, y + 12), (x - 8, y + 28), (x + 8, y + 28)], fill=(235, 235, 245))
    if cur is not None:
        x = sq_x(cur["num"] * prog); d.rectangle([x0, y - 9, x, y + 9], fill=tuple(th["accent"]))
        d.polygon([(x, y - 12), (x - 14, y - 38), (x + 14, y - 38)], fill=tuple(th["accent"]))
def squash_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); f = it["num"] / 100.0
    # the planet relaxes from a perfect sphere into its true shape
    q = easeio((t - 0.3) / 1.2); fq = f * q
    d = ImageDraw.Draw(img)
    sq_planet(img, *SQ_C, SQ_R, fq, v["kind"], t, a, v.get("spin_h", 10.0))
    d = ImageDraw.Draw(img); dashed_circle(d, *SQ_C, SQ_R, mix((5, 7, 15), (255, 255, 255), a * 0.9), 3)
    gp = SQ_R * fq
    if gp > 6:
        for s in (-1, 1):
            y0 = SQ_C[1] + s * SQ_R; y1 = SQ_C[1] + s * (SQ_R - gp)
            d.line([(SQ_C[0], y0), (SQ_C[0], y1)], fill=tuple(th["accent"]), width=5)
    sq_lens(img, f, v["kind"], th, a * ease((t - 1.2) / 0.5))
    text(img, (455, 445), v.get("note", ""), 32, tuple(th["accent2"]), w="Black", stroke=3, a=ease((t - 1.0) / 0.5))
    text(img, (190, 520), f"1 day = {v.get('spin_h', 0):g} h", 30, (235, 235, 245), w="ExtraBold", stroke=3, a=a)
    text(img, (190, 560), "dashed = perfect circle", 22, (200, 205, 225), w="Bold", stroke=3, a=a)
    text(img, (W / 2, 1140), f"pole to pole: {v['gap_km']:,} km shorter · true shape", 28, (255, 255, 255), w="ExtraBold", stroke=3, a=ease((t - 1.0) / 0.5))
    sq_bar(img, th, ALL_ITEMS, cur=it, prog=easeio((t - 0.5) / 1.4), a=a)
def squash_hook(img, sc, th, t):
    # dark mystery planet breathing between a sphere and Saturn's real 9.8%
    f = 0.098 * (0.5 + 0.5 * math.sin(t * 3.2 - math.pi / 2)) if t > 0.6 else 0.098
    sq_planet(img, *SQ_C, SQ_R, f, "dark", t)
    d = ImageDraw.Draw(img); dashed_circle(d, *SQ_C, SQ_R, (255, 255, 255), 3)
    gp = SQ_R * f
    for s in (-1, 1): d.line([(SQ_C[0], SQ_C[1] + s * SQ_R), (SQ_C[0], SQ_C[1] + s * (SQ_R - gp))], fill=tuple(th["accent"]), width=5)
    text(img, SQ_C, "?", 200, (90, 100, 140), stroke=0)
    text(img, (W / 2, 220), sc.get("big", ""), 132, tuple(th["accent"]), stroke=3)
    text(img, (W / 2, 335), sc["top"].upper(), 44, (255, 255, 255))
    text(img, (W / 2, 1140), sc["sub"], 36, tuple(th["accent2"]), w="ExtraBold", stroke=3)
    sq_bar(img, th, [], cur=None)
def squash_outro(img, sc, th, t, dur):
    a = ease(t / 0.5)
    its = sorted(ALL_ITEMS, key=lambda o: -o["rank"]); xs = [140, 300, 460, 620, 780, 940]
    rows = [("Earth", 0.335, "earth", 23.9)] + [(o["short"], o["num"], o["vis"]["kind"], o["vis"].get("spin_h", 10)) for o in its]
    for k2, (nm, p, kind, sh) in enumerate(rows):
        q = ease((t - 0.2 - k2 * 0.12) / 0.5); x = xs[k2]
        if q <= 0: continue
        sq_planet(img, x, 720, 68, p / 100.0, kind, t, q * a, sh)
        dashed_circle(ImageDraw.Draw(img), x, 720, 68, mix((5, 7, 15), (255, 255, 255), q * a * 0.7), 2)
        text(img, (x, 820), nm, 26, (235, 235, 245), w="ExtraBold", stroke=3, a=q * a)
        text(img, (x, 860), f"{p:.1f}%", 30, tuple(th["accent"]) if k2 else (140, 190, 255), w="Black", stroke=3, a=q * a)
    text(img, (W / 2, 480), th.get("outro_note", ""), 34, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
    text(img, (W / 2, 560), "true shapes, same width · drawn by code", 24, (200, 205, 225), w="Bold", a=a, stroke=3)
    text(img, (W / 2, 1180), "WHICH PLANET SHOULD", 66, (255, 255, 255), a=ease((t - 0.3) / 0.5))
    text(img, (W / 2, 1260), "WE MEASURE NEXT?", 66, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
    text(img, (W / 2, 1345), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))

# ---- rank45: "oval" — the most oval (eccentric) planet orbits (NASA NSSDC: Mercury 0.2056, Mars 0.0935, Saturn 0.0565, Jupiter 0.0489,
# Uranus 0.0457; Earth 0.0167). Each orbit is drawn at the SAME size (semi-major axis 400 px) in its TRUE shape over a dashed perfect circle,
# the Sun at the focus; the planet moves with Kepler's equation (fast near the Sun, slow far away); nearest / farthest distance and the
# sunlight swing ((1 + e) / (1 − e))². Bar: linear eccentricity 0–0.22 with Earth marked.
OV_C = (540, 770); OV_A = 370; OV_BY = 1250
def ov_x(e): return lerp(110, W - 110, e / 0.22)
def ov_kepler(M, e):
    E = M
    for _ in range(8): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E
def ov_orbit(img, cx, cy, a, e, col, t, period_s=6.0, al=1.0, pr=18, pcol=(235, 235, 245), sun_r=26, show_lines=False, acc=(255, 255, 255)):
    b = a * math.sqrt(1 - e * e); fx = cx + a * e
    d = ImageDraw.Draw(img)
    dashed_circle(d, cx, cy, a, mix((5, 7, 15), (150, 160, 190), al * 0.8), 2)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay)
    d2.ellipse([cx - a, cy - b, cx + a, cy + b], outline=tuple(col) + (int(255 * al),), width=5)
    img.alpha_composite(lay)
    R.paste_c(img, R.sun_sprite(sun_r), fx, cy, al)
    E = ov_kepler(2 * math.pi * (t / period_s) % (2 * math.pi), e)
    px, py = cx + a * math.cos(E), cy - b * math.sin(E)
    if show_lines:
        d = ImageDraw.Draw(img)
        d.line([(fx, cy), (cx + a, cy)], fill=mix((5, 7, 15), (120, 255, 170), al), width=5)
        d.line([(fx, cy), (cx - a, cy)], fill=mix((5, 7, 15), acc, al), width=5)
        d.line([(fx, cy), (px, py)], fill=mix((5, 7, 15), (255, 255, 255), al * 0.5), width=2)
    d = ImageDraw.Draw(img); d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=mix((5, 7, 15), pcol, al))
def ov_bar(img, th, items, cur=None, prog=1.0, a=1.0, y=OV_BY):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y - 80, W - 40, y + 70], 26, fill=(0, 0, 0, int(185 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img); x0, x1 = ov_x(0), ov_x(0.22)
    d.rectangle([x0, y - 9, x1, y + 9], fill=(60, 66, 90))
    for p in (0, 0.05, 0.10, 0.15, 0.20):
        x = ov_x(p); d.line([(x, y + 10), (x, y + 22)], fill=(200, 205, 225), width=3); d.text((x, y + 40), f"{p:.2f}", font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
    xe = ov_x(0.0167); d.polygon([(xe, y - 12), (xe - 9, y - 30), (xe + 9, y - 30)], fill=(120, 180, 255))
    d.text((xe - 10, y - 36), "Earth 0.017", font=F(22, "ExtraBold"), fill=(140, 190, 255), anchor="lb")
    for o in items:
        if cur is not None and o["rank"] <= cur["rank"]: continue
        x = ov_x(o["num"]); d.polygon([(x, y + 12), (x - 8, y + 28), (x + 8, y + 28)], fill=(235, 235, 245))
    if cur is not None:
        x = ov_x(cur["num"] * prog); d.rectangle([x0, y - 9, x, y + 9], fill=tuple(th["accent"]))
        d.polygon([(x, y - 12), (x - 14, y - 38), (x + 14, y - 38)], fill=tuple(th["accent"]))
def oval_vis(img, it, th, t, dur):
    v = it["vis"]; a = ease(t / 0.35); e = it["num"] * easeio((t - 0.3) / 1.2)
    ov_orbit(img, *OV_C, OV_A, e, tuple(v["col"]), t, v.get("period_s", 5.0), a, pcol=tuple(v["col"]), show_lines=True, acc=tuple(th["accent"]))
    text(img, (OV_C[0] + OV_A - 10, OV_C[1] + 60), "NEAREST", 26, (120, 255, 170), w="Black", stroke=3, a=a, anchor="rm")
    text(img, (OV_C[0] + OV_A - 10, OV_C[1] + 95), v["near"], 30, (255, 255, 255), w="ExtraBold", stroke=3, a=a, anchor="rm")
    text(img, (OV_C[0] - OV_A + 10, OV_C[1] + 60), "FARTHEST", 26, tuple(th["accent"]), w="Black", stroke=3, a=a, anchor="lm")
    text(img, (OV_C[0] - OV_A + 10, OV_C[1] + 95), v["far"], 30, (255, 255, 255), w="ExtraBold", stroke=3, a=a, anchor="lm")
    text(img, (W / 2, 1148), v.get("note", ""), 34, tuple(th["accent2"]), w="Black", stroke=3, a=ease((t - 1.0) / 0.5))
    text(img, (W / 2, 1085), "true shape · dashed = perfect circle · sizes not to scale", 24, (200, 205, 225), w="Bold", stroke=3, a=a)
    ov_bar(img, th, ALL_ITEMS, cur=it, prog=easeio((t - 0.5) / 1.4), a=a)
def oval_hook(img, sc, th, t):
    e = 0.2056
    ov_orbit(img, *OV_C, OV_A, e, (90, 100, 140), t * 1.4, 4.0, 1.0, pcol=(120, 130, 170))
    text(img, (OV_C[0] - 120, OV_C[1]), "?", 160, (90, 100, 140), stroke=0)
    text(img, (W / 2, 220), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
    text(img, (W / 2, 345), sc["top"].upper(), 44, (255, 255, 255))
    text(img, (W / 2, 1130), sc["sub"], 38, tuple(th["accent2"]), w="ExtraBold", stroke=3)
    ov_bar(img, th, [], cur=None)
def oval_outro(img, sc, th, t, dur):
    a = ease(t / 0.5)
    rows = [("Earth", 0.0167, (120, 180, 255))] + [(o["short"], o["num"], tuple(o["vis"]["col"])) for o in sorted(ALL_ITEMS, key=lambda o: -o["rank"])]
    for k2, (nm, e, col) in enumerate(rows):
        q = ease((t - 0.2 - k2 * 0.12) / 0.5)
        if q <= 0: continue
        x = 200 + (k2 % 3) * 340; y = 690 + (k2 // 3) * 330
        ov_orbit(img, x, y, 120, e, col, t + k2, 3.0, q * a, pr=9, pcol=col, sun_r=9)
        text(img, (x, y + 150), nm, 28, (235, 235, 245), w="ExtraBold", stroke=3, a=q * a)
        text(img, (x, y + 185), f"{e:.3f}", 28, col, w="Black", stroke=3, a=q * a)
    text(img, (W / 2, 480), th.get("outro_note", ""), 34, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
    text(img, (W / 2, 1300), "WHICH ORBIT SHOULD", 66, (255, 255, 255), a=ease((t - 0.3) / 0.5))
    text(img, (W / 2, 1380), "WE MEASURE NEXT?", 66, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
    text(img, (W / 2, 1465), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))

def caption_chunks(say, t0, dur):
    words = say.split(); groups, g = [], []
    for w in words:
        g.append(w)
        if len(g) >= 3 or re.search(r"[.?!,:]$", w): groups.append(" ".join(g)); g = []
    if g: groups.append(" ".join(g))
    total = sum(len(x) for x in groups); t = t0 + 0.2; usable = dur - 0.6; out = []
    for x in groups:
        dd = usable * len(x) / total; out.append((t, t + dd, x.upper().rstrip(".,"))); t += dd
    return out

def draw_caption(img, chunks, gt, y=1585):
    for a, b, s in chunks:
        if a <= gt < b:
            f = F(74, "Black"); lines = wrap(s, f, W - 140)
            for i, l in enumerate(lines):
                d = ImageDraw.Draw(img)
                d.text((W / 2, y + i * 86 - (len(lines) - 1) * 43), l, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
            return

def seg_hook(img, sc, th, t, dur):
    col = tuple(th["star_col"]); acc = tuple(th["accent"])
    if th.get("hook") == "lookback":
        # frame 0: big number + night sky with a faint smudge, a "?" and a light pulse heading for the stargazer
        lb_sky(img)
        R.paste_c(img, lb_object("spiral", 120, (190, 200, 255), 0.5), *LB_OBJ, 0.45 + 0.1 * math.sin(t * 3))
        text(img, LB_OBJ, "?", 110, (255, 255, 255), stroke=4)
        lb_pulse(img, LB_OBJ, (0.15 + t * 0.35) % 1.0, (255, 245, 200))
        text(img, (W / 2, 220), sc.get("big", ""), 112, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 46, (255, 255, 255))
        text(img, (W / 2, 1050), sc["sub"], 40, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        lb_bar(img, th, [], cur=None, y=1290)
        return
    if th.get("hook") == "basin":
        basin_hook(img, sc, th, t); return
    if th.get("hook") == "eyepiece":
        eyepiece_hook(img, sc, th, t); return
    if th.get("hook") == "albedo":
        albedo_hook(img, sc, th, t); return
    if th.get("hook") == "squash":
        squash_hook(img, sc, th, t); return
    if th.get("hook") == "oval":
        oval_hook(img, sc, th, t); return
    if th.get("hook") == "touchdown":
        # frame 0: big number + dark silhouette of #1 beside the Burj Khalifa at one scale, spacecraft blinking above
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 410, W - 60, 1100], 30, fill=(8, 12, 26, 205)); img.alpha_composite(lay)
        k = 600 / 828; td_ref(img, "burj", k, 190)
        R.paste_c(img, td_rock("peanut", 535 * k, (40, 40, 50)), 640, 760)
        text(img, (640, 760), "?", 130, (255, 255, 255), stroke=5)
        td_craft(img, W - 220, 520 + 8 * math.sin(t * 4), 0.6 + 0.4 * (int(t * 4) % 2))
        text(img, (W / 2, 220), sc.get("big", ""), 120, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 46, (255, 255, 255))
        text(img, (W / 2, 1140), sc["sub"], 40, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        td_bar(img, th, [], cur=None, y=1290)
        return
    if th.get("hook") == "golfball":
        # frame 0: big number + a glowing golf ball on the scale, LCD flickering
        R.paste_c(img, gb_ball(110, tuple(th["star_col"]), glow=True), W / 2, 700 + 4 * math.sin(t * 3))
        gb_scale(img, W / 2, 810, "? ? ?" if int(t * 6) % 2 else "8 8 8 8", tuple(th["accent"]))
        text(img, (W / 2, 220), sc.get("big", ""), 120, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1100), sc["sub"], 42, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        gb_bar(img, th, [], cur=None, y=1290)
        return
    if th.get("hook") == "nova":
        # frame 0: big number + dark sky with a huge flare and "?"
        R.paste_c(img, nv_sky(0.0), (NV_BOX[0] + NV_BOX[2]) / 2, (NV_BOX[1] + NV_BOX[3]) / 2)
        nv_star(img, NV_STAR[0], NV_STAR[1], -7.5, (255, 250, 235), q=0.85 + 0.15 * ease(t / 1.5), t=t)
        nv_star(img, 860, 900, -4.6, (255, 245, 215), t=t)
        text(img, (860, 966), "Venus", 26, (255, 240, 210), w="ExtraBold", stroke=3)
        nv_ground(img, "pagoda")
        text(img, (330, 700), "?", 180, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 130, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1165), sc["sub"], 42, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        nv_bar(img, th, [], cur=None, y=1310)
        return
    if th.get("hook") == "plume":
        # frame 0: big number + a dark panel with a faint icy fan and "?"
        pl_panel(img, "enceladus", dark=True); pl_axis(img, refs=False)
        pl_particles(img, "fan", 9600, (120, 140, 170), t, 1.0, a=0.5)
        text(img, (W / 2, 760), "?", 200, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 345), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1185), sc["sub"], 42, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        return
    if th.get("hook") == "lake":
        # frame 0: big number + a dark Titan lake with "?"
        img.alpha_composite(lk_ground("titan", dark=True), (int(LK_BOX[0]), int(LK_BOX[1])))
        lk_water(img, lk_poly(400000, 1.15, 41, rot=0.5), "titan", t, dark=True)
        text(img, (W / 2, LK_C[1]), "?", 200, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 130, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1165), sc["sub"], 42, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        lk_bar(img, th, [], cur=None, y=1235)
        return
    if th.get("hook") == "rings":
        # frame 0: big number + a dark ring system with an unseen "?" body
        rn_disk(img, {"r0": 0.2, "r1": 1.0, "rp": 0.0, "col": tuple(th["accent"]), "kind": "many", "unseen": True,
                      "gaps": [(0.38, 0.44), (0.62, 0.66), (0.8, 0.83)]}, 1.0, t, dark=True)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 345), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1110), sc["sub"], 42, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        rn_bar(img, th, [], cur=None)
        return
    if th.get("hook") == "web":
        # frame 0: big number + a dark cosmic web with "?"
        wb_panel(img, t, dark=True)
        text(img, (W / 2, 790), "?", 200, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 345), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1098), sc["sub"], 42, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        wb_bar(img, th, [], cur=None)
        return
    if th.get("hook") == "ages":
        # frame 0: big number + a dark mottled oval sky with "?"
        R.paste_c(img, ag_cmb(380, 190, dark=True), AG_C[0], AG_C[1])
        text(img, AG_C, "?", 170, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 345), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1100), sc["sub"], 44, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        ag_bar(img, th, [], cur=None)
        return
    if th.get("hook") == "magnet":
        # frame 0: big number + a dark "?" planet wrapped in huge field lines
        mg_lines(img, MG_C[0], MG_C[1], 120, 20000, 10, tuple(th["accent"]), t)
        R.paste_c(img, R.planet_sprite(120, (30, 30, 40), light=(-1, -0.3)), MG_C[0], MG_C[1])
        text(img, MG_C, "?", 170, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 345), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1240), sc["sub"], 44, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        return
    if th.get("hook") == "lux":
        # frame 0: big number + a night panel with one moving dot and a "?"
        lx_panel(img, "night", t, 0.0)
        u = (t * 0.12 + 0.3) % 1.0; x = lerp(LX_P[0] + 60, LX_P[2] - 60, u); y = LX_P[1] + 0.58 * (LX_P[3] - LX_P[1]) - 260 * math.sin(math.pi * u)
        lx_glow(img, x, y, 60, (255, 245, 220))
        text(img, (x, y - 110), "?", 130, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 50, (255, 255, 255))
        text(img, (W / 2, 1240), sc["sub"], 44, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        return
    if th.get("hook") == "heatlog":
        # frame 0: big number + an eclipse-like dark disc with corona streamers and a "?"
        hl_place(img, "corona", HL_C[0], HL_C[1], 170, t)
        text(img, HL_C, "?", 200, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1240), sc["sub"], 44, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        return
    if th.get("hook") == "swarm":
        # frame 0: the big number + a dark planet with 285 dots already swarming around it, "?" on the planet
        cx, cy = W / 2, 930; r = 170
        R.paste_c(img, R.planet_sprite(r, (60, 55, 85), light=(-0.7, -0.5)), cx, cy)
        sw_draw(img, cx, cy, sw_orbits(285, 23 + 285, r), 285, t + 3.0, tuple(th["accent"]))
        text(img, (cx, cy), "?", 200, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 220), sc.get("big", ""), 170, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 345), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1430), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "pair":
        # frame 0: big number + a dark planet with a "?" moon half its width bobbing next to it
        cx, cy = 400, 900; R.paste_c(img, R.planet_sprite(PA_R, (60, 55, 85), light=(-0.7, -0.5)), cx, cy)
        rm = PA_R * 0.51; mx = cx + PA_R + rm + 50; my = cy + 14 * math.sin(t * 2.4)
        d = ImageDraw.Draw(img); d.ellipse([mx - rm, my - rm, mx + rm, my + rm], fill=(40, 36, 60), outline=tuple(th["accent"]), width=6)
        text(img, (mx, my), "?", 160, tuple(th["accent"]), stroke=4)
        d.line([(cx - PA_R, cy + PA_R + 40), (cx + PA_R, cy + PA_R + 40)], fill=(160, 150, 200), width=5)
        d.line([(mx - rm, cy + PA_R + 40), (mx + rm, cy + PA_R + 40)], fill=tuple(th["accent"]), width=5)
        text(img, (W / 2, 220), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1420), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "storm":
        # frame 0: big number + a grey "?" storm spinning fast
        st_draw(img, "spiral", (150, 160, 185), W / 2, 860, 640, t * 3 + 1)
        text(img, (W / 2, 860), "?", 220, tuple(th["accent"]), stroke=5)
        text(img, (W / 2, 220), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1290), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        return
    if th.get("hook") == "equator":
        # frame 0: big number + a dark "?" giant with a runner racing along its equator
        cx, cy = EQ_C; r = 260
        R.paste_c(img, R.planet_sprite(r, (60, 55, 85), light=(-0.7, -0.5)), cx, cy)
        eq_runner(img, cx, cy, r, 45300, t + 0.4, tuple(th["accent"]))
        text(img, (cx, cy - 60), "?", 220, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 220), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1240), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        return
    if th.get("hook") == "lap":
        # frame 0: big number + five "?" runners racing around a tiny Sun (inner ones visibly faster)
        lp_sun(img)
        for o in ALL_ITEMS:
            vv = o["vis"]; lp_orbit(img, vv["au"], (140, 145, 175), 0.8)
            lp_runner(img, vv["au"], vv["kms"], t + 2.0, tuple(th["accent"]), 20 if o["rank"] == 1 else 13, ph=vv.get("ph", 0), q=(o["rank"] == 1))
        text(img, (W / 2, 220), sc.get("big", ""), 128, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1180), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold", stroke=3)
        return
    if th.get("hook") == "pressure":
        # frame 0: big number + the gauge with its needle thrashing across the whole dial, "? ? ?" on the face
        pg_dial(img, th)
        pg_needle(img, pg_ang(10 ** (-5 + 7 * (0.5 + 0.5 * math.sin(t * 5.5 + 1.2)))), tuple(th["accent"]))
        text(img, (W / 2, PG_C[1] + PG_R + 80), "? ? ?", 70, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 220), sc.get("big", ""), 160, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 345), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1260), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "dwarfs":
        # frame 0: big number + our Moon's dashed outline with a dark "?" world inside it (Pluto-sized)
        cx, cy = W / 2 - 30, 900
        dw_moon(img, cx, cy); rp = 2377 / 2 * DW_K
        R.paste_c(img, R.planet_sprite(int(rp), (60, 55, 85), light=(-0.7, -0.5)), cx, cy)
        text(img, (cx, cy), "?", 170, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 220), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1360), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "tilt":
        # frame 0: the big number + a dark "?" planet whose axis swings back and forth, ending upside down; Earth's 23.4° ghost
        cx, cy = W / 2, 930; d = ImageDraw.Draw(img); d.line([(60, cy), (W - 60, cy)], fill=(150, 160, 200), width=3)
        deg = 177.4 + 4 * math.sin(t * 2.2)
        tl_ghost(img, cx, cy, 400, 23.44)
        tl_arc(img, cx, cy, 340, deg, tuple(th["accent"]))
        tl_planet(img, "rock", (70, 60, 95), cx, cy, 210, deg, t * 0.4)
        text(img, (cx, cy), "?", 200, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 220), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 340), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1420), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "beads":
        # frame 0: the big number + Jupiter-sized "?" disc with a row of Earths already strung across it
        cx, cy = W / 2, 930; rj = 71492 * BD_K * 0.92; er = 12756 / 2 * BD_K * 0.92
        d = ImageDraw.Draw(img); d.ellipse([cx - rj, cy - rj, cx + rj, cy + rj], fill=(40, 30, 50), outline=tuple(th["accent"]), width=6)
        n = 11.2
        for i in range(11):
            R.paste_c(img, bd_body("earth", er, (0, 0, 0)), cx - rj + er + i * 2 * er, cy + 10 * math.sin(t * 6 + i))
        text(img, (cx, cy - rj * 0.5), "?", 190, tuple(th["accent"]))
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1460), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "litre":
        # frame 0: the big number + an empty jar on a scale whose display races, a "?" inside, water bottle for reference
        lt_jar(img, W / 2 + 130, 960, (60, 55, 80), 0.0, t, label="1 litre of ?")
        text(img, (W / 2 + 130, 800), "?", 200, tuple(th["accent"]))
        lt_scale(img, W / 2 + 130, 966, f"{(t * 9.7) % 6:.2f} kg" if int(t * 3) % 2 else "? ? ?", lcd_col=(255, 120, 120))
        lt_jar(img, 210, 960, (70, 130, 230), 1.0, t, w=140, h=210, label="water", swirl=False)
        lt_scale(img, 210, 966, "1.00 kg", lcd_col=(140, 190, 255), w=220)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1300), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "gravity":
        # frame 0: the big number + a person on a scale over a dark unknown surface, the display flickering "????"
        gv_surface(img, "gas", (60, 55, 80), t)
        gv_person(img, W / 2, 1078, 0.6, lcd="? ? ?", lcd_col=(255, 120, 120))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([W / 2 - 250, 430, W / 2 + 250, 560], 24, fill=(14, 22, 18, 230), outline=(255, 120, 120, 200), width=4); img.alpha_composite(lay)
        text(img, (W / 2, 495), f"{int(1000 + 957 * ((t * 7) % 1)):,} kg" if int(t * 3) % 2 else "? ? ?", 96, (255, 120, 120))
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1300), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "weigh":
        # frame 0: the big number + Earth alone on one pan, a "?" on the heavy pan (beam tipped hard)
        cx, cy, L, tilt = W / 2, 760, 380, -0.32
        d = ImageDraw.Draw(img); lx, ly = cx - L * math.cos(tilt), cy + L * math.sin(tilt); rx, ry = cx + L * math.cos(tilt), cy - L * math.sin(tilt)
        d.polygon([(cx, cy), (cx - 60, cy + 470), (cx + 60, cy + 470)], fill=(60, 66, 100)); d.line([(lx, ly), (rx, ry)], fill=(215, 220, 245), width=12)
        for x, y in ((lx, ly), (rx, ry)):
            d.line([(x, y), (x - 120, y + 160)], fill=(170, 175, 200), width=3); d.line([(x, y), (x + 120, y + 160)], fill=(170, 175, 200), width=3)
            d.arc([x - 140, y + 120, x + 140, y + 200], 0, 180, fill=(215, 220, 245), width=8)
        d.text((lx, ly + 90), "?", font=F(200, "Black"), fill=tuple(th["accent"]), anchor="mm")
        R.paste_c(img, R.earth_sprite(40, glow=None), rx, ry + 150)
        text(img, (rx, ry + 250), "Earth", 40, (140, 200, 255), stroke=3)
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1360), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "rocks":
        # frame 0: the big number + Ceres already on screen to scale (as a dark silhouette with a "?"), a 100 km bar for scale
        o = [x for x in ALL_ITEMS if x["rank"] == 1][0]; v = o["vis"]
        spr = rk_rock(v["km"], v["lump"], (60, 55, 70), v.get("seed", 1)); R.paste_c(img, spr.rotate(t * 6, resample=Image.BICUBIC), W / 2, 820)
        d = ImageDraw.Draw(img); d.text((W / 2, 820), "?", font=F(240, "Black"), fill=tuple(th["accent"]), anchor="mm")
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1300), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "probes":
        # frame 0: the big number + the Sun-to-#1 track drawn, a light pulse running along it toward a "?"
        y = 1000; d = ImageDraw.Draw(img)
        d.line([(PR_X0, y), (PR_X1, y)], fill=(60, 70, 110), width=6); R.paste_c(img, R.sun_sprite(9), PR_X0, y)
        px = lerp(PR_X0, PR_X1, (0.25 + t * 0.4) % 1.0)
        R.paste_c(img, R.radial(80, [(0, (255, 255, 255, 255)), (0.4, tuple(th["accent2"]) + (200,)), (1, tuple(th["accent2"]) + (0,))]), px, y)
        d = ImageDraw.Draw(img); d.text((PR_X1 - 10, y - 110), "?", font=F(150, "Black"), fill=tuple(th["accent"]), anchor="mm")
        pr_icon(img, "voyager", PR_X1 - 40, y + 20, 0.5, a=0.5)
        d = ImageDraw.Draw(img); d.text((px, y - 50), "light", font=F(30, "Black"), fill=tuple(th["accent2"]), anchor="mm")
        text(img, (W / 2, 640), "Sun  →  #1", 64, (255, 255, 255))
        text(img, (W / 2, 720), "even at 300,000 km every second", 38, (200, 205, 225), w="Bold")
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1320), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "orbityear":
        # frame 0: the big number + Sedna's long orbit already drawn, the world crawling far out, a "?" on it
        o = [x for x in ALL_ITEMS if x["rank"] == 1][0]; v = o["vis"]
        wx, wy = oy_orbit(img, W / 2, 860, v["a"], v["e"], 0.5 + 0.02 * t, tuple(v["col"]), span=900, ang=v.get("ang", 0.5), trail=False)
        d = ImageDraw.Draw(img); d.text((wx, wy - 90), "?", font=F(130, "Black"), fill=tuple(th["accent"]), anchor="mm")
        text(img, (W / 2, 220), sc.get("big", ""), 136, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1320), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "crater":
        # frame 0: the big number + the #1 crater already open on the ground (eroded rim), a "?" in the middle, a second streak coming in
        img.alpha_composite(cr_ground(), (0, 860 - 450)); cr_crater(img, W / 2, 860, 160, 1.0, 0.5)
        d = ImageDraw.Draw(img); d.text((W / 2, 860), "?", font=F(220, "Black"), fill=tuple(th["accent"]), anchor="mm")
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1360), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "wind":
        # frame 0: the big speed + a hot-Jupiter already streaming at full tilt, the "?" over it
        wind_planet(img, W / 2, 860, 300, (90, 120, 200), 33000, t)
        d = ImageDraw.Draw(img); d.text((W / 2, 860), "?", font=F(220, "Black"), fill=tuple(th["accent"]), anchor="mm")
        text(img, (W / 2, 220), sc.get("big", ""), 126, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 52, (255, 255, 255))
        text(img, (W / 2, 1300), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "spin":
        # frame 0: the big number + a pulsar already sweeping its beams (slowed down) + the "?" over the meter
        spin_obj(img, "pulsar", W / 2, 820, 60, t * 1.8, tuple(th["accent"]))
        text(img, (W / 2, 220), sc.get("big", ""), 140, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 335), sc["top"].upper(), 56, (255, 255, 255))
        text(img, (W / 2, 1300), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "peaks":
        # frame 0: the big height + a "?" mountain already towering over Everest and the airliner line
        pk_ruler(img, th); pk_refs(img, th)
        pk_mountain(img, "shield", 25, (200, 110, 80), 0.97 + 0.03 * math.sin(t * 3))
        d = ImageDraw.Draw(img); d.text((615, pk_y(14)), "?", font=F(200, "Black"), fill=(40, 16, 10), anchor="mm")
        text(img, (W / 2, 200), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 320), sc["top"].upper(), 58, (255, 255, 255))
        text(img, (W / 2, 1380), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "kelvin":
        # frame 0: the big temperature + "colder than empty space" + a frosted "?" nebula sitting below the 2.7 K line
        img.alpha_composite(kv_frost(0.9))
        kv_object(img, {"kind": "nebula", "col": (150, 200, 255)}, W / 2, 760, 230, t, 1.0)
        d = ImageDraw.Draw(img); d.text((W / 2, 760), "?", font=F(200, "Black"), fill=tuple(th["accent"]), anchor="mm")
        kv_ruler(img, th, [], q=True)
        text(img, (W / 2, 210), sc.get("big", ""), 150, tuple(th["accent"]), stroke=3)
        text(img, (W / 2, 330), sc["top"].upper(), 60, (255, 255, 255))
        text(img, (W / 2, 1330), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "glow":
        # frame 0: the big claim + five unnamed stars over a dark horizon, #2 pulsing
        horizon(img, t)
        rng = random.Random(8)
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
            x, y = 180 + i * 180, 640 + 110 * math.sin(i * 1.7)
            f = 10 ** (-0.4 * (o["num"] - 0.03)); r = 14 + 20 * f ** 0.5
            if o["rank"] == 2: r *= 1 + 0.25 * (0.5 + 0.5 * math.sin(t * 5))
            R.paste_c(img, star_sprite(int(r), tuple(o["vis"]["col"])), x, y)
            text(img, (x, y + 70), "?", 54, (200, 205, 230))
        text(img, (W / 2, 210), sc.get("big", ""), 104, tuple(th["accent"]))
        text(img, (W / 2, 315), sc["top"].upper(), 54, (255, 255, 255))
        text(img, (W / 2, 1370), sc["sub"], 46, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "lightyears":
        # frame 0: the big distance + a "?" star at 4.24 ly with light crawling down toward the Sun
        order = sorted(ALL_ITEMS, key=lambda o: o["rank"])
        ly_ruler(img, th, [], pulse=4.24 * (1 - (t * 0.35) % 1))
        y = ly_y(4.24); R.paste_c(img, star_sprite(60, (255, 120, 90)), 760, y)
        d = ImageDraw.Draw(img); d.line([(LY_X, y), (700, y)], fill=(255, 120, 90), width=3)
        d.text((760, y), "?", font=F(90, "Black"), fill=(30, 10, 10), anchor="mm")
        text(img, (W / 2, 200), sc.get("big", ""), 118, tuple(th["accent"]))
        text(img, (W / 2, 300), sc["top"].upper(), 60, (255, 255, 255))
        text(img, (W / 2, 1400), sc["sub"], 50, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "daylight":
        # tiny Earth spinning madly vs the #1 world barely turning: frame 0 already has both + the claim
        ang = -math.pi / 2 + t * 0.12
        d = ImageDraw.Draw(img); orb = DL_R + 95
        for k in range(0, 360, 8): d.arc([DL_CX - orb, 860 - orb, DL_CX + orb, 860 + orb], k, k + 4, fill=(90, 96, 110), width=2)
        R.paste_c(img, R.sun_sprite(16), DL_CX + orb * math.cos(ang), 860 + orb * math.sin(ang))
        day_planet(img, "Mercury", DL_CX, 860, DL_R, (150, 140, 130), ang)
        d = ImageDraw.Draw(img); d.text((DL_CX, 860), "?", font=F(220, "Black"), fill=tuple(th["accent"]), anchor="mm")
        ea = t * 9.0; ex, ey = 190, 1210
        R.paste_c(img, R.earth_sprite(34, glow=None), ex, ey)
        d.arc([ex - 60, ey - 60, ex + 60, ey + 60], math.degrees(ea) % 360, math.degrees(ea) % 360 + 300, fill=(120, 200, 255), width=5)
        d.text((ex + 90, ey - 18), "Earth: 1 day", font=F(34, "Bold"), fill=(120, 200, 255), anchor="lm")
        d.text((ex + 90, ey + 24), "#1: 176 Earth days", font=F(34, "Bold"), fill=tuple(th["accent"]), anchor="lm")
        text(img, (W / 2, 210), "TOP 5", 150, tuple(th["accent"]))
        for i, l in enumerate(wrap(sc["top"].upper(), F(84, "Black"), W - 120)):
            text(img, (W / 2, 340 + i * 96), l, 84, (255, 255, 255))
        text(img, (W / 2, 1400), sc["sub"], 50, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "horizons":
        r1 = 1974 * HZ_PX * (0.97 + 0.03 * math.sin(t * 3)); hy = 905
        bh_disk(img, HZ_CX, hy, r1, t, col=col, acc=acc)
        solar_ref(img, t, labels=False, cy=hy)
        d = ImageDraw.Draw(img); d.text((HZ_CX, hy - 120), "?", font=F(200, "Black"), fill=acc, anchor="mm")
        d.text((HZ_CX + 40, hy + 14), "← our solar system", font=F(30, "Bold"), fill=(255, 210, 120), anchor="lm")
        text(img, (W / 2, 210), "TOP 5", 150, acc)
        for i, l in enumerate(wrap(sc["top"].upper(), F(84, "Black"), W - 120)):
            text(img, (W / 2, 340 + i * 96), l, 84, (255, 255, 255))
        text(img, (W / 2, 1400), sc["sub"], 50, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "thermo":
        thermo(img, TH_MAX * 0.72 * (0.97 + 0.03 * math.sin(t * 4)), th, t)
        planet_glow(img, 700, 860, 200, 4300, t)
        d = ImageDraw.Draw(img); d.text((700, 860), "?", font=F(220, "Black"), fill=(40, 20, 10), anchor="mm")
        text(img, (W / 2, 210), "TOP 5", 150, acc)
        for i, l in enumerate(wrap(sc["top"].upper(), F(84, "Black"), W - 120)):
            text(img, (W / 2, 340 + i * 96), l, 84, (255, 255, 255))
        text(img, (W / 2, 1440), sc["sub"], 50, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "moons":
        order = sorted(ALL_ITEMS, key=lambda o: o["vis"]["km"]); KM1 = order[-1]["vis"]["km"]
        cx, cy = W / 2, 930; R1 = 280
        rm = R1 * MERCURY_KM / KM1
        # Ganymede silhouette "?" pulsing against Mercury outline + slow orbiting lineup
        for i, o in enumerate(order):
            ang = t * 0.6 + i * 2 * math.pi / len(order); r = 70 * o["vis"]["km"] / KM1
            R.paste_c(img, moon_sprite(o["vis"]["moon"], r), cx + 400 * math.cos(ang), cy + 120 * math.sin(ang))
        R.paste_c(img, moon_sprite(order[-1]["vis"]["moon"], R1 * (0.96 + 0.04 * math.sin(t * 3)), dim=True), cx, cy)
        d = ImageDraw.Draw(img); d.ellipse([cx - R1, cy - R1, cx + R1, cy + R1], outline=acc, width=5)
        dashed_circle(d, cx, cy, rm, (235, 235, 245), 4)
        d.text((cx, cy + rm - 40), "Mercury", font=F(32, "Bold"), fill=(230, 230, 240), anchor="mm")
        d.text((cx, cy - R1 - 30), "#1 vs the planet Mercury", font=F(36, "Bold"), fill=acc, anchor="mm")
        d.text((cx, cy), "?", font=F(220, "Black"), fill=acc, anchor="mm")
        text(img, (W / 2, 210), "TOP 5", 150, acc)
        for i, l in enumerate(wrap(sc["top"].upper(), F(84, "Black"), W - 120)):
            text(img, (W / 2, 340 + i * 96), l, 84, (255, 255, 255))
        text(img, (W / 2, 1320), sc["sub"], 54, tuple(th["accent2"]), w="ExtraBold")
        return
    if th.get("hook") == "streaks":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(8)
        for i in range(90):
            y = rng.uniform(560, 1500); sp = rng.uniform(900, 2600); L = rng.uniform(120, 520)
            x = (rng.uniform(0, W + L) + t * sp) % (W + L) - L
            d.line([(x, y), (x + L, y)], fill=col + (int(rng.uniform(60, 200)),), width=rng.choice([2, 3, 5]))
        img.alpha_composite(lay)
        bx = W / 2 + 250 * math.sin(t * 0.8); by = 1150
        R.paste_c(img, R.radial(120, [(0, (255, 255, 255, 255)), (0.3, (200, 240, 255, 200)), (1, (90, 200, 255, 0))]), bx, by)
        a = ease(t / 0.4)
        text(img, (W / 2, 250), "TOP 5", 150, acc, a=a)
        for i, l in enumerate(wrap(sc["top"].upper(), F(84, "Black"), W - 120)):
            text(img, (W / 2, 390 + i * 96), l, 84, (255, 255, 255), a=ease((t - 0.2) / 0.4))
        text(img, (W / 2, 1000), sc["sub"], 50, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.8) / 0.4))
        return
    r = 1400 + 30 * math.sin(t)
    R.paste_c(img, star_sprite(220, col).resize((int(r * 2.8), int(r * 2.8)), Image.BILINEAR), W / 2, H + r - 520 + 60 * (1 - ease(t / 1.2)))
    R.paste_c(img, R.sun_sprite(5), W / 2 + 330, 760)
    d = ImageDraw.Draw(img); d.line([(W / 2 + 330, 740), (W / 2 + 330, 640)], fill=(255, 220, 160), width=3)
    d.text((W / 2 + 330, 610), "our Sun", font=F(36, "Bold"), fill=(255, 230, 190), anchor="mm")
    a = ease(t / 0.4)
    text(img, (W / 2, 250), "TOP 5", 150, acc, a=a)
    for i, l in enumerate(wrap(sc["top"].upper(), F(84, "Black"), W - 120)):
        text(img, (W / 2, 390 + i * 96), l, 84, (255, 255, 255), a=ease((t - 0.2) / 0.4))
    text(img, (W / 2, 1000), sc["sub"], 50, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.8) / 0.4))

def seg_item(img, it, th, t, dur):
    col = tuple(it.get("col", th["star_col"])); acc = tuple(th["accent"]); acc2 = tuple(th["accent2"])
    a = ease(t / 0.35)
    # header: rank badge + name
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([60, 170, 260, 370], 36, fill=acc + (int(235 * a),))
    img.alpha_composite(lay)
    text(img, (160, 272), f"#{it['rank']}", 120, (15, 10, 20), a=a)
    nm = it["name"]; size = 84 if F(84, "Black").getlength(nm) < 740 else 64
    text(img, (300, 240), nm, size, (255, 255, 255), a=a, anchor="lm")
    text(img, (302, 320), it.get("tag", ""), 38, acc2, w="Bold", a=ease((t - 0.3) / 0.4), anchor="lm")
    v = it["vis"]
    if v["type"] == "orbits":
        prog = (t - 0.6) / max(1.0, dur * 0.55)
        orbits(img, v["au"], prog, col, acc, t)
        if prog > 0.98 and v.get("note"):
            text(img, (W / 2, 1300), v["note"], 44, (255, 225, 200), w="ExtraBold", a=ease((prog - 0.98) * 4))
    if v["type"] == "speed":
        speed_lanes(img, it, th, t, dur)
    if v["type"] == "moons":
        moons_vis(img, it, th, t, dur)
    if v["type"] == "thermo":
        thermo_vis(img, it, th, t, dur)
    if v["type"] == "horizons":
        horizons_vis(img, it, th, t, dur)
    if v["type"] == "daylight":
        daylight_vis(img, it, th, t, dur)
    if v["type"] == "lightyears":
        lightyears_vis(img, it, th, t, dur)
    if v["type"] == "glow":
        glow_vis(img, it, th, t, dur)
    if v["type"] == "kelvin":
        kelvin_vis(img, it, th, t, dur)
    if v["type"] == "peaks":
        peaks_vis(img, it, th, t, dur)
    if v["type"] == "spin":
        spin_vis(img, it, th, t, dur)
    if v["type"] == "wind":
        wind_vis(img, it, th, t, dur)
    if v["type"] == "crater":
        crater_vis(img, it, th, t, dur)
    if v["type"] == "orbityear":
        orbityear_vis(img, it, th, t, dur)
    if v["type"] == "probes":
        probes_vis(img, it, th, t, dur)
    if v["type"] == "rocks":
        rocks_vis(img, it, th, t, dur)
    if v["type"] == "weigh":
        weigh_vis(img, it, th, t, dur)
    if v["type"] == "gravity":
        gravity_vis(img, it, th, t, dur)
    if v["type"] == "litre":
        litre_vis(img, it, th, t, dur)
    if v["type"] == "beads":
        beads_vis(img, it, th, t, dur)
    if v["type"] == "tilt":
        tilt_vis(img, it, th, t, dur)
    if v["type"] == "pair":
        pair_vis(img, it, th, t, dur)
    if v["type"] == "swarm":
        swarm_vis(img, it, th, t, dur)
    if v["type"] == "dwarfs":
        dwarfs_vis(img, it, th, t, dur)
    if v["type"] == "pressure":
        pressure_vis(img, it, th, t, dur)
    if v["type"] == "lap":
        lap_vis(img, it, th, t, dur)
    if v["type"] == "storm":
        storm_vis(img, it, th, t, dur)
    if v["type"] == "equator":
        equator_vis(img, it, th, t, dur)
    if v["type"] == "heatlog":
        heatlog_vis(img, it, th, t, dur)
    if v["type"] == "lux":
        lux_vis(img, it, th, t, dur)
    if v["type"] == "magnet":
        magnet_vis(img, it, th, t, dur)
    if v["type"] == "ages":
        ages_vis(img, it, th, t, dur)
    if v["type"] == "web":
        web_vis(img, it, th, t, dur)
    if v["type"] == "rings":
        rings_vis(img, it, th, t, dur)
    if v["type"] == "lake":
        lake_vis(img, it, th, t, dur)
    if v["type"] == "plume":
        plume_vis(img, it, th, t, dur)
    if v["type"] == "nova":
        nova_vis(img, it, th, t, dur)
    if v["type"] == "golfball":
        golfball_vis(img, it, th, t, dur)
    if v["type"] == "lookback":
        lookback_vis(img, it, th, t, dur)
    if v["type"] == "touchdown":
        touchdown_vis(img, it, th, t, dur)
    if v["type"] == "basin":
        basin_vis(img, it, th, t, dur)
    if v["type"] == "eyepiece":
        eyepiece_vis(img, it, th, t, dur)
    if v["type"] == "albedo":
        albedo_vis(img, it, th, t, dur)
    if v["type"] == "squash":
        squash_vis(img, it, th, t, dur)
    if v["type"] == "oval":
        oval_vis(img, it, th, t, dur)
    # number
    p = easeio((t - 0.5) / 1.6)
    num = it["num"]
    if isinstance(num, (int, float)):
        val = num * p; s = f"{val:,.{it.get('dec', 0)}f}" + it.get("suffix", "")
    else: s = num
    text(img, (W / 2, 1395), s, 130, acc, a=ease((t - 0.4) / 0.4))
    text(img, (W / 2, 1472), it["unit"], 40, (235, 235, 245), w="Bold", a=ease((t - 0.6) / 0.4))
    text(img, (W / 2, 1745), "Source: " + it["source"], 28, (150, 160, 190), w="SemiBold", a=ease((t - 0.8) / 0.4))

def seg_outro(img, sc, th, t, dur):
    a = ease(t / 0.5)
    if th.get("outro") == "lake":
        k2 = LK_K * 0.52
        pos = {5: (230, 560), 4: (560, 560), 3: (870, 560), 2: (330, 860), 1: (760, 860)}
        for o in ALL_ITEMS:
            vv = o["vis"]; cx, cy = pos[o["rank"]]
            lk_water(img, lk_poly(o["num"], vv.get("stretch", 1.0), vv["seed"], k=k2, cx=cx, cy=cy, rot=vv.get("rot", 0.0)), vv["world"], t, 1.0, a)
            text(img, (cx, cy), f"#{o['rank']}", 40, (255, 255, 255), a=a, stroke=4)
        text(img, (W / 2, 420), th.get("outro_note", ""), 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1100), "same scale · blue = Earth · orange = Titan", 32, (210, 215, 235), w="Bold", a=a, stroke=3)
        text(img, (W / 2, 1250), "WHICH WORLD", 84, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1345), "IS NEXT?", 84, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1460), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "lookback":
        lb_sky(img, a, person=False)
        its = sorted(ALL_ITEMS, key=lambda o: -o["rank"])
        for k2, o in enumerate(its):
            x = 170 + k2 * 185; y = 640 + (60 if k2 % 2 else -40); q = ease((t - 0.2 - k2 * 0.15) / 0.5)
            R.paste_c(img, lb_object(o["vis"]["kind"], 80, tuple(o["vis"]["col"]), o["vis"].get("tilt", 0.0)), x, y, q * a)
            text(img, (x, y + 95), o["short"], 24, (235, 235, 245), w="ExtraBold", stroke=3, a=q * a)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 36, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        lb_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1180)
        text(img, (W / 2, 1310), "WHAT SHOULD WE", 70, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1390), "LOOK FOR NEXT?", 70, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1475), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "basin":
        basin_outro(img, sc, th, t, dur); return
    if th.get("outro") == "eyepiece":
        eyepiece_outro(img, sc, th, t, dur); return
    if th.get("outro") == "albedo":
        albedo_outro(img, sc, th, t, dur); return
    if th.get("outro") == "squash":
        squash_outro(img, sc, th, t, dur); return
    if th.get("outro") == "oval":
        oval_outro(img, sc, th, t, dur); return
    if th.get("outro") == "touchdown":
        its = sorted(ALL_ITEMS, key=lambda o: -o["rank"])
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 410, W - 60, 1060], 30, fill=(8, 12, 26, int(205 * a))); img.alpha_composite(lay)
        for k2, o in enumerate(its):
            x = 170 + k2 * 185; y = 700 + (70 if k2 % 2 else -40); q = ease((t - 0.2 - k2 * 0.15) / 0.5); vv = o["vis"]
            R.paste_c(img, td_rock(vv["shape"], 150, tuple(vv["col"]), vv.get("seed", 40)), x, y, q * a)
            text(img, (x, y + 95), o["short"], 26, (235, 235, 245), w="ExtraBold", stroke=3, a=q * a)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 34, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        td_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1180)
        text(img, (W / 2, 1310), "WHERE SHOULD WE", 70, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1390), "LAND NEXT?", 70, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1475), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "golfball":
        its = sorted(ALL_ITEMS, key=lambda o: -o["rank"])
        for k2, o in enumerate(its):
            x = 160 + k2 * 190; q = ease((t - 0.2 - k2 * 0.15) / 0.5)
            R.paste_c(img, gb_ball(62, tuple(o["vis"]["col"]), glow=o["vis"].get("glow", False)), x, 700, q * a)
            text(img, (x, 800), o["short"], 26, (235, 235, 245), w="ExtraBold", stroke=3, a=q * a)
            text(img, (x, 845), gb_fmt(o["vis"]["rho"] * GB_V), 26, tuple(th["accent"]), w="Black", stroke=3, a=q * a)
        if th.get("outro_note"): text(img, (W / 2, 520), th["outro_note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        gb_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1060)
        text(img, (W / 2, 1290), "WHAT SHOULD WE", 70, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1370), "WEIGH NEXT?", 70, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1460), "SUBSCRIBE to Cosmic Scale", 44, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "nova":
        # the five on the same brightness bar + their stars side by side
        R.paste_c(img, nv_sky(0.0), (NV_BOX[0] + NV_BOX[2]) / 2, (NV_BOX[1] + NV_BOX[3]) / 2, a)
        its = sorted(ALL_ITEMS, key=lambda o: -o["rank"])
        for k2, o in enumerate(its):
            x = 210 + k2 * 165; q = ease((t - 0.2 - k2 * 0.15) / 0.6)
            nv_star(img, x, 700, o["vis"]["mag"], tuple(o["vis"].get("col", (255, 250, 235))), q=q, a=a, spikes=False, t=t)
            text(img, (x, 880), o["short"], 28, (235, 235, 245), w="ExtraBold", stroke=3, a=a)
        nv_ground(img, "dome", a=a)
        nv_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1215)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 38, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1360), "WHICH ONE WOULD YOU", 62, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1430), "WANT TO SEE?", 62, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1495), "SUBSCRIBE to Cosmic Scale", 40, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "plume":
        # the five plumes as bars on the same log axis
        pl_panel(img, "earth", dark=True, a=a); pl_axis(img, a=a, refs=False)
        its = sorted(ALL_ITEMS, key=lambda o: -o["rank"]); d = ImageDraw.Draw(img)
        for k2, o in enumerate(its):
            x = 300 + k2 * 150; q = ease((t - 0.2 - k2 * 0.15) / 0.6); y = pl_y(10 ** (math.log10(o["vis"]["km"]) * q))
            d.rounded_rectangle([x - 40, y, x + 40, PL_G], 10, fill=tuple(o["vis"]["col"]))
            d.text((x, PL_G + 30), o["short"], font=F(24, "ExtraBold"), fill=(235, 235, 245), anchor="mm")
            if q > 0.9: d.text((x, y - 24), o["label"], font=F(24, "Black"), fill=tuple(th["accent"]), anchor="mm")
        if th.get("outro_note"): text(img, (W / 2, 1185), th["outro_note"], 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1290), "WHICH PLUME IS NEXT?", 76, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1400), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "rings":
        rn_disk(img, {"r0": 0.2, "r1": 1.0, "rp": 0.0, "col": tuple(th["accent"]), "kind": "many", "unseen": True,
                      "gaps": [(0.38, 0.44), (0.62, 0.66), (0.8, 0.83)]}, 1.0, t, a=a * 0.6, dark=True)
        rn_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1010, stacked=True)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1250), "WHICH RING", 84, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1345), "IS NEXT?", 84, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1460), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "web":
        wb_panel(img, t, dark=True, a=a * 0.8)
        wb_bar(img, th, ALL_ITEMS, cur=None, a=a, y=890, stacked=True)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1250), "WHICH ONE", 84, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1345), "IS REAL?", 84, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1460), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "ages":
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: -o["rank"])):
            vv = o["vis"]; x = 130 + i * 205; y = 760
            ag_object(img, vv["kind"], x, y, 0.22 if vv["kind"] != "cmb" else 0.24, t, a)
            text(img, (x, 880), o["short"], 30, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
            text(img, (x, 920), o.get("tiny", ""), 28, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
        ag_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1060)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1250), "WHAT SHOULD WE", 80, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1340), "DATE NEXT?", 72, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1450), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "magnet":
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: -o["rank"])):
            vv = o["vis"]; x = 130 + i * 205; y = 760; rr = 30 + 6 * math.log10(max(1, vv["m"]))
            mg_lines(img, x, y, rr, 1, vv.get("tilt", 0), tuple(th["accent"]), t, a * 0.7)
            eq_planet(img, vv["kind"], tuple(vv["col"]), x, y, rr, a)
            text(img, (x, 880), o["short"], 32, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
            text(img, (x, 923), o.get("tiny", ""), 28, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
        mg_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1060, labels=False)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1240), "WHICH PLANET SHOULD", 80, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1330), "WE MEASURE NEXT?", 64, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1450), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "lux":
        # the five icons in a row above the brightness bar
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: -o["rank"])):
            vv = o["vis"]; x = 130 + i * 205; y = 760
            if vv["kind"] == "moon": R.paste_c(img, R.moon8(48, light=(0, 0)), x, y, a)
            elif vv["kind"] == "sun": R.paste_c(img, R.sun_sprite(52), x, y, a)
            elif vv["kind"] == "iss": lx_iss(img, x, y, 0.42, a)
            else: lx_glow(img, x, y, vv["f"], tuple(vv["col"]), a)
            text(img, (x, 860), o["short"], 32, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
            text(img, (x, 903), o.get("tiny", ""), 28, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
        lx_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1060, labels=False)
        if th.get("outro_note"): text(img, (W / 2, 470), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1240), "WHAT SHOULD WE", 88, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1330), "MEASURE NEXT?", 64, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1450), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "heatlog":
        # the five places as icons on the heat bar, the core as a dashed ghost
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
            vv = o["vis"]; x = 130 + (4 - i) * 205
            hl_place(img, vv["kind"], x, 760, 62 if vv["kind"] != "corona" else 44, t, a) if vv["kind"] != "mercury" else R.paste_c(img, R.planet_sprite(62, (150, 146, 142), light=(-1, -0.1)), x, 760, a)
            text(img, (x, 875), o["short"], 32, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
            text(img, (x, 918), f"{o['num']:,}{o['suffix']}".replace("2,000,000", "2M"), 30, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
        hl_bar(img, th, ALL_ITEMS, cur=None, a=a, y=1060, labels=False)
        text(img, (W / 2, 440), "Sun's core: ~15,000,000 °C", 50, (190, 210, 255), a=ease((t - 0.3) / 0.5), stroke=3)
        text(img, (W / 2, 500), "calculated, never measured", 36, (200, 205, 225), w="Bold", a=ease((t - 0.5) / 0.5), stroke=3)
        text(img, (W / 2, 1240), "WHERE SHOULD WE", 84, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1330), "TAKE THE TEMPERATURE NEXT?", 54, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1450), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "equator":
        # all five spinning side by side, same square-root scale, each with its km/h
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
            vv = o["vis"]; x = 130 + i * 205; r = eq_r(vv["km_r"]) * 0.36
            eq_planet(img, vv["kind"], tuple(vv["col"]), x, 760, r, a)
            eq_runner(img, x, 760, r, vv["kmh"], t + i, tuple(th["accent"]), a, trail=False)
            text(img, (x, 900), o["short"], 32, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
            text(img, (x, 945), f"{vv['kmh']:,}", 34, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
        text(img, (W / 2, 1000), "km/h at the equator", 32, (200, 205, 225), w="Bold", a=a, stroke=3)
        if th.get("outro_note"): text(img, (W / 2, 450), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1230), "WHICH PLANET", 92, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1320), "SHOULD WE SPIN NEXT?", 60, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1450), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "lap":
        # all five lapping at once, each labelled with its speed in km/h
        lp_sun(img, a)
        for o in sorted(ALL_ITEMS, key=lambda o: o["rank"]):
            vv = o["vis"]; lp_orbit(img, vv["au"], tuple(vv["col"]), a)
            lp_runner(img, vv["au"], vv["kms"], t + 1.0, tuple(vv["col"]), 15, a=a, ph=vv.get("ph", 0))
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
            vv = o["vis"]; y = 1050 + i * 0 
            x = 130 + i * 205
            text(img, (x, 1065), o["short"], 32, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
            text(img, (x, 1110), f"{vv['kms'] * 3600:,.0f}", 32, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
        if th.get("outro_note"): text(img, (W / 2, 430), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1160), "km/h around the Sun", 32, (200, 205, 225), w="Bold", a=a, stroke=3)
        text(img, (W / 2, 1260), "WHAT SHOULD WE", 88, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1350), "CLOCK NEXT?", 64, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1460), "SUBSCRIBE to Cosmic Scale", 52, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "swarm":
        y = sw_waffle(img, th, ALL_ITEMS, t, a)
        others = sum(o["vis"]["n"] for o in ALL_ITEMS if o["rank"] != 1) + 1
        text(img, (W / 2, y + 40), f"all the other planets combined: {others}", 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.8) / 0.5), stroke=3)
        text(img, (W / 2, 1230), "WHICH PLANET", 92, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1320), "SHOULD WE MEASURE NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1450), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "pair":
        # all five pairs in a row: every planet drawn the same size, moons to scale with their own planet
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
            x = 120 + i * 210; vv = o["vis"]; rp = 52
            R.paste_c(img, pa_body(vv["kind"] if vv["kind"] != "ringed" else "gas", rp, tuple(vv["col"])), x - 22, 620, a)
            rm = rp * vv["ratio"]; R.paste_c(img, pa_body(vv.get("mkind", "rock"), max(3, rm), tuple(vv.get("mcol", (190, 185, 180)))), x + rp - 18 + rm, 620 - rp * 0.7, a)
            text(img, (x, 470), f"#{o['rank']}", 40, tuple(th["accent"]), a=a, stroke=3)
            text(img, (x, 740), f"{vv['ratio'] * 100:.0f}%" if vv["ratio"] > 0.1 else f"{vv['ratio'] * 100:.1f}%", 40, (255, 255, 255), a=a, stroke=3)
            text(img, (x, 785), vv.get("mname", ""), 28, tuple(vv.get("mcol", th["accent"])), w="ExtraBold", a=a, stroke=3)
        if th.get("outro_note"): text(img, (W / 2, 940), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a, stroke=3)
        text(img, (W / 2, 1080), "WHICH MOON", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1170), "SHOULD WE MEASURE NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1340), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1430), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "storm":
        its = sorted(ALL_ITEMS, key=lambda o: -o["rank"])
        for i, o in enumerate(its):
            x = 130 + i * 205; dpx = 40 + 26 * (math.log10(o["vis"]["km"]) - 3) * 3
            st_draw(img, o["vis"]["kind"] if o["vis"]["kind"] != "band" else "spiral", tuple(o["vis"]["col"]), x, 640, dpx, t + i, a)
            text(img, (x, 470), f"#{o['rank']}", 44, tuple(th["accent"]), a=a, stroke=3)
            text(img, (x, 800), o.get("short", o["name"]), 30, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
        st_bar(img, th, ALL_ITEMS, cur=None, y=950, a=a)
        if th.get("outro_note"): text(img, (W / 2, 400), th["outro_note"], 40, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1150), "WHICH STORM", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1240), "SHOULD WE MEASURE NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1400), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "pressure":
        # all five needles on one dial, each in its world's colour, labelled
        pg_dial(img, th, a)
        for o in sorted(ALL_ITEMS, key=lambda o: -o["rank"]):
            an = pg_ang(o["vis"]["bar"]); pg_needle(img, an, tuple(o["vis"]["col"]), a, w=10, hub=False)
            lx, ly = PG_C[0] + (PG_R + 70) * math.cos(an), PG_C[1] + (PG_R + 70) * math.sin(an) + {2: 26, 3: -26}.get(o["rank"], 0)
            text(img, (lx, ly), o["name"], 34, tuple(o["vis"]["col"]), w="ExtraBold", a=a, stroke=3)
        pg_needle(img, pg_ang(1e-9), (0, 0, 0), 0.0)
        if th.get("outro_note"): text(img, (W / 2, 430), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1180), "WHICH SKY", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1270), "SHOULD WE MEASURE NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1420), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "dwarfs":
        # all five to scale in a row, largest first, with the Moon's outline for reference
        x = 40; rm = 3474.8 / 2 * 0.058
        d = ImageDraw.Draw(img); d.ellipse([x, 640 - rm, x + 2 * rm, 640 + rm], outline=(200, 205, 230), width=3)
        text(img, (x + rm, 640 + rm + 40), "Moon", 28, (200, 205, 230), w="ExtraBold", a=a, stroke=3); x += 2 * rm + 26
        for o in sorted(ALL_ITEMS, key=lambda o: o["rank"]):
            vv = o["vis"]; r_ = vv["km"] / 2 * 0.058; R.paste_c(img, dw_body(vv["kind"], r_, t * 1.6), x + r_, 640, a)
            text(img, (x + r_, 640 + 140), f"#{o['rank']}", 36, tuple(th["accent"]), a=a, stroke=3)
            x += 2 * r_ + (26 if vv["kind"] != "haumea" else 48)
        if th.get("outro_note"): text(img, (W / 2, 900), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.4) / 0.5), stroke=3)
        text(img, (W / 2, 1060), "WHICH WORLD", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1150), "SHOULD WE VISIT NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1330), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1420), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "tilt":
        # all five in a row, each tilted by its own obliquity, + Earth for reference
        row = sorted(ALL_ITEMS, key=lambda o: o["rank"])
        d = ImageDraw.Draw(img); d.line([(40, 640), (W - 40, 640)], fill=(150, 160, 200), width=2)
        for i, o in enumerate(row):
            x = 130 + i * 205; vv = o["vis"]
            tl_planet(img, vv["kind"], tuple(vv["col"]), x, 640, 62, vv["deg"], t * 0.4, a, retro=vv.get("retro", False))
            text(img, (x, 470), f"#{o['rank']}", 40, tuple(th["accent"]), a=a, stroke=3)
            text(img, (x, 810), f"{vv['deg']:.0f}°", 40, (255, 255, 255), a=a, stroke=3)
            text(img, (x, 855), o["name"], 28, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
        if th.get("outro_note"): text(img, (W / 2, 975), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a, stroke=3)
        text(img, (W / 2, 1100), "WHICH PLANET", 92, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1190), "SHOULD WE MEASURE NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1360), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1450), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "beads":
        # all five side by side at one smaller common scale, biggest first
        k = 0.2 * BD_K; x = 150; cy = 680
        for o in sorted(ALL_ITEMS, key=lambda o: o["rank"]):
            vv = o["vis"]; r = vv["km"] / 2 * k
            if vv["kind"] == "ringed": x += 0.85 * r
            bd_planet(img, vv["kind"], vv["col"], x + r, cy, r, a)
            text(img, (x + r, cy + max(r, 30) + 40), f"#{o['rank']}", 38, tuple(th["accent"]), a=a, stroke=3)
            x += 2 * r + (60 if vv["kind"] == "ringed" else 44)
        if th.get("outro_note"): text(img, (W / 2, 1000), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a, stroke=3)
        text(img, (W / 2, 1130), "WHICH WORLD", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1225), "SHOULD WE MEASURE NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1400), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "litre":
        # five small jars side by side, each on its own scale, + Saturn's jar floating in a water tank
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
            x = 140 + i * 200; vv = o["vis"]
            lt_jar(img, x, 760, vv["col"], 1.0, t, w=130, h=180, a=a, label=None)
            lt_scale(img, x, 766, f"{vv['kgl']:.1f} kg", w=190, a=a)
            text(img, (x, 470), f"#{o['rank']}", 40, tuple(vv["col"]), a=a, stroke=3)
            text(img, (x, 515), o["name"], 30, tuple(vv["col"]), w="ExtraBold", a=a, stroke=3)
        if th.get("outro_note"): text(img, (W / 2, 960), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a, stroke=3)
        text(img, (W / 2, 1080), "WHAT SHOULD WE", 86, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1165), "WEIGH NEXT?", 70, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1340), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1430), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "gravity":
        gv_ruler(img, th, ALL_ITEMS, cur=None, y=640)
        if th.get("outro_note"): text(img, (W / 2, 820), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 980), "WHERE SHOULD WE", 86, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1070), "WEIGH YOU NEXT?", 70, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1300), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1390), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "weigh":
        wg_ruler(img, th, ALL_ITEMS, cur=None, y=640)
        if th.get("outro_note"): text(img, (W / 2, 850), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 990), "WHAT SHOULD WE", 90, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1080), "WEIGH NEXT?", 70, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1310), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1400), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "rocks":
        # all five side by side at one scale (0.45 px/km), biggest first, plus the Moon's edge for scale
        x = 70; k3 = 0.45; d = ImageDraw.Draw(img)
        for o in sorted(ALL_ITEMS, key=lambda o: o["rank"]):
            v = o["vis"]; w = v["km"] * k3; spr = rk_rock(v["km"], v["lump"], tuple(v["col"]), v.get("seed", 1), v.get("spot", False))
            sm = spr.resize((max(4, int(spr.width * k3 / RK_K)), max(4, int(spr.height * k3 / RK_K))))
            cx_ = x + w / 2 if o["rank"] == 1 else None
            if o["rank"] == 1: R.paste_c(img, sm, 70 + w / 2, 600)
            else:
                col_i = o["rank"] - 2; xx = 70 + 939 * k3 + 30 + (col_i % 2) * 250; yy = 470 + (col_i // 2) * 270
                R.paste_c(img, sm, xx + v["km"] * k3 / 2, yy + 20)
                d = ImageDraw.Draw(img); d.text((xx + v["km"] * k3 / 2, yy + 20 + v["km"] * k3 / 2 + 26), f"#{o['rank']}", font=F(30, "Black"), fill=tuple(v["col"]), anchor="mm")
        d = ImageDraw.Draw(img); d.text((70 + 939 * k3 / 2, 600 + 939 * k3 / 2 + 30), "#1", font=F(34, "Black"), fill=tuple(th["accent"]), anchor="mm")
        if th.get("outro_note"): text(img, (W / 2, 1010), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 1180), "WHICH ROCK", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1275), "SHOULD WE VISIT NEXT?", 58, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1440), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "probes":
        pr_track(img, th, ALL_ITEMS, cur=None, y=760)
        for o in ALL_ITEMS:
            v = o["vis"]; x = pr_x(v["au"]); d = ImageDraw.Draw(img)
            d.text((x, 640 - {5: 0, 4: 0, 3: 0, 2: 60, 1: 0}.get(o["rank"], 0)), f"#{o['rank']}", font=F(34, "Black"), fill=tuple(v["col"]), anchor="mm")
        if th.get("outro_note"): text(img, (W / 2, 1060), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 1200), "WHERE SHOULD WE", 84, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1290), "SEND ONE NEXT?", 70, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1440), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "orbityear":
        # all five orbits at ONE common scale around the same Sun: four small rings and Sedna's long needle
        k1 = 980 / (506.0 * 1.85)
        for o in sorted(ALL_ITEMS, key=lambda o: o["rank"]):
            v = o["vis"]
            oy_orbit(img, 95, 600, v["a"], v["e"], (0.3 + t * 0.03) % 1.0, tuple(v["col"]), k=k1, ang=math.pi + 0.12 if o["rank"] == 1 else v.get("ang", 0.5),
                     earth=False, trail=False, at_sun=True)
        text(img, (W / 2, 400), "all five, same scale", 34, (200, 205, 225), w="Bold")
        oy_ruler(img, th, ALL_ITEMS, cur=None, y=860)
        if th.get("outro_note"): text(img, (W / 2, 1100), th["outro_note"], 42, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 1230), "WHICH WORLD", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1320), "SHOULD WE PUT NEXT?", 58, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1460), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "crater":
        img.alpha_composite(cr_ground(), (0, 700 - 450))
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["rank"])):
            km = o["vis"]["km"]; r = km / 2 * CR_K; d = ImageDraw.Draw(img)
            d.ellipse([W / 2 - r, 700 - r * 0.92, W / 2 + r, 700 + r * 0.92], outline=tuple(o["vis"].get("ring", th["accent"])), width=5)
            ang = math.radians([-90, -35, 10, 180, 125][i]); lx, ly = W / 2 + (r + 16) * math.cos(ang), 700 + (r * 0.92 + 16) * math.sin(ang)
            anc = "mm" if abs(math.cos(ang)) < 0.3 else ("lm" if math.cos(ang) > 0 else "rm")
            d.text((lx, ly - (14 if i == 0 else 0)), o["short"], font=F(32, "ExtraBold"), fill=tuple(o["vis"].get("ring", th["accent"])), anchor=anc, stroke_width=4, stroke_fill=(0, 0, 0))
        if th.get("outro_note"): text(img, (W / 2, 1130), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 1240), "WHICH CRATER", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1330), "SHOULD WE PUT NEXT?", 58, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1460), "SUBSCRIBE to Cosmic Scale", 56, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        return
    if th.get("outro") == "wind":
        wind_meter(img, th, ALL_ITEMS, cur=None, y=640)
        if th.get("outro_note"): text(img, (W / 2, 850), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 980), "WHICH WORLD", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1070), "SHOULD WE PUT NEXT?", 58, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1310), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1400), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "spin":
        spin_meter(img, th, ALL_ITEMS, cur=None, y=640)
        if th.get("outro_note"): text(img, (W / 2, 820), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 960), "WHICH OBJECT", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1050), "SHOULD WE PUT NEXT?", 58, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1310), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1400), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "peaks":
        pk_ruler(img, th); pk_refs(img, th)
        order = sorted(ALL_ITEMS, key=lambda o: -o["rank"]); n = len(order); span = (940 - 190) / n
        for i, o in enumerate(order):
            x0 = 190 + i * span; v = o["vis"]
            pk_mountain(img, v["kind"], v["km"], tuple(v["col"]), ease((t - i * 0.12) / 0.6), x0=x0, x1=x0 + span - 14)
            text(img, (x0 + span / 2, pk_y(v["km"]) - 34), f'{v["km"]:g}', 34, (255, 255, 255), w="Black")
        text(img, (W / 2, 360), "WHICH MOUNTAIN", 84, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 445), "SHOULD WE PUT NEXT?", 56, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1390), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1480), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "kelvin":
        img.alpha_composite(kv_frost(0.6))
        kv_ruler(img, th, sorted(ALL_ITEMS, key=lambda o: -o["rank"]), y=560)
        if th.get("outro_note"): text(img, (W / 2, 780), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 950), "WHICH PLACE", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1040), "SHOULD WE PUT NEXT?", 58, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1300), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1390), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "glow":
        horizon(img, t)
        lum_meter(img, th, ALL_ITEMS, cur=None, y=640)
        if th.get("outro_note"): text(img, (W / 2, 820), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2, 960), "WHICH STAR", 96, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2, 1050), "SHOULD WE PUT NEXT?", 58, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2, 1330), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1420), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "lightyears":
        ly_ruler(img, th, sorted(ALL_ITEMS, key=lambda o: -o["rank"]), pulse=4.24 * (1 - (t * 0.35) % 1), labels=False)
        if th.get("outro_note"): text(img, (W / 2 + 120, 640), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=a)
        text(img, (W / 2 + 120, 860), "WHICH STAR", 90, (255, 255, 255), a=ease((t - 0.3) / 0.5))
        text(img, (W / 2 + 120, 960), "SHOULD WE PUT NEXT?", 54, tuple(th["accent"]), a=ease((t - 0.5) / 0.5))
        text(img, (W / 2 + 120, 1180), "SUBSCRIBE", 100, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2 + 120, 1270), "to Cosmic Scale", 50, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "daylight":
        order = sorted(ALL_ITEMS, key=lambda o: o["vis"]["days"])
        d = ImageDraw.Draw(img); x0, x1 = 110, W - 110
        for i, o in enumerate(order):
            y = 420 + i * 120; p = ease((t - i * 0.15) / 0.6); x = lerp(x0, x1, o["vis"]["days"] / DL_MAX * p)
            d.rounded_rectangle([x0, y - 26, max(x0 + 52, x), y + 26], 26, fill=tuple(o["vis"]["col"]))
            d.text((x0 + 16, y - 52), o["short"], font=F(32, "ExtraBold"), fill=(230, 232, 238), anchor="lm")
            d.text((x1, y - 52), f'{o["vis"]["days"]:g} days', font=F(32, "ExtraBold"), fill=tuple(th["accent"]), anchor="rm")
        if th.get("outro_note"): text(img, (W / 2, 1060), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.6) / 0.5))
        text(img, (W / 2, 1220), "SUBSCRIBE", 110, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1320), "to Cosmic Scale", 56, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "horizons":
        d = ImageDraw.Draw(img)
        for i, o in enumerate(sorted(ALL_ITEMS, key=lambda o: o["vis"]["au"])):
            r = o["vis"]["au"] * HZ_PX * 0.62 * ease((t - i * 0.15) / 0.5)
            if r > 2: d.ellipse([W / 2 - r, 640 - r, W / 2 + r, 640 + r], outline=mix((120, 90, 200), tuple(th["accent"]), i / 4), width=5)
        d.ellipse([W / 2 - 4, 636, W / 2 + 4, 644], fill=(255, 200, 90))
        if th.get("outro_note"): text(img, (W / 2, 960), th["outro_note"], 44, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 0.6) / 0.5))
        text(img, (W / 2, 1180), "SUBSCRIBE", 110, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
        text(img, (W / 2, 1280), "to Cosmic Scale", 56, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))
        return
    if th.get("outro") == "moons":
        order = sorted(ALL_ITEMS, key=lambda o: o["vis"]["km"]); tot = sum(o["vis"]["km"] for o in order)
        s = (W - 140) / tot; x = 70; ex = 12742 * s
        R.paste_c(img, R.earth_sprite(int(ex / 2), glow=None), W / 2, 470, a)
        text(img, (W / 2, 470 - ex / 2 - 36), "Earth", 40, (200, 225, 255), w="Bold", a=a)
        p = ease((t - 0.5) / 1.2)
        for o in order:
            r = o["vis"]["km"] * s / 2
            R.paste_c(img, moon_sprite(o["vis"]["moon"], r), lerp(W / 2, x + r, p), 880, ease((t - 0.3) / 0.5)); x += 2 * r
        if th.get("outro_note"): text(img, (W / 2, 1040), th["outro_note"], 46, tuple(th["accent2"]), w="ExtraBold", a=ease((t - 1.4) / 0.5))
    elif th.get("outro_note"):
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        xe = lerp(-100, W + 100, (t * 0.9) % 1.0)
        d.line([(0, 700), (W, 700)], fill=(255, 240, 160, int(90 * a)), width=3)
        for k in range(14): d.ellipse([xe - 40 * k - 12, 688, xe - 40 * k + 12, 712], fill=(255, 245, 190, int(230 * (1 - k / 14) * a)))
        img.alpha_composite(lay)
        text(img, (W / 2, 790), th["outro_note"], 48, (255, 240, 170), w="ExtraBold", a=a)
    else:
        R.paste_c(img, R.sun_sprite(4), W / 2, 700, a)
        d = ImageDraw.Draw(img); d.ellipse([W / 2 - 40, 660, W / 2 + 40, 740], outline=(255, 220, 160), width=3)
        text(img, (W / 2, 800), "our Sun, on the same scale", 44, (255, 230, 190), w="Bold", a=a)
    if th.get("outro") != "moons": R.paste_c(img, R.logo_img(220), W / 2, 1080, ease((t - 0.6) / 0.5))
    text(img, (W / 2, 1260), "SUBSCRIBE", 110, tuple(th["accent"]), a=ease((t - 0.8) / 0.5))
    text(img, (W / 2, 1360), "to Cosmic Scale", 56, (255, 255, 255), w="ExtraBold", a=ease((t - 1.0) / 0.5))

def chrome(img, th, gt, total):
    d = ImageDraw.Draw(img)
    d.text((W / 2, 92), th.get("bar", "TOP 5"), font=F(34, "ExtraBold"), fill=(220, 225, 240), anchor="mm")
    d.rectangle([0, 0, int(W * gt / total), 10], fill=tuple(th["accent"]))
    d.text((W / 2, 1690), HANDLE, font=F(34, "Bold"), fill=R.CYAN, anchor="mm")

def build(m):
    ALL_ITEMS[:] = m.ITEMS
    segs = [("hook", m.HOOK)] + [("item", it) for it in sorted(m.ITEMS, key=lambda x: -x["rank"])] + [("outro", m.OUTRO)]
    return segs

def tts(segs, outdir, voice):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(R.HERE, "models/kokoro.onnx"), os.path.join(R.HERE, "models/voices.bin"))
    durs, chunks = [], []
    speed = float(os.environ.get("SPEED", "1.05"))
    for i, (_, s) in enumerate(segs):
        cache = os.path.join(outdir, f"seg_{i:02d}.wav"); key = f"{voice}|{speed}|{s['say']}"
        if os.path.exists(cache) and open(cache + ".txt").read() == key: a, sr = sf.read(cache, dtype="float32")
        else:
            a, sr = k.create(s["say"], voice=voice, speed=speed, lang="en-us"); sf.write(cache, a, sr); open(cache + ".txt", "w").write(key)
        a = np.concatenate([np.zeros(int(sr * 0.1)), a, np.zeros(int(sr * 0.35))]).astype(np.float32)
        chunks.append(a); durs.append(len(a) / sr)
    audio = np.concatenate(chunks); audio = audio / max(1e-6, np.abs(audio).max()) * 0.89
    tt = np.arange(len(audio)) / sr
    pulse = (np.sin(2 * np.pi * 49 * tt) * 0.5 + np.sin(2 * np.pi * 73.5 * tt) * 0.3) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.5 * tt) ** 2) * 0.04
    audio = (audio + pulse).astype(np.float32); audio /= max(1.0, np.abs(audio).max() / 0.95)
    sf.write(os.path.join(outdir, "voice.wav"), audio, sr)
    return durs

def frame(segs, durs, th, gt, chunks):
    total = sum(durs); acc = 0
    for (kind, s), d in zip(segs, durs):
        if gt < acc + d: break
        acc += d
    t = gt - acc
    img = bg(gt, th)
    {"hook": seg_hook, "item": seg_item, "outro": seg_outro}[kind](img, s, th, t, d)
    chrome(img, th, gt, total)
    draw_caption(img, chunks, gt)
    if t < 0.2 and gt > 0.5: img = Image.blend(bg(gt, th), img, ease(t / 0.2))
    return img

def main():
    m = load(sys.argv[1]); outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
    th = m.THEME; segs = build(m)
    if "--preview" in sys.argv:
        durs = [10.0] * len(segs); chunks = []
        for i in range(len(segs)):
            for k, tt in enumerate((2.0, 8.5)):
                frame(segs, durs, th, i * 10 + tt, chunks).convert("RGB").save(os.path.join(outdir, f"prev_{i:02d}_{k}.jpg"), quality=80)
        print("preview ok"); return
    durs = tts(segs, outdir, os.environ.get("VOICE", "af_heart"))
    json.dump(durs, open(os.path.join(outdir, "durs.json"), "w"))
    total = sum(durs); print("total", round(total, 1), "s")
    chunks = []; acc = 0
    for (_, s), d in zip(segs, durs): chunks += caption_chunks(s["say"], acc, d); acc += d
    out = os.path.join(outdir, "ranking.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", os.path.join(outdir, "voice.wav"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(total * FPS)):
        p.stdin.write(frame(segs, durs, th, f / FPS, chunks).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print("ok", out)

if __name__ == "__main__":
    main()
