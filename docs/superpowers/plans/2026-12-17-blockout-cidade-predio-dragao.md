# Blockout 3D do Episódio 01 — Faria Lima, Infinity Tower e a destruição pela Soberana — Plano de Implementação

> **Para agentes:** sub-skill obrigatória: `superpowers:executing-plans` (recomendada) ou `superpowers:subagent-driven-development`, para executar este plano rodada por rodada. Os passos usam caixas (`- [ ]`) para acompanhamento.

**Objetivo:** usar a maquete 3D cinza (blockout) de São Paulo para fazer a destruição da cidade e definir a posição dos elementos, dos personagens e os movimentos de câmera, e entregar uma prova cinza por plano para o Google Flow.

**Arquitetura:**
- Cada rodada é um prompt e um script guardado no repositório. O script é testado num Blender à parte e só depois roda no Blender do Mestre, pela ponte.
- A cidade vem de dados abertos. A destruição é feita no 3D: vidros, pedras, aço, prédios, carros, explosões, asfalto. A Soberana é só um volume parado, para proporção; a Soberana viva entra no Google Flow.
- Magaiver e a Soberana vivem no mesmo tempo da história. O que ele vê da janela bate com a posição dela na rua naquele plano.
- As torres do salto, as câmeras e as cenas internas da Atlas (a empresa de Magaiver) têm sessão própria, depois do blockout, como o Mestre pediu.

**Ferramentas:** Claude Code (Opus 5.5) · MCP for Blender · Blender 5.3 · Cell Fracture 0.2.1 · Sun Position 4.4.0 · Google Flow (Omni Flash 1.2, Nano Banana 3, Veo 3.1 Lite) · gemini-video-mcp

**Especificação (ler junto):**
- `pesquisa/blockout-blender-flow/RELATORIO-AGENTE-BLENDER-FLOW.md`: pesquisa, fontes e veredito;
- `pesquisa/blockout-blender-flow/DECISOES-GRILL-BLOCKOUT.xlsx`: respostas do Mestre (aba Decisões, coluna H) e comportamento de cada elemento (aba Locações);
- `pesquisa/blockout-blender-flow/REFERENCIAS-DE-CENA.md`: os três vídeos de referência, com os tempos;
- `01 ESCALETA/ESCALETA_JETOUR_v1.0.html`, linhas 63 a 147: a base das perguntas (`docs/adr/0002-blockout-segue-a-escaleta.md`);
- `06 BLOCKOUT 3D/GLOSSARY.md`: o nome de cada coisa.

**Situação em 20/12/2026:** R00 a R05 feitas; cidade v1 aprovada. R06 montada e conferida no Cursor, com heliponto, último andar todo da presidência e elevador em laranja. O Mestre aprovou a torre em 20/12/2026. R07 fechada: o Mestre manteve a planta do andar 33. R10 feita: a Soberana no ponto marcado, articulada na v015, depois trocada por um volume único e parado, a pedido do Mestre. Arquivo: `blend/cidade_v016.blend`. A v013 repôs as 4 cafeterias e os 4 bares apagados na v004 e pôs a Soberana no meio exato da avenida. As marcas do Mestre no Google Earth (área vermelha, caminho, quatro retângulos e a área amarela nova) estão na coleção MARCA e não se apagam.

**Foco decidido pelo Mestre (20/12/2026), e vale sobre qualquer trecho deste plano:**
- no 3D se fazem a destruição da rua e dos prédios, os vidros quebrando, as explosões, a posição dos elementos e dos personagens e os movimentos de câmera;
- a Soberana não é articulada nem se move em 3D: é um volume parado, só para proporção, e entra viva no Google Flow;
- as cenas internas da Atlas, a empresa de Magaiver, têm sessão própria.

Onde um prompt abaixo diz que ela pisa, morde ou segura, o 3D faz só o efeito no cenário, no tempo certo; o gesto dela é do Flow.

**A maquete tem dois momentos (Mestre, 20/12/2026):** ANTES e DEPOIS do ataque. Primeiro se mapeia o DEPOIS: o que cai, o que fica rasgado, o que é esmagado e como a torre da Atlas deita sobre o New Century. Só depois se faz a destruição em movimento, que leva de um ao outro. O mapa está em `cidade_v020.blend`, nas camadas de vista ANTES e DEPOIS, e em `06 BLOCKOUT 3D/destruicao/`.

**A área da Atlas em arquivos separados (Mestre, 20/12/2026):** ele marcou em vermelho, na v019, a área em volta da torre. Ela foi recortada, igual à v019, em dois arquivos: `atlas-antes_v002.blend` (tudo de pé) e `atlas-depois_v003.blend` (destruído), com 399 prédios, cada um como peça própria. É neles que se decide, com ele, como a torre cai, o que ela derruba e para quais prédios o G700 salta.

**Pedidos do Mestre sobre o mapa (20/12/2026), que valem sobre a ficha da torre e as rodadas R12, R15 e R18:**
- **Regiões em vermelho:** as que ele marcou na v017 ficam mais destruídas, sem virar migalha: fachada rasgada pela garra, prédio cortado pela asa, construção baixa pisoteada. Ela anda de asas fechadas, e em alguns momentos a asa bate e corta. São 130 prédios altos e 198 baixos (`dados/marcacoes/`).
- **Os 11 altos debaixo do caminho ficam de pé, destruídos**, com cerca de metade do volume. Só os quatro já escolhidos vão ao chão. Oito dos 11 ficam inteiros dentro da largura do corpo dela (45 m): o Mestre manteve o caminho como marcou (20/12/2026). Ela passa por dentro deles: nesse trecho, cada prédio se rompe no instante em que ela o atravessa, e o que sobra fica de pé.
- **A Soberana na maquete é a escultura 3D do Mestre** (`escultura-3d/Soberana-3d.glb`), no lugar do volume tosco, parada, em quatro pontos do caminho: nasce, meio da avenida, saída da avenida e torre. Com 120 m até a crista da cabeça do meio: asas 325 m, comprimento 184 m, patas da frente 88 m. A Faria Lima tem 61 m de fachada a fachada: o tamanho ainda se acerta com o Mestre.
- **Modo de trabalho pedido por ele:** passo a passo, mostrando cada coisa nova posta na cena e todas as imagens; as quatro últimas cidades abertas no Blender. Ainda sem animação: primeiro o lugar, depois a maquete detalhada da queda do prédio.
- **Torre da Atlas em três partes:** o toco de pé (9 andares); o meio (8 andares), tombado a 66°; a ponta, dobrada a 54°, pousada no New Century. A segunda quebra acontece quando a torre cai e encosta, entre a primeira quebra e o ponto de apoio. O aço da estrutura prende as duas quebras. Na R15, `tomba()` gira o meio e a ponta juntos e só depois abre a segunda dobra. Os andares em que Magaiver volta para dentro se medem de novo nessa posição.

**Caminho daqui em diante, com o mapa aprovado:** R14 (fachadas, de N4 a N1) com os tempos da R12, R17 (carros e explosões), R15 (prédios e torre, com a R08 antes), R19 (asfalto, com a R09 antes), câmeras, luz, provas e Google Flow.

---

## Restrições globais

