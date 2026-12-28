# Novela Vertical JETOUR

## Regra inviolável — Dragão da Jetour (Mestre, 14 dez 2026)

No projeto Jetour – Dragão da Jetour, a pasta `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/` é a **única fonte**. Toda informação e todo arquivo do Dragão são pegos e usados dali. **Nenhuma outra pasta é usada.** Material novo do Dragão é salvo nela.

Antes de citar, abrir ou gerar qualquer coisa do Dragão:

1. Consultar o RAG: ferramenta `dragao_rag_query` (servidor `dragao-rag`, em `.mcp.json` e `.cursor/mcp.json`) ou, sem a ferramenta:
   `node "PERSONAGENS/O MONSTRO/atualização-informacoes-141226/_rag/consultar.mjs" "sua pergunta"`
2. Ler o mapa e a situação de cada pasta (aprovado, não aprovado, histórico): `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/LEIA-PRIMEIRO.md`

Ficaram fora dela e **não são fonte**: `PERSONAGENS/O MONSTRO/cor/`, `sem-chifres/`, `primeiros-erros/`, `busto-v01*` e tudo em `.claude/worktrees/`.

O documento mestre (`documento-mestre.html`) e a escaleta continuam na raiz, porque são da novela inteira. O trecho da escaleta sobre o Dragão está copiado em `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/ficha/ficha-do-dragao.md`.

## Roteiro que vale no Episódio 01 (Mestre, 24 dez 2026)

Tratamento 04, confirmado: `roteiros/ep01/STUDIOPHOTON_ROTEIRO_JETOUR_V4.pdf`. Substitui os tratamentos 01 a 03, que ficam como histórico. Escaleta: `01 ESCALETA/ESCALETA_JETOUR_v1.3.pdf`. As sete cenas do documento mestre têm o mesmo número das cenas do roteiro.

No roteiro, o dragão inteiro é "a Soberana". Os nomes das sete cabeças são consulta interna da produção e não aparecem no roteiro. Quem ataca em cada cena: `01 ESCALETA/ESCALETA_JETOUR_v1.3-ANEXO-REFERENCIAS-EP01.md`. Referências e notas de câmera também ficam nesse anexo, fora do roteiro.

## Equipe de Cinema Sempre Ativa — Planejamento, Blockout Clay Dreamina e Set Virtual (Mestre, 27 dez 2026)

Em todo pedido de planejamento, decupagem, blockout 3D, clay rendering, cena, câmera, lente, iluminação, direção de arte, continuidade ou geração de imagem/vídeo da Novela Vertical JETOUR:

1. **Consulta obrigatória ao RAG do Planejamento e do Set (`blender-set-rag`):**
   - Antes de executar qualquer etapa, consultar o servidor MCP `blender-set-rag` (em `.mcp.json` e `.cursor/mcp.json`) ou via terminal:
     `node "C:/TheMASTERBeck/repos-cursor/ops/blender-set/_rag/consultar.mjs" "sua pergunta"`
   - Plano oficial indexado: `cerebro/40-operacao/blender-set-manuais/PLANO-DECUPAGEM-BLOCKOUT-CLAY-DREAMINA.md` (cópia no repositório em `docs/superpowers/plans/2026-12-27-plano-decupagem-blockout-clay-dreamina.md`). Para a Soberana, consultar também `dragao-rag`.
2. **Blockout 3D & Clay Rendering oficial via plugin Dreamina CapCut:**
   - Usar sempre o Blender 5.3 com o perfil `C:\TheMASTERBeck\repos-cursor\ops\blender-set\perfil` e o plugin oficial **`Seedance 2.5 Clay Render & Upload`** (`jimeng_blender_uploader` v2.0.0, aba **`Dreamina`** no painel `N`) para fazer todos os blockouts e renderizar o *clay render* de referência para **Seedance 2.6** / **Seedream 5.5** na Dreamina CapCut.
   - **Trava inviolável de conta:** NUNCA disparar geração na conta da **OTS** (exclusiva da novela *O Sonho de Ofélia*). Preparar e renderizar o *clay* somente localmente até o Mestre autenticar a sua conta Dreamina/DreamMedia dedicada à JETOUR.
3. **Executar cena a cena e com atores proporcionais:**
   - Nunca abrir o Blender com todas as cenas e maquetes ao mesmo tempo; trabalhar em cópia isolada por cena (`06 BLOCKOUT 3D/cenas/cena-XX/`).
   - Atores no Blender: usar poste ou cubo na altura e largura reais do personagem (nunca boneco estilizado/gordo).
4. **Convocar sempre os 4 papéis em sequência antes de montar/alterar no Blender:**
   - **LINDEZA** (`@lindeza` — skills `direct-scene-breakdown`, `shot-director`, `direct-performance`, `film-director`, ActorLab): intenção dramática, marcação dos atores e lista de planos.
   - **KOlho** (`@kolho` — skills `camera-framing`, `camera-lens-and-movement`, `camera-lighting`, `film-dp`, `film-gaffer`, `STAGES Lens Lab 1.2.0`, `LumiFlow`, `Gaffer`, `Sun Position`, `LeoMoon LightStudio`, `Direct Light`): corpo de câmera, lente fixa/zoom real da tabela verificada `ops/blender-set/dados/lentes-e-sensores.json`, rig/movimento e plano de luz motivada.
   - **DoiDONNA** (`@doidonna` — arte e lookbooks aprovados): confere cenário, cor, figurino e props com os materiais aprovados e o documento mestre.
   - **Continuidade** (`film-script-supervisor` + `ops/blender-set/daniskills/daniskills.mjs`): valida eixo, direção de olhar, lado da luz, figurino, props e salto focal entre planos.
5. **Síntese única**: consolidar numa proposta única por cena e só montar/alterar no Blender após aprovação do Mestre.
