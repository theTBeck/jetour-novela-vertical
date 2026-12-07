"""Monta pre-selecao.xlsx a partir de assistidos.jsonl + seleção manual."""
import json, csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

canal = {}
for r in csv.DictReader(open("candidatos-youtube.tsv", encoding="utf-8"), delimiter="\t"):
    canal[r["url"][-11:]] = r["canal"]
canal["04kMeEjVGIk"] = canal.get("04kMeEjVGIk", "(link do dossiê)")
canal["MbSPhz5OF90"] = "Salvatore Calleri Grandi Film Musica e Notizie."
canal.update({"4scNw9Uigus": "Miramax", "KtwJkYF7MSA": "Flms", "iNwx6xk2SvY": "Fragrantica", "nS2rVjnUJwU": "SF Cinema",
 "7W8CQ96_F9w": "The New York Times", "9wlyTLcY4KI": "Zabawy Dla Dzieci", "MuXGEACjaps": "Frank Agüero", "EfZm0pkPROY": "LuxeWebTV",
 "7sL3CvIMFmA": "World Duty Free", "XUyjXsswlMg": "Marina Coates - Mockingbird Lane", "tLLwZc9GyWw": "Best Movie Scenes",
 "xvQY63bVABI": "Universal Pictures Germany"})

vis = {}
for l in open("assistidos.jsonl", encoding="utf-8"):
    d = json.loads(l)
    if "erro" not in d:
        vis[d["url"][-11:]] = d

def seg(t):
    p = [int(x) for x in str(t).split(":")]
    s = 0
    for x in p: s = s * 60 + x
    return s

