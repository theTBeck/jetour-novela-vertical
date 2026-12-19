"""Monta a cidade do blockout na cena aberta do Blender, a partir de dados/cidade/*.json.

Pela ponte:  RAIZ = r'<pasta 06 BLOCKOUT 3D>'; exec(open(RAIZ_DOS_SCRIPTS + '/montar_cidade.py', encoding='utf-8').read())
Sem janela:  blender --background --python montar_cidade.py -- <pasta 06 BLOCKOUT 3D> <arquivo.blend de saida>
Cria as colecoes CID (CID_AVENIDA, CID_TORRE, CID_LONGE, CID_HORIZONTE), RUA, MOB e GUIA. Nao apaga nada: se uma delas ja tiver objeto, para.
"""
import bpy, json, math, random, sys, time
from mathutils import Vector

if 'RAIZ' not in globals(): RAIZ = sys.argv[sys.argv.index('--') + 1]
PERTO_DA_TORRE, QUADRA, HORIZONTE = 260, 200, 3000
CORES = dict(CID=(.62, .62, .62, 1), CID_AVENIDA=(.72, .72, .72, 1), RUA=(.23, .23, .25, 1), CHAO=(.42, .42, .41, 1), CANTEIRO=(.45, .5, .42, 1), MOB=(.36, .44, .34, 1))


def colecao(nome, pai=None):
    c = bpy.data.collections.get(nome) or bpy.data.collections.new(nome); pai = pai or bpy.context.scene.collection
    if c.name not in pai.children: pai.children.link(c)
    return c


def material(nome, cor):
    m = bpy.data.materials.get('PROVA_' + nome) or bpy.data.materials.new('PROVA_' + nome); m.diffuse_color = cor
    no = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m.node_tree else None
    if no: no.inputs['Base Color'].default_value = cor; no.inputs['Roughness'].default_value = .85
    return m


def objeto(nome, v, f, col, mat):
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f); me.materials.append(mat); me.validate(); me.update()
    o = bpy.data.objects.new(nome, me); o.color = mat.diffuse_color; col.objects.link(o); return o


def prisma(p, alto, v, f, base=0.0):
    p = [tuple(q) for q in p]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0: p.reverse()
    n, k = len(p), len(v); v += [(x, y, base) for x, y in p] + [(x, y, alto) for x, y in p]
    f += [tuple(range(k + n, k + 2 * n)), tuple(range(k + n - 1, k - 1, -1))] + [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)]


def faixa(linha, larg, z, v, f):
    p = [Vector(q) for q in linha]; p = [q for i, q in enumerate(p) if i == 0 or (q - p[i - 1]).length > .05]
    if len(p) < 2: return
    k = len(v)
    for i, q in enumerate(p):
        d = [(p[j + 1] - p[j]).normalized() for j in (i - 1, i) if 0 <= j < len(p) - 1]; t = sum(d, Vector((0, 0))).normalized() if len(d) > 1 else d[0]
        e = Vector((-t.y, t.x)) * larg / 2 / max(abs(t.dot(d[0])), .5); v += [(*(q + e), z), (*(q - e), z)]
    f += [(k + 2 * i, k + 2 * i + 1, k + 2 * i + 3, k + 2 * i + 2) for i in range(len(p) - 1)]


