"""Coloca o catálogo de chapas 2K do Soberana no documento mestre (DMC).

- Card próprio dentro da galeria do Dragão (loc-dragao), entre os marcadores
  <!-- dragao-chapas2k:inicio/fim -->, antes do banco de texturas antigo.
- Galeria própria (dialog loc-dragao-chapas2k) logo depois da galeria do Dragão,
  entre <!-- dragao-chapas2k-galeria:inicio/fim -->.
Idempotente: rodar de novo substitui o que está entre os marcadores.

Uso: python -I dmc_catalogo.py <caminho do documento-mestre.html>
"""
import html, json, pathlib, re, sys

T = pathlib.Path(__file__).resolve().parents[2]          # texturas/
B = T / "chapas-2k"
URL = "PERSONAGENS/O%20MONSTRO/texturas/chapas-2k/"
FOTO = "PERSONAGENS/O%20MONSTRO/texturas/"
man = json.load(open(T / "manifesto-texturas.json", encoding="utf-8"))
reg = json.load(open(B / "manifesto-chapas-2k.json", encoding="utf-8"))
e = html.escape

# Mapa de aplicação: região do Soberana -> (chapa, onde entra). Fonte: campo "aplica" do manifesto.
MAPA = [
    ("Cabeça 1 · rei central", [
        ("C01", "crânio e pescoço"), ("C02", "quatro chifres"), ("C03", "presas longas"),
        ("C04", "garganta"), ("C05", "veias do pescoço"), ("C06", "queixo e papada"), ("C08", "olhos")]),
    ("Cabeça 2", [
        ("C07", "cabeça e pescoço"), ("C02", "dois chifres para trás"), ("C03", "dentes serrilhados"),
        ("C06", "barba curta"), ("C08", "olhos")]),
    ("Cabeça 3 · pedra", [
        ("C09", "cabeça e pescoço de lajes"), ("C10", "barba de pedra que escorre"), ("C08", "olhos")]),
    ("Cabeça 4 · aço", [
        ("C11", "cabeça e pescoço de placas-lâmina"), ("C08", "olhos em fenda")]),
    ("Cabeça 5 · bicos", [
        ("C12", "bicos"), ("C13", "pescoços"), ("C02", "um chifre"), ("C17", "dentes finos"), ("C08", "olhos")]),
    ("Cabeça 6", [
        ("C15", "pele da cabeça"), ("C14", "crista"), ("C16", "língua longa"), ("C17", "dentes-agulha"),
        ("C18", "espinhos de bochecha e crânio"), ("C19", "barba de barbilhões"), ("C08", "olhos redondos")]),
    ("Cabeça 7", [
        ("C22", "pescoço em U"), ("C20", "crista em leque"), ("C21", "bolsa da garganta"),
        ("C05", "veias da bolsa"), ("C06", "papada"), ("C02", "chifre curvo"), ("C03", "presas irregulares"),
        ("C18", "sobrancelhas espinhosas"), ("C08", "olhos")]),
    ("Corpo · costas, flancos, peito e barriga", [
        ("C01", "costas"), ("C23", "flancos e transição das costas"), ("C26", "placas de osso do peito"),
        ("C04", "placas da barriga"), ("C05", "veias nas costelas e flancos"),
        ("C24", "dobras de ombro, cotovelo, joelho, punho"), ("C13", "dobras das juntas")]),
    ("Dorso e pelos", [
        ("C25", "crista da coluna"), ("C27", "tufos de chifres dos ombros"),
        ("C28", "cerdas entre os espinhos, cotovelos, joelhos"), ("C29", "crina da coluna e atrás dos ombros"),
        ("C30", "tufo do peito")]),
    ("Asas", [
        ("C33", "membrana com veias"), ("C34", "cicatrizes, rasgos e furos"), ("C35", "esporão do punho"),
        ("C27", "chifres dos punhos"), ("C26", "chifres das asas")]),
    ("Pernas, mãos e pés", [
        ("C32", "talões das mãos"), ("C31", "garras dos pés"), ("C23", "escamas das pernas"),
        ("C05", "veias das pernas"), ("C24", "dobras de cotovelo e joelho"), ("C26", "base óssea dos talões"),
        ("C33", "aletas das pernas traseiras")]),
    ("Caudas 1 a 4 e ferrões", [
        ("C01", "cauda 1"), ("C02", "coroa do ferrão 1"), ("C07", "cauda 2"), ("C36", "ferrão-lança 2"),
        ("C09", "cauda 3"), ("C37", "maça da cauda 3"), ("C10", "gotejos da maça 3"),
        ("C11", "cauda 4"), ("C38", "lâmina-guilhotina 4")]),
    ("Caudas 5 a 7 e ferrões", [
        ("C13", "cauda 5"), ("C12", "ferrões-gancho 5"), ("C39", "télson dos ganchos 5"),
        ("C15", "cauda 6"), ("C14", "espinhos da cauda 6"), ("C36", "ferrão bifurcado 6"), ("C16", "bifurcação 6"),
        ("C22", "cauda 7"), ("C20", "babado da cauda 7"), ("C40", "bulbo de veneno 7"), ("C21", "pele do bulbo 7")]),
    ("Todas as caudas", [
        ("C25", "espinhos lascados das sete caudas"), ("C28", "cerdas nas raízes"), ("C24", "dobras da base")]),
]

