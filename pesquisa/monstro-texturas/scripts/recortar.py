"""Recorta a região da textura em cada foto original, em resolução nativa.

Lê caixas.json ({"C01-2": [ymin, xmin, ymax, xmax], ...}, valores 0-1000 sobre a foto já
girada pelo EXIF; ou {"rot": graus, "box": [...]} quando a foto precisa ser girada antes,
com a caixa medida na foto girada) e grava:
  texturas/fontes-reais/originais/<chave>-recorte.jpg     recorte nativo (só na máquina)
  texturas/fontes-reais/originais/<chave>-recorte-2k.jpg  entrada do Nano Banana Pro
  texturas/recortes/<chave>.jpg                           versão web, lado maior <= 1600 px
e registra o recorte no manifesto. Gera uma folha de conferência (--folha caminho.jpg).

Uso: python -I recortar.py [--ids C01 ...] [--folha saida.jpg]
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

sys.stdout.reconfigure(encoding="utf-8")
Image.MAX_IMAGE_PIXELS = 250_000_000

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE.parent.parent
TEX = ROOT / "PERSONAGENS" / "O MONSTRO" / "texturas"
ORIG = TEX / "fontes-reais" / "originais"
REC = TEX / "recortes"
MANIF = TEX / "manifesto-texturas.json"


def reduzido(im: Image.Image, lado: int) -> Image.Image:
    im = im.copy()
    im.thumbnail((lado, lado), Image.LANCZOS)
    return im


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--folha")
    args = ap.parse_args()

    caixas = json.loads((BASE / "caixas.json").read_text(encoding="utf-8"))
    manif = json.loads(MANIF.read_text(encoding="utf-8"))
    REC.mkdir(parents=True, exist_ok=True)
    feitos = []
    for chave, box in caixas.items():
        if args.ids and chave.split("-")[0] not in args.ids:
            continue
        fonte = manif["fontes"][chave]
        original = TEX / fonte["arquivo_original"]
        with Image.open(original) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            rot = 0
            if isinstance(box, dict):
                rot, box = box["rot"], box["box"]
                im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
            w, h = im.size
            y0, x0, y1, x1 = box
            px = [round(x0 * w / 1000), round(y0 * h / 1000), round(x1 * w / 1000), round(y1 * h / 1000)]
            rec = im.crop(px)
        rec.save(ORIG / f"{chave}-recorte.jpg", quality=95, subsampling=0)
        reduzido(rec, 2048).save(ORIG / f"{chave}-recorte-2k.jpg", quality=92, subsampling=0)
        reduzido(rec, 1600).save(REC / f"{chave}.jpg", quality=88, optimize=True, progressive=True)
        fonte["recorte"] = {
            "box_2d": box,
            "rotacao": rot,
            "pixels": px,
            "largura": rec.width,
            "altura": rec.height,
            "arquivo_nativo": f"fontes-reais/originais/{chave}-recorte.jpg",
            "arquivo_entrada": f"fontes-reais/originais/{chave}-recorte-2k.jpg",
            "arquivo_web": f"recortes/{chave}.jpg",
        }
        feitos.append((chave, rec))
        print(f"{chave}: recorte {rec.width}x{rec.height} de {w}x{h}")
    MANIF.write_text(json.dumps(manif, ensure_ascii=False, indent=1), encoding="utf-8")

    if args.folha and feitos:
        cel, cols = 300, 6
        linhas = (len(feitos) + cols - 1) // cols
        folha = Image.new("RGB", (cols * cel, linhas * (cel + 22)), "white")
        d = ImageDraw.Draw(folha)
        try:
            fonte_txt = ImageFont.truetype("arialbd.ttf", 16)
        except OSError:
            fonte_txt = ImageFont.load_default()
        for i, (chave, rec) in enumerate(feitos):
            t = reduzido(rec, cel - 6)
            x, y = (i % cols) * cel, (i // cols) * (cel + 22)
            folha.paste(t, (x + (cel - t.width) // 2, y + 22 + (cel - 6 - t.height) // 2))
            d.text((x + 4, y + 2), f"{chave} ({rec.width}x{rec.height})", fill="black", font=fonte_txt)
        folha.save(args.folha, quality=85)
        print("folha:", args.folha)


if __name__ == "__main__":
    main()
