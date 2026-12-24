# Flow Production Plan: Episódio 01 — Um herói em fuga

> **Histórico (24/12/2026):** feito pelo tratamento 01. O roteiro que vale é o tratamento 04; este plano será refeito depois da decupagem técnica.

- **Project Name**: STUDIO PHOTON — JETOUR EP01 Um Herói em Fuga
- **Aspect Ratio**: 9:16. O roteiro no DMC se intitula novela vertical. O job no DMC também pede 16:9: a mesma lista pode ser refeita nesse formato, sem mudar a ação.
- **Default Video Model**: Veo 3.1 - Lite [Lower Priority] (rascunho, x1). Passagem herói: Omni 1.2 Flash (720p, mesma duração)
- **Default Image Model**: Nano Banana 2.1 (Thinking: Medium)
- **Autonomy Mode**: checkpoint
- **Roteiro**: o que o DMC publica em `#roteiros-ep01`, `roteiros/ep01/STUDIOPHOTON_ROTEIRO_JETOUR_V1.pdf`, tratamento 01, Gustavo Morais, dez/2026. Episódio 01 apenas. O título do episódio 02 no fim do formato de documento portátil (PDF) não entra.
- **Fotos**: só as que o DMC embute. Magaiver: as 8 de `#magaiver`. Dragão: as 4 de `versao-atual`. G700: as 3 oficiais. Torre: Infinity, a escolhida em `#ep01-cena-01`.
- **Dragão**: o roteiro escreve "preto". O corpo que sobe é o das 4 fotos do DMC: corpo escuro, asas laranja e vinho, peito de osso, sete cabeças, sete caudas, fogo dentro dos olhos.
- **Runtime**: 45 planos, 5 min 2 s. Durações de 4 s, 6 s ou 8 s. Um gesto principal por clipe.
- **Status**: pendente. Nenhum crédito gasto.

Pasta base: `TheAgency Studio Photon\clients\jetour\Novela Vertical JETOUR\`

## Ingredients

| Handle | Category | Source | Local Path / Generation Prompt |
| :--- | :--- | :--- | :--- |
| `@magaiver` | Characters | upload | As 8 de `#magaiver`. A: `PERSONAGENS/MAGAIVER/opcoes/A-cachos-longos/magaiver-A-busto-camiseta.jpeg`, `magaiver-A-corpo-camiseta.jpeg`, `magaiver-A-busto-jaqueta.jpeg`, `magaiver-A-corpo-jaqueta.jpeg`. B: `PERSONAGENS/MAGAIVER/opcoes/B-cabelo-curto/magaiver-B-busto-camiseta.jpeg`, `magaiver-B-corpo-camiseta.jpeg`, `magaiver-B-busto-jaqueta.jpeg`, `magaiver-B-corpo-jaqueta.jpeg`. Figurino no DMC: camiseta gola V cinza-escura, calça de sarja preta e bota preta, ou jaqueta de couro. O DMC não fecha A ou B. |
| `@deise` | Characters | lacuna | O roteiro a nomeia Deise, secretária com iPad. O DMC não tem foto dela. Sem rosto gerado. Plano com o rosto dela fica bloqueado. |
| `@soberana` | Characters | upload | `PERSONAGENS/O MONSTRO/atualização-informacoes-141226/versao-atual/dragao-busto-cor-4k.jpg`, `dragao-corpo-inteiro-cor-4k.jpg`, `dragao-corpo-45direita-cor-4k.jpg`, `dragao-corpo-45esquerda-cor-4k.jpg`. |
| `@g700` | Images | upload | `pesquisa/referencias-visuais/g700-oficial-externa.jpg`, `g700-oficial-dinamica.jpg`, `g700-oficial-painel.jpg`. Laranja fosco, grade JETOUR, rodas pretas. |
| `@infinity` | Images | upload | Torre do Grupo Atlas Tech neste plano: `pesquisa/referencias-visuais/ep01-infinity-2.jpg`, `ep01-infinity-1.jpg`, `ep01-infinity-5.jpg`, `ep01-infinity-6.jpg`, `ep01-infinity-escritorio-7-8-andar.jpg`. |

O letreiro "SUSPENSÃO NAS 4 RODAS. TECNOLOGIA DE PONTA." entra na montagem sobre o S30. A placa "PRESIDÊNCIA" é objeto de cena. Se o modelo errar a grafia, troca na montagem.