# (nivel, obra, id, inicio, fim, cena, por_que, ressalva)
SEL = [
 ("A", "A Origem (2010)", "szX-XvorvS8", "1:42", "2:38", "Casa de madeira no limbo: Cobb beija o pescoço de Mal enquanto ela corta legumes na cozinha", "Interior, fim de tarde, sol baixo dourado entrando pelas janelas; casal adulto, carinho", ""),
 ("A", "Chanel N°5 See You at 5 (2024)", "fo4LLux-tfM", "0:01", "2:00", "Margot Robbie na janela circular da casa modernista; os dois dirigem pela costa de Big Sur e chegam à casa um do outro", "Casa modernista, sol baixo de fim de tarde, desejo adulto; filme oficial da Chanel", ""),
 ("A", "Don't Worry Darling (2022)", "rMsnO57NF5Y", "0:10", "1:48", "Casa modernista de Palm Springs: festa na piscina, Alice e Jack trocam olhares", "Sol baixo e contraluz dourado, arquitetura modernista; o beijo do casal vem em 2:45–6:25", ""),
 ("A", "Se a Rua Beale Falasse (2018)", "ptAEAY5Lbsw", "0:00", "2:29", "Fonny mostra o loft para Tish", "Interior de dia, luz dourada por grandes janelas, afeto do casal", ""),
 ("A", "Chanel Coco Mademoiselle (2011)", "aRV-2_Un-kk", "0:55", "3:14", "Keira Knightley no estúdio-loft do fotógrafo; foge pela janela no fim de tarde", "Luz natural de claraboia, cortinas ao vento no fim de tarde, sedução", "1:32–2:45 é sensual (ensaio na cama), sem nudez apontada"),
 ("A", "O Leopardo (1963)", "MbSPhz5OF90", "1:48:44", "1:49:05", "Salão abandonado do palácio: Tancredi abraça Angelica", "Faixas douradas de sol baixo; já confirmada na pesquisa de 04/12", "21 s"),
 ("A", "O Conformista (1970)", "KtwJkYF7MSA", "0:11:00", "0:14:08", "Apartamento de Giulia: ela abraça Marcello e os dois rolam pelo sofá e pelo chão", "Dia, sol filtrado por persianas em faixas de sombra (Storaro); desejo do casal. Achado da pesquisa profunda", "Filme inteiro em upload de terceiro; o filme tem nudez e violência em outros trechos"),
 ("A", "Amélie (2001)", "4scNw9Uigus", "0:00", "1:30", "Amélie e Nino trocam beijos no apartamento dela", "Luz dourada e acolhedora, romance silencioso; upload oficial da Miramax. Achado da pesquisa profunda", ""),
 ("B", "Amélie (2001)", "wZ5j49hTx2c", "0:00", "1:10", "Amélie e Nino trocam beijos no apartamento dela", "Mesma cena do upload oficial; luz âmbar", "Upload de fã"),
 ("A", "La La Land (2016)", "_8w9rOpV3gc", "0:00", "3:33", "A Lovely Night: Mia e Sebastian na colina de Griffith Park", "Magic hour real, casal adulto; exterior", ""),
 ("A", "Ela (2013)", "-_CHI2nZWb0", "1:30", "2:29", "Memórias de Theodore e Catherine em casa", "Tons quentes, sol de fim de tarde, carinho e beijos", "Montagem de memórias, planos curtos"),
 ("A", "The Studio (2025) — The Oner", "_bqGnmUZG9s", "1:04", "1:10", "Making of: Seth Rogen atravessa a casa até a piscina", "Casa de Lautner, contraluz dourado pelas portas de vidro; making of oficial da Apple TV", "Sem romance; 6 s; o episódio inteiro só no Apple TV+"),
 ("A", "Chanel N°5 The One That I Want (2014)", "8asRWe5XNw8", "1:03", "1:44", "Gisele volta da praia para a casa de vidro e vê o companheiro partir", "Casa moderna na praia, luz natural pelas janelas; o reencontro vem em 2:52–3:11", ""),
 ("B", "Adoráveis Mulheres (2019)", "3cEg2HCl50I", "0:00", "3:36", "Laurie pede Jo em casamento na colina", "Pôr do sol âmbar com contraluz; exterior", ""),
 ("B", "O Cheiro do Papaia Verde (1993)", "5CFkymAAZQA", "1:26:40", "1:30:00", "Mui adulta veste seda vermelha e passa batom na casa de Khuyen", "Interior de dia, luz por janelas de treliça, despertar do desejo", "Filme inteiro em upload de terceiro"),
 ("B", "Natal em Agosto (1998)", "lwA3kSlXSxA", "0:00", "1:34", "Jung-won observa Da-rim pelo vidro do estúdio fotográfico", "Luz natural de outono pelas janelas, afeto silencioso", ""),
 ("B", "Betty Blue (1986)", "YydulEgsTOE", "0:21", "0:25", "O casal se abraça na varanda do bangalô ao pôr do sol", "Contraluz e silhueta no pôr do sol", "O filme tem conteúdo explícito; trailer oficial"),
 ("B", "Betty Blue (1986)", "bUqvwJypkXM", "0:00", "0:27", "Zorg chega à casa de praia e olha Betty na varanda", "Luz dourada do pôr do sol, contraluz suave", "O filme tem conteúdo explícito"),
 ("B", "Miss Dior (2013, Sofia Coppola)", "fXRekFUe0D0", "0:07", "1:05", "Natalie Portman dança na fonte e abraça o par", "Sol direto e contraluz nos jatos d'água; exterior", "Upload de fã"),
 ("B", "O Conformista (1970)", "04kMeEjVGIk", "0:27", "0:32", "Casal se beija no sofá, luz cortada por persianas", "Link do próprio dossiê (trailer 4K)", "5 s; a cena do trem tem só 11 s no filme (pesquisa de 04/12)"),
 ("B", "O Conformista (1970)", "SkxgN3AxBhs", "0:00", "1:33", "Anna e Giulia dançam no salão em Paris", "Fim de tarde, luz azulada das janelas e luz quente; desejo", "Desejo entre duas mulheres"),
 ("B", "Rivais (2024)", "GJWaTTO24mc", "0:00", "2:54", "Tashi, Art e Patrick no quarto de hotel", "Desejo, luz quente de abajur; noite", "Noite, sem luz natural"),
 ("B", "Chanel N°5 See You at 5 (2024)", "iNwx6xk2SvY", "0:40", "1:24", "Margot desce a escadaria de vermelho e os dois se encontram à beira-mar", "Luz dourada do pôr do sol; outra cópia do filme oficial. Achado da pesquisa profunda", "Upload de terceiro"),
 ("B", "Ela (2013)", "nS2rVjnUJwU", "0:22", "0:33", "Theodore e Catherine riem na grama e brincam na varanda", "Sol baixo dourado de fim de tarde, carinho do casal. Achado da pesquisa profunda", "Exterior; 11 s"),
 ("B", "Se a Rua Beale Falasse (2018)", "7W8CQ96_F9w", "0:07", "2:34", "A cena do loft comentada por Barry Jenkins", "Loft com luz natural pelas janelas, contraluz no fim; casal de mãos dadas. Achado da pesquisa profunda", "Making of do New York Times, com narração do diretor"),
 ("B", "Betty Blue (1986)", "9wlyTLcY4KI", "0:28", "1:06", "Betty aparece na porta do chalé e senta no colo de Zorg", "Interior de dia, luz do sol pela porta aberta e janela; desejo. Achado da pesquisa profunda", "O filme tem conteúdo explícito; upload de terceiro"),
 ("B", "Betty Blue (1986)", "MuXGEACjaps", "0:00", "0:29", "Zorg e Betty entre as casas sobre palafitas", "Luz dourada de pôr do sol, olhares do casal. Achado da pesquisa profunda", "O filme tem conteúdo explícito; upload de terceiro"),
 ("B", "O Conformista (1970)", "p5RRhqrPuE4", "2:05", "2:27", "Giulia dança e beija Marcello no apartamento", "Sol intenso pelas persianas; ensaio sobre Storaro e Bertolucci", "Ensaio; o vídeo tem violência em outro trecho"),
 ("B", "Miss Dior (2013, Sofia Coppola)", "EfZm0pkPROY", "0:36", "0:53", "Na sala da mansão, o par ajuda Natalie a levantar do sofá e os dois dançam", "Luz natural suave por janelas de vidro; versão de 1 min. Achado da pesquisa profunda", "Upload de terceiro"),
 ("B", "Miss Dior (2015, Anton Corbijn)", "7sL3CvIMFmA", "0:28", "0:41", "Natalie sobe no helicóptero sobre o penhasco e olha para a câmera", "Contraluz do sol no mar, luz dourada. Achado da pesquisa profunda", "Exterior; sem casal em cena"),
 ("B", "Don't Worry Darling (2022)", "XUyjXsswlMg", "2:27", "2:43", "Alice abraça e beija Jack na cozinha quando ele chega em casa", "Interior de dia, luz natural pelas janelas. Achado da pesquisa profunda", "Trecho dentro de um tour da casa (vídeo de 18 min)"),
 ("B", "A Origem (2010)", "tLLwZc9GyWw", "0:47", "1:28", "Cobb e Mal se despedem no limbo", "Luz suave e quente nos rostos; romance. Achado da pesquisa profunda", "Hora do dia indefinida"),
 ("B", "Oppenheimer (2023)", "xvQY63bVABI", "2:00", "2:12", "Kitty e Robert no conversível; Kitty estende roupa no varal em Los Alamos", "Sol baixo de fim de tarde, vida de casal; featurette oficial. Achado da pesquisa profunda", "12 s; featurette"),
 ("B", "A Origem (2010)", "UJd4s9ntbS0", "0:55", "1:47", "Cobb e Mal deitados nos trilhos de mãos dadas", "Sol baixo, contraluz; exterior", ""),
]

