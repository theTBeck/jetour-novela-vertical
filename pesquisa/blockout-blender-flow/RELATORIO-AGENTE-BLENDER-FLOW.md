# Agente → Blender → Google Flow: qual caminho funciona

Pesquisa de 17/12/2026 para o blockout do Episódio 01 da Novela Vertical JETOUR. Atualizada em 19/12/2026, com as respostas do Mestre e com a base da cidade já baixada, medida e testada.

**Pedido do Mestre:** escolher, com fonte verificada, o melhor fluxo entre Claude Code, Antigravity ou Grok, passando pelo Blender e terminando no Google Flow. O objeto é o blockout de um trecho de São Paulo, com um prédio herói inserido depois da cidade pronta. O blockout é a maquete 3D cinza de pré-visualização. Nele entram vidro estourando, carro explodindo e prédio caindo, tudo causado pelo Dragão da Jetour.

**Método:** fontes-verídicas. Só entra afirmação de página aberta nesta sessão ou de arquivo lido no disco. Onde não houve fonte, está escrito "Não sei".

---

## Resposta curta

1. **Caminho:** o agente escreve Python dentro do Blender por uma ponte do Model Context Protocol (MCP), o protocolo que liga o agente ao programa. A cidade vem de dados abertos: o levantamento a laser da Prefeitura de São Paulo, o Overture Maps e o OpenStreetMap. O agente anima câmera, luz e ação. Depois renderiza uma **prova cinza** em 9:16 para cada plano. No Google Flow, o modelo **Omni Flash 1.2** edita essa prova, com as imagens canônicas do Dragão e do G700 como ingredientes.
2. **Agente:** **Claude Code com Claude Opus 5.5.** Ele tem nota medida (74,1 de 100 no VibePrevisBench) e já está ligado ao Blender nesta máquina. Também carrega as regras e a memória do projeto. Antigravity e Grok também ligam no Blender, mas não trazem ganho comprovado (seção 1).
3. **Prova pública** do trecho "vídeo cinza do Blender → Omni Flash 1.2 → filmagem realista com destruição": **não encontrei.** A base existe. O VibePrevisBench afirma que modelos de vídeo controláveis seguem uma prova cinza de layout, movimento e câmera. O guia oficial do Omni mostra um desenho virando filmagem, usado só como guia de movimento. Por isso o plano começa com um **piloto de um plano** antes de produzir o resto.
4. **A cidade 3D do Google (Photorealistic 3D Tiles) está fora.** A política proíbe guardar o conteúdo, usar fora do ar e montar modelo 3D com ele. O laser da Prefeitura, o Overture e o **OpenStreetMap estão liberados**, com crédito (seção 3).
5. **O maior risco medido são as ruas.** No VibePrevisBench, ruas e centros antigos tiveram a pior nota de regra (51,5) e de medida (30). Mesmo assim, o juiz visual deu 79,5 a essas provas. Ou seja, a prova parece certa antes de estar no lugar certo. Por isso o plano exige conferência numérica de cada medida.

---

## 1. Os agentes

| Agente | Liga no Blender? | Modelo com nota no VibePrevisBench | Nota geral | O que pesa |
|---|---|---|---|---|
| **Claude Code** | Sim. A ponte MCP for Blender já está configurada nesta máquina | Claude Opus 5.5 (esforço alto) | **74,1** | 4º lugar entre 11. É o agente pai da casa. Lê a pasta canônica do Dragão, as regras e a memória |
| **Antigravity** (Google) | Sim. Aceita servidor MCP local no aplicativo, no terminal (`agy mcp add`) e no editor | Gemini 4 Argon (esforço alto) | 75,0 | O Argon foi o 1º em ruas e centros antigos, mas **só existe no plano Enterprise**. Nos planos Pro e Ultra estão Gemini 4 Neon, Carbon e Hydrogen, sem nota no teste, e o mesmo Claude Opus 5.5 |
| **Grok Build** (xAI / SpaceXSI) | Sim. `grok mcp add`; lê sozinho as ligações MCP de `~/.claude.json` e `.cursor/mcp.json` | Não testado | Não sei | Só demonstração de imprensa: o Grok 4.5 montou uma nave de 86 mil triângulos, com materiais e esqueleto, no Blender (agosto de 2026). Não é teste comparável |

O primeiro lugar do teste ficou fora da lista do Mestre: GPT-6 Astra (77,7), no Codex CLI. Os modelos GPT rodaram no Codex CLI. Todos os outros rodaram dentro do Claude Code. O teste mede o modelo, não o programa do agente.

