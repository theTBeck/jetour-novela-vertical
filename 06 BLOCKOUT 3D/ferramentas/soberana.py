"""A Soberana na maquete: a escultura 3D do Mestre (escultura.py faz a versao leve), parada, sem esqueleto e sem animacao.   import soberana; soberana.RAIZ = ...; soberana.poe()

A altura vale ate a crista da cabeca do meio, como na decisao de 120 m; as asas abertas passam disso.
A mesma malha aparece em quatro pontos do caminho que o Mestre marcou, para ler o percurso:
DRG_SOBERANA_1 nasce (colecao DRG, aparece no ANTES e no DEPOIS); _2 meio da avenida, _3 saida da avenida e _4 torre (colecao DRG_POSICOES, so no DEPOIS).
"""
import bpy, math
import numpy as np

RAIZ = ''
CAMINHO = [(-898.5, 1377.3), (-877, 1358), (-302, 326), (-288, 55), (-31, 60)]
TORRE = (0, 0)
POSICOES = {1: ('nasce', CAMINHO[0], CAMINHO[1]), 2: ('meio da avenida', (-589.5, 842), CAMINHO[2]), 3: ('saida da avenida', (-295, 190), CAMINHO[3]), 4: ('torre', CAMINHO[4], TORRE)}


def malha(altura=120):
    """traz a versao leve, vira a frente para +Y, poe a origem no chao, entre as patas, e acerta a altura em metros"""
    with bpy.data.libraries.load(f'{RAIZ}/modelos/soberana-maquete.blend', link=False) as (de, para): para.meshes = ['DRG_ESCULTURA']
    me = para.meshes[0]; n = len(me.vertices); v = np.empty(n * 3, 'f'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v[:, :2] *= -1; v[:, 2] -= v[:, 2].min()
    pata = v[(v[:, 2] < .03) & (v[:, 1] > 0)]; v[:, 1] -= (pata[:, 1].min() + pata[:, 1].max()) / 2; meio = (pata[:, 0].min() + pata[:, 0].max()) / 2; v[:, 0] -= meio; frente = v[:, 1].max()
    crista = float(v[(abs(v[:, 0]) < .07) & (v[:, 1] > frente * .45)][:, 2].max()); v *= altura / crista; me.vertices.foreach_set('co', v.ravel()); me.update(); me.name = 'DRG_SOBERANA'; me['altura'] = altura
    for m in me.materials: m.name = 'DRG_SOBERANA_COR'; m.diffuse_color = (.09, .07, .065, 1); m.roughness = .7
    return me


def poe(altura=120):
    s = bpy.context.scene
    for o in [o for o in bpy.data.objects if o.name.startswith('DRG_')]:
        me = o.data; bpy.data.objects.remove(o)
        if me and not me.users: bpy.data.meshes.remove(me)
    me = malha(altura)
    for nome in ('DRG', 'DRG_POSICOES'):
        c = bpy.data.collections.get(nome) or bpy.data.collections.new(nome)
        if nome not in s.collection.children: s.collection.children.link(c)
    for k, (nome, p, alvo) in POSICOES.items():
        o = bpy.data.objects.new(f'DRG_SOBERANA_{k}', me); bpy.data.collections['DRG' if k == 1 else 'DRG_POSICOES'].objects.link(o); o.location = (*p, 0); o.rotation_euler = (0, 0, math.atan2(-(alvo[0] - p[0]), alvo[1] - p[1])); o['lugar'] = nome
    return me