| Item | Valor |
|---|---|
| Pasta de trabalho (`RAIZ`) | `C:\TheMASTERBeck\TheAgency Studio Photon\clients\jetour\Novela Vertical JETOUR\06 BLOCKOUT 3D\`: dados, arquivos do Blender, provas e pacotes do Flow |
| Repositório | `06 BLOCKOUT 3D/`: scripts, fichas, textos e prompts. O `LEIA.md` de cada pacote do Flow nasce aqui e é copiado para a `RAIZ`, nunca ao contrário |
| Blender | 5.3, com uma ponte só: MCP for Blender, porta 9877, telemetria desligada |
| Unidades | métrico; 1 unidade = 1 m; Z para cima; norte = +Y; rumo em graus a partir do norte, no sentido do relógio |
| Origem | Infinity Tower (−23.5875247, −46.6796441), SIRGAS 2000 / UTM 23S (EPSG:31983). Chão plano em Z = 0; a altura de cada prédio conta do chão dele |
| Quadro | 1080 × 1920, 24 quadros por segundo. Plano de 3 a 10 s |
| Zona segura | a ação importante fica em x 120–780, y 288–1248 (`pesquisa/deep-research-05-acao-916-elevador.md`) |
| Acontecimentos | só o que o Mestre respondeu. O resto é pergunta guardada, feita uma por vez, na rodada dela |
| Soberana | é o Dragão inteiro. Cabeças por número e nome: 1 Soberana, 2 Peçonha, 3 Fornalha, 4 Gélida, 5 Vendaval, 6 Tempestade, 7 Estrondo (S5). Sete cabeças e sete caudas. Fonte única: a pasta canônica `atualização-informacoes-141226`, onde nada se grava |
| Prédios que quebram | desenho nosso, sem nome nem marca |
| Fontes proibidas | Google Maps, Earth e Street View não servem de base para modelar. Trechos de filme e fotos do Infinity Tower não vão ao Flow |
| Crédito do filme | "Dados da cidade: © OpenStreetMap contributors; Overture Maps Foundation; Microsoft; Google Open Buildings; Prefeitura do Município de São Paulo (laser M3DC 2017 e GeoSampa)." |
| Destruição | por `quebra.py`, com semente fixa, um evento por vez, gravada em quadros-chave. No fim de cada rodada, nenhuma peça depende da física |
| Versões | Alterar dentro da mesma cidade, sem gerar outra (Mestre, 20/12/2026). Em uso: `atlas-antes_v002.blend` e `atlas-depois_v003.blend` |
| Git | nada é commitado sem o Mestre pedir. Ficam fora: `dados/`, `blend/`, `provas/`, `flow/**/volta/`, `ferramentas/bibliotecas/`, `ferramentas/extensoes/`, `*.blend1`, `__pycache__/` |
| Downloads | só com OK no chat (nome, origem, tamanho). Os da cidade e das extensões já foram autorizados e feitos |
| Vídeo | assistir inteiro, imagem e som (`gemini-video-mcp`). Proibido recortar quadro para analisar |
| Flow | o Mestre gera. Prompt em inglês, um plano por geração |

**Prefixos dos nomes**

| Prefixo | Uso | Prefixo | Uso |
|---|---|---|---|
| `CID_` | prédios da cidade | `DRG_` | Soberana |
| `RUA_` | pistas, calçadas, canteiro | `HUM_` | pessoas |
| `MOB_` | árvores, postes, semáforos | `FX_` | pedaços, raios, fumaça, rampa, portal |
| `VEI_` | trânsito | `CAM_` | câmeras |
| `PRD_INF_`, `PRD_NC_`, `PRD_TS_` | Infinity Tower, New Century, torres do salto | `LUZ_` | luzes |
| `INT_` | interiores | `GUIA` | referência, fora do render |
| `CAR_` | G700 | | |

---

## Medidas que valem

Valem em todas as rodadas. Saíram da base da cidade, das fichas oficiais ou de conta conferida no Blender. Coordenadas em metros (x, y), com a torre na origem.

| O quê | Medida |
|---|---|
| Ponto zero da Faria Lima | (−240, −60), o ponto da avenida mais perto da torre, a 248 m. As posições na avenida são "metros ao norte do ponto zero" |
| Seção da avenida | 61 m de fachada a fachada (mediana; de 50 a 97); duas pistas de 4 faixas; canteiro de 6 a 7,5 m, com ciclovia de 3 m |
| Primeira fila de prédios | mediana de 42 m; 90% têm até 86 m |
| Infinity Tower | contorno do bloco 444 da base: 2.224 m², 211 m de perímetro, 75 × 40 m, eixo a 334°. Térreo de 8 m + 32 andares de 4,5 m + último andar de 8 m = **160 m**. O andar k começa em 8 + 4,5 × (k − 1): o 10 a 48,5 m, o 33 (presidência) a 152 m |
| Recorte da ponta norte | boca com centro em (−4,5, 42), de 25 a 28 m de largura, 11 m no fundo, 6 m de profundidade, virada para 334° |
| New Century | bloco 206: cantos (−85,5, −60,0), (−53,0, −49,4), (−63,8, −16,1), (−96,4, −26,7). Térreo de 6 m + 22 andares de 3,6 m + estacionamento de 4 m = **89,2 m**, com o piso do estacionamento a 85,2 m. A 60,5 m da torre |
| Queda da torre | gira pela borda de sudoeste do andar 10, em (−4,6, 1,9, 48,5), para o rumo 230°. Encosta no New Century aos 58,6° e assenta em 60°. O prédio vizinho de 85 m (bloco 442) só seria tocado aos 68° |
| Onde Magaiver pode voltar para dentro | andares 27 a 33: são os que, tombados, terminam em cima do New Century. No 28, a laje acaba de 2 a 9 m acima do telhado |
| Caminho da Soberana | marcado pelo Mestre no Google Earth em 19/12/2026. Nasce no meio da Faria Lima, em (−898, 1377), a 1.593 m ao norte; passa por (−877, 1358), (−302, 326) e (−288, 55), e termina em (−31, 60), a 67 m da torre. São 1.708 m: 122 s a 14 m/s |
| Área de destruição | polígono amarelo do Mestre: (−1059, 1417), (−331, −153), (64, −15), (−824, 1537). São 932 prédios, 264 deles com 15 m ou mais. Dentro estão a torre, o New Century e os quatro prédios da pergunta 29 |
| Soberana | **120 m** de altura (o Mestre, 19/12/2026), um pouco maior que os prédios. Na maquete, bloco vermelho de 36 × 56 × 120 m. Corpo de até 45 m de largura. Passo de 14 m/s |
| O que se vê da presidência | com 120 m, medido na v014 da mesa de Magaiver: 48% dela no ponto em que nasce (1.565 m na avenida); de 70% a 89% entre 1.365 e 765 m; 60% a 668 m; 98% a 468 m; 38% a 217 m, atrás dos prédios; 100% a 206 m da torre. O número da v013 estava errado: o ponto da mesa tinha caído fora da torre |
| G700 | 5,198 × 2,050 × 1,956 m; entre-eixos 2,870; bitola 1,730; vão livre 0,230; 0 a 100 km/h em 4,6 s (https://jetourglobal.com/g700/specification) |
| Rampa e voo | 120 km/h, rampa de 20° com 10 m de comprimento e borda a 3,4 m: voa 81 m em 2,6 s e chega a 10 m de altura |
| Pessoas | 1,70 m, salvo número do Mestre |

---

## O relógio

> A coluna da Soberana diz onde ela está em cada instante. Serve para o tempo da destruição e para pôr o volume parado em cada plano. Ela não é animada.

Proposta de tempos, a confirmar na R12. Ela nasce a 1.593 m, e não a 1.689 m, e anda 1.708 m até a torre (122 s). Os nomes dos acontecimentos viram marcadores; as rodadas usam o nome, e não o número do quadro.

**Montagem paralela (cenas 01 a 03), quadros 1 a 2.880: dois minutos, com as duas linhas ao mesmo tempo**

| Tempo | Quadros | Magaiver | Soberana na avenida |
|---|---|---|---|
| 0:00 | 1–96 | `C01_entra`: entra no elevador | de 1.689 a 1.634 m |
| 0:04 | 97–826 | `C01_sobe`: sobe 152 m a 5 m/s. A partir dos 100 m de altura (quadro 577), ela já aparece no vidro | de 1.633 a 1.208 m |
| 0:34 | 827–1.440 | `C02_corredor`: corredor e antessala | de 1.207 a 850 m |
| 1:00 | 1.441–2.770 | `C03_presidencia`: a crise | de 849 a 74 m |
| 1:07 | 1.600 | `C03_deise_ve`: a Deise a vê primeiro | a 756 m |
| 1:10 | 1.680 | `C03_magaiver_ve`: ele a vê | a 710 m |
| 1:11 | 1.704–1.776 | `C03_olhar`: a cabeça 1 e todas as outras olham para ele | a 696 m |
| 1:15 | 1.800–1.872 | `C03_eclipse`, se o Mestre confirmar (:98) | a 640 m |
| 1:55 | 2.771–2.880 | | `SOB_vira`: para e vira para a torre |

Na avenida, cada acontecimento cai no quadro em que ela passa: **quadro = 1 + (1.689 − metros ao norte) × 24 ÷ 14**.

**Cenas 04 a 07, um bloco de 3.000 quadros para cada**

| Cena | Quadros | Acontecimento |
|---|---|---|
| 04 | 12.001–12.414 | `C04_chega`: entra pela Avenida Horácio Lafer e para a noroeste da torre, em (−42, 42) |
| 04 | 12.415–12.900 | `C04_mordida`: cabeças embaixo (andares 9 a 11) e no meio (19 a 22) |
| 04 | 12.900 | `C04_janela`: a cabeça 1 entra pelo vidro oeste da presidência |
| 04 | 12.960–13.152 | `C04_tombo`: a torre quebra e inclina até 30°; a Soberana a segura ali |
| 04 | 13.090–13.140 | `C04_salto`: Magaiver puxa a Deise e salta pelo vidro leste. Deslizam 13,5 m pela fachada, do andar 33 ao 30 |
| 04 | 13.120–13.150 | `C04_travessia`: uma cabeça atravessa os andares 28 e 29, de oeste a leste, e sai na frente dele, de boca aberta |
| 05 | 15.001–15.268 | `C05_escritorios`: a boca fecha e erra; ele pula para dentro do andar 28, pelo buraco que a cabeça abriu, e escorrega pela laje, entre impressoras e mesas |
| 05 | 15.100–15.244 | `C05_tombo`: de 30° a 58,6° |
| 05 | 15.244–15.268 | `C05_encosto`: encosta no New Century e assenta em 60° |
| 05 | 15.268–15.300 | `C05_cai`: ele sai pela borda da laje e cai no estacionamento |
| 05 | 15.480 e 15.500 | `C05_buzina`: o G700 buzina e pisca duas vezes |
| 05 | 15.700–15.760 | `C05_teto`: o teto racha acima dele |
| 06 | 18.001–21.000 | os saltos: ficam para a sessão das torres |
| 07 | 21.001–22.009 | `C07_fuga`: 1.400 m para o norte, a 120 km/h, de 100 a 1.500 m, entre os destroços |
| 07 | 21.600 | `C07_mordida`: a cabeça 1 erra por 3 m |
| 07 | 21.780–21.880 | `C07_fenda`: a rua se abre ao lado do carro e engole outros |
| 07 | 21.900–21.960 | `C07_fogo`: bolas de fogo; o concreto levanta em rampa |
| 07 | 22.009–22.071 | `C07_voo`: salta; o portal abre de 22.015 a 22.027; o carro o atravessa |
| 07 | 22.080–22.141 | `C07_lanca`: ela se lança atrás; corte para o preto |

---

## Perguntas guardadas

Nenhuma trava a R00. Cada uma é feita na rodada indicada, uma por vez, e a resposta vai para a coluna H da planilha.

| Rodada | Nº | Pergunta | Recomendo |
|---|---|---|---|
| R06 | 23 | De que lado vem a Soberana e onde sobe o elevador | respondida em 19/12/2026: do norte; no recorte da ponta norte, de frente para ela |
| R06 | 27 | Sacada na presidência | revista pelo Mestre em 19/12/2026: sem área externa; teto com heliponto; o último andar inteiro é a presidência de Magaiver |
| R07 | — | Interiores, respondida em 20/12/2026: tudo a partir das fotos da Publicis · Le Truc; o corredor segue as fotos laranja e roxa | sim |
| R08 | 24 | Ponto de quebra da torre e andar do estacionamento | quebra no 10º andar; estacionamento no último andar do New Century |
| R09 | 14 | Medidas do G700 | as da página oficial |
| R12 | 32 | Com 120 m, a cabeça 1 fica 32 m abaixo do piso da presidência (152 m). Como ela chega à janela | ela se ergue e se apoia na torre; a pata dianteira crava na fachada |
| R11 | 28 | Qual cabeça solta qual raio | 1 raio de energia pura (não é mais sombra), 2 ácido, 3 fogo, 4 gelo, 5 vento, 6 relâmpago, 7 som. Ver a ficha do Dragão (22/12/2026) |
| R11 | — | Portal de anéis como na escaleta (:144 a :147) | sim, com 12 m, a largura de uma pista |
| R12 | 25 | De onde ela ataca a torre. O caminho marcado termina em (−31, 60), a noroeste | parar ali e morder pelo lado sudoeste |
| R15 | 33 | O que acontece com os 264 prédios altos da área amarela: todos no chão, ou os quatro desabam e os outros ficam rasgados | os quatro desabam; os outros perdem vidro, pedra e quinas |
| R15 | 34 | O New Century está na área amarela, mas recebe a torre e o G700 sai dele. Quando ele é destruído | só depois que o G700 sai |
| R12 | 30 | Quais cabeças atacam, e onde | 3, 4 e 7 embaixo; 5 e 6 no meio; 2 perfura o andar da presidência; 7 atravessa o prédio (roteiro, 22/12/2026) |
| R12 | 31 | Onde fica a Deise depois da queda | some de vista quando a cabeça atravessa |
| R12 | — | Sete momentos da escaleta ainda sem resposta: ela aparece em partes (:96), o eclipse (:98), a buzina (:120), o ataque ao New Century (:130), a mordida que erra (:141), o voo (:144) e ela se lança no portal (:147) | sim, um por um |
| Sessão das torres | 21 | Lugar, altura e distância das três torres; marquises, antenas e as cabeças que perseguem (:132) | decidir lá |
| Sessão de câmeras | 9, 10, 26 | 16:9 além do 9:16; plano do Google AI; storyboard de 14/12 | decidir lá |
| R22 | 8 | Dia e hora do sol | 21 de junho, 7h07, com o sol a 3° do horizonte |
| R25 | 11 | Plano piloto | cena 04, até 8 s, com a Soberana inteira sobre a torre |

---

## Foco de revisão

As cinco falhas mais prováveis, cada uma com teste na rodada dona:

1. **Rua com cara certa e medida errada**, o ponto mais fraco dos agentes no VibePrevisBench. Teste na R05: largura e distância contra a base.
2. **Escala que muda de um plano para outro.** Teste na R10 (tabela de escala) e em cada câmera na R20.
3. **Posição furada:** da janela, ela aparece num lugar; na rua, está em outro. Teste na R20: a mesma posição nos dois planos do mesmo instante.
4. **Volumes que se atravessam:** Soberana e prédios, G700 e carros, gente e parede. Teste na R20, em cada plano.
5. **O Flow mostra bloco cinza ou ignora a prova.** Teste na R25, com o caminho B de reserva na R26.

---

## Mapa de arquivos

```
06 BLOCKOUT 3D/                      no repositório
  LEIA-ME.md                         restrições, crédito dos dados e ordem dos scripts (R00)
  ferramentas/
    base_da_cidade.py                pronto · mede a cidade
    montar_cidade.py                 pronto · monta a cidade no Blender (R03)
    quebra.py, teste_quebra.py       prontos · quebra, apoia, solta, desaba, tomba, desprende, grava, troca
    preparar.py                      prepara(raiz), salva_versao(raiz) (R00)
    recortes.py                      recorta a vista de cima (R01)
    vistas.py                        tira vistas do arquivo salvo (R03 em diante)
    confere.py                       rodar(rodada, trecho=None); uma função r<nn>() por rodada (a partir da R00)
    avenida.py                       trecho(nome) (R04)
    torre.py                         torre(), interiores() (R06, R07)
    mapa_depois.py                   mapa(), mostra(nome): a cidade depois do ataque, em volumes
    escultura.py                     leve(glb, saida, faces): versão leve da escultura 3D do Mestre (R10)
    soberana.py                      poe(altura): a escultura parada, em quatro pontos do caminho (R10)
    torres.py, saltos.py             sessão das torres (R16)
    vizinho.py                       vizinho() (R08)
    carro.py                         carro() (R09)
    objetos.py                       objetos() (R11)
    relogio.py                       EVENTOS, quadro(nome), marca() (R12)
    fachadas.py                      fachada_cai(nome), trecho(nome) (R14)
    quedas.py                        avenida_cai(trecho), torre_cai(), por_dentro() (R15, R18)
    rua.py                           amassa(carro, quadro), explode(ponto, quadro), foge(pessoas) (R17)
    asfalto.py                       pisada(ponto, quadro), fenda(), rampa(), portal(), fuga() (R19)
    luz.py, provas.py                R22 e R23
  locacoes/L<nn>-<nome>/ficha.md     R01
  escala/tabela-de-escala.md         R10
  decupagem/decupagem-ep01.md        sessão de câmeras
  flow/R<nn>-<plano>/LEIA.md         R25 em diante

