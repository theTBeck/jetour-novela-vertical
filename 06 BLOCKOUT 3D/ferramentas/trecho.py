"""Recorta da cidade o trecho que o Mestre marcou em vermelho na v019 e deixa cada predio como peca propria.

recorta()   no arquivo aberto (uma copia da cidade): fica so com os predios que encostam na area, inteiros, e com o chao debaixo deles. A forma nao muda.
confere(R)  compara com as medidas tiradas antes do recorte
momento(n)  depois do recorte, deixa no arquivo so um momento: 'ANTES' (tudo de pe) ou 'DEPOIS' (destruido); confere_antes() mede o primeiro
A area vem de dados/marcacoes/area-atlas-mestre-v019.json
"""
import bpy, bmesh, json, math, random, re
import numpy as np
from mathutils import Vector
from mathutils.geometry import convex_hull_2d
import avenida, mapa_depois as D

RAIZ = ''
JUNTOS = ('ESMAGADO', 'PISOTEADO', 'SEM_VIDRO', 'DANIFICADO', 'INTACTO')
LISOS = re.compile(r'RUA_|MARCA_CAMINHO_LINHA')


def area(): return [tuple(p) for p in json.load(open(f'{RAIZ}/dados/marcacoes/area-atlas-mestre-v019.json'))['area']]


def escolhidos():
    """predios com pelo menos 5% da planta dentro da area"""
    Q = area(); out = {}
    for b in avenida.le('predios'):
        p = q = [tuple(x) for x in b['poligono']]
        for a, c in zip(Q, Q[1:] + Q[:1]): n = (-(c[1] - a[1]), c[0] - a[0]); q = D.corta(q, n, a[0] * n[0] + a[1] * n[1]) if len(q) > 2 else []
        if D._area(q) > .05 * D._area(p): out[b['id']] = b
    return out


def chao(E, folga=12):
    """contorno convexo da area e dos predios escolhidos, com folga"""
    p = area() + [tuple(q) for b in E.values() for q in b['poligono']]; h = [p[i] for i in convex_hull_2d([Vector(q) for q in p])]; c = D.centro(h)
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(h, h[1:] + h[:1])) < 0: h.reverse()
    return [(x + (x - c[0]) / math.dist((x, y), c) * folga, y + (y - c[1]) / math.dist((x, y), c) * folga) for x, y in h]


def pontos(o): n = len(o.data.vertices); v = np.empty(n * 3); o.data.vertices.foreach_get('co', v); M = np.array(o.matrix_basis); return v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]


def apara(o, H):
    """corta peca lisa de rua pela beira do trecho"""
    b = bmesh.new(); b.from_mesh(o.data); I = o.matrix_basis.inverted()
    for p, q in zip(H, H[1:] + H[:1]):
        n = Vector((q[1] - p[1], -(q[0] - p[0]), 0)); bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=I @ Vector((*p, 0)), plane_no=(I.to_3x3() @ n).normalized(), clear_outer=True)
    o.data = o.data.copy(); b.to_mesh(o.data); b.free(); return len(o.data.vertices)


def solta(o, fica):
    """apaga as ilhas (blocos soltos) cujo centro nao passa no teste"""
    b = bmesh.new(); b.from_mesh(o.data); visto, fora = set(), []
    for v in b.verts:
        if v in visto: continue
        ilha, fila = [v], [v]; visto.add(v)
        while fila:
            for e in fila.pop().link_edges:
                for w in e.verts:
                    if w not in visto: visto.add(w); ilha.append(w); fila.append(w)
        x, y = sum(w.co.x for w in ilha) / len(ilha) + o.location.x, sum(w.co.y for w in ilha) / len(ilha) + o.location.y
        if not fica(x, y): fora += ilha
    bmesh.ops.delete(b, geom=fora, context='VERTS'); o.data = o.data.copy(); b.to_mesh(o.data); b.free(); o.data.shade_flat(); return len(o.data.vertices)


