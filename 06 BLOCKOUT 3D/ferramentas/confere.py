"""Conferencia das rodadas do blockout.  rodar('R06') mostra item por item e termina em "R06 OK" ou "R06 FALHOU: <item>".

Cada rodada tem uma funcao r<nn>() que devolve uma lista de (item, valor, minimo, maximo). RAIZ: pasta de trabalho 06 BLOCKOUT 3D.
"""
import numpy as np
import bpy, bmesh, glob, json, math, os, re, socket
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
    chao = dict(VEI=.05, HUM=.2, INT_CAFE=0, INT_BAR=0, MOB_ARV=0, MOB_POSTE=.2, MOB_SEM=.2); ruim = []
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
    poly = contorno_torre()
    torto = max((beira((o.matrix_world @ v.co).xy, poly) for o in nome('PRD_INF_VID_') + nome('PRD_INF_ACO_') for v in o.data.vertices), default=9)
    folga = max((abs(c) for v in cab.data.vertices for c in no_eixo(cab.matrix_world @ v.co, POCO)), default=9) if cab else 9
    return [('canto de vidro ou aco mais longe da fachada, em m', torto, 0, .15), ('meia largura da cabine no eixo do poco, em m', folga, 1.4, 1.6),
            ('altura da torre, em m', alto, 159.95, 160.05), ('lajes', len(lajes), 34, 34), ('area da laje, em m2', area(lajes[10]) if len(lajes) > 10 else 0, 2179.5, 2268.5),
            ('piso do andar 10, em m', min(zs(bpy.data.objects['PRD_INF_LAJE_10'])) + .4 if 'PRD_INF_LAJE_10' in bpy.data.objects else 0, 48.45, 48.55),
            ('piso do andar 33, em m', min(zs(bpy.data.objects['PRD_INF_LAJE_33'])) + .4 if 'PRD_INF_LAJE_33' in bpy.data.objects else 0, 151.95, 152.05),
            ('menos paineis num andar', min(paineis) if paineis else 0, 66, 74), ('mais paineis num andar', max(paineis) if paineis else 0, 66, 74),
            ('cabine toca outra peca', toca, 0, 0), ('pecas que cruzam dois andares', cruzam, 0, 0),
            ('bloco 444 escondido na GUIA', int('CID_0444' in bpy.data.objects and bpy.data.objects['CID_0444'].hide_render and any(c.name == 'GUIA' for c in bpy.data.objects['CID_0444'].users_collection)), 1, 1),
            ('jardim na cobertura', jardim, 0, 0), ('heliponto', int(heli is not None), 1, 1),
            ('cobertura no alto, em m', max(zs(cob)) if cob else 0, 159.95, 160.05)]


EIXO, POCO = math.radians(334), (7.4, 43.6)
INTERIOR = ('INT_PISO_', 'INT_HALL_', 'INT_CORREDOR_', 'INT_ANTESSALA_', 'INT_PASSAGEM_', 'INT_PRESIDENCIA_', 'INT_LOUNGE_', 'INT_SAGUAO_', 'INT_ESCRITORIO_', 'FX_OBJ_')


def contorno_torre():
    return next(b['poligono'] for b in json.load(open(RAIZ + '/dados/cidade/predios.json', encoding='utf-8')) if b['id'] == 444)


def centro_torre():
    p = contorno_torre(); return sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)


def no_eixo(p, c):
    """(a, b): metros para o norte e para o leste, no eixo comprido da torre, a partir de c"""
    x, y = p[0] - c[0], p[1] - c[1]; return x * math.sin(EIXO) + y * math.cos(EIXO), x * math.cos(EIXO) - y * math.sin(EIXO)


def beira(p, poly):
    """distancia do ponto a linha do contorno"""
    m = 1e9
    for a, b in zip(poly, poly[1:] + poly[:1]):
        dx, dy = b[0] - a[0], b[1] - a[1]; q = dx * dx + dy * dy
        if q < 1e-9: continue
        t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / q)); m = min(m, math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy))
    return m


