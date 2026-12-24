"""Gera 01 ESCALETA/ESCALETA_JETOUR_v1.3.html e .pdf: escaleta enxuta do Episódio 01,
tirada do roteiro tratamento 04, confirmado em 24/12/2026. Quem define falas e detalhes é o roteiro. As versões anteriores não são alteradas."""
import html, os, pathlib, subprocess, tempfile

CENAS = [
    ("01", "O elevador", "Roteiro, cena 1",
     "No elevador panorâmico, o celular avisa: a reunião dos acionistas começa em dez minutos. Uma tempestade se aproxima de São Paulo. "
     "Magaiver, suado e impaciente, passa por Deise sem olhar para ela."),
    ("02", "O andar da presidência", "Roteiro, cena 2",
     "Deise vai atrás dele cobrando tudo, e cada ruído o incomoda. Ele fecha a porta da presidência na cara dela."),
    ("03", "A sala da presidência e o ataque", "Roteiro, cena 3",
     "Deise entra com o Pix do hospital da mãe, e Magaiver explode com ela. Pela janela, ela vê a Soberana, preta, de olhos de fogo. "
     "O rugido estilhaça os vidros. Os dois correm, uma cabeça engole o elevador, o chão se parte. "
     "Deise fica pendurada na borda; Magaiver despenca num bloco de concreto."),
    ("04", "O estacionamento e o G700", "Roteiro, cena 4",
     "Ele cai em pose de super-herói. O G700, debochado, o recebe e o empurra para dentro. "
     "Uma cabeça da Soberana invade o andar, e o carro atravessa a janela de vidro."),
    ("05", "O vão entre os prédios", "Roteiro, cena 5",
     "Em câmera lenta, algumas cabeças tentam comer o carro. Deise passa voando pela janela, ainda digitando no iPad."),
    ("06", "O prédio vizinho", "Roteiro, cena 6",
     "O carro desvia de mesas e colunas, com a Soberana a 70 metros, e atravessa uma parede de vidro."),
    ("07", "A Faria Lima, a rampa e o portal", "Roteiro, cena 7",
     "O G700 toca o asfalto e entra o letreiro: “SUSPENSÃO NAS 4 RODAS. TECNOLOGIA DE PONTA.” Magaiver tenta acordar. Uma bola de fogo explode a avenida, e um bloco de concreto vira rampa. "
     "O carro atravessa a cortina de fogo e cai num portal de brasas."),
]
GANCHO = "O portal se fecha num ponto de brasa antes de a Soberana chegar. Ela ruge, indignada, para a avenida vazia."

corpo = "".join(
    f'<h3>Cena {n} · {html.escape(tit)}</h3><p class="slug">{html.escape(ref)}</p><p>{html.escape(txt)}</p>'
    for n, tit, ref, txt in CENAS)
doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Escaleta JETOUR G700 · versão 1.3</title><style>
body{{font-family:Georgia,'Times New Roman',serif;font-size:11.5pt;line-height:1.5;color:#111;max-width:46em;margin:0 auto;padding:1.5em}}
h1{{font-size:18pt;margin:0}}h2{{font-size:14pt;margin-top:1.6em}}h3{{font-size:12pt;margin:1.4em 0 .2em}}
.sub{{color:#444}}.slug{{font-family:'Courier New',monospace;font-size:10pt;color:#555;margin:0}}
h2,h3{{page-break-after:avoid}}@page{{size:A4;margin:18mm}}</style></head><body>
<h1>Escaleta · JETOUR G700 · Episódio 01</h1>
<p class="sub">Versão 1.3 · 24 dez 2026 · STUDIO PHOTON · enxuta, tirada do roteiro tratamento 04. Falas e detalhes estão no roteiro.</p>
<h2>Episódio 01 · Um herói em fuga</h2>
<p>Um presidente à beira de um surto foge da Soberana, um dragão de sete cabeças que ataca o prédio dele, com a ajuda do carro, um G700 debochado.</p>
{corpo}
<h3>Gancho</h3><p>{html.escape(GANCHO)}</p>
<p class="sub">Os episódios 02 a 06 seguem na escaleta 1.1 até os roteiros deles.</p>
</body></html>"""

raiz = pathlib.Path(__file__).resolve().parents[1] / "01 ESCALETA"
dst, pdf = raiz / "ESCALETA_JETOUR_v1.3.html", raiz / "ESCALETA_JETOUR_v1.3.pdf"
dst.write_text(doc, encoding="utf-8", newline="\n")
# perfil temporário: nunca usa o perfil do Chrome aberto
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
    subprocess.run([os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe"), "--headless=new", "--no-pdf-header-footer",
                    f"--user-data-dir={t}/perfil", f"--print-to-pdf={pdf}", dst.as_uri()], check=True, capture_output=True, timeout=55)
print(dst.name, pdf.stat().st_size)