06 BLOCKOUT 3D/                      na pasta de trabalho (RAIZ), fora do Git
  dados/cidade/                      base medida, vista de cima e recortes/ (R01)
  blend/cidade_v<nnn>.blend          uma versão por rodada
  provas/                            filme de conferência, animatic e provas cinza
  flow/R<nn>-<plano>/                anexos numerados, LEIA.md e volta/
```

---

## Imagens para anexar

Caminhos a partir de `C:\TheMASTERBeck\TheAgency Studio Photon\clients\jetour\Novela Vertical JETOUR\`. No Claude Code, o agente abre as imagens sozinho, na ordem indicada. Em outro agente, anexe nessa mesma ordem. Todas foram conferidas no disco em 19/12/2026; as C2 a C8 nascem na R01.

| Código | Arquivo | Mostra |
|---|---|---|
| C1 | `06 BLOCKOUT 3D/dados/cidade/mapa-do-circulo.jpg` | o círculo do Mestre visto de cima |
| C2 | `06 BLOCKOUT 3D/dados/cidade/recortes/lote-da-torre.jpg` | o lote do Infinity Tower |
| C3 | `06 BLOCKOUT 3D/dados/cidade/recortes/lote-do-new-century.jpg` | o lote do New Century |
| C4 a C8 | `06 BLOCKOUT 3D/dados/cidade/recortes/faria-lima-N4.jpg`, `-N3`, `-N2`, `-N1`, `-S` | cada trecho da avenida |
| T1 | `pesquisa/referencias-visuais/ep01-infinity-1.jpg` | a curva de vidro e a quina |
| T2 | `pesquisa/referencias-visuais/ep01-infinity-2.jpg` | a torre na paisagem |
| T3 | `pesquisa/referencias-visuais/ep01-infinity-3.jpg` | a chegada, no térreo |
| T5 | `pesquisa/referencias-visuais/ep01-infinity-5.jpg` | o saguão |
| T6 | `pesquisa/referencias-visuais/ep01-infinity-6.jpg` | um andar com mesas |
| T8 | `pesquisa/referencias-visuais/ep01-infinity-8.jpg` | a torre no lote |
| T9 | `pesquisa/referencias-visuais/ep01-infinity-9.jpg` | a planta do andar, com escala |
| T10 | `pesquisa/referencias-visuais/ep01-infinity-escritorio-7-8-andar.jpg` | escritório |
| T11 | `pesquisa/referencias-visuais/ep01-infinity-escritorio-lounge.jpg` | sala de estar do escritório |
| G1 a G4 | `PERSONAGENS/G700/estudio/g700-perfil.jpg`, `g700-frente.jpg`, `g700-traseira.jpg`, `g700-teto.jpg` | o carro |
| S1 | `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/versao-atual/dragao-corpo-inteiro-cor-4k.jpg` | a Soberana inteira |
| S2 | `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/versao-atual/dragao-corpo-45direita-cor-4k.jpg` | corpo a 45°, um lado |
| S3 | `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/versao-atual/dragao-corpo-45esquerda-cor-4k.jpg` | corpo a 45°, outro lado |
| S4 | `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/versao-atual/dragao-busto-cor-4k.jpg` | o busto |
| S5 | `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/texturas/insercao-argila/flow/cor-corpos/mapa-das-cabecas.jpg` | o número de cada cabeça. Só consulta; não vai ao Flow |
| P1 | `PERSONAGENS/MAGAIVER/painel/magaiver-corpo-frente-costas.jpg` | Magaiver |
| P2 | `PERSONAGENS/DEISE/painel/deise-corpo-frente.jpg` | Deise |

---

## Como cada rodada corre

Os passos são sempre estes; cada rodada traz só o que muda.

1. **Pergunta guardada**, se houver: uma por vez. Gravar a resposta na planilha.
2. **Conferência primeiro:** escrever `r<nn>()` em `confere.py` com os números da rodada. Ela devolve uma lista de `(item, valor, mínimo, máximo)`; `rodar('R06')` mostra linha por linha e termina em `R06 OK` ou `R06 FALHOU: <item>`. Rodar antes de construir: tem de falhar.
3. **Construir num Blender à parte**, sem janela, até a conferência passar:
   ```powershell
   & "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background "<RAIZ>\blend\cidade_v<nnn>.blend" --python "06 BLOCKOUT 3D\ferramentas\<script>.py" -- "<RAIZ>"
   ```
4. **Blender do Mestre:** rodar o mesmo script pela ponte, na maquete já aberta, e salvar nela mesma. Cada script refaz só o que é dele.
   ```python
   import sys; RAIZ = r'<RAIZ>'; F = r'<repositório>\06 BLOCKOUT 3D\ferramentas'; sys.path.insert(0, F)
   exec(open(F + r'\<script>.py', encoding='utf-8').read())
   ```
5. **Conferir de novo ali**, olhar as vistas pedidas e comparar com os anexos, item por item.
6. **Portão**, quando houver: mostrar as imagens e os números. A rodada seguinte só começa com o "sim" do Mestre.

---

## Fase 1 — A cidade

### R00 — Preparar o Blender

**Entrega:** ponte ligada, extensões instaladas, `blend/cidade_v001.blend`, `LEIA-ME.md`, `06 BLOCKOUT 3D/.gitignore` · **Anexar:** nada

- [x] Prompt:
```text
Rodada R00 — Preparar o Blender. Siga "Como cada rodada corre" e as restrições globais do plano.
1. Confira a ponte (get_addon_status). Se o Blender já estiver aberto, use esse. Se houver nele um arquivo meu com mudança
   não salva, pare e me avise. Se estiver fechado, abra o 5.3 e ligue a ponte na porta 9877. Uma ponte só.
