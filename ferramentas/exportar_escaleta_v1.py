"""Gera 01 ESCALETA/ESCALETA_JETOUR_v1.0.html (só a versão 1.0, limpa) a partir de escaleta-gustavo-morais.html.
Dela saem o PDF (Chrome sem janela) e o Google Docs (upload do HTML, convertido pelo Drive)."""
import re, subprocess, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
s = (raiz / "escaleta-gustavo-morais.html").read_text(encoding="utf-8")
lin = s.splitlines()
ini = next(i for i, l in enumerate(lin) if '<section id="v1"' in l)
fim = next(i for i in range(ini, len(lin)) if lin[i].startswith("    </section>"))
corpo = "\n".join(lin[ini + 1:fim])
corpo = re.sub(r'<nav class="indice".*?</nav>', "", corpo, flags=re.S)
corpo = re.sub(r'\s*<a href="#original">Ver a escaleta original</a>\.', "", corpo)
corpo = re.sub(r'<a href="#[^"]*">(.*?)</a>', r"\1", corpo)
corpo = corpo.replace('<p class="nota"><span class="rotulo">Direção</span>', '<p class="nota"><strong>Direção · </strong>')
corpo = re.sub(r'<p class="fala"><span class="quem">([^<]*)</span>', r'<p class="fala"><strong>\1 · </strong>', corpo)
css = """body{font-family:Georgia,'Times New Roman',serif;font-size:11.5pt;line-height:1.5;color:#111;max-width:46em;margin:0 auto;padding:1.5em}
h1{font-size:22pt;margin:0 0 .2em} h2{font-size:15pt;margin:1.6em 0 .4em;border-bottom:1px solid #999;padding-bottom:.2em} h3{font-size:12.5pt;margin:1.2em 0 .3em}
.kicker{text-transform:uppercase;letter-spacing:.08em;font-size:9pt;color:#555}.credit{font-style:italic;color:#333}
.slug{font-family:'Courier New',monospace;font-weight:bold;font-size:10.5pt}.nota{color:#444;font-size:10.5pt;margin-left:1.2em}
.fala{margin-left:2em}.cartela{font-style:italic}.gancho,.gancho-ep{font-weight:normal}.narrador{font-style:italic}
table{border-collapse:collapse;width:100%;font-size:10pt}td,th{border:1px solid #aaa;padding:.3em .5em;vertical-align:top}
h2,h3{page-break-after:avoid}@page{size:A4;margin:18mm}"""
html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Escaleta JETOUR G700 · versão 1.0</title><style>{css}</style></head>
<body><p class="kicker">STUDIO PHOTON · JETOUR G700 · novela vertical</p><h1>Escaleta JETOUR G700 · versão 1.0</h1>
{corpo}
</body></html>"""
dst = raiz / "01 ESCALETA" / "ESCALETA_JETOUR_v1.0.html"
dst.write_text(html, encoding="utf-8")
pdf = raiz / "01 ESCALETA" / "ESCALETA_JETOUR_v1.0.pdf"
subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}", dst.as_uri()], check=True, capture_output=True, timeout=120)
print(dst, pdf, pdf.stat().st_size)