def r07(trecho=None):
    import avenida
    poly, c = contorno_torre(), centro_torre(); poco = no_eixo(POCO, c); pecas = [o for o in bpy.data.objects if o.name.startswith(INTERIOR) and o.type == 'MESH']
    def andar(o): m = re.search(r'_(\d\d)(_|$)', o.name); return int(m.group(1)) if m else 33
    def arvore(o):
        bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); t = BVHTree.FromBMesh(bm); bm.free(); return t
    mundo = {o: [o.matrix_world @ v.co for v in o.data.vertices] for o in pecas}; arv = {o: arvore(o) for o in pecas}; erros = dict(fora=[], cruza=[], batem=[], caminho=[], flutua=[], andar=[])
    base = lambda k: .4 if k == 0 else 8 + 4.5 * (k - 1) if k < 33 else 152
    alto = lambda k: 7.6 if k == 0 else base(k) + 4.1 if k < 33 else 159.6
    estrutura = {k: [arvore(o) for o in bpy.data.objects if re.match(rf'PRD_INF_(NUCLEO|PILAR|POCO)_{k:02d}', o.name)] for k in {andar(o) for o in pecas}}
    for o in pecas:
        k, V = andar(o), mundo[o]; zs = [v.z for v in V]
        if min(zs) < base(k) - .01 or max(zs) > alto(k) + .01: erros['andar'].append(o.name)
        if o.name.startswith('FX_OBJ_') and abs(min(zs) - base(k) - .04) > .02: erros['flutua'].append(o.name)
        if 'PISO' in o.name: continue
        if any(not avenida.dentro(v.x, v.y, poly) or beira(v, poly) < .05 for v in V): erros['fora'].append(o.name)
        q = [no_eixo(v, c) for v in V]
        if any(arv[o].overlap(t) for t in estrutura[k]) or any(abs(a) < 17.99 and abs(b) < 6.49 or abs(a - poco[0]) < 1.99 and abs(b - poco[1]) < 1.99 for a, b in q): erros['cruza'].append(o.name)
    soltos = [o for o in pecas if o.get('movel')]; caixa = {o: [f(v[i] for v in mundo[o]) for i in range(3) for f in (min, max)] for o in soltos}
    for i, o in enumerate(soltos):
        for p in soltos[i + 1:]:
            A, B = caixa[o], caixa[p]
            if all(A[2 * j] < B[2 * j + 1] and B[2 * j] < A[2 * j + 1] for j in range(3)) and arv[o].overlap(arv[p]): erros['batem'].append(o.name + ' com ' + p.name)
    U, N = (math.sin(EIXO), math.cos(EIXO)), (math.cos(EIXO), -math.sin(EIXO)); ponto = lambda a, b, z: Vector((c[0] + U[0] * a + N[0] * b, c[1] + U[1] * a + N[1] * b, z))
    no33 = [(o.name, arv[o]) for o in pecas if andar(o) == 33 and 'PISO' not in o.name and 'TAPETE' not in o.name] + [('estrutura', t) for t in estrutura.get(33, [])]
    rota = [(24.4, 9.03), (-19, 9.03), (-22, 6), (-22, -9.5), (-13, -9.5), (-12, -8.2), (4.2, -8.2), (4.2, -11.2)]      # elevador, corredor, Deise, passagem, mesa do presidente
    for (a0, b0), (a1, b1) in zip(rota, rota[1:]):
        n = max(1, int(math.dist((a0, b0), (a1, b1)) / .4))
        for i in range(n + 1):
            a, b = a0 + (a1 - a0) * i / n, b0 + (b1 - b0) * i / n; m = ponto(a, b, 153); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
            for v in bm.verts: v.co = Vector((v.co.x * .5, v.co.y * .5, v.co.z * 1.7)) + m
            t = BVHTree.FromBMesh(bm); bm.free(); erros['caminho'] += [f'{x} em a {a:.1f} b {b:.1f}' for x, w in no33 if t.overlap(w)]
    tunel = [arv[o] for o in pecas if o.name.startswith('INT_CORREDOR_33_')]; larg, altura = [], []
    def raio(p, d): return min((h[3] for h in (t.ray_cast(p, d) for t in tunel) if h[0]), default=99)
    for i in range(72 if tunel else 0):
        p, e = ponto(-17.75 + i * .5, 9.03, 153.26), Vector((*N, 0)); larg.append(raio(p, e) + raio(p, -e)); altura.append(raio(p, Vector((0, 0, 1))) + 1.26)
    ea = [no_eixo(v, c)[0] for o in pecas if o.name.startswith('INT_CORREDOR_33_') for v in mundo[o]]; conta = lambda p, k: sum(1 for o in pecas if o.name.startswith('FX_OBJ_') and andar(o) == k and o.get('tipo') == p)
    for k, v in erros.items():
        if v: print('   ', k, len(v), sorted(set(v))[:12])
    return [('comprimento do corredor, em m', max(ea, default=0) - min(ea, default=0), 35.9, 36.5), ('menor largura do corredor, em m', min(larg, default=0), 2.95, 3.05), ('menor altura do corredor, em m', min(altura, default=0), 2.95, 3.05),
            ('menos mesas com computador num andar, 28 a 31', min(conta('mesa', k) for k in range(28, 32)), 40, 40), ('menos impressoras num andar', min(conta('impressora', k) for k in range(28, 32)), 6, 6), ('moveis dos escritorios', sum(1 for o in pecas if o.name.startswith('FX_OBJ_')), 184, 184),
            ('moveis fora da laje', len(erros['flutua']), 0, 0), ('pecas que passam do vidro', len(erros['fora']), 0, 0), ('pecas que cruzam nucleo, pilar ou poco', len(erros['cruza']), 0, 0), ('pecas fora do andar delas', len(erros['andar']), 0, 0),
            ('moveis que se batem', len(erros['batem']), 0, 0), ('tropecos no caminho de Magaiver', len(erros['caminho']), 0, 0), ('ambientes montados', sum(any(o.name.startswith(p) for o in pecas) for p in INTERIOR), len(INTERIOR), len(INTERIOR))]


