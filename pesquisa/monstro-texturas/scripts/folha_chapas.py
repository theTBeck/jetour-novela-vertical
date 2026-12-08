"""Folha de conferência das chapas brutas: a mais nova de cada chapas/_bruto/<ID>/.
Uso: python -I folha_chapas.py saida.jpg [C01 C02 ...]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
BRUTO = BASE.parent.parent / "PERSONAGENS" / "O MONSTRO" / "texturas" / "chapas" / "_bruto"
saida, ids = sys.argv[1], sys.argv[2:] or sorted(p.name for p in BRUTO.iterdir() if p.is_dir())
fnt = ImageFont.truetype("arialbd.ttf", 18)
cel, cols = 420, 4
itens = []
for i in ids:
    arqs = sorted((BRUTO / i).glob("*.*"), key=lambda f: f.stat().st_mtime)
    if arqs:
        itens.append((i, arqs[-1]))
linhas = (len(itens) + cols - 1) // cols
folha = Image.new("RGB", (cols * cel, linhas * (cel + 24)), "white")
d = ImageDraw.Draw(folha)
for k, (i, f) in enumerate(itens):
    im = Image.open(f).convert("RGB")
    tam = im.size
    im.thumbnail((cel - 8, cel - 8))
    x, y = (k % cols) * cel, (k // cols) * (cel + 24)
    folha.paste(im, (x + 4, y + 24))
    d.text((x + 4, y + 2), f"{i}  {tam[0]}x{tam[1]}", fill="black", font=fnt)
folha.save(saida, quality=85)
print(len(itens), "chapas")