2. Desligue a telemetria da ponte.
3. Instale os dois arquivos de ferramentas/extensoes: Cell Fracture 0.2.1 e Sun Position 4.4.0.
4. Arquivo novo: métrico, escala 1, 24 quadros por segundo, 1080 × 1920, quadros de 1 a 24.000, motor EEVEE.
5. Salve blend/cidade_v001.blend. Escreva o LEIA-ME.md e o .gitignore.
6. Rode teste_quebra.py num Blender à parte. A última linha tem de ser "QUEBRA OK".
```
- [x] Conferência: Blender 5.3; porta 9877 responde; duas extensões ativas; 24 quadros por segundo; 1080 × 1920; último quadro 24.000; `QUEBRA OK`.

### R01 — Fichas das locações

**Entrega:** nove fichas e sete recortes da vista de cima · **Anexar:** C1

- [x] Prompt:
```text
Rodada R01 — Fichas das locações.
1. Recorte dados/cidade/vista-de-cima.png (0,5 m por pixel; pixel = ((x + 1649) × 2, (1650 − y) × 2)) e salve em dados/cidade/recortes:
   lote-da-torre (200 × 200 m em volta de (11, 15)); lote-do-new-century (120 × 120 m em volta de (−75, −38)); e faria-lima-N4, -N3, -N2,
   -N1 e -S (o trecho com 60 m de folga). Desenhe em vermelho o contorno dos blocos da base. Nos prédios altos, o telhado da foto aparece
   até uns 15 m fora do lugar, porque o avião os vê de lado: vale o contorno vermelho, que vem do laser.
2. Para cada locação da aba Locações (L01 a L09), escreva locacoes/L<nn>-<nome>/ficha.md: o que é; em que cenas aparece; as medidas, copiadas
   de "Medidas que valem"; uma tabela com elemento, o que acontece, marcador, quem causa e a minha resposta; e as perguntas guardadas dela.
3. Linha sem resposta minha entra como "pergunta da R<nn>", nunca como decidida.
```
- [x] Conferência: 9 fichas; 7 recortes; as 49 linhas da aba Locações aparecem nas fichas, cada uma uma vez; nos recortes, o contorno vermelho tem a forma do telhado (nos prédios altos, a foto aparece deslocada).
- [x] **Portão:** o Mestre aprova as fichas. Aprovadas em 19/12/2026.

### R02 — Medir a cidade

- [x] **Feita em 19/12/2026.** 5.299 blocos reais (na R05 saíram da pista da Faria Lima dois erros do mapa: o bloco 1776, que não existe, e a aba do 1438), 570 trechos de rua e 36.414 árvores. Cobertura de 92,3% da área acima de 8 m (aceite: 90%). Erro mediano de altura de 1,1 m (aceite: 2 m). Só se roda de novo se os dados se perderem; leva cerca de 2 minutos:
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe" -I "06 BLOCKOUT 3D\ferramentas\base_da_cidade.py" "C:\TheMASTERBeck\TheAgency Studio Photon\clients\jetour\Novela Vertical JETOUR\06 BLOCKOUT 3D" 600
```

### R03 — Montar a cidade

**Entrega:** a cidade inteira em cinza, com o horizonte até 3 km · **Anexar:** C1

- [x] Prompt:
```text
Rodada R03 — Montar a cidade. Rode montar_cidade.py pela ponte. Se já houver cidade na cena, o script para: não apague nada, me avise.
Mostre quatro vistas: de cima; do norte, a 300 m de altura, olhando para a torre; da calçada da Faria Lima no ponto zero, a 1,6 m do chão;
e do alto da torre, a 155 m, olhando para o rumo 325°. Compare a primeira com C1.
```
- [x] Conferência: o script termina com `CIDADE: 612 predios soltos + 105 quadras | 6380 blocos de horizonte | 188 ruas | 3199 arvores | 4141 objetos`; a altura dos 612 prédios soltos bate com a base (diferença de até 0,01 m).

### R04 — Faria Lima, trecho por trecho

**Entrega:** a avenida com rua, fachadas nossas, cafeterias, bares, trânsito e gente · **Pergunta 29, respondida em 19/12/2026:** desabam os quatro · **Anexar:** o recorte do trecho (C4 a C8) e C1

Uma rodada por trecho, na ordem em que a Soberana passa:

| Rodada | Trecho (metros ao norte) | Fachadas nossas | Prédio que desaba | Ela passa no quadro |
|---|---|---|---|---|
| R04-N4 | 1.350 a 1.689 | 28 | bloco 1774: 55 m, lado oeste, em 1.607 m | 142 |
| R04-N3 | 900 a 1.350 | 19 | bloco 2790: 56 m, lado leste, em 1.028 m | 1.134 |
| R04-N2 | 450 a 900 | 14 | bloco 4703: 71 m, lado oeste, em 553 m | 1.948 |
| R04-N1 | 0 a 450 | 14 | bloco 4526: 84 m, lado leste, em 369 m | 2.264 |
| R04-S | 592 ao sul até 0 | 11 | nenhum; ela não passa aqui. Fazer só os itens 1, 2 e 5 | — |

- [x] Prompt, uma vez por trecho:
```text
Rodada R04-<trecho> — Faria Lima, trecho <N4, N3, N2, N1 ou S>. Escreva avenida.py com a função trecho(nome).
1. Rua: no lugar das faixas lisas, duas pistas de 4 faixas, canteiro com a ciclovia de 3 m no meio, meio-fio de 0,15 m e calçada até as
   fachadas, com as larguras da base. Pista em placas de 4 × 4 m, num objeto só (RUA_FL_<trecho>).
2. Fachadas nossas: todo bloco da primeira fila com 15 m ou mais ganha uma pele própria (CID_<id>_FACH), no contorno e na altura da base.
   Módulos de 3 m de largura por 3,5 m de altura; térreo de 5 m com marquise. Quatro desenhos, sorteados com o número do bloco como semente:
   só vidro; vidro com faixas de pedra; pedra com janelas; vidro com aço aparente. Nenhum nome, nenhuma marca.
   Materiais PROVA_VIDRO, PROVA_PEDRA e PROVA_ACO.
3. O prédio que desaba sai em andares soltos: CID_<id>_A<andar> (laje e miolo) e CID_<id>_F<andar>_<face> (a pele de cada face).
4. Uma cafeteria e um bar no térreo, em lados opostos da avenida, com o interior à vista: 10 × 8 m, 4 m de altura, vitrine em módulos
   de 3 m, balcão, seis mesas e porta aberta (INT_CAFE_<trecho>, INT_BAR_<trecho>).
5. Trânsito parado, na mão certa: 40 carros de 4,5 × 1,8 × 1,5 m e 4 ônibus de 12 × 2,6 × 3,2 m. Postes a cada 35 m; semáforos nos cruzamentos.
6. Sessenta pessoas de 1,70 m (HUM_RUA_<trecho>_<nn>): 40 na calçada e 10 em cada interior.
Mostre três vistas: de cima; da calçada, a 1,6 m; e de dentro da cafeteria, olhando para a rua. Compare a primeira com o recorte.
```
- [x] Conferência, por trecho: número de fachadas igual ao da tabela; distância de fachada a fachada igual à da base (± 1 m, a cada 50 m); 40 carros, 4 ônibus, nenhum na contramão nem na calçada; 60 pessoas; 2 interiores; nenhum objeto de texto.
- [x] **Feita em 19/12/2026**, em `blend/cidade_v003.blend`: 86 fachadas, 200 carros, 20 ônibus, 240 pessoas, 4 cafeterias e 4 bares. Maior diferença de fachada contra a base: 0,46 m.

### R05 — Fechar a cidade

**Entrega:** "cidade v1" · **Anexar:** C1 e C4 a C8

- [x] Prompt:
```text
Rodada R05 — Fechar a cidade. Meça no Blender; não julgue pelo olho.
1. A largura de cada rua contra a base (tolerância de 0,5 m).
2. A distância de fachada a fachada da Faria Lima, a cada 50 m, contra a base (1 m).
3. O centro e a altura de vinte prédios espalhados pelo círculo contra a base (0,1 m).
4. Nada flutuando, nada enterrado, nenhum prédio em cima da pista.
Corrija o que falhar. Depois mostre a vista de cima do Blender ao lado de C1 e uma vista de calçada por trecho.
```
- [x] Conferência: os quatro itens dentro da tolerância, com a tabela à vista.

| O quê | Medido em 19/12/2026 | Tolerância |
|---|---|---|
| Largura das ruas (518 trechos) | menos de 1 mm | 0,5 m |
| Largura das pistas da Faria Lima (86 trechos) | até 0,11 m | 0,5 m |
| Distância do eixo da avenida a cada fachada | até 0,46 m | 1 m |
| Centro de vinte prédios perto da avenida e da torre, e de vinte distantes | até 0,02 m nos de perto; todos os distantes dentro de 0,1 m | 0,1 m |
| Altura dos mesmos prédios | 0,01 m nos de perto; todos os distantes dentro de 0,1 m | 0,1 m |
| Flutuando, enterrado ou em cima da pista da Faria Lima | nenhum | nenhum |

- [x] **Portão:** o Mestre aprovou a cidade v1 em 19/12/2026 (`blend/cidade_v003.blend`).

---

## Fase 2 — As torres da história (entram depois da cidade pronta)

### R06 — Infinity Tower

**Entrega:** `PRD_INF_*`, com o elevador panorâmico · **Perguntas:** 23 e 27 · **Anexar:** C2, T9, T8, T2, T1, T3

