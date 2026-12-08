"""Desenha grade 0-1000 (passo 100) sobre versões de trabalho, para escolher caixas à mão.
Uso: python -I grade.py saida.jpg C04-29 C05-9 ...  (lado de cada painel: 900 px)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
ORIG = BASE.parent.parent / "PERSONAGENS" / "O MONSTRO" / "texturas" / "fontes-reais" / "originais"
saida, chaves = sys.argv[1], sys.argv[2:]
fnt = ImageFont.truetype("arialbd.ttf", 18)
paineis = []
for ch in chaves:
    nome, _, rot = ch.partition("@")
    im = Image.open(ORIG / f"{nome}-3k.jpg").convert("RGB")
    if rot:
        im = im.rotate(float(rot), resample=Image.BICUBIC, expand=True)
    im.thumbnail((900, 900))
    d = ImageDraw.Draw(im)
    for k in range(1, 10):
        x, y = im.width * k / 10, im.height * k / 10
        d.line([(x, 0), (x, im.height)], fill=(255, 0, 0), width=1)
        d.line([(0, y), (im.width, y)], fill=(255, 0, 0), width=1)
        d.text((x + 2, 2), str(k * 100), fill=(255, 255, 0), font=fnt)
        d.text((2, y + 2), str(k * 100), fill=(0, 255, 255), font=fnt)
    d.text((8, im.height - 26), ch, fill=(255, 255, 255), font=fnt)
    paineis.append(im)
W = sum(p.width for p in paineis) + 10 * (len(paineis) - 1)
H = max(p.height for p in paineis)
folha = Image.new("RGB", (W, H), "white")
x = 0
for p in paineis:
    folha.paste(p, (x, 0)); x += p.width + 10
folha.save(saida, quality=85)
