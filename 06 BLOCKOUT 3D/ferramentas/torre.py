"""Infinity Tower do blockout (R06).   torre() monta PRD_INF_* no lugar do bloco 444.

Sem janela: blender --background <cidade.blend> --python torre.py -- <RAIZ> <saida.blend>
Pela ponte: RAIZ = r'<RAIZ>'; exec(open(r'<ferramentas>\\torre.py', encoding='utf-8').read())
"""
import bpy, json, math, os, sys
from mathutils import Vector

if 'RAIZ' not in globals():
    RAIZ = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else ''
SAIDA = sys.argv[sys.argv.index('--') + 2] if '--' in sys.argv and len(sys.argv) > sys.argv.index('--') + 2 else ''

EIXO = math.radians(334)
UX, UY = math.sin(EIXO), math.cos(EIXO)
NX, NY = math.cos(EIXO), -math.sin(EIXO)
POCO = (7.4, 43.6)
CABINE0 = 0.42


def piso(k):
    if k <= 0: return 0.0
    if k <= 32: return 8.0 + 4.5 * (k - 1)
    return 152.0


def teto(k):
    if k <= 0: return 8.0
    if k < 33: return piso(k) + 4.5
    return 160.0


def material(nome, cor, vidro=False):
    m = bpy.data.materials.get('PROVA_' + nome) or bpy.data.materials.new('PROVA_' + nome)
    m.diffuse_color = cor
    no = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m.node_tree else None
    if no:
        no.inputs['Base Color'].default_value = cor
        no.inputs['Roughness'].default_value = .12 if vidro else .8
        if 'Alpha' in no.inputs: no.inputs['Alpha'].default_value = cor[3]
    if vidro: m.blend_method = 'BLEND'
    return m


def colecao(nome, pai=None):
    c = bpy.data.collections.get(nome) or bpy.data.collections.new(nome)
    pai = pai or bpy.context.scene.collection
    if c.name not in [x.name for x in pai.children]: pai.children.link(c)
    return c


def malha_caixa(nome, sx, sy, sz):
    me = bpy.data.meshes.get(nome)
    if me: return me
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    v = [(-hx, -hy, 0), (hx, -hy, 0), (hx, hy, 0), (-hx, hy, 0), (-hx, -hy, sz), (hx, -hy, sz), (hx, hy, sz), (-hx, hy, sz)]
    f = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f); me.update(); me.use_fake_user = True
    return me


def objeto(nome, me, col, loc, rot=0, mat=None):
    o = bpy.data.objects.new(nome, me); o.location = loc; o.rotation_euler = (0, 0, rot)
    if mat and mat.name not in [m.name for m in me.materials]: me.materials.append(mat)
    if mat: o.color = mat.diffuse_color
    col.objects.link(o); return o


def prisma(nome, poly, z0, z1, col, mat, furo=None):
    p = [tuple(q) for q in poly]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0: p.reverse()
    v, f = [], []
    n = len(p)
    v += [(x, y, z0) for x, y in p] + [(x, y, z1) for x, y in p]
    f += [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    f += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    if furo:
        fx, fy, s = furo; h = s / 2
        q = [(fx - h, fy - h), (fx + h, fy - h), (fx + h, fy + h), (fx - h, fy + h)]
        k = len(v); v += [(x, y, z0) for x, y in q] + [(x, y, z1) for x, y in q]
        f += [(k + 3, k + 2, k + 1, k), (k + 4, k + 5, k + 6, k + 7)]
        f += [(k + i, k + 4 + i, k + 4 + (i + 1) % 4, k + (i + 1) % 4) for i in range(4)]
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f); me.materials.append(mat); me.validate(); me.update()
    o = bpy.data.objects.new(nome, me); o.color = mat.diffuse_color; col.objects.link(o)
    if furo: fura(o, furo)
    return o


