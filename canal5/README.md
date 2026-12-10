# Canal 5 — "E se você fosse…" (Shorts POV animal, PT-BR)

Plano completo: `plano.md`. Controle (animais usados, fontes, métricas, decisões): `controle.md`.

## Como um vídeo é feito
Tudo por código, custo zero: voz neural brasileira (Microsoft, via edge-tts, com tempo por palavra; atrás de proxy, o motor usa o certificado de `SSL_CERT_FILE` — funciona com edge-tts antigo e com o 7.2+), desenho 2D vetorial em Python (PIL), trilha e efeitos sintetizados.

```
canal5/
  pipeline/engine.py      motor: voz + tempos por palavra, legendas, HUD, etiquetas, Visão do Bicho, áudio, render paralelo
  pipeline/art.py         kit de desenho (superamostragem, setas, etiquetas, gradientes, olho composto, visão noturna)
  pipeline/audio.py       trilha (marimba/pluck), efeitos (whoosh, vento, tic, baque, zumbido…) e mixagem
  pipeline/scenes/*.py    cenas de cada episódio (uma função por cena: fn(ctx, lt) -> imagem 1080x1920)
  pipeline/compilacao.py  longo COMPILAÇÃO de domingo (16:9): abertura, pontes e ranking narrados + Shorts com painéis da marca
  pipeline/scenes/common.py  peças reaproveitáveis (calçada portuguesa, nuvens, borrão de movimento)
  fonts/                  Anton + Montserrat (licença OFL junto)
  assets/emoji/           emojis Noto (Apache 2.0) usados nas etiquetas
  dNNx-animal/            um episódio: script.json -> video.mp4, capa.jpg, legendas.srt, timeline.json, publish.draft.json
```

### Passo a passo de um episódio novo
1. Copiar `d01a-formiga/script.json` para `dNNx-animal/script.json` e reescrever: `beats` (uma frase por item; `*palavra*` = destaque amarelo; `scene` = id da cena; o último beat leva `"payoff": true` e `"pause_before": 0.3`), `scenes` (HUD, etiquetas com `at` = palavra que dispara, SFX, `vision`), `say_map` (só para a voz Kokoro; a voz neural lê números e unidades sozinha), `music` (bpm/tom/semente diferentes a cada vídeo), `publish` e `sources`.
2. Criar `pipeline/scenes/<animal>.py` com uma função por id de cena. `ctx.wt("palavra")` dá o instante (s) em que a palavra é falada dentro da cena, para sincronizar a animação com a narração.
3. Capa v2 (21/11): no módulo da cena, `cover_bg(cv)` = cenário do gancho SEM o bicho e `cover_sprite(cv)` = o bicho sozinho, grande, fundo transparente (modelos em `scenes/formiga.py` e `scenes/lagartixa.py`). No script.json, `cover`: `t`, `focus` = [x, y] do ponto do cenário que vai para `at`, `zoom`, `at` = centro do bicho na capa (~540, 1150), `title` = 2 linhas curtas com o bicho entre `*asteriscos*` (amarelo), `hook` = chip de 2–4 palavras (ex. "QUEDA DE 90 METROS"), `sprite_s` (tamanho), `sprite_rot` (graus), `you` = [x, y] da cabeça (seta do selo VOCÊ), `you_side` = "left"/"right". O motor desfoca o cenário, põe raios de luz atrás, recorta o bicho com contorno branco e sombra, faixa "E SE VOCÊ FOSSE…" no topo e "NA PELE DE" embaixo. Sem `cover_sprite` no módulo, cai na capa antiga (quadro do vídeo + anel). Refazer só a capa, sem voz: `python3 -I canal5/pipeline/engine.py canal5/dNNx-animal --cover`.
4. Revisar sem gerar vídeo: `python3 -I canal5/pipeline/engine.py canal5/dNNx-animal --sheet` (folha de contato em `.cache/sheet.png`) e `--stills 0,12.5` (quadros em tamanho real).
5. Render: `python3 -I canal5/pipeline/engine.py canal5/dNNx-animal` (~3 min no Mac com 8 núcleos).
6. Publicar: copiar `publish.draft.json` para `publish.json` (o `channel_id` e o `publish_at` vêm do bloco `publish` do script.json; A 12:00, B 19:00, com `-03:00`). O robô do servidor publica **qualquer** `publish.json` que chegar na `main`.
7. Atualizar `controle.md`.

