# Série "Na Pele da História" — rotina

Shorts em 1ª pessoa do canal "Na Pele De" (UCO5Fa5_HJxd-aeTiyQcw0Sw): quem assiste vive um momento decisivo como um bicho famoso ou personagem histórico. É uma série EXTRA. Os vídeos de bicho não mudam em nada e vêm sempre primeiro.

## Quando rodar (horário de Brasília)
Roda dentro da tarefa diária dos bichos, DEPOIS que eles foram entregues (push feito) ou dispensados ("já adiantado").
1. Datas da série: TERÇA, QUINTA e SÁBADO às 19:00. Exceção: a estreia (m01) sai na quarta 30/12/2026.
2. Olhe os `publish_at` de `momentos/*/publish.json`. Se AMANHÃ for data da série e ainda não houver episódio marcado para amanhã, produza 1. Senão, termine esta parte sem fazer nada.
3. Só 1 episódio por dia. Se um dia falhar, não acumule: o episódio vai para a próxima data da série (ajuste o `publish_at`).
4. Se a data já tiver vídeo de bicho às 15:00, tudo bem. Se já tiver outro Short às 19:00, passe para a próxima data.

## Fila (nesta ordem)
| # | Pasta | Personagem | O que já existe |
|---|---|---|---|
| 1 | m01-laika | Laika (1957) | roteiro, cenas e capa prontos: só gerar voz e renderizar |
| 2 | m02-balto | Balto (1925) | roteiro pronto; faltam cenas, efeitos e etiquetas |
| 3 | m03-dompedro | D. Pedro I (1822) | roteiro pronto; faltam cenas, efeitos e etiquetas |
| 4 | m04-cherami | Cher Ami, pombo-correio (1918) | só a ideia: checar os fatos (historiadores discutem parte da lenda) |
| 5 | m05-gagarin | Yuri Gagarin (1961) | só a ideia: ejetou e desceu de paraquedas, separado da nave |
| 6 | m06-titanic | Frederick Fleet, vigia do Titanic (1912) | só a ideia: sem binóculo, poucos segundos |
Reserva: Neil Armstrong, Santos Dumont, Howard Carter, Ham (o chimpanzé), Togo.

**Depois do 6º episódio:** não comece o 7º antes de conferir os resultados. Continua se 2 ou mais dos 6 passarem de 3.000 views, ou se 2 ou mais tiverem 70% ou mais de porcentagem visualizada (só vale com 500 views ou mais e 72 h no ar). Se ainda faltar dado, espere. Se não passar, pare a série e avise o Helio no relatório.

## Regras de conteúdo
- NUNCA celebridade viva. Personagem histórico morto há muito tempo ou bicho. Evite quem tem herdeiros ativos na imagem (ex.: Senna, Pelé). Nada de política atual.
- Personagem humano: mostre mãos, roupa, objetos e o que ele vê. Sem retrato realista e sem imitar a voz.
- Não invente falas. Só use frase registrada em fonte. Pensamentos em 1ª pessoa ficam no que as fontes sustentam.
- Cada fato precisa de 2 fontes confiáveis. Se elas divergirem, use a versão segura ou diga "contam que". Corrija o roteiro pronto se achar erro.
- Tragédia com respeito: não mostre morte, sangue nem sofrimento.
- Formato curto: 32–40 s, 90–110 palavras, frases com até 12 palavras, imagem forte e movimento no quadro 0, cena nova a cada 3–5 s, 1 cena de sentido ("VISÃO: ..."), fato pouco conhecido antes do fim, última frase emendando na primeira.
- Cenário, paleta, abertura e capa diferentes dos últimos 3 vídeos do canal.
- Descrição: contexto, pergunta, fontes e "Reconstituição em 1ª pessoa baseada em registros históricos. Narração com voz sintética; roteiro e animação próprios.", com 3 a 5 hashtags, sempre com #esevocefosse. `pinned_comment` sem emoji.

## Como produzir
1. Ambiente: `bash canal5/setup.sh` (se ainda não rodou). Voz: a mesma dos bichos. Se ela falhar 2 vezes, pare sem entregar; nunca troque de voz.
2. `momentos/mNN-nome/script.json` no formato do motor (modelo completo: m01-laika). Key: `npd-mNN-nome`. NUNCA use key "c5-".
3. Cenas em `momentos/cenas/<scene_module>.py` (modelo: laika.py): uma função por cena + `cover_bg(cv)` e `cover_sprite(cv)`. Pode reaproveitar `scenes.*` e `art` do canal5, sem alterar nada lá.
4. A legenda fica em y ≈ 1080–1200: rosto e informação importante ficam acima de 1050 ou abaixo de 1300. O alto da tela (até 440) é do HUD e da etiqueta.
5. Na raiz do repositório: `python3 -I momentos/render.py momentos/mNN-nome --cover` e `--sheet`. ABRA capa.jpg e .cache/sheet.png, corrija e só então renderize (mesmo comando, sem opção).
6. Confira a duração (32–40 s) e o último quadro igual ao primeiro. Copie publish.draft.json para publish.json.
7. Valide: `python3 -c "import sys; sys.path.insert(0,'server/publisher'); import manifest as m; from pathlib import Path; i,e=m.discover(Path('.')); print([x.key for x in i if x.key.startswith('npd-m')]); print('ERROS:', [x for x in e if 'momentos' in x])"`. ERROS tem de estar vazio.

## Entrega
- Preencha uma linha em `momentos/controle.md`; anote ali também views e % visualizada dos episódios com 48 h ou mais (server-data/metrics).
- Commit SEPARADO do dos bichos: `git add momentos/`, commit em português, `git fetch origin main && git rebase origin/main`, push na main (até 3 tentativas). O robô do servidor publica sozinho.
- Depois que o episódio aparecer como "published" em server-data/published.json e já tiver ido ao ar, apague o video.mp4 dele na rodada seguinte da série.
- Facebook e TikTok: mesma regra e mesmos bloqueios dos bichos.
- Relatório: 1 bullet a mais no relatório do dia (qual episódio, horário e resultado dos anteriores).
