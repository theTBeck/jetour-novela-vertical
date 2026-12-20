"""Conferencia das rodadas do blockout.  rodar('R06') mostra item por item e termina em "R06 OK" ou "R06 FALHOU: <item>".

Cada rodada tem uma funcao r<nn>() que devolve uma lista de (item, valor, minimo, maximo). RAIZ: pasta de trabalho 06 BLOCKOUT 3D.
"""
import bpy, bmesh, glob, json, os, re, socket
from mathutils import Vector
from mathutils.bvhtree import BVHTree

RAIZ = ''
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def r00(trecho=None):
    s = bpy.context.scene; r = s.render; u = s.unit_settings; exts = bpy.context.preferences.addons
    with socket.socket() as c: c.settimeout(2); ponte = c.connect_ex(('127.0.0.1', 9877)) == 0
    tele = exts['blender_mcp'].preferences.telemetry_consent if 'blender_mcp' in exts else True
    return [('versao do Blender', round(bpy.app.version[0] + bpy.app.version[1] / 10, 1), 5.3, 5.3), ('ponte responde na porta 9877', ponte, 1, 1), ('telemetria da ponte ligada', tele, 0, 0),
            ('Cell Fracture ligada', 'bl_ext.user_default.cell_fracture' in exts, 1, 1), ('Sun Position ligada', 'bl_ext.user_default.sun_position' in exts, 1, 1),
            ('unidades metricas, 1 = 1 m', u.system == 'METRIC' and u.scale_length == 1, 1, 1), ('quadros por segundo', r.fps / r.fps_base, 24, 24), ('largura', r.resolution_x * r.resolution_percentage / 100, 1080, 1080), ('altura', r.resolution_y * r.resolution_percentage / 100, 1920, 1920),
            ('primeiro quadro', s.frame_start, 1, 1), ('ultimo quadro', s.frame_end, 24000, 24000), ('motor EEVEE', r.engine == 'BLENDER_EEVEE', 1, 1), ('arquivo cidade_v001.blend salvo', os.path.isfile(RAIZ + '/blend/cidade_v001.blend'), 1, 1)]


def r01(trecho=None):
    fichas = sorted(glob.glob(REPO + '/locacoes/L0*/ficha.md')); t = [open(f, encoding='utf-8').read() for f in fichas]; linhas = [m for x in t for m in re.findall(r'^\| (\d+) \|(.*)$', x, re.M)]; n = sorted(int(a) for a, _ in linhas)
    rec = ['lote-da-torre', 'lote-do-new-century'] + ['faria-lima-' + k for k in ('N4', 'N3', 'N2', 'N1', 'S')]
    return [('fichas', len(fichas), 9, 9), ('recortes', sum(os.path.isfile(f'{RAIZ}/dados/cidade/recortes/{r}.jpg') for r in rec), 7, 7), ('linhas da aba Locacoes nas fichas, cada uma uma vez', n == list(range(2, 51)), 1, 1),
            ('linhas sem resposta e sem rodada para perguntar', sum('Mestre' not in r and 'pergunta da' not in r and 'decisão nº' not in r for _, r in linhas), 0, 0), ('fichas com secao de medidas', sum('## Medidas' in x for x in t), 9, 9)]


def r03(trecho=None):
    n = lambda c: len(bpy.data.collections[c].objects) if c in bpy.data.collections else 0; base = {b['id']: b for b in json.load(open(RAIZ + '/dados/cidade/predios.json', encoding='utf-8'))}
    soltos = [(o, base[int(o.name[4:])]) for o in bpy.data.objects if re.fullmatch(r'CID_\d{4}', o.name)]
    z = [[(o.matrix_world @ v.co).z for v in o.data.vertices] for o, _ in soltos]; meio = lambda p, k: (min(q[k] for q in p) + max(q[k] for q in p)) / 2
    lugar = [max(abs(meio([(o.matrix_world @ v.co) for v in o.data.vertices], k) - meio(b['poligono'], k)) for k in (0, 1)) for o, b in soltos]
    return [('predios soltos', len(soltos), 612, 612), ('quadras', n('CID_LONGE'), 105, 105), ('ruas e chao', n('RUA'), 189, 189), ('arvores', n('MOB'), 3199, 3199), ('objetos', len(bpy.data.objects), 4141, 4141),
            ('maior diferenca de altura contra a base, em m', max((abs(max(a) - min(a) - b['altura']) for a, (_, b) in zip(z, soltos)), default=99), 0, .01), ('maior diferenca de lugar contra a base, em m', max(lugar, default=99), 0, .01),
            ('predio fora do chao, em m', max((abs(min(a)) for a in z), default=99), 0, .01), ('foto de cima fora do render', 'GUIA_VISTA_DE_CIMA' in bpy.data.objects and bpy.data.objects['GUIA_VISTA_DE_CIMA'].hide_render, 1, 1)]


