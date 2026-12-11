"""Gera as chapas 2K (2048x2048, quadrado do Instagram) do banco de texturas do Soberana.

Entrada: texturas/chapas-2k/analise/<C##>.json (pesquisa) + recortes reais.
Saída:   texturas/chapas-2k/<C##>.png, prompt em chapas-2k/prompts/<C##>.txt,
         registro em chapas-2k/manifesto-chapas-2k.json.
Modelo:  gemini-3-pro-image (Google AI Studio), image_size 2K, aspect 1:1.

Uso: python -I gerar.py [--refazer] [C01 C02 ...]
"""
import json, os, sys, time, io, pathlib, datetime, concurrent.futures as cf
from PIL import Image
from google import genai
from google.genai import types

T = pathlib.Path(__file__).resolve().parents[2]
B = T / "chapas-2k"
MODELO = "gemini-3-pro-image"
man = json.load(open(T / "manifesto-texturas.json", encoding="utf-8"))
cli = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

SISTEMA = (
    "You are a senior texture artist and scientific photographer building the production texture bank of "
    "Soberana, a photoreal CG dragon (seven heads, seven tails, two membrane wings). The plates will be used "
    "to finish a grey clay statue: first as relief (height detail), then for color, light and biological "
    "realism. Every plate must read as a real macro photograph of a real biological tissue or physical "
    "material, faithful to the reference photographs: real colors, real scale and density, real growth "
    "logic, real wear. Never stylize, never cartoon, never paint, never add fantasy ornaments, text, labels, "
    "logos, watermarks, rulers, color charts or borders.")

LUZ = (
    "LIGHTING (mandatory): one large soft key light raking across the surface from the upper-left at a low "
    "angle of about 25-30 degrees above the surface plane, plus a weak neutral fill from the lower-right "
    "(about 1:4). This gives a gentle, readable relief: every pit, pore, hole, crack, chip, scratch, groove "
    "and worn edge shows a small crisp micro-shadow and a thin highlight on its rim, so holes and wear are "
    "clearly distinguished from color marks. Shadows stay soft and never go pure black; highlights never "
    "clip. Neutral daylight white balance 5500 K, no colored light, no vignetting, no lens flare.")

CAMERA = (
    "CAMERA: square 1:1 image, 2048 x 2048 pixels, macro photograph with a 100 mm macro lens at f/11, "
    "razor-sharp from corner to corner (focus stacked), no depth-of-field blur, no motion blur, no noise, no "
    "JPEG artifacts, true high-frequency micro-detail at native resolution.")

FORMATO = {
    "superficie": (
        "PLATE FORMAT - SURFACE PLATE: the material fills the entire square frame edge to edge, seen straight on "
        "(camera perpendicular to the surface, orthographic look), evenly distributed detail with no focal "
        "subject, no background, no animal outline, no horizon, so the plate can be tiled and projected onto "
        "the sculpture."),
    "peca": (
        "PLATE FORMAT - SPECIMEN PLATE: the part alone as an isolated museum specimen, complete and centered, "
        "filling about 80% of the square, on a plain seamless neutral mid-grey (#808080) background with only a "
        "soft contact shadow; where the part grows from the body, cut it cleanly at its base and show the cut "
        "tissue honestly."),
}

COR_MESTRE = {  # decisão do Mestre 09/12/2026: pelos metade pretos, metade vermelho-sangue
    "C28": "COLOR OVERRIDE (art direction): the bristles are a natural mix of jet-black bristles and deep "
           "blood-red bristles (#6E0B0B to #8A1010), roughly half and half, interleaved strand by strand like a "
           "real pigmented animal coat; keep the real dust, dried mud and grey skin between them.",
    "C29": "COLOR OVERRIDE (art direction): the mane is jet-black at the roots and along most of each lock, "
           "turning into deep blood-red (#6E0B0B to #8A1010) at the tips, like naturally pigmented hair; keep the "
           "real wear, split ends, matting and dust.",
    "C30": "COLOR OVERRIDE (art direction): the tuft is half jet-black and half deep blood-red (#6E0B0B to "
           "#8A1010), the two colors meeting in a natural irregular blend of strands; keep the real wear and grime.",
}


CORRECAO = {  # revisão da folha de contato, 09/12/2026
    "C04": "CORRECTION: ventral belly scutes of a large snake / crocodilian throat: long, narrow, smooth "
           "horizontal keratin plates (gastrosteges) stacked one under the other across the whole frame like "
           "overlapping bands, each plate much wider than tall, its rear edge slightly overlapping the next, "
           "separated by thin dark hinge grooves; scuffed and abraded keratin, fine transverse scratches, small "
           "chips on the plate edges, dried dirt in the grooves; pale ivory, cream and grey-yellow colors with "
           "darker grooves. No grid of square tiles, no shell, no black and white blotches.",
    "C11": "CORRECTION: plain hand-forged, hammer-peened carbon steel plates only: dark forge scale (kurouchi), "
           "irregular hammer dimples, grinding marks, rust blooms in pits, nicks and dents along the edges, "
           "overlapping like lamellar plates. Absolutely no gold, no inlay, no engraving, no decorative "
           "patterns, no ornamental rivets, no polished mirror bevels.",
    "C21": "CORRECTION: SURFACE PLATE (not a specimen): a close-up of the stretched skin of an inflated "
           "frigatebird gular pouch filling the whole frame edge to edge: thin taut glossy crimson-scarlet skin, "
           "a dense network of branching blood vessels visible under and on the surface, fine stretch wrinkles, "
           "creases and slightly paler thin patches, tiny pores, subtle subsurface scattering. No bird, no beak, "
           "no feathers, no round fruit-like object, no background.",
}
SO_FONTES = {}