def fura(obj, furo):
    fx, fy, s = furo; zs = [v.co.z for v in obj.data.vertices]; z0, z1 = min(zs), max(zs)
    bpy.ops.object.select_all(action='DESELECT'); bpy.ops.mesh.primitive_cube_add(size=1, location=(fx, fy, (z0 + z1) / 2))
    corte = bpy.context.active_object; corte.scale = (s, s, (z1 - z0) + .4); bpy.context.view_layer.update()
    mod = obj.modifiers.new('furo', 'BOOLEAN'); mod.operation = 'DIFFERENCE'; mod.solver = 'FLOAT'; mod.object = corte
    bpy.ops.object.select_all(action='DESELECT'); obj.select_set(True); bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name); bpy.data.objects.remove(corte, do_unlink=True)


def dentro(x, y, p):
    c = False
    for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-15) + x1: c = not c
    return c


def perimetro(poly, passo=3.0):
    anel, acum = [], 0.0
    for a, b in zip(poly, poly[1:] + poly[:1]):
        L = math.dist(a, b)
        if L < 1e-6: continue
        anel.append((a, b, L, acum)); acum += L
    n = max(66, min(74, round(acum / passo))); pts = []
    def ponto(s):
        a, b, L, base = next(q for q in anel if s <= q[3] + q[2] + 1e-6); t = (s - base) / L
        return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    for i in range(n):      # cada painel liga dois pontos da fachada: a pele fecha sem degrau
        p, q = ponto(acum * i / n), ponto(acum * (i + 1) / n)
        pts.append(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, math.atan2(q[1] - p[1], q[0] - p[0]), math.dist(p, q)))
    return pts


def pilares(poly):
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    anel = []
    for i in range(14):
        ang = math.radians(i * 360 / 14 + 20)
        dx, dy = math.sin(ang), math.cos(ang)
        hit = None
        for t in range(2, 50):
            x, y = cx + dx * t, cy + dy * t
            if not dentro(x, y, poly):
                hit = (cx + dx * (t - 1.4), cy + dy * (t - 1.4)); break
        if hit: anel.append(hit)
    rec = [(4.2, 42.2), (10.4, 42.8)]
    return (anel + rec)[:16]


def pele(k, poly, col, vidro, aco):
    """vidros do andar k e a faixa de aco a cada oito andares; refaz se ja existirem"""
    for o in [o for o in bpy.data.objects if o.name.startswith((f'PRD_INF_VID_{k:02d}_', f'PRD_INF_ACO_{k:02d}_'))]: bpy.data.objects.remove(o, do_unlink=True)
    z0, z1 = (.4 if k == 0 else piso(k)), teto(k); h = z1 - z0; n = 0
    for i, (x, y, rumo, w) in enumerate(perimetro(poly), 1):
        if math.dist((x, y), POCO) < 4.2: continue
        n += 1; objeto(f'PRD_INF_VID_{k:02d}_{n:02d}', malha_caixa(f'PRD_INF_VID_MALHA_{w:.2f}_{h:.2f}', w, .08, h), col, (x, y, z0), rumo, vidro)
        if k in (8, 16, 24, 32): objeto(f'PRD_INF_ACO_{k:02d}_{i:02d}', malha_caixa(f'PRD_INF_ACO_MALHA_{w:.2f}', w, .16, .12), col, (x, y, z1 - .12), rumo, aco)


def contorno():
    return next(b['poligono'] for b in json.load(open(os.path.join(RAIZ, 'dados', 'cidade', 'predios.json'), encoding='utf-8')) if b['id'] == 444)


def acerta_pele():
    """20/12/2026: refaz vidros e aco na linha da fachada e alinha a cabine com o poco, sem mexer no resto da torre"""
    poly, col = contorno(), bpy.data.collections['PRD_INF']; vidro, aco = bpy.data.materials['PROVA_VIDRO'], bpy.data.materials['PROVA_ACO']
    for k in range(34): pele(k, poly, col, vidro, aco)
    for n in ('PRD_INF_CABINE', 'MARCA_ELEVADOR_CABINE'):
        if n in bpy.data.objects: bpy.data.objects[n].rotation_euler.z = math.atan2(UY, UX)