**O que o VibePrevisBench mostrou** (242 tarefas, 11 agentes, juiz visual Gemini 4, com concordância de 0,92 com juízes humanos):
- Todos já dominam câmera e encenação básicas. Falham nos pedidos difíceis.
- Mais planos derrubam a nota. Em vídeo real, a nota de regra cai de 52,0 (1 a 6 planos) para 46,0 (16 planos ou mais).
- Os agentes olham as próprias imagens, mas não corrigem os erros. Os autores pedem conferência item por item da imagem contra o pedido.

**O que o relato de uso diz** (MindStudio, 06/05/2026, sobre Claude com a ponte MCP do Blender):
- **Funciona bem:** montar a cena, objetos, luzes e câmera; duplicar e arrumar objetos.
- **Irregular:** pilhas de modificadores; alinhar muitos objetos.
- **Falha:** formas orgânicas, curvas e tempo de animação, Geometry Nodes, julgamento visual ("parece certo?").

**O que isso muda no plano:**
- O Dragão do blockout é feito de peças simples articuladas.
- O tempo de cada ação é digitado em quadros, a partir do texto-fonte (a escaleta v1.0).
- Cada rodada termina com lista de conferência e aprovação do Mestre.

---

## 2. A ponte com o Blender

- **MCP for Blender** (antigo blender-mcp, projeto de ahujasid, não é do Blender):
  - comunicação nos dois sentidos com o Blender e execução de código;
  - conferência visual em vários ângulos, câmera, malha, raio-X e render;
  - bibliotecas de objetos (Poly Haven, Sketchfab, Poly Pizza) e geradores 3D.
  - Avisos do próprio projeto: o `execute_blender_code` roda Python sem trava, então é preciso salvar sempre; só pode rodar uma instância do servidor; a telemetria é opcional e pode ser desligada.
  - Ele também transforma a animação da câmera em vídeo realista, pelo MiniMax H3, no plano Premium. Isso fica fora do fluxo pedido, que termina no Flow.
- **Servidor MCP oficial do Blender Lab:**
  - leve, voltado a análise, scripts e depuração;
  - exige Blender 5.1 ou mais novo e o complemento mcp v1.0.3;
  - avisa que roda código do modelo sem travas e recomenda máquina virtual.
- **Nesta máquina, em 17/12/2026:**
  - Blender 5.3 instalado;
  - presentes: BlenderGIS, LeoMoon LightStudio, Gaffer, LumiFlow, dream_textures, o complemento da ponte e a extensão mcp do Blender Lab;
  - Cell Fracture 0.2.1 e Sun Position 4.4.0 já estão baixados (19/12/2026) e funcionaram num Blender de teste, isolado do Blender do Mestre. A instalação no Blender dele é a primeira rodada do plano;
  - na checagem, a porta 9877 não respondeu: o Blender estava fechado ou com a ponte desligada.
- **Regra da casa** (`visual-cinema.mdc`): usar o Blender já conectado, pela MCP for Blender na porta 9877, e nunca abrir uma segunda ponte no mesmo arquivo.

---

## 3. A cidade

**Situação em 19/12/2026:** a base está pronta e já foi montada num Blender de teste. As imagens estão em `pesquisa/blockout-blender-flow/teste-da-cidade/`.

- **Google Photorealistic 3D Tiles: não usar.** A política da Map Tiles interface de programação (API) proíbe:
  - pré-carregar, armazenar ou usar o conteúdo fora do ar;
  - "construir modelos 3D ou de terreno" a partir dele.
  - Vídeo promocional só é aceito com até 30 segundos, sem Street View, falando das funções do próprio aplicativo e marcado "for promotional purposes only". Um filme da Jetour não cabe nisso.
- **O que entra, com licença aberta:**

| Fonte | O que dá | Licença declarada |
|---|---|---|
| Laser da Prefeitura de São Paulo, 2017 (projeto M3DC): 20 folhas, 740 MB, 126,6 milhões de pontos | altura dos prédios, chão, copa das árvores e a cor vista de cima | O registro da Amazon declara GPL v3 e pede citação. A Prefeitura publica os dados do GeoSampa em CC BY-SA 4.0 |
| Overture Maps, versão 2026-12-16.0 | contorno dos prédios; junta OpenStreetMap, Microsoft e Google Open Buildings | ODbL |
| OpenStreetMap | ruas, faixas, sentido e nomes | ODbL |
| Google Open Buildings 2.5D (2023), conjunto aberto e separado do Google Maps | altura por satélite, só onde falta o laser | CC BY 4.0 ou ODbL |