## Shot List

### S01 — Os números
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@infinity` (`ep01-infinity-5.jpg`)
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Medium close-up, 35mm lens. `@magaiver` stands in a modern tech elevator inside the Infinity Tower, eyes on the climbing floor numbers, phone buzzing once in his hand. Cool white panels, São Paulo daylight at the door seam. Slow dolly in.
- **Audio**: Elevator hum. One phone beep. Calm synthetic female voice, off screen: "ALERTA: A reunião dos acionistas começa em dez minutos."
- **Scene Transition**: Add to scene, cut to S02
- **Geração**: bloqueada até o DMC fechar opção A ou B, e camiseta ou jaqueta.

### S02 — Socos na parede
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 4s, x1)
- **Prompt**: Medium shot, 35mm lens. `@magaiver` throws three short impatient punches into the elevator wall, then drops his fist. Cool white elevator. Subtle handheld breathing.
- **Audio**: Three muffled thuds on metal. Elevator hum.
- **Scene Transition**: Add to scene, cut to S03
- **Geração**: bloqueada até a escolha de `@magaiver`

### S03 — Colado na porta
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Medium close-up, 35mm lens. At the chime, `@magaiver` is already pressed against the closed elevator doors. Cool white car, floor indicator stopped. Slow push-in toward the door seam.
- **Audio**: One elevator chime. Polite synthetic building voice: "Seja bem-vindo ao Grupo Atlas Tech."
- **Scene Transition**: Add to scene, cut to S04
- **Geração**: bloqueada até a escolha de `@magaiver`

### S04 — Deise na porta
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@deise`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Medium wide, 28mm lens. The doors open. `@deise` stands outside with a tablet. `@magaiver` walks past her and does not look at her. Bright executive lobby of the Infinity Tower. Slow lateral track as he exits.
- **Audio**: Door mechanism, then office murmur. No dialogue.
- **Scene Transition**: Add to scene, cut to S05
- **Geração**: bloqueada. O DMC não tem foto de Deise, e a opção de Magaiver segue aberta.