def r04(t):
    """numeros do trecho, medidos na cena e comparados com a base, sem usar o que avenida.py guardou"""
    import avenida as A, numpy as np, math
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    A.RAIZ = RAIZ; col = bpy.data.collections['FL_' + t]; ob = list(col.objects); nome = lambda p: [o for o in ob if o.name.startswith(p)]; fila = A.da_fila(t); refeitos = {o.name[4:8] for o in nome('CID_')}; E = [e for e in A.eixo() if A.TRECHOS[t][0] <= e['s'] < A.TRECHOS[t][1]]
    v, f = [], []
    for o in nome('CID_'):
        if 'MARQUISE' not in o.name: k = len(v); v += [o.matrix_world @ q.co for q in o.data.vertices]; f += [[k + i for i in p.vertices] for p in o.data.polygons]
    mapa = BVHTree.FromPolygons(v, f); dif = []; ids = {b['id'] for b in fila}; pol = {b['id']: b['poligono'] for b in fila}; a0, b0, ida = A._arestas()
    for e in E[::2]:
        for lado in (1, -1):
            n = e['n'] * lado; d = A.fachada(e['p'], n)
            if d is None: continue
            q = e['p'] + n * (d + .02); dono = next((i for i in ids if A.dentro(*q, pol[i])), None)
            if dono is None or any(o.name.startswith('INT_') and (Vector(o['frente'][:2]) - Vector(q)).length < 7 for o in ob if 'frente' in o): continue
            h = mapa.ray_cast(Vector((*e['p'], 2)), Vector((*n, 0)), 60); dif.append(min(abs(h[3] - x) for x in [d] + [A.fachada(e['p'] + e['t'] * k, n) or 999 for k in (-.4, .4)]) if h[0] else 99)      # rente a quina, vale o vizinho de 40 cm
            if dif[-1] > 1: print(f"    fachada {dono} em {e['s']} lado {lado}: base {d:.1f}, cena {h[3] if h[0] else 0:.1f}")
    vias = [(np.array(p), np.array(q)) for w in A.le('ruas') if 'Faria Lima' in w['nome'] for p, q in zip(w['linha'], w['linha'][1:])]; contra = fora = 0
    for o in nome('VEI_'):
        p = np.array(o.location[:2]); frente = np.array((o.matrix_world.to_3x3() @ Vector((0, 1, 0)))[:2]); d = []
        for a, b in vias: u = b - a; k = np.clip((p - a) @ u / max(u @ u, 1e-9), 0, 1); d.append((float(np.hypot(*(p - a - u * k))), float(u @ frente) / max(float(np.hypot(*u)), 1e-9)))
        m = min(d); contra += m[1] < .9; fora += m[0] + o.dimensions[0] / 2 > 8.3
        if m[1] < .9 or m[0] + o.dimensions[0] / 2 > 8.3: print(f'    {o.name}: a {m[0]:.1f} m do meio da pista, rumo {m[1]:.2f}')
    gente = nome('HUM_'); lojas = [o for o in nome('INT_') if 'frente' in o]; nas = [g for g in gente if any((Vector(o['frente'][:2]) - Vector(g.location[:2])).length < 9.5 and (Vector(g.location[:2]) - Vector(o['frente'][:2])).dot(Vector(o['frente'][2:])) < 0 for o in lojas)]
    preso = sum(any(A.dentro(g.location[0], g.location[1], b['poligono']) for b in A.le('predios') if b['d_avenida'] < 60) for g in gente if g not in nas); carro = nome('VEI_'); bate = 0
    for i, a in enumerate(carro):
        for b in carro[i + 1:]:
            d = (b.location - a.location).to_2d(); u = (a.matrix_world.to_3x3() @ Vector((0, 1, 0))).to_2d(); bate += abs(d.dot(u)) < (a.dimensions[1] + b.dimensions[1]) / 2 and abs(d.x * u.y - d.y * u.x) < 2.2
    alto = max((abs(max((o.matrix_world @ Vector(c)).z for o in nome(f"CID_{b['id']:04d}_") for c in o.bound_box) - b['altura']) for b in fila), default=99); rua_ = t != 'S'; H = {1774: 'N4', 2790: 'N3', 4703: 'N2', 4526: 'N1'}; cai = next((i for i, q in H.items() if q == t), 0); andares = [o for o in nome(f'CID_{cai:04d}_A')]
    return [('fachadas nossas', sum(f"{b['id']:04d}" in refeitos for b in fila), dict(N4=28, N3=19, N2=14, N1=14, S=11)[t], dict(N4=28, N3=19, N2=14, N1=14, S=11)[t]), ('blocos reais ainda a vista no lugar das fachadas', sum(not bpy.data.objects[f'CID_{i}'].hide_render for i in refeitos), 0, 0),
            ('pontos de fachada medidos', len(dif), 10, 999), ('maior diferenca de fachada contra a base, em m', max(dif, default=99), 0, 1), ('maior diferenca de altura, em m', alto, 0, .35), ('carros', len(nome('VEI_CARRO')), 40, 40), ('onibus', len(nome('VEI_ONIBUS')), 4, 4), ('na contramao', contra, 0, 0), ('fora da pista', fora, 0, 0), ('carros que se tocam', bate, 0, 0),
            ('pessoas', len(gente), 60 * rua_, 60 * rua_), ('pessoas nas lojas', len(nas), 20 * rua_, 20 * rua_), ('pessoas dentro de parede', preso, 0, 0), ('cafeteria e bar', len(lojas), 2 * rua_, 2 * rua_), ('andares soltos do predio que desaba', len(andares), 12 if cai else 0, 30 if cai else 0), ('objetos de texto', sum(o.type == 'FONT' for o in bpy.data.objects), 0, 0)]


