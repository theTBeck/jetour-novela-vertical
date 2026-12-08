"""Acrescenta candidatos ao elemento por título exato ou por busca extra.

Uso:  python -I commons_extra.py C04 --titulos "File:A.jpg" "File:B.jpg" --buscar "snake shed skin" --n 4
Acrescenta ao fim de candidatos/<ID>.json (sem repetir) e grava candidatos/extra-<ID>.jpg
com os números novos.
"""
import argparse
import json
import sys
import time
import urllib.parse

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import commons_busca as cb  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402


def info(titulos):
    params = {
        "action": "query", "format": "json", "formatversion": "2", "titles": "|".join(titulos),
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 330,
        "iiextmetadatafilter": "LicenseShortName|Artist|ImageDescription|Categories",
    }
    data = json.loads(cb.http_get(cb.API + "?" + urllib.parse.urlencode(params)).decode("utf-8"))
    out = []
    for p in data.get("query", {}).get("pages", []):
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii:
            print("  sem imagem:", p.get("title"))
            continue
        em = ii.get("extmetadata", {})
        cats = em.get("Categories", {}).get("value", "")
        out.append({
            "titulo": p["title"], "indice": 0, "original": ii.get("url"), "thumb": ii.get("thumburl"),
            "pagina": ii.get("descriptionurl"), "largura": ii.get("width", 0), "altura": ii.get("height", 0),
            "bytes": ii.get("size", 0), "mime": ii.get("mime"),
            "licenca": cb.strip(em.get("LicenseShortName", {}).get("value", "")),
            "autor": cb.strip(em.get("Artist", {}).get("value", ""))[:160],
            "descricao": cb.strip(em.get("ImageDescription", {}).get("value", ""))[:240],
            "destaque": any(k in cats for k in ("Quality images", "Featured pictures", "Valued images")),
            "busca": "título exato", "nota": 0,
        })
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--titulos", nargs="*", default=[])
    ap.add_argument("--buscar", nargs="*", default=[])
    ap.add_argument("--n", type=int, default=4)
    a = ap.parse_args()
    arq = cb.CAND / f"{a.id}.json"
    lista = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
    vistos = {c["titulo"] for c in lista}
    novos = info(a.titulos) if a.titulos else []
    for q in a.buscar:
        r = [x for x in cb.search(q, limit=12) if max(x["largura"], x["altura"]) >= 1800 and x["mime"] in cb.MIMES]
        for x in r[: a.n]:
            x["busca"] = q
            novos.append(x)
        time.sleep(1.0)
    inicio = len(lista) + 1
    add = []
    for x in novos:
        if x["titulo"] in vistos:
            continue
        vistos.add(x["titulo"])
        lista.append(x)
        add.append((len(lista), x))
    arq.write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
    cw, ch = 300, 220
    sheet = Image.new("RGB", (max(1, len(add)) * cw, ch + 40), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    f = cb.fonte(14)
    for k, (n, x) in enumerate(add):
        p = cb.THUMBS / f"{a.id}-{n}.jpg"
        if x.get("thumb") and not p.exists():
            p.write_bytes(cb.http_get(x["thumb"]))
            time.sleep(0.2)
        im = Image.open(p).convert("RGB")
        im.thumbnail((cw - 8, ch - 8))
        sheet.paste(im, (k * cw + 4, 4))
        d.text((k * cw + 4, ch + 2), f"{a.id}-{n} {x['largura']}x{x['altura']}", fill=(170, 220, 170), font=f)
        d.text((k * cw + 4, ch + 20), x["titulo"][5:42], fill=(200, 200, 200), font=f)
        print(a.id, n, x["largura"], x["altura"], x["licenca"], "|", x["titulo"][5:90])
    out = cb.CAND / f"extra-{a.id}.jpg"
    sheet.save(out, quality=88)
    print("folha:", out, "(novos a partir de", inicio, ")")


if __name__ == "__main__":
    main()
