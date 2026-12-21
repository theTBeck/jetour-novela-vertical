"""Acrescenta a area amarela nova do Earth e baixa a Soberana para 120 m.

Nao apaga marcas anteriores. Nao grava o .blend.
"""
import json
import math
import os
import re

import bpy

if 'RAIZ' not in globals():
    RAIZ = r'C:\TheMASTERBeck\TheAgency Studio Photon\clients\jetour\Novela Vertical JETOUR\06 BLOCKOUT 3D'

TORRE = (-23.5875247, -46.6796441)
ALTURA = 120.0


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
    texto = open(os.path.join(RAIZ, 'dados', 'earth', nome), encoding='utf-8-sig').read()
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


def contorno(nome, pts, col, mat):
    if nome in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects[nome], do_unlink=True)
    cu = bpy.data.curves.new(nome, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = 4.0
    cu.bevel_resolution = 2
    sp = cu.splines.new('POLY')
    fechado = pts + [pts[0]]
    sp.points.add(len(fechado) - 1)
    for i, (x, y) in enumerate(fechado):
        sp.points[i].co = (x, y, 1.4, 1)
    cu.materials.append(mat)
    o = bpy.data.objects.new(nome, cu)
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


def aplica():
    col = colecao('MARCA')
    vermelho = material('PROVA_SOBERANA_BLOCO', (0.86, 0.04, 0.04, 1))
    amarelo = material('PROVA_DESTROI', (0.95, 0.78, 0.08, 1))

    antigo = bpy.data.objects.get('MARCA_SOBERANA')
    if antigo is None:
        raise SystemExit('MARCA_SOBERANA ausente')
    loc = tuple(antigo.location)
    rot = antigo.rotation_euler.z
    sx, sy = antigo.dimensions.x, antigo.dimensions.y
    caixa('MARCA_SOBERANA', sx, sy, ALTURA, col, (loc[0], loc[1], 0), rot, vermelho)

    zona = le_kml('earth-area-destruicao.kml')
    contorno('MARCA_DESTROI_AREA_NOVA', zona, col, amarelo)

    predios = json.load(open(os.path.join(RAIZ, 'dados', 'cidade', 'predios.json'), encoding='utf-8'))
    novos = 0
    mantidos = 0
    for b in predios:
        nome = f'MARCA_DESTROI_PREDIO_{b["id"]:04d}'
        if nome in bpy.data.objects:
            mantidos += 1
            continue
        if dentro(centro(b['poligono']), zona):
            z = float(b['altura'])
            prisma(nome, b['poligono'], z + 0.15, z + 0.7, col, amarelo)
            novos += 1

    bloco = bpy.data.objects['MARCA_SOBERANA']
    print('BLOCO', tuple(round(v, 2) for v in bloco.location), tuple(round(v, 2) for v in bloco.dimensions), 'rot', round(bloco.rotation_euler.z, 3))
    print('AREA_NOVA', len(zona), 'PREDIOS_MANTIDOS', mantidos, 'PREDIOS_NOVOS', novos)
    print('ANTIGOS', all(n in bpy.data.objects for n in (
        'MARCA_SOBERANA_AREA', 'MARCA_CAMINHO_LINHA', 'MARCA_DESTROI_01', 'MARCA_DESTROI_02', 'MARCA_DESTROI_03', 'MARCA_DESTROI_04')))
    return True


if __name__ == '__main__' or 'RAIZ' in globals():
    aplica()