def r10(trecho=None):
    """a Soberana e a escultura 3D, parada, do tamanho certo, nos quatro pontos do caminho"""
    import soberana as Z; O = bpy.data.objects; D = [O.get(f'DRG_SOBERANA_{k}') for k in Z.POSICOES]; marca = O['MARCA_SOBERANA'].location
    if not all(D): return [('a escultura existe nos quatro pontos', 0, 1, 1)]
    me = D[0].data; v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); t = v.max(0) - v.min(0); print('    asas abertas', round(t[0]), 'm | comprimento', round(t[1]), 'm | alto das asas', round(t[2]), 'm | focinho', round(v[:, 1].max()), 'm a frente das patas')
    def desvio(o, p, alvo): f = o.rotation_euler.z; r = math.atan2(-(alvo[0] - p[0]), alvo[1] - p[1]); return abs(math.degrees(math.remainder(f - r, math.tau)))
    vl = bpy.context.scene.view_layers; ve = lambda l: sum(o.name.startswith('DRG_') for o in vl[l].objects)
    return [('objetos da Soberana na cena', sum(x.name.startswith('DRG_') for x in O), 4, 4), ('esqueletos', sum(x.name.startswith('DRG_') for x in bpy.data.armatures), 0, 0), ('animacao ou modificador', sum(bool(o.animation_data or o.modifiers or o.constraints) for o in D), 0, 0), ('malhas diferentes', len({o.data.name for o in D}), 1, 1),
            ('altura da crista da cabeca do meio, em m', v[(abs(v[:, 0]) < 12) & (v[:, 1] > v[:, 1].max() * .45)][:, 2].max(), 119, 121), ('pes no chao, em m', v[:, 2].min(), -.3, .3), ('faces', len(me.polygons), 300000, 700000),
            ('distancia do ponto marcado, em m', (D[0].location.xy - marca.xy).length, 0, .5), ('desvio do rumo do caminho, em graus', max(desvio(o, p, a) for o, (_, p, a) in zip(D, Z.POSICOES.values())), 0, 1), ('vistas no ANTES', ve('ANTES'), 1, 1), ('vistas no DEPOIS', ve('DEPOIS'), 4, 4)]