### S05 — O corredor
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@deise`, `@infinity` (`ep01-infinity-escritorio-7-8-andar.jpg`)
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Tracking medium, 35mm lens. `@magaiver` walks in silence. `@deise` follows. Tension gathers in his steps, face and eyes. Phones ring and staff talk in the background, soft. Each noise bothers him. Low-angle follow cam.
- **Audio**: Overlapping phones and muffled talk. Footsteps. No dialogue.
- **Scene Transition**: Add to scene, cut to S06
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S06 — O briefing
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@deise`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Over-the-shoulder from `@deise` onto `@magaiver`, 50mm lens. They keep walking. She looks at the tablet. He shakes his head once and does not stop. Presidency corridor. Subtle handheld breathing.
- **Audio**: `@deise`, brisk, eyes on the tablet: "Presidente, o senhor conseguiu ler o briefing pra reunião com os acionistas?"
- **Scene Transition**: Add to scene, cut to S07
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S07 — Data center e a porta
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@deise`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Medium tracking, 35mm lens. `@deise` asks about the data center. `@magaiver` lifts one hand, a clear not-now, and reaches a door with a metal plaque. His hand turns the handle. Slow dolly in on the hand and the plaque.
- **Audio**: `@deise`: "E o projeto do data center no Maranhão, presidente? O governador tá esperando a sua resposta."
- **Scene Transition**: Add to scene, cut to S08
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S08 — Porta na cara
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@deise`, `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Medium close-up on the doorway, 40mm lens. `@deise` starts the logistics question. `@magaiver` steps in and shuts the door in her face. She finishes the sentence to the closed door, tablet still up. Locked-off shot.
- **Audio**: `@deise`: "O senhor falou com o diretor de logística..." Door thud. She continues to the wood: "...sobre a interrupção do fornecimento de silício na fábrica de Volta Redonda?"
- **Scene Transition**: Add to scene, cut to S09
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S09 — A sala em silêncio
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Slow survey, 35mm lens. In the silent presidency office, `@magaiver` looks from the desk to a leather armchair with a whiskey decanter beside it, then to the watch on his wrist. Floor-to-ceiling window, São Paulo towers. Window as key light. Slow pan from desk to chair to watch.
- **Audio**: Near silence. Distant city behind the glass. No dialogue.
- **Scene Transition**: Add to scene, cut to S10
- **Geração**: bloqueada até a escolha de `@magaiver`

### S10 — De costas para a porta
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Medium wide from behind, 35mm lens. `@magaiver` walks toward the armchair, back to the door, and stops before sitting. Towers fill the window. Slow dolly in behind him.
- **Audio**: Two soft footsteps, then room tone. No dialogue.
- **Scene Transition**: Add to scene, cut to S11
- **Geração**: bloqueada até a escolha de `@magaiver`

### S11 — O Pix do hospital
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@deise`, `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Medium from inside the office toward the door, 35mm lens. Before he sits, `@deise` opens the door and comes in talking, tablet in hand. The door stays open. `@magaiver` keeps his back to her. Corridor noise spills in. Subtle handheld breathing.
- **Audio**: Corridor phones. `@deise`, reading the tablet: "Presidente Magaiver, a sua mãe tá cobrando o Pix do hospital."
- **Scene Transition**: Add to scene, cut to S12
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S12 — Selva de pedra
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Medium close-up, 50mm lens. `@magaiver` turns. His face is about to break. He jabs a hand toward the glass. Hard window light. Slow dolly in on his eyes.
- **Audio**: Voice strained, almost shouting: "Tá vendo a selva de pedra lá fora, Deise? Olha!"
- **Scene Transition**: Add to scene, cut to S13
- **Geração**: bloqueada até a escolha de `@magaiver`

### S13 — Cinco minutos
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@deise`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Two-shot, 40mm lens. `@deise` looks out the big window and answers. `@magaiver` keeps going, almost shouting. She is at the glass, he is closer to camera. Locked-off shot.
- **Audio**: `@deise`: "Tô olhando, presidente." Then `@magaiver`, still loud: "Eu saio daquele caos, entro aqui e não consigo me desligar por cinco minutos. Cinco minutos!"
- **Scene Transition**: Add to scene, cut to S14
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S14 — O iPad cai
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@deise`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Close-up, 65mm lens. `@deise` stays at the window. Her face locks in terror. The tablet slips from her hand and she points at the glass. Locked-off close-up.
- **Audio**: Tablet clatter. Her breath stops. No new line.
- **Scene Transition**: Add to scene, cut to S15
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S15 — POV: a Soberana
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Point of view through the office window, 24mm lens. `@soberana` approaches the tower: seven heads, fire inside the eyes, body nearly twice the building height, wings spread until they cover the sky. Match the four DMC photos. Noon sun, the street falling into the shadow of the wings. Slow push-in through the glass.
- **Audio**: City wind, a growing rumble. Off screen, `@magaiver`, still unaware: "Desculpa! Fala, Deise! O que mais eu tenho que resolver?"
- **Scene Transition**: Add to scene, cut to S16
- **Geração**: pendente

### S16 — Os vidros estilhaçam
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@deise`, `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Wide of the whole office, 24mm lens. `@magaiver` faces `@deise`, his back to the window. `@soberana` roars. Every pane explodes inward. Shards cross the room. He throws his arms up. She screams. Locked-off wide shot.
- **Audio**: One roar. Glass bursting. Her scream. No new dialogue.
- **Scene Transition**: Save frame. Add to scene, cut to S17
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S17 — Luz na garganta
- **Video Type**: Frames
- **Ingredients / Frames**: Start = Save frame de S16. `@magaiver`, `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Medium, 40mm lens. `@magaiver` turns to the broken window. `@soberana` stares at him. The central head opens its mouth and an incandescent light grows in the throat. That light becomes the key on his face. Slow dolly in toward the mouth.
- **Audio**: Roar falling into a furnace inhale. Glass ticking on the floor.
- **Scene Transition**: Add to scene, cut to S18
- **Geração**: bloqueada até a escolha de `@magaiver`. O quadro de partida depende de S16.

