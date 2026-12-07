# Dossiê Gemini Neon: vídeos e cenas de cada referência

Pesquisa de 06/12/2026. Cada vídeo foi assistido inteiro, com imagem e som, pelo Gemini (`assistir.py`, pela endereço de página (URL) do vídeo). Nenhum fotograma foi extraído. A prova de que o vídeo foi visto até o fim (duração total e último evento) está em `assistidos.jsonl` e na planilha.

Critério: a cena que cada referência do dossiê descreve (luz quente ou natural, casas, desejo ou romance entre adultos), sem prender ao padrão "romance, interior, hora mágica".

## Arquivos

- `links-resolvidos.tsv`: os 66 links do dossiê, abertos. Só 1 leva a vídeo (O Conformista, trailer 4K no YouTube). Os demais são Wikipedia, revistas, museus e fabricantes.
- `candidatos-youtube.tsv`: 400 resultados de busca no YouTube, por obra.
- `assistidos.jsonl`: o que o Gemini viu em cada um dos 183 vídeos assistidos (63 da busca + 120 da pesquisa profunda).
- `pre-selecao.xlsx`: a pré-seleção (aba 1), o que ficou fora e por quê (aba 2) e os achados fora do YouTube (aba 3).
- `deep-research.md`: pesquisa profunda do Gemini (pista, não prova). Trouxe 126 vídeos novos do YouTube (`lista-3.tsv`, `resumo-3.txt`) e 9 links fora dele.

## Pré-seleção, nível A

| Obra | Cena | Link no ponto | Canal | Trecho |
|---|---|---|---|---|
| A Origem (2010) | Casa do limbo: Cobb beija o pescoço de Mal enquanto ela corta legumes; sol baixo dourado pelas janelas | https://www.youtube.com/watch?v=szX-XvorvS8&t=102 | JustVibhor | 1:42–2:38 |
| Chanel N°5 See You at 5 (2024) | Janela circular da casa modernista, estrada de Big Sur, a chegada à casa do outro; sol baixo | https://www.youtube.com/watch?v=fo4LLux-tfM&t=1 | CHANEL | 0:01–2:00 |
| Don't Worry Darling (2022) | Casa modernista de Palm Springs, festa na piscina, olhares do casal; sol baixo e contraluz | https://www.youtube.com/watch?v=rMsnO57NF5Y&t=10 | Warner Bros. | 0:10–1:48 (beijo em 2:45–6:25) |
| Se a Rua Beale Falasse (2018) | Fonny mostra o loft para Tish; luz dourada pelas janelas | https://www.youtube.com/watch?v=ptAEAY5Lbsw | Rotten Tomatoes | 0:00–2:29 |
| Chanel Coco Mademoiselle (2011) | Estúdio-loft do fotógrafo, claraboia; fuga pela janela no fim de tarde | https://www.youtube.com/watch?v=aRV-2_Un-kk&t=55 | CHANEL | 0:55–3:14 |
| O Leopardo (1963) | Tancredi abraça Angelica no salão abandonado; faixas douradas de sol | https://www.youtube.com/watch?v=MbSPhz5OF90&t=6524 | Salvatore Calleri | 1:48:44–1:49:05 (já confirmada em 04/12) |
| O Conformista (1970) | Giulia abraça Marcello no apartamento; sol em faixas pelas persianas | https://www.youtube.com/watch?v=KtwJkYF7MSA&t=660 | Flms (filme inteiro) | 0:11:00–0:14:08 |
| Amélie (2001) | Amélie e Nino se beijam no apartamento; luz dourada | https://www.youtube.com/watch?v=4scNw9Uigus | Miramax (oficial) | 0:00–1:30 |
| La La Land (2016) | A Lovely Night em Griffith Park; magic hour | https://www.youtube.com/watch?v=_8w9rOpV3gc | Movieclips | 0:00–3:33 |
| Ela (2013) | Memórias de Theodore e Catherine em casa; tons quentes, fim de tarde | https://www.youtube.com/watch?v=-_CHI2nZWb0&t=90 | Bendersnatch | 1:30–2:29 |
| The Studio (2025), The Oner | Making of: travessia da casa de Lautner até a piscina; contraluz dourado | https://www.youtube.com/watch?v=_bqGnmUZG9s&t=64 | Apple TV | 1:04–1:10 |
| Chanel N°5 The One That I Want (2014) | Casa de vidro na praia; reencontro em 2:52–3:11 | https://www.youtube.com/watch?v=8asRWe5XNw8&t=63 | CHANEL | 1:03–1:44 |

Nível B: 21 cenas. Estão na planilha, junto com todos os motivos de corte. Entre elas: Adoráveis Mulheres, O Cheiro do Papaia Verde, Natal em Agosto, Betty Blue, Miss Dior 2013 e 2015, O Conformista, Rivais, A Origem, Ela, Beale Street (making of do NYT), Don't Worry Darling e Oppenheimer.

## Pesquisa profunda do Gemini

A pesquisa trouxe 126 vídeos novos no YouTube. O Gemini assistiu 120; 6 deram erro 403. Daí entraram 2 cenas no nível A (O Conformista, pelo filme inteiro, e Amélie, pelo upload oficial) e 11 no nível B. Oppenheimer ganhou a primeira cena aproveitável (featurette oficial, 12 s). Continuam sem cena aproveitável: As Horas, Babygirl, Big Little Lies, Animais Noturnos, Nasce uma Estrela, Somewhere, Amor à Flor da Pele, Véronique, Bergman, Armand, Druk, Victoria e as casas de Lautner e Koenig.

## Sem cena aproveitável no vídeo achado

As Horas, Babygirl, Oppenheimer, Scenes from a Marriage (2021), Big Little Lies, Animais Noturnos, Nasce uma Estrela, Somewhere, Amor à Flor da Pele, A Dupla Vida de Véronique, os Bergman de Sven Nykvist, Armand, Druk, Victoria, Miss Dior 2015, casas Sheats-Goldstein e Stahl. Os clipes achados mostram noite, luz difusa, escritório ou nenhum casal. Isso não prova que o filme não tenha a cena: só que ela não está nos vídeos abertos.

## Fora do YouTube

- O Conformista: archive.org e Dailymotion (começo do filme). Não assistidos.
- Desejo e Perigo: filme no ok.ru. Não assistido; o trailer já traz nudez explícita.
- Da pesquisa profunda: O Leopardo inteiro (archive.org, ok.ru), O Conformista (ok.ru), Cenas de um Casamento 1973 (dois episódios no archive.org), Fanny e Alexander (Dailymotion), Miss Dior 2015 versão do diretor (VK Vídeo). Não assistidos. Aba 3 da planilha.

## Ressalvas

- Quem julga a luz é o Gemini. Pela regra da casa, nenhum fotograma foi extraído.
- Oito vídeos o Gemini não conseguiu abrir (403): 2 da busca (Ela `a-GiA03x2jo`, Rivais `k03MXltjdbo`) e 6 da pesquisa profunda (estão em `resumo-3.txt`). Um de A Origem só abriu na segunda tentativa.
- Uploads de terceiros podem sair do ar.
- Betty Blue e Desejo e Perigo têm conteúdo explícito no filme.
- The Studio: o episódio The Oner inteiro só existe no Apple TV+ (pago). O que está aberto é o making of oficial.
