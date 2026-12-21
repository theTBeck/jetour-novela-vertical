"""Volume de medida da Soberana (R10): so tamanho, proporcao e posicao. Ela nao e animada aqui; entra no Google Flow (decisao do Mestre, 20/12/2026).

referencia(altura)   apaga e refaz um objeto unico e parado, DRG_SOBERANA_REF, no bloco vermelho do Mestre (MARCA_SOBERANA), de frente para o caminho dele
Frente = +Y do objeto; origem no chao, embaixo do corpo. Desenho: versao-atual/ e mapa-das-cabecas.jpg, da pasta canonica do Dragao.
Os ossos servem so para montar a pose: somem antes de a funcao terminar. Medidas escritas para 120 m.
"""
import bpy, math
from mathutils import Matrix, Vector

V = Vector
CORES = dict(CORPO=(.1, .075, .065), PEITO=(.62, .55, .42), MEMBRANA=(.8, .2, .04), OSSO_ASA=(.07, .05, .06), CAUDA=(.045, .045, .05), GARRA=(.75, .62, .42), OLHO=(1, .3, .02), BOCA=(.4, .05, .05), CRISTA=(.4, .015, .02), LEQUE=(.95, .4, .06),
             C1=(.5, .36, .19), C2=(.05, .05, .045), C3=(.3, .28, .31), C4=(.11, .13, .15), C5=(.4, .29, .17), C6=(.55, .38, .08), C7=(.5, .05, .06))
# cabeca: (nuca x, y, z), comprimento, giro para o lado em graus (+ = esquerda dela), inclinacao (- = para baixo), comprimento do pescoco
CAB = {1: ((0, 36, 101), 28, 0, -22, 62), 2: ((11, 20, 110), 18, -45, -4, 58), 3: ((17, 27, 97), 20, -20, -10, 56), 4: ((12, 39, 82), 19, -18, -16, 54), 5: ((8, 27, 106), 19, -22, -14, 56), 6: ((-14, 22, 106), 19, 48, -4, 56), 7: ((-19, 35, 87), 21, 32, -12, 56)}
OMBRO, COTOVELO, PULSO = (14, 17, 66), (16.5, 8, 37), (15.5, 23, 8)
COXA, JOELHO, TORNOZELO = (11, -22, 48), (15, -8, 28), (14.5, -24, 8)
QUAD, MEIO, PEITO = (0, -22, 50), (0, -2, 60), (0, 18, 71)


def material(nome):
    m = bpy.data.materials.get('PROVA_DRG_' + nome)
    if m: return m
    c = (*CORES[nome], 1); m = bpy.data.materials.new('PROVA_DRG_' + nome); m.diffuse_color = c
    if not m.node_tree: m.use_nodes = True
    no = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); no.inputs['Base Color'].default_value = c; no.inputs['Roughness'].default_value = .7
    if nome == 'OLHO': no.inputs['Emission Color'].default_value = c; no.inputs['Emission Strength'].default_value = 6
    return m