- [x] Prompt:
```text
Rodada R06 — Infinity Tower. A cidade está aprovada; a torre entra agora. Escreva torre.py com a função torre().
1. Esconda o bloco CID_0444 e mande-o para a coleção GUIA.
2. Contorno da base (bloco 444) e os andares de "Medidas que valem". Uma laje de 0,4 m por andar (PRD_INF_LAJE_00 a 33) e a cobertura.
   O número do andar, com dois dígitos, entra no nome de toda peça: é por ele que a torre vai quebrar.
3. Núcleo de 36 × 13 m no eixo de 334° (PRD_INF_NUCLEO_<andar>) e dezesseis pilares, como em T9: catorze nas duas curvas e dois no recorte
   (PRD_INF_PILAR_<andar>_<nn>).
4. Pele curva de vidro: um objeto por painel, de 3 m de largura, da laje ao teto (PRD_INF_VID_<andar>_<nn>), cerca de 70 por andar.
   Painéis iguais usam a mesma malha.
5. No recorte da ponta norte, o elevador panorâmico: poço de vidro de 4 × 4 m, do térreo ao último andar (PRD_INF_POCO_<andar>), e cabine de
   vidro de 3 × 3 × 3 m (PRD_INF_CABINE). O teto fica sem área externa e leva heliponto (PRD_INF_HELIPONTO). O último andar inteiro é a
   presidência de Magaiver, com pé-direito de 8 m.
6. Detalhes nossos, sem nome nem marca: caixilhos finos e uma linha de aço a cada oito andares.
Mostre as quatro faces; a ponta norte de perto; a torre vista da Faria Lima, a 1,6 m do chão; e a vista de dentro da cabine a 100 m de
altura, para o rumo 325°. Compare com T1, T2 e T9 e liste as diferenças.
```
- [x] Conferência: altura de 160,0 m (± 0,05); 34 lajes; área da laje de 2.224 m² (± 2%); piso do andar 10 a 48,5 m e do 33 a 152 m; de 66 a 74 painéis por andar; a cabine vai de 0 a 152 m sem tocar em nada; nenhuma peça cruza dois andares.
- [x] **Portão:** o Mestre aprovou a torre em 20/12/2026 (`blend/cidade_v013.blend`).

### R07 — Interiores da torre

**Decisão do Mestre (20/12/2026):** todo o interior sai das fotos da Publicis · Le Truc que estão no DMC (`pesquisa/referencias-visuais/ep01-letruc-01` a `47`). O corredor segue as fotos 26 (laranja) e 47 (roxo). Vale mais que as medidas de decoração da escaleta.

**Entrega:** `INT_*` e os móveis dos escritórios, em `interiores.py` · **Anexar:** fotos 26, 47, 29, 30, 31, 36, 41 e 43 da Le Truc

O desenho do andar 33 segue a ação. Magaiver sai do elevador, atravessa o corredor, passa pela Deise e entra na sala dele por uma passagem preta que vai apertando. A cabeça 1 entra pelo oeste, onde fica a presidência. Como o corredor é fechado, Magaiver foge para o café do lado leste e salta pelo vidro dali, entre os pilares, na face que fica virada para cima quando a torre tomba. Esse trecho de 8 m fica sem móveis.

- [x] Prompt:
```text
Rodada R07 — Interiores da torre. Escreva interiores.py com a função interiores(). Formas simples, com as cores e as curvas da Le Truc.
1. Térreo (INT_SAGUAO_00): arco preto na entrada, balcão verde, sofá branco curvo e túnel laranja na porta do elevador.
2. Andar 33: hall laranja do elevador (INT_HALL_33); corredor em túnel de ripas, de 36 x 3 x 3 m, 18 m laranja e 18 m roxo, com portas pretas e
   filete de luz (INT_CORREDOR_33); antessala com o balcão curvo da Deise (INT_ANTESSALA_33); passagem preta que aperta (INT_PASSAGEM_33);
   presidência no oeste e na ponta norte, com estar laranja, mesa, sala de vidro e recanto roxo (INT_PRESIDENCIA_33); café no leste (INT_LOUNGE_33).
3. Andares 28 a 31: escritórios abertos, com 40 mesas com computador e 6 impressoras por andar (FX_OBJ_<andar>_<nn>) e um estar de uma cor por andar.
4. Cada móvel é um objeto solto, sem pai. Na queda, ele gira com a torre; na cena 05, passa para a física.
Mostre a planta do andar 33 e uma vista de cada ambiente, a 1,6 m do piso.
```
- [x] Conferência: corredor de 36 × 3 × 3 m; 184 móveis nos andares 28 a 31, apoiados no piso (± 0,02 m); nada passa do vidro nem cruza núcleo, pilar ou poço; nenhum móvel bate em outro; o caminho do elevador até a mesa está livre. Na R06 entraram duas medidas: vidro e aço na linha da fachada (± 0,15 m) e cabine alinhada com o poço.
- [x] **Portão:** em 20/12/2026 o Mestre mandou manter a planta assim. Os ajustes ficam para a sessão das cenas internas da Atlas.

### R08 — New Century

**Entrega:** `PRD_NC_*` e o estacionamento · **Pergunta:** 24 · **Anexar:** C3

- [ ] Prompt:
```text
Rodada R08 — New Century. Escreva vizinho.py com a função vizinho().
1. Esconda o bloco CID_0206 e mande-o para GUIA. Use os cantos e os andares de "Medidas que valem".
2. Pele nossa, diferente da torre: pedra clara com janelas em faixa, em painéis de 3 m, um objeto por painel (PRD_NC_PELE_<andar>_<face>_<nn>).
   Uma laje por andar (PRD_NC_LAJE_<andar>).
3. Estacionamento no alto (INT_ESTAC): pilares a cada 8 m, doze carros e a vaga do G700 no canto oeste, com uma caixa de
   5,20 × 2,05 × 1,96 m no lugar dele. Telhado em placas de 5 × 5 m, uma por objeto (PRD_NC_TETO_<nn>). Mureta de 1,1 m em peças de 3 m
   nos quatro lados (PRD_NC_MURETA_<nn>).
4. Não mexa no resto do quarteirão: as torres do salto têm sessão própria.
Mostre a fachada que recebe a torre, o estacionamento por dentro e, de lado, a torre e o New Century juntos, com o vão medido.
```
- [ ] Conferência: altura de 89,2 m; piso do estacionamento a 85,2 m; 60,5 m até a torre (± 0,5); 49 placas de telhado; a vaga do G700 a 25 m ou mais da face leste, a que recebe a torre.
- [ ] **Portão:** o Mestre aprova o New Century.

---

## Fase 3 — Personagens e objetos

### R09 — G700

**Entrega:** `CAR_G700` · **Pergunta:** 14 · **Anexar:** G1, G2, G3, G4

- [ ] Prompt:
```text
Rodada R09 — G700. Escreva carro.py com a função carro().
Monte o CAR_G700 com as medidas de "Medidas que valem": corpo, cabine, para-choques, quatro rodas que giram (CAR_RODA_1 a 4) e dois faróis que
acendem (CAR_FAROL_1 e 2). Origem no chão, no centro do carro; frente para +Y. Troque a caixa da vaga pelo carro.
Mostre perfil, frente, traseira e teto ao lado de G1 a G4 e liste as diferenças.
```
- [ ] Conferência: comprimento, largura, altura, entre-eixos, bitola e vão livre a até 2 cm das medidas oficiais.

### R10 — Soberana: tamanho e proporção

**Entrega:** `DRG_SOBERANA_REF` e `escala/tabela-de-escala.md`

- [x] **Trocado em 20/12/2026 (v020)** pela escultura 3D do Mestre, com `soberana.poe(120)`. O item abaixo é o histórico.
- [x] Volume único e parado, feito com `soberana.referencia(120)`, na proporção de S1 a S4: 120 m de altura, 56 m de largura com as cabeças, 193 m de comprimento. No ponto marcado pelo Mestre, de frente para o caminho. Sem esqueleto e sem animação.
- [x] Conferência: `R10 OK`.

### R11 — Pessoas, raios, rampa e portal

**Entrega:** `HUM_*`, `FX_RAIO_*`, `FX_BOLA_*`, `FX_RAMPA`, `FX_LAVA_*`, `FX_PORTAL`, `FX_FUMACA` · **Pergunta:** portal · **Anexar:** P1, P2, S5

- [ ] Prompt:
```text
Rodada R11 — Pessoas, raios, rampa e portal. Escreva objetos.py com a função objetos().
1. HUM_MAGAIVER e HUM_DEISE: bonecos articulados (quadril, joelho, ombro, cotovelo), com a silhueta de P1 e P2. Doze executivos e
   assistentes, de uma peça só (HUM_EXEC_<nn>), nos andares 28 a 33: a física vai levá-los.
2. Um raio por cabeça (FX_RAIO_1 a 7), da boca ao alvo, com a forma do poder que eu respondi: feixe de energia pura, jato de ácido, bolas de fogo
   (FX_BOLA_<nn>, 3 m), feixe de gelo, cone de vento, arcos de relâmpago, anéis de som.
3. FX_RAMPA: placa de 10 × 8 m, com a borda em 1.500 m ao norte do ponto zero, na pista do lado leste; deitada até o marcador, depois a 20°.
   Doze jatos de lava em volta (FX_LAVA_<nn>), nunca na frente das rodas.
4. FX_PORTAL: três anéis que giram um dentro do outro, com 12 m de diâmetro, em pé no asfalto, a 75 m da borda da rampa.
5. FX_FUMACA: uma coluna de 60 m de altura, para copiar em cada explosão.
Cada objeto leva a propriedade "origem", com a minha resposta ou a linha da escaleta de onde ele vem.
```
- [ ] Conferência: 14 pessoas da torre; 7 raios; rampa a 20° (± 0,5) com a borda a 3,4 m (± 0,1); portal de 12 m, a 75 m da borda (± 1); nenhum objeto sem origem.

---

## Fase 4 — Ação e destruição