wb = Workbook(); ws = wb.active; ws.title = "Pré-seleção"
cab = ["Nível", "Obra", "Cena", "Por que entra", "Ressalva", "Link no ponto", "Canal", "Início", "Fim", "Duração do vídeo", "Prova (último evento)", "Aprovar? (sim/não)"]
ws.append(cab)
for niv, obra, vid, a, b, cena, pq, res in SEL:
    d = vis.get(vid, {})
    link = f"https://www.youtube.com/watch?v={vid}&t={seg(a)}"
    ws.append([niv, obra, cena, pq, res, link, canal.get(vid, ""), a, b, d.get("duracao", "2:58:24" if vid == "MbSPhz5OF90" else ""),
               str(d.get("ultimo_evento", "\"FINE\" 2:57:46 (pesquisa de 04/12)" if vid == "MbSPhz5OF90" else ""))[:200], ""])

ws2 = wb.create_sheet("Fora da pré-seleção")
ws2.append(["Obra", "Vídeo", "Canal", "O que o Gemini viu", "Por que ficou fora"])
FORA = {
 "KMFxz39Qhjk": "Estação de trem, discussão, sem romance", "Qk_tn8K0OwA": "Jardim com criança, sem romance",
 "ZZTIaR7vnDI": "Sala de reunião, luz de escritório", "xADqLBmUHNg": "Dentro do carro, luz difusa",
 "fkC3BTt5y_w": "Jantar à noite", "9WjPJQYoT8I": "Sala de audiência", "a-bNhXyC9Eo": "Entrevista na sala, luz difusa, sem romance",
 "zrxD8vmu6QY": "Trailer, nenhuma cena de luz quente", "Kv4qWfUXy1E": "Não é a obra (bastidor de decoração)", "DKYgOkTGVF0": "Varanda de dia, conversa, sem romance",
 "alEb_LcWpWM": "Metrô à noite", "t86vvCy1yq0": "Sala com lareira à noite", "10pN7DN7qN8": "Ensaio, não é a obra", "vrhgkmAzWvo": "Rua à noite",
 "QTfA29d2Ihs": "Estacionamento à noite", "1eAdihpRCOw": "Montagem de fã; sofá e banho de dia, luz suave", "WpwiNpnb1nQ": "Pai e filha, sem romance", "iEga7Hz9a3U": "Pai e filha",
 "wvqRfEB1L8o": "Pai e filha em Milão", "sFm5ABg5MQ8": "Estacionamento à noite", "UdX04_jod3k": "Luz lateral de Nykvist, sem romance", "CxA94uSQ-t0": "Luz de janela, mãe e filha, sem romance",
 "tZ75wFdOgc4": "Sala de aula", "0kqGkQ1qxN0": "Trailer, chuva, sem romance", "JCZcFFKS-Qk": "Cais nublado, dança, sem romance", "6QzAA4qEGqs": "Trailer de ação noturna",
 "dyes9XPEXvc": "Noiva sozinha no quarto, luz difusa", "224Xc4z84NM": "Casa de Lautner à noite", "jU0DI2mBT2Y": "Só arquitetura", "xQS8ZPjQxGY": "Noite, luz artificial",
 "XEljgMtZw44": "Beco à noite", "eymCf3i_0K8": "Estúdio à noite", "UnxMbbWDnM0": "Exteriores de dia e noite", "TEVlDb43v-4": "Teatro de marionetes à noite",
 "96vSgZHcwFI": "Ateliê à noite, luz de luminária", "26MkbK_C-lM": "Parque de diversões", "CizN-DvGhrc": "Trailer com nudez explícita apontada", "VPuaj0c6qBA": "Making of curto (versão mais longa entrou)",
 "EIQuE7JGXU8": "Terraço ao pôr do sol, sem romance", "FmB-DPVQ5zE": "Quarto à noite", "Wbk-910-f3g": "Praia em grupo", "GJWaTTO24mc": "",
}
for vid, pq in FORA.items():
    if not pq: continue
    d = vis.get(vid, {})
    ws2.append([d.get("obra", ""), f"https://www.youtube.com/watch?v={vid}", canal.get(vid, ""), "", pq])