class Malha:
    def __init__(s): s.v, s.f, s.m, s.mats = [], [], [], []

    def _k(s, mat):
        if mat not in s.mats: s.mats.append(mat)
        return s.mats.index(mat)

    def aneis(s, aneis, mat):
        """liga aneis de pontos, um ao outro, e fecha as pontas"""
        n, b, k = len(aneis[0]), len(s.v), s._k(mat); s.v += [tuple(p) for a in aneis for p in a]
        for i in range(len(aneis) - 1):
            for j in range(n): q = (j + 1) % n; s.f.append((b + i * n + j, b + i * n + q, b + (i + 1) * n + q, b + (i + 1) * n + j)); s.m.append(k)
        s.f += [tuple(b + j for j in reversed(range(n))), tuple(b + (len(aneis) - 1) * n + j for j in range(n))]; s.m += [k, k]; return s

    def tubo(s, pts, raios, mat, n=10, achata=1, redondo=True):
        """tubo que passa pelos pontos; achata estreita na vertical; pontas redondas entram em volta da junta"""
        pts = [V(p) for p in pts]; raios = list(raios)
        if redondo:
            a, b = (pts[0] - pts[1]).normalized(), (pts[-1] - pts[-2]).normalized(); r, q = raios[0], raios[-1]
            pts = [pts[0] + a * r * .95, pts[0] + a * r * .65] + pts + [pts[-1] + b * q * .65, pts[-1] + b * q * .95]; raios = [r * .25, r * .75] + raios + [q * .75, q * .25]
        an = []
        for i, p in enumerate(pts):
            t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); lado = t.cross(V((0, 0, 1)))
            lado = lado.normalized() if lado.length > .05 else V((1, 0, 0)); cima = lado.cross(t).normalized()
            an.append([p + (lado * math.cos(2 * math.pi * j / n) + cima * achata * math.sin(2 * math.pi * j / n)) * raios[i] for j in range(n)])
        return s.aneis(an, mat)

    def cone(s, a, b, r, mat, meio=None, n=6):
        return s.tubo([a] + ([meio] if meio else []) + [b], [r] + ([r * .65] if meio else []) + [r * .06], mat, n, redondo=False)

    def bola(s, c, r, mat, n=10):
        c = V(c); return s.aneis([[c + V((math.cos(2 * math.pi * j / n) * math.sin(g) * r, math.sin(2 * math.pi * j / n) * math.sin(g) * r, -math.cos(g) * r)) for j in range(n)] for g in (math.pi * (i + .15) / 7.3 for i in range(8))], mat)

    def perfil(s, cortes, mat, base=(0, 0, 0)):
        """cortes (y, meia largura, z de cima, z de baixo), em anel de oito lados"""
        b = V(base); return s.aneis([[b + V((x * l, y, (c + d) / 2 + z * (c - d) / 2)) for x, z in ((1, -.5), (1, .4), (.55, 1), (-.55, 1), (-1, .4), (-1, -.5), (-.6, -1), (.6, -1))] for y, l, c, d in cortes], mat)

    def objeto(s, nome, col, k):
        me = bpy.data.meshes.new(nome); me.from_pydata([tuple(c * k for c in p) for p in s.v], [], s.f); me.polygons.foreach_set('material_index', s.m)
        for m in s.mats: me.materials.append(material(m))
        import bmesh
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(nome, me); col.objects.link(o); return o


def pescoco(n):
    """seis pontos em S, do peito a nuca, com o comprimento pedido: e a folga que deixa a cabeca avancar"""
    (x, y, z), alvo = CAB[n][0], CAB[n][4]; a = V((x * .5, 25, 78 if z > 90 else 73)); h = V((x, y, z))
    def pts(s):
        return [a, a + V((x * .15, -8 * s, (h.z - a.z) * .25 + 2 * s)), a + V((x * .3, -14 * s, (h.z - a.z) * .6 + 3 * s)), a + V((x * .4, -10 * s, (h.z - a.z) * .95 + 4 * s)), h + V((-x * .04, -10, 2 * s)), h]
    total = lambda p: sum((p[i + 1] - p[i]).length for i in range(5)); lo, hi = 0, 6
    for _ in range(40): s = (lo + hi) / 2; lo, hi = (s, hi) if total(pts(s)) < alvo else (lo, s)
    return pts(lo)


def cauda(n):
    f = (n - 4) / 3; x0 = f * 8; z0 = 47 - 5 * (n % 2); alto = (30, 12, 38, 20, 34, 9, 26)[n - 1]; xs = (0, .35, .75, 1.1, 1.35, 1.5, 1.55)
    ys = (-32, -47, -62, -78, -92, -104, -113); zs = (z0, z0 * .62, 14 - 4 * (n % 2), 7, 8 + alto * .1, alto * .55, alto); return [V((x0 + f * 6 * xs[i], ys[i] - (n % 3) * 3 * i / 6, zs[i])) for i in range(7)]


