# Protocolo — Documento Mestre (novelas verticais / jobs de cliente)

Cravado em 29 de novembro de 2026, ordem do Mestre. Estúdio: **STUDIO PHOTON**.

## Para que serve

O `documento-mestre.html` é o **cânone visual do job**. Ele apresenta a campanha (aqui: novelas verticais do cliente **JETOUR**) para vender pesquisa, referência e direção — não para despejar relatório.

Não substitui o documento mestre da campanha de apresentação do STUDIO PHOTON (`STUDIO-PHOTON/campanha-apresentacao/documento-mestre.html`). Cada job de cliente tem o seu.

## Forma obrigatória

1. **Stack:** linguagem de marcação de hipertexto (HTML) + folha de estilo em cascata (CSS) + JavaScript. Apresentação com **Bootstrap 5** via CDN. Não carregar Bootstrap e Tailwind no mesmo arquivo (utilitários conflitam).
2. **Topo:** mega menu no cabeçalho (sticky), com colunas por seção e atalho para cada episódio / bloco de pesquisa.
3. **Visual primeiro:** imagens embutidas no próprio documento. Texto curto: no máximo 1–3 frases por bloco. Tabelas longas e prosa de relatório ficam fora da leitura principal.
4. **Thumbnail clicável — o filme primeiro.** Cada thumbnail abre o **filme daquele cenário**: trailer oficial ou a cena do próprio filme, em nova aba (`target="_blank"` + `rel="noopener noreferrer"`). Ensaio de YouTuber, drone de passeio e vídeo de terceira pessoa não contam como o filme. Se não houver filme daquele mundo, o clique abre a galeria de fotogramas dentro da página. Thumbnail sem clique não entra. O clique é o filme, não uma pilha de frames.
5. **Filme inteiro, sem fotograma.** A referência de cinema entra pelo filme inteiro, no contexto da obra (trailer oficial ou o filme), e o filme é baixado quando a fonte permitir. É proibido extrair fotogramas, fazer contact sheet, baixar stills em série ou analisar cena a cena por frame, a menos que o Mestre peça fotograma explicitamente naquela mensagem.
6. **Aprofundar:** cada seção termina com links curtos para o arquivo de pesquisa (`deep-research-*.json` / `.md`, manifesto, painel auxiliar) — não substituir a imagem por um link só.
7. **Proveniência:** só entra imagem que está em `pesquisa/referencias-visuais/` (ou pasta de arte do job) e listada no `manifesto-referencias.json`. Sem inventar still de personagem. Lacuna visual = bloco “espera ordem”, não placeholder inventado.
8. **Performance / a11y:** `alt` descritivo; `width`/`height` nas imagens; `loading="lazy"` fora do primeiro viewport; primeira imagem forte com `fetchpriority="high"`; um único `<nav>` landmark; mega menu com `aria-expanded` / foco visível.
9. **Gate:** o documento **não** autoriza gerar imagem, gerar vídeo, publicar nem enviar ao cliente. Isso fica explícito na seção Gate.

## Seções mínimas

| Seção | Conteúdo visual | Texto |
|---|---|---|
| Cânone | cartaz / hero do job | quem é o cliente, o que é a obra, estúdio |
| Episódios | 1 mosaico por Ep01–Ep06 | uma linha do que o G700 / a cena mostra |
| Pessoas | refs de fauna, tokusatsu, contexto (não ficha de ator) | nome + episódios; lacunas sem desenho |
| Lugares | mata, SP soturna/solar, cratera, velas, etc. | uma linha por lugar |
| Pesquisa / propostas | thumbs Guy Ritchie, Jurassic, Yangtze, velas, tokusatsu | o que a pesquisa propõe como direção |
| Carro | cartaz + refs oficiais G700 | vau / prova citada, sem inventar ficha |
| Onde está | pastas + cartaz | caminho da pasta de trabalho |
| Gate | — | o que ainda espera ordem |

## Fluxo de atualização

1. Rodar / completar pesquisa → gravar em `pesquisa/`.
2. Baixar refs verificadas → `pesquisa/referencias-visuais/` + atualizar `manifesto-referencias.json`.
3. Embutir as novas imagens no `documento-mestre.html` (clicáveis) e reduzir texto se a seção inchou.
4. Abrir no **Simple Browser do Cursor** via HTTP local (`python -m http.server` na pasta do job). Não usar `file://`. Chrome/Edge externos não são o preview deste pedido.
5. Commit / envio / geração de mídia: só com ordem explícita do Mestre.

## Nome e marca

- Estúdio: **STUDIO PHOTON** (único).
- Cliente deste job: **JETOUR**.
- Obra: novela vertical (escaleta Gustavo Morais, nov/2026).
