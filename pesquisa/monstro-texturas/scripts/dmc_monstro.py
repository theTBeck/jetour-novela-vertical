"""Põe o banco de texturas do dragão dentro do card do Dragão da Jetour (#dragao) no documento mestre (DMC).

Lê o manifesto das texturas (fontes reais, recortes e chapas) e os elementos da diretiva, gera
cópias leves para a página e escreve, entre marcadores, para rodar de novo sem duplicar nada:

  CSS      /* monstro: banco de texturas */ ... /* monstro: fim */
  diálogo  <!-- dragao-texturas:inicio --> ... <!-- dragao-texturas:fim -->
           dentro de <dialog id="loc-dragao">, depois das esculturas aprovadas
  card     contagem de imagens do card do dragão
  onde     caminho das texturas + manifesto

O card e as esculturas aprovadas do DMC não mudam: o banco entra depois delas, no mesmo diálogo.

Uso: python -I dmc_monstro.py
"""
import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

from PIL import Image, ImageOps

sys.stdout.reconfigure(encoding="utf-8")
Image.MAX_IMAGE_PIXELS = 250_000_000

BASE = Path(__file__).resolve().parent.parent          # pesquisa/monstro-texturas
ROOT = BASE.parent.parent                               # pasta da novela
TEX = ROOT / "PERSONAGENS" / "O MONSTRO" / "texturas"
ARGILA = ROOT / "PERSONAGENS" / "O MONSTRO" / "argila"
WEB = TEX / "web"
DMC = ROOT / "documento-mestre.html"

manif = json.loads((TEX / "manifesto-texturas.json").read_text(encoding="utf-8"))
dados = json.loads((BASE / "elementos.json").read_text(encoding="utf-8"))
elementos = dados["elementos"]
caudas = dados["caudas_sem_chapa_nova"]
chapas = manif.get("chapas", {})
fontes = manif.get("fontes", {})
nomes = {x["id"]: x["nome"] for x in elementos}

RODADAS = {
    1: ("Rodada 1 · sete cabeças e pescoços", "As sete cabeças e os sete pescoços."),
    2: ("Rodada 2 · corpo alongado", "Tronco no estilo Caraxes."),
    3: ("Rodada 3 · armadura, chifres e pelos", "Placas de osso, chifres dos ombros, cerdas, crina e o tufo do peito."),
    4: ("Rodada 4 · pernas e garras", "Pés traseiros e talões das mãos."),
    5: ("Rodada 5 · asas", "Membrana, cicatrizes e o esporão do punho."),
    6: ("Rodada 6 · sete caudas", "Cada cauda veste a textura do pescoço correspondente: nenhuma chapa nova."),
    7: ("Rodada 7 · sete ferrões", "As pontas das sete caudas."),
}
NOME_CAUDA = {
    "cauda 1": "Cauda 1", "cauda 2": "Cauda 2", "cauda 3": "Cauda 3", "cauda 4": "Cauda 4", "cauda 5": "Cauda 5",
    "cauda 6": "Cauda 6", "cauda 7": "Cauda 7",
    "raízes das caudas": "Raízes das caudas",
}
ARGILA_FOTOS = [
    ("busto-argila-aprovado-v1.1.jpg", "busto com as nove cabeças e os pescoços", "Busto aprovado"),
    ("corpo-argila-virado-direita.jpg", "corpo inteiro virado para a direita", "Corpo inteiro · direita"),
    ("corpo-argila-virado-esquerda.jpg", "corpo inteiro virado para a esquerda", "Corpo inteiro · esquerda"),
]
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
IND = "            "  # recuo do conteúdo do diálogo


def e(texto):
    return html.escape(str(texto), quote=True)


def url(caminho):
    """Caminho relativo à pasta da novela, com espaços codificados."""
    rel = Path(caminho).resolve().relative_to(ROOT.resolve()).as_posix()
    return quote(rel, safe="/-_.~")