def cabeca(n):
    """cranio e mandibula com a nuca na origem e o focinho para +Y"""
    L = CAB[n][1]; c = f'C{n}'; m = Malha(); p = lambda x, y, z: (x * L, y * L, z * L)
    m.perfil([(y * L, l * L, a * L, b * L) for y, l, a, b in ((-.12, .14, .12, -.1), (.08, .25, .25, -.1), (.3, .27, .24, -.08), (.5, .19, .15, -.07), (.8, .13, .07, -.07), (1, .07, .01, -.06))], c)
    for l in (-1, 1):
        m.bola(p(l * .23, .38, .13), L * .04, 'OLHO', 6)
        for i in range(4): m.cone(p(l * (.17 - i * .025), .5 + i * .14, -.05), p(l * (.16 - i * .025), .5 + i * .14, -.16), L * .02, 'GARRA', n=4)
        if n in (1, 5, 7): q = {1: 1, 5: .75, 7: .7}[n]; m.cone(p(l * .18, .1, .2), p(l * (.3 if n == 1 else .2), .12 if n == 7 else -.1, .2 + .42 * q), L * .075 * q, 'GARRA', p(l * .4 * (1 if n != 5 else .7), -.05, .2 + .22 * q), 8)
        else:
            for i in range(3): m.cone(p(l * (.1 + .07 * i), .02, .2 - i * .08), p(l * (.16 + .12 * i), -.28, .36 - i * .14), L * .035, 'GARRA' if n in (2, 6) else c, n=5)
    if n == 1:
        for i in range(7): m.cone(p((i - 3) * .045, .04 - (i % 2) * .08, .22), p((i - 3) * .07, -.06 - (i % 2) * .08, .68 - abs(i - 3) * .05), L * .05, 'CRISTA', n=5)
    if n == 5: m.cone(p(0, .9, 0), p(0, 1.08, -.16), L * .085, 'LEQUE', p(0, 1.04, -.02))
    if n == 7:
        for l in (-1, 1):
            b = len(m.v); m.v += [p(l * .22, .1, 0)] + [p(l * (.22 + .34 * math.cos(g)), -.08, .34 * math.sin(g)) for g in (math.radians(a) for a in range(-60, 71, 26))]; k = m._k('LEQUE'); m.f += [(b, b + i, b + i + 1) for i in range(1, 6)]; m.m += [k] * 5
    j = Malha(); j.perfil([(y * L, l * L, a * L, b * L) for y, l, a, b in ((0, .2, 0, -.1), (.35, .18, -.01, -.1), (.7, .11, -.01, -.07), (.92, .06, 0, -.06))], c); j.perfil([(y * L, l * L, .012 * L, -.02 * L) for y, l in ((.1, .13), (.5, .12), (.8, .06))], 'BOCA')
    for l in (-1, 1):
        for i in range(3): j.cone(p(l * (.14 - i * .03), .45 + i * .17, -.02), p(l * (.13 - i * .03), .46 + i * .17, .08), L * .018, 'GARRA', n=4)
    if n == 1: j.cone(p(0, .82, -.04), p(0, .72, -.34), L * .06, 'GARRA')
    return m, j


def asa(l, aberta):
    """l = +1 direita dela. Mesmos pontos nos dois estados: o segundo vira a chave 'aberta'"""
    q = lambda x, y, z: V((l * x, y, z)); R, B = q(8, 8, 84), q(11, -16, 60)
    if aberta: W = q(46, 0, 122); D = [(q(88, -3, 133), q(128, -10, 110)), (q(82, -6, 108), q(108, -14, 80)), (q(62, -7, 94), q(70, -14, 62))]
    else: W = q(16, 4, 110); D = [(q(18, -36, 96), q(18.5, -78, 64)), (q(19, -32, 80), q(19.5, -70, 46)), (q(18, -20, 72), q(18.5, -50, 36))]
    curva = lambda a, b, c, t: a * (1 - t) ** 2 + (b * 2 - (a + c) / 2) * 2 * t * (1 - t) + c * t * t; m = Malha(); N = 8
    linhas = [[curva(W, a, b, i / N) for i in range(N + 1)] for a, b in D]; braco = [W.lerp(R, i / 4) for i in range(4)] + [R.lerp(B, i / 4) for i in range(5)]
    m.tubo([R, R.lerp(W, .5), W], (3.6, 2.6, 2.8), 'OSSO_ASA', 8); m.cone(W, W + q(1, 2, 8) , 1.8, 'GARRA')
    for c in linhas: m.tubo(c, [1.9 - 1.3 * i / N for i in range(N + 1)], 'OSSO_ASA', 6); m.cone(c[-1], c[-1] + (c[-1] - c[-2]).normalized() * 6, .9, 'GARRA')
    for a, b in zip(linhas, linhas[1:] + [braco]):
        g = len(m.v); k = m._k('MEMBRANA'); J = 4
        for i in range(N + 1):
            for j in range(J + 1): u = j / J; t = i / N * (1 - .16 * math.sin(math.pi * u)) * N; h = min(int(t), N - 1); m.v.append(tuple(a[h].lerp(a[h + 1], t - h).lerp(b[h].lerp(b[h + 1], t - h), u)))
        for i in range(N):
            for j in range(J): m.f.append((g + i * 5 + j, g + i * 5 + j + 1, g + (i + 1) * 5 + j + 1, g + (i + 1) * 5 + j)); m.m.append(k)
    return m


