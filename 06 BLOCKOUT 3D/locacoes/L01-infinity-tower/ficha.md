# L01 — Infinity Tower (a torre de Magaiver)

A torre de Magaiver: o Infinity Tower com 160 m, elevador panorâmico e presidência de vidro no último andar.

**Cenas:** 01 a 05

**Vista de cima:** `dados/cidade/recortes/` (pasta de trabalho): `lote-da-torre.jpg`

## Medidas

| O quê | Medida |
|---|---|
| Infinity Tower | contorno do bloco 444 da base: 2.224 m², 211 m de perímetro, 75 × 40 m, eixo a 334°. Térreo de 8 m + 32 andares de 4,5 m + último andar de 8 m = **160 m**. O andar k começa em 8 + 4,5 × (k − 1): o 10 a 48,5 m, o 33 (presidência) a 152 m |
| Recorte da ponta norte | boca com centro em (−4,5, 42), de 25 a 28 m de largura, 11 m no fundo, 6 m de profundidade, virada para 334° |
| Queda da torre | gira pela borda de sudoeste do andar 10, em (−4,6, 1,9, 48,5), para o rumo 230°. Encosta no New Century aos 58,6° e assenta em 60°. O prédio vizinho de 85 m (bloco 442) só seria tocado aos 68° |
| Onde Magaiver pode voltar para dentro | andares 27 a 33: são os que, tombados, terminam em cima do New Century. No 28, a laje acaba de 2 a 9 m acima do telhado |

## Comportamento

Linha = número da linha na aba Locações da planilha de decisões. Números com dois-pontos são linhas da escaleta v1.0.

| Linha | Elemento | O que acontece | De onde vem | Marcador | Quem causa | Resposta do Mestre |
|---|---|---|---|---|---|---|
| 2 | Fachada espelhada | A câmera 9:16 sobe por ela até o elevador; a 16:9 abre a cidade. | Cena 01, :71 | antes de `C01_entra` | — | pergunta da sessão de câmeras |
| 3 | Elevador panorâmico | De vidro, no recorte da ponta norte, de frente para a Soberana. Magaiver sobe por ele até o andar da presidência; pela vista chegam a tempestade e a Soberana. | Cena 01, :72 e :74; mudado pelo Mestre; pergunta 23 | `C01_entra`, `C01_sobe` | — | Decidido pelo Mestre (19/12/2026): ela vem do norte; o elevador sobe nesse recorte |
| 4 | Corredor e antessala | Janelas enormes, pé-direito de 3 m, madeira; “a sala começa a ficar ainda menor”. | Cena 02, :80, :82 e :86 | `C02_corredor` | — | pergunta da R07 |
| 5 | Andar da presidência | O último andar inteiro é da presidência, de Magaiver, com pé-direito de 8 m, no desenho do Infinity Tower e na decoração da Publicis · Le Truc. O teto fica sem área externa e leva heliponto. | Cena 03, :93; mudado pelo Mestre em 19/12/2026 | `C03_presidencia` | — | Decidido pelo Mestre (19/12/2026): sem jardim na cobertura; teto com heliponto; último andar todo da presidência |
| 6 | Janela da sala | A cabeça principal entra por ela. | Cena 04, :108 | `C04_janela` | Cabeça principal | Confirmado pelo Mestre (19/12/2026) |
| 7 | Vidro da sala | Magaiver puxa a secretária e salta por ele. | Cena 04, :109 | `C04_salto` | Magaiver | Confirmado pelo Mestre (19/12/2026) |
| 8 | Torre inteira | Três cabeças atacam por baixo; a quarta e a quinta, o meio. Ela desaba em várias partes. Referência principal: vídeo 1, de 4:32 a 5:39 (REFERENCIAS-DE-CENA.md). | Cena 04, :108 e :109 | `C04_mordida`, `C04_tombo` | Soberana (quais cabeças: o texto não diz) | Confirmado pelo Mestre (19/12/2026) |
| 9 | Fachada de vidro inclinada | Magaiver e a secretária deslizam por ela, com gente, mesas e computadores voando em volta. | Cena 04, :109 | `C04_salto` | Desabamento | Confirmado pelo Mestre (19/12/2026) |
| 10 | Interior da torre | Uma cabeça atravessa de um lado a outro e sai na frente de Magaiver, de boca aberta. | Cena 04, :111 | `C04_travessia` | Uma das cabeças (qual: o texto não diz) | Confirmado pelo Mestre (19/12/2026) |
| 11 | Escritórios | Magaiver desliza por dentro, desviando de mesas e impressoras; colegas deslizam, e ele não os alcança. | Cena 05, :117 e :118 | `C05_escritorios` | Desabamento | pergunta da R07 |
| 12 | Torre partida | Encosta no prédio ao lado. | Cena 05, :119 | `C05_encosto` | Soberana | Confirmado pelo Mestre (19/12/2026) |
| 42 | Primeiro olhar | Deise vê a Soberana primeiro; depois, Magaiver. Assim que ele a vê, a cabeça principal e todas as outras olham direto para ele. | Cena 03, :96 e :100; mudado pelo Mestre | `C03_deise_ve`, `C03_magaiver_ve`, `C03_olhar` | Soberana | Decidido pelo Mestre (19/12/2026) |
| 43 | Altura | Cerca de 160 m, com a forma do prédio real e cerca de dez andares a mais. O real tem 118 m. | Pedido do Mestre (não está na escaleta) | — | — | Decidido pelo Mestre (19/12/2026) |

## Perguntas guardadas

- 23 (R06), respondida em 19/12/2026: ela vem do norte; o elevador sobe no recorte da ponta norte, de frente para ela
- 27 (R06), revista pelo Mestre em 19/12/2026: sem área externa; teto com heliponto; o último andar inteiro é a presidência de Magaiver
- 24 (R08): ponto de quebra da torre
- 30 (R12): quais cabeças atacam, e onde
- 31 (R12): onde fica a Deise depois da queda