ws3 = wb.create_sheet("Fora do YouTube")
ws3.append(["Obra", "Link", "Site", "Situação"])
for r in [
 ("O Conformista (1970)", "https://archive.org/details/the-conformist-1970", "archive.org", "Achado, não assistido (14 MB, baixa qualidade)"),
 ("O Conformista (1970)", "https://ok.ru/video/3798069086872", "ok.ru", "Filme inteiro, pesquisa profunda; não assistido (o filme inteiro foi assistido no YouTube)"),
 ("O Leopardo (1963)", "https://archive.org/details/the.-leopard.-1963", "archive.org", "Filme inteiro, pesquisa profunda; não assistido"),
 ("O Leopardo (1963)", "https://ok.ru/video/13940248283734", "ok.ru", "Filme inteiro, pesquisa profunda; não assistido"),
 ("Cenas de um Casamento (1973)", "https://archive.org/details/3-paula-1973", "archive.org", "Episódio Paula, pesquisa profunda; não assistido"),
 ("Cenas de um Casamento (1973)", "https://archive.org/details/4-the-vale-of-tears", "archive.org", "Episódio O Vale de Lágrimas, pesquisa profunda; não assistido"),
 ("Fanny e Alexander (1982)", "https://www.dailymotion.com/video/x31sb16", "Dailymotion", "Trechos, pesquisa profunda; não assistido"),
 ("Miss Dior (2015)", "https://m.vkvideo.ru/video-34462112_171195909", "VK Vídeo", "Versão do diretor, pesquisa profunda; não assistido"),
 ("The Studio (2025) — The Oner", "https://tv.apple.com/us/episode/the-oner/umc.cmc.79t3thff1q6", "Apple TV+", "Episódio inteiro, pago"),
 ("O Conformista (1970)", "https://www.dailymotion.com/video/x9mqlns", "Dailymotion", "Achado, não assistido (começo do filme)"),
 ("Desejo e Perigo (2007)", "https://ok.ru/video/1710820035270", "ok.ru", "Achado, não assistido; filme tem nudez explícita"),
 ("Desejo e Perigo (2007)", "https://archive.org/details/movies-and-tea-7-lust-caution", "archive.org", "Podcast sobre o filme, não é o filme"),
]:
    ws3.append(list(r))

for w in (ws, ws2, ws3):
    for c in w[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F2937")
    for col in w.columns:
        w.column_dimensions[col[0].column_letter].width = min(60, max(10, max(len(str(c.value or "")) for c in col) * 0.9))
    for row in w.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save("pre-selecao.xlsx")
print("ok", len(SEL))