def txt(v):
    if isinstance(v, str):
        return v
    if isinstance(v, list):
        return "; ".join(txt(x) for x in v)
    if isinstance(v, dict):
        return "; ".join(f"{k}: {txt(x)}" for k, x in v.items())
    return str(v)


def paleta(p):
    if not isinstance(p, list):
        return txt(p)
    out = []
    for c in p:
        if isinstance(c, dict):
            vals = list(c.values())
            out.append(" ".join(str(x) for x in vals))
        else:
            out.append(str(c))
    return "; ".join(out)


def montar(cid):
    a = json.load(open(B / "analise" / f"{cid}.json", encoding="utf-8"))
    ch = man["chapas"][cid]
    tipo = ch["tipo"]
    partes = [
        SISTEMA, "",
        f"PLATE {cid} - {ch['nome']}. Used on Soberana's: {'; '.join(ch['aplica'])}.", "",
        FORMATO["superficie" if cid == "C21" else tipo], "",
        "MATERIAL (from the research of the real references): " + txt(a.get("prompt_en")), "",
        "BIOLOGICAL REALISM (must be visible): " + txt(a.get("biologia")), "",
        "PHYSICAL REALISM (how it reacts to light): " + txt(a.get("fisica")), "",
        "STRUCTURE - macro: " + txt(a.get("estrutura_macro")) + " | meso: " + txt(a.get("estrutura_meso"))
        + " | micro: " + txt(a.get("micro_detalhe")), "",
        "WEAR, HOLES AND DAMAGE (keep them real and readable): " + txt(a.get("desgaste")), "",
        "RELIEF TO REVEAL WITH THE RAKING LIGHT: " + txt(a.get("relevo_para_luz")), "",
        "REAL SCALE: " + txt(a.get("escala_real")), "",
        "REAL COLOR PALETTE (hex, share, where): " + paleta(a.get("paleta")), "",
    ]
    if cid in COR_MESTRE:
        partes += [COR_MESTRE[cid], ""]
    if cid in CORRECAO:
        partes += [CORRECAO[cid], ""]
    partes += [
        LUZ, "", CAMERA, "",
        "AVOID: " + txt(a.get("evitar")) + "; plastic or CG look; airbrushed smoothness; repeated stamp "
        "patterns; painted-on fake shadows; over-sharpening halos; HDR look; saturated or fantasy colors.", "",
        "REFERENCE IMAGES: the attached images are native-resolution crops of the real material/part. "
        "Recreate the same real material at higher fidelity; do not copy their framing, lighting or background.",
    ]
    return "\n".join(partes)


def gerar(cid, refazer=False):
    alvo = B / f"{cid}.png"
    if alvo.exists() and not refazer:
        return cid, "já existe"
    prompt = montar(cid)
    (B / "prompts").mkdir(exist_ok=True)
    (B / "prompts" / f"{cid}.txt").write_text(prompt, encoding="utf-8")
    fontes = SO_FONTES.get(cid) or list(dict.fromkeys(man["chapas"][cid]["fontes"]))
    imgs = [types.Part.from_bytes(data=(T / "recortes" / f"{f}.jpg").read_bytes(), mime_type="image/jpeg")
            for f in fontes]
    erro = ""
    for tentativa in range(4):
        try:
            r = cli.models.generate_content(
                model=MODELO, contents=imgs + [prompt],
                config=types.GenerateContentConfig(
                    temperature=0.6, response_modalities=["IMAGE"],
                    image_config=types.ImageConfig(aspect_ratio="1:1", image_size="2K")))
            dados = next(p.inline_data.data for p in r.candidates[0].content.parts if p.inline_data)
            im = Image.open(io.BytesIO(dados)).convert("RGB")
            if im.size != (2048, 2048):
                im = im.resize((2048, 2048), Image.LANCZOS)
                nota = f"modelo devolveu {Image.open(io.BytesIO(dados)).size}, ajustado"
            else:
                nota = "2048x2048 nativo"
            im.save(alvo, optimize=True)
            return cid, nota
        except Exception as e:  # noqa
            erro = repr(e)[:300]
            time.sleep(10 * (tentativa + 1))
    return cid, "ERRO " + erro


if __name__ == "__main__":
    args = sys.argv[1:]
    refazer = "--refazer" in args
    ids = [a for a in args if a != "--refazer"] or list(man["chapas"])
    reg_p = B / "manifesto-chapas-2k.json"
    reg = json.load(open(reg_p, encoding="utf-8")) if reg_p.exists() else {}
    with cf.ThreadPoolExecutor(4) as ex:
        for cid, st in ex.map(lambda c: gerar(c, refazer), ids):
            print(cid, st, flush=True)
            if not st.startswith(("ERRO", "já")):
                ch = man["chapas"][cid]
                reg[cid] = {"nome": ch["nome"], "tipo": ch["tipo"], "aplica": ch["aplica"],
                            "arquivo": f"chapas-2k/{cid}.png", "tamanho": "2048x2048", "resultado": st,
                            "modelo": MODELO, "via": "Google AI Studio API (image_size 2K, aspect 1:1)",
                            "analise": f"chapas-2k/analise/{cid}.json", "prompt": f"chapas-2k/prompts/{cid}.txt",
                            "fontes": list(dict.fromkeys(ch["fontes"])),
                            "gerada_em": datetime.datetime.now().isoformat(timespec="seconds")}
    reg_p.write_text(json.dumps(dict(sorted(reg.items())), ensure_ascii=False, indent=1), encoding="utf-8")
