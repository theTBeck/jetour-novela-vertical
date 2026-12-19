"""Recortes da vista de cima, com o contorno dos predios da base em vermelho (R01).   python -I recortes.py <pasta 06 BLOCKOUT 3D>
Grava dados/cidade/recortes/*.jpg. Nos predios altos a foto aparece fora do lugar: vale o contorno, que vem da base.
"""
import json, os, sys
from PIL import Image, ImageDraw

Image.MAX_IMAGE_PIXELS = None; D = sys.argv[1] + '/dados/cidade/'; FOLGA, LADO = 60, 1600
PONTAS = dict(S=((-81, -635), (-240, -60)), N1=((-240, -60), (-389, 364)), N2=((-389, 364), (-547, 787)), N3=((-547, 787), (-790, 1171)), N4=((-790, 1171), (-982, 1500)))
px = lambda x, y: ((x + 1649) * 2, (1650 - y) * 2)
areas = {'lote-da-torre': (-89, -85, 111, 115), 'lote-do-new-century': (-135, -98, -15, 22)}
for t, ((ax, ay), (bx, by)) in PONTAS.items(): areas['faria-lima-' + t] = (min(ax, bx) - FOLGA, min(ay, by) - FOLGA, max(ax, bx) + FOLGA, max(ay, by) + FOLGA)
foto = Image.open(D + 'vista-de-cima.png').convert('RGB'); predios = [b['poligono'] for b in json.load(open(D + 'predios.json', encoding='utf-8'))]; os.makedirs(D + 'recortes', exist_ok=True)
for nome, (x0, y0, x1, y1) in areas.items():
    a, b = px(x0, y1), px(x1, y0); k = LADO / max(b[0] - a[0], b[1] - a[1]); im = foto.crop([round(v) for v in (*a, *b)]); im = im.resize((round((b[0] - a[0]) * k), round((b[1] - a[1]) * k)), Image.LANCZOS); d = ImageDraw.Draw(im); n = 0
    for p in predios:
        if min(q[0] for q in p) < x1 and max(q[0] for q in p) > x0 and min(q[1] for q in p) < y1 and max(q[1] for q in p) > y0: q = [((u - a[0]) * k, (v - a[1]) * k) for u, v in (px(*c) for c in p)]; d.line(q + q[:1], fill=(255, 0, 0), width=3); n += 1
    im.save(f'{D}recortes/{nome}.jpg', quality=90); print(nome, im.size, n, 'predios')
