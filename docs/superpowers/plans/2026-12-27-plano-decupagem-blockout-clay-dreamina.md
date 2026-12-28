---
tipo: plano
dono: TheMasterBECK
projeto: Novela Vertical Jetour G700
status: ativo
atualizado_em: 2026-12-27
rag_dedicado: blender-set-rag
---

# Plano Oficial de Execução — Set Virtual, Decupagem, Blockout 3D & Clay Rendering (Dreamina CapCut → Seedance / Seedream)

> **Conexão obrigatória na execução:** Este plano está indexado no servidor MCP dedicado **`blender-set-rag`** (em `.mcp.json` da novela e `~/.cursor/mcp.json`) e no **`cerebro-rag`**, além da consulta via terminal:
> `node "C:/TheMASTERBeck/repos-cursor/ops/blender-set/_rag/consultar.mjs" "sua pergunta"`

---

## 1. Pipeline Oficial de Blockout 3D e Geração (Decisão do Mestre — 27/12/2026)

1. **Todo Blockout 3D e Clay Rendering de cena é feito no Blender 5.3 com o plugin oficial da Dreamina CapCut:**
   - **Plugin:** `Seedance 2.5 Clay Render & Upload` (`jimeng_blender_uploader` v2.0.0, aba **`Dreamina`** no painel `N` do Blender 5.3).
   - **Função no fluxo:** posicionar arquitetura, atores (postes/cubos nas medidas reais), câmera/lente/movimento e luz motivada no Blender 5.3 → renderizar o **Clay Render / Preview 3D** pelo plugin da Dreamina (até `720 frames` / `200 MB`, `24 fps`, `9:16`) → usar esse *clay render* como referência geométrica, de câmera e de luz para gerar na **Dreamina CapCut**:
     - **Vídeo:** **Seedance 2.6** (`720p` para testes/off-line; `1080p` ou `4K` para planos aprovados).
     - **Imagem / Keyframes:** **Seedream 5.5** (`9:16` em `2K`).
2. **Trava de Segurança de Conta (OTS vs. Conta do Mestre):**
   - A conta da **OTS** é exclusiva da novela *O Sonho de Ofélia*.
   - Na preparação do blockout no Blender, o agente opera **somente render local** (sem clicar em `Generate`/`Canvas` e sem chamar geração na CLI enquanto a conta ativa for OTS). A geração só ocorre na conta **Dreamina / DreamMedia do Mestre** dedicada à JETOUR.

---

## 2. Ferramentas Oficiais do Set Virtual (`ops/blender-set/perfil` · Blender 5.3.0)

Todas testadas e aprovadas com zero erros (`ops/blender-set/testes/`):

| Função no Set | Ferramenta Oficial | Uso Prático |
|---|---|---|
| **Blockout & Clay Render** | **Dreamina Clay Renderer** (`jimeng_blender_uploader` v2.0.0, aba `Dreamina`) | Renderiza o *clay/preview* 3D por plano/câmera e envia como referência ao Seedance / Dreamina Canvas. |
| **Corpo, Lentes Fixas, Zoom e Rigs** | **STAGES Lens Lab 1.2.0** (`lens_lab`, aba `Lens Lab`) + `lentes-e-sensores.json` | 69 sensores/gates, 46 kits (Cooke S8/i, ARRI Signature Prime/Zoom, ZEISS Supreme, Panavision/SIGMA Zoom), rigs **Dolly / Orbit / Jib**, foco e keyframes. |
| **Câmera na Mão pelo Celular** | **Camera Controller 2.8.1** (aba `Camera Controller`) | Controle 6DoF ao vivo e gravação pelo **POCO X6 5G** na rede local. |
| **Luz Principal (por câmera)** | **LumiFlow** | Posiciona luzes por gestos direto na cena e guarda conjuntos de luz por câmera. |
| **Mesa de Luz / Exposição** | **Gaffer** | Painel único de potência (f-stops), temperatura (Kelvin), solo e mira de todas as luzes. |
| **Sol Físico de São Paulo** | **Sun Position 4.4.0** | Sol real de São Paulo (`-23.5505, -46.6333`, UTC `-3`) alinhado ao Norte da Faria Lima. |
| **Luz de Estúdio (Carro G700)** | **LeoMoon LightStudio** | Painel 2D/3D de reflexos e luzes de estúdio para o Jetour G700. |
| **Prévia Externa de Atores e Luz** | **ActorLab** (`3d-characters`) e **Direct Light** (`direct-light`) | Marcação rápida fora do Blender (20 poses/multidão) e mapa de até 5 atores e 6 luzes. |
| **Clonagem de Fotograma e Cor** | `CamGeoLab` + `DiffusionLight-Turbo` + `grade-images` v0.3.4 + DaVinci Resolve `21.1.2` | Leitura de lente/inclinação, extração de luz e matching determinístico de cor/look. |

