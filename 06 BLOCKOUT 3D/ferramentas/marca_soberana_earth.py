"""Marcas do Google Earth: bloco vermelho da Soberana, area, destruicao amarela e caminho.

Le os KML em dados/earth. Nao grava o .blend.
Este script apaga as marcas anteriores e as monta de novo. Nao rode de novo:
o Mestre mandou manter as coordenadas anteriores. A altura vigente e 120 m,
aplicada por marca_area_nova.py. O bloco abaixo registra a primeira transferencia,
quando a altura pedida era 160 m. Nasce no meio da Faria Lima, dentro do quadrado vermelho.
"""
import json
import math
import os
import re

import bpy

if 'RAIZ' not in globals():
    RAIZ = r'C:\TheMASTERBeck\TheAgency Studio Photon\clients\jetour\Novela Vertical JETOUR\06 BLOCKOUT 3D'

TORRE = (-23.5875247, -46.6796441)
LARGURA, COMPRIMENTO, ALTURA = 36.0, 56.0, 160.0


def utm(la, lo, lon0=-45):
    a = 6378137
    f = 1 / 298.257223563
    e = f * (2 - f)
    ep = e / (1 - e)
    k0 = .9996
    p = math.radians(la)
    l = math.radians(lo - lon0)
    n = a / math.sqrt(1 - e * math.sin(p) ** 2)
    t = math.tan(p) ** 2
    c = ep * math.cos(p) ** 2
    q = l * math.cos(p)
    m = a * ((1 - e / 4 - 3 * e * e / 64 - 5 * e ** 3 / 256) * p
             - (3 * e / 8 + 3 * e * e / 32 + 45 * e ** 3 / 1024) * math.sin(2 * p)
             + (15 * e * e / 256 + 45 * e ** 3 / 1024) * math.sin(4 * p)
             - (35 * e ** 3 / 3072) * math.sin(6 * p))
    return (k0 * n * (q + (1 - t + c) * q ** 3 / 6 + (5 - 18 * t + t * t + 72 * c - 58 * ep) * q ** 5 / 120) + 500000,
            k0 * (m + n * math.tan(p) * (q * q / 2 + (5 - t + 9 * c + 4 * c * c) * q ** 4 / 24
                                         + (61 - 58 * t + t * t + 600 * c - 330 * ep) * q ** 6 / 720)) + 1e7)


TX, TY = utm(*TORRE)


def local(lon, lat):
    e, n = utm(lat, lon)
    return e - TX, n - TY


def le_kml(nome):
    texto = open(os.path.join(RAIZ, 'dados', 'earth', nome), encoding='utf-8').read()
    bloco = re.search(r'<coordinates>\s*(.*?)\s*</coordinates>', texto, re.S)
    pts = []
    for tok in bloco.group(1).split():
        lon, lat, *_ = tok.split(',')
        pts.append(local(float(lon), float(lat)))
    if len(pts) > 1 and math.hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1]) < 0.05:
        pts = pts[:-1]
    return pts


def material(nome, cor):
    m = bpy.data.materials.get(nome) or bpy.data.materials.new(nome)
    m.diffuse_color = cor
    if m.node_tree:
        no = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if no:
            no.inputs['Base Color'].default_value = cor
            no.inputs['Roughness'].default_value = .55
    return m


def colecao(nome):
    c = bpy.data.collections.get(nome) or bpy.data.collections.new(nome)
    pai = bpy.context.scene.collection
    if c.name not in [x.name for x in pai.children]:
        pai.children.link(c)
    return c


def apaga(prefixos):
    for o in [o for o in bpy.data.objects if any(o.name.startswith(p) for p in prefixos)]:
        bpy.data.objects.remove(o, do_unlink=True)


def prisma(nome, poly, z0, z1, col, mat):
    if nome in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects[nome], do_unlink=True)
    p = [tuple(q) for q in poly]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0:
        p.reverse()
    n = len(p)
    v = [(x, y, z0) for x, y in p] + [(x, y, z1) for x, y in p]
    f = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    f += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new(nome)
    me.from_pydata(v, [], f)
    me.materials.append(mat)
    me.update()
    o = bpy.data.objects.new(nome, me)
    o.color = mat.diffuse_color
    col.objects.link(o)
    return o


