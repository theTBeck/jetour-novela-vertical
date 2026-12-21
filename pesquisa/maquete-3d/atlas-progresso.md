# Maquete 3D da Empresa Atlas · progresso

Episódio 1 · Av. Faria Lima · registro do documento mestre (DMC) versão 2.1, 20 dez 2026.

## Versão canônica: a cidade inteira

Desde a versão 2.0 do DMC, vale a maquete da cidade inteira:

- `LOCAÇÕES/LOCAÇÕES-EP01/BLENDER-JETOUR/cidade_v020.blend`, com as camadas ANTES e DEPOIS. Uma cópia idêntica está em `06 BLOCKOUT 3D/blend/cidade_v020.blend`.
- As duas maquetes da Atlas abaixo foram encaixadas nela sem mudança nenhuma. A Atlas de pé está na camada ANTES e a destruída na camada DEPOIS.
- No encaixe, saíram da cidade as peças antigas da área da Atlas: 5.850 no ANTES, e no DEPOIS 20 peças mais os blocos destruídos daquela área. As ruas, a Soberana e as marcas do Mestre (coleção MARCA) continuam as da cidade.
- Os prédios verdes novos ficam na coleção `CID_PREDIOS_NOVOS`, só na camada ANTES. No DEPOIS, eles são os `DEP_PREDIO_*`.
- Todas as imagens da cidade no DMC foram refeitas a partir dela, com o prefixo `v022-`.

## As duas maquetes da Atlas

Elas continuam sendo a origem da área da Atlas. Uma mudança feita nelas tem de ser encaixada de novo na cidade, sem criar arquivo novo:

- `LOCAÇÕES/LOCAÇÕES-EP01/BLENDER-JETOUR/atlas-antes_v002.blend`: a cidade antes do ataque.
- `LOCAÇÕES/LOCAÇÕES-EP01/BLENDER-JETOUR/atlas-depois_v003.blend`: a cidade depois do ataque.

Os arquivos `.blend` não vão para o Git. Ficam só na máquina do estúdio.

## Imagens no DMC

- `v023-*`: as únicas imagens da maquete no DMC desde a versão 2.1. As antigas saíram, por ordem do Mestre.
- **Uma Soberana por imagem:** cada uma das 4 posições (nasce, meio da avenida, saída da avenida e torre) tem um mapa com legenda, a cidade inteira e uma vista de perto.
- **Destruição até onde ela chegou:** o que fica até 60 m à frente dela, medido ao longo do caminho, aparece destruído; o resto aparece de pé. Na posição 4 tudo aparece destruído, inclusive a torre. Cada prédio numerado conta inteiro, pelo centro dele.
- **Correção de 21 dez 2026:** na primeira leva, as posições 1 a 3 mostravam árvores, carros e fachadas de pé atrás da Soberana. As 9 imagens foram refeitas com os mesmos nomes.
- **Só para as fotos:** isso é montado na hora de tirar as fotos; o arquivo da cidade não muda.
- `v022-*` e `v021-*`: versões anteriores, fora do DMC.

### v021

A vista é a mesma nas duas imagens: do sudoeste, alto, olhando a torre e os prédios verdes.

- `pesquisa/referencias-visuais/ep01-atlas/v021-maquete-antes-predios-verdes.jpg`
- `pesquisa/referencias-visuais/ep01-atlas/v021-maquete-depois-torre-em-arco.jpg`

## O que foi feito em 20 dez 2026, pela ordem do Mestre

1. **Os dois vizinhos chegaram perto da torre.** O New Century (verde, id 206) andou 50 m em x e 10 m em y. O prédio rosa (id 442) andou 38 m em x. Os prédios baixos que estavam na área marcada saíram.
2. **Oito prédios novos, em escada.** Nenhum passa da altura do New Century (89 m).
   - Área azul, ao lado do New Century: 88, 85, 80 e 77 m.
   - Área amarela, junto da Faria Lima: 64 e 61 m atrás; 44 e 41 m na frente, junto da avenida.
   - Cada prédio encosta nas margens da área marcada, com folga entre eles.
3. **Os dois prédios azuis da frente** (88 e 85 m) foram para trás, a 5 m dos de trás. Depois foram 10 m em x, para o centro do quadrado azul que o Mestre marcou.
4. **A torre da Atlas inteira foi 13,5 m para trás**, até cerca de 2 m da calçada da Rua Clodomiro Amazonas.
5. **A queda da torre foi refeita.** A torre não se solta em pedaços: o aço torce e segura tudo, e ela fica em arco. São quatro partes:
   - **toco:** de pé, até 48,5 m;
   - **meio:** deitado 47° a 53°, escorado no New Century e no prédio rosa;
   - **ponta:** dobra pelo centro do andar;
   - **cobertura:** a terceira parte, do andar de 111,5 m ao topo. É a presidência. Ela apoia em cima dos dois prédios verdes da frente e afunda um pedaço deles: cerca de 3 m num e 8 m no outro.
6. **A queda foi girada no sentido horário**, para pegar as duas torres do centro e as duas da frente.
7. **Os 8 prédios novos ficaram verdes**, um bloco liso sem janelas. É o mesmo verde do New Century.

## Regras do Mestre para esta maquete

- **Verde** marca os prédios onde acontece a ação do carro. O G700 foge por eles.
- A torre da Atlas mantém o tamanho dela. Nada é esticado.
- Nenhuma parte da torre despenca solta. O aço curva e segura.
- Onde a torre apoia sem cuidado, ela destrói um pedaço do prédio.
- Os personagens (Magaiver e Deise) saem pelos prédios verdes e encontram o carro.

## Pendências conhecidas

- **Marcas antigas:** na camada ANTES da cidade, algumas marcas amarelas da coleção MARCA ficaram onde estavam os prédios antigos da área da Atlas. Elas não saem nas imagens, porque as vistas escondem essa coleção. Não foram apagadas, por regra do Mestre.
- **Soberana na torre:** a quarta posição da escultura, na torre, continua no lugar antigo e encosta no arco.
- **New Century e rosa:** o meio da torre atravessa a borda de cima deles, porque os modelos desses dois prédios não aceitam o corte automático. Se o Mestre quiser o rombo aberto, os dois modelos precisam ser refeitos.
- **Aço da base:** a ligação entre o toco e o meio ainda tem vãos de até 33 m, como na queda original.
- **Fuga do G700:** o caminho do carro pelos prédios verdes ainda não foi desenhado.