### S18 — O elevador engolido
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@deise`, `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Tracking wide, 24mm lens. `@magaiver` runs out pulling `@deise` toward the elevator. A head of `@soberana` punches through the wall, bites the elevator and swallows it. Dust and rebar. Low-angle follow cam.
- **Audio**: Running feet, concrete tearing, a metallic bite, the elevator alarm dying.
- **Scene Transition**: Add to scene, cut to S19
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S19 — Deise na borda
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@deise`, `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: High angle, 24mm lens. The floor cracks and splits. `@deise` hangs on the broken edge. `@magaiver` is on a separate slab already tipping away. Daylight through the torn walls. Locked-off high angle.
- **Audio**: Concrete splitting. She screams. Wind from the open floors.
- **Scene Transition**: Add to scene, cut to S20
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S20 — A queda até o estacionamento
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Vertical follow, 24mm lens. `@magaiver` falls alone on a concrete slab between floors. On the passing levels, office workers are only unreadable silhouettes in panic, no faces. The fall ends at the parking level. Camera drops with the slab.
- **Audio**: Wind, distant panic, slab scraping steel. No dialogue.
- **Scene Transition**: Add to scene, cut to S21
- **Geração**: bloqueada até a escolha de `@magaiver`. O DMC não tem foto dos funcionários.

### S21 — O joelho
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Low angle, 28mm lens. The slab cracks on impact. `@magaiver` lands on one knee, the other foot planted, one hand down. Parking pillars, a blown-open wall. Slow crane down to the knee.
- **Audio**: Slab crack, knee and palm on concrete. No dialogue.
- **Scene Transition**: Add to scene, cut to S22
- **Geração**: bloqueada até a escolha de `@magaiver`

### S22 — O G700 chama
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700` (`g700-oficial-externa.jpg`)
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 4s, x1)
- **Prompt**: Medium wide, 35mm lens. `@g700` sits in the damaged garage. It honks twice and the LED headlights flash twice. Matte orange, JETOUR grille, black wheels. Locked-off shot.
- **Audio**: Two short honks. Headlight click. Garage echo.
- **Scene Transition**: Add to scene, cut to S23
- **Geração**: pendente

### S23 — A porta abre sozinha
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Tracking, 35mm lens. `@magaiver` sprints to `@g700`. The driver door opens by itself. He drops into the seat and starts the SUV. Low-angle follow cam into the open door.
- **Audio**: Running steps, door servo, engine turning over. No dialogue.
- **Scene Transition**: Save frame. Add to scene, cut to S24
- **Geração**: bloqueada até a escolha de `@magaiver`

### S24 — Através do vidro
- **Video Type**: Frames
- **Ingredients / Frames**: Start = Save frame de S23. `@g700`, `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Wide from the side of the garage, 24mm lens. A head of `@soberana` pushes into the parking level. `@g700` launches and punches through a large glass wall into open air. Low-angle follow cam alongside the SUV.
- **Audio**: Engine roar, glass explosion, a snarl just behind the bumper.
- **Scene Transition**: Add to scene, cut to S25
- **Geração**: pendente. O quadro de partida depende de S23.

### S25 — Câmera lenta entre os prédios
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`, `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Slow-motion wide, 28mm lens, the air gap between two São Paulo towers. `@g700` crosses. Two or three heads of `@soberana` strike at the SUV and miss. Side tracking shot matched to the slow motion.
- **Audio**: Slowed wind, a muffled engine, jaws snapping on empty air.
- **Scene Transition**: Add to scene, cut to S26
- **Geração**: pendente

### S26 — Deise pela janela
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`, `@deise`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Point of view from the driver seat, 28mm lens. Through the windshield the next tower's glass rushes closer. `@deise` flies across that window, both hands on the tablet, still typing. Slow dolly in toward the windshield.
- **Audio**: Wind and engine. A faint tablet tap as she passes. No dialogue.
- **Scene Transition**: Add to scene, cut to S27
- **Geração**: bloqueada. Sem foto de Deise no DMC.

### S27 — Mesas e colunas
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Wide of a generic open office, 24mm lens. `@g700` bursts in and weaves between desks and columns without stopping. Papers spin aside. Low-angle follow cam ahead of the bumper.
- **Audio**: Engine in a closed floor, desks scraping. No dialogue.
- **Scene Transition**: Add to scene, cut to S28
- **Geração**: pendente

### S28 — Setenta metros
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700` (`g700-oficial-painel.jpg`), `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Cabin medium close-up, 35mm lens. The display of `@g700` lights. `@magaiver` looks to the rearview. In the mirror a head of `@soberana` closes in. Rack focus from the display to his eyes in the mirror.
- **Audio**: Dry synthetic car voice: "Dragão Soberana a 70 metros de distância." Engine under it.
- **Scene Transition**: Add to scene, cut to S29
- **Geração**: bloqueada até a escolha de `@magaiver`

### S29 — O pé no acelerador
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Insert, 50mm lens, then a punch wider. `@magaiver`'s foot sinks the accelerator of `@g700`. The SUV then bursts through a glass wall into daylight. Whip from the pedal to the breaking glass.
- **Audio**: Pedal hit, engine climbing, glass blast.
- **Scene Transition**: Add to scene, cut to S30
- **Geração**: bloqueada até a escolha de `@magaiver`

### S30 — Asfalto na Paulista
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700` (`g700-oficial-dinamica.jpg`)
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Low wide on Avenida Paulista, 24mm lens. `@g700` is still in the air, close to the ground, then the four tires touch the asphalt and bite. Noon, towers, traffic ahead, no readable sign in frame. Low-angle follow cam at bumper height.
- **Audio**: Tires chirp, suspension compress, engine already high. No dialogue.
- **Scene Transition**: Add to scene, cut to S31. Na montagem, sobre este plano: SUSPENSÃO NAS 4 RODAS. TECNOLOGIA DE PONTA.
- **Geração**: pendente