### R12 — O relógio

**Entrega:** `relogio.py`, marcadores na cena e `decupagem/linha-do-tempo.md` · **Perguntas:** 25, 30, 31 e os sete momentos da escaleta · **Anexar:** nada

- [ ] Prompt:
```text
Rodada R12 — O relógio. Faça antes as perguntas guardadas, uma por vez.
Escreva relogio.py com a tabela EVENTOS (nome, quadro inicial, quadro final, cena, quem causa, origem), a função quadro(nome) e a função marca(),
que cria um marcador por evento.
1. Comece pela tabela "O relógio" do plano e ajuste ao que eu responder.
2. Na Faria Lima, de N4 a N1, cada trecho tem: três fachadas que quebram, o prédio que desaba, oito carros amassados e quatro explosões, em lados
   alternados. O quadro de cada um sai da fórmula da passagem dela. Diga quem causa: pata, cauda, asa ou qual cabeça.
3. As explosões continuam no ataque à torre: uma a cada 5 segundos, de C04_chega a C04_tombo.
4. Escreva decupagem/linha-do-tempo.md com a mesma tabela, em minutos e segundos.
Não invente acontecimento. O que eu não tiver respondido fica de fora e aparece numa lista no fim.
```
- [ ] Conferência: todo evento tem origem e causa; cada evento dentro do bloco da sua cena; na avenida, a até 12 quadros da passagem dela; por trecho, 3 fachadas, 1 prédio, 8 carros e 4 explosões.
- [ ] **Portão:** o Mestre aprova os tempos.

### R13 — A Soberana em cena

**Cancelada como animação (20/12/2026).** A Soberana não é articulada nem se move em 3D. Em cada plano, o volume parado dela vai para a posição daquele instante, só para proporção. A Soberana viva entra no Google Flow.

### R14 — Vidro, pedra e aço na avenida

**Entrega:** doze fachadas que quebram, três por trecho · **Anexar:** nada (referência: vídeo 2, 1:02 a 1:27)

- [ ] Prompt, uma vez por trecho, de N4 a N1:
```text
Rodada R14-<trecho> — Fachadas que quebram. Use quebra.py e os marcadores da R12.
1. Só na primeira vez: acrescente a quebra.py a função pendura(objeto, ponto, eixo, graus, quadro, segundos=3). A peça fica presa pelo ponto, cai até
   o ângulo, balança e para. Escreva antes o teste, em teste_quebra.py: o ponto preso não sai do lugar (1 cm) e o ângulo final bate (1°).
2. Em cada fachada, no quadro do marcador: 20 módulos de vidro em 8 pedaços cada; 12 blocos de pedra de 1 a 3 m; 6 vigas de aço de 6 m,
   quatro penduradas e duas no chão.
3. Os módulos estouram do mais perto dela para o mais longe, em até 12 quadros. Vidro e pedra saem entre 4 e 8 m/s e caem pela física.
4. Ordem: quebra, apoia (rua, calçada e prédio), solta, grava, troca.
5. Se a cafeteria ou o bar do trecho estiver embaixo, a vitrine estoura para dentro.
6. Nada passa do eixo do canteiro: o outro lado fica livre para a fuga.
Mostre, de cada fachada, três quadros da calçada: antes, no estouro e um segundo depois.
```
- [ ] Conferência: `QUEBRA OK`, com o teste novo; até 600 pedaços por trecho; onda de até 12 quadros; nenhum pedaço além do eixo do canteiro; nenhuma peça com física no fim.

### R15 — Prédios que desabam e a queda da torre

**Entrega:** quatro prédios no chão e a torre encostada no New Century · **Anexar:** nada (referência: vídeo 1, 4:32 a 5:39)

Prédio de blocos soltos não desaba na física do Blender: o atrito segura a pilha (teste de 19/12/2026). Por isso ele desce por quadros-chave, e só a pele cai pela física.

- [ ] Prompt:
```text
Rodada R15 — Prédios que desabam e a queda da torre. Escreva quedas.py, usando quebra.py e os marcadores da R12.
Parte 1, a Faria Lima: avenida_cai(trecho). O prédio desce com desaba(), atingido no meio da altura, no quadro em que ela passa. A pele de cada andar
se solta quando o andar desce, com solta() e grava(). O entulho fica do lado dele da avenida.
Parte 2, a torre: torre_cai().
1. C04_mordida: painéis, lajes e pilares quebram nos andares 9 a 11, do lado sudoeste, e nos andares 19 a 22, do lado oeste. Cinco blocos grandes,
   de 4 andares por 10 m, se soltam e caem na rua.
2. Tombo: tudo do andar 10 para cima gira junto, com móveis e executivos. A primeira parada é macia, porque a Soberana segura a torre; a última
   é seca:
   tomba(pecas, (-4.6, 1.9, 48.5), 230, [(quadro('C04_tombo'), 8, 30, True), (quadro('C05_tombo'), 6, 58.6), (quadro('C05_encosto'), 1, 60)])
3. C05_encosto: a torre afunda cerca de 2 m na quina do New Century, sobre 80 m² do telhado. Quebram três andares da fachada leste dele, as
   placas do telhado embaixo da torre e a mureta da borda. O New Century não desaba.
Mostre três quadros por prédio e, da torre, o começo e o fim de cada etapa, de lado e de frente.
```
- [ ] Conferência: cada prédio desce em 1,5 a 6 s e deixa entulho de até 15% da altura mais 5 m; a torre termina a 60° (± 0,1), no rumo 230° (± 0,5); o primeiro contato com o New Century cai entre 58° e 59,5°; nenhum contato com o bloco 442; até 200 pedaços por prédio; nenhuma peça com física no fim.

### R16 — Reservada para a sessão das torres (depois da R19)

### R17 — Carros, explosões e gente correndo

**Entrega:** a rua viva durante a passagem dela e durante a fuga · **Anexar:** nada (referência: vídeo 2, 0:51 a 1:36)

- [ ] Prompt:
```text
Rodada R17 — Carros, explosões e gente correndo. Escreva rua.py com amassa(carro, quadro), explode(ponto, quadro) e foge(pessoas).
1. Amassados: todo carro a até 9 m do centro de uma pata que pisa achata para 40% da altura naquele quadro. Oito por trecho, no mínimo; se faltar,
   mude carros parados de lugar, não o passo dela.
2. Explosões: o carro sobe de 3 a 8 m girando, com solta(), e cai. No mesmo quadro, uma esfera FX_EXPL cresce até 6 m em 6 quadros e some em 12;
   no lugar nasce uma coluna FX_FUMACA, que cresce por 5 segundos e fica até o fim.
3. Na fuga, dez explosões, uma a cada 4 segundos, da mais longe (60 m do G700) à mais perto (10 m).
4. Gente: quem está a menos de 150 m dela corre a 5 m/s pela calçada, para longe, ou entra na rua lateral mais próxima. Na cafeteria e no bar, corre
   para o fundo quando a vitrine quebra. Ninguém atravessa parede nem destroço.
Mostre, por trecho, um quadro da calçada, a 1,6 m, e um de dentro da cafeteria ou do bar.
```
- [ ] Conferência: 8 carros amassados ou mais por trecho; 4 explosões por trecho na chegada; na fuga, 10, com a distância caindo a cada uma; pessoas a 5 m/s (± 0,5); nenhuma pessoa dentro de parede.

### R18 — Por dentro da torre e do estacionamento

> Vai para a sessão das cenas internas da Atlas. Fica parada até lá.

**Entrega:** a presidência, os escritórios e o estacionamento em ação · **Anexar:** T6, P1, P2 (referência: vídeo 1, 3:03 a 3:45 e 5:26 a 5:29)

- [ ] Prompt:
```text
Rodada R18 — Por dentro. Escreva por_dentro() em quedas.py, com os marcadores da R12.
1. C04_janela: quebram só os painéis que a cabeça 1 toca, mais um de cada lado.
2. C04_salto: Magaiver e a Deise giram com a torre até o salto. Ele a puxa e salta pelo vidro leste (três painéis). Os dois deslizam 13,5 m pela
   fachada, do andar 33 ao 30.
3. C04_travessia: a cabeça atravessa os andares 28 e 29, de oeste a leste, e sai pelo vidro logo abaixo dos dois. Ela abre um túnel de 9 m de
   altura por 10 m de largura, inclusive no núcleo; o piso do andar 28 fica inteiro. Os móveis do túnel voam para leste com ela, num evento só
   deles. A Deise segue a minha resposta.
4. C05_escritorios: os outros móveis e os executivos passam para a física. Primeiro, desprende(soltos, C04_tombo, fim do tombo). Depois, um evento
   de 15.001 a 15.300: apoia(lajes, núcleo e pilares, animado=True), solta com velocidade zero, grava. Atrito de 0,8 nas mesas e de 0,4 nas
   impressoras e nos executivos: estes escorregam logo, e as mesas só despencam no tranco do encosto. O vidro sudoeste quebra quando o
   primeiro chega nele.
5. Magaiver: a boca fecha e erra em 15.012. Ele pula para o túnel, cai no piso do andar 28 e escorrega para sudoeste, desviando dos móveis; estica
   a mão para os colegas e não alcança. Em C05_cai, sai pela borda da laje e cai no estacionamento, pelo telhado que a torre quebrou.
6. C05_buzina e C05_teto: os faróis do G700 acendem duas vezes; as placas do teto que sobraram abrem até 0,3 m.
Mostre três quadros por acontecimento.
```
- [ ] Conferência: em 15.001, todo móvel fora do túnel está no lugar; em 15.100, as impressoras do lado sudoeste já andaram 5 m ou mais, e as mesas, menos de 0,5 m; em 15.300, nenhum móvel sobra nas lajes do núcleo para sudoeste. Os pés ou as costas de Magaiver ficam a até 0,3 m da superfície em que ele desliza; a boca chega a ele no quadro do marcador (± 2); ninguém atravessa laje nem pilar.

### R19 — Asfalto, fenda, rampa e portal

**Entrega:** a cena 07 inteira e o "blockout v1" · **Anexar:** nada