---

## 3. Regras de Execução Cena a Cena e Equipe Sempre Ativa

1. **Cena a cena (proibido abrir todas as maquetes juntas):** abrir somente o recorte da cena atual (ex.: `atlas-antes_v002.blend` → cópia isolada `06 BLOCKOUT 3D/cenas/cena-XX/`).
2. **Atores no Blender:** sempre **poste ou cubo** na altura e largura exatas do personagem (ex.: Magaiver `1,80 m`, Deise `1,68 m`) com marcador de frente — proibido boneco balão/esfera.
3. **Ordem obrigatória da Equipe de Cinema a cada cena:**
   - **1. LINDEZA** (`@lindeza`): intenção dramática, marcação dos atores e lista de planos conforme o **Tratamento 04** (`roteiros/ep01/STUDIOPHOTON_ROTEIRO_JETOUR_V4.pdf`).
   - **2. KOlho** (`@kolho`): sensor, lente fixa ou zoom real, rig/movimento e plano de luz motivada (`camera-lighting`).
   - **3. DoiDONNA** (`@doidonna`): conferência de arquitetura, paleta, figurino e objetos com os cards aprovados e o `documento-mestre.html` (e `dragao-rag` para a Soberana).
   - **4. Continuidade** (`film-script-supervisor` + `ops/blender-set/daniskills/daniskills.mjs`): validação matemática de eixo, direção de olhar, lado da luz, figurino, props e salto focal (`sequenceContinuity` = 0 alertas).
   - **5. Síntese e Portão do Mestre:** consolidar numa proposta única por cena, montar o blockout no Blender com o plugin **`Dreamina`**, validar os quadros/clay render localmente e aguardar aprovação do Mestre antes de avançar ou gerar.

---

## 4. Cronograma de Cenas — Episódio 01 (Tratamento 04)

- [x] **Preparação do Set Virtual, Manuais no Cérebro, `blender-set-rag` e Plugin Dreamina Clay Renderer v2.0.0**
- [x] **Cena 1 · INT. ELEVADOR PANORÂMICO ATLAS (DIA)** — Set isolado montado (`06 BLOCKOUT 3D/cenas/cena-01/cena01_elevador_set.blend`), 4 planos (`25 mm`, `40 mm zoom`, `65 mm`, `32 mm`), luz **A + C** (céu de tempestade + sol frio filtrado + contra-luz de relâmpago pelo vidro), Deise no 33º andar, aberto com aba **`Dreamina`** pronta para *clay render* local (sem geração na conta OTS).
- [ ] **Cena 2 · INT. ANDAR DA PRESIDÊNCIA (DIA)** — Travelling/acompanhamento de Magaiver e Deise pelo corredor do 33º andar até a porta `PRESIDÊNCIA`.
- [ ] **Cena 3 · INT. SALA DA PRESIDÊNCIA E ATAQUE DA SOBERANA (DIA)** — Discussão junto à janela, chegada da Soberana (consultar `dragao-rag`), rugido/estilhaço (`Estrondo`), garganta acesa (`Soberana`), bote no elevador (`Peçonha`) e queda do piso.
- [ ] **Cena 4 · INT. ESTACIONAMENTO E ENCONTRO COM O G700 (DIA)** — Pouso de Magaiver, diálogo com o Display do G700, invasão (`Fornalha`) e disparo pela vidraça.
- [ ] **Cena 5 · EXT. VÃO ENTRE OS PRÉDIOS (DIA)** — Salto em câmera lenta do G700 entre os prédios, bote das cabeças e Deise passando com o iPad.
- [ ] **Cena 6 · INT. PRÉDIO VIZINHO (DIA)** — Travessia desviando de mesas/colunas, alerta de 70 m no display, cabeça no retrovisor (`Gélida`) e saída pela parede de vidro.
- [ ] **Cena 7 · EXT. AV. FARIA LIMA, RAMPA E PORTAL (DIA)** — Pouso com lettering de suspensão, corrida entre destroços, bola de fogo (`Fornalha`) e salto final.
- [ ] **Fechamento · Storyboard Completo Consolidado do Episódio 01**