### S31 — A mil por hora
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Hood-level tracking, 28mm lens. `@g700` runs flat out on Paulista and jinks around cars, a fallen pole and concrete blocks. Dust, hard sun. Tracking shot alongside the SUV.
- **Audio**: Horns, rubble under the tires, engine at the redline. No dialogue.
- **Scene Transition**: Add to scene, cut to S32
- **Geração**: pendente

### S32 — Os pés param
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`, `@soberana` (`g700-oficial-painel.jpg`)
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Over the shoulder onto the cabin display, 35mm lens. The rear camera shows the enormous feet of `@soberana` striding after `@g700`. Then the dragon stops. Slow push-in on the rear-camera image.
- **Audio**: Footfalls like piledrivers, then a stop. No dialogue.
- **Scene Transition**: Add to scene, cut to S33
- **Geração**: pendente

### S33 — Acorda
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Close-up in the moving cabin, 50mm lens. `@magaiver` slaps his own face twice and shouts. Street whipping past the side window. Subtle handheld breathing.
- **Audio**: Two slaps. He shouts: "Acorda! Acorda, Magaiver!"
- **Scene Transition**: Add to scene, cut to S34
- **Geração**: bloqueada até a escolha de `@magaiver`

### S34 — A onda de choque
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@soberana`, `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Low wide behind `@g700` on Paulista, 24mm lens. `@soberana` lifts one foot and drives it into the avenue. A shockwave runs through the asphalt toward the SUV. Locked-off wide shot.
- **Audio**: One enormous footfall. A tearing boom down the street.
- **Scene Transition**: Add to scene, cut to S35
- **Geração**: pendente

### S35 — Essa não
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Low exterior beside the tires, 28mm lens, with `@magaiver` visible through the open window. The shockwave passes under `@g700`. The chassis shudders. He shouts. Low-angle follow cam on the tires.
- **Audio**: Wave under the floorpan. He shouts: "Não! Não, não, não. Essa não!"
- **Scene Transition**: Add to scene, cut to S36
- **Geração**: bloqueada até a escolha de `@magaiver`

### S36 — A rampa
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Wide through the windshield, 28mm lens. The avenue splits open ahead of `@g700`. One huge concrete slab tilts up like a ramp. Dust, hard noon light in the crack. Slow dolly in on the ramp.
- **Audio**: Asphalt tearing, wind in the gap. No dialogue.
- **Scene Transition**: Add to scene, cut to S37
- **Geração**: pendente

### S37 — Setor de milagres
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700` (`g700-oficial-painel.jpg`)
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Cabin medium, 35mm lens. `@magaiver` hits the horn twice, then speaks to the car. The display of `@g700` answers. The ramp grows in the windshield. Locked-off on his face and the display.
- **Audio**: Two honks. He shouts: "G700, me tira daqui!" Dry synthetic car voice: "O setor de milagres está temporariamente indisponível."
- **Scene Transition**: Add to scene, cut to S38
- **Geração**: bloqueada até a escolha de `@magaiver`

### S38 — Pneu pra cantar
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Medium close-up from the passenger side, 40mm lens. `@magaiver` grips the wheel and speaks. The ramp is ahead through the glass. Slow dolly in.
- **Audio**: He says, fast and rough: "Bora colocar esse pneu pra cantar pra deixar esse pesadelo comendo poeira."
- **Scene Transition**: Add to scene, cut to S39
- **Geração**: bloqueada até a escolha de `@magaiver`

