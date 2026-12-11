"""Fase de pesquisa do banco de texturas do Soberana.

Para cada chapa C01..C40 do manifesto:
  1. pega o recorte nativo de cada foto real (texturas/recortes/<fonte>.jpg);
  2. corta 4 quadrantes ampliados (os "fotogramas" de cada parte) em
     texturas/chapas-2k/analise/fotogramas/<C##>/;
  3. manda recortes + quadrantes ao Gemini (Google AI Studio) e grava a
     análise estruturada em texturas/chapas-2k/analise/<C##>.json.

Uso: python -I analisar.py [C01 C02 ...]
"""
import json, os, sys, time, pathlib, concurrent.futures as cf
from PIL import Image
from google import genai
from google.genai import types

T = pathlib.Path(__file__).resolve().parents[2]          # texturas/
OUT = T / "chapas-2k" / "analise"
FOT = OUT / "fotogramas"
MODELO = "gemini-3.8-flash"

man = json.load(open(T / "manifesto-texturas.json", encoding="utf-8"))
cli = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

PEDIDO = """Você é um especialista em texturas para CG, anatomia comparada e física de materiais.
As imagens são fotos REAIS de referência para a chapa de textura "{nome}" ({tipo}) do dragão Soberana
(sete cabeças, sete caudas, duas asas). Esta chapa será aplicada em: {aplica}.
Para cada foto vem primeiro o recorte inteiro e depois 4 quadrantes ampliados (superior-esquerdo,
superior-direito, inferior-esquerdo, inferior-direito). Analise TODAS, parte por parte.

Devolva SOMENTE um JSON com estas chaves:
- "fonte_real": espécie ou material de cada foto, e qual parte do corpo/objeto aparece.
- "biologia": tecido real (queratina alfa/beta, osteodermo, osso cortical, esmalte/dentina, membrana patagial, pelo...), como cresce, por que tem essa forma.
- "fisica": como o material reage à luz (rugosidade, especular, translucidez/subsurface, umidade, poeira, oleosidade) e dureza.
- "estrutura_macro": padrão geral, tamanho e arranjo das unidades (escamas, placas, anéis, fios...).
- "estrutura_meso": bordas, sulcos, sobreposição, alturas relativas (o que fica alto, o que fica fundo).
- "micro_detalhe": poros, fissuras capilares, estrias, grão.
- "desgaste": lista de furos, rachaduras, lascas, arranhões, cicatrizes, abrasão — onde aparecem e com que frequência.
- "quadrantes": um texto curto por quadrante de cada foto dizendo o que ele mostra de diferente.
- "escala_real": largura real estimada do campo em cm e densidade (unidades por 10 cm).
- "paleta": lista de cores reais em hex, cada uma com % aproximada e onde aparece.
- "relevo_para_luz": que detalhes precisam de luz rasante para aparecer (furos, desgastes, sulcos) e a altura aproximada em mm.
- "aplicacao_soberana": para cada parte do corpo listada acima, como adaptar a textura (escala, direção, intensidade do desgaste).
- "evitar": erros que deixariam a chapa falsa ou estilizada.
- "prompt_en": um parágrafo em inglês, denso e técnico, descrevendo exatamente o material a ser recriado como chapa (sem citar fotos, sem iluminação, sem enquadramento — só o material, sua biologia, física, cores, escala e desgaste).
"""


def quadrantes(src: pathlib.Path, destino: pathlib.Path, fid: str):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    caixas = {"q1": (0, 0, w // 2, h // 2), "q2": (w // 2, 0, w, h // 2),
              "q3": (0, h // 2, w // 2, h), "q4": (w // 2, h // 2, w, h)}
    saidas = []
    for q, b in caixas.items():
        p = destino / f"{fid}-{q}.jpg"
        c = im.crop(b)
        if c.width < 1024:  # amplia parte pequena para o modelo ler o micro detalhe
            f = 1024 / c.width
            c = c.resize((1024, round(c.height * f)), Image.LANCZOS)
        c.save(p, quality=95)
        saidas.append(p)
    return saidas


def analisar(cid: str):
    ch = man["chapas"][cid]
    alvo = OUT / f"{cid}.json"
    if alvo.exists():
        return cid, "já existe"
    fontes = list(dict.fromkeys(ch["fontes"]))
    d = FOT / cid
    d.mkdir(parents=True, exist_ok=True)
    partes = []
    for fid in fontes:
        rec = T / "recortes" / f"{fid}.jpg"
        partes.append(rec)
        partes += quadrantes(rec, d, fid)
    conteudo = [types.Part.from_bytes(data=p.read_bytes(), mime_type="image/jpeg") for p in partes]
    conteudo.append(PEDIDO.format(nome=ch["nome"], tipo=ch["tipo"], aplica="; ".join(ch["aplica"])))
    for tentativa in range(4):
        try:
            r = cli.models.generate_content(
                model=MODELO, contents=conteudo,
                config=types.GenerateContentConfig(temperature=0.2, response_mime_type="application/json"))
            dados = json.loads(r.text)
            dados["_chapa"] = cid
            dados["_nome"] = ch["nome"]
            dados["_tipo"] = ch["tipo"]
            dados["_aplica"] = ch["aplica"]
            dados["_fontes"] = fontes
            dados["_fotogramas"] = [str(p.relative_to(T)).replace("\\", "/") for p in partes]
            dados["_modelo"] = MODELO
            alvo.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
            return cid, "ok"
        except Exception as e:  # noqa
            erro = repr(e)[:200]
            time.sleep(8 * (tentativa + 1))
    return cid, "ERRO " + erro


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    ids = sys.argv[1:] or list(man["chapas"])
    with cf.ThreadPoolExecutor(6) as ex:
        for cid, st in ex.map(analisar, ids):
            print(cid, st, flush=True)
