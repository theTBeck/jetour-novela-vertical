"""Ultimo andar da Infinity Tower: presidencia, heliponto, marcas do elevador e da Soberana.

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
    col_i = colecao('INT_PRESIDENCIA'); col_m = colecao('MARCA'); col_t = colecao('PRD_INF')
    mad = material('PROVA_MADEIRA', (.42, .28, .16, 1)); piso = material('PROVA_PISO', (.62, .58, .52, 1))
    branco = material('PROVA_GESSO', (.86, .86, .84, 1)); sofa = material('PROVA_SOFA', (.55, .56, .58, 1))
    verde = material('PROVA_PLANTA', (.22, .42, .24, 1)); mesa = material('PROVA_MESA', (.5, .5, .48, 1))
    laranja = material('PROVA_LARANJA', (1.0, .38, .05, 1)); heli = material('PROVA_HELIPONTO', (.18, .42, .72, 1))
    branco_h = material('PROVA_H', (.95, .95, .95, 1)); sob = material('PROVA_SOBERANA', (.12, .1, .1, 1))
    caminho = material('PROVA_CAMINHO', (.55, .08, .08, 1))

    limpa_prefixo(('PRD_INF_JARDIM', 'PRD_INF_RIO', 'PRD_INF_CARPA_', 'PRD_INF_FRUTA_', 'PRD_INF_DESCANSO', 'PRD_INF_HELIPONTO', 'PRD_INF_H_', 'INT_', 'MARCA_'))

    # teto limpo + heliponto no sul da cobertura, longe do poco
    hx, hy, lado = cx + 2.0, cy - 10.0, 16.0
    prisma('PRD_INF_HELIPONTO', [(hx - lado / 2, hy - lado / 2), (hx + lado / 2, hy - lado / 2), (hx + lado / 2, hy + lado / 2), (hx - lado / 2, hy + lado / 2)], 160.0, 160.12, col_t, heli)
    objeto('PRD_INF_H_ESQ', malha_caixa('PRD_INF_H_BARRA', .45, 4.2, .04), col_t, (hx - 1.1, hy, 160.12), 0, branco_h)
    objeto('PRD_INF_H_DIR', malha_caixa('PRD_INF_H_BARRA', .45, 4.2, .04), col_t, (hx + 1.1, hy, 160.12), 0, branco_h)
    objeto('PRD_INF_H_MEIO', malha_caixa('PRD_INF_H_MEIO', 2.6, .45, .04), col_t, (hx, hy, 160.12), 0, branco_h)

    # piso interno do ultimo andar, pe-direito 8 m
    prisma('INT_PISO_33', poly, Z0, Z0 + .04, col_i, piso)

    # corredor da cena 02: madeira, janelas enormes, lado leste, 36 x 3 m, no eixo longo do predio
    objeto('INT_CORREDOR', malha_caixa('INT_CORREDOR_MALHA', 36, 3, .06), col_i, (cx + NX * 10, cy + NY * 10, Z0 + .04), ROT_LONGO, mad)
    objeto('INT_CORREDOR_PAREDE', malha_caixa('INT_CORREDOR_PAR', 36, .12, H - .2), col_i, (cx + NX * 8.4, cy + NY * 8.4, Z0 + .04), ROT_LONGO, mad)
    for i, t in enumerate((-14, -7, 0, 7, 14), 1):
        objeto(f'INT_CORREDOR_PAINEL_{i:02d}', malha_caixa('INT_PAINEL_MAD', 5.6, .08, 3.0), col_i, (cx + UX * t + NX * 8.5, cy + UY * t + NY * 8.5, Z0 + .04), ROT_LONGO, mad)

    # antessala na ponta sul, mesa da secretaria
    objeto('INT_ANTESSALA', malha_caixa('INT_ANTESSALA_MALHA', 8, 6, .05), col_i, (cx - UX * 16, cy - UY * 16, Z0 + .04), EIXO, mad)
    objeto('INT_ANTESSALA_MESA', malha_caixa('INT_MESA_SEC', 2.2, .9, .75), col_i, (cx - UX * 16, cy - UY * 16, Z0 + .04), EIXO, mesa)
    objeto('INT_ANTESSALA_CADEIRA', malha_caixa('INT_CAD_SEC', .55, .55, .9), col_i, (cx - UX * 16 - NX * 1.1, cy - UY * 16 - NY * 1.1, Z0 + .04), EIXO, sofa)

    # presidencia: lado oeste e ponta norte, decoracao Le Truc
    objeto('INT_PRESIDENCIA_MESA', malha_caixa('INT_MESA_PRES', 2.8, 1.2, .76), col_i, (cx - NX * 8, cy - NY * 8, Z0 + .04), EIXO, mesa)
    objeto('INT_PRESIDENCIA_POLTRONA', malha_caixa('INT_POLTRONA', .8, .85, 1.05), col_i, (cx - NX * 8 - UX * 2.2, cy - NY * 8 - UY * 2.2, Z0 + .04), EIXO, sofa)
    # sala curva de vidro, como a da Le Truc
    objeto('INT_LETRUC_SALA', malha_caixa('INT_SALA_VIDRO', 5.5, 4.2, 3.2), col_i, (cx - NX * 12 + UX * 6, cy - NY * 12 + UY * 6, Z0 + .04), EIXO, material('PROVA_VIDRO_INT', (.55, .7, .78, .28), True))
    objeto('INT_LETRUC_MESA', malha_caixa('INT_MESA_REUN', 2.4, 1.1, .74), col_i, (cx - NX * 12 + UX * 6, cy - NY * 12 + UY * 6, Z0 + .04), EIXO, branco)
    # estar: sofa e poltronas cinza, tapete, plantas
    objeto('INT_LETRUC_TAPETE', malha_caixa('INT_TAPETE', 7.5, 5.2, .03), col_i, (cx - NX * 6 - UX * 8, cy - NY * 6 - UY * 8, Z0 + .04), EIXO, material('PROVA_TAPETE', (.72, .7, .66, 1)))
    objeto('INT_LETRUC_SOFA', malha_caixa('INT_SOFA', 3.2, 1.05, .78), col_i, (cx - NX * 6 - UX * 8, cy - NY * 6 - UY * 8, Z0 + .07), EIXO, sofa)
    for i, d in enumerate(((-1.6, 1.8), (1.6, 1.8), (0, -1.9)), 1):
        objeto(f'INT_LETRUC_POLTRONA_{i:02d}', malha_caixa('INT_POLT_LETRUC', .95, .9, .82), col_i, (cx - NX * 6 - UX * 8 + UX * d[0] + NX * d[1], cy - NY * 6 - UY * 8 + UY * d[0] + NY * d[1], Z0 + .07), EIXO, sofa)
    for i, d in enumerate(((-10, 4), (-4, 10), (6, -8), (11, 2)), 1):
        objeto(f'INT_LETRUC_VASO_{i:02d}', malha_caixa('INT_VASO', .45, .45, .5), col_i, (cx + d[0], cy + d[1], Z0 + .04), 0, branco)
        objeto(f'INT_LETRUC_PLANTA_{i:02d}', malha_caixa('INT_PLANTA', 1.1, 1.1, 1.6), col_i, (cx + d[0], cy + d[1], Z0 + .54), 0, verde)
    # arcos / volumes brancos do teto, pe-direito alto
    objeto('INT_FORRO_CURVO', malha_caixa('INT_FORRO', 14, 3.2, .25), col_i, (cx, cy, Z1 - .45), EIXO, branco)

    # elevador em laranja: poco, cabine e seta de subida na ponta norte
    for o in bpy.data.objects:
        if o.name.startswith('PRD_INF_POCO_') or o.name == 'PRD_INF_CABINE': pinta(o, laranja)
    prisma('MARCA_ELEVADOR_POCO', [(POCO[0] - 2.3, POCO[1] - 2.3), (POCO[0] + 2.3, POCO[1] - 2.3), (POCO[0] + 2.3, POCO[1] + 2.3), (POCO[0] - 2.3, POCO[1] + 2.3)], 0, .08, col_m, laranja)
    objeto('MARCA_ELEVADOR_CABINE', malha_caixa('MARCA_CABINE', 3.2, 3.2, 3.2), col_m, (POCO[0], POCO[1], 152.2), EIXO, laranja)
    objeto('MARCA_ELEVADOR_SETA', malha_caixa('MARCA_SETA', .35, .35, 18), col_m, (POCO[0] + 3.4, POCO[1], 0.2), 0, laranja)
    objeto('MARCA_ELEVADOR_TOPO', malha_caixa('MARCA_TOPO', 1.2, 1.2, .4), col_m, (POCO[0] + 3.4, POCO[1], 18.2), 0, laranja)

    # Soberana vem do norte, pela Faria Lima
    norte = (-872.0, 1490.0)
    objeto('MARCA_SOBERANA', malha_caixa('MARCA_SOB_CORPO', 18, 28, 40), col_m, (norte[0], norte[1], 0), math.radians(20), sob)
    for i, (x, y) in enumerate(((-872, 1400), (-780, 1200), (-680, 1000), (-560, 800), (-450, 600), (-360, 400), (-300, 200), (-260, 40), (-180, 20), (-42, 42)), 1):
        objeto(f'MARCA_CAMINHO_{i:02d}', malha_caixa('MARCA_PASSO', 6, 6, 1.2), col_m, (x, y, 0), 0, caminho)
    objeto('MARCA_SOBERANA_CHEGADA', malha_caixa('MARCA_CHEGA', 10, 10, 2), col_m, (-42, 42, 0), 0, sob)

    print('PRESIDENCIA', len([o for o in bpy.data.objects if o.name.startswith(('INT_', 'MARCA_', 'PRD_INF_HELIPONTO', 'PRD_INF_H_'))]), 'pecas')
    print('JARDIM_RESTO', [o.name for o in bpy.data.objects if any(s in o.name for s in ('JARDIM', 'PRD_INF_RIO', 'CARPA', 'FRUTA', 'DESCANSO'))])
    return True


if __name__ == '__main__' or 'RAIZ' in globals():
    presidencia()