METODO = [
    ("Fase 1 · relevo na argila cinza", "Só forma, sem cor. Silhueta e pose não mudam. Ordem: superfícies grandes, depois dobras e veias, depois peças (chifres, presas, olhos, cristas, ferrões) e, por último, os pelos."),
    ("Escala e direção", "Escamas menores na cabeça e maiores nas costas, como manda a análise de cada chapa. Escamas e espinhos seguem o crescimento: para trás e para a ponta da cauda."),
    ("Desgaste", "Mais forte onde o corpo bate e raspa: topo das costas, cotovelos, joelhos, garras, pontas de chifre e de ferrão. Furos e rasgos só nas asas (C34)."),
    ("Fidelidade", "Fidelidade à chapa pesa mais que relevo exagerado. Cada região usa só as chapas listadas para ela."),
    ("Fase 2 · cor e luz", "Cada região recebe a cor real da sua chapa, com escurecimento natural. Mais cor que a versão preta aprovada. Pelos: preto e vermelho-sangue (C28, C29, C30)."),
    ("Luz", "As chapas foram fotografadas com luz rasante a 25–30° da esquerda, só para mostrar o relevo. Na estátua, manda a luz da cena."),
]


def t(v):
    if isinstance(v, str):
        return v
    if isinstance(v, list):
        return "; ".join(t(x) for x in v)
    if isinstance(v, dict):
        return "; ".join(f"{k}: {t(x)}" for k, x in v.items())
    return str(v)


def fig(cid, legenda):
    nome = man["chapas"][cid]["nome"]
    return (f'<figure><a href="{URL}{cid}.png" target="_blank" rel="noopener noreferrer">'
            f'<img src="{URL}web/{cid}.jpg" width="1024" height="1024" alt="Chapa {cid}: {e(nome)}" loading="lazy" decoding="async"></a>'
            f'<figcaption><strong>{cid}</strong> · {e(legenda)}</figcaption></figure>')