def limpa():
    for o in [o for o in bpy.data.objects if o.name.startswith('DRG_')]: bpy.data.objects.remove(o)
    for d in (bpy.data.meshes, bpy.data.armatures, bpy.data.shape_keys):
        if d is not bpy.data.shape_keys: [d.remove(x) for x in [x for x in d if x.name.startswith('DRG_') and not x.users]]


def soberana(altura=120):
    limpa(); s = bpy.context.scene; k = altura / 120; col = bpy.data.collections.get('DRG') or bpy.data.collections.new('DRG')
    if col.name not in s.collection.children: s.collection.children.link(col)
    ar = bpy.data.armatures.new('DRG_ARM'); arm = bpy.data.objects.new('DRG_ARM', ar); col.objects.link(arm); arm.show_in_front = True; ar.display_type = 'STICK'
    vl = bpy.context.view_layer; ativo = vl.objects.active; vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); E = ar.edit_bones
    def osso(nome, a, b, pai=None, junto=False):
        e = E.new(nome); e.head, e.tail = V(a) * k, V(b) * k; e.parent = E[pai] if pai else None; e.use_connect = junto; return e
    osso('RAIZ', (0, 0, 0), (0, 12, 0)); osso('QUADRIL', QUAD, (0, -10, 50), 'RAIZ'); osso('TRONCO_1', QUAD, MEIO, 'QUADRIL'); osso('TRONCO_2', MEIO, PEITO, 'TRONCO_1', True)
    esp = lambda p, l: (p[0] * l, p[1], p[2]); patas = {1: (1, OMBRO, COTOVELO, PULSO, 'TRONCO_2'), 2: (-1, OMBRO, COTOVELO, PULSO, 'TRONCO_2'), 3: (1, COXA, JOELHO, TORNOZELO, 'QUADRIL'), 4: (-1, COXA, JOELHO, TORNOZELO, 'QUADRIL')}
    for n, (l, a, b, c, pai) in patas.items(): osso(f'PERNA_{n}_1', esp(a, l), esp(b, l), pai); osso(f'PERNA_{n}_2', esp(b, l), esp(c, l), f'PERNA_{n}_1', True); osso(f'PATA_{n}', esp(c, l), V(esp(c, l)) + V((0, 10, 0)), f'PERNA_{n}_2')
    nec = {n: pescoco(n) for n in CAB}; cau = {n: cauda(n) for n in range(1, 8)}
    for n, p in nec.items():
        for i in range(5): osso(f'PESC_{n}_{i + 1}', p[i], p[i + 1], f'PESC_{n}_{i}' if i else 'TRONCO_2', i > 0)
        osso(f'CAB_{n}', p[5], p[5] + V((0, CAB[n][1], 0)), f'PESC_{n}_5'); j = p[5] + V((0, .08, -.09)) * CAB[n][1]; osso(f'MAND_{n}', j, j + V((0, CAB[n][1] * .9, 0)), f'CAB_{n}')
    for n, p in cau.items():
        for i in range(6): osso(f'CAUDA_{n}_{i + 1}', p[i], p[i + 1], f'CAUDA_{n}_{i}' if i else 'QUADRIL', i > 0)
    for n, l in ((1, 1), (2, -1)): osso(f'ASA_{n}', (8 * l, 8, 84), (16 * l, 4, 100), 'TRONCO_2')
    bpy.ops.object.mode_set(mode='OBJECT'); vl.objects.active = ativo; arm.select_set(False)

    def prende(m, nome, o_, base=None):
        o = m.objeto(nome, col, k); o.parent, o.parent_type, o.parent_bone = arm, 'BONE', o_; b = ar.bones[o_]
        o.matrix_parent_inverse = (b.matrix_local @ Matrix.Translation((0, b.length, 0))).inverted(); o.matrix_basis = Matrix.Translation(V(base or (0, 0, 0)) * k); return o
    m = Malha().bola(QUAD, 14.5, 'CORPO', 14).tubo([QUAD, MEIO], (14, 15), 'CORPO', 14); prende(m, 'DRG_CORPO_1', 'TRONCO_1')
    m = Malha().tubo([MEIO, (0, 8, 66), PEITO], (15, 18.5, 17.5), 'CORPO', 14)
    for i in range(7):      # placas de osso do peito, em volta da frente e por baixo
        g = math.radians((28, -2, -32)[i] if i < 3 else -61); c, R, w = V(PEITO).lerp(V(MEIO), max(0, i - 2) * .22), 19.4 - i * .3, math.radians(60 - i * 5)
        m.tubo([c + V((math.sin(x) * R, math.cos(x) * math.cos(g) * R, math.cos(x) * math.sin(g) * R - abs(math.sin(x)) * -4)) for x in (-w, -w / 2, 0, w / 2, w)], (1.4, 2.4, 3, 2.4, 1.4), 'PEITO', 8)
    for i in range(9): y = 12 - i * 2.2; m.cone((0, y, 80 - i * 1.4), (0, y - 7, 90 - i * 1.6 + (i % 2) * 3), 1.6, 'CAUDA')
    prende(m, 'DRG_CORPO_2', 'TRONCO_2')
    for n, (l, a, b, c, _) in patas.items():
        g = n < 3; a, b, c = (esp(q, l) for q in (a, b, c)); prende(Malha().tubo([a, b], (7.2, 5) if g else (9, 6), 'CORPO'), f'DRG_PERNA_{n}_1', f'PERNA_{n}_1')
        x = Malha().tubo([b, c], (5.2, 3.8) if g else (6, 4), 'CORPO')
        if g: x.cone(b, (b[0], b[1] - 11, b[2] + 8), 1.8, 'CRISTA')
        prende(x, f'DRG_PERNA_{n}_2', f'PERNA_{n}_2'); p = Malha().tubo([(0, -2, -4), (0, 5, -5)], (4, 3.6), 'CORPO', 8, .8)
        for d in (-1, -.33, .33, 1): e = V((d * 4.6, 12.5 - abs(d) * 2.5, -6)); p.tubo([(d * 2, 3, -5), (d * 3.6, 8, -4.6), e], (2, 1.7, 1.4), 'CORPO', 6); p.cone(e, e + V((d * .6, 5, -1.8)), 1.1, 'GARRA')
        prende(p, f'DRG_PATA_{n}', f'PATA_{n}', c)
    for n, p in nec.items():
        r0, r1 = (6.4, 4.6) if n == 1 else (4.4, 3)
        for i in range(5):
            x = Malha().tubo([p[i], p[i + 1]], (r0 + (r1 - r0) * i / 5, r0 + (r1 - r0) * (i + 1) / 5), f'C{n}'); c = p[i].lerp(p[i + 1], .5); t = (p[i + 1] - p[i]).normalized(); d = t.cross(V((1, 0, 0))); d = d if d.y < 0 or d.z > 0 and abs(d.y) < .3 else -d; x.cone(c + d * r1, c + d * (r1 + 5) - t * 4, 1.2, 'CRISTA' if n == 1 else f'C{n}'); prende(x, f'DRG_PESC_{n}_{i + 1}', f'PESC_{n}_{i + 1}')
        a, j = cabeca(n); prende(a, f'DRG_CAB_{n}', f'CAB_{n}', p[5]); prende(j, f'DRG_MAND_{n}', f'MAND_{n}', p[5] + V((0, .08, -.09)) * CAB[n][1])
    for n, p in cau.items():
        for i in range(6):
            x = Malha().tubo([p[i], p[i + 1]], (6 - i * .85, 5.15 - i * .85), 'CAUDA', 8); t = (p[i + 1] - p[i]).normalized()
            if i == 5:
                f = p[6]
                if n in (1, 4): x.bola(f + t * 3, 4, 'CAUDA', 8)
                elif n in (2, 6): x.cone(f, f + t * 14, 2.6, 'GARRA')
                else: [x.cone(f, f + t * 8 + V((d * 3, 0, 5)), 1.2, 'GARRA') for d in (-1, 0, 1)]
            prende(x, f'DRG_CAUDA_{n}_{i + 1}', f'CAUDA_{n}_{i + 1}')
    for n, l in ((1, 1), (2, -1)):
        o = prende(asa(l, False), f'DRG_ASA_{n}', f'ASA_{n}'); o.shape_key_add(name='recolhida'); c = o.shape_key_add(name='aberta'); c.data.foreach_set('co', [x * k for p in asa(l, True).v for x in p]); c.value = 0
    vazio = lambda nome, t: (lambda o: (col.objects.link(o), setattr(o, 'parent', arm), setattr(o, 'empty_display_size', t * k), setattr(o, 'empty_display_type', 'ARROWS'), o)[-1])(bpy.data.objects.new(nome, None))
    P = arm.pose.bones
    def segue(osso_, alvo, n, gira):
        c = P[osso_].constraints.new('IK'); c.target, c.chain_count, c.use_tail, c.iterations = alvo, n, True, 200; c = P[gira].constraints.new('COPY_ROTATION'); c.target = alvo
    for n in CAB: segue(f'PESC_{n}_5', vazio(f'DRG_ALVO_{n}', 6), 5, f'CAB_{n}')
    for n in patas: segue(f'PERNA_{n}_2', vazio(f'DRG_APOIO_{n}', 5), 2, f'PATA_{n}')
    arm['altura'] = altura; marca = bpy.data.objects.get('MARCA_SOBERANA')
    if marca:
        a = marca.matrix_world.translation; b = bpy.data.objects['MARCA_CAMINHO_PONTO_02'].matrix_world.translation; arm.location = (a.x, a.y, 0); arm.rotation_euler = (0, 0, math.atan2(b.y - a.y, b.x - a.x) - math.pi / 2); marca.hide_render = True; marca.hide_set(True)
    pose('quatro'); return arm