- [ ] Prompt:
```text
Rodada R19 — Asfalto, fenda, rampa e portal. Escreva asfalto.py com pisada(ponto, quadro), fenda(), rampa(), portal() e fuga().
1. Pisadas: a cada pata que pousa na avenida, as placas num raio de 12 m afundam até 0,5 m no centro e levantam na borda, em 8 quadros.
2. C07_fenda: entre 1.180 e 1.240 m ao norte, ao lado da pista do G700, abre-se uma fenda de até 6 m de largura. Seis carros caem nela.
3. C07_fogo: quatro bolas de fogo saem da cabeça do fogo e caem em volta de 1.480 m. Cada placa sobe com atraso de distância ÷ 80 m/s.
   A rampa levanta e já está parada quando o carro chega.
4. fuga(): o G700 corre de 100 a 1.500 m, a 120 km/h, desviando dos destroços que já estão no lugar. Salta em C07_voo, com as medidas de
   "Medidas que valem".
5. Portal: abre com o carro no ar, e ele passa pelo meio. Ela se lança atrás; em 22.141, o quadro fica preto.
6. Renderize provas/conferencia/blockout_v1.mp4: todos os quadros usados, de uma câmera alta e parada por cena, em 540 × 960, com o número do
   quadro na imagem. Assista ao vídeo inteiro e liste os problemas por tempo.
```
- [ ] Conferência: velocidade de 120 km/h (± 3); voo de 2,6 s (± 0,1), com 10 m de altura (± 0,5); o carro passa a até 3 m do centro do portal, já aberto; o caminho dele não toca em nenhum objeto; a fenda não entra na pista dele.
- [ ] **Portão:** o Mestre aprova o blockout v1.

---

## Fase 5 — Sessão das torres (pedida pelo Mestre)

### R16 — As três torres de vidro e os saltos

> Sessão própria, com o Mestre.

**Entrega:** `PRD_TS_1` a `3` e a cena 06 · **Perguntas:** lugar, altura e distância das torres; marquises, antenas e cabeças que perseguem · **Anexar:** C3, G1 (referência: vídeo 3, 0:34 a 0:36)

Contas já prontas, para decidir com número: com 35 m de piso livre, o G700 chega a 74 km/h. Num vão de 20 m, ele cai 4,6 m; de 25 m, 7,3 m; de 30 m, 10,4 m. O estacionamento de onde ele sai está a 85,2 m.

- [ ] Prompt R16a:
```text
Rodada R16a — As três torres de vidro. Faça antes as perguntas da sessão, uma por vez.
Escreva torres.py com a função torres(lugares, alturas, vaos).
1. Esconda os prédios da cidade que saem do lugar e diga quais são.
2. Três torres do nosso desenho (PRD_TS_1 a 3): vidro do piso ao teto, um objeto por painel, caixilhos finos, sem varanda, pilares a 4 m da fachada,
   4,5 m por andar. Todo andar usado no salto tem pelo menos 35 m de piso livre em linha reta.
3. Antes de construir, mostre a conta de cada salto: velocidade, queda no vão e andar de chegada.
Mostre as três torres num plano aberto, como no vídeo 3.
```
- [ ] Prompt R16b:
```text
Rodada R16b — Os saltos do G700 (cena 06). Escreva saltos.py.
1. Em 18.001, o carro sai da vaga, passa pela borda sem mureta e salta para a primeira torre; atravessa cada andar e salta de novo, até o asfalto da
   Faria Lima, em 21.001. Acerte o começo da cena 07 ao lugar em que ele pousa.
2. Vidro de entrada e de saída de cada torre: os painéis que ele toca, mais um de cada lado, com quebra().
3. Pouso: a carroceria afunda 0,15 m e volta em 8 quadros.
4. Atrás dele, as cabeças, as marquises e as antenas que eu tiver confirmado. O New Century é atacado, mas não desaba.
Mostre três quadros por salto: saída, meio do vão e pouso.
```
- [ ] Conferência: a queda em cada vão bate com a conta (± 0,3 m); a velocidade nunca passa do que o carro acelera no piso que tem; o carro não atravessa pilar nem laje.
- [ ] **Portão:** o Mestre aprova as torres (R16a) e os saltos (R16b).

---

## Fase 6 — Posições e câmeras

### R20 — Posições e câmeras, plano por plano

**Entrega:** `CAM_*` e `decupagem/decupagem-ep01.md` · **Perguntas:** 9, 10 e 26 · **Anexar:** nada

Ponto de partida da sessão. O Mestre decide cada plano.

| Momento | Câmera proposta | De onde vem |
|---|---|---|
| Rua, com gente correndo | na mão, a 1,6 m, lente de 24 a 28 mm, correndo junto a 3 a 5 m/s, com tremor pequeno (5 cm e 0,6°) | pedido do Mestre; vídeo 2, 0:51 e 1:30 |
| Cafeteria e bar | parada atrás do balcão, com a vitrine no quadro | pedido do Mestre; vídeo 2, 1:20 |
| Elevador | dentro da cabine, de frente para Magaiver, com a cidade no vidro atrás dele | pedido do Mestre |
| Corredor | baixa, na frente dele, recuando rápido | escaleta, :81 |
| Presidência | com a Deise, que vê primeiro; depois, do ponto de vista de Magaiver | resposta do Mestre; escaleta, :97 |
| Ataque à torre | da rua, rente ao chão; depois sobe junto à fachada | vídeo 1, 4:32 a 4:53 |
| Queda | no ar, girando em volta da torre | escaleta, :110; vídeo 1, 5:05 |
| Escritórios | por dentro, inclinada junto com a laje | vídeo 1, 5:26 |
| Estacionamento | rente ao chão, deslizando até a frente do carro | escaleta, :121 |
| Saltos | aberta no ar, com as três torres; e presa na roda | escaleta, :131; vídeo 3, 0:34 |
| Fuga | atrás do carro, baixa; e o retrovisor | escaleta, :140 |

- [ ] Prompt, uma vez por cena:
```text
Rodada R20 — Posições e câmeras: <cena>. Um plano por vez.
1. Proponha o plano: o que ele mostra, onde ficam a Soberana, os personagens e o G700, duração (3 a 10 s), altura, lente, movimento e por quê.
   A Soberana fica parada; a destruição corre no tempo dela. Mostre o primeiro quadro, o do meio e o último, com a
   moldura da zona segura.
2. Espere a minha resposta antes do plano seguinte.
3. Aprovado, grave a câmera CAM_C<cena>P<nn>: vertical, 1080 × 1920, movimento em quadros-chave, marcador no início.
4. Confira: a ação dentro da zona segura; a escala contra escala/tabela-de-escala.md; a Soberana na posição combinada; o mesmo lado da ação do
   plano anterior.
5. Escreva a linha do plano em decupagem/decupagem-ep01.md.
```
- [ ] Conferência: todo plano de 3 a 10 s; ação dentro da zona segura no primeiro quadro, no do meio e no último; troca de lado só com motivo anotado.

### R21 — Animatic

**Entrega:** `provas/animatic_v<nnn>.mp4` · **Anexar:** nada

- [ ] Prompt:
```text
Rodada R21 — Animatic. Renderize a sequência aprovada em 1080 × 1920, com o nome do plano na imagem. Nas cenas 01 a 03, alterne Magaiver e a Soberana
com corte seco, na ordem da decupagem. Assista ao vídeo inteiro, liste os problemas por tempo, corrija o técnico e me mostre o resto.
```
- [ ] Conferência: a duração de cada plano bate com a decupagem (± 1 quadro).
- [ ] **Portão:** o Mestre aprova a decupagem e o animatic.

---

## Fase 7 — Luz e provas

### R22 — Luz, fumaça e tempestade

**Entrega:** `LUZ_*` e `luz.py` · **Pergunta:** 8 · **Anexar:** nada

- [ ] Prompt:
```text
Rodada R22 — Luz, fumaça e tempestade. Escreva luz.py.
1. Sol pela extensão Sun Position: latitude −23,5875, longitude −46,6796, fuso −3, no dia e na hora que eu responder. Fraco e avermelhado.
   Um sol só para todas as cenas.
2. Céu fechado: fundo cinza-escuro, um pouco mais claro no rumo do sol.
3. Fumaça: as colunas viram volumes simples, e uma camada cinza cresce acima dos 150 m a cada trecho destruído.
4. C03_eclipse, se confirmado: a força do sol cai a 5% em 12 quadros, fica 36 e volta em 24.
5. Relâmpagos da cabeça 6: clarão de 2 quadros.
6. Por dentro: luzes no lugar das luminárias. No estacionamento, escuro, só os faróis do G700.
7. Chuva: não entra na prova; vai no prompt do Flow.
Mostre um quadro por cena, com o rumo e a altura do sol.
```
- [ ] Conferência: rumo e altura do sol iguais aos da resposta (± 1°; para 21 de junho às 7h07, rumo 63° e altura 3°); a direção das sombras não muda dentro de uma cena.
- [ ] **Portão:** o Mestre aprova a luz.

### R23 — Provas cinza

**Entrega:** `provas/C<cena>P<nn>/` · **Anexar:** nada

- [ ] Prompt:
```text
Rodada R23 — Provas para o Flow. Escreva provas.py. Para cada plano aprovado:
1. C<cena>P<nn>_cinza_v<nnn>.mp4: EEVEE, materiais PROVA_, 1080 × 1920, 24 quadros por segundo, H.264.
2. _ini.png e _fim.png: o primeiro e o último quadro, renderizados pela câmera.
3. _cores_v<nnn>.mp4: uma cor chapada por tipo de objeto. Só para conferência; nunca vai ao Flow.
Assista a cada prova inteira e marque, item por item, o que a decupagem pede e o que aparece.
```
- [ ] Conferência: resolução, quadros por segundo e duração de cada arquivo batem com a decupagem.

### R24 — Fechar o blockout

**Entrega:** a tabela final · **Anexar:** nada

