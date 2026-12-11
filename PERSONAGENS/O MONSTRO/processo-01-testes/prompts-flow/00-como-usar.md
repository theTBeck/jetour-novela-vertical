# Dragão da Jetour — argila cinza no Google Flow: como usar

Escultura física de argila cinza fotografada em estúdio. Não é desenho nem render.

## O que mudou em relação aos prompts anteriores

- **Rodada 0 nova:** transforma o render em foto de estúdio da escultura, com luz de softbox vinda de um lado. A luz chapada era o que deixava tudo com cara de desenho.
- **Vocabulário:** os prompts falam só de relevo, luz e sombra. Saíram "linhas", "contornos" e a lista de estilos proibidos, que puxavam o modelo para o traço.
- **Cabelo:** esculpido em mechas com sulcos, como faz um escultor, e não fio a fio.
- **Saliva e poeira:**
  - A saliva vira glicerina transparente de verdade, só em 2 ou 3 bocas.
  - A poeira vira pó fosco nas frestas, sem pontinhos no ar.
- **Trava em todo prompt:** as 7 cabeças, e a cabeça central só com os dois chifres de cima.

## Ordem

1. Faça a Etapa 1 inteira primeiro: [01-busto-argila.md](01-busto-argila.md).
2. Depois a Etapa 2: [02-corpo-inteiro-lado1-argila.md](02-corpo-inteiro-lado1-argila.md).
3. Por último a Etapa 3: [03-corpo-inteiro-outrolado-argila.md](03-corpo-inteiro-outrolado-argila.md).

Use um projeto separado no Google Flow para cada escultura.

## Em cada rodada

1. **Imagem de entrada:**
   - Na Rodada 0, anexe a imagem aprovada da escultura (pasta `PERSONAGENS/O MONSTRO/aprovados/ultimos-aprovados/alta definição/`).
   - Da Rodada 1 em diante, anexe só a imagem escolhida na rodada anterior. Uma imagem por rodada.
2. **Geração:** use o Nano Banana Pro em paisagem 16:9. Gere algumas variações e escolha a que mais parece foto.
3. **Download:** baixe na maior resolução que o Flow oferecer.
4. **Antes de seguir, confira:**
   - Parece foto de um objeto de argila?
   - Cada forma tem luz de um lado e sombra do outro?
   - São sete cabeças nos mesmos lugares, e a central só com os dois chifres de cima?
   - O detalhe novo é relevo, e não risco?
5. **Se falhar:** repita a mesma rodada sobre a mesma imagem de entrada. Não corrija em cima do erro.
6. **Se ficar com cara de desenho:** rode o prompt de resgate abaixo sobre a imagem e depois siga.

## Prompt de resgate (vale para as três esculturas)

```text
Edit the attached image of a gray clay dragon sculpture. It has started to look like a drawing or a computer render; make it look again like a genuine studio photograph of the real, hand-sculpted clay maquette.

Keep exactly: the composition, framing, camera angle, pose, silhouette and every sculpted detail, including the number and position of the heads and tails, the horns, the hair locks, the scar and everything added so far. Do not add or remove anything.

Change only how it is photographed: a large softbox key light from the upper left and a soft fill from the right, so every form shows a smooth gradient from light to shadow; a soft satin sheen on the clay; soft-edged shadows inside the grooves instead of dark lines; continuous photographic midtones; a seamless neutral gray paper backdrop; natural lens depth of field and very fine sensor grain.
```

## Prompt de fundo limpo (tira a luz do fundo sem mexer na escultura)

Anexe a imagem que tem a luz no fundo. Se a escultura mudar em qualquer ponto, descarte e gere de novo. Depois siga para a rodada seguinte com a imagem limpa.

```text
Using the attached photograph, change only the background and keep everything else exactly the same.

The sculpture stays exactly as it is: the same shape, size and position in the frame, every sculpted detail, and the same light, highlights and shadows on the clay. Its outer edges stay untouched, with no new halo and no dark outline around the silhouette. If the floor is visible, keep the soft contact shadows where the sculpture touches it.

Remove the light that appears in the background: no lamp, softbox or light source in the frame, no bright spot, no glow behind the sculpture, no light streaks, no gradient and no lens flare. The background becomes a plain seamless neutral gray paper backdrop, evenly lit from edge to edge, in the same gray the backdrop already has where the light does not reach, with the same fine photographic grain as the rest of the image. It must still look like a real studio photograph of a gray clay sculpture.
```

## Etapa 4 — closes de partes (só depois das três aprovadas)

Anexe a Rodada 7 aprovada da escultura e troque o trecho entre colchetes.

```text
Using the attached approved studio photograph of the real gray clay dragon maquette as the reference, take a new close-up photograph of [PART — e.g. the large central head with its two horns, the crest of locks between them, its scar and its beard / the exposed ribs on the flank / the planted front talons / the weapon tips of the seven tails]. Same sculpture, same gray oil-based clay, same lighting setup: a large softbox key from the upper left, a soft fill from the right and a seamless neutral gray paper backdrop. Medium-format camera with a 120 mm macro lens at f/11, natural depth of field that falls off softly behind the plane of focus, very fine sensor grain. Every detail is physical relief in the clay, lit on one side and shaded on the other, with the soft satin sheen of oil-based clay and smooth tonal gradients. It must look like a real macro photograph of the physical sculpture, never like a drawing or a render.
```