def asas(v):
    for n in (1, 2): bpy.data.objects[f'DRG_ASA_{n}'].data.shape_keys.key_blocks['aberta'].value = v


def pose(nome):
    """ponto de partida para animar. Os alvos ficam em metros, a partir do chao embaixo do corpo"""
    O = bpy.data.objects; arm = O['DRG_ARM']; k = arm['altura'] / 120; P = arm.pose.bones; em_pe = nome == 'erguida'
    for b in P: b.rotation_mode = 'XYZ'; b.rotation_euler = (0, 0, 0); b.location = (0, 0, 0)
    for n in CAB: P[f'MAND_{n}'].rotation_euler.x = math.radians(-24)
    if em_pe: P['QUADRIL'].location = (0, 0, 7 * k); P['TRONCO_1'].rotation_euler.x = math.radians(38); P['TRONCO_2'].rotation_euler.x = math.radians(14)
    for n, (p, L, lado, cai, _) in CAB.items():
        x, y, z = p
        if em_pe: x, y, z = (0, 26, 152) if n == 1 else (x * 1.25, y - 12, z + 28)
        O[f'DRG_ALVO_{n}'].location = (x * k, y * k, z * k); O[f'DRG_ALVO_{n}'].rotation_euler = (math.radians(cai if not em_pe else cai + 8), 0, math.radians(lado))
    for n in range(1, 5):
        l = 1 if n % 2 else -1; p = PULSO if n < 3 else TORNOZELO
        if em_pe and n < 3: p = (17, 30, 88)
        O[f'DRG_APOIO_{n}'].location = (l * p[0] * k, p[1] * k, p[2] * k); O[f'DRG_APOIO_{n}'].rotation_euler = (math.radians(60) if em_pe and n < 3 else 0, 0, 0)
    asas(1 if em_pe else 0); bpy.context.view_layer.update()


def referencia(altura=120):
    arm = soberana(altura); lugar, giro = arm.location.copy(), arm.rotation_euler.copy(); inv = arm.matrix_world.inverted(); dg = bpy.context.evaluated_depsgraph_get(); v, f, m, mats = [], [], [], []
    for o in sorted((o for o in bpy.data.objects if o.name.startswith('DRG_') and o.type == 'MESH'), key=lambda o: o.name):
        e = o.evaluated_get(dg); b = len(v); M = inv @ e.matrix_world; v += [tuple(M @ x.co) for x in e.data.vertices]
        for p in e.data.polygons:
            k = o.data.materials[p.material_index]
            if k not in mats: mats.append(k)
            f.append([b + i for i in p.vertices]); m.append(mats.index(k))
    limpa(); me = bpy.data.meshes.new('DRG_SOBERANA_REF'); me.from_pydata(v, [], f); [me.materials.append(k) for k in mats]; me.polygons.foreach_set('material_index', m); o = bpy.data.objects.new('DRG_SOBERANA_REF', me)
    bpy.data.collections['DRG'].objects.link(o); o.location, o.rotation_euler = lugar, giro; o['altura'] = altura; bpy.context.view_layer.update(); return o