def recorta():
    avenida.RAIZ = D.RAIZ = RAIZ; E, C = escolhidos(), D.classes(); H = chao(E); O = bpy.data.objects; col = bpy.data.collections['DEPOIS']; linha = O['MARCA_CAMINHO_LINHA']; dg = bpy.context.evaluated_depsgraph_get(); dentro = lambda x, y: avenida.dentro(x, y, H)
    R = dict(predios=len(E), chao=H, juntos={k: {tuple(v) for v in np.round(pontos(O['DEP_' + k]), 2).tolist()} for k in JUNTOS}, iguais={})
    me = bpy.data.meshes.new_from_object(linha.evaluated_get(dg)); me.transform(linha.matrix_basis); cols = list(linha.users_collection); bpy.data.objects.remove(linha); linha = O.new('MARCA_CAMINHO_LINHA', me); [c.objects.link(linha) for c in cols]
    for o in list(O):
        nome, c0 = o.name, o.users_collection[0].name if o.users_collection else ''; ident = re.search(r'_(\d{4})(?:_|$)', nome) if nome.startswith(('CID_', 'DEP_')) else None; vazio = o.type != 'MESH' or not len(o.data.vertices)
        if vazio or c0 in ('CID_HORIZONTE', 'DRG') or nome.startswith('GUIA_') or nome[4:] in JUNTOS: fica = False
        elif LISOS.match(nome): fica = apara(o, H) > 0
        elif nome in ('DEP_RUA', 'DEP_PISADAS'): fica = solta(o, dentro) > 0
        elif c0 == 'CID_LONGE': fica = True          # separa_longe() escolhe depois, comparando com o bloco inteiro
        elif c0 in ('PRD_INF', 'INT_TORRE') or nome.startswith(('DEP_TORRE', 'DEP_VIZINHO')): fica = True
        elif c0 == 'MARCA': fica = False
        elif ident: fica = int(ident[1]) in E
        else: v = pontos(o); fica = dentro(*((v.min(0) + v.max(0)) / 2)[:2])
        if not fica: bpy.data.objects.remove(o)
        elif not LISOS.match(nome) and nome not in ('DEP_RUA', 'DEP_PISADAS') and c0 != 'CID_LONGE': R['iguais'][nome] = 1
    for i, b in E.items():          # os que estavam fundidos num bloco so voltam um a um, pela mesma receita do mapa
        c, p, h, r = C[i], [tuple(q) for q in b['poligono']], b['altura'], random.Random(i)
        if c in JUNTOS:
            m = D.Malha()
            if c == 'PISOTEADO': D.pisoteia(m, p, h, r)
            elif c == 'ESMAGADO': D.monte(m, p, 2.2, 7, r, cor='DEP_ESMAGADO', folga=2)
            else: m.prisma(p, 0, h, 'DEP_' + c)
            m.objeto(f'DEP_{c}_{i:04d}', col)
    for i, b in E.items():
        for o in col.objects:
            if o.name.endswith(f'_{i:04d}'): o['bloco'], o['altura'], o['classe'] = i, b['altura'], C[i]
    for g in list(bpy.data.annotations): bpy.data.annotations.remove(g)
    for c in list(bpy.data.collections):
        if not c.all_objects: bpy.data.collections.remove(c)
    bpy.data.orphans_purge(do_recursive=True); return R


def confere(R):
    """(o que, valor, minimo, maximo)"""
    E, C, O = escolhidos(), D.classes(), bpy.data.objects; dep = [o for o in O if o.name.startswith('DEP_')]; solto = 0
    for o in dep:
        k = o.get('classe')
        if k in JUNTOS: solto += sum(tuple(v) not in R['juntos'][k] for v in np.round(pontos(o), 2).tolist())
    esperado = sum(C[i] not in ('TORRE', 'VIZINHO') for i in E); H = np.array(R['chao']); ext = lambda o: max(max(0, pontos(o)[:, a].max() - H[:, a].max(), H[:, a].min() - pontos(o)[:, a].min()) for a in (0, 1))
    L = [('predios do trecho', len(E), 40, 900), ('predios no DEPOIS, um por peca', sum('bloco' in o for o in dep if not o.name.startswith(('DEP_TORRE', 'DEP_VIZINHO'))), esperado, esperado), ('pontos que nao existem na v019', solto, 0, 0), ('a torre e o vizinho estao no trecho', int(444 in E and 206 in E), 1, 1), ('partes da torre tombada', sum(o.name.startswith('DEP_TORRE_') for o in dep), 6, 6), ('rua que passa da beira, em m', max(ext(o) for o in O if o.name.startswith('RUA_')), 0, .1), ('Soberana no trecho', sum(o.name.startswith('DRG') for o in O), 0, 0)]
    for n, v, a, b in L: print('  ok' if a <= v <= b else '  XX', n, v)
    return all(a <= v <= b for _, v, a, b in L)