def torre():
    if any(o.name.startswith('PRD_INF_') for o in bpy.data.objects):
        for o in [o for o in bpy.data.objects if o.name.startswith('PRD_INF_')]:
            bpy.data.objects.remove(o, do_unlink=True)
    bloco = bpy.data.objects.get('CID_0444')
    if not bloco: raise RuntimeError('CID_0444 nao esta na cena')
    guia = colecao('GUIA'); 
    for c in list(bloco.users_collection): c.objects.unlink(bloco)
    guia.objects.link(bloco); bloco.hide_viewport = bloco.hide_render = True
    poly = next(b['poligono'] for b in json.load(open(os.path.join(RAIZ, 'dados', 'cidade', 'predios.json'), encoding='utf-8')) if b['id'] == 444)
    col = colecao('PRD_INF')
    laje = material('LAJE', (.58, .58, .57, 1)); nucleo = material('NUCLEO', (.5, .5, .49, 1)); pilar = material('PILAR', (.46, .46, .45, 1))
    vidro = material('VIDRO', (.36, .5, .6, .35), True); aco = material('ACO', (.22, .23, .25, 1)); jardim = material('JARDIM', (.34, .48, .3, 1))
    agua = material('AGUA', (.22, .4, .48, .7), True); fruta = material('FRUTA', (.28, .42, .22, 1)); descanso = material('DESCANSO', (.55, .48, .38, 1)); carpa = material('CARPA', (.72, .38, .18, 1))
    poco_m = material('POCO', (.4, .55, .64, .28), True)
    for k in range(34):
        z = piso(k); prisma(f'PRD_INF_LAJE_{k:02d}', poly, z - .4 if k else 0, z if k else .4, col, laje, furo=(*POCO, 6.0))
        if k < 33 or True:
            z0, z1 = (0, 8) if k == 0 else (piso(k), teto(k) if k < 33 else 160)
            if k == 0: z0, z1 = .4, 8
            elif k < 33: z0, z1 = piso(k), teto(k)
            else: z0, z1 = 152, 160
            cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
            core = [(cx + UX * a + NX * b, cy + UY * a + NY * b) for a, b in ((-18, -6.5), (18, -6.5), (18, 6.5), (-18, 6.5))]
            prisma(f'PRD_INF_NUCLEO_{k:02d}', core, z0, z1, col, nucleo)
            me_p = malha_caixa('PRD_INF_PILAR_MALHA', .7, .7, z1 - z0)
            if abs((z1 - z0) - 4.5) < .01: me_p = malha_caixa('PRD_INF_PILAR_45', .7, .7, 4.5)
            elif abs((z1 - z0) - 7.6) < .01: me_p = malha_caixa('PRD_INF_PILAR_76', .7, .7, 7.6)
            elif abs((z1 - z0) - 8) < .01: me_p = malha_caixa('PRD_INF_PILAR_80', .7, .7, 8)
            for i, (x, y) in enumerate(pilares(poly), 1):
                objeto(f'PRD_INF_PILAR_{k:02d}_{i:02d}', me_p, col, (x, y, z0), 0, pilar)
            pele(k, poly, col, vidro, aco)
            poco = [(POCO[0] + UX * a + NX * b, POCO[1] + UY * a + NY * b) for a, b in ((-2, -2), (2, -2), (2, 2), (-2, 2))]
            prisma(f'PRD_INF_POCO_{k:02d}', poco, z0, z1, col, poco_m)
    prisma('PRD_INF_COBERTURA', poly, 159.6, 160, col, laje, furo=(*POCO, 6.0))
    me_c = malha_caixa('PRD_INF_CABINE_MALHA', 3, 3, 3)
    objeto('PRD_INF_CABINE', me_c, col, (POCO[0], POCO[1], CABINE0), math.atan2(UY, UX), vidro)
    print('TORRE', len([o for o in bpy.data.objects if o.name.startswith('PRD_INF_')]), 'pecas')
    return True


if __name__ == '__main__':
    torre()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import importlib, confere; confere = importlib.reload(confere); confere.RAIZ = RAIZ; confere.rodar('R06')
    if SAIDA: bpy.ops.wm.save_as_mainfile(filepath=SAIDA, check_existing=False, compress=True)
