"""Cosmic Scale — "Scale Shorts" (vertical nativo 1080x1920 30fps): UMA comparação de escala ("X inside Y", "small vs giant"), 30–50 s.
Uso: python3 -I scale_short.py scaleNN_algo.py out/scaleNN [--preview]
Roteiro: TITLE, THEME {accent, accent2, tint}, BIG {num, top, sub} (número grande já no frame 0), BEATS [{say, vis{...}}], SOURCES.
- O 1º beat é o gancho (≤ 2 s falado); o último termina com uma pergunta e emenda no 1º (loop): o frame final repete a composição do frame 0.
- Sem fade no início; legenda grande queimada (3 palavras por bloco); narração Kokoro af_heart.
Visuais (vis.type):
  "pyramids": o Sol converte 4,26 milhões de t/s em luz = 1 Grande Pirâmide a cada 1,39 s; vis.mode = hook/tail | emc | clock | day | earths (scale51).
  "drift": a Lua se afasta 3,8 cm/ano; laser no espelho da Apollo 11, unha x Lua, régua 2,18 m desde 1969, razão 1 em 176 milhões (scale48).
  "ownwidth": a Terra anda a própria largura a cada 7 min 8 s (29,78 km/s); cronômetro acelerado; vis.mode = hook (Terra + 4 fantasmas
             a uma largura de distância) | clock (desliza 12.742 km, 0 -> 7:08) | moon (régua de 30 Terras até a Lua, 3 h 35 min) | sun
             (atravessa o diâmetro do Sol, 109 Terras, ~13 h) | tail (sun, depois o gancho = loop) (scale29).
  "gap"    : Terra no topo e Lua embaixo EM ESCALA; os planetas caem e empilham no vão (vis.add = nomes que entram neste beat,
             vis.moon = "apogee" | "mean"; vis.show_total = mostra a soma) (scale01).
  "inside" : corpo grande Y (vis.big_r_km, vis.big_col) e o pequeno X (vis.small_r_km) com contador de quantos X cabem em Y (vis.count).
  "storm"  : Júpiter com faixas; zoom do planeta inteiro (z0/z1 = 0) até a Grande Mancha Vermelha (1); largura da mancha segue o ano
             (y0/y1: 1880 = 41.000 km -> 2017 = 16.000 km); vis.earths = Terras em escala dentro da mancha (drop = caem) (scale02).
  "starinside": uma estrela real (EBLM J0555-57Ab) EM ESCALA dentro de Júpiter; vis.mode = inside (drop = cai no disco) | balance
             (1 estrela x pilha de 85 Júpiteres) | saturn (lado a lado com Saturno) | limit (barra 0–100 massas de Júpiter, linha de fusão) (scale03).
  "thinring": anéis de Saturno, 273.000 km de largura x ~10 m de espessura; vis.mode = edge (linha + lupa com prédio de 3 andares) | wide
             (Saturno inclinado + barra Terra–Lua em escala) | zoom (zoom log na borda) | paper (anel fino como papel = 2,7 km sobre uma
             cidade em escala) | tilt (anéis ficando de perfil, 2017 -> 2025) (scale04).
  "borehole": poço de Kola (12.262 m) EM ESCALA com a Terra; vis.mode = hook (corte da Terra + lupa no furo) | column (0–13 km: fossa
             das Marianas x poço; temp = gradiente até 180 °C) | zoom (log do painel até a Terra inteira) | apple (Terra = maçã de 8 cm) | tail (scale26).
  "fillsun": o Sol EM ESCALA contra a Terra; vis.mode = hook (Sol + Terra minúscula ao lado) | row (109 Terras no diâmetro) | fill
             (Terras enchendo o disco + contador até 1,3 milhão por volume; fatia 2D ilustrativa) | door (Sol = porta de 2 m, Terra = 18 mm) (scale05); vis.count = alvo do contador.
  "mapfit": Plutão EM ESCALA contra o contorno simplificado dos EUA (48 estados, desenhado à mão em lon/lat); vis.mode = hook (mapa +
             Plutão em cima; drop = cai) | ruler (barras 4.500 x 2.377 km) | moon (Lua x Plutão sobre o mapa) | trip (Terra -> Plutão,
             contador de anos da New Horizons 2006 -> 2015) (scale06).
  "bhfit" : o Sistema Solar EM ESCALA dentro do horizonte de eventos de M87* (raio 128,3 UA = Schwarzschild de 6,5 bilhões de Sóis);
             vis.mode = hook (buraco negro + órbitas até Netuno; rows = 4 órbitas de Netuno lado a lado) | zoom (começa nos planetas e
             afasta em log até o horizonte aparecer) | mass (Sol minúsculo + contador de Sóis) | voyager (linha da Voyager 1, 1977 -> 2026,
             173 UA, sai da borda por pouco) | light (pulso de luz atravessando o diâmetro, contador até 35,6 h) (scale07).
  "moonorbit": a órbita inteira da Lua DENTRO do Sol, em escala (Terra no centro do Sol; raio do Sol 696.000 km, Lua a 384.400 km);
             vis.mode = hook (Sol translúcido + órbita + Lua girando) | orbit (zoom log da Terra até a órbita, contador de km) | room
             (barras raio x distância + 311.600 km de folga) | trip (ponto no ritmo da Apollo 11 atravessa o Sol, contador até 11,5 dias) (scale08).
  "jupfill": Júpiter como globo de vidro (raio 430 px) enchido POR VOLUME com os outros 7 planetas em camadas coloridas (altura do
             líquido resolve f = x²(3 − 2x)); vis.mode = hook (os 7 dentro, linha em 67%) | pour (vis.before = já despejados, vis.add =
             caem em escala neste beat e o nível sobe) | room (o terço vazio brilha + contador de Terras até 435) (scale09).
  "ballearth": a Terra encolhida para uma bola de basquete (23,9 cm; 12.742 km -> 1 mm = 53,3 km); vis.mode = hook (bola + anel da estação
             espacial a 7,5 mm) | shrink (Terra -> bola, contador km -> cm, costuras aparecem) | edge (lupa na borda: limite do espaço
             100 km = 1,9 mm x moeda 1,75 mm) | iss (lupa: 400 km = 7,5 mm x lápis 7 mm) | moon (câmera corre 7,2 m até a Lua do tamanho de
             uma bola de tênis, contador em metros) (scale10).
  "marble": a Terra espremida numa bolinha de gude = buraco negro (diâmetro de Schwarzschild 17,7 mm); vis.mode = hook (buraco negro sobre
             régua em cm em tamanho real) | mass (balança Terra x bolinha) | squeeze (Terra encolhe em escala log passando por Lua, cidade,
             campo, pessoa, bolinha; flash) | sun (Sol espremido = 5,9 km; bonequinho andando numa barra 0–6 km) | star (estrela gigante
             colapsa) (scale11).
  "dwarf": Sirius B, anã branca menor que a Terra com a massa do Sol; vis.mode = hook (Terra em cima x Sirius B embaixo EM ESCALA,
             12.742 x 11.270 km) | mass (balança Sol x Sirius B, contador até 339 mil Terras) | spoon (colher de chá = 13,5 t x 2 elefantes) |
             gravity (régua log 1 -> 433.000 g, peso de uma pessoa de 70 kg) | sirius (Sirius A + B na órbita de 50 anos) (scale12).
  "jupsun": o Sol EM ESCALA contra Júpiter (raio 9,95×); vis.mode = hook (Sol cheio de Júpiteres em escala, fatia 2D) | row (Júpiteres
             rolam no diâmetro, contador até 9,7) | fill (chovem Júpiteres, contador até 986 por volume) | earth (zoom num Júpiter + Terra em
             escala, contador até 1.321) | density (dois potes: Sol 1,41 x Júpiter 1,33 g/cm³, linha da água) | mass (grade de 1.048 pontos
             = massas de Júpiter, os 986 do volume em outra cor) (scale13).
  "andromeda": céu noturno com morros; Lua cheia e Andrômeda NA MESMA ESCALA ANGULAR (eixo longo = 6 Luas, ~3° x 0,5°); vis.mode = hook
             | row (6 Luas deslizam ao longo do eixo) | eye (a galáxia some e sobra a mancha do núcleo, o que o olho vê) | light (pulso de luz
             Andrômeda -> Terra, linha do tempo 2,5 milhões de anos com o surgimento da nossa espécie) | photo (moldura de câmera, contador
             de exposição, o disco aparece) (scale14).
  "redgiant": Betelgeuse (raio ~700 Sóis) EM ESCALA contra o Sol; vis.mode = hook (disco gigante cortando a tela + o Sol = ponto de 1,6 px
             circulado) | zoom (zoom log do Sol até Betelgeuse, contador "× wider" até 700) | cube (cubo isométrico 7×7×7, cada bloco =
             1 milhão de Sóis, contador até 343 milhões) | earths (equação 1 Sol = 1,3 mi Terras × 343 mi = 447 trilhões) | orbits (no lugar
             do Sol: órbitas Mercúrio–Marte + cinturão de asteroides em escala, superfície em 3,26 UA) | orion (céu com Órion em pontos e linhas,
             Betelgeuse pulsando) (scale15).
  "sand"  : o Sol encolhido a um grão de areia de 1 mm (1 mm = 1.391.400 km); vis.mode = hook (ponta do dedo com o grão + ponto no horizonte
             = próxima estrela, linha tracejada) | earth (régua 0–12 cm, Terra a 10,8 cm + lupa: Terra de 9 µm ao lado de um fio de cabelo) |
             ruler (pista 0–20 m: Terra, Netuno 3,2 m, Voyager 1 18,6 m, pessoa de 1,7 m) | gap (estrada até o horizonte, contador 0 -> 28,9 km
             e horas a pé) | galaxy (Terra, Lua a 384.400 km e a Via Láctea nessa escala, 680.000 km, tudo em escala) (scale16).
  "magbubble": a magnetosfera de Júpiter (bolha invisível) contra o Sol; vis.mode = hook (bolha 15 Sóis de largura, fila de 15 Sóis, Júpiter
             = ponto) | field (linhas de campo do dipolo crescendo, vento solar por cima; ilustração) | front (Júpiter em escala e a borda
             diurna 3,2–7,1 milhões de km, Sóis empilhados no vão, contador 2,3 -> 5,1) | sky (céu noturno: Lua cheia x bolha 2–3× maior)
             | tail (Sol, órbitas de Júpiter e Saturno em escala raiz quadrada, cauda até a órbita de Saturno; dissolve de volta no hook = loop) (scale17).
  "sugarcube": toda a humanidade espremida até a densidade do núcleo atômico = um cubo de açúcar; vis.mode = hook (multidão escorrendo
             para dentro de um cubo de açúcar isométrico brilhando) | atom (átomo = estádio visto de cima, núcleo = grão de arroz na lupa,
             1/100.000 da largura) | squeeze (nós como carne = cubo de ~800 m ao lado do Burj Khalifa encolhendo até o cubo; contador
             0,51 km³ -> 1,9 cm³) | weight (cubo sobre a mesa, visor até 510 milhões de t, a mesa racha e ele atravessa) | neutron (estrela
             de nêutrons com jatos, o cubo = uma colherada; dissolve de volta no hook = loop) (scale18).
  "saturnfloat": 764 Terras dentro de Saturno e mesmo assim ele boiaria; vis.mode = hook (Saturno em corte cheio de Terras em escala, fatia
             2D) | row (9,1 Terras no diâmetro médio, contador) | fill (Terras empilhando de baixo para cima, contador até 764 por volume) |
             density (3 potes de 1 litro em balanças: Saturno 0,69, água 1,00, Terra 5,51 kg) | float (tanque gigante: Saturno boiando com
             69% abaixo da linha d'água, Terra afundando; dissolve de volta no hook = loop) (scale19).
  "olympus": Olympus Mons (Marte, ~600 km de largura) sobre o contorno simplificado do Arizona na MESMA escala (1,4 px/km); vis.mode =
             hook (vulcão visto de cima, desenhado por código, sobre o Arizona) | mars (Marte com o vulcão na borda + régua 600 km) |
             flat (perfil EM ESCALA REAL: uma panqueca de 22 km x 600 km, depois exagerado 10× ao lado do Everest) | walk (bonequinho subindo
             a encosta de ~5%, contador 0 -> 300 km e dias a pé a 30 km/dia) | tail (volta ao hook = loop) (scale20).
  "hexagon": o hexágono no polo norte de Saturno (NASA/Cassini: ~30.000 km, ventos ~322 km/h) com a Terra em escala; vis.mode = hook
             (vista polar desenhada por código + 2 Terras lado a lado dentro) | globe (Saturno inteiro visto do polo, com anéis, régua
             30.000 km) | side (um lado de 15.000 km x a Terra, rastros de vento, contador até 322 km/h) | years (linha do tempo 1981
             Voyager -> 2006 Cassini -> 2017; a calota muda de azul para dourado) | tail (volta ao hook = loop) (scale21).
  "moonmap": a Lua (3.474,8 km) EM ESCALA sobre o contorno simplificado da Austrália (quase 4.000 km leste–oeste, desenhado à mão em
             lon/lat); vis.mode = hook (mapa + Lua translúcida + 2 barras) | ruler (barras 4.000 x 3.475 km com contadores) | edges (a Lua
             desliza e as duas costas que sobram brilham) | peel (a superfície da Lua como folha plana; 5 Austrálias enchendo, contador
             até 4,9) | land (barras em milhões de km²: Austrália, África, Lua, Ásia) | tail (= hook, loop) (scale22).
  "sunspot": a mancha solar AR 12192 (out/2014, ~129.000 km; 900 px) sobre granulação desenhada por código (células de Voronoi), com Terras
             e Júpiter EM ESCALA; vis.mode = hook (mancha + 10 Terras + régua) | grow (a mancha cresce, contador de km e data) | row (Terras
             caem uma a uma, contador até 10) | jupiter (disco de Júpiter por cima, 90%) | sun (o Sol inteiro com escurecimento de borda e a
             mancha em 9% da largura) | tail (sol, depois volta ao hook = loop) (scale23).
  "carve" : 50 Luas dentro da Terra (volume 49,3; NASA 12.742 x 3.474,8 km); vis.mode = hook (Terra = pilha hexagonal de 49 Luas) | width
             (lado a lado + barras, "só 3,7× mais larga") | carve (a Terra encolhe pela raiz cúbica do volume que sobra e cada Lua voa para a
             pilha, contador até 49,3) | mass (grade 7×7 = volume x 9×9 = massa, 81 Luas; densidades 5,5 x 3,3) | tail (mass, depois o hook = loop) (scale24).
  "sgra"  : Sagitário A* (~4,3 milhões de Sóis) no lugar do Sol: horizonte de eventos (raio 12,7 milhões de km) dentro da órbita de Mercúrio
             (57,9 milhões de km), mesma escala; vis.mode = hook | mass (Sóis espiralando para o centro, contador até 4,3 milhões) | row (zoom:
             18 Sóis atravessando o horizonte) | mercury (zoom log de volta à escala do hook; 4,5 horizontes tracejados no diâmetro da órbita)
             | far (Terra com os radiotelescópios ligados = um telescópio do tamanho da Terra, 27.000 anos-luz) | tail (far, depois hook = loop) (scale25).
  "waterball": toda a água da Terra (USGS: 1,386 bilhão de km³) numa esfera de 1.385 km, EM ESCALA com a Terra; vis.mode = hook (Terra seca
             + a bola sobre ela) | drain (oceanos viram fundo seco e a bola cresce por volume, contador) | moon (Ceres 939, bola 1.385, Lua 3.475 km
             lado a lado) | fresh (esferas aninhadas: toda a água / água doce líquida 273 / lagos e rios 56 km, zoom log) | europa (Terra + bola x
             Europa + oceano estimado ~1.720 km, mesma escala) | tail (europa, depois o hook = loop) (scale27).
  "canyon": Valles Marineris (ESA: 4.000 x 200 km, até 7 km) visto de cima sobre chão marciano desenhado por código, com 9 Grand Canyons
             (NPS: 446 km) EM ESCALA dentro dele; vis.mode = hook | mars (Marte girando, arco de 67,6° no equador = 1/5 da volta) | row (Grand
             Canyons caem um a um, contador até 9) | depth (corte, profundidade esticada 20×: VM 200 × 7 km, GC 29 × 1,8 km, Everest em pé no
             fundo) | usa (barras: Nova York -> Los Angeles 3.936 km x o cânion 4.000 km + 9 GCs) | tail (usa, depois o hook = loop) (scale28).
  "beltball": todo o cinturão de asteroides (2,39e21 kg) contra a Lua (7,342e22 kg) = 3,3%; vis.mode = hook (Lua + a bola de todos os
             asteroides, diâmetro real 1.280 x 3.475 km, pedras espiralando) | belt (Sol, Terra, Marte, Júpiter EM ESCALA 85 px/UA + 700 pedras
             com Kepler) | squeeze (todas voam para uma bola, contador até 3,3%) | row (balança: Lua x 31 bolas até nivelar) | split (pizza:
             Ceres 39%, Vesta 11%, resto 50%) | gap (2 pedras a 965.600 km + 2,5 réguas Terra–Lua, sonda passando) | tail (gap, depois hook) (scale30).
  "pixel" : o Pálido Ponto Azul (Voyager 1, 1990): a Terra = 0,12 pixel; grade de pixels desenhada por código (ruído + faixa de luz espalhada
             em unidades de pixel, igual em qualquer zoom); vis.mode = hook (pixel de 480 px + ponto azul + colchete) | trip (Sol, Terra e Voyager;
             contador 0 -> 6 bilhões de km, cone da câmera virando para casa) | photo (moldura de câmera, zoom log 14 -> 480 px) | speck (rótulos
             apontando para o ponto) | now (ponto encolhe 0,12 -> 0,028, distância 6 -> 25,9 bilhões de km) | tail (now, depois hook) (scale31).
  "marathon": estrela de nêutrons (NASA/NICER, PSR J0030+0451: 1,4 Sóis, ~26 km) vista de cima sobre uma cidade desenhada por código
             (1 quadra = 1 km) + barra reta de maratona (42,195 km) NA MESMA ESCALA; vis.mode = hook | mass (1 Sol + 0,4 Sol escorrendo
             para a bola) | squeeze (zoom log 1.391.400 -> 26 km, cor amarela -> azul) | map (a barra da maratona é desenhada com corredor)
             | run (bonequinho atravessa o diâmetro, relógio até 1:14 h) | drop (vista lateral: caneta cai 1 m, contador até 1.480 km/s)
             | tail (drop, depois o hook = loop) (scale32).
  "moonchain": distâncias Terra–Lua empilhadas da Terra até Vênus (99 no ponto mais próximo); vis.mode = hook | one (1 elo em escala) |
             stack (zoom log 1 -> 99) | trip (sonda no ritmo da Apollo 11, ~314 dias) | far (Vênus atrás do Sol, 679 elos) | mercury (médias 442 x 403) | tail (scale34).
  "beadjar": a massa do Sistema Solar em 10.000 contas num pote de vidro (100 × 100, desenhado por código); vis.mode = hook (pote cheio,
             as 13 contas dos planetas brilhando no topo) | pour (enche de baixo para cima, contador) | sun (varredura dourada até 9.987)
             | rest (as 13 contas ampliadas como pizzas fracionárias: Júpiter 9,5, Saturno 2,9, Netuno 0,5, Urano 0,4) | earth (uma conta
             gigante com fatias Terra 3%, Vênus, Marte, Mercúrio) | big (pote com 333.500 contas e a única da Terra) | tail (big, depois hook) (scale33).
  "pillars": Pilares da Criação (NASA/Hubble: ~5 anos-luz) desenhados por código (nebulosa fbm + 3 colunas com borda brilhante), 208 px por
             ano-luz; vis.mode = hook (colchete 5 a.l. + "Sistema Solar < 1 pixel") | ruler (colchete Sol -> Proxima 4,24 a.l.) | stack (zoom
             log: 1 Sistema Solar até Netuno -> 5.260 empilhados, o pilar aparece) | voyager (sonda sobe a 17 km/s, contador até 88.200 anos;
             pulso de luz = 5 anos) | light (Terra <- pilares, 6.500 anos de viagem da luz) | tail (= hook, loop) (scale35).
  "cometail": cometa Hyakutake (núcleo ~3 km x cauda de íons >= 570 milhões de km = 3,8 UA, Ulysses 1996); vis.mode = hook (Sistema Solar
             interno em escala, 240 px/UA, cauda radial a partir do Sol) | rock (núcleo-batata com jatos + bonequinho, barra de 3 km) | grow
             (cauda crescendo sobre régua em UA, contador de km) | pea (ervilha + 1.900 km de cauda) | ulysses (sonda cruza as estrias,
             traço do magnetômetro com pico) | tail (= hook, loop) (scale36).
  "moonplanet": Ganymede (5.268 km) mais larga que Mercúrio (4.879 km) e Mercúrio 2,2× mais pesado; vis.mode = hook (Ganymede + contorno
             tracejado de Mercúrio dentro) | row (Ganymede, Titã, Mercúrio, Calisto em escala, linha no topo de Mercúrio; vis.reveal, vis.line,
             vis.miss = "58 km short") | weigh (balança de braço pendendo para Mercúrio, contador até 2,2×) | cut (cortes: núcleo de ferro 85% x
             gelo + oceano + rocha) | tail (scale38).
  "shadow": a sombra da Terra (umbra) = cone de 1,38 milhão de km (3,6× a distância da Lua); vis.mode = hook (cone vertical com a Terra
             no topo, largura esticada 10×) | cone (o cone cresce até o fim) | cross (corte da sombra onde a Lua passa EM ESCALA: 9.200 km,
             2 Luas cor de cobre + 0,65 tracejada) | moonshadow (cone da Lua, 374.000 km, contra a faixa da superfície da Terra no mês) (scale40).
  "trappist": os 7 planetas de TRAPPIST-1 dentro da órbita de Mercúrio (0,0619 x 0,387 UA); vis.mode = hook (órbita tracejada de Mercúrio +
             o sistema inteiro minúsculo no centro) | zoom (zoom log 1× -> 6,25×, planetas com períodos reais acelerados) | years (rótulos
             1,5–18,8 dias + contador de dias) | star (estrela x Júpiter na mesma escala + borda do Sol) | sky (céu visto do planeta b: c a
             1,26° x Lua cheia 0,52°) | tail (scale39).
  "ringgap": a Lua (3.474,8 km) DENTRO da Divisão de Cassini (NASA: 4.800 km) nos anéis de Saturno; perfil radial dos anéis por pixel
             (numpy: anel C/B/divisão com anéis tênues/A com Encke e Keeler; grão animado na vista próxima, 0,1875 px/km); vis.mode = hook
             (close: anel A em cima, B embaixo, Lua no vão + barra 4.800 km) | scope (Saturno inclinado numa ocular) | zoom (log da vista
             inteira de cima até o vão) | drop (Lua cai, barras, 1.325 km de folga) | ceres (Lua sobe, Ceres 940 km cabe embaixo, sobram 386 km)
             | mimas (vista de cima, ressonância 2:1: Mimas 1 volta x borda do vão 2 voltas) | tail (= hook, loop) (scale37).
  "jets"  : Porphyrion (Caltech / Nature 2024): jatos de buraco negro de 23 milhões de anos-luz = 140 Vias Lácteas; jatos verticais em
             camada numpy (feixe + lóbulos com ruído, magenta -> ciano), fila de 140 galáxias ao lado; vis.mode = hook | zoom (log de 1 Via
             Láctea de 560 px até as 140, contador) | andromeda (9,2 vãos Via Láctea–Andrômeda de 2,5 mi a.l.) | light (linha do tempo 0–13,8
             bilhões de anos: a luz sai em 6,3, a Terra nasce em 9,3) | tail (scale41).
  "core"  : Marte (3.389,5 km) dentro do núcleo da Terra (3.485 km) e Plutão (1.188 km) dentro do núcleo interno (1.220 km); corte da Terra em
             numpy (crosta / manto / núcleo externo / interno); vis.mode = hook | peel (globo -> corte abrindo do centro, raio 3.485) | drop
             (Marte cai + lupa na borda "95 km" + barras) | inner (zoom 3,4× no núcleo interno, Plutão cai, Lua tracejada "too big") | tail (scale42).
  "disc"  : a Via Láctea é fina como um CD (100.000 x ~1.000 anos-luz = 120 x 1,2 mm); galáxia de frente em numpy (braços em espiral log +
             ruído) e CD com brilho arco-íris, ambos com 900 px -> de perfil = faixa de 9 px (100:1 real); vis.mode = hook (os dois de perfil
             + "100 : 1") | face (galáxia gira até ficar de perfil + régua + lupa na espessura) | cd (CD gira + galáxia por cima, "SAME SHAPE")
             | sun (CD de frente com a galáxia por cima, "YOU ARE HERE" a 31 mm) | tiny (escada log: CD, fio de cabelo, hemácia, DNA 2 nm,
             Sistema Solar 1,1 nm) | tail (scale43).
  "sunshare": a Terra pega 1 em 2,2 bilhões da luz do Sol; raios saindo do Sol em todas as direções + esfera tracejada de 1 UA + a Terra
             circulada; vis.mode = hook | rays (lupa com a Terra e raios paralelos, "the rest flies off") | screens (grade de 266 telas 4K
             enchendo, 1 pixel aceso) | power (relógio 0 -> 60 min x barra "toda a energia da humanidade em um ano" enchendo em ~57 min) | tail (scale44).
  "suncore": Júpiter cabe no núcleo do Sol; corte do Sol em numpy (núcleo branco até 0,25 R, zona radiativa, zona convectiva com células);
             vis.mode = hook/tail (zoom 2,6× no núcleo com Júpiter dentro) | cut (Sol cortado, raio 695.700 km, zoom até o núcleo 347.900 km)
             | row (2,5 Júpiteres enfileirados no diâmetro do núcleo) | heavy (barras: 1,6% do volume x ~50% da massa, 15 milhões °C) (scale45).
  "geocorona": a Lua orbita DENTRO da geocorona (hidrogênio, ESA/SOHO: ~630.000 km); brilho em tela cheia (numpy, falloff log, cache por
             escala); vis.mode = hook (borda tracejada 630.000 km + órbita da Lua + Terra em escala) | thin (corte do limbo 1 km = 1,6 px, linha de
             Kármán 100 km, estação 400 km) | zoom (log de 16.000 km até o halo inteiro) | density (1 cm³ ao nível do mar x 5 cm³ perto da Lua com
             1 átomo) | apollo (câmera UV da Apollo 16 no chão lunar, Terra com halo) | tail (scale49).
  "comabloom": cometa 17P/Holmes (núcleo 3,4 km) com coma de 1,4 milhão de km > Sol (1,39); vis.mode = hook (Sol x coma na mesma escala, núcleo
             circulado) | burst (céu em Perseu, contador "× brighter" de mag 17 -> 2 em 42 h) | grow (coma passando do contorno do Sol + fila de 110
             Terras em escala) | core (núcleo com jatos + andarilho, 45 min) | grain (grão de 1 mm -> nuvem de 412 m sobre 4 campos de futebol) | tail (scale50).
  "lightrace": Terra = uva de 2 cm -> a luz encolhe para 47 cm/s (1,7 km/h), mais lenta que andar (5 km/h); vis.mode = hook/tail (pista
             de 2 raias: fóton x pessoa, Sol -> uva) | stick (metro de madeira em tempo REAL) | moon (uva -> pimenta 60 cm, 1,28 s) | street
             (rua vista de cima com quarteirões, 235 m, 2 relógios: você 2:48 x luz 8:19) | bolt (barras km/h: luz, andar, bike, Bolt 22×)
             | star (linha do tempo: andando 1,43 ano x luz 4,25 anos até Proxima, 63.000 km) (scale76).
  "armlength": Terra = uva, Lua = grão de pimenta a 60 cm = um braço esticado; vis.mode = hook/tail (silhueta de perfil com braço esticado,
             contorno iluminado, 2 lentes) | row (30 uvas rolam ao longo do braço) | iss (borda de uma uva gigante, anel da estação a 0,6 mm
             x borda de cartão 0,76 mm) | apollo (trajetória em 8, contador 0 -> 3 dias) | cover (visão do olho: os dedos passam a pimenta
             sobre o Sol-bola a 235 m, 0,52° x 0,53°, coroa) (scale77).
Aprendizados (01/01): silhueta escura some no fundo escuro -> contorno por MaxFilter(7) do alfa na cor de destaque por baixo do corpo;
  objeto escuro pequeno (pimenta) dentro de lente -> fundo claro de "toalha" na lente; cena "em escala" com 2 objetos: derive a posição
  do 2º a partir do 1º (x2 = x1 + distância × px/cm), nunca de outra âncora.
Aprendizados (20/12): zoom log de 7+ décadas deixa a tela vazia no meio -> manter um alvo (glow + círculo + rótulo) até o objeto final
  aparecer; galáxia gigante = recortar a área visível antes de redimensionar (nunca redimensionar o sprite inteiro para milhares de px).
Aprendizados (17/12): Sol com glow ao lado de outro objeto "do mesmo tamanho" parece maior -> disco de borda dura (radial sem halo);
  halo em tela cheia por numpy custa ~50 ms/quadro só quando a escala muda (zoom) -> cache por (centro, escala).
Aprendizados (06/12): quadros com glow grande parecem maiores que a escala — manter régua ao lado; overlays escuros em tela cheia
  (retângulo parcial deixa borda dura); estrelas com alfa 0 desenhadas por ImageDraw abrem "buracos" na camada — pular em vez de alfa 0.
  "eggcrust": a Terra encolhida a um ovo de 4,4 cm (22 mm = 6.371 km); casca ~0,35 mm x crosta continental 30 km = 0,10 mm, oceânica
             5 km = 0,017 mm; casca de verdade em escala de Terra = 101 km (linha de Kármán); vis.mode = hook/tail (ovo no porta-ovo + lente
             recortada casca x crosta) | shrink (globo encolhe, contador 12.742 km -> 4,4 cm, vira ovo) | crust (colunas 1.600 px/mm + Everest)
             | ocean (casca, fio de cabelo 0,07 mm, coluna do fundo do mar) | space (anel creme de 101 km na Terra + lente com Kármán) (scale61).
  "paperfold": dobrar uma folha de 0,1 mm n vezes = 0,1 mm × 2^n; "escada log" em que cada dobra é um degrau igual; marcos 10 cm (10),
             Torre Eiffel (22), Everest (27), espaço (30), Lua (42), Sol (51), Proxima (69), Via Láctea (83), universo observável (103);
             vis.mode = hook/tail (escada até a Lua) | double (vista lateral, metade direita vira sobre a dobradiça, régua em cm, 0 -> 10)
             | climb (10 -> 30) | moon (30 -> 42) | far (escala encolhe, 42 -> 103, colchete vermelho no recorde de 12 dobras) (scale62).
Aprendizados (24/12): lente com conteúdo recortado (_lensclip: camada própria + máscara circular) — as lentes antigas desenhavam
  fora do círculo; escala log com passo constante por dobra vira uma "escada" legível (cada degrau = ×2).
  "fruitstand": a Terra encolhida a uma uva de 2 cm; Sol 2,18 m (mais alto que uma pessoa), Júpiter melancia 21,9 cm, Saturno melão,
             Urano/Netuno laranjas, Vênus uva, Marte mirtilo, Mercúrio ervilha, Lua grão de pimenta a 60 cm, Sol a 235 m; frutas em numpy
             (pruína, poros, rede, listras, rugas); vis.mode = hook/tail (vista lateral 380 px/m: Sol de borda dura + pessoa + uva circulada)
             | moon (mesa + régua 0–60 cm + 2 lentes) | stand (prateleiras 40 px/cm; vis.before/vis.add) | big (40 -> 16 px/cm, melão e
             melancia na prateleira de baixo) | sun (hook + faixa "235 m" com andarilho) (scale63).
  "pitch" : o Sistema Solar num campo de futebol (IFAB 105 × 68 m): órbita de Netuno nas linhas de fundo, 1 UA = 1,746 m; Sol = bolinha de
             gude 16 mm, Terra 0,15 mm (meio grão de sal), Júpiter 1,6 mm na órbita de 9,09 m (= círculo central 9,15 m), Voyager 1 a 302 m,
             Proxima a 469 km; campo visto de cima em metros com faixas de grama e marcações; vis.mode = hook/tail (campo + órbitas + lente
             Terra x grão de sal) | orbits (órbitas crescendo) | speck (zoom 10 -> 240 px/m no ponto central) | circle (círculo central x
             órbita de Júpiter) | far (zoom log para fora até a Voyager, depois faixa 0 -> 469 km) (scale64).
  "dinorock": o asteroide de Chicxulub (10+ km) ao lado do Everest (8.849 m) na MESMA escala, vista lateral; vis.mode = hook/tail
             (cena + colchetes + linha dos jatos a 10,7 km) | drop (rocha desce até o chão, jato cruza) | speed (3 raias 0–20 km, relógio
             0 -> 1 s: avião 0,25, bala 1, asteroide 20 km/s) | fall (coluna 0–110 km, rocha EM ESCALA a 60°, contagem 5,8 s, flash) (scale65).
  "granules": a granulação do Sol (células ~1.100 km, ruído celular animado numa grade infinita) com o contorno do Texas na mesma escala;
             vis.mode = hook/tail | flow (partículas sobem no meio e escorrem para as bordas) | life (time-lapse 0 -> 20 min, células somem e
             renascem) | zoom (zoom log até o Sol inteiro, contador até ~5 milhões) | earth (Terra em escala ≈ 12 células) (scale66).
Aprendizados (25/12): comparação com objeto do dia a dia funciona melhor com UMA escala por cena e o objeto humano (pessoa, mesa,
  prateleira, campo) sempre na tela; trocar de escala só com zoom contínuo (nunca corte).
Aprendizados (26/12): zoom log de textura procedural até o corpo inteiro: troque para uma imagem grande pré-renderizada recortada com
  Image.transform(EXTENT) antes de a grade ficar fina demais; nunca R.radial com o raio do corpo em px (estoura memória quando o raio é enorme).
  "cosmiccal": a idade do universo (13,787 bi anos) como 1 ano de calendário; vis.mode = hook/tail (folha "DEC 31" + relógio 11:48 com
             fatia "humanos" e bonequinho) | year (12 mini-meses enchendo dia a dia até 1/set, Big Bang e Sol+Terra acesos) | dec (página
             de dezembro: dinossauro em 25, impacto em 30) | clock (ponteiro 23:00 -> 23:59 + barra do último minuto: pirâmides −10,4 s,
             ano 1 −4,6 s) | life (barra do último segundo: telescópio, Lua, vida de 80 anos = 0,18 s, olho piscando) (scale67).
  "unibus": universo observável (93 bi a.l.) encolhido ao tamanho da Terra: 1 a.l. = 0,137 mm; vis.mode = hook/tail (rua noturna, ônibus
             escolar de 13,7 m sob a Via Láctea inclinada do mesmo comprimento + pessoa + régua) | shrink (esfera de teia cósmica vira Terra)
             | bus (régua 0 -> 13,7 m) | road (rua vista de cima, 2 ônibus a 343 m) | tiny (lentes: grão de areia 0,58 mm; vírus x
             Sistema Solar 0,13 µm) (scale68).
Aprendizados (27/12): _galface tem o disco externo muito fraco — para "galáxia do tamanho de X" use cópia com alfa ×3 e gama 0,6,
  senão ela parece 1/3 do objeto; tempo profundo cabe no formato "objeto do dia a dia" usando calendário/relógio (1 s = 437 anos).
  "moonball": todas as luas do Sistema Solar espremidas numa bola de 8.230 km (1,79× o volume de Marte, 99,6% da massa); bola em numpy
             (retalhos de Voronoi com as cores das luas); vis.mode = hook/tail (bola x Marte, mesma escala, cotas) | giants (as 7 gigantes em
             2 fileiras na mesma escala + poeira de luas pequenas) | squeeze (as luas voam para o centro, raio = raiz cúbica do volume, contador)
             | mars (cotas + barras de volume 1,8× x 1×) | weigh (balança de dois pratos pendurados que oscila e nivela; densidades) (scale78).
  "pizza" : o Sistema Solar numa pizza de 30 cm (órbita de Netuno = borda; 1 UA = 5 mm); pizza em numpy (borda, molho, queijo, manjericão)
             com órbitas tracejadas; vis.mode = hook/tail (pizza + lente: fio de cabelo x Sol de 46 µm) | orbits (Netuno -> Júpiter acendem +
             lente no centro com Mercúrio–Marte) | micro (campo de microscópio: Terra 0,4 µm x bactéria 0,5 µm, barra de 1 µm) | far (zoom log
             contínuo da mesa até a malha de quarteirões: Voyager 1 a 86 cm, próxima estrela a 1,34 km) | galaxy (Via Láctea = 2,5 Terras) (scale79).
Aprendizados (02/01): lente pequena (270 px) com 2 objetos empilhados: calcule a escala interna para caber com folga (o Sol saía do
  círculo); malha de cidade num zoom log: só desenhe blocos entre 12 e ~420 px, com fade, senão retângulos de fundo tapam a tela.
Reaproveita render.py (sprites, fontes) e ranking.py (fundo, texto, legendas).
  "neptune": 57 Terras cabem em Netuno (NASA: volume 57,74, massa 17,15, gravidade 1,14 g no nível de 1 bar); vis.mode = hook (globo de
             vidro azul com pilha 3D de 57 Terras ordenadas por profundidade) | fill (Terras caem uma a uma, contador até 57,7 + Terra em escala)
             | bars (volume 57,7× / massa 17,1× / gravidade 1,14× na MESMA escala linear) | why (Terra e Netuno em escala, bonequinhos, raio
             3,88; 17,15 ÷ 3,88² = 1,14) | weigh (balança de banheiro sobre as nuvens, 70 -> 79,6 kg) | tail (= hook, loop) (scale52).
  "sunrow": 107 Sóis lado a lado entre a Terra e o Sol (1 UA ÷ 1.391.400 km = 107,5), coluna EM ESCALA (Sol 10,4 px, Terra 0,1 px marcada);
             vis.mode = hook (coluna + lupa 30×) | row (contas caem, contador) | earth (1 Sol com 109 Terras no diâmetro) | light (fóton desce,
             relógio até 8:19, 4,6 s por Sol) | sky (horizonte + anel de 675 Sóis em volta de um bonequinho) | tail (= hook, loop) (scale53).
  "bennu": o asteroide Bennu (~500 m) ao lado do Empire State (443 m) na MESMA escala; vis.mode = hook/tail/side | mass (73 mi t) |
             cut (corte com vãos brilhando, 40–50% vazio) | touch (sonda toca e afunda) | odds (24/09/2182, grade 1 em 2.700) (scale56).
  "cupsys": a Via Láctea encolhida até a largura dos EUA (100.000 a.l. -> 4.500 km): o Sistema Solar até Netuno = 4,3 cm, cabe numa xícara
             de café (vista de cima, crema em numpy, órbitas em escala); vis.mode = hook | map (contorno dos EUA + galáxia da mesma largura) |
             zoom (log da galáxia até a xícara, recorte antes de redimensionar) | cell (hemácia 7,5 µm x Sol 6,6 µm, Terra 0,06 µm) | voyager
             (linha da Voyager 1, 0 -> 12,3 cm, sai da xícara) | star (2 xícaras a 191 m sobre 2 campos de futebol) | tail (scale54).
  "oort"  : a Voyager 1 está a 1 dia-luz (173 UA) e ainda DENTRO do Sistema Solar (Nuvem de Oort até ~100.000 UA, NASA); vis.mode = hook
             (régua LOG vertical 1 -> 100.000 UA com Terra, Netuno, heliopausa 2012, Voyager e a faixa de Oort com cometas) | light (pulso de
             luz Terra -> Voyager, relógio até 24 h) | oort (escala LINEAR: casca de 470 px, tudo o que exploramos = ponto de 0,8 px) | edge
             (linha do tempo 1977 -> ~2326) | cross (a linha reescala até 30.000 anos + barra espelho 30.000 anos no passado) | tail (scale55).
  "marblemoon": a Terra encolhida para uma bola de sinuca (57,15 mm): a Lua vira uma bolinha de gude de 16 mm a 1,72 m (altura de um adulto);
             vis.mode = hook/tail (sala vista de lado: fita métrica 0–2 m, bola no chão, gude a 1,72 m, adulto, 2 lupas) | shrink (Terra encolhe,
             contador km -> mm) | moon (gude sobe, contador em m) | iss (macro da borda da bola, 1 mm = 60 px: Kármán 0,45 mm, estação 1,8 mm) |
             sun (Sol de 6,24 m ao lado de uma casa de 2 andares, contador 0 -> 671 m) | star (Terra e Lua reais; estrela a 180.000 km = 47%) (scale57).
  "courtstar": o Sol encolhido para uma bola de basquete (23,9 cm): a próxima estrela fica a 6.900 km = Nova York -> Roma; vis.mode = hook/tail
             (limbo noturno da Terra com luzes de NY e Roma, arco do grande círculo, avião) | shrink (Sol encolhe com costuras) | court (quadra
             da NBA vista de cima, linha 0 -> 25,7 m até a Terra de 2,2 mm + lupa) | road (estrada em escala log com postes: Júpiter, Saturno,
             Urano, Netuno, Voyager 1 a 4,4 km) | star (avião cruza o arco, contador até 6.900 km, Proxima de 3,7 cm acende) (scale58).
  "ringcore": Saturno COM os anéis dentro do núcleo do Sol (0,25 R = 347.850 km; anéis até a borda do anel A, 136.775 km, PDS); núcleo
             = plasma de filamentos (ruído "ridged" numpy, 3 campos em crossfade de 3 s); anéis do perfil radial real (C/B/Cassini/A/Encke),
             metade de trás + globo achatado com faixas + metade da frente; vis.mode = hook/tail | sun (Sol com escurecimento de borda,
             janela abre no núcleo, zoom log 4,4×) | row (2,9 Saturnos) | rings (anéis crescem para fora, barras 347.900 x 273.550 km,
             folgas laterais acesas, tracejado de 20% R) | moon (anéis deitados entre a Terra e a Lua: 71%) (scale59).
  "plateatom": a Via Láctea encolhida num prato de jantar de 26 cm (prato azul vitrificado + galáxia girando); vis.mode = hook/tail (prato +
             lupa: átomo com a órbita da Terra dentro) | plate (prato + barras 26 cm / 100.000 a.l.) | zoom (potências de dez: quadros de
             10 cm -> 10 nm em passos 1-3, alvo "the Sun", termina nas órbitas até Netuno sobre 23 átomos de hidrogênio) | atom (1 átomo
             de 106 pm, órbita da Terra 82 pm, lupa no Sol 0,38 pm) | star (fio de cabelo de 70 µm, Sol e Proxima a 11 µm) | andromeda
             (mesa vista de cima, régua 0–6,5 m, dois pratos) (scale60).
  "twomoons": duas Luas lado a lado dentro do núcleo da Terra (raio 3.485 km, NASA; Lua 1.737,4 km; ~20 km de folga no total), visual
             raio-X (globo em arame, manto translúcido, núcleo de ferro brilhando); vis.mode = hook/tail | xray (Terra sólida vira raio-X, seta
             2.886 km, régua 6.970 km) | drop (as Luas caem uma de cada vez + lupa na borda com ~10 km) | volume (8 ícones de Lua derretem
             no núcleo, contador até 8,1) | inner (zoom 2,2× no núcleo interno; quadro: núcleo interno 2.440 km x Lua 3.475 km) (scale69).
  "landmars": Marte (6.779 km, 53% da largura da Terra) tem 97% da terra firme da Terra (144,4 x 148,9 milhões de km²); vis.mode = hook/tail
             (Terra e Marte em escala + 2 barras de área) | width (Marte desliza ao lado, réguas) | tiles (superfície da Terra em 10×10
             ladrilhos de 5,1 mi km²: 71 oceano com ondas, 29 terra) | mars (29 ladrilhos de terra viram bloco ao lado de 28,3 de Marte) |
             cover (Marte "embrulhado" por varredura verde recortada no disco + sobra de 3%) (scale70).
  "seesaw": gangorra de parquinho: os 8 planetas (2.666,6e24 kg) x o Sol (1.988.400e24) = 0,13%; 745,7 conjuntos equilibram, o 746º inclina;
             vis.mode = hook/tail (pilha de caixotes vence) | load (planetas caem na ponta, nada se mexe) | grid (Sol = 746 quadrados, 1 aceso) |
             share (barra empilhada Júpiter 71 / Saturno 21 + lupa nos rochosos) | stack (contador de conjuntos 1 -> 746, a gangorra vira) (scale71).
  "jetloop": um jato a 900 km/h dando a volta no equador: Lua 12,1 h, Terra 44,5 h, Júpiter 20,8 dias, Sol 202,4 dias (1/jan -> 22/jul),
             Terra -> Sol 19 anos; painel de voo (rota, distância, relógio) + jato girado numa rota tracejada que fica sólida; vis.mode =
             hook/tail | moon | earth | jupiter | sun (zoom Júpiter -> Sol com o Sol como elipse lisa enquanto > 700 px, depois sprite
             redimensionado; faixa de calendário) | far (linha Terra -> Sol, contador de anos) (scale72).
  "gridiron": a ISS (109 m) sobre um campo de futebol americano (109,7 x 48,8 m) na MESMA escala (9,1 px/m), ISS simplificada vista de
             cima; vis.mode = hook/tail (campo + ISS + colchetes) | drop (ISS desce 2,6× -> 1×) | speed (passagem em câmera lenta recortada
             no campo, cronômetro 0 -> 0,014 s) | map (EUA, Nova York -> Los Angeles, 8 min 34 s) | up (coluna 0–400 km, carro a 100 km/h,
             4 h) | orbit (Terra com lado noturno, 16 voltas = 16 nascer do sol em 24 h) (scale73).
  "phobos": Fobos (NASA 27 × 22 × 18 km) sobre Manhattan (21,6 × 3,7 km) na MESMA escala (36 px/km): contorno à mão em lon/lat girado
             para o eixo da ilha ficar vertical, Central Park pelos 4 cantos, luzes amostradas na máscara; Fobos = batata procedural
             (borda ondulada, crateras com borda acesa, Stickney) renderizada 1 vez e redimensionada; vis.mode = hook/tail | drop | ends
             (+2,7 km em cada ponta) | close (Marte + órbita em escala, barras 6.000 x 376.000 km) | laps (relógio 24 h, 3 voltas, ponto
             girando em Marte) | fall (pessoa 1,8 m = queda por século, contador de anos) | ring (vista inclinada, espiral e anel) (scale74).
  "inchmile": 1 UA = 1 polegada -> 1 ano-luz = 0,998 milha; vis.mode = hook/tail (régua de madeira + estrada em perspectiva com placa
             "1 MILE") | ruler (zoom log da régua 700 -> 28 px/pol até Netuno, rótulos só quando espaçados) | room (planta de sala, Voyager
             1977 -> 2026, 14,4 ft) | walk (mapa de quarteirões, 4,24 mi, relógio de caminhada) | globe (círculo máximo em volta da Terra,
             arcos frente/trás, contador até 26.000 mi) | moon (Terra–Lua em escala real, 10 viagens) (scale75).
Aprendizados (31/12): rótulo de um ponto que se move numa órbita = manter o ponto num arco curto longe de outros rótulos (senão colide
  com a cota); placa/texto acima de uma estrada em perspectiva precisa de ~120 px livres acima do horizonte.
Aprendizados (30/12): objeto que atravessa a cena (speed) = recortar numa máscara da área do campo para não invadir título e painel;
  zoom de 10× num corpo gigante = elipse lisa barata enquanto o raio > 700 px e só então o sprite com textura (nada de sprite de 3.000 px).
Aprendizados (29/12): objeto que entra deslizando com régua embaixo = régua e rótulo acompanham o objeto (saem da tela no começo, ok);
  rótulos de um bloco que se reorganiza = aparecer só depois da transição (fade após ~1 s).
Aprendizados (23/12): zoom que enche a tela de cor clara (Sol) = gradiente escuro em cima E embaixo para título e @handle;
  zoom de potências de dez com só passos de 10× deixa 1 quadro na tela -> passos 1-3 + alvo fixo no centro.
Aprendizados (22/12): objeto de 1–15 px na cena em escala = sempre lupa/callout com o mesmo objeto ampliado + rótulo do tamanho real;
  sprite grande que encolhe (zoom) = renderizar 1 vez grande e redimensionar (cache por raio), nunca gerar o fbm a cada tamanho.
"""
import sys, os, math, json, subprocess, importlib.util, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render as R
import ranking as K

W, H, FPS = 1080, 1920, 30
F, ease, easeio, mix, lerp, text = R.F, R.ease, R.easeio, R.mix, R.lerp, K.text
HANDLE = "@universeinscale"

PL_KM = {"Mercury": 4879, "Venus": 12104, "Mars": 6792, "Jupiter": 142984, "Saturn": 120536, "Uranus": 51118, "Neptune": 49528}
PL_ORDER = ["Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
EARTH_KM, MOON_KM = 12742, 3474.8
GAP = {"apogee": 405500 - 6371 - 1737, "mean": 384400 - 6371 - 1737}
GX, GY0, GY1 = 690, 330, 1480  # gap column: Earth surface at GY0, Moon surface (apogee) at GY1

def load(path):
    spec = importlib.util.spec_from_file_location("sc", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def schedule(beats, durs):
    """global arrival time of each planet: spread evenly over the beat that adds it"""
    arr, acc = {}, 0.0
    for b, d in zip(beats, durs):
        add = b["vis"].get("add", [])
        for i, n in enumerate(add): arr[n] = acc + 0.3 + (d - 0.8) * i / max(1, len(add))
        acc += d
    return arr

def gap_vis(img, v, th, gt, t, dur, arr):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    s = (GY1 - GY0) / GAP["apogee"]
    moon_mode = v.get("moon", "apogee")
    mp = easeio((t - 1.0) / 1.5) if moon_mode == "mean" else 0.0
    gap_px = lerp(GAP["apogee"], GAP["mean"], mp) * s
    d = ImageDraw.Draw(img)
    # Earth (to scale) at top, Moon at bottom
    er = EARTH_KM / 2 * s; mr = MOON_KM / 2 * s
    R.paste_c(img, R.radial(140, [(0, (120, 180, 255, 160)), (1, (60, 120, 255, 0))]), GX, GY0 - er)
    R.paste_c(img, R.earth_sprite(max(6, int(er)), glow=None), GX, GY0 - er)
    my = GY0 + gap_px + mr
    R.paste_c(img, R.radial(110, [(0, (230, 230, 240, 150)), (1, (200, 200, 220, 0))]), GX, my)
    R.paste_c(img, R.planet_sprite(max(4, int(mr)), (185, 185, 190)), GX, my)
    d = ImageDraw.Draw(img)
    d.line([(GX - 260, GY0), (GX + 260, GY0)], fill=(90, 140, 255), width=2)
    d.line([(GX - 260, GY0 + gap_px), (GX + 260, GY0 + gap_px)], fill=(200, 200, 215), width=2)
    d.text((GX + 270, GY0 - er), "EARTH", font=F(34, "Black"), fill=(130, 180, 255), anchor="lm")
    d.text((GX + 270, my), "MOON", font=F(34, "Black"), fill=(220, 220, 230), anchor="lm")
    # ghost outlines: where the planets will go (hook teases the answer)
    if v.get("ghost"):
        yg = GY0; dg = ImageDraw.Draw(img)
        for n in PL_ORDER:
            h = PL_KM[n] * s
            if not (n in arr and gt >= arr[n]): K.dashed_circle(dg, GX, yg + h / 2, max(3, h / 2), (150, 170, 200), 3)
            yg += h
        dg.text((GX, GY0 + 0.4 * (GY1 - GY0)), "?", font=F(160, "Black"), fill=acc, anchor="mm") if not arr or gt < min(arr.values()) else None
    # stacked planets
    y = GY0; total = 0
    for n in PL_ORDER:
        if n not in arr or gt < arr[n]: continue
        u = ease((gt - arr[n]) / 0.45)
        h = PL_KM[n] * s; cy = lerp(-200, y + h / 2, u)
        col = R.PCOL[n]
        if n == "Saturn":
            d = ImageDraw.Draw(img); d.ellipse([GX - h * 1.1, cy - h * 0.18, GX + h * 1.1, cy + h * 0.18], outline=(225, 205, 150), width=max(2, int(h * 0.05)))
        R.paste_c(img, R.planet_sprite(max(2, int(h / 2)), col, light=(-0.8, -0.4)), GX, cy)
        d = ImageDraw.Draw(img)
        lx = GX - max(h / 2, 20) - 30
        if n == "Saturn": lx = GX - h * 1.1 - 20
        d.text((lx, cy), n, font=F(36 if h > 40 else 28, "ExtraBold"), fill=col, anchor="rm")
        y += h; total += PL_KM[n]
    # overflow marker
    over = y - (GY0 + gap_px)
    if over > 1:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([GX - 200, GY0 + gap_px, GX + 200, y], fill=(255, 70, 70, 110)); img.alpha_composite(lay)
    return total, gap_px / s

def inside_vis(img, v, th, gt, t, dur):
    acc = tuple(th["accent"]); cx, cy = W / 2, 900; Rb = 380
    R.paste_c(img, R.planet_sprite(Rb, tuple(v.get("big_col", (255, 190, 90))), light=(-0.7, -0.4)), cx, cy)
    rs = max(2, Rb * v["small_r_km"] / v["big_r_km"])
    n = int(v.get("count", 1) * easeio((t - 0.4) / max(1.0, dur * 0.7)))
    rng = random.Random(3); d = ImageDraw.Draw(img)
    for i in range(min(n, 900)):
        a = rng.uniform(0, 2 * math.pi); r = Rb * math.sqrt(rng.random()) * 0.95
        x, y = cx + r * math.cos(a), cy + r * math.sin(a); d.ellipse([x - rs, y - rs, x + rs, y + rs], fill=tuple(v.get("small_col", (90, 140, 255))))
    text(img, (W / 2, 330), f"{n:,}", 140, acc)

# ---- scale02: "storm" — Jupiter with banded clouds; zoom from the whole planet (zoom 0) to the Great Red Spot (zoom 1);
# the spot's width follows the year (1880: 41,000 km -> 2017: 16,000 km, linear between); 'earths' = Earth discs dropped inside, to scale.
JUP_KM, GRS_LAT = 142984, -0.37
BANDS2 = [(-1.0, (196, 170, 140)), (-0.62, (222, 205, 178)), (-0.47, (176, 128, 96)), (-0.28, (232, 220, 196)), (-0.12, (190, 150, 115)),
          (0.06, (236, 226, 204)), (0.2, (170, 120, 90)), (0.38, (225, 210, 185)), (0.55, (186, 150, 120)), (0.75, (214, 196, 170))]
def grs_width(year): return lerp(41000, 16000, max(0, min(1, (year - 1880) / (2017 - 1880))))
def storm_vis(img, v, th, t, dur, beat_p):
    z = lerp(v.get("z0", 1.0), v.get("z1", v.get("z0", 1.0)), beat_p)
    year = lerp(v.get("y0", 2017), v.get("y1", v.get("y0", 2017)), beat_p)
    k0, k1 = 840 / JUP_KM, 470 / 16000
    k = k0 * (k1 / k0) ** z                      # px per km
    cx, cy = W / 2, 900
    Rj = JUP_KM / 2 * k; jx, jy = cx, cy - GRS_LAT * Rj   # spot at screen centre
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (lat, col) in enumerate(BANDS2):
        top = jy + lat * Rj; nxt = BANDS2[i + 1][0] if i + 1 < len(BANDS2) else 1.0
        wob = 6 * math.sin(t * 0.8 + i)
        d.rectangle([0, top + wob, W, jy + nxt * Rj + wob], fill=col + (255,))
    for j in range(40):  # thin turbulent streaks
        rr = random.Random(j); lat = rr.uniform(-0.9, 0.9); y = jy + lat * Rj
        x0 = (rr.uniform(0, W) + t * 30 * (1 if lat > 0 else -1)) % (W + 400) - 200
        d.line([(x0, y), (x0 + rr.uniform(80, 300), y + rr.uniform(-4, 4))], fill=(255, 245, 225, 70), width=max(2, int(Rj * 0.006)))
    gw = grs_width(year) * k; gh = gw * 0.82
    for q in range(6, 0, -1):
        f = q / 6; c = mix((150, 50, 30), (225, 120, 80), 1 - f)
        d.ellipse([cx - gw / 2 * f, cy - gh / 2 * f, cx + gw / 2 * f, cy + gh / 2 * f], fill=c + (255,))
    for q in range(3):  # swirl
        a0 = t * 40 + q * 120
        d.arc([cx - gw * 0.38, cy - gh * 0.38, cx + gw * 0.38, cy + gh * 0.38], a0, a0 + 70, fill=(250, 170, 130, 200), width=max(2, int(gw * 0.015)))
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([jx - Rj, jy - Rj, jx + Rj, jy + Rj], fill=255)
    lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m))))
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    # Earths dropped in, side by side across the spot, to scale
    n = v.get("earths", 0); n = max(1, int(grs_width(year) / 12742)) if n == "auto" else n; er = 12742 / 2 * k
    if n and er > 3:
        u = ease((t - 0.3) / 0.6) if v.get("drop") else 1.0
        for i in range(int(n)):
            ex = cx + (i - (n - 1) / 2) * 2 * er
            ey = lerp(cy - 900, cy, u)
            R.paste_c(img, R.earth_sprite(max(4, int(er)), glow=None), ex, ey)
    d = ImageDraw.Draw(img)
    if z > 0.6:
        d.line([(cx - gw / 2, cy + gh / 2 + 40), (cx + gw / 2, cy + gh / 2 + 40)], fill=(255, 255, 255), width=4)
        for xx in (cx - gw / 2, cx + gw / 2): d.line([(xx, cy + gh / 2 + 25), (xx, cy + gh / 2 + 55)], fill=(255, 255, 255), width=4)
        text(img, (cx, cy + gh / 2 + 95), f"{grs_width(year):,.0f} km  ·  {grs_width(year) / 12742:.1f} Earths", 44, (255, 255, 255), w="ExtraBold")
    if v.get("show_year"):
        text(img, (W / 2, 420), f"{int(year)}", 110, tuple(th["accent2"]), stroke=4)
    if z < 0.4 and v.get("label_planet"):
        text(img, (cx, jy - Rj - 40 if jy - Rj > 380 else 420), "JUPITER · 11 Earths wide", 46, (255, 230, 200), w="ExtraBold")

# ---- scale03: "starinside" — a real star (EBLM J0555-57Ab) drawn TO SCALE inside Jupiter; modes: inside (star drops into Jupiter's disc),
# balance (1 star vs a pile of 85 Jupiters on a beam), saturn (star beside Saturn, same size), limit (mass bar 0–100 Jupiters, fusion line ~80).
JUP_R3, STAR_R3, SAT_R3 = 71492, 59000, 58232
def starinside_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "inside"); cx, cy = W / 2, 930
    if mode == "inside":
        Rj = 400; R.paste_c(img, R.jup10(Rj, 0.0), cx, cy)
        u = ease((t - 0.2) / 0.7) if v.get("drop") else 1.0
        rs = Rj * STAR_R3 / JUP_R3; sy = lerp(cy - 1100, cy, u)
        spr = R.jup10(rs, 1.0).copy(); m_ = Image.new("L", spr.size, 0); c_ = spr.width / 2
        ImageDraw.Draw(m_).ellipse([c_ - rs - 5, c_ - rs - 5, c_ + rs + 5, c_ + rs + 5], fill=255)
        spr.putalpha(Image.fromarray(np.minimum(np.asarray(spr.getchannel("A")), np.asarray(m_)))); R.paste_c(img, spr, cx, sy)
        text(img, (cx, sy), "STAR", 70, (90, 20, 10), w="Black", a=u)
        d = ImageDraw.Draw(img); R.dash_circle10(d, cx, cy, Rj, (255, 235, 200), 4)
        text(img, (cx, cy + Rj + 60), "dashed: Jupiter", 40, (255, 225, 190), w="ExtraBold")
    elif mode == "balance":
        ang = 0.0
        px, py, L = cx, 1080, 400
        d = ImageDraw.Draw(img)
        d.polygon([(px, py), (px - 60, py + 160), (px + 60, py + 160)], fill=(120, 125, 150))
        lx, ly = px - L * math.cos(ang), py - L * math.sin(ang); rx, ry = px + L * math.cos(ang), py + L * math.sin(ang)
        d.line([(lx, ly), (rx, ry)], fill=(200, 205, 225), width=12)
        R.paste_c(img, R.jup10(120, 1.0), rx, ry - 130)   # the star, heavy side goes down (right)
        rng = random.Random(5); n = int(85 * ease((t - 0.1) / 0.9))
        for i in range(n):
            row = int((math.sqrt(8 * i + 1) - 1) / 2); col = i - row * (row + 1) // 2
            R.paste_c(img, R.jup10(12, 0.0), lx - row * 13 + col * 26, ly - 40 - (12 - row) * 23)
        text(img, (lx, ly + 90), f"{n} Jupiters", 46, (240, 200, 150), w="ExtraBold")
        text(img, (rx, ry + 90), "1 star", 46, acc, w="ExtraBold")
        text(img, (cx, py + 230), "balanced", 52, (255, 255, 255), a=ease((t - 1.0) / 0.4))
    elif mode == "saturn":
        k = 330 / STAR_R3
        R.paste_c(img, R.jup10(STAR_R3 * k * 0.42, 1.0), cx - 250, cy - 160)
        sr = SAT_R3 * k * 0.42; sx, sy = cx + 250, cy - 160
        d = ImageDraw.Draw(img); d.ellipse([sx - sr * 1.9, sy - sr * 0.4, sx + sr * 1.9, sy + sr * 0.4], outline=(225, 205, 150), width=8)
        R.paste_c(img, R.planet_sprite(int(sr), (225, 205, 150), light=(-0.8, -0.4)), sx, sy)
        d = ImageDraw.Draw(img); d.arc([sx - sr * 1.9, sy - sr * 0.4, sx + sr * 1.9, sy + sr * 0.4], 0, 180, fill=(225, 205, 150), width=8)
        text(img, (cx - 250, cy + 60), "the star", 44, acc, w="ExtraBold"); text(img, (cx + 250, cy + 60), "Saturn", 44, (225, 205, 150), w="ExtraBold")
        text(img, (cx - 250, cy + 120), "≈ 118,000 km", 36, (230, 230, 240), w="Bold"); text(img, (cx + 250, cy + 120), "116,464 km", 36, (230, 230, 240), w="Bold")
    elif mode == "limit":
        x0, x1, y = 110, W - 110, 980; d = ImageDraw.Draw(img)
        def mx(m): return lerp(x0, x1, m / 100)
        d.rounded_rectangle([x0, y - 22, x1, y + 22], 22, fill=(45, 40, 60))
        p = easeio((t - 0.2) / max(0.8, dur * 0.6)); m = 85 * p
        d.rounded_rectangle([x0, y - 22, max(x0 + 44, mx(m)), y + 22], 22, fill=acc)
        for mm, lab in [(1, "Jupiter"), (13, "brown dwarf"), (80, "STAR")]:
            x = mx(mm); d.line([(x, y - 60), (x, y + 60)], fill=(255, 255, 255), width=4)
            d.text((x, y - 90 if mm != 13 else y + 100), lab, font=F(36, "ExtraBold"), fill=(255, 255, 255) if mm != 80 else acc2, anchor="mm")
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([mx(75), y - 40, mx(83), y + 40], fill=acc2 + (90,)); img.alpha_composite(lay)
        R.paste_c(img, R.jup10(90, 1.0 if m > 78 else 0.3), mx(m), y - 230)
        text(img, (W / 2, y + 220), f"{m:.0f} Jupiter masses", 64, (255, 255, 255))
        text(img, (W / 2, y + 300), "hydrogen fusion line ≈ 80", 40, acc2, w="ExtraBold")

# ---- scale04: "thinring" — Saturn's rings: 273,000 km across vs about 10 m thick. modes: edge (hairline across the screen + magnifier with a
# 3-storey building beside the ring band) | wide (tilted Saturn + rings vs the Earth–Moon distance, to scale) | zoom (log zoom on the edge,
# field-of-view counter) | paper (paper-thin rings would still be 2.7 km wide: strip over a skyline to scale) | tilt (rings close to edge-on,
# year counter 2017 -> 2025).
SAT_R4 = 60268
def saturn4(img, cx, cy, r, tilt):
    s = math.sin(math.radians(max(0.15, tilt)))
    def rings(front):
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for nm, r0, r1, col, op in R.RINGS11:
            for j in range(6):
                rr = r * lerp(r0, r1, (j + 0.5) / 6); w_ = max(2, int(r * (r1 - r0) / 6 * s * 1.1 + 2)) if s > 0.05 else 2
                box = [cx - rr, cy - rr * s, cx + rr, cy + rr * s]
                dl.arc(box, 0 if front else 180, 180 if front else 360, fill=col + (int(255 * op),), width=max(2, int(r * (r1 - r0) / 6) if s > 0.2 else 3))
        img.alpha_composite(lay)
    rings(False)
    R.paste_c(img, R.planet_sprite(int(r), (226, 204, 150), light=(-0.8, -0.5)), cx, cy)
    rings(True)
def thinring_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "edge"); cx, cy = W / 2, 930
    d = ImageDraw.Draw(img)
    if mode == "edge":
        d.line([(0, cy), (W, cy)], fill=R.CREAM11, width=2)
        mr = 330; mx, my = cx, cy
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(6, 8, 22, 245))
        bh = 260  # 10 m = 260 px inside the magnifier
        dl.rectangle([mx - mr, my - bh / 2, mx + mr, my + bh / 2], fill=R.CREAM11 + (70,))
        rng = random.Random(4)
        for i in range(160):
            x = mx + rng.uniform(-mr, mr); y = my + rng.uniform(-bh / 2 + 10, bh / 2 - 10); s_ = 10 ** rng.uniform(-0.3, 1.5)
            sh = int(205 + 40 * rng.random()); dl.ellipse([x - s_, y - s_ * 0.8, x + s_, y + s_ * 0.8], fill=(sh, sh - 6, sh - 24, 255))
        bx = mx + 70; bw = 150
        dl.rectangle([bx, my + bh / 2 - bh, bx + bw, my + bh / 2], fill=(60, 72, 110, 255), outline=(170, 180, 215, 255), width=4)
        for fl in range(3):
            for wn in range(3): dl.rectangle([bx + 18 + wn * 45, my - bh / 2 + 22 + fl * 84, bx + 46 + wn * 45, my - bh / 2 + 60 + fl * 84], fill=(255, 210, 130, 255))
        m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=255)
        lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m))))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        d.ellipse([mx - mr, my - mr, mx + mr, my + mr], outline=acc, width=8)
        d.line([(mx + mr + 30, my - bh / 2), (mx + mr + 30, my + bh / 2)], fill=acc2, width=6)
        for yy in (my - bh / 2, my + bh / 2): d.line([(mx + mr + 14, yy), (mx + mr + 46, yy)], fill=acc2, width=6)
        text(img, (mx + mr + 30, my - bh / 2 - 50), "10 m", 52, acc2)
        text(img, (W / 2, cy + mr + 70), "the ring, edge-on (magnified)", 38, (230, 232, 240), w="ExtraBold")
    elif mode == "wide":
        k = 520 / 136775; saturn4(img, cx, 800, SAT_R4 * k, 22)
        y = 1240; x0 = 50
        for i, (lab, km, col) in enumerate([("main rings, edge to edge: 273,000 km", 273550, R.CREAM11), ("Earth to the Moon: 384,400 km", 384400, (140, 190, 255))]):
            p = ease((t - 0.3 - i * 0.8) / 0.8); L = (W - 100) * km / 384400 * p; yy = y + i * 130
            d.rounded_rectangle([x0, yy - 16, x0 + max(20, L), yy + 16], 16, fill=col)
            d.text((x0, yy - 50), lab, font=F(34, "ExtraBold"), fill=col, anchor="lm")
        d.text((W / 2, y + 230), "same scale", font=F(30, "Bold"), fill=(170, 175, 200), anchor="mm")
    elif mode == "zoom":
        p = easeio((t - 0.2) / max(0.8, dur * 0.8))
        pxm = math.exp(lerp(math.log(1000 / 2.8e8), math.log(1000 / 40.0), p)); th_ = max(2, 10 * pxm); half = 1.365e8 * pxm
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle([max(-10, cx - half), cy - th_ / 2, min(W + 10, cx + half), cy + th_ / 2], fill=R.CREAM11 + (110 if th_ > 6 else 255,))
        if pxm > 0.4:
            rng = random.Random(5)
            for i in range(500):
                s_ = 10 ** rng.uniform(-2, 0.7); r_ = max(0.8, s_ * pxm / 2); x = rng.uniform(0, W); y = cy + rng.uniform(-5, 5) * pxm
                sh = int(200 + 40 * rng.random()); dl.ellipse([x - r_, y - r_ * 0.8, x + r_, y + r_ * 0.8], fill=(sh, sh - 8, sh - 25, 255))
        img.alpha_composite(lay)
        if half * 2 < W - 60:
            R.paste_c(img, R.planet_sprite(max(2, int(SAT_R4 * 1000 * pxm)), (226, 204, 150)), cx, cy)
        view = W / pxm; s = f"{view / 1000:,.0f} km" if view > 5000 else f"{view:,.0f} m"
        text(img, (W / 2, 1290), "view: " + s + " wide", 56, acc2)
    elif mode == "paper":
        y = 1080; L = W - 120; pxm = L / 2730.0
        rng = random.Random(9); x = 60
        while x < W - 60:
            bw = rng.uniform(30, 70); bh = rng.choice([rng.uniform(60, 120), rng.uniform(150, 330)]) * pxm
            d.rectangle([x, y + 60 - bh, x + bw, y + 60], fill=(50, 58, 90)); x += bw + rng.uniform(2, 10)
        d.rectangle([0, y + 60, W, y + 75], fill=(30, 34, 55))
        p = ease((t - 0.3) / 1.0)
        d.rectangle([W / 2 - L / 2 * p, y - 400, W / 2 + L / 2 * p, y - 396], fill=(255, 255, 255))
        d.line([(60, y - 340), (W - 60, y - 340)], fill=acc2, width=4)
        for xx in (60, W - 60): d.line([(xx, y - 360), (xx, y - 320)], fill=acc2, width=4)
        text(img, (W / 2, y - 290), "2.7 km", 90, acc2)
        text(img, (W / 2, y - 470), "a ring as thin as paper (0.1 mm)", 40, (255, 255, 255), w="ExtraBold")
        text(img, (W / 2, y + 130), "city skyline, same scale", 32, (170, 175, 200), w="Bold")
    elif mode == "tilt":
        p = easeio((t - 0.2) / max(0.8, dur * 0.7)); tilt = lerp(27, 0.3, p); yr = lerp(2017, 2025, p)
        saturn4(img, cx, 880, 230, tilt)
        text(img, (W / 2, 1270), f"{yr:.0f}", 110, acc2)
        text(img, (W / 2, 1365), "as seen from Earth", 38, (230, 232, 240), w="ExtraBold")

SUN_KM5, EARTH_KM5 = 1392000, 12742
_fill5 = {}
def _fill_pts5(R_, er):
    key = (int(R_), round(er, 2))
    if key not in _fill5:
        pts = []; dx = 2 * er; dy = math.sqrt(3) * er; j = 0; y = -R_ + er
        while y < R_:
            x = -R_ + er + (er if j % 2 else 0)
            while x < R_:
                if x * x + y * y < (R_ - er) ** 2: pts.append((x, y))
                x += dx
            y += dy; j += 1
        pts.sort(key=lambda p: -p[1]); _fill5[key] = pts
    return _fill5[key]

def fillsun_vis(img, v, th, t, dur, bp):
    """the Sun TO SCALE against Earth: mode hook (Sun + tiny Earth beside it) | row (109 Earths across the diameter) | fill (Earths pour in,
    counter to 1.3 million by volume; 2D slice is illustrative) | door (Sun = a 2 m front door, Earth = an 18 mm coin)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy = (W / 2 if mode != "hook" else 470), 900
    R_ = 420; er = R_ * EARTH_KM5 / SUN_KM5
    d = ImageDraw.Draw(img)
    if mode in ("hook", "row", "fill"):
        R.paste_c(img, R.sun_sprite(R_), cx, cy)
        d = ImageDraw.Draw(img)
    if mode == "hook":
        ex = cx + R_ + 60; R.paste_c(img, R.earth_sprite(max(4, int(er * 1.0)), glow=None), ex, cy)
        d = ImageDraw.Draw(img); d.ellipse([ex - 28, cy - 28, ex + 28, cy + 28], outline=acc2, width=4)
        d.line([(ex, cy - 28), (ex - 10, cy - 120)], fill=acc2, width=4); text(img, (ex - 20, cy - 150), "EARTH", 40, acc2)
        text(img, (W / 2, cy + R_ + 80), "to scale", 36, (230, 232, 240), w="ExtraBold")
    elif mode == "row":
        n = int(109 * min(1, bp * 1.1)); x0 = cx - R_ + (2 * R_ - 109 * 2 * er) / 2
        d = ImageDraw.Draw(img)
        for k in range(n):
            x = x0 + er + k * 2 * er; d.ellipse([x - er, cy - er, x + er, cy + er], fill=(40, 110, 230) if k % 2 else (120, 200, 255))
        text(img, (W / 2, cy + R_ + 70), "each dot = 1 Earth, to scale", 36, (230, 232, 240), w="ExtraBold")
        d = ImageDraw.Draw(img); d.rounded_rectangle([cx - 150, cy + 30, cx + 150, cy + 130], 20, fill=(10, 10, 20))
        d.text((cx, cy + 80), f"{n} / 109", font=F(64, "Black"), fill=acc2, anchor="mm")
    elif mode == "fill":
        pts = _fill_pts5(R_, er * 2.2); n = int(len(pts) * bp)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = er * 2.2 * 0.9
        for (x, y) in pts[:n]:
            dl.ellipse([cx + x - rr, cy + y - rr, cx + x + rr, cy + y + rr], fill=(70, 130, 230, 255), outline=(170, 210, 255, 255))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        cnt = v.get("count", 1300000) * bp
        d.rounded_rectangle([cx - 330, cy - 70, cx + 330, cy + 70], 26, fill=(10, 10, 20, 230))
        d.text((cx, cy), f"{cnt:,.0f}", font=F(110, "Black"), fill=acc2, anchor="mm")
        text(img, (W / 2, cy + R_ + 70), "Earths, by volume (dots enlarged)", 36, (230, 232, 240), w="ExtraBold")
    elif mode == "door":
        dh = 900; dw = 420; x0, y0 = 270, cy - dh / 2 + 60
        d.rectangle([x0 - 24, y0 - 24, x0 + dw + 24, y0 + dh], fill=(60, 40, 30))
        d.rectangle([x0, y0, x0 + dw, y0 + dh], fill=(120, 80, 50))
        for k in range(2):
            for j in range(3): d.rectangle([x0 + 40 + k * 190, y0 + 40 + j * 280, x0 + 190 + k * 190, y0 + 260 + j * 280], outline=(90, 60, 38), width=6)
        d.ellipse([x0 + dw - 60, y0 + dh / 2 - 15, x0 + dw - 30, y0 + dh / 2 + 15], fill=(220, 190, 90))
        sa = ease((t - 0.3) / 0.6); sr_ = dh / 2; scx, scy = x0 + dw / 2, y0 + dh / 2
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([scx - sr_, scy - sr_, scx + sr_, scy + sr_], fill=(255, 190, 60, int(70 * sa)), outline=(255, 200, 60, int(255 * sa)), width=8)
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        er_px = dh / 2 / 109.2; xc = x0 + dw + 190; yc = y0 + dh - 120
        R.paste_c(img, R.earth_sprite(max(4, int(er_px)), glow=None), xc, yc)
        d = ImageDraw.Draw(img); d.ellipse([xc - 36, yc - 36, xc + 36, yc + 36], outline=acc2, width=4)
        text(img, (xc, yc - 80), "EARTH", 40, acc2); text(img, (xc, yc + 80), "≈ 18 mm", 40, (255, 255, 255))
        d.line([(x0 + dw + 60, y0), (x0 + dw + 60, y0 + dh)], fill=acc, width=5)
        text(img, (x0 + dw + 120, y0 + 60), "SUN = 2 m", 40, acc, anchor="lm")


# ---- scale06: Pluto vs the contiguous United States (hand-traced, simplified outline; equirectangular at 39°N) ----
US6 = [(-124.7, 48.4), (-124.0, 46.3), (-124.2, 43.0), (-124.4, 40.4), (-122.4, 37.8), (-120.6, 34.6), (-117.1, 32.5), (-114.7, 32.7),
       (-111.0, 31.3), (-108.2, 31.3), (-106.5, 31.8), (-104.5, 29.6), (-103.0, 29.0), (-101.4, 29.8), (-99.5, 27.5), (-97.4, 25.9),
       (-97.4, 27.8), (-94.7, 29.4), (-91.0, 29.2), (-89.4, 29.0), (-89.6, 30.2), (-87.5, 30.3), (-85.0, 29.7), (-83.0, 29.0), (-82.6, 27.5),
       (-81.8, 26.0), (-80.4, 25.2), (-80.0, 26.8), (-81.2, 29.9), (-81.4, 30.7), (-80.9, 32.0), (-79.1, 33.4), (-77.9, 34.0), (-75.5, 35.2),
       (-76.0, 37.0), (-75.0, 38.5), (-74.0, 40.5), (-72.0, 41.0), (-70.0, 41.6), (-70.6, 42.6), (-70.2, 43.7), (-67.0, 44.8), (-67.8, 47.1),
       (-69.2, 47.4), (-71.5, 45.0), (-74.9, 45.0), (-76.9, 43.6), (-79.0, 43.3), (-79.2, 42.5), (-82.5, 41.7), (-83.1, 42.3), (-82.4, 43.0),
       (-82.5, 45.3), (-84.6, 46.4), (-88.4, 48.3), (-89.6, 48.0), (-95.2, 49.0), (-123.0, 49.0), (-122.8, 48.2)]
PLUTO_KM6, MOON_KM6, US_KM6 = 2377, 3475, 4500
def us_poly6(cx, cy, kpx):
    """kpx = pixels per km; returns screen polygon centred on (cx, cy)"""
    c = math.cos(math.radians(39)); pts = [(lo * c * 111.32, la * 110.57) for lo, la in US6]
    mx = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2; my = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    f = US_KM6 / (max(p[0] for p in pts) - min(p[0] for p in pts))  # outline width normalised to ~4,500 km coast to coast
    return [(cx + (x - mx) * f * kpx, cy - (y - my) * f * kpx) for x, y in pts]

def pluto6(r):
    """Pluto: tan/cream with the pale heart-shaped plain (Tombaugh Regio, simplified) and a darker equatorial band"""
    r = max(4, int(r)); img = R.planet_sprite(r, (196, 160, 128), light=(-0.75, -0.35)).copy()
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); c = img.width / 2
    dl.ellipse([c - r * 0.95, c + r * 0.05, c + r * 0.95, c + r * 0.55], fill=(110, 70, 55, 120))
    hx, hy, hs = c + 0.15 * r, c + 0.05 * r, 0.62
    for ox in (-0.16, 0.16):
        dl.ellipse([hx + (ox - 0.2) * r * hs / 0.62, hy - 0.18 * r, hx + (ox + 0.2) * r * hs / 0.62, hy + 0.18 * r], fill=(240, 228, 210, 130))
    dl.polygon([(hx - 0.34 * r, hy + 0.05 * r), (hx + 0.34 * r, hy + 0.05 * r), (hx, hy + 0.45 * r)], fill=(240, 228, 210, 130))
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([c - r, c - r, c + r, c + r], fill=255)
    lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m))))
    img.alpha_composite(lay); return img

def mapfit_vis(img, v, th, t, dur, bp):
    """Pluto TO SCALE against the contiguous US: mode hook (map + Pluto dropped on it) | ruler (two bars: 2,377 vs ~4,500 km) |
    moon (Moon vs Pluto over the map) | trip (Earth -> Pluto, New Horizons year counter 2006 -> 2015)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy = W / 2, 920
    kpx = 920 / US_KM6
    if mode in ("hook", "ruler", "moon"):
        poly = us_poly6(cx, cy, kpx)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.polygon(poly, fill=(40, 90, 70, 235), outline=(140, 220, 170, 255)); dl.line(poly + [poly[0]], fill=(140, 220, 170, 255), width=4)
        img.alpha_composite(lay)
        if mode != "moon": text(img, (cx, cy + 330), "USA (lower 48), outline simplified", 32, (200, 230, 210), w="Bold")
    if mode == "hook":
        drop = ease((t - 0.0) / 0.5) if v.get("drop") else 1.0
        R.paste_c(img, pluto6(PLUTO_KM6 / 2 * kpx), cx + 30, cy + 20 - (1 - drop) * 500)
        d = ImageDraw.Draw(img); d.text((cx + 30, cy + 20 - (1 - drop) * 500), "PLUTO", font=F(52, "Black"), fill=(40, 25, 20), anchor="mm")
    elif mode == "ruler":
        d = ImageDraw.Draw(img); y1, y2 = 1340, 1440; x0 = cx - US_KM6 / 2 * kpx
        d.rounded_rectangle([x0, y1 - 22, x0 + US_KM6 * kpx * min(1, bp * 1.3), y1 + 22], 16, fill=(140, 220, 170))
        d.rounded_rectangle([x0, y2 - 22, x0 + PLUTO_KM6 * kpx * min(1, bp * 1.3), y2 + 22], 16, fill=acc)
        d.text((x0 + 10, y1), "USA ≈ 4,500 km", font=F(32, "Black"), fill=(10, 30, 20), anchor="lm")
        d.text((x0 + 10, y2), "PLUTO 2,377 km", font=F(32, "Black"), fill=(40, 20, 10), anchor="lm")
        R.paste_c(img, pluto6(PLUTO_KM6 / 2 * kpx), x0 + PLUTO_KM6 / 2 * kpx, cy, ease((t - 0.3) / 0.5))
    elif mode == "moon":
        R.paste_c(img, R.planet_sprite(int(MOON_KM6 / 2 * kpx), (185, 185, 190), light=(-0.7, -0.4)), cx - 175, cy - 40)
        R.paste_c(img, pluto6(PLUTO_KM6 / 2 * kpx), cx + 285, cy + 90)
        text(img, (cx - 175, cy - 40), "MOON", 50, (40, 40, 45)); text(img, (cx + 285, cy + 90), "PLUTO", 46, (40, 25, 20))
        text(img, (cx - 230, cy - 440), "3,475 km", 44, (230, 230, 240)); text(img, (cx + 285, cy + 370), "2,377 km", 44, acc)
    elif mode == "trip":
        d = ImageDraw.Draw(img); y = 980; xa, xb = 150, 930
        R.paste_c(img, R.earth_sprite(30, glow=None), xa, y); R.paste_c(img, pluto6(16), xb, y)
        for k in range(0, 60, 2):
            d = ImageDraw.Draw(img); d.line([(lerp(xa + 40, xb - 30, k / 60), y), (lerp(xa + 40, xb - 30, (k + 1) / 60), y)], fill=(150, 160, 190), width=4)
        px = lerp(xa + 40, xb - 30, bp); R.paste_c(img, R.radial(60, [(0, (255, 255, 255, 255)), (1, acc2 + (0,))]), px, y)
        d = ImageDraw.Draw(img); d.line([(xa + 40, y), (px, y)], fill=acc2, width=6)
        text(img, (xa, y + 70), "EARTH", 36, (140, 190, 255)); text(img, (xb, y + 70), "PLUTO", 36, acc)
        yr = 2006.05 + 9.48 * bp
        d.rounded_rectangle([cx - 300, 1130, cx + 300, 1330], 26, fill=(10, 10, 20))
        d.text((cx, 1190), f"{yr:.1f}", font=F(96, "Black"), fill=acc2, anchor="mm")
        d.text((cx, 1280), "New Horizons, 2006 → 2015", font=F(34, "Bold"), fill=(220, 225, 240), anchor="mm")

# ---- scale07: the solar system inside M87*'s event horizon (TO SCALE: horizon radius 128.3 AU; Schwarzschild, 6.5 billion Suns) ----
RS_AU7 = 128.34
ORB7 = [("Mercury", 0.387), ("Venus", 0.723), ("Earth", 1.0), ("Mars", 1.524), ("Jupiter", 5.203), ("Saturn", 9.537), ("Uranus", 19.19), ("Neptune", 30.07)]
def bh7(img, cx, cy, rpx, t, a=1.0):
    """event horizon disc of radius rpx: warm photon ring + lensed glow, black inside"""
    if rpx < 2: return
    g = int(rpx * 3.2)
    R.paste_c(img, R.radial(g, [(0, (0, 0, 0, 0)), (0.30, (0, 0, 0, 0)), (0.33, (255, 200, 120, int(220 * a))), (0.40, (255, 120, 50, int(130 * a))),
                                  (0.62, (180, 60, 30, int(40 * a))), (1, (120, 40, 20, 0))]), cx, cy)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.ellipse([cx - rpx, cy - rpx, cx + rpx, cy + rpx], fill=(0, 0, 0, int(255 * a)))
    sh = 0.5 + 0.5 * math.sin(t * 1.3)
    dl.arc([cx - rpx * 1.04, cy - rpx * 1.04, cx + rpx * 1.04, cy + rpx * 1.04], 150, 390, fill=(255, 235, 190, int((150 + 80 * sh) * a)), width=max(2, int(rpx * 0.03)))
    img.alpha_composite(lay)

def solar7(img, cx, cy, k, t, upto=30.07, a=1.0, labels=True):
    """orbits to scale (k px per AU) + planets on them; the Sun as a glow point"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i, (n, au) in enumerate(ORB7):
        if au > upto: continue
        r = au * k
        if r < 3: continue
        dl.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(120, 170, 255, int(170 * a)), width=2)
        ang = t * 0.4 / math.sqrt(au) + i * 1.7
        px, py = cx + r * math.cos(ang), cy + r * math.sin(ang)
        pr = 4 if au < 3 else 6
        dl.ellipse([px - pr, py - pr, px + pr, py + pr], fill=R.PCOL.get(n, (200, 200, 200)) + (int(255 * a),))
        if labels and n in ("Earth", "Jupiter", "Neptune") and r > 26:
            dl.text((px + 12, py - 12), n, font=F(26, "Bold"), fill=(220, 230, 255, int(255 * a)), anchor="lm")
    img.alpha_composite(lay)
    R.paste_c(img, R.radial(36, [(0, (255, 250, 220, int(255 * a))), (0.3, (255, 210, 120, int(200 * a))), (1, (255, 160, 60, 0))]), cx, cy)

def bhfit_vis(img, v, th, t, dur, bp):
    """mode hook (black hole + the solar system to scale inside) | zoom (start on the planets, zoom out log until the horizon appears around them)
    | mass (a tiny Sun vs the hole + counter of Suns) | voyager (Voyager 1 line from the Sun, 1977 -> 2026, just crosses the edge) |
    light (a light pulse crosses the diameter, hours counter to 35.6)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy = W / 2, 960
    kfit = 470 / RS_AU7
    if mode == "zoom":
        k = math.exp(lerp(math.log(470 / 31.0), math.log(kfit), bp))
        bh7(img, cx, cy, RS_AU7 * k, t, a=ease((bp - 0.35) / 0.4))
        solar7(img, cx, cy, k, t)
        if bp > 0.8: text(img, (cx, cy + RS_AU7 * k + 70), "event horizon, to scale", 36, acc, w="ExtraBold", a=ease((bp - 0.8) / 0.2))
        return
    if mode == "voyager":
        bh7(img, cx, cy, RS_AU7 * kfit * 0.8, t); k = kfit * 0.8
        solar7(img, cx, cy, k, t, labels=False)
        dist = 173.1 * bp; ang = math.radians(-35)
        x1, y1 = cx + dist * k * math.cos(ang), cy + dist * k * math.sin(ang)
        d = ImageDraw.Draw(img); d.line([(cx, cy), (x1, y1)], fill=acc2, width=4)
        R.paste_c(img, R.radial(40, [(0, (255, 255, 255, 255)), (1, acc2 + (0,))]), x1, y1)
        out = dist > RS_AU7
        text(img, (x1 - 40, y1 - 50), "VOYAGER 1", 34, acc2, anchor="mm")
        yr = 1977.7 + (2026.9 - 1977.7) * bp
        d.rounded_rectangle([cx - 300, 1330, cx + 300, 1500], 26, fill=(10, 8, 16))
        d.text((cx, 1385), f"{int(yr)}", font=F(84, "Black"), fill=acc2, anchor="mm")
        d.text((cx, 1460), "OUTSIDE, BARELY" if out else "still inside", font=F(36, "ExtraBold"), fill=(140, 255, 160) if out else (255, 255, 255), anchor="mm")
        return
    bh7(img, cx, cy, RS_AU7 * kfit, t)
    if mode == "hook":
        solar7(img, cx, cy, kfit, t)
        if v.get("rows"):
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = 30.07 * kfit
            for j in range(4):
                x = cx - RS_AU7 * kfit + rr + j * 2 * rr * 1.0 + 6 * j
                q = ease((t - 0.3 - j * 0.35) / 0.4)
                if q > 0: dl.ellipse([x - rr, cy - rr, x + rr, cy + rr], outline=acc + (int(230 * q),), width=4)
            img.alpha_composite(lay)
            text(img, (cx, cy + 300), "Neptune's orbit, 4 times across", 38, acc, w="ExtraBold", a=ease((t - 1.2) / 0.4))
    elif mode == "mass":
        R.paste_c(img, R.sun_sprite(6), cx + 380, cy - 420)
        text(img, (cx + 380, cy - 470), "our Sun", 32, (255, 225, 180), w="Bold")
        d = ImageDraw.Draw(img); n = 6.5e9 * bp
        d.text((cx, cy), f"{n:,.0f}", font=F(84, "Black"), fill=(255, 255, 255), anchor="mm")
        d.text((cx, cy + 80), "Suns of mass", font=F(40, "ExtraBold"), fill=acc, anchor="mm")
        text(img, (cx, cy + 560), "M87*: the first black hole ever photographed (EHT, 2019)", 30, (200, 205, 225), w="SemiBold")
    elif mode == "light":
        p = (t * 0.25) % 1.0; x0 = cx - RS_AU7 * kfit; x = lerp(x0, cx + RS_AU7 * kfit, bp)
        d = ImageDraw.Draw(img); d.line([(x0, cy), (x, cy)], fill=(255, 245, 170), width=5)
        R.paste_c(img, R.radial(70, [(0, (255, 255, 255, 255)), (1, (255, 240, 160, 0))]), x, cy)
        d.text((cx, cy - 120), f"{35.6 * bp:.1f} h", font=F(110, "Black"), fill=(255, 245, 170), anchor="mm")
        d.text((cx, cy + 110), "for light to cross it", font=F(40, "ExtraBold"), fill=(255, 255, 255), anchor="mm")

# ---- scale08: the Moon's whole orbit inside the Sun (Earth at the Sun's centre, everything TO SCALE: Sun r 696,000 km, Moon orbit r 384,400 km) ----
SUN_R8, MOON_A8, MOON_APO8, EARTH_R8, MOON_R8 = 696000, 384400, 405500, 6371, 1737
_sun8 = None
def sun_slice8(img, cx, cy, rpx, t, a=1.0):
    """the Sun as a translucent disc so what's inside shows through: limb glow + soft granulation rings"""
    global _sun8
    if a <= 0: return
    if _sun8 is None:
        _sun8 = R.radial(int(470 * 2.9), [(0, (255, 170, 60, 120)), (0.66, (255, 140, 40, 110)), (0.69, (255, 230, 150, 230)), (0.72, (255, 150, 50, 120)), (1, (255, 100, 20, 0))])
    spr = _sun8 if abs(rpx - 470) < 1 else _sun8.resize((int(rpx * 2.9), int(rpx * 2.9)), Image.BILINEAR)
    R.paste_c(img, spr, cx, cy, a)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rng = random.Random(8)
    for i in range(70):
        ang = rng.uniform(0, 2 * math.pi); rr = rpx * math.sqrt(rng.uniform(0.0, 0.92)); sz = rng.uniform(10, 30) * (1 + 0.15 * math.sin(t * 2 + i))
        x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        dl.ellipse([x - sz * 0.6, y - sz * 0.6, x + sz * 0.6, y + sz * 0.6], fill=(255, 200, 110, 14))
    img.alpha_composite(lay)

def moonorbit_vis(img, v, th, t, dur, bp):
    """mode hook (translucent Sun, Earth at its centre, the Moon's orbit drawn inside, Moon circling) | orbit (zoom in from Earth to the
    Moon's orbit, distance counter) | room (radius bars: 384,400 vs 696,000 km, the 311,600 km to spare highlighted) | trip (an Apollo-pace
    dot crosses the Sun's diameter, days counter to 11.5)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy = W / 2, 930
    rpx = 470; k = rpx / SUN_R8
    if mode == "orbit":
        z = math.exp(lerp(math.log(rpx / 20000.0), math.log(k), min(1.0, bp / 0.7)))  # px per km: start near Earth, end at the hook scale
        sun_slice8(img, cx, cy, rpx, t, a=ease((bp - 0.7) / 0.3))
    else:
        z = k; sun_slice8(img, cx, cy, rpx, t)
    d = ImageDraw.Draw(img)
    mo = MOON_A8 * z
    if mode != "trip":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([cx - mo, cy - mo, cx + mo, cy + mo], outline=acc2 + (230,), width=4)
        img.alpha_composite(lay)
        er = max(5, EARTH_R8 * z); R.paste_c(img, R.earth_sprite(int(er), glow=None), cx, cy)
        ang = -math.pi / 2 + t * 0.6; mx, my = cx + mo * math.cos(ang), cy + mo * math.sin(ang)
        R.paste_c(img, R.planet_sprite(max(7, int(MOON_R8 * z)), (225, 225, 230)), mx, my)
        d = ImageDraw.Draw(img)
        if MOON_R8 * z < 7: d.ellipse([mx - 22, my - 22, mx + 22, my + 22], outline=(255, 255, 255), width=3)
        if mode in ("hook", "orbit"):
            text(img, (cx, cy + mo + 46), "the Moon's orbit", 36, acc2, w="ExtraBold")
            text(img, (cx + 70, cy - 30), "Earth", 30, (170, 210, 255), w="Bold", anchor="lm")
        if mode == "orbit":
            text(img, (W / 2, 1450), f"{MOON_A8 * min(1, bp * 1.6):,.0f} km", 64, acc2)
        if mode == "hook":
            text(img, (W / 2, 1440), "to scale", 36, (230, 232, 240), w="ExtraBold")
    if mode == "room":
        y1, y2 = 1360, 1440; x0 = cx
        ln = MOON_A8 * z * min(1, bp * 1.5); ls = SUN_R8 * z * min(1, bp * 1.5)
        d.line([(x0, cy), (x0 + ls, cy)], fill=acc, width=5); d.line([(x0, cy - 14), (x0 + ln, cy - 14)], fill=acc2, width=5)
        d.rounded_rectangle([100, y1 - 40, 980, y2 + 70], 24, fill=(14, 8, 4))
        d.text((140, y1), "Moon's distance", font=F(34, "Bold"), fill=acc2, anchor="lm"); d.text((940, y1), "384,400 km", font=F(40, "Black"), fill=acc2, anchor="rm")
        d.text((140, y2), "Sun's radius", font=F(34, "Bold"), fill=acc, anchor="lm"); d.text((940, y2), "696,000 km", font=F(40, "Black"), fill=acc, anchor="rm")
        if bp > 0.6:
            q = ease((bp - 0.6) / 0.3)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rectangle([x0 + MOON_A8 * z, cy - 40, x0 + SUN_R8 * z, cy + 40], fill=(140, 255, 160, int(90 * q)))
            img.alpha_composite(lay)
            text(img, (W - 40, cy - 80), "311,600 km", 40, (160, 255, 170), w="Black", a=q, anchor="rm")
            text(img, (W - 40, cy + 80), "to spare", 34, (160, 255, 170), w="ExtraBold", a=q, anchor="rm")
    if mode == "trip":
        x0, x1 = cx - rpx, cx + rpx; x = lerp(x0, x1, bp)
        d.line([(x0, cy), (x, cy)], fill=(255, 255, 255), width=4)
        R.paste_c(img, R.radial(60, [(0, (255, 255, 255, 255)), (1, acc2 + (0,))]), x, cy)
        d = ImageDraw.Draw(img)
        # the Moon trip at the same pace, for scale: Earth -> Moon in 3.2 days
        mo_px = MOON_A8 * z; yy = cy + rpx + 110
        d.line([(x0, yy), (x0 + mo_px, yy)], fill=acc2, width=6); d.text((x0, yy - 30), "Earth to Moon: 3.2 days (Apollo 11)", font=F(30, "Bold"), fill=acc2, anchor="lm")
        d.rounded_rectangle([cx - 230, cy - 230, cx + 230, cy - 80], 24, fill=(14, 8, 4))
        d.text((cx, cy - 170), f"{11.5 * bp:.1f} days", font=F(72, "Black"), fill=(255, 255, 255), anchor="mm")
        d.text((cx, cy - 110), "at Apollo's pace", font=F(30, "ExtraBold"), fill=acc, anchor="mm")

# ---- scale09: every other planet poured into Jupiter, by volume ----
VOL9 = {"Jupiter": 143128.0, "Saturn": 82713.0, "Uranus": 6833.0, "Neptune": 6254.0, "Earth": 108.321, "Venus": 92.843, "Mars": 16.318, "Mercury": 6.083}  # 10^10 km^3, NASA fact sheet
COL9 = {"Saturn": (226, 196, 130), "Uranus": (150, 225, 230), "Neptune": (80, 120, 240), "Earth": (90, 170, 255), "Venus": (240, 200, 140), "Mars": (220, 110, 70), "Mercury": (170, 165, 160)}
POUR9 = ["Saturn", "Uranus", "Neptune", "Venus", "Earth", "Mars", "Mercury"]
RKM9 = {"Saturn": 58232, "Uranus": 25362, "Neptune": 24622, "Earth": 6371, "Venus": 6052, "Mars": 3390, "Mercury": 2440}
_jf9 = {}
def _h9(f):
    """height (fraction of the diameter) of a liquid filling fraction f of a sphere's volume: f = x^2 (3 - 2x) with x = h / 2R"""
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        if m * m * (3 - 2 * m) < f: lo = m
        else: hi = m
    return (lo + hi) / 2
def jupfill_vis(img, v, th, t, dur, bp):
    """Jupiter as a glass globe (r 430 px) filled by volume with the other planets as coloured layers; vis.mode = hook (full: all seven
    poured, 67% line) | pour (vis.add = planets poured in this beat: each falls in to scale, then the level rises) | room (empty third
    glows + Earth-sized dots counter up to 435)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy, Rj = W / 2, 960, 430
    add = v.get("add", []); before = v.get("before", [])
    if mode in ("hook", "room"): before, add = POUR9, []
    prog = {n: 1.0 for n in before}
    for i, n in enumerate(add):
        prog[n] = ease((bp - i / max(1, len(add))) * max(1, len(add)))
    key = int(cx)
    if "base" not in _jf9: _jf9["base"] = R.jup10(Rj, 0.0)
    base = _jf9["base"].copy(); al = base.getchannel("A").point(lambda q: int(q * 0.38)); base.putalpha(al)
    R.paste_c(img, base, cx, cy)
    # liquid layers
    size = 2 * Rj; yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    inside = ((xx - Rj) ** 2 + (yy - Rj) ** 2) <= (Rj - 3) ** 2
    hfrac = 1 - yy / size  # 0 at the bottom
    rgba = np.zeros((size, size, 4), np.float32); cum = 0.0
    for n in POUR9:
        p = prog.get(n, 0.0)
        if p <= 0: continue
        f0 = cum; cum += VOL9[n] / VOL9["Jupiter"] * p
        h0, h1 = _h9(f0), _h9(cum); band = inside & (hfrac >= h0) & (hfrac < max(h1, h0 + 0.004 if n in ("Earth", "Venus", "Mars", "Mercury") else h1))
        c = COL9[n]; rgba[band, 0], rgba[band, 1], rgba[band, 2], rgba[band, 3] = c[0], c[1], c[2], 225
    wave = (np.sin(xx / 30 + t * 3) * 0.004)
    lay = Image.fromarray(rgba.astype(np.uint8), "RGBA"); img.alpha_composite(lay, (int(cx - Rj), int(cy - Rj)))
    d = ImageDraw.Draw(img)
    d.ellipse([cx - Rj, cy - Rj, cx + Rj, cy + Rj], outline=(255, 225, 180), width=5)
    lvl = cy + Rj - 2 * Rj * _h9(cum)
    if cum > 0:
        hw = math.sqrt(max(0, Rj ** 2 - (lvl - cy) ** 2))
        d.line([(cx - hw, lvl), (cx + hw, lvl)], fill=(255, 255, 255), width=4)
        text(img, (cx, lvl + 50), f"{cum * 100:.1f}% full", 46, (255, 255, 255), stroke=4)
    # falling planets to scale
    for i, n in enumerate(add):
        p0 = (bp - i / max(1, len(add))) * max(1, len(add))
        if 0 < p0 < 1:
            r = RKM9[n] / 71492 * Rj; y = lerp(300 - r, lvl, ease(min(1, p0 * 1.4)))
            R.paste_c(img, R.planet_sprite(max(4, int(r)), COL9[n]), cx + (i - 1) * 60, y, a=1 - max(0, (p0 - 0.7) / 0.3))
            d = ImageDraw.Draw(img); text(img, (cx + (i - 1) * 60, y - r - 40), n, 40, COL9[n], w="Black", stroke=3)
    if mode == "room":
        q = 0.5 + 0.5 * math.sin(t * 4)
        mask = inside & (hfrac >= _h9(cum)); g = np.zeros((size, size, 4), np.uint8); g[mask] = (140, 255, 170, int(40 + 50 * q))
        img.alpha_composite(Image.fromarray(g, "RGBA"), (int(cx - Rj), int(cy - Rj)))
        n_e = int(435 * min(1, bp * 1.2)); er = 6371 / 71492 * Rj
        R.paste_c(img, R.earth_sprite(int(er), glow=None), cx, cy - Rj * 0.55)
        text(img, (cx, cy - Rj * 0.55 + er + 34), "1 Earth, to scale", 32, (200, 230, 255), w="ExtraBold", stroke=3)
        text(img, (W / 2, 1460), f"{n_e} Earths fit in the gap", 50, (160, 255, 180))
    if mode == "hook":
        text(img, (W / 2, 1460), "all 7 other planets, by volume", 40, (235, 235, 245), w="ExtraBold")

# ---- scale10: Earth shrunk to a basketball (24 cm): edge of space 1.9 mm, ISS 7.5 mm, Moon 7.2 m ----
BALL_KM10 = 12742.0; BALL_CM10 = 23.9
def _ball10(img, cx, cy, r, seams=1.0, t=0.0):
    R.paste_c(img, R.earth_sprite(int(r), glow=None), cx, cy)
    if seams > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); A = int(150 * seams)
        d.line([(cx - r, cy), (cx + r, cy)], fill=(20, 20, 30, A), width=max(2, int(r * 0.02)))
        d.line([(cx, cy - r), (cx, cy + r)], fill=(20, 20, 30, A), width=max(2, int(r * 0.02)))
        for sx_ in (-1, 1):
            d.arc([cx + sx_ * r * 0.55 - r * 0.9, cy - r * 0.95, cx + sx_ * r * 0.55 + r * 0.9, cy + r * 0.95],
                  90 if sx_ < 0 else 270, 270 if sx_ < 0 else 90, fill=(20, 20, 30, A), width=max(2, int(r * 0.02)))
        m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        lay.putalpha(Image.fromarray(np.minimum(np.array(lay.getchannel("A")), np.array(m)))); img.alpha_composite(lay)
        d = ImageDraw.Draw(img); d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(230, 140, 60), width=max(2, int(r * 0.025)))

def _lens10(img, cx, cy, lr, ball_cx, ball_cy, br, th, alt_mm, ref, t, bp):
    """magnifier on the ball's edge: px_per_mm chosen so the layer fills ~85% of the lens; ref = (label, mm, colour)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    d = ImageDraw.Draw(img)
    d.line([(ball_cx + br * 0.71, ball_cy - br * 0.71), (cx - lr * 0.71, cy + lr * 0.71)], fill=(200, 205, 230), width=4)
    lay = Image.new("RGBA", (2 * lr, 2 * lr), (6, 8, 20, 255)); dl = ImageDraw.Draw(lay)
    ppm = lr * 1.25 / max(alt_mm, ref[1])
    gy = lr * 1.55  # ground line inside the lens
    dl.rectangle([0, gy, 2 * lr, 2 * lr], fill=(60, 110, 200, 255))
    dl.rectangle([0, gy, 2 * lr, gy + 10], fill=(140, 200, 255, 255))
    for k in range(18):  # atmosphere glow, fading with height
        y = gy - k * 0.25 * ppm
        dl.rectangle([0, y - 0.25 * ppm, 2 * lr, y], fill=(90, 160, 255, int(70 * (1 - k / 18) ** 2)))
    a = ease(bp * 2)
    ya = gy - alt_mm * ppm * a
    dl.line([(0, ya), (2 * lr, ya)], fill=acc + (255,), width=4)
    # reference object, to scale, standing on the ground
    rx = lr * (1.2 if ref[0].startswith("pencil") else 1.45); rh = ref[1] * ppm
    if ref[0].startswith("pencil"):
        rr = rh / 2; dl.regular_polygon((rx, gy - rr, rr), 6, fill=(250, 200, 60, 255)); dl.ellipse([rx - rr * 0.3, gy - rr * 1.3, rx + rr * 0.3, gy - rr * 0.7], fill=(60, 50, 40, 255))
    else:
        dl.rounded_rectangle([rx - 70, gy - rh, rx + 70, gy], 6, fill=(200, 200, 210, 255), outline=(255, 255, 255, 255), width=2)
    m = Image.new("L", (2 * lr, 2 * lr), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * lr - 1, 2 * lr - 1], fill=255); lay.putalpha(m)
    img.alpha_composite(lay, (int(cx - lr), int(cy - lr)))
    d = ImageDraw.Draw(img); d.ellipse([cx - lr, cy - lr, cx + lr, cy + lr], outline=(230, 235, 255), width=8)
    text(img, (cx - lr * 0.35, cy - lr + (gy - alt_mm * ppm * a) - 34), f"{alt_mm * a:.1f} mm", 44, acc, stroke=4)
    text(img, (cx + lr * 0.45, cy + lr + 44), ref[0], 34, (240, 230, 200), w="ExtraBold", stroke=3)

def ballearth_vis(img, v, th, t, dur, bp):
    """Earth shrunk to a basketball; vis.mode = hook (ball + ISS ring 7.5 mm up, ISS orbiting) | shrink (Earth -> ball, size counter
    12,742 km -> 24 cm, seams fade in) | edge (lens on the rim: edge of space 1.9 mm vs a coin 1.75 mm) | iss (lens: ISS 7.5 mm vs a
    pencil 7 mm) | moon (camera pans 7.2 m from the ball to a tennis-ball Moon, metre counter)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); k = BALL_CM10 * 10 / BALL_KM10  # mm per km
    if mode == "hook":
        cx, cy, r = W / 2, 930, 330
        _ball10(img, cx, cy, r, 1.0, t)
        rr = r * (1 + 400 / 6371.0); d = ImageDraw.Draw(img)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=acc2, width=3)
        ang = -1.0 + t * 0.9; ix, iy = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        d.rectangle([ix - 14, iy - 3, ix + 14, iy + 3], fill=(230, 230, 240)); d.rectangle([ix - 3, iy - 8, ix + 3, iy + 8], fill=(200, 170, 90))
        text(img, (cx + r * 0.62, cy - r - 70), "space station", 40, acc2, w="ExtraBold", stroke=3)
        text(img, (W / 2, 1420), "Earth = one basketball", 46, (255, 255, 255), w="ExtraBold", stroke=3)
    elif mode == "shrink":
        cx, cy = W / 2, 930; p = bp
        r = lerp(470, 330, p); _ball10(img, cx, cy, r, max(0.0, (p - 0.5) * 2), t)
        km = 10 ** lerp(math.log10(BALL_KM10 * 1e5), math.log10(BALL_CM10), p)  # in cm
        s = f"{km / 1e5:,.0f} km" if km >= 1e5 else (f"{km / 100:,.0f} m" if km >= 100 else f"{km:,.0f} cm")
        d = ImageDraw.Draw(img); d.line([(cx - r, cy + r + 40), (cx + r, cy + r + 40)], fill=acc2, width=5)
        for x in (cx - r, cx + r): d.line([(x, cy + r + 25), (x, cy + r + 55)], fill=acc2, width=5)
        text(img, (cx, cy + r + 100), s, 70, acc2, stroke=4)
    elif mode in ("edge", "iss"):
        bcx, bcy, br = 330, 1050, 230
        _ball10(img, bcx, bcy, br, 1.0, t)
        if mode == "edge": _lens10(img, 700, 720, 300, bcx, bcy, br, th, 100 * k, ("coin: 1.75 mm thick", 1.75), t, bp)
        else: _lens10(img, 700, 720, 300, bcx, bcy, br, th, 400 * k, ("pencil: 7 mm wide", 7.0), t, bp)
        text(img, (W / 2, 1420), "edge of space (100 km)" if mode == "edge" else "space station (400 km)", 44, (255, 255, 255), w="ExtraBold", stroke=3)
    elif mode == "moon":
        ppcm = 6.0  # px per cm
        dist_cm = 384400 * k / 10; off = easeio(bp) * (180 + dist_cm * ppcm - (W - 260))
        y = 900; bx = 180 - off; mx = bx + dist_cm * ppcm
        d = ImageDraw.Draw(img)
        d.line([(max(0, bx), y + 120), (min(W, mx), y + 120)], fill=acc2, width=4)
        for m_ in range(0, 8):
            x = bx + m_ * 100 * ppcm
            if -50 < x < W + 50:
                d.line([(x, y + 100), (x, y + 140)], fill=acc2, width=4); d.text((x, y + 170), f"{m_} m", font=F(34, "Bold"), fill=acc2, anchor="mm")
        _ball10(img, bx, y, BALL_CM10 / 2 * ppcm, 1.0, t)
        R.paste_c(img, R.planet_sprite(max(4, int(3474.8 * k / 20 * ppcm)), (190, 190, 195)), mx, y)
        if mx < W + 40: text(img, (mx, y - 80), "the Moon: a tennis ball", 36, (230, 230, 240), w="ExtraBold", stroke=3, anchor="mm")
        text(img, (W / 2, 640), f"{easeio(bp) * dist_cm / 100:.1f} m", 110, acc, stroke=4)
        text(img, (W / 2, 1420), "Earth to Moon, same scale", 44, (255, 255, 255), w="ExtraBold", stroke=3)

# ---- scale11: Earth squeezed into a marble = a black hole (Schwarzschild diameter 17.7 mm) ----
def _marble11(img, cx, cy, r, t, a=1.0):
    """black hole the size of a marble: shadow + photon ring + glow (bh_static scaled so the shadow diameter = 2r)"""
    spr = R.bh_static(int(r / 1.42)); R.paste_c(img, spr, cx, cy, a)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([cx - r * 0.55, cy - r * 0.75, cx - r * 0.15, cy - r * 0.45], fill=(255, 255, 255, int(40 * a)))
    img.alpha_composite(lay)

def _ruler11(img, x0, y, ppcm, ncm, th, a=1.0):
    d = ImageDraw.Draw(img); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([x0 - 20, y, x0 + ncm * ppcm + 20, y + 110], 10, fill=(235, 215, 160, int(240 * a))); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for mm in range(0, ncm * 10 + 1):
        x = x0 + mm * ppcm / 10; h = 50 if mm % 10 == 0 else (32 if mm % 5 == 0 else 18)
        d.line([(x, y), (x, y + h)], fill=(40, 30, 20), width=3 if mm % 10 == 0 else 2)
        if mm % 10 == 0: d.text((x, y + 80), f"{mm // 10}", font=F(30, "Black"), fill=(40, 30, 20), anchor="mm")
    d.text((x0 + ncm * ppcm - 10, y + 80), "cm", font=F(26, "Bold"), fill=(40, 30, 20), anchor="rm")

SQ11 = [(12742e3, "Earth"), (3474.8e3, "the Moon's size"), (20e3, "a city"), (100.0, "a football field"), (1.7, "a person"), (0.0177, "a marble")]
def marble_vis(img, v, th, t, dur, bp):
    """Earth squeezed into a marble-sized black hole; vis.mode = hook (marble black hole over a real-size cm ruler: 1.77 cm) | mass (balance:
    Earth vs the marble, level) | squeeze (Earth shrinks on a log scale past Moon / city / field / person / marble, counter in km -> cm;
    ends in a flash) | sun (the Sun squeezed: 5.9 km across, walking figure on a 0–6 km bar, ~1 h 10 min) | star (giant star collapses)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook":
        ppcm = 150; cx, cy = W / 2, 860; r = 1.774 / 2 * ppcm
        _marble11(img, cx, cy, r, t)
        x0 = cx - r; _ruler11(img, cx - 1.5 * ppcm - r * 0 , 1100, ppcm, 3, th)
        d = ImageDraw.Draw(img)
        for x in (cx - r, cx + r): d.line([(x, cy + r + 10), (x, 1095)], fill=acc2, width=3)
        text(img, (W / 2, 1300), "all of Earth's mass", 48, (255, 255, 255), w="ExtraBold", stroke=3)
    elif mode == "mass":
        cx, py = W / 2, 760; tilt = 0.06 * math.sin(t * 2.2) * (1 - min(1, bp * 1.3))
        d = ImageDraw.Draw(img); L = 380
        lx, ly = cx - L * math.cos(tilt), py - L * math.sin(tilt); rx, ry = cx + L * math.cos(tilt), py + L * math.sin(tilt)
        d.polygon([(cx, py), (cx - 70, py + 520), (cx + 70, py + 520)], fill=(70, 75, 110)); d.line([(lx, ly), (rx, ry)], fill=(210, 215, 240), width=12)
        for x, y in ((lx, ly), (rx, ry)):
            d.line([(x, y), (x - 110, y + 180)], fill=(170, 175, 200), width=3); d.line([(x, y), (x + 110, y + 180)], fill=(170, 175, 200), width=3)
            d.arc([x - 130, y + 140, x + 130, y + 220], 0, 180, fill=(210, 215, 240), width=8)
        R.paste_c(img, R.earth_sprite(110, glow=None), lx, ly + 75)
        _marble11(img, rx, ry + 170, 14, t)
        text(img, (lx, ly + 260), "Earth", 44, (140, 200, 255), stroke=3); text(img, (rx, ry + 260), "the marble", 44, acc, stroke=3)
        text(img, (W / 2, 1360), "5.97 × 10²⁴ kg each", 56, acc2, stroke=4)
    elif mode == "squeeze":
        cx, cy = W / 2, 900; p = min(1.0, bp * 1.08)
        lg = lerp(math.log10(SQ11[0][0]), math.log10(SQ11[-1][0]), p); size = 10 ** lg
        r = lerp(400, 30, p)
        if p < 0.995: R.paste_c(img, R.earth_sprite(max(4, int(r)), glow=None), cx, cy)
        else: _marble11(img, cx, cy, 30, t)
        if p > 0.95:
            fl = 1 - abs(p - 0.975) / 0.025; R.paste_c(img, R.radial(500, [(0, (255, 255, 255, int(255 * max(0, fl)))), (1, (255, 255, 255, 0))]), cx, cy)
        lab = [s for s in SQ11 if s[0] >= size * 0.999][-1][1]
        s = f"{size / 1e3:,.0f} km" if size >= 1e3 else (f"{size:,.0f} m" if size >= 1 else f"{size * 100:.1f} cm")
        text(img, (W / 2, 1360), s, 96, acc, stroke=4)
        text(img, (W / 2, 1450), "now: " + lab, 42, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (W / 2, 420), "squeezed 720 million times", 44, acc2, w="ExtraBold", stroke=3, a=ease((p - 0.6) * 4))
    elif mode == "sun":
        y = 840; x0, x1 = 120, 960; kpx = (x1 - x0) / 6.0
        d = ImageDraw.Draw(img)
        rr = 5.907 / 2 * kpx; cx = x0 + rr
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([cx - rr, y - rr, cx + rr, y + rr], fill=(2, 2, 6, 255), outline=(255, 190, 110, 255), width=6)
        img.alpha_composite(R.radial(int(rr * 3), [(0, (255, 160, 60, 0)), (0.6, (255, 160, 60, 0)), (0.68, (255, 170, 80, 160)), (1, (255, 120, 40, 0))]), (int(cx - rr * 1.5), int(y - rr * 1.5)))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        by = y + rr + 70; d.line([(x0, by), (x1, by)], fill=acc2, width=5)
        for km in range(7):
            x = x0 + km * kpx; d.line([(x, by - 15), (x, by + 15)], fill=acc2, width=4); d.text((x, by + 45), f"{km} km", font=F(28, "Bold"), fill=acc2, anchor="mm")
        p = easeio(bp); wx = x0 + p * 5.907 * kpx; ph = t * 8
        d.ellipse([wx - 12, by - 120, wx + 12, by - 96], fill=(255, 255, 255)); d.line([(wx, by - 96), (wx, by - 50)], fill=(255, 255, 255), width=6)
        for sgn in (-1, 1): d.line([(wx, by - 50), (wx + sgn * 16 * math.sin(ph), by - 8)], fill=(255, 255, 255), width=6)
        mins = p * 5.907 / 5 * 60
        text(img, (W / 2, 1450), f"walking across: {int(mins) // 60} h {int(mins) % 60:02d} min", 50, (255, 255, 255), w="ExtraBold", stroke=3)
    elif mode == "star":
        cx, cy = W / 2, 900; p = bp
        rs = 380 * (1 - ease((p - 0.35) / 0.4)) + 10
        if p < 0.78: R.paste_c(img, R.radial(int(rs * 2.6), [(0, (230, 240, 255, 255)), (0.33, (170, 200, 255, 255)), (0.4, (120, 160, 255, 120)), (1, (80, 120, 255, 0))]), cx, cy)
        else: _marble11(img, cx, cy, 40, t)
        if 0.72 < p < 0.86: R.paste_c(img, R.radial(700, [(0, (255, 255, 255, int(255 * (1 - abs(p - 0.79) / 0.07)))), (1, (255, 255, 255, 0))]), cx, cy)
        text(img, (W / 2, 1420), "only giant stars get crushed this far", 42, (255, 255, 255), w="ExtraBold", stroke=3)

def _dwarf12(img, cx, cy, r, t, a=1.0):
    """Sirius B: blue-white white dwarf with a tight hot glow"""
    R.paste_c(img, R.radial(max(8, int(r * 3.2)), [(0, (255, 255, 255, 255)), (0.5, (225, 235, 255, 255)), (0.625, (170, 195, 255, 255)),
                                                   (0.66, (140, 170, 255, 130)), (1, (110, 140, 255, 0))]), cx, cy, a)

def _elephant12(d, x, y, s, col=(190, 195, 215)):
    d.ellipse([x - 60 * s, y - 40 * s, x + 60 * s, y + 35 * s], fill=col)
    for k in (-42, -18, 18, 42): d.rectangle([x + k * s - 9 * s, y + 20 * s, x + k * s + 9 * s, y + 75 * s], fill=col)
    d.ellipse([x + 45 * s, y - 60 * s, x + 95 * s, y - 5 * s], fill=col)
    d.ellipse([x + 35 * s, y - 55 * s, x + 65 * s, y - 5 * s], fill=tuple(int(c * 0.85) for c in col))
    d.line([(x + 90 * s, y - 25 * s), (x + 100 * s, y + 20 * s), (x + 92 * s, y + 50 * s)], fill=col, width=int(12 * s))

def dwarf_vis(img, v, th, t, dur, bp):
    """Sirius B, a white dwarf smaller than Earth with the Sun's mass; vis.mode = hook (Earth on top vs Sirius B below, TO SCALE:
    12,742 vs 11,270 km) | mass (balance: the Sun vs the tiny dwarf, level; counter to 339,000 Earths) | spoon (teaspoon of its
    matter = 13.5 t; two elephants on the other side) | gravity (log meter 1 g -> 430,000 g, a person's weight counter) |
    sirius (Sirius A + B on their 50-year orbit, B's size exaggerated with a label)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); d = ImageDraw.Draw(img)
    if mode == "hook":
        k = 0.042  # px per km
        re_, rd = 12742 / 2 * k, 11270 / 2 * k
        R.paste_c(img, R.earth_sprite(int(re_), glow=(120, 180, 255)), W / 2, 680)
        _dwarf12(img, W / 2, 1185, rd, t)
        d = ImageDraw.Draw(img)
        for x in (W / 2 - re_, W / 2 + re_): d.line([(x, 680), (x, 1185)], fill=(140, 200, 255), width=2)
        text(img, (W / 2 + re_ + 10, 560), "Earth", 40, (140, 200, 255), stroke=3, anchor="lm")
        text(img, (W / 2 + rd + 10, 1330), "Sirius B", 40, acc2, stroke=3, anchor="lm")
        text(img, (W / 2, 1460), "12,742 km  vs  11,270 km", 44, (255, 255, 255), w="ExtraBold", stroke=3)
    elif mode == "mass":
        cx, py = W / 2, 760; L = 380; tilt = 0.25 * (1 - bp)
        lx, ly = cx - L * math.cos(tilt), py + L * math.sin(tilt); rx, ry = cx + L * math.cos(tilt), py - L * math.sin(tilt)
        d.polygon([(cx, py), (cx - 70, py + 520), (cx + 70, py + 520)], fill=(70, 75, 110)); d.line([(lx, ly), (rx, ry)], fill=(210, 215, 240), width=12)
        for x, y in ((lx, ly), (rx, ry)):
            d.line([(x, y), (x - 110, y + 180)], fill=(170, 175, 200), width=3); d.line([(x, y), (x + 110, y + 180)], fill=(170, 175, 200), width=3)
            d.arc([x - 130, y + 140, x + 130, y + 220], 0, 180, fill=(210, 215, 240), width=8)
        R.paste_c(img, R.sun_sprite(70), lx, ly + 100)
        _dwarf12(img, rx, ry + 168, 9, t)
        text(img, (lx, ly + 270), "the Sun", 44, (255, 200, 110), stroke=3); text(img, (rx, ry + 270), "Sirius B", 44, acc2, stroke=3)
        text(img, (W / 2, 1400), f"{339000 ** bp:,.0f} Earths of mass", 56, acc, stroke=4)
    elif mode == "spoon":
        sx, sy = 330, 900
        d.ellipse([sx - 120, sy - 70, sx + 120, sy + 70], fill=(200, 205, 220)); d.line([(sx + 110, sy - 10), (sx + 330, sy - 120)], fill=(200, 205, 220), width=26)
        _dwarf12(img, sx, sy - 10, 55, t)
        d = ImageDraw.Draw(img)
        text(img, (sx, sy + 140), "1 teaspoon", 44, acc2, stroke=3)
        n = 2 if bp > 0.5 else 1
        for k in range(n): _elephant12(d, 760, 760 + k * 230, 1.15)
        text(img, (760, 1240), f"{13.5 * bp:.1f} tonnes", 70, acc, stroke=4)
        text(img, (760, 1320), "≈ two elephants", 40, (255, 255, 255), w="ExtraBold", stroke=3)
    elif mode == "gravity":
        x0, x1, y = 120, W - 120, 1050; lo, hi = 0, 6
        def X(g): return lerp(x0, x1, (math.log10(g) - lo) / (hi - lo))
        d.line([(x0, y), (x1, y)], fill=(90, 95, 130), width=8)
        for e in range(7):
            x = X(10 ** e); d.line([(x, y - 14), (x, y + 14)], fill=(150, 155, 185), width=3)
            d.text((x, y + 44), f"{10 ** e:,}", font=F(24, "Bold"), fill=(150, 155, 185), anchor="mm")
        for g, lab, up in ((1, "Earth", 1), (2.5, "Jupiter", 0), (28, "the Sun", 1), (433000, "Sirius B", 0)):
            x = X(g); yy = y - 70 if up else y + 100
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=acc2 if g > 1000 else (230, 230, 240)); d.text((x, yy), lab, font=F(30, "ExtraBold"), fill=acc2 if g > 1000 else (230, 230, 240), anchor="mm")
        g = 433000 ** bp; x = X(g); d.polygon([(x, y - 30), (x - 18, y - 60), (x + 18, y - 60)], fill=acc)
        text(img, (W / 2, 700), f"{70 * g:,.0f} kg", 96, acc, stroke=4)
        text(img, (W / 2, 790), "what a 70 kg person would weigh", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (W / 2, 1300), "surface gravity, × Earth's (log scale)", 34, (170, 175, 200), w="Bold")
    elif mode == "sirius":
        cx, cy = W / 2, 900; a_ = 380; b_ = 230; ang = 2 * math.pi * (0.15 + 0.12 * bp)
        d.ellipse([cx - a_ - 120, cy - b_, cx + a_ - 120, cy + b_], outline=(110, 120, 170), width=3)
        R.paste_c(img, R.radial(320, [(0, (255, 255, 255, 255)), (0.3, (220, 232, 255, 255)), (0.36, (170, 200, 255, 160)), (1, (120, 160, 255, 0))]), cx - 120 - a_ * 0.6, cy)
        bx, by = cx - 120 + a_ * math.cos(ang), cy + b_ * math.sin(ang); _dwarf12(img, bx, by, 10, t)
        d = ImageDraw.Draw(img)
        text(img, (cx - 120 - a_ * 0.6, cy + 140), "Sirius A", 44, (230, 235, 255), stroke=3)
        text(img, (bx + 30, by + 50), "Sirius B", 40, acc2, stroke=3)
        text(img, (W / 2, 1300), "one orbit every 50 years · 8.6 light-years away", 38, (255, 255, 255), w="ExtraBold", stroke=3)

# ---- scale13: 986 Jupiters fit inside the Sun (volume, NASA fact sheets); 1,048 by mass; densities 1.41 vs 1.33 g/cm³ ----
SUN_KM13, JUP_KM13, EARTH_KM13 = 695700.0, 69911.0, 6371.0
def _hexpack13(Rs, rj):
    """centres of Jupiter discs (radius rj) hex-packed inside a disc of radius Rs (2D slice, illustrative)"""
    pts = []; dy = rj * math.sqrt(3); row = 0; y = -Rs + rj
    while y <= Rs - rj:
        off = rj if row % 2 else 0; x = -Rs + rj + off
        while x <= Rs - rj:
            if math.hypot(x, y) <= Rs - rj: pts.append((x, y))
            x += 2 * rj
        y += dy; row += 1
    pts.sort(key=lambda p: (p[1], p[0])); return pts
def _sundisc13(img, cx, cy, Rs, a=1.0):
    R.paste_c(img, R.sun_sprite(int(Rs)), cx, cy, a)
def jupsun_vis(img, v, th, t, dur, bp):
    """the Sun TO SCALE against Jupiter (radius ratio 9.95); vis.mode = hook (Sun packed with to-scale Jupiters, slice view) | row
    (Jupiters roll in one by one across the diameter, counter to 9.7) | fill (Jupiters rain in, counter to 986 by volume) | earth (zoom on
    one Jupiter: an Earth to scale + counter to 1,321) | density (two jars: a cup of Sun 1.41 g/cm³ vs a cup of Jupiter 1.33, bars) |
    mass (grid of 1,048 tiny dots = Jupiter masses vs 986 by volume)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy, Rs = W / 2, 930, 440
    rj = Rs * JUP_KM13 / SUN_KM13
    if mode in ("hook", "fill"):
        _sundisc13(img, cx, cy, Rs, 0.85)
        pts = _hexpack13(Rs, rj); n = len(pts) if mode == "hook" else int(len(pts) * min(1, bp * 1.15))
        spr = R.jup10(rj, 0.0)
        for k, (x, y) in enumerate(pts[:n]): R.paste_c(img, spr, cx + x, cy + y)
        if mode == "fill":
            cnt = int(986 * min(1, bp * 1.15)); text(img, (W / 2, 1450), f"{cnt:,} Jupiters", 70, acc, stroke=4)
            text(img, (W / 2, 1520), "by volume  (one slice shown)", 34, (230, 230, 240), w="Bold", stroke=3)
        else:
            text(img, (W / 2, 1450), "Jupiter, to scale, inside the Sun", 42, (255, 240, 220), w="ExtraBold", stroke=3)
    elif mode == "row":
        _sundisc13(img, cx, cy, Rs, 0.9); spr = R.jup10(rj, 0.0); d = ImageDraw.Draw(img)
        d.line([(cx - Rs, cy), (cx + Rs, cy)], fill=(255, 255, 255), width=3)
        n = 9.95 * min(1, bp * 1.1); k = 0
        while k < int(n):
            x = cx - Rs + rj + 2 * rj * k; R.paste_c(img, spr, x, cy); k += 1
        if n - int(n) > 0 and int(n) < 10:
            x = lerp(-rj, cx - Rs + rj + 2 * rj * int(n), ease(n - int(n))); R.paste_c(img, spr, x, cy)
        text(img, (W / 2, 1450), f"{n:.1f} Jupiters across", 64, acc, stroke=4)
        text(img, (W / 2, 1520), "1,391,400 km  vs  139,822 km (average)", 36, (230, 230, 240), w="Bold", stroke=3)
    elif mode == "earth":
        z = 1 + 7 * easeio(bp); jr = rj * z; jx = lerp(cx + Rs * 0.55, cx, easeio(bp)); jy = lerp(cy - Rs * 0.3, cy, easeio(bp))
        if bp < 0.7:  # the Sun's surface fills the frame as we zoom in, then fades (no giant sprite: memory)
            lay = Image.new("RGBA", img.size, (255, 150, 40, int(150 * (1 - bp / 0.7)))); img.alpha_composite(lay)
            _sundisc13(img, cx, cy, Rs, max(0, 1 - bp * 3))
        R.paste_c(img, R.jup10(min(400, jr), 0.0), jx, jy)
        er = jr * EARTH_KM13 / JUP_KM13
        if bp > 0.55:
            R.paste_c(img, R.earth_sprite(max(3, int(er)), glow=None), jx + jr * 0.35, jy - jr * 0.25)
            text(img, (jx + jr * 0.35, jy - jr * 0.25 - er - 34), "Earth", 36, (150, 210, 255), stroke=3)
        cnt = int(1321 * ease((bp - 0.55) / 0.45))
        text(img, (W / 2, 1450), f"{cnt:,} Earths per Jupiter", 62, acc2, stroke=4, a=ease((bp - 0.5) / 0.2))
    elif mode == "density":
        d = ImageDraw.Draw(img)
        for i, (lab, rho, col) in enumerate((("the Sun", 1.41, (255, 190, 80)), ("Jupiter", 1.33, (215, 170, 125)))):
            x = 300 + i * 480; y0, y1 = 1260, 560; h = (y0 - y1) * rho / 1.6 * ease(bp * 1.3 - i * 0.15)
            d.rounded_rectangle([x - 120, y1 - 20, x + 120, y0 + 10], 30, outline=(200, 210, 240), width=6)
            d.rectangle([x - 110, y0 - h, x + 110, y0], fill=col)
            for kk in range(6):
                if y0 - h + 30 + kk * 60 < y0 - 5: d.line([(x - 100, y0 - h + 30 + kk * 60), (x + 100, y0 - h + 30 + kk * 60)], fill=tuple(int(c * 0.85) for c in col), width=4)
            text(img, (x, y1 - 70), lab, 50, col, stroke=3)
            text(img, (x, y0 + 70), f"{rho:.2f} g/cm³", 52, (255, 255, 255), stroke=3, a=ease(bp * 2 - 0.4))
        y_w = 1260 - (1260 - 560) * 1.0 / 1.6; d = ImageDraw.Draw(img)
        for xx in range(140, 960, 40): d.line([(xx, y_w), (xx + 20, y_w)], fill=(120, 200, 255), width=3)
        text(img, (W / 2, y_w - 30), "water = 1.00", 32, (120, 200, 255), w="Bold", stroke=3)
        text(img, (W / 2, 1450), "almost the same stuff", 58, acc, stroke=4)
    elif mode == "mass":
        d = ImageDraw.Draw(img); cols = 33; s = 26; x0 = W / 2 - cols * s / 2 + s / 2; y0 = 520
        nv = 986; nm = int(1048 * min(1, bp * 1.1))
        for k in range(nm):
            r_, c_ = divmod(k, cols); x = x0 + c_ * s; y = y0 + r_ * s
            col = (215, 170, 125) if k < nv else acc2
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=col)
        text(img, (W / 2, 1450), f"{nm:,} by mass", 70, acc, stroke=4)
        text(img, (W / 2, 1520), "986 by volume", 40, (215, 170, 125), w="ExtraBold", stroke=3)

# ---- scale14: Andromeda spans ~3° of sky, six times the full Moon (0.5°) (NASA Hubble M31 page) ----
_and14 = {}
def _andro14(L, ang=-32):
    """Andromeda drawn by code: elliptical disc 3:1, bright yellowish core, bluish spiral arms + dark dust lanes, rotated"""
    key = (int(L), ang)
    if key in _and14: return _and14[key]
    S = int(L * 1.15); yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    nx, ny = (xx - S / 2) / (L / 2), (yy - S / 2) / (L / 6)
    rr = np.sqrt(nx ** 2 + ny ** 2)
    disc = np.clip(1 - rr ** 2, 0, 1) ** 0.7 * 0.62 + np.exp(-(rr / 0.3) ** 2) * 0.35 + np.exp(-(rr / 0.08) ** 2) * 1.0
    lanes = 1 - 0.45 * np.clip(np.sin(rr * 26 + np.arctan2(ny, nx) * 1.5) * 0.5 + 0.5, 0, 1) ** 6 * (rr > 0.18) * (rr < 0.95)
    rng = np.random.default_rng(31); noise = np.asarray(Image.fromarray((rng.random((60, 60)) * 255).astype(np.uint8)).resize((S, S), Image.BICUBIC), np.float32) / 255
    b = np.clip(disc * lanes * (0.85 + 0.3 * noise), 0, 1.3)
    core = np.exp(-(rr / 0.2) ** 2)
    rgb = np.dstack([200 + 55 * core, 205 + 30 * core, 255 - 90 * core]) * np.clip(b, 0, 1)[..., None]
    a = np.clip(b * 255, 0, 255)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA").rotate(ang, resample=Image.BICUBIC)
    rs = np.random.default_rng(5)
    dd = ImageDraw.Draw(im)
    for _ in range(int(L * 0.6)):  # sprinkled stars along the disc
        u, w_ = rs.normal(0, 0.35), rs.normal(0, 0.1); x = S / 2 + (u * math.cos(math.radians(-ang)) - w_ * math.sin(math.radians(-ang))) * L / 2
        y = S / 2 + (u * math.sin(math.radians(-ang)) + w_ * math.cos(math.radians(-ang))) * L / 2
        dd.point((x, y), fill=(255, 255, 255, int(rs.uniform(60, 200))))
    _and14[key] = im; return im
def _moon14(img, cx, cy, r, a=1.0):
    R.paste_c(img, R.radial(int(r * 3), [(0, (255, 255, 245, 255)), (0.6, (235, 235, 225, 255)), (0.66, (220, 220, 210, 255)), (0.7, (220, 220, 210, 90)), (1, (200, 200, 190, 0))]), cx, cy, a)
    d = ImageDraw.Draw(img)
    for dx, dy, rr in ((-0.3, -0.2, 0.22), (0.25, 0.1, 0.18), (-0.05, 0.35, 0.14)):
        d.ellipse([cx + dx * r - rr * r, cy + dy * r - rr * r, cx + dx * r + rr * r, cy + dy * r + rr * r], fill=(200, 200, 192, int(180 * a)))
def _hills14(img):
    d = ImageDraw.Draw(img); pts = [(0, 1560)]
    for x in range(0, W + 40, 40): pts.append((x, 1330 + 40 * math.sin(x / 140) + 22 * math.sin(x / 47)))
    pts.append((W, 1560)); d.polygon(pts, fill=(6, 8, 16))
    for x in (150, 210, 820, 870, 905):  # pine trees
        y = 1330 + 40 * math.sin(x / 140) + 22 * math.sin(x / 47)
        d.polygon([(x, y - 120), (x - 34, y + 5), (x + 34, y + 5)], fill=(6, 8, 16))
def andromeda_vis(img, v, th, t, dur, bp):
    """night sky over hills; full Moon (diameter 120 px) and Andromeda TO THE SAME ANGULAR SCALE (long axis 720 px = 6 Moons);
    vis.mode = hook (both in the sky, Andromeda bright as a long exposure) | row (6 Moons slide in along the long axis) | eye (galaxy fades
    to what eyes see: a faint core smudge) | light (light leaves Andromeda, counter of years to 2.5 million; timeline with first humans) |
    photo (camera frame + exposure counter: the full disc slowly appears)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); L = 720; mr = 60
    gx, gy, mx, my = W / 2 + 20, 860, 860, 470
    if mode == "hook":
        R.paste_c(img, _andro14(L), gx, gy); _moon14(img, mx, my, mr); _hills14(img)
        text(img, (mx, my + 100), "full Moon", 36, (240, 240, 230), stroke=3)
        text(img, (gx - 250, gy + 230), "Andromeda", 44, acc, stroke=3)
    elif mode == "row":
        R.paste_c(img, _andro14(L), gx, gy, 0.8); _hills14(img)
        ang = math.radians(32); n = 6 * min(1, bp * 1.15)
        for k in range(int(math.ceil(n))):
            f = min(1, n - k); u = -L / 2 + mr + 2 * mr * k
            x, y = gx + u * math.cos(ang), gy + u * math.sin(ang)
            _moon14(img, lerp(mx, x, ease(f)), lerp(my, y, ease(f)), mr, 0.9)
        text(img, (W / 2, 1450), f"{min(6, int(n + 0.001))} full Moons", 70, acc2, stroke=4)
        text(img, (W / 2, 1520), "≈ 3° of sky vs 0.5°", 38, (235, 235, 245), w="Bold", stroke=3)
    elif mode == "eye":
        q = easeio(bp); full = _andro14(L)
        R.paste_c(img, full, gx, gy, 1 - 0.92 * q)
        R.paste_c(img, R.radial(110, [(0, (235, 230, 210, int(140 * q))), (1, (200, 200, 220, 0))]), gx, gy)
        _moon14(img, mx, my, mr); _hills14(img)
        text(img, (W / 2, 1450), "what your eyes see", 58, acc, stroke=4, a=ease(bp * 2 - 0.6))
        text(img, (W / 2, 1520), "only the bright core, from a dark sky", 36, (235, 235, 245), w="Bold", stroke=3, a=ease(bp * 2 - 0.8))
    elif mode == "light":
        d = ImageDraw.Draw(img); x0, x1, y = 120, W - 120, 1000
        R.paste_c(img, _andro14(260), x0 + 40, 760)
        R.paste_c(img, R.earth_sprite(36, glow=(120, 180, 255)), x1 - 20, 760)
        d = ImageDraw.Draw(img); p = easeio(bp); xp = lerp(x0 + 120, x1 - 70, p)
        for k in range(16): d.ellipse([xp - 10 - k * 18, 750, xp + 10 - k * 18, 770], fill=(255, 245, 190, int(230 * (1 - k / 16))))
        d.line([(x0, y), (x1, y)], fill=(90, 95, 130), width=6)
        for frac, lab in ((0.0, "light leaves"), (1 - 0.3 / 2.5, "our species appears ↑"), (1.0, "today")):
            xx = lerp(x0, x1, frac); d.line([(xx, y - 16), (xx, y + 16)], fill=(180, 185, 210), width=4)
            d.text((xx, y + (50 if frac != 1 - 0.3 / 2.5 else 90)), lab, font=F(28, "Bold"), fill=(190, 195, 215), anchor="mm" if 0 < frac < 1 else ("lm" if frac == 0 else "rm"))
        d.polygon([(lerp(x0, x1, p), y - 24), (lerp(x0, x1, p) - 14, y - 50), (lerp(x0, x1, p) + 14, y - 50)], fill=acc)
        text(img, (W / 2, 1450), f"{2.5 * p:.2f} million years", 66, acc, stroke=4)
        text(img, (W / 2, 1520), "the trip its light took to reach you", 36, (235, 235, 245), w="Bold", stroke=3)
    elif mode == "photo":
        q = easeio(bp); R.paste_c(img, _andro14(L), gx, gy, 0.08 + 0.92 * q); _moon14(img, mx, my, mr); _hills14(img)
        d = ImageDraw.Draw(img); fx0, fy0, fx1, fy1 = 90, 420, W - 90, 1280
        for (x, y, sx, sy) in ((fx0, fy0, 1, 1), (fx1, fy0, -1, 1), (fx0, fy1, 1, -1), (fx1, fy1, -1, -1)):
            d.line([(x, y), (x + 70 * sx, y)], fill=(255, 255, 255), width=6); d.line([(x, y), (x, y + 70 * sy)], fill=(255, 255, 255), width=6)
        d.ellipse([fx0 + 20, fy0 + 20, fx0 + 44, fy0 + 44], fill=(255, 70, 70) if int(t * 2) % 2 == 0 else (120, 30, 30))
        text(img, (W / 2, 1450), f"exposure {int(1 + 179 * q)} s", 62, acc, stroke=4)
        text(img, (W / 2, 1520), "a long exposure reveals the whole disc", 36, (235, 235, 245), w="Bold", stroke=3)

# ---- scale15: 343 million Suns fit inside Betelgeuse (radius ~700 Suns, NOIRLab/Gemini 2025; volume 700³) ----
_bg15 = {}
def _betel15(r):
    """Betelgeuse drawn by code: red-orange disc, strong limb darkening, a few giant convection cells, soft corona"""
    r = max(2, int(r))
    if r in _bg15: return _bg15[r]
    if r not in (600, 1150) and (r > 150 or len(_bg15) > 40):  # zoom frames: scale one cached sprite instead of caching hundreds
        base = _betel15(600 if r < 1300 else 1150); sz = int(base.width * r / (600 if r < 1300 else 1150))
        return base.resize((max(4, sz), max(4, sz)), Image.BILINEAR)
    S = int(r * 2.5) + 4; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    d = np.sqrt((xx - S / 2) ** 2 + (yy - S / 2) ** 2) / r
    mu = np.sqrt(np.clip(1 - d ** 2, 0, 1))
    rng = np.random.default_rng(15); small = (rng.random((9, 9)) * 255).astype(np.uint8)
    cells = np.asarray(Image.fromarray(small).resize((S, S), Image.BICUBIC), np.float32) / 255
    b = (0.35 + 0.65 * mu) * (0.78 + 0.35 * cells)
    rgb = np.dstack([255 * np.clip(b * 1.05, 0, 1), 120 * b + 30 * mu, 50 * b])
    a = (d <= 1).astype(np.float32) * 255
    glow = np.clip(1 - (d - 1) / 0.25, 0, 1) * (d > 1) * 120
    rgbg = np.where((d > 1)[..., None], np.dstack([np.full_like(d, 255), np.full_like(d, 90), np.full_like(d, 40)]), rgb)
    im = Image.fromarray(np.dstack([np.clip(rgbg, 0, 255), np.maximum(a, glow)]).astype(np.uint8), "RGBA")
    _bg15[r] = im; return im
def _sundot15(img, x, y, rpx, lab=True, ring=True, a=1.0):
    R.paste_c(img, R.radial(max(24, int(rpx * 6)), [(0, (255, 250, 220, 255)), (0.35, (255, 220, 120, 230)), (1, (255, 200, 90, 0))]), x, y, a)
    d = ImageDraw.Draw(img)
    if ring: d.ellipse([x - 34, y - 34, x + 34, y + 34], outline=(255, 255, 255), width=4)
    if lab: d.text((x + 46, y), "our Sun", font=F(40, "ExtraBold"), fill=(255, 255, 255), anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))
def _cube15(img, cx, cy, n_filled, th, s=58):
    """isometric 7x7x7 cube; each small cube = 100 x 100 x 100 Suns (1 million); fills layer by layer"""
    acc = tuple(th["accent"]); d = ImageDraw.Draw(img)
    ux, uy = s * 0.87, s * 0.5
    def P(i, j, k): return (cx + (i - j) * ux, cy + (i + j) * uy - k * s)
    idx = 0
    for k in range(7):
        for j in range(7):
            for i in range(7):
                idx += 1
                if idx > n_filled: continue
                top = [P(i, j, k + 1), P(i + 1, j, k + 1), P(i + 1, j + 1, k + 1), P(i, j + 1, k + 1)]
                left = [P(i, j + 1, k), P(i + 1, j + 1, k), P(i + 1, j + 1, k + 1), P(i, j + 1, k + 1)]
                right = [P(i + 1, j, k), P(i + 1, j + 1, k), P(i + 1, j + 1, k + 1), P(i + 1, j, k + 1)]
                shade = 0.75 + 0.25 * (k / 6)
                d.polygon(left, fill=tuple(int(c * 0.55 * shade) for c in acc), outline=(30, 10, 5))
                d.polygon(right, fill=tuple(int(c * 0.75 * shade) for c in acc), outline=(30, 10, 5))
                d.polygon(top, fill=tuple(int(min(255, c * 1.0 * shade + 30)) for c in acc), outline=(30, 10, 5))
    # wireframe of the full cube
    for a_, b_ in (((0, 0, 7), (7, 0, 7)), ((7, 0, 7), (7, 7, 7)), ((7, 7, 7), (0, 7, 7)), ((0, 7, 7), (0, 0, 7)),
                   ((7, 0, 0), (7, 0, 7)), ((7, 7, 0), (7, 7, 7)), ((0, 7, 0), (0, 7, 7)), ((7, 0, 0), (7, 7, 0)), ((7, 7, 0), (0, 7, 0))):
        d.line([P(*a_), P(*b_)], fill=(255, 230, 200), width=3)
    return P
ORI15 = [("Betelgeuse", 0.30, 0.18, 10, (255, 120, 70)), ("Bellatrix", 0.70, 0.22, 6, (200, 215, 255)), ("Alnitak", 0.40, 0.52, 6, (200, 215, 255)),
         ("Alnilam", 0.50, 0.50, 6, (200, 215, 255)), ("Mintaka", 0.60, 0.48, 6, (200, 215, 255)), ("Saiph", 0.36, 0.84, 6, (200, 215, 255)),
         ("Rigel", 0.74, 0.80, 8, (190, 210, 255)), ("Meissa", 0.52, 0.08, 4, (200, 215, 255))]
def redgiant_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (Betelgeuse fills the screen, the Sun a dot circled at its edge, both TO SCALE) | zoom (log zoom out from the
    Sun to Betelgeuse, counter "× wider" 1 -> 700) | cube (7×7×7 isometric cube; each block = 100×100×100 Suns; counter to 343 million) |
    earths (Sun = 1.3 million Earths -> × 343 million = 447 trillion Earths, as a stacked equation) | orbits (Betelgeuse in the Sun's place:
    orbits of Mercury..Mars + asteroid belt TO SCALE, surface at 3.26 AU) | orion (night sky, Orion drawn as dots + lines, Betelgeuse pulsing)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook":
        Rb = 1150; cx, cy = W / 2 + 380, 1700  # huge disc, edge sweeping across the screen
        R.paste_c(img, _betel15(Rb), cx, cy)
        sx, sy = 300, 560  # the Sun, to scale (radius 1150/700 = 1.6 px)
        _sundot15(img, sx, sy, 1.6)
        text(img, (W / 2 + 120, 1250), "Betelgeuse", 76, (255, 235, 220), stroke=5)
        text(img, (W / 2 + 120, 1330), "drawn to the same scale", 38, (255, 255, 255), w="Bold", stroke=4)
    elif mode == "zoom":
        z = 3 * (700 / 3) ** easeio(bp)  # Sun radius shrinks from 140 px to 0.6 px
        Rs = 420 / z; cx, cy = W / 2, 900
        Rb = 700 * Rs
        if 4 < Rb < 1600: R.paste_c(img, _betel15(Rb), cx, cy, ease((1600 - Rb) / 400))
        _sundot15(img, cx, cy, max(1.5, Rs), lab=False, ring=Rs < 20)
        if Rs >= 20: R.paste_c(img, R.sun_sprite(Rs), cx, cy)
        text(img, (W / 2, 1450), f"{700 ** easeio(bp):,.0f}× wider", 76, acc2, stroke=4)
        text(img, (W / 2, 1525), "about 700 Suns across", 38, (255, 255, 255), w="Bold", stroke=3)
    elif mode == "cube":
        n = int(343 * easeio(bp)); _cube15(img, W / 2, 640, n, th)
        text(img, (W / 2, 1390), f"{n:,} million Suns", 72, acc2, stroke=4)
        text(img, (W / 2, 1465), "700 × 700 × 700  ·  each block = 1 million", 34, (255, 255, 255), w="Bold", stroke=3)
    elif mode == "earths":
        R.paste_c(img, R.sun_sprite(120), 260, 640)
        R.paste_c(img, R.earth_sprite(14, glow=None), 470, 640)
        d = ImageDraw.Draw(img)
        text(img, (720, 610), "1 Sun =", 52, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (720, 680), "1.3 million Earths", 46, (140, 200, 255), w="ExtraBold", stroke=3)
        q = easeio(bp)
        R.paste_c(img, _betel15(150), W / 2 - 300, 1000, ease(q * 3))
        text(img, (W / 2 + 120, 960), "× 343 million", 60, acc2, a=ease(q * 3), stroke=3)
        text(img, (W / 2 + 120, 1040), "Suns", 46, (255, 255, 255), w="ExtraBold", a=ease(q * 3), stroke=3)
        val = 447 * ease((q - 0.3) / 0.7)
        text(img, (W / 2, 1300), f"{val:,.0f} trillion", 96, acc, a=ease((q - 0.25) * 4), stroke=4)
        text(img, (W / 2, 1385), "Earths inside one star", 44, (255, 255, 255), w="ExtraBold", a=ease((q - 0.25) * 4), stroke=3)
    elif mode == "orbits":
        k = 440 / 3.6; cx, cy = W / 2, 880; d = ImageDraw.Draw(img)
        rr = 3.255 * k * easeio(bp)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        rng = random.Random(4)
        for _ in range(700):  # asteroid belt 2.2-3.2 AU
            a_ = rng.uniform(0, 2 * math.pi); r_ = rng.uniform(2.2, 3.2) * k
            xx_, yy_ = cx + r_ * math.cos(a_), cy + r_ * math.sin(a_); dl.ellipse([xx_ - 2, yy_ - 2, xx_ + 2, yy_ + 2], fill=(190, 180, 170, 220))
        img.alpha_composite(lay)
        if rr > 2: R.paste_c(img, _betel15(rr), cx, cy, 0.92)
        d = ImageDraw.Draw(img)
        for n, au, col in (("Mercury", 0.387, (170, 160, 150)), ("Venus", 0.723, (230, 200, 140)), ("Earth", 1.0, (90, 150, 255)), ("Mars", 1.524, (220, 110, 80))):
            r_ = au * k; swallowed = rr > r_
            d.ellipse([cx - r_, cy - r_, cx + r_, cy + r_], outline=(255, 255, 255, 90) if not swallowed else (120, 40, 20), width=2)
            ang = {"Mercury": -1.57, "Venus": 0.0, "Earth": 1.57, "Mars": 3.14}[n]; px, py = cx + r_ * math.cos(ang), cy + r_ * math.sin(ang)
            if not swallowed:
                d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=col)
                text(img, (px, py - 30) if n in ("Mercury", "Earth") else (px + (40 if n == "Venus" else -40), py - 30), n, 30, col, w="ExtraBold", stroke=3)
                d = ImageDraw.Draw(img)
        if bp > 0.95: text(img, (W / 2, 1390), "surface ≈ 3.3 × the Earth–Sun distance", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (cx + 3.2 * k * 0.7, cy - 3.2 * k * 0.72 - 20), "asteroid belt", 30, (210, 200, 190), w="Bold", stroke=3)
    elif mode == "orion":
        x0, y0, sw, sh = 190, 420, 700, 880; d = ImageDraw.Draw(img)
        P = {n: (x0 + fx * sw, y0 + fy * sh) for n, fx, fy, _, _ in ORI15}
        for a_, b_ in (("Betelgeuse", "Alnitak"), ("Bellatrix", "Mintaka"), ("Alnitak", "Alnilam"), ("Alnilam", "Mintaka"), ("Alnitak", "Saiph"),
                       ("Mintaka", "Rigel"), ("Betelgeuse", "Meissa"), ("Bellatrix", "Meissa")):
            d.line([P[a_], P[b_]], fill=(120, 130, 180), width=2)
        for n, fx, fy, s, col in ORI15:
            x, y = P[n]; pul = 1 + (0.25 * math.sin(t * 4) if n == "Betelgeuse" else 0)
            R.paste_c(img, R.radial(int(s * 9 * pul), [(0, col + (255,)), (0.25, col + (200,)), (1, col + (0,))]), x, y)
        bx, by = P["Betelgeuse"]
        d.ellipse([bx - 60, by - 60, bx + 60, by + 60], outline=acc, width=4)
        text(img, (bx + 80, by - 20), "Betelgeuse", 46, acc, stroke=3, anchor="lm")
        text(img, (bx + 80, by + 30), "visible tonight", 34, (255, 255, 255), w="Bold", stroke=3, anchor="lm")

# ---- scale16: the Sun shrunk to a 1 mm grain of sand (1 mm = 1,391,400 km): Earth 9 µm at 10.8 cm, Neptune 3.2 m, Voyager 1 18.6 m,
# Proxima Centauri 28.9 km, the Milky Way (100,000 ly) 680,000 km = 1.8 × the Earth–Moon distance ----
def _grain16(img, x, y, r, a=1.0):
    R.paste_c(img, R.radial(max(12, int(r * 7)), [(0, (255, 250, 220, 255)), (0.18, (255, 215, 110, 255)), (0.3, (255, 190, 80, 120)), (1, (255, 170, 60, 0))]), x, y, a)
def _finger16(img, x, y):
    """a fingertip (rounded, skin tone, nail) coming from the bottom; the grain sits on top at (x, y)"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x - 130, y + 18, x + 130, y + 660], 130, fill=(214, 160, 128, 255))
    d.rounded_rectangle([x - 70, y + 40, x + 70, y + 180], 60, fill=(236, 196, 176, 255))
    for k in range(5): d.arc([x - 100 + k * 8, y + 260 + k * 22, x + 100 - k * 8, y + 330 + k * 22], 200, 340, fill=(190, 135, 105, 255), width=3)
    img.alpha_composite(lay)
_gal16 = {}
def _galaxy16(w):
    w = int(w)
    if w in _gal16: return _gal16[w]
    im = Image.new("RGBA", (w, int(w * 0.45)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rng = random.Random(16)
    for _ in range(int(w * 14)):
        arm = rng.randint(0, 1); th_ = rng.uniform(0, 3.4 * math.pi); rr = math.exp(0.22 * (th_ - 3.4 * math.pi)) * w / 2 * 0.97
        ang = th_ + arm * math.pi + rng.gauss(0, 0.25); x = w / 2 + rr * math.cos(ang); y = im.height / 2 + rr * math.sin(ang) * 0.38
        c = (200, 215, 255) if rng.random() < 0.7 else (255, 225, 180)
        d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=c + (rng.randint(90, 230),))
    R.paste_c(im, R.radial(int(w * 0.22), [(0, (255, 235, 190, 255)), (0.5, (255, 220, 160, 110)), (1, (255, 200, 140, 0))]), w / 2, im.height / 2)
    _gal16[w] = im; return im
def sand_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (fingertip holding the grain-Sun; a far dot on the horizon = next star, dashed "29 km") | earth (lens: Earth = 9 µm
    beside a human hair ~70 µm; ruler: the grain and Earth 10.8 cm away) | ruler (0–20 m track: grain, Earth 0.11 m, Neptune 3.2 m,
    Voyager 1 18.6 m, a 1.7 m person for scale) | gap (road to the horizon, km counter 0 -> 28.9, walking hours) | galaxy (Earth, the
    Moon 384,400 km away and the Milky Way at this scale, 680,000 km wide, all TO SCALE)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); d = ImageDraw.Draw(img)
    if mode == "hook":
        d.line([(0, 1060), (W, 1060)], fill=(70, 80, 120), width=2)
        hx, hy = 860, 1050
        for k in range(14):  # dashed sightline from the grain to the far star
            x = lerp(330, hx, k / 14); y = lerp(820, hy, k / 14); x2 = lerp(330, hx, (k + 0.5) / 14); y2 = lerp(820, hy, (k + 0.5) / 14)
            d.line([(x, y), (x2, y2)], fill=acc2, width=4)
        _grain16(img, hx, hy, 3 + 1.5 * math.sin(t * 5))
        _finger16(img, 330, 820); _grain16(img, 330, 812, 16)
        text(img, (hx - 20, hy - 70), "next star", 40, acc2, stroke=3)
        text(img, ((330 + hx) / 2 + 40, (820 + hy) / 2 - 50), "29 km", 46, acc, stroke=3)
        text(img, (330, 740), "the Sun, 1 mm", 44, (255, 235, 180), stroke=3)
    elif mode == "earth":
        x0, x1, y = 110, W - 110, 1180; ppm = (x1 - x0) / 120.0
        d.line([(x0, y), (x1, y)], fill=(200, 205, 225), width=4)
        for mm in range(0, 121, 10):
            xx = x0 + mm * ppm; d.line([(xx, y - (24 if mm % 50 == 0 else 14)), (xx, y)], fill=(200, 205, 225), width=3)
            d.text((xx, y + 30), f"{mm // 10}", font=F(26, "Bold"), fill=(170, 175, 200), anchor="mm")
        d.text((x1, y + 70), "centimetres", font=F(26, "SemiBold"), fill=(150, 155, 185), anchor="rm")
        _grain16(img, x0, y - 40, 5)
        ex = x0 + 107.5 * ppm * easeio(min(1, bp * 1.6)); d = ImageDraw.Draw(img); d.ellipse([ex - 3, y - 43, ex + 3, y - 37], fill=(120, 180, 255))
        # magnifier on Earth
        lx, ly, lr = W / 2, 720, 300; q = ease((bp - 0.4) / 0.3)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(10, 12, 26, int(240 * q)), outline=(220, 230, 255, int(255 * q)), width=8)
        dl.line([(lx + 60, ly - lr), (lx + 200, ly + lr - 40)], fill=(150, 110, 70, int(200 * q)), width=140)  # a human hair, ~70 µm
        dl.line([(ex, y - 40), (lx + lr * 0.6, ly + lr * 0.8)], fill=(220, 230, 255, int(150 * q)), width=3)
        m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([lx - lr + 6, ly - lr + 6, lx + lr - 6, ly + lr - 6], fill=255)
        hair = Image.new("RGBA", img.size, (0, 0, 0, 0)); hair.paste(lay, (0, 0), m); img.alpha_composite(lay if q < 0.01 else hair)
        if q > 0.01:
            dd = ImageDraw.Draw(img); dd.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], outline=(220, 230, 255), width=8)
            R.paste_c(img, R.earth_sprite(9, glow=(120, 180, 255)), lx - 120, ly, q)
            text(img, (lx - 120, ly + 60), "Earth", 34, (140, 200, 255), a=q, stroke=3)
            text(img, (lx + 150, ly + 40), "a hair", 34, (230, 200, 170), a=q, stroke=3)
        text(img, (W / 2, 1380), f"{10.75 * easeio(min(1, bp * 1.6)):.1f} cm away", 70, acc2, stroke=4)
    elif mode == "ruler":
        x0, x1, y = 90, W - 90, 1050; ppm = (x1 - x0) / 20.0
        d.line([(x0, y), (x1, y)], fill=(200, 205, 225), width=4)
        for m_ in range(0, 21, 5):
            xx = x0 + m_ * ppm; d.line([(xx, y - 18), (xx, y + 18)], fill=(200, 205, 225), width=3); d.text((xx, y + 44), f"{m_} m", font=F(28, "Bold"), fill=(170, 175, 200), anchor="mm")
        _grain16(img, x0, y, 4)
        d = ImageDraw.Draw(img)
        px = x0 + 1.0 * ppm; hgt = 1.7 * ppm  # person for scale
        d.ellipse([px - 9, y - hgt, px + 9, y - hgt + 18], fill=(230, 230, 240)); d.line([(px, y - hgt + 18), (px, y - hgt * 0.45)], fill=(230, 230, 240), width=6)
        d.line([(px, y - hgt * 0.45), (px - 12, y)], fill=(230, 230, 240), width=6); d.line([(px, y - hgt * 0.45), (px + 12, y)], fill=(230, 230, 240), width=6)
        for i, (n, m_, col, dy) in enumerate((("Earth 0.11 m", 0.11, (120, 180, 255), -230), ("Neptune 3.2 m", 3.23, (90, 130, 240), -150), ("Voyager 1 · 18.6 m", 18.6, acc, -230))):
            q = ease((bp - i * 0.3) / 0.25)
            if q <= 0: continue
            xx = x0 + m_ * ppm; d.line([(xx, y + dy + 30), (xx, y - 8)], fill=col, width=3); d.ellipse([xx - 7, y - 7, xx + 7, y + 7], fill=col)
            text(img, (min(max(xx, 200), W - 200), y + dy), n, 38, col, a=q, stroke=3); d = ImageDraw.Draw(img)
        text(img, (W / 2, 1330), "after 49 years of flying", 46, (255, 255, 255), w="ExtraBold", a=ease((bp - 0.75) / 0.2), stroke=3)
    elif mode == "gap":
        hy = 860
        d.polygon([(0, hy), (W, hy), (W, 1560), (0, 1560)], fill=(10, 12, 22))
        d.polygon([(W / 2 - 6, hy), (W / 2 + 6, hy), (W / 2 + 330, 1560), (W / 2 - 330, 1560)], fill=(38, 40, 56))
        off = (t * 2.2) % 1
        for k in range(10):  # dashes rushing toward the viewer
            f0 = ((k + off) / 10) ** 2; f1 = ((k + off + 0.4) / 10) ** 2
            d.polygon([(W / 2 - 3 - 12 * f0, lerp(hy, 1560, f0)), (W / 2 + 3 + 12 * f0, lerp(hy, 1560, f0)), (W / 2 + 3 + 12 * f1, lerp(hy, 1560, f1)), (W / 2 - 3 - 12 * f1, lerp(hy, 1560, f1))], fill=(230, 220, 150))
        _grain16(img, W / 2, hy - 6, 5 + 2 * math.sin(t * 6))
        text(img, (W / 2, hy - 70), "Proxima Centauri", 40, acc2, stroke=3)
        km = 28.9 * easeio(bp)
        text(img, (W / 2, 560), f"{km:.1f} km", 120, acc, stroke=4)
        text(img, (W / 2, 660), f"of nothing  ·  {km / 5:.1f} hours on foot", 40, (255, 255, 255), w="ExtraBold", stroke=3)
    elif mode == "galaxy":
        ex, y = 100, 1000; scale = 470 / 384400  # px per km
        mx = ex + 384400 * scale; gw = 680000 * scale
        R.paste_c(img, _galaxy16(gw), ex + gw / 2, 720, ease(bp * 2))
        d = ImageDraw.Draw(img)
        R.paste_c(img, R.earth_sprite(12, glow=(120, 180, 255)), ex, y)
        R.paste_c(img, R.planet_sprite(5, (200, 200, 205)), mx, y)
        d = ImageDraw.Draw(img); d.line([(ex + 20, y), (mx - 12, y)], fill=(200, 205, 225), width=3)
        text(img, (ex, y + 50), "Earth", 32, (140, 200, 255), stroke=3); text(img, (mx, y + 50), "Moon", 32, (220, 220, 230), stroke=3)
        text(img, ((ex + mx) / 2, y - 40), "384,400 km", 34, (220, 225, 240), w="Bold", stroke=3)
        q = ease((bp - 0.2) / 0.4); d = ImageDraw.Draw(img)
        d.line([(ex, 900), (ex + gw * q, 900)], fill=acc2, width=6)
        text(img, (ex + gw / 2, 860), "the Milky Way, at this scale: 680,000 km", 34, acc2, a=q, stroke=3)
        text(img, (W / 2, 1330), "1.8× the trip to the Moon", 60, acc, a=ease((bp - 0.55) / 0.3), stroke=4)

# ---------- scale17: "magbubble" (Jupiter's magnetosphere vs the Sun) ----------
SUN_KM17 = 1391400.0; RJ17 = 71492.0
_mb17 = {}
def _bubble17(cx, ny, half_w, tail_y, col):
    """glowing magnetosphere outline (nose at ny pointing UP toward the Sun, flaring to half_w, tail running down to tail_y); cached layer"""
    key = (int(cx), int(ny), int(half_w), int(tail_y), col)
    if key not in _mb17:
        if len(_mb17) > 30: _mb17.clear()
        pts_l, pts_r = [], []
        for k in range(61):
            u = k / 60; y = ny + u * (tail_y - ny)
            w = half_w * min(1.0, math.sqrt(max(0.0, (y - ny) / (half_w * 1.1))))
            pts_l.append((cx - w, y)); pts_r.append((cx + w, y))
        poly = pts_l + pts_r[::-1]
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.polygon(poly, fill=col + (40,))
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
        dg.line(pts_l, fill=col + (230,), width=14); dg.line(pts_r, fill=col + (230,), width=14)
        lay.alpha_composite(glow.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(lay); d.line(pts_l, fill=(230, 245, 255, 255), width=3); d.line(pts_r, fill=(230, 245, 255, 255), width=3)
        _mb17[key] = lay
    return _mb17[key]

def _wind17(img, t, top=330, bot=1500, n=40, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(17)
    for k in range(n):
        x = rng.uniform(0, W); sp = rng.uniform(300, 600); y = top + (rng.uniform(0, bot - top) + t * sp) % (bot - top)
        d.line([(x, y - 40), (x, y)], fill=(255, 220, 150, int(110 * a)), width=3)
    img.alpha_composite(lay)

def _hookframe17(img, th, t):
    """frame 0 / loop frame: bubble 15 Suns wide, a row of 15 Suns across it, Jupiter = a dot with a ring"""
    acc2 = tuple(th["accent2"]); cx = W / 2; half = 495; ny = 560
    _wind17(img, t, 330, 560, 26)
    img.alpha_composite(_bubble17(cx, ny, half, H + 40, acc2))
    sr = half / 15.0; yj = ny + 260
    for i in range(15): R.paste_c(img, R.sun_sprite(int(sr)), cx - half + sr + i * 2 * sr, 1080)
    d = ImageDraw.Draw(img); jr = max(2, sr * RJ17 / (SUN_KM17 / 2))
    d.ellipse([cx - jr, yj - jr, cx + jr, yj + jr], fill=(230, 180, 120)); d.ellipse([cx - 22, yj - 22, cx + 22, yj + 22], outline=(255, 255, 255), width=3)
    text(img, (cx + 34, yj), "Jupiter", 36, (230, 190, 140), anchor="lm", stroke=3)
    text(img, (cx, 1150), "15 Suns, side by side", 42, (255, 225, 160), w="ExtraBold", stroke=3)

def magbubble_vis(img, v, th, t, dur, bp):
    """Jupiter's magnetosphere vs the Sun. vis.mode = hook (bubble + 15 Suns across + Jupiter dot) | field (Jupiter close up with dipole
    field loops growing, solar wind pressing from above: illustration) | front (Jupiter and the dayside edge, 3.2–7.1 million km = 45–100
    Jupiter radii; Suns stacked in the gap, counter 2.3 -> 5.1) | sky (night sky: full Moon vs the bubble 2–3 × wider, NASA) | tail (top-down
    Sun–Jupiter–Saturn orbits, square-root distances; the tail streams away from the Sun out to Saturn's orbit; loops back to the hook)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx = W / 2
    if mode == "hook":
        _hookframe17(img, th, t); return
    if mode == "field":
        jy = 1000; _wind17(img, t, 330, 640, 40)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(1, 8):
            L = 90 * k * (0.4 + 0.6 * ease(bp * 1.4)); sq = 1 - 0.35 * k / 8  # squashed on the sunward (top) side
            for side in (-1, 1):
                pts = []
                for j in range(41):
                    lam = -1.25 + 2.5 * j / 40; r = L * math.cos(lam) ** 2
                    x = cx + side * r * math.cos(lam); y = jy - r * math.sin(lam) * (sq if math.sin(lam) > 0 else 1.0)
                    pts.append((x, y))
                d.line(pts, fill=acc2 + (190 - k * 18,), width=4)
        img.alpha_composite(lay)
        R.paste_c(img, R.jup10(70, 0.0), cx, jy)
        text(img, (cx, 1300), "magnetic field from Jupiter's metal ocean", 40, acc2, w="ExtraBold", stroke=3)
        text(img, (cx, 560), "wind from the Sun", 36, (255, 220, 150), w="Bold", stroke=3)
        text(img, (cx, 1360), "illustration", 28, (170, 175, 200), w="SemiBold")
        return
    if mode == "front":
        jy = 1300; k_ = 760 / 7.1e6  # px per km so the max edge reaches y=540
        dist = lerp(3.2e6, 7.1e6, easeio(bp)); ny = jy - dist * k_
        _wind17(img, t, 330, max(340, ny - 10), 30)
        d = ImageDraw.Draw(img)
        for edge, lab in ((3.2e6, "smallest: 3.2 million km"), (7.1e6, "largest: 7.1 million km")):
            y = jy - edge * k_
            for x in range(120, W - 120, 30): d.line([(x, y), (x + 14, y)], fill=(200, 205, 225), width=2)
            d.text((W - 110, y - 22), lab, font=F(28, "Bold"), fill=(200, 205, 225), anchor="rm")
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for x in range(0, W, 4):
            u = (x - cx) / 500.0; y = ny + 380 * u * u
            dl.ellipse([x - 7, y - 7, x + 7, y + 7], fill=acc2 + (200,))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)))
        sr = SUN_KM17 / 2 * k_; n = dist / SUN_KM17; full = int(n)
        for i in range(full): R.paste_c(img, R.sun_sprite(max(3, int(sr))), cx - 200, jy - sr - i * 2 * sr)
        d = ImageDraw.Draw(img); jr = max(3, RJ17 * k_)
        d.ellipse([cx - jr, jy - jr, cx + jr, jy + jr], fill=(230, 180, 120)); d.ellipse([cx - 20, jy - 20, cx + 20, jy + 20], outline=(255, 255, 255), width=3)
        text(img, (cx + 34, jy), "Jupiter (to scale)", 34, (230, 190, 140), anchor="lm", stroke=3)
        text(img, (cx - 200, jy + 60), f"{n:.1f} Suns", 56, acc, stroke=4)
        text(img, (cx, 1440), "between Jupiter and the edge facing the Sun", 34, (235, 235, 245), w="Bold", stroke=3)
        return
    if mode == "sky":
        d = ImageDraw.Draw(img)
        d.polygon([(0, 1380), (240, 1320), (520, 1360), (800, 1300), (W, 1350), (W, 1560), (0, 1560)], fill=(8, 10, 18))
        mx, my, mr = 330, 1020, 46
        R.paste_c(img, R.planet_sprite(mr, (225, 225, 230)), mx, my)
        text(img, (mx, my + mr + 40), "full Moon", 34, (230, 230, 240), stroke=3)
        q = ease((bp - 0.15) / 0.4); jx, jy = 700, 830; half = mr * 2.5 * 1.0
        if q > 0:
            lay = _bubble17(jx, jy - half * 0.9, half, jy + half * 2.2, acc2)
            img.alpha_composite(Image.blend(Image.new("RGBA", img.size, (0, 0, 0, 0)), lay, q))
            d = ImageDraw.Draw(img); d.ellipse([jx - 4, jy - 4, jx + 4, jy + 4], fill=(255, 235, 200))
            text(img, (jx, jy + half * 2.2 + 40), "2–3× the Moon's width", 40, acc2, w="ExtraBold", a=q, stroke=3)
        text(img, (cx, 560), "if you could see it", 48, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "tail":
        if bp > 0.82:  # loop: dissolve back into the hook composition
            q = easeio((bp - 0.82) / 0.18); base = img.copy(); _hookframe17(base, th, t)
            tmp = img.copy(); _tailframe17(tmp, th, t, 1.0)
            img.paste(Image.blend(tmp, base, q)); return
        _tailframe17(img, th, t, bp)

def _tailframe17(img, th, t, bp):
    acc2 = tuple(th["accent2"]); sx, sy = W / 2, 470; k = 1050 / math.sqrt(9.6)  # px per sqrt(AU)
    d = ImageDraw.Draw(img)
    for au, nm, col in ((5.2, "Jupiter", (230, 180, 120)), (9.54, "Saturn", (225, 205, 155))):
        r = k * math.sqrt(au); d.arc([sx - r, sy - r, sx + r, sy + r], 20, 160, fill=col + (255,) if False else col, width=3)
        d.text((sx + r * math.cos(math.radians(30)) + 14, sy + r * math.sin(math.radians(30))), nm + "'s orbit", font=F(30, "Bold"), fill=col, anchor="lm")
    R.paste_c(img, R.sun_sprite(26), sx, sy)
    rj = k * math.sqrt(5.2); rs = k * math.sqrt(9.54); jy = sy + rj
    L = (rs - rj + 30) * ease(bp * 1.3)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.polygon([(sx - 18, jy), (sx + 18, jy), (sx + 34, jy + L), (sx - 34, jy + L)], fill=acc2 + (120,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(img); d.ellipse([sx - 9, jy - 9, sx + 9, jy + 9], fill=(230, 180, 120))
    text(img, (sx, jy + L + 60 if L > 50 else jy + 80), "the tail reaches Saturn's orbit", 42, acc2, w="ExtraBold", a=ease((bp - 0.3) / 0.3), stroke=3)
    text(img, (sx, 1500), "distances: square-root scale", 26, (170, 175, 200), w="SemiBold")


# ---------- scale18: "sugarcube" (all of humanity squeezed to nuclear density) ----------
def _cube18(img, cx, cy, s, a=1.0, col=(246, 244, 238), seed=18, crack=0.0):
    """isometric sugar cube centred at (cx, cy), edge s px; grainy faces"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    h = s * 0.5; k = s * 0.866
    top = [(cx, cy - s), (cx + k, cy - h), (cx, cy), (cx - k, cy - h)]
    left = [(cx - k, cy - h), (cx, cy), (cx, cy + s), (cx - k, cy + h)]
    right = [(cx, cy), (cx + k, cy - h), (cx + k, cy + h), (cx, cy + s)]
    A = int(255 * a)
    d.polygon(top, fill=col + (A,)); d.polygon(left, fill=tuple(int(c * 0.83) for c in col) + (A,)); d.polygon(right, fill=tuple(int(c * 0.68) for c in col) + (A,))
    rng = random.Random(seed); n = int(min(900, s * 3))
    for face, sh in ((top, 1.0), (left, 0.83), (right, 0.68)):
        (x0, y0), (x1, y1), _, (x3, y3) = face[0], face[1], face[2], face[3]
        for _ in range(n // 3):
            u, v_ = rng.random(), rng.random()
            x = x0 + (x1 - x0) * u + (x3 - x0) * v_; y = y0 + (y1 - y0) * u + (y3 - y0) * v_
            g = int(255 * sh * rng.uniform(0.86, 1.0)); rr = max(1, s / 90)
            d.rectangle([x - rr, y - rr, x + rr, y + rr], fill=(g, g, int(g * 0.97), A))
    for poly in (top, left, right): d.line(poly + [poly[0]], fill=(255, 255, 255, int(120 * a)), width=2)
    img.alpha_composite(lay)
def _person18(d, x, y, s, col):
    d.ellipse([x - s * 0.22, y - s, x + s * 0.22, y - s * 0.56], fill=col)
    d.rounded_rectangle([x - s * 0.26, y - s * 0.54, x + s * 0.26, y], max(1, int(s * 0.12)), fill=col)
_crowd18 = None
def _crowd(img, t, cx, cy, q, th):
    """a stream of tiny people flowing into the cube from both sides of the screen"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(7)
    cols = [(255, 200, 160), (200, 150, 110), (150, 100, 70), (240, 180, 140), (110, 75, 50)]
    for i in range(260):
        side = -1 if i % 2 else 1; ph = (rng.random() + t * 0.35) % 1.0
        x0 = cx + side * rng.uniform(420, 620); y0 = cy + rng.uniform(-520, 520)
        x = lerp(x0, cx, ph ** 1.4); y = lerp(y0, cy - 40, ph ** 1.4); s = lerp(34, 4, ph)
        _person18(d, x, y, s, cols[i % 5] + (int(230 * q * (1 - ph ** 6)),))
    img.alpha_composite(lay)
def _hook18(img, th, t):
    acc2 = tuple(th["accent2"]); cx, cy = W / 2, 930
    _crowd(img, t, cx, cy, 1.0, th)
    R.paste_c(img, R.radial(560, [(0, (255, 250, 230, 120)), (1, (255, 240, 200, 0))]), cx, cy - 40)
    _cube18(img, cx, cy - 40, 150 + 4 * math.sin(t * 3))
    text(img, (W / 2, 1270), "1 sugar cube  ·  ~2 cm³", 50, acc2, w="ExtraBold", stroke=3)
def sugarcube_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (crowd streaming into a glowing sugar cube) | atom (an atom as a stadium seen from above; the nucleus = a grain of
    rice at the centre, 1/100,000 of the width; the rest is empty) | squeeze (all of us as flesh = a cube ~800 m a side next to the
    Burj Khalifa, shrinking to the sugar cube; volume counter 0.51 km³ -> 1.9 cm³) | weight (cube on a kitchen table, display climbs to
    510 million tonnes, the table cracks and the cube drops through) | neutron (a neutron star glowing, the cube is a scoop of it; then
    dissolves back into the hook = loop)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); d = ImageDraw.Draw(img)
    if mode == "hook":
        _hook18(img, th, t)
    elif mode == "atom":
        cx, cy = W / 2, 900; rx, ry = 470, 330
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(70, 70, 90))
        d.ellipse([cx - rx + 40, cy - ry + 40, cx + rx - 40, cy + ry - 40], fill=(180, 80, 70))
        d.rounded_rectangle([cx - rx + 80, cy - ry + 80, cx + rx - 80, cy + ry - 80], 150, fill=(50, 130, 70))
        for k in range(-3, 4): d.line([(cx + k * 50, cy - ry + 85), (cx + k * 50, cy + ry - 85)], fill=(60, 145, 80), width=22)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(3):  # electron cloud
            a0 = t * (0.9 + k * 0.4) + k * 2.1; ex, ey = cx + 400 * math.cos(a0), cy + 280 * math.sin(a0)
            dl.ellipse([ex - 14, ey - 14, ex + 14, ey + 14], fill=acc2 + (230,))
        dl.ellipse([cx - rx - 10, cy - ry - 10, cx + rx + 10, cy + ry + 10], outline=acc2 + (120,), width=4)
        img.alpha_composite(lay)
        q = ease((bp - 0.2) / 0.3); d = ImageDraw.Draw(img)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=acc)
        if q > 0:  # magnifier on the nucleus
            lx, ly, lr = cx + 230, cy - 420, 150
            d.line([(cx + 4, cy - 4), (lx - lr * 0.7, ly + lr * 0.7)], fill=(230, 235, 255), width=3)
            d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(30, 90, 50), outline=(230, 235, 255), width=6)
            d.ellipse([lx - 40, ly - 16, lx + 40, ly + 16], fill=(250, 245, 230))
            text(img, (lx, ly + 70), "a grain of rice", 32, (255, 255, 255), a=q, stroke=3)
        text(img, (W / 2, 1300), "everything else: empty", 58, acc, a=ease((bp - 0.55) / 0.3), stroke=4)
        text(img, (W / 2, 1240), "atom = stadium  ·  nucleus = 1/100,000 the width", 32, (225, 230, 245), w="Bold", a=ease(bp / 0.2), stroke=3)
    elif mode == "squeeze":
        g = 1360; p = easeio((bp - 0.2) / 0.6)
        # Burj Khalifa silhouette (828 m) and the flesh cube (799 m) to the same scale, then the cube collapses
        ppm = 0.78; bx = 230; tower_h = 828 * ppm
        d.polygon([(bx - 34, g), (bx + 34, g), (bx + 14, g - tower_h * 0.6), (bx + 5, g - tower_h * 0.92), (bx, g - tower_h), (bx - 5, g - tower_h * 0.92), (bx - 14, g - tower_h * 0.6)], fill=(120, 130, 160))
        text(img, (bx, g + 40), "Burj Khalifa · 828 m", 28, (180, 190, 215), w="Bold", stroke=2)
        d.line([(40, g), (W - 40, g)], fill=(120, 130, 160), width=3)
        s0 = 799 * ppm / 1.732 * 1.0; s = lerp(s0, 40, p)
        cx = 690; cy = g - s
        if p < 0.999:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rng = random.Random(4)
            k = s * 0.866; h = s * 0.5
            dl.polygon([(cx, cy - s), (cx + k, cy - h), (cx + k, cy + h), (cx, cy + s), (cx - k, cy + h), (cx - k, cy - h)], fill=(200, 140, 110, 200))
            for _ in range(500):
                x = cx + rng.uniform(-k, k) * 0.95; y = cy + rng.uniform(-s, s) * 0.9 * (1 - abs(x - cx) / (2 * k))
                rr = max(1, s / 40); dl.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(250, 210, 170, 220))
            img.alpha_composite(lay)
        _cube18(img, cx, g - 40, 40, a=ease((p - 0.8) / 0.2))
        vol = math.exp(lerp(math.log(5.1e8), math.log(1.9e-6), p))  # m³
        lab = f"{vol / 1e9:.2f} km³" if vol > 1e7 else (f"{vol:,.0f} m³" if vol >= 1 else (f"{vol * 1e6:,.0f} cm³" if vol * 1e6 >= 10 else f"{vol * 1e6:.1f} cm³"))
        text(img, (W / 2, 470), lab, 110, acc, stroke=4)
        text(img, (W / 2, 560), "8.2 billion people, all the empty space gone" if p > 0.5 else "8.2 billion people, as they are", 36, (235, 235, 245), w="Bold", stroke=3)
    elif mode == "weight":
        ty = 1100; q = ease((bp - 0.55) / 0.3)
        d.rectangle([140, ty, W - 140, ty + 34], fill=(150, 105, 70)); d.rectangle([180, ty + 34, 210, 1420], fill=(120, 85, 55)); d.rectangle([W - 210, ty + 34, W - 180, 1420], fill=(120, 85, 55))
        if q > 0:
            for k in range(7):
                a0 = -math.pi / 2 + (k - 3) * 0.45; L = 160 * q
                d.line([(W / 2, ty), (W / 2 + L * math.cos(a0 + math.pi), ty + abs(L * math.sin(a0)) * 0.3 + 10)], fill=(40, 25, 15), width=5)
        drop = 900 * max(0.0, (bp - 0.8) / 0.2) ** 2
        _cube18(img, W / 2, ty - 90 + drop, 90)
        d = ImageDraw.Draw(img); d.rounded_rectangle([W / 2 - 300, 590, W / 2 + 300, 740], 22, fill=(20, 24, 30), outline=(120, 130, 150), width=4)
        tn = 510e6 * easeio(min(1, bp / 0.55))
        d.text((W / 2, 665), f"{tn:,.0f} t", font=F(70, "Black"), fill=(120, 255, 160) if bp < 0.55 else (255, 110, 110), anchor="mm")
        text(img, (W / 2, 1300), "it falls straight through", 56, acc, a=q, stroke=4)
    elif mode == "neutron":
        if bp > 0.8:
            q = easeio((bp - 0.8) / 0.2); base = img.copy(); _hook18(base, th, t)
            tmp = img.copy(); _neutron18(tmp, th, t, 1.0); img.paste(Image.blend(tmp, base, q)); return
        _neutron18(img, th, t, bp)
def _neutron18(img, th, t, bp):
    acc2 = tuple(th["accent2"]); cx, cy = W / 2, 900
    R.paste_c(img, R.radial(900, [(0, (190, 220, 255, 160)), (0.4, (120, 160, 255, 60)), (1, (80, 120, 255, 0))]), cx, cy)
    d = ImageDraw.Draw(img); d.ellipse([cx - 260, cy - 260, cx + 260, cy + 260], fill=(225, 235, 255))
    for k in range(2):
        a0 = t * 2 + k * math.pi; lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.polygon([(cx, cy), (cx + 900 * math.cos(a0 + k * math.pi) - 60, cy - 900), (cx + 900 * math.cos(a0 + k * math.pi) + 60, cy - 900)] if k == 0 else
                   [(cx, cy), (cx - 900 * math.cos(a0) - 60, cy + 900), (cx - 900 * math.cos(a0) + 60, cy + 900)], fill=acc2 + (50,))
        img.alpha_composite(lay)
    _cube18(img, cx + 300, cy - 300, 70, a=ease(bp / 0.3), col=(220, 230, 255))
    text(img, (cx + 300, cy - 190), "one scoop", 36, (255, 255, 255), a=ease(bp / 0.3), stroke=3)
    text(img, (W / 2, 1300), "neutron star matter", 60, acc2, a=ease((bp - 0.1) / 0.3), stroke=4)

# ---------- scale19: "saturnfloat" (764 Earths inside Saturn, and it would float) ----------
SAT_R19, EARTH_R19 = 58232.0, 6371.0  # mean radii, km (NASA NSSDC)
def _sat19(img, cx, cy, r, a=1.0, cut=False):
    K.bd_planet(img, "ringed", (225, 200, 150), cx, cy, r, a)
    if cut:  # cutaway: dark interior disc ready to be filled
        d = ImageDraw.Draw(img); d.ellipse([cx - r * 0.97, cy - r * 0.97, cx + r * 0.97, cy + r * 0.97], fill=(30, 24, 20))
def _earths19(img, cx, cy, r, n_show, er):
    """Earth discs packed in a hex grid inside a circle, revealed bottom-up (a 2D slice: illustrative)"""
    pts = []; dx = 2 * er; dy = math.sqrt(3) * er; row = 0; y = cy + r - er
    while y > cy - r + er * 0.5:
        x0 = cx - r + er + (er if row % 2 else 0); x = x0
        while x < cx + r - er * 0.5:
            if (x - cx) ** 2 + (y - cy) ** 2 <= (r - er * 0.9) ** 2: pts.append((x, y))
            x += dx
        y -= dy; row += 1
    spr = R.earth_sprite(max(3, int(er)), glow=None)
    for (x, y) in pts[:n_show]: R.paste_c(img, spr, x, y)
    return len(pts)
def _hook19(img, th, t):
    cx, cy, r = W / 2, 900, 360
    _sat19(img, cx, cy, r, cut=True); _earths19(img, cx, cy, r, 9999, r * EARTH_R19 / SAT_R19)
    text(img, (W / 2, 1330), "same scale  ·  and it would float", 46, tuple(th["accent2"]), w="ExtraBold", stroke=3)
def saturnfloat_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (Saturn cut open, packed with Earths to scale) | row (9.1 Earths across the mean diameter, counter) | fill (Earths
    stack up from the bottom of the cutaway, volume counter to 764; the disc packing is a 2D slice, illustrative) | density (two litre
    flasks on kitchen scales: Saturn 0.69 kg, water 1.00 kg; Earth 5.51 kg) | float (a giant tank: Saturn bobbing with 69% under the
    waterline, Earth sinking to the bottom; ends by dissolving back into the hook = loop)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); d = ImageDraw.Draw(img)
    cx, cy, r = W / 2, 900, 360; er = r * EARTH_R19 / SAT_R19
    if mode == "hook":
        _hook19(img, th, t)
    elif mode == "row":
        _sat19(img, cx, cy, r)
        n = 2 * SAT_R19 / (2 * EARTH_R19) * easeio(bp); full = int(n)
        d = ImageDraw.Draw(img); d.line([(cx - r, cy), (cx + r, cy)], fill=(255, 255, 255), width=3)
        for i in range(min(9, full + 1)):
            drop = 0 if i < full else (1 - (n - full)) * 140
            R.paste_c(img, R.earth_sprite(max(3, int(er)), glow=None), cx - r + er + i * 2 * er, cy - drop)
        text(img, (W / 2, 1330), f"{n:.1f} Earths across", 64, acc2, stroke=4)
    elif mode == "fill":
        _sat19(img, cx, cy, r, cut=True)
        tot = _earths19(img, cx, cy, r, 0, er); k = int(tot * easeio(bp)); _earths19(img, cx, cy, r, k, er)
        text(img, (W / 2, 1330), f"{764 * easeio(bp):,.0f} Earths, by volume", 64, acc2, stroke=4)
        text(img, (W / 2, 1400), "slice shown in 2D", 28, (170, 175, 200), w="SemiBold")
    elif mode == "density":
        for x, kg, lab, col in ((250, 0.69, "Saturn", (225, 200, 150)), (540, 1.00, "water", (70, 130, 230)), (830, 5.51, "Earth", (90, 140, 200))):
            K.lt_jar(img, x, 1000, col, 1.0, t, w=180, h=260, label=lab)
            K.lt_scale(img, x, 1006, f"{kg * easeio(min(1, bp * 1.5)):.2f} kg", lcd_col=(120, 255, 160) if kg < 1 else (255, 150, 120) if kg > 1.5 else (140, 190, 255), w=250)
        text(img, (W / 2, 560), "one litre of each", 48, (235, 235, 245), w="ExtraBold", stroke=3)
        text(img, (W / 2, 1330), "Saturn is lighter than water", 58, acc, a=ease((bp - 0.5) / 0.3), stroke=4)
    elif mode == "float":
        if bp > 0.82:
            q = easeio((bp - 0.82) / 0.18); base = img.copy(); _hook19(base, th, t)
            tmp = img.copy(); _float19(tmp, th, t, 1.0); img.paste(Image.blend(tmp, base, q)); return
        _float19(img, th, t, bp)
def _float19(img, th, t, bp):
    acc = tuple(th["accent"]); wl = 960; rs = 230
    sy = lerp(520, wl + rs * (2 * 0.687 - 1) + 6 * math.sin(t * 2.5), easeio(min(1, bp * 1.6)))
    _sat19(img, 400, sy, rs)
    ey = lerp(520, 1440, easeio(min(1, max(0, bp - 0.2) * 1.8)))
    R.paste_c(img, R.earth_sprite(int(rs * EARTH_R19 / SAT_R19 * 2.2), glow=None), 860, ey)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rectangle([30, wl, W - 30, 1500], fill=(40, 110, 220, 120)); dl.line([(30, wl), (W - 30, wl)], fill=(170, 220, 255, 230), width=5)
    dl.line([(30, 1500), (W - 30, 1500)], fill=(170, 220, 255, 200), width=5)
    img.alpha_composite(lay)
    text(img, (400, wl - rs * 0.4 - 140), "floats", 52, acc, a=ease((bp - 0.4) / 0.2), stroke=3)
    text(img, (860, 1380), "sinks", 52, (255, 130, 120), a=ease((bp - 0.5) / 0.2), stroke=3)
    text(img, (860, 600), "Earth (enlarged)", 28, (180, 200, 230), w="SemiBold", a=1 - ease((bp - 0.3) / 0.2), stroke=2)


# ---- scale20: "olympus" — Olympus Mons over Arizona at one scale
OM_K = 1.4  # px per km
AZ20 = [(-114.82, 32.49), (-111.07, 31.33), (-109.05, 31.33), (-109.05, 37.0), (-114.05, 37.0), (-114.05, 36.19), (-114.74, 36.0),
        (-114.57, 35.2), (-114.65, 35.0), (-114.43, 34.3), (-114.13, 34.27), (-114.43, 34.08), (-114.72, 33.4), (-114.5, 33.03), (-114.72, 32.72)]
def _az20(cx, cy):
    lon0, lat0 = -111.93, 34.17; kx = 111.32 * math.cos(math.radians(34.2)); ky = 111.0
    return [(cx + (lo - lon0) * kx * OM_K, cy - (la - lat0) * ky * OM_K) for lo, la in AZ20]
_om20 = {}
def _olympus20(r):
    """top-down shield volcano: rust disc, gentle radial shading, outer scarp ring, nested summit calderas (code-drawn)"""
    r = int(r)
    if r in _om20: return _om20[r]
    s = 2 * r + 40; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); nx, ny = (xx - s / 2) / r, (yy - s / 2) / r
    rr = np.sqrt(nx ** 2 + ny ** 2); h = np.clip(1 - rr, 0, 1) ** 0.8
    gx, gy = -nx / np.maximum(rr, 1e-3), -ny / np.maximum(rr, 1e-3)
    shade = 0.75 + 0.35 * np.clip(gx * -0.6 + gy * -0.8, -1, 1) * (rr < 1)
    rng = np.random.default_rng(20); n = np.zeros((s, s), np.float32)
    for k in range(4):
        m = 6 * 2 ** k; lo = Image.fromarray((rng.random((m, m)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
        n += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.6 ** k)
    base = np.array([186, 98, 58], np.float32); top = np.array([214, 150, 105], np.float32)
    rgb = (base[None, None] * (1 - h[..., None]) + top[None, None] * h[..., None]) * (shade * (1 + 0.25 * n))[..., None]
    scarp = np.clip(1 - np.abs(rr - 0.97) / 0.04, 0, 1); rgb *= (1 - 0.45 * scarp)[..., None]
    for (cx, cy, cr) in ((0.02, -0.02, 0.13), (-0.05, 0.03, 0.08), (0.07, 0.05, 0.06)):
        dd = np.hypot(nx - cx, ny - cy); rgb *= (1 - 0.45 * (dd < cr) - 0.25 * ((dd < cr * 1.12) & (dd >= cr)))[..., None]
    a = np.clip((1.02 - rr) / 0.04, 0, 1) * 255
    img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA"); _om20[r] = img
    return img
def _hook20(img, th, t, cx=W / 2, cy=930):
    d = ImageDraw.Draw(img); pts = _az20(cx, cy)
    d.polygon(pts, fill=(36, 44, 70)); d.line(pts + [pts[0]], fill=tuple(th["accent2"]), width=5)
    R.paste_c(img, _olympus20(300 * OM_K), cx + 8, cy + 6, 0.8)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).line(pts + [pts[0]], fill=tuple(th["accent2"]) + (255,), width=7); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    d.text((cx + 300, cy - 470), "ARIZONA", font=F(40, "Black"), fill=tuple(th["accent2"]), anchor="mm")
    text(img, (W / 2, 1400), "same scale · Olympus Mons, Mars", 40, (235, 220, 210), w="ExtraBold", stroke=3)
def olympus_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); d = ImageDraw.Draw(img)
    if mode == "hook":
        _hook20(img, th, t)
    elif mode == "mars":
        R.paste_c(img, R.planet_sprite(420, (190, 95, 60), light=(-0.7, -0.4)), W / 2, 950)
        q = 300 / 3389.5 * 420; R.paste_c(img, _olympus20(q), W / 2 - 150, 760, ease(bp * 3))
        d = ImageDraw.Draw(img); d.ellipse([W / 2 - 150 - q - 10, 760 - q - 10, W / 2 - 150 + q + 10, 760 + q + 10], outline=acc, width=4)
        text(img, (W / 2 + 120, 640), "Olympus Mons", 46, acc, w="ExtraBold", stroke=3)
        text(img, (W / 2, 1430), "Mars, 6,779 km wide", 40, (235, 220, 210), w="Bold", stroke=3)
    elif mode == "flat":
        x0, x1, base = 90, W - 90, 1000; k = (x1 - x0) / 600.0; ex = lerp(1, 10, easeio((bp - 0.45) / 0.4))
        pts = [(x0 + i / 60 * (x1 - x0), base - 22 * k * ex * max(0, 1 - abs(i / 60 * 2 - 1)) ** 0.9) for i in range(61)]
        d.polygon([(x0, base)] + pts + [(x1, base)], fill=(196, 110, 66)); d.line([(40, base), (W - 40, base)], fill=(240, 220, 200), width=3)
        ew = 30 * k; eh = 8.85 * k * ex; exx = x1 - 60
        d.polygon([(exx - ew, base), (exx, base - eh), (exx + ew * 0.6, base)], fill=(225, 230, 240))
        text(img, (W / 2, 700), "TRUE SCALE" if ex < 1.5 else f"heights × {ex:.0f}", 56, acc, stroke=4)
        text(img, (W / 2, 1110), "22 km tall · 600 km wide", 48, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (exx, base - eh - 40), "Everest", 30, (225, 230, 240), w="Bold", stroke=3, a=ease((bp - 0.5) / 0.2))
        text(img, (W / 2, 1180), "2.5 Everests high", 44, acc2, w="ExtraBold", stroke=3, a=ease((bp - 0.6) / 0.2))
    elif mode == "walk":
        x0, x1, b0 = 80, W - 80, 1180; y_ = lambda x: b0 - (x - x0) / (x1 - x0) * 330
        d.polygon([(x0, b0 + 200), (x0, b0), (x1, y_(x1)), (x1, b0 + 200)], fill=(176, 96, 58))
        d.line([(x0, b0), (x1, y_(x1))], fill=(230, 170, 120), width=5)
        px = lerp(x0 + 40, x1 - 40, bp); py = y_(px); sw = math.sin(t * 9) * 12
        d.ellipse([px - 12, py - 110, px + 12, py - 86], fill=(255, 255, 255)); d.line([(px, py - 86), (px, py - 40)], fill=(255, 255, 255), width=7)
        d.line([(px, py - 40), (px - sw, py)], fill=(255, 255, 255), width=7); d.line([(px, py - 40), (px + sw, py)], fill=(255, 255, 255), width=7)
        km = 300 * bp
        text(img, (W / 2, 560), f"{km:,.0f} km", 110, acc, stroke=4)
        text(img, (W / 2, 660), f"day {km / 30:.0f} of walking (30 km a day)", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (W / 2, 1460), "slope drawn steeper than real", 28, (190, 180, 175), w="SemiBold", stroke=2)
    elif mode == "tail":
        if bp > 0.6:
            q = easeio((bp - 0.6) / 0.4); base_ = img.copy(); _hook20(base_, th, t)
            tmp = img.copy(); R.paste_c(tmp, _olympus20(300 * OM_K), W / 2 + 8, 936); img.paste(Image.blend(tmp, base_, q)); return
        R.paste_c(img, _olympus20(300 * OM_K), W / 2 + 8, 936)
        text(img, (W / 2, 1400), "a volcano the size of a state", 44, acc2, w="ExtraBold", stroke=3)


# ---- scale21: "hexagon" — the six-sided jet stream on Saturn's north pole (NASA/Cassini: ~30,000 km across, winds ~322 km/h), Earth to scale
HX_KM = 30000.0; SAT_EQ_KM = 60268.0
_hx21 = {}
def _satpole21(r, hue=0.0):
    """Saturn seen from straight above the north pole (code-drawn): banded concentric clouds, darker inner cap whose colour goes
    blue (hue 0) -> gold (hue 1), small polar vortex, terminator shading. Cached per (r, hue step)."""
    r = int(r); hk = round(hue, 2); key = (r, hk)
    if key in _hx21: return _hx21[key]
    s = 2 * r + 8; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); nx, ny = (xx - s / 2) / r, (yy - s / 2) / r
    rr = np.sqrt(nx ** 2 + ny ** 2); ang = np.arctan2(ny, nx)
    band = 0.5 + 0.5 * np.sin(rr * 38 + 0.6 * np.sin(ang * 3 + rr * 9))
    outer = np.array([222, 196, 150], np.float32); inner_b = np.array([70, 110, 160], np.float32); inner_g = np.array([200, 160, 90], np.float32)
    inner = inner_b * (1 - hk) + inner_g * hk
    cap = np.clip((0.42 - rr) / 0.12, 0, 1)[..., None]
    rgb = outer[None, None] * (1 - cap) + inner[None, None] * cap
    rgb = rgb * (0.86 + 0.18 * band)[..., None]
    shade = np.clip(0.55 + 0.6 * (-nx * 0.5 - ny * 0.3) + 0.4 * (1 - rr ** 2), 0.25, 1.15)
    rgb *= shade[..., None]
    vort = np.clip(1 - rr / 0.05, 0, 1); rgb = rgb * (1 - 0.5 * vort[..., None]) + np.array([255, 240, 220]) * 0.5 * vort[..., None] * 0.6
    a = np.clip((1.0 - rr) * r / 1.5, 0, 1) * 255
    img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA"); _hx21[key] = img
    return img
def _hexpts21(cx, cy, rad, rot=0.0, wob=0.0, t=0.0):
    pts = []
    for i in range(6):
        for j in range(8):  # slightly wavy edges, like the real jet stream
            u = j / 8; a0 = rot + i * math.pi / 3; a1 = a0 + math.pi / 3
            x = lerp(math.cos(a0), math.cos(a1), u); y = lerp(math.sin(a0), math.sin(a1), u)
            k = 1 + wob * math.sin(u * math.pi * 2 + t * 2 + i) * 0.015
            pts.append((cx + x * rad * k, cy + y * rad * k))
    return pts
def _hexdraw21(img, cx, cy, rad, col, t, rot=0.0, width=7, a=1.0, flow=True):
    pts = _hexpts21(cx, cy, rad, rot, 1.0, t)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line(pts + [pts[0]], fill=col + (int(110 * a),), width=width * 3)
    d.line(pts + [pts[0]], fill=col + (int(255 * a),), width=width)
    if flow:  # bright dashes racing around the edge = the wind
        n = len(pts)
        for k in range(14):
            p = (t * 0.07 + k / 14) % 1 * n; i0 = int(p); f = p - i0; q0 = pts[i0 % n]; q1 = pts[(i0 + 1) % n]
            x, y = lerp(q0[0], q1[0], f), lerp(q0[1], q1[1], f)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255, int(230 * a)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.8)); img.alpha_composite(lay)
def _hook21(img, th, t, cy=930):
    k = 820 / HX_KM; rp = SAT_EQ_KM * k  # planet radius ~1650 px: only the polar region shows
    R.paste_c(img, _satpole21(rp, 0.85), W / 2, cy)
    rot = t * 0.05; _hexdraw21(img, W / 2, cy, HX_KM / 2 * k, tuple(th["accent"]), t, rot)
    er = EARTH_KM / 2 * k
    for sx in (-1, 1): R.paste_c(img, R.earth_sprite(int(er), glow=None), W / 2 + sx * (er + 4), cy)
    text(img, (W / 2, cy + 470), "2 Earths, to scale", 44, (255, 255, 255), w="ExtraBold", stroke=3)
def hexagon_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (polar view: hexagon 30,000 km wide with two Earths side by side inside, TO SCALE) | globe (whole Saturn from above
    the pole with rings, the hexagon glowing at the top; ruler 30,000 km) | side (one 15,000 km edge vs Earth, wind streaks + counter to
    322 km/h vs a hurricane) | years (timeline 1981 Voyager -> 2006 Cassini -> 2017; cap colour shifts blue -> gold, NASA 2012–2016) |
    tail (dissolves back into the hook = loop)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook":
        _hook21(img, th, t)
    elif mode == "globe":
        r = 330; cx, cy = W / 2, 980
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for rr_, c_, w_ in ((r * 2.25, (200, 180, 140, 90), 40), (r * 1.95, (225, 205, 165, 170), 60), (r * 1.6, (210, 190, 150, 130), 40)):
            d.ellipse([cx - rr_, cy - rr_, cx + rr_, cy + rr_], outline=c_, width=w_)
        img.alpha_composite(lay)
        R.paste_c(img, _satpole21(r, 0.85), cx, cy)
        hr = HX_KM / 2 / SAT_EQ_KM * r * lerp(1, 1.0, bp)
        _hexdraw21(img, cx, cy, hr, acc, t, t * 0.05, width=5)
        d = ImageDraw.Draw(img); y0 = cy + r * 2.25 + 20 if False else 1420
        x0, x1 = cx - hr, cx + hr; q = ease((t - 0.6) / 0.6)
        d.line([(x0, cy), (lerp(x0, x1, q), cy)], fill=(255, 255, 255), width=4)
        text(img, (W / 2, cy - r - 230), "Saturn, seen from above its north pole", 38, (235, 225, 205), w="Bold", stroke=3)
        text(img, (W / 2, cy + 90), "30,000 km", 46, (255, 255, 255), w="ExtraBold", stroke=3, a=q)
    elif mode == "side":
        k = 700 / 15000.0; y = 600; x0 = W / 2 - 350; x1 = W / 2 + 350
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        rng = random.Random(21)
        for i in range(50):  # wind streaks racing along the edge
            yy = y + rng.uniform(-50, 50); L = rng.uniform(80, 240); sp = rng.uniform(500, 900)
            xx = (rng.uniform(0, W + L) + t * sp) % (W + L) - L
            d.line([(xx, yy), (xx + L, yy)], fill=acc + (int(rng.uniform(60, 200)),), width=rng.choice([3, 4, 6]))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img); d.line([(x0, y), (x1, y)], fill=acc, width=9)
        for xe in (x0, x1): d.line([(xe, y - 30), (xe, y + 30)], fill=acc, width=6)
        text(img, (W / 2, y - 80), "one side of the hexagon", 40, acc, w="ExtraBold", stroke=3)
        er = EARTH_KM / 2 * k; yb = y + 110; d.line([(x0, yb), (x0 + 2 * er, yb)], fill=(150, 205, 255), width=7)
        for xe in (x0, x0 + 2 * er): d.line([(xe, yb - 22), (xe, yb + 22)], fill=(150, 205, 255), width=5)
        R.paste_c(img, R.earth_sprite(int(er), glow=None), x0 + er, yb + 40 + er, ease((t - 0.2) / 0.4))
        text(img, (x0 + 2 * er + 20, yb), "Earth", 36, (160, 210, 255), w="ExtraBold", stroke=3, anchor="lm")
        kmh = 322 * easeio((t - 0.3) / max(0.8, dur * 0.6))
        text(img, (W / 2, 1400), f"{kmh:,.0f} km/h winds", 76, (255, 255, 255), stroke=4)
    elif mode == "years":
        yr = lerp(1981, 2017, easeio((t - 0.3) / max(0.8, dur * 0.7))); hue = max(0, min(1, (yr - 2009) / 7))
        cy = 860; k = 560 / HX_KM; R.paste_c(img, _satpole21(SAT_EQ_KM * k, hue), W / 2, cy)
        _hexdraw21(img, W / 2, cy, HX_KM / 2 * k, acc, t, t * 0.05, width=5)
        d = ImageDraw.Draw(img); x0, x1, ty = 110, W - 110, 1300
        d.line([(x0, ty), (x1, ty)], fill=(170, 175, 200), width=4)
        for y_, lab in ((1981, "Voyager"), (2006, "Cassini"), (2017, "Cassini ends")):
            x = lerp(x0, x1, (y_ - 1981) / 36); d.ellipse([x - 10, ty - 10, x + 10, ty + 10], fill=acc2)
            d.text((x, ty + 44), str(y_), font=F(30, "Black"), fill=(235, 235, 245), anchor="mm")
            d.text((x, ty - 40), lab, font=F(28, "Bold"), fill=acc2, anchor="mm")
        x = lerp(x0, x1, (yr - 1981) / 36); d.polygon([(x - 16, ty - 70), (x + 16, ty - 70), (x, ty - 50)], fill=(255, 255, 255))
        text(img, (W / 2, 470), f"{yr:.0f}", 110, (255, 255, 255), stroke=4)
        text(img, (W / 2, 1420), "still there, decades later", 42, acc, w="ExtraBold", stroke=3, a=ease((t - 1.0) / 0.5))
    elif mode == "tail":
        q = easeio((bp - 0.55) / 0.45) if bp > 0.55 else 0.0
        base_ = img.copy(); _hook21(base_, th, t)
        img.paste(base_)


# ---- scale22: "moonmap" — the Moon (3,474.8 km, NASA) dropped TO SCALE on Australia (almost 4,000 km east to west, Geoscience Australia);
# surface: Moon 37.9 million km² (NASA) = 4.9 Australias (7.69 million km²); Africa 30.4, Asia 44.6 million km².
AU22 = [(114.1, -21.8), (116.7, -20.6), (118.9, -20.3), (121.0, -19.5), (122.2, -18.0), (122.9, -16.4), (124.2, -16.3), (125.2, -14.6),
        (126.9, -13.8), (128.2, -15.0), (129.6, -14.9), (130.2, -12.9), (131.0, -12.2), (132.6, -11.4), (133.4, -11.8), (135.9, -12.2),
        (136.8, -12.3), (135.9, -13.4), (135.5, -14.7), (137.0, -15.9), (139.3, -17.4), (140.8, -17.4), (141.5, -15.0), (141.6, -12.6),
        (142.5, -10.7), (143.5, -12.9), (144.4, -14.3), (145.4, -15.0), (146.0, -17.5), (146.3, -19.0), (148.8, -20.3), (150.0, -22.1),
        (151.5, -24.0), (153.1, -25.5), (153.6, -28.6), (153.0, -31.0), (151.5, -33.5), (150.1, -36.3), (149.9, -37.5), (147.7, -37.9),
        (146.3, -39.1), (144.9, -37.9), (143.5, -38.8), (141.6, -38.4), (140.0, -37.5), (139.6, -36.2), (138.1, -35.6), (138.5, -34.6),
        (137.8, -32.9), (137.5, -34.2), (136.0, -34.9), (135.2, -34.5), (134.2, -32.7), (131.2, -31.5), (128.9, -31.7), (126.0, -32.3),
        (123.7, -33.9), (120.0, -34.0), (117.9, -35.1), (116.0, -34.8), (115.0, -34.3), (115.0, -33.5), (115.7, -32.3), (115.0, -29.5),
        (114.6, -28.5), (113.2, -26.2), (113.7, -24.5), (113.4, -22.6)]
TAS22 = [(144.6, -40.7), (148.3, -40.9), (148.2, -42.2), (147.2, -43.5), (146.0, -43.6), (145.2, -42.2)]
def _au22(cx, cy, kpx, poly=AU22):
    lon0, lat0 = 133.4, -27.0; kx = 111.32 * math.cos(math.radians(27.4)); ky = 110.9
    return [(cx + (lo - lon0) * kx * kpx, cy - (la - lat0) * ky * kpx) for lo, la in poly]
def _map22(img, cx, cy, kpx, col_fill, col_line, a=1.0, w=5):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for poly in (AU22, TAS22):
        pts = _au22(cx, cy, kpx, poly); d.polygon(pts, fill=col_fill + (int(255 * a),)); d.line(pts + [pts[0]], fill=col_line + (int(255 * a),), width=w)
    img.alpha_composite(lay)
_mm22 = {}
def _moonglass22(r, alpha=0.72):
    key = (int(r), alpha)
    if key not in _mm22:
        m = R.moon8(int(r)); a_ = m.getchannel("A").point(lambda v: int(v * alpha)); m = m.copy(); m.putalpha(a_); _mm22[key] = m
    return _mm22[key]
def _hook22(img, th, t, cx=W / 2, cy=900):
    kpx = 940 / 4000.0
    _map22(img, cx, cy, kpx, (196, 120, 64), (255, 205, 150))
    mr = 3474.8 / 2 * kpx; R.paste_c(img, _moonglass22(mr), cx + 12, cy + 30 + 6 * math.sin(t * 2))
    d = ImageDraw.Draw(img); y = cy + 470
    xs = _au22(cx, cy, kpx); xmin = min(p[0] for p in xs); xmax = max(p[0] for p in xs)
    d.line([(xmin, y), (xmax, y)], fill=(255, 205, 150), width=5); d.line([(cx + 12 - mr, y + 34), (cx + 12 + mr, y + 34)], fill=(220, 225, 240), width=5)
    text(img, (W / 2, y + 90), "same scale", 36, (230, 230, 240), w="Bold", stroke=3)
def moonmap_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (Australia, hand-traced simplified outline, with the Moon as a translucent disc TO SCALE on top; two width bars) |
    ruler (two bars grow: Australia ~4,000 km vs Moon 3,475 km, counters) | edges (the Moon slides across the map; the two coasts that
    stick out glow) | peel (the Moon's surface peeled into a flat grid; 5 Australia silhouettes fill it, counter 0 -> 4.9) | land (bars in
    million km²: Australia 7.7 / Africa 30.4 / Moon 37.9 / Asia 44.6) | tail (back to the hook = loop)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); d = ImageDraw.Draw(img)
    if mode == "hook":
        _hook22(img, th, t)
    elif mode == "ruler":
        kpx = 900 / 4000.0; x0 = W / 2 - 450; q = easeio((t - 0.3) / max(0.8, dur * 0.6))
        for i, (lab, km, col) in enumerate((("Australia, coast to coast", 4000, acc), ("the Moon", 3474.8, (220, 225, 240)))):
            y = 760 + i * 300; L = km * kpx * q
            d.rounded_rectangle([x0, y, x0 + max(10, L), y + 70], 18, fill=col)
            text(img, (x0, y - 50), lab, 42, col, w="ExtraBold", stroke=3, anchor="lm")
            text(img, (x0 + max(10, L) - 10, y + 125), f"{km * q:,.0f} km", 56, (255, 255, 255), stroke=4, anchor="rm")
        if i == 1: R.paste_c(img, R.moon8(70), x0 + 3474.8 * kpx * q + 90, 1095, ease((q - 0.9) * 10))
        text(img, (W / 2, 1420), "almost 4,000 km  vs  3,475 km", 40, acc2, w="ExtraBold", stroke=3, a=ease((t - 1.2) / 0.5))
    elif mode == "edges":
        kpx = 940 / 4000.0; cx, cy = W / 2, 900
        _map22(img, cx, cy, kpx, (150, 90, 50), (255, 205, 150))
        mr = 3474.8 / 2 * kpx; mx = lerp(cx - 260, cx + 12, easeio((t - 0.2) / max(0.8, dur * 0.5)))
        R.paste_c(img, _moonglass22(mr, 0.9), mx, cy + 30)
        pts = _au22(cx, cy, kpx); west = min(pts, key=lambda p: p[0]); east = max(pts, key=lambda p: p[0])
        g = 0.5 + 0.5 * math.sin(t * 6); a = ease((t - dur * 0.55) / 0.4)
        for p in (west, east):
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([p[0] - 46, p[1] - 46, p[0] + 46, p[1] + 46], outline=acc + (int(255 * a * (0.6 + 0.4 * g)),), width=8); img.alpha_composite(lay)
        text(img, (W / 2, 1420), "both coasts stick out", 46, acc, w="ExtraBold", stroke=3, a=a)
    elif mode == "peel":
        gx0, gy0, gw, gh = 90, 560, 900, 620  # flat sheet = the Moon's whole surface (area to scale with the 5 maps)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle([gx0, gy0, gx0 + gw, gy0 + gh], fill=(150, 150, 160, 255), outline=(230, 230, 240, 255), width=4)
        rng = random.Random(22)
        for _ in range(70):
            x = rng.uniform(gx0 + 10, gx0 + gw - 10); y = rng.uniform(gy0 + 10, gy0 + gh - 10); r_ = rng.uniform(4, 22)
            dl.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(120, 120, 132, 255))
        img.alpha_composite(lay)
        kpx = math.sqrt(gw * gh / 37.9e6) * 0.97  # px per km so the sheet area = 37.9 million km²
        n = 4.93 * easeio((t - 0.4) / max(0.8, dur * 0.65)); cells = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0.5)]
        cw, ch = gw / 3, gh / 2
        for i, (c, r_) in enumerate(cells):
            f = max(0, min(1, n - i))
            if f <= 0: continue
            _map22(img, gx0 + cw * (c + 0.5), gy0 + ch * (r_ + 0.5), kpx * (0.6 + 0.4 * ease(f)), (196, 120, 64), (255, 205, 150), a=ease(f * 2), w=3)
        text(img, (W / 2, 1300), f"{n:.1f} Australias", 96, acc, stroke=4)
        text(img, (W / 2, 1400), "the Moon's whole surface, laid flat", 38, (235, 235, 245), w="Bold", stroke=3)
    elif mode == "land":
        rows = [("Australia", 7.69, (196, 120, 64)), ("Africa", 30.37, (230, 170, 90)), ("THE MOON", 37.9, (225, 228, 240)), ("Asia", 44.58, (120, 190, 160))]
        x0, x1 = 120, W - 120; q = easeio((t - 0.3) / max(0.8, dur * 0.6))
        for i, (lab, v_, col) in enumerate(rows):
            y = 640 + i * 190; L = (x1 - x0) * v_ / 46 * q
            d.rounded_rectangle([x0, y, x0 + max(8, L), y + 66], 16, fill=col)
            text(img, (x0, y - 34), lab, 40, col, w="ExtraBold", stroke=3, anchor="lm")
            text(img, (x1, y - 34), f"{v_ * q:.1f}", 40, (255, 255, 255), stroke=3, anchor="rm")
        text(img, (W / 2, 1450), "million km² of land", 38, (235, 235, 245), w="Bold", stroke=3)
    elif mode == "tail":  # land bars, then cut back to the hook frame for the loop
        if bp < 0.62: moonmap_vis(img, dict(v, mode="land"), th, t, dur, bp)
        else: _hook22(img, th, t)

# ---- scale23: "sunspot" — AR 12192 (Oct 2014, ~129,000 km) on code-drawn granulation, Earths and Jupiter TO SCALE (900 px = 129,000 km)
_gran23 = {}
def _granulation23(w, h, seed=23, cell=34):
    key = (w, h, cell)
    if key not in _gran23:
        rng = np.random.default_rng(seed); gw, gh = w // cell + 3, h // cell + 3
        px = (np.arange(gw)[:, None] + rng.uniform(0.15, 0.85, (gw, gh))) * cell; py = (np.arange(gh)[None, :] + rng.uniform(0.15, 0.85, (gw, gh))) * cell
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); ix = (xx // cell).astype(int); iy = (yy // cell).astype(int)
        d1 = np.full((h, w), 1e9, np.float32); d2 = np.full((h, w), 1e9, np.float32)
        for dx in (-1, 0, 1, 2):
            for dy in (-1, 0, 1, 2):
                cx = np.clip(ix + dx, 0, gw - 1); cy = np.clip(iy + dy, 0, gh - 1)
                dd = np.hypot(xx - px[cx, cy], yy - py[cx, cy]); m = dd < d1
                d2 = np.where(m, d1, np.minimum(d2, dd)); d1 = np.where(m, dd, d1)
        edge = np.clip((d2 - d1) / (cell * 0.35), 0, 1)
        v = 0.55 + 0.45 * edge
        base = np.array([150, 40, 0], np.float32); hi = np.array([255, 168, 56], np.float32)
        arr = base + (hi - base) * v[..., None]
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        if w == W:  # full-width band: fade the top and bottom edges into space
            al = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / 140.0, 0, 1); im.putalpha(Image.fromarray((al[:, None] * 255 * np.ones((1, w))).astype(np.uint8)))
        _gran23[key] = im
    return _gran23[key]

def _spot23(img, cx, cy, wpx, q=1.0, t=0.0):
    """umbra + filamented penumbra, total width wpx × q"""
    w = wpx * q
    if w < 4: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(1223)
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48; rr = w / 2 * (1 + 0.07 * math.sin(3 * a + 1) + 0.05 * math.sin(5 * a)); pts.append((cx + rr * math.cos(a), cy + rr * 0.72 * math.sin(a)))
    d.polygon(pts, fill=(96, 28, 4, 255))
    for k in range(220):
        a = rng.uniform(0, 2 * math.pi); r0 = w * 0.2; r1 = w / 2 * rng.uniform(0.85, 1.05)
        d.line([(cx + r0 * math.cos(a), cy + r0 * 0.72 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * 0.72 * math.sin(a))], fill=(140, 52, 10, 200), width=max(1, int(w / 300)))
    for (ox, oy, s) in ((-0.06, 0.0, 0.26), (0.12, 0.05, 0.16), (-0.2, -0.06, 0.11)):
        ux, uy, ur = cx + ox * w, cy + oy * w * 0.72, s * w
        d.ellipse([ux - ur, uy - ur * 0.75, ux + ur, uy + ur * 0.75], fill=(46, 14, 6, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, w / 260))))

def _earthrow23(img, cx, cy, wpx, n, t=0.0, a=1.0):
    er = wpx / 129000 * 12742 / 2; x0 = cx - wpx / 2 + er
    for i in range(int(n)):
        R.paste_c(img, R.earth_sprite(int(er), glow=None), x0 + i * 2 * er, cy, a)
    return er

def _hook23(img, th, t, cy=930):
    gr = _granulation23(W, 1000); img.alpha_composite(gr, (0, cy - 500))
    _spot23(img, W / 2, cy, 900, 1.0, t)
    _earthrow23(img, W / 2, cy, 900, 10, t)
    d = ImageDraw.Draw(img); y = cy + 260
    d.line([(W / 2 - 450, y), (W / 2 + 450, y)], fill=(255, 255, 255), width=5)
    text(img, (W / 2, y + 50), "≈ 129,000 km", 44, (255, 255, 255), stroke=4)

def sunspot_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (granulation + spot + 10 Earths) | grow (spot grows over the days, width counter) | row (Earths drop in one by one,
    counter) | jupiter (Jupiter's disc to scale over the spot) | sun (whole Sun with the spot at 9% of its width) | tail (sun, then the hook)"""
    acc = tuple(th["accent"]); mode = v.get("mode", "hook"); cy = 930
    if mode == "hook":
        _hook23(img, th, t)
    elif mode == "grow":
        img.alpha_composite(_granulation23(W, 1000), (0, cy - 500)); q = easeio((t - 0.2) / max(0.8, dur * 0.75))
        _spot23(img, W / 2, cy, 900, lerp(0.15, 1.0, q), t)
        text(img, (W / 2, cy + 300), f"{129000 * lerp(0.15, 1.0, q):,.0f} km", 72, (255, 255, 255), stroke=5)
        text(img, (W / 2, cy + 380), "October 2014", 40, acc, w="ExtraBold", stroke=3)
    elif mode == "row":
        img.alpha_composite(_granulation23(W, 1000), (0, cy - 500)); _spot23(img, W / 2, cy, 900, 1.0, t)
        n = 10 * easeio((t - 0.2) / max(0.8, dur * 0.8))
        er = _earthrow23(img, W / 2, cy, 900, int(n), t)
        if n % 1 > 0.05 and n < 10:
            i = int(n); x = W / 2 - 450 + er + i * 2 * er; yy = lerp(cy - 400, cy, ease((n % 1)))
            R.paste_c(img, R.earth_sprite(int(er), glow=None), x, yy)
        text(img, (W / 2, cy + 300), f"{int(n)} EARTHS", 90, acc, stroke=5)
    elif mode == "jupiter":
        img.alpha_composite(_granulation23(W, 1000), (0, cy - 500)); _spot23(img, W / 2, cy, 900, 1.0, t)
        jr = 900 / 129000 * 142984 / 2; a = ease((t - 0.3) / 0.6)
        R.paste_c(img, R.planet_sprite(int(jr), (215, 175, 130), light=(-0.7, -0.5)), W / 2, cy, a * 0.8)
        d = ImageDraw.Draw(img); d.ellipse([W / 2 - jr, cy - jr, W / 2 + jr, cy + jr], outline=(255, 255, 255), width=4)
        text(img, (W / 2, cy + jr + 60), "Jupiter · 142,984 km", 46, (255, 255, 255), stroke=4)
    elif mode in ("sun", "tail"):
        if mode == "tail" and bp > 0.6:
            _hook23(img, th, t); return
        q = easeio((t - 0.2) / max(0.8, dur * 0.6)); sr = 470
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gr = _granulation23(2 * sr, 2 * sr, cell=9); mask = Image.new("L", gr.size, 0); ImageDraw.Draw(mask).ellipse([0, 0, 2 * sr - 1, 2 * sr - 1], fill=255)
        yy, xx = np.mgrid[0:2 * sr, 0:2 * sr]; rr = np.sqrt((xx - sr) ** 2 + (yy - sr) ** 2) / sr
        limb = np.clip(1 - 0.55 * (1 - np.sqrt(np.clip(1 - rr ** 2, 0, 1))), 0, 1)
        g2 = np.array(gr).astype(np.float32); g2[..., :3] *= limb[..., None]; g2 = Image.fromarray(np.clip(g2, 0, 255).astype(np.uint8), "RGBA"); g2.putalpha(mask)
        R.paste_c(img, R.radial(int(sr * 2.6), [(0, (255, 170, 60, 140)), (0.75, (255, 140, 40, 60)), (1, (255, 120, 30, 0))]), W / 2, cy)
        img.alpha_composite(g2, (int(W / 2 - sr), int(cy - sr)))
        sx, sy = W / 2 - 120, cy + 60
        _spot23(img, sx, sy, 2 * sr * 129000 / 1391400, 1.0, t)
        d = ImageDraw.Draw(img); rw = 2 * sr * 0.0927
        d.ellipse([sx - rw, sy - rw, sx + rw, sy + rw], outline=(255, 255, 255), width=4)
        text(img, (W / 2, cy + sr + 70), "the whole Sun · 1,391,400 km", 44, (255, 255, 255), stroke=4)
        if mode == "tail": text(img, (W / 2, cy - sr - 60), "6 X-CLASS FLARES", 64, acc, stroke=5)

# ---- scale24: "carve" — 50 Moons inside Earth (volume ratio 49.3, NASA diameters 12,742 / 3,474.8 km). Earth is carved into Moon-sized
# balls: the globe shrinks by the cube root of what is left while each Moon flies into a hex-packed pile below (7 rows × 7). Then the twist:
# by mass it takes 81 Moons (NASA masses 5.972e24 / 7.346e22 kg; densities 5.51 vs 3.34 g/cm³).
CV_ER, CV_EC = 170, (W / 2, 620)
CV_MR = CV_ER * 3474.8 / 12742
def _slots24(n=49, base=1470, cx=W / 2, r=CV_MR):
    out = []
    for k in range(n):
        j, i = divmod(k, 7); off = r if j % 2 else 0
        out.append((cx - 7 * r + r + i * 2 * r + off - r / 2, base - r - j * r * 1.732))
    return out
def _pile24(img, n, a=1.0, r=CV_MR):
    for k, (x, y) in enumerate(_slots24()[:int(n)]): R.paste_c(img, R.moon8(int(r)), x, y, a)
def _hook24(img, th, t):
    ex, ey = CV_EC
    R.paste_c(img, R.earth_sprite(CV_ER), ex, ey + 4 * math.sin(t * 2))
    _pile24(img, 49)
    text(img, (W / 2, 845), "=", 90, tuple(th["accent"]), stroke=4)
def carve_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (Earth = pile of 49 Moons) | width (side by side + width bars, 3.7×) | carve (Earth shrinks by cube root of the
    remaining volume, Moons fly into the pile, counter to 49.3) | mass (7×7 = volume vs 9×9 = mass grids, density note) | tail (mass, then hook)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.55):
        _hook24(img, th, t); return
    if mode == "width":
        q = easeio((t - 0.2) / 0.9); er, mr = 300, 300 * 3474.8 / 12742; cy = 860
        R.paste_c(img, R.earth_sprite(er), 360, cy); R.paste_c(img, R.moon8(int(mr)), lerp(W + 120, 860, q), cy)
        d = ImageDraw.Draw(img); y = cy + er + 50
        d.line([(60, y), (660, y)], fill=(130, 180, 255), width=6); d.line([(860 - mr, y), (860 + mr, y)], fill=(225, 225, 235), width=6)
        text(img, (360, y + 50), "12,742 km", 46, (130, 180, 255), stroke=4); text(img, (860, y + 50), "3,475 km", 46, (225, 225, 235), stroke=4)
        text(img, (W / 2, y + 150), "only 3.7× wider", 64, acc, a=ease((t - 1.0) / 0.4), stroke=5)
        return
    if mode == "carve":
        n = 49.34 * easeio((t - 0.3) / max(0.8, dur * 0.8)); ex, ey = CV_EC
        er = CV_ER * max(0.0, 1 - n / 49.34) ** (1 / 3)
        d = ImageDraw.Draw(img); d.ellipse([ex - CV_ER, ey - CV_ER, ex + CV_ER, ey + CV_ER], outline=(130, 180, 255), width=3)
        if er > 3: R.paste_c(img, R.earth_sprite(int(er), glow=None), ex, ey)
        _pile24(img, min(49, int(n)))
        k = int(n)
        if k < 49 and n % 1 > 0.02:
            sx, sy = _slots24()[k]; f = ease(n % 1)
            x = lerp(ex, sx, f); y = lerp(ey, sy, f) - 160 * math.sin(math.pi * f)
            R.paste_c(img, R.moon8(int(CV_MR)), x, y)
        text(img, (170, 610), f"{min(n, 49.34):.0f}" if n < 49 else "49.3", 110, acc, stroke=5)
        text(img, (170, 690), "MOONS", 40, (255, 255, 255), stroke=3)
        text(img, (910, 640), "by volume", 38, acc2, w="ExtraBold", stroke=3)
        return
    if mode in ("mass", "tail"):
        q = easeio((t - 0.2) / max(0.8, dur * (0.75 if mode == "mass" else 0.45))); r = 22; cy0 = 540
        # left: 7×7 = volume, right: 9×9 = mass
        for k in range(49):
            j, i = divmod(k, 7); R.paste_c(img, R.moon8(r), 120 + r + i * 2.1 * r, cy0 + 160 + j * 2.1 * r)
        nm = int(81 * q)
        for k in range(nm):
            j, i = divmod(k, 9); R.paste_c(img, R.moon8(r), 600 + r + i * 2.1 * r, cy0 + 160 + j * 2.1 * r)
        text(img, (120 + 7 * 2.1 * r / 2, cy0 + 70), "49", 90, acc2, stroke=4); text(img, (120 + 7 * 2.1 * r / 2, cy0 + 140 + 9 * 2.1 * r + 40), "to FILL Earth", 38, acc2, w="ExtraBold", stroke=3)
        text(img, (600 + 9 * 2.1 * r / 2, cy0 + 70), f"{nm}", 90, acc, stroke=4); text(img, (600 + 9 * 2.1 * r / 2, cy0 + 140 + 9 * 2.1 * r + 40), "to WEIGH as much", 38, acc, w="ExtraBold", stroke=3)
        text(img, (W / 2, cy0 + 140 + 9 * 2.1 * r + 130), "Earth 5.5 g/cm³  ·  Moon 3.3 g/cm³", 40, (235, 235, 245), w="Bold", a=ease((t - 1.2) / 0.4), stroke=3)

# ---- scale25: "sgra" — Sagittarius A*, ~4.3 million Suns (GRAVITY/EHT), event horizon radius 2GM/c² = 12.7 million km, dropped where our Sun
# is: it sits inside Mercury's orbit (a = 57.9 million km) — 4.5 horizons fit across the orbit, 18 Suns across the horizon.
SG_RM, SG_C = 400, (W / 2, 900)
SG_KPX = 57.9e6 / SG_RM; SG_RH = 12.7e6 / SG_KPX
def _bh25(img, cx, cy, r, t, a=1.0):
    rr = int(r * 2.2); g = R.radial(rr * 2, [(0, (0, 0, 0, 0)), (0.42, (255, 150, 60, 0)), (0.47, (255, 200, 120, int(230 * a))), (0.6, (255, 120, 40, int(120 * a))), (1, (120, 40, 10, 0))])
    R.paste_c(img, g, cx, cy)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    hot = 0.5 + 0.5 * math.sin(t * 1.3)
    d.arc([cx - r * 1.12, cy - r * 1.12, cx + r * 1.12, cy + r * 1.12], 20, 160, fill=(255, 235, 190, int(255 * a * (0.6 + 0.4 * hot))), width=max(2, int(r * 0.12)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, r * 0.05))))
    d = ImageDraw.Draw(img); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 0, 0))
def _orbit25(img, cx, cy, rad, t, a=1.0, label=True):
    d = ImageDraw.Draw(img); n = 120
    for k in range(0, n, 2):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        d.line([(cx + rad * math.cos(a0), cy + rad * math.sin(a0)), (cx + rad * math.cos(a1), cy + rad * math.sin(a1))], fill=(170, 175, 200), width=3)
    an = t * 0.9; R.paste_c(img, R.planet_sprite(9, (180, 170, 160)), cx + rad * math.cos(an), cy + rad * math.sin(an), a)
    if label: text(img, (cx, cy - rad - 40), "Mercury's orbit", 40, (210, 215, 235), w="ExtraBold", a=a, stroke=3)
def _hook25(img, th, t):
    cx, cy = SG_C; _orbit25(img, cx, cy, SG_RM, t); _bh25(img, cx, cy, SG_RH, t)
    text(img, (cx, cy + SG_RM + 60), "same scale", 36, (230, 230, 240), w="Bold", stroke=3)
_SITES25 = [(19.8, -155.5), (32.7, -109.9), (19.0, -97.3), (-23.0, -67.8), (37.1, -3.4), (-90.0, 0.0)]
def sgra_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (Mercury's orbit + horizon to scale at the Sun's place) | mass (Suns spiral in, counter to 4.3 million, the hole
    appears) | row (zoom: 18 Suns across the horizon, counter) | mercury (zoom out to the hook scale; 4.5 dashed horizons across the
    orbit) | far (Earth with the radio sites linked = one Earth-sized telescope, 27,000 light-years) | tail (far, then hook)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy = SG_C
    if mode == "hook" or (mode == "tail" and bp > 0.5):
        _hook25(img, th, t); return
    if mode == "mass":
        q = easeio((t - 0.2) / max(0.8, dur * 0.8)); rng = random.Random(25)
        for i in range(140):
            r0 = rng.uniform(120, 620); ph = rng.uniform(0, 6.283); sp = rng.uniform(0.6, 1.4)
            rr = r0 * (1 - min(1, q * sp * 1.1)) ; an = ph + t * (2.0 + 300 / max(40, rr))
            if rr > 20: R.paste_c(img, R.sun_sprite(6), cx + rr * math.cos(an), cy + rr * 0.8 * math.sin(an))
        _bh25(img, cx, cy, SG_RH * 1.6 * ease((q - 0.3) / 0.7) + 1, t)
        text(img, (cx, cy + 420), f"{4.3e6 * q:,.0f}", 100, acc, stroke=5); text(img, (cx, cy + 500), "SUNS OF MASS", 44, (255, 255, 255), stroke=3)
        return
    if mode == "row":
        rh = 430; rs = rh * 696000 / 12.7e6; _bh25(img, cx, cy, rh, t)
        n = 18.3 * easeio((t - 0.3) / max(0.8, dur * 0.75))
        for i in range(int(n)): R.paste_c(img, R.sun_sprite(int(rs)), cx - rh + rs + i * 2 * rs, cy)
        if n < 18 and n % 1 > 0.05:
            i = int(n); R.paste_c(img, R.sun_sprite(int(rs)), cx - rh + rs + i * 2 * rs, lerp(cy - 500, cy, ease(n % 1)))
        d = ImageDraw.Draw(img); y = cy + rh + 50
        d.line([(cx - rh, y), (cx + rh, y)], fill=(255, 255, 255), width=5)
        text(img, (cx, y + 50), "≈ 25 million km", 46, (255, 255, 255), stroke=4)
        text(img, (cx, cy - rh - 60), f"{min(18, int(n))} SUNS", 80, acc, stroke=5)
        return
    if mode == "mercury":
        z = easeio((t - 0.2) / max(0.8, dur * 0.5)); k = math.exp(lerp(math.log(430 / SG_RH), 0.0, z))
        _orbit25(img, cx, cy, SG_RM * k, t, a=ease(z * 3), label=z > 0.9); _bh25(img, cx, cy, SG_RH * k, t)
        if z >= 1:
            q = easeio((t - 0.2 - dur * 0.5) / max(0.6, dur * 0.3)); d = ImageDraw.Draw(img)
            for i in range(5):
                x0 = cx + (i - 2) * 2 * SG_RH - SG_RH
                if i == 2 or abs(i - 2) > 2.5 * q: continue
                for kk in range(0, 40, 2):
                    a0, a1 = 2 * math.pi * kk / 40, 2 * math.pi * (kk + 1) / 40
                    d.line([(x0 + SG_RH + SG_RH * math.cos(a0), cy + SG_RH * math.sin(a0)), (x0 + SG_RH + SG_RH * math.cos(a1), cy + SG_RH * math.sin(a1))], fill=acc2, width=3)
            text(img, (cx, cy + SG_RM + 70), "4.5 of them fit across", 50, acc2, a=q, stroke=4)
        return
    if mode in ("far", "tail"):
        er = 300; ecy = 860; R.paste_c(img, R.earth_sprite(er), cx, ecy)
        lon0 = math.radians(-70); pts = []
        for la, lo in _SITES25:
            la, lo = math.radians(la), math.radians(lo)
            if math.cos(la) * math.cos(lo - lon0) < -0.05: continue
            pts.append((cx + er * math.cos(la) * math.sin(lo - lon0), ecy - er * math.sin(la)))
        q = ease((t - 0.3) / 1.0); d = ImageDraw.Draw(img)
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                d.line([pts[i], (lerp(pts[i][0], pts[j][0], q), lerp(pts[i][1], pts[j][1], q))], fill=acc, width=4)
        for p in pts: d.ellipse([p[0] - 12, p[1] - 12, p[0] + 12, p[1] + 12], fill=acc, outline=(255, 255, 255), width=3)
        text(img, (cx, ecy + er + 60), "one telescope the size of Earth", 46, (255, 255, 255), stroke=4)
        text(img, (cx, ecy + er + 125), "27,000 light-years away", 46, acc2, w="ExtraBold", a=ease((t - 1.0) / 0.4), stroke=4)


# ---- scale26: "borehole" — the Kola Superdeep Borehole (12,262 m) against Earth TO SCALE.
KB_D, KB_R, KB_OCEAN = 12.262, 6371.0, 10.935
KB_LAYERS = [(6371.0, (150, 110, 80)), (6336.0, (205, 95, 45)), (3480.0, (245, 165, 60)), (1221.0, (255, 235, 150))]  # crust / mantle / outer / inner
def _earthcut26(img, cx, cy, Rpx, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for rk, c in KB_LAYERS:
        r = Rpx * rk / KB_R; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (int(255 * a),))
    d.ellipse([cx - Rpx, cy - Rpx, cx + Rpx, cy + Rpx], outline=(90, 150, 230, int(255 * a)), width=6)
    img.alpha_composite(lay)
def _hook26(img, th, t, cx=W / 2, cy=980, Rpx=430):
    _earthcut26(img, cx, cy, Rpx)
    d = ImageDraw.Draw(img); top = cy - Rpx
    d.line([(cx, top), (cx, top + max(2, Rpx * KB_D / KB_R))], fill=(255, 60, 60), width=4)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 255))
    text(img, (cx, cy + 40), "the center", 34, (40, 30, 20), w="ExtraBold")
    # lens on the hole
    lx, ly, lr = cx + 300, top - 10, 120
    dd = ImageDraw.Draw(img); dd.line([(cx + 8, top + 4), (lx - lr * 0.7, ly + lr * 0.7)], fill=tuple(th["accent2"]), width=4)
    lens = Image.new("RGBA", (2 * lr, 2 * lr), (0, 0, 0, 0)); ld = ImageDraw.Draw(lens)
    ld.rectangle([0, 0, 2 * lr, lr], fill=(30, 40, 70, 255)); ld.rectangle([0, lr, 2 * lr, 2 * lr], fill=(150, 110, 80, 255))
    ld.line([(lr, lr), (lr, lr + 70 + 4 * math.sin(t * 3))], fill=(255, 60, 60), width=8)
    m = Image.new("L", (2 * lr, 2 * lr), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * lr - 1, 2 * lr - 1], fill=255)
    lens.putalpha(m); img.alpha_composite(lens, (int(lx - lr), int(ly - lr)))
    dd = ImageDraw.Draw(img); dd.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], outline=tuple(th["accent2"]), width=6)
    text(img, (lx, ly + lr + 36), "12.3 km", 40, (255, 90, 90), stroke=4)
    text(img, (cx, cy + Rpx + 70), "0.2% of the way to the center", 46, (255, 255, 255), stroke=4)

def borehole_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (Earth cross-section TO SCALE, hole = a 1 px red tick + magnifier) | column (0–13 km depth panel: Challenger Deep
    water column vs the borehole, a 23 cm hole drawn as a line, drill rig; v.temp = heat gradient + 180 °C) | zoom (log zoom from the
    13 km panel out to the whole Earth; the surface curves, layers appear, %-of-the-way counter) | apple (Earth = 8 cm apple, hole 0.08 mm
    vs a 0.1 mm sheet of paper in a magnifier) | tail (zoom ending on the hook composition, for the loop)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.55):
        _hook26(img, th, t); return
    if mode == "column":
        x0, x1, y0, y1 = 120, 960, 600, 1440; kpx = (y1 - y0) / 13.0
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        mid = (x0 + x1) / 2
        d.rectangle([x0, y0, mid - 10, y1], fill=(15, 30, 60, 255))
        qd = easeio((t - 0.3) / max(0.8, dur * 0.6))
        d.rectangle([x0, y0, mid - 10, y0 + KB_OCEAN * kpx * min(1, qd * 1.2)], fill=(30, 90, 170, 255))
        d.rectangle([mid + 10, y0, x1, y1], fill=(120, 85, 60, 255))
        for k in range(0, 14):
            y = y0 + k * kpx; d.line([(x0 - 20, y), (x0, y)], fill=(200, 205, 220, 255), width=3)
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        for k in range(0, 14, 2): d.text((x0 - 28, y0 + k * kpx), f"{k}", font=F(26, "Bold"), fill=(200, 205, 220), anchor="rm")
        d.text((x0 - 28, y0 - 30), "km", font=F(26, "Bold"), fill=(200, 205, 220), anchor="rm")
        hx = (mid + 10 + x1) / 2; hd = KB_D * kpx * qd
        if v.get("temp"):
            for i in range(int(hd)):
                c = R.mix((120, 180, 255), (255, 60, 30), i / (KB_D * kpx)); d.line([(hx - 4, y0 + i), (hx + 4, y0 + i)], fill=c)
            if qd > 0.95: text(img, (hx, y0 + hd + 40), "≈ 180 °C", 46, (255, 110, 80), stroke=4)
        else:
            d.line([(hx, y0), (hx, y0 + hd)], fill=(255, 60, 60), width=6)
            if qd > 0.95: text(img, (hx, y0 + hd + 40), "12,262 m", 46, (255, 110, 80), stroke=4)
        # rig
        d.polygon([(hx - 40, y0), (hx, y0 - 110), (hx + 40, y0)], outline=(230, 230, 240), width=5)
        d.line([(hx - 20, y0 - 55), (hx + 20, y0 - 55)], fill=(230, 230, 240), width=4)
        cx_ = (x0 + mid) / 2
        text(img, (cx_, y0 + KB_OCEAN * kpx + 40), "deepest ocean 10.9 km", 32, (150, 200, 255), w="ExtraBold", a=ease((qd - 0.8) * 5), stroke=3)
        text(img, (cx_, 560), "OCEAN", 36, (150, 200, 255), w="ExtraBold", stroke=3)
        text(img, (hx, 450), "KOLA, 1989", 36, (255, 200, 160), w="ExtraBold", stroke=3)
        text(img, (W / 2 + 40, 1500), "the hole is only 23 cm wide", 36, (230, 230, 240), w="Bold", a=ease((t - 1.0) / 0.5), stroke=3)
        return
    if mode in ("zoom", "tail"):
        q = easeio((t - 0.2) / max(0.8, dur * (0.75 if mode == "zoom" else 0.5)))
        k0, k1 = 840 / 13.0, 430 / KB_R; kpx = math.exp(lerp(math.log(k0), math.log(k1), q))
        top = lerp(600, 980 - 430, q); Rpx = KB_R * kpx; cx, cy = W / 2, top + Rpx
        if Rpx < 6000:
            _earthcut26(img, cx, cy, Rpx)
        else:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.rectangle([0, top, W, H], fill=KB_LAYERS[0][1] + (255,))
            yc = top + 35 * kpx
            if yc < H: d.rectangle([0, yc, W, H], fill=KB_LAYERS[1][1] + (255,))
            img.alpha_composite(lay)
        d = ImageDraw.Draw(img); d.line([(cx, top), (cx, top + max(2, KB_D * kpx))], fill=(255, 60, 60), width=max(3, int(6 * (1 - q)) + 3))
        pct = KB_D / KB_R * 100
        text(img, (W / 2, 1480), f"{pct:.2f}% of the way to the center", 50, (255, 255, 255), a=ease((q - 0.7) * 4), stroke=4)
        text(img, (W / 2, 400), f"{KB_R:,.0f} km to the center", 46, acc2, a=ease((q - 0.5) * 4), stroke=4)
        return
    if mode == "apple":
        cx, cy, r = W / 2 - 60, 900, 330
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([cx - r, cy - r * 0.95, cx + r, cy + r * 0.95], fill=(200, 40, 50, 255))
        d.line([(cx, cy - r * 0.9), (cx + 20, cy - r * 1.2)], fill=(100, 70, 40, 255), width=14)
        d.ellipse([cx + 25, cy - r * 1.3, cx + 120, cy - r * 1.12], fill=(80, 170, 70, 255))
        img.alpha_composite(lay)
        q = ease((t - 0.4) / 0.6)
        lx, ly, lr = cx + 300, cy - 280, 170
        lens = Image.new("RGBA", (2 * lr, 2 * lr), (0, 0, 0, 0)); ld = ImageDraw.Draw(lens)
        ld.rectangle([0, 0, 2 * lr, lr], fill=(20, 25, 45, 255)); ld.rectangle([0, lr, 2 * lr, 2 * lr], fill=(200, 40, 50, 255))
        ppmm = 900.0  # px per mm inside the lens
        ld.rectangle([lr - 120, lr - 0.1 * ppmm, lr - 60, lr], fill=(245, 245, 240, 255))
        ld.line([(lr + 60, lr), (lr + 60, lr + 0.077 * ppmm)], fill=(255, 230, 80), width=8)
        m = Image.new("L", (2 * lr, 2 * lr), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * lr - 1, 2 * lr - 1], fill=255)
        lens.putalpha(m); R.paste_c(img, lens, lx, ly, q)
        d = ImageDraw.Draw(img); d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], outline=acc2, width=6)
        text(img, (lx - 90, ly - lr - 34), "paper 0.1 mm", 30, (240, 240, 240), w="ExtraBold", a=q, stroke=3)
        text(img, (lx + 90, ly + lr + 34), "hole 0.08 mm", 30, (255, 230, 80), w="ExtraBold", a=q, stroke=3)
        text(img, (W / 2, 1360), "Earth shrunk to an 8 cm apple", 46, (255, 255, 255), stroke=4)
        return

# ---- scale27: "waterball" — all of Earth's water (USGS: 1.386 billion km³) pulled into one sphere 1,385 km wide, TO SCALE with Earth.
EARTH_R27 = 360; WB_C27 = (W / 2, 1010)
def _wball27(r, a=1.0):
    return R.planet_sprite(max(3, int(r)), (55, 135, 235), light=(-0.8, -0.6), glow=(140, 200, 255))
def _dry27(r):
    return R.planet_sprite(int(r), (112, 92, 74), light=(-1, -0.2), earth=True, glow=(200, 170, 130))
def _hook27(img, th, t, dry=1.0):
    cx, cy = WB_C27; er = EARTH_R27
    if dry < 1: R.paste_c(img, R.earth_sprite(er), cx, cy, 1.0)
    if dry > 0: R.paste_c(img, _dry27(er), cx, cy, dry)
    br = er * 1385 / 12742; bx, by = cx - 70, cy - er * 0.48 + 3 * math.sin(t * 2.2)
    R.paste_c(img, R.radial(int(br * 7), [(0, (120, 190, 255, 120)), (1, (80, 150, 255, 0))]), bx, by)
    R.paste_c(img, _wball27(br), bx, by)
    d = ImageDraw.Draw(img); acc = tuple(th["accent"])
    d.line([(bx + br + 10, by - br - 6), (bx + 190, by - 150)], fill=acc, width=5)
    text(img, (bx + 300, by - 180), "ALL the water", 50, acc, stroke=4)
    text(img, (bx + 300, by - 128), "oceans, ice, rivers, rain", 30, (235, 240, 250), w="Bold", stroke=3)
def waterball_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (dried-out Earth + the 1,385 km water ball sitting on it, to scale) | drain (the oceans fade to bare seafloor while
    the ball grows by volume, counter 0 -> 1.386 billion km³) | moon (Ceres 939, water ball 1,385, Moon 3,475 km side by side TO SCALE) |
    fresh (nested spheres, bottom-aligned: all water 1,385 / liquid fresh water 273 / lakes and rivers 56 km; log zoom into the small ones)
    | europa (Earth + its ball vs Europa + its estimated ocean ball, ~1,720 km, all to the same scale) | tail (europa, then the hook = loop)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.5):
        _hook27(img, th, t); return
    if mode == "drain":
        cx, cy = WB_C27; er = EARTH_R27; q = bp
        R.paste_c(img, R.earth_sprite(er), cx, cy)
        R.paste_c(img, _dry27(er), cx, cy, q)
        br = er * 1385 / 12742 * q ** (1 / 3); bx, by = cx - 70, cy - er * 0.48
        if br > 2: R.paste_c(img, _wball27(br), bx, by)
        text(img, (W / 2, 470), f"{1.386 * q:.3f} billion km³", 64, acc2, stroke=4)
        text(img, (W / 2, 535), "pulled into one ball", 34, (235, 240, 250), w="Bold", stroke=3)
        return
    if mode == "moon":
        k = 300 / 1737.4; y = 1000; q = bp
        objs = [("Ceres", 939.4, (140, 135, 128), 150), ("all of Earth's water", 1385, None, 390), ("the Moon", 3474.8, (178, 176, 170), 770)]
        for i, (nm, km, col, x) in enumerate(objs):
            a = ease((t + 0.3 - 0.45 * i) / 0.3); r = km / 2 * k
            if a <= 0: continue
            spr = _wball27(r) if col is None else R.planet_sprite(int(r), col, light=(-0.8, -0.5))
            R.paste_c(img, spr, x, y + 300 - r, a)
            text(img, (x, y + 330), nm, 34 if col else 32, acc2 if col is None else (235, 235, 245), w="ExtraBold", a=a, stroke=3)
            text(img, (x, y + 380), f"{km:,.0f} km", 40, (255, 255, 255), a=a, stroke=3)
        d = ImageDraw.Draw(img); d.line([(60, y + 300), (W - 60, y + 300)], fill=(150, 160, 190), width=3)
        text(img, (W / 2, 520), "same scale", 36, (200, 205, 225), w="Bold", a=ease((t - 0.2) / 0.4), stroke=3)
        return
    if mode == "fresh":
        base_y = 1430; z = math.exp(math.log(2.4) * bp)  # zoom into the small spheres
        k0 = 470 / 1385
        balls = [(1385, (55, 135, 235), "all water", "1,385 km"), (272.8, (90, 220, 210), "liquid fresh water", "273 km"),
                 (56.2, (150, 255, 160), "lakes and rivers", "56 km")]
        cx = W / 2
        for i, (km, col, nm, lab) in enumerate(balls):
            r = km / 2 * k0 * z; cy = base_y - r
            if r > 1500: continue
            a = ease((t + 0.3 - 0.35 * i) / 0.3)
            if r > 420:
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(int(c * 0.8) for c in col) + (int(120 * a),), outline=col + (int(255 * a),), width=6); img.alpha_composite(lay)
            else: R.paste_c(img, R.planet_sprite(max(3, int(r)), col, light=(-0.8, -0.6)), cx, cy, a)
            if i == 2:
                ImageDraw.Draw(img).line([(cx + r + 6, cy), (cx + 190, cy - 40)], fill=col, width=4)
                text(img, (cx + 300, cy - 80), nm, 34, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
                text(img, (cx + 300, cy - 40), lab, 38, col, a=a, stroke=3)
            elif r * 2 < 1300 and r > 6:
                ly = cy - r - 34 if i else max(380, cy - r - 34)
                text(img, (cx, ly - 34), nm, 34, (255, 255, 255), w="ExtraBold", a=a, stroke=3)
                text(img, (cx, ly + 6), lab, 38, col, a=a, stroke=3)
        return
    if mode == "europa" or mode == "tail":
        k = 330 / 6371; y = 1000
        R.paste_c(img, R.earth_sprite(330), 360, y)
        brE = 1385 / 2 * k; R.paste_c(img, _wball27(brE), 360 + 330 + brE + 14, y + 330 - brE)
        rE = 3121.6 / 2 * k; ex = 940
        R.paste_c(img, R.planet_sprite(int(rE), (215, 200, 178), light=(-0.8, -0.4)), ex, y + 330 - rE)
        q = bp if mode == "europa" else 1.0
        brU = 1722 / 2 * k * max(0.05, q) ** (1 / 3); R.paste_c(img, _wball27(brU), ex, y + 330 - 2 * rE - brU - 20)
        d = ImageDraw.Draw(img); d.line([(40, y + 333), (W - 40, y + 333)], fill=(150, 160, 190), width=3)
        text(img, (360, y + 385), "Earth", 40, (130, 185, 255), stroke=3)
        text(img, (360 + 330 + brE + 14, y + 290 - 2 * brE), "1,385 km", 32, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (ex, y + 385), "Europa", 40, (230, 215, 190), stroke=3)
        text(img, (ex, y + 330 - 2 * rE - 2 * brU - 60), "~1,720 km", 38, acc2, a=ease((t - 0.8) / 0.4), stroke=3)
        text(img, (ex - 60, y + 440), "its hidden ocean (estimate)", 28, (235, 235, 245), w="Bold", stroke=3)
        return

# ---- scale28: "canyon" — Valles Marineris (ESA: 4,000 km long, 200 km wide, up to 7 km deep) with the Grand Canyon (NPS: 446 km long,
# up to 29 km wide, ~1.8 km deep) TO SCALE inside it: 9 end to end.
CY_Y0, CY_Y1 = 400, 1480; CY_K = (CY_Y1 - CY_Y0) / 4000.0  # px per km along the canyon
_terr28 = {}
def _terrain28():
    if "t" not in _terr28:
        rng = np.random.default_rng(28); acc = np.zeros((H, W), np.float32)
        for k in range(5):
            n = 6 * 2 ** k; lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
            acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.8 ** k)
        rgb = np.zeros((H, W, 3), np.float32); rgb[:] = (168, 84, 50); rgb *= (0.86 + 0.5 * acc)[..., None]
        _terr28["t"] = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.full((H, W), 255, np.float32)]).astype(np.uint8), "RGBA")
    return _terr28["t"]
def _cx28(y): return W / 2 + 70 * math.sin((y - CY_Y0) * 0.0062) + 24 * math.sin((y - CY_Y0) * 0.019 + 1)
def _cw28(y):  # half-width in px; 200 km nominal, wider in the middle (Melas / Candor region, illustrative)
    u = (y - CY_Y0) / (CY_Y1 - CY_Y0); return 100 * CY_K * (0.75 + 0.9 * math.exp(-((u - 0.45) / 0.18) ** 2))
def _panel28(img, a=1.0):
    ter = _terrain28().crop((0, 0, W, H)); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([40, CY_Y0 - 50, W - 40, CY_Y1 + 50], 30, fill=int(255 * a))
    img.paste(ter, (0, 0), m)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ys = list(range(CY_Y0, CY_Y1 + 1, 6))
    L = [(_cx28(y) - _cw28(y), y) for y in ys]; Rr = [(_cx28(y) + _cw28(y), y) for y in reversed(ys)]
    d.polygon(L + Rr, fill=(52, 22, 16, int(255 * a)))
    L2 = [(_cx28(y) - _cw28(y) * 0.45, y) for y in ys]; R2 = [(_cx28(y) + _cw28(y) * 0.45, y) for y in reversed(ys)]
    d.polygon(L2 + R2, fill=(30, 12, 10, int(255 * a)))
    d.line(L, fill=(230, 150, 100, int(200 * a)), width=3); d.line(Rr, fill=(120, 50, 30, int(220 * a)), width=3)
    img.alpha_composite(lay)
def _gcs28(img, n, th, t, drop_p=1.0):
    """n Grand Canyons end to end inside the canyon, each 446 km long, 29 km wide (to scale)"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); seg = 446 * CY_K; gap = (CY_Y1 - CY_Y0 - 9 * seg) / 8
    for i in range(int(math.ceil(n))):
        f = 1.0 if i < int(n) else (n - int(n)); y0 = CY_Y0 + i * (seg + gap) - (1 - ease(f)) * 300
        ys = np.linspace(y0, y0 + seg, 14); hw = 14.5 * CY_K * 1.6 + 2
        pts = [(_cx28(y) - hw, y) for y in ys] + [(_cx28(y) + hw, y) for y in reversed(ys)]
        al = int(255 * ease(f) * drop_p)
        d.polygon(pts, fill=tuple(th["accent"]) + (al,), outline=(255, 255, 255, al))
    img.alpha_composite(lay)
def _hook28(img, th, t):
    _panel28(img); _gcs28(img, 9, th, t)
    text(img, (W - 170, 760), "Valles", 40, (255, 225, 200), stroke=3); text(img, (W - 170, 805), "Marineris", 40, (255, 225, 200), stroke=3)
    text(img, (W - 170, 855), "Mars, 4,000 km", 30, (255, 255, 255), w="Bold", stroke=3)
    text(img, (190, 1100), "Grand", 40, tuple(th["accent"]), stroke=3); text(img, (190, 1145), "Canyon", 40, tuple(th["accent"]), stroke=3)
    text(img, (190, 1195), "same scale", 30, (255, 255, 255), w="Bold", stroke=3)
def canyon_vis(img, v, th, t, dur, bp):
    """vis.mode = hook (canyon seen from above on code-drawn Martian ground, 9 Grand Canyons inside it end to end, to scale) | mars
    (rotating Mars with the canyon arc across the equator, 67.6° of longitude = a fifth of the way around) | row (Grand Canyons drop in one
    by one, counter to 9) | depth (cross-section, depth stretched 20×: Valles Marineris 200 km × 7 km, Grand Canyon 29 × 1.8 km, and
    Everest 8.85 km standing on the floor, its summit just above the rim) | usa (bars: New York -> Los Angeles 3,936 km vs the canyon 4,000 km)
    | tail (usa, then the hook = loop)"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.5):
        _hook28(img, th, t); return
    if mode == "row":
        _panel28(img); n = 9 * min(1.0, bp * 1.15); _gcs28(img, n, th, t)
        text(img, (180, 900), f"× {int(n)}", 110, acc, stroke=5)
        text(img, (180, 990), "Grand Canyons", 34, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "mars":
        cx, cy, r = W / 2, 950, 400
        R.paste_c(img, R.planet_sprite(r, (196, 96, 58), light=(-0.8, -0.4)), cx, cy)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        rot = 0.55 - 0.5 * bp; lat = math.radians(-8); hw = 100 / 3389.5 * r
        pts = []
        for k in range(60):
            lon = rot - 0.59 + 1.18 * k / 59; wig = 0.025 * math.sin(k * 0.21)
            if math.cos(lon) <= 0: continue
            pts.append((cx + r * math.cos(lat + wig) * math.sin(lon), cy - r * math.sin(lat + wig)))
        if len(pts) > 1: d.line(pts, fill=(45, 18, 12, 255), width=int(2 * hw)); d.line(pts, fill=(25, 8, 6, 255), width=max(2, int(hw)))
        img.alpha_composite(lay)
        text(img, (W / 2, 480), "a fifth of the way around Mars", 44, acc2, a=ease((t - 0.6) / 0.4), stroke=4)
        return
    if mode == "depth":
        x0, ytop = 90, 760; kx, ky = 3.6, 72.0  # px/km horizontal, vertical (20× stretch)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle([40, ytop, W - 40, ytop + 8 * ky + 60], fill=(150, 72, 44, 255))
        vx0 = x0 + 20 * kx; vx1 = vx0 + 200 * kx; fl = 7 * ky
        d.polygon([(vx0, ytop), (vx0 + 30 * kx, ytop + fl), (vx1 - 30 * kx, ytop + fl), (vx1, ytop)], fill=(18, 14, 30, 255))
        d.line([(40, ytop), (W - 40, ytop)], fill=(230, 150, 100, 255), width=4)
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        gx = x0 + 240 * kx - 40
        gq = ease((t - 0.5) / 0.6)
        if gq > 0:
            d.polygon([(gx - 14.5 * kx, ytop), (gx - 4 * kx, ytop + 1.8 * ky * gq), (gx + 4 * kx, ytop + 1.8 * ky * gq), (gx + 14.5 * kx, ytop)], fill=acc)
            text(img, (gx, ytop - 60), "Grand Canyon", 32, acc, w="ExtraBold", stroke=3); text(img, (gx, ytop - 24), "1.8 km", 30, (255, 255, 255), w="Bold", stroke=3)
        eq = ease((bp - 0.35) / 0.4); ex = (vx0 + vx1) / 2; eh = 8.849 * ky * eq
        if eq > 0:
            d.polygon([(ex - 26 * kx, ytop + fl), (ex - 6 * kx, ytop + fl - eh * 0.75), (ex, ytop + fl - eh), (ex + 9 * kx, ytop + fl - eh * 0.7), (ex + 26 * kx, ytop + fl)], fill=(235, 238, 248))
            text(img, (ex, ytop + fl - eh - 40), "Everest, 8.8 km", 34, (255, 255, 255), w="ExtraBold", a=eq, stroke=3)
        text(img, ((vx0 + vx1) / 2, ytop + fl + 40), "Valles Marineris: up to 7 km deep", 30, (255, 225, 200), w="ExtraBold", stroke=3)
        text(img, (W / 2, 470), "depth stretched 20× so you can see it", 32, (220, 220, 235), w="Bold", stroke=3)
        return
    if mode == "usa" or mode == "tail":
        q = bp if mode == "usa" else 1.0; x0, x1 = 90, 990; k = (x1 - x0) / 4000
        d = ImageDraw.Draw(img)
        for i, (lab, km, col, y) in enumerate((("New York to Los Angeles", 3936, (130, 185, 255), 760), ("Valles Marineris", 4000, (230, 120, 80), 1060))):
            p = ease((q - 0.25 * i) / 0.6)
            d.rounded_rectangle([x0, y, x0 + max(24, (x1 - x0) * km / 4000 * p), y + 60], 30, fill=col)
            text(img, (x0, y - 46), lab, 40, col, w="ExtraBold", anchor="lm", stroke=3)
            text(img, (x1, y + 110), f"{km * p:,.0f} km", 54, (255, 255, 255), anchor="rm", stroke=4)
        _gcs = 446 * k
        for i in range(9):
            d.rounded_rectangle([x0 + i * (x1 - x0) / 9 + 4, 1300, x0 + i * (x1 - x0) / 9 + _gcs - 4, 1326], 12, fill=acc)
        text(img, (W / 2, 1375), "= 9 Grand Canyons", 40, acc, stroke=3)
        return

# ---- scale29: "ownwidth" — Earth moves its own width every 7 min 8 s (12,742 km ÷ 29.78 km/s). A stopwatch HUD (_watch29) runs in
# "sped-up" time while Earth slides; hook = Earth with 4 ghost copies one diameter apart along a dashed orbit arc + 7:08 watch |
# clock = Earth slides exactly one diameter while the watch runs 0 -> 7:08, 12,742 km bracket | moon = Earth -> Moon ruler of 30.2 Earth
# widths filling while the watch runs to 3 h 35 min | sun = Earth dot crossing the Sun's diameter (109 Earths) in ~13 h | tail = sun,
# then the hook (loop).
OW_Y29 = 1000
def _watch29(img, th, secs, x=W / 2, y=560, a=1.0, label="stopwatch (sped up)"):
    acc = tuple(th["accent"]); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x - 250, y - 70, x + 250, y + 70], 30, fill=(8, 10, 22, int(225 * a)), outline=acc + (int(200 * a),), width=4)
    d.rectangle([x - 30, y - 96, x + 30, y - 72], fill=acc + (int(255 * a),))
    img.alpha_composite(lay)
    h, m_, s = int(secs // 3600), int(secs % 3600 // 60), int(secs % 60)
    txt = f"{h} h {m_:02d} min" if h else f"{m_}:{s:02d}"
    text(img, (x, y + 4), txt, 92 if not h else 70, (255, 255, 255), a=a, stroke=0)
    text(img, (x, y + 104), label, 28, (200, 205, 225), w="Bold", a=a, stroke=3)
def _arc29(img, y, a=1.0, col=(150, 160, 200)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(0, W, 36):
        yy0 = y + ((k - W / 2) / 1400) ** 2 * 900; yy1 = y + ((k + 18 - W / 2) / 1400) ** 2 * 900
        d.line([(k, yy0), (k + 18, yy1)], fill=col + (int(170 * a),), width=4)
    img.alpha_composite(lay)
def _ey29(x, y): return y + ((x - W / 2) / 1400) ** 2 * 900
def _hook29(img, th, t):
    er = 95; _arc29(img, OW_Y29)
    x0 = 150 + 10 * math.sin(t * 1.5)
    for k in range(4):
        x = x0 + k * 2 * er; a = 0.18 + 0.12 * k
        R.paste_c(img, R.earth_sprite(er, light=(-1, 0.2)), x, _ey29(x, OW_Y29), a)
    x = x0 + 4 * 2 * er; R.paste_c(img, R.earth_sprite(er, light=(-1, 0.2)), x, _ey29(x, OW_Y29))
    d = ImageDraw.Draw(img); acc = tuple(th["accent"])
    for k in range(4):
        xa, xb = x0 + k * 2 * er, x0 + (k + 1) * 2 * er; yy = OW_Y29 + er + 60
        d.line([(xa + 6, yy), (xb - 6, yy)], fill=acc, width=5)
        text(img, ((xa + xb) / 2, yy + 36), "7 min", 28, acc, w="ExtraBold", stroke=3)
    _watch29(img, th, 428, label="per Earth width")
def ownwidth_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.6):
        _hook29(img, th, t); return
    if mode == "clock":
        er = 150; q = min(1.0, bp * 1.08); x0 = 260; x = x0 + 2 * er * q; y = OW_Y29
        _arc29(img, y - 50)
        R.paste_c(img, R.earth_sprite(er, light=(-1, 0.2)), x0, _ey29(x0, y - 50), 0.22)
        R.paste_c(img, R.earth_sprite(er, light=(-1, 0.2)), x, _ey29(x, y - 50))
        d = ImageDraw.Draw(img); yy = y + er + 40
        d.line([(x0, yy), (x0 + 2 * er, yy)], fill=acc2, width=5)
        for xx in (x0, x0 + 2 * er): d.line([(xx, yy - 18), (xx, yy + 18)], fill=acc2, width=5)
        text(img, (x0 + er, yy + 50), "12,742 km", 44, acc2, stroke=3)
        text(img, (W / 2, yy + 120), "30 km every second", 40, (255, 255, 255), w="ExtraBold", a=ease((t - 0.8) / 0.4), stroke=3)
        _watch29(img, th, 428 * q); return
    if mode == "moon":
        ex, mx, y = 110, 980, 1000; er = (mx - ex) / 30.17 / 2
        q = min(1.0, bp * 1.08)
        R.paste_c(img, R.earth_sprite(max(6, int(er * 1.6)), light=(-1, 0.2)), ex, y)
        R.paste_c(img, R.planet_sprite(10, (190, 188, 182), light=(-1, 0.2)), mx, y)
        d = ImageDraw.Draw(img)
        n = int(30.17 * q)
        for k in range(n):
            xa = ex + k * 2 * er; d.ellipse([xa + 2, y + 60, xa + 2 * er - 2, y + 60 + 2 * er - 4], fill=(70, 130, 230))
        d.line([(ex, y - 60), (ex + (mx - ex) * q, y - 60)], fill=acc, width=6)
        text(img, (ex, y + 60 + 2 * er + 40), f"{n} Earth widths", 40, (130, 185, 255), anchor="lm", stroke=3)
        text(img, (mx, y - 40), "Moon", 36, (220, 220, 225), w="ExtraBold", stroke=3)
        text(img, (W / 2, y - 120), "384,400 km", 50, acc2, stroke=3)
        _watch29(img, th, 12908 * q); return
    if mode == "day":
        q = min(1.0, bp * 1.08); n = int(202 * q); r = 20; cols = 14
        d = ImageDraw.Draw(img)
        for k in range(n):
            x = 120 + (k % cols) * 64; y = 720 + (k // cols) * 46
            R.paste_c(img, R.planet_sprite(r, (70, 130, 230), light=(-0.6, -0.5)), x, y)
        text(img, (W / 2, 1435), f"{n} Earth widths", 50, acc2, stroke=4)
        _watch29(img, th, 86400 * q); return
    if mode == "sun" or mode == "tail":
        q = min(1.0, bp * 1.1) if mode == "sun" else 1.0
        sr = 470; cx, cy = W / 2, 1060
        R.paste_c(img, R.sun_sprite(sr // 3) .resize((sr * 2, sr * 2)), cx, cy) if False else None
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(30, 0, -1):
            rr = sr * k / 30; d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=mix((255, 150, 40), (255, 245, 210), 1 - k / 30) + (255,))
        img.alpha_composite(lay)
        er = sr / 109.2; x = cx - sr + 2 * sr * q
        d = ImageDraw.Draw(img)
        d.line([(cx - sr, cy), (x, cy)], fill=(30, 40, 90), width=4)
        d.ellipse([x - er - 2, cy - er - 2, x + er + 2, cy + er + 2], fill=(40, 110, 230), outline=(255, 255, 255), width=1)
        sg = 1 if x < W - 200 else -1
        d.line([(x, cy - er - 4), (x + 40 * sg, cy - 90)], fill=(20, 30, 70), width=4)
        text(img, (x + 70 * sg, cy - 120), "Earth", 36, (20, 30, 70), w="Black", stroke=0)
        text(img, (W / 2, cy + sr - 120), "109 Earths wide", 44, (120, 50, 10), w="Black", stroke=0)
        _watch29(img, th, 46767 * q, y=470); return

# ---- scale30: "beltball" — every main-belt asteroid pulled into one ball and weighed against the Moon (2.39e21 / 7.342e22 = 3.3%).
# hook = Moon + the ball (real diameter ratio 1,280 / 3,475 km) with rocks spiralling into it | belt = top-down Sun, Mars and Jupiter
# orbits TO SCALE (85 px/AU) and the belt 2.2–3.3 AU orbiting with Kepler speeds (sped up) | squeeze = every rock flies inward to one
# ball, counter 0 -> 3.3% of the Moon | row = balance: Moon on the left pan, belt-balls drop on the right until the beam levels at 31 |
# split = the ball as a pie: Ceres 39%, Vesta 11%, everything else 50% | gap = two rocks ~965,600 km apart with 2.5 Earth–Moon rulers
# under them and a probe gliding through | tail = gap, then the hook (loop).
BB_C = (W / 2, 930); BB_K = 85.0
def _rocks30(n=700, seed=30):
    rng = random.Random(seed); out = []
    for _ in range(n):
        a = rng.uniform(2.2, 3.3) if rng.random() < 0.92 else rng.uniform(2.0, 3.5)
        out.append((a, rng.uniform(0, 2 * math.pi), rng.uniform(1.2, 3.6), rng.choice([(150, 140, 128), (120, 112, 104), (175, 160, 140), (110, 100, 96)])))
    return out
ROCKS30 = _rocks30()
def _rockpos30(a, ph, t, cx=BB_C[0], cy=BB_C[1], k=BB_K):
    ang = ph + t * 0.9 / a ** 1.5
    return cx + a * k * math.cos(ang), cy + a * k * math.sin(ang) * 0.92
def _ball30(img, cx, cy, r, a=1.0):
    R.paste_c(img, R.planet_sprite(max(3, int(r)), (150, 136, 120), light=(-0.8, -0.5)), cx, cy, a)
    if r > 20:
        rng = random.Random(7); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for _ in range(14):
            ang = rng.uniform(0, 2 * math.pi); rr = r * math.sqrt(rng.random()) * 0.8; cr = r * rng.uniform(0.05, 0.14)
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
            d.ellipse([x - cr, y - cr, x + cr, y + cr], outline=(80, 70, 62, int(150 * a)), width=max(1, int(cr * 0.25)))
        img.alpha_composite(lay)
def _moon30(img, cx, cy, r, a=1.0):
    R.paste_c(img, R.radial(int(r * 1.35), [(0, (220, 220, 235, 70)), (1, (200, 200, 220, 0))]), cx, cy, a)
    R.paste_c(img, R.planet_sprite(int(r), (196, 194, 188), light=(-0.8, -0.5)), cx, cy, a)
    rng = random.Random(3); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(9):
        ang = rng.uniform(0, 2 * math.pi); rr = r * math.sqrt(rng.random()) * 0.75; cr = r * rng.uniform(0.06, 0.2)
        x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang); d.ellipse([x - cr, y - cr, x + cr, y + cr], fill=(150, 148, 144, int(90 * a)))
    img.alpha_composite(lay)
def _hook30(img, th, t):
    acc = tuple(th["accent"]); mx, my, mr = W / 2 - 120, 820, 300; br = mr * 1283 / 3475; bx, by = W / 2 + 300, 1230
    _moon30(img, mx, my, mr)
    d = ImageDraw.Draw(img)
    for i in range(70):  # rocks spiralling into the ball
        u = ((t * 0.35 + i / 70) % 1.0); ang = i * 2.39 + u * 7; rr = br + (1 - u) * 230
        x, y = bx + rr * math.cos(ang), by + rr * math.sin(ang) * 0.8; s_ = 2 + 3 * (1 - u)
        d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=(170, 156, 136))
    _ball30(img, bx, by, br)
    text(img, (mx, my + mr + 52), "THE MOON", 44, (225, 225, 235), stroke=3)
    text(img, (bx, by - br - 46), "ALL ASTEROIDS", 40, acc, stroke=3)
def beltball_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.5):
        _hook30(img, th, t); return
    cx, cy = BB_C
    if mode == "belt":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for au, col, nm in ((1.0, (90, 140, 230), "Earth"), (1.524, (220, 110, 80), "Mars"), (5.203, (215, 175, 130), "Jupiter")):
            rr = au * BB_K; d.ellipse([cx - rr, cy - rr * 0.92, cx + rr, cy + rr * 0.92], outline=col + (150,), width=3)
        img.alpha_composite(lay)
        R.paste_c(img, R.sun_sprite(16), cx, cy)
        d = ImageDraw.Draw(img)
        for a_, ph, sz, col in ROCKS30:
            x, y = _rockpos30(a_, ph, t); d.ellipse([x - sz / 2, y - sz / 2, x + sz / 2, y + sz / 2], fill=col)
        for au, col, nm, ph in ((1.0, (90, 140, 230), "Earth", 0.3), (1.524, (220, 110, 80), "Mars", 2.0), (5.203, (215, 175, 130), "Jupiter", 4.0)):
            x, y = _rockpos30(au, ph, t); r_ = 9 if nm != "Jupiter" else 16
            R.paste_c(img, R.planet_sprite(r_, col), x, y)
            text(img, (x, y - r_ - 26), nm, 30, col, w="ExtraBold", stroke=3)
        text(img, (W / 2, 1440), "orbits to scale · rock sizes exaggerated", 30, (170, 175, 200), w="Bold", stroke=3); return
    if mode == "squeeze":
        q = easeio(bp * 1.05); bx, by = W / 2 + 260, 1180; br = 300 * 1283 / 3475 * ease(q * 1.3)
        R.paste_c(img, R.sun_sprite(14), cx, cy, 1 - q)
        d = ImageDraw.Draw(img)
        for i, (a_, ph, sz, col) in enumerate(ROCKS30):
            x0, y0 = _rockpos30(a_, ph, t); qq = easeio((q - (i % 50) / 200) * 1.3)
            x, y = lerp(x0, bx, qq), lerp(y0, by, qq)
            if qq < 0.98: d.ellipse([x - sz / 2, y - sz / 2, x + sz / 2, y + sz / 2], fill=col)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); K.dashed_circle(ImageDraw.Draw(lay), W / 2 - 120, 820, 300, (200, 200, 220, int(200 * q)), 4)
        img.alpha_composite(lay)
        if br > 2: _ball30(img, bx, by, br)
        text(img, (W / 2 - 120, 820), "MOON", 48, (220, 220, 235), a=q, stroke=3)
        text(img, (bx, by + 160), f"{3.3 * q:.1f}% of the Moon", 48, acc, stroke=4); return
    if mode == "row":
        n = min(31, int(31 * min(1.0, bp * 1.1) + 0.0001)); tilt = 0.22 * (1 - n / 31)
        px, py = W / 2, 760; L = 380
        lx, ly = px - L * math.cos(tilt), py + L * math.sin(tilt); rx, ry = px + L * math.cos(tilt), py - L * math.sin(tilt)
        d = ImageDraw.Draw(img)
        d.polygon([(px, py), (px - 60, 1330), (px + 60, 1330)], fill=(60, 64, 90)); d.line([(lx, ly), (rx, ry)], fill=(200, 205, 225), width=10)
        for x, y in ((lx, ly), (rx, ry)):
            d.line([(x, y), (x - 130, y + 260)], fill=(150, 155, 180), width=3); d.line([(x, y), (x + 130, y + 260)], fill=(150, 155, 180), width=3)
            d.arc([x - 150, y + 200, x + 150, y + 320], 0, 180, fill=(200, 205, 225), width=8)
        _moon30(img, lx, ly + 150, 110)
        text(img, (lx, ly + 360), "1 MOON", 44, (225, 225, 235), stroke=3)
        for k in range(n):
            row, col = divmod(k, 8); bx_ = rx - 105 + col * 30 + (15 if row % 2 else 0); by_ = ry + 248 - row * 26
            if k == n - 1 and bp < 0.97: by_ -= 120 * (1 - ease((t * 31 / max(0.5, dur)) % 1.0))
            _ball30(img, bx_, by_, 14)
        text(img, (rx, ry + 360), f"{n} belts", 48, acc, stroke=3); return
    if mode == "split":
        bx, by, br = W / 2, 900, 330; q = ease(bp * 1.4)
        _ball30(img, bx, by, br)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        a0 = -90
        for frac, col, lab in ((0.39, acc, "CERES 39%"), (0.11, acc2, "VESTA 11%"), (0.50, (90, 92, 110), "EVERYTHING ELSE 50%")):
            a1 = a0 + 360 * frac * q
            d.pieslice([bx - br, by - br, bx + br, by + br], a0, a1, fill=col + (185,), outline=(10, 10, 20, 255), width=4)
            mid = math.radians((a0 + a1) / 2); a0 = a1
        img.alpha_composite(lay)
        a0 = -90
        for frac, col, lab in ((0.39, acc, "CERES 39%"), (0.11, acc2, "VESTA 11%"), (0.50, (215, 218, 235), "EVERYTHING ELSE 50%")):
            mid = math.radians(a0 + 180 * frac); a0 += 360 * frac
            rr = br * (0.5 if frac > 0.2 else 1.22)
            text(img, (bx + rr * math.cos(mid), by + rr * math.sin(mid)), lab.replace("EVERYTHING ELSE", "THE REST"), 40 if frac > 0.2 else 36, col if frac < 0.5 else (235, 235, 245), a=ease((bp - 0.3) * 4), stroke=4)
        text(img, (W / 2, 1335), "Ceres alone is 939 km wide", 40, (220, 220, 235), w="ExtraBold", a=ease((bp - 0.5) * 4), stroke=3); return
    if mode in ("gap", "tail"):
        q = easeio(bp * 1.1) if mode == "gap" else 1.0
        x0, x1, y = 90, 990, 860; kpx = (x1 - x0) / 965600
        R.paste_c(img, R.planet_sprite(16, (150, 140, 128)), x0, y); R.paste_c(img, R.planet_sprite(13, (170, 156, 136)), x1, y)
        d = ImageDraw.Draw(img); d.line([(x0, y), (x0 + (x1 - x0) * q, y)], fill=acc, width=5)
        text(img, ((x0 + x1) / 2, y - 70), f"{965600 * q:,.0f} km", 56, acc, stroke=4)
        em = 384400 * kpx; yy = y + 200
        for k in range(3):
            xa = x0 + k * em; xb = min(x1, xa + em); a_ = ease((bp - 0.35 - k * 0.12) * 5)
            if a_ <= 0: continue
            R.paste_c(img, R.earth_sprite(12), xa, yy, a_); R.paste_c(img, R.planet_sprite(6, (200, 198, 190)), xa + em, yy, a_ if xa + em <= x1 + 1 else a_ * 0.4)
            for xx in range(int(xa + 16), int(xb - 8), 18): d.line([(xx, yy), (xx + 9, yy)], fill=acc2 + (int(255 * a_),), width=4)
        text(img, (W / 2, yy + 70), "2.5 × the Earth–Moon distance", 42, acc2, a=ease((bp - 0.5) * 4), stroke=3)
        px = x0 + 40 + (x1 - x0 - 80) * ((t * 0.18) % 1.0); py = y + 90
        R.voyager15(img, px, py, 0.35, ang=0.0)
        text(img, (W / 2, 1360), "nothing to dodge", 46, (235, 235, 245), w="ExtraBold", a=ease((bp - 0.65) * 4), stroke=3); return

# ---- scale31: "pixel" — Voyager 1's Pale Blue Dot (1990): Earth = 0.12 pixel. A grid of zoomed pixels drawn by code (deterministic dark
# noise + a warm diagonal band of scattered sunlight, both in pixel units so the picture is identical at every zoom); the focus pixel sits
# at PX_C and Earth is a blue dot whose diameter = frac × pixel width. hook = 480 px pixel + dot + bracket | trip = Sun, Earth and Voyager
# drawn by code; the probe flies out while the km counter runs 0 -> 6 billion, then turns and a camera cone points home | photo = camera
# frame, zoom (log) from 14 px pixels to the focus pixel | speck = hook pixel with labels pointing into the dot | now = dot shrinks
# 0.12 -> 0.028 while the distance runs 6 -> 25.9 billion km | tail = now, then the hook (loop). It is an illustration, not the photo.
PX_C = (W / 2, 900)
def _pv31(i, j):
    h = (i * 73856093 ^ j * 19349663) & 0xffffffff; n = ((h * 2654435761) & 0xffff) / 65535.0
    ray = math.exp(-((i * 0.94 - j * 0.34 + 0.15) / 1.25) ** 2)
    base = 6 + 22 * n * n
    g = 0.55 + 0.45 * n
    return (int(base + 95 * ray * g), int(base + 70 * ray * g), int(base * 1.15 + 45 * ray * g))
def _grid31(img, s, cx=PX_C[0], cy=PX_C[1], a=1.0, lines=True):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    i0 = -int((cx + s / 2) // s) - 1; i1 = int((W - cx + s / 2) // s) + 1
    j0 = -int((cy + s / 2) // s) - 1; j1 = int((H - cy + s / 2) // s) + 1
    for j in range(j0, j1 + 1):
        for i in range(i0, i1 + 1):
            x = cx - s / 2 + i * s; y = cy - s / 2 + j * s
            d.rectangle([x, y, x + s, y + s], fill=_pv31(i, j) + (int(255 * a),), outline=(0, 0, 0, int(90 * a)) if (lines and s > 30) else None, width=max(1, int(s / 120)))
    img.alpha_composite(lay)
def _dot31(img, cx, cy, dpx, a=1.0):
    R.paste_c(img, R.radial(int(dpx * 2.2 + 10), [(0, (150, 210, 255, 150)), (1, (80, 140, 255, 0))]), cx, cy, a)
    R.paste_c(img, R.planet_sprite(max(2, int(dpx / 2)), (120, 185, 255), light=(-0.9, -0.3)), cx, cy, a)
def _focus31(img, th, s, frac, a=1.0, bracket=True):
    acc = tuple(th["accent"]); cx, cy = PX_C
    d = ImageDraw.Draw(img); d.rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], outline=acc, width=6)
    _dot31(img, cx + s * 0.08, cy - s * 0.05, s * frac, a)
    if bracket:
        y = cy + s / 2 + 40; d.line([(cx - s / 2, y), (cx + s / 2, y)], fill=acc, width=5)
        for x in (cx - s / 2, cx + s / 2): d.line([(x, y - 16), (x, y + 16)], fill=acc, width=5)
        text(img, (cx, y + 46), "1 PIXEL", 44, acc, stroke=3)
def _hook31(img, th, t):
    _grid31(img, 480); _focus31(img, th, 480, 0.12)
    cx, cy = PX_C; ex, ey = cx + 480 * 0.08, cy - 480 * 0.05
    d = ImageDraw.Draw(img); d.line([(ex + 40, ey - 40), (ex + 150, ey - 150)], fill=(255, 255, 255), width=4)
    text(img, (ex + 170, ey - 180), "EARTH", 46, (255, 255, 255), stroke=4)
def pixel_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.5):
        _hook31(img, th, t); return
    if mode == "trip":
        sx, sy = 170, 520; vx0, vy0, vx1, vy1 = 230, 580, 900, 1340; q = easeio(min(1.0, bp * 1.25))
        R.paste_c(img, R.sun_sprite(30), sx, sy)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for rr in (60, 90, 130): d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], outline=(110, 140, 200, 110), width=2)
        img.alpha_composite(lay)
        ex, ey = sx + 90 * math.cos(t * 0.6 + 0.6), sy + 90 * math.sin(t * 0.6 + 0.6); R.paste_c(img, R.earth_sprite(6, glow=None), ex, ey)
        vx, vy = lerp(vx0, vx1, q), lerp(vy0, vy1, q)
        d = ImageDraw.Draw(img)
        for k in range(0, 100):
            u = k / 100
            if u > q: break
            if k % 2 == 0: d.line([(lerp(vx0, vx1, u), lerp(vy0, vy1, u)), (lerp(vx0, vx1, u + 0.005), lerp(vy0, vy1, u + 0.005))], fill=(150, 160, 200), width=3)
        if bp > 0.8:
            a_ = ease((bp - 0.8) * 6); lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(lay).polygon([(vx, vy), (sx - 40, sy + 60), (sx + 60, sy - 40)], fill=acc + (int(60 * a_),)); img.alpha_composite(lay)
        R.voyager15(img, vx, vy, 0.9, ang=-0.5)
        text(img, (W / 2, 1450), f"{6.0 * q:.1f} billion km", 64, acc, stroke=4)
        text(img, (W / 2, 1520), "14 February 1990", 36, (215, 218, 235), w="ExtraBold", a=ease((bp - 0.2) * 4), stroke=3); return
    if mode == "photo":
        s = 14 * (480 / 14) ** easeio((bp - 0.25) / 0.75)
        _grid31(img, s); cx, cy = PX_C
        if s > 60: _focus31(img, th, s, 0.12, bracket=s > 400)
        else: _dot31(img, cx + s * 0.08, cy - s * 0.05, max(3, s * 0.12))
        d = ImageDraw.Draw(img)
        for (x, y, dx, dy) in ((70, 400, 1, 1), (1010, 400, -1, 1), (70, 1420, 1, -1), (1010, 1420, -1, -1)):
            d.line([(x, y), (x + 90 * dx, y)], fill=(255, 255, 255), width=6); d.line([(x, y), (x, y + 90 * dy)], fill=(255, 255, 255), width=6)
        text(img, (W / 2, 1470), "illustration · not the real photo", 28, (170, 175, 200), w="Bold", stroke=3); return
    if mode == "speck":
        _grid31(img, 480); _focus31(img, th, 480, 0.12, bracket=False)
        cx, cy = PX_C; ex, ey = cx + 480 * 0.08, cy - 480 * 0.05
        d = ImageDraw.Draw(img)
        for k, (lab, ang) in enumerate((("every ocean", -2.4), ("every city", -0.6), ("everyone who ever lived", 1.4))):
            a_ = ease((bp - 0.1 - k * 0.22) * 4)
            if a_ <= 0: continue
            x2, y2 = ex + 330 * math.cos(ang), ey + 330 * math.sin(ang)
            d.line([(ex + 30 * math.cos(ang), ey + 30 * math.sin(ang)), (x2, y2)], fill=(255, 255, 255), width=3)
            text(img, (max(200, min(W - 200, x2)), y2 + (-26 if math.sin(ang) < 0 else 30)), lab, 40, acc2, a=a_, stroke=4)
        return
    if mode in ("now",) or mode == "tail":
        q = easeio(bp * 1.2) if mode == "now" else 1.0
        frac = lerp(0.12, 0.028, q)
        _grid31(img, 480); _focus31(img, th, 480, frac)
        cx, cy = PX_C; d = ImageDraw.Draw(img)
        K.dashed_circle(d, cx + 480 * 0.08, cy - 480 * 0.05, 480 * 0.06, (200, 210, 235), 2)
        text(img, (W / 2, 1450), f"{frac:.2f} pixel", 60, acc, stroke=4)
        text(img, (W / 2, 1525), f"from {lerp(6.0, 25.9, q):.1f} billion km", 38, (220, 222, 238), w="ExtraBold", stroke=3); return

# ---- scale32: "marathon" — a neutron star (NASA NICER, PSR J0030+0451: ~1.4 Suns, ~26 km across) top-down on a code-drawn city grid
# (1 block = 1 km = MR_K px) with a straight 42.195 km marathon bar at the SAME scale below it. Modes: hook | mass | squeeze (log zoom of
# the Sun's width down to 26 km) | map (the marathon bar is drawn, km ticks, runner dot) | run (runner across the star, clock to 1:14) |
# drop (side view: pen falls 1 m onto the surface, counter to 1,480 km/s) | tail (drop, then hook = loop).
MR_K = 21.0; MR_C = (W / 2, 800); MR_D = 26.0; MR_BAR = 1250; MR_X0 = (W - 42.195 * 21.0) / 2
_mr_cache = {}
def _map32():
    if "map" in _mr_cache: return _mr_cache["map"]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle([0, 380, W, 1420], fill=(24, 32, 32, 255))
    rng = random.Random(32); k = int(MR_K)
    for i in range(0, W, k):
        for j in range(380, 1420, k):
            g = rng.randint(0, 12); d.rectangle([i + 2, j + 2, i + k - 2, j + k - 2], fill=(36 + g, 45 + g, 44 + g, 255))
    pts = [(x, 470 + 60 * math.sin(x * 0.006) + 30 * math.sin(x * 0.017)) for x in range(-20, W + 40, 10)]
    d.line(pts, fill=(40, 80, 130, 255), width=20)
    a_ = np.zeros((H, W), np.uint8); yy = np.arange(H)[:, None]
    a_[:] = (np.clip(np.minimum(yy - 380, 1420 - yy), 0, 85) * 3).astype(np.uint8)
    lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay)[..., 3], a_)))
    _mr_cache["map"] = lay; return lay
def _ns32(img, cx, cy, r, t, a=1.0):
    R.paste_c(img, R.radial(int(r * 2.8), [(0, (200, 225, 255, 190)), (0.4, (120, 170, 255, 80)), (1, (80, 120, 255, 0))]), cx, cy, a)
    R.paste_c(img, K.star_sprite(r, (175, 205, 255)), cx, cy, a)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in (-1, 1):  # faint hot spots at the magnetic poles, turning
        ang = t * 2.2 + (0 if k > 0 else math.pi); x, y = cx + 0.5 * r * math.cos(ang), cy + 0.25 * r * math.sin(ang); rr = r * 0.07
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, int(120 * a)))
    img.alpha_composite(lay)
def _bar32(img, th, q=1.0, a=1.0, runner=False, t=0.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); d = ImageDraw.Draw(img); y = MR_BAR; x1 = MR_X0 + 42.195 * MR_K * q
    d.rounded_rectangle([MR_X0, y - 12, MR_X0 + 42.195 * MR_K, y + 12], 10, outline=acc2, width=2)
    if q > 0: d.rounded_rectangle([MR_X0, y - 12, x1, y + 12], 10, fill=acc2)
    for km in range(0, 43, 10):
        x = MR_X0 + km * MR_K
        if km <= 42.195 * q + 0.01: d.text((x, y + 36), f"{km}", font=F(24, "Bold"), fill=(230, 220, 215), anchor="mm")
    text(img, (W / 2, y - 46), "MARATHON · 42.2 km", 36, acc2, stroke=3, a=a)
    if runner and 0 < q < 1: d.ellipse([x1 - 12, y - 12, x1 + 12, y + 12], fill=(255, 255, 255))
def _star26(img, th, t, a=0.97, ruler=True):
    acc = tuple(th["accent"]); cx, cy = MR_C; r = MR_D / 2 * MR_K
    _ns32(img, cx, cy, r, t, a)
    if ruler:
        y = cy + r + 40; x0 = MR_X0; d = ImageDraw.Draw(img); d.line([(x0, y), (x0 + MR_D * MR_K, y)], fill=acc, width=6)
        for x in (x0, x0 + MR_D * MR_K): d.line([(x, y - 14), (x, y + 14)], fill=acc, width=6)
        d.line([(cx - r, y - 26), (x0, y - 8)], fill=acc + (0,), width=1)
        text(img, (x0 + MR_D * MR_K / 2, y + 40), "STAR · 26 km", 36, acc, stroke=3)
def _hook32(img, th, t, bar_q=1.0):
    img.alpha_composite(_map32()); _star26(img, th, t); _bar32(img, th, bar_q)
    text(img, (W / 2, 1385), "same scale · 1 block = 1 km", 28, (205, 210, 225), w="Bold", stroke=3)
def marathon_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy = MR_C; r = MR_D / 2 * MR_K
    if mode == "hook" or (mode == "tail" and bp > 0.5): _hook32(img, th, t); return
    if mode == "map":
        img.alpha_composite(_map32()); _star26(img, th, t); _bar32(img, th, easeio(bp * 1.2), runner=True)
        if bp > 0.85: text(img, (W / 2, 1385), "the whole star fits inside a marathon", 32, (255, 255, 255), w="ExtraBold", stroke=3, a=ease((bp - 0.85) * 6))
        return
    if mode == "mass":
        q = easeio(bp * 1.2)
        for k, (x, frac) in enumerate(((330, 1.0), (760, 0.4))):
            R.paste_c(img, R.sun_sprite(150), x, 560, 0.35)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.pieslice([x - 150, 560 - 150, x + 150, 560 + 150], -90, -90 + 360 * frac, fill=(255, 190, 70, 230)); img.alpha_composite(lay)
            text(img, (x, 760), "1 Sun" if frac == 1 else "+ 0.4 Sun", 46, (255, 220, 150), stroke=4)
            for j in range(14):
                u = (t * 0.5 + j / 14 + k * 0.03) % 1.0; u2 = u * q
                px, py = lerp(x, cx, u2), lerp(800, 1180, u2)
                ImageDraw.Draw(img).ellipse([px - 7, py - 7, px + 7, py + 7], fill=(255, 210, 120))
        _ns32(img, cx, 1200, 90, t)
        text(img, (cx, 1360), "all that mass, in a ball 26 km wide", 38, acc2, w="ExtraBold", stroke=3); return
    if mode == "squeeze":
        q = easeio(bp * 1.15); D = 1391400 ** (1 - q) * MR_D ** q
        rr = 620 * (r / 620) ** q
        if q > 0.8: img.alpha_composite(Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), _map32(), ease((q - 0.8) * 5)))
        col = mix((255, 190, 80), (175, 205, 255), ease((q - 0.45) * 2.2))
        R.paste_c(img, R.radial(int(rr * 2.6), [(0, col + (120,)), (1, col + (0,))]), cx, cy)
        R.paste_c(img, K.star_sprite(rr, col), cx, cy)
        text(img, (W / 2, 1440), f"{D:,.0f} km wide", 64, acc, stroke=4)
        text(img, (W / 2, 1510), "same mass, squeezed (log zoom)", 30, (220, 222, 238), w="Bold", stroke=3); return
    if mode == "run":
        img.alpha_composite(_map32()); _star26(img, th, t, ruler=False)
        q = min(1.0, max(0.0, (bp - 0.05) / 0.85)); x = lerp(cx - r, cx + r, q); y = cy
        d = ImageDraw.Draw(img); d.line([(cx - r, y), (x, y)], fill=(255, 255, 255), width=6)
        ph = t * 9; s = 1.6
        d.ellipse([x - 9 * s, y - 50 * s, x + 9 * s, y - 32 * s], fill=acc2)
        d.line([(x, y - 32 * s), (x, y - 12 * s)], fill=acc2, width=7)
        for sg in (1, -1):
            d.line([(x, y - 12 * s), (x + sg * 10 * s * math.sin(ph), y + 6 * s)], fill=acc2, width=7)
            d.line([(x, y - 27 * s), (x - sg * 10 * s * math.sin(ph), y - 16 * s)], fill=acc2, width=6)
        mins = 74 * q
        text(img, (W / 2, 1200), f"{int(mins) // 60}:{int(mins) % 60:02d} h", 80, acc, stroke=4)
        text(img, (W / 2, 1280), "at 2-hour marathon pace (21 km/h)", 32, (220, 222, 238), w="Bold", stroke=3); return
    if mode == "drop" or mode == "tail":
        q = 1.0 if mode == "tail" else easeio(min(1.0, bp * 1.3))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([W / 2 - 3000, 1260, W / 2 + 3000, 1260 + 6000], fill=(70, 95, 160, 255))
        d.ellipse([W / 2 - 3000, 1260, W / 2 + 3000, 1260 + 6000], outline=(190, 215, 255, 255), width=8)
        img.alpha_composite(lay); R.paste_c(img, R.radial(900, [(0, (160, 200, 255, 90)), (1, (100, 150, 255, 0))]), W / 2, 1270)
        d = ImageDraw.Draw(img); top, bot = 560, 1262
        d.line([(250, top), (250, bot)], fill=(230, 230, 240), width=5)
        for yy in (top, bot): d.line([(225, yy), (275, yy)], fill=(230, 230, 240), width=5)
        text(img, (180, (top + bot) / 2), "1 m", 48, (255, 255, 255), stroke=4)
        fall = q; py = lerp(top + 70, bot - 100, fall * fall); px = 560
        d.rounded_rectangle([px - 12, py - 70, px + 12, py + 70], 8, fill=acc2); d.polygon([(px - 12, py + 70), (px + 12, py + 70), (px, py + 100)], fill=(240, 240, 240))
        if fall > 0.6:
            for k in range(8): d.line([(px - 30 + k * 8, py - 90 - k * 5), (px - 30 + k * 8, py - 220 - k * 10)], fill=(255, 255, 255), width=2)
        if fall >= 0.999: R.paste_c(img, R.radial(420, [(0, (255, 255, 255, 255)), (1, (180, 210, 255, 0))]), px, bot, 0.6 + 0.3 * math.sin(t * 20))
        text(img, (W / 2, 1400), f"{1480 * fall:,.0f} km/s", 76, acc, stroke=4)
        text(img, (W / 2, 1478), "on Earth: 16 km/h", 34, (225, 228, 240), w="Bold", stroke=3); return
# ---- scale33: "beadjar" — the solar system's mass split into 10,000 equal beads in a glass jar (100 × 100 beads of BJ_S px). NASA masses:
# Sun 9,986.6 beads, Jupiter 9.53, Saturn 2.85, Neptune 0.51, Uranus 0.44, Earth 0.030, Venus 0.024, Mars 0.003, Mercury 0.002 (own calc).
# Modes: hook (full jar, the 13 planet beads glowing at the top) | pour (rows fill bottom-up, counter 0 -> 10,000) | sun (gold sweep, counter
# to 9,987) | rest (the 13 beads lifted out and enlarged as fractional pies) | earth (one giant bead: wedges for Earth 3%, Venus, Mars,
# Mercury) | big (jar grows to 333,000 beads, the one Earth bead) | tail (big, then hook = loop).
BJ_S = 7; BJ_X0 = (W - 100 * BJ_S) / 2; BJ_Y1 = 1360; BJ_Y0 = BJ_Y1 - 100 * BJ_S
BJ_GOLD = (255, 196, 70)
BJ_REST = [("Jupiter", 9.53, (225, 160, 110)), ("Saturn", 2.85, (235, 215, 150)), ("Neptune", 0.51, (90, 130, 255)), ("Uranus", 0.44, (140, 220, 230))]
_bj_cache = {}
def _beads33(n_rows=100):
    key = ("beads", n_rows)
    if key in _bj_cache: return _bj_cache[key]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(33)
    for j in range(n_rows):
        y = BJ_Y1 - (j + 1) * BJ_S
        for i in range(100):
            x = BJ_X0 + i * BJ_S + (BJ_S / 2 if j % 2 else 0) * 0
            g = rng.randint(-25, 20); c = tuple(max(0, min(255, v + g)) for v in BJ_GOLD)
            d.ellipse([x + 0.5, y + 0.5, x + BJ_S - 0.5, y + BJ_S - 0.5], fill=c + (255,))
    _bj_cache[key] = lay; return lay
BJ_SPOTS = [(37 + (k * 7) % 26, 99 - (k * 3) % 4) for k in range(14)]  # where the 13-14 planet beads sit (top rows)
def _jar33(img, th, rows=100, a=1.0, glow=0.0, t=0.0):
    d = ImageDraw.Draw(img)
    if rows > 0:
        lay = _beads33(rows) if rows in (100,) else None
        if lay is None:
            full = _beads33(100); y_cut = BJ_Y1 - rows * BJ_S
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([0, y_cut, W, H], fill=255)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lay.paste(full, (0, 0), m)
        img.alpha_composite(lay)
    if glow > 0 and rows >= 100:
        k = 0
        for nm, n, col in BJ_REST:
            for _ in range(int(math.ceil(n))):
                if k >= 14: break
                i, j = BJ_SPOTS[k]; x = BJ_X0 + i * BJ_S + BJ_S / 2; y = BJ_Y1 - (j + 1) * BJ_S + BJ_S / 2; k += 1
                R.paste_c(img, R.radial(70, [(0, (255, 255, 255, int(255 * glow))), (0.3, col + (int(230 * glow),)), (1, col + (0,))]), x, y)
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col, outline=(255, 255, 255))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)  # glass
    dl.rounded_rectangle([BJ_X0 - 22, BJ_Y0 - 60, BJ_X0 + 100 * BJ_S + 22, BJ_Y1 + 20], 46, outline=(220, 235, 255, int(200 * a)), width=8)
    dl.rectangle([BJ_X0 - 10, BJ_Y0 - 92, BJ_X0 + 100 * BJ_S + 10, BJ_Y0 - 60], fill=(150, 160, 190, int(220 * a)))
    dl.line([(BJ_X0 + 10, BJ_Y0 - 20), (BJ_X0 + 10, BJ_Y1 - 40)], fill=(255, 255, 255, int(70 * a)), width=14)
    img.alpha_composite(lay)
def _pie33(img, cx, cy, r, frac, col, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 205, 225, int(160 * a)), width=3)
    if frac >= 0.999: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (int(255 * a),))
    elif frac > 0: d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * frac, fill=col + (int(255 * a),))
    img.alpha_composite(lay)
def _hook33(img, th, t):
    _jar33(img, th, 100, glow=0.7 + 0.3 * math.sin(t * 4), t=t)
    text(img, (W / 2, BJ_Y0 - 150), "1 bead = 1/10,000 of all the mass", 34, (225, 228, 240), w="Bold", stroke=3)
    x = BJ_X0 + 50 * BJ_S; y = BJ_Y1 - 100 * BJ_S
    d = ImageDraw.Draw(img); d.line([(x + 140, y + 150), (x + 40, y + 20)], fill=(255, 255, 255), width=5)
    text(img, (x + 160, y + 190), "ALL 8 PLANETS", 48, (140, 200, 255), stroke=4)
def beadjar_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.5): _hook33(img, th, t); return
    if mode == "pour":
        q = easeio(bp * 1.15); rows = int(100 * q); _jar33(img, th, rows)
        d = ImageDraw.Draw(img)
        for k in range(60):  # stream of beads from above
            u = (t * 1.4 + k / 60) % 1.0; x = W / 2 + 12 * math.sin(k * 2.1); y = lerp(330, BJ_Y1 - rows * BJ_S, u)
            if q < 0.99: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=BJ_GOLD)
        text(img, (W / 2, 1450), f"{int(10000 * q):,} beads", 64, acc, stroke=4); return
    if mode == "sun":
        q = easeio(bp * 1.2); _jar33(img, th, 100)
        y = lerp(BJ_Y1, BJ_Y0, q)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([BJ_X0, y, BJ_X0 + 100 * BJ_S, BJ_Y1], fill=(255, 240, 180, 90)); img.alpha_composite(lay)
        R.paste_c(img, R.sun_sprite(60), W / 2, 330 + 40, 1.0)
        text(img, (W / 2, 1450), f"{int(9987 * q):,} = the Sun", 64, acc, stroke=4); return
    if mode == "rest":
        _jar33(img, th, 100, a=0.35)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([0, 0, W, H], fill=(6, 8, 20, 170)); img.alpha_composite(lay)
        slots = []
        for nm, n, col in BJ_REST:
            whole = int(n); fr = n - whole
            slots += [(nm, 1.0, col)] * whole + ([(nm, fr, col)] if fr > 0.05 else [])
        k = 0; r = 52
        for idx, (nm, fr, col) in enumerate(slots):
            a_ = ease((bp * 1.3 - idx * 0.05) * 5)
            row, colm = divmod(idx, 5); cx = 160 + colm * 190; cy = 500 + row * 200
            if row == 2 and colm >= 0: cx = 160 + colm * 190
            _pie33(img, cx, cy, r, fr, col, a_)
        # labels per planet group
        for nm, y, col in (("JUPITER  9.5", 500 + 200 * 1 + 95, BJ_REST[0][2]), ("SATURN  2.9", 500 + 200 * 2 + 95, BJ_REST[1][2])):
            pass
        text(img, (W / 2, 1150), "Jupiter 9.5 · Saturn 2.9 · Uranus + Neptune ~1", 36, (240, 240, 250), w="ExtraBold", stroke=3, a=ease(bp * 3 - 1))
        text(img, (W / 2, 1220), "everything else: a sliver", 34, acc2, w="Bold", stroke=3, a=ease(bp * 3 - 1.5)); return
    if mode == "earth":
        cx, cy, r = W / 2, 880, 380; q = easeio(bp * 1.2)
        _pie33(img, cx, cy, r, 0.0, (0, 0, 0))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 44, 70, 255))
        a0 = -90
        for nm, fr, col in (("EARTH", 0.030, (90, 170, 255)), ("Venus", 0.024, (235, 205, 140)), ("Mars", 0.0032, (230, 120, 80)), ("Mercury", 0.0017, (170, 165, 160))):
            a1 = a0 + 360 * fr * q; d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col + (255,)); a0 = a1
        img.alpha_composite(lay)
        ImageDraw.Draw(img).ellipse([cx - r, cy - r, cx + r, cy + r], outline=(220, 225, 245), width=4)
        ang = math.radians(-90 + 360 * 0.015 * q); ex, ey = cx + r * 0.8 * math.cos(ang), cy + r * 0.8 * math.sin(ang)
        d = ImageDraw.Draw(img); d.line([(ex, ey), (ex + 160, ey - 170)], fill=(255, 255, 255), width=4)
        text(img, (ex + 230, ey - 200), "EARTH", 46, (120, 190, 255), stroke=4)
        text(img, (W / 2, cy + r + 60), "ONE bead, zoomed in", 36, (220, 222, 238), w="Bold", stroke=3)
        text(img, (W / 2, 1450), f"{0.030 * q:.3f} bead", 64, acc, stroke=4); return
    if mode == "big" or mode == "tail":
        q = 1.0 if mode == "tail" else easeio(bp * 1.15); n = 10000 * (33.35 ** q)
        s = 700 / math.sqrt(n / 10000) / 7 * 7  # jar width fixed: beads shrink
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle([BJ_X0, BJ_Y0, BJ_X0 + 700, BJ_Y1], fill=BJ_GOLD + (255,))
        rng = random.Random(7); cell = max(2.0, 7 / math.sqrt(n / 10000))
        if cell > 2.2:
            for j in range(int(700 / cell)):
                d.line([(BJ_X0, BJ_Y0 + j * cell), (BJ_X0 + 700, BJ_Y0 + j * cell)], fill=(200, 140, 40, 255), width=1)
            for i in range(int(700 / cell)):
                d.line([(BJ_X0 + i * cell, BJ_Y0), (BJ_X0 + i * cell, BJ_Y1)], fill=(200, 140, 40, 255), width=1)
        else:
            nz = (np.random.default_rng(3).random((700, 700)) * 60).astype(np.uint8)
            tex = Image.fromarray(np.dstack([np.full((700, 700), 240, np.uint8) - nz, np.full((700, 700), 180, np.uint8) - nz, np.full((700, 700), 60, np.uint8), np.full((700, 700), 255, np.uint8)]), "RGBA")
            lay.alpha_composite(tex, (int(BJ_X0), int(BJ_Y0)))
        img.alpha_composite(lay); _jar33(img, th, 0)
        if q > 0.95:
            x, y = BJ_X0 + 350, BJ_Y0 + 120
            R.paste_c(img, R.radial(110, [(0, (120, 190, 255, 255)), (1, (90, 150, 255, 0))]), x, y, 0.6 + 0.4 * math.sin(t * 5))
            ImageDraw.Draw(img).ellipse([x - 5, y - 5, x + 5, y + 5], fill=(90, 170, 255))
            text(img, (x, y - 70), "EARTH'S BEAD", 40, (140, 200, 255), stroke=4)
        text(img, (W / 2, 1450), f"{n:,.0f} beads", 64, acc, stroke=4); return


# ---- scale34: "moonchain" — Earth-Moon distances (384,400 km) stacked end to end from Earth (bottom, MC_Y1) up to Venus (top, MC_Y0).
# Venus at its closest = 38.2 million km = 99.4 Moon trips; at its farthest 261.0 million km = 679; average distances (own sim) Venus 170M km
# = 442 trips, Mercury 155M km = 403. Modes: hook (99-link chain, Venus on top) | one (a single link at true scale: Earth 16.6 px, Moon 4.5 px
# on a 1,000 px link) | stack (log zoom 1 -> 99 links, counter) | trip (a probe climbs the chain at Apollo 11's ~3.16 days per link, day
# counter to ~314) | far (Venus behind the Sun: 679 links, the Sun at link 389) | mercury (two columns: average 442 vs 403 links) | tail.
MC_X = W / 2; MC_Y0, MC_Y1 = 400, 1420
MC_MOON, MC_VEN = (205, 210, 225), (240, 205, 120)
def _chain34(img, n_links, n_vis, x=MC_X, y1=MC_Y1, y0=MC_Y0, a=1.0, col=(150, 170, 220)):
    L = (y1 - y0) / max(1e-6, n_vis); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    top = max(y0, y1 - L * n_links)
    d.line([(x, y1), (x, top)], fill=col + (int(200 * a),), width=10)
    if 3 <= L <= 60:
        for k in range(0, int(min(n_links, n_vis)) + 1, 2):
            ya = y1 - k * L; yb = max(top, ya - L)
            if ya < y0: break
            d.line([(x, ya), (x, yb)], fill=(255, 215, 120, int(230 * a)), width=10)
    if L >= 3:
        for k in range(1, int(min(n_links, n_vis)) + 1):
            yy = y1 - k * L; 
            if yy < y0 - 1: break
            c = MC_MOON if k % 2 else (170, 180, 215)
            r = max(2.0, min(14, L * 0.0117 * 30)) if L > 60 else max(2.0, min(6, L * 0.25))
            d.ellipse([x - r, yy - r, x + r, yy + r], fill=c + (int(255 * a),))
            if L > 12: d.line([(x - 14, yy), (x + 14, yy)], fill=c + (int(160 * a),), width=2)
    img.alpha_composite(lay)
def _earth34(img, r=26, y=MC_Y1, a=1.0): R.paste_c(img, R.earth_sprite(int(r)), MC_X, y, a)
def _venus34(img, y=MC_Y0, r=24, a=1.0):
    R.paste_c(img, R.planet_sprite(int(r), MC_VEN, light=(-0.6, 0.6)), MC_X, y, a)
def _hook34(img, th, t):
    _chain34(img, 99, 99); _earth34(img); _venus34(img, MC_Y0 - 10)
    text(img, (MC_X + 200, MC_Y0 - 10), "VENUS", 44, MC_VEN, stroke=4, anchor="mm")
    text(img, (MC_X + 200, MC_Y0 + 40), "at its closest", 30, (225, 228, 240), w="Bold", stroke=3)
    text(img, (MC_X + 190, MC_Y1), "EARTH", 44, (120, 180, 255), stroke=4)
    d = ImageDraw.Draw(img); L = (MC_Y1 - MC_Y0) / 99
    d.line([(MC_X - 40, MC_Y1), (MC_X - 60, MC_Y1), (MC_X - 60, MC_Y1 - L), (MC_X - 40, MC_Y1 - L)], fill=tuple(th["accent2"]), width=3)
    text(img, (MC_X - 230, MC_Y1 - 6), "1 link = Earth to Moon", 28, tuple(th["accent2"]), w="ExtraBold", stroke=3)
def moonchain_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.45): _hook34(img, th, t); return
    if mode == "one":
        q = ease(bp * 2); d = ImageDraw.Draw(img)
        d.line([(MC_X, MC_Y1), (MC_X, lerp(MC_Y1, MC_Y0, q))], fill=(150, 170, 220), width=4)
        _earth34(img, 16.6 * 1.0 + 0.4); R.paste_c(img, R.planet_sprite(5, MC_MOON, light=(-0.6, 0.6)), MC_X, lerp(MC_Y1, MC_Y0, q))
        text(img, (MC_X + 240, (MC_Y0 + MC_Y1) / 2), f"{int(384400 * q):,} km", 58, acc, stroke=4)
        text(img, (MC_X + 240, (MC_Y0 + MC_Y1) / 2 + 60), "to scale", 30, (225, 228, 240), w="Bold", stroke=3)
        text(img, (MC_X + 130, MC_Y1), "Earth", 34, (120, 180, 255), stroke=3); text(img, (MC_X + 110, MC_Y0), "Moon", 34, MC_MOON, stroke=3)
        return
    if mode == "stack":
        q = easeio(bp * 1.1); n = 99.4 ** q
        _chain34(img, 99.4, n); _earth34(img, max(8, 16.6 / n))
        if q > 0.9: _venus34(img, MC_Y0 - 10, a=ease((q - 0.9) * 10)); text(img, (MC_X + 190, MC_Y0 - 10), "VENUS", 44, MC_VEN, stroke=4, a=ease((q - 0.9) * 10))
        text(img, (MC_X - 250, 900), f"×{n:,.0f}", 96, acc, stroke=5)
        text(img, (MC_X - 250, 980), "Moon trips", 34, (225, 228, 240), w="Bold", stroke=3); return
    if mode == "trip":
        q = easeio(bp * 1.05); _chain34(img, 99, 99); _earth34(img); _venus34(img, MC_Y0 - 10)
        y = lerp(MC_Y1, MC_Y0, q); R.paste_c(img, R.radial(60, [(0, (255, 255, 255, 255)), (0.3, acc + (200,)), (1, acc + (0,))]), MC_X, y)
        text(img, (MC_X - 250, 900), f"{314 * q:,.0f} days", 84, acc, stroke=5)
        text(img, (MC_X - 250, 975), "at Apollo 11's pace", 32, (225, 228, 240), w="Bold", stroke=3); return
    if mode == "far":
        q = easeio(bp * 1.1); n = lerp(99.4, 679, q)
        _chain34(img, n, 679 * q + 99.4 * (1 - q)); _earth34(img, 14)
        ys = MC_Y1 - (MC_Y1 - MC_Y0) * 389 / max(n, 389) if n >= 389 else None
        if ys: R.paste_c(img, R.sun_sprite(34), MC_X, ys, ease((n - 389) / 60)); text(img, (MC_X + 170, ys), "THE SUN", 40, (255, 200, 90), stroke=4, a=ease((n - 389) / 60))
        if q > 0.95: _venus34(img, MC_Y0 - 10, r=16); text(img, (MC_X + 170, MC_Y0 - 10), "VENUS", 40, MC_VEN, stroke=4)
        text(img, (MC_X - 250, 1100), f"{n:,.0f}", 96, acc, stroke=5)
        text(img, (MC_X - 250, 1180), "Moon trips", 34, (225, 228, 240), w="Bold", stroke=3); return
    if mode == "mercury":
        q = easeio(bp * 1.2); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for i, (nm, n, col) in enumerate((("VENUS", 442, MC_VEN), ("MERCURY", 403, (195, 185, 172)))):
            x = 340 + i * 400; h = 900 * n / 460 * q
            d.rounded_rectangle([x - 90, MC_Y1 - h, x + 90, MC_Y1], 18, fill=col + (235,))
        img.alpha_composite(lay)
        for i, (nm, n, col) in enumerate((("VENUS", 442, MC_VEN), ("MERCURY", 403, (195, 185, 172)))):
            x = 340 + i * 400; h = 900 * n / 460 * q
            text(img, (x, MC_Y1 - h - 50), f"{n * q:,.0f}", 64, (255, 255, 255), stroke=4)
            text(img, (x, MC_Y1 + 50), nm, 44, col, stroke=4)
        text(img, (W / 2, 420), "average distance, in Moon trips", 38, acc2, w="ExtraBold", stroke=3); return

# ---- scale35: "pillars" — the Pillars of Creation (NASA/Hubble 2014: tallest pillar ~5 light-years) drawn by code (nebula + 3 dusty
# columns with glowing rims, fbm noise) at 208 px per light-year, next to the Sun -> Proxima Centauri gap (4.24 ly) on the same scale.
# Modes: hook (pillars + 5 ly bracket + "solar system: smaller than 1 pixel") | ruler (Proxima bracket grows beside the pillar) | stack
# (log zoom: one solar system to Neptune (60 AU) -> 5,260 stacked, then the pillar fades in) | voyager (a probe climbs the pillar at 17 km/s,
# year counter to 88,000; a light pulse does it in 5 years) | light (Earth <- pillars, light timeline 6,500 years) | tail (= hook, loop).
PL_Y1, PL_Y0 = 1490, 450; PL_PXLY = (PL_Y1 - PL_Y0) / 5.0
_pl35 = None
def _fbm35(h, w, seed, octs=5, base=6):
    rg = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32)
    for k in range(octs):
        n = base * 2 ** k
        lo = Image.fromarray((rg.random((max(2, n * h // w), n)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.8 ** k)
    return acc
def _pillars35():
    global _pl35
    if _pl35 is not None: return _pl35
    h, w = H, W; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    n1 = _fbm35(h, w, 351); n2 = _fbm35(h, w, 352, base=4)
    # nebula glow: teal top -> gold middle, mottled
    neb = np.zeros((h, w, 3), np.float32)
    top = np.array((30, 110, 130), np.float32); mid = np.array((190, 130, 60), np.float32)
    u = np.clip((yy - 300) / 1400, 0, 1)[..., None]
    neb[:] = top * (1 - u) + mid * u
    neb *= (0.55 + 0.9 * np.clip(n2 + 0.3, 0, 1))[..., None]
    nebA = np.clip(0.55 + n1 * 0.8, 0.15, 0.85) * np.clip((yy - 330) / 200, 0, 1)
    # three columns: (base x, top y, base half-width, top half-width, lean)
    cols = [(330, PL_Y0, 120, 52, -40), (640, 830, 95, 46, 25), (880, 1050, 80, 40, -15)]
    mask = np.zeros((h, w), np.float32)
    for bx, ty, bw, tw, lean in cols:
        f = np.clip((PL_Y1 + 60 - yy) / (PL_Y1 + 60 - ty), 0, 1)
        cx = bx + lean * f + 18 * np.sin(yy * 0.012 + bx)
        hw = bw + (tw - bw) * f
        edge = hw * (1 + 0.2 * n1) - np.abs(xx - cx)
        cap = ((xx - cx) / (tw * 1.2)) ** 2 + ((yy - ty) / (tw * 1.1)) ** 2 < 1 + 0.6 * n1
        inside = ((edge > 0) & (yy >= ty)) | cap
        mask = np.maximum(mask, inside.astype(np.float32))
    mask = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    glow = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)), np.float32) / 255
    rim = np.clip(glow - mask, 0, 1) * 2.2
    dust = np.array((70, 42, 30), np.float32) * (0.6 + 0.8 * np.clip(n1 + 0.5, 0, 1))[..., None]
    rgb = neb * (1 - mask[..., None]) + dust * mask[..., None]
    rgb += np.array((255, 190, 120), np.float32) * rim[..., None] * 0.9
    a = np.clip(np.maximum(nebA * (1 - mask), mask) + rim, 0, 1)
    # a few young stars
    rg = np.random.default_rng(35)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    for _ in range(60):
        x, y = rg.uniform(0, w), rg.uniform(380, 1500); r = rg.uniform(1, 2.6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 245, 230, 255))
    _pl35 = im; return im
def _bracket35(img, x, y1, y0, col, lab, sub, side=1, a=1.0):
    d = ImageDraw.Draw(img); c = tuple(col)
    d.line([(x, y1), (x, y0)], fill=c, width=5)
    for y in (y1, y0): d.line([(x - 16, y), (x + 16, y)], fill=c, width=5)
    tx = x + side * 30
    text(img, (tx, (y1 + y0) / 2 - 24), lab, 54, c, stroke=4, anchor="lm" if side > 0 else "rm", a=a)
    text(img, (tx, (y1 + y0) / 2 + 26), sub, 28, (235, 235, 245), w="Bold", stroke=3, anchor="lm" if side > 0 else "rm", a=a)
def _hook35(img, th, t):
    img.alpha_composite(_pillars35())
    _bracket35(img, 120, PL_Y1, PL_Y0, th["accent"], "5", "light-years", side=1)
    x, y = 770, 600; d = ImageDraw.Draw(img)
    d.ellipse([x - 22, y - 22, x + 22, y + 22], outline=tuple(th["accent2"]), width=4); d.point((x, y), fill=(255, 255, 255))
    text(img, (x, y + 62), "our whole solar system:", 30, tuple(th["accent2"]), w="ExtraBold", stroke=3)
    text(img, (x, y + 98), "far smaller than 1 pixel", 30, (235, 235, 245), w="Bold", stroke=3)
def pillars_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.35): _hook35(img, th, t); return
    if mode == "tail": _hook35(img, th, t); return
    if mode == "ruler":
        img.alpha_composite(_pillars35()); q = easeio(bp * 1.2)
        _bracket35(img, 120, PL_Y1, PL_Y0, acc, "5", "light-years", side=1)
        y0 = PL_Y1 - 4.24 * PL_PXLY * q; x = 990
        d = ImageDraw.Draw(img); d.line([(x, PL_Y1), (x, y0)], fill=(255, 140, 120), width=6)
        R.paste_c(img, R.sun_sprite(9), x, PL_Y1)
        R.paste_c(img, R.radial(40, [(0, (255, 200, 180, 255)), (0.35, (255, 110, 80, 255)), (1, (255, 90, 60, 0))]), x, y0, ease(q * 3))
        text(img, (x - 30, PL_Y1 - 34), "Sun", 34, (255, 210, 120), stroke=3, anchor="rm")
        text(img, (x - 30, y0 - 4), f"{4.24 * q:.2f} ly", 54, (255, 150, 130), stroke=4, anchor="rm")
        text(img, (x - 30, y0 + 44), "Proxima Centauri", 28, (235, 235, 245), w="Bold", stroke=3, anchor="rm", a=ease((q - 0.85) * 7))
        return
    if mode == "stack":
        q = easeio(bp * 1.1); n = 5260 ** q; Hpx = PL_Y1 - PL_Y0; D = Hpx / n
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); cx = lerp(W / 2, 200, ease(q * 1.6))
        if D >= 4:
            k = 0
            while k < n and k < 400:
                yc = PL_Y1 - D * (k + 0.5); r = D / 2
                d.ellipse([cx - r, yc - r, cx + r, yc + r], outline=acc2 + (230,), width=max(1, min(4, int(D / 40) + 1)))
                if D > 60:
                    for au in (5.2, 9.5, 19.2):
                        rr = r * au / 30.1; d.ellipse([cx - rr, yc - rr, cx + rr, yc + rr], outline=(150, 160, 200, 140), width=1)
                    d.ellipse([cx - 4, yc - 4, cx + 4, yc + 4], fill=(255, 210, 110, 255))
                k += 1
        else:
            d.rectangle([cx - max(1, D / 2), PL_Y0, cx + max(1, D / 2), PL_Y1], fill=acc2 + (230,))
        if q > 0.86:
            pa = ease((q - 0.86) * 7); pimg = _pillars35().copy(); pimg.putalpha(pimg.getchannel("A").point(lambda v_: int(v_ * pa * 0.85)))
            img.alpha_composite(pimg)
        img.alpha_composite(lay)
        text(img, (W / 2, 1530), f"{n:,.0f} solar system" + ("" if n < 1.5 else "s"), 64, acc, stroke=4)
        if q < 0.25: text(img, (cx + Hpx / 2 * 0.0 + 300, PL_Y1 - Hpx / 2), "out to Neptune", 30, (235, 235, 245), w="Bold", stroke=3, a=1 - q * 4)
        return
    if mode == "voyager":
        img.alpha_composite(_pillars35()); q = easeio(bp * 1.05)
        x0 = 330; y = lerp(PL_Y1, PL_Y0 + 10, q); x = x0 - 40 * (PL_Y1 - y) / (PL_Y1 - PL_Y0) + 18 * math.sin(y * 0.012 + 330)
        R.paste_c(img, R.radial(70, [(0, (255, 255, 255, 255)), (0.25, acc + (220,)), (1, acc + (0,))]), x, y)
        text(img, (x + 70, y), "Voyager 1 pace", 30, (255, 255, 255), w="ExtraBold", stroke=3, anchor="lm")
        lp = min(1, (t % 3.0) / 0.5); yl = lerp(PL_Y1, PL_Y0, lp)
        R.paste_c(img, R.radial(44, [(0, (255, 255, 255, 255)), (0.4, (180, 230, 255, 200)), (1, (180, 230, 255, 0))]), 140, yl)
        text(img, (W / 2 + 120, 1530), f"{88200 * q:,.0f} years", 70, acc, stroke=4)
        text(img, (150, 1530), "light: 5 years", 30, (190, 230, 255), w="ExtraBold", stroke=3, anchor="lm")
        return
    if mode == "light":
        q = easeio(bp * 1.1); im = _pillars35().resize((W // 3, H // 3), Image.BILINEAR)
        img.alpha_composite(im, (W - W // 3 - 20, 380))
        ex, ey = 130, 1300; R.paste_c(img, R.earth_sprite(40), ex, ey)
        d = ImageDraw.Draw(img); sx, sy = W - W // 6 - 20, 380 + H // 6
        for k in range(14):
            u = (k / 14 + t * 0.25) % 1.0; x = lerp(sx, ex, u); y = lerp(sy, ey, u)
            d.line([(x, y), (x + (ex - sx) * 0.02, y + (ey - sy) * 0.02)], fill=(255, 225, 170), width=4)
        yr = int(6500 * q)
        text(img, (W / 2, 1460), f"{yr:,} years", 76, acc, stroke=4)
        text(img, (W / 2, 1530), "in flight, before writing existed", 32, (235, 235, 245), w="Bold", stroke=3, a=ease((q - 0.6) * 4))
        text(img, (ex, ey + 70), "Earth", 34, (120, 180, 255), stroke=3)
        return

# ---- scale36: "cometail" — Comet Hyakutake (1996): nucleus ~2–3 km (Goldstone radar) vs an ion tail at least 570 million km long (3.8 AU,
# Ulysses crossing, Nature 2000). Modes: hook (inner solar system to scale, 200 px/AU: Sun, Earth's and Mars's orbits, the tail 3.8 AU
# radially away from the Sun) | rock (potato nucleus by harmonics + jets + walker, 3 km bar) | grow (tail along an AU ruler, km counter)
# | pea (pea at the start of a 1,900 km bar) | ulysses (probe drawn by code crosses the ion streaks; magnetometer trace spikes) | tail.
CT_SUN = (170, 1360); CT_AU = 240; CT_ANG = math.radians(-46)
def _tail36(img, x0, y0, L, ang, t, a=1.0, width=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ca, sa = math.cos(ang), math.sin(ang); rg = random.Random(36)
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    wx = [(0, 0), (L, -70 * width - 20), (L, 70 * width + 20)]
    gd.polygon([(x0 + px * ca - py * sa, y0 + px * sa + py * ca) for px, py in wx], fill=(110, 170, 255, int(60 * a)))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(28)))
    for k in range(40):
        off = rg.uniform(-1, 1); amp = rg.uniform(4, 16); ph = rg.uniform(0, 6.3)
        pts = []
        for j in range(0, 61):
            s = j / 60; sp = (6 + 70 * s) * width * off
            wob = amp * s * math.sin(s * 9 + t * 2.2 + ph)
            px, py = s * L, sp + wob
            pts.append((x0 + px * ca - py * sa, y0 + px * sa + py * ca))
        for j in range(len(pts) - 1):
            al = int(255 * a * (1 - j / 60) ** 1.1)
            if al > 2: d.line([pts[j], pts[j + 1]], fill=(150, 205, 255, al), width=4)
    # dust tail: broader, curved, shorter, golden
    for k in range(12):
        off = k / 11 - 0.5; pts = []
        for j in range(0, 31):
            s = j / 30; px = s * L * 0.35; py = (s ** 2) * L * 0.08 + off * 40 * s * width
            pts.append((x0 + px * ca - py * sa, y0 + px * sa + py * ca))
        for j in range(len(pts) - 1):
            al = int(120 * a * (1 - j / 30))
            if al > 2: d.line([pts[j], pts[j + 1]], fill=(255, 220, 150, al), width=6)
    lay = lay.filter(ImageFilter.GaussianBlur(1.6)); img.alpha_composite(lay)
    R.paste_c(img, R.radial(60, [(0, (255, 255, 255, 255)), (0.2, (200, 235, 255, 220)), (1, (150, 200, 255, 0))]), x0, y0, a)
def _hook36(img, th, t):
    d = ImageDraw.Draw(img); sx, sy = CT_SUN
    for au, nm in ((1.0, "Earth's orbit"), (1.524, "Mars's orbit"), (5.203, "Jupiter's orbit")):
        r = au * CT_AU; d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=(90, 110, 160), width=2)
    R.paste_c(img, R.sun_sprite(12), sx, sy)
    ea = math.radians(-70); R.paste_c(img, R.earth_sprite(8), sx + CT_AU * math.cos(ea), sy + CT_AU * math.sin(ea))
    text(img, (sx + CT_AU * math.cos(ea) + 20, sy + CT_AU * math.sin(ea) - 26), "Earth", 28, (120, 180, 255), stroke=3, anchor="lm")
    cx, cy = sx + 0.25 * CT_AU * math.cos(CT_ANG), sy + 0.25 * CT_AU * math.sin(CT_ANG)
    _tail36(img, cx, cy, 3.8 * CT_AU, CT_ANG, t, width=1.6)
    ex, ey = cx + 3.8 * CT_AU * math.cos(CT_ANG), cy + 3.8 * CT_AU * math.sin(CT_ANG)
    text(img, (ex - 40, ey - 60), "tail: 3.8× Earth–Sun", 34, tuple(th["accent2"]), w="ExtraBold", stroke=3, anchor="rm")
    text(img, (sx + 10, sy + 60), "Sun", 30, (255, 210, 120), stroke=3, anchor="lm")
def _nucleus36(img, cx, cy, r, t, a=1.0):
    pts = []
    for k in range(90):
        th_ = k / 90 * 2 * math.pi
        rr = r * (1 + 0.16 * math.sin(2 * th_ + 0.7) + 0.08 * math.sin(3 * th_ + 2) + 0.05 * math.sin(5 * th_ + 1))
        pts.append((cx + rr * math.cos(th_) * 1.25, cy + rr * math.sin(th_)))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(5):  # jets
        ang = -0.9 + k * 0.45 + 0.08 * math.sin(t * 2 + k); L = r * (1.6 + 0.3 * math.sin(t * 3 + k))
        d.polygon([(cx, cy), (cx + L * math.cos(ang - 0.08), cy + L * math.sin(ang - 0.08) - r * 0.4), (cx + L * math.cos(ang + 0.08), cy + L * math.sin(ang + 0.08) - r * 0.4)], fill=(200, 230, 255, int(70 * a)))
    lay = lay.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(lay)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon(pts, fill=(70, 66, 62, int(255 * a)))
    rg = random.Random(7)
    for _ in range(14):
        u, v_ = rg.uniform(-0.8, 0.8), rg.uniform(-0.6, 0.6); cr = rg.uniform(0.06, 0.16) * r
        x, y = cx + u * r * 1.1, cy + v_ * r * 0.8
        d.ellipse([x - cr, y - cr, x + cr, y + cr], fill=(48, 45, 42, int(255 * a)), outline=(110, 104, 96, int(200 * a)), width=2)
    img.alpha_composite(lay)
def cometail_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode == "hook" or (mode == "tail" and bp > 0.35): _hook36(img, th, t); return
    if mode == "tail": _hook36(img, th, t); return
    if mode == "rock":
        R.paste_c(img, R.radial(1100, [(0, (150, 200, 255, 90)), (0.5, (120, 170, 255, 30)), (1, (120, 170, 255, 0))]), W / 2, 880)
        _nucleus36(img, W / 2, 880, 260, t)
        d = ImageDraw.Draw(img); x0, x1, y = W / 2 - 325, W / 2 + 325, 1260
        d.line([(x0, y), (x1, y)], fill=acc, width=6)
        for x in (x0, x1): d.line([(x, y - 16), (x, y + 16)], fill=acc, width=6)
        text(img, (W / 2, y + 50), "about 3 km", 44, acc, stroke=4)
        wx = lerp(x0, x1, (t * 0.12) % 1.0)
        d.ellipse([wx - 7, y - 50, wx + 7, y - 36], fill=(255, 255, 255)); d.line([(wx, y - 36), (wx, y - 18)], fill=(255, 255, 255), width=4)
        ph = math.sin(t * 8) * 6; d.line([(wx, y - 18), (wx - ph, y - 2)], fill=(255, 255, 255), width=4); d.line([(wx, y - 18), (wx + ph, y - 2)], fill=(255, 255, 255), width=4)
        text(img, (W / 2, y + 100), "a 36-minute walk (not to scale)", 28, (220, 225, 240), w="Bold", stroke=3)
        return
    if mode == "grow":
        q = easeio(bp * 1.1); x0, x1, y = 110, 110 + 3.8 * 220, 980
        d = ImageDraw.Draw(img)
        for k in range(5):
            x = x0 + k * 220
            if x > W - 40: break
            d.line([(x, y + 150), (x, y + 172)], fill=(190, 195, 215), width=3)
            text(img, (x, y + 200), f"{k} AU", 28, (190, 195, 215), w="Bold", stroke=2)
        d.line([(x0, y + 160), (x0 + 3.8 * 220, y + 160)], fill=(120, 130, 170), width=3)
        R.paste_c(img, R.sun_sprite(10), x0, y - 160); R.paste_c(img, R.earth_sprite(8), x0 + 220, y - 160)
        d.line([(x0, y - 160), (x0 + 220, y - 160)], fill=(255, 210, 120), width=3)
        text(img, (x0 + 110, y - 205), "Earth–Sun = 1 AU", 28, (255, 210, 120), w="ExtraBold", stroke=3)
        _tail36(img, x0, y, 3.8 * 220 * q, 0.0, t, width=1.1)
        text(img, (W / 2, 1300), f"{570 * q:,.0f} million km", 76, acc, stroke=4)
        return
    if mode == "pea":
        q = easeio(bp * 1.1); x0, x1, y = 120, 960, 960
        _tail36(img, x0, y, (x1 - x0) * q, 0.0, t, width=0.9)
        R.paste_c(img, R.planet_sprite(26, (120, 200, 90), light=(-0.6, -0.6)), x0, y)
        text(img, (x0, y - 70), "pea = the rock", 32, (150, 230, 120), w="ExtraBold", stroke=3, anchor="lm")
        d = ImageDraw.Draw(img); d.line([(x0, y + 120), (x1, y + 120)], fill=acc, width=5)
        for x in (x0, x1): d.line([(x, y + 104), (x, y + 136)], fill=acc, width=5)
        text(img, (W / 2, y + 200), f"{1900 * q:,.0f} km of tail", 72, acc, stroke=4)
        return
    if mode == "ulysses":
        q = easeio(bp * 1.05); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(30):
            x = 380 + k * 11 + 6 * math.sin(t * 2 + k); al = int(110 * (1 - abs(k - 15) / 16))
            d.line([(x, 360), (x + 40, 1240)], fill=(130, 190, 255, al), width=4)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
        x = lerp(120, 960, q); y = 760; d = ImageDraw.Draw(img)
        d.rectangle([x - 30, y - 22, x + 30, y + 22], fill=(200, 190, 150)); d.ellipse([x - 22, y - 70, x + 22, y - 22], outline=(235, 235, 240), width=5)
        d.line([(x + 30, y), (x + 130, y + 10)], fill=(220, 220, 230), width=3); d.line([(x - 30, y), (x - 90, y - 40)], fill=(220, 220, 230), width=3)
        text(img, (x, y + 70), "Ulysses", 34, (255, 255, 255), stroke=3)
        # magnetometer trace
        pts = []
        for i in range(0, 841, 4):
            u = i / 840; xx = 120 + i
            if xx > x: break
            spike = math.exp(-((u - 0.45) / 0.05) ** 2) * 90
            pts.append((xx, 1150 - spike - 8 * math.sin(i * 0.3)))
        if len(pts) > 1: d.line(pts, fill=acc, width=4)
        text(img, (120, 1210), "spacecraft data, 1 May 1996", 28, (220, 225, 240), w="Bold", stroke=3, anchor="lm")
        text(img, (W / 2, 1310), "noticed 4 years later", 54, acc2, stroke=4, a=ease((q - 0.6) * 4))
        return

# ---------------- scale37: "ringgap" (the Moon inside the Cassini Division) ----------------
RG_GAP0, RG_GAP1 = 117580.0, 122380.0  # Cassini Division edges used here: NASA width 4,800 km (inner edge = B ring outer edge, 117,580 km)
RG_MID = (RG_GAP0 + RG_GAP1) / 2
RG_SAT = 58232.0; RG_MIMAS = 185539.0; RG_CERES = 939.0
RG_Z = 900 / 4800.0  # px per km in the close-up (gap = 900 px)
RG_GY = 950
def _rgprofile():
    pts = [(60000, 0), (74600, 0), (74700, .16), (91900, .3), (92000, .82), (99000, .95), (108000, .88), (117500, .9), (117580, .03),
           (122360, .03), (122380, .62), (133400, .6), (133423, 0), (133748, 0), (133770, .55), (136480, .5), (136505, 0), (136547, 0),
           (136560, .45), (136775, .45), (136800, 0), (400000, 0)]
    return np.array([p[0] for p in pts], np.float64), np.array([p[1] for p in pts], np.float64)
RG_PX, RG_PY = _rgprofile()
_rg = {}
def _rggrid():
    if "g" not in _rg:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); _rg["g"] = (xx, yy)
        rng = np.random.default_rng(37); n = Image.fromarray((rng.random((H // 6, (W + 600) // 6)) * 255).astype(np.uint8)).resize((W + 600, H), Image.BICUBIC)
        _rg["n"] = (np.asarray(n.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255 - 0.5)
    return _rg["g"]
def _ringlayer37(img, s, cx, cy, tilt=1.0, t=0.0, grain=False, a=1.0):
    xx, yy = _rggrid(); dx = xx - cx; dyr = yy - cy; dy = dyr / tilt
    rkm = np.sqrt(dx * dx + dy * dy) / s
    b = np.interp(rkm, RG_PX, RG_PY)
    # Cassini Division ringlets (faint)
    for c0, w0, h0 in ((118200, 90, .16), (119400, 160, .08), (120900, 110, .18), (121750, 220, .1)):
        b = b + h0 * np.exp(-((rkm - c0) / w0) ** 2)
    b = b * (0.86 + 0.08 * np.sin(rkm / 95.0) + 0.06 * np.sin(rkm / 410.0 + 1.3))
    if grain:
        off = int(t * 40) % 600; b = b * (1 + 0.5 * _rg["n"][:, off:off + W])
    col = np.where((rkm < 92000)[..., None], np.array([150, 140, 130], np.float32),
                   np.where((rkm < 117580)[..., None], np.array([232, 205, 165], np.float32), np.array([205, 195, 180], np.float32)))
    pd = np.sqrt(dx * dx + dyr * dyr) / s; inp = pd < RG_SAT
    out = np.zeros((H, W, 4), np.float32)
    if inp.any():
        lat = dyr / max(1e-6, RG_SAT * s)
        band = 0.82 + 0.12 * np.sin(lat * 17) + 0.06 * np.sin(lat * 41)
        limb = np.sqrt(np.clip(1 - (pd / RG_SAT) ** 2, 0, 1)) ** 0.5
        pc = np.array([226, 192, 140], np.float32) * (band * (0.35 + 0.65 * limb))[..., None]
        out[inp, :3] = pc[inp]; out[inp, 3] = 255
        b = np.where(inp & (dyr < 0), 0, b)  # planet hides the far half of the rings
    al = np.clip(b, 0, 1)[..., None]
    out[..., :3] = out[..., :3] * (1 - al) + col * al
    out[..., 3] = np.maximum(out[..., 3], al[..., 0] * 255) * a
    img.alpha_composite(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA"))
def _rgclose(img, th, t, top_shade=True):
    _ringlayer37(img, RG_Z, W / 2, RG_GY + RG_MID * RG_Z, t=t, grain=True)
    if top_shade:
        sh = Image.new("RGBA", (W, 360), (0, 0, 0, 0)); a_ = np.zeros((360, W), np.uint8) + np.linspace(215, 0, 360).astype(np.uint8)[:, None]
        sh.putalpha(Image.fromarray(a_)); img.alpha_composite(sh)
    sb = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); a_ = np.zeros((300, W), np.uint8) + (np.sin(np.linspace(0, math.pi, 300)) * 150).astype(np.uint8)[:, None]
    sb.putalpha(Image.fromarray(a_)); img.alpha_composite(sb, (0, 1500))
    y0 = RG_GY - 450; y1 = RG_GY + 450
    text(img, (60, y0 - 40), "A RING", 34, (250, 240, 225), w="ExtraBold", stroke=4, anchor="lm")
    text(img, (60, y1 + 44), "B RING", 34, (250, 240, 225), w="ExtraBold", stroke=4, anchor="lm")
    return y0, y1
def _vbar37(img, x, y0, y1, col, lab, side=1, lw=6):
    d = ImageDraw.Draw(img); d.line([(x, y0), (x, y1)], fill=col, width=lw)
    for y in (y0, y1): d.line([(x - 16, y), (x + 16, y)], fill=col, width=lw)
    text(img, (x + side * 26, (y0 + y1) / 2), lab, 36, col, w="ExtraBold", stroke=4, anchor="lm" if side > 0 else "rm")
def _moon37(img, cx, cy, a=1.0):
    r = 3474.8 / 2 * RG_Z
    R.paste_c(img, R.radial(int(r * 2.6), [(0, (230, 235, 255, 70)), (0.75, (200, 210, 240, 25)), (1, (200, 210, 240, 0))]), cx, cy, a)
    R.paste_c(img, R.moon8(int(r)), cx, cy, a)
def _hook37(img, th, t):
    y0, y1 = _rgclose(img, th, t)
    _moon37(img, W / 2 - 70, RG_GY)
    _vbar37(img, 930, y0, y1, tuple(th["accent2"]), "", lw=6)
    text(img, (930, y0 - 40), "4,800 km", 40, tuple(th["accent2"]), w="Black", stroke=4, anchor="rm")
    text(img, (W / 2 - 70, RG_GY + 360), "OUR MOON", 40, (245, 245, 250), w="Black", stroke=4)
def ringgap_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook37(img, th, t); return
    if mode == "scope":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        s = 400 / 136775.0 * (1 + 0.05 * bp); cx, cy = W / 2 + 4 * math.sin(t * 3.1), 900 + 3 * math.sin(t * 2.3)
        _ringlayer37(lay, s, cx, cy, tilt=0.36)
        m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([W / 2 - 470, 900 - 470, W / 2 + 470, 900 + 470], fill=255)
        dark = Image.new("RGBA", img.size, (2, 2, 6, 255)); dark.putalpha(Image.fromarray(255 - np.asarray(m)))
        img.alpha_composite(lay); img.alpha_composite(dark)
        d = ImageDraw.Draw(img); d.ellipse([W / 2 - 470, 430, W / 2 + 470, 1370], outline=(90, 95, 110), width=8)
        # arrow to the dark line (front edge of the division, lower right)
        rr = RG_MID * s; ang = math.radians(35); px, py = cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.36
        q = ease((t - 0.6) / 0.6)
        if q > 0:
            d.line([(px - 10, py + 20), (px - 120, py + 210)], fill=acc2, width=5); d.polygon([(px - 2, py + 6), (px - 32, py + 14), (px - 14, py + 40)], fill=acc2)
            text(img, (px - 120, py + 250), "this dark line", 40, acc2, w="ExtraBold", stroke=4, a=q)
        text(img, (W / 2, 1440), "Saturn in a small telescope (drawn by code)", 30, (210, 215, 230), w="Bold", stroke=3)
        return
    if mode == "zoom":
        q = easeio(bp * 1.05); s0, s1 = 440 / 136775.0, RG_Z; s = s0 * (s1 / s0) ** q
        gy = lerp(900 - RG_MID * s0, RG_GY, q)
        _ringlayer37(img, s, W / 2, gy + RG_MID * s, t=t, grain=q > 0.7)
        gp = 4800 * s
        if gp > 24:
            _vbar37(img, 930, gy - gp / 2, gy + gp / 2, acc2, "", lw=5)
        text(img, (W / 2, 1450), f"zoom ×{s / s0:,.0f}", 46, acc, w="Black", stroke=4)
        return
    if mode == "drop":
        y0, y1 = _rgclose(img, th, t)
        q = ease(bp * 1.4); my = lerp(-420, RG_GY, q)
        _moon37(img, W / 2 - 70, my)
        _vbar37(img, 930, y0, y1, acc2, "", lw=6); text(img, (930, y0 - 40), "4,800 km", 40, acc2, w="Black", stroke=4, anchor="rm")
        if q > 0.98:
            a2 = ease((bp - 0.75) * 5); r = 3474.8 / 2 * RG_Z
            if a2 > 0:
                _vbar37(img, 120, RG_GY - r, RG_GY + r, (240, 240, 250), "", lw=5)
                text(img, (150, RG_GY - r - 34), "Moon 3,475 km", 34, (240, 240, 250), w="ExtraBold", stroke=4, anchor="lm", a=a2)
                text(img, (W / 2 - 70, y1 - 40), "1,325 km to spare", 42, acc, w="Black", stroke=4, a=a2)
        return
    if mode == "ceres":
        y0, y1 = _rgclose(img, th, t); r = 3474.8 / 2 * RG_Z; rc = RG_CERES / 2 * RG_Z
        q = easeio(bp * 1.6); my = lerp(RG_GY, y0 + r, q)
        _moon37(img, W / 2 - 70, my)
        q2 = ease((bp - 0.35) * 2.2); cyc = lerp(-200, y0 + 2 * r + rc, q2)
        R.paste_c(img, R.radial(int(rc * 3), [(0, (255, 220, 170, 60)), (1, (255, 220, 170, 0))]), W / 2 - 70, cyc)
        R.paste_c(img, R.planet_sprite(int(rc), (150, 138, 122), light=(-0.7, -0.5)), W / 2 - 70, cyc)
        if q2 > 0.95:
            a2 = ease((bp - 0.8) * 6)
            text(img, (W / 2 + 60, cyc), "CERES 940 km", 36, acc, w="ExtraBold", stroke=4, anchor="lm", a=a2)
            _vbar37(img, 930, y0 + 2 * r + 2 * rc, y1, acc2, "", lw=5)
            text(img, (900, y1 + 44), "386 km left", 38, acc2, w="Black", stroke=4, anchor="rm", a=a2)
        return
    if mode == "mimas":
        s = 470 / RG_MIMAS; cx, cy = W / 2, 930
        _ringlayer37(img, s, cx, cy)
        d = ImageDraw.Draw(img); rm = RG_MIMAS * s
        for k in range(0, 360, 6): d.arc([cx - rm, cy - rm, cx + rm, cy + rm], k, k + 3, fill=(170, 180, 210), width=3)
        w0 = 2 * math.pi / 5.0; am = -math.pi / 2 + w0 * t; ap = -math.pi / 2 + 2 * w0 * t
        mx, my = cx + rm * math.cos(am), cy + rm * math.sin(am)
        rp = RG_GAP0 * s; px, py = cx + rp * math.cos(ap), cy + rp * math.sin(ap)
        al = (1 + math.cos(ap - am)) / 2
        if al > 0.9:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).line([(px, py), (mx, my)], fill=acc2 + (int(255 * (al - 0.9) * 10),), width=6); img.alpha_composite(lay)
        R.paste_c(img, R.planet_sprite(14, (200, 200, 205)), mx, my)
        R.paste_c(img, R.radial(40, [(0, (255, 255, 255, 255)), (0.3, acc2 + (200,)), (1, acc2 + (0,))]), px, py)
        text(img, (mx + 26 * (1 if mx < W / 2 + 200 else -1), my - 30), "Mimas", 34, (235, 235, 245), w="ExtraBold", stroke=4, anchor="lm" if mx < W / 2 + 200 else "rm")
        lm = w0 * t / (2 * math.pi)
        text(img, (W / 2, 1450), f"Mimas: {lm:.1f} laps   ·   gap edge: {2 * lm:.1f} laps", 40, acc, w="Black", stroke=4)
        text(img, (W / 2, 1505), "Mimas enlarged; orbits to scale", 28, (210, 215, 230), w="Bold", stroke=3)
        return

# ---------------- scale38: "moonplanet" (Ganymede is wider than Mercury; Mercury is 2.2× heavier) ----------------
# NASA: Ganymede 5,268 km, Titan 5,150 km, Mercury 4,879 km, Callisto 4,821 km; NSSDC masses 1.4819e23 vs 3.3011e23 kg; densities 1.94 vs
# 5.43 g/cm³; Mercury's core radius ~2,020 km (~85% of its radius). vis.mode = hook (Ganymede disk with Mercury's dashed outline inside) |
# row (4 disks bottom-aligned at one scale + line at Mercury's top; vis.reveal = how many shown) | weigh (beam balance tipping to Mercury,
# counter to 2.2×) | cut (half cutaways: Mercury iron core 85% / Ganymede ice + ocean + rock + iron, layer sizes illustrative) | tail.
MP_C = (W / 2, 860); MP_K = 400 / 2634.0  # px per km in the hook (Ganymede radius = 400 px)
MP_BODIES = [("GANYMEDE", 5268, (150, 140, 128)), ("TITAN", 5150, (215, 165, 80)), ("MERCURY", 4879, (165, 155, 150)), ("CALLISTO", 4821, (110, 100, 92))]
_mp = {}
def _ganytex(r):
    key = ("g", int(r))
    if key in _mp: return _mp[key]
    spr = R.planet_sprite(int(r), (150, 140, 128), light=(-0.8, -0.35)).copy()
    lay = Image.new("RGBA", spr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rg = random.Random(38); c = spr.width / 2
    for _ in range(26):  # dark ancient terrain + bright grooved bands (stylized)
        ang = rg.uniform(0, 6.28); rr = rg.uniform(0, 0.8) * r; x, y = c + rr * math.cos(ang), c + rr * math.sin(ang); s = rg.uniform(0.12, 0.35) * r
        d.ellipse([x - s, y - s * 0.7, x + s, y + s * 0.7], fill=(60, 50, 45, 70) if rg.random() < 0.6 else (235, 230, 220, 55))
    for _ in range(40):
        ang = rg.uniform(0, 6.28); rr = rg.uniform(0, 0.9) * r; x, y = c + rr * math.cos(ang), c + rr * math.sin(ang); s = rg.uniform(2, 0.05 * r)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(245, 245, 240, 120))
    lay = lay.filter(ImageFilter.GaussianBlur(max(1, r / 60)))
    m = Image.new("L", spr.size, 0); ImageDraw.Draw(m).ellipse([c - r, c - r, c + r, c + r], fill=255)
    lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m))))
    spr.alpha_composite(lay); _mp[key] = spr; return spr
def _mpbody(img, name, cx, cy, r, a=1.0):
    if name == "GANYMEDE": R.paste_c(img, _ganytex(r), cx, cy, a); return
    col = dict((n, c) for n, _, c in MP_BODIES)[name]
    R.paste_c(img, R.planet_sprite(int(r), col, light=(-0.8, -0.35)), cx, cy, a)
def _dashcircle(img, cx, cy, r, col, w=5, seg=4, q=1.0):
    d = ImageDraw.Draw(img)
    for k in range(0, int(360 * q), seg * 2): d.arc([cx - r, cy - r, cx + r, cy + r], k, k + seg, fill=col, width=w)
def _hook38(img, th, t):
    cx, cy = MP_C; _mpbody(img, "GANYMEDE", cx, cy, 400)
    rm = 4879 / 2 * MP_K; _dashcircle(img, cx, cy, rm, tuple(th["accent2"]), w=6)
    text(img, (cx, cy + rm - 60), "MERCURY", 44, tuple(th["accent2"]), w="Black", stroke=5)
    text(img, (cx, cy - 330), "a moon", 40, (255, 255, 255), w="ExtraBold", stroke=4)
    text(img, (cx, cy + 470), "GANYMEDE · Jupiter's moon", 40, (255, 255, 255), w="Black", stroke=4)
def moonplanet_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook38(img, th, t); return
    if mode == "row":
        k = 225 / 5268.0; base = 1150; xs = [160, 400, 660, 910]; rv = v.get("reveal", 4)
        topm = base - 4879 * k
        for i, (n, km, c) in enumerate(MP_BODIES):
            q = ease((t - 0.25 - 0.35 * i) / 0.5) if i >= v.get("from", 0) else 1.0
            if i >= rv: q = 0
            r = km / 2 * k
            if q <= 0: continue
            _mpbody(img, n, xs[i], base - r - (1 - q) * 60, r, q)
            text(img, (xs[i], base + 50), n, 34, (255, 255, 255) if n != "MERCURY" else acc2, w="Black", stroke=4, a=q)
            text(img, (xs[i], base + 95), f"{km:,} km", 34, acc if n != "MERCURY" else acc2, w="ExtraBold", stroke=4, a=q)
        if v.get("line"):
            ql = ease((t - 0.3) / 0.8); d = ImageDraw.Draw(img)
            for x in range(40, int(lerp(40, W - 40, ql)), 26): d.line([(x, topm), (x + 14, topm)], fill=acc2, width=4)
            text(img, (W / 2, topm - 50), "taller than this line = wider than Mercury", 34, acc2, w="ExtraBold", stroke=4, a=ql)
            if rv >= 4 and v.get("miss"):
                a2 = ease((t - 1.6) / 0.5)
                text(img, (xs[3], base + 145), "58 km short", 32, (255, 120, 120), w="Black", stroke=4, a=a2)
        return
    if mode == "weigh":
        cx, py = W / 2, 760; q = easeio(bp * 1.3); ang = math.radians(-14 * q)  # left side (Mercury) goes down
        L = 380; d = ImageDraw.Draw(img)
        d.polygon([(cx, py), (cx - 70, 1230), (cx + 70, 1230)], fill=(70, 78, 98)); d.rectangle([cx - 200, 1230, cx + 200, 1255], fill=(90, 98, 120))
        lx, ly = cx - L * math.cos(ang), py + L * math.sin(-ang); rx, ry = cx + L * math.cos(ang), py - L * math.sin(-ang)
        d.line([(lx, ly), (rx, ry)], fill=(200, 205, 220), width=14); d.ellipse([cx - 16, py - 16, cx + 16, py + 16], fill=(230, 230, 240))
        for (x, y, n) in ((lx, ly, "MERCURY"), (rx, ry, "GANYMEDE")):
            d.line([(x, y), (x - 110, y + 170)], fill=(170, 175, 190), width=4); d.line([(x, y), (x + 110, y + 170)], fill=(170, 175, 190), width=4)
            d.arc([x - 140, y + 110, x + 140, y + 230], 0, 180, fill=(200, 205, 220), width=10)
            r = (4879 if n == "MERCURY" else 5268) / 2 * (130 / 2634.0)
            _mpbody(img, n, x, y + 168 - r, r)
            text(img, (x, y + 270), n, 36, acc2 if n == "MERCURY" else (255, 255, 255), w="Black", stroke=4)
        cnt = lerp(1.0, 2.23, q)
        text(img, (W / 2, 1360), f"Mercury = {cnt:.1f}× the mass", 56, acc, w="Black", stroke=4)
        text(img, (W / 2, 1430), "330 vs 148 billion trillion kg", 32, (225, 228, 240), w="Bold", stroke=3, a=ease((bp - 0.6) * 4))
        return
    if mode == "cut":
        r1, r2 = 4879 / 5268 * 215, 215; d = ImageDraw.Draw(img); q = easeio(bp * 1.4)
        def half(cx, y0, r, layers, name, dens, c_name):
            # left half = surface, right half = cutaway (layers as fractions of radius, outermost first)
            _mpbody(img, name, cx, y0, r)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            for fr, col, lab in layers:
                rr = r * fr * lerp(0.3, 1.0, q) if fr < 1 else r
                dl.pieslice([cx - rr, y0 - rr, cx + rr, y0 + rr], -90, 90, fill=col + (255,))
            img.alpha_composite(lay)
            text(img, (600, y0 - r + 20), name, 50, c_name, w="Black", stroke=4, anchor="lm")
            text(img, (600, y0 - r + 78), dens, 34, (235, 235, 245), w="ExtraBold", stroke=4, anchor="lm")
            for k2, (fr, col, lab) in enumerate(layers):
                text(img, (600, y0 - r + 140 + k2 * 44), "■ " + lab, 32, col, w="ExtraBold", stroke=4, anchor="lm", a=ease((bp - 0.3 - 0.08 * k2) * 4))
        half(330, 640, r1, [(1.0, (150, 135, 120), "rock crust"), (0.85, (235, 150, 70), "iron core, 85% of width")], "MERCURY", "5.43 g/cm³", acc2)
        half(330, 1150, r2, [(1.0, (215, 230, 245), "ice shell"), (0.88, (70, 140, 230), "salty ocean"), (0.72, (190, 200, 215), "deep ice"),
                      (0.55, (140, 110, 90), "rock"), (0.25, (235, 150, 70), "iron core")], "GANYMEDE", "1.94 g/cm³", (255, 255, 255))
        text(img, (W / 2, 1440), "cutaways simplified", 28, (200, 205, 220), w="Bold", stroke=3)
        return

# ---------------- scale39: "trappist" (all 7 TRAPPIST-1 planets inside Mercury's orbit) ----------------
# Agol et al. 2021 (PSJ): a = 0.01154 … 0.06189 AU, P = 1.511 … 18.773 d, radii in Earths; star radius 0.1192 Suns (82,900 km = 1.19 Jupiters).
# Mercury a = 0.3871 AU (NASA) = 6.25 × planet h. vis.mode = hook (Mercury's dashed orbit r = TP_R + the whole system as a tiny glowing
# disk in the center) | zoom (log zoom 1× -> 6.25×, planets orbiting with real period ratios, Mercury's orbit growing off-screen) |
# years (zoomed system + per-planet year labels + day counter) | star (TRAPPIST-1 vs Jupiter vs the Sun's edge, same scale) |
# sky (view from planet b: rocky horizon, red-lit sky, planet c at its closest = 1.26°, next to a ghost full Moon 0.52°) | tail.
TP_C = (W / 2, 860); TP_R = 440.0
TP_A = [("b", .01154, 1.511), ("c", .01580, 2.422), ("d", .02227, 4.049), ("e", .02925, 6.101), ("f", .03849, 9.207), ("g", .04683, 12.352), ("h", .06189, 18.773)]
TP_COL = [(235, 150, 110), (215, 170, 130), (160, 190, 220), (120, 180, 255), (140, 210, 200), (200, 200, 230), (190, 170, 210)]
TP_DAY = 1.6  # seconds of screen time per day (sped up)
def _tp_sys(img, s, t, a=1.0, labels=False, trails=True, dot=7):
    cx, cy = TP_C; d = ImageDraw.Draw(img); rs = 0.1192 * 695700 / 1.496e8 * s
    R.paste_c(img, R.radial(int(max(18, rs * 8)), [(0, (255, 140, 90, 200)), (0.4, (255, 90, 50, 60)), (1, (255, 60, 30, 0))]), cx, cy, a)
    d.ellipse([cx - max(3, rs), cy - max(3, rs), cx + max(3, rs), cy + max(3, rs)], fill=(255, 160, 110))
    for i, (n, au, P) in enumerate(TP_A):
        r = au * s
        if trails and r > 8: d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=tuple(int(c * 0.55) for c in TP_COL[i]), width=2)
        ang = -math.pi / 2 + 2 * math.pi * (t / TP_DAY) / P + i * 0.9
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        if r > 4: d.ellipse([x - dot, y - dot, x + dot, y + dot], fill=TP_COL[i])
        if labels and r > 40: text(img, (x + 18, y - 18), n, 30, TP_COL[i], w="Black", stroke=4, anchor="lm", a=a)
def _tp_merc(img, s, th, a=1.0, lab=True):
    r = 0.3871 * s; cx, cy = TP_C
    if r < W * 1.6: _dashcircle(img, cx, cy, r, tuple(th["accent2"]), w=6, seg=3)
    if lab and r < 560: text(img, (cx, cy - r - 36), "MERCURY'S ORBIT (around our Sun)", 34, tuple(th["accent2"]), w="Black", stroke=4, a=a)
def _hook39(img, th, t):
    s = TP_R / 0.3871; _tp_merc(img, s, th); _tp_sys(img, s, t, dot=4)
    d = ImageDraw.Draw(img); r = 0.06189 * s; cx, cy = TP_C
    d.line([(cx + r * 0.7, cy + r * 0.7), (cx + 230, cy + 260)], fill=tuple(th["accent"]), width=4)
    text(img, (cx + 240, cy + 300), "all 7 planets", 40, tuple(th["accent"]), w="Black", stroke=4)
def trappist_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook39(img, th, t); return
    if mode in ("zoom", "years"):
        q = easeio(bp * 1.2) if mode == "zoom" else 1.0
        s = (TP_R / 0.3871) * (0.3871 / 0.06189) ** q
        _tp_merc(img, s, th, lab=q < 0.6); _tp_sys(img, s, t, labels=q > 0.8, dot=int(lerp(4, 12, q)))
        if mode == "zoom": text(img, (W / 2, 1420), f"zoom ×{(0.3871 / 0.06189) ** q:.1f}", 46, acc, w="Black", stroke=4)
        else:
            dd = ImageDraw.Draw(img); y = 1330
            for i, (n, au, P) in enumerate(TP_A):
                x = 110 + i * 143; dd.text((x, y), n, font=F(36, "Black"), fill=TP_COL[i], anchor="mm")
                dd.text((x, y + 48), f"{P:.1f} d", font=F(28, "ExtraBold"), fill=(235, 235, 245), anchor="mm")
            text(img, (W / 2, 1450), f"day {t / TP_DAY:4.1f}   ·   1 year = 1.5 to 18.8 days", 38, acc, w="Black", stroke=4)
        return
    if mode == "star":
        k = 300 / 82927.0; base = 1240; d = ImageDraw.Draw(img)
        sun_r = 695700 * k / 2; scx = W / 2
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(12): dl.ellipse([scx - sun_r - 30 + i * 3, 1290 + i * 3, scx + sun_r + 30 - i * 3, 1290 + 2 * sun_r], fill=(255, 170, 60, 10))
        dl.ellipse([scx - sun_r, 1320, scx + sun_r, 1320 + 2 * sun_r], fill=(255, 190, 80, 150))
        img.alpha_composite(lay)
        text(img, (W / 2, 1500), "the edge of our Sun, same scale", 30, (255, 210, 120), w="ExtraBold", stroke=3, a=ease((bp - 0.5) * 4))
        q = ease((t - 0.2) / 0.6)
        rs, rj = 82927 * k / 2, 69911 * k / 2  # radius in px (k maps the star's radius to 300 px; halved to fit both)
        R.paste_c(img, R.radial(int(rs * 2.4), [(0, (255, 120, 80, 120)), (1, (255, 60, 30, 0))]), 330, 820, q)
        R.paste_c(img, R.planet_sprite(int(rs), (230, 90, 60), light=(-0.3, -0.2)), 330, 820, q)
        R.paste_c(img, R.planet_sprite(int(rj), (215, 175, 135), light=(-0.8, -0.35)), 790, 820, q)
        text(img, (330, 820 + rs + 50), "TRAPPIST-1", 40, acc, w="Black", stroke=4, a=q); text(img, (330, 820 + rs + 98), "82,900 km radius", 30, (235, 235, 245), w="ExtraBold", stroke=3, a=q)
        text(img, (790, 820 + rs + 50), "JUPITER", 40, (255, 255, 255), w="Black", stroke=4, a=q); text(img, (790, 820 + rs + 98), "69,900 km radius", 30, (235, 235, 245), w="ExtraBold", stroke=3, a=q)
        return
    if mode == "sky":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for y in range(380, 1300, 6):
            u = (y - 380) / 920; d.rectangle([0, y, W, y + 6], fill=(int(lerp(20, 120, u ** 2)), int(lerp(8, 40, u ** 2)), int(lerp(30, 40, u)), 235))
        img.alpha_composite(lay)
        px_per_deg = 260.0; cx, cy = 600, 720
        rc = 1.26 / 2 * px_per_deg; rm = 0.518 / 2 * px_per_deg; q = ease((t - 0.3) / 0.8)
        R.paste_c(img, R.planet_sprite(int(rc), (215, 170, 130), light=(0.9, 0.2)), cx, cy - (1 - q) * 80, q)
        _dashcircle(img, 260, 760, rm, (235, 235, 245), w=4, seg=5)
        text(img, (260, 760 + rm + 40), "our full Moon", 30, (235, 235, 245), w="ExtraBold", stroke=3)
        text(img, (cx, cy + rc + 44), "planet c from planet b", 34, acc, w="Black", stroke=4, a=q)
        text(img, (cx, cy + rc + 92), "1.26° vs 0.52°", 32, (255, 255, 255), w="ExtraBold", stroke=3, a=q)
        g = Image.new("RGBA", img.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(g); rg = random.Random(39)
        pts = [(0, 1300)] + [(x, 1180 + 40 * math.sin(x / 90) + rg.uniform(-14, 14)) for x in range(0, W + 40, 40)] + [(W, 1300)]
        dg.polygon(pts + [(W, 1500), (0, 1500)], fill=(40, 22, 26, 255)); img.alpha_composite(g)
        text(img, (W / 2, 1420), "at closest approach · illustration", 28, (215, 210, 220), w="Bold", stroke=3)
        return

# ---------------- scale40: "shadow" (Earth's umbra is a 1.38 million km cone; the Moon fits inside it 2.6 times) ----------------
# Own geometry: umbra length L = R_earth × d / (R_sun − R_earth) = 6,371 × 149.6 M / (696,000 − 6,371) = 1.38 million km (1.36–1.41 over the
# year); width at the Moon's mean distance 2 × 6,371 × (1 − 384,400 / L) = 9,200 km = 2.65 Moon diameters; L / 384,400 = 3.6.
# The Moon's own umbra: 1,737.4 × d / (696,000 − 1,737.4) = 374,000 km (368,000–381,000) vs 350,000–400,000 km from the Moon to Earth's
# surface (closest / farthest Moon).
SH_L = 1382050.0; SH_RE, SH_RM = 6371.0, 1737.4
SH_TOP, SH_BOT = 420, 1440
def _sh_sun(img, a=1.0):
    R.paste_c(img, R.radial(1500, [(0, (255, 235, 170, 200)), (0.25, (255, 200, 110, 90)), (1, (255, 160, 60, 0))]), W / 2, SH_TOP - 560, a)
def _sh_cone(img, th, q=1.0, a=1.0, lab=True):
    """vertical cone: Earth at SH_TOP (r = 46 px), apex at SH_BOT; width scale 46/6371 px per km, length scale (SH_BOT-SH_TOP)/L"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); cx = W / 2; er = 46; ky = (SH_BOT - SH_TOP) / SH_L; kx = er / SH_RE
    yap = SH_TOP + (SH_BOT - SH_TOP) * q
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # penumbra (widening), umbra (narrowing)
    pw = lambda y: er + (y - SH_TOP) * 0.05
    d.polygon([(cx - er, SH_TOP), (cx + er, SH_TOP), (cx + pw(yap), yap), (cx - pw(yap), yap)], fill=(120, 60, 40, int(70 * a)))
    yy = min(yap, SH_BOT); wn = er * (1 - (yy - SH_TOP) / (SH_BOT - SH_TOP))
    d.polygon([(cx - er, SH_TOP), (cx + er, SH_TOP), (cx + wn, yy), (cx - wn, yy)], fill=(4, 2, 6, int(245 * a)))
    d.line([(cx - er, SH_TOP), (cx - wn, yy)], fill=acc + (int(200 * a),), width=3); d.line([(cx + er, SH_TOP), (cx + wn, yy)], fill=acc + (int(200 * a),), width=3)
    img.alpha_composite(lay)
    R.paste_c(img, R.earth_sprite(er, light=(0, -1)), cx, SH_TOP, a)
    ym = SH_TOP + 384400 * ky; d = ImageDraw.Draw(img)
    for x in range(60, W - 60, 26): d.line([(x, ym), (x + 13, ym)], fill=acc2, width=3)
    R.paste_c(img, R.moon8(int(SH_RM * kx)), cx + 160, ym, a)
    if lab:
        text(img, (70, ym - 32), "Moon's distance · 384,400 km", 30, acc2, w="ExtraBold", stroke=3, anchor="lm", a=a)
        if q > 0.95:
            text(img, (cx, SH_BOT + 40), "the shadow ends · 1.38 million km", 36, acc, w="Black", stroke=4, anchor="mm", a=a)
            for k2 in (2, 3):
                y2 = SH_TOP + 384400 * k2 * ky; ImageDraw.Draw(img).line([(cx - 120, y2), (cx - 80, y2)], fill=(200, 200, 220), width=3)
                text(img, (cx - 130, y2), f"{k2}× ", 28, (200, 200, 220), w="Bold", stroke=3, anchor="rm", a=a)
        text(img, (W - 40, 1530), "width stretched 10× to be visible", 26, (190, 190, 210), w="Bold", stroke=3, anchor="rm", a=a)
def _sh_hook(img, th, t):
    _sh_sun(img); _sh_cone(img, th, 1.0)
def shadow_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _sh_hook(img, th, t); return
    if mode == "cone":
        _sh_sun(img); _sh_cone(img, th, max(0.05, bp)); return
    if mode == "cross":
        # cross-section of the umbra at the Moon's distance, TO SCALE: 9,200 km wide; Moons slide in one by one
        cx, cy = W / 2, 900; s = 380 / 4600.0
        R.paste_c(img, R.radial(1100, [(0, (150, 60, 40, 120)), (0.62, (120, 50, 35, 60)), (1, (80, 30, 20, 0))]), cx, cy)
        d = ImageDraw.Draw(img); r = 4600 * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(14, 6, 8), outline=acc, width=5)
        mr = SH_RM * s; n = 2.65
        for k2 in range(3):
            q = ease((bp - k2 * 0.25) / 0.3)
            if q <= 0: continue
            x = cx - r + mr + k2 * 2 * mr
            if k2 == 2:  # the leftover 0.65 of a Moon: dashed ghost
                for g in range(0, 360, 12): d.arc([x - mr, cy - mr, x + mr, cy + mr], g, g + 6, fill=(220, 200, 190), width=3)
                continue
            m = R.moon8(int(mr)).copy(); arr = np.asarray(m, np.float32).copy(); arr[..., 0] *= 1.0; arr[..., 1] *= 0.55; arr[..., 2] *= 0.38
            R.paste_c(img, Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA"), lerp(W + 200, x, q), cy, 1.0)
            d = ImageDraw.Draw(img)
        y = cy + r + 70; d.line([(cx - r, y), (cx + r, y)], fill=acc, width=5)
        for xx in (cx - r, cx + r): d.line([(xx, y - 16), (xx, y + 16)], fill=acc, width=5)
        text(img, (cx, y + 56), "9,200 km wide", 50, acc, w="Black", stroke=4)
        text(img, (cx, cy - r - 50), "Earth's shadow, where the Moon crosses it", 32, (240, 235, 235), w="ExtraBold", stroke=3)
        text(img, (cx, y + 120), "to scale · copper = a total lunar eclipse", 28, (200, 195, 210), w="Bold", stroke=3)
        return
    if mode == "moonshadow":
        # the Moon's own cone against the band where Earth's surface sits during a month
        cx = W / 2; top = 380; ky = 1000 / 420000.0; mr = 40; kx = mr / SH_RM
        L = 374400.0; yap = top + L * ky * max(0.05, bp)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        y0b, y1b = top + 350100 * ky, top + 400300 * ky
        d.rectangle([60, y0b, W - 60, y1b], fill=acc2 + (50,))
        wn = mr * (1 - min(yap - top, L * ky) / (L * ky))
        d.polygon([(cx - mr, top), (cx + mr, top), (cx + wn, yap), (cx - wn, yap)], fill=(4, 2, 6, 245))
        d.line([(cx - mr, top), (cx - wn, yap)], fill=acc + (220,), width=3); d.line([(cx + mr, top), (cx + wn, yap)], fill=acc + (220,), width=3)
        img.alpha_composite(lay); _sh_sun(img, 0.8)
        R.paste_c(img, R.moon8(mr), cx, top)
        d = ImageDraw.Draw(img)
        for yy, lab in ((y0b, "Earth's surface · Moon closest"), (y1b, "Earth's surface · Moon farthest")):
            for x in range(60, W - 60, 26): d.line([(x, yy), (x + 13, yy)], fill=acc2, width=3)
            text(img, (70, yy + (-30 if yy == y0b else 32)), lab, 28, acc2, w="ExtraBold", stroke=3, anchor="lm")
        if bp > 0.95: text(img, (cx, y1b + 80), "the Moon's shadow ends · 374,000 km", 32, acc, w="Black", stroke=4, anchor="mm")
        text(img, (W - 40, 1500), "width stretched to be visible", 26, (190, 190, 210), w="Bold", stroke=3, anchor="rm")
        return

# ---------------- scale41: "jets" (Porphyrion: black-hole jets 23 million light-years long = 140 Milky Ways back to back) ----------------
# Caltech / Oei et al., Nature (2024): ~23 million ly (7 Mpc), "140 Milky Way galaxies back to back"; light left when the universe was
# ~6.3 billion years old. Andromeda 2.5 million ly away (NASA) -> 23 / 2.5 = 9.2 gaps. Earth formed 4.54 billion years ago (USGS)
# -> universe age 9.26 billion years. Vertical jets: y JT_Y0 -> JT_Y1 = 23 Mly; one Milky Way = (JT_Y1 - JT_Y0) / 140 px.
JT_C = (430, 915); JT_Y0, JT_Y1 = 380, 1450; JT_MW = (JT_Y1 - JT_Y0) / 140.0; JT_SX = 640  # x of the Milky Way strip
_jt = {}
def _jetlayer():
    if "L" in _jt: return _jt["L"]
    h, w = H, W; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cx, cy = JT_C
    rng = np.random.default_rng(41); acc = np.zeros((h, w), np.float32)
    for o in range(5):
        n = 6 * 2 ** o; lo = Image.fromarray((rng.random((n, n * 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.7 ** o)
    half = (JT_Y1 - JT_Y0) / 2; u = np.abs(yy - cy) / half  # 0 at core, 1 at the tips
    wob = 14 * np.sin((yy - cy) / 90.0) * u
    beam = np.exp(-((xx - cx - wob) / (3 + 10 * u)) ** 2) * (0.55 + 0.45 * (1 - u)) * (u < 0.93)
    lobe = np.zeros_like(beam)
    for sgn in (-1, 1):
        ly = cy + sgn * half * 0.9
        lobe += np.exp(-(((xx - cx - 14 * sgn) / 85) ** 2 + ((yy - ly) / 70) ** 2)) * (1.0 + 1.6 * acc)
    halo = np.exp(-((xx - cx) / 60) ** 2) * (u < 1.0) * 0.18 * (1 + acc)
    I = np.clip(beam + np.clip(lobe, 0, None) * 0.9 + halo, 0, 1.2)
    c_lo = np.array((210, 60, 200), np.float32); c_hi = np.array((170, 245, 255), np.float32)
    rgb = c_lo * (1 - np.clip(I, 0, 1)[..., None]) + c_hi * np.clip(I, 0, 1)[..., None]
    al = np.clip(I * 255 * 1.2, 0, 255)
    im = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(2))
    _jt["L"] = im; return im
def _jets(img, z=1.0, zc=(JT_SX, JT_C[1]), a=1.0):
    L = _jetlayer()
    if z <= 1.001: lay = L
    else:
        x0 = zc[0] - zc[0] / z; y0 = zc[1] - zc[1] / z; x1 = x0 + W / z; y1 = y0 + H / z
        lay = L.crop((int(x0), int(y0), int(math.ceil(x1)), int(math.ceil(y1)))).resize((W, H), Image.BILINEAR)
    if a < 1: lay = lay.copy(); lay.putalpha(lay.getchannel("A").point(lambda q: int(q * a)))
    img.alpha_composite(lay)
    hx = zc[0] + (JT_C[0] - zc[0]) * z; hy = zc[1] + (JT_C[1] - zc[1]) * z
    if -200 < hx < W + 200: R.paste_c(img, R.radial(max(8, int(40 * min(z, 4))), [(0, (255, 250, 230, 255)), (0.3, (255, 220, 160, 160)), (1, (255, 200, 120, 0))]), hx, hy, a)
def _mwstrip(img, z=1.0, zc=(JT_SX, JT_C[1]), n=140, a=1.0, label=True):
    """n Milky Ways back to back along the jets (spacing = their size)"""
    s = JT_MW * z; d = ImageDraw.Draw(img); spr = None
    if s > 18: spr = R.galaxy_sprite().resize((int(s * 1.05), int(s * 1.05)), Image.LANCZOS)
    for k in range(n):
        y = JT_Y0 + (k + 0.5) * JT_MW; yy = zc[1] + (y - zc[1]) * z; xx = zc[0] + (JT_SX - zc[0]) * z
        if yy < -s or yy > H + s: continue
        if spr is not None: R.paste_c(img, spr, xx, yy, a)
        else:
            r = max(2.6, s * 0.5); d.ellipse([xx - r, yy - r * 0.55, xx + r, yy + r * 0.55], fill=(255, 225, 180) if k % 2 == 0 else (180, 200, 255))
    if label and z <= 1.001:
        d.line([(JT_SX + 28, JT_Y0), (JT_SX + 40, JT_Y0), (JT_SX + 40, JT_Y1), (JT_SX + 28, JT_Y1)], fill=(255, 225, 180), width=4)
        text(img, (JT_SX + 60, (JT_Y0 + JT_Y1) / 2 - 30), "140", 70, (255, 225, 180), w="Black", stroke=4, anchor="lm", a=a)
        text(img, (JT_SX + 60, (JT_Y0 + JT_Y1) / 2 + 30), "Milky Ways", 38, (255, 225, 180), w="ExtraBold", stroke=3, anchor="lm", a=a)
def _hook41(img, th, t):
    _jets(img); _mwstrip(img)
    text(img, (JT_C[0] - 60, JT_Y0 + 20), "jet", 32, (230, 150, 230), w="ExtraBold", stroke=3, anchor="rm")
    text(img, (JT_C[0] - 60, JT_Y1 - 20), "jet", 32, (230, 150, 230), w="ExtraBold", stroke=3, anchor="rm")
def jets_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook41(img, th, t); return
    if mode == "zoom":
        zmax = 560 / JT_MW; z = zmax ** (1 - bp)
        _jets(img, z, a=min(1.0, 0.3 + bp)); _mwstrip(img, z, label=bp > 0.99)
        nvis = min(140, max(1, int(H / (JT_MW * z)))) if bp < 0.99 else 140
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 1440, 520, 1550], 24, fill=(0, 0, 0, 200)); img.alpha_composite(lay)
        text(img, (290, 1495), f"{nvis:,} Milky Way{'s' if nvis > 1 else ''}", 50, acc2, w="Black", stroke=3)
        if bp < 0.25: text(img, (JT_SX, 1300), "our galaxy", 40, (255, 235, 200), w="ExtraBold", stroke=3, a=1 - bp * 4)
        return
    if mode == "andromeda":
        _jets(img, a=0.85); _mwstrip(img, label=False, a=0.6)
        gap = 2.5 / 23.0 * (JT_Y1 - JT_Y0); n = 9.2; x = 250; d = ImageDraw.Draw(img)
        shown = n * min(1.0, bp * 1.15)
        for k in range(int(math.ceil(shown))):
            f = min(1.0, shown - k); y0 = JT_Y0 + k * gap; y1 = y0 + gap * f
            col = acc if k % 2 == 0 else acc2
            d.line([(x, y0 + 3), (x, y1 - 3)], fill=col, width=10)
            d.ellipse([x - 9, y0 - 6, x + 9, y0 + 6], fill=(255, 230, 190))
            if f >= 1: d.ellipse([x - 9, y1 - 6, x + 9, y1 + 6], fill=(190, 210, 255))
        text(img, (x - 30, JT_Y0 + gap / 2 - 18), "Milky Way", 26, (255, 230, 190), w="ExtraBold", stroke=3, anchor="rm")
        text(img, (x - 30, JT_Y0 + gap / 2 + 16), "to Andromeda", 26, (190, 210, 255), w="ExtraBold", stroke=3, anchor="rm")
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 1440, 600, 1550], 24, fill=(0, 0, 0, 200)); img.alpha_composite(lay)
        text(img, (330, 1495), f"{shown:.1f} × 2.5 million ly", 46, acc, w="Black", stroke=3)
        return
    if mode == "light":
        _jets(img, a=0.35); _mwstrip(img, label=False, a=0.3)
        x0, x1, y = 110, W - 110, 900
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([50, 640, W - 50, 1200], 30, fill=(4, 6, 18, 225), outline=acc2 + (150,), width=3); img.alpha_composite(lay)
        d = ImageDraw.Draw(img); X = lambda g: x0 + (x1 - x0) * g / 13.8
        d.line([(x0, y), (x1, y)], fill=(200, 205, 225), width=6)
        text(img, (W / 2, 700), "age of the universe (billion years)", 32, (210, 215, 235), w="Bold", stroke=3)
        for g, lab in ((0, "Big Bang"), (13.8, "today")):
            d.line([(X(g), y - 18), (X(g), y + 18)], fill=(200, 205, 225), width=5); text(img, (X(g), y + 50), lab, 30, (220, 225, 240), w="ExtraBold", stroke=3)
        g0 = 6.3; d.line([(X(g0), y - 26), (X(g0), y + 26)], fill=acc, width=6)
        text(img, (X(g0), y - 70), "6.3", 52, acc, w="Black", stroke=3); text(img, (X(g0), y + 56), "the light leaves", 30, acc, w="ExtraBold", stroke=3)
        ge = 13.8 - 4.54; q = ease((bp - 0.45) / 0.2)
        if q > 0:
            d.line([(X(ge), y - 22), (X(ge), y + 22)], fill=(110, 200, 255), width=5)
            text(img, (X(ge), y - 66), "9.3", 44, (110, 200, 255), w="Black", stroke=3, a=q); text(img, (X(ge), y + 100), "Earth forms", 30, (110, 200, 255), w="ExtraBold", stroke=3, a=q)
        g = g0 + (13.8 - g0) * min(1.0, bp * 1.05)
        d.line([(X(g0), y), (X(g), y)], fill=acc, width=8)
        R.paste_c(img, R.radial(60, [(0, (255, 255, 230, 255)), (1, (255, 220, 120, 0))]), X(g), y)
        text(img, (W / 2, 1120), f"light travelling: {g - g0:.1f} billion years", 40, (255, 255, 255), w="Black", stroke=3)
        return

# ---------------- scale42: "core" (Mars fits inside Earth's core; Pluto fits inside the inner core; the Moon doesn't) ----------------
# NASA fact sheet: Earth mean radius 6,371 km, core radius 3,485 km; Mars mean radius 3,389.5 km (95 km to spare). USGS / NASA: inner
# core radius ~1,220 km; Pluto radius 1,188.3 km (NASA, New Horizons) -> ~32 km to spare; Moon radius 1,737.4 km (does not fit).
CO_C = (W / 2, 900); CO_R = 440.0; CO_K = CO_R / 6371.0
_co = {}
def _slice42(z=1.0):
    key = round(z, 2)
    if key in _co: return _co[key]
    if len(_co) > 40: _co.clear()
    s = int(min(2 * CO_R * z + 20, 2400)); half = s / 2
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); r = np.hypot(xx - half, yy - half) / (CO_K * z)  # km
    rng = np.random.default_rng(42); n = Image.fromarray((rng.random((64, 64)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
    nz = np.asarray(n, np.float32) / 255 - 0.5
    rgb = np.zeros((s, s, 3), np.float32)
    def band(mask, c0, c1, r0, r1):
        u = np.clip((r - r0) / (r1 - r0), 0, 1)[..., None]
        col = np.array(c0, np.float32) * (1 - u) + np.array(c1, np.float32) * u
        rgb[mask] = (col * (1 + 0.12 * nz[..., None]))[mask]
    band(r <= 1220, (255, 255, 235), (255, 230, 150), 0, 1220)
    band((r > 1220) & (r <= 3485), (255, 190, 70), (230, 110, 30), 1220, 3485)
    band((r > 3485) & (r <= 6340), (200, 70, 35), (120, 45, 30), 3485, 6340)
    band((r > 6340) & (r <= 6371), (70, 110, 90), (60, 90, 140), 6340, 6371)
    al = (np.clip(6371 * CO_K * z - np.hypot(xx - half, yy - half) + 1, 0, 1) * 255)
    im = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA")
    _co[key] = im; return im
def _ring42(img, rkm, col, z=1.0, w=4, dash=False):
    d = ImageDraw.Draw(img); r = rkm * CO_K * z; cx, cy = CO_C
    if dash:
        for g in range(0, 360, 10): d.arc([cx - r, cy - r, cx + r, cy + r], g, g + 5, fill=col, width=w)
    else: d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
def _bars42(img, th, rows, y0=1395, a=1.0):
    """rows = [(label, km, col)]; bars of radius on a common scale"""
    d = ImageDraw.Draw(img); kmax = max(r[1] for r in rows); x0 = 290; wmax = 520
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([40, y0 - 40, W - 40, y0 + 52 * len(rows) - 12], 22, fill=(0, 0, 0, int(190 * a))); img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for i, (lab, km, col) in enumerate(rows):
        y = y0 + i * 52; wpx = wmax * km / kmax
        d.rounded_rectangle([x0, y - 16, x0 + wpx, y + 16], 8, fill=col)
        text(img, (x0 - 16, y), lab, 30, (235, 235, 245), w="ExtraBold", stroke=3, anchor="rm", a=a)
        text(img, (x0 + wpx + 12, y), f"{km:,} km", 28, col, w="Black", stroke=3, anchor="lm", a=a)
def _mars42(r): return R.planet_sprite(int(r), (196, 92, 58), light=(-0.25, -0.2))
def _hook42(img, th, t):
    R.paste_c(img, _slice42(), *CO_C)
    R.paste_c(img, _mars42(3389.5 * CO_K), *CO_C)
    _ring42(img, 3485, (255, 210, 120), w=3)
    text(img, (CO_C[0], CO_C[1] - 3485 * CO_K - 32), "Earth's core", 32, (255, 220, 150), w="ExtraBold", stroke=3)
    text(img, CO_C, "MARS", 54, (255, 255, 255), w="Black", stroke=4)
def core_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook42(img, th, t); return
    if mode == "peel":
        R.paste_c(img, R.earth_sprite(int(CO_R)), *CO_C)
        rr = CO_R * ease(bp * 1.3); sl = _slice42()
        if rr > 2:
            m = Image.new("L", sl.size, 0); c = sl.width / 2; ImageDraw.Draw(m).ellipse([c - rr, c - rr, c + rr, c + rr], fill=255)
            s2 = sl.copy(); s2.putalpha(Image.fromarray(np.minimum(np.asarray(sl.getchannel("A")), np.asarray(m)))); R.paste_c(img, s2, *CO_C)
        q = ease((bp - 0.75) / 0.2)
        if q > 0:
            d = ImageDraw.Draw(img); r = 3485 * CO_K
            d.line([CO_C, (CO_C[0] + r, CO_C[1])], fill=(255, 255, 255), width=5)
            text(img, (CO_C[0] + r / 2, CO_C[1] - 36), "3,485 km", 44, (255, 255, 255), w="Black", stroke=4, a=q)
            text(img, (CO_C[0], CO_C[1] + 6371 * CO_K - 70), "rock mantle", 30, (255, 200, 180), w="ExtraBold", stroke=3, a=q)
            text(img, (CO_C[0], CO_C[1] + 60), "iron core", 34, (60, 30, 10), w="Black", a=q)
        return
    if mode == "drop":
        R.paste_c(img, _slice42(), *CO_C); _ring42(img, 3485, (255, 210, 120), w=3)
        y = lerp(-300, CO_C[1], ease(bp * 1.6)); R.paste_c(img, _mars42(3389.5 * CO_K), CO_C[0], y)
        q = ease((bp - 0.6) / 0.25)
        if q > 0:
            # magnifier on the right edge: 95 km gap
            ex = CO_C[0] + 3437 * CO_K; ey = CO_C[1]; src = img.crop((int(ex - 22), int(ey - 22), int(ex + 22), int(ey + 22))).resize((300, 300), Image.LANCZOS)
            m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse([0, 0, 299, 299], fill=int(255 * q)); mx, my = 800, 500
            img.paste(src, (mx - 150, my - 150), m); d = ImageDraw.Draw(img)
            d.ellipse([mx - 152, my - 152, mx + 152, my + 152], outline=acc, width=6); d.line([(mx - 60, my + 140), (ex, ey)], fill=acc, width=3)
            text(img, (mx, my + 190), "95 km to spare", 40, acc, w="Black", stroke=4, a=q)
            _bars42(img, th, [("Earth's core", 3485, (255, 170, 60)), ("Mars", 3390, (220, 100, 70))], a=q)
        return
    if mode == "inner":
        z = 1 + 2.4 * ease(bp * 2.2); R.paste_c(img, _slice42(z), *CO_C); _ring42(img, 1220, (255, 255, 255), z=z, w=3)
        q = ease((bp - 0.3) / 0.25)
        if q > 0:
            R.paste_c(img, R.planet_sprite(int(1188.3 * CO_K * z), (205, 180, 150), light=(-0.25, -0.2)), CO_C[0], lerp(-300, CO_C[1], q))
            text(img, (CO_C[0], CO_C[1]), "PLUTO", 46, (255, 255, 255), w="Black", stroke=4, a=ease((bp - 0.5) / 0.1))
        q2 = ease((bp - 0.62) / 0.2)
        if q2 > 0:
            _ring42(img, 1737.4, (255, 90, 90), z=z, w=5, dash=True)
            text(img, (CO_C[0], CO_C[1] - 1737.4 * CO_K * z - 34), "our Moon: too big", 38, (255, 110, 110), w="Black", stroke=4, a=q2)
        text(img, (CO_C[0], CO_C[1] + 1220 * CO_K * z + 40), "solid inner core", 34, (255, 250, 220), w="ExtraBold", stroke=3, a=ease((bp - 0.2) / 0.2))
        if q > 0.5: _bars42(img, th, [("Moon", 1737, (255, 110, 110)), ("inner core", 1220, (255, 240, 190)), ("Pluto", 1188, (205, 180, 150))], y0=1380, a=1.0)
        return

# ---------------- scale43: "disc" (the Milky Way is as thin as a CD: 100,000 ly x ~1,000 ly = 120 mm x 1.2 mm) ----------------
# Disk ~100,000 ly across, ~1,000 ly thick (thin disc; ESA Gaia: ~700 ly thin disc inside a ~3,000 ly thick disc). CD (IEC 60908):
# 120 mm x 1.2 mm, centre hole 15 mm. Sun ~26,000 ly from the centre (NASA) -> 31.2 mm on the CD. Neptune orbit diameter 60.1 AU =
# 9.5e-4 ly -> 1.14 nm on the CD (DNA double helix ~2 nm, NHGRI). Both disks are drawn 900 px wide -> 1,000 ly = 9 px thick.
DC_C = (W / 2, 860); DC_R = 450.0
_dc = {}
def _galface():
    if "g" in _dc: return _dc["g"]
    s = int(2 * DC_R) + 40; h = s / 2; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    dx, dy = xx - h, yy - h; r = np.hypot(dx, dy) / DC_R; th = np.arctan2(dy, dx)
    rng = np.random.default_rng(43); nz = np.zeros((s, s), np.float32)
    for o in range(4):
        n = 8 * 2 ** o; lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
        nz += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.6 ** o)
    arm = np.zeros_like(r)
    for k in range(4):
        ph = th - 4.2 * np.log(np.maximum(r, 0.05)) + k * math.pi / 2
        arm = np.maximum(arm, np.cos(ph) ** 8)
    disk = np.exp(-r / 0.38) * (r < 1.02)
    I = disk * (0.35 + 0.9 * arm) * (1 + 0.6 * nz) + 1.4 * np.exp(-(r / 0.11) ** 2)
    I = np.clip(I, 0, 1.3)
    warm, cool = np.array((255, 225, 175), np.float32), np.array((150, 185, 255), np.float32)
    u = np.clip(r, 0, 1)[..., None]; rgb = warm * (1 - u) + cool * u
    rgb = rgb * np.clip(I, 0, 1)[..., None] + 255 * np.clip(I - 1, 0, 0.3)[..., None]
    al = np.clip(I * 330, 0, 255)
    im = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA")
    rg = random.Random(43); d = ImageDraw.Draw(im)
    for _ in range(1400):
        rr = rg.random() ** 0.6 * DC_R * 0.98; a = rg.uniform(0, 2 * math.pi); x, y = h + rr * math.cos(a), h + rr * math.sin(a)
        c = mix((255, 230, 190), (190, 210, 255), rr / DC_R); d.point((x, y), fill=c + (200,))
    _dc["g"] = im; return im
def _cdface():
    if "c" in _dc: return _dc["c"]
    s = int(2 * DC_R) + 40; h = s / 2; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    dx, dy = xx - h, yy - h; rp = np.hypot(dx, dy); th = np.arctan2(dy, dx)
    hue = (np.sin(2 * th + rp / 90.0) * 0.5 + 0.5)
    base = np.array((205, 210, 220), np.float32)
    rain = np.stack([np.sin(2 * math.pi * (hue + k / 3)) * 0.5 + 0.5 for k in range(3)], -1) * 255
    sheen = (np.cos(2 * (th - 0.7)) ** 6)[..., None]
    rgb = base * (1 - 0.55 * sheen) + rain * 0.55 * sheen
    rin = 7.5 / 60 * DC_R; rclear = 23 / 60 * DC_R
    rgb = np.where((rp < rclear)[..., None], np.array((225, 230, 238), np.float32) * 0.85, rgb)
    al = np.where((rp <= DC_R) & (rp >= rin), 255, 0).astype(np.float32)
    im = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im); d.ellipse([h - DC_R, h - DC_R, h + DC_R, h + DC_R], outline=(240, 240, 250, 255), width=3)
    d.ellipse([h - rclear, h - rclear, h + rclear, h + rclear], outline=(180, 185, 195, 255), width=2)
    d.ellipse([h - rin, h - rin, h + rin, h + rin], outline=(150, 155, 165, 255), width=3)
    _dc["c"] = im; return im
def _disk(img, kind, c, cx, cy, a=1.0):
    spr = _galface() if kind == "gal" else _cdface()
    thick = 9.0; hgt = (2 * DC_R + 40) * c
    if hgt > thick + 1:
        R.paste_c(img, spr.resize((spr.width, max(1, int(hgt))), Image.LANCZOS), cx, cy, a)
    else:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        if kind == "gal":
            for k in range(int(DC_R)):
                u = k / DC_R; al = int(255 * a * (0.25 + 0.75 * math.exp(-u / 0.45))); col = mix((255, 225, 175), (160, 190, 255), u)
                for sx in (-1, 1): d.line([(cx + sx * k, cy - thick / 2), (cx + sx * k, cy + thick / 2)], fill=col + (al,))
            img.alpha_composite(lay)
            R.paste_c(img, R.radial(140, [(0, (255, 240, 210, int(255 * a))), (0.35, (255, 220, 170, int(150 * a))), (1, (255, 210, 150, 0))]), cx, cy)
            return
        d.rounded_rectangle([cx - DC_R, cy - thick / 2, cx + DC_R, cy + thick / 2], 3, fill=(215, 220, 232, int(255 * a)))
        d.rectangle([cx - 7.5 / 60 * DC_R, cy - thick / 2, cx + 7.5 / 60 * DC_R, cy + thick / 2], fill=(0, 0, 0, 0))
        img.alpha_composite(lay)
def _hbar43(img, y, x0, x1, lab, col, a=1.0):
    d = ImageDraw.Draw(img); d.line([(x0, y), (x1, y)], fill=col, width=4)
    for x in (x0, x1): d.line([(x, y - 14), (x, y + 14)], fill=col, width=4)
    text(img, ((x0 + x1) / 2, y + 36), lab, 36, col, w="Black", stroke=3, a=a)
def _hook43(img, th, t):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    _disk(img, "gal", 0.0, W / 2, 640); _disk(img, "cd", 0.0, W / 2, 1120)
    text(img, (W / 2, 560), "THE MILKY WAY, EDGE-ON", 38, acc2, w="Black", stroke=3)
    text(img, (W / 2, 1040), "A CD, EDGE-ON", 38, (230, 235, 245), w="Black", stroke=3)
    text(img, (W / 2, 720), "100,000 light-years × ~1,000", 32, (235, 235, 245), w="ExtraBold", stroke=3)
    text(img, (W / 2, 1200), "120 mm × 1.2 mm", 32, (235, 235, 245), w="ExtraBold", stroke=3)
    text(img, (W / 2, 880), "SAME SHAPE", 96, acc, w="Black", stroke=5)
def disc_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook43(img, th, t); return
    if mode == "face":
        c = 1.0 - easeio((bp - 0.25) / 0.5)
        _disk(img, "gal", c, *DC_C)
        _hbar43(img, DC_C[1] + max(30, DC_R * c + 30), DC_C[0] - DC_R, DC_C[0] + DC_R, "100,000 light-years", (235, 235, 245))
        q = ease((bp - 0.8) / 0.15)
        if q > 0:
            # magnifier on the edge-on disk: thickness 1,000 ly
            mx, my = W / 2 + 250, DC_C[1] - 260; ex = DC_C[0] + 230
            src = img.crop((int(ex - 20), int(DC_C[1] - 20), int(ex + 20), int(DC_C[1] + 20))).resize((280, 280), Image.LANCZOS)
            m = Image.new("L", (280, 280), 0); ImageDraw.Draw(m).ellipse([0, 0, 279, 279], fill=int(255 * q)); img.paste(src, (int(mx - 140), int(my - 140)), m)
            d = ImageDraw.Draw(img); d.ellipse([mx - 142, my - 142, mx + 142, my + 142], outline=acc, width=6); d.line([(mx - 80, my + 118), (ex, DC_C[1] - 6)], fill=acc, width=3)
            d.line([(mx + 80, my - 32), (mx + 80, my + 32)], fill=acc, width=4)
            text(img, (mx - 330, my), "~1,000 ly thick", 42, acc, w="Black", stroke=4, a=q)
        return
    if mode == "cd":
        c = 1.0 - easeio((bp - 0.15) / 0.45)
        _disk(img, "cd", c, DC_C[0], DC_C[1] + 140 * easeio((bp - 0.6) / 0.2))
        _hbar43(img, DC_C[1] + 140 * easeio((bp - 0.6) / 0.2) + max(30, DC_R * c + 30), DC_C[0] - DC_R, DC_C[0] + DC_R, "120 mm", (235, 235, 245))
        q = ease((bp - 0.62) / 0.2)
        if q > 0:
            _disk(img, "gal", 0.0, DC_C[0], DC_C[1] - 160, a=q)
            text(img, (W / 2, DC_C[1] - 250), "Milky Way", 40, acc2, w="Black", stroke=3, a=q)
            text(img, (W / 2, DC_C[1] + 70), "1.2 mm thick", 40, (235, 235, 245), w="Black", stroke=3, a=q)
            text(img, (W / 2, DC_C[1] - 40), "SAME SHAPE", 76, acc, w="Black", stroke=4, a=ease((bp - 0.8) / 0.15))
        return
    if mode == "sun":
        _disk(img, "cd", 1.0, *DC_C, a=0.9); _disk(img, "gal", 1.0, *DC_C, a=0.85 * ease(bp * 3))
        q = ease((bp - 0.3) / 0.25); ang = math.radians(-35); rs = 31.2 / 60 * DC_R
        sx, sy = DC_C[0] + rs * math.cos(ang), DC_C[1] + rs * math.sin(ang); d = ImageDraw.Draw(img)
        if q > 0:
            d.line([DC_C, (DC_C[0] + (sx - DC_C[0]) * q, DC_C[1] + (sy - DC_C[1]) * q)], fill=acc, width=6)
            R.paste_c(img, R.radial(50, [(0, (255, 255, 255, 255)), (0.3, acc + (255,)), (1, acc + (0,))]), sx, sy, q)
            text(img, (sx + 20, sy - 70), "YOU ARE HERE", 40, acc, w="Black", stroke=4, a=q)
            text(img, ((DC_C[0] + sx) / 2 + 60, (DC_C[1] + sy) / 2 + 40), "31 mm", 44, (255, 255, 255), w="Black", stroke=4, a=ease((bp - 0.55) / 0.2))
        return
    if mode == "tiny":
        rows = [("a CD", 120e-3, (220, 225, 235)), ("a human hair", 70e-6, (230, 200, 150)), ("a red blood cell", 7.5e-6, (255, 110, 110)),
                ("a DNA strand", 2e-9, (130, 220, 255)), ("our Solar System", 1.14e-9, acc)]
        lg0, lg1 = math.log10(2e-1), math.log10(5e-10); X0, X1 = 120, W - 120
        X = lambda m: X0 + (X1 - X0) * (math.log10(m) - lg0) / (lg1 - lg0)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([50, 420, W - 50, 1430], 30, fill=(4, 6, 20, 225), outline=acc2 + (140,), width=3); img.alpha_composite(lay)
        text(img, (W / 2, 470), "size on the CD · log scale", 32, (210, 215, 235), w="Bold", stroke=3)
        d = ImageDraw.Draw(img); y0 = 560
        for lab, mm in ((1e-1, "10 cm"), (1e-3, "1 mm"), (1e-6, "1 µm"), (1e-9, "1 nm")):
            x = X(lab); d.line([(x, y0 - 20), (x, 1330)], fill=(70, 80, 110), width=2); text(img, (x, 1365), mm, 28, (190, 195, 215), w="Bold", stroke=2)
        for i, (lab, m, col) in enumerate(rows):
            q = ease((bp - i * 0.17) / 0.15)
            if q <= 0: continue
            y = y0 + 40 + i * 150; x = X(m)
            d.line([(X0, y), (X0 + (x - X0) * q, y)], fill=col, width=10)
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=col) if q > 0.95 else None
            text(img, (X0, y - 40), lab, 36, col, w="Black", stroke=3, anchor="lm", a=q)
            val = {120e-3: "120 mm", 70e-6: "0.07 mm", 7.5e-6: "0.0075 mm", 2e-9: "2 nm wide", 1.14e-9: "1.1 nm"}[m]
            text(img, (min(x, W - 150), y + 44), val, 32, (240, 240, 250), w="ExtraBold", stroke=3, a=q)
        return

# ---------------- scale44: "sunshare" (Earth catches 1 in 2.2 billion of the Sun's light) ----------------
# Fraction = Earth's cross-section / sphere at 1 AU = R² / (4 d²), R = 6,371 km, d = 149.6 million km -> 4.53e-10 = 1 in 2.2 billion.
# Same from power: 1,361 W/m² (NASA, TSI) × π R² = 1.74e17 W (174 PW) vs solar luminosity 3.828e26 W (IAU 2015 nominal).
# 4K screen = 3840 × 2160 = 8,294,400 px -> 2.2e9 / 8.29e6 = 266 screens. Humanity's primary energy ~592–620 EJ/yr (Energy Institute,
# Statistical Review of World Energy) -> sunlight hitting Earth supplies that in 57–60 minutes.
SS_C = (W / 2, 900); SS_AU = 400.0; SS_EA = math.radians(-38)
def _rays44(img, t, a=1.0, n=360, r1=SS_AU + 120):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rg = random.Random(44)
    for k in range(n):
        ang = 2 * math.pi * k / n + rg.uniform(-0.004, 0.004); sp = rg.uniform(0.55, 1.0)
        for j in range(2):
            ph = (t * 0.35 * sp + rg.random() + j * 0.5) % 1.0; r = 50 + (r1 - 50) * ph
            x, y = SS_C[0] + r * math.cos(ang), SS_C[1] + r * math.sin(ang)
            al = int(200 * a * (1 - ph) ** 0.6)
            d.line([(x, y), (x + 14 * math.cos(ang), y + 14 * math.sin(ang))], fill=(255, 220, 120, al), width=2)
    img.alpha_composite(lay)
def _scene44(img, th, t, a=1.0, earth_lab=True):
    acc = tuple(th["accent"]); _rays44(img, t, a)
    d = ImageDraw.Draw(img)
    for g in range(0, 360, 6): d.arc([SS_C[0] - SS_AU, SS_C[1] - SS_AU, SS_C[0] + SS_AU, SS_C[1] + SS_AU], g, g + 3, fill=(120, 170, 255), width=3)
    R.paste_c(img, R.sun_sprite(46), *SS_C, a)
    ex, ey = SS_C[0] + SS_AU * math.cos(SS_EA), SS_C[1] + SS_AU * math.sin(SS_EA)
    d.ellipse([ex - 2, ey - 2, ex + 2, ey + 2], fill=(130, 190, 255))
    d.ellipse([ex - 26, ey - 26, ex + 26, ey + 26], outline=acc, width=4)
    if earth_lab: text(img, (ex + 40, ey - 44), "EARTH", 40, acc, w="Black", stroke=4, anchor="lm", a=a)
    return ex, ey
def _hook44(img, th, t):
    _scene44(img, th, t)
    text(img, (SS_C[0], SS_C[1] + SS_AU + 50), "every direction, 150 million km out", 32, (150, 190, 255), w="ExtraBold", stroke=3)
def sunshare_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook44(img, th, t); return
    if mode == "rays":
        ex, ey = _scene44(img, th, t)
        q = ease((bp - 0.35) / 0.2)
        if q > 0:
            mx, my = 300, 560; rr = 150
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.ellipse([mx - rr, my - rr, mx + rr, my + rr], fill=(2, 4, 12, int(245 * q)))
            for k in range(-6, 7):
                yy = my + k * 22; dl.line([(mx + 40, yy), (mx + rr - 8, yy)], fill=(255, 220, 120, int(150 * q)), width=2)
            img.alpha_composite(lay); R.paste_c(img, R.earth_sprite(36), mx + 10, my, q)
            d = ImageDraw.Draw(img); d.ellipse([mx - rr, my - rr, mx + rr, my + rr], outline=acc, width=6)
            d.line([(mx + rr * 0.7, my + rr * 0.7), (ex - 20, ey + 18)], fill=acc, width=3)
            text(img, (mx, my + rr + 40), "zoomed in", 30, acc, w="ExtraBold", stroke=3, a=q)
            text(img, (W / 2, 1400), "the rest flies off into space", 42, (255, 255, 255), w="Black", stroke=4, a=ease((bp - 0.65) / 0.2))
        return
    if mode == "screens":
        cols, rows = 14, 19; gx0, gy0, cw, ch = 80, 380, 66, 52; n = int(min(266, 1 + 265 * easeio((bp - 0.15) / 0.6)))
        d = ImageDraw.Draw(img)
        for k in range(n):
            cx_, cy_ = gx0 + (k % cols) * cw, gy0 + (k // cols) * ch
            d.rounded_rectangle([cx_, cy_, cx_ + cw - 8, cy_ + ch - 10], 4, fill=(18, 24, 48), outline=(90, 110, 170), width=2)
        lit = 117; lx, ly = gx0 + (lit % cols) * cw + 36, gy0 + (lit // cols) * ch + 20
        q = ease((bp - 0.78) / 0.12)
        if q > 0:
            R.paste_c(img, R.radial(90, [(0, (255, 255, 255, 255)), (0.12, acc + (255,)), (1, acc + (0,))]), lx, ly, q)
            text(img, (W / 2, 1405), "one pixel = Earth's share", 46, acc, w="Black", stroke=4, a=q)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 1440, 620, 1530], 24, fill=(0, 0, 0, 210)); img.alpha_composite(lay)
        text(img, (340, 1485), f"{n} × 4K screen{'s' if n > 1 else ''}", 50, acc2, w="Black", stroke=3)
        return
    if mode == "power":
        # clock (minutes) vs a bar = all the energy humanity uses in a year
        cx_, cy_, r = W / 2, 760, 230; m = 60 * easeio((bp - 0.1) / 0.7); d = ImageDraw.Draw(img)
        d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=(10, 14, 32), outline=(220, 225, 240), width=8)
        if m > 0: d.pieslice([cx_ - r + 14, cy_ - r + 14, cx_ + r - 14, cy_ + r - 14], -90, -90 + 6 * m, fill=acc)
        for k in range(12):
            a_ = math.radians(k * 30 - 90); d.line([(cx_ + (r - 30) * math.cos(a_), cy_ + (r - 30) * math.sin(a_)), (cx_ + (r - 8) * math.cos(a_), cy_ + (r - 8) * math.sin(a_))], fill=(220, 225, 240), width=5)
        text(img, (cx_, cy_), f"{m:.0f} min", 84, (255, 255, 255), w="Black", stroke=5)
        text(img, (cx_, cy_ - r - 50), "sunlight hitting Earth", 38, acc, w="ExtraBold", stroke=3)
        bx0, bx1, by = 110, W - 110, 1180; f = min(1.0, m / 57.0)
        d.rounded_rectangle([bx0, by - 34, bx1, by + 34], 18, outline=(220, 225, 240), width=4)
        if f > 0: d.rounded_rectangle([bx0 + 6, by - 28, bx0 + 6 + (bx1 - bx0 - 12) * f, by + 28], 14, fill=acc2)
        text(img, (W / 2, by + 75), "all the energy humanity uses in a YEAR", 36, (240, 240, 250), w="ExtraBold", stroke=3)
        if f >= 1: text(img, (W / 2, by - 80), "FULL", 52, acc2, w="Black", stroke=4)
        return


# ---------------- scale45: "suncore" (Jupiter fits inside the Sun's core) ----------------
# Sun radius 695,700 km (NASA); core reaches about a quarter of the way out (UCAR/NASA) -> 0.25 R = 173,900 km radius, 347,900 km wide;
# Jupiter mean radius 69,911 km (139,820 km wide) -> 2.49 across; Earth 12,742 km wide -> 27.3 across, ~20,000 by volume.
# Core = 0.25³ = 1.6% of the volume; holds about half the Sun's mass (UCAR); ~15 million °C (NASA).
SC_C = (W / 2, 900); SC_R = 460.0; SC_CORE = 0.25
_sc45 = {}
def _sun45(z=1.0):
    key = round(z, 2)
    if key in _sc45: return _sc45[key]
    if len(_sc45) > 40: _sc45.clear()
    rpx = SC_R * z; s = int(min(2 * rpx + 20, 2600)); half = s / 2
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); r = np.hypot(xx - half, yy - half) / rpx  # in solar radii
    rng = np.random.default_rng(45); n = Image.fromarray((rng.random((96, 96)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
    nz = np.asarray(n, np.float32) / 255 - 0.5
    rgb = np.zeros((s, s, 3), np.float32)
    def band(mask, c0, c1, r0, r1, k=0.1):
        u = np.clip((r - r0) / (r1 - r0), 0, 1)[..., None]
        col = np.array(c0, np.float32) * (1 - u) + np.array(c1, np.float32) * u
        rgb[mask] = (col * (1 + k * nz[..., None]))[mask]
    band(r <= SC_CORE, (255, 255, 245), (255, 236, 160), 0, SC_CORE, 0.05)
    band((r > SC_CORE) & (r <= 0.7), (255, 196, 80), (240, 130, 40), SC_CORE, 0.7, 0.06)
    cells = Image.fromarray((rng.random((40, 40)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC).filter(ImageFilter.GaussianBlur(max(1, s / 200)))
    cz = np.asarray(cells, np.float32) / 255 - 0.5
    band((r > 0.7) & (r <= 1.0), (225, 100, 35), (200, 70, 25), 0.7, 1.0, 0.0)
    m = (r > 0.7) & (r <= 1.0); rgb[m] *= (1 + 0.35 * cz[..., None])[m]
    al = np.clip(rpx - np.hypot(xx - half, yy - half) + 1, 0, 1) * 255
    im = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA")
    _sc45[key] = im; return im
def _ring45(img, frac, col, z=1.0, w=4, dash=False, c=SC_C):
    d = ImageDraw.Draw(img); r = frac * SC_R * z; cx, cy = c
    if dash:
        for g in range(0, 360, 8): d.arc([cx - r, cy - r, cx + r, cy + r], g, g + 4, fill=col, width=w)
    else: d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
def _jup45(r): return R.planet_sprite(int(max(2, r)), (215, 175, 130), light=(-0.25, -0.2))
def _hook45(img, th, t, z=2.6):
    R.paste_c(img, _sun45(z), *SC_C)
    _ring45(img, SC_CORE, (255, 120, 40), z=z, w=4, dash=True)
    jr = 69911 / 695700 * SC_R * z
    R.paste_c(img, _jup45(jr), *SC_C)
    text(img, SC_C, "JUPITER", 50, (255, 255, 255), w="Black", stroke=4)
    text(img, (SC_C[0], SC_C[1] + SC_CORE * SC_R * z + 44), "the Sun's core", 40, (255, 230, 150), w="Black", stroke=4)
def suncore_vis(img, v, th, t, dur, bp):
    acc = tuple(th["accent"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook45(img, th, t); return
    if mode == "cut":
        z = lerp(1.0, 2.6, easeio((bp - 0.45) / 0.5))
        R.paste_c(img, _sun45(z), *SC_C)
        q = ease((bp - 0.1) / 0.3)
        if z < 1.05:
            text(img, (SC_C[0], SC_C[1] + SC_R + 50), "the Sun, cut open", 40, (255, 220, 170), w="Black", stroke=4, a=q)
            d = ImageDraw.Draw(img); r = SC_CORE * SC_R * z
            d.line([SC_C, (SC_C[0] + SC_R * z, SC_C[1])], fill=(40, 20, 10), width=4)
            text(img, (SC_C[0] + SC_R * 0.62, SC_C[1] - 30), "695,700 km", 34, (40, 20, 10), w="Black", a=q)
        _ring45(img, SC_CORE, (255, 120, 40), z=z, w=4, dash=True)
        q2 = ease((bp - 0.75) / 0.2)
        if q2 > 0:
            d = ImageDraw.Draw(img); r = SC_CORE * SC_R * z
            d.line([(SC_C[0] - r, SC_C[1]), (SC_C[0] + r, SC_C[1])], fill=(90, 40, 10), width=5)
            text(img, (SC_C[0], SC_C[1] - 36), "347,900 km", 50, (90, 40, 10), w="Black", a=q2)
            text(img, (SC_C[0], SC_C[1] + r + 44), "the core: where fusion happens", 36, (255, 230, 150), w="Black", stroke=4, a=q2)
        return
    if mode == "row":
        z = 2.6; R.paste_c(img, _sun45(z), *SC_C); _ring45(img, SC_CORE, (255, 120, 40), z=z, w=4, dash=True)
        jr = 69911 / 695700 * SC_R * z; rc = SC_CORE * SC_R * z
        n = 2.49; shown = min(n, 0.3 + bp * 3.2)
        x0 = SC_C[0] - rc
        for k in range(3):
            frac = max(0.0, min(1.0, shown - k))
            if frac <= 0: continue
            cx = x0 + jr + k * 2 * jr
            sp = _jup45(jr).copy()
            if k == 2:
                ww = sp.width; mk = Image.new("L", sp.size, 0); ImageDraw.Draw(mk).rectangle([0, 0, int(ww / 2 - jr + 2 * jr * 0.49), sp.height], fill=255)
                sp.putalpha(Image.fromarray(np.minimum(np.asarray(sp.getchannel("A")), np.asarray(mk))))
            R.paste_c(img, sp, cx, SC_C[1], min(1, frac * 3))
        text(img, (SC_C[0], SC_C[1] + rc + 60), f"{min(shown, n):.1f} Jupiters across", 52, acc, w="Black", stroke=5)
        text(img, (SC_C[0], SC_C[1] - rc - 50), "Jupiter: 139,820 km wide", 38, (255, 255, 255), w="ExtraBold", stroke=4)
        return
    if mode == "heavy":
        z = 2.6; R.paste_c(img, _sun45(1.0), SC_C[0], SC_C[1] - 120); _ring45(img, SC_CORE, (255, 120, 40), w=3, dash=True, c=(SC_C[0], SC_C[1] - 120))
        q = ease((bp - 0.1) / 0.3)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 1190, W - 60, 1520], 26, fill=(10, 6, 4, int(220 * q))); img.alpha_composite(lay)
        rows = [("share of the volume", 1.6, "1.6%"), ("share of the mass", 50, "about 50%")]
        d = ImageDraw.Draw(img)
        for i, (lab, pct, s) in enumerate(rows):
            y = 1260 + i * 130; p = ease((bp - 0.2 - i * 0.25) / 0.3)
            text(img, (100, y), lab, 34, (255, 235, 210), w="ExtraBold", anchor="lm", a=q)
            d.rounded_rectangle([100, y + 30, 100 + 880, y + 70], 12, fill=(60, 30, 20))
            d.rounded_rectangle([100, y + 30, 100 + max(14, 880 * pct / 100 * p), y + 70], 12, fill=acc if i else (255, 240, 200))
            text(img, (W - 100, y), s, 40, acc if i else (255, 240, 200), w="Black", anchor="rm", a=q)
        text(img, (SC_C[0], SC_C[1] - 120), "15 MILLION °C", 60, (110, 40, 10), w="Black", a=ease((bp - 0.6) / 0.2))
        return
# ---------------- scale46: "eclipse" (the Sun is 400 times wider than the Moon, and about 389 times farther away) ----------------
# NASA fact sheets: Sun volumetric mean radius 695,700 km (1,391,400 km wide), Moon 3,474.8 km wide, Moon mean distance 384,400 km,
# 1 AU = 149.6 million km -> 400.4× wider, 389× farther; angular sizes 0.533° (Sun) vs 0.518° (Moon, mean).
# NASA: the Moon recedes about 3.8 cm per year (Apollo laser ranging). NASA eclipse data: total eclipse of 2 Aug 2027, up to 6 min 23 s.
EC_C = (W / 2, 880); EC_R = 300.0
_ec = {}
def _sky46(dark=0.0):
    key = round(dark, 1)
    if key in _ec: return _ec[key]
    x0, y0, x1, y1 = 60, 400, W - 60, 1420; w, h = x1 - x0, y1 - y0
    yy = np.linspace(0, 1, h)[:, None, None]
    top = np.array((70, 130, 220), np.float32) * (1 - key) + np.array((6, 8, 26), np.float32) * key
    bot = np.array((175, 210, 245), np.float32) * (1 - key) + np.array((60, 40, 70), np.float32) * key
    rgb = np.repeat(top * (1 - yy) + bot * yy, w, axis=1)
    im = Image.fromarray(np.concatenate([rgb, np.full((h, w, 1), 255, np.float32)], 2).clip(0, 255).astype(np.uint8), "RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=255); im.putalpha(m)
    if key > 0.5:
        d = ImageDraw.Draw(im); rg = random.Random(46)
        for _ in range(60):
            x, y = rg.uniform(0, w), rg.uniform(0, h * 0.7); b = int(200 * (key - 0.5) * 2); d.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=(b, b, b, 255))
    _ec[key] = im; return im
def _corona46(r, a=1.0):
    s = int(r * 5); half = s / 2
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); dx, dy = xx - half, yy - half; d = np.hypot(dx, dy) / r; th = np.arctan2(dy, dx)
    rng = np.random.default_rng(46); streak = np.zeros_like(d)
    for k in range(14):
        a0 = rng.uniform(-math.pi, math.pi); wdt = rng.uniform(0.05, 0.18); L = rng.uniform(0.6, 1.6)
        dd = np.angle(np.exp(1j * (th - a0))); streak += np.exp(-(dd / wdt) ** 2) * L
    lum = np.clip((np.exp(-(d - 1) / 0.18) + 0.5 * streak * np.exp(-(d - 1) / 0.7)) * (d >= 1), 0, 1.2)
    al = np.clip(lum, 0, 1) * 255 * a
    rgb = np.dstack([np.full_like(d, 240), np.full_like(d, 245), np.full_like(d, 255)])
    return Image.fromarray(np.dstack([rgb, al]).astype(np.uint8), "RGBA")
_cor46 = {}
def _sun46(img, c, r, a=1.0):
    R.paste_c(img, R.sun_sprite(max(2, r)), c[0], c[1], a)
def _moon46(img, c, r, col=(18, 18, 26), a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=col + (int(255 * a),)); img.alpha_composite(lay)
def _total46(img, t, cover=1.0, rm=None, dark=1.0):
    R.paste_c(img, _sky46(dark), (60 + W - 60) / 2, (400 + 1420) / 2)
    if cover >= 0.999 and (rm is None or rm >= EC_R):
        if 300 not in _cor46: _cor46[300] = _corona46(EC_R)
        R.paste_c(img, _cor46[300], *EC_C, 0.95)
    _sun46(img, EC_C, EC_R, 1.0 if cover < 0.999 or (rm is not None and rm < EC_R) else 0.0)
    rm = rm if rm is not None else EC_R * 1.003
    off = (1 - cover) * 1.6 * EC_R
    _moon46(img, (EC_C[0] - off, EC_C[1] + off * 0.25), rm, a=min(1.0, cover * 3))
def _hook46(img, th, t):
    _total46(img, t)
    text(img, (EC_C[0], EC_C[1]), "MOON", 54, (230, 235, 255), w="Black", stroke=4)
    text(img, (EC_C[0], EC_C[1] + EC_R + 120), "covering a Sun 400× wider", 40, (255, 230, 170), w="Black", stroke=4)
def eclipse_vis(img, v, th, t, dur, bp):
    acc = tuple(th["accent"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook46(img, th, t); return
    if mode == "row":
        # the Sun EN ESCALA (raio 440 px) e Luas de 1,1 px de raio em fila no diâmetro, contador até 400
        c = (W / 2, 880); rs = 440.0; rmo = rs / 400.4
        _sun46(img, c, rs)
        n = min(400, int(400 * min(1, bp * 1.15)))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(n):
            x = c[0] - rs + rmo + 2 * rmo * k; d.ellipse([x - rmo, c[1] - rmo, x + rmo, c[1] + rmo], fill=(25, 25, 40, 255))
        img.alpha_composite(lay)
        # lens on the first moons
        lr = 130; lx, ly = 250, 1260; z = 40
        lens = Image.new("RGBA", (2 * lr, 2 * lr), (0, 0, 0, 0)); ld = ImageDraw.Draw(lens)
        ld.ellipse([0, 0, 2 * lr, 2 * lr], fill=(255, 200, 90, 255))
        for k in range(min(n, 4)):
            mx = lr - 70 + k * 2 * rmo * z; ld.ellipse([mx - rmo * z, lr - rmo * z, mx + rmo * z, lr + rmo * z], fill=(30, 30, 44, 255), outline=(200, 205, 225, 255), width=2)
        mk = Image.new("L", lens.size, 0); ImageDraw.Draw(mk).ellipse([0, 0, 2 * lr - 1, 2 * lr - 1], fill=255); lens.putalpha(mk)
        dd = ImageDraw.Draw(img); dd.line([(c[0] - rs + 4, c[1]), (lx + 40, ly - lr + 10)], fill=(255, 255, 255), width=3)
        img.alpha_composite(lens, (lx - lr, ly - lr)); dd.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], outline=(255, 255, 255), width=4)
        text(img, (lx, ly + lr + 34), "40× zoom: Moons", 30, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (720, 1280), f"{n} Moons", 80, acc, w="Black", stroke=5)
        text(img, (720, 1360), "across the Sun, to scale", 34, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "cone":
        # line of sight: eye at the bottom, the Sun at the top; the Moon sits at 1/389 of the way and fills the same cone (angle exaggerated)
        ex, ey = W / 2, 1450; sy = 560; rs = 300.0; Dpx = ey - sy; tan = rs / Dpx
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.polygon([(ex, ey), (ex - rs, sy), (ex + rs, sy)], fill=(255, 230, 150, 40))
        d.line([(ex, ey), (ex - rs, sy)], fill=(255, 230, 150, 200), width=3); d.line([(ex, ey), (ex + rs, sy)], fill=(255, 230, 150, 200), width=3)
        img.alpha_composite(lay)
        _sun46(img, (ex, sy), rs * 0.98)
        d = ImageDraw.Draw(img); d.ellipse([ex - 22, ey - 12, ex + 22, ey + 12], fill=(255, 255, 255)); d.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], fill=(40, 70, 120))
        mpx = Dpx / 389.2; mr = mpx * tan  # true spot of the Moon (2.4 px up)
        q = ease((bp - 0.1) / 0.3)
        # magnifier: ×110 around the eye
        z = 110; lr = 190; lx, ly = 860, 1150
        lens = Image.new("RGBA", (2 * lr, 2 * lr), (10, 14, 34, 255)); ld = ImageDraw.Draw(lens)
        lex, ley = lr, 2 * lr - 30
        ld.polygon([(lex, ley), (lex - tan * 400, ley - 400), (lex + tan * 400, ley - 400)], fill=(255, 230, 150, 50))
        ld.line([(lex, ley), (lex - tan * 400, ley - 400)], fill=(255, 230, 150, 220), width=3); ld.line([(lex, ley), (lex + tan * 400, ley - 400)], fill=(255, 230, 150, 220), width=3)
        my = ley - mpx * z; mrz = mr * z
        ld.ellipse([lex - mrz, my - mrz, lex + mrz, my + mrz], fill=(150, 150, 165, 255))
        ld.ellipse([lex - 22, ley - 12, lex + 22, ley + 12], fill=(255, 255, 255))
        mk = Image.new("L", lens.size, 0); ImageDraw.Draw(mk).ellipse([0, 0, 2 * lr - 1, 2 * lr - 1], fill=255); lens.putalpha(mk)
        R.paste_c(img, lens, lx, ly, q)
        d = ImageDraw.Draw(img); d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], outline=(255, 255, 255), width=4)
        d.line([(ex + 24, ey - 6), (lx - lr + 30, ly + 90)], fill=(255, 255, 255), width=3)
        text(img, (lx, ly - 30), "MOON", 34, (20, 20, 30), w="Black", a=q)
        text(img, (lx, ly + lr + 32), "zoom near your eye", 28, (255, 255, 255), w="ExtraBold", stroke=3, a=q)
        q2 = ease((bp - 0.45) / 0.3)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([70, 980, 520, 1250], 24, fill=(8, 10, 24, int(220 * q2))); img.alpha_composite(lay)
        text(img, (295, 1030), "400× wider", 54, acc, w="Black", a=q2)
        text(img, (295, 1110), "389× farther", 54, tuple(th["accent2"]), w="Black", a=q2)
        text(img, (295, 1190), "same size in the sky", 30, (255, 255, 255), w="ExtraBold", a=q2)
        text(img, (W / 2, 1520), "angles exaggerated", 26, (190, 195, 215), w="Bold")
        return
    if mode == "total":
        # 2 Aug 2027: the Moon slides in, the sky goes dark, timer to 6:23
        cover = easeio(bp / 0.45); dark = easeio((bp - 0.3) / 0.2)
        _total46(img, t, cover=cover, dark=dark)
        tot = max(0.0, min(1.0, (bp - 0.5) / 0.45)) * 383
        text(img, (W / 2, 470), "2 AUGUST 2027", 44, (255, 255, 255), w="Black", stroke=4)
        text(img, (W / 2, 1330), f"totality {int(tot // 60)}:{int(tot % 60):02d}", 66, acc, w="Black", stroke=5, a=ease((bp - 0.45) / 0.1))
        return
    if mode == "drift":
        # the Moon drifts away 3.8 cm/yr; already at its farthest it leaves a ring of fire (annular eclipse)
        rm = lerp(EC_R * 1.003, EC_R * 0.94, easeio(bp / 0.6))
        _total46(img, t, cover=1.0, rm=rm, dark=0.85)
        text(img, (W / 2, 470), "+3.8 cm every year", 48, (255, 255, 255), w="Black", stroke=4)
        text(img, (W / 2, 1330), "ring of fire", 66, acc, w="Black", stroke=5, a=ease((bp - 0.55) / 0.15))
        return

# ---------------- scale47: "poolball" (Earth shrunk to a pool ball: smoother than the rules ask, but not round enough) ----------------
# Pool ball 2¼ in = 57.15 mm, tolerance ±0.005 in = 0.127 mm (WPA equipment specifications). Earth mean diameter 12,742 km (NASA)
# -> 1 km = 0.004485 mm. Everest 8,848.86 m (Nepal/China survey 2020) -> 39.7 µm; Challenger Deep about 10,935 m -> 49 µm; together 89 µm.
# Earth equatorial radius 6,378.137 km, polar 6,356.752 km (WGS84 / NASA) -> 42.8 km difference in diameter -> 0.19 mm > 0.127 mm.
# Human hair about 17 to 181 µm thick (Ley 1999) -> "roughly 70 microns".
PB_C = (W / 2, 860)
def _felt47(img, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([40, 390, W - 40, 1450], 40, fill=(70, 40, 22, int(255 * a)))
    d.rounded_rectangle([80, 430, W - 80, 1410], 26, fill=(18, 110, 70, int(255 * a)))
    for x, y in ((80, 430), (W - 80, 430), (80, 1410), (W - 80, 1410)): d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=(8, 10, 10, int(255 * a)))
    img.alpha_composite(lay)
def _ball47(img, c, r, a=1.0):
    R.paste_c(img, R.earth_sprite(int(r), light=(-0.6, -0.7), glow=None), c[0], c[1], a)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([c[0] - r * 0.55, c[1] - r * 0.7, c[0] - r * 0.15, c[1] - r * 0.45], fill=(255, 255, 255, int(120 * a)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, r / 25))))
def _hook47(img, th, t):
    _felt47(img); _ball47(img, PB_C, 300)
    d = ImageDraw.Draw(img)
    text(img, (PB_C[0], PB_C[1] + 360), "Earth, as a 57 mm pool ball", 40, (255, 255, 255), w="Black", stroke=4)
def _profile47(img, th, bp, show_band=False, y0=1000, a=1.0):
    """magnified edge: 1 µm = 4 px; Everest bump up, trench scratch down, a hair for scale"""
    acc = tuple(th["accent"]); k = 4.0; x0, x1 = 100, W - 100
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([60, y0 - 560, W - 60, y0 + (540 if show_band else 330)], 30, fill=(8, 12, 26, int(235 * a)))
    if show_band:
        q = ease(bp / 0.3)
        d.rectangle([x0, y0 - 127 * k * q, x1, y0 + 127 * k * q], fill=(120, 255, 160, int(40 * a)))
        d.line([(x0, y0 - 127 * k * q), (x1, y0 - 127 * k * q)], fill=(120, 255, 160, int(200 * a)), width=3)
        d.line([(x0, y0 + 127 * k * q), (x1, y0 + 127 * k * q)], fill=(120, 255, 160, int(200 * a)), width=3)
    ev = 39.7 * k * ease((bp - 0.05) / 0.3); tr = 49.0 * k * ease((bp - 0.25) / 0.3)
    pts = [(x0, y0)]; ex = 380; tx = 700
    for x in range(x0, x1 + 1, 6):
        yv = y0 - ev * math.exp(-((x - ex) / 55) ** 2) + tr * math.exp(-((x - tx) / 18) ** 2) + 2 * math.sin(x / 9)
        pts.append((x, yv))
    pts += [(x1, y0 + 260), (x0, y0 + 260)]
    d.polygon(pts, fill=(60, 120, 200, int(255 * a)))
    d.line(pts[:-2], fill=(220, 235, 255, int(255 * a)), width=3)
    # hair
    hq = ease((bp - 0.5) / 0.2)
    if hq > 0: d.ellipse([830 - 35 * k, y0 - 70 * k - 40, 830 + 35 * k, y0 - 40], fill=(120, 80, 50, int(255 * a * hq)))
    img.alpha_composite(lay)
    text(img, (ex, y0 - ev - 40), f"Everest {39.7 * ease((bp - 0.05) / 0.3):.0f} µm", 34, (255, 255, 255), w="Black", stroke=4, a=a)
    text(img, (tx, y0 + tr + 50), f"deepest trench {49 * ease((bp - 0.25) / 0.3):.0f} µm", 30, (255, 255, 255), w="Black", stroke=4, a=a * ease((bp - 0.25) / 0.2))
    if hq > 0: text(img, (830, y0 - 70 * k - 70), "a hair ~70 µm", 30, (255, 220, 180), w="Black", stroke=4, a=hq * a)
    text(img, (W / 2, y0 + 300), "the ball's edge, magnified · 1 mm = 4,000 px", 26, (190, 200, 220), w="Bold", a=a)
def poolball_vis(img, v, th, t, dur, bp):
    acc = tuple(th["accent"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook47(img, th, t); return
    if mode == "shrink":
        _felt47(img)
        q = easeio(bp / 0.8); r = lerp(560, 300, q)
        _ball47(img, PB_C, r)
        mm = 10 ** lerp(math.log10(12742e6), math.log10(57.15), q)
        s = f"{mm / 1e6:,.0f} km" if mm >= 1e6 else (f"{mm / 1e3:,.1f} m" if mm >= 1e3 else f"{mm:,.2f} mm")
        text(img, (PB_C[0], PB_C[1] + r + 70 if r < 450 else 1330), s, 76, acc, w="Black", stroke=5)
        text(img, (PB_C[0], 1400), "1,000 km → 4.5 mm", 40, (255, 255, 255), w="ExtraBold", stroke=4, a=ease((bp - 0.6) / 0.2))
        return
    if mode == "edge":
        _profile47(img, th, bp); return
    if mode == "rule":
        _profile47(img, th, 1.0, show_band=True)
        q = ease((bp - 0.35) / 0.2)
        text(img, (W / 2, 520), "pool rules: ±127 µm", 46, (120, 255, 160), w="Black", stroke=4)
        text(img, (W / 2, 1440), "Earth: 89 µm top to bottom  ✓ PASS", 44, (120, 255, 160), w="Black", stroke=5, a=q)
        return
    if mode == "round":
        _felt47(img)
        sq = ease(bp / 0.3) * 0.12  # bulge drawn 100× exaggerated (real: 0.34%)
        r = 280; cx, cy = PB_C
        sp = R.earth_sprite(r, light=(-0.6, -0.7), glow=None).resize((int((2 * r + 2 * int(r * 0.6) + 8) * (1 + sq)), 2 * r + 2 * int(r * 0.6) + 8))
        R.paste_c(img, sp, cx, cy)
        d = ImageDraw.Draw(img); rw = r * (1 + sq)
        for y in (cy - r - 40, cy + r + 40): d.line([(cx - rw, y), (cx + rw, y)], fill=(255, 255, 255), width=4)
        d.line([(cx - rw, cy - r - 55), (cx - rw, cy + r + 55)], fill=(255, 255, 255), width=4); d.line([(cx + rw, cy - r - 55), (cx + rw, cy + r + 55)], fill=(255, 255, 255), width=4)
        text(img, (W / 2, 470), "equator vs pole to pole", 40, (255, 255, 255), w="Black", stroke=4)
        text(img, (W / 2, 1250), "0.19 mm wider", 76, acc, w="Black", stroke=5, a=ease((bp - 0.25) / 0.2))
        q = ease((bp - 0.55) / 0.15)
        if q > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.rounded_rectangle([cx - 300, cy - 80, cx + 300, cy + 80], 20, outline=(255, 70, 70, int(255 * q)), width=10)
            img.alpha_composite(lay.rotate(-12, center=(cx, cy)))
            text(img, (cx, cy), "DISQUALIFIED", 76, (255, 80, 80), w="Black", stroke=5, a=q)
        text(img, (W / 2, 1340), "bulge drawn 100× exaggerated", 26, (230, 235, 245), w="Bold", stroke=3)
        return


# ---------------- scale48: "drift" (the Moon recedes 3.8 cm a year: 2.2 m since the Apollo 11 mirror) ----------------
# NASA Goddard: lunar laser ranging to the Apollo retroreflectors shows the Moon receding about 3.8 cm/yr; Apollo 11 placed its laser
# ranging retroreflector on 21 July 1969 -> to Dec 2026 = 57.4 yr -> 2.18 m (own calc). Mean distance 384,400 km -> round trip 2.56 s;
# 2.18 m / 384,400 km = 1 part in 176 million. Fingernails: 3.47 mm/month = 4.2 cm/yr (Yaemsiri et al. 2010).
# Armstrong was about 1.80 m tall. Modes: hook | mirror | nail | ruler | ratio | tail.
DR_E, DR_M = (250, 1260), (830, 600)
def _beam48(img, p0, p1, q, a=1.0, w=5):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line([p0, p1], fill=(80, 255, 120, int(70 * a)), width=w * 4); d.line([p0, p1], fill=(150, 255, 170, int(200 * a)), width=w)
    px, py = lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q)
    d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=(220, 255, 220, int(255 * a)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))
def _hook48(img, th, t):
    R.paste_c(img, R.radial(300, [(0, (120, 180, 255, 120)), (1, (60, 120, 255, 0))]), *DR_E)
    R.paste_c(img, R.earth_sprite(130, glow=None), *DR_E)
    R.paste_c(img, R.radial(220, [(0, (230, 230, 240, 120)), (1, (200, 200, 220, 0))]), *DR_M)
    R.paste_c(img, R.planet_sprite(56, (185, 185, 190), light=(-0.6, 0.3)), DR_M[0] + 6 * math.sin(t * 2), DR_M[1])
    q = (t * 0.8) % 2.0; q = q if q < 1 else 2 - q
    _beam48(img, DR_E, DR_M, q)
    d = ImageDraw.Draw(img)
    for k in range(3):  # "moving away" chevrons
        x, y = DR_M[0] + 70 + k * 34, DR_M[1] - 70 - k * 34; al = 0.4 + 0.6 * ((t * 2 - k * 0.3) % 1.0)
        d.line([(x - 18, y), (x, y - 18), (x + 18, y)], fill=tuple(int(c * al) for c in th["accent"]), width=6)
    text(img, (W / 2, 1460), "the Moon, getting farther away", 40, (255, 255, 255), w="Black", stroke=4)
def _ground48(img, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(48)
    d.polygon([(0, 1150)] + [(x, 1130 + 18 * math.sin(x / 90)) for x in range(0, W + 1, 30)] + [(W, 1500), (0, 1500)], fill=(120, 118, 115, int(255 * a)))
    for _ in range(70):
        x, y, r = rng.uniform(0, W), rng.uniform(1170, 1490), rng.uniform(4, 26)
        d.ellipse([x - r, y - r * 0.35, x + r, y + r * 0.35], fill=(90, 88, 86, int(255 * a)))
    img.alpha_composite(lay)
def _mirror48(img, cx, cy, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([(cx - 190, cy + 40), (cx + 190, cy - 10), (cx + 190, cy - 200), (cx - 190, cy - 150)], fill=(150, 150, 160, int(255 * a)))
    for i in range(10):
        for j in range(5):
            u, v_ = (i + 0.5) / 10, (j + 0.5) / 5
            x = lerp(cx - 190, cx + 190, u); y = lerp(cy + 40, cy - 150, v_) - 50 * u
            d.ellipse([x - 13, y - 11, x + 13, y + 11], fill=(30, 40, 60, int(255 * a)), outline=(210, 230, 255, int(255 * a)), width=2)
    d.line([(cx - 150, cy + 34), (cx - 150, cy + 110)], fill=(200, 200, 205, int(255 * a)), width=6); d.line([(cx + 150, cy - 4), (cx + 150, cy + 100)], fill=(200, 200, 205, int(255 * a)), width=6)
    img.alpha_composite(lay)
def _finger48(img, cx, cy, grow, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([cx - 110, cy - 60, cx + 110, cy + 520], 110, fill=(225, 170, 140, int(255 * a)))
    d.rounded_rectangle([cx - 80, cy - 20, cx + 80, cy + 200], 70, fill=(245, 200, 190, int(255 * a)))
    d.rounded_rectangle([cx - 80, cy - 20 - grow, cx + 80, cy + 30], 40, fill=(250, 245, 235, int(255 * a)))
    img.alpha_composite(lay)
def drift_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook48(img, th, t); return
    if mode == "mirror":
        _ground48(img); _mirror48(img, W / 2 + 60, 1250)
        el = min(2.56, max(0.0, (t - 0.3) * 1.0)); q = el / 2.56
        _beam48(img, (W / 2 + 60, 1180), (W / 2 + 60 - 260, 380), 1 - abs(1 - 2 * q))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([90, 440, 520, 640], 24, fill=(6, 12, 10, 220), outline=(80, 255, 120, 200), width=3); img.alpha_composite(lay)
        text(img, (305, 485), "laser echo", 32, (150, 255, 170), w="ExtraBold")
        text(img, (305, 575), f"{el:4.2f} s", 84, (255, 255, 255), w="Black")
        text(img, (W / 2, 1420), "Apollo 11 mirror · July 1969", 40, (255, 255, 255), w="Black", stroke=4)
        return
    if mode == "nail":
        yrs = ease(bp / 0.85)
        _finger48(img, 300, 560, 30 * yrs)
        text(img, (300, 1150), f"nail: +{4.2 * yrs:.1f} cm", 44, (255, 225, 210), w="Black", stroke=4)
        # Moon drift ruler (cm, 1 cm = 60 px), vertical
        x0, y0 = 760, 1100; d = ImageDraw.Draw(img)
        d.rectangle([x0 - 40, y0 - 300, x0 + 40, y0], fill=(240, 220, 120));
        for c in range(0, 6):
            d.line([(x0 - 40, y0 - c * 60), (x0 - 5, y0 - c * 60)], fill=(30, 30, 30), width=3); d.text((x0 + 50, y0 - c * 60), f"{c} cm", font=F(26, "Bold"), fill=(230, 230, 240), anchor="lm")
        d.rectangle([x0 - 120, y0 - 3.8 * 60 * yrs, x0 - 70, y0], fill=acc)
        d.rectangle([x0 - 180, y0 - 4.2 * 60 * yrs, x0 - 130, y0], fill=(255, 200, 185))
        text(img, (x0 - 155, y0 - 4.2 * 60 * yrs - 28), "nail", 26, (255, 210, 195), w="Black", stroke=3, a=ease(yrs * 3))
        text(img, (x0 - 95, y0 - 3.8 * 60 * yrs - 28), "Moon", 26, acc, w="Black", stroke=3, a=ease(yrs * 3))
        text(img, (x0 - 40, 1150), f"Moon: +{3.8 * yrs:.1f} cm", 44, acc, w="Black", stroke=4)
        text(img, (W / 2, 1300), f"after {yrs:.2f} years", 40, (255, 255, 255), w="ExtraBold", stroke=4)
        text(img, (W / 2, 1380), "drawn by code · nail rate: Yaemsiri et al. 2010", 26, (200, 205, 225), w="Bold", stroke=3)
        return
    if mode == "ruler":
        k = 300; base = 1380; x0 = 700; d = ImageDraw.Draw(img)
        d.rectangle([x0 - 30, base - 2.5 * k, x0 + 30, base], fill=(240, 220, 120))
        for c in range(0, 26):
            L = 30 if c % 5 == 0 else 14
            d.line([(x0 - 30, base - c * k / 10), (x0 - 30 + L, base - c * k / 10)], fill=(30, 30, 30), width=3)
            if c % 5 == 0: d.text((x0 + 44, base - c * k / 10), f"{c / 10:.1f} m", font=F(26, "Bold"), fill=(230, 230, 240), anchor="lm")
        q = ease(bp / 0.8); hgt = 2.18 * q * k
        d.rectangle([x0 - 140, base - hgt, x0 - 60, base], fill=acc)
        # astronaut silhouette 1.80 m
        hx = 330; h = 1.8 * k; c = (220, 225, 240)
        d.ellipse([hx - 45, base - h, hx + 45, base - h + 90], fill=c); d.rounded_rectangle([hx - 70, base - h + 95, hx + 70, base - h * 0.45], 30, fill=c)
        d.rectangle([hx - 60, base - h * 0.45, hx - 12, base], fill=c); d.rectangle([hx + 12, base - h * 0.45, hx + 60, base], fill=c)
        d.rectangle([hx - 30, base - h + 25, hx + 30, base - h + 60], fill=(200, 160, 60))
        d.line([(hx - 120, base - h), (x0 - 30, base - h)], fill=(200, 205, 225), width=2)
        text(img, (hx, base - h - 40), "astronaut ~1.8 m", 32, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (W / 2, 1450), f"{int(1969 + 57 * q)}: +{2.18 * q:.2f} m", 54, acc, w="Black", stroke=4)
        return
    if mode == "ratio":
        q = ease(bp / 0.5); d = ImageDraw.Draw(img)
        ex, mx, yy = 120, 960, 800
        R.paste_c(img, R.earth_sprite(28, glow=None), ex, yy); R.paste_c(img, R.planet_sprite(8, (185, 185, 190)), mx, yy)
        d.line([(ex + 30, yy), (mx - 10, yy)], fill=(200, 205, 225), width=2)
        text(img, ((ex + mx) / 2, yy - 50), "384,400 km · to scale", 36, (255, 255, 255), w="ExtraBold", stroke=3)
        # magnifier
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([560, 900, 1000, 1340], fill=(8, 10, 24, 235), outline=acc + (255,), width=6); dl.line([(mx, yy + 10), (850, 905)], fill=acc + (200,), width=3)
        img.alpha_composite(lay)
        text(img, (780, 1060), "the 2.2 m drift", 34, acc, w="Black", a=q)
        text(img, (780, 1120), "0.000005 pixel", 46, (255, 255, 255), w="Black", a=q)
        text(img, (780, 1180), "at this scale", 30, (210, 215, 235), w="Bold", a=q)
        text(img, (330, 1120), "1 part in", 44, (255, 255, 255), w="Black", a=q, stroke=4)
        text(img, (330, 1190), "176 million", 54, acc, w="Black", a=q, stroke=4)
        text(img, (W / 2, 1440), "and it slows Earth's spin", 44, acc2, w="Black", stroke=4, a=ease((bp - 0.5) / 0.2))
        return

# ---------------- scale49: "geocorona" (the Moon orbits inside Earth's hydrogen halo, which reaches 630,000 km) ----------------
# ESA/SOHO (Baliukin et al. 2019, JGR Space Physics; SWAN data 1996–98): the geocorona reaches about 630,000 km, ~50 Earth diameters;
# about 0.2 hydrogen atoms per cm³ at the Moon's distance. Moon mean distance 384,400 km (NASA) -> 630,000 / 384,400 = 1.64×.
# Air at sea level: ~2.5e19 molecules per cm³ (Loschmidt). Apollo 16 (1972): first images of the geocorona, taken from the Moon with
# George Carruthers' far-ultraviolet camera. Modes: hook | thin | zoom | density | apollo | tail.
GC_C = (540, 930); GC_R = 520  # hook: 630,000 km = 520 px
_gch = {}
def _halo49(cx, cy, s, a=1.0, r_edge=630000.0):
    """hydrogen glow over the full frame; s = px per km; brightness follows log(r) (drawn far brighter than reality)"""
    key = (int(cx), int(cy), round(s, 9))
    if key not in _gch:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.hypot(xx - cx, yy - cy) / s
        r = np.maximum(r, 6371.0)
        I = 1 - np.log10(r / 6371.0) / math.log10(r_edge / 6371.0)
        I = np.clip(I, 0, 1) ** 0.55
        lay = np.zeros((H, W, 4), np.uint8); lay[..., 0] = 160; lay[..., 1] = 125; lay[..., 2] = 240
        lay[..., 3] = (I * 115).astype(np.uint8)
        if len(_gch) > 40: _gch.clear()
        _gch[key] = Image.fromarray(lay, "RGBA")
    im = _gch[key]
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    return im
def _scene49(img, th, t, cx, cy, s, a=1.0, labels=True):
    img.alpha_composite(_halo49(cx, cy, s, a))
    d = ImageDraw.Draw(img); acc = tuple(th["accent"])
    re_ = 630000 * s; rm = 384400 * s
    if re_ < 3000: _dashcircle(img, cx, cy, re_, acc, w=5, seg=3)
    if rm < 3000: d.ellipse([cx - rm, cy - rm, cx + rm, cy + rm], outline=(200, 200, 215), width=2)
    er = max(5, 6371 * s)
    R.paste_c(img, R.earth_sprite(int(er), glow=None), cx, cy, a)
    ang = -0.6 + t * 0.35; mx, my = cx + rm * math.cos(ang), cy + rm * math.sin(ang)
    if rm < 3000:
        R.paste_c(img, R.planet_sprite(max(8, int(1737 * s)), (200, 200, 206)), mx, my, a)
        if labels: text(img, (mx + 70, my - 30), "MOON", 34, (235, 235, 245), w="Black", stroke=3, a=a)
    if labels and re_ < 1400:
        text(img, (cx, cy + re_ - 40 if cy + re_ < 1500 else 1430), "edge of the hydrogen glow", 32, acc, w="ExtraBold", stroke=3, a=a)
        text(img, (cx + 40, cy + 45), "Earth (to scale)", 28, (190, 215, 255), w="Bold", stroke=3, a=a, anchor="lm")
def _hook49(img, th, t):
    _scene49(img, th, t, *GC_C, GC_R / 630000)
    text(img, (W / 2, 1480), "drawn by code · glow brightened to be visible", 26, (200, 200, 225), w="Bold", stroke=3)
def geocorona_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook49(img, th, t); return
    if mode == "thin":
        # side view of Earth's limb: 1 km = 1.6 px; surface at y = 1380
        k = 1.6; gy = 1380; Rpx = 6371 * k; cxl = W / 2; cyl = gy + Rpx
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        alt = (Rpx - np.hypot(xx - cxl, yy - cyl)) * -1 / k  # km above the surface
        air = np.clip(np.exp(-np.maximum(alt, 0) / 9.0), 0, 1) * (alt > 0)
        outer = np.clip(1 - np.log10(np.maximum(alt, 1) + 6371) / math.log10(636371), 0, 1) * 0 + (alt > 0) * 0.18 * ease(bp / 0.6)
        lay = np.zeros((H, W, 4), np.uint8); lay[..., 0] = (90 * air + 175 * outer * (1 - air)).astype(np.uint8)
        lay[..., 1] = (160 * air + 130 * outer * (1 - air)).astype(np.uint8); lay[..., 2] = 255
        lay[..., 3] = np.clip(air * 230 + outer * 255, 0, 255).astype(np.uint8)
        ground = alt <= 0; lay[ground] = (22, 55, 110, 255)
        img.alpha_composite(Image.fromarray(lay, "RGBA"))
        d = ImageDraw.Draw(img)
        for km, lab, col in ((100, "100 km · space officially starts", acc2), (400, "400 km · space station", (235, 235, 245))):
            y = gy - km * k
            for x0 in range(60, W - 60, 36): d.line([(x0, y), (x0 + 20, y)], fill=col, width=3)
            text(img, (80, y - 28), lab, 32, col, w="ExtraBold", stroke=3, anchor="lm")
        y = gy - 400 * k; x = 760
        d.rectangle([x - 70, y - 6, x + 70, y + 6], fill=(220, 220, 230)); d.rectangle([x - 110, y - 26, x - 75, y + 26], fill=(70, 110, 210)); d.rectangle([x + 75, y - 26, x + 110, y + 26], fill=(70, 110, 210))
        text(img, (W / 2, 470), "the faint hydrogen keeps going ↑", 40, acc, w="Black", stroke=4, a=ease((bp - 0.35) / 0.3))
        text(img, (W / 2, 1440), "to scale: 1 km = 1.6 px", 28, (200, 205, 225), w="Bold", stroke=3)
        return
    if mode == "zoom":
        q = easeio(bp / 0.85); z = 10 ** lerp(1.9, 0.0, q); s = GC_R / 630000 * z
        _scene49(img, th, t, *GC_C, s, labels=q > 0.95)
        far = 6371 + (GC_R * 1.25) / s
        if q <= 0.95: text(img, (W / 2, 1400), f"view width: {2 * 540 / s:,.0f} km", 40, (255, 255, 255), w="Black", stroke=4)
        if q > 0.95:
            text(img, (GC_C[0], GC_C[1] - GC_R + 50), "630,000 km", 44, acc, w="Black", stroke=4)
            text(img, (W / 2, 1480), "1.6× farther than the Moon", 40, acc2, w="ExtraBold", stroke=3)
        return
    if mode == "density":
        # two 1-cm cubes: sea level (packed) vs the Moon's distance (one atom per five cubes)
        d = ImageDraw.Draw(img); rng = random.Random(49)
        bx = [100, 980]; y0, y1 = 520, 900
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([bx[0], y0, bx[1], y1], 24, fill=(70, 130, 255, 60), outline=(140, 190, 255, 255), width=4)
        for _ in range(int(2600 * ease(bp / 0.3))):
            x, y = rng.uniform(bx[0] + 10, bx[1] - 10), rng.uniform(y0 + 10, y1 - 10); dl.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(170, 210, 255, 220))
        img.alpha_composite(lay)
        text(img, (W / 2, y0 - 40), "1 cm³ of air at sea level", 38, (190, 215, 255), w="ExtraBold", stroke=3)
        text(img, (W / 2, (y0 + y1) / 2), "25,000,000,000,000,000,000", 50, (255, 255, 255), w="Black", stroke=5)
        a2 = ease((bp - 0.45) / 0.25); yb = 1080
        text(img, (W / 2, yb - 45), "5 × 1 cm³ near the Moon", 38, acc, w="ExtraBold", stroke=3, a=a2)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(5):
            x = 110 + i * 176
            dl.rounded_rectangle([x, yb, x + 150, yb + 150], 16, fill=(150, 100, 255, int(50 * a2)), outline=acc + (int(255 * a2),), width=4)
            if i == 3 and int(t * 3) % 3 != 2:
                dl.ellipse([x + 66, yb + 66, x + 84, yb + 84], fill=(255, 240, 255, int(255 * a2)))
        img.alpha_composite(lay)
        text(img, (W / 2, yb + 210), "one hydrogen atom", 44, (255, 255, 255), w="Black", stroke=4, a=a2)
        return
    if mode == "apollo":
        # lunar ground + a gold far-UV camera on a tripod, Earth in the black sky wrapped in its violet halo
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rng = random.Random(16)
        dl.polygon([(0, 1150)] + [(x, 1135 + 14 * math.sin(x / 70)) for x in range(0, W + 1, 30)] + [(W, 1520), (0, 1520)], fill=(128, 126, 122, 255))
        for _ in range(60):
            x, y, r = rng.uniform(0, W), rng.uniform(1170, 1500), rng.uniform(4, 22); dl.ellipse([x - r, y - r * 0.35, x + r, y + r * 0.35], fill=(96, 94, 92, 255))
        img.alpha_composite(lay)
        ex, ey = 700, 620; q = ease(bp / 0.5)
        R.paste_c(img, R.radial(520, [(0, (180, 130, 255, int(200 * q))), (0.5, (160, 110, 255, int(90 * q))), (1, (140, 90, 255, 0))]), ex, ey)
        R.paste_c(img, R.earth_sprite(48, glow=None, light=(-0.9, 0.1)), ex, ey)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        cx, cy = 330, 1060
        for dx in (-70, 0, 70): dl.line([(cx, cy), (cx + dx, cy + 130)], fill=(200, 200, 205, 255), width=6)
        dl.polygon([(cx - 80, cy - 40), (cx + 60, cy - 110), (cx + 95, cy - 50), (cx - 45, cy + 20)], fill=(215, 170, 60, 255))
        dl.ellipse([cx + 52, cy - 112, cx + 112, cy - 46], fill=(40, 40, 60, 255), outline=(240, 230, 200, 255), width=4)
        img.alpha_composite(lay)
        text(img, (cx, cy + 190), "far-ultraviolet camera", 30, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (ex, ey + 300), "Earth's glow, seen from the Moon", 36, acc, w="Black", stroke=4, a=q)
        text(img, (W / 2, 1460), "Apollo 16 · April 1972 · drawn by code", 34, (255, 255, 255), w="Black", stroke=4)
        return

# ---------------- scale50: "comabloom" (comet 17P/Holmes, a 3.4 km core, blew up a cloud wider than the Sun) ----------------
# NASA/Hubble: nucleus ~3.4 km across. U. Hawaii IfA (Stevenson, Kleyna, Lacerda), NASA APOD 21 Nov 2007: coma ~1.4 million km wide
# on 9 Nov 2007; Sun 1,391,400 km (NASA). Outburst 23–24 Oct 2007: from ~17th to ~2nd–3rd magnitude in about 42 h, roughly a
# million times brighter (Stevenson & Jewitt 2012). Own calc: 1.4e6 / 3.4 = 412,000× -> a 1 mm grain makes a 412 m cloud.
# Holmes was in the constellation Perseus. Modes: hook | burst | grow | grain | core | tail.
HM_SUN, HM_COMA = (285, 860), (795, 860); HM_K = 235 / 695700  # px per km (Sun radius = 235 px)
_cm = {}
def _coma50(r, a=1.0):
    r = max(4, int(r)); key = r
    if key not in _cm:
        S = 2 * r + 40; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); d = np.hypot(xx - S / 2, yy - S / 2) / r
        I = np.clip(1 - d, 0, 1) ** 0.8 * 0.75 + np.exp(-d * 9) * 0.6 + np.clip(1 - np.abs(d - 0.97) / 0.05, 0, 1) * 0.35
        out = np.zeros((S, S, 4), np.float32); out[..., 0] = 200 + 55 * np.exp(-d * 6); out[..., 1] = 255; out[..., 2] = 190 + 50 * np.exp(-d * 6)
        out[..., 3] = np.clip(I, 0, 1) * 235 * (d < 1.03)
        if len(_cm) > 60: _cm.clear()
        _cm[key] = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")
    im = _cm[key]
    return im
def _sun50(img, c, r, a=1.0):
    # hard-edged disc with limb darkening (no glow: a glow makes it look bigger than its true scale)
    R.paste_c(img, R.radial(int(2 * r) + 2, [(0, (255, 245, 200, 255)), (0.7, (255, 205, 100, 255)), (0.985, (240, 140, 40, 255)), (1, (240, 140, 40, 0))]), *c, a)
def _hook50(img, th, t):
    _sun50(img, HM_SUN, 695700 * HM_K)
    R.paste_c(img, _coma50(700000 * HM_K * (1 + 0.006 * math.sin(t * 3))), *HM_COMA)
    d = ImageDraw.Draw(img); x, y = HM_COMA
    d.ellipse([x - 9, y - 9, x + 9, y + 9], outline=(255, 90, 90), width=3)
    text(img, (HM_SUN[0], 1150), "THE SUN", 40, (255, 210, 120), w="Black", stroke=4)
    text(img, (HM_SUN[0], 1200), "1.39 million km", 32, (255, 255, 255), w="ExtraBold", stroke=3)
    text(img, (HM_COMA[0], 1150), "COMET HOLMES", 40, tuple(th["accent"]), w="Black", stroke=4)
    text(img, (HM_COMA[0], 1200), "1.4 million km", 32, (255, 255, 255), w="ExtraBold", stroke=3)
    text(img, (W / 2, 1290), "same scale · Nov 2007 · drawn by code", 28, (200, 205, 225), w="Bold", stroke=3)
    text(img, (x, y + 42), "core: 3.4 km", 26, (255, 150, 150), w="Black", stroke=3)
def _nucleus50(img, cx, cy, r, t, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(50)
    pts = [(cx + r * (1 + 0.18 * math.sin(3 * k * 0.26 + 1) + 0.1 * math.cos(5 * k * 0.26)) * math.cos(k * 0.26) * 1.25,
            cy + r * (1 + 0.15 * math.cos(2 * k * 0.26)) * math.sin(k * 0.26) * 0.85) for k in range(25)]
    d.polygon(pts, fill=(70, 66, 62, int(255 * a)))
    for _ in range(14):
        x, y, rr = cx + rng.uniform(-0.8, 0.8) * r, cy + rng.uniform(-0.5, 0.5) * r, rng.uniform(0.05, 0.14) * r
        d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=(45, 42, 40, int(255 * a)))
    for j in range(5):  # jets
        an = -1.9 + j * 0.45 + 0.05 * math.sin(t * 4 + j); L = r * (1.6 + 0.3 * math.sin(t * 5 + j))
        x0, y0 = cx + r * 0.9 * math.cos(an), cy + r * 0.7 * math.sin(an)
        for w_, al_ in ((int(r * 0.35), 40), (int(r * 0.18), 70), (int(r * 0.07), 120)):
            d.line([(x0, y0), (x0 + L * math.cos(an), y0 + L * math.sin(an))], fill=(200, 255, 210, int(al_ * a)), width=w_)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(9)))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon(pts, fill=(70, 66, 62, int(255 * a)))
    for _ in range(14):
        x, y, rr = cx + rng.uniform(-0.8, 0.8) * r, cy + rng.uniform(-0.5, 0.5) * r, rng.uniform(0.05, 0.14) * r
        d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=(45, 42, 40, int(255 * a)))
    img.alpha_composite(lay)
def comabloom_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook50(img, th, t); return
    if mode == "burst":
        # night sky in Perseus; the comet goes from a faint dot to a bright ball
        q = easeio(bp / 0.85); d = ImageDraw.Draw(img)
        per = [(250, 520), (360, 600), (450, 700), (540, 760), (620, 880), (520, 960), (700, 720), (820, 640)]
        for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (3, 6), (6, 7)): d.line([per[a_], per[b_]], fill=(90, 110, 160), width=2)
        for p in per: R.paste_c(img, R.radial(26, [(0, (255, 255, 255, 255)), (1, (200, 210, 255, 0))]), *p)
        text(img, (250, 480), "Perseus", 30, (160, 175, 215), w="Bold")
        mag = lerp(17.0, 2.0, q); f = 10 ** (0.4 * (17.0 - mag))
        cx, cy = 700, 1010; r = 8 + 70 * q
        R.paste_c(img, _coma50(r), cx, cy, min(1.0, 0.15 + q))
        text(img, (W / 2, 1230), f"× {f:,.0f} brighter", 62, acc, w="Black", stroke=4)
        text(img, (W / 2, 1310), f"{42 * q:4.1f} hours · 23–25 Oct 2007", 38, (255, 255, 255), w="ExtraBold", stroke=3)
        if q > 0.75: text(img, (cx, cy + r + 50), "naked eye!", 40, acc2, w="Black", stroke=4, a=ease((q - 0.75) / 0.2))
        return
    if mode == "grow":
        q = easeio(bp / 0.9); km = 1.4e6 * q; c = (W / 2, 860)
        _dashcircle(img, c[0], c[1], 695700 * HM_K * 1.45, (255, 200, 90), w=4, seg=3)
        R.paste_c(img, _coma50(km / 2 * HM_K * 1.45), *c)
        text(img, (c[0], c[1] - 695700 * HM_K * 1.45 - 34), "the Sun's width (same scale)", 30, (255, 210, 120), w="ExtraBold", stroke=3)
        # row of Earths to scale along the bottom (12,742 km each)
        d = ImageDraw.Draw(img); ek = 12742 * HM_K * 1.45; x0 = c[0] - 1.4e6 / 2 * HM_K * 1.45
        n = int(110 * q)
        for i in range(n): d.ellipse([x0 + i * ek, 1260, x0 + (i + 1) * ek - 0.5, 1260 + ek], fill=(90, 150, 255))
        text(img, (W / 2, 1320), f"{n} Earths across", 34, (190, 215, 255), w="ExtraBold", stroke=3)
        day = int(lerp(24, 40, q)); dd = f"{day} Oct 2007" if day <= 31 else f"{day - 31} Nov 2007"
        text(img, (W / 2, 1420), f"{km:,.0f} km · {dd}", 46, (255, 255, 255), w="Black", stroke=4)
        return
    if mode == "grain":
        # 1 mm grain of sand -> a 412 m cloud; four football fields (105 m) beside it, top view, 1 m = 1.6 px
        k = 1.6; c = (W / 2, 830); q = ease(bp / 0.6)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(4):  # four pitches end to end (4 × 105 m = 420 m)
            x = c[0] - 2 * 105 * k + i * 105 * k
            dl.rectangle([x + 2, c[1] - 34 * k, x + 105 * k - 2, c[1] + 34 * k], fill=(50, 130, 70, 200), outline=(230, 240, 230, 220), width=2)
            dl.line([(x + 52.5 * k, c[1] - 34 * k), (x + 52.5 * k, c[1] + 34 * k)], fill=(230, 240, 230, 200), width=2)
        img.alpha_composite(lay)
        R.paste_c(img, _coma50(206 * k * q), *c, 0.75)
        d = ImageDraw.Draw(img); d.ellipse([c[0] - 7, c[1] - 7, c[0] + 7, c[1] + 7], fill=(255, 215, 150), outline=(0, 0, 0), width=2)
        text(img, (c[0] + 30, c[1] - 30), "1 mm grain (dot enlarged)", 30, (255, 225, 170), w="Black", stroke=3, anchor="lm")
        text(img, (W / 2, 1250), f"cloud: {412 * q:,.0f} m wide", 56, acc, w="Black", stroke=4)
        text(img, (W / 2, 1330), "≈ 4 football fields", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "core":
        _nucleus50(img, W / 2, 820, 170, t)
        d = ImageDraw.Draw(img); x0, x1 = W / 2 - 212, W / 2 + 212
        d.line([(x0, 1070), (x1, 1070)], fill=acc, width=5)
        for xx in (x0, x1): d.line([(xx, 1055), (xx, 1085)], fill=acc, width=5)
        text(img, (W / 2, 1120), "3.4 km", 48, acc, w="Black", stroke=4)
        # walker crossing in ~45 min at 4.5 km/h
        q = (t / max(1.0, dur)) ; wx = lerp(x0, x1, q); wy = 1035
        d.ellipse([wx - 7, wy - 32, wx + 7, wy - 18], fill=(255, 255, 255)); d.line([(wx, wy - 18), (wx, wy)], fill=(255, 255, 255), width=4)
        d.line([(wx, wy), (wx - 8 * math.sin(t * 8), wy + 16)], fill=(255, 255, 255), width=4); d.line([(wx, wy), (wx + 8 * math.sin(t * 8), wy + 16)], fill=(255, 255, 255), width=4)
        text(img, (W / 2, 1260), f"walk across: {45 * q:2.0f} min", 46, (255, 255, 255), w="Black", stroke=4)
        text(img, (W / 2, 1330), "drawn by code · walker not to scale", 26, (200, 205, 225), w="Bold", stroke=3)
        return

# ---- scale51: "pyramids" — the Sun turns 4.26 million tonnes of mass into light every second (L = 3.828e26 W / c²), one Great Pyramid
# (~5.9 million t, estimate) every 1.39 s; 62,000 a day; ~100 Earths in 4.6 billion years at today's rate = 0.03% of the Sun.
# modes: hook / tail (Sun above a desert pyramid that dissolves upward into light, cycle = 1.385 s real time) | emc (core cutaway + E = mc²
# + live tonnes counter) | clock (stopwatch + 3×4 pyramid grid vanishing at real pace) | day (24-hour dial + pyramid-dot counter to
# 62,372) | earths (10×10 Earth grid being pulled into the Sun + mass bar 333,000 Earths with a 0.03% sliver in a magnifier).
PY_SUN = (540, 700); PY_T = 1.3852
def _pyr51(img, cx, by, w, frac=1.0, a=1.0, col=(214, 178, 112)):
    """pyramid of base w px on ground line by; frac = remaining height fraction (dissolves from the top)"""
    if frac <= 0.01 or a <= 0: return
    h = w * 0.64; top = by - h * frac; half = w / 2
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    wt = half * (1 - frac)  # width at the cut
    d.polygon([(cx - half, by), (cx, by), (cx, top), (cx - wt, top)], fill=col + (int(255 * a),))
    d.polygon([(cx, by), (cx + half, by), (cx + wt, top), (cx, top)], fill=tuple(int(c * 0.68) for c in col) + (int(255 * a),))
    for k in range(1, 9):  # courses of stone
        y = by - h * k / 9
        if y < top: break
        x = half * (1 - k / 9); d.line([(cx - x, y), (cx + x, y)], fill=(120, 96, 60, int(120 * a)), width=1)
    img.alpha_composite(lay)
def _desert51(img, y0=1180, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle([0, y0, W, 1560], fill=(92, 66, 40, int(255 * a)))
    d.polygon([(0, y0 + 20), (300, y0 - 10), (700, y0 + 15), (W, y0 - 5), (W, y0 + 60), (0, y0 + 60)], fill=(120, 88, 52, int(255 * a)))
    img.alpha_composite(lay)
def _sunbig51(img, c, r, t, a=1.0):
    R.paste_c(img, R.radial(int(r * 2.6), [(0, (255, 250, 220, 255)), (0.36, (255, 215, 110, 255)), (0.385, (250, 160, 50, 255)), (0.4, (255, 150, 40, 120)), (1, (255, 120, 30, 0))]), *c, a)
def _stream51(img, src, dst, t, a=1.0, n=60, col=(255, 225, 150)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(51)
    for i in range(n):
        ph = (t * 0.7 + rng.random()) % 1.0; sx = src[0] + rng.uniform(-60, 60); x = lerp(sx, dst[0] + rng.uniform(-40, 40), ph); y = lerp(src[1], dst[1], ph)
        rr = 3 + 3 * (1 - ph); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col + (int(220 * a * (1 - ph * 0.6)),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
def _hook51(img, th, t):
    _sunbig51(img, PY_SUN, 250, t)
    _desert51(img)
    frac = 1 - (t % PY_T) / PY_T
    _stream51(img, (540, 1120), (540, 950), t, a=0.9)
    _pyr51(img, 540, 1250, 300, frac)
    text(img, (540, 1300), "≈ 1 Great Pyramid every 1.4 seconds", 40, (255, 255, 255), w="Black", stroke=4)
    text(img, (540, 1352), "Sun and pyramid not to scale · drawn by code", 24, (220, 210, 190), w="Bold", stroke=3)
def pyramids_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _hook51(img, th, t); return
    if mode == "emc":
        c = (540, 820); _sunbig51(img, c, 330, t)
        R.paste_c(img, R.radial(300, [(0, (255, 255, 255, 255)), (0.5, (255, 250, 210, 200)), (1, (255, 230, 150, 0))]), *c, 0.7 + 0.3 * math.sin(t * 9) ** 2)
        d = ImageDraw.Draw(img); d.ellipse([c[0] - 100, c[1] - 100, c[0] + 100, c[1] + 100], outline=(255, 255, 255), width=3)
        text(img, (c[0] + 180, c[1] - 150), "the core: fusion", 32, (255, 255, 255), w="Black", stroke=4, anchor="lm")
        text(img, (540, 1250), "E = mc²", 96, acc2, w="Black", stroke=5)
        n = t * 4.259
        text(img, (540, 1370), f"{n:,.2f} million tonnes gone", 46, (255, 255, 255), w="Black", stroke=4)
        text(img, (540, 1430), f"in {t:4.1f} s", 36, (220, 220, 235), w="ExtraBold", stroke=3)
        return
    if mode == "clock":
        # 4×3 grid of pyramids; one vanishes every 1.385 s of real time, stopwatch on top
        gone = t / PY_T; d = ImageDraw.Draw(img)
        cx, cy, r = 540, 560, 120
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=8); d.rectangle([cx - 18, cy - r - 30, cx + 18, cy - r - 8], fill=(255, 255, 255))
        ang = -math.pi / 2 + 2 * math.pi * (t % 60) / 60 * 6
        d.line([(cx, cy), (cx + (r - 20) * math.cos(ang), cy + (r - 20) * math.sin(ang))], fill=acc, width=6)
        text(img, (cx, cy + r + 50), f"{t:4.1f} s", 52, (255, 255, 255), w="Black", stroke=4)
        for i in range(12):
            x = 210 + (i % 4) * 220; y = 1000 + (i // 4) * 150
            f = 1.0 - max(0.0, min(1.0, gone - i))
            _pyr51(img, x, y, 150, f, a=1.0 if f > 0.01 else 0)
            if f < 0.99 and f > 0.01: _stream51(img, (x, y - 40), (x, y - 160), t, a=0.6, n=12)
        text(img, (540, 1440), f"pyramids gone: {int(gone):d}", 50, acc, w="Black", stroke=4)
        return
    if mode == "day":
        q = easeio(bp / 0.9); n = int(62372 * q); d = ImageDraw.Draw(img)
        cx, cy, r = 540, 760, 260
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(90, 100, 140), width=6)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * q, fill=acc2 + (120,)); img.alpha_composite(lay)
        for h in range(0, 24, 3):
            an = -math.pi / 2 + 2 * math.pi * h / 24; d.text((cx + (r + 34) * math.cos(an), cy + (r + 34) * math.sin(an)), f"{h:02d}h", font=F(26, "Bold"), fill=(200, 205, 225), anchor="mm")
        _pyr51(img, cx, cy + 60, 180, 1.0 - (t % PY_T) / PY_T)
        text(img, (540, 1180), f"{n:,} pyramids", 84, acc, w="Black", stroke=5)
        text(img, (540, 1270), f"in {24 * q:4.1f} hours", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "earths":
        q = easeio(bp / 0.85); c = (540, 640); _sunbig51(img, c, 170, t)
        e = R.earth24(16)
        for i in range(100):
            gx, gy = 240 + (i % 10) * 66, 930 + (i // 10) * 40
            p = max(0.0, min(1.0, q * 1.3 - i / 130))
            x, y = lerp(gx, c[0], p), lerp(gy, c[1], p)
            if p < 0.98: R.paste_c(img, e, x, y, 1 - p * 0.8)
        text(img, (540, 870), f"lost so far: ~{int(103 * q):d} Earths of mass", 42, (255, 255, 255), w="Black", stroke=4)
        # bar: the Sun = 333,000 Earths; 100 Earths = 0.03%
        y = 1400; d = ImageDraw.Draw(img); x0, x1 = 90, W - 90
        d.rectangle([x0, y - 22, x1, y + 22], fill=(255, 190, 80)); d.rectangle([x1 - 3, y - 22, x1, y + 22], fill=(40, 40, 60))
        text(img, (540, y - 60), "the Sun's mass: 333,000 Earths", 34, acc2, w="Black", stroke=3)
        text(img, (x1, y + 60), "↑ 0.03% lost (a sliver 0.3 px wide)", 30, (255, 255, 255), w="ExtraBold", stroke=3, anchor="rm")
        return

# ---- scale52: "neptune" — 57 Earths fit inside Neptune (NASA NSSDC volume ratio 57.74), yet it weighs only 17.15 Earths and gravity at
# the 1-bar cloud tops is 11.15 m/s² = 1.14 g, because the cloud tops sit 3.88 Earth radii from the centre (17.15 / 3.88² = 1.14).
# modes: hook / tail (glass Neptune with a 3D pile of 57 Earths inside, depth-sorted; "by volume") | fill (Earths drop into the glass one
# by one, counter to 57.7) | bars (three bars on ONE linear scale: volume 57.7×, mass 17.1×, gravity 1.14× = a sliver) | why (Earth and
# Neptune to scale with a person on each surface, distance-to-centre arrows, 17.15 ÷ 3.88² = 1.14) | weigh (bathroom scale, display
# counts 70.0 -> 79.6 kg).
NP_C = (540, 820); NP_R = 330
_np_pile = {}
def _np_positions(n=57, R0=1.0, rb=0.205, seed=52):
    """n points in a unit sphere relaxed by soft repulsion (deterministic); returns (x, y, z) arrays sorted back-to-front"""
    if n in _np_pile: return _np_pile[n]
    rng = np.random.default_rng(seed); p = rng.normal(size=(n, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; p *= rng.random(n)[:, None] ** (1 / 3) * (R0 - rb)
    for _ in range(300):
        dlt = p[:, None, :] - p[None, :, :]; dist = np.linalg.norm(dlt, axis=2) + np.eye(n)
        push = np.clip(2 * rb - dist, 0, None)[..., None] * dlt / dist[..., None]
        p += 0.25 * push.sum(axis=1)
        nr = np.linalg.norm(p, axis=1); over = nr > R0 - rb; p[over] *= ((R0 - rb) / nr[over])[:, None]
    p = p[np.argsort(p[:, 2])]; _np_pile[n] = p; return p
def _np_glass(img, c, r, a=1.0, back=True):
    """Neptune as a blue glass globe: back half = tinted disc, front = rim light + highlight"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if back:
        R.paste_c(img, R.radial(int(r * 2.9), [(0, (80, 140, 255, 90)), (0.66, (60, 110, 255, 40)), (1, (40, 80, 255, 0))]), *c, a)
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(40, 80, 190, int(120 * a)))
        for k in range(-4, 5):  # faint bands
            y = c[1] + k * r * 0.2; hw = math.sqrt(max(0, r * r - (y - c[1]) ** 2))
            d.line([(c[0] - hw, y), (c[0] + hw, y)], fill=(120, 170, 255, int(40 * a)), width=6)
    else:
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=(150, 200, 255, int(230 * a)), width=6)
        d.arc([c[0] - r * 0.85, c[1] - r * 0.85, c[0] + r * 0.85, c[1] + r * 0.85], 200, 250, fill=(255, 255, 255, int(110 * a)), width=8)
    img.alpha_composite(lay)
def _np_pile_draw(img, c, r, nshow, t, a=1.0, drop=None):
    p = _np_positions(); rb = 0.205; er = int(r * rb)
    e = R.earth24(er)
    for i, (x, y, z) in enumerate(p):
        if i >= int(nshow): continue
        sx, sy = c[0] + x * r + 0.05 * z * r * math.sin(t * 0.6), c[1] + y * r
        if drop is not None and i == int(nshow) - 1 and drop < 1: sy = lerp(c[1] - r - 260, sy, easeio(drop))
        sh = 0.55 + 0.45 * (z / (1 - rb) + 1) / 2  # depth shading: back ones darker
        spr = e if sh > 0.97 else Image.fromarray((np.asarray(e, np.float32) * np.array([sh, sh, sh, 1.0])).astype(np.uint8), "RGBA")
        R.paste_c(img, spr, sx, sy, a)
def _np_hook(img, th, t, a=1.0):
    _np_glass(img, NP_C, NP_R, a); _np_pile_draw(img, NP_C, NP_R, 57, t, a); _np_glass(img, NP_C, NP_R, a, back=False)
    text(img, (540, 1205), "NEPTUNE = 57.7 EARTHS BY VOLUME", 44, (255, 255, 255), w="Black", stroke=4, a=a)
    text(img, (540, 1262), "Earths shown smaller so the pile fits · drawn by code", 24, (200, 210, 235), w="Bold", stroke=3, a=a)
def _np_person(d, x, y, h, col=(255, 255, 255), up=-1):
    """stick figure standing on (x, y), head away from the centre (up = -1: head toward -y)"""
    hd = h * 0.16; d.ellipse([x - hd, y + up * h - hd, x + hd, y + up * h + hd], fill=col)
    d.line([(x, y + up * (h - hd)), (x, y + up * h * 0.45)], fill=col, width=max(2, int(h * 0.07)))
    d.line([(x, y + up * h * 0.45), (x - h * 0.18, y)], fill=col, width=max(2, int(h * 0.07))); d.line([(x, y + up * h * 0.45), (x + h * 0.18, y)], fill=col, width=max(2, int(h * 0.07)))
    d.line([(x - h * 0.22, y + up * h * 0.75), (x + h * 0.22, y + up * h * 0.75)], fill=col, width=max(2, int(h * 0.06)))
def neptune_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _np_hook(img, th, t); return
    if mode == "fill":
        n = min(57.74, 1 + 56.74 * easeio(bp / 0.85)); k = int(n)
        _np_glass(img, NP_C, NP_R); _np_pile_draw(img, NP_C, NP_R, max(1, k), t, drop=(n - k) if k < 57 else None); _np_glass(img, NP_C, NP_R, back=False)
        # one Earth TO SCALE beside the counter: radius ratio 3.883
        er = NP_R / 3.883; R.paste_c(img, R.earth24(int(er)), 170, 1290)
        text(img, (170, 1395), "Earth, to scale", 28, (200, 215, 255), w="Black", stroke=3)
        text(img, (650, 1250), f"{n:4.1f}", 120, acc, w="Black", stroke=5)
        text(img, (650, 1345), "Earths of volume", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (650, 1400), "3.9× wider → 3.9³ ≈ 58× the room", 30, acc2, w="Bold", stroke=3)
        return
    if mode == "bars":
        rows = [("VOLUME", 57.74, "57.7×", (110, 170, 255)), ("MASS", 17.15, "17.1×", (170, 140, 255)), ("GRAVITY", 1.14, "1.14×", acc)]
        x0, x1 = 90, W - 90; k = (x1 - x0) / 60.0
        R.paste_c(img, R.gas28(150, "neptune"), 540, 600)
        for i, (lab, val, s, col) in enumerate(rows):
            q = easeio((bp - i * 0.22) / 0.4); y = 900 + i * 190; d = ImageDraw.Draw(img)
            d.text((x0, y - 50), lab, font=F(40, "Black"), fill=(255, 255, 255), anchor="lm")
            d.rounded_rectangle([x0, y - 22, x1, y + 22], 10, fill=(40, 44, 70))
            w_ = max(4, val * k * q); d.rounded_rectangle([x0, y - 22, x0 + w_, y + 22], 10, fill=col)
            d.text((x1, y - 50), s if q > 0.05 else "", font=F(44, "Black"), fill=col, anchor="rm")
        text(img, (540, 1480), "Neptune ÷ Earth · one scale for all three", 30, (200, 205, 225), w="Bold", stroke=3)
        return
    if mode == "why":
        d = ImageDraw.Draw(img); s = 34.0 / 6371 * 1.0  # px per km: Earth r = 34 px... keep Neptune r = 132 px (3.88×)
        ec, nc = (175, 960), (680, 960); er, nr = 68, 264
        R.paste_c(img, R.earth24(er), *ec); R.paste_c(img, R.gas28(nr, "neptune"), *nc)
        q = easeio(bp / 0.6); d = ImageDraw.Draw(img)
        _np_person(d, ec[0], ec[1] - er, 46); _np_person(d, nc[0], nc[1] - nr, 46)
        for (c, r_, lab) in ((ec, er, "1"), (nc, nr, "3.88")):
            d.line([(c[0], c[1]), (c[0], c[1] - r_ * q)], fill=acc, width=5); d.ellipse([c[0] - 6, c[1] - 6, c[0] + 6, c[1] + 6], fill=acc)
            d.text((c[0] + 14, c[1] - r_ * 0.5), lab, font=F(44, "Black"), fill=acc, anchor="lm")
        text(img, (ec[0], ec[1] + er + 50), "EARTH", 36, (150, 200, 255), w="Black", stroke=3); text(img, (nc[0], nc[1] + nr + 50), "NEPTUNE", 36, (150, 200, 255), w="Black", stroke=3)
        text(img, (540, 560), "distance to the centre, in Earth radii", 32, (220, 225, 240), w="Bold", stroke=3)
        q2 = ease((bp - 0.45) / 0.3)
        text(img, (540, 1340), "17.15 ÷ 3.88²", 76, (255, 255, 255), w="Black", stroke=5, a=q2)
        text(img, (540, 1435), "= 1.14 g", 76, acc, w="Black", stroke=5, a=ease((bp - 0.6) / 0.3))
        return
    if mode == "weigh":
        d = ImageDraw.Draw(img); q = easeio((bp - 0.15) / 0.6); kg = 70.0 + 9.6 * q
        # floor of cloud tops
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(14): dl.ellipse([-200 + k * 110, 1180 + (k % 3) * 12, 60 + k * 110, 1300 + (k % 3) * 12], fill=(90, 140, 230, 150))
        dl.rectangle([0, 1250, W, 1500], fill=(60, 100, 200, 170)); img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([330, 1120, 750, 1200], 24, fill=(235, 238, 245), outline=(120, 130, 150), width=4)
        d.rounded_rectangle([470, 1135, 610, 1185], 10, fill=(20, 30, 30))
        d.text((540, 1160), f"{kg:4.1f}", font=F(40, "Black"), fill=(120, 255, 170), anchor="mm")
        _np_person(d, 540, 1125, 330, (255, 255, 255))
        text(img, (540, 520), "on Neptune's cloud tops (the 1-bar level)", 32, (220, 225, 240), w="Bold", stroke=3)
        text(img, (540, 1380), "70 kg on Earth → %.0f kg here" % kg, 50, acc, w="Black", stroke=4)
        text(img, (540, 1440), "+14% · no solid ground to stand on", 32, (255, 255, 255), w="ExtraBold", stroke=3)
        return

# ---- scale53: "sunrow" — 107 Suns fit side by side between Earth and the Sun (1 AU 149,597,871 km ÷ the Sun's diameter 1,391,400 km = 107.5).
# Light crosses one Sun-width in 4.64 s, the whole gap in 499 s (8 min 19 s). The Sun spans ~0.53° of sky, so 2π × 107.5 ≈ 675 Suns ring a
# full circle around you. Everything in the column is TO SCALE (1 AU = 1,120 px: Sun 10.4 px, Earth 0.1 px drawn as a marked dot).
# modes: hook / tail (column of 107 Sun beads + magnifier) | row (beads drop in from the Sun downwards, counter) | earth (one bead blown
# up: 109 Earths across its face) | light (photon runs down the column, clock 0 -> 8:19, Sun counter) | sky (night horizon, ring of 675
# Suns around a stick figure, counter).
SR_X, SR_Y0, SR_Y1 = 400, 380, 1500
SR_N = 107.5
def _sr_y(k): return lerp(SR_Y0, SR_Y1, k / SR_N)
def _sr_col(img, n, t, a=1.0):
    d = ImageDraw.Draw(img); bead = (SR_Y1 - SR_Y0) / SR_N
    d.line([(SR_X, SR_Y0), (SR_X, SR_Y1)], fill=(70, 70, 100), width=2)
    glow = R.radial(int(bead * 3.2), [(0, (255, 240, 200, 255)), (0.3, (255, 200, 90, 255)), (0.33, (255, 160, 50, 140)), (1, (255, 120, 30, 0))])
    for k in range(int(n)):
        R.paste_c(img, glow, SR_X, SR_Y0 + bead * (k + 0.5), a)
    d = ImageDraw.Draw(img)
    d.text((SR_X - 40, SR_Y0 + 4), "THE SUN", font=F(34, "Black"), fill=(255, 210, 120), anchor="rm")
    # Earth: 0.1 px -> marked dot + ring
    d.ellipse([SR_X - 3, SR_Y1 + 6, SR_X + 3, SR_Y1 + 12], fill=(120, 180, 255)); K.dashed_circle(d, SR_X, SR_Y1 + 9, 22, (120, 180, 255), 3)
    d.text((SR_X - 40, SR_Y1 + 9), "EARTH (0.1 px)", font=F(34, "Black"), fill=(140, 190, 255), anchor="rm")
def _sr_lens(img, t, a=1.0, ky=30):
    """magnifier: 4 beads around index ky blown up 30×"""
    cx, cy, r = 790, 950, 210; bead = (SR_Y1 - SR_Y0) / SR_N; yb = SR_Y0 + bead * (ky + 0.5)
    d = ImageDraw.Draw(img); d.line([(SR_X + 12, yb), (cx - r * 0.95, cy - r * 0.3)], fill=(200, 205, 225), width=3)
    d.ellipse([SR_X - 14, yb - 3 * bead, SR_X + 14, yb + 3 * bead], outline=(200, 205, 225), width=3)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    lay = Image.new("RGBA", img.size, (6, 6, 18, 255)); sb = 2 * r / 4.2
    for k in range(-2, 3): R.paste_c(lay, R.sun_sprite(int(sb / 2)), cx, cy + k * sb)
    img.paste(lay, (0, 0), Image.fromarray((np.asarray(m) * a).astype(np.uint8)))
    d = ImageDraw.Draw(img); d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(230, 235, 250), width=6)
    text(img, (cx, cy + r + 40), "zoom: Suns touching", 30, (230, 235, 250), w="Black", stroke=3, a=a)
def sunrow_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"):
        _sr_col(img, 108, t); _sr_lens(img, t)
        py = lerp(SR_Y0, SR_Y1, (t * 0.35) % 1.0); R.paste_c(img, R.radial(50, [(0, (255, 255, 255, 255)), (0.4, acc2 + (180,)), (1, acc2 + (0,))]), SR_X, py)
        text(img, (790, 1290), "all to scale · drawn by code", 26, (200, 205, 225), w="Bold", stroke=3)
        return
    if mode == "row":
        n = min(SR_N, SR_N * easeio(bp / 0.85) + 1); _sr_col(img, n, t)
        text(img, (780, 820), f"{min(107.5, n):5.1f}", 130, acc, w="Black", stroke=5)
        text(img, (780, 920), "Suns, side by side", 42, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (780, 990), "149.6 million km ÷ 1.39 million km", 28, acc2, w="Bold", stroke=3)
        return
    if mode == "earth":
        c = (540, 820); r = 420; R.paste_c(img, R.sun_sprite(r), *c)
        q = easeio(bp / 0.7); n = int(109 * q); er = r / 109.2; d = ImageDraw.Draw(img)
        for i in range(n):
            x = c[0] - r + er * (2 * i + 1); d.ellipse([x - er, c[1] - er, x + er, c[1] + er], fill=(40, 110, 255), outline=(220, 235, 255))
        d.line([(c[0] - r, c[1] + 26), (c[0] + r, c[1] + 26)], fill=(255, 255, 255), width=3)
        text(img, (540, 1340), f"{n} Earths across ONE Sun", 52, (255, 255, 255), w="Black", stroke=5)
        text(img, (540, 1430), "and the gap holds 107 of these", 46, acc, w="Black", stroke=4, a=ease((bp - 0.55) / 0.3))
        return
    if mode == "light":
        _sr_col(img, 108, t); q = min(1.0, bp / 0.9); sec = 499.0 * q; py = lerp(SR_Y0, SR_Y1, q)
        R.paste_c(img, R.radial(90, [(0, (255, 255, 255, 255)), (0.35, acc2 + (220,)), (1, acc2 + (0,))]), SR_X, py)
        text(img, (770, 760), f"{int(sec // 60)}:{int(sec % 60):02d}", 140, acc2, w="Black", stroke=5)
        text(img, (770, 870), "light travel time", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (770, 960), f"Suns crossed: {min(107, int(sec / 4.64))}", 44, acc, w="Black", stroke=4)
        text(img, (770, 1030), "4.6 s per Sun · sped up", 30, (210, 215, 235), w="Bold", stroke=3)
        return
    if mode == "sky":
        d = ImageDraw.Draw(img); c = (540, 1080); r = 430; q = easeio(bp / 0.85); n = int(675 * q)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(n):
            an = -math.pi / 2 + 2 * math.pi * i / 675.5; x, y = c[0] + r * math.cos(an), c[1] + r * math.sin(an)
            dl.ellipse([x - 2.1, y - 2.1, x + 2.1, y + 2.1], fill=(255, 205, 100, 255))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6))); img.alpha_composite(lay)
        d = ImageDraw.Draw(img)
        d.rectangle([0, c[1] + 2, W, c[1] + 6], fill=(60, 80, 70)); _np_person(d, c[0], c[1], 90)
        text(img, (540, 1230), f"{n} Suns", 110, acc, w="Black", stroke=5)
        text(img, (540, 1325), "one full circle around you (each 0.53° wide)", 32, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (540, 1380), "half of them below your feet", 28, (200, 205, 225), w="Bold", stroke=3)
        return

# ---- scale54: "cupsys" — shrink the Milky Way (~100,000 ly, NASA) to the width of the United States (~4,500 km coast to coast): the solar
# system out to Neptune's orbit (2 × 30.07 AU) becomes 4.3 cm and fits in a coffee cup. Own calc: k = 4,500 km / 9.4607e17 km = 4.76e-15;
# 1 AU -> 0.71 mm; Sun 1,391,400 km -> 6.6 µm (a red blood cell is ~7.5 µm); Earth -> 0.06 µm (virus-sized); Voyager 1 (~173 AU, Nov 2026)
# -> 12.3 cm; Proxima Centauri 4.24 ly -> 191 m; galactic centre ~26,000 ly -> 1,170 km.
# modes: hook / tail (top-down mug of coffee, crema by numpy, orbits to Neptune to scale, planets enlarged) | map (US outline + face-on galaxy
# of the same width, counter 100,000 ly -> 4,500 km) | zoom (log zoom from the galaxy into the cup, field-of-view readout) | cell (red blood
# cell 7.5 µm next to the Sun 6.6 µm, Earth 0.06 µm dot) | voyager (cup + Voyager 1 line, 1977 -> 2026, 0 -> 12.3 cm) | star (two cups 191 m
# apart over two football pitches, galactic centre 1,170 km).
CP_C = (540, 900); CP_PXCM = 95.0; CP_AU_CM = 0.07115
CP_PL = [("Mercury", 0.387, 0.241, (190, 180, 170)), ("Venus", 0.723, 0.615, (240, 210, 150)), ("Earth", 1.0, 1.0, (90, 160, 255)),
         ("Mars", 1.524, 1.881, (230, 110, 70)), ("Jupiter", 5.203, 11.86, (230, 190, 140)), ("Saturn", 9.537, 29.45, (240, 215, 160)),
         ("Uranus", 19.19, 84.0, (160, 225, 235)), ("Neptune", 30.07, 164.8, (90, 130, 240))]
_cp = {}
def _coffee54(r):
    r = int(r); key = ("cof", r)
    if key in _cp: return _cp[key]
    if ("cof", 380) in _cp and r != 380:
        im = _cp[("cof", 380)].resize((2 * r + 4, 2 * r + 4), Image.LANCZOS); _cp[key] = im; return im
    R0 = 380; s = 2 * R0 + 4; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); dx, dy = xx - s / 2, yy - s / 2
    rr = np.hypot(dx, dy) / R0; th = np.arctan2(dy, dx); rng = np.random.default_rng(54); nz = np.zeros((s, s), np.float32)
    for o in range(4):
        n = 6 * 2 ** o; lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
        nz += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.7 ** o)
    swirl = 0.5 + 0.5 * np.sin(th * 2 + rr * 9 + nz * 3)
    dark, crema = np.array((52, 30, 18), np.float32), np.array((150, 100, 60), np.float32)
    w = np.clip(0.25 * swirl + 0.35 * nz + 0.55 * np.clip((rr - 0.82) / 0.18, 0, 1), 0, 1)[..., None]
    rgb = dark * (1 - w) + crema * w
    al = np.where(rr <= 1, 255, 0)
    im = Image.fromarray(np.dstack([rgb.clip(0, 255), al]).astype(np.uint8), "RGBA"); _cp[("cof", 380)] = im
    if r != 380: return _coffee54(r)
    return im
def _cup54(img, cx, cy, pxcm, t, a=1.0, orbits=True, labels=False):
    rin, rout = 4.0 * pxcm, 4.6 * pxcm
    if rout < 1.5: return
    d = ImageDraw.Draw(img)
    if rout > 6:  # handle + rim + shadow
        hx = cx + rout * 0.98; hw = 1.5 * pxcm
        d.rounded_rectangle([hx - hw * 0.3, cy - 1.1 * pxcm, hx + hw, cy + 1.1 * pxcm], int(0.7 * pxcm), fill=mix((5, 7, 15), (225, 222, 215), a))
        d.rounded_rectangle([hx + hw * 0.05, cy - 0.55 * pxcm, hx + hw * 0.6, cy + 0.55 * pxcm], int(0.35 * pxcm), fill=mix((5, 7, 15), (20, 22, 34), a))
    d.ellipse([cx - rout, cy - rout, cx + rout, cy + rout], fill=mix((5, 7, 15), (240, 237, 230), a))
    if rin > 3: R.paste_c(img, _coffee54(rin), cx, cy, a)
    if not orbits or rin < 20: return
    d = ImageDraw.Draw(img); k = pxcm * CP_AU_CM
    for nm, au, yr, col in CP_PL:
        ro = au * k
        if ro < 2.5: continue
        d.ellipse([cx - ro, cy - ro, cx + ro, cy + ro], outline=mix((52, 30, 18), (235, 225, 210), 0.55 * a), width=2)
    for nm, au, yr, col in CP_PL:
        ro = au * k; an = t * 2 * math.pi / (3.0 * yr ** 0.5) + au; x, y = cx + ro * math.cos(an), cy + ro * math.sin(an)
        pr = 7 if au > 4 else 4
        if ro < 9 and au < 4: continue
        d.ellipse([x - pr, y - pr, x + pr, y + pr], fill=mix((52, 30, 18), col, a))
        if labels and au > 4: d.text((x, y - pr - 6), nm, font=F(22, "ExtraBold"), fill=mix((52, 30, 18), (255, 255, 255), a), anchor="mb")
    R.paste_c(img, R.radial(int(max(10, k * 1.6)), [(0, (255, 255, 230, 255)), (0.35, (255, 220, 120, 230)), (1, (255, 180, 60, 0))]), cx, cy, a)
def _galcrop54(img, cx, cy, gw, sx, sy, a=1.0):
    """face-on galaxy of on-screen width gw px; galaxy point (sx, sy) in units of the galaxy radius sits at (cx, cy); crop before resize"""
    g = _galface(); gs = g.width; scale = gw / (2 * DC_R)
    gx0 = gs / 2 + sx * DC_R - cx / scale; gy0 = gs / 2 + sy * DC_R - cy / scale
    box = (gx0, gy0, gx0 + W / scale, gy0 + H / scale)
    if box[2] - box[0] < 2: return
    crop = g.crop(tuple(int(round(v)) for v in box)).resize((W, H), Image.BILINEAR)
    if a < 1: crop.putalpha(crop.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(crop)
def _fmtlen54(km):
    if km >= 1: return f"{km:,.0f} km"
    if km >= 1e-3: return f"{km * 1000:,.0f} m"
    return f"{km * 1e5:,.1f} cm"
def _hook54(img, th, t):
    _cup54(img, *CP_C, CP_PXCM, t, labels=True)
    d = ImageDraw.Draw(img); ro = 30.07 * CP_PXCM * CP_AU_CM
    d.line([(CP_C[0] - ro, CP_C[1] + 470), (CP_C[0] + ro, CP_C[1] + 470)], fill=tuple(th["accent"]), width=5)
    for x in (CP_C[0] - ro, CP_C[0] + ro): d.line([(x, CP_C[1] + 455), (x, CP_C[1] + 485)], fill=tuple(th["accent"]), width=5)
    text(img, (CP_C[0], CP_C[1] + 520), "Neptune's orbit: 4.3 cm", 34, tuple(th["accent"]), w="Black", stroke=3)
    text(img, (540, 380), "if the Milky Way were as wide as the USA", 34, (255, 255, 255), w="ExtraBold", stroke=3)
    text(img, (540, 425), "orbits to scale · planets enlarged", 24, (200, 205, 225), w="Bold", stroke=3)
def cupsys_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"):
        _hook54(img, th, t); return
    if mode == "map":
        kpx = 900 / 4500.0; c = (540, 880)
        pts = us_poly6(*c, kpx); d = ImageDraw.Draw(img)
        d.polygon(pts, fill=(28, 44, 52)); d.line(pts + [pts[0]], fill=(120, 170, 160), width=4)
        q = easeio(bp / 0.7); gw = lerp(260, 900, q)
        R.paste_c(img, _galface().resize((int(gw + 40 * gw / 900), int(gw + 40 * gw / 900)), Image.BILINEAR), *c, 0.95)
        ly = 100000 * (1 - q) + 0; km = 4500
        d = ImageDraw.Draw(img); d.line([(90, 1210), (990, 1210)], fill=acc2, width=4)
        for x in (90, 990): d.line([(x, 1195), (x, 1225)], fill=acc2, width=4)
        text(img, (540, 1265), "100,000 light-years  →  4,500 km", 40, acc2, w="Black", stroke=4)
        text(img, (540, 470), "the Milky Way, shrunk", 40, (255, 255, 255), w="ExtraBold", stroke=3, a=ease(bp / 0.3))
        sx = 540 + 234; text(img, (sx, 880 - 70), "you are here", 26, acc, w="Black", stroke=3, a=ease((bp - 0.6) / 0.2))
        dd = ImageDraw.Draw(img); K.dashed_circle(dd, sx, 880, 14, acc, 3) if bp > 0.6 else None
        return
    if mode == "zoom":
        q = easeio(bp / 0.9); s0, s1 = 900 / 4500.0, CP_PXCM * 1e5  # px per km
        s = math.exp(lerp(math.log(s0), math.log(s1), q)); c = CP_C
        gw = 100000 * 9.4607e12 * 4.7565e-15 * s  # galaxy width in px (= 4,500 km × s)
        if gw < 2e6: _galcrop54(img, *c, gw, 0.52, 0.0, a=max(0, 1 - q * 1.6))
        ca = ease((q - 0.45) / 0.2); _cup54(img, *c, s / 1e5, t, a=ca)
        if ca < 0.95:  # keep the target visible while the screen is mostly empty
            R.paste_c(img, R.radial(60, [(0, (255, 250, 220, 255)), (0.3, (255, 210, 120, 200)), (1, (255, 180, 60, 0))]), *c, 1 - ca)
            dd = ImageDraw.Draw(img); K.dashed_circle(dd, *c, 70 + 20 * math.sin(t * 4), mix((5, 7, 15), acc, 1 - ca), 4)
            text(img, (c[0], c[1] - 120), "the solar system is in here", 34, acc, w="Black", stroke=3, a=(1 - ca) * ease((q - 0.1) / 0.1))
        fov = W / s
        text(img, (540, 1430), "field of view: " + _fmtlen54(fov), 46, acc2, w="Black", stroke=4)
        return
    if mode == "cell":
        pxum = 52; d = ImageDraw.Draw(img); cy = 860
        x1, x2 = 300, 790; rb = 7.5 / 2 * pxum; rs = 6.6 / 2 * pxum
        R.paste_c(img, R.radial(int(rb * 4.1), [(0, (120, 12, 22, 255)), (0.3, (165, 25, 35, 255)), (0.47, (215, 50, 55, 255)), (0.49, (200, 40, 50, 255)), (0.5, (120, 15, 25, 0)), (1, (0, 0, 0, 0))]), x1, cy)
        R.paste_c(img, R.radial(int(rs * 4.4), [(0, (255, 250, 220, 255)), (0.35, (255, 215, 110, 255)), (0.45, (255, 170, 60, 255)), (0.46, (255, 160, 50, 120)), (1, (255, 140, 30, 0))]), x2, cy, ease(bp / 0.3))
        text(img, (x1, cy + rb + 50), "red blood cell", 34, (255, 150, 150), w="Black", stroke=3)
        text(img, (x1, cy + rb + 95), "7.5 µm", 46, (255, 255, 255), w="Black", stroke=3)
        text(img, (x2, cy + rb + 50), "the Sun", 34, acc, w="Black", stroke=3, a=ease(bp / 0.3))
        text(img, (x2, cy + rb + 95), "6.6 µm", 46, (255, 255, 255), w="Black", stroke=3, a=ease(bp / 0.3))
        qa = ease((bp - 0.5) / 0.2); ex, ey = 545, cy - 300
        d = ImageDraw.Draw(img); d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=mix((5, 7, 15), (120, 180, 255), qa)); K.dashed_circle(d, ex, ey, 22, mix((5, 7, 15), (120, 180, 255), qa), 3)
        text(img, (ex, ey - 50), "Earth: 0.06 µm (virus-sized)", 30, (140, 190, 255), w="Black", stroke=3, a=qa)
        text(img, (540, 470), "zoom: 1 µm = 52 px", 30, (200, 205, 225), w="Bold", stroke=3)
        return
    if mode == "voyager":
        pxcm = 30.0; c = (250, 900); _cup54(img, *c, pxcm, t, orbits=True)
        q = easeio(bp / 0.85); dist = 12.3 * q; yr = 1977 + (2026 - 1977) * q; x = c[0] + dist * pxcm
        d = ImageDraw.Draw(img)
        for xx in range(int(c[0]), int(x), 16): d.line([(xx, c[1]), (xx + 8, c[1])], fill=acc2, width=3)
        d.ellipse([x - 7, c[1] - 7, x + 7, c[1] + 7], fill=(255, 255, 255)); d.line([(x - 18, c[1] - 12), (x + 18, c[1] + 12)], fill=(220, 220, 230), width=3)
        text(img, (x, c[1] - 60), "Voyager 1", 34, (255, 255, 255), w="Black", stroke=3)
        text(img, (540, 1180), f"{dist:4.1f} cm", 120, acc2, w="Black", stroke=5)
        text(img, (540, 1280), f"from the cup's centre · year {int(yr)}", 36, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (540, 470), "our farthest probe, 49 years of flying", 34, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "star":
        d = ImageDraw.Draw(img); y = 900; xa, xb = 130, 950
        pw = (xb - xa) * 105 / 191.0
        for k in range(2):
            x0 = xa + 20 + k * (pw - 10) * 0.86; q = ease((bp - 0.15 - 0.15 * k) / 0.25)
            if q <= 0: continue
            d.rectangle([x0, y - 120, x0 + pw * 0.86, y + 120], fill=mix((5, 7, 15), (40, 120, 60), q), outline=mix((5, 7, 15), (230, 240, 230), q), width=3)
            d.line([(x0 + pw * 0.43, y - 120), (x0 + pw * 0.43, y + 120)], fill=mix((5, 7, 15), (230, 240, 230), q), width=3)
        _cup54(img, xa, y, 9.0, t, orbits=False); _cup54(img, xb, y, 9.0, t, orbits=False)
        text(img, (xa, y + 90), "us", 34, acc, w="Black", stroke=3); text(img, (xb, y + 90), "Proxima", 34, acc, w="Black", stroke=3)
        d = ImageDraw.Draw(img); d.line([(xa, y + 180), (xb, y + 180)], fill=acc2, width=4)
        text(img, (540, y + 230), f"{191 * easeio(bp / 0.6):.0f} m", 110, acc2, w="Black", stroke=5)
        text(img, (540, y + 320), "to the next cup · two football pitches", 34, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (540, 470), "galactic centre: 1,170 km down the road", 34, (255, 255, 255), w="ExtraBold", stroke=3, a=ease((bp - 0.6) / 0.2))
        return

# ---- scale55: "oort" — Voyager 1 is one light-day out (~173 AU, Nov 2026) yet still inside the solar system: the Sun's gravity holds the
# Oort Cloud out to ~100,000 AU (NASA; inner edge estimates 1,000–5,000 AU). NASA: at about a million miles a day, Voyager 1 reaches the
# Oort Cloud in ~300 years and may need ~30,000 years to leave it. It crossed the heliopause (edge of the solar-wind bubble) at ~121 AU in 2012.
# modes: hook / tail (vertical LOG ladder 1 -> 100,000 AU: Earth, Neptune, heliopause, Voyager glowing, Oort band with comet dots) | light
# (Earth -> Voyager line, light pulse, clock 0 -> 24 h) | oort (LINEAR: the Oort shell 100,000 AU = 470 px, everything explored = 0.8 px dot)
# | edge (timeline 1977 -> 2326, Voyager rides it) | cross (timeline rescales to 30,000 years + a mirror bar 30,000 years into the past, Ice Age).
OR_X, OR_Y0, OR_Y1 = 330, 1440, 430
def _or_y(au): return OR_Y0 - math.log10(max(au, 1)) / 5.0 * (OR_Y0 - OR_Y1)
def _ladder55(img, th, t, a=1.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    # Oort band: fade in from 1,000 to 5,000 AU, solid to 100,000
    for y in range(int(_or_y(100000)), int(_or_y(1000))):
        au = 10 ** ((OR_Y0 - y) / (OR_Y0 - OR_Y1) * 5); f = min(1.0, max(0.0, (math.log10(au) - 3) / 0.7))
        dl.line([(OR_X - 120, y), (OR_X + 120, y)], fill=(120, 170, 255, int(60 * f * a)))
    rng = random.Random(55)
    for _ in range(260):
        lau = rng.uniform(3.1, 5.0); y = _or_y(10 ** lau) + math.sin(t * 0.6 + lau * 9) * 3; x = OR_X + rng.uniform(-115, 115)
        dl.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(200, 225, 255, int(200 * a)))
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img); d.line([(OR_X, OR_Y0), (OR_X, OR_Y1)], fill=mix((5, 7, 15), (200, 205, 225), a), width=4)
    for p in range(6):
        y = _or_y(10 ** p); d.line([(OR_X - 16, y), (OR_X + 16, y)], fill=mix((5, 7, 15), (200, 205, 225), a), width=3)
        d.text((OR_X - 30, y), f"{10 ** p:,} AU", font=F(24, "Bold"), fill=mix((5, 7, 15), (200, 205, 225), a), anchor="rm")
    marks = [(1, "Earth", (120, 180, 255)), (30.07, "Neptune", (110, 150, 245)), (121, "edge of the Sun's wind bubble (2012)", (255, 170, 120))]
    for au, lab, col in marks:
        y = _or_y(au); d.ellipse([OR_X - 8, y - 8, OR_X + 8, y + 8], fill=mix((5, 7, 15), col, a))
        d.text((OR_X + 150, y + (14 if au == 121 else 0)), lab, font=F(28, "ExtraBold"), fill=mix((5, 7, 15), col, a), anchor="lm")
    yv = _or_y(173)
    R.paste_c(img, R.radial(70, [(0, (255, 255, 255, 255)), (0.3, acc + (230,)), (1, acc + (0,))]), OR_X, yv, a * (0.85 + 0.15 * math.sin(t * 5)))
    text(img, (OR_X + 150, yv - 26), "VOYAGER 1 · 173 AU", 34, acc, w="Black", stroke=3, a=a, anchor="lm")
    text(img, (OR_X + 150, _or_y(9000)), "OORT CLOUD", 46, acc2, w="Black", stroke=3, a=a, anchor="lm")
    text(img, (OR_X + 150, _or_y(9000) + 48), "still the solar system", 30, (255, 255, 255), w="ExtraBold", stroke=3, a=a, anchor="lm")
    text(img, (OR_X + 150, _or_y(9000) + 88), "out to ~100,000 AU", 26, (200, 205, 225), w="Bold", stroke=3, a=a, anchor="lm")
    text(img, (540, 1500), "log scale · 1 AU = Earth–Sun distance", 24, (200, 205, 225), w="Bold", stroke=3, a=a)
def _timeline55(img, th, y, x0, x1, yr0, yr1, marks, a=1.0):
    d = ImageDraw.Draw(img); d.line([(x0, y), (x1, y)], fill=mix((5, 7, 15), (200, 205, 225), a), width=5)
    for yr, lab, col, up in marks:
        x = lerp(x0, x1, (yr - yr0) / (yr1 - yr0)); d.line([(x, y - 18), (x, y + 18)], fill=mix((5, 7, 15), col, a), width=4)
        d.text((x, y + (-34 if up else 34)), lab, font=F(26, "ExtraBold"), fill=mix((5, 7, 15), col, a), anchor="mb" if up else "mt")
def oort_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"):
        _ladder55(img, th, t); return
    if mode == "light":
        y = 900; xa, xb = 130, 950; d = ImageDraw.Draw(img)
        d.line([(xa, y), (xb, y)], fill=(90, 100, 140), width=3)
        R.paste_c(img, R.earth_sprite(34), xa, y)
        d.ellipse([xb - 8, y - 8, xb + 8, y + 8], fill=(255, 255, 255)); d.line([(xb - 26, y - 14), (xb + 26, y + 14)], fill=(220, 220, 230), width=4)
        q = min(1.0, bp / 0.9); px = lerp(xa, xb, q)
        R.paste_c(img, R.radial(80, [(0, (255, 255, 255, 255)), (0.35, acc2 + (220,)), (1, acc2 + (0,))]), px, y)
        text(img, (xa, y + 80), "Earth", 32, (140, 190, 255), w="Black", stroke=3); text(img, (xb, y + 80), "Voyager 1", 32, acc, w="Black", stroke=3)
        text(img, (540, 640), f"{24 * q:4.1f} h", 140, acc2, w="Black", stroke=5)
        text(img, (540, 750), "for light to get there · sped up", 34, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (540, 1100), "25.9 billion km · 173 AU", 44, (255, 255, 255), w="Black", stroke=4)
        return
    if mode == "oort":
        c = (540, 900); Rr = 470; q = easeio(bp / 0.7)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rng = random.Random(56)
        for _ in range(2200):
            r3 = rng.uniform((2000 / 1e5) ** 3, 1.0); rr = r3 ** (1 / 3) * Rr; z = rng.uniform(-1, 1); an = rng.uniform(0, 2 * math.pi)
            pr = rr * math.sqrt(1 - z * z)
            if pr > Rr * q: continue
            x, y = c[0] + pr * math.cos(an + t * 0.02), c[1] + pr * math.sin(an + t * 0.02)
            dl.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=(190, 215, 255, 200))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img); K.dashed_circle(d, *c, Rr * q, acc2, 3)
        d.ellipse([c[0] - 2, c[1] - 2, c[0] + 2, c[1] + 2], fill=(255, 220, 120)); K.dashed_circle(d, *c, 26, acc, 4)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([c[0] - 260, c[1] + 50, c[0] + 260, c[1] + 150], 20, fill=(0, 0, 0, 190)); img.alpha_composite(lay)
        text(img, (c[0], c[1] + 82), "everything we've ever explored", 32, acc, w="Black", stroke=3)
        text(img, (c[0], c[1] + 122), "Voyager 1 = 0.8 px from the Sun", 26, (255, 255, 255), w="Bold", stroke=3)
        text(img, (540, 1420), "the Oort Cloud, linear scale (comets drawn by code)", 26, (200, 205, 225), w="Bold", stroke=3)
        return
    if mode == "edge":
        y = 900; x0, x1 = 110, 970; q = easeio(bp / 0.85); yr = lerp(1977, 2326, q)
        _timeline55(img, th, y, x0, x1, 1977, 2326, [(1977, "launch 1977", (200, 205, 225), False), (2026, "now", acc, True), (2326, "Oort Cloud ~2326", acc2, True)])
        x = lerp(x0, x1, (yr - 1977) / 349.0); d = ImageDraw.Draw(img)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 255, 255))
        text(img, (540, 640), f"{int(yr)}", 150, acc2, w="Black", stroke=5)
        text(img, (540, 760), "1.5 million km a day", 40, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (540, 1120), "~300 more years just to reach it", 40, acc, w="Black", stroke=4, a=ease((bp - 0.5) / 0.3))
        return
    if mode == "cross":
        y = 820; x0, x1 = 110, 970; q = easeio(bp / 0.7); span = lerp(349, 30000, q)
        _timeline55(img, th, y, x0, x1, 1977, 1977 + span, [(1977, "1977", (200, 205, 225), False), (2326, "edge", acc2, True)] + ([(31977, "out ~32,000", acc, True)] if q > 0.97 else []))
        text(img, (540, 600), f"{int(span):,} YEARS", 110, acc, w="Black", stroke=5)
        qa = ease((bp - 0.55) / 0.3); y2 = 1180
        if qa > 0:
            d = ImageDraw.Draw(img); d.line([(x0, y2), (x0 + (x1 - x0) * qa, y2)], fill=(170, 220, 255), width=5)
            text(img, (x0, y2 + 40), "30,000 years ago", 28, (170, 220, 255), w="Black", stroke=3, anchor="lm", a=qa)
            text(img, (x1, y2 + 40), "today", 28, (170, 220, 255), w="Black", stroke=3, anchor="rm", a=qa)
            text(img, (540, y2 - 60), "the same span back: the Ice Age", 36, (255, 255, 255), w="ExtraBold", stroke=3, a=qa)
        return


# ---- scale57: "marblemoon" — shrink Earth to a 57.15 mm pool ball (WPA spec): k = 57.15 mm / 12,742 km = 4.485 µm per km (own calc).
# Moon (3,474.8 km wide, mean distance 384,400 km, NASA) -> a 15.6 mm marble 1.72 m away (about an adult's height); ISS ~400 km -> 1.8 mm;
# Kármán line 100 km -> 0.45 mm; Sun 1,391,400 km -> 6.24 m wide, 1 AU -> 671 m; Proxima Centauri 4.2465 ly -> 180,000 km (47% of the real
# Earth–Moon distance).
# modes: hook / tail (side view of a room: floor, tape measure 0–2 m, ball on the floor, marble at 1.72 m, adult silhouette, two magnifier
# callouts at 3.6 px/mm) | shrink (Earth shrinks from 430 px, km -> mm counter, dashed ghost of the start size, pool-ball shine) | moon
# (marble rises along the tape, metre counter, person fades in) | iss (macro of the ball's top edge, 1 mm = 60 px: Kármán 0.45 mm, ISS 1.8 mm,
# arrow "Moon: 1,724 mm up") | sun (horizon: 6.24 m Sun ball beside a 7 m two-storey house + 1.7 m person; then a road counter 0 -> 671 m)
# | star (real Earth and Moon on a vertical line, sizes enlarged; a star marker climbs to 47% of the way, km counter).
MM_FLOOR = 1430; MM_X = 640; MM_PXM = 520.0
MM_K = 0.05715 / 12742.0  # metres per km
_mm = {}
def _mm_earth(r):
    r = max(2, int(r))
    if r not in _mm:
        if "base" not in _mm: _mm["base"] = R.earth_sprite(430, light=(-0.6, -0.7), glow=None)
        b = _mm["base"]; s = b.width * r / 430.0
        _mm[r] = b.resize((max(4, int(s)), max(4, int(s))), Image.LANCZOS)
    return _mm[r]
def _mm_ball(img, cx, cy, r, a=1.0):
    R.paste_c(img, _mm_earth(r), cx, cy, a)
    if r >= 6:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([cx - r * 0.55, cy - r * 0.7, cx - r * 0.15, cy - r * 0.45], fill=(255, 255, 255, int(130 * a)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, r / 25))))
def _mm_marble(img, cx, cy, r, a=1.0):
    R.paste_c(img, R.planet_sprite(max(2, int(r)), (200, 200, 205), light=(-0.6, -0.7)), cx, cy, a)
    if r >= 6:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([cx - r * 0.55, cy - r * 0.7, cx - r * 0.15, cy - r * 0.42], fill=(255, 255, 255, int(150 * a)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, r / 20))))
def _mm_person(d, x, foot, h_px, col):
    hr = h_px * 0.075; top = foot - h_px
    d.ellipse([x - hr, top, x + hr, top + 2 * hr], fill=col)
    d.rounded_rectangle([x - h_px * 0.11, top + 2.2 * hr, x + h_px * 0.11, foot - h_px * 0.45], int(h_px * 0.05), fill=col)
    d.rounded_rectangle([x - h_px * 0.10, foot - h_px * 0.47, x - h_px * 0.015, foot], int(h_px * 0.03), fill=col)
    d.rounded_rectangle([x + h_px * 0.015, foot - h_px * 0.47, x + h_px * 0.10, foot], int(h_px * 0.03), fill=col)
    d.rounded_rectangle([x - h_px * 0.165, top + 2.4 * hr, x - h_px * 0.115, foot - h_px * 0.5], int(h_px * 0.025), fill=col)
    d.rounded_rectangle([x + h_px * 0.115, top + 2.4 * hr, x + h_px * 0.165, foot - h_px * 0.5], int(h_px * 0.025), fill=col)
def _mm_lens(img, c, lr, src, draw_fn, lab, col, a=1.0):
    d = ImageDraw.Draw(img)
    ang = math.atan2(src[1] - c[1], src[0] - c[0])
    d.line([src, (c[0] + lr * math.cos(ang), c[1] + lr * math.sin(ang))], fill=mix((5, 7, 15), (220, 225, 245), a), width=3)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([c[0] - lr, c[1] - lr, c[0] + lr, c[1] + lr], fill=(10, 12, 26, int(235 * a))); img.alpha_composite(lay)
    draw_fn(img, c[0], c[1])
    d = ImageDraw.Draw(img); d.ellipse([c[0] - lr, c[1] - lr, c[0] + lr, c[1] + lr], outline=mix((5, 7, 15), (230, 235, 255), a), width=6)
    text(img, (c[0], c[1] + lr + 36), lab, 30, col, w="Black", stroke=3, a=a)
def _mm_room(img, th, t, moon_h=1.724, person=1.0, callouts=1.0, line=1.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rectangle([0, MM_FLOOR, W, MM_FLOOR + 90], fill=(92, 58, 36, 255))
    for x in range(-40, W, 150): dl.line([(x, MM_FLOOR), (x + 40, MM_FLOOR + 90)], fill=(70, 44, 28, 255), width=3)
    dl.rectangle([0, MM_FLOOR - 6, W, MM_FLOOR], fill=(150, 110, 80, 255))
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    tx = 120; top = MM_FLOOR - 2.0 * MM_PXM  # tape measure 0–2 m
    d.rectangle([tx - 18, top, tx + 18, MM_FLOOR], fill=(240, 200, 60))
    for cm in range(0, 201, 10):
        y = MM_FLOOR - cm / 100 * MM_PXM; L = 30 if cm % 50 == 0 else 14
        d.line([(tx - 18, y), (tx - 18 + L, y)], fill=(40, 30, 10), width=3)
        if cm % 50 == 0 and cm: d.text((tx + 30, y), f"{cm / 100:g} m", font=F(26, "ExtraBold"), fill=(240, 220, 150), anchor="lm")
    if person > 0: _mm_person(d, 330, MM_FLOOR, 1.72 * MM_PXM, mix((5, 7, 15), (80, 92, 130), person))
    if person > 0: text(img, (330, MM_FLOOR - 1.72 * MM_PXM - 40), "an adult, 1.72 m", 28, (200, 210, 240), w="ExtraBold", stroke=3, a=person)
    br = 0.05715 / 2 * MM_PXM; by = MM_FLOOR - br; my = by - moon_h * MM_PXM; mr = 0.0156 / 2 * MM_PXM
    if line > 0 and moon_h > 0.05:
        for y in range(int(my + 8), int(by - 10), 18): d.line([(MM_X, y), (MM_X, y + 9)], fill=mix((5, 7, 15), acc2, line), width=3)
        text(img, (MM_X + 22, (my + by) / 2), f"{moon_h:.2f} m", 46, acc2, w="Black", stroke=4, anchor="lm", a=line)
    _mm_ball(img, MM_X, by, br)
    R.paste_c(img, R.radial(40, [(0, (230, 230, 240, 140)), (1, (230, 230, 240, 0))]), MM_X, my)
    _mm_marble(img, MM_X, my, mr)
    if callouts > 0:
        _mm_lens(img, (900, 1170), 108, (MM_X + br + 4, by - 4), lambda im, x, y: _mm_ball(im, x, y, 0.05715 / 2 * 3600), "EARTH = 57 mm", (140, 200, 255), callouts)
        _mm_lens(img, (900, max(560, my + 40)), 70, (MM_X + mr + 4, my), lambda im, x, y: _mm_marble(im, x, y, 0.0156 / 2 * 3600), "MOON = 16 mm", (225, 225, 235), callouts)
def _mm_fmt(m):
    if m >= 1000: return f"{m / 1000:,.0f} km"
    if m >= 1: return f"{m:,.0f} m"
    if m >= 0.01: return f"{m * 100:,.0f} cm"
    return f"{m * 1000:,.0f} mm"
def marblemoon_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"):
        _mm_room(img, th, t); return
    if mode == "moon":
        q = easeio(bp / 0.75)
        _mm_room(img, th, t, moon_h=1.724 * q, person=ease((bp - 0.62) / 0.2), callouts=ease((bp - 0.78) / 0.15))
        return
    if mode == "shrink":
        c = (540, 900); q = easeio(bp / 0.85); r = math.exp(lerp(math.log(430), math.log(150), q))
        d = ImageDraw.Draw(img); K.dashed_circle(d, *c, 430, (110, 120, 160), 3)
        _mm_ball(img, *c, r)
        m = math.exp(lerp(math.log(12742e3), math.log(0.05715), q))
        text(img, (540, 1460), _mm_fmt(m) if q < 0.995 else "57 mm", 120, acc2, w="Black", stroke=5)
        text(img, (540, 1340), "Earth's width", 36, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (540, 470), "= a pool ball", 50, acc, w="Black", stroke=4, a=ease((bp - 0.8) / 0.15))
        return
    if mode == "iss":
        ppmm = 60.0; Rb = 28.575 * ppmm; cx, cy = 540, 1290 + Rb
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(14):
            rr = Rb + 0.45 * ppmm * (1 - k / 14)
            dl.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(90, 160, 255, 14))
        dl.ellipse([cx - Rb, cy - Rb, cx + Rb, cy + Rb], fill=(34, 86, 180, 255))
        dl.ellipse([cx - Rb, cy - Rb + 14, cx + Rb, cy + Rb], fill=(28, 70, 150, 255))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img)
        for alt, lab, col in [(0.45, "edge of space · 0.45 mm", (150, 200, 255)), (1.79, "space station · 1.8 mm", acc)]:
            rr = Rb + alt * ppmm * ease(bp / 0.4)
            for k in range(0, 175):
                if k % 2 == 0: d.arc([cx - rr, cy - rr, cx + rr, cy + rr], 235 + k * 0.4, 235 + k * 0.4 + 0.4, fill=col, width=4)
            text(img, (540, cy - rr - 30), lab, 34, col, w="Black", stroke=3, a=ease(bp / 0.4))
        ang = -math.pi / 2 + 0.05 * math.sin(t * 0.8); rr = Rb + 1.79 * ppmm
        ix, iy = cx + rr * math.cos(ang + 0.1), cy + rr * math.sin(ang + 0.1)
        d.rectangle([ix - 22, iy - 4, ix + 22, iy + 4], fill=(235, 235, 245)); d.rectangle([ix - 4, iy - 12, ix + 4, iy + 12], fill=(210, 180, 100))
        x0 = 150; d.line([(x0, 1290), (x0, 1290 - 2 * ppmm)], fill=(230, 230, 240), width=4)
        for mm_ in (0, 1, 2):
            y = 1290 - mm_ * ppmm; d.line([(x0 - 14, y), (x0 + 14, y)], fill=(230, 230, 240), width=4)
            d.text((x0 - 24, y), f"{mm_} mm", font=F(26, "Bold"), fill=(230, 230, 240), anchor="rm")
        qa = ease((bp - 0.45) / 0.25); ay = 520
        if qa <= 0: text(img, (540, 1420), "top of the pool-ball Earth, magnified", 30, (210, 215, 235), w="Bold", stroke=3); return
        d.line([(860, 980), (860, ay)], fill=mix((5, 7, 15), (225, 225, 235), qa), width=6)
        d.polygon([(860, ay - 30), (836, ay + 6), (884, ay + 6)], fill=mix((5, 7, 15), (225, 225, 235), qa))
        text(img, (860, ay + 60), "Moon", 34, (235, 235, 245), w="Black", stroke=3, a=qa, anchor="mm")
        text(img, (860, ay + 102), "1,724 mm up", 30, (235, 235, 245), w="ExtraBold", stroke=3, a=qa)
        text(img, (540, 1420), "top of the pool-ball Earth, magnified", 30, (210, 215, 235), w="Bold", stroke=3)
        return
    if mode == "sun":
        gy = 1300; pxm = 82.0; d = ImageDraw.Draw(img)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle([0, gy, W, H], fill=(16, 26, 22, 255)); dl.rectangle([0, gy, W, gy + 5], fill=(60, 90, 70, 255)); img.alpha_composite(lay)
        hx = 820; hw, hh = 6.0 * pxm, 7.0 * pxm  # house: 7 m to the ridge
        d.rectangle([hx - hw / 2 + 20, gy - hh * 0.72, hx + hw / 2 - 20, gy], fill=(58, 62, 84))
        d.polygon([(hx - hw / 2, gy - hh * 0.72), (hx, gy - hh), (hx + hw / 2, gy - hh * 0.72)], fill=(80, 58, 62))
        for wx in (hx - 110, hx + 110):
            for wy in (gy - hh * 0.6, gy - hh * 0.3):
                d.rectangle([wx - 38, wy - 40, wx + 38, wy + 34], fill=(255, 214, 140))
        sr = 6.24 / 2 * pxm; sx = 300
        R.paste_c(img, R.radial(int(sr * 2.6), [(0, (255, 250, 225, 255)), (0.5, (255, 220, 130, 255)), (0.75, (255, 170, 60, 255)), (0.77, (255, 150, 40, 90)), (1, (255, 120, 30, 0))]), sx, gy - sr)
        _mm_person(d, 560, gy, 1.72 * pxm, (230, 230, 240))
        text(img, (560, gy - 1.72 * pxm - 30), "you", 28, (230, 230, 240), w="Black", stroke=3)
        d.line([(sx - sr, gy + 50), (sx + sr, gy + 50)], fill=acc, width=5)
        text(img, (sx, gy + 95), "the Sun: 6.24 m", 40, acc, w="Black", stroke=4)
        text(img, (hx, gy + 95), "2-storey house: ~7 m", 34, (210, 215, 235), w="ExtraBold", stroke=3)
        qa = ease((bp - 0.45) / 0.15); q = easeio((bp - 0.5) / 0.4)
        if qa > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([60, 380, W - 60, 700], 30, fill=(6, 8, 20, int(225 * qa))); img.alpha_composite(lay)
            text(img, (540, 470), f"{671 * q:,.0f} m", 120, acc2, w="Black", stroke=5, a=qa)
            text(img, (540, 570), "down the road to the pool-ball Earth", 34, (255, 255, 255), w="ExtraBold", stroke=3, a=qa)
            text(img, (540, 640), "more than six football fields", 30, (200, 205, 225), w="Bold", stroke=3, a=qa)
        return
    if mode == "star":
        ex, ey, mxy = 540, 1400, 470; d = ImageDraw.Draw(img)
        for y in range(mxy + 30, ey - 60, 22): d.line([(ex, y), (ex, y + 11)], fill=(120, 130, 170), width=3)
        R.paste_c(img, R.earth_sprite(52), ex, ey); R.paste_c(img, R.planet_sprite(16, (200, 200, 205)), ex, mxy)
        text(img, (ex + 90, ey), "real Earth", 32, (140, 190, 255), w="Black", stroke=3, anchor="lm")
        text(img, (ex + 50, mxy), "real Moon · 384,400 km", 32, (225, 225, 235), w="Black", stroke=3, anchor="lm")
        q = easeio(bp / 0.8); f = 0.4688 * q; sy = ey - 60 - (ey - 60 - mxy - 30) * f / 1.0
        sy = lerp(ey, mxy, f)
        R.paste_c(img, R.radial(90, [(0, (255, 255, 255, 255)), (0.25, (255, 150, 110, 230)), (1, (255, 90, 60, 0))]), ex, sy)
        d = ImageDraw.Draw(img); d.line([(ex - 60, sy), (ex - 160, sy)], fill=acc, width=4)
        text(img, (ex - 175, sy - 26), "nearest star", 32, acc, w="Black", stroke=3, anchor="rm")
        text(img, (ex - 175, sy + 18), f"{180000 * q:,.0f} km", 40, acc, w="Black", stroke=4, anchor="rm")
        text(img, (540, 1500), "pool-ball scale · sizes enlarged", 26, (200, 205, 225), w="Bold", stroke=3)
        return

# ---- scale58: "courtstar" — shrink the Sun (1,391,400 km, NASA) to a size-7 basketball (23.9 cm): k = 0.239 m / 1,391,400 km (own calc).
# Earth -> 2.2 mm at 25.7 m (an NBA court is 28.65 m long); Jupiter -> 2.5 cm (a US quarter is 24.26 mm) at 134 m; Saturn 246 m;
# Uranus 493 m; Neptune 772 m; Voyager 1 (~173 AU) 4.4 km; Proxima Centauri (4.2465 ly, radius 0.154 Sun) -> a 3.7 cm ball 6,900 km away;
# New York -> Rome great circle = 6,890 km (own haversine calc).
# modes: hook / tail (night-side limb of the globe, New York and Rome city lights, great-circle arc, basketball Sun at New York, 3.7 cm
# Proxima at Rome, a light dot running the arc) | shrink (Sun shrinks from 430 px, km -> cm counter, basketball seams fade in) | court
# (top-down NBA court drawn by code, 37.7 px per metre; ball at one hoop; the distance line runs 0 -> 25.7 m to the 2.2 mm Earth +
# a lens 30 px/mm) | road (perspective road on a log scale 10 m -> 5 km with posts for Jupiter, Saturn, Uranus, Neptune, Voyager 1) |
# star (the globe scene with a plane flying the arc, km counter 0 -> 6,900; Proxima lights up).
CS_K = 0.239 / 1391400.0
CS_GC = (540, 2250); CS_GR = 1300
_cs = {}
def _cs_ball(img, cx, cy, r, seams=1.0, a=1.0):
    if "sun" not in _cs: _cs["sun"] = R.radial(860, [(0, (255, 250, 225, 255)), (0.6, (255, 215, 120, 255)), (0.97, (250, 150, 50, 255)), (1.0, (240, 130, 40, 255))])
    s = max(4, int(2 * r)); key = ("s", s)
    if key not in _cs: _cs[key] = _cs["sun"].resize((s, s), Image.LANCZOS)
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255)
    spr = _cs[key].copy(); spr.putalpha(m)
    R.paste_c(img, R.radial(int(r * 3.2), [(0, (255, 200, 100, 120)), (0.32, (255, 170, 60, 60)), (1, (255, 140, 40, 0))]), cx, cy, a * (1 - 0.6 * seams))
    R.paste_c(img, spr, cx, cy, a)
    if seams > 0 and r >= 5:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); A = int(200 * seams * a); w = max(1, int(r * 0.035))
        d.line([(cx - r, cy), (cx + r, cy)], fill=(60, 30, 10, A), width=w); d.line([(cx, cy - r), (cx, cy + r)], fill=(60, 30, 10, A), width=w)
        for sx_ in (-1, 1):
            d.arc([cx + sx_ * r * 0.55 - r * 0.9, cy - r * 0.95, cx + sx_ * r * 0.55 + r * 0.9, cy + r * 0.95], 90 if sx_ < 0 else 270, 270 if sx_ < 0 else 90, fill=(60, 30, 10, A), width=w)
        mm = Image.new("L", img.size, 0); ImageDraw.Draw(mm).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        lay.putalpha(Image.fromarray(np.minimum(np.array(lay.getchannel("A")), np.array(mm)))); img.alpha_composite(lay)
def _cs_limb_y(x): return CS_GC[1] - math.sqrt(max(0.0, CS_GR ** 2 - (x - CS_GC[0]) ** 2))
CS_NY, CS_RO = 180, 900
def _cs_arc(p):
    x0, x1 = CS_NY, CS_RO; y0, y1 = _cs_limb_y(x0) - 8, _cs_limb_y(x1) - 8; ctrl = (540, 470)
    x = (1 - p) ** 2 * x0 + 2 * (1 - p) * p * ctrl[0] + p * p * x1; y = (1 - p) ** 2 * y0 + 2 * (1 - p) * p * ctrl[1] + p * p * y1
    return x, y
def _cs_globe(img, th, t, plane=None, prox=1.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    if "globe" not in _cs:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); cx, cy = CS_GC
        for k in range(30, 0, -1):
            rr = CS_GR + k * 2.2; dl.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(70, 140, 255, int(5 + 3 * (30 - k) / 30)))
        dl.ellipse([cx - CS_GR, cy - CS_GR, cx + CS_GR, cy + CS_GR], fill=(10, 22, 48, 255))
        rng = random.Random(58)
        for (x0, x1) in ((40, 330), (750, 1040)):  # coasts: city lights
            for _ in range(260):
                x = rng.uniform(x0, x1); y = _cs_limb_y(x) + rng.uniform(4, 220) * rng.random()
                s = rng.choice([1, 1, 2]); dl.ellipse([x - s, y - s, x + s, y + s], fill=(255, 210, 130, rng.randint(90, 220)))
        lay = lay.filter(ImageFilter.GaussianBlur(0.6)); _cs["globe"] = lay
    img.alpha_composite(_cs["globe"])
    d = ImageDraw.Draw(img); pts = [_cs_arc(i / 80) for i in range(81)]
    for i in range(0, 80, 2): d.line([pts[i], pts[i + 1]], fill=acc2, width=4)
    nx, ny = _cs_limb_y(CS_NY) - 8, _cs_limb_y(CS_RO) - 8
    text(img, (CS_NY, _cs_limb_y(CS_NY) + 70), "NEW YORK", 34, (255, 225, 160), w="Black", stroke=3)
    text(img, (CS_RO, _cs_limb_y(CS_RO) + 70), "ROME", 34, (255, 225, 160), w="Black", stroke=3)
    _cs_ball(img, CS_NY, nx - 80, 70)
    text(img, (CS_NY + 10, nx - 185), "the Sun", 38, acc, w="Black", stroke=3)
    pr = 70 * 3.69 / 23.9
    if prox > 0:
        R.paste_c(img, R.radial(110, [(0, (255, 210, 190, 255)), (0.2, (255, 110, 80, 200)), (1, (255, 80, 60, 0))]), CS_RO, ny - 80, prox)
        d = ImageDraw.Draw(img); d.ellipse([CS_RO - pr, ny - 80 - pr, CS_RO + pr, ny - 80 + pr], fill=mix((5, 7, 15), (255, 120, 90), prox))
        text(img, (CS_RO - 10, ny - 185), "Proxima", 38, (255, 150, 120), w="Black", stroke=3, a=prox)
    if plane is not None:
        x, y = _cs_arc(plane); x2, y2 = _cs_arc(min(1, plane + 0.01)); ang = math.atan2(y2 - y, x2 - x)
        R.paste_c(img, R.radial(60, [(0, (255, 255, 255, 255)), (0.3, acc2 + (200,)), (1, acc2 + (0,))]), x, y)
        ca, sa = math.cos(ang), math.sin(ang)
        body = [(x + 26 * ca, y + 26 * sa), (x - 20 * ca + 6 * sa, y - 20 * sa - 6 * ca), (x - 20 * ca - 6 * sa, y - 20 * sa + 6 * ca)]
        d = ImageDraw.Draw(img); d.polygon(body, fill=(255, 255, 255))
        d.line([(x - 4 * ca + 22 * sa, y - 4 * sa - 22 * ca), (x - 4 * ca - 22 * sa, y - 4 * sa + 22 * ca)], fill=(255, 255, 255), width=6)
COURT_Y0, COURT_Y1 = 390, 1470; COURT_PXM = (COURT_Y1 - COURT_Y0) / 28.65
def _cs_court(img, a=1.0):
    if "court" not in _cs:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); k = COURT_PXM; hw = 15.24 / 2 * k; cx = 540
        x0, x1 = cx - hw, cx + hw
        dl.rectangle([x0 - 30, COURT_Y0 - 30, x1 + 30, COURT_Y1 + 30], fill=(40, 30, 60, 255))
        rng = random.Random(4)
        for i, x in enumerate(np.arange(x0, x1, 22)):
            c = (198 + rng.randint(-14, 10), 146 + rng.randint(-12, 8), 88 + rng.randint(-10, 8), 255)
            dl.rectangle([x, COURT_Y0, min(x1, x + 21), COURT_Y1], fill=c)
        wl = (250, 248, 240, 255)
        dl.rectangle([x0, COURT_Y0, x1, COURT_Y1], outline=wl, width=4)
        cy = (COURT_Y0 + COURT_Y1) / 2; dl.line([(x0, cy), (x1, cy)], fill=wl, width=4)
        dl.ellipse([cx - 1.83 * k, cy - 1.83 * k, cx + 1.83 * k, cy + 1.83 * k], outline=wl, width=4)
        for end in (0, 1):
            by = COURT_Y1 if end == 0 else COURT_Y0; sgn = -1 if end == 0 else 1
            hy = by + sgn * 1.575 * k
            ky0, ky1 = sorted([by, by + sgn * 5.79 * k])
            dl.rectangle([cx - 2.44 * k, ky0, cx + 2.44 * k, ky1], fill=(150, 60, 70, 255), outline=wl, width=4)
            dl.arc([cx - 7.24 * k, hy - 7.24 * k, cx + 7.24 * k, hy + 7.24 * k], 180 if end == 0 else 0, 360 if end == 0 else 180, fill=wl, width=4)
            dl.line([(cx - 0.9 * k, by + sgn * 1.2 * k), (cx + 0.9 * k, by + sgn * 1.2 * k)], fill=(255, 255, 255, 255), width=5)
            dl.ellipse([cx - 0.23 * k, hy - 0.23 * k, cx + 0.23 * k, hy + 0.23 * k], outline=(255, 120, 40, 255), width=4)
        _cs["court"] = lay
    R.paste_c(img, _cs["court"], W / 2, H / 2, a)
def courtstar_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"):
        _cs_globe(img, th, t, plane=(t * 0.25) % 1.0)
        text(img, (540, 560), "6,900 km", 46, acc2, w="Black", stroke=4)
        text(img, (540, 1240), "the Sun = a 24 cm basketball", 38, acc, w="Black", stroke=3)
        text(img, (540, 1300), "nearest star = a 3.7 cm ball", 38, (255, 150, 120), w="Black", stroke=3)
        text(img, (540, 1380), "and nothing in between", 34, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "star":
        q = easeio(bp / 0.85)
        _cs_globe(img, th, t, plane=q, prox=ease((bp - 0.8) / 0.15))
        text(img, (540, 1280), f"{6900 * q:,.0f} km", 110, acc2, w="Black", stroke=5)
        text(img, (540, 1380), "Proxima Centauri = a 3.7 cm ball", 36, (255, 150, 120), w="Black", stroke=3, a=ease((bp - 0.8) / 0.15))
        return
    if mode == "shrink":
        c = (540, 900); q = easeio(bp / 0.85); r = math.exp(lerp(math.log(430), math.log(200), q))
        d = ImageDraw.Draw(img); K.dashed_circle(d, *c, 430, (130, 110, 170), 3)
        _cs_ball(img, *c, r, seams=ease((bp - 0.6) / 0.3))
        m = math.exp(lerp(math.log(1391400e3), math.log(0.239), q))
        s = f"{m / 1000:,.0f} km" if m >= 1000 else (f"{m:,.0f} m" if m >= 1 else f"{m * 100:,.0f} cm")
        text(img, (540, 1340), "the Sun's width", 36, (255, 255, 255), w="ExtraBold", stroke=3)
        text(img, (540, 1460), s, 120, acc, w="Black", stroke=5)
        text(img, (540, 470), "= a basketball", 50, acc, w="Black", stroke=4, a=ease((bp - 0.8) / 0.15))
        return
    if mode == "court":
        _cs_court(img); k = COURT_PXM; sy = COURT_Y1 - 1.575 * k - 30; cx = 540
        _cs_ball(img, cx, sy, 0.1195 * k)
        ey = sy - 25.7 * k; q = easeio(bp / 0.7); y = lerp(sy, ey, q)
        d = ImageDraw.Draw(img)
        for yy in range(int(y), int(sy - 10), 16): d.line([(cx + 30, yy), (cx + 30, yy + 8)], fill=(255, 255, 255), width=4)
        text(img, (cx + 50, (y + sy) / 2), f"{25.7 * q:.1f} m", 52, (255, 255, 255), w="Black", stroke=5, anchor="lm")
        text(img, (cx - 40, sy + 4), "SUN", 34, acc, w="Black", stroke=4, anchor="rm")
        qa = ease((bp - 0.65) / 0.15)
        if qa > 0:
            d.ellipse([cx - 2, ey - 2, cx + 2, ey + 2], fill=(150, 200, 255)); K.dashed_circle(d, cx, ey, 20, mix((5, 7, 15), (150, 200, 255), qa), 3)
            lc, lr = (850, 640), 120
            _mm_lens(img, lc, lr, (cx + 20, ey + 6), lambda im, x, y_: (R.paste_c(im, R.earth_sprite(33, glow=None), x - 20, y_),
                     ImageDraw.Draw(im).ellipse([x + 50, y_ - 15, x + 80, y_ + 15], fill=(200, 200, 210))), "EARTH = 2.2 mm", (150, 200, 255), qa)
            text(img, (lc[0] + 66, lc[1] + 34), "pinhead", 20, (220, 220, 230), w="Bold", stroke=3, a=qa)
        text(img, (540, 1530), "NBA court: 28.65 m", 30, (230, 210, 180), w="ExtraBold", stroke=3)
        return
    if mode == "road":
        hz = 600; vx = 540; yb = 1480; d = ImageDraw.Draw(img)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.polygon([(vx - 4, hz), (vx + 4, hz), (980, yb), (100, yb)], fill=(36, 38, 52, 255))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        d.line([(vx - 4, hz), (100, yb)], fill=(220, 220, 230), width=4); d.line([(vx + 4, hz), (980, yb)], fill=(220, 220, 230), width=4)
        d.line([(0, hz), (W, hz)], fill=(80, 70, 130), width=2)
        for j in range(14):
            f0, f1 = (j / 14) ** 2, ((j + 0.5) / 14) ** 2
            d.line([(vx, hz + (yb - hz) * f0), (vx, hz + (yb - hz) * f1)], fill=(240, 210, 90), width=max(1, int(2 + 8 * f1)))
        def ypos(m): return yb - (math.log10(m) - 1) / (math.log10(6000) - 1) * (yb - hz - 20)
        for m in (10, 100, 1000):
            y = ypos(m); f = (y - hz) / (yb - hz); hwid = 4 + f * 436
            d.line([(vx - hwid, y), (vx + hwid, y)], fill=(90, 95, 120), width=2)
            d.text((vx - hwid - 14, y), _mm_fmt(m), font=F(24, "Bold"), fill=(150, 155, 180), anchor="rm")
        marks = [(25.7, "Earth · 2 mm speck", (140, 190, 255)), (133.7, "Jupiter · a coin", (230, 190, 140)), (246, "Saturn", (240, 215, 160)),
                 (493, "Uranus", (160, 225, 235)), (772, "Neptune · 772 m", (110, 150, 245)), (4445, "Voyager 1 · 4.4 km", acc)]
        n = len(marks)
        for i, (m, lab, col) in enumerate(marks):
            qa = ease((bp - i * 0.13) / 0.12)
            if qa <= 0: continue
            y = ypos(m); f = (y - hz) / (yb - hz); hwid = 4 + f * 436; side = 1 if i % 2 == 0 else -1
            x = vx + side * (hwid + 10); ph = 20 + 60 * f
            d.line([(x, y), (x, y - ph)], fill=mix((5, 7, 15), col, qa), width=4)
            d.ellipse([x - 7, y - ph - 7, x + 7, y - ph + 7], fill=mix((5, 7, 15), col, qa))
            fs = 30 if i < 5 else 36; tw = F(fs, "Black").getlength(lab) / 2 + 12
            text(img, (min(W - tw, max(tw, x)), y - ph - 30), lab, fs, col, w="Black", stroke=3, a=qa)
        _cs_ball(img, vx, yb + 40, 14)
        text(img, (vx, yb + 90), "you are here, with the basketball", 26, (230, 210, 180), w="Bold", stroke=3)
        text(img, (540, 520), "log-scale road", 26, (200, 205, 225), w="Bold", stroke=3)
        return


# ---- scale69: "twomoons" — two Moons side by side inside Earth's core (NASA: core radius 3,485 km, Moon radius 1,737.4 km;
# 20 km to spare in total), x-ray style: wireframe globe + translucent mantle + glowing iron core; volume = 8.07 Moons; USGS inner core
# radius ~1,220 km = 70% of the Moon's width. Modes: hook/tail | xray (solid Earth fades to x-ray, core lights, 2,886 km depth arrow) |
# drop (two Moons fall in one after the other, sum bar, edge magnifier with the ~10 km gap) | volume (8 Moon icons melt into the core,
# level rises) | inner (zoom 2.2x on the centre: inner core beside a Moon at the same scale, width bars).
TM_C = (540, 930); TM_RE = 470.0; TM_K = TM_RE / 6371.0
_tm = {}
def _tm_core(z=1.0):
    key = round(z, 2)
    if key in _tm: return _tm[key]
    r = 3485 * TM_K * z; s = int(2 * r + 40); h = s / 2
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); d = np.hypot(xx - h, yy - h) / r
    rng = np.random.default_rng(69); nz = np.zeros((s, s), np.float32)
    for o in range(4):
        n = 5 * 2 ** o; lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
        nz += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.6 ** o)
    ri = 1220 / 3485
    c_in = np.array((255, 248, 220), np.float32); c_mid = np.array((255, 170, 60), np.float32); c_out = np.array((200, 70, 20), np.float32)
    u = np.clip((d - ri) / (1 - ri), 0, 1)[..., None]
    rgb = np.where((d <= ri)[..., None], c_in * (1 - 0.15 * d[..., None] / ri), c_mid * (1 - u) + c_out * u)
    rgb = rgb * (1 + 0.18 * nz[..., None])
    al = np.clip((1 - d) * r, 0, 1) * 235
    im = Image.fromarray(np.concatenate([np.clip(rgb, 0, 255), al[..., None]], 2).astype(np.uint8), "RGBA")
    if len(_tm) > 30: _tm.clear()
    _tm[key] = im; return im

def _tm_xray(img, a=1.0, z=1.0, cx=None, cy=None):
    cx = TM_C[0] if cx is None else cx; cy = TM_C[1] if cy is None else cy; r = TM_RE * z
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    dl.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(10, 40, 70, int(170 * a)))
    for k in range(1, 6):  # latitude lines
        yy = cy + r * (k / 3 - 1); hw = math.sqrt(max(0, r * r - (yy - cy) ** 2))
        dl.ellipse([cx - hw, yy - hw * 0.12, cx + hw, yy + hw * 0.12], outline=(120, 230, 255, int(70 * a)), width=2)
    for k in range(-2, 3):  # meridians
        w = r * abs(math.sin(k * math.pi / 6))
        if w > 2: dl.ellipse([cx - w, cy - r, cx + w, cy + r], outline=(120, 230, 255, int(70 * a)), width=2)
    dl.line([(cx, cy - r), (cx, cy + r)], fill=(120, 230, 255, int(70 * a)), width=2)
    dl.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 240, 255, al), width=5)
    img.alpha_composite(lay)
    R.paste_c(img, R.radial(int(r * 2.3), [(0.8, (120, 230, 255, 0)), (0.87, (120, 230, 255, int(70 * a))), (1, (120, 230, 255, 0))]), cx, cy)

def _tm_moon(r): return R.moon19(int(r), -1.0)

def _tm_scene(img, th, t, moons=2, core=1.0, xray=1.0, solid=0.0, drop=(1.0, 1.0)):
    cx, cy = TM_C
    if solid > 0: R.paste_c(img, R.earth_sprite(int(TM_RE), glow=None), cx, cy, solid)
    _tm_xray(img, xray)
    rc = 3485 * TM_K
    R.paste_c(img, R.radial(int(rc * 2.8), [(0, (255, 170, 60, int(110 * core))), (1, (255, 120, 30, 0))]), cx, cy)
    R.paste_c(img, _tm_core(), cx, cy, core)
    rm = 1737.4 * TM_K
    for i in range(moons):
        q = drop[i]; x = cx + (-1 if i == 0 else 1) * rm; y = cy - (1 - q) * 1100
        if q > 0: R.paste_c(img, _tm_moon(rm), x, y)

def _tm_hook(img, th, t):
    _tm_scene(img, th, t)
    acc2 = tuple(th["accent2"])
    text(img, (TM_C[0], TM_C[1] - 3485 * TM_K - 40), "Earth's iron core", 34, (255, 210, 150), w="Black", stroke=4)
    text(img, (TM_C[0] - 1737.4 * TM_K, TM_C[1]), "MOON", 40, (255, 255, 255), w="Black", stroke=4)
    text(img, (TM_C[0] + 1737.4 * TM_K, TM_C[1]), "MOON", 40, (255, 255, 255), w="Black", stroke=4)
    text(img, (TM_C[0], TM_C[1] + TM_RE + 50), "x-ray view of Earth · to scale", 30, acc2, w="Bold", stroke=3)

def twomoons_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); cx, cy = TM_C
    if mode in ("hook", "tail"): _tm_hook(img, th, t); return
    if mode == "xray":
        q = ease((t - 0.3) / 1.0); qc = ease((t - 1.0) / 0.8)
        _tm_scene(img, th, t, moons=0, core=qc, xray=q, solid=1 - q)
        q2 = ease((t - 1.8) / 0.6); rc = 3485 * TM_K; d = ImageDraw.Draw(img)
        if q2 > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.line([(cx, cy - TM_RE), (cx, cy - rc)], fill=acc2 + (int(255 * q2),), width=6)
            dl.polygon([(cx - 16, cy - rc - 18), (cx + 16, cy - rc - 18), (cx, cy - rc + 4)], fill=acc2 + (int(255 * q2),))
            dl.line([(cx - rc, cy + rc + 40), (cx + rc, cy + rc + 40)], fill=acc + (int(255 * q2),), width=6)
            for xx in (cx - rc, cx + rc): dl.line([(xx, cy + rc + 24), (xx, cy + rc + 56)], fill=acc + (int(255 * q2),), width=6)
            img.alpha_composite(lay)
            text(img, (cx + 30, cy - (TM_RE + rc) / 2), "2,886 km of rock", 34, acc2, w="Black", stroke=4, anchor="lm", a=q2)
            text(img, (cx, cy + rc + 95), "6,970 km", 52, acc, w="Black", stroke=5, a=q2)
        return
    if mode == "drop":
        q1 = ease((t - 0.2) / 0.9); q2 = ease((t - 1.3) / 0.9)
        q1 = 1 - (1 - q1) ** 2; q2 = 1 - (1 - q2) ** 2
        _tm_scene(img, th, t, moons=2, drop=(q1, q2))
        qm = ease((t - 2.6) / 0.6)
        if qm > 0:
            rc = 3485 * TM_K; ex, ey = cx + rc, cy; mx, my, mr = 850, 1300, 150; z = 30.0
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.line([(ex, ey), (mx - mr * 0.7, my - mr * 0.7)], fill=(255, 255, 255, int(200 * qm)), width=3)
            dl.ellipse([ex - 14, ey - 14, ex + 14, ey + 14], outline=(255, 255, 255, int(255 * qm)), width=3)
            dl.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(30, 12, 6, int(245 * qm)))
            # inside the lens: core boundary (vertical line), moon edge 20.4 km / 2 = 10.2 km to its left, 1 km = z px... show 10 km = 120 px
            kk = 12.0; xb = mx + 60; xm = xb - 10.2 * kk
            dl.rectangle([mx - mr, my - mr, xb, my + mr], fill=(230, 120, 40, int(235 * qm)))
            dl.rectangle([xb, my - mr, mx + mr, my + mr], fill=(12, 40, 70, int(240 * qm)))
            dl.rectangle([mx - mr, my - mr, xm, my + mr], fill=(185, 185, 190, int(255 * qm)))
            m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([mx - mr + 3, my - mr + 3, mx + mr - 3, my + mr - 3], fill=255)
            keep = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(keep).line([(ex, ey), (mx - mr * 0.7, my - mr * 0.7)], fill=(255, 255, 255, int(200 * qm)), width=3)
            ImageDraw.Draw(keep).ellipse([ex - 14, ey - 14, ex + 14, ey + 14], outline=(255, 255, 255, int(255 * qm)), width=3)
            lens = lay.copy(); lens.putalpha(Image.fromarray(np.minimum(np.asarray(lens.getchannel("A")), np.asarray(m))))
            img.alpha_composite(keep); img.alpha_composite(lens)
            d = ImageDraw.Draw(img); d.ellipse([mx - mr, my - mr, mx + mr, my + mr], outline=(255, 255, 255), width=5)
            d.line([(xm, my + 40), (xb, my + 40)], fill=(255, 255, 255), width=4)
            text(img, ((xm + xb) / 2, my + 80), "~10 km", 34, (255, 255, 255), w="Black", stroke=4, a=qm)
            text(img, (xm - 55, my - 60), "MOON", 26, (60, 60, 66), w="Black", a=qm)
            text(img, (xb + 45, my - 60), "ROCK", 24, (150, 220, 255), w="Black", a=qm)
            text(img, (mx - mr - 20, my - 20), "edge of the core,", 28, (255, 220, 180), w="Bold", stroke=3, anchor="rm", a=qm)
            text(img, (mx - mr - 20, my + 18), "magnified", 28, (255, 220, 180), w="Bold", stroke=3, anchor="rm", a=qm)
        return
    if mode == "volume":
        _tm_scene(img, th, t, moons=0, core=0.35)
        rc = 3485 * TM_K; lvl = easeio((t - 1.0) / max(1.0, dur - 1.6))
        # level of molten moon inside the core disc (area fraction is illustrative: count in the box is the real number)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        ytop = cy + rc - 2 * rc * lvl; dl.rectangle([cx - rc, ytop, cx + rc, cy + rc], fill=(200, 200, 210, 230))
        m = Image.new("L", img.size, 0); ImageDraw.Draw(m).ellipse([cx - rc, cy - rc, cx + rc, cy + rc], fill=255)
        lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m)))); img.alpha_composite(lay)
        n = int(8 * lvl + 1e-6); rs = 34
        for i in range(8):
            x = 540 + (i - 3.5) * 100; y = 1440
            if i < n:
                d = ImageDraw.Draw(img); d.ellipse([x - rs, y - rs, x + rs, y + rs], outline=(200, 200, 210), width=3)
            else: R.paste_c(img, _tm_moon(rs), x, y)
        text(img, (540, 1510), f"{min(8.07, 8.07 * lvl):.1f} Moons poured in", 40, (230, 230, 240), w="Black", stroke=4)
        return
    if mode == "inner":
        zq = easeio((t - 0.2) / 1.2); z = lerp(1.0, 1.55, zq); cy = lerp(TM_C[1], 820, zq); rc = 3485 * TM_K * z
        R.paste_c(img, R.radial(int(rc * 2.6), [(0, (255, 170, 60, 90)), (1, (255, 120, 30, 0))]), cx, cy)
        R.paste_c(img, _tm_core(z), cx, cy)
        ri = 1220 * TM_K * z; q = ease((t - 1.4) / 0.6)
        d = ImageDraw.Draw(img); d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], outline=(255, 255, 240), width=4)
        if q > 0:
            ri2 = 1220 * TM_K * 1.0; rm2 = 1737.4 * TM_K * 1.0; yb = 1370
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rounded_rectangle([90, 1225, 990, 1550], 26, fill=(0, 0, 0, int(200 * q)))
            dl.ellipse([320 - ri2, yb - ri2, 320 + ri2, yb + ri2], fill=(255, 245, 210, int(255 * q)))
            img.alpha_composite(lay)
            R.paste_c(img, _tm_moon(rm2), 740, yb, q)
            text(img, (320, yb + rm2 + 25), "inner core 2,440 km", 30, (255, 240, 200), w="Black", stroke=3, a=q)
            text(img, (740, yb + rm2 + 25), "Moon 3,475 km", 30, (230, 230, 240), w="Black", stroke=3, a=q)
        text(img, (cx, cy - ri - 36), "solid inner core", 34, (255, 250, 230), w="Black", stroke=4)
        return


def chrome(img, th, gt, total):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, int(W * gt / total), 10], fill=tuple(th["accent"]))
    d.text((W / 2, 1720), HANDLE, font=F(34, "Bold"), fill=R.CYAN, anchor="mm")

def frame(m, durs, gt, chunks, arr):
    th = m.THEME; beats = m.BEATS; total = sum(durs); acc = 0
    for i, (b, d) in enumerate(zip(beats, durs)):
        if gt < acc + d: break
        acc += d
    t = gt - acc; v = b["vis"]
    img = K.bg(gt, th)
    if v["type"] == "gap":
        tot_km, gap_km = gap_vis(img, v, th, gt, t, d, arr)
        # headline (always on: the number is on screen from frame 0)
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 120), hl["num"], 118 if len(hl["num"]) < 12 else 96, tuple(th["accent"]))
        text(img, (W / 2, 215), hl["top"], 50, (255, 255, 255))
        if v.get("show_total"):
            p = 1.0 if v.get("moon") == "mean" else easeio((t - 0.3) / 1.2)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([20, 1090, 420, 1450], 26, fill=(8, 10, 24, 225), outline=tuple(th["accent"]) + (160,), width=3); img.alpha_composite(lay)
            dd = ImageDraw.Draw(img)
            dd.text((220, 1135), "7 planets, side by side", font=F(28, "Bold"), fill=(200, 205, 220), anchor="mm")
            dd.text((220, 1195), f"{tot_km * p:,.0f} km", font=F(58, "Black"), fill=tuple(th["accent"]), anchor="mm")
            dd.text((220, 1265), "gap tonight" if v.get("moon") == "mean" else "gap, Moon at its farthest", font=F(28, "Bold"), fill=(200, 205, 220), anchor="mm")
            dd.text((220, 1325), f"{gap_km:,.0f} km", font=F(58, "Black"), fill=tuple(th["accent2"]), anchor="mm")
            diff = gap_km - tot_km
            dd.text((220, 1400), (f"{diff:,.0f} km to spare" if diff >= 0 else f"{-diff:,.0f} km too long"), font=F(34, "ExtraBold"), fill=(140, 255, 160) if diff >= 0 else (255, 110, 110), anchor="mm")
        if v.get("sub"): text(img, (W / 2, 290), v["sub"], 40, tuple(th["accent2"]), w="ExtraBold")
    elif v["type"] == "inside":
        inside_vis(img, v, th, gt, t, d)
    elif v["type"] == "storm":
        storm_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.75)))
        sh = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); a_ = np.zeros((330, W), np.uint8) + np.linspace(200, 0, 330).astype(np.uint8)[:, None]
        sh.putalpha(Image.fromarray(a_)); img.alpha_composite(sh)
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 140), hl["num"], 124 if len(hl["num"]) < 12 else 96, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 245), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] == "thinring":
        thinring_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.75)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 160), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 265), hl["top"], 50, (255, 255, 255), stroke=3)
    elif v["type"] == "fillsun":
        fillsun_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] == "mapfit":
        mapfit_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] == "bhfit":
        bhfit_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] == "moonorbit":
        moonorbit_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] == "jupfill":
        jupfill_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] in ("ballearth", "marble"):
        (ballearth_vis if v["type"] == "ballearth" else marble_vis)(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] in ("jupsun", "andromeda", "redgiant", "sand", "magbubble", "sugarcube", "saturnfloat", "olympus", "hexagon", "moonmap", "sunspot", "carve", "sgra", "borehole", "waterball", "canyon", "ownwidth", "beltball", "pixel", "marathon", "beadjar", "moonchain", "pillars", "cometail", "ringgap", "moonplanet", "trappist", "shadow", "jets", "core", "disc", "sunshare", "suncore", "eclipse", "poolball", "drift", "geocorona", "comabloom", "pyramids", "neptune", "sunrow", "cupsys", "oort", "bennu", "marblemoon", "courtstar", "ringcore", "plateatom", "eggcrust", "paperfold", "fruitstand", "pitch", "dinorock", "granules", "cosmiccal", "unibus", "twomoons", "landmars", "seesaw", "jetloop", "gridiron", "phobos", "inchmile", "lightrace", "armlength", "moonball", "pizza"):
        {"jupsun": jupsun_vis, "andromeda": andromeda_vis, "redgiant": redgiant_vis, "sand": globals().get("sand_vis"), "magbubble": globals().get("magbubble_vis"),
         "sugarcube": globals().get("sugarcube_vis"), "saturnfloat": globals().get("saturnfloat_vis"), "olympus": globals().get("olympus_vis"),
         "hexagon": globals().get("hexagon_vis"), "moonmap": globals().get("moonmap_vis"), "sunspot": globals().get("sunspot_vis"), "carve": globals().get("carve_vis"), "sgra": globals().get("sgra_vis"), "borehole": globals().get("borehole_vis"), "waterball": globals().get("waterball_vis"), "canyon": globals().get("canyon_vis"), "ownwidth": globals().get("ownwidth_vis"), "beltball": globals().get("beltball_vis"), "pixel": globals().get("pixel_vis"), "marathon": globals().get("marathon_vis"), "beadjar": globals().get("beadjar_vis"), "moonchain": globals().get("moonchain_vis"), "pillars": globals().get("pillars_vis"), "cometail": globals().get("cometail_vis"), "ringgap": globals().get("ringgap_vis"), "moonplanet": globals().get("moonplanet_vis"), "trappist": globals().get("trappist_vis"), "shadow": globals().get("shadow_vis"), "jets": globals().get("jets_vis"), "core": globals().get("core_vis"), "disc": globals().get("disc_vis"), "sunshare": globals().get("sunshare_vis"), "suncore": globals().get("suncore_vis"), "eclipse": globals().get("eclipse_vis"), "poolball": globals().get("poolball_vis"), "drift": globals().get("drift_vis"), "geocorona": globals().get("geocorona_vis"), "comabloom": globals().get("comabloom_vis"), "pyramids": globals().get("pyramids_vis"), "neptune": globals().get("neptune_vis"), "sunrow": globals().get("sunrow_vis"), "cupsys": globals().get("cupsys_vis"), "oort": globals().get("oort_vis"), "bennu": globals().get("bennu_vis"), "marblemoon": globals().get("marblemoon_vis"), "courtstar": globals().get("courtstar_vis"), "ringcore": globals().get("ringcore_vis"), "plateatom": globals().get("plateatom_vis"), "eggcrust": globals().get("eggcrust_vis"), "paperfold": globals().get("paperfold_vis"), "fruitstand": globals().get("fruitstand_vis"), "pitch": globals().get("pitch_vis"), "dinorock": globals().get("dinorock_vis"), "granules": globals().get("granules_vis"), "cosmiccal": globals().get("cosmiccal_vis"), "unibus": globals().get("unibus_vis"), "twomoons": globals().get("twomoons_vis"), "landmars": globals().get("landmars_vis"), "seesaw": globals().get("seesaw_vis"), "jetloop": globals().get("jetloop_vis"), "gridiron": globals().get("gridiron_vis"), "phobos": globals().get("phobos_vis"), "inchmile": globals().get("inchmile_vis"), "lightrace": globals().get("lightrace_vis"), "armlength": globals().get("armlength_vis"), "moonball": globals().get("moonball_vis"), "pizza": globals().get("pizza_vis")}[v["type"]](img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] == "dwarf":
        dwarf_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.8)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 170), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 280), hl["top"], 52, (255, 255, 255), stroke=3)
    elif v["type"] == "starinside":
        starinside_vis(img, v, th, t, d, easeio((t - 0.2) / max(0.8, d * 0.75)))
        hl = v.get("head") or m.BIG
        text(img, (W / 2, 160), hl["num"], 124 if len(hl["num"]) < 12 else 100, tuple(th["accent"]), stroke=4)
        text(img, (W / 2, 265), hl["top"], 52, (255, 255, 255), stroke=3)
    chrome(img, th, gt, total)
    K.draw_caption(img, chunks, gt, y=1590)
    return img

# ---- scale56: "bennu" — asteroid Bennu (~500 m wide, OSIRIS-REx) beside the Empire State Building (443 m to the antenna tip) at ONE scale
# (1.3 px per metre) on a night skyline; mass = 7.33e10 kg from bulk density 1,190 kg/m³ × volume 6.16e7 m³ (own calc, ~73 million t);
# cut = cutaway with glowing gaps, macroporosity ~40–50%; touch = spacecraft touches the top and the surface sprays like a ball pit;
# odds = 24 Sep 2182 calendar card + a 1-in-2,700 dot grid (NASA 2023 estimate). The boulder sprite is render._bennu29 (EP29).
BN_K = 1.3; BN_GY = 1380; BN_X = 680
def _bn_city(img, a=1.0):
    if "city" not in _bn_c:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = random.Random(56)
        x = 0
        while x < W:
            w = rng.randint(40, 90); h = rng.randint(60, 220)
            d.rectangle([x, BN_GY - h, x + w, BN_GY], fill=(22, 26, 44, 255))
            for wy in range(BN_GY - h + 10, BN_GY - 8, 18):
                for wx in range(x + 6, x + w - 8, 14):
                    if rng.random() < 0.35: d.rectangle([wx, wy, wx + 5, wy + 8], fill=(255, 214, 140, 200))
            x += w + rng.randint(2, 10)
        d.rectangle([0, BN_GY, W, H], fill=(10, 12, 22, 255))
        _bn_c["city"] = lay
    R.paste_c(img, _bn_c["city"], W / 2, H / 2, a)
_bn_c = {}
def _bn_esb(img, x, a=1.0, col=(200, 210, 235)):
    """Empire State Building silhouette, 443 m to the tip (roof 381 m), stepped setbacks"""
    k = BN_K; d = ImageDraw.Draw(img); c = mix((5, 7, 15), col, a)
    steps = [(0, 26, 129), (26, 85, 90), (85, 320, 57), (320, 373, 40), (373, 381, 26), (381, 408, 14), (408, 443, 3)]
    for y0, y1, w in steps:
        d.rectangle([x - w * k / 2, BN_GY - y1 * k, x + w * k / 2, BN_GY - y0 * k], fill=c)
    for yy in range(int(BN_GY - 315 * k), BN_GY - 40, 9):
        d.line([(x - 22 * k, yy), (x + 22 * k, yy)], fill=mix((5, 7, 15), (255, 220, 150), a * 0.35), width=1)
def _bn_rock(img, cx, cy, diam_px, cut=False, a=1.0, glow=0.0):
    full, cutimg = R._bennu29(); s = diam_px / 800.0
    src = cutimg if cut else full
    key = (int(diam_px), cut)
    if key not in _bn_c:
        _bn_c[key] = src.resize((int(900 * s), int(900 * s)), Image.LANCZOS)
    spr = _bn_c[key]
    if not cut:
        bg = Image.new("RGBA", spr.size, (0, 0, 0, 0)); db = ImageDraw.Draw(bg); hw = spr.width / 2
        db.polygon([(hw - 380 * s, hw), (hw, hw - 340 * s), (hw + 380 * s, hw), (hw, hw + 340 * s)], fill=(58, 54, 50, 255))
        bg = bg.filter(ImageFilter.GaussianBlur(10 * s)); bg.alpha_composite(spr); spr = bg
    if glow > 0:
        bg = Image.new("RGBA", spr.size, (0, 0, 0, 0)); db = ImageDraw.Draw(bg); hw = spr.width / 2
        db.polygon([(hw - 400 * s, hw), (hw, hw - 360 * s), (hw + 400 * s, hw), (hw, hw + 360 * s)], fill=(255, 170, 80, int(170 * glow)))
        bg = bg.filter(ImageFilter.GaussianBlur(6)); bg.alpha_composite(spr); spr = bg
    R.paste_c(img, spr, cx, cy, a)
def _bn_scene(img, th, t, a=1.0, brackets=True):
    _bn_city(img, a); _bn_esb(img, 190, a)
    dpx = 565 * BN_K; cy = BN_GY - 360 / 400 * dpx / 2 - 6
    _bn_rock(img, BN_X, cy, dpx, a=a)
    if brackets:
        d = ImageDraw.Draw(img); acc = tuple(th["accent"]); acc2 = tuple(th["accent2"])
        for x, top, lab, col in [(60, BN_GY - 443 * BN_K, "443 m", acc2), (1064, BN_GY - 360 / 400 * dpx - 6, "~500 m", acc)]:
            d.line([(x, top), (x, BN_GY)], fill=col, width=4)
            for yy in (top, BN_GY): d.line([(x - 14, yy), (x + 14, yy)], fill=col, width=4)
        text(img, (130, BN_GY - 443 * BN_K - 40), "EMPIRE STATE", 30, acc2, w="Black", stroke=4, a=a)
        text(img, (130, BN_GY - 443 * BN_K - 5), "443 m", 30, acc2, w="Black", stroke=4, a=a)
        text(img, (BN_X, BN_GY - 360 / 400 * dpx - 70), "ASTEROID BENNU", 36, acc, w="Black", stroke=4, a=a)
        text(img, (BN_X, BN_GY - 360 / 400 * dpx - 30), "~500 m tall & wide", 32, acc, w="Black", stroke=4, a=a)
    text(img, (W / 2, BN_GY + 60), "same scale · drawn by code", 26, (200, 205, 225), w="Bold", stroke=3, a=a)
def bennu_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail", "side"):
        _bn_scene(img, th, t); return
    if mode == "mass":
        _bn_scene(img, th, t, brackets=False)
        n = 73_300_000 * easeio(bp / 0.7)
        text(img, (W / 2, 470), f"{n:,.0f} t", 84, acc, stroke=4)
        text(img, (W / 2, 555), "own calc: 1,190 kg/m³ × 61.6 million m³", 30, (220, 225, 240), w="Bold", stroke=3)
        return
    if mode == "cut":
        _bn_city(img); _bn_esb(img, 190, 0.35)
        dpx = 565 * BN_K; cy = BN_GY - 360 / 400 * dpx / 2 - 6
        _bn_rock(img, BN_X, cy, dpx, cut=True, glow=ease(bp / 0.4))
        text(img, (W / 2, 470), "40–50% EMPTY", 84, acc, stroke=4, a=ease(bp / 0.3))
        text(img, (W / 2, 555), "gaps between the boulders (OSIRIS-REx)", 30, (220, 225, 240), w="Bold", stroke=3)
        return
    if mode == "touch":
        _bn_scene(img, th, t, brackets=False)
        dpx = 565 * BN_K; top = BN_GY - 360 / 400 * dpx - 6
        q = easeio(bp / 0.5); sx, sy = BN_X, lerp(360, top - 150, q)
        d = ImageDraw.Draw(img)
        d.rectangle([sx - 40, sy - 40, sx + 40, sy + 40], fill=(225, 225, 235)); d.rectangle([sx - 170, sy - 18, sx - 48, sy + 18], fill=(70, 110, 200))
        d.rectangle([sx + 48, sy - 18, sx + 170, sy + 18], fill=(70, 110, 200)); d.line([(sx, sy + 40), (sx, sy + 150 * q)], fill=(220, 220, 230), width=8)
        if bp > 0.5:
            rng = random.Random(7); pp = (bp - 0.5) / 0.5
            for _ in range(70):
                ang = rng.uniform(-2.6, -0.5); sp = rng.uniform(60, 260); r = rng.choice([4, 6, 9])
                x = BN_X + math.cos(ang) * sp * pp * 1.5; y = top + math.sin(ang) * sp * pp * 1.5 + 200 * pp * pp
                d.ellipse([x - r, y - r, x + r, y + r], fill=(150, 140, 125))
        text(img, (W / 2, 470), "IT SANK IN", 84, acc, stroke=4, a=ease((bp - 0.5) / 0.2))
        text(img, (W / 2, 555), "like stepping into a ball pit", 34, (230, 235, 245), w="Bold", stroke=3, a=ease((bp - 0.6) / 0.2))
        return
    if mode == "odds":
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([90, 400, 990, 1450], 34, fill=(8, 12, 26, 220)); img.alpha_composite(lay)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([340, 450, 740, 700], 24, fill=(235, 235, 240)); d.rectangle([340, 450, 740, 530], fill=(220, 70, 70))
        d.text((540, 490), "SEP 2182", font=F(52, "Black"), fill=(255, 255, 255), anchor="mm"); d.text((540, 615), "24", font=F(120, "Black"), fill=(30, 30, 40), anchor="mm")
        cols, rows = 60, 45; x0, y0, s = 150, 760, 13
        shown = int(cols * rows * min(1, bp / 0.6))
        for i in range(shown):
            x, y = x0 + (i % cols) * s, y0 + (i // cols) * s
            red = (i == 1717)
            d.ellipse([x, y, x + 8, y + 8], fill=(255, 80, 70) if red and bp > 0.6 else (110, 120, 150))
        if bp > 0.6:
            i = 1717; x, y = x0 + (i % cols) * s + 4, y0 + (i // cols) * s + 4
            R_ = 22 + 6 * math.sin(t * 6); d.ellipse([x - R_, y - R_, x + R_, y + R_], outline=(255, 80, 70), width=4)
        text(img, (W / 2, 1400), "1 in 2,700 · NASA estimate (2023)", 34, acc, w="Black", stroke=3, a=ease((bp - 0.6) / 0.2))
        return

# ---- scale59: "ringcore" — Saturn WITH its rings inside the Sun's core, one scale (core = 0.25 R_sun, MSFC: 20–25%).
# Sun radius 695,700 km (NASA) -> core 347,850 km wide; Saturn equatorial 120,536 km (polar 108,728), main rings out to the A ring's
# outer edge 136,775 km (PDS Rings Node) -> 273,550 km wide = 37,150 km spare each side; at 0.20 R_sun (278,280 km) still 2,365 km spare.
# Rings drawn from the radial profile (C 74,658–92,000 / B 92,000–117,580 / Cassini 117,580–122,170 / A 122,170–136,775, Encke 133,589).
RC_C = (W / 2, 900); RC_R = 440.0; RC_CORE_KM = 173925.0
RC_PROFILE = [(74658, 92000, (150, 135, 118), 80), (92000, 117580, (232, 214, 176), 235), (117580, 122170, (95, 85, 72), 30),
              (122170, 136775, (208, 192, 160), 190)]
_rc = {}
def _rc_plasma(k):
    key = ("p", k)
    if key in _rc: return _rc[key]
    s = int(2 * RC_R) + 4; h = s / 2; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); r = np.hypot(xx - h, yy - h) / RC_R
    rng = np.random.default_rng(590 + k); nz = np.zeros((s, s), np.float32)
    for o in range(5):
        n = 6 * 2 ** o; lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
        nz += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.7 ** o)
    ridge = 1 - np.abs(nz) * 2.2  # bright filaments
    base = np.clip(1.0 - 0.35 * r ** 2, 0, 1)
    I = np.clip(base * (0.78 + 0.32 * ridge), 0, 1.15)
    hot, warm, edge = np.array((255, 255, 248), np.float32), np.array((255, 222, 140), np.float32), np.array((255, 150, 70), np.float32)
    u = np.clip(r, 0, 1)[..., None]
    rgb = np.where(u < 0.6, hot * (1 - u / 0.6) + warm * (u / 0.6), warm * (1 - (u - 0.6) / 0.4) + edge * ((u - 0.6) / 0.4))
    rgb = rgb * np.clip(I, 0, 1)[..., None] + 40 * np.clip(I - 1, 0, 0.2)[..., None]
    al = np.clip((RC_R - np.hypot(xx - h, yy - h) + 1), 0, 1) * 255
    im = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA")
    _rc[key] = im; return im
def _rc_core(img, c, rpx, t, a=1.0):
    """seething core disc: 3 plasma fields cross-faded in a 3 s loop"""
    ph = (t / 1.2) % 3; i = int(ph); f = ph - i
    im = Image.blend(_rc_plasma(i), _rc_plasma((i + 1) % 3), easeio(f))
    if abs(rpx - RC_R) > 0.5: im = im.resize((max(2, int(2 * rpx)), max(2, int(2 * rpx))), Image.LANCZOS)
    R.paste_c(img, im, c[0], c[1], a)
def _rc_saturn(kpx, rmax=136775.0, rings=1.0, tilt=0.30, rot=-14):
    """Saturn + rings sprite (px per km = kpx); back half of the rings, oblate globe, front half"""
    key = (round(kpx * 1e7), int(rmax / 500), round(rings, 2))
    if key in _rc: return _rc[key]
    if len(_rc) > 90:
        for k_ in [k_ for k_ in _rc if k_[0] != "p"][:60]: _rc.pop(k_)
    Rout = 136775 * kpx; S = int(2 * Rout + 16); h = S / 2
    back = Image.new("RGBA", (S, S), (0, 0, 0, 0)); front = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    db, df = ImageDraw.Draw(back), ImageDraw.Draw(front)
    if rings > 0:
        step = max(0.6, 1.0 / max(kpx * 1000, 0.001) * 0) or 1.0
        rk = 74658.0
        while rk < min(rmax, 136775):
            rp = rk * kpx
            col, al = (0, 0, 0), 0
            for (r0, r1, c_, a_) in RC_PROFILE:
                if r0 <= rk < r1: col, al = c_, a_
            if abs(rk - 133589) < 700: al = 20
            al = int(al * rings * (0.85 + 0.15 * math.sin(rk / 900.0)))
            if al > 0:
                bb = [h - rp, h - rp * tilt, h + rp, h + rp * tilt]
                db.arc(bb, 180, 360, fill=col + (al,), width=2); df.arc(bb, 0, 180, fill=col + (al,), width=2)
            rk += max(1.0 / kpx, 120.0)
    gr = max(2, int(60268 * kpx))
    glob = R.planet_sprite(gr, (226, 196, 140), light=(-0.3, -0.45))
    glob = glob.resize((glob.width, max(2, int(glob.height * 0.902))), Image.LANCZOS)
    gl = Image.new("RGBA", (S, S), (0, 0, 0, 0)); gl.alpha_composite(glob, (int(h - glob.width / 2), int(h - glob.height / 2)))
    if gr > 20:  # bands, clipped to the globe
        bl = Image.new("RGBA", (S, S), (0, 0, 0, 0)); dbl = ImageDraw.Draw(bl)
        for j, (yy, cc) in enumerate(((-0.45, (190, 150, 100)), (-0.15, (240, 215, 165)), (0.12, (200, 160, 110)), (0.4, (215, 185, 130)))):
            y = h + yy * gr * 0.9; dbl.rectangle([0, y - gr * 0.06, S, y + gr * 0.06], fill=cc + (90,))
        bl = bl.filter(ImageFilter.GaussianBlur(max(1, gr / 25)))
        bl.putalpha(Image.fromarray(np.minimum(np.asarray(bl.getchannel("A")), np.asarray(gl.getchannel("A")))))
        gl.alpha_composite(bl)
    out = back; out.alpha_composite(gl); out.alpha_composite(front)
    out = out.rotate(rot, resample=Image.BICUBIC)
    _rc[key] = out; return out
def _rc_sun(img, c, Rs, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(28):
        u = k / 28; r = Rs * (1 - u); col = mix((205, 70, 30), (255, 214, 120), u ** 0.6)
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=col + (int(255 * a),))
    img.alpha_composite(lay)
def _rc_bar(img, x0, x1, y, col, lab, a=1.0, up=True):
    d = ImageDraw.Draw(img); cc = mix((5, 7, 15), col, a)
    d.line([(x0, y), (x1, y)], fill=cc, width=5)
    for x in (x0, x1): d.line([(x, y - 16), (x, y + 16)], fill=cc, width=5)
    text(img, ((x0 + x1) / 2, y + (-34 if up else 36)), lab, 34, col, w="Black", stroke=4, a=a)
def _rc_hook(img, th, t):
    k = RC_R / RC_CORE_KM
    _rc_core(img, RC_C, RC_R, t)
    d = ImageDraw.Draw(img); K.dashed_circle(d, *RC_C, RC_R + 3, (255, 110, 60), 4)
    R.paste_c(img, _rc_saturn(k), *RC_C)
    text(img, (RC_C[0], RC_C[1] + RC_R + 50), "the Sun's core", 42, (255, 200, 140), w="Black", stroke=4)
    text(img, (RC_C[0], RC_C[1] - RC_R - 46), "Saturn, rings and all", 42, tuple(th["accent2"]), w="Black", stroke=4)
def ringcore_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    k = RC_R / RC_CORE_KM
    if mode in ("hook", "tail"): _rc_hook(img, th, t); return
    if mode == "sun":
        z = math.exp(lerp(0, math.log(4.4), easeio((bp - 0.55) / 0.42)))
        Rs = 100 * z * 4; rc = Rs * 0.25; kk = rc / RC_CORE_KM
        _rc_sun(img, RC_C, Rs)
        op = ease((bp - 0.05) / 0.25)
        if op > 0:
            _rc_core(img, RC_C, max(2, rc * op), t)
            d = ImageDraw.Draw(img); K.dashed_circle(d, *RC_C, rc * op + 2, (120, 30, 10), 3)
        qs = ease((bp - 0.3) / 0.2)
        if qs > 0: R.paste_c(img, _rc_saturn(kk), *RC_C, qs)
        if z > 1.15:
            sh = Image.new("RGBA", (W, 340), (0, 0, 0, 0)); a_ = np.zeros((340, W), np.uint8) + (np.linspace(210, 0, 340) * min(1, (z - 1.15) / 0.6)).astype(np.uint8)[:, None]
            sh.putalpha(Image.fromarray(a_)); img.alpha_composite(sh)
            img.alpha_composite(sh.transpose(Image.FLIP_TOP_BOTTOM).resize((W, 520)), (0, H - 520))
        if z < 1.3:
            text(img, (RC_C[0], RC_C[1] + Rs + 50), "the Sun: 1,391,400 km wide", 38, (255, 220, 170), w="Black", stroke=4, a=1 - (z - 1) / 0.3)
            text(img, (RC_C[0], RC_C[1] - 150), "inner 25% = the core", 34, (110, 30, 10), w="Black", a=op * (1 - (z - 1) / 0.3))
        else:
            text(img, (RC_C[0], RC_C[1] + rc + 50), "347,900 km across", 44, (255, 235, 200), w="Black", stroke=5, a=min(1, (z - 1.3) / 1))
        return
    if mode == "row":
        _rc_core(img, RC_C, RC_R, t); d = ImageDraw.Draw(img); K.dashed_circle(d, *RC_C, RC_R + 3, (255, 110, 60), 4)
        gr = 60268 * k; n = 347850 / 120536; shown = min(n, 0.25 + bp * 3.3); x0 = RC_C[0] - RC_R
        glob = R.planet_sprite(int(gr), (226, 196, 140), light=(-0.3, -0.45)); glob = glob.resize((glob.width, int(glob.height * 0.902)), Image.LANCZOS)
        for j in range(3):
            fr = max(0.0, min(1.0, shown - j))
            if fr <= 0: continue
            cx = x0 + gr + 2 * gr * j; sp = glob.copy()
            if j == 2:
                cut = int(sp.width / 2 - gr + 2 * gr * (n - 2)); mk = Image.new("L", sp.size, 0); ImageDraw.Draw(mk).rectangle([0, 0, cut, sp.height], fill=255)
                sp.putalpha(Image.fromarray(np.minimum(np.asarray(sp.getchannel("A")), np.asarray(mk))))
            R.paste_c(img, sp, cx, RC_C[1], min(1, fr * 3))
        text(img, (RC_C[0], RC_C[1] + RC_R + 60), f"{min(shown, n):.1f} Saturns across", 56, acc, w="Black", stroke=5)
        text(img, (RC_C[0], RC_C[1] - RC_R - 46), "Saturn: 120,536 km wide", 40, (255, 255, 255), w="ExtraBold", stroke=4)
        return
    if mode == "rings":
        _rc_core(img, RC_C, RC_R, t); d = ImageDraw.Draw(img); K.dashed_circle(d, *RC_C, RC_R + 3, (255, 110, 60), 4)
        rmax = lerp(74658, 136775, easeio(bp / 0.5))
        R.paste_c(img, _rc_saturn(k, rmax=rmax, rot=0), *RC_C)
        q = ease((bp - 0.45) / 0.15)
        if q > 0:
            ro = 136775 * k; y = RC_C[1] + 150
            _rc_bar(img, RC_C[0] - RC_R, RC_C[0] + RC_R, RC_C[1] + RC_R + 60, (255, 230, 190), "core: 347,900 km", q, up=False)
            _rc_bar(img, RC_C[0] - ro, RC_C[0] + ro, RC_C[1] - 150, acc2, "rings: 273,550 km", q)
            for sx in (-1, 1):
                xa, xb = sorted([RC_C[0] + sx * ro, RC_C[0] + sx * RC_R])
                ImageDraw.Draw(img).rectangle([xa, RC_C[1] - 8, xb, RC_C[1] + 8], fill=mix((5, 7, 15), acc, q))
            text(img, (RC_C[0], RC_C[1] + 120), "37,000 km spare each side", 40, acc, w="Black", stroke=5, a=q)
        q2 = ease((bp - 0.78) / 0.15)
        if q2 > 0:
            K.dashed_circle(ImageDraw.Draw(img), *RC_C, RC_R * 0.8, mix((5, 7, 15), (255, 255, 255), q2), 4)
            text(img, (RC_C[0], RC_C[1] - RC_R * 0.8 - 30), "smallest estimate (20%): still fits", 32, (255, 255, 255), w="Black", stroke=4, a=q2)
        return
    if mode == "moon":
        y = 960; xe, xm = 110, 970; kk = (xm - xe) / 384400.0; d = ImageDraw.Draw(img)
        for xx in range(xe, xm, 18): d.line([(xx, y + 120), (xx + 9, y + 120)], fill=(150, 160, 200), width=3)
        text(img, ((xe + xm) / 2, y + 160), "Earth to the Moon: 384,400 km", 34, (200, 210, 240), w="Black", stroke=3)
        R.paste_c(img, R.earth_sprite(max(3, int(6371 * kk * 3))), xe, y + 120)
        R.paste_c(img, R.planet_sprite(max(3, int(1737 * kk * 3)), (200, 200, 205)), xm, y + 120)
        text(img, (xe, y + 200), "Earth", 30, (150, 200, 255), w="Black", stroke=3); text(img, (xm, y + 200), "Moon", 30, (220, 220, 230), w="Black", stroke=3)
        q = easeio(bp / 0.6); ro = 136775 * kk
        R.paste_c(img, _rc_saturn(kk, tilt=0.22, rot=0), xe + ro, y - 60, q)
        ww = 2 * ro * q
        d = ImageDraw.Draw(img); d.line([(xe, y + 60), (xe + ww, y + 60)], fill=acc2, width=8)
        text(img, (xe + ww / 2 if ww > 200 else xe + 100, y + 20), f"{71 * q:.0f}% of the way", 52, acc2, w="Black", stroke=5)
        text(img, (540, 600), "Saturn's rings, laid next to us", 40, (255, 255, 255), w="ExtraBold", stroke=4, a=ease(bp / 0.2))
        text(img, (540, 1300), "(Earth & Moon dots enlarged 3×)", 26, (170, 175, 200), w="Bold", stroke=3)
        return

# ---- scale60: "plateatom" — the Milky Way (100,000 ly, NASA) shrunk to a 26 cm dinner plate: k = 0.26 m / 9.4607e20 m = 2.75e-22.
# Own calc: Earth's orbit (2 AU = 2.992e11 m) -> 82 pm, smaller than one hydrogen atom (~0.106 nm = 2 Bohr radii); the Sun
# (1.3914e9 m) -> 0.38 pm (1/280 of that atom); Neptune's orbit (60.14 AU) -> 2.47 nm = ~23 hydrogen atoms in a row;
# Proxima (4.2465 ly) -> 11 µm (a hair is ~70 µm); Andromeda (2.5 million ly, NASA) -> 6.5 m. Sun ~26,000 ly from the centre -> 0.52 R.
PA_C = (W / 2, 880); PA_R = 400.0
_pa = {}
def _pa_plate(R_=PA_R):
    key = ("plate", int(R_))
    if key in _pa: return _pa[key]
    s = int(2 * R_ * 1.12) + 10; h = s / 2; Ro = R_ * 1.12
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); rr = np.hypot(xx - h, yy - h) / Ro
    ang = np.arctan2(yy - h, xx - h)
    base = np.array((26, 34, 70), np.float32); rim = np.array((44, 58, 112), np.float32)
    u = np.clip((rr - 0.72) / 0.28, 0, 1)[..., None]
    rgb = base * (1 - u) + rim * u
    hl = np.exp(-((rr - 0.86) / 0.05) ** 2) * (0.5 + 0.5 * np.cos(ang + 2.3)) ** 3  # glaze highlight on the rim
    rgb = rgb + 150 * hl[..., None]
    well = np.exp(-((rr - 0.72) / 0.012) ** 2) * 40; rgb = rgb + well[..., None]
    gold = np.exp(-((rr - 0.97) / 0.006) ** 2) * 1.0; rgb = rgb * (1 - gold[..., None]) + np.array((225, 190, 120), np.float32) * gold[..., None]
    al = np.clip((1 - rr) * Ro + 1, 0, 1) * 255
    im = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA")
    _pa[key] = im; return im
def _pa_gal(R_):
    key = ("gal", int(R_))
    if key not in _pa:
        if len([k_ for k_ in _pa if k_[0] == "gal"]) > 40: [_pa.pop(k_) for k_ in [k_ for k_ in _pa if k_[0] == "gal"][:30]]
        g = _galface(); _pa[key] = g.resize((max(2, int(g.width * R_ / DC_R)),) * 2, Image.LANCZOS)
    return _pa[key]
def _pa_scene(img, c, R_, t, a=1.0, here=True):
    R.paste_c(img, _pa_plate(R_) if int(R_) == int(PA_R) else _pa_plate(PA_R).resize((int(2 * R_ * 1.12) + 10,) * 2, Image.LANCZOS), c[0], c[1], a)
    g = _pa_gal(R_ * 0.92).rotate(-t * 4, resample=Image.BICUBIC)
    R.paste_c(img, g, c[0], c[1], a * 0.95)
    sx, sy = c[0] + 0.52 * R_ * 0.92 * math.cos(-2.2), c[1] + 0.52 * R_ * 0.92 * math.sin(-2.2)
    if here:
        d = ImageDraw.Draw(img); K.dashed_circle(d, sx, sy, max(8, R_ * 0.05), mix((5, 7, 15), (255, 255, 255), a), 3)
    return sx, sy
def _pa_atom(img, c, r, a=1.0, col=(120, 200, 255)):
    R.paste_c(img, R.radial(int(2.6 * r), [(0, col + (int(200 * a),)), (0.3, col + (int(120 * a),)), (0.62, col + (int(30 * a),)), (0.77, col + (0,)), (1, col + (0,))]), c[0], c[1])
    if r > 30:
        d = ImageDraw.Draw(img); d.ellipse([c[0] - 3, c[1] - 3, c[0] + 3, c[1] + 3], fill=(255, 240, 240))
def _pa_hook(img, th, t):
    sx, sy = _pa_scene(img, PA_C, PA_R, t)
    lc, lr = (790, 1300), 150
    def inner(im, x, y):
        _pa_atom(im, (x, y), 110)
        d = ImageDraw.Draw(im); K.dashed_circle(d, x, y, 85, (255, 230, 120), 3)
        a_ = t * 1.3; d.ellipse([x + 85 * math.cos(a_) - 6, y + 85 * math.sin(a_) - 6, x + 85 * math.cos(a_) + 6, y + 85 * math.sin(a_) + 6], fill=(110, 180, 255))
    _mm_lens(img, lc, lr, (sx, sy), inner, "", (255, 255, 255))
    text(img, (lc[0], lc[1] + lr + 36), "Earth's orbit < 1 atom", 32, (255, 230, 120), w="Black", stroke=3)
    text(img, (300, 1330), "the Milky Way", 40, (255, 255, 255), w="Black", stroke=4)
    text(img, (300, 1385), "= a dinner plate", 40, tuple(th["accent"]), w="Black", stroke=4)
def plateatom_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _pa_hook(img, th, t); return
    if mode == "plate":
        q = ease(bp / 0.4); _pa_scene(img, PA_C, PA_R * (0.7 + 0.3 * q), t, a=0.3 + 0.7 * q, here=False)
        q2 = ease((bp - 0.35) / 0.2); d = ImageDraw.Draw(img); y = PA_C[1] + PA_R * 1.12 + 50
        if q2 > 0:
            _rc_bar(img, PA_C[0] - PA_R * 1.12, PA_C[0] + PA_R * 1.12, y, acc, "26 cm", q2, up=False)
            _rc_bar(img, PA_C[0] - PA_R * 0.92, PA_C[0] + PA_R * 0.92, PA_C[1] - PA_R * 1.12 - 30, (255, 255, 255), "100,000 light-years", q2)
        return
    if mode == "zoom":
        # powers-of-ten: field of view shrinks from the plate (0.9 m) to 2.9 nm around the Sun, then the atom row
        L0, L1 = math.log10(0.9), math.log10(2.9e-9)
        q = easeio(bp / 0.62); Lc = lerp(L0, L1, q); fov = 10 ** Lc  # metres across 900 px
        if Lc > math.log10(0.3):
            sc = 0.9 / fov; sx0, sy0 = PA_C[0] + 0.52 * PA_R * 0.92 * math.cos(-2.2), PA_C[1] + 0.52 * PA_R * 0.92 * math.sin(-2.2)
            c = (PA_C[0] + (PA_C[0] - sx0) * (sc - 1), PA_C[1] + (PA_C[1] - sy0) * (sc - 1))
            _pa_scene(img, c, PA_R * sc, t, a=1 - (Lc - L0) / (math.log10(0.3) - L0) * 0.0, here=False)
        d = ImageDraw.Draw(img)
        units = [(1e-1, "10 cm"), (3e-2, "3 cm"), (1e-2, "1 cm"), (3e-3, "3 mm"), (1e-3, "1 mm"), (3e-4, "0.3 mm"), (1e-4, "0.1 mm"), (3e-5, "30 µm"),
                 (1e-5, "10 µm"), (3e-6, "3 µm"), (1e-6, "1 µm"), (3e-7, "300 nm"), (1e-7, "100 nm"), (3e-8, "30 nm"), (1e-8, "10 nm")]
        if 0.05 < q < 0.97:
            K.dashed_circle(d, *PA_C, 46, (255, 220, 140), 3)
            text(img, (PA_C[0], PA_C[1] + 80), "the Sun", 34, (255, 220, 140), w="Black", stroke=3, a=1 - ease((bp - 0.55) / 0.08))
        for (m, lab) in units:
            side = 900 * m / fov
            if 40 < side < 1900:
                al = min(1, (side - 40) / 120) * min(1, (1900 - side) / 600)
                col = mix((5, 7, 15), acc2, al); x0, y0 = PA_C[0] - side / 2, PA_C[1] - side / 2
                d.rectangle([x0, y0, x0 + side, y0 + side], outline=col, width=3)
                text(img, (x0 + 10, y0 + 22), lab, 28, acc2, w="Black", stroke=3, anchor="lm", a=al)
        R.paste_c(img, R.radial(60, [(0, (255, 240, 200, 255)), (0.3, (255, 210, 120, 160)), (1, (255, 200, 100, 0))]), *PA_C, 1 - ease((bp - 0.55) / 0.1))
        if q < 1:
            s = f"{fov * 100:.0f} cm" if fov >= 0.01 else (f"{fov * 1000:.1f} mm" if fov >= 1e-3 else (f"{fov * 1e6:,.0f} µm" if fov >= 1e-6 else f"{fov * 1e9:,.0f} nm"))
            text(img, (540, 1450), "view width: " + s, 44, (255, 255, 255), w="Black", stroke=4)
        qa = ease((bp - 0.6) / 0.25)
        if qa > 0:
            kp = 900 / 2.9e-9  # px per metre
            for name, au, col in (("Neptune", 30.07, (110, 150, 245)), ("Uranus", 19.19, (150, 220, 230)), ("Saturn", 9.54, (230, 210, 150)),
                                  ("Jupiter", 5.20, (225, 175, 130)), ("Earth", 1.0, (120, 180, 255))):
                rpx = au * 1.495978707e11 * 2.748e-22 * kp
                d.ellipse([PA_C[0] - rpx, PA_C[1] - rpx, PA_C[0] + rpx, PA_C[1] + rpx], outline=mix((5, 7, 15), col, qa), width=3)
            ar = 1.06e-10 * kp / 2; n = 23
            for j in range(n):
                x = PA_C[0] + (j - (n - 1) / 2) * 2 * ar
                if abs(x - PA_C[0]) <= 2.4725e-9 * kp / 2 + ar and ease((bp - 0.6 - j * 0.008) / 0.1) > 0:
                    _pa_atom(img, (x, PA_C[1]), ar, a=qa * 0.9)
            text(img, (540, PA_C[1] - 410), "Neptune's orbit: 2.5 nm", 42, (140, 175, 255), w="Black", stroke=4, a=qa)
            text(img, (540, 1450), "= 23 hydrogen atoms in a row", 44, acc, w="Black", stroke=4, a=qa)
        return
    if mode == "atom":
        c = (540, 900); ar = 380
        _pa_atom(img, c, ar)
        q = ease(bp / 0.3); er = 82.2 / 106 * ar
        d = ImageDraw.Draw(img); K.dashed_circle(d, *c, er, mix((5, 7, 15), (255, 230, 120), q), 4)
        a_ = t * 0.9; ex, ey = c[0] + er * math.cos(a_), c[1] + er * math.sin(a_)
        R.paste_c(img, R.earth_sprite(9, glow=None), ex, ey, q)
        text(img, (c[0], c[1] - er - 34), "Earth's orbit: 82 picometers", 36, (255, 230, 120), w="Black", stroke=4, a=q)
        text(img, (70, 1400), "one hydrogen atom: ~106 pm", 38, (150, 210, 255), w="Black", stroke=4, anchor="lm")
        q2 = ease((bp - 0.5) / 0.2)
        if q2 > 0:
            d.ellipse([c[0] - 1.3, c[1] - 1.3, c[0] + 1.3, c[1] + 1.3], fill=(255, 220, 120))
            lc, lr = (860, 1230), 110
            _mm_lens(img, lc, lr, c, lambda im, x, y: R.paste_c(im, R.radial(150, [(0, (255, 250, 220, 255)), (0.35, (255, 210, 110, 255)), (0.4, (255, 180, 80, 120)), (1, (255, 160, 60, 0))]), x, y),
                     "THE SUN: 0.38 pm", (255, 210, 120), q2)
            text(img, (lc[0], lc[1] - lr - 30), "280× smaller than the atom", 28, (255, 255, 255), w="Bold", stroke=3, a=q2)
        return
    if mode == "star":
        kx = 10.0; y0 = 900; d = ImageDraw.Draw(img); hw = 35 * kx
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(int(2 * hw)):
            u = i / (2 * hw); sh = 0.55 + 0.45 * math.sin(u * math.pi) ** 0.7
            dl.line([(0, y0 - hw + i), (W, y0 - hw + i)], fill=(int(120 * sh), int(84 * sh), int(52 * sh), 255))
        for xx in range(-60, W + 60, 58):  # cuticle scales
            dl.arc([xx - 50, y0 - hw - 10, xx + 50, y0 + hw + 10], 300, 60, fill=(160, 118, 80, 140), width=3)
        img.alpha_composite(lay)
        text(img, (540, y0 - hw - 40), "a human hair: ~70 µm wide", 38, (240, 210, 170), w="Black", stroke=4)
        q = easeio(bp / 0.5); x0 = 540 - 55; x1 = x0 + 110 * q
        for x, col, lab in ((x0, (255, 220, 120), "Sun"), (x1, (255, 140, 110), "Proxima")):
            R.paste_c(img, R.radial(44, [(0, (255, 255, 255, 255)), (0.25, col + (230,)), (1, col + (0,))]), x, y0)
            text(img, (x, y0 + 56 if lab == "Sun" else y0 - 56), lab, 30, col, w="Black", stroke=3)
        _rc_bar(img, x0, x0 + 110, y0 + hw + 60, acc, f"{11 * q:.0f} µm", ease((bp - 0.4) / 0.2), up=False)
        text(img, (540, y0 + hw + 150), "the nearest star, on the plate", 34, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "andromeda":
        x = 540; yt, yb = 430, 1480; kpm = (yb - yt - 80) / 6.5
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([x - 170, yt - 40, x + 170, yb + 10], 18, fill=(70, 46, 30, 255))
        for k in range(-160, 170, 26): dl.line([(x + k, yt - 40), (x + k + 6, yb + 10)], fill=(84, 56, 36, 255), width=3)
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        yA, yM = yt + 20, yt + 20 + 6.5 * kpm
        q = easeio(bp / 0.55)
        for m in range(7):
            yy = yM - m * kpm
            if yy < yA - 4: break
            d.line([(x + 190, yy), (x + 215, yy)], fill=(220, 220, 235), width=3); d.text((x + 230, yy), f"{m} m", font=F(26, "Bold"), fill=(200, 205, 225), anchor="lm")
        d.line([(x + 200, yA), (x + 200, yM)], fill=(170, 175, 200), width=2)
        pr = 0.13 * kpm
        for yy_ in (yM, yA + 10):
            R.paste_c(img, R.radial(int(pr * 6), [(0, (200, 210, 255, 110)), (0.4, (160, 180, 255, 40)), (1, (140, 160, 255, 0))]), x, yy_, 1.0 if yy_ == yM else ease((bp - 0.55) / 0.15))
        _pa_scene(img, (x, yM), pr / 1.12, t, here=False)
        d.ellipse([x - pr - 4, yM - pr - 4, x + pr + 4, yM + pr + 4], outline=(230, 235, 255), width=3)
        text(img, (x - 210, yM), "Milky Way", 32, (255, 255, 255), w="Black", stroke=3, anchor="rm")
        yy = lerp(yM, yA, q)
        d.line([(x - 10, yM - pr - 10), (x - 10, yy)], fill=acc2, width=5)
        if q > 0.12: text(img, (x - 200, (yy + yM) / 2), f"{6.5 * q:.1f} m", 56, acc2, w="Black", stroke=5, anchor="rm")
        qa = ease((bp - 0.55) / 0.15)
        if qa > 0:
            g = _pa_gal(pr * 1.4); g2 = g.resize((g.width, int(g.height * 0.45)), Image.LANCZOS).rotate(28, resample=Image.BICUBIC, expand=True)
            R.paste_c(img, _pa_plate(PA_R).resize((int(2 * pr * 1.25),) * 2, Image.LANCZOS), x, yA + 10, qa)
            R.paste_c(img, g2, x, yA + 10, qa)
            text(img, (x - 210, yA + 10), "Andromeda", 32, acc, w="Black", stroke=3, anchor="rm", a=qa)
        return

# ---- shared: clipped magnifier (content drawn on its own layer, masked to the circle; earlier lenses drew unclipped)
def _lensclip(img, c, lr, src, draw_fn, a=1.0, ring=(230, 235, 255)):
    d = ImageDraw.Draw(img)
    if src is not None:
        ang = math.atan2(src[1] - c[1], src[0] - c[0])
        d.line([src, (c[0] + lr * math.cos(ang), c[1] + lr * math.sin(ang))], fill=mix((5, 7, 15), (220, 225, 245), a), width=3)
    lay = Image.new("RGBA", (2 * lr, 2 * lr), (10, 12, 26, 245)); draw_fn(lay)
    m = Image.new("L", (2 * lr, 2 * lr), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * lr - 1, 2 * lr - 1], fill=int(255 * a))
    lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m))))
    img.alpha_composite(lay, (int(c[0] - lr), int(c[1] - lr)))
    d = ImageDraw.Draw(img); d.ellipse([c[0] - lr, c[1] - lr, c[0] + lr, c[1] + lr], outline=mix((5, 7, 15), ring, a), width=6)

# ---- scale61: "eggcrust" — Earth shrunk to a 4.4 cm hen's egg (1 mm = 10 px in the egg view; 6,371 km -> 22 mm, 0.003453 mm per km).
# Shell ~0.35 mm (poultry science tables 0.35–0.40) vs continental crust ~30 km = 0.10 mm and ocean crust ~5 km = 0.017 mm (USGS).
# A 0.35 mm shell scaled back up to Earth = 101 km, the edge of space (Kármán line, 100 km). Everest 8.849 km = 0.031 mm.
# Modes: hook/tail (egg in a porcelain cup + clipped lens: shell band vs crust band, same magnification) | shrink (Earth globe shrinks
# log-scale, counter 12,742 km -> 4.4 cm, cross-fades into the egg) | crust (two tall cut columns at 1,600 px/mm: shell 560 px vs crust
# 166 px with a tiny Everest, ruler in mm) | ocean (shell, a human hair 0.07 mm and an ocean column: water 0.013 + crust 0.017 mm) |
# space (Earth with a cream shell ring 101 km thick + lens: shell band vs dashed Kármán line).
EG_C = (400, 760); EG_A, EG_B = 220, 290
EG_KM = 22.0 / 6371.0  # mm per km at egg scale
_eg = {}
def _eg_egg(a=EG_A, b=EG_B):
    key = ("egg", a, b)
    if key in _eg: return _eg[key]
    sw, sh = 2 * a + 8, 2 * b + 8
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    v = (yy - sh / 2) / b; u = (xx - sw / 2) / a / (1 + 0.13 * v)
    r2 = u * u + v * v; nz = np.sqrt(np.clip(1 - r2, 0, 1))
    L = np.array([-0.45, -0.6, 0.66]); L = L / np.linalg.norm(L)
    lam = np.clip(u * L[0] + v * L[1] + nz * L[2], 0, 1)
    base = np.array((236, 214, 182), np.float32)
    rgb = base * (0.32 + 0.78 * lam[..., None])
    spec = np.clip(lam, 0, 1) ** 28 * 70; rgb = rgb + spec[..., None]
    rng = np.random.default_rng(61); spots = np.zeros((sh, sw), np.float32)
    for _ in range(140):
        x, y, rr = rng.uniform(0, sw), rng.uniform(0, sh), rng.uniform(1.2, 3.2)
        spots += np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (rr * rr)) * rng.uniform(0.05, 0.16)
    rgb = rgb * (1 - np.clip(spots, 0, 0.3)[..., None])
    al = np.clip((1 - np.sqrt(r2)) * min(a, b) + 0.5, 0, 1) * 255
    im = Image.fromarray(np.dstack([rgb.clip(0, 255), al]).astype(np.uint8), "RGBA"); _eg[key] = im; return im
def _eg_cup(img, cx, cy, a=1.0, sc=1.0):
    A, B = EG_A * sc, EG_B * sc; yr = cy + B * 0.5
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); al = int(255 * a)
    d.pieslice([cx - 0.95 * A, yr - 0.62 * B, cx + 0.95 * A, yr + 0.62 * B], 0, 180, fill=(70, 130, 200, al))
    d.pieslice([cx - 0.95 * A + 26 * sc, yr - 0.62 * B + 20 * sc, cx + 0.2 * A, yr + 0.62 * B - 30 * sc], 90, 180, fill=(120, 175, 235, int(al * 0.55)))
    d.rectangle([cx - 0.22 * A, yr + 0.55 * B, cx + 0.22 * A, yr + 0.78 * B], fill=(60, 115, 185, al))
    d.ellipse([cx - 0.62 * A, yr + 0.72 * B, cx + 0.62 * A, yr + 0.86 * B], fill=(80, 140, 210, al))
    d.ellipse([cx - 0.95 * A, yr - 0.07 * B, cx + 0.95 * A, yr + 0.07 * B], outline=(170, 210, 250, al), width=max(2, int(5 * sc)))
    for k in range(5):  # little gold stripe on the cup
        d.arc([cx - 0.95 * A, yr - 0.62 * B + 60 * sc + k, cx + 0.95 * A, yr + 0.62 * B - 60 * sc + k], 20, 160, fill=(255, 205, 120, int(al * 0.8)), width=2)
    img.alpha_composite(lay)
def _eg_layers(dl, x0, x1, ytop, ybot, layers):
    """layers: [(thick_px, rgb)] from the top; the last colour fills to ybot"""
    y = ytop
    for k, (tk, col) in enumerate(layers):
        y1 = ybot if k == len(layers) - 1 else y + tk
        dl.rectangle([x0, y, x1, y1], fill=col + (255,))
        for yy in range(int(y) + 3, int(y1), 9): dl.line([(x0, yy), (x1, yy)], fill=tuple(max(0, c - 14) for c in col) + (255,), width=1)
        y = y1
def _eg_lens_hook(lay):
    lr = lay.width // 2; dl = ImageDraw.Draw(lay); yt = lr - 70
    _eg_layers(dl, 0, lr - 6, yt, 2 * lr, [(140, (238, 218, 186)), (0, (238, 236, 222))])
    _eg_layers(dl, lr + 6, 2 * lr, yt, 2 * lr, [(40, (150, 104, 68)), (0, (226, 118, 52))])
    dl.line([(lr, 0), (lr, 2 * lr)], fill=(10, 12, 26, 255), width=12)
    for x, s, col in ((lr / 2 + 10, "SHELL", (255, 225, 170)), (lr * 1.5 - 10, "CRUST", (255, 170, 110))):
        dl.text((x, yt - 34), s, font=F(30, "Black"), fill=col + (255,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
def _eg_hook(img, th, t):
    R.paste_c(img, R.radial(820, [(0, (255, 210, 150, 46)), (0.6, (255, 190, 120, 14)), (1, (255, 180, 110, 0))]), EG_C[0], EG_C[1])
    R.paste_c(img, _eg_egg(), *EG_C); _eg_cup(img, *EG_C)
    src = (EG_C[0] + EG_A * 0.98, EG_C[1] - 40)
    _lensclip(img, (800, 1250), 175, src, _eg_lens_hook)
    text(img, (800, 1462), "0.35 mm  vs  0.10 mm", 40, tuple(th["accent"]), w="Black", stroke=4)
    text(img, (300, 1290), "EARTH = EGG", 46, (255, 255, 255), w="Black", stroke=4)
    text(img, (300, 1345), "4.4 cm wide", 38, tuple(th["accent2"]), w="ExtraBold", stroke=4)
def _eg_fmt(mm):
    km = mm / 1e6
    if km >= 1: return f"{km:,.0f} km"
    if mm >= 1000: return f"{mm / 1000:,.0f} m"
    return f"{mm / 10:.1f} cm"
def eggcrust_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _eg_hook(img, th, t); return
    if mode == "shrink":
        q = easeio(t / max(0.5, dur * 0.8)); c = (540, 880)
        r = lerp(620, EG_A, q)
        ea = 1 - ease((q - 0.72) / 0.28)
        if ea > 0:
            R.paste_c(img, R.earth_sprite(640, glow=None).resize((int(2 * r * 1.6), int(2 * r * 1.6)), Image.BILINEAR) if r < 640 else R.earth_sprite(640, glow=None), c[0], c[1], ea)
        if ea < 1: R.paste_c(img, _eg_egg(), c[0], c[1], 1 - ea)
        mm = 12742e6 * (44.0 / 12742e6) ** q
        text(img, (540, 1450), _eg_fmt(mm), 88, acc, w="Black", stroke=5)
        text(img, (540, 1370), "Earth's width", 38, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode in ("crust", "ocean"):
        PX = 1600.0; yt, yb = 520, 1420
        q = easeio(t / max(0.6, dur * 0.55))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        if mode == "crust":
            cols = [(150, 470, [(0.35 * PX * q, (238, 218, 186)), (0, (240, 238, 226))], "A REAL EGG", "shell 0.35 mm", (255, 225, 170)),
                    (610, 930, [(0.1036 * PX * q, (150, 104, 68)), (0, (226, 118, 52))], "EARTH, EGG-SIZED", "crust 0.10 mm", (255, 170, 110))]
        else:
            cols = [(110, 360, [(0.35 * PX, (238, 218, 186)), (0, (240, 238, 226))], "SHELL", "0.35 mm", (255, 225, 170)),
                    (700, 970, [(0.0127 * PX * q, (60, 120, 220)), (0.0173 * PX * q, (95, 85, 90)), (0, (226, 118, 52))], "OCEAN FLOOR", "crust 0.017 mm", (150, 200, 255))]
        for x0, x1, layers, top, lab, col in cols:
            _eg_layers(dl, x0, x1, yt, yb, layers)
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        for x0, x1, layers, top, lab, col in cols:
            text(img, ((x0 + x1) / 2, yt - 70), top, 36, (255, 255, 255), w="Black", stroke=4)
            ytk = yt + sum(l[0] for l in layers[:-1])
            text(img, ((x0 + x1) / 2, ytk + 52), lab, 40, col, w="Black", stroke=4, a=ease((q - 0.5) / 0.3))
        # mm ruler on the far left
        for k in range(0, 5):
            y = yt + k * 0.1 * PX
            d.line([(60, y), (90, y)], fill=(220, 225, 240), width=3); d.text((95, y), f"{k / 10:.1f}" if k else "0 mm", font=F(24, "Bold"), fill=(200, 205, 225), anchor="lm")
        d.line([(75, yt), (75, yt + 0.4 * PX)], fill=(170, 175, 200), width=2)
        if mode == "crust":
            qe = ease((q - 0.7) / 0.3)
            if qe > 0:
                eh = 0.0306 * PX; ex = 860
                d.polygon([(ex - 40, yt), (ex, yt - eh * qe), (ex + 40, yt)], fill=(150, 104, 68)); d.polygon([(ex - 9, yt - eh * qe * 0.78), (ex, yt - eh * qe), (ex + 9, yt - eh * qe * 0.78)], fill=(240, 245, 255))
                text(img, (ex, yt + 26), "Everest", 26, (255, 255, 255), w="Bold", stroke=3, a=qe)
            text(img, (540, 1500), "the shell is 3× thicker", 50, acc, w="Black", stroke=5, a=ease((q - 0.85) / 0.15))
        else:
            hr = 0.035 * PX; hx, hy = 535, yt + 330
            R.paste_c(img, R.planet_sprite(int(hr), (120, 84, 56), light=(-0.6, -0.5)), hx, hy)
            text(img, (hx, hy - hr - 40), "a human hair", 34, (240, 210, 170), w="Black", stroke=4)
            text(img, (hx, hy + hr + 38), "0.07 mm", 34, (240, 210, 170), w="Black", stroke=4)
            text(img, (540, 1500), "ocean crust = ¼ of a hair", 50, acc2, w="Black", stroke=5, a=ease((q - 0.8) / 0.2))
        return
    if mode == "space":
        c = (540, 790); Re = 380; tk = 101.4 / 6371 * Re
        R.paste_c(img, R.earth_sprite(Re, glow=None), *c)
        q = ease(t / max(0.5, dur * 0.4))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([c[0] - Re - tk, c[1] - Re - tk, c[0] + Re + tk, c[1] + Re + tk], outline=(255, 232, 190, int(220 * q)), width=max(2, int(tk + 0.5)))
        img.alpha_composite(lay)
        ang = math.radians(-40); src = (c[0] + (Re + tk) * math.cos(ang), c[1] + (Re + tk) * math.sin(ang))
        def inner(L):
            lr = L.width // 2; dl2 = ImageDraw.Draw(L); yg = lr + 95; band = 167
            for i in range(0, 2 * lr):
                dl2.line([(0, yg + i), (2 * lr, yg + i)], fill=(60, 120, 205, 255) if i > 6 else (150, 200, 255, 255))
            dl2.rectangle([0, yg - band * q, 2 * lr, yg], fill=(255, 232, 190, 170))
            yk = yg - 100 / 101.4 * band
            for x in range(0, 2 * lr, 22): dl2.line([(x, yk), (x + 12, yk)], fill=(255, 255, 255, 255), width=4)
            dl2.text((lr, yk - 30), "edge of space: 100 km", font=F(24, "Black"), fill=(255, 255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
            dl2.text((lr, yg - band / 2 + 8), "shell: 101 km", font=F(32, "Black"), fill=(120, 70, 20, int(255 * q)), anchor="mm")
        _lensclip(img, (790, 1360), 180, src, inner)
        text(img, (270, 1340), "a real eggshell,", 38, (255, 255, 255), w="ExtraBold", stroke=4)
        text(img, (270, 1395), "Earth-sized", 46, acc, w="Black", stroke=4)
        return

# ---- scale62: "paperfold" — fold a 0.1 mm sheet n times: thickness = 0.1 mm × 2^n. Log "fold ladder": every fold is one block of the
# same height (log10 2 of a decade), so the column is a staircase of folds; landmarks: 10 cm (10), Eiffel Tower 330 m (22), Everest
# 8,849 m (27), edge of space 100 km (30), Moon 384,400 km (42), Sun 149.6 million km (51), Proxima 4.25 ly (69), Milky Way
# 100,000 ly (83), observable universe ~93 billion ly (103). Record: 12 folds (Britney Gallivan, Guinness).
# Modes: hook/tail (ladder to the Moon, 84 px per decade) | double (side view: the right half flips over a hinge, stack doubles on a
# linear cm ruler, 0 -> 10 folds, 10.24 cm) | climb (ladder grows 10 -> 30) | moon (30 -> 42, counter crosses 384,400 km) | far
# (scale shrinks to 36 px per decade, ladder 42 -> 103, red bracket at the 12-fold record).
PF_Y0 = 1440; PF_X0, PF_X1 = 300, 430
PF_MARKS = [(0, 1e-4, "one sheet", "0.1 mm"), (10, 0.1, "a hand", "10 cm"), (22, 330, "Eiffel Tower", "330 m"), (27, 8849, "Everest", "8.8 km"),
            (30, 1e5, "space", "100 km"), (42, 3.844e8, "the Moon", "384,400 km"), (51, 1.496e11, "the Sun", "150 million km"),
            (69, 4.018e16, "nearest star", "4.2 light-years"), (83, 9.46e20, "the Milky Way", "100,000 light-years"),
            (103, 8.8e26, "observable universe", "93 billion light-years")]
def _pf_y(Lm, ppd): return PF_Y0 - (Lm + 4) * ppd
def _pf_thick(n):
    m = 1e-4 * 2 ** n
    if m < 0.01: return f"{m * 1000:.1f} mm"
    if m < 1: return f"{m * 100:.1f} cm"
    if m < 1000: return f"{m:,.0f} m"
    km = m / 1000
    if km < 1e6: return f"{km:,.0f} km"
    if km < 1e9: return f"{km / 1e6:,.0f} million km"
    if m < 9.46e15 * 0.05: return f"{km / 1e9:,.1f} billion km"
    ly = m / 9.4607e15
    if ly >= 1e9: return f"{ly / 1e9:,.0f} billion light-years"
    if ly >= 1e6: return f"{ly / 1e6:,.0f} million light-years"
    return f"{ly:,.0f} light-years" if ly >= 100 else f"{ly:.1f} light-years"
def _pf_ladder(img, th, n, ppd, marks, t, a=1.0, every=5):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); st = math.log10(2) * ppd
    dl.line([(PF_X0 - 60, PF_Y0 + 2), (PF_X1 + 60, PF_Y0 + 2)], fill=(200, 205, 225, int(255 * a)), width=4)
    for k in range(1, int(math.ceil(n)) + 1):
        fr = min(1.0, n - (k - 1)); y1 = PF_Y0 - (k - 1) * st; y0 = y1 - st * fr
        col = (246, 242, 230) if k % 2 else (222, 214, 196)
        if k == 42: col = (255, 210, 120)
        dl.rectangle([PF_X0, y0, PF_X1, y1], fill=col + (int(255 * a),))
        if st > 8: dl.line([(PF_X0, y0), (PF_X1, y0)], fill=(150, 140, 120, int(255 * a)), width=1)
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    for k in range(every, int(n) + 1, every):
        y = PF_Y0 - (k - 0.5) * st
        d.text((PF_X0 - 16, y), str(k), font=F(26 if every == 5 else 24, "Bold"), fill=mix((5, 7, 15), (200, 205, 225), a), anchor="rm")
    for (k, m, name, dist) in PF_MARKS:
        if k not in marks: continue
        y = _pf_y(math.log10(m), ppd); on = n >= k
        a_m = a * min(1.0, max(0.0, (y - 310) / 40))
        if a_m <= 0: continue
        col = acc if on else (130, 135, 160)
        for x in range(PF_X1 + 10, 580, 18): d.line([(x, y), (x + 10, y)], fill=mix((5, 7, 15), col, a_m), width=3)
        text(img, (595, y - 20), name, 44 if on else 38, (255, 255, 255) if on else (170, 175, 195), w="Black", stroke=4, anchor="lm", a=a_m)
        text(img, (595, y + 22), f"{dist} · fold {k}", 30, col, w="ExtraBold", stroke=3, anchor="lm", a=a_m)
        if k == 42:
            R.paste_c(img, R.planet_sprite(34, (205, 205, 212), light=(-0.7, -0.3)), 1010, y - 50, a_m)
        if k == 51:
            R.paste_c(img, R.sun_sprite(14), 1010, y - 40, a_m)
def _pf_counter(img, th, n, y=1500):
    text(img, (540, y), f"{int(n)} folds = {_pf_thick(int(n))}", 50, tuple(th["accent2"]), w="Black", stroke=5)
def _pf_hook(img, th, t):
    _pf_ladder(img, th, 42, 84, {0, 10, 27, 30, 42}, t)
    text(img, (800, 990), "each step = 1 fold", 36, (220, 225, 240), w="Bold", stroke=3)
    text(img, (800, 1040), "= twice as thick", 36, tuple(th["accent2"]), w="Black", stroke=3)
def paperfold_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _pf_hook(img, th, t); return
    if mode == "double":
        kf = 10 * min(1.0, max(0.0, (t - 0.3) / max(0.6, dur * 0.82)))
        k = int(kf); f = easeio(kf - k) if k < 10 else 0.0
        base = 1400; pxcm = 68.0; xm0 = 600
        d = ImageDraw.Draw(img)
        for c_ in range(0, 13):
            y = base - c_ * pxcm; d.line([(150, y), (180 if c_ % 5 else 195, y)], fill=(220, 225, 240), width=3)
            if c_ % 2 == 0: d.text((140, y), f"{c_} cm" if c_ else "0", font=F(24, "Bold"), fill=(200, 205, 225), anchor="rm")
        d.line([(165, base), (165, base - 12 * pxcm)], fill=(170, 175, 200), width=2)
        h = max(4.0, 0.01 * pxcm * 2 ** k); w = max(26.0, 640.0 / 2 ** k)
        xl = xm0 - w / 2
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        def slab(poly, shade=1.0):
            dl.polygon(poly, fill=tuple(int(c * shade) for c in (246, 242, 230)) + (255,), outline=(150, 140, 120, 255))
        if k >= 10 or f <= 0:
            slab([(xl, base - h), (xl + w, base - h), (xl + w, base), (xl, base)])
        elif (640.0 / 2 ** k) / 2 < h * 1.5:  # long thin stack: a swinging half looks wrong -> grow smoothly instead
            hh = lerp(h, 2 * h, f); ww = lerp(w, max(26.0, w / 2), f); xl2 = xm0 - ww / 2
            slab([(xl2, base - hh), (xl2 + ww, base - hh), (xl2 + ww, base), (xl2, base)])
        else:
            xm, yh = xl + w / 2, base - h
            slab([(xl, base - h), (xm, base - h), (xm, base), (xl, base)])
            th_ = math.pi * f; cs, sn = math.cos(th_), math.sin(th_)
            pts = [(xm + dx * cs + dy * sn, yh - dx * sn + dy * cs) for dx, dy in ((0, 0), (w / 2, 0), (w / 2, h), (0, h))]
            slab(pts, 0.9 + 0.1 * cs)
        if h > 8 and (k >= 10 or f <= 0):
            for j in range(1, min(2 ** k, 64)):
                yy = base - h * j / min(2 ** k, 64); dl.line([(xl, yy), (xl + w, yy)], fill=(190, 180, 160, 255), width=1)
        img.alpha_composite(lay)
        n_now = min(10, k + (1 if f > 0.5 else 0))
        text(img, (870, 760), "FOLDS", 34, (220, 225, 240), w="Bold", stroke=3)
        text(img, (870, 840), f"{n_now}", 110, acc, w="Black", stroke=5)
        text(img, (870, 940), "LAYERS", 34, (220, 225, 240), w="Bold", stroke=3)
        text(img, (870, 1000), f"{2 ** n_now:,}", 60, (255, 255, 255), w="Black", stroke=4)
        _pf_counter(img, th, n_now)
        return
    if mode in ("climb", "moon"):
        n0, n1, marks = (10, 30, {10, 22, 27, 30, 42}) if mode == "climb" else (30, 42, {10, 27, 30, 42})
        n = lerp(n0, n1, easeio((t - 0.2) / max(0.6, dur * 0.8)))
        _pf_ladder(img, th, n, 84, marks, t)
        _pf_counter(img, th, n)
        if mode == "moon" and n >= 41.999:
            text(img, (740, _pf_y(math.log10(3.844e8), 84) + 80), "PAST THE MOON", 44, acc, w="Black", stroke=5)
        return
    if mode == "far":
        qz = easeio(t / max(0.5, dur * 0.18)); ppd = lerp(84, 35, qz)
        n = lerp(42, 103, easeio((t - dur * 0.15) / max(0.6, dur * 0.6)))
        _pf_ladder(img, th, n, ppd, {42, 51, 69, 83, 103}, t, every=10)
        _pf_counter(img, th, n)
        qr = ease((t - dur * 0.72) / 0.6)
        if qr > 0:
            st = math.log10(2) * ppd; y12 = PF_Y0 - 12 * st; d = ImageDraw.Draw(img); rc = (255, 90, 90)
            d.line([(PF_X0 - 70, PF_Y0), (PF_X0 - 70, y12)], fill=mix((5, 7, 15), rc, qr), width=6)
            for y in (PF_Y0, y12): d.line([(PF_X0 - 85, y), (PF_X0 - 55, y)], fill=mix((5, 7, 15), rc, qr), width=6)
            text(img, (PF_X0 - 150, y12 - 80), "record:", 32, rc, w="Black", stroke=4, a=qr)
            text(img, (PF_X0 - 150, y12 - 40), "12 folds", 32, rc, w="Black", stroke=4, a=qr)
        return

# ---- scale63: "fruitstand" — Earth shrunk to a 2 cm grape (NASA diameters × 20 mm / 12,742 km): Sun 2.18 m (taller than a 1.7 m
# person), Jupiter 21.9 cm (watermelon), Saturn 18.3 cm (melon), Uranus 8.0 / Neptune 7.7 cm (oranges), Venus 1.9 cm (grape), Mars
# 1.06 cm (blueberry), Mercury 7.7 mm (pea), Moon 5.4 mm (peppercorn) 60 cm away, Sun 235 m away. Fruits are numpy spheres with a
# per-kind surface (bloom, dimples, netting, stripes, wrinkles). Modes: hook/tail (side view at 380 px/m: hard-edged Sun disc + person
# silhouette + circled grape) | moon (wooden table, ruler 0–60 cm, peppercorn slides out, two clipped lenses at 6×) | stand (wooden
# shelves at 40 px/cm; vis.before = already there, vis.add = drop in this beat) | big (scale eases 40 -> 16 px/cm, bottom shelf, melon +
# watermelon roll in) | sun (hook composition + "235 m" street strip with a walker and a 0 -> 235 m counter).
FS_CM = {"Mercury": 0.766, "Venus": 1.90, "Earth": 2.0, "Moon": 0.545, "Mars": 1.064, "Uranus": 7.96, "Neptune": 7.73, "Saturn": 18.28, "Jupiter": 21.95}
FS_FRUIT = {"Mercury": "pea", "Venus": "grape", "Earth": "grape", "Moon": "pepper", "Mars": "blueberry", "Uranus": "orange", "Neptune": "orange",
            "Saturn": "melon", "Jupiter": "watermelon"}
FS_LABEL = {"pea": "a pea", "grape": "a grape", "pepper": "a peppercorn", "blueberry": "a blueberry", "orange": "an orange", "melon": "a melon",
            "watermelon": "a watermelon"}
_fs = {}
def _fs_fruit(kind, r):
    r = max(2, int(r)); key = (kind, r)
    if key in _fs: return _fs[key]
    pad = 3; sz = 2 * r + 2 * pad
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    u, v = (xx - sz / 2) / r, (yy - sz / 2) / r
    if kind == "grape": u = u * 1.06
    rr = u * u + v * v; nz = np.sqrt(np.clip(1 - rr, 0, 1))
    L = np.array([-0.5, -0.62, 0.6]); L /= np.linalg.norm(L)
    lam = np.clip(u * L[0] + v * L[1] + nz * L[2], 0, 1)
    rng = np.random.default_rng(abs(hash(kind)) % 997)
    def noise(n, seed):
        g = np.random.default_rng(seed).random((n, n)).astype(np.float32)
        return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((sz, sz), Image.BICUBIC), np.float32) / 255
    base = {"grape": (150, 196, 88), "blueberry": (58, 70, 132), "pea": (112, 178, 70), "pepper": (70, 50, 38), "orange": (248, 146, 34),
            "melon": (214, 184, 118), "watermelon": (38, 104, 46)}[kind]
    rgb = np.zeros((sz, sz, 3), np.float32) + np.array(base, np.float32)
    lon = np.arctan2(u, nz + 1e-6); lat = np.arcsin(np.clip(v, -1, 1))
    if kind == "watermelon":
        st = (np.sin(lon * 9 + np.sin(lat * 6) * 0.5 + noise(6, 3) * 1.4) > 0.25).astype(np.float32)
        rgb = rgb * (1 - st[..., None]) + np.array((128, 176, 86), np.float32) * st[..., None]
    elif kind == "melon":
        n1 = noise(max(8, r // 3), 5); net = np.clip(1 - np.abs(n1 - 0.5) * 9, 0, 1)
        rgb = rgb * (1 - 0.55 * net[..., None]) + np.array((236, 222, 180), np.float32) * 0.55 * net[..., None]
    elif kind == "orange":
        dimp = noise(max(6, r // 2), 7); rgb = rgb * (0.9 + 0.2 * dimp[..., None])
    elif kind == "pepper":
        wr = noise(max(4, r // 1), 9); rgb = rgb * (0.6 + 0.7 * wr[..., None])
    elif kind == "grape":
        bloom = noise(5, 11); rgb = rgb * 0.92 + np.array((220, 228, 200), np.float32) * 0.08 * bloom[..., None]
    elif kind == "blueberry":
        rgb = rgb * 0.85 + np.array((150, 165, 200), np.float32) * 0.15 * noise(4, 13)[..., None]
    shade = 0.28 + 0.8 * lam
    spec = lam ** (40 if kind in ("grape", "pea", "blueberry") else 18) * (90 if kind != "pepper" else 20)
    rgb = rgb * shade[..., None] + spec[..., None]
    al = np.clip((1 - np.sqrt(rr)) * r + 0.5, 0, 1) * 255
    im = Image.fromarray(np.dstack([rgb.clip(0, 255), al]).astype(np.uint8), "RGBA")
    if kind == "blueberry" and r >= 6:  # little crown on top
        d = ImageDraw.Draw(im); c = sz / 2
        for k in range(5):
            a_ = math.radians(k * 72 - 90); d.line([(c, c - r * 0.55), (c + math.cos(a_) * r * 0.22, c - r * 0.55 + math.sin(a_) * r * 0.12)], fill=(30, 34, 60, 255), width=max(1, r // 8))
    if kind in ("watermelon", "melon", "orange") and r >= 20:  # stem nub
        d = ImageDraw.Draw(im); c = sz / 2; d.ellipse([c - r * 0.06, pad + 1, c + r * 0.06, pad + 1 + r * 0.1], fill=(90, 70, 40, 255))
    _fs[key] = im; return im
def _fs_person(img, x, yb, hpx, col=(235, 238, 248), a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = col + (int(255 * a),); u = hpx / 1.7
    hr = 0.11 * u; d.ellipse([x - hr, yb - hpx, x + hr, yb - hpx + 2 * hr], fill=c)
    d.rounded_rectangle([x - 0.2 * u, yb - hpx + 2.25 * hr, x + 0.2 * u, yb - 0.82 * u], int(0.08 * u), fill=c)
    d.rounded_rectangle([x - 0.17 * u, yb - 0.86 * u, x - 0.025 * u, yb], int(0.05 * u), fill=c)
    d.rounded_rectangle([x + 0.025 * u, yb - 0.86 * u, x + 0.17 * u, yb], int(0.05 * u), fill=c)
    d.rounded_rectangle([x - 0.29 * u, yb - hpx + 2.4 * hr, x - 0.2 * u, yb - 0.75 * u], int(0.04 * u), fill=c)
    d.rounded_rectangle([x + 0.2 * u, yb - hpx + 2.4 * hr, x + 0.29 * u, yb - 0.75 * u], int(0.04 * u), fill=c)
    img.alpha_composite(lay)
def _fs_sundisc(img, cx, cy, r, a=1.0):
    key = ("sun", int(r))
    if key not in _fs:
        sz = 2 * int(r) + 4; yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32); dd = np.sqrt((xx - sz / 2) ** 2 + (yy - sz / 2) ** 2) / r
        limb = np.clip(1 - dd, 0, 1) ** 0.35
        rgb = np.dstack([255 * (0.85 + 0.15 * limb), 140 + 105 * limb, 40 + 150 * limb ** 2])
        gran = np.random.default_rng(63).random((sz // 6 + 1, sz // 6 + 1)).astype(np.float32)
        gr = np.asarray(Image.fromarray((gran * 255).astype(np.uint8)).resize((sz, sz), Image.BICUBIC), np.float32) / 255
        rgb = rgb * (0.94 + 0.08 * gr[..., None])
        al = np.clip((1 - dd) * r + 0.5, 0, 1) * 255
        _fs[key] = Image.fromarray(np.dstack([rgb.clip(0, 255), al]).astype(np.uint8), "RGBA")
    R.paste_c(img, _fs[key], cx, cy, a)
FS_GROUND = 1420; FS_PXM = 340.0
def _fs_side(img, th, t, labels=True, a=1.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); d = ImageDraw.Draw(img)
    rs = 2.184 / 2 * FS_PXM; sx = 30 + rs
    _fs_sundisc(img, sx, FS_GROUND - rs, rs, a)
    d.line([(0, FS_GROUND), (W, FS_GROUND)], fill=(200, 205, 225), width=4)
    _fs_person(img, 880, FS_GROUND, 1.7 * FS_PXM, a=a)
    gx = 1000; gr = 0.01 * FS_PXM
    R.paste_c(img, _fs_fruit("grape", 5), gx, FS_GROUND - gr - 1, a)
    if labels:
        pul = 0.5 + 0.5 * math.sin(t * 5)
        K.dashed_circle(d, gx, FS_GROUND - 5, 26 + 4 * pul, acc2, 4)
        text(img, (955, FS_GROUND + 60), "EARTH", 40, acc2, w="Black", stroke=4, a=a)
        text(img, (955, FS_GROUND + 104), "a 2 cm grape", 30, (255, 255, 255), w="ExtraBold", stroke=3, a=a)
        # height bracket for the Sun and the person
        for x, h, lab in ((sx - rs - 0 + 30, 2.184, ""), ):
            pass
        text(img, (sx, FS_GROUND - rs), "THE SUN", 64, (90, 40, 10), w="Black", a=a)
        text(img, (sx, FS_GROUND - rs + 70), "2.18 m tall", 44, (120, 60, 15), w="Black", a=a)
        text(img, (880, FS_GROUND - 1.7 * FS_PXM - 50), "YOU · 1.7 m", 36, (255, 255, 255), w="Black", stroke=4, a=a)
def fruitstand_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _fs_side(img, th, t); return
    if mode == "moon":
        k = 13.5; x0 = 110; ty = 1180
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle([40, ty, W - 40, ty + 40], fill=(132, 86, 52, 255))
        for i in range(0, 14): dl.line([(40, ty + 4 + i * 3), (W - 40, ty + 6 + i * 3 + (i % 3))], fill=(112, 72, 44, 255), width=1)
        dl.rectangle([40, ty + 40, W - 40, ty + 56], fill=(92, 58, 36, 255))
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        q = easeio((t - 0.3) / max(0.6, dur * 0.6)); xm = x0 + 60.3 * k * q
        for c_ in range(0, 61, 5):
            x = x0 + c_ * k; d.line([(x, ty + 70), (x, ty + (100 if c_ % 10 == 0 else 86))], fill=(220, 225, 240), width=3)
            if c_ % 10 == 0: d.text((x, ty + 122), f"{c_}", font=F(26, "Bold"), fill=(200, 205, 225), anchor="mm")
        d.line([(x0, ty + 70), (x0 + 60 * k, ty + 70)], fill=(200, 205, 225), width=2)
        d.text((x0 + 60 * k + 40, ty + 122), "cm", font=F(26, "Bold"), fill=(200, 205, 225), anchor="mm")
        R.paste_c(img, _fs_fruit("grape", 1.0 * k), x0, ty - 1.0 * k)
        R.paste_c(img, _fs_fruit("pepper", 0.27 * k), xm, ty - 0.27 * k)
        def lens_g(L):
            lr = L.width // 2; R.paste_c(L, _fs_fruit("grape", 6 * k * 1.0), lr, lr)
        def lens_p(L):
            lr = L.width // 2; R.paste_c(L, _fs_fruit("pepper", 6 * k * 0.2725), lr, lr)
        _lensclip(img, (250, 800), 120, (x0, ty - 14), lens_g)
        text(img, (250, 975), "EARTH · grape", 36, acc2, w="Black", stroke=4)
        _lensclip(img, (800, 800), 120, (xm, ty - 4), lens_p, a=ease(q * 3))
        text(img, (800, 975), "MOON · peppercorn", 36, acc, w="Black", stroke=4, a=ease(q * 3))
        text(img, (540, 1400), f"{60.3 * q:.0f} cm apart", 64, (255, 255, 255), w="Black", stroke=5)
        return
    if mode in ("stand", "big"):
        before, add = v.get("before", []), v.get("add", [])
        if mode == "big":
            qz = easeio(t / max(0.6, dur * 0.45)); k = lerp(32, 16, qz)
        else: qz = 0.0; k = 32.0
        top = [n for n in ("Mercury", "Mars", "Venus", "Earth", "Moon", "Uranus", "Neptune") if n in before or n in add]
        bot = [n for n in ("Saturn", "Jupiter") if n in before or n in add]
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        shelves = [lerp(980, 760, qz)] + ([1310] if mode == "big" else [])
        for sy in shelves:
            dl.rectangle([30, sy, W - 30, sy + 26], fill=(150, 100, 60, 255)); dl.rectangle([30, sy + 26, W - 30, sy + 40], fill=(100, 64, 40, 255))
            dl.rectangle([50, sy + 40, 70, sy + 120], fill=(100, 64, 40, 255)); dl.rectangle([W - 70, sy + 40, W - 50, sy + 120], fill=(100, 64, 40, 255))
        img.alpha_composite(lay)
        for row, sy in ((top, shelves[0]), (bot, shelves[-1] if mode == "big" else None)):
            if not row or sy is None: continue
            gp = lambda n: (lerp(50, 22, qz) if FS_CM[n] < 3 else 30) if row is top else 70
            ws = [FS_CM[n] * k for n in row]; tot = sum(ws) + sum(gp(n) for n in row[:-1]); x = W / 2 - tot / 2
            for i, n in enumerate(row):
                r = FS_CM[n] / 2 * k; cx = x + r; x += 2 * r + gp(n)
                st = 0.0
                if n in add:
                    idx = add.index(n); st = (dur * 0.12 if mode == "stand" else dur * 0.42) + idx * (dur * 0.5 / max(1, len(add)))
                qa = ease((t - st) / 0.45) if n in add else 1.0
                if qa <= 0: continue
                cy = sy - r - (1 - qa) * 260
                R.paste_c(img, _fs_fruit(FS_FRUIT[n], r), cx, cy, min(1.0, qa * 2))
                small = FS_CM[n] < 3
                if k > 30 or (not small and row is bot):
                    ly = sy + (66 if (not small or i % 2 == 0) else 140)
                    if small and i % 2 == 1:
                        dd_ = ImageDraw.Draw(img); dd_.line([(cx, sy + 44), (cx, ly - 22)], fill=mix((5, 7, 15), (200, 205, 225), qa), width=2)
                    lx_ = max(64, min(W - 64, cx))
                    text(img, (lx_, ly), n.upper(), 28 if small else 40, (255, 255, 255) if n != "Earth" else acc, w="Black", stroke=4, a=qa)
                    text(img, (lx_, ly + (32 if small else 42)), FS_LABEL[FS_FRUIT[n]], 24 if small else 30, acc2 if n != "Earth" else acc, w="ExtraBold", stroke=3, a=qa)
                elif not small and k > 24:
                    text(img, (cx, sy + 66), n.upper(), 34, (255, 255, 255), w="Black", stroke=4, a=(k - 24) / 6)
                elif n == "Earth":
                    d = ImageDraw.Draw(img); K.dashed_circle(d, cx, cy, r + 14, acc, 3)
                    text(img, (cx, cy - r - 44), "EARTH", 32, acc, w="Black", stroke=4)
        if mode == "big":
            text(img, (540, 1480), "Jupiter: 21.9 cm", 54, acc, w="Black", stroke=5, a=ease((t - dur * 0.8) / 0.4))
        return
    if mode == "sun":
        _fs_side(img, th, t, labels=True)
        q = easeio((t - dur * 0.35) / max(0.6, dur * 0.5)); qa = ease((t - dur * 0.3) / 0.5)
        if qa > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rounded_rectangle([40, 340, W - 40, 510], 24, fill=(8, 10, 24, int(225 * qa)), outline=acc + (int(180 * qa),), width=3)
            img.alpha_composite(lay); d = ImageDraw.Draw(img)
            x0, x1 = 90, W - 90
            d.line([(x0, 460), (x1, 460)], fill=mix((5, 7, 15), (200, 205, 225), qa), width=4)
            R.paste_c(img, R.sun_sprite(12), x0, 460, qa)
            xw = lerp(x0, x1, q); _fs_person(img, xw, 460, 46, col=(255, 255, 255), a=qa)
            R.paste_c(img, _fs_fruit("grape", 6), x1, 454, qa)
            text(img, (540, 385), f"Sun to Earth: {235 * q:.0f} m", 44, acc, w="Black", stroke=4, a=qa)
            text(img, (x1, 495), "grape", 22, acc2, w="Bold", stroke=2, a=qa)
            text(img, (540, 560), "a 3-minute walk", 38, (255, 255, 255), w="ExtraBold", stroke=4, a=ease((q - 0.9) / 0.1))
        return

# ---- scale64: "pitch" — the Solar System on a soccer pitch (IFAB: 105 × 68 m; centre circle r 9.15 m): Neptune's orbit (30.07 AU)
# reaches both goal lines, so 1 AU = 1.746 m. Sun 16.2 mm (a marble on the centre spot), Earth 0.149 mm (half a 0.3 mm salt grain) at
# 1.75 m, Jupiter 1.63 mm at 9.09 m (traces the centre circle), Uranus 33.5 m (≈ the touchlines, 34 m), Voyager 1 (1 light-day,
# 173 AU) 302 m out, Proxima 469 km. Pitch drawn top-down in metres with mowing stripes and IFAB markings; camera = (vx, vy, px per m).
# Modes: hook/tail (whole pitch + orbits + lens Earth vs salt grain) | orbits (orbits grow outward with labels) | speck (zoom 10 -> 240
# px/m into the centre spot: marble Sun, dashed Earth orbit, 1.75 m ruler, lens) | circle (30 px/m: centre circle vs Jupiter's orbit) |
# far (log zoom-out past Voyager 1, then a 0 -> 469 km strip to the nearest star).
PT_AU = 105.0 / (2 * 30.07)
PT_PL = [("Mercury", 0.387, (180, 170, 160), 200), ("Venus", 0.723, (235, 205, 140), 320), ("Earth", 1.0, (90, 160, 255), 35),
         ("Mars", 1.524, (230, 110, 70), 140), ("Jupiter", 5.2038, (225, 180, 130), 300), ("Saturn", 9.537, (230, 205, 150), 210),
         ("Uranus", 19.19, (150, 225, 235), 128), ("Neptune", 30.07, (100, 140, 255), 62)]
PT_C = (540, 935)
def _pt_xy(x, y, cam): vx, vy, s = cam; return (PT_C[0] + (x - vx) * s, PT_C[1] + (y - vy) * s)
def _pt_pitch(img, cam, a=1.0):
    vx, vy, s = cam; lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    X = lambda x: PT_C[0] + (x - vx) * s; Y = lambda y: PT_C[1] + (y - vy) * s
    m = 6.0
    dl.rectangle([X(-34 - m), Y(-52.5 - m), X(34 + m), Y(52.5 + m)], fill=(28, 92, 46, al))
    for i in range(20):
        y0 = -52.5 + i * 5.25
        dl.rectangle([X(-34), Y(y0), X(34), Y(y0 + 5.25)], fill=((44, 130, 62) if i % 2 else (38, 116, 56)) + (al,))
    lw = max(2, int(0.12 * s + 0.5)); lc = (240, 245, 240, al)
    dl.rectangle([X(-34), Y(-52.5), X(34), Y(52.5)], outline=lc, width=lw)
    dl.line([(X(-34), Y(0)), (X(34), Y(0))], fill=lc, width=lw)
    dl.ellipse([X(-9.15), Y(-9.15), X(9.15), Y(9.15)], outline=lc, width=lw)
    cm = max(2.5, 0.11 * s); dl.ellipse([X(0) - cm, Y(0) - cm, X(0) + cm, Y(0) + cm], fill=lc)
    for sg in (-1, 1):
        gl = 52.5 * sg
        dl.rectangle([X(-20.16), min(Y(gl), Y(gl - sg * 16.5)), X(20.16), max(Y(gl), Y(gl - sg * 16.5))], outline=lc, width=lw)
        dl.rectangle([X(-9.16), min(Y(gl), Y(gl - sg * 5.5)), X(9.16), max(Y(gl), Y(gl - sg * 5.5))], outline=lc, width=lw)
        ps = gl - sg * 11; dl.ellipse([X(0) - cm, Y(ps) - cm, X(0) + cm, Y(ps) + cm], fill=lc)
        a0, a1 = (53.13, 126.87) if sg < 0 else (233.13, 306.87)
        dl.arc([X(-9.15), Y(ps - 9.15), X(9.15), Y(ps + 9.15)], a0, a1, fill=lc, width=lw)
        dl.rectangle([X(-3.66), min(Y(gl), Y(gl + sg * 2)), X(3.66), max(Y(gl), Y(gl + sg * 2))], outline=lc, width=lw)
    img.alpha_composite(lay)
def _pt_orbits(img, cam, upto=99.0, names=True, a=1.0, t=0.0, only=None):
    d = ImageDraw.Draw(img); out = {}
    for n, au, col, ang in PT_PL:
        if only and n not in only: continue
        rm = au * PT_AU
        if rm > upto: continue
        cx, cy = _pt_xy(0, 0, cam); r = rm * cam[2]
        if r > 6000: continue
        K.dashed_circle(d, cx, cy, r, mix((20, 60, 30), col, 0.85 * a), 3 if r < 200 else 4, step=4 if r > 300 else 8)
        an = math.radians(ang + t * 360 / (au ** 1.5) / 40)
        px, py = cx + r * math.cos(an), cy + r * math.sin(an)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=col, outline=(255, 255, 255), width=2); out[n] = (px, py)
        if names and r > 60 and 0 < px < W and 300 < py < 1560:
            text(img, (px + (16 if px < 900 else -16), py - 22), n, 30, col, w="Black", stroke=4, anchor="lm" if px < 900 else "rm", a=a)
    return out
def _pt_sunmark(img, cam, t, lab=True):
    cx, cy = _pt_xy(0, 0, cam); d = ImageDraw.Draw(img); r = max(3.0, 0.0081 * cam[2])
    R.paste_c(img, R.radial(60, [(0, (255, 230, 150, 200)), (0.3, (255, 200, 90, 90)), (1, (255, 160, 40, 0))]), cx, cy)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 214, 110))
def _pt_lens_salt(L, q=1.0):
    lr = L.width // 2; dl = ImageDraw.Draw(L); s = 500.0  # px per mm
    h = 0.3 * s / 2; cx = lr + 62; cy = lr + 10
    dl.polygon([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)], fill=(236, 240, 246, 255))
    dl.polygon([(cx - h, cy - h), (cx - h + 26, cy - h - 22), (cx + h + 26, cy - h - 22), (cx + h, cy - h)], fill=(250, 252, 255, 255))
    dl.polygon([(cx + h, cy - h), (cx + h + 26, cy - h - 22), (cx + h + 26, cy + h - 22), (cx + h, cy + h)], fill=(200, 206, 220, 255))
    re = 0.1487 * s / 2
    R.paste_c(L, R.earth_sprite(int(re), glow=None), lr - 88, lr + 30)
    dl.text((lr - 88, lr + 30 + re + 26), "EARTH", font=F(26, "Black"), fill=(140, 200, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
    dl.text((cx, cy + h + 26), "SALT GRAIN", font=F(24, "Black"), fill=(255, 255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
CAM0 = (0.0, 0.0, 9.6)
def _pt_hook(img, th, t):
    _pt_pitch(img, CAM0); pos = _pt_orbits(img, CAM0, names=False, t=t); _pt_sunmark(img, CAM0, t)
    for n, xy in pos.items():
        if n in ("Neptune", "Uranus", "Jupiter"):
            text(img, (xy[0] + 14, xy[1] - 20), n, 30, (255, 255, 255), w="Black", stroke=4, anchor="lm")
    _lensclip(img, (800, 1300), 175, pos["Earth"], _pt_lens_salt)
    text(img, (800, 1505), "0.15 mm  vs  0.3 mm", 38, tuple(th["accent"]), w="Black", stroke=4)
def pitch_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _pt_hook(img, th, t); return
    if mode == "orbits":
        q = easeio((t - 0.3) / max(0.6, dur * 0.75)); upto = 0.5 + q * 52.5
        _pt_pitch(img, CAM0); _pt_orbits(img, CAM0, upto=upto, t=t); _pt_sunmark(img, CAM0, t)
        def lens_m(L):
            lr = L.width // 2; s = 9.0; R.paste_c(L, R.radial(int(16.2 * s * 1.6), [(0, (190, 230, 255, 255)), (0.55, (80, 140, 230, 255)), (0.62, (40, 80, 160, 255)), (0.625, (0, 0, 0, 0)), (1, (0, 0, 0, 0))]), lr, lr)
            dl = ImageDraw.Draw(L); dl.arc([lr - 40, lr - 46, lr + 10, lr - 10], 200, 290, fill=(255, 255, 255, 230), width=6)
            dl.text((lr, lr + 110), "16 mm", font=F(30, "Black"), fill=(255, 255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
        _lensclip(img, (850, 470), 130, PT_C, lens_m, a=ease(t / 0.6))
        text(img, (850, 625), "SUN = a marble", 34, acc, w="Black", stroke=4, a=ease(t / 0.6))
        if upto > 52:
            text(img, (540, 1530), "Neptune: the goal lines", 46, acc2, w="Black", stroke=5)
        return
    if mode == "speck":
        q = easeio(t / max(0.6, dur * 0.4)); s = 9.6 * (240 / 9.6) ** q; cam = (0.0, 0.0, s)
        _pt_pitch(img, cam); pos = _pt_orbits(img, cam, names=q > 0.95, t=0, only=("Mercury", "Venus", "Earth", "Mars"))
        cx, cy = _pt_xy(0, 0, cam); d = ImageDraw.Draw(img)
        mr = max(2.0, 0.0081 * s)
        d.ellipse([cx - mr, cy - mr, cx + mr, cy + mr], fill=(120, 180, 250), outline=(230, 240, 255))
        qr = ease((t - dur * 0.45) / 0.5)
        if qr > 0 and "Earth" in pos:
            ex, ey = pos["Earth"]
            d.line([(cx, cy), (ex, ey)], fill=mix((30, 100, 50), (255, 255, 255), qr), width=4)
            text(img, ((cx + ex) / 2 + 50, (cy + ey) / 2 - 10), "1.75 m", 50, (255, 255, 255), w="Black", stroke=5, a=qr)
            _lensclip(img, (330, 1300), 165, (ex, ey), _pt_lens_salt, a=qr)
            text(img, (330, 1495), "Earth: 0.15 mm", 40, acc, w="Black", stroke=4, a=qr)
        return
    if mode == "circle":
        q = easeio(t / max(0.6, dur * 0.35)); s = lerp(9.6, 32.0, q); cam = (0.0, 0.0, s)
        _pt_pitch(img, cam); _pt_sunmark(img, cam, t)
        pos = _pt_orbits(img, cam, names=False, t=0, only=("Mercury", "Venus", "Earth", "Mars", "Jupiter"))
        qa = ease((t - dur * 0.4) / 0.5)
        if qa > 0:
            cx, cy = _pt_xy(0, 0, cam); r = 5.2038 * PT_AU * s
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.ellipse([cx - r, cy - r, cx + r, cy + r], outline=acc + (int(230 * qa),), width=6); img.alpha_composite(lay)
            jx, jy = pos["Jupiter"]
            text(img, (540, 380), "centre circle: 9.15 m", 44, (255, 255, 255), w="Black", stroke=4, a=qa)
            text(img, (540, 440), "Jupiter's orbit: 9.09 m", 44, acc, w="Black", stroke=4, a=qa)
            text(img, (jx, jy + 50), "Jupiter · 1.6 mm", 34, acc, w="Black", stroke=4, a=qa)
        return
    if mode == "far":
        q1 = easeio(t / max(0.6, dur * 0.4)); s = 9.6 * (0.9 / 9.6) ** q1; cam = (0.0, -150.0 * q1, s)
        if q1 < 1 or t < dur * 0.45:
            _pt_pitch(img, cam); _pt_sunmark(img, cam, t)
            vy = -302.0; vx_, vy_ = _pt_xy(0, vy, cam); d = ImageDraw.Draw(img)
            sx_, sy_ = _pt_xy(0, 0, cam)
            if vy_ > 300:
                for yy in range(int(vy_), int(sy_), 18): d.line([(vx_, yy), (vx_, yy + 9)], fill=(220, 225, 240), width=3)
                d.ellipse([vx_ - 9, vy_ - 9, vx_ + 9, vy_ + 9], fill=acc)
                text(img, (vx_ + 24, vy_), "Voyager 1 · 302 m", 40, acc, w="Black", stroke=4, anchor="lm")
                text(img, (vx_ + 24, vy_ + 46), "one light-day out", 30, (255, 255, 255), w="ExtraBold", stroke=3, anchor="lm")
        q2 = easeio((t - dur * 0.45) / max(0.6, dur * 0.45)); qa = ease((t - dur * 0.42) / 0.4)
        if qa > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, int(200 * qa))); img.alpha_composite(lay); d = ImageDraw.Draw(img)
            y0, y1 = 1380, 470
            d.line([(540, y0), (540, y1)], fill=mix((0, 0, 0), (120, 130, 160), qa), width=4)
            yk = lerp(y0, y1, q2); d.line([(540, y0), (540, yk)], fill=mix((0, 0, 0), acc, qa), width=8)
            d.rectangle([520, y0 - 14, 560, y0 + 14], fill=mix((0, 0, 0), (60, 150, 80), qa), outline=(255, 255, 255))
            text(img, (590, y0), "the stadium", 34, (255, 255, 255), w="Black", stroke=3, anchor="lm", a=qa)
            R.paste_c(img, K.star_sprite(16, (255, 190, 150)), 540, y1, qa)
            text(img, (590, y1), "Proxima Centauri", 38, (255, 210, 180), w="Black", stroke=3, anchor="lm", a=qa)
            text(img, (250, (y0 + y1) / 2), f"{469 * q2:,.0f} km", 74, acc, w="Black", stroke=5, a=qa)
            text(img, (250, (y0 + y1) / 2 + 70), "the next marble", 32, (255, 255, 255), w="ExtraBold", stroke=3, a=qa)
        return

# ---- scale65: "dinorock" — the Chicxulub impactor (at least ~10 km wide; NASA/Space.com 2024: ~10 km if an asteroid; Collins et al.
# 2020 used 17 km at 12 km/s) beside Mount Everest (8,849 m, 2020 survey) at ONE scale (DR_K px per metre), side view, ground at DR_GY;
# airliners cruise ~10.7 km (35,000 ft). Modes: hook/tail (scene + brackets + jet line) | drop (rock lowers onto the ground, then a jet
# crosses at cruise height) | speed (3 race lanes 0–20 km, slow-motion clock 0 -> 1 s: airliner 0.25 km/s, rifle bullet ~1 km/s,
# asteroid ~20 km/s) | fall (altitude column 0–110 km, rock TO SCALE coming in at 60°, countdown 5.8 s from the 100 km line, flash).
DR_K = 0.07; DR_GY = 1430; DR_RX = 700; DR_EX = 250
_dr = {}
def _dr_rock(dpx):
    key = int(dpx)
    if key in _dr: return _dr[key]
    rng = random.Random(65); s = int(dpx * 1.15) + 8; c = s / 2; r0 = dpx / 2
    lay = Image.new("RGBA", (s, s), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    ph = [rng.uniform(0, 6.28) for _ in range(5)]
    pts = []
    for k in range(120):
        a = k / 120 * 2 * math.pi
        rr = r0 * (1 + 0.06 * math.sin(3 * a + ph[0]) + 0.04 * math.sin(5 * a + ph[1]) + 0.025 * math.sin(9 * a + ph[2]) + 0.02 * math.sin(2 * a + ph[3]))
        pts.append((c + rr * math.cos(a), c + rr * 0.92 * math.sin(a)))
    dl.polygon(pts, fill=(92, 80, 70, 255))
    for _ in range(int(40 * dpx / 700) + 6):
        a = rng.uniform(0, 6.28); d0 = rng.uniform(0, 0.8) * r0; cr = rng.choice([0.03, 0.05, 0.07, 0.1]) * r0
        x, y = c + d0 * math.cos(a), c + d0 * 0.9 * math.sin(a)
        dl.ellipse([x - cr, y - cr * 0.8, x + cr, y + cr * 0.8], fill=(64, 56, 50, 255))
        dl.arc([x - cr, y - cr * 0.8, x + cr, y + cr * 0.8], 200, 340, fill=(140, 126, 112, 255), width=max(1, int(cr * 0.18)))
    arr = np.asarray(lay, np.float32); yy, xx = np.mgrid[0:s, 0:s]
    sh = np.clip(1.25 - np.hypot(xx - c * 0.72, yy - c * 0.68) / (r0 * 1.35), 0.25, 1.15)[..., None]
    rngn = np.random.default_rng(65); nz = Image.fromarray((rngn.random((48, 48)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
    nz = np.asarray(nz, np.float32)[..., None] / 255
    arr[..., :3] = arr[..., :3] * sh * (0.85 + 0.3 * nz)
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(0.7))
    _dr[key] = out; return out
def _dr_plane(img, x, y, sc=1.0, a=1.0, trail=0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    if trail > 0: dl.line([(x - trail, y + 2 * sc), (x - 30 * sc, y + 2 * sc)], fill=(230, 235, 245, int(120 * a)), width=max(2, int(4 * sc)))
    P = lambda pts: [(x + px * sc, y + py * sc) for px, py in pts]
    dl.polygon(P([(-34, -3), (30, -4), (40, 0), (30, 4), (-34, 3)]), fill=(240, 242, 248, al))
    dl.polygon(P([(-2, -2), (-14, -22), (-6, -22), (12, -2)]), fill=(220, 225, 235, al))
    dl.polygon(P([(-2, 2), (-14, 20), (-6, 20), (12, 2)]), fill=(200, 205, 220, al))
    dl.polygon(P([(-30, -2), (-38, -14), (-33, -14), (-24, -2)]), fill=(220, 225, 235, al))
    img.alpha_composite(lay)
def _dr_land(img, th, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    g = np.zeros((H, W, 4), np.uint8); yy = np.linspace(0, 1, H)[:, None]
    g[..., 0] = 120; g[..., 1] = 50; g[..., 2] = 30; g[..., 3] = (np.clip((yy - 0.25) / 0.5, 0, 1) * 60 * a).astype(np.uint8)
    img.alpha_composite(Image.fromarray(g, "RGBA"))
    hk = 8849 * DR_K; hx = DR_EX
    dl.polygon([(hx - 380, DR_GY), (hx - 210, DR_GY - hk * 0.55), (hx - 120, DR_GY - hk * 0.72), (hx - 40, DR_GY - hk * 0.9), (hx, DR_GY - hk),
                (hx + 60, DR_GY - hk * 0.86), (hx + 150, DR_GY - hk * 0.66), (hx + 260, DR_GY - hk * 0.4), (hx + 420, DR_GY)], fill=(70, 66, 80, al))
    dl.polygon([(hx, DR_GY - hk), (hx + 60, DR_GY - hk * 0.86), (hx + 150, DR_GY - hk * 0.66), (hx + 20, DR_GY - hk * 0.75), (hx - 40, DR_GY - hk * 0.9)], fill=(110, 104, 122, al))
    dl.polygon([(hx - 40, DR_GY - hk * 0.9), (hx, DR_GY - hk), (hx + 60, DR_GY - hk * 0.86), (hx + 30, DR_GY - hk * 0.84), (hx + 5, DR_GY - hk * 0.88),
                (hx - 20, DR_GY - hk * 0.85)], fill=(236, 240, 250, al))
    dl.polygon([(-10, DR_GY + 2), (0, DR_GY - 30), (120, DR_GY - 50), (300, DR_GY - 20), (600, DR_GY - 42), (850, DR_GY - 24), (1090, DR_GY - 46), (1090, H), (-10, H)], fill=(52, 34, 26, al))
    dl.rectangle([0, DR_GY, W, H], fill=(40, 26, 20, al))
    img.alpha_composite(lay)
def _dr_bracket(img, x, top, col, a=1.0):
    d = ImageDraw.Draw(img); c = mix((5, 5, 10), col, a)
    d.line([(x, top), (x, DR_GY)], fill=c, width=4)
    for yy in (top, DR_GY): d.line([(x - 14, yy), (x + 14, yy)], fill=c, width=4)
def _dr_jetline(img, th, a=1.0, px=None):
    y = DR_GY - 10700 * DR_K; d = ImageDraw.Draw(img); c = mix((5, 5, 10), (200, 210, 235), a)
    for x in range(30, 1050, 26): d.line([(x, y), (x + 13, y)], fill=c, width=3)
    _dr_plane(img, px if px is not None else 880, y - 4, 1.1, a, trail=240 if px is not None else 0)
    text(img, (190, y - 34), "jets cruise ~10.7 km", 30, (220, 228, 245), w="Black", stroke=4, a=a)
def _dr_scene(img, th, t, rock_y=None, a=1.0, labels=True, jet=True, jx=None):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    _dr_land(img, th, a); dpx = 10000 * DR_K
    spr = _dr_rock(dpx); cy = DR_GY - dpx * 0.92 / 2 if rock_y is None else rock_y
    R.paste_c(img, R.radial(int(dpx * 1.5), [(0, (255, 140, 60, 50)), (1, (255, 90, 30, 0))]), DR_RX, cy)
    R.paste_c(img, spr.rotate(t * 3, resample=Image.BICUBIC), DR_RX, cy, a)
    if jet: _dr_jetline(img, th, a, jx)
    if labels:
        _dr_bracket(img, 40, DR_GY - 8849 * DR_K, acc2, a); _dr_bracket(img, 1060, cy - dpx * 0.46, acc, a)
        text(img, (DR_EX + 10, DR_GY - 8849 * DR_K - 80), "EVEREST", 36, acc2, w="Black", stroke=4, a=a)
        text(img, (DR_EX + 10, DR_GY - 8849 * DR_K - 40), "8,849 m", 34, acc2, w="Black", stroke=4, a=a)
        text(img, (DR_RX + 40, cy), "10+ km", 64, acc, w="Black", stroke=5, a=a)
        text(img, (DR_RX + 40, cy + 60), "THE ASTEROID", 32, (255, 255, 255), w="Black", stroke=4, a=a)
    text(img, (W / 2, DR_GY + 60), "same scale · drawn by code", 26, (200, 205, 225), w="Bold", stroke=3, a=a)
def dinorock_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _dr_scene(img, th, t); return
    if mode == "drop":
        q = easeio(t / max(0.6, dur * 0.4)); dpx = 10000 * DR_K; y1 = DR_GY - dpx * 0.92 / 2
        qj = (t - dur * 0.45) / max(0.5, dur * 0.5)
        _dr_scene(img, th, t, rock_y=lerp(-dpx, y1, q), labels=q > 0.98, jet=True, jx=lerp(-60, 1140, qj) if 0 < qj < 1 else (1140 if qj >= 1 else -200))
        if q >= 1 and t - dur * 0.4 < 0.25:
            lay = Image.new("RGBA", img.size, (255, 220, 170, int(90 * (1 - (t - dur * 0.4) / 0.25)))); img.alpha_composite(lay)
        return
    if mode == "speed":
        q = easeio((t - 0.4) / max(0.6, dur * 0.7)); tsim = q * 1.0
        x0, x1 = 90, 990; d = ImageDraw.Draw(img)
        lanes = [("AIRLINER", 0.25, (220, 228, 245), 640), ("RIFLE BULLET", 1.0, acc2, 900), ("THE ASTEROID", 20.0, acc, 1160)]
        text(img, (W / 2, 470), f"t = {tsim:.2f} s", 72, (255, 255, 255), w="Black", stroke=5)
        for lab, kms, col, y in lanes:
            d.line([(x0, y), (x1, y)], fill=(70, 74, 96), width=6)
            for k in range(0, 21, 5):
                xx = lerp(x0, x1, k / 20); d.line([(xx, y - 14), (xx, y + 14)], fill=(110, 116, 140), width=3)
            xk = lerp(x0, x1, min(1.0, kms * tsim / 20)); d.line([(x0, y), (xk, y)], fill=col, width=10)
            if lab == "THE ASTEROID":
                R.paste_c(img, R.radial(90, [(0, (255, 200, 120, 220)), (1, (255, 120, 40, 0))]), xk, y)
                R.paste_c(img, _dr_rock(46), xk, y)
            else:
                d.ellipse([xk - 10, y - 10, xk + 10, y + 10], fill=col)
            text(img, (x0, y - 60), lab, 36, col, w="Black", stroke=4, anchor="lm")
            text(img, (x1, y + 56), f"{kms * tsim:,.2f} km", 34, (255, 255, 255), w="ExtraBold", stroke=3, anchor="rm")
        text(img, (W / 2, 1330), "20× a rifle bullet · 80× a jet", 44, acc, w="Black", stroke=4, a=ease((t - dur * 0.7) / 0.5))
        return
    if mode == "fall":
        yb, yt = 1430, 420; kpx = (yb - yt) / 110.0; Y = lambda km: yb - km * kpx; d = ImageDraw.Draw(img)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(60):
            k0 = i / 60 * 110; dl.rectangle([0, Y(k0 + 110 / 60), W, Y(k0)], fill=(60, 110, 200, int(110 * math.exp(-k0 / 12))))
        img.alpha_composite(lay); d.rectangle([0, yb, W, H], fill=(40, 26, 20))
        for km, lab in [(100, "edge of space · 100 km"), (10.7, "jets · 10.7 km")]:
            for x in range(30, 1050, 24): d.line([(x, Y(km)), (x + 12, Y(km))], fill=(200, 210, 235), width=3)
            text(img, (1040, Y(km) - 26), lab, 30, (220, 228, 245), w="Black", stroke=4, anchor="rm")
        hk = 8.849 * kpx; d.polygon([(60, yb), (150, yb - hk), (240, yb)], fill=(236, 240, 250))
        text(img, (150, yb - hk - 26), "Everest", 28, acc2, w="Black", stroke=3)
        q = min(1.0, max(0.0, (t - 0.3) / max(0.6, dur * 0.6))); tleft = 5.77 * (1 - q)
        rkm = 5.0; alt = 100 * (1 - q) + rkm; xc = lerp(330, 330 + 100 / math.tan(math.radians(60)) * kpx, q)
        sx = 380 - 100 / math.tan(math.radians(60)) * kpx * 0
        for k in range(14):  # plasma trail
            kk = k / 14; tx, ty = lerp(xc, xc - 60 * kpx * 0.577, kk), Y(alt + kk * 60)
            R.paste_c(img, R.radial(int(rkm * 2 * kpx * (1.6 - kk)), [(0, (255, 210, 140, int(170 * (1 - kk)))), (1, (255, 110, 40, 0))]), tx, ty)
        R.paste_c(img, _dr_rock(int(rkm * 2 * kpx)), xc, Y(alt))
        text(img, (330, 800), f"{tleft:.1f} s", 96, acc, w="Black", stroke=6)
        text(img, (330, 880), "to the ground", 36, (255, 255, 255), w="ExtraBold", stroke=4)
        if q >= 1:
            k = (t - 0.3 - dur * 0.6) / 0.35
            if k < 1: img.alpha_composite(Image.new("RGBA", img.size, (255, 230, 190, int(200 * (1 - k)))))
            text(img, (xc, Y(10) - 120), "top: still at jet height", 40, (255, 255, 255), w="Black", stroke=5)
        return

# ---- scale66: "granules" — the Sun's boiling surface: granulation cells ~1,000+ km across (NASA MSFC: ~1,000 km, ~20 min), "each about
# the size of Texas" (NSF Inouye Solar Telescope first light, Jan 2020). Field = cellular (Worley) noise on an infinite jittered grid
# (GR_SP = 1,100 km spacing), evaluated at quarter resolution and upscaled, drifting with time; Texas = hand-simplified lon/lat outline
# (~1,230 km E–W, ~688,000 km² own polygon). Sun surface 6.08e12 km² / 1.21e6 km² per cell ≈ 5.0 million cells (own estimate, "about 5
# million"). Modes: hook/tail (field + Texas over one cell) | flow (particles rise in the bright middles and run out to the dark lanes) |
# life (time-lapse 0 -> 20 min, cells fade and re-form) | zoom (log zoom-out to the whole Sun, cell counter) | earth (Earth to scale on the
# field, ~12 cells across).
GR_SP = 1100.0
GR_TX = [(-106.6, 32.0), (-103.06, 32.0), (-103.04, 36.5), (-100.0, 36.5), (-100.0, 34.56), (-99.2, 34.4), (-98.1, 34.1), (-97.0, 33.8),
         (-95.8, 33.85), (-94.5, 33.6), (-94.04, 33.55), (-94.04, 31.99), (-93.8, 31.0), (-93.7, 30.1), (-93.84, 29.7), (-94.7, 29.4),
         (-95.1, 29.1), (-96.2, 28.6), (-97.0, 28.0), (-97.4, 27.4), (-97.3, 26.6), (-97.15, 25.95), (-97.5, 25.9), (-98.2, 26.1),
         (-99.1, 26.5), (-99.5, 27.5), (-100.3, 28.3), (-100.7, 29.1), (-101.4, 29.77), (-102.4, 29.8), (-102.7, 29.6), (-103.1, 28.98),
         (-103.9, 29.3), (-104.5, 29.7), (-104.9, 30.6), (-105.6, 31.1), (-106.2, 31.5), (-106.5, 31.78)]
_gtx = [(x * 111.32 * math.cos(math.radians(31)), -y * 110.57) for x, y in GR_TX]
_gcx = sum(p[0] for p in _gtx) / len(_gtx); _gcy = sum(p[1] for p in _gtx) / len(_gtx)
GR_TXKM = [(x - _gcx, y - _gcy) for x, y in _gtx]
def _gr_hash(i, j, k):
    h = (i * 374761393 + j * 668265263 + k * 2147483647) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFF) / 65535.0
def _gr_pt(i, j, tt):
    """jittered seed point of grid cell (i, j) in km; drifts slowly; also a life phase in [0,1]"""
    ax, ay, ph, sp = _gr_hash(i, j, 1), _gr_hash(i, j, 2), _gr_hash(i, j, 3), _gr_hash(i, j, 4)
    ox = 0.5 + 0.34 * math.sin(6.283 * ax + tt * (0.5 + sp)); oy = 0.5 + 0.34 * math.cos(6.283 * ay + tt * (0.4 + sp))
    return ((i + ox) * GR_SP, (j + oy) * GR_SP, ph)
def _gr_field(cx_km, cy_km, s, tt, life=0.0, ds=4):
    """RGBA field covering the screen; s = px per km; (cx_km, cy_km) at screen centre"""
    w, h = W // ds, H // ds
    xs = cx_km + (np.arange(w) * ds + ds / 2 - W / 2) / s; ys = cy_km + (np.arange(h) * ds + ds / 2 - H / 2) / s
    X, Y = np.meshgrid(xs, ys)
    I = np.floor(X / GR_SP).astype(np.int64); J = np.floor(Y / GR_SP).astype(np.int64)
    f1 = np.full(X.shape, 1e12); f2 = np.full(X.shape, 1e12); wv = np.ones(X.shape)
    i0, i1, j0, j1 = I.min() - 1, I.max() + 1, J.min() - 1, J.max() + 1
    if (i1 - i0) * (j1 - j0) > 40000: return None
    PX = np.zeros((j1 - j0 + 1, i1 - i0 + 1)); PY = np.zeros_like(PX); PW = np.ones_like(PX)
    for jj in range(j0, j1 + 1):
        for ii in range(i0, i1 + 1):
            px, py, ph = _gr_pt(ii, jj, tt)
            PX[jj - j0, ii - i0], PY[jj - j0, ii - i0] = px, py
            PW[jj - j0, ii - i0] = 1.0 - life * 0.75 * (0.5 + 0.5 * math.cos(6.283 * (ph + tt * 0.9)))
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            px = PX[J + dj - j0, I + di - i0]; py = PY[J + dj - j0, I + di - i0]; pw = PW[J + dj - j0, I + di - i0]
            dd = np.hypot(X - px, Y - py)
            closer = dd < f1
            f2 = np.where(closer, f1, np.minimum(f2, dd)); wv = np.where(closer, pw, wv); f1 = np.where(closer, dd, f1)
    edge = np.clip((f2 - f1) / (GR_SP * 0.16), 0, 1); core = np.clip(1 - f1 / (GR_SP * 0.75), 0, 1)
    b = (0.18 + 0.82 * edge ** 0.6) * (0.55 + 0.45 * core) * (0.35 + 0.65 * wv)
    pal = np.array([[60, 14, 2], [150, 50, 6], [235, 125, 24], [255, 196, 90], [255, 236, 170]], np.float32)
    bi = np.clip(b, 0, 1) * 4; k = np.floor(bi).astype(int).clip(0, 3); fr = (bi - k)[..., None]
    rgb = pal[k] * (1 - fr) + pal[k + 1] * fr
    im = Image.fromarray(rgb.astype(np.uint8), "RGB").resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2))
    return im.convert("RGBA")
def _gr_shade(img):
    g = np.zeros((H, W, 4), np.uint8); yy = np.linspace(0, 1, H)[:, None]
    g[..., 3] = (np.clip(np.maximum(0.32 - yy, yy - 0.78) / 0.2, 0, 1) * 200).astype(np.uint8); img.alpha_composite(Image.fromarray(g, "RGBA"))
GR_C0 = None
def _gr_center():
    """km position of the seed point nearest the screen centre at tt = 0 (Texas goes there)"""
    global GR_C0
    if GR_C0 is None:
        best = None
        for jj in range(-2, 3):
            for ii in range(-2, 3):
                px, py, _ = _gr_pt(ii, jj, 0.0); dd = math.hypot(px, py)
                if best is None or dd < best[0]: best = (dd, px, py)
        GR_C0 = (best[1], best[2])
    return GR_C0
def _gr_texas(img, cx_km, cy_km, s, col, a=1.0, fill=0.18):
    c0 = _gr_center(); pts = [(W / 2 + (c0[0] + x - cx_km) * s, H / 2 + (c0[1] + y - cy_km) * s) for x, y in GR_TXKM]
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.polygon(pts, fill=col + (int(255 * fill * a),)); dl.line(pts + [pts[0]], fill=col + (int(255 * a),), width=6, joint="curve")
    img.alpha_composite(lay); return pts
def _gr_hook(img, th, t):
    c0 = _gr_center(); s = 0.36
    img.alpha_composite(_gr_field(c0[0], c0[1], s, t * 0.05)); _gr_shade(img)
    pts = _gr_texas(img, c0[0], c0[1], s, tuple(th["accent2"]))
    yb = max(p[1] for p in pts)
    text(img, (W / 2, yb + 50), "TEXAS · same scale", 40, tuple(th["accent2"]), w="Black", stroke=5)
_gsb = {}
def _gr_sunbig():
    """4000 px Sun disc (radius 1900) with limb darkening and a fine cellular grain, for the zoom-out"""
    if "s" in _gsb: return _gsb["s"]
    n = 4000; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); r = np.hypot(xx - n / 2, yy - n / 2) / 1900.0
    mu = np.sqrt(np.clip(1 - r * r, 0, 1)); limb = 0.35 + 0.65 * mu
    rng = np.random.default_rng(66); g = Image.fromarray((rng.random((900, 900)) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)
    g = np.asarray(g, np.float32) / 255
    b = np.clip(limb * (0.8 + 0.28 * g), 0, 1.1)
    rgb = np.stack([255 * np.clip(b * 1.05, 0, 1), 170 * b + 40 * b * b, 60 * b * b], -1)
    a = (np.clip((1 - r) * 400, 0, 1) * 255)
    _gsb["s"] = Image.fromarray(np.dstack([rgb, a]).clip(0, 255).astype(np.uint8), "RGBA"); return _gsb["s"]
def granules_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook"); c0 = _gr_center()
    if mode in ("hook", "tail"): _gr_hook(img, th, t); return
    if mode == "flow":
        s = 0.36; tt = t * 0.05; img.alpha_composite(_gr_field(c0[0], c0[1], s, tt)); _gr_shade(img)
        lay2 = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl2 = ImageDraw.Draw(lay2); rng = random.Random(66)
        for jj in range(-3, 4):
            for ii in range(-2, 3):
                px, py, ph = _gr_pt(ii, jj, tt); sx, sy = W / 2 + (px - c0[0]) * s, H / 2 + (py - c0[1]) * s
                if not (-100 < sx < W + 100 and 250 < sy < 1650): continue
                for n in range(10):
                    an = rng.uniform(0, 6.283); kk = (t * 0.45 + rng.random()) % 1.0; rr = kk * GR_SP * 0.45 * s
                    x, y = sx + rr * math.cos(an), sy + rr * math.sin(an); al = math.sin(kk * math.pi)
                    dl2.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 255, 230, int(200 * al)))
        img.alpha_composite(lay2); sx, sy = W / 2, H / 2
        text(img, (sx, sy - 20), "HOT · RISING", 40, (255, 255, 255), w="Black", stroke=5, a=ease(t / 0.6))
        text(img, (W / 2, 1490), "dark lanes: cooler, sinking", 40, acc2, w="Black", stroke=5, a=ease((t - dur * 0.45) / 0.5))
        return
    if mode == "life":
        q = min(1.0, max(0.0, t / max(0.6, dur * 0.9))); tt = q * 7.0; s = 0.36
        img.alpha_composite(_gr_field(c0[0], c0[1], s, tt, life=1.0)); _gr_shade(img)
        mins = q * 20
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([300, 1330, 780, 1520], 30, fill=(10, 6, 4, 210), outline=acc + (200,), width=4)
        img.alpha_composite(lay)
        text(img, (540, 1395), f"{int(mins):02d}:{int((mins % 1) * 60):02d}", 84, acc, w="Black", stroke=4)
        text(img, (540, 1470), "minutes, sped up", 32, (255, 255, 255), w="ExtraBold", stroke=3)
        return
    if mode == "zoom":
        q = easeio((t - 0.3) / max(0.6, dur * 0.7)); s0, s1 = 0.36, 880 / 1391400.0; s = s0 * (s1 / s0) ** q
        f = _gr_field(c0[0], c0[1], s, t * 0.05) if s > 0.012 else None
        Rs = 695700 * s; cx, cy = W / 2, H / 2 - (c0[1] * 0) + (Rs if Rs < 2000 else 0) * 0
        disc_a = ease((0.02 - s) / 0.008) if s < 0.02 else 0.0
        if f is not None:
            if disc_a > 0: f.putalpha(int(255 * (1 - disc_a)))
            img.alpha_composite(f)
        if disc_a > 0:
            if Rs < 1500: R.paste_c(img, R.radial(int(Rs * 2.6), [(0, (255, 200, 100, 120)), (0.5, (255, 150, 50, 40)), (1, (255, 120, 30, 0))]), cx, cy, disc_a)
            sb = _gr_sunbig(); k = Rs / 1900.0
            box = (2000 - cx / k, 2000 - cy / k, 2000 + (W - cx) / k, 2000 + (H - cy) / k)
            im = sb.transform((W, H), Image.EXTENT, box, Image.BILINEAR)
            if disc_a < 1: im.putalpha(Image.fromarray((np.asarray(im.getchannel("A"), np.float32) * disc_a).astype(np.uint8)))
            img.alpha_composite(im)
        _gr_shade(img)
        tot = 4 * math.pi * 695700.0 ** 2 / GR_SP ** 2; n = tot * min(1.0, W * H / (math.pi * Rs * Rs))
        text(img, (W / 2, 1340), f"{n:,.0f}" if n < 1e6 else f"{n / 1e6:.1f} million", 84, acc, w="Black", stroke=5)
        text(img, (W / 2, 1415), "bubbles at once", 36, (255, 255, 255), w="ExtraBold", stroke=4)
        return
    if mode == "earth":
        q = easeio(t / max(0.6, dur * 0.4)); s = lerp(0.36, 0.068, q)
        img.alpha_composite(_gr_field(c0[0], c0[1], s, t * 0.05)); _gr_shade(img)
        qa = ease((t - dur * 0.35) / 0.6)
        if qa > 0:
            er = 6371 * 0.068
            R.paste_c(img, R.earth_sprite(int(er), glow=None), W / 2, H / 2, 0.55 * qa)
            d = ImageDraw.Draw(img); c = mix((0, 0, 0), (140, 200, 255), qa)
            d.ellipse([W / 2 - er, H / 2 - er, W / 2 + er, H / 2 + er], outline=c, width=5)
            n = int(12 * ease((t - dur * 0.45) / max(0.5, dur * 0.4)))
            y = H / 2 + er + 40
            for k in range(12):
                x = W / 2 - er + (k + 0.5) * 2 * er / 12
                if k < n: d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=acc, outline=(0, 0, 0), width=2)
            text(img, (W / 2, y + 60), "Earth ≈ 12 bubbles wide", 44, (255, 255, 255), w="Black", stroke=5, a=qa)
        return

# ---- scale67: "cosmiccal" — the universe's 13.787 billion years (Planck 2018) squeezed into one calendar year (Sagan's Cosmic Calendar,
# own recalculation, 365-day year): 1 day = 37.8 million years, 1 s = 437 years. Big Bang Jan 1 00:00; Sun + Earth (4.6 Gyr) Sep 1;
# first dinosaurs (~230 Myr) Dec 25 ~22:00; Chicxulub (66 Myr) Dec 30 ~06:00; Homo sapiens (~300,000 yr, Jebel Irhoud) Dec 31 23:48:34;
# Great Pyramid (~4,570 yr) 10.4 s before midnight; year 1 AD 4.6 s; Galileo's telescope (1609) 0.95 s; an 80-year life = 0.18 s.
# Visual NEW: a wall calendar drawn by code (12 mini months filling day by day, a December page with day cells, a dinosaur and the
# impact drawn in the cells), an analog clock of the last hour of Dec 31 with a glowing "humans" wedge, and a last-second bar with an
# eye that blinks. Modes: hook/tail | year | dec | clock | life.
CC_AGE = 13.787e9
_cc = {}
def _cc_month_layout():
    import calendar as _cal
    out = []
    for mth in range(12):
        first, nd = _cal.monthrange(2026, mth + 1); out.append(((first + 1) % 7, nd))  # Sunday-first column
    return out
CC_MONTHS = _cc_month_layout()
CC_MNAMES = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
def _cc_doy(m, d):
    return sum(n for _, n in CC_MONTHS[:m]) + d - 1
def _cc_dino(img, cx, cy, s, col, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); c = col + (int(255 * a),)
    P = lambda pts: [(cx + x * s, cy + y * s) for x, y in pts]
    dl.ellipse([cx - 0.42 * s, cy - 0.22 * s, cx + 0.32 * s, cy + 0.2 * s], fill=c)                 # body
    dl.polygon(P([(0.2, -0.12), (0.42, -0.55), (0.52, -0.72), (0.6, -0.7), (0.5, -0.5), (0.3, -0.02)]), fill=c)   # neck
    dl.ellipse([cx + 0.5 * s, cy - 0.8 * s, cx + 0.72 * s, cy - 0.66 * s], fill=c)                  # head
    dl.polygon(P([(-0.38, -0.05), (-0.95, 0.08), (-0.98, 0.12), (-0.36, 0.14)]), fill=c)              # tail
    for x0 in (-0.3, -0.12, 0.08, 0.22): dl.rectangle([cx + x0 * s, cy + 0.08 * s, cx + (x0 + 0.08) * s, cy + 0.45 * s], fill=c)
    img.alpha_composite(lay)
def _cc_person(img, cx, foot, h, col, a=1.0):
    d = ImageDraw.Draw(img); c = mix((5, 5, 12), col, a); hr = h * 0.11; w = max(3, int(h * 0.07))
    d.ellipse([cx - hr, foot - h, cx + hr, foot - h + 2 * hr], fill=c)
    d.line([(cx, foot - h + 2 * hr), (cx, foot - h * 0.45)], fill=c, width=w)
    d.line([(cx, foot - h * 0.45), (cx - h * 0.14, foot)], fill=c, width=w); d.line([(cx, foot - h * 0.45), (cx + h * 0.14, foot)], fill=c, width=w)
    d.line([(cx - h * 0.18, foot - h * 0.62), (cx + h * 0.18, foot - h * 0.62)], fill=c, width=w)
def _cc_clock(img, th, c, r, mins, secs=0.0, wedge=0.0, a=1.0):
    """analog clock at 11:mins:secs PM; wedge in [0,1] = how much of the 23:48:34 -> 24:00 'humans' slice is drawn"""
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); cx, cy = c
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.ellipse([cx - r - 18, cy - r - 18, cx + r + 18, cy + r + 18], fill=(48, 30, 70, int(255 * a)))
    dl.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(246, 242, 232, int(255 * a)))
    if wedge > 0:
        a0 = -90 + 6 * (48 + 34 / 60); a1 = a0 + (270 - a0) * wedge
        dl.pieslice([cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6], a0, a1, fill=acc + (int(200 * a),))
    img.alpha_composite(lay); d = ImageDraw.Draw(img); ink = mix((5, 5, 12), (30, 26, 40), a)
    for k in range(60):
        ang = math.radians(k * 6 - 90); L = 34 if k % 5 == 0 else 16; wd = 7 if k % 5 == 0 else 3
        d.line([(cx + (r - 10) * math.cos(ang), cy + (r - 10) * math.sin(ang)), (cx + (r - 10 - L) * math.cos(ang), cy + (r - 10 - L) * math.sin(ang))], fill=ink, width=wd)
    for k, lab in [(0, "12"), (3, "3"), (6, "6"), (9, "9")]:
        ang = math.radians(k * 30 - 90); text(img, (cx + (r - 80) * math.cos(ang), cy + (r - 80) * math.sin(ang)), lab, int(r * 0.2), (30, 26, 40), w="Black", a=a)
    tot = 11 + mins / 60 + secs / 3600; ah = math.radians(tot * 30 - 90); am = math.radians((mins + secs / 60) * 6 - 90)
    d.line([(cx, cy), (cx + r * 0.5 * math.cos(ah), cy + r * 0.5 * math.sin(ah))], fill=ink, width=16)
    d.line([(cx, cy), (cx + r * 0.82 * math.cos(am), cy + r * 0.82 * math.sin(am))], fill=ink, width=10)
    if secs:
        asx = math.radians(secs * 6 - 90); d.line([(cx, cy), (cx + r * 0.88 * math.cos(asx), cy + r * 0.88 * math.sin(asx))], fill=(220, 40, 60), width=4)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=ink)
def _cc_page(img, th, c, w, h, top, big, a=1.0):
    cx, cy = c; lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 16, fill=(250, 248, 242, int(255 * a)))
    dl.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + h * 0.3], 16, fill=tuple(th["accent"]) + (int(255 * a),))
    dl.rectangle([cx - w / 2, cy - h / 2 + h * 0.18, cx + w / 2, cy - h / 2 + h * 0.3], fill=tuple(th["accent"]) + (int(255 * a),))
    for k in (-0.3, 0.3): dl.ellipse([cx + k * w - 9, cy - h / 2 - 12, cx + k * w + 9, cy - h / 2 + 6], fill=(60, 50, 80, int(255 * a)))
    img.alpha_composite(lay)
    text(img, (cx, cy - h / 2 + h * 0.15), top, int(h * 0.17), (255, 255, 255), w="Black", a=a)
    text(img, (cx, cy + h * 0.15), big, int(h * 0.48), (30, 26, 40), w="Black", a=a)
def _cc_hook(img, th, t):
    acc = tuple(th["accent"])
    _cc_page(img, th, (540, 455), 230, 190, "DEC", "31")
    _cc_clock(img, th, (540, 960), 330, 48 + 34 / 60 + 0.2 * math.sin(t), wedge=1.0)
    ang = math.radians(-90 + 6 * 54); px, py = 540 + 215 * math.cos(ang), 960 + 215 * math.sin(ang)
    _cc_person(img, px, py + 40, 80, (40, 20, 50))
    text(img, (540, 1375), "11:48 PM", 92, acc, w="Black", stroke=5)
    text(img, (540, 1460), "HUMANS SHOW UP", 46, (255, 255, 255), w="Black", stroke=4)
def cosmiccal_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _cc_hook(img, th, t); return
    if mode == "year":
        q = easeio((t - 0.3) / max(0.6, dur * 0.8)); day = q * _cc_doy(8, 1)
        x0, y0, cw, chh = 45, 345, 330, 270; sq = 38; gp = 5; d = ImageDraw.Draw(img)
        for mth, (fc, nd) in enumerate(CC_MONTHS):
            gx, gy = x0 + (mth % 3) * (cw + 0), y0 + (mth // 3) * chh
            text(img, (gx + 155, gy + 20), CC_MNAMES[mth], 34, (255, 255, 255) if mth != 8 else acc2, w="Black", stroke=3)
            for dd in range(nd):
                k = fc + dd; col_, row = k % 7, k // 7; xx, yy = gx + 6 + col_ * (sq + gp), gy + 48 + row * (sq + gp - 4)
                doy = _cc_doy(mth, dd + 1)
                if doy < day: fill = mix((90, 60, 170), (60, 140, 255), doy / 243)
                elif doy < day + 1: fill = (255, 255, 255)
                else: fill = (40, 38, 62)
                d.rounded_rectangle([xx, yy, xx + sq, yy + sq - 6], 5, fill=fill)
        R.paste_c(img, R.radial(150, [(0, (255, 255, 255, 255)), (0.3, acc + (200,)), (1, acc + (0,))]), x0 + 6 + 4 * (sq + gp) + 19, y0 + 64)
        text(img, (x0 + 160, y0 + 140), "BIG BANG", 34, acc, w="Black", stroke=4)
        qs = ease((day - 240) / 3)
        if qs > 0:
            sx, sy = x0 + 2 * cw + 6 + 2 * (sq + gp) + 19, y0 + 2 * chh + 64
            R.paste_c(img, R.radial(170, [(0, (255, 250, 220, 255)), (0.25, (255, 210, 90, 230)), (1, (255, 160, 40, 0))]), sx, sy, qs)
            text(img, (sx + 10, sy + 95), "SUN + EARTH", 34, (255, 220, 110), w="Black", stroke=4, a=qs)
        text(img, (540, 1500), f"{CC_AGE * (1 - day / 365) / 1e9:.1f} billion years ago", 50, acc2, w="Black", stroke=4)
        return
    if mode == "dec":
        q = easeio((t - 0.2) / max(0.6, dur * 0.85)); day = 1 + q * 30.6
        x0, y0, cw, ch = 40, 470, 143, 172; d = ImageDraw.Draw(img); fc, nd = CC_MONTHS[11]
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([x0 - 14, y0 - 130, x0 + 7 * cw + 14, y0 + 5 * ch + 16], 22, fill=(250, 248, 242, 255))
        dl.rounded_rectangle([x0 - 14, y0 - 130, x0 + 7 * cw + 14, y0 - 40], 22, fill=acc + (255,)); img.alpha_composite(lay)
        text(img, (540, y0 - 86), "DECEMBER", 54, (255, 255, 255), w="Black")
        for k, dn in enumerate("SMTWTFS"): text(img, (x0 + k * cw + cw / 2, y0 - 16), dn, 26, (120, 110, 140), w="Black")
        d = ImageDraw.Draw(img)
        for dd in range(nd):
            k = fc + dd; cx_, cy_ = x0 + (k % 7) * cw, y0 + 12 + (k // 7) * ch
            past = dd + 1 < day
            d.rectangle([cx_ + 4, cy_ + 4, cx_ + cw - 4, cy_ + ch - 4], fill=(222, 226, 246) if past else (244, 242, 236), outline=(200, 196, 210), width=2)
            text(img, (cx_ + 26, cy_ + 28), str(dd + 1), 30, (60, 54, 80), w="Black")
            if dd + 1 == 25 and day > 25.9: _cc_dino(img, cx_ + cw / 2 + 4, cy_ + ch * 0.66, 62, (40, 150, 80), ease((day - 25.9) / 0.8))
            if dd + 1 in (26, 27, 28, 29) and day > dd + 1.5: _cc_dino(img, cx_ + cw / 2 + 4, cy_ + ch * 0.66, 50, (110, 170, 120), 0.6)
            if dd + 1 == 30 and day > 30.25:
                k2 = ease((day - 30.25) / 0.3)
                d.line([(cx_ + cw - 10, cy_ + 20), (lerp(cx_ + cw - 10, cx_ + cw / 2, k2), lerp(cy_ + 20, cy_ + ch * 0.66, k2))], fill=(255, 140, 40), width=8)
                if k2 >= 1: R.paste_c(img, R.radial(150, [(0, (255, 255, 230, 255)), (0.4, (255, 150, 50, 200)), (1, (255, 80, 20, 0))]), cx_ + cw / 2, cy_ + ch * 0.66)
        if day > 25.9:
            text(img, (300, y0 + 5 * ch + 90), "DEC 25: DINOSAURS", 44, (110, 230, 140), w="Black", stroke=4, a=ease((day - 25.9) / 0.6))
        if day > 30.5:
            text(img, (800, y0 + 5 * ch + 90), "DEC 30: GONE", 44, (255, 150, 70), w="Black", stroke=4, a=ease((day - 30.5) / 0.3))
        return
    if mode == "clock":
        q = easeio((t - 0.2) / max(0.6, dur * 0.55)); mins = q * 59.0
        wedge = ease((mins - 48.57) / 2.0) if mins > 48.57 else 0.0
        _cc_page(img, th, (175, 450), 170, 150, "DEC", "31")
        _cc_clock(img, th, (540, 860), 300, mins, wedge=wedge)
        if wedge > 0:
            ang = math.radians(-90 + 6 * 54); _cc_person(img, 540 + 195 * math.cos(ang), 860 + 195 * math.sin(ang) + 36, 72, (40, 20, 50), wedge)
            text(img, (820, 440), "11:48 PM", 64, acc, w="Black", stroke=5, a=wedge); text(img, (820, 505), "HUMANS", 40, (255, 255, 255), w="Black", stroke=4, a=wedge)
        qb = ease((t - dur * 0.6) / 0.5)
        if qb > 0:
            xa, xb, yb = 80, 1000, 1330; d = ImageDraw.Draw(img)
            text(img, (290, 1230), "THE LAST MINUTE", 40, (255, 255, 255), w="Black", stroke=4, a=qb)
            d.rounded_rectangle([xa, yb - 22, xb, yb + 22], 22, fill=mix((5, 5, 12), (60, 52, 90), qb))
            for s_, lab, col in [(10.4, "PYRAMIDS", acc2), (4.6, "YEAR 1", (255, 220, 120))]:
                xx = lerp(xa, xb, 1 - s_ / 60)
                d.line([(xx, yb - 40), (xx, yb + 40)], fill=mix((5, 5, 12), col, qb), width=6)
                text(img, (xx - 170, yb + 78) if lab == "PYRAMIDS" else (xx + 40, yb - 78), f"{lab} · −{s_:g} s", 32, col, w="Black", stroke=3, a=qb, anchor="mm" if lab == "PYRAMIDS" else "rm")
            text(img, (xa, yb + 78), "23:59:00", 28, (200, 200, 220), w="Bold", stroke=3, anchor="lm", a=qb)
            text(img, (xb, yb + 78), "MIDNIGHT", 28, (200, 200, 220), w="Bold", stroke=3, anchor="rm", a=qb)
        return
    if mode == "life":
        xa, xb, yb = 70, 1010, 820; d = ImageDraw.Draw(img); q = ease((t - 0.2) / 0.6)
        text(img, (540, 430), "THE LAST SECOND", 50, (255, 255, 255), w="Black", stroke=4)
        text(img, (540, 500), "23:59:59 → MIDNIGHT", 34, (200, 200, 225), w="Bold", stroke=3)
        d.rounded_rectangle([xa, yb - 26, xb, yb + 26], 26, fill=(60, 52, 90))
        for k in range(11):
            xx = lerp(xa, xb, k / 10); d.line([(xx, yb + 30), (xx, yb + 46)], fill=(150, 145, 180), width=3)
        marks = [(0.95, "1609 · FIRST TELESCOPE", acc2, -1), (0.13, "MOON LANDING", (255, 220, 120), 1)]
        for k, (s_, lab, col, up) in enumerate(marks):
            qa = ease((t - 0.4 - 0.6 * k) / 0.4)
            if qa <= 0: continue
            xx = lerp(xa, xb, 1 - s_); d.line([(xx, yb - 50), (xx, yb + 50)], fill=mix((5, 5, 12), col, qa), width=6)
            text(img, (min(max(xx, 250), 830), yb + up * 90), lab, 34, col, w="Black", stroke=3, a=qa)
        ql = ease((t - dur * 0.45) / 0.6)
        if ql > 0:
            xl = lerp(xa, xb, 1 - 0.18 * ql)
            d.rounded_rectangle([xl, yb - 26, xb, yb + 26], 20, fill=acc)
            text(img, (720, yb + 175), "YOUR WHOLE LIFE", 52, acc, w="Black", stroke=5, a=ql)
            text(img, (720, yb + 240), "0.18 s", 80, (255, 255, 255), w="Black", stroke=5, a=ql)
            # an eye that blinks
            ex, ey = 260, 1180; blink = abs(math.sin(t * 2.2)) ** 18; hh = 70 * (1 - 0.95 * blink)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.ellipse([ex - 120, ey - hh, ex + 120, ey + hh], fill=(245, 245, 250, int(255 * ql)))
            if hh > 20: dl.ellipse([ex - 42, ey - min(42, hh), ex + 42, ey + min(42, hh)], fill=(70, 140, 200, int(255 * ql)))
            if hh > 12: dl.ellipse([ex - 18, ey - min(18, hh), ex + 18, ey + min(18, hh)], fill=(10, 10, 20, int(255 * ql)))
            img.alpha_composite(lay)
            text(img, (ex, ey + 120), "≈ one blink", 36, (255, 255, 255), w="Black", stroke=4, a=ql)
        return

# ---- scale68: "unibus" — the observable universe (~93 billion light-years across) shrunk to the size of Earth (12,742 km):
# 1 light-year = 0.137 mm. Milky Way ~100,000 ly -> 13.7 m = a 45-ft (13.7 m) school bus, the longest allowed (US National School
# Transportation Specifications); Andromeda 2.5 million ly -> 343 m (3.3 soccer pitches of 105 m); Proxima 4.25 ly -> 0.58 mm (a grain
# of sand); Solar System to Neptune (60 AU across) -> 0.13 µm (a virus ~0.1 µm). Visual NEW: a yellow school bus drawn by code under a
# tilted spiral galaxy of the same length, a "cosmic web" sphere (ridged noise) collapsing into Earth, a top-down street with two
# buses 343 m apart, and clipped lenses (sand grain on a mm ruler, virus beside the Solar System). Modes: hook/tail | shrink | bus | road | tiny.
UB_X0, UB_GY = 120, 1280; UB_K = 820 / 13.7
_ub = {}
def _ub_bus(img, x0, gy, k, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    L, Hh = 13.7 * k, 3.1 * k; yb = gy - 0.45 * k
    dl.rounded_rectangle([x0, yb - Hh, x0 + L, yb], int(0.35 * k), fill=(255, 190, 20, al))
    dl.rectangle([x0, yb - 0.55 * k, x0 + L, yb - 0.42 * k], fill=(30, 28, 30, al))
    dl.rectangle([x0, yb - 1.25 * k, x0 + L, yb - 1.15 * k], fill=(30, 28, 30, al))
    n = 9; wx0, wx1 = x0 + 0.5 * k, x0 + L - 2.3 * k
    for i in range(n):
        xa = lerp(wx0, wx1, i / n) + 0.1 * k; xb = lerp(wx0, wx1, (i + 1) / n) - 0.1 * k
        dl.rounded_rectangle([xa, yb - Hh + 0.45 * k, xb, yb - 1.55 * k], 6, fill=(40, 60, 90, al))
        dl.line([(xa + 4, yb - Hh + 0.55 * k), (xa + (xb - xa) * 0.4, yb - Hh + 0.55 * k)], fill=(140, 180, 220, int(150 * a)), width=3)
    dl.rounded_rectangle([x0 + L - 1.9 * k, yb - Hh + 0.4 * k, x0 + L - 0.15 * k, yb - 1.55 * k], 8, fill=(50, 75, 110, al))  # windshield
    dl.rectangle([x0 + L - 3.4 * k, yb - Hh + 0.45 * k, x0 + L - 2.5 * k, yb - 0.2 * k], fill=(36, 50, 70, al))  # door
    dl.rectangle([x0 + 0.1 * k, yb - Hh - 0.1 * k, x0 + L - 0.1 * k, yb - Hh + 0.12 * k], fill=(240, 170, 10, al))
    for wxm in (2.4, 10.6):
        cx = x0 + wxm * k; r = 0.5 * k
        dl.ellipse([cx - r, gy - 2 * r, cx + r, gy], fill=(25, 25, 28, al)); dl.ellipse([cx - r * 0.45, gy - r * 1.45, cx + r * 0.45, gy - r * 0.55], fill=(150, 150, 160, al))
    dl.ellipse([x0 + L - 0.35 * k, yb - 0.95 * k, x0 + L + 0.05 * k, yb - 0.6 * k], fill=(255, 250, 210, al))
    dl.polygon([(x0 + 4.0 * k, yb - 2.0 * k), (x0 + 3.6 * k, yb - 2.35 * k), (x0 + 3.6 * k, yb - 1.65 * k)], fill=(210, 30, 30, al))
    img.alpha_composite(lay)
    if k > 30: text(img, (x0 + L * 0.42, yb - 0.85 * k), "SCHOOL BUS", int(0.42 * k), (30, 28, 30), w="Black", a=a)
def _ub_gal(wpx, tilt=0.34):
    key = (int(wpx), tilt)
    if key not in _ub:
        if "gb" not in _ub:  # brighter copy of the face-on galaxy: the faint outer disk must read at bus length
            ga = np.asarray(_galface(), np.float32).copy(); ga[..., 3] = np.clip(ga[..., 3] * 3.2, 0, 255)
            ga[..., :3] = np.clip(255 * (ga[..., :3] / 255) ** 0.6, 0, 255); _ub["gb"] = Image.fromarray(ga.astype(np.uint8), "RGBA")
        g = _ub["gb"].rotate(25, resample=Image.BICUBIC); s = int(wpx * g.width / (2 * DC_R))
        _ub[key] = g.resize((max(2, s), max(2, int(s * tilt))), Image.LANCZOS)
    return _ub[key]
def _ub_street(img, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    rng = random.Random(68); x = -20
    while x < W:
        bw = rng.randint(90, 180); bh = rng.randint(140, 420)
        dl.rectangle([x, UB_GY - 60 - bh, x + bw - 8, UB_GY - 60], fill=(22, 26, 44, al))
        for wy in range(UB_GY - 60 - bh + 20, UB_GY - 80, 34):
            for wx in range(x + 12, x + bw - 24, 26):
                if rng.random() < 0.35: dl.rectangle([wx, wy, wx + 12, wy + 16], fill=(255, 214, 140, int(al * 0.55)))
        x += bw
    dl.rectangle([0, UB_GY - 60, W, UB_GY], fill=(70, 74, 88, al)); dl.rectangle([0, UB_GY, W, H], fill=(38, 40, 50, al))
    for xx in range(0, W, 120): dl.rectangle([xx, UB_GY + 60, xx + 60, UB_GY + 70], fill=(230, 220, 160, int(al * 0.8)))
    img.alpha_composite(lay)
def _ub_scene(img, th, t, gal=1.0, ruler=1.0, person=1.0, a=1.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    _ub_street(img, a)
    gw = 13.7 * UB_K; gcx = UB_X0 + gw / 2; gcy = 760
    if gal > 0:
        R.paste_c(img, R.radial(int(gw * 1.2), [(0, (180, 170, 255, int(60 * gal))), (1, (120, 100, 255, 0))]), gcx, gcy)
        R.paste_c(img, _ub_gal(gw), gcx, gcy, gal)
        d = ImageDraw.Draw(img)
        for x in (UB_X0, UB_X0 + gw):
            for y in range(gcy + 40, UB_GY - 230, 22): d.line([(x, y), (x, y + 11)], fill=mix((5, 5, 12), (200, 205, 230), gal), width=3)
        text(img, (gcx, gcy - 150), "THE MILKY WAY", 44, (255, 255, 255), w="Black", stroke=4, a=gal)
    _ub_bus(img, UB_X0, UB_GY, UB_K, a)
    if person > 0: _cc_person(img, 1010, UB_GY, 1.75 * UB_K, (235, 238, 248), person)
    if ruler > 0:
        d = ImageDraw.Draw(img); y = UB_GY + 110; xe = UB_X0 + gw * ruler
        d.line([(UB_X0, y), (xe, y)], fill=acc, width=6)
        for xx in (UB_X0, xe): d.line([(xx, y - 18), (xx, y + 18)], fill=acc, width=6)
        text(img, ((UB_X0 + xe) / 2, y + 62), f"{13.7 * ruler:.1f} m", 64, acc, w="Black", stroke=5)
def _ub_web(r):
    key = ("web", int(r))
    if key in _ub: return _ub[key]
    if "web0" not in _ub:
        s = 900; h = s / 2; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); rr = np.hypot(xx - h, yy - h) / h
        rng = np.random.default_rng(68); nz = np.zeros((s, s), np.float32)
        for o in range(5):
            n = 6 * 2 ** o; lo = Image.fromarray((rng.random((n, n)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC)
            nz += (1 - np.abs(np.asarray(lo, np.float32) / 127.5 - 1)) ** 4 / (1.5 ** o)
        I = np.clip(nz / 1.6, 0, 1) ** 1.6
        rgb = np.stack([120 + 135 * I, 90 + 120 * I, 200 + 55 * I], -1)
        al = np.clip(I * 255 * 1.3 + 40, 0, 255) * (rr < 1) * np.clip((1 - rr) * 30, 0, 1)
        _ub["web0"] = Image.fromarray(np.concatenate([rgb, al[..., None]], 2).clip(0, 255).astype(np.uint8), "RGBA")
    im = _ub["web0"].resize((max(4, int(2 * r)),) * 2, Image.LANCZOS); _ub[key] = im; return im
def _ub_hook(img, th, t):
    _ub_scene(img, th, t)
    R.paste_c(img, _mm_earth(70), 940, 430); text(img, (940, 525), "universe = Earth", 28, (255, 255, 255), w="Black", stroke=3)
def unibus_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _ub_hook(img, th, t); return
    if mode == "shrink":
        q = easeio((t - 0.4) / max(0.6, dur * 0.7)); c = (540, 880); r = lerp(470, 300, q)
        R.paste_c(img, _ub_web(r).rotate(t * 6, resample=Image.BICUBIC), c[0], c[1], 1 - q)
        if q > 0: R.paste_c(img, _mm_earth(r), c[0], c[1], q)
        text(img, (540, 1300), "93 billion light-years", 58, acc2, w="Black", stroke=5, a=1 - q)
        text(img, (540, 1300), "12,742 km", 74, acc, w="Black", stroke=5, a=q)
        text(img, (540, 1385), "the observable universe" if q < 0.5 else "the size of Earth", 40, (255, 255, 255), w="Black", stroke=4)
        return
    if mode == "bus":
        _ub_scene(img, th, t, gal=ease((t - 0.2) / 0.8), ruler=easeio((t - 0.8) / max(0.6, dur * 0.55)), person=ease((t - dur * 0.6) / 0.5))
        text(img, (540, 1525), "100,000 light-years → 13.7 m", 34, (255, 255, 255), w="Black", stroke=4, a=ease((t - 1.0) / 0.5))
        return
    if mode == "road":
        y0, y1 = 1480, 430; kk = (y0 - y1) / 360.0; d = ImageDraw.Draw(img)
        d.rectangle([380, 340, 700, 1540], fill=(56, 58, 68))
        for y in range(350, 1540, 60): d.rectangle([535, y, 545, y + 30], fill=(230, 220, 160))
        rng = random.Random(9)
        for side in (0, 1):
            y = 360
            while y < 1530:
                bh = rng.randint(50, 120); x0 = 150 if side == 0 else 720
                d.rectangle([x0, y, x0 + 210, y + bh - 10], fill=(30, 34, 52)); y += bh
        for yb_, lab in [(y0, "OUR GALAXY"), (y0 - 342.5 * kk, "ANDROMEDA")]:
            bw, bl = 2.5 * kk, 13.7 * kk
            d.rectangle([600 - bw / 2, yb_ - bl, 600 + bw / 2, yb_], fill=(255, 190, 20))
            R.paste_c(img, _ub_gal(bl * 3.2, tilt=0.6), 600, yb_ - bl / 2)
            text(img, (930, yb_ - bl / 2), lab, 34, (255, 255, 255), w="Black", stroke=4)
        q = easeio((t - 0.3) / max(0.6, dur * 0.75)); yd = y0 - 342.5 * kk * q
        d.line([(470, y0), (470, yd)], fill=acc, width=8); d.ellipse([458, yd - 12, 482, yd + 12], fill=acc)
        text(img, (300, (y0 + yd) / 2), f"{342.6 * q:,.0f} m", 64, acc, w="Black", stroke=5)
        text(img, (300, (y0 + yd) / 2 + 60), "down the road", 32, (255, 255, 255), w="Black", stroke=4, a=ease((q - 0.5) / 0.2))
        text(img, (540, 1565), "≈ 3 soccer fields away", 36, acc2, w="Black", stroke=4, a=ease((q - 0.9) / 0.1))
        return
    if mode == "tiny":
        q1 = ease((t - 0.2) / 0.5); q2 = ease((t - dur * 0.5) / 0.5)
        if q1 > 0:
            c, lr = (540, 680), 250
            def l1(lay):
                dl = ImageDraw.Draw(lay); k = 300.0  # px per mm
                x0 = lr - 0.29 * k; yr = lr + 120
                for i in range(0, 11):
                    xx = lr - 0.75 * k + i * 0.15 * k; dl.line([(xx, yr), (xx, yr - (26 if i % 2 == 0 else 14))], fill=(230, 230, 240), width=3)
                rg = random.Random(5); pts = [(lr + 0.3 * k * (1 + 0.08 * rg.uniform(-1, 1)) * math.cos(a_) * 0.98, lr - 10 + 0.24 * k * (1 + 0.1 * rg.uniform(-1, 1)) * math.sin(a_)) for a_ in [i / 14 * 6.283 for i in range(14)]]
                dl.polygon(pts, fill=(214, 186, 140, 255))
                for xx, col in [(x0, (255, 230, 120)), (x0 + 0.58 * k, (255, 170, 150))]:
                    dl.ellipse([xx - 9, lr - 19, xx + 9, lr - 1], fill=col)
                dl.line([(x0, lr - 40), (x0 + 0.58 * k, lr - 40)], fill=(255, 255, 255), width=3)
            _lensclip(img, c, lr, None, l1, a=q1)
            text(img, (540, c[1] - lr - 40), "Sun → nearest star: 0.58 mm", 38, acc, w="Black", stroke=4, a=q1)
            text(img, (540, c[1] + lr + 40), "a grain of sand", 36, (255, 255, 255), w="Black", stroke=4, a=q1)
        if q2 > 0:
            c, lr = (540, 1230), 210
            def l2(lay):
                dl = ImageDraw.Draw(lay); k = 1.3  # px per nm
                ox, oy = lr - 90, lr
                for au in (5.2, 9.6, 19.2, 30.1):
                    rr_ = au / 30.1 * 65 * k / 2; dl.ellipse([ox - rr_, oy - rr_ * 0.98, ox + rr_, oy + rr_ * 0.98], outline=(140, 180, 255), width=2)
                dl.ellipse([ox - 5, oy - 5, ox + 5, oy + 5], fill=(255, 220, 100))
                vx, vr = lr + 100, 50 * k
                for i in range(18):
                    a_ = i / 18 * 6.283; dl.line([(vx + vr * math.cos(a_), oy + vr * math.sin(a_)), (vx + (vr + 14) * math.cos(a_), oy + (vr + 14) * math.sin(a_))], fill=(255, 120, 140), width=4)
                dl.ellipse([vx - vr, oy - vr, vx + vr, oy + vr], fill=(220, 90, 120))
            _lensclip(img, c, lr, None, l2, a=q2)
            text(img, (540, c[1] + lr + 40), "whole Solar System ≈ a virus", 36, acc2, w="Black", stroke=4, a=q2)
        return

# ---- scale70: "landmars" — Mars (NASA: radius 3,389.5 km -> 6,779 km wide) is 53% of Earth's width (12,742 km), but its whole surface
# (4π·3,389.5² = 144.4 million km², own calc) is 97% of Earth's dry land (CIA World Factbook: 148.94 of 510.072 million km²; 70.8% water).
# Visual NEW: Earth's surface "peeled" into a 10×10 tile board (1 tile = 5.1 million km², 29 land tiles in continent-like clusters, 71 ocean
# tiles with moving wave lines), land tiles regroup into a 6-wide block beside a Mars block of 28.3 rust tiles (same tile size), and a
# Mars globe that gets "wrapped" by a green sweep (clipped to the disc) up to 100% with a leftover strip. Theme: rust + sea green.
# Modes: hook/tail | width | tiles | mars | cover.
LM_TS, LM_GAP = 60, 7
_lm = {}
def _lm_land():
    if "land" in _lm: return _lm["land"]
    rng = random.Random(70); grid = [[0] * 10 for _ in range(10)]
    seeds = [(2, 2), (3, 6), (6, 3), (7, 7), (1, 8)]; cells = set()
    for s in seeds: cells.add(s)
    while len(cells) < 29:
        c = rng.choice(sorted(cells)); dx, dy = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        n = (c[0] + dx, c[1] + dy)
        if 0 <= n[0] < 10 and 1 <= n[1] < 10: cells.add(n)
    _lm["land"] = cells; return cells
def _lm_tile(img, x, y, kind, a=1.0, t=0.0, s=LM_TS):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    if kind == "sea":
        dl.rounded_rectangle([x, y, x + s, y + s], 8, fill=(28, 90, 160, al))
        for k in range(3):
            yy = y + s * (0.28 + 0.24 * k); ph = t * 2 + k + x * 0.01
            pts = [(x + 6 + i * (s - 12) / 8, yy + 3 * math.sin(ph + i * 0.9)) for i in range(9)]
            dl.line(pts, fill=(120, 190, 255, int(al * 0.55)), width=2)
    elif kind == "land":
        dl.rounded_rectangle([x, y, x + s, y + s], 8, fill=(84, 160, 80, al))
        rg = random.Random(int(x * 7 + y))
        for _ in range(3):
            cx, cy, r = x + rg.uniform(10, s - 10), y + rg.uniform(10, s - 10), rg.uniform(5, 11)
            dl.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 130, 80, int(al * 0.7)))
    else:  # mars
        dl.rounded_rectangle([x, y, x + s, y + s], 8, fill=(196, 92, 58, al))
        rg = random.Random(int(x * 3 + y * 5))
        for _ in range(3):
            cx, cy, r = x + rg.uniform(10, s - 10), y + rg.uniform(10, s - 10), rg.uniform(4, 9)
            dl.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(120, 50, 30, int(al * 0.8)), width=2)
    img.alpha_composite(lay)
def _lm_board_xy(i, j, x0=540 - (10 * LM_TS + 9 * LM_GAP) / 2, y0=430):
    return x0 + i * (LM_TS + LM_GAP), y0 + j * (LM_TS + LM_GAP)
def _lm_block_xy(n, side):
    cols = 5; bw = cols * LM_TS + (cols - 1) * LM_GAP
    x0 = 70 if side == 0 else W - 70 - bw; y0 = 520
    return x0 + (n % cols) * (LM_TS + LM_GAP), y0 + (n // cols) * (LM_TS + LM_GAP)
def _lm_mars(r): return R.planet_sprite(int(r), (196, 92, 58), light=(-0.4, -0.35))
def _lm_bar(img, x0, y, w, h, col, lab, val, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([x0, y, x0 + max(h, w), y + h], h // 2, fill=col + (int(255 * a),)); img.alpha_composite(lay)
    text(img, (x0, y - 30), lab, 32, (235, 238, 248), w="ExtraBold", stroke=3, anchor="lm", a=a)
    text(img, (x0 + max(h, w) - 12, y + h / 2), val, 34, (15, 15, 20), w="Black", anchor="rm", a=a)
def _lm_hook(img, th, t):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    re_ = 250; rm = re_ * 6779 / 12742
    R.paste_c(img, R.earth_sprite(re_, glow=None), 320, 700); R.paste_c(img, _lm_mars(rm), 830, 700 + re_ - rm)
    text(img, (320, 700 + re_ + 45), "EARTH", 40, (150, 200, 255), w="Black", stroke=4)
    text(img, (830, 700 + re_ + 45), "MARS", 40, acc, w="Black", stroke=4)
    text(img, (830, 700 + re_ - 2 * rm - 40), "53% as wide", 34, (255, 255, 255), w="Black", stroke=4)
    _lm_bar(img, 110, 1170, 860, 64, acc2, "All the dry land on Earth", "149 million km²")
    _lm_bar(img, 110, 1330, int(860 * 144.37 / 148.94), 64, acc, "ALL of Mars", "144 million km²")
def landmars_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _lm_hook(img, th, t); return
    if mode == "width":
        q = easeio((t - 0.2) / max(0.6, dur * 0.6)); re_ = 330; rm = re_ * 6779 / 12742; cy = 860
        R.paste_c(img, R.earth_sprite(re_, glow=None), 540 - re_ * 0.62, cy)
        mx = lerp(1300, 540 + re_ * 0.62 + rm * 0.62, q)
        R.paste_c(img, _lm_mars(rm), mx, cy + re_ - rm)
        d = ImageDraw.Draw(img); y = cy + re_ + 60; ex0 = 540 - re_ * 1.62
        for (x0, x1, col, yy, lab) in [(ex0, ex0 + 2 * re_, (150, 200, 255), y, "12,742 km"), (mx - rm, mx + rm, acc, y + 110, "6,779 km")]:
            d.line([(x0, yy), (x1, yy)], fill=col, width=6)
            for xx in (x0, x1): d.line([(xx, yy - 16), (xx, yy + 16)], fill=col, width=6)
            text(img, ((x0 + x1) / 2, yy + 42), lab, 42, col, w="Black", stroke=4)
        text(img, (540, 470), "= 53%", 60, (255, 255, 255), w="Black", stroke=5, a=ease((t - dur * 0.55) / 0.4))
        return
    if mode == "tiles":
        land = _lm_land(); q0 = ease((t - 0.1) / 0.6)
        R.paste_c(img, R.earth_sprite(200, glow=None), 540, 860, max(0, 1 - q0 * 1.6))
        order = sorted([(i, j) for i in range(10) for j in range(10)], key=lambda c: math.hypot(c[0] - 4.5, c[1] - 4.5))
        qs = ease((t - 0.6) / 0.6); dim = ease((t - dur * 0.45) / 0.5)
        for n, (i, j) in enumerate(order):
            qa = min(1, max(0, (t - 0.3 - n * 0.012) / 0.25))
            if qa <= 0: continue
            x, y = _lm_board_xy(i, j); kind = "land" if (i, j) in land else "sea"
            _lm_tile(img, x, y, kind, qa * (1 - 0.7 * dim if kind == "sea" else 1), t)
        ylab = _lm_board_xy(0, 10)[1] + 30
        text(img, (300, ylab + 30), "71 ocean", 50, (120, 190, 255), w="Black", stroke=4, a=qs)
        text(img, (780, ylab + 30), "29 land", 50, acc2, w="Black", stroke=4, a=qs)
        text(img, (540, ylab + 100), "1 tile = 5.1 million km²", 32, (220, 225, 240), w="Bold", stroke=3, a=qs)
        return
    if mode == "mars":
        land = sorted(_lm_land()); q = easeio((t - 0.2) / 1.0)
        for n, (i, j) in enumerate(land):
            sx, sy = _lm_board_xy(i, j); ex, ey = _lm_block_xy(n, 0)
            _lm_tile(img, lerp(sx, ex, q), lerp(sy, ey, q), "land", 1, t)
        nm = 28.3; shown = min(nm, max(0, (t - 1.2) / max(0.6, dur * 0.55)) * nm)
        for n in range(int(math.ceil(shown))):
            x, y = _lm_block_xy(n, 1); fr = min(1, shown - n)
            if fr < 1 and n == 28:  # partial last tile (0.3)
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); _lm_tile(lay, x, y, "mars", 1, t)
                m_ = Image.new("L", img.size, 0); ImageDraw.Draw(m_).rectangle([x, y, x + LM_TS * min(fr, 0.3) / 0.3 * 0.3, y + LM_TS], fill=255)
                lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m_)))); img.alpha_composite(lay)
            else: _lm_tile(img, x, y, "mars", min(1, fr * 3) if n < 28 else 1, t)
        yb = _lm_block_xy(29, 0)[1] + LM_TS + 60; ql = ease((t - 1.0) / 0.4)
        text(img, (70 + 165, yb), "Earth's land", 40, acc2, w="Black", stroke=4, a=ql)
        text(img, (W - 70 - 165, yb), "all of Mars", 40, acc, w="Black", stroke=4, a=ql)
        text(img, (70 + 165, yb + 55), "29.2 tiles", 36, (255, 255, 255), w="Bold", stroke=3, a=ql)
        text(img, (W - 70 - 165, yb + 55), f"{shown:.1f} tiles", 36, (255, 255, 255), w="Bold", stroke=3, a=ql)
        return
    if mode == "cover":
        c = (540, 860); r = 330; q = easeio((t - 0.3) / max(0.6, dur * 0.7))
        R.paste_c(img, _lm_mars(r), *c)
        sweep = 1.0 if q >= 1 else q
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        xe = c[0] - r + 2 * r * sweep
        dl.rectangle([c[0] - r, c[1] - r, xe, c[1] + r], fill=(84, 160, 80, 190))
        rg = random.Random(3)
        for _ in range(60):
            x, y, rr = rg.uniform(c[0] - r, c[0] + r), rg.uniform(c[1] - r, c[1] + r), rg.uniform(8, 30)
            if x < xe: dl.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=(150, 130, 80, 150))
        m_ = Image.new("L", img.size, 0); ImageDraw.Draw(m_).ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=255)
        lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m_)))); img.alpha_composite(lay)
        pct = min(100, q * 103.2)
        text(img, (540, c[1] + r + 70), f"Mars wrapped: {min(100, pct):.0f}%", 52, acc2, w="Black", stroke=5)
        ql = ease((t - dur * 0.78) / 0.4)
        if ql > 0:
            d = ImageDraw.Draw(img); x0, y = 230, c[1] + r + 170
            d.rounded_rectangle([x0, y, x0 + 620, y + 34], 17, fill=mix((5, 7, 15), (84, 160, 80), ql))
            d.rounded_rectangle([x0 + 620 * 0.969, y, x0 + 620, y + 34], 8, fill=mix((5, 7, 15), (255, 255, 255), ql))
            text(img, (540, y + 80), "3% of Earth's land left over", 36, (255, 255, 255), w="Black", stroke=4, a=ql)
        return

# ---- scale71: "seesaw" — every planet's mass (NASA planetary fact sheet, 10^24 kg: Mercury 0.330, Venus 4.87, Earth 5.97, Mars 0.642,
# Jupiter 1,898, Saturn 568, Uranus 86.8, Neptune 102 -> 2,666.6) vs the Sun (NASA Sun fact sheet ~1,988,400): 0.134%; 745.7 sets balance,
# set 746 tips it (own calc). Shares of the planets' mass: Jupiter 71.2%, Saturn 21.3%, Neptune 3.8%, Uranus 3.3%, Earth 0.22%.
# Visual NEW: a playground seesaw drawn by code (plank rotates on a triangular pivot; Sun ball on the left seat, a crate pile on the right),
# a 746-cell grid where the whole Sun is made of "planet sets" and one cell lights up, a stacked mass bar with a clipped lens on the
# rocky-planet sliver, and a crate tower with a set counter that tips the plank at 746. Theme: gold + violet on deep purple.
# Modes: hook/tail | load | grid | share | stack.
SS_P = (540, 1250); SS_L = 470; SS_SETS = 1988400 / 2666.6
SS_PL = [("Mercury", 0.330, (170, 160, 150)), ("Venus", 4.87, (230, 200, 140)), ("Earth", 5.97, (70, 130, 230)), ("Mars", 0.642, (196, 92, 58)),
         ("Jupiter", 1898, (215, 170, 120)), ("Saturn", 568, (226, 196, 140)), ("Uranus", 86.8, (150, 220, 230)), ("Neptune", 102, (80, 120, 230))]
def _ss_ang(sets):
    """degrees; negative = left (Sun) end down"""
    return lerp(-13.0, 13.0, ease((sets - 745.0) / 1.2))
def _ss_end(ang, side):
    a = math.radians(ang); s = -1 if side == 0 else 1
    return SS_P[0] + s * SS_L * math.cos(a), SS_P[1] - 70 + s * SS_L * math.sin(a)
def _ss_draw(img, ang, sun=1.0, pile=0.0, planets=None, a=1.0, label=True):
    d = ImageDraw.Draw(img); px, py = SS_P
    d.polygon([(px, py - 70), (px - 90, py + 90), (px + 90, py + 90)], fill=(120, 90, 200)); d.ellipse([px - 16, py - 86, px + 16, py - 54], fill=(230, 220, 255))
    d.rectangle([0, py + 90, W, py + 104], fill=(60, 50, 90))
    xl, yl = _ss_end(ang, 0); xr, yr = _ss_end(ang, 1)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.line([(xl, yl), (xr, yr)], fill=(255, 200, 70, 255), width=26)
    nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
    for (x, y) in ((xl + (xr - xl) * 0.07, yl + (yr - yl) * 0.07), (xl + (xr - xl) * 0.93, yl + (yr - yl) * 0.93)):
        dl.line([(x - nx * 10, y - ny * 10), (x - nx * 60, y - ny * 60)], fill=(230, 220, 255, 255), width=8)
    img.alpha_composite(lay)
    up = (-nx, -ny)
    if sun > 0:
        rs = 150; cx, cy = xl + (xr - xl) * 0.17 + up[0] * (rs + 14), yl + (yr - yl) * 0.17 + up[1] * (rs + 14)
        R.paste_c(img, R.sun_sprite(rs), cx, cy, sun)
        if label: text(img, (cx, cy), "SUN", 54, (120, 50, 10), w="Black", a=sun)
    if planets:  # list of (name, q) placed on the right seat, illustrative sizes
        sizes = {"Mercury": 14, "Venus": 22, "Earth": 23, "Mars": 17, "Jupiter": 62, "Saturn": 54, "Uranus": 34, "Neptune": 34}
        slots = {"Jupiter": (0.70, 0), "Saturn": (0.83, 0), "Uranus": (0.92, 0), "Neptune": (0.62, 0),
                 "Mercury": (0.73, 1), "Venus": (0.80, 1), "Earth": (0.87, 1), "Mars": (0.66, 1)}
        for nm, q in planets:
            if q <= 0: continue
            f, row = slots[nm]; r = sizes[nm]; col = [c for n_, _, c in SS_PL if n_ == nm][0]
            bx, by = xl + (xr - xl) * f, yl + (yr - yl) * f
            h = r + 13 + (120 if row else 0)
            cx, cy = bx + up[0] * h, by + up[1] * h - (1 - q) * 700
            spr = R.earth_sprite(r, glow=None) if nm == "Earth" else R.planet_sprite(r, col, light=(-0.4, -0.4))
            R.paste_c(img, spr, cx, cy, min(1, q * 2))
    if pile > 0:  # crate tower: 1 crate = 25 sets
        n = int(pile / 25) + (1 if pile % 25 > 0 else 0); cw = 46
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(n):
            col_i, row_i = k % 5, k // 5
            f = 0.62 + col_i * 0.075; bx, by = xl + (xr - xl) * f, yl + (yr - yl) * f
            cx, cy = bx + up[0] * (13 + cw / 2 + row_i * (cw + 3)), by + up[1] * (13 + cw / 2 + row_i * (cw + 3))
            sq = [(cx + dx * math.cos(math.radians(ang)) - dy * math.sin(math.radians(ang)),
                   cy + dx * math.sin(math.radians(ang)) + dy * math.cos(math.radians(ang))) for dx, dy in ((-cw / 2, -cw / 2), (cw / 2, -cw / 2), (cw / 2, cw / 2), (-cw / 2, cw / 2))]
            dl.polygon(sq, fill=(170, 140, 255, 255), outline=(60, 40, 120, 255))
            dl.line([sq[0], sq[2]], fill=(90, 70, 170, 255), width=3)
        img.alpha_composite(lay)
def _ss_hook(img, th, t):
    _ss_draw(img, _ss_ang(746), pile=746)
    text(img, (780, 520), "746 sets of", 46, tuple(th["accent2"]), w="Black", stroke=4)
    text(img, (780, 575), "all 8 planets", 46, tuple(th["accent2"]), w="Black", stroke=4)
    text(img, (780, 630), "1 crate = 25 sets", 28, (220, 225, 240), w="Bold", stroke=3)
def seesaw_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _ss_hook(img, th, t); return
    if mode == "load":
        names = [n for n, _, _ in SS_PL]; span = max(0.8, dur * 0.62)
        pl = [(n, ease((t - 0.4 - i * span / 8) / 0.5)) for i, n in enumerate(names)]
        wob = 0.6 * math.sin(t * 9) * math.exp(-((t - 0.4 - span) % 99) * 3) if t > 0.4 + span else 0
        _ss_draw(img, _ss_ang(0) + wob, planets=pl)
        cur = [n for n, q in pl if q > 0.05]
        if cur: text(img, (780, 560), cur[-1], 54, acc2, w="Black", stroke=5)
        text(img, (540, 470), "nothing moves", 44, (255, 255, 255), w="Black", stroke=4, a=ease((t - 0.6 - span) / 0.4))
        return
    if mode == "grid":
        cols, n = 28, 746; s = 30; x0 = 540 - cols * s / 2; y0 = 420
        q = ease((t - 0.2) / 0.6); hl = ease((t - dur * 0.4) / 0.4)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for i in range(n):
            x, y = x0 + (i % cols) * s, y0 + (i // cols) * s
            rr = math.hypot((i % cols) - 13.5, (i // cols) - 13.3) / 19
            col = mix((255, 250, 220), (255, 140, 40), min(1, rr))
            dl.rounded_rectangle([x + 2, y + 2, x + s - 2, y + s - 2], 5, fill=col + (int(255 * q),))
        img.alpha_composite(lay)
        if hl > 0:
            i = 745; x, y = x0 + (i % cols) * s, y0 + (i // cols) * s
            d = ImageDraw.Draw(img); d.rounded_rectangle([x + 2, y + 2, x + s - 2, y + s - 2], 5, fill=mix((255, 140, 40), acc2, hl))
            rr = 26 + 5 * math.sin(t * 6); d.ellipse([x + s / 2 - rr, y + s / 2 - rr, x + s / 2 + rr, y + s / 2 + rr], outline=acc2, width=5)
            text(img, (540, y0 + 27 * s + 70), "1 square = all 8 planets", 42, acc2, w="Black", stroke=4, a=hl)
            text(img, (540, y0 + 27 * s + 130), "the Sun = 746 squares", 42, (255, 220, 150), w="Black", stroke=4, a=hl)
        return
    if mode == "share":
        x0, x1, y = 90, 990, 760; tot = sum(m_ for _, m_, _ in SS_PL); q = easeio((t - 0.2) / max(0.6, dur * 0.5))
        order = ["Jupiter", "Saturn", "Neptune", "Uranus", "Earth", "Venus", "Mars", "Mercury"]
        d = ImageDraw.Draw(img); x = x0
        for nm in order:
            m_ = [mm for n_, mm, _ in SS_PL if n_ == nm][0]; col = [c for n_, _, c in SS_PL if n_ == nm][0]
            w_ = (x1 - x0) * m_ / tot * q
            if w_ > 0.3: d.rectangle([x, y, x + w_, y + 120], fill=col)
            if nm in ("Jupiter", "Saturn") and w_ > 120:
                text(img, (x + w_ / 2, y + 60), f"{nm} {m_ / tot * 100:.0f}%", 36, (25, 20, 30), w="Black")
            x += w_
        d.rectangle([x0 - 4, y - 4, x1 + 4, y + 124], outline=(255, 255, 255), width=3)
        ql = ease((t - dur * 0.55) / 0.4)
        if ql > 0:
            src = (x1 - 3, y + 60); c, lr = (680, 1170), 210
            def l1(lay):
                dl = ImageDraw.Draw(lay); k = 1.3 * 2 * lr / ((x1 - x0) * 0.0045)  # zoom on the last 0.45% of the bar
                xx = 30
                for nm in ("Earth", "Venus", "Mars", "Mercury"):
                    m_ = [mm for n_, mm, _ in SS_PL if n_ == nm][0]; col = [cc for n_, _, cc in SS_PL if n_ == nm][0]
                    w_ = m_ / tot * (x1 - x0) * k / 1.3 * 0.62
                    dl.rectangle([xx, lr - 50, xx + w_, lr + 50], fill=col + (255,)); xx += w_
                ImageDraw.Draw(lay)
            _lensclip(img, c, lr, src, l1, a=ql)
            text(img, (c[0], c[1] - lr - 40), "Earth + Venus + Mars + Mercury", 32, (255, 255, 255), w="Black", stroke=4, a=ql)
            text(img, (c[0], c[1] + lr + 40), "Earth = 0.22% of the planets", 38, (150, 200, 255), w="Black", stroke=4, a=ql)
        return
    if mode == "stack":
        span = max(1.0, dur * 0.78); u = max(0.0, min(1.0, (t - 0.2) / span))
        sets = 1 + 745 * (u ** 1.6)
        sets = min(746, sets)
        _ss_draw(img, _ss_ang(sets), pile=sets)
        text(img, (780, 470), f"set #{int(sets):,}", 64, acc2, w="Black", stroke=5)
        text(img, (780, 535), "1 crate = 25 sets", 28, (220, 225, 240), w="Bold", stroke=3)
        if sets >= 746: text(img, (540, 640), "IT TIPS", 70, acc, w="Black", stroke=5)
        return

# ---- scale72: "jetloop" — a jet cruising nonstop at 900 km/h (typical airliner cruise, ~Mach 0.85) flying once around the equator of
# the Moon (radius 1,737.4 km -> 10,916 km, 12.1 h), Earth (equatorial 6,378.1 km -> 40,075 km, 44.5 h), Jupiter (71,492 km -> 449,197 km,
# 20.8 days) and the Sun (IAU nominal 695,700 km -> 4,371,000 km, 202.4 days = leave Jan 1, land Jul 22); just reaching the Sun
# (1 AU = 149.6 million km) takes 19.0 years (all own calc). Visual NEW: a flight-tracker board (departure-board panel with route,
# distance and a ticking flight clock) + a rotated jet flying a dashed great-circle route around each body; the flown part of the route
# turns solid. Sun = hard-edged disc (no glow, see learnings 17/12). Modes: hook/tail | moon | earth | jupiter | sun (zoom-out from
# Jupiter to the Sun + calendar strip Jan 1 -> Jul 22) | far (Earth -> Sun line, year counter 0 -> 19). Theme: runway orange + sky cyan.
JL_V = 900.0
JL_C = (540, 800)
_jl = {}
def _jl_plane(img, x, y, ang, sc=1.0, a=1.0, col=(245, 246, 250)):
    """jet seen from above; ang = heading in radians (screen coords)"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda pts: [(x + (px * ca - py * sa) * sc, y + (px * sa + py * ca) * sc) for px, py in pts]
    dl.polygon(P([(-30, -3.5), (26, -4), (36, 0), (26, 4), (-30, 3.5)]), fill=col + (al,))
    dl.polygon(P([(4, -3), (-10, -30), (-3, -30), (14, -3)]), fill=col + (al,))
    dl.polygon(P([(4, 3), (-10, 30), (-3, 30), (14, 3)]), fill=col + (al,))
    dl.polygon(P([(-24, -3), (-34, -13), (-29, -13), (-20, -3)]), fill=col + (al,))
    dl.polygon(P([(-24, 3), (-34, 13), (-29, 13), (-20, 3)]), fill=col + (al,))
    img.alpha_composite(lay)
def _jl_route(img, c, r, frac, col, a=1.0, start=-math.pi / 2, sc=1.0):
    """dashed circle around a body; flown part (frac of a lap, clockwise from the top) drawn solid; jet at the head"""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    n = 120
    for k in range(n):
        a0 = start + 2 * math.pi * k / n; a1 = start + 2 * math.pi * (k + 0.5) / n
        dl.line([(c[0] + r * math.cos(a0), c[1] + r * math.sin(a0)), (c[0] + r * math.cos(a1), c[1] + r * math.sin(a1))],
                fill=(220, 230, 245, int(150 * a)), width=4)
    if frac > 0:
        m = max(2, int(240 * min(frac, 1)))
        pts = [(c[0] + r * math.cos(start + 2 * math.pi * frac * k / m), c[1] + r * math.sin(start + 2 * math.pi * frac * k / m)) for k in range(m + 1)]
        dl.line(pts, fill=col + (int(255 * a),), width=7, joint="curve")
    img.alpha_composite(lay)
    ang = start + 2 * math.pi * min(frac, 1)
    _jl_plane(img, c[0] + r * math.cos(ang), c[1] + r * math.sin(ang), ang + math.pi / 2, sc, a)
def _jl_fmt(h):
    if h < 48: return f"{int(h)} h {int((h % 1) * 60):02d} min"
    return f"{int(h // 24)} days {int(h % 24)} h"
def _jl_board(img, th, route, dist, hours, done=True, y0=1225, a=1.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([70, y0, W - 70, y0 + 250], 22, fill=(12, 14, 20, int(235 * a)), outline=acc + (int(200 * a),), width=4)
    for k in range(3): dl.line([(100, y0 + 83 + 80 * k), (W - 100, y0 + 83 + 80 * k)], fill=(60, 66, 80, int(200 * a)), width=2) if k < 2 else None
    img.alpha_composite(lay)
    for k, (lab, val, col) in enumerate([("ROUTE", route, (255, 255, 255)), ("DISTANCE", dist, acc2), ("FLIGHT TIME", _jl_fmt(hours), acc)]):
        y = y0 + 45 + 80 * k
        text(img, (110, y), lab, 30, (150, 160, 180), w="Bold", anchor="lm", a=a)
        text(img, (W - 110, y), val, 44 if k < 2 else 50, col, w="Black", anchor="rm", a=a)
    text(img, (W / 2, y0 + 285), "jet cruising nonstop at 900 km/h · plane not to scale", 26, (170, 178, 195), w="Bold", stroke=2, a=a)
def _jl_hook(img, th, t):
    c = (540, 745); r = 380
    _fs_sundisc(img, c[0], c[1], r)
    frac = 0.37 + 0.004 * t
    _jl_route(img, c, r + 26, frac, tuple(th["accent2"]), sc=1.5)
    re_ = r / 109.1; ex, ey = c[0] + r + 70, c[1] + r - 60
    R.paste_c(img, R.earth_sprite(max(3, int(re_ + 0.5)), glow=None), ex, ey)
    d = ImageDraw.Draw(img); d.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], outline=(150, 200, 255), width=3)
    text(img, (ex - 10, ey + 42), "Earth", 30, (150, 200, 255), w="Black", stroke=3)
    _jl_board(img, th, "AROUND THE SUN", "4,371,000 km", 4857.0)
def jetloop_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _jl_hook(img, th, t); return
    if mode in ("moon", "earth", "jupiter"):
        r = {"moon": 300, "earth": 310, "jupiter": 330}[mode]; c = JL_C
        circ = {"moon": 10916, "earth": 40075, "jupiter": 449197}[mode]
        if mode == "moon": R.paste_c(img, R.moon19(r), *c)
        elif mode == "earth": R.paste_c(img, R.earth_sprite(r, glow=None), *c)
        else:
            R.paste_c(img, R.jup10(r), *c)
            re_ = r * 6378.1 / 71492; ex, ey = c[0] + r + 30, c[1] + r - 10
            R.paste_c(img, R.earth_sprite(int(re_), glow=None), ex, ey)
            text(img, (ex, ey + re_ + 30), "Earth", 30, (150, 200, 255), w="Black", stroke=3)
        q = easeio((t - 0.3) / max(0.8, dur * 0.75))
        _jl_route(img, c, r + 40, q, acc2, sc=1.4)
        _jl_board(img, th, {"moon": "AROUND THE MOON", "earth": "AROUND EARTH", "jupiter": "AROUND JUPITER"}[mode], f"{circ:,} km", q * circ / JL_V)
        return
    if mode == "sun":
        z = easeio((t - 0.2) / 1.5); c = (540, 765); rs1 = 330.0; rj1 = rs1 * 71492 / 695700
        rj = 330 * (rj1 / 330) ** z; rs = rj * 695700 / 71492
        jx = lerp(c[0], c[0] + rs1 + rj1 + 24, z); jy = c[1]
        sx = jx - rs - rj - 24
        if rs > 700:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([sx - rs, jy - rs, sx + rs, jy + rs], fill=(255, 196, 92, 255)); img.alpha_composite(lay)
        else:
            if "s380" not in _jl: _jl["s380"] = Image.new("RGBA", (800, 800), (0, 0, 0, 0)); _fs_sundisc(_jl["s380"], 400, 400, 380)
            R.paste_c(img, _jl["s380"].resize((int(800 * rs / 380), int(800 * rs / 380)), Image.BILINEAR), sx, jy)
        R.paste_c(img, R.jup10(max(3, int(rj))), jx, jy)
        text(img, (jx, jy + rj + 30), "Jupiter", 30, (230, 200, 160), w="Black", stroke=3)
        q = easeio((t - 1.8) / max(0.8, dur * 0.68))
        if z >= 1: _jl_route(img, c, rs1 + 26, q, acc2, sc=1.4)
        hours = q * 4371212 / JL_V
        _jl_board(img, th, "AROUND THE SUN", "4,371,000 km", hours, a=ease((t - 1.2) / 0.4))
        # calendar strip: Jan 1 -> Jul 22
        y = 1158; x0, x1 = 110, W - 110; ql = ease((t - 1.4) / 0.4)
        if ql > 0:
            d = ImageDraw.Draw(img); d.rounded_rectangle([x0, y - 14, x1, y + 14], 14, fill=mix((5, 7, 15), (50, 56, 70), ql))
            xd = x0 + (x1 - x0) * min(1, hours / 24 / 365)
            d.rounded_rectangle([x0, y - 14, max(x0 + 28, xd), y + 14], 14, fill=mix((5, 7, 15), acc, ql))
            for k, mth in enumerate("JFMAMJJASOND"):
                text(img, (x0 + (x1 - x0) * (k + 0.5) / 12, y + 36), mth, 22, (200, 205, 220), w="Bold", a=ql)
            if q >= 1: text(img, (x1 - 10, y - 40), "lands Jul 22", 30, acc, w="Black", stroke=3, anchor="rm")
            text(img, (x0 + 10, y - 40), "takes off Jan 1", 28, (220, 225, 240), w="Black", stroke=3, anchor="lm", a=ql)
        return
    if mode == "far":
        e = (250, 470); s = (720, 1060); rs = 150
        _fs_sundisc(img, s[0], s[1], rs)
        R.paste_c(img, R.earth_sprite(40, glow=None), *e)
        text(img, (e[0], e[1] - 70), "EARTH", 36, (150, 200, 255), w="Black", stroke=4)
        q = easeio((t - 0.3) / max(0.8, dur * 0.72))
        ang = math.atan2(s[1] - e[1], s[0] - e[0]); L = math.hypot(s[0] - e[0], s[1] - e[1]) - rs - 50
        d = ImageDraw.Draw(img)
        for k in range(30):
            f0, f1 = k / 30, (k + 0.5) / 30
            d.line([(e[0] + (50 + L * f0) * math.cos(ang), e[1] + (50 + L * f0) * math.sin(ang)), (e[0] + (50 + L * f1) * math.cos(ang), e[1] + (50 + L * f1) * math.sin(ang))], fill=(200, 210, 230), width=4)
        px, py = e[0] + (50 + L * q) * math.cos(ang), e[1] + (50 + L * q) * math.sin(ang)
        d.line([(e[0] + 50 * math.cos(ang), e[1] + 50 * math.sin(ang)), (px, py)], fill=acc2, width=7)
        _jl_plane(img, px, py, ang, 1.5)
        yrs = q * 149.6e6 / JL_V / 24 / 365.25
        text(img, (W / 2 + 160, 560), f"{yrs:.1f} years", 76, acc, w="Black", stroke=5)
        text(img, (W / 2 + 160, 640), "just to get there", 40, (255, 255, 255), w="Black", stroke=4)
        text(img, (W / 2, 1300), "149.6 million km at 900 km/h", 40, acc2, w="Black", stroke=4)
        return

# ---- scale73: "gridiron" — the ISS (NASA: 109 m / 356 ft end to end, "one yard shy of a football field including the end zones",
# 120 yd = 109.7 m × 48.8 m; ~5 miles per second, 16 orbits and sunrises a day, ~90 min orbit, ~400 km up) at ONE scale on an American
# football field seen from above (9.1 px per metre). Own calc: circular orbit at ~420 km = 7.66 km/s, 92.8 min; 109 m / 7,660 m/s =
# 0.0142 s ≈ 1/70 s; New York -> Los Angeles ~3,940 km = 8.6 min; 400 km straight up at 100 km/h = 4 h.
# Visual NEW: field drawn by code (stripes, yard lines, hash marks, end zones), simplified ISS top view (truss, 8 array wings, radiators,
# module stack) to scale; slow-motion stopwatch pass; US map ground track (us_poly6) with a timer; vertical "drive up" column with a car;
# Earth with the orbit, a day/night terminator and a sunrise counter. Theme: turf green + gold on deep green-black.
# Modes: hook/tail | drop | speed | map | up | orbit.
GI_C = (540, 840); GI_PXM = 9.1
def _gi_field(img, c=GI_C, s=GI_PXM, a=1.0):
    L, Wd = 109.73 * s, 48.77 * s; x0, x1 = c[0] - Wd / 2, c[0] + Wd / 2; y0, y1 = c[1] - L / 2, c[1] + L / 2
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    dl.rectangle([x0 - 26, y0 - 26, x1 + 26, y1 + 26], fill=(30, 90, 40, al))
    yd = s * 0.9144
    for k in range(24):
        dl.rectangle([x0, y0 + k * 5 * yd, x1, y0 + (k + 1) * 5 * yd], fill=((52, 130, 60) if k % 2 else (46, 120, 54)) + (al,))
    for yy, col in ((y0, (150, 40, 40)), (y1 - 10 * yd, (40, 60, 150))):
        dl.rectangle([x0, yy, x1, yy + 10 * yd], fill=col + (al,))
    for k in range(0, 21):
        yy = y0 + (10 + k * 5) * yd; dl.line([(x0, yy), (x1, yy)], fill=(245, 245, 245, al), width=3)
    for k in range(10, 111):
        yy = y0 + k * yd
        for xx in (x0, x0 + (Wd / 2 - 3.08 * s), x0 + (Wd / 2 + 3.08 * s) - 8, x1 - 8): dl.line([(xx, yy), (xx + 8, yy)], fill=(235, 235, 235, int(al * 0.8)), width=2)
    dl.rectangle([x0, y0, x1, y1], outline=(250, 250, 250, al), width=5)
    img.alpha_composite(lay)
    for k, n in enumerate([10, 20, 30, 40, 50, 40, 30, 20, 10]):
        yy = y0 + (20 + k * 10) * yd
        text(img, (x0 + 34, yy), str(n), 24, (245, 245, 245), w="Black", a=a * 0.9)
        text(img, (x1 - 34, yy), str(n), 24, (245, 245, 245), w="Black", a=a * 0.9)
    return x0, x1, y0, y1
def _gi_iss(img, cx, cy, s=GI_PXM, a=1.0, blur=0.0):
    """simplified ISS top view, truss vertical: truss 109 m, 8 wings 35 × 12 m, module stack ~73 m across"""
    pad = int(60 * s); sz = int(130 * s) + 2 * pad
    lay = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); c = sz / 2; al = 255
    dl.rectangle([c - 1.6 * s, c - 54.5 * s, c + 1.6 * s, c + 54.5 * s], fill=(200, 200, 205, al))
    for k in range(-27, 28): dl.line([(c - 1.6 * s, c + k * 2 * s), (c + 1.6 * s, c + (k + 1) * 2 * s)], fill=(120, 120, 130, al), width=1)
    for sy in (-1, 1):
        for off in (40.0, 52.0):
            yy = c + sy * off * s
            for sx in (-1, 1):
                xa, xb = c + sx * 2.5 * s, c + sx * 37.5 * s
                dl.rectangle([min(xa, xb), yy - 5.6 * s, max(xa, xb), yy + 5.6 * s], fill=(190, 140, 60, al))
                for g in range(1, 7):
                    xg = xa + (xb - xa) * g / 7; dl.line([(xg, yy - 5.6 * s), (xg, yy + 5.6 * s)], fill=(110, 80, 40, al), width=max(1, int(s * 0.3)))
                dl.line([(xa, yy), (xb, yy)], fill=(230, 220, 200, al), width=max(1, int(s * 0.35)))
    for sy in (-1, 1):  # radiators
        dl.rectangle([c - 9 * s, c + sy * 18 * s - 2 * s, c + 9 * s, c + sy * 18 * s + 2 * s], fill=(235, 235, 240, al))
    dl.rounded_rectangle([c - 36 * s, c - 2.1 * s, c + 36 * s, c + 2.1 * s], int(2 * s), fill=(225, 225, 230, al))  # module stack
    for xm in (-28, -18, 14, 24): dl.rounded_rectangle([c + (xm - 1.5) * s, c - 7 * s, c + (xm + 1.5) * s, c + 7 * s], int(s), fill=(215, 215, 222, al))
    dl.rectangle([c - 30 * s, c - 9 * s, c - 25 * s, c + 9 * s], fill=(40, 60, 140, al))
    if blur > 0: lay = lay.filter(ImageFilter.BoxBlur(blur))
    R.paste_c(img, lay, cx, cy, a * 0.93)
def _gi_brk(img, x, y0, y1, col, lab, side=1, a=1.0):
    d = ImageDraw.Draw(img); cc = mix((5, 7, 15), col, a)
    d.line([(x, y0), (x, y1)], fill=cc, width=5)
    for yy in (y0, y1): d.line([(x - 14, yy), (x + 14, yy)], fill=cc, width=5)
    text(img, (x + side * 18, (y0 + y1) / 2), lab, 34, col, w="Black", stroke=4, anchor="lm" if side > 0 else "rm", a=a)
def _gi_hook(img, th, t, iss_a=1.0):
    x0, x1, y0, y1 = _gi_field(img)
    _gi_iss(img, GI_C[0], GI_C[1] + 0.35 * GI_PXM, a=iss_a)
    _gi_brk(img, x1 + 175, y0, y1, (255, 255, 255), "field", 1)
    text(img, (x1 + 193, (y0 + y1) / 2 + 42), "109.7 m", 30, (230, 235, 245), w="Bold", stroke=3, anchor="lm")
    _gi_brk(img, x0 - 175, GI_C[1] + 0.35 * GI_PXM - 54.5 * GI_PXM, GI_C[1] + 0.35 * GI_PXM + 54.5 * GI_PXM, tuple(th["accent"]), "ISS", -1, a=iss_a)
    text(img, (x0 - 193, (y0 + y1) / 2 + 42), "109 m", 30, tuple(th["accent"]), w="Bold", stroke=3, anchor="rm", a=iss_a)
def gridiron_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _gi_hook(img, th, t); return
    if mode == "drop":
        q = easeio((t - 0.2) / 1.1)
        x0, x1, y0, y1 = _gi_field(img)
        sc = GI_PXM * lerp(2.6, 1.0, q)
        _gi_iss(img, GI_C[0], GI_C[1] + 0.35 * GI_PXM, s=sc, a=min(1, 0.4 + q))
        ql = ease((t - 1.4) / 0.4)
        _gi_brk(img, x1 + 175, y0, y1, (255, 255, 255), "120 yd", 1, a=ql)
        _gi_brk(img, x0 - 175, GI_C[1] + 0.35 * GI_PXM - 54.5 * GI_PXM, GI_C[1] + 0.35 * GI_PXM + 54.5 * GI_PXM, acc, "356 ft", -1, a=ql)
        text(img, (540, y1 + 75), "1 yard shorter, wider than the field", 38, acc2, w="Black", stroke=4, a=ease((t - dur * 0.55) / 0.4))
        return
    if mode == "speed":
        x0, x1, y0, y1 = _gi_field(img)
        span = max(1.0, dur * 0.7); u = max(0.0, min(1.0, (t - 0.4) / span))
        L = 109 * GI_PXM; yc = lerp(y1 + L / 2, y0 + L / 2, u)
        tmp = Image.new("RGBA", img.size, (0, 0, 0, 0)); _gi_iss(tmp, GI_C[0], yc, blur=6 if 0 < u < 1 else 0)
        mk = Image.new("L", img.size, 0); ImageDraw.Draw(mk).rectangle([0, y0 - 30, W, y1 + 30], fill=255)
        tmp.putalpha(Image.fromarray(np.minimum(np.asarray(tmp.getchannel("A")), np.asarray(mk)))); img.alpha_composite(tmp)
        d = ImageDraw.Draw(img); d.line([(x0 - 40, yc - L / 2), (x0 - 10, yc - L / 2)], fill=acc, width=6)
        text(img, (x0 - 50, yc - L / 2), "nose", 28, acc, w="Black", stroke=3, anchor="rm")
        ms = u * 109.73 / 7660 * 1000
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([250, 1250, 830, 1450], 24, fill=(8, 10, 16, 230), outline=acc + (200,), width=4); img.alpha_composite(lay)
        text(img, (540, 1320), f"0.{int(ms):03d} s", 92, acc, w="Black")
        text(img, (540, 1405), "≈ 1/70 of a second" if u >= 1 else "stopwatch · slow motion", 34 if u >= 1 else 28, (255, 255, 255) if u >= 1 else (200, 205, 220), w="Black" if u >= 1 else "Bold")
        return
    if mode == "map":
        kpx = 900 / 4500.0; pts = us_poly6(540, 840, kpx)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.polygon(pts, fill=(46, 120, 54, 120)); dl.line(pts + [pts[0]], fill=(150, 230, 160, 255), width=4, joint="curve"); img.alpha_composite(lay)
        def ll(lo, la):
            c = math.cos(math.radians(39)); P = [(x * c * 111.32, y * 110.57) for x, y in US6]
            mx = (min(p[0] for p in P) + max(p[0] for p in P)) / 2; my = (min(p[1] for p in P) + max(p[1] for p in P)) / 2
            f = US_KM6 / (max(p[0] for p in P) - min(p[0] for p in P))
            return (540 + (lo * c * 111.32 - mx) * f * kpx, 840 - (la * 110.57 - my) * f * kpx)
        ny, la_ = ll(-74.0, 40.7), ll(-118.2, 34.05)
        d = ImageDraw.Draw(img)
        for p, nm in ((ny, "New York"), (la_, "Los Angeles")):
            d.ellipse([p[0] - 10, p[1] - 10, p[0] + 10, p[1] + 10], fill=(255, 255, 255))
            text(img, (p[0], p[1] - 40), nm, 32, (255, 255, 255), w="Black", stroke=4)
        q = easeio((t - 0.3) / max(0.8, dur * 0.7)); px, py = lerp(ny[0], la_[0], q), lerp(ny[1], la_[1], q)
        d.line([ny, (px, py)], fill=acc, width=7)
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=acc); rr = 26 + 4 * math.sin(t * 8)
        d.ellipse([px - rr, py - rr, px + rr, py + rr], outline=acc, width=4)
        text(img, (px, py + 50), "ISS", 32, acc, w="Black", stroke=4)
        secs = q * 3940 / 7.66
        text(img, (540, 1250), f"{int(secs // 60)} min {int(secs % 60):02d} s", 90, acc, w="Black", stroke=5)
        text(img, (540, 1335), "about 3,940 km", 36, (230, 235, 245), w="Bold", stroke=3)
        return
    if mode == "up":
        gy, ty = 1380, 420; d = ImageDraw.Draw(img)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(60):
            yy = lerp(gy, ty, k / 60); dl.rectangle([0, yy - (gy - ty) / 60, W, yy], fill=(40, 90, 170, int(120 * (1 - k / 60) ** 2)))
        dl.rectangle([0, gy, W, H], fill=(30, 70, 36, 255)); img.alpha_composite(lay)
        x = 400; d.line([(x, gy), (x, ty)], fill=(220, 225, 240), width=4)
        for km in range(0, 401, 100):
            yy = lerp(gy, ty, km / 400); d.line([(x - 18, yy), (x + 18, yy)], fill=(220, 225, 240), width=4)
            text(img, (x - 34, yy), f"{km} km", 30, (220, 225, 240), w="Bold", stroke=3, anchor="rm")
        _gi_iss(img, x + 210, ty, s=1.6)
        text(img, (x + 210, ty + 110), "space station", 32, acc, w="Black", stroke=4)
        q = easeio((t - 0.3) / max(0.8, dur * 0.72)); cy = lerp(gy - 22, ty, q)
        d.rounded_rectangle([x - 32, cy - 22, x + 32, cy + 22], 10, fill=acc)
        d.rectangle([x - 18, cy - 14, x + 18, cy - 2], fill=(40, 50, 70))
        for wx in (-20, 20): d.ellipse([x + wx - 9, cy + 12, x + wx + 9, cy + 30], fill=(20, 20, 24))
        hrs = q * 4.0
        text(img, (W - 220, gy - 140), f"{int(hrs)} h {int((hrs % 1) * 60):02d}", 80, acc2, w="Black", stroke=5)
        text(img, (W - 220, gy - 70), "at 100 km/h", 34, (255, 255, 255), w="Black", stroke=4)
        return
    if mode == "orbit":
        c = (540, 860); r = 300; R.paste_c(img, R.earth_sprite(r, glow=None), *c)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.pieslice([c[0] - r, c[1] - r, c[0] + r, c[1] + r], 90, 270, fill=(0, 0, 10, 150)); img.alpha_composite(lay)
        ro = r * (6371 + 420) / 6371; d = ImageDraw.Draw(img); d.ellipse([c[0] - ro, c[1] - ro, c[0] + ro, c[1] + ro], outline=(220, 225, 240), width=3)
        span = max(1.0, dur * 0.8); u = max(0.0, min(1.0, (t - 0.3) / span))
        laps = u * 16; ang = -math.pi / 2 + 2 * math.pi * laps
        ix, iy = c[0] + ro * math.cos(ang), c[1] + ro * math.sin(ang)
        d.ellipse([ix - 14, iy - 14, ix + 14, iy + 14], fill=acc)
        n = int(laps + 0.5) if laps > 0.5 else 0
        text(img, (540, 1290), f"sunrise #{min(16, max(1, int(laps + 0.75)))}", 76, acc, w="Black", stroke=5)
        hrs = u * 24
        text(img, (540, 1370), f"{int(hrs):02d}:{int((hrs % 1) * 60):02d} of one day · 1 lap ≈ 90 min", 34, (230, 235, 245), w="Bold", stroke=3)
        return

# ---- scale74: "phobos" — Mars's moon Phobos (NASA: 27 × 22 × 18 km; orbits ~6,000 km above the surface; three times a day; moving
# inward 1.8 m per century; crash or ring in ~50 million years) laid over Manhattan (13.4 mi = 21.6 km long, 2.3 mi = 3.7 km wide) at ONE
# scale (36 px per km). Manhattan = hand-simplified outline in lon/lat, rotated so the island axis is vertical (the street grid is aligned
# with the island), Central Park from its 4 corner coordinates, city lights sampled inside the mask. Phobos = procedural potato sprite
# (numpy: wobbly ellipse edge, fbm albedo, bowl craters with lit rims, Stickney 9.7 km near one end, faint grooves), rendered once big
# and resized. Modes: hook/tail | drop | ends | close (Mars + orbit to scale + altitude bars Phobos 6,000 vs Moon 376,300 km) | laps
# (24 h clock, 3 laps while a marker on Mars turns once) | fall (person = 1.8 m drop per century, year counter) | ring (tilted view:
# orbit spirals in and shatters into a ring, +50 million years). Theme: rust orange + steel blue.
MH_LL = [(-74.0170, 40.7003), (-74.0190, 40.7065), (-74.0160, 40.7160), (-74.0135, 40.7270), (-74.0110, 40.7400), (-74.0090, 40.7520),
         (-74.0010, 40.7620), (-73.9930, 40.7730), (-73.9870, 40.7820), (-73.9770, 40.7970), (-73.9650, 40.8130), (-73.9560, 40.8270),
         (-73.9480, 40.8420), (-73.9410, 40.8560), (-73.9330, 40.8680), (-73.9260, 40.8775), (-73.9150, 40.8760), (-73.9110, 40.8730),
         (-73.9200, 40.8620), (-73.9300, 40.8480), (-73.9340, 40.8350), (-73.9345, 40.8200), (-73.9330, 40.8090), (-73.9290, 40.8000),
         (-73.9330, 40.7940), (-73.9420, 40.7820), (-73.9440, 40.7750), (-73.9600, 40.7580), (-73.9680, 40.7470), (-73.9720, 40.7350),
         (-73.9740, 40.7270), (-73.9770, 40.7200), (-73.9780, 40.7110), (-73.9900, 40.7080), (-73.9990, 40.7070), (-74.0060, 40.7040),
         (-74.0110, 40.7010)]
MH_PARK = [(-73.9730, 40.7644), (-73.9819, 40.7681), (-73.9580, 40.8006), (-73.9494, 40.7968)]
MH_LEN_KM = 21.6; PB_KPX = 36.0; PB_C = (540, 940)
def _mh_xy():
    c = math.cos(math.radians(40.78))
    P = [(lo * c * 111.32, la * 110.57) for lo, la in MH_LL]; Q = [(lo * c * 111.32, la * 110.57) for lo, la in MH_PARK]
    s, n = P[0], P[15]; ang = math.atan2(n[1] - s[1], n[0] - s[0]); rot = math.pi / 2 - ang
    def rt(p): x, y = p[0] - s[0], p[1] - s[1]; return (x * math.cos(rot) - y * math.sin(rot), x * math.sin(rot) + y * math.cos(rot))
    P = [rt(p) for p in P]; Q = [rt(p) for p in Q]
    ys = [p[1] for p in P]; f = MH_LEN_KM / (max(ys) - min(ys)); xm = (min(p[0] for p in P) + max(p[0] for p in P)) / 2; ym = (max(ys) + min(ys)) / 2
    return [((x - xm) * f, (y - ym) * f) for x, y in P], [((x - xm) * f, (y - ym) * f) for x, y in Q]
MH_KM, MH_PARK_KM = _mh_xy()
def _mh_pts(cx, cy, k, poly=None): return [(cx + x * k, cy - y * k) for x, y in (poly or MH_KM)]
_pb_c = {}
def _mh_city(cx, cy, k):
    key = ("city", cx, cy, k)
    if key in _pb_c: return _pb_c[key]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); pts = _mh_pts(cx, cy, k)
    dl.polygon(pts, fill=(38, 42, 58, 255))
    mk = Image.new("L", (W, H), 0); ImageDraw.Draw(mk).polygon(pts, fill=255); M = np.asarray(mk) > 0
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
    for xk in np.arange(-2.5, 2.6, 0.27): dg.line([(cx + xk * k, 0), (cx + xk * k, H)], fill=(90, 92, 110, 150), width=1)
    for yk in np.arange(-11, 11, 0.4): dg.line([(0, cy - yk * k), (W, cy - yk * k)], fill=(90, 92, 110, 110), width=1)
    rng = np.random.default_rng(74); ys, xs = np.nonzero(M); idx = rng.choice(len(xs), min(len(xs), 2600), replace=False)
    for i in idx:
        c = (255, 214, 140) if rng.random() < 0.75 else (190, 220, 255)
        dg.point((int(xs[i]), int(ys[i])), fill=c + (int(rng.uniform(120, 255)),))
    gm = np.asarray(g).copy(); gm[..., 3] = np.where(M, gm[..., 3], 0); lay.alpha_composite(Image.fromarray(gm, "RGBA"))
    ImageDraw.Draw(lay).polygon(_mh_pts(cx, cy, k, MH_PARK_KM), fill=(40, 96, 52, 255))
    _pb_c[key] = lay
    return lay
def _mh_draw(img, cx, cy, k, a=1.0, outline=None):
    R.paste_c(img, _mh_city(cx, cy, k), W / 2, H / 2, a)
    if outline:
        d = ImageDraw.Draw(img); pts = _mh_pts(cx, cy, k); d.line(pts + [pts[0]], fill=outline, width=4, joint="curve")
def _water74(img, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([40, 350, W - 40, 1530], 30, fill=(10, 26, 46, int(235 * a)), outline=(60, 110, 160, int(120 * a)), width=3)
    img.alpha_composite(lay)
def _fbm74(h, w, seed, oct=5, base=4):
    r2 = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32)
    for k in range(oct):
        n = base * 2 ** k
        lo = Image.fromarray((r2.random((n, n)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += (np.asarray(lo, np.float32) / 255 - 0.5) / (1.7 ** k)
    return acc
def _pb_master():
    if "m" in _pb_c: return _pb_c["m"]
    a = 600.0; b = a * 22 / 27; pad = 50; Wd = int(2 * b) + 2 * pad; Ht = int(2 * a) + 2 * pad
    yy, xx = np.mgrid[0:Ht, 0:Wd].astype(np.float32); nx, ny = (xx - Wd / 2) / b, (yy - Ht / 2) / a
    th_ = np.arctan2(ny, nx); rr = np.sqrt(nx ** 2 + ny ** 2)
    edge = 1 + 0.045 * np.sin(3 * th_ + 0.7) + 0.03 * np.sin(5 * th_ + 2.1) + 0.018 * np.sin(8 * th_ + 0.3)
    q = rr / edge; inside = q <= 1; nz = np.sqrt(np.clip(1 - q ** 2, 0, 1))
    ex, ey = nx / edge, ny / edge; lx, ly, lz = -0.55, -0.45, 0.7; ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    shade = np.clip((ex * lx + ey * ly + nz * lz) / ln, 0, 1) * 0.9 + 0.1
    val = 1 + 0.35 * _fbm74(Ht, Wd, 74, 6, 5)
    rng = np.random.default_rng(7474)
    craters = [(0.08, -0.56, 0.36)] + [(rng.uniform(-0.8, 0.8), rng.uniform(-0.85, 0.85), r_) for r_ in rng.uniform(0.03, 0.13, 46)]
    for cx_, cy_, rc in craters:
        dy = (ny - cy_) / rc
        d_ = np.sqrt(((nx - cx_) * b / (rc * a)) ** 2 + dy ** 2)
        bowl = d_ < 1; rim = (d_ >= 0.9) & (d_ < 1.15)
        tilt = ((nx - cx_) * b / (rc * a) * -lx + dy * -ly)
        val = np.where(bowl, val * (0.78 + 0.22 * tilt * (d_ < 1)) - 0.12 * (1 - d_ ** 2), val)
        val = np.where(rim, val + 0.10 * (1 - np.abs(d_ - 1.0) / 0.15), val)
    for g, f_ in ((0.35, 34.0), (0.5, 27.0)):
        u = nx * math.cos(g) * b / a + ny * math.sin(g); val = val - 0.07 * (np.abs(np.sin(u * f_)) > 0.985) * (ny > -0.2)
    col = np.array([122, 108, 96], np.float32)
    rgb = col * np.clip(val, 0.3, 1.5)[..., None] * shade[..., None]
    al = np.clip((1 - q) * 120, 0, 1) * 255 * inside
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8), "RGBA")
    _pb_c["m"] = im
    return im
def _pb_sprite(L):
    L = int(max(4, L)); key = ("s", L)
    if key in _pb_c: return _pb_c[key]
    m = _pb_master(); f = L / 1200.0
    s = m.resize((max(2, int(m.width * f)), max(2, int(m.height * f))), Image.LANCZOS)
    if len(_pb_c) > 60: [_pb_c.pop(k2) for k2 in list(_pb_c) if isinstance(k2, tuple) and k2[0] == "s"]
    _pb_c[key] = s
    return s
def _pill74(img, xy, s1, s2, col, a=1.0, anchor="mm"):
    if a <= 0: return
    w = max(len(s1) * 22, len(s2) * 19) + 50; x, y = xy
    if anchor == "lm": x += w / 2
    if anchor == "rm": x -= w / 2
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([x - w / 2, y - 56, x + w / 2, y + 56], 22, fill=(8, 10, 18, int(225 * a)), outline=col + (int(220 * a),), width=4)
    img.alpha_composite(lay)
    text(img, (x, y - 22), s1, 38, col, w="Black", a=a); text(img, (x, y + 24), s2, 34, (255, 255, 255), w="Bold", a=a)
def _pb_hook(img, th, t, pa=1.0, py=0.0, sc=1.0, pills=1.0):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    _water74(img); _mh_draw(img, *PB_C, PB_KPX)
    R.paste_c(img, _pb_sprite(27 * PB_KPX * sc), PB_C[0], PB_C[1] + py, 0.66 * pa)
    d = ImageDraw.Draw(img); pts = _mh_pts(*PB_C, PB_KPX); d.line(pts + [pts[0]], fill=(255, 255, 255), width=4, joint="curve")
    _pill74(img, (70, 560), "PHOBOS", "27 km long", acc, a=pills * pa, anchor="lm")
    _pill74(img, (W - 70, 1330), "MANHATTAN", "21.6 km long", acc2, a=pills, anchor="rm")
    if pills > 0:
        d.line([(W - 260, 1272), (PB_C[0] + 30, 1250)], fill=mix((5, 7, 15), acc2, pills), width=4)
def _mars74(img, cx, cy, r, a=1.0):
    R.paste_c(img, R.planet_sprite(r, (196, 96, 58), light=(-0.8, -0.4)), cx, cy, a)
def phobos_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _pb_hook(img, th, t); return
    if mode == "drop":
        q = easeio((t - 0.1) / 1.2)
        _pb_hook(img, th, t, pa=min(1, 0.25 + q), py=lerp(-260, 0, q), sc=lerp(1.5, 1.0, q), pills=ease((t - 1.3) / 0.4))
        return
    if mode == "ends":
        _pb_hook(img, th, t, pills=0.0)
        Lp = 27 * PB_KPX / 2; Lm = MH_LEN_KM * PB_KPX / 2; d = ImageDraw.Draw(img); q = ease((t - 0.3) / 0.6)
        for s_ in (-1, 1):
            y0, y1 = PB_C[1] + s_ * Lm, PB_C[1] + s_ * Lp
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([150, min(y0, y1), 930, max(y0, y1)], fill=acc + (int(70 * q),)); img.alpha_composite(lay)
            for yy in (y0, y1):
                for x in range(150, 930, 30): d.line([(x, yy), (x + 16, yy)], fill=mix((5, 7, 15), (255, 255, 255), q), width=3)
            text(img, (860, (y0 + y1) / 2), "+2.7 km", 40, acc, w="Black", stroke=4, a=q)
        text(img, (250, PB_C[1]), "27 km", 64, acc, w="Black", stroke=5, a=ease((t - 0.9) / 0.4))
        text(img, (830, PB_C[1]), "21.6 km", 54, acc2, w="Black", stroke=5, a=ease((t - 1.3) / 0.4))
        return
    c = (540, 820); rm = 160.0; ro = rm * 9376 / 3389.5
    if mode in ("close", "laps"):
        _mars74(img, *c, rm); d = ImageDraw.Draw(img)
        d.ellipse([c[0] - ro, c[1] - ro, c[0] + ro, c[1] + ro], outline=(200, 205, 225), width=3)
        text(img, (c[0], c[1]), "MARS", 40, (255, 235, 220), w="Black", stroke=4)
        if mode == "close":
            ang = -math.pi / 2 - 0.95 + 0.06 * t; px_, py_ = c[0] + ro * math.cos(ang), c[1] + ro * math.sin(ang)
            d.ellipse([px_ - 9, py_ - 9, px_ + 9, py_ + 9], fill=acc); text(img, (px_ + 40, py_ + 44), "Phobos (dot enlarged)", 30, acc, w="Black", stroke=3)
            q = ease((t - 0.2) / 0.5); qb = easeio((t - 0.6) / max(0.8, dur * 0.6)); kx = 880 / 376300
            d.line([(c[0], c[1] - rm), (c[0], c[1] - ro)], fill=mix((5, 7, 15), acc, q), width=5)
            text(img, (c[0] + 18, c[1] - (rm + ro) / 2), "6,000 km", 44, acc, w="Black", stroke=4, anchor="lm", a=q)
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rectangle([100, 1330, 100 + max(3, 6000 * kx * qb), 1362], fill=acc + (255,))
            dl.rectangle([100, 1425, 100 + max(3, 376300 * kx * qb), 1457], fill=acc2 + (255,)); img.alpha_composite(lay)
            text(img, (100, 1305), "Phobos above Mars · 6,000 km", 32, acc, w="Black", stroke=3, anchor="lm", a=ease((t - 0.6) / 0.4))
            text(img, (100, 1400), "our Moon above Earth · 376,000 km", 32, acc2, w="Black", stroke=3, anchor="lm", a=ease((t - 1.0) / 0.4))
            text(img, (980, 1360), "× 63", 52, (255, 255, 255), w="Black", stroke=4, anchor="rm", a=ease((t - dur * 0.6) / 0.4))
            return
        span = max(1.0, dur * 0.8); u = max(0.0, min(1.0, (t - 0.3) / span)); hrs = u * 24
        mk = -math.pi / 2 + 2 * math.pi * hrs / 24.62; mx_, my_ = c[0] + (rm - 12) * math.cos(mk), c[1] + (rm - 12) * math.sin(mk)
        d.ellipse([mx_ - 10, my_ - 10, mx_ + 10, my_ + 10], fill=acc2); text(img, (c[0], c[1] + 52), "blue dot: one spot on Mars", 26, acc2, w="Bold", stroke=3)
        ang = -math.pi / 2 + 2 * math.pi * hrs / 7.65
        for k2 in range(14):
            a2 = ang - k2 * 0.05; d.ellipse([c[0] + ro * math.cos(a2) - 9 + k2 * 0.5, c[1] + ro * math.sin(a2) - 9 + k2 * 0.5, c[0] + ro * math.cos(a2) + 9 - k2 * 0.5, c[1] + ro * math.sin(a2) + 9 - k2 * 0.5], fill=mix((5, 7, 15), acc, 1 - k2 / 14))
        laps = int(hrs / 7.65)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([230, 1310, 850, 1500], 24, fill=(8, 10, 16, 230), outline=acc + (200,), width=4); img.alpha_composite(lay)
        text(img, (540, 1375), f"{int(hrs):02d} h {int((hrs % 1) * 60):02d} min", 70, (255, 255, 255), w="Black")
        text(img, (540, 1450), f"laps of Mars: {min(3, laps)}", 44, acc, w="Black")
        return
    if mode == "fall":
        k = 250.0; ys = 560; ye = ys + 1.8 * k; q = easeio((t - 0.3) / max(0.8, dur * 0.75)); x = 700
        d = ImageDraw.Draw(img)
        for yy in range(int(ys), int(ye), 26): d.line([(x - 120, yy), (x - 120, yy + 14)], fill=(150, 150, 170), width=3)
        R.paste_c(img, _pb_sprite(300), x, lerp(ys, ye, q) - 120)
        d.line([(x - 190, lerp(ys, ye, q)), (x + 190, lerp(ys, ye, q))], fill=acc, width=5)
        text(img, (x, lerp(ys, ye, q) + 36), "Phobos (not to scale)", 26, acc, w="Bold", stroke=3)
        px_ = 280; hy = ys; fy = ye; s_ = (fy - hy)
        cp = (235, 238, 248); d.ellipse([px_ - s_ * 0.065, hy, px_ + s_ * 0.065, hy + s_ * 0.13], fill=cp)
        d.line([(px_, hy + s_ * 0.13), (px_, hy + s_ * 0.55)], fill=cp, width=int(s_ * 0.08))
        d.line([(px_, hy + s_ * 0.2), (px_ - s_ * 0.16, hy + s_ * 0.45)], fill=cp, width=int(s_ * 0.05)); d.line([(px_, hy + s_ * 0.2), (px_ + s_ * 0.16, hy + s_ * 0.45)], fill=cp, width=int(s_ * 0.05))
        d.line([(px_, hy + s_ * 0.55), (px_ - s_ * 0.1, fy)], fill=cp, width=int(s_ * 0.06)); d.line([(px_, hy + s_ * 0.55), (px_ + s_ * 0.1, fy)], fill=cp, width=int(s_ * 0.06))
        for yy in (ys, ye): d.line([(px_ - 120, yy), (px_ + 120, yy)], fill=(200, 205, 225), width=3)
        text(img, (px_, ye + 50), "1.8 m", 46, (255, 255, 255), w="Black", stroke=4)
        yr = 2026 + int(100 * q)
        text(img, (540, 1450), f"{yr}", 96, acc2, w="Black", stroke=5)
        return
    if mode == "ring":
        c = (540, 900); rm = 190.0; ty = 0.32; u = max(0.0, min(1.0, (t - 0.3) / max(1.0, dur * 0.8)))
        rr0, rr1 = rm * 9376 / 3389.5, rm * 1.55; rad = lerp(rr0, rr1, easeio(min(1, u / 0.55))); brk = ease((u - 0.55) / 0.35)
        def ell(img_, back):
            lay = Image.new("RGBA", img_.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.arc([c[0] - rad, c[1] - rad * ty, c[0] + rad, c[1] + rad * ty], 180 if back else 0, 360 if back else 180, fill=(200, 205, 225, 90 if back else 170), width=3)
            rng = random.Random(75); n = int(700 * brk)
            for i in range(n):
                a_ = rng.uniform(0, 2 * math.pi) + 0.15 * t; rr_ = rad * rng.uniform(0.9, 1.12)
                if (math.sin(a_) < 0) != back: continue
                x_, y_ = c[0] + rr_ * math.cos(a_), c[1] + rr_ * ty * math.sin(a_); s2 = rng.uniform(1, 3)
                dl.ellipse([x_ - s2, y_ - s2, x_ + s2, y_ + s2], fill=(190, 175, 160, int(220 * (0.6 if back else 1))))
            img_.alpha_composite(lay)
        ell(img, True); _mars74(img, *c, rm); ell(img, False)
        if brk < 1:
            ang = 0.6 + 2 * math.pi * 3 * u; px_, py_ = c[0] + rad * math.cos(ang), c[1] + rad * ty * math.sin(ang)
            R.paste_c(img, _pb_sprite(lerp(44, 20, brk)), px_, py_, 1 - brk)
        text(img, (540, 1340), f"+{50 * u:.0f} million years", 70, acc, w="Black", stroke=5)
        text(img, (540, 1420), "crash, or a ring around Mars", 36, (255, 255, 255), w="Bold", stroke=3, a=ease((u - 0.6) / 0.2))
        return

# ---- scale75: "inchmile" — if Earth were 1 inch from the Sun (1 AU -> 1 in), a light-year (63,241.08 AU, IAU/Wikipedia) becomes
# 63,241 in = 0.998 mile (1 mile = 63,360 in). Neptune 30.07 AU = 30 in (76 cm, an arm); Voyager 1 ~173 AU (1 light-day, late 2026)
# = 14.4 ft (4.4 m, across a room); Proxima 4.2465 ly = 4.24 mi (6.8 km; ~85 min walking at 3 mph); galactic centre ~26,000 ly =
# 25,950 mi > Earth's equator 24,901 mi; Andromeda 2.5 million ly = 2.5 million mi = 10.4 one-way trips of 238,855 mi to the Moon.
# Visual NEW: wooden inch ruler (1/8 ticks, adaptive numbers) with Sun & Earth; perspective road to a "1 MILE" sign; log zoom-out of the
# ruler (planets appear when spaced); room floor plan (boards, sofa, rug, door) with Voyager's year counter; town map walk with clock
# and lens; great-circle around Earth (front/back arcs) with a mile counter; Earth–Moon shuttle at true scale with trip counter.
# Modes: hook/tail | ruler | room | walk | globe | moon. Theme: warm ruler yellow + sky blue on deep navy.
IM_X0 = 150
def _im_ruler(img, y, ppi, n_in, x0=IM_X0, a=1.0, h=96):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    x1 = min(W - 30, x0 + n_in * ppi + 40)
    dl.rounded_rectangle([x0 - 40, y, x1, y + h], 10, fill=(226, 186, 104, al), outline=(150, 110, 50, al), width=3)
    for k in range(0, 9): dl.line([(x0 - 40, y + 12 + k * 9), (x1, y + 14 + k * 9 + (k % 3))], fill=(205, 165, 88, int(al * 0.5)), width=2)
    sub = 8 if ppi > 160 else (4 if ppi > 60 else (1 if ppi > 14 else 0))
    step = 1
    while step * ppi < 56: step *= 2 if step < 2 else (5 / 2 if step == 2 else 2)
    step = int(step)
    k = 0
    while x0 + k * ppi <= x1 and k <= n_in + 1:
        x = x0 + k * ppi; dl.line([(x, y), (x, y + 40)], fill=(40, 26, 10, al), width=3)
        if k % step == 0: dl.text((x, y + 66), str(k), font=F(28, "Black"), fill=(40, 26, 10, al), anchor="mm")
        if sub:
            for s_ in range(1, sub):
                xs = x + s_ * ppi / sub
                if xs > x1: break
                hh = 26 if s_ * 2 == sub else (18 if (s_ * 4) % sub == 0 else 11)
                dl.line([(xs, y), (xs, y + hh)], fill=(60, 40, 16, al), width=2)
        k += 1
    dl.text((x1 - 14, y + 66), "in", font=F(24, "Bold"), fill=(60, 40, 16, al), anchor="rm")
    img.alpha_composite(lay)
def _im_sun(img, x, y, r=7, a=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(6, 0, -1): dl.ellipse([x - r * k * 0.9, y - r * k * 0.9, x + r * k * 0.9, y + r * k * 0.9], fill=(255, 200, 80, int(30 * a)))
    dl.ellipse([x - r, y - r, x + r, y + r], fill=(255, 236, 160, int(255 * a))); img.alpha_composite(lay)
def _im_dot(img, x, y, col, lab, up=True, r=4, a=1.0, ring=True):
    d = ImageDraw.Draw(img); cc = mix((5, 7, 15), col, a)
    d.ellipse([x - r, y - r, x + r, y + r], fill=cc)
    if ring: d.ellipse([x - 16, y - 16, x + 16, y + 16], outline=cc, width=3)
    if lab: text(img, (x, y - 46 if up else y + 46), lab, 30, col, w="Black", stroke=3, a=a)
def _im_road(img, th, t, a=1.0, top=950, bot=1500):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); al = int(255 * a)
    dl.rectangle([40, top, W - 40, bot], fill=(14, 30, 24, al))
    dl.polygon([(540 - 10, top), (540 + 10, top), (540 + 360, bot), (540 - 360, bot)], fill=(48, 50, 60, al))
    for k in range(14):
        z0, z1 = (k / 14) ** 2.2, ((k + 0.5) / 14) ** 2.2
        y0, y1 = lerp(top, bot, z0), lerp(top, bot, z1); w0, w1 = lerp(1, 9, z0), lerp(1, 9, z1)
        dl.polygon([(540 - w0, y0), (540 + w0, y0), (540 + w1, y1), (540 - w1, y1)], fill=(250, 220, 90, al))
    for s_ in (-1, 1): dl.line([(540 + s_ * 12, top), (540 + s_ * 362, bot)], fill=(235, 235, 240, al), width=4)
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img); sx, sy = 600, top - 10
    d.line([(sx, sy), (sx, sy - 70)], fill=mix((5, 7, 15), (200, 200, 210), a), width=4)
    d.rounded_rectangle([sx - 6, sy - 150, sx + 190, sy - 70], 10, fill=mix((5, 7, 15), (30, 120, 70), a), outline=mix((5, 7, 15), (255, 255, 255), a), width=3)
    text(img, (sx + 92, sy - 110), "1 MILE", 40, (255, 255, 255), w="Black", a=a)
    px_, py_ = 540 - 150, bot - 60; cp = mix((5, 7, 15), (235, 238, 248), a); sw = math.sin(t * 6) * 10
    d.ellipse([px_ - 12, py_ - 118, px_ + 12, py_ - 94], fill=cp); d.line([(px_, py_ - 94), (px_, py_ - 44)], fill=cp, width=9)
    d.line([(px_, py_ - 44), (px_ - 12 + sw, py_)], fill=cp, width=8); d.line([(px_, py_ - 44), (px_ + 12 - sw, py_)], fill=cp, width=8)
def _im_hook(img, th, t):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); ppi = 700
    _im_ruler(img, 470, ppi, 1.25)
    _im_sun(img, IM_X0, 420, 9); text(img, (IM_X0, 370), "Sun", 32, acc, w="Black", stroke=3)
    _im_dot(img, IM_X0 + ppi, 420, acc2, "Earth", r=3)
    d = ImageDraw.Draw(img); d.line([(IM_X0, 620), (IM_X0 + ppi, 620)], fill=(255, 255, 255), width=4)
    for x in (IM_X0, IM_X0 + ppi): d.line([(x, 604), (x, 636)], fill=(255, 255, 255), width=4)
    text(img, (IM_X0 + ppi / 2, 668), "1 inch", 50, (255, 255, 255), w="Black", stroke=4)
    text(img, (540, 770), "so 1 light-year  =", 58, acc, w="Black", stroke=4)
    _im_road(img, th, t, top=1010)
def inchmile_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _im_hook(img, th, t); return
    if mode == "ruler":
        q = easeio((t - 0.2) / max(0.8, dur * 0.7)); ppi = math.exp(lerp(math.log(700), math.log(28), q)); y = 820
        _im_ruler(img, y, ppi, 31)
        _im_sun(img, IM_X0, y - 60, 7)
        PL = [("Mercury", 0.387), ("Venus", 0.723), ("Earth", 1.0), ("Mars", 1.524), ("Jupiter", 5.203), ("Saturn", 9.537), ("Uranus", 19.19), ("Neptune", 30.07)]
        last = -1e9
        for i, (nm, au) in enumerate(PL):
            x = IM_X0 + au * ppi
            if x > W - 40: continue
            show = (x - last) > 110 or nm == "Neptune"; up = (i % 2 == 0)
            _im_dot(img, x, y - 60, (255, 255, 255) if nm != "Neptune" else acc2, nm if show else "", up=True, r=3, ring=nm in ("Earth", "Neptune"))
            if show: last = x
        if q > 0.95:
            xn = IM_X0 + 30.07 * ppi; d = ImageDraw.Draw(img); qa = ease((t - dur * 0.75) / 0.4)
            d.line([(IM_X0, y + 150), (xn, y + 150)], fill=mix((5, 7, 15), acc2, qa), width=5)
            text(img, ((IM_X0 + xn) / 2, y + 210), "30 inches ≈ an arm's length", 46, acc2, w="Black", stroke=4, a=qa)
        return
    if mode == "room":
        k = 180.0; x0, y0, x1, y1 = 90, 600, 990, 1180
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle([x0, y0, x1, y1], fill=(120, 84, 52, 255))
        for yy in range(y0, y1, 36): dl.line([(x0, yy), (x1, yy)], fill=(92, 62, 38, 255), width=2)
        rng = random.Random(5)
        for yy in range(y0, y1, 36):
            xx = x0 + rng.randint(0, 200)
            while xx < x1: dl.line([(xx, yy), (xx, yy + 36)], fill=(92, 62, 38, 255), width=2); xx += rng.randint(180, 320)
        dl.rounded_rectangle([600, 760, 900, 1030], 18, fill=(150, 60, 60, 200))
        dl.rounded_rectangle([x1 - 120, 650, x1 - 20, 1130], 16, fill=(70, 80, 110, 255))
        dl.rectangle([x0, y0, x1, y1], outline=(235, 230, 220, 255), width=10)
        dl.rectangle([x0 + 300, y1 - 8, x0 + 440, y1 + 8], fill=(10, 12, 20, 255))
        img.alpha_composite(lay)
        cy = 890; sx = x0 + 22; _im_sun(img, sx, cy, 4)
        d = ImageDraw.Draw(img)
        for au, nm in ((1.0, ""), (5.2, ""), (30.07, "Neptune")):
            r_ = au * 0.0254 * k; d.arc([sx - r_, cy - r_, sx + r_, cy + r_], -90, 90, fill=(255, 255, 255), width=2)
            if nm: text(img, (sx + r_ + 4, cy - r_ - 26), nm, 28, (255, 255, 255), w="Black", stroke=3)
        q = easeio((t - 0.3) / max(0.8, dur * 0.72)); au = lerp(0, 173, q); vx = sx + au * 0.0254 * k
        d.line([(sx, cy), (vx, cy)], fill=acc, width=4); _im_dot(img, vx, cy, acc, "Voyager 1", r=6)
        text(img, (540, 1260), f"{1977 + int(q * 49)}  ·  {au / 12:.1f} ft", 70, acc, w="Black", stroke=5)
        text(img, (540, 1340), "14.4 ft = 4.4 m · after 49 years", 34, (230, 235, 245), w="Bold", stroke=3, a=ease((q - 0.9) / 0.1))
        return
    if mode == "walk":
        x0, y0, x1, y1 = 90, 420, 990, 1380
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle([x0, y0, x1, y1], fill=(20, 26, 40, 255))
        rng = random.Random(75)
        for bx in range(x0 + 10, x1 - 40, 70):
            for by in range(y0 + 10, y1 - 30, 52):
                c_ = (34, 70, 46) if rng.random() < 0.08 else (44, 50, 70); dl.rectangle([bx, by, bx + 58, by + 42], fill=c_ + (255,))
        img.alpha_composite(lay)
        A = (150, 1320); B = (930, 480); d = ImageDraw.Draw(img); q = easeio((t - 0.3) / max(0.8, dur * 0.75))
        for k2 in range(40):
            u0, u1 = k2 / 40, (k2 + 0.5) / 40
            d.line([(lerp(A[0], B[0], u0), lerp(A[1], B[1], u0)), (lerp(A[0], B[0], u1), lerp(A[1], B[1], u1))], fill=(200, 205, 225), width=4)
        P = (lerp(A[0], B[0], q), lerp(A[1], B[1], q)); d.line([A, P], fill=acc, width=7)
        d.ellipse([P[0] - 12, P[1] - 12, P[0] + 12, P[1] + 12], fill=(255, 255, 255))
        _im_sun(img, A[0], A[1], 6); _im_sun(img, B[0], B[1], 5)
        text(img, (B[0] - 20, B[1] - 50), "Proxima Centauri", 34, acc2, w="Black", stroke=4, anchor="rm")
        text(img, (A[0] + 30, A[1] - 10), "the Sun (and every planet)", 30, acc, w="Black", stroke=3, anchor="lm")
        mins = q * 4.24 / 3 * 60
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([110, 430, 560, 610], 24, fill=(8, 10, 16, 235), outline=acc + (200,), width=4); img.alpha_composite(lay)
        text(img, (335, 495), f"{q * 4.24:.2f} mi", 64, acc, w="Black")
        text(img, (335, 565), f"walking: {int(mins)} min", 36, (255, 255, 255), w="Bold")
        return
    if mode == "globe":
        c = (540, 900); r = 330; R.paste_c(img, R.earth_sprite(r, glow=None), *c)
        q = max(0.0, min(1.0, (t - 0.3) / max(0.8, dur * 0.75))); miles = q * 26000; laps = miles / 24901; ty = 0.42; rr = r * 1.05
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        def path(lap_from, lap_to, col, w_):
            n = max(2, int((lap_to - lap_from) * 240)); pts = []
            for i in range(n + 1):
                u = lap_from + (lap_to - lap_from) * i / n; a_ = math.pi / 2 + 2 * math.pi * u
                pts.append((c[0] + rr * math.cos(a_), c[1] + rr * ty * math.sin(a_) - 0.25 * rr * math.cos(a_), math.sin(a_)))
            for p0, p1 in zip(pts, pts[1:]):
                front = p0[2] > 0
                dl.line([(p0[0], p0[1]), (p1[0], p1[1])], fill=col + ((255,) if front else (90,)), width=w_ if front else max(2, w_ - 3))
        path(0, min(1.0, laps), acc, 8)
        if laps > 1: path(1.0, laps, acc2, 10)
        img.alpha_composite(lay)
        text(img, (540, 1330), f"{miles:,.0f} miles", 84, acc if laps <= 1 else acc2, w="Black", stroke=5)
        text(img, (540, 1415), "1 lap of Earth = 24,901 mi" if laps <= 1 else "once around Earth, and then some", 36, (255, 255, 255), w="Bold", stroke=3)
        return
    if mode == "moon":
        y = 900; ex, mx = 110, 110 + 30.13 * 28; d = ImageDraw.Draw(img)
        R.paste_c(img, R.earth_sprite(14, glow=(120, 180, 255)), ex, y); R.paste_c(img, R.planet_sprite(4, (200, 200, 205)), mx, y)
        text(img, (ex, y - 60), "Earth", 32, acc2, w="Black", stroke=3); text(img, (mx, y - 60), "Moon", 32, (230, 230, 235), w="Black", stroke=3)
        d.ellipse([mx - 16, y - 16, mx + 16, y + 16], outline=(230, 230, 235), width=3)
        text(img, (540, y + 80), "true scale: sizes and distance", 26, (190, 195, 215), w="Bold", stroke=3)
        q = max(0.0, min(1.0, (t - 0.3) / max(0.8, dur * 0.75))); trips = q * 10.45; k2 = int(trips); f = trips - k2
        px_ = lerp(ex + 16, mx - 6, f if k2 % 2 == 0 else 1 - f)
        d.ellipse([px_ - 8, y - 8, px_ + 8, y + 8], fill=acc)
        for i in range(min(k2, 10)):
            yy = 1060 + i * 0; xx = 160 + i * 84; d.rounded_rectangle([xx, 1030, xx + 70, 1060], 8, fill=acc)
        text(img, (540, 1300), f"trip {min(10, max(1, k2 + 1)) if q > 0 else 0} of 10", 80, acc, w="Black", stroke=5)
        text(img, (540, 1385), f"{q * 2.5:.2f} million miles", 40, (255, 255, 255), w="Bold", stroke=3)
        return

# ---- scale76: "lightrace" — Earth shrunk to a 2 cm grape (1 cm = 6,371 km). Light (299,792.458 km/s) shrinks to 47.1 cm/s = 1.69 km/h;
# a typical walk (~1.4 m/s, 5 km/h) is 3.0× faster, Usain Bolt's 100 m record pace (100 m / 9.58 s = 10.44 m/s) 22×. Sun (2.18 m ball)
# to grape = 234.8 m: light 8 min 19 s (499 s) vs walking 2 min 48 s. Grape -> peppercorn Moon 60.3 cm: 1.28 s. Proxima 4.2465 ly =
# 63,059 km at this scale: light 4.25 yr vs walking nonstop 1.43 yr. Visual NEW: two-lane race track (photon with comet streak vs walker),
# metre stick in REAL scaled time, top-down street with house blocks + two race clocks, horizontal speed bars, two-year timeline.
# Modes: hook/tail | stick | moon | street | bolt | star. Theme: photon teal + walker pink on deep teal.
LR_V = 47.0558  # cm/s
def _lr_photon(img, x, y, col, a=1.0, tail=90, r=11):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(18):
        u = k / 18; dl.ellipse([x - tail * u - r * (1 - u), y - r * (1 - u) * 0.8, x - tail * u + r * (1 - u), y + r * (1 - u) * 0.8], fill=col + (int(110 * a * (1 - u)),))
    for k in range(5, 0, -1): dl.ellipse([x - r * k * 0.8, y - r * k * 0.8, x + r * k * 0.8, y + r * k * 0.8], fill=col + (int(26 * a),))
    dl.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(255 * a))); img.alpha_composite(lay)
def _lr_walker(img, x, yb, h, col, t, a=1.0):
    d = ImageDraw.Draw(img); c = mix((5, 7, 15), col, a); u = h / 100; sw = math.sin(t * 7) * 14 * u
    d.ellipse([x - 9 * u, yb - 100 * u, x + 9 * u, yb - 82 * u], fill=c)
    d.line([(x, yb - 82 * u), (x + 2 * u, yb - 44 * u)], fill=c, width=max(3, int(9 * u)))
    d.line([(x + 2 * u, yb - 44 * u), (x - 10 * u + sw, yb)], fill=c, width=max(3, int(8 * u)))
    d.line([(x + 2 * u, yb - 44 * u), (x + 10 * u - sw, yb)], fill=c, width=max(3, int(8 * u)))
    d.line([(x + 1 * u, yb - 74 * u), (x - 12 * u - sw * 0.7, yb - 50 * u)], fill=c, width=max(2, int(6 * u)))
    d.line([(x + 1 * u, yb - 74 * u), (x + 14 * u + sw * 0.7, yb - 52 * u)], fill=c, width=max(2, int(6 * u)))
def _lr_track(img, th, t, pw, pl, a=1.0, y0=640):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); x0, x1 = 150, 930
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i, yy in enumerate((y0, y0 + 300)):
        dl.rounded_rectangle([60, yy - 110, W - 60, yy + 110], 30, fill=(150, 60, 50, int(200 * a)) if i == 1 else (20, 60, 70, int(210 * a)))
        for s_ in (-1, 1): dl.line([(60, yy + s_ * 110), (W - 60, yy + s_ * 110)], fill=(240, 240, 245, int(200 * a)), width=4)
        dl.line([(x1, yy - 110), (x1, yy + 110)], fill=(255, 255, 255, int(255 * a)), width=8)
    img.alpha_composite(lay)
    _fs_sundisc(img, 92, y0 + 150, 64, a)
    text(img, (92, y0 + 150), "SUN", 28, (110, 50, 10), w="Black", a=a)
    R.paste_c(img, _fs_fruit("grape", 18), x1 + 60, y0 + 150, a)
    text(img, (x1 + 60, y0 + 196), "EARTH", 24, (255, 255, 255), w="Black", stroke=3, a=a)
    xp = lerp(x0, x1, pl); xw = lerp(x0, x1, pw)
    _lr_photon(img, xp, y0 + 10, acc, a, tail=110)
    _lr_walker(img, xw, y0 + 300 + 70, 130, (255, 255, 255), t, a)
    text(img, (150, y0 - 70), "LIGHT · 1.7 km/h", 38, acc, w="Black", stroke=4, anchor="lm", a=a)
    text(img, (150, y0 + 230), "YOU · 5 km/h", 38, acc2, w="Black", stroke=4, anchor="lm", a=a)
def _lr_hook(img, th, t):
    u = (t * 0.03) % 0.12
    _lr_track(img, th, t, 0.66 + u, 0.22 + u / 3)
    text(img, (540, 1290), "you win the race", 64, (255, 255, 255), w="Black", stroke=5)
    text(img, (540, 1370), "if Earth were a grape", 40, tuple(th["accent2"]), w="ExtraBold", stroke=4)
def lightrace_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _lr_hook(img, th, t); return
    if mode == "stick":
        k = 8.6; x0, y = 110, 900; d = ImageDraw.Draw(img)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([x0 - 20, y, x0 + 100 * k + 20, y + 90], 8, fill=(232, 214, 160, 255), outline=(150, 120, 60, 255), width=3)
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        for c_ in range(0, 101):
            x = x0 + c_ * k; hh = 46 if c_ % 10 == 0 else (30 if c_ % 5 == 0 else 16)
            d.line([(x, y), (x, y + hh)], fill=(50, 36, 14), width=3 if c_ % 10 == 0 else 2)
            if c_ % 10 == 0 and 0 < c_ < 100: d.text((x, y + 68), str(c_), font=F(24, "Black"), fill=(50, 36, 14), anchor="mm")
        d.text((x0 + 100 * k - 6, y + 68), "1 m", font=F(24, "Black"), fill=(50, 36, 14), anchor="rm")
        tt = max(0.0, t - 0.4); cm = (tt * LR_V) % 100.0
        _lr_photon(img, x0 + cm * k, y - 60, acc, tail=min(140, cm * k))
        text(img, (540, 700), f"{tt:.1f} s", 96, acc, w="Black", stroke=5)
        text(img, (540, 800), "real time, no speed-up", 34, (230, 235, 245), w="Bold", stroke=3)
        text(img, (540, 1120), "47 cm every second", 60, (255, 255, 255), w="Black", stroke=5)
        text(img, (540, 1200), "(real light: 7.5 laps of Earth per second)", 32, (200, 210, 225), w="Bold", stroke=3, a=ease((t - 1.5) / 0.6))
        return
    if mode == "moon":
        k = 13.5; x0, y = 135, 980
        R.paste_c(img, _fs_fruit("grape", 1.0 * k), x0, y); R.paste_c(img, _fs_fruit("pepper", 0.2727 * k), x0 + 60.3 * k, y)
        d = ImageDraw.Draw(img)
        for c_ in range(0, 61, 10):
            x = x0 + c_ * k; d.line([(x, y + 60), (x, y + 80)], fill=(210, 215, 235), width=3); d.text((x, y + 104), str(c_), font=F(24, "Bold"), fill=(200, 205, 225), anchor="mm")
        d.line([(x0, y + 60), (x0 + 60 * k, y + 60)], fill=(210, 215, 235), width=2)
        text(img, (x0, y - 70), "EARTH", 34, acc2, w="Black", stroke=4); text(img, (x0 + 60.3 * k, y - 70), "MOON", 34, (235, 225, 210), w="Black", stroke=4)
        tt = max(0.0, t - 0.4); ph = tt % 1.9; q = min(1.0, ph / 1.282)
        _lr_photon(img, x0 + 16 + (60.3 * k - 20) * q, y, acc, tail=min(120, 800 * q), r=9, a=1.0 if ph < 1.6 else 0.3)
        text(img, (540, 720), f"{min(ph, 1.282):.2f} s", 100, acc, w="Black", stroke=5)
        text(img, (540, 1250), "60 cm in 1.3 seconds", 58, (255, 255, 255), w="Black", stroke=5)
        return
    if mode == "street":
        y0, y1 = 460, 1400; xs = 540; d = ImageDraw.Draw(img)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rectangle([xs - 130, y0, xs + 130, y1], fill=(46, 50, 62, 255))
        for yy in range(y0 + 10, y1, 60): dl.rectangle([xs - 5, yy, xs + 5, yy + 30], fill=(235, 210, 90, 255))
        rg = random.Random(76)
        for side in (-1, 1):
            yy = y0
            while yy < y1 - 40:
                h_ = rg.randint(60, 110); x_a = xs + side * 160; x_b = xs + side * rg.randint(300, 420)
                dl.rectangle([min(x_a, x_b), yy, max(x_a, x_b), yy + h_], fill=(rg.randint(60, 90), rg.randint(70, 95), rg.randint(90, 120), 255))
                yy += h_ + 18
        img.alpha_composite(lay); d = ImageDraw.Draw(img)
        _fs_sundisc(img, xs, y0 - 10, 40); R.paste_c(img, _fs_fruit("grape", 10), xs, y1 + 12)
        text(img, (xs + 60, y0 - 10), "SUN · 2.2 m ball", 30, acc, w="Black", stroke=3, anchor="lm")
        text(img, (xs + 30, y1 + 14), "EARTH · grape", 30, acc2, w="Black", stroke=3, anchor="lm")
        text(img, (xs - 420, (y0 + y1) / 2), "235 m", 46, (255, 255, 255), w="Black", stroke=4, anchor="lm")
        q = max(0.0, min(1.0, (t - 0.4) / max(0.8, dur * 0.82))); T = q * 520
        fw, fl = min(1.0, T / 167.7), min(1.0, T / 499.0)
        _lr_photon(img, xs - 60, lerp(y0 + 30, y1 - 20, fl), acc, tail=0, r=10)
        _lr_walker(img, xs + 60, lerp(y0 + 30, y1 - 20, fw) + 40, 70, acc2, t if fw < 1 else 0)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([600, 1000, 1040, 1270], 24, fill=(6, 12, 16, 235), outline=acc + (200,), width=3); img.alpha_composite(lay)
        fm = lambda s: f"{int(round(s) // 60)}:{int(round(s) % 60):02d}"
        text(img, (820, 1060), "YOU  " + fm(min(T, 167.7)) + ("  ✓" if fw >= 1 else ""), 46, acc2, w="Black")
        text(img, (820, 1140), "LIGHT  " + fm(min(T, 499.0)), 46, acc, w="Black")
        text(img, (820, 1215), "clocks sped up", 24, (190, 200, 215), w="Bold")
        return
    if mode == "bolt":
        rows = [("light (shrunk)", 1.694, acc), ("walking", 5.0, acc2), ("cycling", 20.0, (255, 255, 255)), ("Usain Bolt", 37.58, (255, 210, 90))]
        x0, x1 = 110, 970; y = 560; vmax = 40.0
        for i, (lab, kmh, col) in enumerate(rows):
            st = 0.3 + i * dur * 0.16; q = easeio((t - st) / 0.7)
            if q <= 0: continue
            yy = y + i * 210; d = ImageDraw.Draw(img)
            text(img, (x0, yy), lab.upper(), 38, col, w="Black", stroke=4, anchor="lm", a=min(1, q * 2))
            w_ = (x1 - x0) * kmh / vmax * q
            d.rounded_rectangle([x0, yy + 40, x0 + max(12, w_), yy + 100], 14, fill=mix((5, 7, 15), col, 0.9))
            text(img, (min(x0 + w_ + 20, x1 - 160), yy + 70), f"{kmh * q:.1f} km/h", 34, (255, 255, 255), w="Black", stroke=4, anchor="lm", a=q)
        text(img, (540, 1420), "Bolt: 22× faster than light", 56, (255, 210, 90), w="Black", stroke=5, a=ease((t - dur * 0.75) / 0.4))
        return
    if mode == "star":
        x0, x1 = 120, 960; yrs = 5.0; d = ImageDraw.Draw(img)
        for yv in range(0, 6):
            x = lerp(x0, x1, yv / yrs); d.line([(x, 560), (x, 1180)], fill=(70, 90, 100), width=2)
            d.text((x, 1215), f"{yv} yr", font=F(28, "Bold"), fill=(200, 210, 225), anchor="mm")
        q = max(0.0, min(1.0, (t - 0.3) / max(0.8, dur * 0.75))); T = q * 4.6
        for i, (lab, need, col) in enumerate((("YOU, walking nonstop", 1.427, acc2), ("LIGHT", 4.2465, acc))):
            yy = 700 + i * 300; f = min(1.0, T / need); xe = lerp(x0, x1, need / yrs * f)
            d.rounded_rectangle([x0, yy, max(x0 + 10, xe), yy + 70], 16, fill=mix((5, 7, 15), col, 0.85))
            text(img, (x0, yy - 95), lab, 38, col, w="Black", stroke=4, anchor="lm")
            if f >= 1: text(img, (xe + 14, yy + 35), f"{need:.2f} yr ✓" if i == 0 else f"{need:.2f} yr", 34, (255, 255, 255), w="Black", stroke=4, anchor="lm")
            if i == 0: _lr_walker(img, xe, yy - 2, 56, (255, 255, 255), t if f < 1 else 0)
            else: _lr_photon(img, xe, yy + 35, (255, 255, 255), tail=0, r=9)
        text(img, (540, 470), "to the nearest star: 63,000 km", 44, (255, 255, 255), w="Black", stroke=4)
        text(img, (540, 1340), "you arrive 2.8 years early", 58, acc2, w="Black", stroke=5, a=ease((T - 4.25) / 0.3))
        return

# ---- scale77: "armlength" — Earth shrunk to a 2 cm grape (1 cm = 6,371 km): the Moon (3,474.8 km) is a 5.5 mm peppercorn 60.3 cm away
# (perigee 363,300 -> 57.0 cm, apogee 405,500 -> 63.6 cm; NASA), about an arm's length. 30.2 grapes fill the gap. ISS at ~400–420 km
# = 0.63–0.66 mm above the skin, thinner than a credit card (ISO/IEC 7810 ID-1: 0.76 mm). Apollo 11 crossed it in ~3 days (launch 16 Jul
# 1969, lunar orbit 19 Jul). Peppercorn at arm's length spans 0.518° and the 2.18 m Sun ball 234.8 m away 0.533° -> it just covers it.
# Visual NEW: side silhouette (head, shoulder, outstretched arm, pinching fingers) with rim light; 30 grapes rolling along the arm;
# giant grape limb with the ISS ring and a credit card edge at one scale; free-return figure-8 path with a day counter; eye view: fingertips
# slide the peppercorn over a distant Sun ball, corona appears. Modes: hook/tail | row | iss | apollo | cover. Theme: peach + ice on violet.
AL_K = 11.5; AL_EYE = (150, 860); AL_Y = 900
AL_TIP = (AL_EYE[0] + 120 + 60.3 * AL_K + 18, AL_Y)  # grape at eye + 120 px, peppercorn at tip − 18 px: exactly 60.3 cm apart
def _al_body(img, th, a=1.0, rim=True):
    acc = tuple(th["accent"]); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    body = (40, 38, 66, int(250 * a)); ex, ey = AL_EYE; tx, ty = AL_TIP
    dl.ellipse([ex - 120, ey - 130, ex + 60, ey + 70], fill=body)                      # head
    dl.polygon([(ex + 52, ey - 20), (ex + 86, ey + 18), (ex + 50, ey + 30)], fill=body)    # nose
    dl.rectangle([ex - 80, ey + 40, ex + 10, ey + 130], fill=body)                     # neck
    dl.rounded_rectangle([ex - 200, ey + 110, ex + 120, H + 50], 90, fill=body)         # torso
    dl.rounded_rectangle([ex + 20, AL_Y + 110, tx - 70, AL_Y + 176], 32, fill=body)     # arm (shoulder -> wrist)
    dl.ellipse([tx - 110, AL_Y + 90, tx - 10, AL_Y + 190], fill=body)                  # hand
    dl.rounded_rectangle([tx - 40, AL_Y + 24, tx + 4, AL_Y + 130], 20, fill=body)      # index finger up to the pinch
    dl.rounded_rectangle([tx - 30, AL_Y + 110, tx + 14, AL_Y + 150], 18, fill=body)    # thumb
    if rim:
        A = lay.getchannel("A"); ring = Image.new("RGBA", img.size, acc + (0,))
        ring.putalpha(A.filter(ImageFilter.MaxFilter(7)).point(lambda v_: int(v_ * 0.85)))
        img.alpha_composite(ring)
    img.alpha_composite(lay)
def _al_fruits(img, th, t, a=1.0, lab=True, gx=None):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); ex = AL_EYE[0] + 120 if gx is None else gx
    R.paste_c(img, _fs_fruit("grape", AL_K), ex, AL_Y, a)
    R.paste_c(img, _fs_fruit("pepper", 0.2727 * AL_K + 0.6), AL_TIP[0] - 18, AL_Y + 14, a)
    if lab:
        d = ImageDraw.Draw(img); pul = 0.5 + 0.5 * math.sin(t * 5)
        K.dashed_circle(d, ex, AL_Y, 26 + 3 * pul, acc2, 4); K.dashed_circle(d, AL_TIP[0] - 18, AL_Y + 14, 16 + 3 * pul, acc, 4)
def _al_dim(img, th, a=1.0, y=700, lab="60 cm"):
    d = ImageDraw.Draw(img); x0, x1 = AL_EYE[0] + 120, AL_TIP[0] - 18; c = mix((5, 7, 15), (255, 255, 255), a)
    d.line([(x0, y), (x1, y)], fill=c, width=4)
    for x in (x0, x1): d.line([(x, y - 18), (x, y + 18)], fill=c, width=4)
    text(img, ((x0 + x1) / 2, y - 48), lab, 56, (255, 255, 255), w="Black", stroke=5, a=a)
def _al_hook(img, th, t):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    _al_body(img, th); _al_fruits(img, th, t); _al_dim(img, th, y=735, lab="60 cm ≈ your arm")
    text(img, (AL_EYE[0] + 120, AL_Y - 70), "EARTH", 34, acc2, w="Black", stroke=4)
    text(img, (AL_TIP[0] - 18, AL_Y - 70), "MOON", 34, acc, w="Black", stroke=4)
    def cloth(L): ImageDraw.Draw(L).rectangle([0, 0, L.width, L.height], fill=(232, 222, 200, 255))
    def lg(L): cloth(L); lr = L.width // 2; R.paste_c(L, _fs_fruit("grape", 80), lr, lr)
    def lp(L): cloth(L); lr = L.width // 2; R.paste_c(L, _fs_fruit("pepper", 21.8), lr, lr)
    _lensclip(img, (330, 450), 95, None, lg); _lensclip(img, (800, 450), 95, None, lp)
    text(img, (330, 585), "grape · 2 cm", 32, acc2, w="Black", stroke=4); text(img, (800, 585), "peppercorn · 5.5 mm", 32, acc, w="Black", stroke=4)
def armlength_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _al_hook(img, th, t); return
    if mode == "row":
        _al_body(img, th); _al_fruits(img, th, t, lab=False); _al_dim(img, th, y=1240, lab="")
        q = max(0.0, min(1.0, (t - 0.3) / max(0.8, dur * 0.72))); n = int(q * 30.2 + 0.001)
        gx0 = AL_EYE[0] + 120
        for i in range(1, min(n, 29) + 1):
            R.paste_c(img, _fs_fruit("grape", AL_K), gx0 + i * 2 * AL_K, AL_Y)
        text(img, (540, 560), f"{min(30, n)} grapes", 110, acc2, w="Black", stroke=5)
        text(img, (540, 670), "fill the gap to the Moon", 46, (255, 255, 255), w="Black", stroke=4)
        text(img, (540, 1300), "57 cm closest · 64 cm farthest", 38, (225, 230, 245), w="Bold", stroke=3, a=ease((q - 0.85) / 0.15))
        return
    if mode == "iss":
        k = 460.0  # px per cm
        gc = (540, 1100 + 1.0 * k); gr = 1.0 * k
        big = _fs_fruit("grape", gr); R.paste_c(img, big, gc[0], gc[1])
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        ri = gr * 1.06 + 0.063 * k  # grape sprite is 6% wider horizontally; use the top (vertical radius) for the ring
        rv = gr + 0.063 * k
        dl.ellipse([gc[0] - rv, gc[1] - rv, gc[0] + rv, gc[1] + rv], outline=acc + (255,), width=4)
        img.alpha_composite(lay)
        ang = -math.pi / 2 + math.sin(t * 0.9) * 0.55; ix, iy = gc[0] + rv * math.cos(ang), gc[1] + rv * math.sin(ang)
        d = ImageDraw.Draw(img); d.rectangle([ix - 14, iy - 3, ix + 14, iy + 3], fill=(255, 255, 255)); d.rectangle([ix - 3, iy - 8, ix + 3, iy + 8], fill=(255, 255, 255))
        cq = ease((t - dur * 0.45) / 0.5)
        if cq > 0:
            ch = 0.076 * k; cx0 = 640; top = gc[1] - math.sqrt(gr * gr - (cx0 - gc[0]) ** 2) - 2
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rectangle([cx0, top - ch - 180 * (1 - cq), cx0 + 330, top - 180 * (1 - cq)], fill=(120, 170, 235, int(255 * cq)), outline=(255, 255, 255, int(255 * cq)), width=2)
            img.alpha_composite(lay)
            text(img, (cx0 + 165, top - ch - 40 - 180 * (1 - cq)), "credit card edge · 0.76 mm", 28, (255, 255, 255), w="Black", stroke=4, a=cq)
        text(img, (540, gc[1] - gr - 150), "SPACE STATION", 44, acc, w="Black", stroke=4)
        text(img, (540, 560), "0.6 mm", 120, acc, w="Black", stroke=5)
        text(img, (540, 670), "above the grape's skin", 46, (255, 255, 255), w="Black", stroke=4)
        return
    if mode == "apollo":
        _al_body(img, th, a=0.55, rim=False); _al_fruits(img, th, t, lab=False)
        gx, px_ = AL_EYE[0] + 120, AL_TIP[0] - 18
        pts = []
        for i in range(201):
            u = i / 200
            if u < 0.5: s = u / 0.5; x = lerp(gx + 20, px_ - 30, s); y = AL_Y - math.sin(s * math.pi) * 90
            else:
                s = (u - 0.5) / 0.5; ang = math.pi + s * 2 * math.pi
                x = px_ + 30 * math.cos(ang) * -1; y = AL_Y + 14 + 30 * math.sin(ang)
            pts.append((x, y))
        d = ImageDraw.Draw(img)
        for p0, p1 in zip(pts[:100:2], pts[1:101:2]): d.line([p0, p1], fill=(230, 235, 255), width=3)
        q = max(0.0, min(1.0, (t - 0.3) / max(0.8, dur * 0.72))); idx = int(q * 100)
        sx, sy = pts[min(idx, 100)]; d.ellipse([sx - 9, sy - 9, sx + 9, sy + 9], fill=acc)
        if q >= 1:
            ang = t * 3; d.ellipse([px_ + 30 * math.cos(ang) - 7, AL_Y + 14 + 30 * math.sin(ang) - 7, px_ + 30 * math.cos(ang) + 7, AL_Y + 14 + 30 * math.sin(ang) + 7], fill=acc)
        text(img, (gx, AL_Y + 60), "EARTH", 30, acc2, w="Black", stroke=4); text(img, (px_, AL_Y + 70), "MOON", 30, acc, w="Black", stroke=4)
        text(img, (540, 560), f"day {q * 3:.1f}", 110, acc, w="Black", stroke=5)
        text(img, (540, 670), "Apollo 11, July 1969", 46, (255, 255, 255), w="Black", stroke=4)
        text(img, (540, 1260), "3 days to cross your arm", 54, acc2, w="Black", stroke=5, a=ease((q - 0.9) / 0.1))
        return
    if mode == "cover":
        c = (540, 900); rs = 150; rp = rs * 0.518 / 0.533
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([60, 420, W - 60, 1380], 40, fill=(12, 10, 30, 255))
        dl.rectangle([60, 1240, W - 60, 1380], fill=(26, 22, 40, 255))
        img.alpha_composite(lay)
        q = easeio((t - 0.4) / max(0.8, dur * 0.55)); cov = q
        if cov > 0.985:
            if 150 not in _cor46: _cor46[150] = _corona46(150)
            R.paste_c(img, _cor46[150], *c, min(1.0, (cov - 0.985) * 80))
        _fs_sundisc(img, c[0], c[1], rs)
        off = (1 - cov) * 2.4 * rs; pc = (c[0] + off, c[1] + off * 0.35)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        body = (40, 38, 66, 255)
        dl.rounded_rectangle([pc[0] - 70, pc[1] + rp * 0.7, pc[0] + 40, pc[1] + 700], 55, fill=body)            # index finger from below
        dl.rounded_rectangle([pc[0] + 30, pc[1] + rp * 0.2, pc[0] + 150, pc[1] + 650], 60, fill=body)           # thumb
        dl.ellipse([pc[0] - rp, pc[1] - rp, pc[0] + rp, pc[1] + rp], fill=(44, 32, 26, 255))
        m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle([60, 420, W - 60, 1380], 40, fill=255)
        lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(m)))); img.alpha_composite(lay)
        text(img, (540, 560), "0.52° vs 0.53°", 96, acc, w="Black", stroke=5)
        text(img, (540, 1320), "peppercorn at arm's length · Sun ball 235 m away", 30, (235, 235, 245), w="Bold", stroke=3)
        text(img, (540, 1450), "a perfect eclipse", 60, (255, 255, 255), w="Black", stroke=5, a=ease((cov - 0.98) / 0.02))
        return

# ---- scale78: "moonball" — every moon in the Solar System squashed into one ball. The 20 largest moons (NASA/JPL mean radii, masses)
# hold > 99.9% of all moon material; the 7 giants (Ganymede, Titan, Callisto, Io, Moon, Europa, Triton) 96% of the volume.
# Own calc: volume 2.92e11 km³ = 1.79 × Mars (1.632e11), 27% of Earth; one ball 8,230 km wide (Mars 6,779 km); mass 6.39e23 kg = 99.6%
# of Mars (6.417e23) -> mean density 2.19 vs 3.93 g/cm³ (ice + rock vs rock + iron). Visual NEW: patchwork "moon ball" (numpy Voronoi of
# moon colours), the 7 giants in two rows at one scale, fly-in merge (radius grows by cube root of absorbed volume, counter), side by side
# with dimension lines + volume bars, hanging two-pan beam balance that settles level. Modes: hook/tail | giants | squeeze | mars | weigh.
MB_MOONS = [("Ganymede", 2634.1, (150, 140, 125)), ("Titan", 2574.7, (215, 160, 80)), ("Callisto", 2410.3, (105, 95, 85)),
            ("Io", 1821.6, (235, 205, 95)), ("Moon", 1737.4, (175, 175, 180)), ("Europa", 1560.8, (225, 210, 190)),
            ("Triton", 1353.4, (215, 185, 185))]
MB_BALL_KM = 8230.0; MB_MARS_KM = 6779.0
_mb = {}
def _mb_ball(r):
    key = ("ball", int(r))
    if key in _mb: return _mb[key]
    r = int(r); pad = 6; s = 2 * r + 2 * pad; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    nx, ny = (xx - s / 2) / r, (yy - s / 2) / r; rr = nx ** 2 + ny ** 2; nz = np.sqrt(np.clip(1 - rr, 0, 1))
    rng = np.random.default_rng(78); pts = rng.random((46, 2)) * 2 - 1
    cols = np.array([c for _, _, c in MB_MOONS] * 7, np.float32)[:46]
    dist = np.stack([(nx - px) ** 2 + (ny - py) ** 2 for px, py in pts], 0); idx = np.argmin(dist, 0)
    rgb = cols[idx]
    nz2 = np.asarray(Image.fromarray((rng.random((s // 8 + 1, s // 8 + 1)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC), np.float32) / 255
    rgb = rgb * (0.82 + 0.3 * nz2[..., None])
    srt = np.sort(dist, 0); edge = np.clip((srt[1] - srt[0]) / 0.004, 0, 1)
    rgb = rgb * (0.7 + 0.3 * edge[..., None])
    shade = np.clip((nx * -0.75 + ny * -0.35 + nz * 0.6) / 1.0, 0, 1) * 0.92 + 0.08
    rgb = rgb * shade[..., None]; a = np.where(rr <= 1, 255, 0).astype(np.float32)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8), "RGBA"); _mb[key] = im; return im
def _mb_mars(r):
    key = ("mars", int(r))
    if key in _mb: return _mb[key]
    sp = R.planet_sprite(int(r), (196, 92, 52)).copy(); s = sp.width
    rng = np.random.default_rng(79); lo = np.asarray(Image.fromarray((rng.random((9, 9)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC), np.float32) / 255
    arr = np.asarray(sp, np.float32).copy(); dark = (lo > 0.62)[..., None]
    arr[..., :3] = np.where(dark, arr[..., :3] * 0.72, arr[..., :3])
    yy, xx = np.mgrid[0:s, 0:s]; capd = np.sqrt((xx - s / 2) ** 2 + (yy - (s / 2 - r)) ** 2) / (r * 0.3); capw = (np.clip(1.0 - capd, 0, 1) ** 0.5 * 0.75)[..., None]
    arr[..., :3] = np.where((arr[..., 3] > 0)[..., None], arr[..., :3] * (1 - capw) + 235 * capw * np.clip(arr[..., :3].sum(-1, keepdims=True) / 300, 0.35, 1), arr[..., :3])
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA"); _mb[key] = im; return im
def _mb_moon(name, r):
    col = dict((n, c) for n, _, c in MB_MOONS)[name]
    return R.planet_sprite(max(2, int(r)), col)
def _mb_dim(img, x0, x1, y, lab, col, a=1.0):
    d = ImageDraw.Draw(img); c = mix((5, 7, 15), col, a)
    d.line([(x0, y), (x1, y)], fill=c, width=4)
    for x in (x0, x1): d.line([(x, y - 14), (x, y + 14)], fill=c, width=4)
    text(img, ((x0 + x1) / 2, y + 44), lab, 40, col, w="Black", stroke=4, a=a)
def _mb_pair(img, th, k, y=820, a=1.0, lab=True):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    rb, rm = MB_BALL_KM / 2 * k, MB_MARS_KM / 2 * k; xb = 90 + rb; xm = W - 90 - rm
    R.paste_c(img, _mb_ball(rb), xb, y, a); R.paste_c(img, _mb_mars(rm), xm, y + (rb - rm), a)
    if lab:
        _mb_dim(img, xb - rb, xb + rb, y + rb + 50, "8,230 km", acc, a); _mb_dim(img, xm - rm, xm + rm, y + rb + 50, "6,779 km", acc2, a)
        text(img, (xb, y - rb - 50), "EVERY MOON", 40, acc, w="Black", stroke=4, a=a); text(img, (xm, y + rb - 2 * rm - 50), "MARS", 40, acc2, w="Black", stroke=4, a=a)
    return xb, xm, rb, rm
def _mb_giants_layout(k):
    rows = [MB_MOONS[:4], MB_MOONS[4:]]; out = []
    for j, row in enumerate(rows):
        tot = sum(2 * rk * k for _, rk, _ in row) + 26 * (len(row) - 1); x = (W - tot) / 2; y = 650 + j * 420
        for n, rk, _ in row: rp = rk * k; out.append((n, x + rp, y, rp)); x += 2 * rp + 26
    return out
def moonball_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"):
        _mb_pair(img, th, 0.0559, y=800)
        text(img, (540, 1340), "bigger than Mars", 64, (255, 255, 255), w="Black", stroke=5)
        return
    if mode == "giants":
        k = 0.0477; lay = _mb_giants_layout(k)
        for i, (n, x, y, rp) in enumerate(lay):
            q = ease((t + 0.3 - i * dur * 0.09) / 0.45)
            if q <= 0: continue
            R.paste_c(img, _mb_moon(n, rp), x, y - 60 * (1 - q), q)
            text(img, (x, y + rp + 36), n, 32, (235, 235, 245), w="Black", stroke=3, a=q)
        qs = ease((t - dur * 0.72) / 0.5)
        if qs > 0:
            rg = random.Random(7); d = ImageDraw.Draw(img)
            for _ in range(140):
                x, y = rg.uniform(80, 1000), rg.uniform(1380, 1470); rr_ = rg.uniform(1.5, 5)
                d.ellipse([x - rr_, y - rr_, x + rr_, y + rr_], fill=mix((5, 7, 15), (190, 185, 175), qs))
            text(img, (540, 1340), "+ hundreds of small ones = 4%", 38, acc, w="Black", stroke=4, a=qs)
        return
    if mode == "squeeze":
        k = 0.0477; lay = _mb_giants_layout(k); cx, cy = 540, 880
        q = max(0.0, min(1.0, (t - 0.3) / max(0.8, dur * 0.78))); vol = 0.0; tot = sum(rk ** 3 for _, rk, _ in MB_MOONS)
        for i, (n, x, y, rp) in enumerate(lay):
            s0 = i * 0.1; u = easeio((q - s0) / 0.3)
            if u >= 1: vol += MB_MOONS[i][1] ** 3; continue
            R.paste_c(img, _mb_moon(n, rp * (1 - 0.35 * u)), lerp(x, cx, u), lerp(y, cy, u), 1.0 - 0.6 * u)
        small = ease((q - 0.85) / 0.15); vfrac = (vol / tot) * 0.96 + 0.04 * small
        rb = (MB_BALL_KM / 2 * k) * max(0.0, vfrac) ** (1 / 3)
        if rb > 2: R.paste_c(img, _mb_ball(rb), cx, cy)
        if vfrac > 0: text(img, (540, 1400), f"{MB_BALL_KM * max(0.0, vfrac) ** (1 / 3):,.0f} km wide", 70, acc, w="Black", stroke=5)
        return
    if mode == "mars":
        xb, xm, rb, rm = _mb_pair(img, th, 0.0559, y=720)
        q = easeio((t - 0.4) / max(0.8, dur * 0.6)); d = ImageDraw.Draw(img); x0, x1 = 110, 970
        for i, (lab, val, col) in enumerate((("VOLUME · EVERY MOON", 1.789, acc), ("VOLUME · MARS", 1.0, acc2))):
            yy = 1180 + i * 130; wv = (x1 - x0) * val / 1.9 * q
            text(img, (x0, yy), lab, 30, col, w="Black", stroke=3, anchor="lm")
            d.rounded_rectangle([x0, yy + 26, x0 + max(10, wv), yy + 76], 12, fill=mix((5, 7, 15), col, 0.9))
            text(img, (x0 + wv + 16, yy + 51), f"{val * q:.1f}×", 36, (255, 255, 255), w="Black", stroke=4, anchor="lm", a=q)
        return
    if mode == "weigh":
        cx, piv = 540, 560; arm = 360; settle = max(0.0, t - 0.3)
        ang = math.radians(14) * math.exp(-settle * 1.1) * math.cos(settle * 3.2)
        d = ImageDraw.Draw(img); wood = (205, 170, 110)
        d.polygon([(cx - 30, 1500), (cx + 30, 1500), (cx + 12, piv), (cx - 12, piv)], fill=(120, 100, 80))
        d.rectangle([cx - 160, 1490, cx + 160, 1515], fill=(120, 100, 80))
        ex = [(cx - arm * math.cos(ang), piv - arm * math.sin(ang)), (cx + arm * math.cos(ang), piv + arm * math.sin(ang))]
        d.line(ex, fill=wood, width=16); d.ellipse([cx - 20, piv - 20, cx + 20, piv + 20], fill=(240, 220, 160))
        k = 0.037; spr = [(_mb_ball(MB_BALL_KM / 2 * k), MB_BALL_KM / 2 * k, acc, "EVERY MOON", "6.39 × 10²³ kg"),
                          (_mb_mars(MB_MARS_KM / 2 * k), MB_MARS_KM / 2 * k, acc2, "MARS", "6.42 × 10²³ kg")]
        for (px, py), (sp, rp, col, lab, kg) in zip(ex, spr):
            pan_y = py + 330
            d.line([(px, py), (px - 150, pan_y)], fill=(200, 200, 210), width=3); d.line([(px, py), (px + 150, pan_y)], fill=(200, 200, 210), width=3)
            d.chord([px - 170, pan_y - 40, px + 170, pan_y + 40], 0, 180, fill=(170, 175, 190))
            R.paste_c(img, sp, px, pan_y - rp + 2)
            text(img, (px, pan_y + 90), lab, 36, col, w="Black", stroke=4); text(img, (px, pan_y + 140), kg, 34, (255, 255, 255), w="Black", stroke=4)
        qd = ease((t - dur * 0.6) / 0.5)
        text(img, (540, 1230), "ice 2.2 g/cm³  ·  rock and iron 3.9 g/cm³", 36, (235, 235, 245), w="Bold", stroke=3, a=qd)
        return

# ---- scale79: "pizza" — the Solar System shrunk to a 30 cm pizza: Neptune's orbit (30.07 AU radius) = the crust edge, so 1 AU = 4.99 mm.
# Own calc: Sun 1,391,400 km -> 46 µm (a human hair is ~50–100 µm); Earth 12,742 km -> 0.42 µm (E. coli is ~0.5 µm wide); Jupiter 4.7 µm;
# Earth's orbit radius 5.0 mm, Mars 7.6 mm, Jupiter 2.6 cm, Saturn 4.8 cm, Uranus 9.6 cm; Moon 12.8 µm from Earth; Voyager 1 (~173 AU,
# Jan 2027) 86 cm from the centre; Proxima Centauri (4.2465 ly) 1.34 km; Milky Way (100,000 ly) 31,500 km = 2.5 Earths.
# Visual NEW: numpy pizza (crust, sauce, cheese blotches, basil) with orbit rings, clipped lens: hair vs Sun; microscope field: Earth
# next to a rod bacterium with a 1 µm bar; continuous log zoom from a table to a town grid (1.34 km); galaxy with 2.5 Earth outlines.
# Modes: hook/tail | orbits | micro | far | galaxy.
PZ_C = (540, 1010); PZ_R = 380.0; PZ_AU = PZ_R / 30.07
PZ_ORB = [("Mercury", 0.387), ("Venus", 0.723), ("Earth", 1.0), ("Mars", 1.524), ("Jupiter", 5.203), ("Saturn", 9.537), ("Uranus", 19.19), ("Neptune", 30.07)]
_pz = {}
def _pz_pizza(r=PZ_R):
    key = int(r)
    if key in _pz: return _pz[key]
    r = int(r); s = 2 * r + 8; yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); dd = np.hypot(xx - s / 2, yy - s / 2) / r
    rng = np.random.default_rng(79)
    def nz(n, seed):
        g = np.random.default_rng(seed).random((n, n)); return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC), np.float32) / 255
    n1, n2, n3 = nz(10, 1), nz(34, 2), nz(90, 3)
    rgb = np.zeros((s, s, 3), np.float32)
    crust = (dd > 0.9) & (dd <= 1.0); sauce = dd <= 0.9
    rgb[crust] = (212, 150, 78); rgb = np.where(crust[..., None], rgb * (0.75 + 0.35 * n3[..., None]) * (1 - 0.25 * np.clip((dd - 0.95) / 0.05, 0, 1))[..., None], rgb)
    sc = np.array((178, 44, 30), np.float32); ch = np.array((250, 214, 120), np.float32)
    cheese = np.clip((n1 * 0.6 + n2 * 0.4 - 0.45) / 0.12, 0, 1)
    base = sc * (1 - cheese[..., None]) + ch * cheese[..., None]
    base = base * (0.85 + 0.25 * n3[..., None])
    rgb = np.where(sauce[..., None], base, rgb)
    im = Image.fromarray(np.dstack([rgb.clip(0, 255), np.where(dd <= 1.0, 255, 0)]).astype(np.uint8), "RGBA"); d = ImageDraw.Draw(im)
    rg = random.Random(79)
    for _ in range(9):
        a_ = rg.uniform(0, 2 * math.pi); rr = rg.uniform(0.25, 0.8) * r; x, y = s / 2 + rr * math.cos(a_), s / 2 + rr * math.sin(a_)
        L = r * 0.07; ang = rg.uniform(0, math.pi)
        d.ellipse([x - L, y - L * 0.5, x + L, y + L * 0.5], fill=(54, 130, 56, 255))
    _pz[key] = im; return im
def _pz_orbits(img, cx, cy, au, upto=8, a=1.0, lab=True, start=0):
    d = ImageDraw.Draw(img)
    for i, (n, r_) in enumerate(PZ_ORB[start:upto]):
        rp = r_ * au
        if rp < 2: continue
        K.dashed_circle(d, cx, cy, rp, mix((5, 7, 15), (255, 255, 255), 0.85 * a), 3 if rp > 30 else 2, step=5 if rp > 60 else 3)
def _pz_hair(L, y0, y1, col=(92, 60, 36)):
    d = ImageDraw.Draw(L); d.rectangle([0, y0, L.width, y1], fill=col + (255,))
    for x in range(-40, L.width + 40, 26): d.line([(x, y0), (x + 18, y1)], fill=(70, 44, 26, 255), width=2)
    d.line([(0, y0 + (y1 - y0) * 0.25), (L.width, y0 + (y1 - y0) * 0.25)], fill=(140, 100, 70, 255), width=3)
def _pz_hook(img, th, t, lens=True):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"])
    R.paste_c(img, _pz_pizza(), *PZ_C); _pz_orbits(img, *PZ_C, PZ_AU)
    d = ImageDraw.Draw(img); pul = 0.5 + 0.5 * math.sin(t * 5)
    d.ellipse([PZ_C[0] - 4, PZ_C[1] - 4, PZ_C[0] + 4, PZ_C[1] + 4], fill=(255, 240, 150))
    if lens:
        def draw(L):
            ImageDraw.Draw(L).rectangle([0, 0, L.width, L.height], fill=(236, 230, 214, 255))
            _pz_hair(L, 40, 180)
            _fs_sundisc(L, L.width // 2, 256, 46)
        _lensclip(img, (800, 500), 165, PZ_C, draw)
        text(img, (800, 420), "HAIR", 30, (255, 255, 255), w="Black", stroke=4)
        text(img, (800, 700), "SUN vs a HAIR", 36, acc, w="Black", stroke=4)
        text(img, (290, 470), "30 cm pizza", 46, (255, 255, 255), w="Black", stroke=4)
        text(img, (290, 530), "= Neptune's orbit", 36, acc2, w="Black", stroke=4)
def pizza_vis(img, v, th, t, dur, bp):
    acc, acc2 = tuple(th["accent"]), tuple(th["accent2"]); mode = v.get("mode", "hook")
    if mode in ("hook", "tail"): _pz_hook(img, th, t); return
    if mode == "orbits":
        R.paste_c(img, _pz_pizza(), *PZ_C); q = max(0.0, min(1.0, (t - 0.2) / max(0.8, dur * 0.7)))
        d = ImageDraw.Draw(img); order = [7, 6, 5, 4]; labs = {7: ("NEPTUNE · 15 cm", 0), 6: ("URANUS · 9.6 cm", 1), 5: ("SATURN · 4.8 cm", 2), 4: ("JUPITER · 2.6 cm", 3)}
        for j, i in enumerate(order):
            u = ease((q - j * 0.16) / 0.2)
            if u <= 0: continue
            rp = PZ_ORB[i][1] * PZ_AU; K.dashed_circle(d, *PZ_C, rp, mix((5, 7, 15), (255, 255, 255), u), 4, step=5)
            ang = -math.pi / 2 - 0.5 + j * 0.0; lx, ly = PZ_C[0] + rp * math.cos(ang), PZ_C[1] + rp * math.sin(ang)
            d.ellipse([lx - 8, ly - 8, lx + 8, ly + 8], fill=acc)
            text(img, (130, 420 + labs[i][1] * 52), labs[i][0], 38, acc, w="Black", stroke=4, anchor="lm", a=u)
        ul = ease((q - 0.7) / 0.25)
        if ul > 0:
            def draw(L):
                ImageDraw.Draw(L).rectangle([0, 0, L.width, L.height], fill=(170, 46, 32, 255)); c = L.width // 2; dl = ImageDraw.Draw(L); au = 17.0
                for n, r_ in PZ_ORB[:4]:
                    K.dashed_circle(dl, c, c, r_ * au, (255, 255, 255), 3, step=4)
                dl.ellipse([c - 5, c - 5, c + 5, c + 5], fill=(255, 235, 140))
                ex = c + au; dl.ellipse([ex - 5, c - 5, ex + 5, c + 5], fill=(120, 200, 255))
                dl.line([(c, c + 60), (c + au, c + 60)], fill=(255, 255, 255), width=4)
            _lensclip(img, (800, 760), 150, PZ_C, draw, a=ul)
            text(img, (800, 940), "EARTH · 5 mm out", 36, acc2, w="Black", stroke=4, a=ul)
        return
    if mode == "micro":
        c = (540, 900); lr = 420; k = 200.0  # px per micron
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([c[0] - lr, c[1] - lr, c[0] + lr, c[1] + lr], fill=(196, 214, 222, 255)); img.alpha_composite(lay)
        rng = random.Random(9); dd = ImageDraw.Draw(img)
        for _ in range(60):
            x, y = rng.uniform(c[0] - lr * 0.8, c[0] + lr * 0.8), rng.uniform(c[1] - lr * 0.8, c[1] + lr * 0.8); rr = rng.uniform(2, 6)
            dd.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(176, 196, 206))
        bw, bl = 0.5 * k, 2.0 * k; bx, by = c[0] - 40, c[1] + 110; wob = math.sin(t * 1.3) * 6
        dd.rounded_rectangle([bx - bl / 2, by - bw / 2 + wob, bx + bl / 2, by + bw / 2 + wob], int(bw / 2), fill=(96, 170, 110), outline=(50, 110, 70), width=5)
        for fx in range(-3, 4):
            x0 = bx + fx * 50; dd.line([(bx + bl / 2, by + wob), (bx + bl / 2 + 60 + 20 * math.sin(t * 4 + fx), by + wob + fx * 14)], fill=(70, 120, 80), width=2)
        er = 0.42 * k / 2; R.paste_c(img, R.earth_sprite(int(er), glow=None), c[0] + 130, c[1] - 170)
        text(img, (c[0] + 130, c[1] - 170 - er - 34), "EARTH · 0.4 µm", 34, (255, 255, 255), w="Black", stroke=5)
        text(img, (bx, by + bw / 2 + 50), "bacterium · 0.5 µm wide", 34, (255, 255, 255), w="Black", stroke=5)
        dd.line([(c[0] - 250, c[1] - 300), (c[0] - 250 + k, c[1] - 300)], fill=(20, 24, 40), width=6)
        text(img, (c[0] - 250 + k / 2, c[1] - 262), "1 µm", 32, (255, 255, 255), w="Black", stroke=4)
        dd.ellipse([c[0] - lr, c[1] - lr, c[0] + lr, c[1] + lr], outline=(60, 62, 74), width=22)
        text(img, (540, 1400), "the same width as a germ", 56, (255, 255, 255), w="Black", stroke=5)
        return
    if mode == "far":
        q = easeio((t - 0.4) / max(0.8, dur * 0.8))
        s = math.exp(lerp(math.log(4.0), math.log(780.0 / 134000.0), q))  # px per cm
        cx, cy = 150, 930; d = ImageDraw.Draw(img)
        blk = 10000.0 * s
        a_ = max(0.0, min(1.0, (1100 - blk) / 500))
        if blk > 12 and a_ > 0.02:
            for i in range(-1, int((W - cx) / blk) + 2):
                for j in range(int((380 - cy) / blk) - 1, int((1460 - cy) / blk) + 2):
                    x0, y0 = cx + i * blk - blk * 0.5, cy + j * blk - blk * 0.5
                    if 380 < y0 and y0 + blk < 1470: d.rectangle([x0 + blk * 0.12, y0 + blk * 0.12, x0 + blk * 0.88, y0 + blk * 0.88], fill=mix((5, 7, 15), (48, 54, 70), a_))
        tw, thh = 60 * s, 40 * s
        if tw > 3: d.rounded_rectangle([cx - tw, cy - thh, cx + tw, cy + thh], max(1, int(4 * s)), fill=(110, 78, 52))
        pr = 15 * s
        if pr > 3: R.paste_c(img, _pz_pizza(pr), cx, cy)
        else:
            d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 200, 90)); K.dashed_circle(d, cx, cy, 26 + 3 * math.sin(t * 5), acc, 3)
            text(img, (cx + 10, cy + 70), "THE PIZZA", 32, acc, w="Black", stroke=4)
            text(img, (cx + 10, cy + 110), "(whole solar system)", 26, (230, 230, 240), w="Bold", stroke=3)
        vx = cx + 86.3 * s
        if vx < W - 20:
            d.ellipse([vx - 7, cy - 7, vx + 7, cy + 7], fill=(255, 255, 255))
            if s > 1.0: text(img, (vx, cy - 60), "VOYAGER 1 · 86 cm", 30, (255, 255, 255), w="Black", stroke=3)
        px = cx + 134000.0 * s
        if px < W - 40:
            gl = 0.5 + 0.5 * math.sin(t * 6); d.ellipse([px - 8 - 4 * gl, cy - 8 - 4 * gl, px + 8 + 4 * gl, cy + 8 + 4 * gl], fill=acc2)
            text(img, (px, cy - 70), "NEXT STAR", 36, acc2, w="Black", stroke=4)
        dist_cm = min(134000.0, (W - 60 - cx) / s)
        lab = f"{dist_cm:,.0f} cm" if dist_cm < 100 else (f"{dist_cm / 100:,.0f} m" if dist_cm < 100000 else f"{dist_cm / 100000:.2f} km")
        d.line([(cx, 1380), (min(px, W - 60), 1380)], fill=(230, 230, 240), width=4)
        text(img, (540, 1440), lab, 56, (255, 255, 255), w="Black", stroke=5)
        return
    if mode == "galaxy":
        gd = 760; gal = _galface().copy(); arr = np.asarray(gal, np.float32)
        arr[..., 3] = np.clip(255 * (np.clip(arr[..., 3] * 3, 0, 255) / 255) ** 0.6, 0, 255)
        gal = Image.fromarray(arr.astype(np.uint8), "RGBA").resize((int(gd * gal.width / (2 * DC_R)),) * 2, Image.LANCZOS)
        gc = (540, 1000); qa = ease((t - 0.2) / 0.6); R.paste_c(img, gal, *gc, qa)
        er = gd / 2 / 2.476; d = ImageDraw.Draw(img); qe = ease((t - dur * 0.35) / 0.5)
        for i in range(3):
            xx = gc[0] - gd / 2 + er + i * 2 * er
            if i == 2 and qe > 0:
                K.dashed_circle(d, xx, gc[1], er, mix((5, 7, 15), acc2, qe * 0.3), 3)
            elif qe > 0: K.dashed_circle(d, xx, gc[1], er, mix((5, 7, 15), acc2, qe), 5)
        R.paste_c(img, R.earth_sprite(int(er * 0.62)), 540, 470, qe)
        text(img, (540, 470 + er * 0.62 + 40), "(Earth, for scale)", 30, (220, 225, 240), w="Bold", stroke=3, a=qe)
        text(img, (540, 1440), "2.5 Earths across", 60, acc2, w="Black", stroke=5, a=qe)
        return


def tts(beats, outdir, voice):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(R.HERE, "models/kokoro.onnx"), os.path.join(R.HERE, "models/voices.bin"))
    speed = float(os.environ.get("SPEED", "1.05")); durs, chunks = [], []
    for i, b in enumerate(beats):
        cache = os.path.join(outdir, f"beat_{i:02d}.wav"); key = f"{voice}|{speed}|{b['say']}"
        if os.path.exists(cache) and open(cache + ".txt").read() == key: a, sr = sf.read(cache, dtype="float32")
        else:
            a, sr = k.create(b["say"], voice=voice, speed=speed, lang="en-us"); sf.write(cache, a, sr); open(cache + ".txt", "w").write(key)
        lead = 0.0 if i == 0 else 0.08  # hook starts on frame 0
        a = np.concatenate([np.zeros(int(sr * lead)), a, np.zeros(int(sr * (0.15 if i == len(beats) - 1 else 0.3)))]).astype(np.float32)
        chunks.append(a); durs.append(len(a) / sr)
    audio = np.concatenate(chunks); audio = audio / max(1e-6, np.abs(audio).max()) * 0.89
    tt = np.arange(len(audio)) / sr
    drone = (np.sin(2 * np.pi * 41 * tt) * 0.5 + np.sin(2 * np.pi * 61.5 * tt) * 0.3 + np.sin(2 * np.pi * 82.3 * tt) * 0.2) * 0.035
    audio = (audio + drone).astype(np.float32); audio /= max(1.0, np.abs(audio).max() / 0.95)
    sf.write(os.path.join(outdir, "voice.wav"), audio, sr)
    return durs

def main():
    m = load(sys.argv[1]); outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
    if "--preview" in sys.argv:
        durs = [6.0] * len(m.BEATS); arr = schedule(m.BEATS, durs)
        for i in range(len(m.BEATS)):
            for k2, tt in enumerate((0.0, 5.5)):
                frame(m, durs, i * 6 + tt, [], arr).convert("RGB").save(os.path.join(outdir, f"prev_{i:02d}_{k2}.jpg"), quality=80)
        print("preview ok"); return
    durs = tts(m.BEATS, outdir, os.environ.get("VOICE", "af_heart"))
    json.dump(durs, open(os.path.join(outdir, "durs.json"), "w")); total = sum(durs); print("total", round(total, 1), "s")
    arr = schedule(m.BEATS, durs); chunks = []; acc = 0
    for b, d in zip(m.BEATS, durs): chunks += K.caption_chunks(b["say"], acc - (0.2 if acc == 0 else 0), d); acc += d
    out = os.path.join(outdir, "scale.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", os.path.join(outdir, "voice.wav"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(total * FPS)):
        p.stdin.write(frame(m, durs, f / FPS, chunks, arr).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print("ok", out)

if __name__ == "__main__":
    main()