def r05(trecho=None):
    import avenida as A, numpy as np, math, random
    A.RAIZ = RAIZ; E = A.eixo(); dif, sem, av = [], 0, []

    def corta(p, m, n):
        """entrada e saida da reta m + n t num poligono convexo, ou None"""
        t = []
        for a, b in zip(p, p[1:] + p[:1]):
            u = (b[0] - a[0], b[1] - a[1]); w = (a[0] - m[0], a[1] - m[1]); den = n[0] * u[1] - n[1] * u[0]
            if abs(den) > 1e-9 and 0 <= (w[0] * n[1] - w[1] * n[0]) / den <= 1: t.append((w[0] * u[1] - w[1] * u[0]) / den)
        return (min(t), max(t)) if len(t) > 1 else None
    faces = lambda o: [[tuple(o.data.vertices[i].co[:2]) for i in q.vertices] for q in o.data.polygons]; cache = {}
    for w in A.le('ruas'):
        if w['tunel'] or w['nome'] == 'Avenida Brigadeiro Faria Lima': continue
        nome = 'RUA_' + (w['nome'] or 'sem nome'); F = cache.setdefault(nome, faces(bpy.data.objects[nome])); a, b = max(zip(w['linha'], w['linha'][1:]), key=lambda q: math.dist(*q)); l = math.dist(a, b)
        if l < 1: continue
        m, n = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), ((b[1] - a[1]) / l, (a[0] - b[0]) / l); t = [c for c in (corta(p, m, n) for p in F) if c and c[0] < 0 < c[1]]
        if t: dif.append(min(abs(c[1] - c[0] - w['pista']) for c in t))
        else: sem += 1
    placas = []
    for t in A.TRECHOS:
        o = bpy.data.objects['RUA_FL_' + t]; i = [m.name for m in o.data.materials].index('PROVA_RUA'); placas += [[tuple(o.data.vertices[k].co[:2]) for k in q.vertices] for q in o.data.polygons if q.material_index == i and q.normal.z > .9]
    C = np.array([np.mean(p, 0) for p in placas])
    for w in A.le('ruas'):
        if w['tunel'] or w['nome'] != 'Avenida Brigadeiro Faria Lima': continue
        for a, b in zip(w['linha'], w['linha'][1:]):
            l = math.dist(a, b); m = np.array(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
            if l < 6 or not -560 < A.posicao(*m)[0] < 1715: continue
            n = np.array(((b[1] - a[1]) / l, (a[0] - b[0]) / l)); s = sorted(c for k in np.nonzero(np.hypot(*(C - m).T) < 15)[0] if (c := corta(placas[k], m, n)) and c[1] - c[0] > .01)
            if any(A._cruza(*(m + n * x), folga=3) for x in (-9, 0, 9)): continue
            x0 = x1 = None
            for c in s:
                if x1 is not None and c[0] <= x1 + .1: x1 = max(x1, c[1])
                elif x1 is None or x1 < 0: x0, x1 = c
            if x0 is not None: av.append(abs(x1 - x0 - w['pista']))
            if x0 is not None and av[-1] > .5: print(f"    pista em {A.posicao(*m)[0]:.0f} m, {A.posicao(*m)[1]:.0f} m do eixo, via {w['id']}: base {w['pista']}, cena {x1 - x0:.1f}")
    base = [b for b in A.le('predios') if b['avenida'] or b['d_torre'] < 260]; r = random.Random(5); centro = alto = 0
    for b in r.sample(base, 20):
        ob = [o for o in bpy.data.objects if o.name.startswith(f"CID_{b['id']:04d}") and 'MARQUISE' not in o.name and not o.hide_render]; v = np.array([o.matrix_world @ q.co for o in ob for q in o.data.vertices]); p = np.array(b['poligono']); alto = max(alto, abs(float(v[:, 2].max()) - b['altura'])); v = v[(v[:, 2] < 4.1) | (v[:, 2] > 4.5)]      # sem a marquise
        centro = max(centro, float(np.abs((v[:, :2].min(0) + v[:, :2].max(0)) / 2 - (p.min(0) + p.max(0)) / 2).max()))
    chao = dict(VEI=.05, HUM=.2, INT=0, MOB_ARV=0, MOB_POSTE=.2, MOB_SEM=.2); ruim = []
    for o in bpy.data.objects:
        if o.type != 'MESH' or o.hide_render: continue
        z = min((o.matrix_world @ q.co).z for q in o.data.vertices) if len(o.data.vertices) < 400 or not o.name.startswith('CID_Q') else 0; k = next((h for p, h in chao.items() if o.name.startswith(p)), 0 if o.name.startswith('CID') else None)
        if k is None or '_VITRINE' in o.name or 'MARQUISE' in o.name or re.search(r'_F\d\d_|_A(?!01)\d\d$', o.name) or o.name.endswith('_FACH'): continue
        if abs(z - k) > .02: ruim.append((o.name, round(z, 2)))
    if ruim: print('    fora do chao:', ruim[:6])
    em = set(); P = [b for b in A.le('predios') if b['d_avenida'] < 90]
    for e in E:
        for lado in (1, -1):
            c, l = e['pista'][lado]
            for x in (c - l / 2 + .3, c, c + l / 2 - .3):
                q = e['p'] + e['n'] * x; em |= {b['id'] for b in P if A.dentro(*q, b['poligono'])}
    if em: print('    em cima da pista:', sorted(em))
    longe = [b for b in A.le('predios') if not (b['avenida'] or b['d_torre'] < 260)]; errados = 0      # os de longe estao juntos, um objeto por quadra
    for b in r.sample(longe, 20):
        x, y = b['poligono'][0]; o = bpy.data.objects[f'CID_Q_{math.floor(x / 200):+03d}_{math.floor(y / 200):+03d}']; v = np.array([o.matrix_world @ q.co for q in o.data.vertices])
        errados += any(np.abs(v - (*q, z)).max(1).min() > .1 for q in b['poligono'] for z in (0, b['altura']))
    return [('ruas medidas', len(dif), 300, 999), ('ruas sem medida', sem, 0, 5), ('maior diferenca de largura nas ruas, em m', max(dif), 0, .5), ('trechos de pista da Faria Lima medidos', len(av), 30, 999), ('maior diferenca de largura na Faria Lima, em m', max(av), 0, .5),
            ('vinte predios: maior diferenca de centro, em m', centro, 0, .1), ('vinte predios: maior diferenca de altura, em m', alto, 0, .1), ('vinte predios das quadras distantes fora de 10 cm', errados, 0, 0), ('objetos flutuando ou enterrados', len(ruim), 0, 0), ('predios em cima da pista da Faria Lima', len(em), 0, 0)]


def r06(trecho=None):
    nome = lambda p: [o for o in bpy.data.objects if o.name.startswith(p)]
    zs = lambda o: [(o.matrix_world @ v.co).z for v in o.data.vertices]
    area = lambda o: sum(p.area for p in o.data.polygons if p.normal.z > .7)
    lajes = sorted(nome('PRD_INF_LAJE_'), key=lambda o: o.name); cob = bpy.data.objects.get('PRD_INF_COBERTURA')
    alto = max((max(zs(o)) for o in nome('PRD_INF_') if o.type == 'MESH' and 'HELIPONTO' not in o.name and 'PRD_INF_H_' not in o.name), default=0)
    paineis = [sum(1 for o in nome('PRD_INF_VID_') if o.name.startswith(f'PRD_INF_VID_{k:02d}_')) for k in range(34)]
    cruzam = 0
    for o in nome('PRD_INF_'):
        if o.type != 'MESH' or o.name in ('PRD_INF_CABINE', 'PRD_INF_COBERTURA', 'PRD_INF_HELIPONTO') or o.name.startswith('PRD_INF_H_') or 'ACO' in o.name: continue
        z0, z1 = min(zs(o)), max(zs(o)); cruzam += (z1 - z0) > 8.05
    def arvore(o):
        bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); t = BVHTree.FromBMesh(bm); bm.free(); return t
    cab = bpy.data.objects.get('PRD_INF_CABINE'); toca = 0
    if cab:
        outros = [o for o in nome('PRD_INF_') if o != cab and o.type == 'MESH' and 'POCO' not in o.name]
        arvores = [(o, arvore(o), min(zs(o)), max(zs(o))) for o in outros]
        for z in (.42, 8.02, 48.52, 100.02, 152.02):
            cab.location.z = z; bpy.context.view_layer.update(); arv = arvore(cab)
            for o, arv_o, z0, z1 in arvores:
                if z1 < z + .01 or z0 > z + 2.99: continue
                if arv.overlap(arv_o): toca += 1; print('    cabine em', z, 'toca', o.name)
        cab.location.z = .42
    heli = bpy.data.objects.get('PRD_INF_HELIPONTO')
    jardim = sum(1 for o in bpy.data.objects if any(s in o.name for s in ('PRD_INF_JARDIM', 'PRD_INF_RIO', 'PRD_INF_CARPA_', 'PRD_INF_FRUTA_', 'PRD_INF_DESCANSO')))
    return [('altura da torre, em m', alto, 159.95, 160.05), ('lajes', len(lajes), 34, 34), ('area da laje, em m2', area(lajes[10]) if len(lajes) > 10 else 0, 2179.5, 2268.5),
            ('piso do andar 10, em m', min(zs(bpy.data.objects['PRD_INF_LAJE_10'])) + .4 if 'PRD_INF_LAJE_10' in bpy.data.objects else 0, 48.45, 48.55),
            ('piso do andar 33, em m', min(zs(bpy.data.objects['PRD_INF_LAJE_33'])) + .4 if 'PRD_INF_LAJE_33' in bpy.data.objects else 0, 151.95, 152.05),
            ('menos paineis num andar', min(paineis) if paineis else 0, 66, 74), ('mais paineis num andar', max(paineis) if paineis else 0, 66, 74),
            ('cabine toca outra peca', toca, 0, 0), ('pecas que cruzam dois andares', cruzam, 0, 0),
            ('bloco 444 escondido na GUIA', int('CID_0444' in bpy.data.objects and bpy.data.objects['CID_0444'].hide_render and any(c.name == 'GUIA' for c in bpy.data.objects['CID_0444'].users_collection)), 1, 1),
            ('jardim na cobertura', jardim, 0, 0), ('heliponto', int(heli is not None), 1, 1),
            ('cobertura no alto, em m', max(zs(cob)) if cob else 0, 159.95, 160.05)]


def rodar(rodada, trecho=None):
    bpy.context.view_layer.update(); falhas = []
    for item, v, a, b in globals()[rodada.lower()](trecho):
        ok = a <= v <= b; print(f"  {'ok' if ok else 'XX'} {item}: {v:g} (de {a} a {b})")
        if not ok: falhas.append(item)
    nome = rodada + (f'-{trecho}' if trecho else ''); print(f"{nome} FALHOU: {'; '.join(falhas)}" if falhas else f'{nome} OK'); return not falhas
