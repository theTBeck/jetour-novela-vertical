"""Assiste cada vídeo inteiro (imagem + som) no Gemini, pela URL, sem extrair fotograma.
Uso: python assistir.py lista.tsv  (colunas: obra<TAB>url<TAB>pista)
Grava assistidos.jsonl (uma linha por vídeo). Pula URL já assistida."""
import json, os, sys, concurrent.futures as cf
from google import genai
from google.genai import types

MODELO = os.environ.get("GEMINI_VIDEO_MODEL", "gemini-3.6-flash")
cli = genai.Client()

PROMPT = """Assista este vídeo inteiro, do primeiro ao último segundo, com imagem e som.
Obra esperada: {obra}. Pista do que procurar: {pista}.
Responda só JSON, em português do Brasil, com estas chaves:
"e_a_obra": true/false (o vídeo mostra imagens reais dessa obra, não slideshow, resenha falada, IA ou outro filme),
"tipo": "cena" | "trailer" | "filme inteiro" | "comercial" | "making of" | "ensaio" | "outro",
"duracao": "m:ss" ou "h:mm:ss",
"ultimo_evento": "o que acontece no fim e em que tempo" (prova de que viu até o fim),
"cenas": lista de objetos {{"inicio","fim","lugar" (interior/exterior e qual cômodo ou espaço),"hora" (dia, fim de tarde, noite...),"luz" (tipo e direção: sol baixo por janela, contraluz, luz difusa, artificial...),"quem","acao","romance_ou_desejo" (sim/não e como)}} — só os trechos com pessoas e ambiente relevantes, no máximo 6,
"cena_do_dossie": a cena que corresponde à pista, com inicio e fim, ou null,
"alerta": nudez explícita, menor de idade em contexto romântico, violência forte, ou "" se nada."""

def assistir(obra, url, pista):
    r = cli.models.generate_content(
        model=MODELO,
        contents=types.Content(parts=[
            types.Part(file_data=types.FileData(file_uri=url)),
            types.Part(text=PROMPT.format(obra=obra, pista=pista)),
        ]),
        config=types.GenerateContentConfig(
            response_mime_type="application/json", temperature=0.2,
            media_resolution=types.MediaResolution.MEDIA_RESOLUTION_LOW if os.environ.get("BAIXA") else None),
    )
    d = json.loads(r.text)
    return d[0] if isinstance(d, list) else d

def main(lista):
    feitos = set()
    if os.path.exists("assistidos.jsonl"):
        for l in open("assistidos.jsonl", encoding="utf-8"):
            try:
                d = json.loads(l)
                if "erro" not in d:
                    feitos.add(d["url"])
            except Exception:
                pass
    tarefas = []
    for l in open(lista, encoding="utf-8"):
        p = l.rstrip("\n").split("\t")
        if len(p) >= 2 and p[1] not in feitos:
            tarefas.append((p[0], p[1], p[2] if len(p) > 2 else ""))
    def um(t):
        obra, url, pista = t
        try:
            return {"obra": obra, "url": url, **assistir(obra, url, pista)}
        except Exception as e:
            return {"obra": obra, "url": url, "erro": str(e)[:300]}
    with cf.ThreadPoolExecutor(6) as ex, open("assistidos.jsonl", "a", encoding="utf-8") as out:
        for res in ex.map(um, tarefas):
            out.write(json.dumps(res, ensure_ascii=False) + "\n")
            out.flush()
            print(res["obra"], "ERRO" if "erro" in res else "ok", file=sys.stderr)

if __name__ == "__main__":
    main(sys.argv[1])
