# Decupagem · Episódio 01 · Cena 1 (INT. GRUPO ATLAS TECH / ELEVADOR. DIA 1)

**Roteiro base:** Tratamento 04 (`roteiros/ep01/STUDIOPHOTON_ROTEIRO_JETOUR_V4.pdf`)
**Arquivo 3D isolado (Cena 1):** `06 BLOCKOUT 3D/cenas/cena-01/cena01_elevador_set.blend`
**Lançador 1-clique (Blender 5.3 + perfil do set):** `C:\TheMASTERBeck\repos-cursor\ops\blender-set\abrir-cena-01.cmd`
**Formato:** Vertical `9:16` (`1080×1920`) · **Câmera base:** ARRI ALEXA Mini LF (`LF`, Open Gate `36.7 × 25.54 mm`)

---

## 1. LINDEZA — Direção de Cena e Marcação
- **Intenção:** Abertura tensa e claustrofóbica dentro de um elevador panorâmico de vidro em alta altitude. O mundo externo anuncia a tempestade antes mesmo da ameaça surgir; Magaiver está à beira de um colapso de impaciência, até a porta abrir e a realidade corporativa (Deise) invadir o silêncio.
- **Marcação (postes/cubos proporcionais):**
  - `ATOR_MAGAIVER` (`1,80 m × 0,46 m × 0,26 m`): começa próximo ao vidro panorâmico observando o painel e o horizonte (`P01`–`P02`), vira-se impaciente e aproxima-se da porta/lateral (`P03`), e sai pela porta aberta no 33º andar (`P04`).
  - `ATOR_DEISE` (`1,68 m × 0,42 m × 0,24 m`, com `PROP_IPAD_DEISE`): aguarda no hall do 33º andar (`Z = 152,04 m`), alinhada ao centro da porta do elevador.

## 2. KOlho — Fotografia, Lentes, Movimento e Luz (A + C)
- **Luz aprovada (Base A + C):**
  - **Base A (Céu de tempestade):** World procedural `C01_CEU_TEMPESTADE` sobre São Paulo (`Sun Position`: `-23.5505, -46.6333`, UTC `-3`); práticas da cabine (`EW_LUZ_*`) reduzidas para `15%` para o exterior frio dominar.
  - **Sol frio filtrado (`C01_SOL_FILTRADO_FRIO`):** luz direcional fria (`6500K`) entrando de fora pelo vidro panorâmico.
  - **Contra-luz / Relâmpago (`C01_CONTRALUZ_RELAMPAGO`):** recorte frio azulado atravessando o vidro atrás de Magaiver (`key:fill ~ 4:1`), pronto para picos de trovão no `Gaffer` / `LumiFlow`.
  - **Hall 33º andar (`C01_HALL_33_LUZ`):** preenchimento neutro/quente suave revelando Deise na abertura da porta (`P04`).

| Plano | Frame | Câmera | Lente / Sensor (`STAGES Lens Lab`) | Foco | Ação / Enquadramento |
|---|---|---|---|---|---|
| **C01-P01** | `10` (`Z=118 m`) | `CAM_C01_P01_ABERTO` | `Cooke S8/i FF 25 mm` · `T2.8` (`LF`) | Travado em Magaiver | Conjunto interno da cabine subindo; alerta do celular (*"10 minutos"*); vidro + tempestade lá fora. |
| **C01-P02** | `35` (`Z=132 m`) | `CAM_C01_P02_HORIZONTE` | `ARRI Signature Zoom 24–75 mm` em `40 mm` · `T4.0` (`LF`) | Travado em Magaiver | OTS / 3/4 olhando o horizonte carregado de São Paulo; relâmpagos e contra-luz pelo vidro. |
| **C01-P03** | `65` (`Z=146 m`) | `CAM_C01_P03_PORTA` | `Cooke S8/i FF 65 mm` · `T4.0` (`LF`) | `1,12 m` no rosto/peito | Primeiro plano impaciente (suor, socos na parede, colado à porta antes do bipe). |
| **C01-P04** | `90` (`Z=152,02 m`) | `CAM_C01_P04_DEISE` | `Cooke S8/i FF 32 mm` · `T2.8` (`LF`) | Travado em Deise | Portas abrem no 33º andar; Deise no hall com iPad; Magaiver sai ignorando-a (gancho para Cena 2). |

## 3. DoiDONNA — Arte, Figurino e Lookbook
- **Elevador:** conferido com `24 elevador westin` (`04-atlas-dentro-da-cabine.png`): cúpula + 6 spots, corrimão duplo metálico, montantes escuros, fundo mogno e corredor laranja em arco do 33º andar.
- **Magaiver:** terno preto, camisa branca listrada fina, gravata preta (`PERSONAGENS/MAGAIVER/cardsd-aprovados/terno-preto-camisa-branca/`), relógio de pulso e celular.
- **Deise:** suéter gola alta terracota, óculos pretos (`PERSONAGENS/DEISE/Card-aprovados/alta-2k-cards-aprovados/deise_panel_1.jpg`), iPad nas mãos.
- **Coleções ocultas:** `DRG`, `DRG_POSICOES`, `DEPOIS`, `GUIA`, `MARCA` desligadas na Cena 1 (sem Soberana no horizonte).

## 4. Continuidade (`daniskills.mjs`)
- **Eixo:** `vidro-porta` mantido em todos os 4 planos (`P01`→`P04`).
- **Luz:** `fora-pelo-vidro-contraluz` consistente em todos os planos.
- **Saltos focais:** `25 mm (71,5°) → 40 mm (48,5°) → 65 mm (30,9°) → 32 mm (58,7°)` — **0 alertas** em `sequenceContinuity`.

---

## Como operar no Set Virtual (guia rápido do Mestre)
1. **Abrir o set:** dê duplo clique em `C:\TheMASTERBeck\repos-cursor\ops\blender-set\abrir-cena-01.cmd` (ou peça para eu abrir).
2. **Trocar entre os 4 planos:** na timeline, pule para os frames **10**, **35**, **65** ou **90** e clique no ícone da câmera desejada no Outliner (`CAM_C01_P01_ABERTO` .. `P04_DEISE`).
3. **Lentes, Zoom e Movimentos (`N` → aba `Lens Lab`):**
   - Troque lente fixa ou arraste o focal da zoom (`ARRI Signature Zoom`).
   - Clique em **Dolly / Orbit / Jib** para criar um carrinho/grua real a partir da câmera atual, e **Key lens / Key move** para gravar movimentos.
4. **Luz na cena (`N` → aba `LumiFlow` e `Gaffer`):**
   - `Ctrl + Shift + Botão Direito`: cria luz rápida onde apontar.
   - `Ctrl/Shift/Alt + Arrastar`: ajusta brilho no alvo, distância, potência, temperatura e órbita ao redor do ator.
   - No **Gaffer**, controle força em f-stops, solo e cor de `C01_CONTRALUZ_RELAMPAGO` e `C01_SOL_FILTRADO_FRIO`.
5. **Celular (`N` → aba `Camera Controller`):** ative UDP + Streaming para operar a câmera pelo POCO X6 5G.