- **Por que não só o mapa.** Com o mapa sozinho, 32% da área construída acima de 8 m ficava de fora, e as alturas passavam das medidas pelo laser.
- **Por que não o BlenderGIS.** Ele traz só o mapa. Os dois scripts do projeto, `base_da_cidade.py` e `montar_cidade.py`, refazem a cidade inteira sempre igual, em cerca de 2 minutos.
- **O que a base mede:**

| Medida | Valor |
|---|---|
| Área | o círculo do Mestre (raio de 1.030 m), mais 600 m em volta da torre; blocos genéricos até 3 km |
| Blocos reais | 5.299: 3.776 do mapa e 1.523 que só o laser mostra |
| Cobertura | 92,3% da área construída acima de 8 m |
| Altura | 4.883 blocos medidos pelo laser; erro mediano de 1,1 m; 90% da área com erro de até 6,4 m |
| Ruas e árvores | 570 trechos de rua e 36.414 árvores |
| No Blender | 4.141 objetos, montados em cerca de 1 segundo; altura igual à da base nos 612 prédios soltos |

- **Os lugares da história, medidos:**
  - **Infinity Tower:** 107 m de cobertura no laser e 118 m na ficha do Skyscraper Center. A planta tem forma de barco, com um recorte na ponta norte. No blockout ele sobe para 160 m, por decisão do Mestre. O segundo mais alto da cena tem 140 m e fica a 952 m dali.
  - **New Century:** 89 m de altura e 35 × 34 m de planta, a **60,5 m** da torre. O contorno do mapa estava fora do lugar; o nosso sai do laser.
  - **Faria Lima:** 61 m de fachada a fachada (mediana; de 50 a 97 m). São duas pistas de 4 faixas, com canteiro de 6 a 7,5 m e ciclovia no meio. Passa a uns 250 m da torre.
- **Limite conhecido:** o laser é de 2017. Prédio mais novo depende do mapa (150 blocos) ou do satélite (78 blocos). O Faria Lima B32, por exemplo, ainda era obra.
- **Licença, na prática** (não é parecer jurídico):
  - o filme é uma obra feita com os dados, e a ODbL pede só o aviso de origem;
  - a base de dados derivada ficaria sob a mesma licença se fosse publicada. Ela não sai do computador.
- **Crédito para o filme:** "Dados da cidade: © OpenStreetMap contributors; Overture Maps Foundation; Microsoft; Google Open Buildings; Prefeitura do Município de São Paulo (laser M3DC 2017 e GeoSampa)."
- **Fachadas:** o Mestre decidiu por desenho próprio em todo prédio que quebra. Isso evita destruir um prédio real reconhecível num filme de marca.

---

## 4. Destruição, câmera e luz

- **Corpo rígido (Rigid Body):** o manual do Blender 5.3 cobre a criação, as propriedades, o mundo da simulação com cache, as restrições entre peças e as dicas de animação, estabilidade e escala. É a base para vidro caindo, laje partindo e carro arremessado.
- **O que o teste mostrou** (19/12/2026, num Blender à parte, com `06 BLOCKOUT 3D/ferramentas/teste_quebra.py`):
  - vidro e carro obedecem à velocidade pedida e caem pela física;
  - prédio de blocos soltos **não** desaba sozinho: o atrito segura a pilha. No blockout, ele desce andar por andar, por quadros-chave, e só a fachada vai para a física;
  - numa torre inclinada a 30°, as impressoras (atrito 0,4) escorregam logo, e as mesas (0,8) só despencam quando a torre bate e para. Por isso os móveis giram com a torre e só passam para a física na cena 05;
  - o comando Bake To Keyframes falha sem janela. O script `quebra.py` grava os quadros por conta própria.
- **Cell Fracture:** extensão da comunidade que quebra um objeto em pedaços. Fez parte do Blender até a versão 4.1. Hoje é oferecida "como está", com suporte limitado, na versão 0.2.1. Fica no menu Object › Quick Effects. Testada no Blender 5.3: com 10 pontos de semente, um painel virou 10 pedaços. A extensão soma um ruído de 0,5 mm sem semente; o `quebra.py` fixa esse ruído, e assim a mesma semente dá sempre os mesmos pedaços.
- **Sun Position:** extensão que posiciona e anima o sol pela localização, data e hora, com o cálculo da agência americana de oceanos e atmosfera, a NOAA. Cria sol, céu e uma visualização. Está na versão 4.4.0. Testada no Blender 5.3: bateu com o cálculo solar nas três datas conferidas.
- **G700:** a página oficial da Jetour dá 5.198 × 2.050 × 1.956 mm, entre-eixos de 2.870 mm, vão livre de 230 mm, de 3.070 a 3.200 kg e 0 a 100 km/h em 4,6 s. O carro do blockout sai com essas medidas.
- **Zona segura 9:16:** o dossiê DR05 do projeto combina as margens do Reels, do TikTok e do Shorts em 1080×1920. A ação importante fica dentro de **x 120–780, y 288–1248** (660×960 pixels).