def separa_longe():
    """no ANTES, os predios simples do fundo estavam fundidos por quadra: cada um vira uma peca, CID_<bloco>. Devolve (pecas, pontos que nao existiam)"""
    E = escolhidos(); col = bpy.data.collections['CID_LONGE']; L = list(col.objects); mat = L[0].data.materials[0].name; avenida.CORES.setdefault(mat, tuple(L[0].data.materials[0].diffuse_color)); antes = np.concatenate([pontos(o) for o in L]); ja = {int(m[1]) for o in bpy.data.objects if o not in L and (m := re.match(r'CID_(\d{4})(?:_|$)', o.name)) and not o.name.startswith('GUIA')}; n = novo = 0
    for i, b in E.items():
        if i in ja: continue
        m = D.Malha(); m.prisma([tuple(q) for q in b['poligono']], 0, b['altura'], mat); o = m.objeto(f'CID_{i:04d}', col); n += 1; novo += sum(np.abs(antes - v).max(1).min() > .011 for v in pontos(o))          # mais de 1 cm de diferenca
    for o in L: bpy.data.objects.remove(o)
    print('    do fundo, um por peca', n, '| pontos que nao existiam', novo); return n, int(novo)


def momento(nome):
    s = bpy.context.scene; w = bpy.context.window_manager.windows[0]; w.view_layer = s.view_layers[nome]; s.view_layers[nome].update(); ficam = {o.name for o in s.view_layers[nome].objects if o and not o.hide_render}; ficam.discard('MARCA_CAMINHO_LINHA' if nome == 'ANTES' else '')
    if nome == 'ANTES': R = separa_longe(); s['fundo_novos'] = R[1]; ficam |= {o.name for o in bpy.data.collections['CID_LONGE'].objects}
    for o in list(bpy.data.objects):
        if o.name not in ficam: bpy.data.objects.remove(o)
    for l in list(s.view_layers):
        if l.name != nome: s.view_layers.remove(l)
    if nome == 'ANTES': bpy.data.collections.remove(bpy.data.collections['DEPOIS'])
    for c in list(bpy.data.collections):
        if not c.all_objects: bpy.data.collections.remove(c)
    if nome == 'ANTES':
        for i, b in escolhidos().items():
            for o in bpy.data.objects:
                if re.match(f'CID_{i:04d}(?:_|$)', o.name):
                    o['bloco'], o['altura'] = i, b['altura']
                    if any(q.use_smooth for q in o.data.polygons): o.data.shade_flat()          # quatro predios vinham com sombreado arredondado
    s.name = 'ATLAS_' + nome; bpy.data.orphans_purge(do_recursive=True)


def confere_antes():
    E = escolhidos(); topo = {}
    for o in bpy.data.objects:
        if 'bloco' in o and len(o.data.vertices): topo[o['bloco']] = max(topo.get(o['bloco'], 0), pontos(o)[:, 2].max())
    topo[D.TORRE] = max([pontos(o)[:, 2].max() for o in bpy.data.objects if o.name.startswith('PRD_') and len(o.data.vertices)] or [0]); falta = [i for i in E if i not in topo]; baixo = [(i, round(topo[i], 1), E[i]['altura']) for i in topo if topo[i] < E[i]['altura'] - .6]
    L = [('predios do trecho de pe', len(E) - len(falta), len(E), len(E)), ('predios mais baixos do que deviam', len(baixo), 0, 0), ('topo da torre da Atlas, em m', topo[D.TORRE], 155, 175), ('pontos do fundo que nao existiam', bpy.context.scene['fundo_novos'], 0, 0), ('pecas do mapa destruido', sum(o.name.startswith(('DEP_', 'DRG')) for o in bpy.data.objects), 0, 0)]
    print('    faltam', falta[:10], 'baixos', baixo[:6])
    for n, v, a, b in L: print('  ok' if a <= v <= b else '  XX', n, round(v, 1))
    return all(a <= v <= b for _, v, a, b in L)
