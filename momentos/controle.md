# Série "Na Pele da História" — controle

| Ep. | Personagem | Status | Duração | Palavras | Paleta / abertura | Views 48 h | % visualizada | Inscritos |
|---|---|---|---|---|---|---|---|---|
| m01 | Laika | enviado ao YouTube, sai 30/12/2026 19:00 | 37,0 s | 99 | noite azul + laranja / olhando o foguete | | | |
| m02 | Balto | agendado 31/12/2026 19:00 | 36,8 s | 97 | nevasca branco-gelo e lavanda + âmbar, Nome vermelho-celeiro / Balto puxando de frente na nevasca | | | |
| m03 | D. Pedro I | agendado 02/01/2027 19:00 | 35,3 s | 94 | fim de tarde pêssego-limão, estrada vermelho-tijolo, mula baia, museu vinho e ouro / POV em cima da mula procurando um mato | | | |

## Decisões
- 28/12/2026 — série criada como extra dos vídeos de bicho. Render de teste do m01 aprovado (36,5 s com tempo de voz simulado; a duração final depende da voz real).
- 29/12/2026 — m01 Laika: voz real gerada (Thalita, 1ª tentativa), folha de contato revisada (quadro final = inicial), render de 37,0 s; publish.json entregue para 30/12 19:00.
- 30/12/2026 — m02 Balto: a quinta 31/12 é data da série e estava vazia (o plano anterior pulava para 02/01), então o Balto entrou em 31/12 19:00 e o D. Pedro I subiu para sábado 02/01. Fatos conferidos (HISTORY; NEH "Dog vs. Airplane"; Smithsonian; Linda Hall Library): 1.085 km, 20 condutores, ~150 cães, trecho de Kaasen/Balto ~85 km (53 milhas), Kaasen disse que não via nem os cães, estátua no Central Park em 1925, Togo/Seppala 146 km com o soro (91 milhas; 420 km contando a ida). Condutor só de costas, sem rosto. Cenas em `momentos/cenas/balto.py`; voz Thalita na 1ª tentativa; 36,8 s, quadro final = inicial.
- 01/01/2027 — m03 D. Pedro I produzido para sábado 02/01 19:00 (voz Thalita na 1ª tentativa; 35,3 s; quadro final = inicial). Roteiro corrigido: "amassei o papel e pisei" virou "Contam que amassei o papel e pisei em cima" (o detalhe de pisar vem só do relato do padre Belchior; as outras fontes falam da mula, da dor de barriga, das cartas e do grito), e "roupa suja por farda" virou "roupa de viagem por gala" (o que as fontes sustentam). Personagem sem rosto: POV, mãos, botas, casaco; na capa e na cena da mula só de costas sob o chapéu. Cenas em `momentos/cenas/dompedro.py`. Laika: 941 views e 67,9% visualizada em ~14 h (31/12, ainda sem 48 h); Balto ainda sem dado no Studio. Apagado o video.mp4 do m02 Balto (publicado e no ar desde 31/12; o do m01 já tinha saído).