---

## 5. Google Flow

- **Modelos no Flow em dezembro de 2026:**
  - vídeo: **Omni Flash 1.2** e **Veo 3.1 Lite**;
  - imagem: Nano Banana 3 (1K ou 2K, até 14 referências), Nano Banana 2 Lite e Nano Banana 2.1;
  - o Nano Banana Pro, que hoje é só do plano Ultra, **sai do ar em 22/12/2026**.
- **Editar vídeo enviado, no Omni Flash 1.2:**
  - entrada de até 60 s e 1 GB, em .mov, .mp4, .avi ou .wmv, cortada para até 30 s;
  - trecho editado de até 10 s, ou 15 s nos planos AI Plus, Pro e Ultra;
  - prompt mais ingredientes opcionais, com até 3 rodadas de conversa por edição;
  - custa os mesmos créditos por segundo que uma geração;
  - estender o vídeo só nos planos pagos;
  - a edição de vídeo enviado **não** funciona na União Europeia e vizinhos, na Suíça e no Reino Unido. **No Brasil, funciona.**
- **Omni Flash 1.2 pela documentação da interface de programação (API):**
  - aceita 9:16, com duração de 3 a 15 s;
  - quadro inicial e final de 3 a 10 s;
  - extensão de 3 a 10 s por vez, até 30 s;
  - até 6 imagens de referência;
  - vídeo de entrada para edição de até 15 s.
  - Para escrever o prompt:
    - não existe prompt negativo; escreve-se "Do not…";
    - "In a single unbroken scene" evita cortes;
    - o tempo se marca com "After 3 seconds…";
    - na edição, o prompt é simples e termina com "Keep everything else the same".
  - O exemplo oficial transforma um desenho em filmagem realista "usando o desenho só como guia de movimento".
- **Veo 3.1 Lite:**
  - gera vídeo de texto e de quadros (só o inicial, ou o inicial e o final), com 4, 6 ou 8 s;
  - os ingredientes só valem para 8 s;
  - não edita vídeo enviado e não estende.

---

## 6. Veredito: o fluxo escolhido

```
Mestre: fichas de locação (local + comportamento de cada elemento)
  → Claude Code (Opus 5.5) + MCP for Blender (porta 9877)
  → Blender 5.3: cidade (laser da Prefeitura + Overture + OpenStreetMap) → prédio herói e vizinho → G700, Soberana e pessoas
  → destruição (Rigid Body + Cell Fracture)
  → sessão das torres do salto → sessão de câmeras, cena por cena → luz (Sun Position, São Paulo)
  → prova cinza .mp4 por plano (até 10 s)
  → pacote do Flow por plano (imagens numeradas + LEIA.md + volta/)
  → Mestre no Flow: Omni Flash 1.2 edita a prova
  → reserva: quadros inicial e final → Nano Banana 3 → vídeo por quadros (Omni ou Veo 3.1 Lite)
```

**Por que este caminho:**
- A prova cinza fixa layout, movimento e câmera (VibePrevisBench). Dentro do Flow, só a edição de vídeo do Omni Flash 1.2 usa a prova como guia de movimento. O Veo 3.1 Lite não edita vídeo enviado.
- É um plano por geração. Mais planos derrubam a nota dos agentes, e o Omni pede cena contínua.
- A cidade vem de dados reais, e não da imaginação espacial do agente, porque rua é o ponto mais fraco medido.

---

## 7. O que eu não sei

- Se o Omni Flash 1.2 mantém câmera, escala da Soberana e tempo da destruição a partir de uma prova cinza. Não há teste público. O piloto responde.
- Quantos ingredientes a tela de edição do Flow aceita. A interface de programação (API) aceita 6.
- A nota do Gemini 4 Neon, Carbon e Hydrogen e do Grok em blockout 3D.
- Quais prédios do círculo subiram depois de 2017 e não estão no mapa nem no satélite.
- Se o cliente tem um modelo 3D do G700 que possa ceder.

---

## 8. Fontes

