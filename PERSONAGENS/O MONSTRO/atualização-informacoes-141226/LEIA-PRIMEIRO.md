# Dragão da Jetour — leia primeiro

**Regra inviolável do Mestre (14/12/2026):** esta pasta é a **única fonte** do projeto Dragão da Jetour. Toda informação e todo arquivo do Dragão são pegos e usados daqui. **Nenhuma outra pasta é usada.** Material novo do Dragão é salvo aqui.

## Como perguntar

- Ferramenta `dragao_rag_query` (servidor `dragao-rag`).
- Sem a ferramenta, dentro desta pasta: `node "_rag/consultar.mjs" "sua pergunta"`.
- A busca lê os textos (`.md`) daqui, não as imagens. Ao criar ou mudar arquivo do Dragão, anotar em `catalogo/`.

## Onde está o que se pede

- **Escultura 3D em argila cinza aprovada (22/12/2026):** `escultura-3d/v7-rebuild-ref/final-argila/renders-4k-v9-hero/soberana-v9-hero-120m-argila.blend` (V9 Hero Contínuo, `12,85M` tris, `120,00 m`, peça única costas→sacrum→7 caudas), `.glb`, `.stl` (`250 mm`) e `renders-4k-v9-hero/` — detalhes em `escultura-3d/LEIA.md`
- **Versão atual do Dragão no documento mestre (14/12/2026):** `versao-atual/` — busto, corpo inteiro de frente e corpo a 45° pelos dois lados, em cor. São as únicas imagens do Dragão no documento mestre, por ordem do Mestre.
- Textura com máximo detalhe (argila cinza, as últimas): `dragão-2k-ultimastexturas-maxdetalhe/`
- Argila aprovada em maior resolução (5504×3072): `argila-5k-defimedia-testeparatexturareal/`
- Versão em cor aprovada: `aprovados/cor/`
- Busto em cor da fase 2: `texturas/insercao-argila/aprovadas/busto-cor-final.png`
- Busto em cor com a cinza vulcânica aprovada: `texturas/insercao-argila/aprovadas/busto-cinzas-final.png`
- Chapas de textura 2K (40): `texturas/chapas-2k/`, índice em `texturas/chapas-2k/index.html`
- As sete cabeças (nome, como reconhecer, o que cada uma solta, como age) e as cenas: `ficha/ficha-do-dragao.md`
- Prompts da argila no Google Flow: `prompts-flow/`
- Dragão em cor nas duas poses da argila, rodadas para o Google Flow (14/12/2026, ainda sem imagem gerada): `texturas/insercao-argila/flow/cor-corpos/`, índice em `texturas/insercao-argila/flow/cor-corpos/00-LEIA-PRIMEIRO.html`
- Referências do Mestre: `refs/`
- Vídeos de referência de cena (Godzilla, Pacific Rim, Transformers): `pesquisa/CENA 04 - MONSTROS/`, lista em `catalogo/videos.md`
- Lista arquivo por arquivo: `catalogo/imagens.md`, `catalogo/texturas.md` e `catalogo/videos.md`

## Pastas e situação

- `escultura-3d/` — **APROVADA** (22/12/2026): escultura 3D oficial em argila cinza V9 Hero Contínuo (`12,85M` tris, `120,00 m`, `.blend`, `.glb`, `.stl` `250 mm` e 8 renders 4K).
- `aprovados/` — aprovados: argilas e cor.
- `argila-5k-defimedia-testeparatexturareal/` — argila aprovada em 5K, para teste de textura real.
- `argilas-5k-mediodetalhe/` — cópia idêntica das três argilas 5K acima.
- `argila-ultimas-text/` — pasta criada pelo Mestre, vazia em 14/12/2026.
- `dragão-2k-ultimastexturas-maxdetalhe/` — últimas texturas, máximo detalhe (organização do Mestre).
- `versao-atual/` — **versão atual**, escolhida pelo Mestre em 14/12/2026 (cópias 4K, ampliadas de 2720×1530).
- `testes-criatura-realista-naoaprovados/` — **NÃO aprovado** (testes em cor), exceto `busto-cor.jpg` e `criatura-inteira.jpg`, que são os originais da versão atual.
- `busto-colorido-detalhescartoon-não aprovado/` — **NÃO aprovado** (detalhe de desenho animado).
- `texturas/` — banco de texturas (fotos reais, recortes, chapas) e a aplicação no busto.
- `diretiva/` — diretiva mestre de escultura (atenção: fala em nove cabeças; vale sete).
- `pesquisa/monstro-texturas/` — pesquisa das texturas, elementos e pedidos.
- `pesquisa/CENA 04 - MONSTROS/` — 7 vídeos de referência de cena, trechos de filmes de outros estúdios; não são o Dragão.
- `prompts-flow/`, `refs/`, `desenho/`, `capa/` — prompts, referências, ferramentas de marcar e ampliar imagem, capas.
- `ficha/`, `catalogo/`, `_rag/` — ficha da escaleta, listas de arquivos e a busca.
- `_registro/` — origem de cada arquivo trazido para cá em 14/12/2026.

## Decisões do Mestre que valem

- **Escultura 3D oficial em argila cinza aprovada (22/12/2026):** `escultura-3d/v7-rebuild-ref/final-argila/renders-4k-v9-hero/soberana-v9-hero-120m-argila.blend` (V9 Hero Contínuo, `12,85M` tris, `7 × 7`, escala `120,00 m`, costas e 7 caudas em peça única contínua conforme `v3-costas-7x7`).
- **Cada cabeça tem nome, jeito de agir e um ataque próprio (22/12/2026):** 1 Soberana, 2 Peçonha, 3 Fornalha, 4 Gélida, 5 Vendaval, 6 Tempestade, 7 Estrondo. Usar o nome em todo o projeto. Mapa em `ficha/mapa-das-sete-cabecas.jpg`.
- O Dragão tem **sempre 7 cabeças e 7 caudas** (08/12/2026).
- A cabeça central fica só com os dois chifres grandes de cima; os laterais saíram (08/12/2026). A versão em cor ainda tem os laterais.
- Argila é escultura de verdade, não desenho: detalhe em relevo, nada de linhas (08/12/2026).
- Corpo escuro, asas laranja e vinho, peito cor de osso, cabeças de cores diferentes, olhos de fogo (14/12/2026, conforme `versao-atual/`; substitui "preto, cabeças escuras").
- Cor em duas fases: primeiro só textura na argila cinza, depois luz e cor; pelos preto e vermelho-sangue (09/12/2026).
- Cinza vulcânica na intensidade leve (09/12/2026).

## Fora desta pasta (histórico, não é fonte)

`PERSONAGENS/O MONSTRO/cor/`, `sem-chifres/`, `primeiros-erros/`, `busto-v01.html`, `busto-v01_files/` e tudo em `.claude/worktrees/`.