def ficha(cid):
    ch = man["chapas"][cid]
    a = json.load(open(B / "analise" / f"{cid}.json", encoding="utf-8"))
    fontes = reg[cid]["fontes"]
    fotos = "".join(
        f'<a href="{FOTO}fontes-reais/{f}.jpg" target="_blank" rel="noopener noreferrer">'
        f'<img src="{FOTO}web/foto-{f}.jpg" width="1280" height="854" alt="Foto real de origem {f}" loading="lazy" decoding="async"></a>'
        for f in fontes)
    cores = ""
    if isinstance(a.get("paleta"), list):
        for p in a["paleta"]:
            hx = next((v for v in p.values() if isinstance(v, str) and v.startswith("#")), None) if isinstance(p, dict) else None
            if hx:
                cores += f'<i style="background:{hx}" title="{hx}"></i>'
    aplic = a.get("aplicacao_soberana")
    itens = "".join(f"<li><strong>{e(k.replace('_', ' '))}</strong>: {e(t(v))}</li>" for k, v in aplic.items()) \
        if isinstance(aplic, dict) else f"<li>{e(t(aplic))}</li>"
    return (f'<div class="c2k-ficha" id="c2k-{cid}">'
            f'<a class="c2k-chapa" href="{URL}{cid}.png" target="_blank" rel="noopener noreferrer">'
            f'<img src="{URL}web/{cid}.jpg" width="1024" height="1024" alt="Chapa {cid}: {e(ch["nome"])}" loading="lazy" decoding="async"></a>'
            f'<div class="c2k-txt"><p class="c2k-nome"><strong>{cid} · {e(ch["nome"])}</strong></p>'
            f'<p class="c2k-onde">{e("; ".join(ch["aplica"]))}</p>'
            f'<p class="c2k-cores">{cores}</p>'
            f'<details><summary>Como aplicar no Soberana</summary><ul>{itens}</ul>'
            f'<p class="c2k-ref">Fonte real: {e(t(a.get("fonte_real"))[:260])}</p></details>'
            f'<div class="c2k-fotos">{fotos}</div></div></div>')


CSS = """
    /* dragao-chapas2k:css */
    dialog.loc-gallery.c2k { width: min(1240px, calc(100vw - 1.5rem)); max-height: min(94vh, 1200px); }
    .c2k-metodo { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 0.6rem; margin: 0 0 1.2rem; padding: 0; list-style: none; }
    .c2k-metodo li { border-left: 3px solid var(--accent); padding: 0.2rem 0 0.2rem 0.6rem; font: 0.78rem/1.4 system-ui, sans-serif; color: var(--muted); }
    .c2k-metodo strong { display: block; color: var(--ink); font-size: 0.82rem; }
    .c2k-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 0.6rem; margin-bottom: 1.1rem; }
    .c2k-grid img { aspect-ratio: 1 / 1; object-fit: cover; }
    .c2k-grid figcaption { margin: 0.3rem 0 0; }
    .c2k-ficha { display: grid; grid-template-columns: minmax(200px, 300px) 1fr; gap: 0.9rem; padding: 0.8rem 0; border-top: 1px solid var(--line); }
    .c2k-ficha img { aspect-ratio: 1 / 1; object-fit: cover; }
    .c2k-txt p { margin: 0 0 0.35rem; font: 0.78rem/1.4 system-ui, sans-serif; color: var(--muted); }
    .c2k-txt .c2k-nome { font-size: 0.92rem; color: var(--ink); }
    .c2k-cores i { display: inline-block; width: 22px; height: 22px; margin-right: 4px; border: 1px solid rgba(0,0,0,.35); }
    .c2k-txt details { font: 0.76rem/1.45 system-ui, sans-serif; color: var(--muted); margin: 0.3rem 0 0.5rem; }
    .c2k-txt summary { cursor: pointer; color: var(--ink); }
    .c2k-txt ul { padding-left: 1.1rem; margin: 0.4rem 0; }
    .c2k-fotos { display: flex; gap: 0.5rem; }
    .c2k-fotos a { flex: 1; max-width: 200px; }
    .c2k-fotos img { aspect-ratio: 3 / 2; object-fit: cover; }
    @media (max-width: 640px) { .c2k-ficha { grid-template-columns: 1fr; } }
    /* dragao-chapas2k:css-fim */
"""


def bloco_card():
    return f"""<!-- dragao-chapas2k:inicio -->
        <button type="button" class="loc-card char" command="show-modal" commandfor="loc-dragao-chapas2k" id="card-loc-dragao-chapas2k">
          <img src="{URL}capa-catalogo.jpg" width="1600" height="1000" alt="" loading="lazy" decoding="async">
          <span><strong>Dragão Soberana · catálogo de chapas 2K</strong>40 chapas 2048×2048 · como aplicar · mapa por região · fotos reais de origem</span>
        </button>
        <!-- dragao-chapas2k:fim -->"""


