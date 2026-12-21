"""Ultimo andar da Infinity Tower: heliponto e marca do elevador. O interior e de interiores.py.

Roda no Blender ja aberto, depois de torre(). Nao grava o .blend.
"""
import bpy, json, math, os
from mathutils import Vector

if 'RAIZ' not in globals():
    RAIZ = r'C:\TheMASTERBeck\TheAgency Studio Photon\clients\jetour\Novela Vertical JETOUR\06 BLOCKOUT 3D'

EIXO = math.radians(334)
UX, UY = math.sin(EIXO), math.cos(EIXO)
NX, NY = math.cos(EIXO), -math.sin(EIXO)
ROT_LONGO = math.atan2(UY, UX)
POCO = (7.4, 43.6)
Z0, Z1 = 152.0, 160.0
H = Z1 - Z0


def material(nome, cor, vidro=False):
    m = bpy.data.materials.get(nome) or bpy.data.materials.new(nome)
    m.diffuse_color = cor
    no = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m.node_tree else None
    if no:
        no.inputs['Base Color'].default_value = cor
        no.inputs['Roughness'].default_value = .18 if vidro else .7
        if 'Alpha' in no.inputs: no.inputs['Alpha'].default_value = cor[3]
    if vidro: m.blend_method = 'BLEND'
    return m


def colecao(nome):
    c = bpy.data.collections.get(nome) or bpy.data.collections.new(nome)
    pai = bpy.context.scene.collection
    if c.name not in [x.name for x in pai.children]: pai.children.link(c)
    return c


def malha_caixa(nome, sx, sy, sz):
    me = bpy.data.meshes.get(nome)
    if me: return me
    hx, hy = sx / 2, sy / 2
    v = [(-hx, -hy, 0), (hx, -hy, 0), (hx, hy, 0), (-hx, hy, 0), (-hx, -hy, sz), (hx, -hy, sz), (hx, hy, sz), (-hx, hy, sz)]
    f = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f); me.update(); me.use_fake_user = True
    return me


def objeto(nome, me, col, loc, rot, mat):
    if nome in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[nome], do_unlink=True)
    o = bpy.data.objects.new(nome, me); o.location = loc; o.rotation_euler = (0, 0, rot)
    if mat.name not in [m.name for m in me.materials]: me.materials.append(mat)
    o.color = mat.diffuse_color; col.objects.link(o); return o


def prisma(nome, poly, z0, z1, col, mat):
    if nome in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[nome], do_unlink=True)
    p = [tuple(q) for q in poly]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0: p.reverse()
    n = len(p); v = [(x, y, z0) for x, y in p] + [(x, y, z1) for x, y in p]
    f = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    f += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f); me.materials.append(mat); me.update()
    o = bpy.data.objects.new(nome, me); o.color = mat.diffuse_color; col.objects.link(o); return o


def pinta(obj, mat):
    if not obj or obj.type != 'MESH': return
    obj.data.materials.clear(); obj.data.materials.append(mat); obj.color = mat.diffuse_color


def limpa_prefixo(prefixos):
    for o in [o for o in bpy.data.objects if any(o.name.startswith(p) for p in prefixos)]:
        bpy.data.objects.remove(o, do_unlink=True)


def presidencia():
    poly = next(b['poligono'] for b in json.load(open(os.path.join(RAIZ, 'dados', 'cidade', 'predios.json'), encoding='utf-8')) if b['id'] == 444)
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    col_m = colecao('MARCA'); col_t = colecao('PRD_INF')
    laranja = material('PROVA_LARANJA', (1.0, .38, .05, 1)); heli = material('PROVA_HELIPONTO', (.18, .42, .72, 1))
    branco_h = material('PROVA_H', (.95, .95, .95, 1))

    limpa_prefixo(('PRD_INF_JARDIM', 'PRD_INF_RIO', 'PRD_INF_CARPA_', 'PRD_INF_FRUTA_', 'PRD_INF_DESCANSO', 'PRD_INF_HELIPONTO', 'PRD_INF_H_', 'MARCA_ELEVADOR'))      # so o que e deste script: INT_CAFE e INT_BAR sao da avenida; as outras MARCA_ sao do Mestre

    # teto limpo + heliponto no sul da cobertura, longe do poco
    hx, hy, lado = cx + 2.0, cy - 10.0, 16.0
    prisma('PRD_INF_HELIPONTO', [(hx - lado / 2, hy - lado / 2), (hx + lado / 2, hy - lado / 2), (hx + lado / 2, hy + lado / 2), (hx - lado / 2, hy + lado / 2)], 160.0, 160.12, col_t, heli)
    objeto('PRD_INF_H_ESQ', malha_caixa('PRD_INF_H_BARRA', .45, 4.2, .04), col_t, (hx - 1.1, hy, 160.12), 0, branco_h)
    objeto('PRD_INF_H_DIR', malha_caixa('PRD_INF_H_BARRA', .45, 4.2, .04), col_t, (hx + 1.1, hy, 160.12), 0, branco_h)
    objeto('PRD_INF_H_MEIO', malha_caixa('PRD_INF_H_MEIO', 2.6, .45, .04), col_t, (hx, hy, 160.12), 0, branco_h)

    # o interior do ultimo andar agora e de interiores.py (R07)

    # elevador em laranja: poco, cabine e seta de subida na ponta norte
    for o in bpy.data.objects:
        if o.name.startswith('PRD_INF_POCO_') or o.name == 'PRD_INF_CABINE': pinta(o, laranja)
    prisma('MARCA_ELEVADOR_POCO', [(POCO[0] - 2.3, POCO[1] - 2.3), (POCO[0] + 2.3, POCO[1] - 2.3), (POCO[0] + 2.3, POCO[1] + 2.3), (POCO[0] - 2.3, POCO[1] + 2.3)], 0, .08, col_m, laranja)
    objeto('MARCA_ELEVADOR_CABINE', malha_caixa('MARCA_CABINE', 3.2, 3.2, 3.2), col_m, (POCO[0], POCO[1], 152.2), ROT_LONGO, laranja)
    objeto('MARCA_ELEVADOR_SETA', malha_caixa('MARCA_SETA', .35, .35, 18), col_m, (POCO[0] + 3.4, POCO[1], 0.2), 0, laranja)
    objeto('MARCA_ELEVADOR_TOPO', malha_caixa('MARCA_TOPO', 1.2, 1.2, .4), col_m, (POCO[0] + 3.4, POCO[1], 18.2), 0, laranja)

    # A Soberana e o caminho dela sao marcas do Mestre no Google Earth: marca_soberana_earth.py e marca_area_nova.py

    print('PRESIDENCIA', len([o for o in bpy.data.objects if o.name.startswith(('INT_', 'MARCA_', 'PRD_INF_HELIPONTO', 'PRD_INF_H_'))]), 'pecas')
    print('JARDIM_RESTO', [o.name for o in bpy.data.objects if any(s in o.name for s in ('JARDIM', 'PRD_INF_RIO', 'CARPA', 'FRUTA', 'DESCANSO'))])
    return True


if __name__ == '__main__':
    presidencia()