def montar():
    t0 = time.time(); le = lambda n: json.load(open(f'{RAIZ}/dados/cidade/{n}.json', encoding='utf-8')); res = le('resumo')
    cheias = [n for n in ('CID_AVENIDA', 'CID_TORRE', 'CID_LONGE', 'RUA', 'MOB') if n in bpy.data.collections and len(bpy.data.collections[n].objects)]
    if cheias: raise RuntimeError('ja existe cidade nesta cena: ' + ', '.join(cheias))
    cid, rua, mob, guia = (colecao(n) for n in ('CID', 'RUA', 'MOB', 'GUIA')); av, pt, lg, hz = (colecao(n, cid) for n in ('CID_AVENIDA', 'CID_TORRE', 'CID_LONGE', 'CID_HORIZONTE'))
    mat = {k: material(k, c) for k, c in CORES.items()}; quadras = {}; soltos = 0
    for b in le('predios'):
        if b['avenida'] or b['d_torre'] < PERTO_DA_TORRE:
            v, f = [], []; prisma(b['poligono'], b['altura'], v, f); o = objeto(f"CID_{b['id']:04d}", v, f, av if b['avenida'] else pt, mat['CID_AVENIDA' if b['avenida'] else 'CID']); soltos += 1
            for k in ('nome', 'tipo', 'fonte', 'altura', 'origem_altura'): o[k] = b[k] or ''
        else:
            x, y = b['poligono'][0]; v, f = quadras.setdefault((math.floor(x / QUADRA), math.floor(y / QUADRA)), ([], [])); prisma(b['poligono'], b['altura'], v, f)
    for (i, j), (v, f) in sorted(quadras.items()): objeto(f'CID_Q_{i:+03d}_{j:+03d}', v, f, lg, mat['CID'])
    grupos = {}
    for w in le('ruas'):
        if w['tunel']: continue
        nome = 'RUA_' + (w['nome'] or 'sem nome'); grupos.setdefault(nome, []).append(w)
    for nome, ws in grupos.items():
        v, f = [], []
        for w in ws: faixa(w['linha'], w['pista'], .04 if 'Faria Lima' in nome else .03, v, f)
        if f: objeto(nome, v, f, rua, mat['RUA'])
    n = 96; objeto('RUA_CHAO', [(1.1 * HORIZONTE * math.cos(2 * math.pi * i / n), 1.1 * HORIZONTE * math.sin(2 * math.pi * i / n), 0) for i in range(n)], [tuple(range(n))], rua, mat['CHAO'])
    # Horizonte: blocos genericos, sem dado real, so para a vista do ultimo andar nao terminar no vazio.
    cx, cy = res['centro_do_circulo']; r, rt = res['raio'], res['raio_em_volta_da_torre']; sorte = random.Random(700); g = math.radians(-15); fundo = {}; nh = 0
    alturas = [b['altura'] for b in le('predios') if b['tipo'] != 'base' and len(b['poligono']) and abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(b['poligono'], b['poligono'][1:] + b['poligono'][:1]))) / 2 > 150]
    k = int(HORIZONTE * 1.5 / 45)
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            if i % 4 == 0 or j % 5 == 0: continue
            x, y = (i * 45 * math.cos(g) - j * 45 * math.sin(g), i * 45 * math.sin(g) + j * 45 * math.cos(g)); d = math.hypot(x, y)
            if d > HORIZONTE or math.hypot(x - cx, y - cy) < r + 25 or d < rt + 25 or sorte.random() < .12: continue
            a, b = sorte.uniform(13, 20), sorte.uniform(13, 20); p = [(x + u * math.cos(g) - w * math.sin(g), y + u * math.sin(g) + w * math.cos(g)) for u, w in ((-a, -b), (a, -b), (a, b), (-a, b))]
            v, f = fundo.setdefault((int(x // 1000), int(y // 1000)), ([], [])); prisma(p, sorte.choice(alturas), v, f); nh += 1
    for (i, j), (v, f) in sorted(fundo.items()): objeto(f'CID_H_{i:+03d}_{j:+03d}', v, f, hz, mat['CID'])
    v, f = [], []; m = 8
    for k, (raio, z) in enumerate(((.03, 0), (.03, .35))): v += [(raio * math.cos(2 * math.pi * i / m), raio * math.sin(2 * math.pi * i / m), z) for i in range(m)]
    f += [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)]; k = len(v)
    for raio, z in ((.22, .3), (.38, .55), (.2, .9)): v += [(raio * math.cos(2 * math.pi * i / m), raio * math.sin(2 * math.pi * i / m), z) for i in range(m)]
    f += [(k + a * m + i, k + a * m + (i + 1) % m, k + (a + 1) * m + (i + 1) % m, k + (a + 1) * m + i) for a in (0, 1) for i in range(m)] + [tuple(range(k + 2 * m, k + 3 * m)), tuple(range(k + m - 1, k - 1, -1))]
    me = bpy.data.meshes.new('MOB_ARVORE'); me.from_pydata(v, [], f); me.materials.append(mat['MOB']); arv = 0
    for x, y, h, da in le('arvores'):
        if da < 45 or math.hypot(x, y) < PERTO_DA_TORRE:
            o = bpy.data.objects.new(f'MOB_ARVORE_{arv:04d}', me); o.location = (x, y, 0); o.scale = (min(h, 10),) * 2 + (h,); o.color = CORES['MOB']; mob.objects.link(o); arv += 1
    vc = res['vista_de_cima']; l = vc['lado_m'] / 2; x, y = vc['centro']
    g = objeto('GUIA_VISTA_DE_CIMA', [(x - l, y - l, .06), (x + l, y - l, .06), (x + l, y + l, .06), (x - l, y + l, .06)], [(0, 1, 2, 3)], guia, material('GUIA', (1, 1, 1, 1)))
    u = g.data.uv_layers.new(name='UVMap')
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[i].uv = q
    nt = g.data.materials[0].node_tree; im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(f"{RAIZ}/dados/cidade/{vc['arquivo']}", check_existing=True)
    no = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); nt.links.new(im.outputs['Color'], no.inputs['Base Color']); g.hide_render = True; g.hide_set(True)
    print(f'CIDADE: {soltos} predios soltos + {len(quadras)} quadras | {nh} blocos de horizonte | {len(grupos)} ruas | {arv} arvores | {len(bpy.data.objects)} objetos | {time.time() - t0:.1f} s')


montar()
if '--' in sys.argv and len(sys.argv) > sys.argv.index('--') + 2: bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--') + 2])