def leve(origem, destino, lado):
    """Cópia JPEG leve para a página (refaz se a origem mudou); devolve largura e altura."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    if not destino.exists() or destino.stat().st_mtime < origem.stat().st_mtime:
        with Image.open(origem) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((lado, lado), Image.LANCZOS)
            im.save(destino, "JPEG", quality=82, optimize=True, progressive=True)
    with Image.open(destino) as im:
        return im.size


def tamanho(arq):
    with Image.open(arq) as im:
        return im.size


def autor_limpo(txt):
    txt = re.sub(r"https?://\S+", "", txt or "")
    txt = re.sub(r"^\s*Creator:\s*", "", txt)
    txt = re.sub(r"\s+", " ", txt).strip(" ,;·-")
    return (txt[:57] + "…") if len(txt) > 58 else (txt or "autor no Commons")


def titulo_limpo(txt, n=80):
    txt = re.sub(r"^File:", "", txt or "")
    txt = re.sub(r"\.(jpe?g|png|tiff?|webp)$", "", txt, flags=re.I).replace("_", " ").strip()
    return (txt[: n - 1] + "…") if len(txt) > n else txt


def sem_parenteses(txt):
    return re.sub(r"\s*\([^)]*\)", "", txt).strip()


def fontes_da_chapa(cid):
    vistos = []
    for k in chapas[cid].get("fontes", []):
        if k in fontes and k not in vistos:
            vistos.append(k)
    return vistos


def chapa_web(cid):
    arq = TEX / chapas[cid]["arquivo"]
    destino = WEB / f"chapa-{cid}.jpg"
    w, h = leve(arq, destino, 1024)
    return arq, destino, w, h


def figura(href, src, w, h, alt, legenda, classe, indent):
    cls = f' class="{classe}"' if classe else ""
    return (
        f'{indent}<figure{cls}>\n'
        f'{indent}  <a href="{href}" target="_blank" rel="noopener noreferrer"><img src="{src}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async"></a>\n'
        f'{indent}  <figcaption>{legenda}</figcaption>\n'
        f'{indent}</figure>\n'
    )


def card(did, img, w, h, titulo, resumo, classe="char"):
    return (
        f'        <button type="button" class="loc-card {classe}" command="show-modal" commandfor="{did}" id="card-{did}">\n'
        f'          <img src="{img}" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">\n'
        f'          <span><strong>{e(titulo)}</strong>{e(resumo)}</span>\n'
        f'        </button>\n'
    )


def dialogo(did, titulo, corpo):
    return (
        f'      <dialog id="{did}" class="loc-gallery" aria-labelledby="{did}-title" closedby="any">\n'
        f'        <div class="loc-head">\n'
        f'          <h1 id="{did}-title">{e(titulo)}</h1>\n'
        f'          <form method="dialog"><button autofocus>Fechar</button></form>\n'
        f'        </div>\n'
        f'        <div class="loc-photos">\n{corpo}        </div>\n'
        f'      </dialog>\n'
    )


def elemento(el):
    """Uma chapa dentro do diálogo do Monstro: a chapa, a foto real inteira e o recorte, com crédito.

    Devolve o HTML e quantas imagens ele acrescenta à ficha."""
    cid = el["id"]
    ch = chapas[cid]
    arq, web, w, h = chapa_web(cid)
    onde = ", ".join(dict.fromkeys(sem_parenteses(a) for a in el["aplica"]))
    corpo = [
        f'{IND}<p class="tex-nome"><strong>{e(cid)} · {e(el["nome"])}</strong> · {e(onde)} · foto real: {e(sem_parenteses(el["sujeito"]))}</p>\n',
        f'{IND}<div class="tex-item">\n',
        figura(url(arq), url(web), w, h, f"Chapa {cid}: {el['nome']}",
               f"<strong>Chapa {e(cid)}</strong> · Nano Banana Pro · {ch['largura']}×{ch['altura']} px",
               "tex-chapa", IND + "  "),
        f'{IND}  <div class="tex-fontes">\n',
    ]
    n = 1
    for k in fontes_da_chapa(cid):
        f = fontes[k]
        foto = TEX / f["arquivo_web"]
        fw, fh = leve(foto, WEB / f"foto-{k}.jpg", 1280)
        cred = (f'Foto real inteira · {e(autor_limpo(f.get("autor")))} · {e(f.get("licenca") or "licença no Commons")} · '
                f'<a href="{e(f["pagina"])}" target="_blank" rel="noopener noreferrer">Commons</a>')
        corpo.append(figura(url(foto), url(WEB / f"foto-{k}.jpg"), fw, fh,
                            f"Foto real inteira: {titulo_limpo(f.get('titulo'), 140)}", cred, "tex-foto", IND + "    "))
        n += 1
        rec = f.get("recorte")
        if rec:
            rarq = TEX / rec["arquivo_web"]
            rw, rh = leve(rarq, WEB / f"recorte-{k}.jpg", 1280)
            corpo.append(figura(url(rarq), url(WEB / f"recorte-{k}.jpg"), rw, rh,
                                f"Recorte da foto real: {el['extrair']}",
                                f"Recorte · {rec['largura']}×{rec['altura']} px da foto original", "", IND + "    "))
            n += 1
    corpo.append(f"{IND}  </div>\n{IND}</div>\n")
    return "".join(corpo), n


def secao():
    corpo = (f'{IND}<h2 class="char-group" id="dragao-texturas">Banco de texturas</h2>\n'
             f'{IND}<p class="char-lead">As chapas vestem a escultura aprovada, sem mudar silhueta nem pose. '
             f'Cada chapa foi feita no Nano Banana Pro a partir de uma foto real do animal ou do objeto inteiro '
             f'(Wikimedia Commons).</p>\n')
    n_imgs = 0

    por_rodada = {}
    for el in elementos:
        if el["id"] in chapas:
            por_rodada.setdefault(el["rodada"], []).append(el)
    usadas = set()
    for num, (titulo, sub) in RODADAS.items():
        if num == 6:
            todas = [c for lst in caudas.values() for c in lst]
            if not all(c in chapas for c in todas):
                continue
            corpo += (f'{IND}<h2 class="char-group" id="dragao-r6">{e(titulo)}</h2>\n'
                      f'{IND}<p class="char-lead">{e(sub)}</p>\n')
            for chave, lst in caudas.items():
                corpo += (f'{IND}<p class="tex-nome"><strong>{e(NOME_CAUDA.get(chave, chave))}</strong> · {e(" + ".join(lst))}</p>\n'
                          f'{IND}<div class="tex-map">\n')
                for c in lst:
                    arq, web, w, h = chapa_web(c)
                    corpo += figura(url(arq), url(web), w, h, f"Chapa {c}: {nomes.get(c, '')}",
                                    f"{e(c)} · {e(nomes.get(c, ''))}", "", IND + "  ")
                corpo += f"{IND}</div>\n"
            continue
        els = por_rodada.get(num, [])
        if not els:
            continue
        n = len(els)
        corpo += (f'{IND}<h2 class="char-group" id="dragao-r{num}">{e(titulo)}</h2>\n'
                  f'{IND}<p class="char-lead">{n} chapa{"s" if n > 1 else ""}. {e(sub)} '
                  f'Em cada linha: a chapa, a foto real inteira e o recorte de onde ela saiu.</p>\n')
        for el in els:
            bloco, k = elemento(el)
            corpo += bloco
            n_imgs += k
            usadas.update(fontes_da_chapa(el["id"]))

    # créditos das fotos reais (atribuição exigida pelas licenças CC BY / CC BY-SA)
    linhas = []
    for el in elementos:
        if el["id"] not in chapas:
            continue
        for k in fontes_da_chapa(el["id"]):
            f = fontes[k]
            linhas.append(f'{IND}    <li>{e(el["id"])} · <a href="{e(f["pagina"])}" target="_blank" rel="noopener noreferrer">'
                          f'{e(titulo_limpo(f.get("titulo"), 70))}</a> · {e(autor_limpo(f.get("autor")))} · '
                          f'{e(f.get("licenca") or "licença no Commons")}</li>\n')
    corpo += (f'{IND}<h2 class="char-group">Créditos e pesquisa</h2>\n'
              f'{IND}<details class="tex-creditos">\n'
              f'{IND}  <summary>{len(linhas)} fotos reais · Wikimedia Commons · autor e licença</summary>\n'
              f'{IND}  <ol>\n{"".join(linhas)}{IND}  </ol>\n'
              f'{IND}</details>\n'
              f'{IND}<p class="deepen">'
              f'<a href="{url(BASE / "deep-research-texturas.md")}" target="_blank" rel="noopener noreferrer">Aprofundar · pesquisa das texturas</a> · '
              f'<a href="{url(TEX / "manifesto-texturas.json")}" target="_blank" rel="noopener noreferrer">manifesto (fontes, licenças, pedidos)</a> · '
              f'<a href="{url(BASE / "prompts-chapas.json")}" target="_blank" rel="noopener noreferrer">pedidos ao Nano Banana Pro</a> · '
              f'<a href="{url(BASE / "elementos.json")}" target="_blank" rel="noopener noreferrer">elementos da diretiva</a></p>\n')

    n_chapas = sum(len(v) for v in por_rodada.values())
    bloco = f"{IND}<!-- dragao-texturas:inicio -->\n{corpo}{IND}<!-- dragao-texturas:fim -->\n"
    return bloco, n_chapas, len(usadas), n_imgs


CSS = """    /* monstro: banco de texturas */
    .tex-nome {
      font: 0.84rem/1.45 system-ui, sans-serif;
      color: var(--muted);
      margin: 1.1rem 0 0.45rem;
    }
    .tex-nome strong {
      color: var(--ink);
      font-weight: 600;
    }
    .tex-item {
      display: grid;
      grid-template-columns: minmax(0, 1.25fr) minmax(0, 2fr);
      gap: 0.6rem;
      align-items: start;
      margin-bottom: 0.4rem;
    }
    .tex-fontes {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 0.6rem;
    }
    .tex-item figure,
    .tex-map figure { margin: 0; }
    .tex-item img,
    .tex-map img {
      aspect-ratio: 1 / 1;
      object-fit: cover;
    }
    .tex-item .tex-foto img { object-fit: contain; }
    .loc-photos .tex-item figcaption,
    .loc-photos .tex-map figcaption { margin-bottom: 0; }
    .tex-map {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
      gap: 0.6rem;
      margin-bottom: 0.4rem;
    }
    .tex-creditos {
      font: 0.78rem/1.45 system-ui, sans-serif;
      color: var(--muted);
      margin: 0.4rem 0 0.6rem;
    }
    .tex-creditos summary {
      cursor: pointer;
      color: var(--ink);
    }
    .tex-creditos ol {
      columns: 2 22rem;
      margin: 0.6rem 0 0;
      padding-left: 1.6rem;
    }
    .tex-creditos li {
      break-inside: avoid;
      margin-bottom: 0.2rem;
    }
    @media (max-width: 575.98px) {
      .tex-item { grid-template-columns: 1fr; }
    }
    /* monstro: fim */