### S39 — Desvia e acelera
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Hood-level tracking, 28mm lens. `@g700` surges and swerves the last debris on the splitting avenue, lining up with the concrete ramp. Low-angle follow cam.
- **Audio**: Tires chirp, debris ticks, engine climbing.
- **Scene Transition**: Add to scene, cut to S40
- **Geração**: pendente

### S40 — Sobe a rampa
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Low tracking wide, 24mm lens. `@g700` climbs the tilted concrete ramp and leaves the ground. Paulista falls away. Low-angle follow cam up the ramp.
- **Audio**: Engine, then the tires leave the concrete and the sound opens into wind.
- **Scene Transition**: Add to scene, cut to S41
- **Geração**: pendente

### S41 — Que porra é essa
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Through the windshield, 28mm lens. A portal of embers opens ahead of the airborne `@g700`: incandescent rings spinning inside one another. `@magaiver` flinches and slaps both hands on the wheel. Slow push-in toward the rings.
- **Audio**: A rising furnace howl. He blurts: "Que porra é essa?"
- **Scene Transition**: Add to scene, cut to S42
- **Geração**: bloqueada até a escolha de `@magaiver`

### S42 — Caraaaalho
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@magaiver`, `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Close-up, 50mm lens. Inside `@g700`, `@magaiver` covers his face with both hands as the ember rings fill the windshield. Ember light is the key. Subtle handheld breathing.
- **Audio**: Portal roar up close. He shouts: "Caraaaalho!"
- **Scene Transition**: Save frame. This frame is the Start of S43
- **Geração**: bloqueada até a escolha de `@magaiver`

### S43 — Atravessa o portal
- **Video Type**: Frames
- **Ingredients / Frames**: Start = Save frame de S42. `@g700`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 6s, x1)
- **Prompt**: Wide from just in front of the portal, 24mm lens. `@g700` crosses the spinning ember rings and vanishes into the bright core. Sparks peel off the orange body. Locked-off wide shot.
- **Audio**: One heavy whoosh, then the engine drops away from the street.
- **Scene Transition**: Add to scene, cut to S44
- **Geração**: pendente. O quadro de partida depende de S42.

### S44 — O portal fecha
- **Video Type**: Ingredients
- **Ingredients / Frames**: `@soberana`
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 8s, x1)
- **Prompt**: Wide on cracked Paulista, 24mm lens. `@soberana` arrives a moment too late. The portal collapses to a single ember point. Sparks die in the air. The seven heads roar at the empty avenue. Slow crane down from the heads to the empty street.
- **Audio**: Portal snap, sparks hissing out, one long roar.
- **Scene Transition**: Save frame do asfalto vazio. Add to scene, cut to S45
- **Geração**: pendente

### S45 — Congela no vazio
- **Video Type**: Frames
- **Ingredients / Frames**: Start = Save frame de S44
- **Model**: Veo 3.1 - Lite [Lower Priority] (9:16, 4s, x1)
- **Prompt**: Locked-off wide, 24mm lens. The empty stretch of Avenida Paulista where the SUV was. Cracked asphalt, a dead ember point, dust hanging still. No car, no dragon. No camera move.
- **Audio**: Wind and a few falling grit sounds. No dialogue.
- **Scene Transition**: Fim do episódio 01. Na montagem, segurar o último quadro.
- **Geração**: pendente

## Handoff

O texto de cada plano é o roteiro do DMC (`#roteiros-ep01`). As fotos são as do DMC. Fora isso, não gera.

1. Magaiver continua em duas opções no DMC. Sem a escolha, plano com o rosto dele não sobe.
2. Deise não tem foto no DMC. Plano com o rosto dela fica bloqueado.
3. `@soberana` sobe só as quatro de `versao-atual`.
4. `@g700` sobe as três fotos oficiais.
5. A torre do Grupo Atlas Tech neste plano é o Infinity.

Próximo passo, se o Mestre mandar: `flow-ingredients` e depois `flow-generate`, em checkpoint, confirmando o crédito antes de cada geração. Para a fila inteira sem parar, a ordem é: **run in auto mode**. Mesmo em auto, plano bloqueado não gera.