**Páginas abertas nesta sessão:**
1. VibePrevisBench — Chen et al., arXiv 2611.15789, enviado em 11/11/2026 e revisto em 18/11/2026 — https://arxiv.org/abs/2611.15789 e página do projeto https://vibeprevisbench.github.io/
2. MindStudio (blog) — "Claude + Blender MCP: What It Can Do, What It Can't", Luis Chavez-Mattos, 06/05/2026 — mindstudio.ai
3. Crypto Briefing — "Grok builds fully rigged 3D spaceship in Blender from text input", Editorial Team, 08/08/2026 — https://cryptobriefing.com/grok-3d-spaceship-blender-text-prompt/
4. SpaceXSI Docs (xAI) — "MCP servers", Grok Build, alterado em 23/11/2026 — https://docs.grok.com/build/features/mcp-servers
5. Google Antigravity Docs — "Model Context Protocol (MCP)" — https://antigravity.google/docs/mcp/
6. Google Antigravity Docs — "Choose a model" — https://antigravity.google/docs/models.md
7. GitHub (ahujasid) — README do MCP for Blender — https://github.com/ahujasid/mcp-for-blender
8. Blender Lab (blender.org) — "MCP Server" — https://www.blender.org/lab/mcp-server/
9. Central de Ajuda do Google Flow — modelos e recursos, onde usar o Flow, criar e editar vídeos — https://support.google.com/flow/answer/16353544 · /16352836 · /16353334 · /16894016 · /16935718
10. Google AI for Developers — "Generate and edit videos with Gemini Omni Flash" — https://ai.google.dev/gemini-api/docs/omni
11. Google Maps Platform — "Map Tiles API Policies" — https://developers.google.com/maps/documentation/tile/policies
12. OpenStreetMap — "Copyright and Licence" — https://www.openstreetmap.org/copyright
13. GitHub (vvoovv) — README do Blosm — https://github.com/vvoovv/blosm
14. Blender Extensions — Cell Fracture — https://extensions.blender.org/add-ons/cell-fracture/
15. Blender Extensions — Sun Position — https://extensions.blender.org/add-ons/sun-position/
16. Manual do Blender 5.3 — Rigid Body — https://docs.blender.org/manual/en/latest/physics/rigid_body/index.html

**Abertas em 19/12/2026, para a cidade, a torre e o carro:**

17. Registro de dados abertos da Amazon — laser da Prefeitura de São Paulo — https://registry.opendata.aws/pmsp-lidar/
18. GitHub (geoinfo-smdu) — Mapa 3D da Cidade (M3DC) — https://github.com/geoinfo-smdu/M3DC
19. Prefeitura de São Paulo — licença dos dados do GeoSampa — https://prefeitura.sp.gov.br/web/licenciamento/w/licen%C3%A7a-para-uso-de-dados-do-geosampa
20. Open Data Commons — ODbL 1.0 — https://opendatacommons.org/licenses/odbl/1-0/
21. OpenStreetMap Foundation — guia sobre obras feitas com os dados e guia de crédito — https://osmfoundation.org/wiki/Licence/Community_Guidelines/Produced_Work_-_Guideline e https://osmfoundation.org/wiki/Licence/Attribution_Guidelines
22. Overture Maps — créditos e licenças — https://docs.overturemaps.org/attribution/
23. Google Research — Open Buildings 2.5D — https://sites.research.google/gr/open-buildings/temporal/
24. Skyscraper Center — Infinity Tower — https://www.skyscrapercenter.com/building/infinity-tower/14616
25. ArchDaily Brasil — Infinity Tower, KPF e Aflalo & Gasperini — https://www.archdaily.com.br/br/01-73554/infinity-tower-kpf-e-aflalo-e-gasperini-arquitetos
26. Jetour — ficha técnica do G700 — https://jetourglobal.com/g700/specification
27. Consultor Jurídico (ConJur) — imagem de casa em publicidade e autorização do arquiteto (Superior Tribunal de Justiça, 2016) — https://conjur.com.br/2016-dez-08/uso-casa-publicidade-consentimento-arquiteto/

**Arquivos lidos no disco:**
- `01 ESCALETA/ESCALETA_JETOUR_v1.0.html` (Episódio 01, o texto-fonte do blockout)
- `roteiros/ep01/STUDIOPHOTON_ROTEIRO_JETOUR_V1.pdf` (Tratamento 01, dezembro de 2026, Gustavo Morais)
- `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/LEIA-PRIMEIRO.md` e `ficha/ficha-do-dragao.md`
- `pesquisa/deep-research-05-acao-916-elevador.md` (zona segura 9:16)
- `pesquisa/geo/LINKS-MAPS-EARTH.md` e `ep01-faria-lima-jk.kml`
- README do BlenderGIS instalado em `%APPDATA%\Blender Foundation\Blender\5.3\scripts\addons\BlenderGIS`
- `.cursor/rules/visual-cinema.mdc` (regra da casa para o Blender)