"""


def main():
    doc = DMC.read_text(encoding="utf-8")
    bloco, n_chapas, n_fotos, n_imgs = secao()

    if "/* monstro: banco de texturas */" in doc:
        doc = re.sub(r"    /\* monstro: banco de texturas \*/.*?/\* monstro: fim \*/\n", lambda m: CSS, doc, flags=re.S)
    else:
        assert "  </style>\n</head>" in doc, "não achei o fim do <style>"
        doc = doc.replace("  </style>\n</head>", CSS + "  </style>\n</head>", 1)

    ini = doc.index('<dialog id="loc-dragao"')
    fim = doc.index("</dialog>", ini)
    trecho = doc[ini:fim]
    if "<!-- dragao-texturas:inicio -->" in trecho:
        trecho = re.sub(r"[ ]*<!-- dragao-texturas:inicio -->\n.*?<!-- dragao-texturas:fim -->\n",
                        lambda m: bloco, trecho, flags=re.S)
    else:
        fecha = "        </div>\n      "
        assert trecho.endswith(fecha), "fim do diálogo do dragão mudou"
        trecho = trecho[: -len(fecha)] + bloco + fecha
    doc = doc[:ini] + trecho + doc[fim:]

    n_esc = len(re.findall(r"<figure", trecho.split("<!-- dragao-texturas:inicio -->")[0]))
    doc = re.sub(r'(id="card-loc-dragao">.*?<span><strong>O Dragão da Jetour</strong>)[^<]*(</span>)',
                 lambda m: (f"{m.group(1)}{n_esc + n_imgs} imagens · {n_esc} esculturas de argila e "
                            f"{n_chapas} chapas de textura com as fotos reais de origem{m.group(2)}"),
                 doc, count=1, flags=re.S)
    doc = doc.replace('<h4 id="dragao">5. O Dragão da Jetour — esculturas de argila aprovadas</h4>',
                      '<h4 id="dragao">5. O Dragão da Jetour — esculturas de argila aprovadas e banco de texturas</h4>', 1)
    lead_add = (f" Dentro do card também está o banco de texturas: {n_chapas} chapas feitas a partir de "
                f"{n_fotos} fotos reais, cada uma com a foto e o recorte de onde saiu.")
    if "Dentro do card também está o banco de texturas" not in doc:
        doc = re.sub(r'(<h4 id="dragao">.*?<p class="lead-short">.*?em argila cinza\.)(</p>)',
                     lambda m: m.group(1) + lead_add + m.group(2), doc, count=1, flags=re.S)

    antigo = "<li>Personagens: <code>PERSONAGENS/</code> (Magaiver, Malena, a capivara e o dragão)</li>"
    if antigo in doc:
        doc = doc.replace(antigo, antigo[:-5] + " · texturas do dragão em <code>PERSONAGENS/O MONSTRO/texturas/</code> "
                          f'(<a href="{url(TEX / "manifesto-texturas.json")}" target="_blank" rel="noopener noreferrer">manifesto</a>) '
                          "e pesquisa em <code>pesquisa/monstro-texturas/</code></li>", 1)

    with open(DMC, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)
    print(f"DMC atualizado: {n_chapas} chapas, {n_fotos} fotos reais, {n_esc + n_imgs} imagens no card")


if __name__ == "__main__":
    main()
