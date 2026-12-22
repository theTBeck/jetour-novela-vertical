"""Gera o PDF do roteiro (formato do tratamento 01) a partir do arquivo .fountain.
Uso: python ferramentas/exportar_roteiro.py roteiros/ep01/ARQUIVO.fountain"""
import base64, html, os, re, subprocess, sys, tempfile
from pathlib import Path
import pymupdf

raiz = Path(__file__).resolve().parent.parent
fonte = Path(sys.argv[1]).resolve()
saida = fonte.with_suffix(".pdf")
capa_v1 = pymupdf.open(raiz / "roteiros/ep01/STUDIOPHOTON_ROTEIRO_JETOUR_V1.pdf")
chrome = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")

def img(dados, tipo="png"):
    return f"data:image/{tipo};base64," + base64.b64encode(dados).decode()

# logotipo recortado da capa do tratamento 01 (612 pt de largura = 950 px na leitura)
p = capa_v1[0]
k = p.rect.width / 950
logo = img(p.get_pixmap(dpi=300, clip=pymupdf.Rect(388*k, 112*k, 590*k, 206*k)).tobytes("png"))
cartaz = img((raiz / "03 IMG/STUDIOPHOTON_ROTEIRO_JETOUR_V1-cartaz.png").read_bytes())

texto = fonte.read_text(encoding="utf-8")
cabec, corpo = texto.split("\n\n", 1)
meta = dict(l.split(": ", 1) for l in cabec.splitlines())
e = lambda s: re.sub(r"(ÁUDIO:)", r"<b><u>\1</u></b>", html.escape(s, quote=False))
out = []
for bloco in re.split(r"\n\s*\n", corpo.strip()):
    ls = bloco.strip().splitlines()
    if ls[0].startswith("# "):
        out.append(f"<h1>{e(ls[0][2:])}</h1>")
    elif m := re.match(r"((?:INT|EXT)\S* .+?) #(\d+)#$", ls[0]):
        out.append(f"<h2><i>{m[2]}</i>{e(m[1])}<i class=d>{m[2]}</i></h2>")
    elif len(ls) > 1 and ls[0] == ls[0].upper():
        par = ls[1] if ls[1].startswith("(") else ""
        fala = " ".join(ls[2 if par else 1:])
        out.append(f"<div class=f><p class=n>{e(ls[0])}</p>" + (f"<p class=r>{e(par)}</p>" if par else "") + f"<p class=t>{e(fala)}</p></div>")
    else:
        out.append(f"<p>{e(' '.join(ls))}</p>")

pagina = f"""<!doctype html><html lang=pt-BR><meta charset=utf-8><title>{meta['Title']}</title><style>
@page{{size:8.5in 11in;margin:1in 1in 1in .7in}} @page capa{{margin:.9in 1in .5in}}
body{{font:12pt/12pt 'Courier New',monospace;margin:0;padding-left:.8in;font-variant-ligatures:none}} p{{margin:0 0 12pt;orphans:2;widows:2}}
.capa{{page:capa;break-after:page;text-align:center;margin-left:-.8in}} .capa .l{{width:2in}} .capa .c{{width:5.6in;margin:4pt 0 18pt}}
h1{{font-size:12pt;margin:0 0 24pt;text-decoration:underline;break-after:avoid}} h1:last-child,p+h1{{margin-top:24pt}}
h2{{font-size:12pt;font-weight:400;margin:24pt 0 12pt;position:relative;break-after:avoid}}
h2 i{{font-style:normal;position:absolute;left:-.75in}} h2 i.d{{left:auto;right:0}}
.f{{break-inside:avoid;margin:0 0 12pt}} .f p{{margin:0}} .n{{padding-left:2in;break-after:avoid}} .r{{padding-left:1.4in;max-width:2.2in}} .t{{padding-left:1in;max-width:3.5in}}
</style><div class=capa><img class=l src="{logo}"><p style="margin-top:14pt">PROJETO DE NOVELA VERTICAL BRANDED CONTENT</p>
<p><b><u>{meta['Title']}</u></b></p><img class=c src="{cartaz}"><p><b>NOVELA CRIADA E ESCRITA POR {meta['Author'].upper()}</b></p>
<p>{meta['Notes']} | {meta['Draft date']}</p></div>{''.join(out)}</html>"""

with tempfile.TemporaryDirectory() as t:
    h, bruto = Path(t, "r.html"), Path(t, "r.pdf")
    h.write_text(pagina, encoding="utf-8")
    subprocess.run([chrome, "--headless=new", f"--user-data-dir={t}/perfil", "--no-pdf-header-footer",
                    f"--print-to-pdf={bruto}", h.as_uri()], check=True, capture_output=True, timeout=55)
    doc = pymupdf.open(bruto)
    for n in range(1, len(doc)):
        doc[n].insert_text((510, 45), f"{n}.", fontname="cour", fontsize=12)
    doc.save(saida, garbage=4, deflate=True)
    print(saida.name, len(doc), "páginas")
    doc.close()