def avesso(o):
    """metros quadrados de triangulos virados ao contrario da face deles (aparecem pretos)"""
    me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles); V = np.empty(len(me.vertices) * 3); T, F, N = np.empty(n * 3, int), np.empty(n, int), np.empty(len(me.polygons) * 3)
    me.vertices.foreach_get('co', V); me.loop_triangles.foreach_get('vertices', T); me.loop_triangles.foreach_get('polygon_index', F); me.polygons.foreach_get('normal', N); V, T = V.reshape(-1, 3), T.reshape(-1, 3)
    s = (np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]) * N.reshape(-1, 3)[F]).sum(1); return float(-s[s < 0].sum() / 2)


def mapa(trecho=None):
    """o mapa da destruicao contra a base e contra a conta da queda da torre"""
    import mapa_depois as D; D.RAIZ = D.avenida.RAIZ = RAIZ; O = bpy.data.objects; base = D.avenida.le('predios'); n = lambda p: sum(o.name.startswith(p) for o in O)
    if 'DEP_TORRE_PONTA' not in O: return [('o mapa existe', 0, 1, 1)]
    C = D.classes(); conta = lambda k: sum(v == k for v in C.values()); na = [b for b in base if D.avenida.dentro(*D.centro(b['poligono']), D.AREA)]; arv = lambda o: BVHTree.FromPolygons([o.matrix_world @ v.co for v in o.data.vertices], [p.vertices for p in o.data.polygons]); peca = {k: O['DEP_TORRE_' + k] for k in ('TOCO', 'MEIO', 'PONTA', 'ACO_1', 'ACO_2')}; A = {k: arv(o) for k, o in peca.items()}; V = [o.matrix_world @ v.co for k, o in peca.items() if k != 'TOCO' for v in o.data.vertices]
    def solido(b):
        m = D.avenida.Malha(); m.prisma(b['poligono'], 0, b['altura'], 'PEDRA'); return BVHTree.FromPolygons(m.v, m.f)
    viz = [(b['id'], solido(b)) for b in base if b['id'] != D.TORRE and min(math.dist(p, (D.PIVO.x, D.PIVO.y)) for p in b['poligono']) < 170]; toca = {k: sorted(i for i, s in viz if A[k].overlap(s)) for k in ('MEIO', 'PONTA', 'ACO_1', 'ACO_2')}; print('    encostam em predios:', toca, '| ponta a', round(peca['PONTA']['graus'], 1), 'graus | colunas inteiras', peca['ACO_1']['colunas_inteiras'], peca['ACO_2']['colunas_inteiras']); print('    classes:', {k: conta(k) for k in sorted(set(C.values()))})
    aa = [o for o in O if o.name.startswith('DEP_ATRAVESSADO_')]; H = {b['id']: b['altura'] for b in base}; print('    no caminho:', [(o.name[-4:], round(o.get('sobra', 0), 2), round(o.dimensions.z)) for o in aa])
    dd = [o for o in O if o.name.startswith('DEP_DESTRUIDO_')]; golpe = lambda g: sum(g in o['golpes'] for o in dd); print('    golpes: garra', golpe('GARRA'), '| asa', golpe('ASA'), '| pata', golpe('PATA'), '| sobra de', round(min(o['sobra'] for o in dd), 2), 'a', round(max(o['sobra'] for o in dd), 2), '| alem da asa:', [(o.name[-4:], round(o['distancia'])) for o in dd if 'ASA' in o['golpes'] and o['distancia'] > D.ASA])
    vl = bpy.context.scene.view_layers; ve = lambda l: {o.name for o in vl[l].objects if not o.hide_render}; va, vd = ve('ANTES'), ve('DEPOIS'); rua = dict(O['DEP_RUA'].items()); print('    rua:', rua)
    return [('predios na area marcada', len(na), 932, 932), ('todo predio tem classe', len(C) == len(base), 1, 1), ('os quatro decididos estao no chao', all(C[i] == 'CHAO' for i in D.DECIDIDOS), 1, 1), ('um volume por predio no chao', n('DEP_CHAO_') + n('DEP_ATRAVESSADO_') - conta('CHAO') - conta('ATRAVESSADO'), 0, 0), ('um volume por predio rasgado', n('DEP_RASGADO_') - conta('RASGADO'), 0, 0),
            ('faces do avesso no mapa, em m2', sum(avesso(o) for o in O if o.name.startswith('DEP_')), 0, 2), ('menor altura de um predio do caminho, em parte da altura de antes', min(o.dimensions.z / H[int(o.name[-4:])] for o in aa), .75, 1.1), ('maior parte que sobra de um predio do caminho', max(o.get('sobra', 0) for o in aa), .35, .66), ('um volume por predio destruido', len(dd) - conta('DESTRUIDO'), 0, 0), ('menor parte que sobra de um predio destruido', min(o['sobra'] for o in dd), .3, 1), ('maior parte que sobra', max(o['sobra'] for o in dd), .3, .93),
            ('so a ponta encosta, e so no New Century', toca == dict(MEIO=[], PONTA=[D.VIZINHO], ACO_1=[], ACO_2=[]), 1, 1), ('o aco 1 prende o toco e o meio', bool(A['ACO_1'].overlap(A['TOCO']) and A['ACO_1'].overlap(A['MEIO'])), 1, 1), ('o aco 2 prende o meio e a ponta', bool(A['ACO_2'].overlap(A['MEIO']) and A['ACO_2'].overlap(A['PONTA'])), 1, 1), ('dobra entre o meio e a ponta, em graus', peca['MEIO']['graus'] - peca['PONTA']['graus'], 8, 35), ('altura da ponta da torre tombada, em m', max(v.z for v in V), 104, 150), ('a torre tombada entra no chao, em m', -min(min(v.z for v in V), 0), 0, 0),
            ('pecas do mapa que aparecem no ANTES', sum(n.startswith('DEP_') for n in va), 0, 0), ('pecas da cidade de antes que aparecem no DEPOIS', sum(n.startswith(('PRD_', 'INT_', 'VEI_', 'HUM_', 'MOB_', 'FAC_')) or (n.startswith('CID_') and n[4:8].isdigit()) for n in vd), 0, 0),
            ('carros esmagados', rua['carros_esmagados'], 50, 150), ('carros da avenida contados', rua['carros_esmagados'] + rua['carros_empurrados'] - sum(o.name.startswith(('VEI_CARRO_', 'VEI_ONIBUS_')) for o in O), 0, 0)]


def rodar(rodada, trecho=None):
    bpy.context.view_layer.update(); falhas = []
    for item, v, a, b in globals()[rodada.lower()](trecho):
        ok = a <= v <= b; print(f"  {'ok' if ok else 'XX'} {item}: {v:g} (de {a} a {b})")
        if not ok: falhas.append(item)
    nome = rodada + (f'-{trecho}' if trecho else ''); print(f"{nome} FALHOU: {'; '.join(falhas)}" if falhas else f'{nome} OK'); return not falhas