- [ ] Prompt:
```text
Rodada R24 — Fechamento. Monte a tabela: plano, duração, itens cumpridos, itens que falharam e o caminho da prova. Diga o que ficou para trás e por quê.
```
- [ ] **Portão:** o Mestre aprova o blockout completo.

---

## Fase 8 — Google Flow

O agente monta cada pacote em `flow/R<nn>-<plano>/`, com os anexos numerados e o `LEIA.md`. O Mestre gera e salva em `volta/`.

### R25 — Aparência e piloto

**Entrega:** três imagens aprovadas e a decisão entre o caminho A e o B · **Pergunta:** 11

**Parte 1, a aparência** (Nano Banana 3, uma imagem por geração). Os prédios são nossos e ainda não têm rosto: estas três imagens passam a valer para todos os planos.

| Anexar | Salvar em |
|---|---|
| `01-torre-cinza.png`, render da torre inteira | `volta/torre.png` |
| `01-presidencia-cinza.png`, render do andar 33 por dentro | `volta/presidencia.png` |
| `01-avenida-cinza.png`, render da Faria Lima a 1,6 m | `volta/avenida.png` |

- [ ] Prompt da torre:
```text
Turn this gray 3D model into a photorealistic exterior photo of a fictional 160-meter office tower in São Paulo, Brazil, vertical 9:16. Keep the exact shape, proportions and camera angle: two long curved glass facades that meet at sharp vertical edges, a recess on one tip with a glass panoramic elevator, a thin steel line every eight floors, and a top floor made entirely of glass. Blue-gray reflective glass, slim dark mullions. Heavy storm clouds, rain, low blood-red sun behind the clouds. Do not add logos, signs, text or any real brand.
```
- [ ] Prompt da presidência:
```text
Turn this gray 3D interior into a photorealistic photo of the top-floor office of a technology company founder in São Paulo, vertical 9:16. Keep the exact layout and camera angle: floor-to-ceiling glass on every side, wood panels, a large desk, an armchair, expensive and over-decorated. Through the glass: the city under heavy rain, dark clouds and a low blood-red sun. Do not add people, logos, signs or text.
```
- [ ] Prompt da avenida:
```text
Turn this gray 3D street model into a photorealistic photo of a wide business avenue in São Paulo, Brazil, vertical 9:16. Keep every building in the same position and at the same height: two four-lane roadways, a central strip with trees and a bike path, office buildings of glass, stone and exposed steel. All buildings are fictional: no logos, no signs, no readable text. Heavy rain, wet asphalt, dark storm clouds, low blood-red sun, smoke in the distance.
```
- [ ] **Portão:** o Mestre aprova as três.

**Parte 2, o piloto** (Omni Flash 1.2 editando a prova)

Pacote, na ordem de anexar:
1. `01-prova-C<cena>P<nn>.mp4`
2. `02-soberana-corpo-inteiro.jpg` (S1)
3. `03-soberana-busto.jpg` (S4)
4. `04-soberana-45.jpg` (S2 ou S3, o lado que aparece no plano)
5. `05-torre.png` (a aprovada na parte 1)
6. `06-avenida.png` (a aprovada na parte 1), ou `06-g700.jpg` (G1) se o carro aparece

Passos do `LEIA.md`, com os nomes dos botões a confirmar no próprio piloto:
1. Abrir o Flow, projeto "JETOUR Blockout".
2. Enviar o arquivo 01 e escolher editar o vídeo com o Omni Flash 1.2, no trecho inteiro.
3. Anexar de 02 a 06. Se a tela aceitar menos, a prioridade é 02, 03, 05, 06, 04.
4. Gerar com o Prompt A e salvar em `volta/C<cena>P<nn>_A1.mp4`. Gerar com o Prompt B e salvar `_B1.mp4`.
5. Se um sair quase certo, mandar a Correção na mesma conversa e salvar `_A2` ou `_B2`.

- [ ] Prompt A, curto:
```text
Turn this gray 3D blockout into realistic cinematic live-action footage of São Paulo, Brazil, vertical 9:16. Heavy rain, dark storm clouds, thick smoke and a low blood-red sun on the horizon. Use the blockout only as a guide for camera movement, layout, scale and the timing of the destruction. Do not show any gray blocks or untextured shapes in the final video. The motionless creature in the blockout is only a placeholder for size and position: replace it with the living seven-headed dragon from the reference images. Keep the camera path, the breaking glass, the falling debris and the explosions exactly as in the blockout. Action: <what happens in the shot>.
```
- [ ] Prompt B, com tempo:
```text
Turn this gray 3D blockout into realistic cinematic live-action footage, vertical 9:16, in a single unbroken shot. Use the blockout only as a guide for camera movement, building layout, scale, the position of each element and the timing of the destruction. Do not show any gray blocks, untextured shapes or wireframes.
Setting: <place of the shot, e.g. "a wide business avenue in São Paulo, Brazil">, heavy rain that never stops, dark storm clouds, thick smoke filling the sky, low blood-red sun on the horizon, sun direction as in the blockout.
The motionless creature in the blockout is only a placeholder for size and position: replace it with the living dragon from the reference images: dark body, seven heads on long plated necks, each head a different color, fire glowing inside the eyes, orange and wine-colored leather wings, bone-colored chest, seven tails. It is 120 meters tall, taller than almost every building on the avenue and shorter than the 160-meter glass tower. Keep its size exactly as in the blockout.
Action: <timeline of the shot, e.g. "At the start, ... After 2 seconds, ... After 4 seconds, ...">.
Keep the same camera move, the same building positions and the same moment for each break, fall and explosion as in the blockout. Do not add on-screen text, logos or watermarks.
```
- [ ] Correção, na mesma conversa:
```text
Keep everything else the same. <one change only, e.g. "Make all seven heads of the dragon clearly visible above the towers.">
```
- [ ] Conferência: o agente assiste a cada volta inteira e marca: câmera com o mesmo movimento e o mesmo enquadramento no começo e no fim; prédios no lugar; sete cabeças quando a prova mostra sete; cada quebra, queda e explosão a até 0,5 s do marcador; nenhum bloco cinza; 9:16; nenhum texto na imagem.
- [ ] **Portão:** se o A ou o B passou, ele vale para todos os planos. Se os dois falharam em câmera ou em tempo, segue a R26.

### R26 — Caminho B, só se o piloto reprovar o A

Pacote: `01-ini.png`, `02-fim.png` e as referências 02 a 06 do piloto, renumeradas de 03 a 07.

- [ ] Passo 1, Nano Banana 3, uma vez para cada quadro. Salvar `volta/ini_real.png` e `volta/fim_real.png`:
```text
Turn this gray 3D blockout frame into a photorealistic cinematic film frame of São Paulo, Brazil, vertical 9:16. Keep the exact composition, camera angle, building positions and scale. Do not show gray blocks or untextured shapes. The giant creature is the seven-headed dragon from the reference images. Heavy rain, dark storm clouds, thick smoke, low blood-red sun on the horizon.
```
- [ ] Passo 2, vídeo por quadros: Omni Flash 1.2, de 3 a 10 s, ou Veo 3.1 Lite, de 4, 6 ou 8 s:
```text
In a single unbroken shot, the camera <movement from the shot list>. <action with timing, e.g. "After 2 seconds, ...">. Keep the first and last frames exactly as given. Do not add on-screen text or logos.
```
- [ ] Conferência: os critérios da R25.
- [ ] **Portão:** o Mestre escolhe o caminho A ou o B para cada plano difícil.

### R27 — Produção, plano a plano

**Entrega:** um `C<cena>P<nn>_APROVADO.mp4` por plano

- [ ] O agente monta `flow/R27-C<cena>P<nn>/` no modelo do caminho vencedor, com o prompt já preenchido: lugar, ação com os tempos do relógio e referências do plano.
- [ ] O Mestre gera. O agente assiste a cada versão inteira, aplica os critérios da R25 e indica a melhor. O Mestre aprova.

### R28 — Montagem

**Entrega:** `flow/R28-montagem/volta/ep01_previs_v001.mp4`

- [ ] Montar os planos aprovados na ordem da decupagem. Cenas 01 a 03 em montagem paralela, com corte seco entre Magaiver e a Soberana, até ela atacar a torre.
- [ ] O agente assiste à montagem inteira e confere ordem, duração e continuidade contra o animatic.

---

## Autoavaliação do plano (19/12/2026)

**Cobertura do pedido**

| Pedido do Mestre | Onde está |
|---|---|
| Parte de uma cidade, dentro do círculo do Google Earth | R02 a R05 |
| Faria Lima com detalhe, cafeterias e bares | R04 |
| Prédio inserido depois da cidade pronta | R06 |
| Elevador panorâmico e presidência toda de vidro | R06 e R07 |
| New Century e o estacionamento do G700 | R08 |
| Vidros, blocos de pedra e aço pendurado | R14 |
| Carros amassados e explosões que continuam | R17 |
| Prédios que desabam; a torre que tomba e encosta | R15 |
| Asfalto, fenda, rampa e portal | R19 |
| Tudo causado pela Soberana | Google Flow, R25 a R27 |
| Montagem paralela, com a Deise vendo primeiro | R20, R21 e R28 |
| Três torres de vidro, em sessão própria | R16 |
| Movimento de câmera e posição dos elementos e personagens | R20 e R21 |
| Luz, tempestade e fumaça | R22 |
| Prompt e imagens de cada rodada | todas as rodadas e "Imagens para anexar" |
| Google Flow | R25 a R28 |

**O que pode mudar o plano:** as respostas do Mestre em cada plano da R20 e o piloto (R25), que decide o caminho no Flow.

**O que não está provado:** que o Omni Flash 1.2 respeita câmera, escala e tempo de uma prova cinza com destruição. Não há teste público. Por isso o piloto vem antes da produção.

## Execução

Recomendo a execução **nativa**: o Claude Code, nesta casa, rodada por rodada, com os portões do Mestre. As rodadas dependem do mesmo Blender aberto, a ponte é uma só, e os portões pedem o olho do Mestre. Subagentes em paralelo disputariam a mesma ponte.
