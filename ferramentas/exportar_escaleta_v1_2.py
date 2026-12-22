"""Gera 01 ESCALETA/ESCALETA_JETOUR_v1.2.html e .pdf: escaleta enxuta do Episódio 01,
tirada do roteiro tratamento 02. Quem define falas e detalhes é o roteiro. As versões 1.0 e 1.1 não são alteradas."""
import html, os, pathlib, subprocess, tempfile

CENAS = [
    ("01", "A Faria Lima e o elevador", "Roteiro, cenas 1 e 2",
     "Amanhece. Só a Faria Lima está sob nuvens pesadas e chuva fina. Algo grande se mexe acima das nuvens. "
     "No elevador panorâmico, o relógio avisa da reunião do conselho, e a crise de Magaiver começa pelas mãos."),
    ("02", "A avenida, a antessala e o corredor", "Roteiro, cenas 3 a 6",
     "Uma pata gigante pisa na avenida. Deise segue Magaiver cobrando tudo, e cada som do escritório estoura dentro da cabeça dele. "
     "Em edição paralela, a Soberana destrói a Faria Lima. Ele fecha a porta na cara de Deise."),
    ("03", "A sala de vidro e o tablet", "Roteiro, cena 7",
     "Na presidência, o surto vem de verdade. Deise entra com o Pix da mãe; ele pede um tempo, quase sem voz. "
     "Atrás deles, a Soberana chega. Deise vê, e o tablet cai. A cabeça central dispara um raio de energia pura, "
     "e Magaiver e a Soberana se encaram."),
    ("04", "O ataque e a queda da torre", "Roteiro, cenas 8 e 9",
     "Ela ataca, rápida demais. Fornalha, Gélida e Estrondo atacam a torre por baixo; Vendaval e Tempestade, pelo meio. Peçonha, a cabeça de pescoço mais comprido, invade a sala; Magaiver salva Deise da mordida. "
     "A torre se inclina, os dois deslizam, ela se solta e some. Ele atravessa o vidro."),
    ("05", "A fachada e o G700", "Roteiro, cenas 10 e 11",
     "Magaiver desliza pela fachada e por dentro dos escritórios até cair no estacionamento do prédio vizinho. "
     "O G700 acorda sozinho na fumaça, vem buscá-lo e insiste até ele entrar."),
    ("06", "Os cinco prédios", "Roteiro, cena 12",
     "O G700 salta de prédio em prédio e atravessa cinco deles. Atrás, Tempestade solta relâmpagos, Gélida congela as saídas e a cabeça central derruba os prédios na mordida. "
     "Não cai: aterrissa na Faria Lima e segue."),
    ("07", "A rampa de fogo e o portal", "Roteiro, cena 13",
     "Na avenida em chamas, a Fornalha levanta uma rampa entre a lava. O G700 sai do meio do fogo, "
     "voa e entra num portal de brasas."),
]
CABECAS = [
    ('Soberana', 'a do meio e a maior; cor de areia queimada, dois chifres grandes e crista vermelho-sangue', 'um raio de energia pura, como a luz do sol concentrada num só feixe, forte o bastante para atravessar a Terra inteira; e a mordida que parte prédios'),
    ('Peçonha', 'a de trás, ao lado da cabeça de pedra; preta, com escamas em quilha e o pescoço mais comprido', 'um jato de ácido verde-escuro, que derrete vidro e concreto'),
    ('Fornalha', 'a de pedra cinza, com a barba de lava endurecida', 'labaredas que se partem em várias bolas de fogo'),
    ('Gélida', 'a de aço negro, embaixo, com o pescoço enrolado', 'um raio azul de gelo, que congela o aço até estilhaçar'),
    ('Vendaval', 'a de bico, a menor, de couro pardo, ao lado dos chifres da Soberana', 'um sopro de furacão, que arremessa carros e arranca fachadas'),
    ('Tempestade', 'a dourada, com a crista de espinhos claros', 'relâmpagos laranja, em vários arcos ao mesmo tempo'),
    ('Estrondo', 'a preta e vermelha, com o leque laranja e a bolsa na garganta', 'uma onda de som violeta, que estoura vidraças a quarteirões de distância'),
]
GANCHO = "No retrovisor, a Soberana se lança atrás do carro, direto para o portal."

corpo = "".join(
    f'<h3>Cena {n} · {html.escape(tit)}</h3><p class="slug">{html.escape(ref)}</p><p>{html.escape(txt)}</p>'
    for n, tit, ref, txt in CENAS)
cabecas = "".join(f"<li><strong>{n}</strong>: {html.escape(como)}. Solta {html.escape(solta)}.</li>" for n, como, solta in CABECAS)
doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Escaleta JETOUR G700 · versão 1.2</title><style>
body{{font-family:Georgia,'Times New Roman',serif;font-size:11.5pt;line-height:1.5;color:#111;max-width:46em;margin:0 auto;padding:1.5em}}
h1{{font-size:18pt;margin:0}}h2{{font-size:14pt;margin-top:1.6em}}h3{{font-size:12pt;margin:1.4em 0 .2em}}
.sub{{color:#444}}.slug{{font-family:'Courier New',monospace;font-size:10pt;color:#555;margin:0}}
h2,h3{{page-break-after:avoid}}@page{{size:A4;margin:18mm}}</style></head><body>
<h1>Escaleta · JETOUR G700 · Episódio 01</h1>
<p class="sub">Versão 1.2 · 22 dez 2026 · STUDIO PHOTON · enxuta, tirada do roteiro tratamento 02. Falas e detalhes estão no roteiro.</p>
<h2>Episódio 01 · Um herói em fuga</h2>
<p>Um presidente em crise de pânico, numa manhã de chuva na Faria Lima, foge da Soberana, um dragão de sete cabeças, e só sobrevive porque o carro dele, o G700, vai buscá-lo.</p>
{corpo}
<h3>Gancho</h3><p>{html.escape(GANCHO)}</p>
<h2>As sete cabeças da Soberana</h2>
<p>Soberana é o dragão inteiro e também a cabeça central, a que pensa pelo corpo. As outras seis têm nome próprio.</p>
<ol style="line-height:1.35;margin-bottom:.6em">{cabecas}</ol>
<p class="sub">Os episódios 02 a 06 seguem na escaleta 1.1 até os roteiros deles.</p>
</body></html>"""

raiz = pathlib.Path(__file__).resolve().parents[1] / "01 ESCALETA"
dst, pdf = raiz / "ESCALETA_JETOUR_v1.2.html", raiz / "ESCALETA_JETOUR_v1.2.pdf"
dst.write_text(doc, encoding="utf-8", newline="\n")
# perfil temporário: nunca usa o perfil do Chrome aberto
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
    subprocess.run([os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe"), "--headless=new", "--no-pdf-header-footer",
                    f"--user-data-dir={t}/perfil", f"--print-to-pdf={pdf}", dst.as_uri()], check=True, capture_output=True, timeout=55)
print(dst.name, pdf.stat().st_size)
