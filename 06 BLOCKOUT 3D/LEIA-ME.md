# Blockout 3D do Episódio 01

Plano: `docs/superpowers/plans/2026-12-17-blockout-cidade-predio-dragao.md`. Nomes: `GLOSSARY.md`.

## Regras
- No 3D: destruição, posições e câmeras. A Soberana é a escultura 3D do Mestre, parada, para lugar e proporção; ela entra viva no Google Flow (Mestre, 20/12/2026).
- Metros, Z para cima, norte = +Y, origem na Infinity Tower, chão em Z = 0. 24 quadros por segundo, 1080 × 1920.
- **Regra do Mestre (20/12/2026): alterar dentro da mesma cidade, sem gerar outra.** Em uso, e só elas abertas no Blender: `atlas-antes_v002.blend` e `atlas-depois_v003.blend`.
- Uma ponte só com o Blender: MCP for Blender, porta 9877, telemetria desligada.
- Prédio que quebra tem desenho nosso, sem nome nem marca. Google Maps, Earth e Street View não servem de base.
- Dragão = Soberana. Cabeças por número e nome: 1 Soberana, 2 Peçonha, 3 Fornalha, 4 Gélida, 5 Vendaval, 6 Tempestade, 7 Estrondo (Mestre, 22/12/2026). Fonte única: `atualização-informacoes-141226`.
- Dados, arquivos do Blender, provas e voltas do Flow ficam só na pasta de trabalho, fora do Git.

## Ordem dos scripts (`ferramentas/`)
1. `preparar.py` — cena nova e versões (R00)
2. `base_da_cidade.py` — mede a cidade (R02)
3. `montar_cidade.py` — monta a cidade (R03)
4. `avenida.py` — Faria Lima em detalhe: `trecho('N4')`, `N3`, `N2`, `N1` e `S` (R04); `repoe_lojas('N4')` refaz só a cafeteria e o bar
5. `torre.py` e `presidencia.py` — Infinity Tower (R06)
6. `marca_soberana_earth.py` e `marca_area_nova.py` — marcas do Mestre no Google Earth. Já aplicadas; o primeiro não se roda de novo
7. `interiores.py` — interiores da torre, no estilo da Le Truc (R07)
8. `escultura.py` — versão leve da escultura 3D do Mestre (só lê o original); `soberana.py` — põe a escultura, parada, em quatro pontos do caminho (R10): `poe(120)`
9. `mapa_depois.py` — a cidade depois do ataque, em volumes: `mapa()` refaz, `mostra('ANTES')` ou `mostra('DEPOIS')` troca a vista. Mapa e planilha em `destruicao/`
10. `trecho.py` — recorta a área da torre da Atlas, marcada pelo Mestre em vermelho na v019, em dois arquivos: `atlas-antes_v002.blend` (tudo de pé) e `atlas-depois_v003.blend` (destruído). Cada prédio é uma peça: `recorta()`, `momento(nome)`, `confere(R)` e `confere_antes()`. Área em `dados/marcacoes/area-atlas-mestre-v019.json`

Apoio: `confere.py` (números de cada rodada), `quebra.py` e `teste_quebra.py` (destruição).

## Crédito do filme
Dados da cidade: © OpenStreetMap contributors; Overture Maps Foundation; Microsoft; Google Open Buildings; Prefeitura do Município de São Paulo (laser M3DC 2017 e GeoSampa).

## Fluxo de Decupagem, Set Virtual e Clay Rendering Dreamina (Mestre, 27/12/2026)
- **Plano ativo de execução cena a cena:** docs/superpowers/plans/2026-12-27-plano-decupagem-blockout-clay-dreamina.md (espelhado e indexado no RAG `blender-set-rag em cerebro/40-operacao/blender-set-manuais/PLANO-DECUPAGEM-BLOCKOUT-CLAY-DREAMINA.md).
- **Blockout & Clay Render oficial:** usar sempre o perfil C:\TheMASTERBeck\repos-cursor\ops\blender-set\perfil no Blender 5.3 com o plugin da Dreamina CapCut **Seedance 2.5 Clay Render & Upload** (jimeng_blender_uploader v2.0.0, aba **Dreamina**) para gerar o *clay render* de referência para o **Seedance 2.6** / **Seedream 5.5**.
- **Conta:** proibido gerar na conta OTS (exclusiva de *Ofélia*); somente render local até logar na conta Dreamina do Mestre para a JETOUR.
- **Consulta RAG na execução:** servidor MCP `blender-set-rag ou 
ode "C:/TheMASTERBeck/repos-cursor/ops/blender-set/_rag/consultar.mjs" "sua pergunta".