### Longo ORIGINAL (16:9, modo horizontal do motor)
- Pasta `longo-AAAAMMDD/` com `script.json` igual ao dos Shorts + `"format": "long"`. O motor liga o modo horizontal sozinho (variável `CANAL5_LONG=1` antes de importar `art.py`): `W, H = 1920, 1080` para o motor e para as cenas; legenda embaixo, HUD no canto, etiqueta no topo. Os Shorts não mudam.
- Cenas num módulo próprio (ex.: `scenes/krill_longo.py`), uma função por TIPO de cena; no script.json cada cena aponta para a função com `"fn"` e escolhe a variação com `"v"` (assim 60 cenas usam ~30 funções). Dá para importar peças de um Short (ex.: `krill`, `whale_side` de `scenes/krill.py`): elas desenham em coordenadas e se adaptam ao tamanho.
- `"chapters": [{"scene": null, "title": "Abertura"}, {"scene": "ch1", "title": "1. ..."}]` gera os capítulos (mm:ss) no lugar de `{CAPITULOS}` na descrição.
- Miniatura: `thumbnail.jpg` 1280×720 (bicho grande recortado + objeto gigante no `cover_bg` + 2–4 palavras de `"thumb": {"words", "at", "sprite_s", "sprite_rot", "text_side", "size"}`). Só vai para o publish com `"publish": {"thumbnail": true}` (canal verificado).
- `publish.draft.json` sai com `"kind": "long"`. Se o vídeo passar de ~95 MB, o motor corta em `video.part00`, `video.part01`… (90 MiB cada, o robô junta) e apaga o `video.mp4`.
- Revisão: `--sheet` (folha de contato 16:9, pode ficar alta: corte em partes para olhar) e `--stills`. Render de ~8 min leva ~30–40 min com 4 núcleos.

### Short extra cortado de um longo
- Pasta `xNN-animal-tema/` (ex.: `x01-krill-encolhe/`), igual a um Short normal, com cenas verticais novas para o trecho escolhido (as cenas do longo são 16:9). No bloco `publish`: `"related_key": "<key do longo>"` (o motor copia para o publish.draft.json; o robô só aplica com o canal verificado) e `publish_at` às 15:00.

### Longo COMPILAÇÃO (domingo, 16:9) — `pipeline/compilacao.py`
- Pasta `longo-AAAAMMDD/` com `comp.json` (modelo: `longo-20261206/comp.json`): `key`, `tts` (mesma voz), `music`, `intro.text` (frases da abertura de 15–20 s; `*palavra*` = amarelo na legenda), `items` na ordem do vídeo (o 1º = Short com maior "continuaram assistindo"; cada um com `dir`, `name`, `chapter` e `bridge` = 1–3 frases da ponte de 5–10 s ligando um bicho ao próximo), `outro.ranking` (3º, 2º, 1º com `dir` e `at` = palavra da narração que faz a capa aparecer) + `outro.text` (ranking + pergunta, sem despedida) e `publish` (descrição com `{CAPITULOS}`; `"thumbnail": true` só com o canal verificado).
- O que faz: narra abertura, pontes e final com a voz dos Shorts (edge-tts, legenda palavra a palavra embaixo), desenha essas telas na marca (fundo teal/azul, capas dos Shorts) e põe cada Short inteiro no centro (608×1080) com painéis laterais: "NA PELE DE", capítulo N/total, nome do animal, bolinhas de progresso; do outro lado "E SE VOCÊ FOSSE…" e o HUD de escala do `script.json` do Short. Capítulos mm:ss automáticos (Abertura, 1 por Short, Ranking). Saída: `video.mp4` (ou `video.partNN` acima de ~95 MB), `publish.draft.json` com `"kind": "long"`, `legendas.srt` (só a narração nova) e `timeline.json`.
- Revisão sem render: `python3 -I canal5/pipeline/compilacao.py canal5/longo-AAAAMMDD --sheet` (gera a voz, imprime os capítulos e salva telas e painéis em `.cache/`). Render: sem `--sheet` (~10–15 min para 9 min de vídeo).
- Precisa do `video.mp4` de cada Short: por isso a limpeza só apaga os mp4 depois que a compilação foi publicada.

### Regras que o motor já cumpre
- 1080×1920, 30 fps, H.264 + AAC; volume final ≈ −16 dB médio.
- Legenda queimada a ~62% da altura, 1–3 palavras, palavra a palavra; destaque amarelo; números 1,3× maiores.
- HUD de escala no topo ("VOCÊ: 5 mm · PRÉDIO: 90 m"), etiqueta da cena logo abaixo (máx. 1 emoji por vídeo).
- Troca de cena com "soco" de zoom + flash curto + 1 SFX; trilha a −20 dB; 0,3 s de silêncio antes do payoff.
- `vision: {"type": "compound"}` aplica o olho composto; outras visões (noturna, UV, térmica, sonar) ficam na própria cena (`art.night_reveal` é a primeira).

### Sobre a capa no YouTube
Shorts aceitam miniatura enviada no Studio (botão "Enviar arquivo" da página de edição, 9:16), mas só com o canal verificado por telefone (visto em 21/11: "Para adicionar miniaturas personalizadas, confirme seu número de telefone"). O `publish.draft.json` já sai com `"thumbnail": "capa.jpg"`: o robô guarda uma cópia da capa no servidor e, depois do envio do Short, sobe a miniatura na página de edição. Enquanto o canal não for verificado, ele tenta de novo a cada 6 h sem gastar tentativa (o mesmo vale para fixar o comentário). Em vídeos longos, a miniatura sobe no próprio envio.
