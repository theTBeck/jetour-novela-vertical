# Blockout 3D do Episódio 01

Plano: `docs/superpowers/plans/2026-12-17-blockout-cidade-predio-dragao.md`. Nomes: `GLOSSARY.md`.

## Regras
- Metros, Z para cima, norte = +Y, origem na Infinity Tower, chão em Z = 0. 24 quadros por segundo, 1080 × 1920.
- Versão nova (`blend/cidade_v<nnn>.blend`) antes de cada rodada. Nunca salvar por cima da anterior.
- Uma ponte só com o Blender: MCP for Blender, porta 9877, telemetria desligada.
- Prédio que quebra tem desenho nosso, sem nome nem marca. Google Maps, Earth e Street View não servem de base.
- Dragão = Soberana. Cabeças por número, de 1 a 7. Fonte única: `atualização-informacoes-141226`.
- Dados, arquivos do Blender, provas e voltas do Flow ficam só na pasta de trabalho, fora do Git.

## Ordem dos scripts (`ferramentas/`)
1. `preparar.py` — cena nova e versões (R00)
2. `base_da_cidade.py` — mede a cidade (R02)
3. `montar_cidade.py` — monta a cidade (R03)
4. `avenida.py` — Faria Lima em detalhe: `trecho('N4')`, `N3`, `N2`, `N1` e `S` (R04)

Apoio: `confere.py` (números de cada rodada), `quebra.py` e `teste_quebra.py` (destruição).

## Crédito do filme
Dados da cidade: © OpenStreetMap contributors; Overture Maps Foundation; Microsoft; Google Open Buildings; Prefeitura do Município de São Paulo (laser M3DC 2017 e GeoSampa).