def caixa(nome, sx, sy, sz, col, loc, rot, mat):
    if nome in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects[nome], do_unlink=True)
    hx, hy = sx / 2, sy / 2
    v = [(-hx, -hy, 0), (hx, -hy, 0), (hx, hy, 0), (-hx, hy, 0),
         (-hx, -hy, sz), (hx, -hy, sz), (hx, hy, sz), (-hx, hy, sz)]
    f = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    me = bpy.data.meshes.new(nome)
    me.from_pydata(v, [], f)
    me.materials.append(mat)
    me.update()
    o = bpy.data.objects.new(nome, me)
    o.location = loc
    o.rotation_euler = (0, 0, rot)
    o.color = mat.diffuse_color
    col.objects.link(o)
    return o


def dentro(p, poly):
    x, y = p
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-15) + xi):
            c = not c
        j = i
    return c


def centro(poly):
    return (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))


def projeta(p, a, b):
    ax, ay = a
    bx, by = b
    px, py = p
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0 if L2 == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L2))
    q = (ax + t * dx, ay + t * dy)
    return math.hypot(px - q[0], py - q[1]), q, (dx, dy)


def meio_da_faria_lima(alvo):
    ruas = json.load(open(os.path.join(RAIZ, 'dados', 'cidade', 'ruas.json'), encoding='utf-8'))
    melhor = None
    for r in ruas:
        if r.get('nome') != 'Avenida Brigadeiro Faria Lima':
            continue
        linha = r['linha']
        for i in range(len(linha) - 1):
            d, q, dire = projeta(alvo, linha[i], linha[i + 1])
            if melhor is None or d < melhor[0]:
                melhor = (d, q, dire)
    return melhor


def linha_caminho(nome, pts, col, mat):
    if nome in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects[nome], do_unlink=True)
    cu = bpy.data.curves.new(nome, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = 3.4
    cu.bevel_resolution = 2
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    for i, (x, y) in enumerate(pts):
        sp.points[i].co = (x, y, 2.2, 1)
    cu.materials.append(mat)
    o = bpy.data.objects.new(nome, cu)
    o.color = mat.diffuse_color
    col.objects.link(o)
    return o


def marca():
    col = colecao('MARCA')
    vermelho = material('PROVA_SOBERANA_BLOCO', (0.86, 0.04, 0.04, 1))
    area = material('PROVA_SOBERANA_AREA', (0.78, 0.05, 0.05, 1))
    amarelo = material('PROVA_DESTROI', (0.95, 0.78, 0.08, 1))
    caminho_mat = material('PROVA_CAMINHO', (0.72, 0.06, 0.06, 1))

    apaga(('ARGILA_SOB', 'MARCA_SOBERANA', 'MARCA_CAMINHO', 'MARCA_DESTROI'))

    zona = le_kml('earth-soberana.kml')
    amarelos = [le_kml(f'earth-ret{i}.kml') for i in range(1, 5)]
    caminho = le_kml('earth-caminho.kml')
    alvo = centro(zona)
    dist, nasc, dire = meio_da_faria_lima(alvo)
    rot = math.atan2(-dire[0], dire[1])

    caixa('MARCA_SOBERANA', LARGURA, COMPRIMENTO, ALTURA, col, (nasc[0], nasc[1], 0), rot, vermelho)
    prisma('MARCA_SOBERANA_AREA', zona, 0.05, 0.45, col, area)
    for i, poly in enumerate(amarelos, 1):
        prisma(f'MARCA_DESTROI_{i:02d}', poly, 0.08, 0.55, col, amarelo)

    predios = json.load(open(os.path.join(RAIZ, 'dados', 'cidade', 'predios.json'), encoding='utf-8'))
    n_pred = 0
    for b in predios:
        c = centro(b['poligono'])
        if any(dentro(c, poly) for poly in amarelos):
            n_pred += 1
            z = float(b['altura'])
            prisma(f'MARCA_DESTROI_PREDIO_{b["id"]:04d}', b['poligono'], z + 0.15, z + 0.7, col, amarelo)

    linha_caminho('MARCA_CAMINHO_LINHA', caminho, col, caminho_mat)
    for i, (x, y) in enumerate(caminho, 1):
        caixa(f'MARCA_CAMINHO_PONTO_{i:02d}', 10, 10, 10, col, (x, y, 0), 0, caminho_mat)

    print('NASC', round(nasc[0], 2), round(nasc[1], 2), 'dist_eixo', round(dist, 2), 'rot', round(math.degrees(rot), 2))
    print('BLOCO', LARGURA, COMPRIMENTO, ALTURA)
    print('AREA', len(zona), 'AMARELOS', [len(p) for p in amarelos], 'PREDIOS', n_pred, 'CAMINHO', len(caminho))
    print('CLAY', [o.name for o in bpy.data.objects if o.name.startswith('ARGILA_SOB')])
    return True


if __name__ == '__main__' or 'RAIZ' in globals():
    marca()
