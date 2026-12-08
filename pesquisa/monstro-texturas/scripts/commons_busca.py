"""Busca fotos reais no Wikimedia Commons para cada elemento do monstro.

Uso:  python -I commons_busca.py --rodada 1
      python -I commons_busca.py --ids C01 C05

Grava em pesquisa/monstro-texturas/candidatos/:
  <ID>.json            candidatos (página do arquivo, autor, licença, tamanho)
  thumbs/<ID>-<n>.jpg  miniaturas de 330 px
  folha-<rótulo>.jpg   folha de conferência (uma linha por elemento)
"""
import argparse
import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
CAND = BASE / "candidatos"
THUMBS = CAND / "thumbs"
API = "https://commons.wikimedia.org/w/api.php"
UA = "StudioPhotonTextureResearch/1.0 (reference research; python-urllib)"
MIMES = {"image/jpeg", "image/png", "image/tiff", "image/webp"}
MAX_CAND = 8


def http_get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    last = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep((8 if '429' in str(e) else 2) + attempt * 6)
    raise RuntimeError(f"falha ao baixar {url}: {last}")


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def search(q, limit=15):
    params = {
        "action": "query", "format": "json", "formatversion": "2",
        "generator": "search", "gsrsearch": q + " filetype:bitmap",
        "gsrnamespace": 6, "gsrlimit": limit,
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 330,
        "iiextmetadatafilter": "LicenseShortName|Artist|ImageDescription|Categories",
    }
    data = json.loads(http_get(API + "?" + urllib.parse.urlencode(params)).decode("utf-8"))
    out = []
    for p in data.get("query", {}).get("pages", []):
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii:
            continue
        em = ii.get("extmetadata", {})
        cats = em.get("Categories", {}).get("value", "")
        out.append({
            "titulo": p["title"], "indice": p.get("index", 99),
            "original": ii.get("url"), "thumb": ii.get("thumburl"), "pagina": ii.get("descriptionurl"),
            "largura": ii.get("width", 0), "altura": ii.get("height", 0), "bytes": ii.get("size", 0),
            "mime": ii.get("mime"),
            "licenca": strip(em.get("LicenseShortName", {}).get("value", "")),
            "autor": strip(em.get("Artist", {}).get("value", ""))[:160],
            "descricao": strip(em.get("ImageDescription", {}).get("value", ""))[:240],
            "destaque": any(k in cats for k in ("Quality images", "Featured pictures", "Valued images")),
        })
    return sorted(out, key=lambda x: x["indice"])


def candidatos(el):
    buscas = el["buscas"]
    consultas = [buscas[0] + ' incategory:"Quality_images"'] + buscas
    vistos, res = set(), []
    for ordem, q in enumerate(consultas):
        try:
            achados = search(q)
        except RuntimeError as e:
            print("  aviso:", e)
            achados = []
        for r in achados:
            if r["titulo"] in vistos or r["mime"] not in MIMES:
                continue
            if max(r["largura"], r["altura"]) < 1800:
                continue
            vistos.add(r["titulo"])
            mp = r["largura"] * r["altura"] / 1e6
            r["busca"] = q
            r["nota"] = round((5 if r["destaque"] else 0) + (len(consultas) - ordem) * 0.6
                              + (15 - min(r["indice"], 15)) / 15 + min(mp, 24) / 12, 2)
            res.append(r)
        time.sleep(0.9)
    res.sort(key=lambda r: -r["nota"])
    return res[:MAX_CAND]


def fonte(tam):
    for nome in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def folha(ids, rotulo, elementos):
    cw, ch, lab = 230, 172, 190
    f1, f2 = fonte(20), fonte(14)
    W = lab + MAX_CAND * cw
    H = len(ids) * (ch + 26)
    sheet = Image.new("RGB", (W, H), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    for row, eid in enumerate(ids):
        y = row * (ch + 26)
        el = elementos[eid]
        d.text((8, y + 8), eid, fill=(255, 210, 90), font=f1)
        nome = el["nome"]
        linhas = [nome[i:i + 22] for i in range(0, len(nome), 22)][:5]
        for k, ln in enumerate(linhas):
            d.text((8, y + 36 + k * 17), ln, fill=(220, 220, 220), font=f2)
        cands = json.loads((CAND / f"{eid}.json").read_text(encoding="utf-8"))
        for n, c in enumerate(cands, start=1):
            p = THUMBS / f"{eid}-{n}.jpg"
            if not p.exists():
                continue
            im = Image.open(p).convert("RGB")
            im.thumbnail((cw - 8, ch - 8))
            x = lab + (n - 1) * cw
            sheet.paste(im, (x + 4, y + 4))
            tag = f"{n} · {c['largura']}x{c['altura']}" + (" · QI" if c["destaque"] else "")
            d.text((x + 4, y + ch + 2), tag, fill=(170, 220, 170), font=f2)
    out = CAND / f"folha-{rotulo}.jpg"
    sheet.save(out, quality=88)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rodada", type=int)
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--por-folha", type=int, default=6)
    ap.add_argument("--so-folha", action="store_true")
    a = ap.parse_args()
    dados = json.loads((BASE / "elementos.json").read_text(encoding="utf-8"))
    elementos = {e["id"]: e for e in dados["elementos"]}
    ids = a.ids or [e["id"] for e in dados["elementos"] if e["rodada"] == a.rodada]
    THUMBS.mkdir(parents=True, exist_ok=True)
    if not a.so_folha:
        for eid in ids:
            res = candidatos(elementos[eid])
            (CAND / f"{eid}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            for n, c in enumerate(res, start=1):
                p = THUMBS / f"{eid}-{n}.jpg"
                if c.get("thumb") and not p.exists():
                    try:
                        p.write_bytes(http_get(c["thumb"]))
                    except RuntimeError as e:
                        print("  aviso:", e)
                    time.sleep(0.15)
            print(eid, len(res), "candidatos")
    for i in range(0, len(ids), a.por_folha):
        grupo = ids[i:i + a.por_folha]
        rot = f"{grupo[0]}-{grupo[-1]}"
        print("folha:", folha(grupo, rot, elementos))


if __name__ == "__main__":
    main()
