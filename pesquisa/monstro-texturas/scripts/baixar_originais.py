"""Baixa do Wikimedia Commons as fotos reais escolhidas (escolhas.json) em resolução original.

Para cada foto escolhida grava:
  texturas/fontes-reais/originais/<ID>-<n>.<ext>   original, só na máquina (gitignore)
  texturas/fontes-reais/originais/<ID>-<n>-3k.jpg  versão de trabalho, lado maior <= 3072 px
  texturas/fontes-reais/<ID>-<n>.jpg               versão web, lado maior <= 1600 px
e registra crédito, licença e página de origem em texturas/manifesto-texturas.json.

Uso: python -I baixar_originais.py [--ids C01 C02 ...]
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageOps

sys.stdout.reconfigure(encoding="utf-8")
Image.MAX_IMAGE_PIXELS = 250_000_000

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE.parent.parent
TEX = ROOT / "PERSONAGENS" / "O MONSTRO" / "texturas"
WEB = TEX / "fontes-reais"
ORIG = WEB / "originais"
MANIF = TEX / "manifesto-texturas.json"
UA = "StudioPhotonTextureResearch/1.0 (reference research; python-urllib)"
API = "https://commons.wikimedia.org/w/api.php"
PASSO_MAX = 3840  # maior tamanho padrão de miniatura aceito para robôs (mediawiki.org/wiki/Common_thumbnail_sizes)


def url_miniatura(titulo: str, largura: int) -> tuple[str, int, int]:
    """URL da miniatura padrão (lado <= largura) pelo imageinfo; se a foto for menor, devolve o original."""
    q = urllib.parse.urlencode({"action": "query", "titles": titulo, "prop": "imageinfo",
                                "iiprop": "url|size", "iiurlwidth": largura, "format": "json"})
    req = urllib.request.Request(f"{API}?{q}", headers={"User-Agent": UA})
    for tentativa in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                pag = next(iter(json.load(r)["query"]["pages"].values()))
            break
        except Exception as e:  # noqa: BLE001
            espera = 15 + tentativa * 10
            print(f"  API: {str(e)[:50]}; nova tentativa em {espera}s")
            time.sleep(espera)
    else:
        raise RuntimeError(f"API não respondeu para {titulo}")
    ii = pag["imageinfo"][0]
    return ii.get("thumburl") or ii["url"], ii.get("thumbwidth") or ii["width"], ii.get("thumbheight") or ii["height"]


def baixar(url: str, destino: Path, esperado: int, tentativas: int = 5) -> bool:
    if destino.exists() and (not esperado or destino.stat().st_size == esperado):
        return True
    tmp = destino.with_suffix(destino.suffix + ".part")
    for tentativa in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
                while True:
                    bloco = r.read(1 << 20)
                    if not bloco:
                        break
                    f.write(bloco)
            tmp.replace(destino)
            return True
        except Exception as e:  # noqa: BLE001
            espera = (10 if "429" in str(e) else 3) + tentativa * 8
            print(f"  falha ({str(e)[:60]}); nova tentativa em {espera}s")
            time.sleep(espera)
    tmp.unlink(missing_ok=True)
    return False


def reduzir(im: Image.Image, lado: int) -> Image.Image:
    im = im.copy()
    im.thumbnail((lado, lado), Image.LANCZOS)
    return im


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--modo", choices=["original", "miniatura"], default="original",
                    help="miniatura = versão padrão de até 3840 px (o Commons limita originais em lote)")
    ap.add_argument("--pausa", type=float, default=1.0)
    ap.add_argument("--so-miniaturas", action="store_true",
                    help="pula as fotos menores que 3840 px (o Commons serve o original e limita em lote)")
    args = ap.parse_args()

    escolhas = json.loads((BASE / "escolhas.json").read_text(encoding="utf-8"))
    elementos = {e["id"]: e for e in json.loads((BASE / "elementos.json").read_text(encoding="utf-8"))["elementos"]}
    manif = json.loads(MANIF.read_text(encoding="utf-8")) if MANIF.exists() else {"fontes": {}}
    ORIG.mkdir(parents=True, exist_ok=True)

    for cid, idxs in escolhas.items():
        if args.ids and cid not in args.ids:
            continue
        cands = json.loads((BASE / "candidatos" / f"{cid}.json").read_text(encoding="utf-8"))
        for n in idxs:
            c = cands[n - 1]
            chave = f"{cid}-{n}"
            existentes = [f for f in ORIG.glob(f"{chave}.*") if not f.name.endswith(".part")]
            if existentes:
                original, url, baixado = existentes[0], c["original"], manif["fontes"].get(chave, {}).get("baixado", "original")
            elif args.modo == "miniatura":
                url, tw, th = url_miniatura(c["titulo"], PASSO_MAX)
                e_original = tw >= c["largura"]
                if e_original and args.so_miniaturas:
                    print(f"{chave}: menor que {PASSO_MAX} px, fica para a segunda passada")
                    continue
                ext = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".jpg"
                original = ORIG / f"{chave}{ext}"
                baixado = "original" if e_original else f"miniatura padrão {tw}x{th} do Commons"
                print(f"{chave}: {c['titulo'][:70]} ({c['largura']}x{c['altura']}) -> {'original' if e_original else f'{tw}x{th}'}")
                if not baixar(url, original, 0, tentativas=3 if e_original else 5):
                    url, tw, th = url_miniatura(c["titulo"], 1920)
                    ext = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".jpg"
                    original = ORIG / f"{chave}{ext}"
                    baixado = f"miniatura padrão {tw}x{th} do Commons (original limitado)"
                    print(f"  recuo para {tw}x{th}")
                    if not baixar(url, original, 0):
                        print(f"  {chave}: não baixou, pulando")
                        continue
            else:
                url = c["original"]
                ext = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".jpg"
                original = ORIG / f"{chave}{ext}"
                baixado = "original"
                print(f"{chave}: {c['titulo'][:70]} ({c['largura']}x{c['altura']}, {c.get('bytes', 0) // 1024} KB)")
                baixar(url, original, int(c.get("bytes") or 0))
            with Image.open(original) as im:
                im = ImageOps.exif_transpose(im)
                if im.mode not in ("RGB", "L"):
                    im = im.convert("RGB")
                if im.mode == "L":
                    im = im.convert("RGB")
                largura, altura = im.size
                reduzir(im, 3072).save(ORIG / f"{chave}-3k.jpg", quality=90, optimize=True)
                reduzir(im, 1600).save(WEB / f"{chave}.jpg", quality=85, optimize=True, progressive=True)
            el = elementos.get(cid, {})
            manif["fontes"][chave] = {
                "elemento": cid,
                "nome": el.get("nome"),
                "titulo": c["titulo"],
                "pagina": c["pagina"],
                "original_url": c["original"],
                "largura_original": c["largura"],
                "altura_original": c["altura"],
                "baixado": baixado,
                "licenca": c["licenca"],
                "autor": c.get("autor"),
                "descricao": c.get("descricao"),
                "largura": largura,
                "altura": altura,
                "arquivo_original": f"fontes-reais/originais/{original.name}",
                "arquivo_trabalho": f"fontes-reais/originais/{chave}-3k.jpg",
                "arquivo_web": f"fontes-reais/{chave}.jpg",
            }
            MANIF.write_text(json.dumps(manif, ensure_ascii=False, indent=1), encoding="utf-8")
            time.sleep(args.pausa)
    print("ok:", len(manif["fontes"]), "fontes no manifesto")


if __name__ == "__main__":
    main()