def bloco_galeria():
    met = "".join(f"<li><strong>{e(a)}</strong>{e(b)}</li>" for a, b in METODO)
    pr = sorted((B / "pranchas").glob("*.jpg"))
    nomes = ["Como aplicar"] + [n for n, _ in MAPA]
    regioes = '<div class="char-grid land">' + "".join(
        f'<figure><a href="{URL}pranchas/{p.name}" target="_blank" rel="noopener noreferrer">'
        f'<img src="{URL}pranchas/{p.name}" width="2560" height="1440" alt="Prancha: {e(n)}" loading="lazy" decoding="async"></a>'
        f'<figcaption>{e(n)}</figcaption></figure>' for p, n in zip(pr, nomes)) + "</div>\n"
    fichas = "\n".join(ficha(c) for c in man["chapas"])
    return f"""<!-- dragao-chapas2k-galeria:inicio -->
      <dialog id="loc-dragao-chapas2k" class="loc-gallery c2k" aria-labelledby="loc-dragao-chapas2k-title" closedby="any">
        <div class="loc-head">
          <h1 id="loc-dragao-chapas2k-title">Catálogo de chapas 2K · Dragão Soberana</h1>
          <form method="dialog"><button autofocus>Fechar</button></form>
        </div>
        <div class="loc-photos">
          <p class="char-lead">Cada chapa abre o PNG original de 2048×2048. Geradas no Google AI Studio (gemini-3-pro-image, 2K) a partir das 68 fotos reais do banco, em 09/12/2026.</p>
          <h2 class="char-group">Como aplicar e mapa por região</h2>
          <ul class="c2k-metodo">{met}</ul>
{regioes}
          <h2 class="char-group" style="margin-top:1rem">As 40 chapas · ficha e referência real</h2>
{fichas}
        </div>
      </dialog>
      <!-- dragao-chapas2k-galeria:fim -->"""


def trocar(s, ini, fim, novo, ancora_antes=None, ancora_depois=None):
    pad = re.compile(re.escape(ini) + r".*?" + re.escape(fim), re.S)
    if pad.search(s):
        return pad.sub(lambda m: novo, s, count=1)
    if ancora_antes:
        i = s.index(ancora_antes)
        return s[:i] + novo + "\n            " + s[i:]
    i = s.index(ancora_depois) + len(ancora_depois)
    return s[:i] + "\n      " + novo + s[i:]


if __name__ == "__main__":
    p = pathlib.Path(sys.argv[1])
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"\n[ \t]*<!-- dragao-chapas2k:inicio -->.*?<!-- dragao-chapas2k:fim -->", "", s, count=1, flags=re.S)
    i = s.index('id="card-loc-dragao"')
    j = s.index("</button>", i) + len("</button>")
    s = s[:j] + "\n        " + bloco_card() + s[j:]
    # fim da galeria do Dragão: o primeiro </dialog> depois de id="loc-dragao"
    if "<!-- dragao-chapas2k-galeria:inicio -->" not in s:
        i = s.index('<dialog id="loc-dragao"')
        j = s.index("</dialog>", i) + len("</dialog>")
        s = s[:j] + "\n      " + bloco_galeria() + s[j:]
    else:
        s = trocar(s, "<!-- dragao-chapas2k-galeria:inicio -->", "<!-- dragao-chapas2k-galeria:fim -->", bloco_galeria())
    if "/* dragao-chapas2k:css */" in s:
        s = re.sub(r"\n    /\* dragao-chapas2k:css \*/.*?/\* dragao-chapas2k:css-fim \*/\n", lambda m: CSS, s, count=1, flags=re.S)
    else:
        i = s.index("</style>")
        s = s[:i] + CSS + "  " + s[i:]
    p.write_text(s, encoding="utf-8")
    print("ok")
