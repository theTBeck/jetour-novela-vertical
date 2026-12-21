"""Interiores da Infinity Tower (R07), todos a partir das fotos da Publicis Le Truc, de Nova York (pesquisa/referencias-visuais/ep01-letruc-*.jpg).

interiores() apaga e refaz so o que e daqui. Medidas em (a, b): metros para o norte e para o leste, no eixo comprido da torre, a partir do centro.
Cada movel e um objeto solto, sem pai ('movel'), com o numero do andar no nome: na queda ele gira com a torre; na cena 05, passa para a fisica.
"""
import bpy, bmesh, json, math
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

RAIZ = ''
EIXO, POCO = math.radians(334), (7.4, 43.6)
U, N = (math.sin(EIXO), math.cos(EIXO)), (math.cos(EIXO), -math.sin(EIXO)); GIRO = math.atan2(U[1], U[0])
APAGA = ('INT_PISO_', 'INT_HALL_', 'INT_CORREDOR', 'INT_ANTESSALA', 'INT_PASSAGEM_', 'INT_PRESIDENCIA', 'INT_LETRUC', 'INT_LOUNGE_', 'INT_FORRO', 'INT_SAGUAO', 'INT_ESCRITORIO_', 'FX_OBJ_')
CORES = dict(LARANJA=(.95, .2, .05), ROXO=(.3, .2, .48), ROXO_ESCURO=(.13, .05, .28), PRETO=(.025, .025, .03), PISO_ESCURO=(.06, .055, .055), CONCRETO=(.5, .47, .42), BRANCO=(.88, .88, .86), CINZA=(.42, .43, .45), TAPETE=(.68, .66, .62),
             VERDE=(.5, .78, .58), VERDE_ESCURO=(.08, .2, .13), AMARELO=(.95, .76, .03), PLANTA=(.12, .34, .12), LED=(1, .97, .88), TELA=(.05, .08, .12), MADEIRA=(.45, .27, .13), VIDRO=(.55, .72, .8, .22), CORTINA=(.45, .38, .5, .45))
C = (0, 0); COL = None


def piso(k): return .4 if k == 0 else 8 + 4.5 * (k - 1) if k < 33 else 152.0


def contorno(): return next(b['poligono'] for b in json.load(open(RAIZ + '/dados/cidade/predios.json', encoding='utf-8')) if b['id'] == 444)


def ab(p): x, y = p[0] - C[0], p[1] - C[1]; return x * U[0] + y * U[1], x * N[0] + y * N[1]


def material(nome):
    m = bpy.data.materials.get('PROVA_LT_' + nome)
    if m: return m
    c = CORES[nome]; c = c if len(c) == 4 else (*c, 1); m = bpy.data.materials.new('PROVA_LT_' + nome); m.diffuse_color = c
    if not m.node_tree: m.use_nodes = True
    no = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); no.inputs['Base Color'].default_value = c; no.inputs['Alpha'].default_value = c[3]; no.inputs['Roughness'].default_value = .15 if c[3] < 1 else .6
    if nome == 'LED': no.inputs['Emission Color'].default_value = c; no.inputs['Emission Strength'].default_value = 4
    if c[3] < 1: m.blend_method = 'BLEND'
    return m


class Malha:
    """junta formas simples numa malha so. Quem chama passa (a, b); por dentro, x vai para o norte e y para o oeste"""
    def __init__(s): s.v, s.f, s.m, s.mats = [], [], [], []

    def _mat(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)

    def extruda(s, fora, z0, z1, mat, furos=(), muda=None):
        """contorno (a, b) levantado de z0 a z1, com furos. muda(a, b, z) -> (a, b, z) deita ou entorta a peca"""
        aneis = [list(fora)] + [list(f) for f in furos]; k = s._mat(mat); n = sum(map(len, aneis)); base = len(s.v); muda = muda or (lambda a, b, z: (a, b, z))
        for z in (z0, z1):
            for an in aneis:
                for p in an: q = muda(p[0], p[1], z); s.v.append((q[0], -q[1], q[2]))
        for t in tessellate_polygon([[Vector((*p, 0)) for p in an] for an in aneis]): s.f += [tuple(base + i for i in t), tuple(base + n + i for i in t)]; s.m += [k, k]
        for an in aneis:
            q = len(an)
            for i in range(q): j = (i + 1) % q; s.f.append((base + i, base + j, base + n + j, base + n + i)); s.m.append(k)
            base += q
        return s

    def caixa(s, a, b, la, lb, z0, z1, mat, giro=0):
        c, d = math.cos(giro), math.sin(giro)
        return s.extruda([(a + x * c - y * d, b + x * d + y * c) for x, y in ((-la / 2, -lb / 2), (la / 2, -lb / 2), (la / 2, lb / 2), (-la / 2, lb / 2))], z0, z1, mat)

    def elipse(s, a, b, ra, rb, z0, z1, mat, n=24, furo=None):
        e = lambda x, y: [(a + x * math.cos(2 * math.pi * i / n), b + y * math.sin(2 * math.pi * i / n)) for i in range(n)]
        return s.extruda(e(ra, rb), z0, z1, mat, [e(*furo)] if furo else ())

    def arco(s, a, b, r0, r1, g0, g1, z0, z1, mat, n=14):
        g = [math.radians(g0 + (g1 - g0) * i / n) for i in range(n + 1)]
        return s.extruda([(a + r1 * math.cos(x), b + r1 * math.sin(x)) for x in g] + [(a + r0 * math.cos(x), b + r0 * math.sin(x)) for x in reversed(g)], z0, z1, mat)

    def objeto(s, nome, a, b, k, giro=0, movel=False, tipo=''):
        """tipo: pecas iguais usam a mesma malha"""
        chave = 'INT_M_TIPO_' + tipo if tipo else 'INT_M_' + nome; me = bpy.data.meshes.get(chave)
        if me and not (tipo and me.users): bpy.data.meshes.remove(me); me = None
        if not me:
            me = bpy.data.meshes.new(chave); me.from_pydata(s.v, [], s.f); me.polygons.foreach_set('material_index', s.m)
            for m in s.mats: me.materials.append(material(m))
            bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.update()
        o = bpy.data.objects.new(nome, me); o.location = (C[0] + U[0] * a + N[0] * b, C[1] + U[1] * a + N[1] * b, piso(k)); o.rotation_euler.z = GIRO - giro; o['andar'] = k; o['movel'] = movel
        if tipo: o['tipo'] = tipo
        COL.objects.link(o); return o


def portal(l, h, r, n=6, e=0):
    """contorno de porta de cantos redondos no alto, como as da Le Truc: largura l, altura h; e aumenta para fora"""
    l, h, r = l / 2 + e, h + e, r + e; c = [(l - r + r * math.cos(math.pi / 2 * i / n), h - r + r * math.sin(math.pi / 2 * i / n)) for i in range(n + 1)]
    return [(l, 0)] + c + [(-x, z) for x, z in reversed(c)] + [(-l, 0)]


def tunel(m, a0, a1, b, l, h, r, mat, ripa=.3, fundo=.12, casca=.1):
    """abobada de ripas ao longo de a, como nas fotos 26 (laranja) e 47 (roxo): ripa para dentro, sulco entre elas"""
    n = round((a1 - a0) / ripa); p = (a1 - a0) / n; ext = portal(l, h, r, e=fundo + casca)
    for i in range(n):
        for x0, x1, e in ((0, .6, 0), (.6, 1, fundo)): m.extruda(ext + portal(l, h, r, e=e)[::-1], a0 + p * (i + x0), a0 + p * (i + x1), mat, muda=lambda x, z, s: (s, b + x, z))


def moldura(m, a, b, l, h, r, g, prof, mat):
    """arco de porta: perfil de espessura g em volta do vao, virado para o norte"""
    m.extruda(portal(l, h, r, e=g) + portal(l, h, r)[::-1], -prof / 2, prof / 2, mat, muda=lambda x, z, s: (a + s, b + x, z))


# ---------- moveis, com a frente para o norte (+a)
def poltrona(cor): return Malha().elipse(0, 0, .42, .44, .04, .44, cor, 16).arco(0, 0, .42, .56, 50, 310, .04, .8, cor, 12)
def pufe(cor): return Malha().elipse(0, 0, .3, .3, .04, .42, cor, 14)
def mesinha(cor, r=.45): return Malha().elipse(0, 0, r, r, .42, .47, cor, 20).elipse(0, 0, .12, .12, .04, .42, cor, 10)
def mesa_cafe(): return Malha().elipse(0, 0, .42, .42, .72, .75, 'BRANCO', 20).elipse(0, 0, .04, .04, .06, .72, 'PRETO', 6).elipse(0, 0, .25, .25, .04, .06, 'PRETO', 12)
def banqueta(): return Malha().elipse(0, 0, .18, .18, .72, .77, 'BRANCO', 12).elipse(0, 0, .03, .03, .06, .72, 'CINZA', 6).elipse(0, 0, .2, .2, .04, .06, 'CINZA', 10)
def impressora(): return Malha().caixa(0, 0, .62, .68, .04, .75, 'BRANCO').caixa(0, 0, .6, .64, .75, 1.08, 'CINZA').caixa(.3, 0, .06, .5, .62, .68, 'PRETO')


def cadeira(m=None, a=0):
    return (m or Malha()).elipse(a, 0, .25, .26, .42, .5, 'CINZA', 12).arco(a, 0, .22, .27, 110, 250, .5, .95, 'CINZA', 6).elipse(a, 0, .05, .05, .07, .42, 'PRETO', 6).elipse(a, 0, .28, .28, .04, .07, 'PRETO', 10)


def fofa():
    """poltrona de gomos cinza, foto 30"""
    m = Malha().elipse(0, 0, .4, .42, .12, .46, 'CINZA', 16)
    for g in range(70, 291, 24): m.elipse(.5 * math.cos(math.radians(g)), .5 * math.sin(math.radians(g)), .13, .13, .04, .78, 'CINZA', 8)
    return m


def mesa_trabalho():
    """mesa branca, computador e cadeira, fotos 15 e 29"""
    m = Malha().caixa(0, 0, .8, 1.6, .71, .75, 'BRANCO').caixa(.22, 0, .04, .6, .85, 1.2, 'TELA').caixa(.22, 0, .12, .2, .75, .85, 'PRETO').caixa(-.12, 0, .16, .45, .75, .77, 'CINZA')
    for b in (-.6, .6): m.elipse(0, b, .2, .09, .04, .71, 'CINZA', 10)
    return cadeira(m, -.72)


def planta(la, lb, alto=1.6):
    """jardineira branca com folhas grandes, fotos 11, 12 e 23"""
    m = Malha().caixa(0, 0, la, lb, .04, .5, 'BRANCO'); n = max(1, round(la / .6))
    for i in range(n):
        a = -la / 2 + la * (i + .5) / n; m.elipse(a, 0, .03, .03, .5, .9, 'MADEIRA', 5)
        for j in range(7): g = j * 2 * math.pi / 7 + i; h = alto * (.7 + .3 * ((i * 7 + j * 3) % 5) / 4); r = min(.36, lb * .45, la / 2 - abs(a)); m.extruda([(a, 0), (a + r * math.cos(g - .5), r * math.sin(g - .5)), (a + r * math.cos(g + .5), r * math.sin(g + .5))], .7 + .05 * j, h, 'PLANTA')
    return m


def tapete(ra, rb, cor):
    n = 40; return Malha().extruda([(ra * (1 + .1 * math.sin(3 * t)) * math.cos(t), rb * (1 + .1 * math.cos(2 * t + .6)) * math.sin(t)) for t in (2 * math.pi * i / n for i in range(n))], .04, .06, cor)


def nuvem(ra, rb, z, furo=.62):
    """forro branco suspenso com anel de luz, foto 29"""
    x, y = ra * furo, rb * furo; return Malha().elipse(0, 0, ra, rb, z, z + .3, 'BRANCO', 36, (x, y)).elipse(0, 0, x, y, z - .04, z + .04, 'LED', 36, (x - .12, y - .12))


def cabine(l, c, h):
    """sala de vidro de cantos redondos e moldura preta, foto 30, com o vao da porta no lado leste"""
    r, m, P = .9, Malha(), []
    for x, y, g in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)): P += [(x * (l / 2 - r) + r * math.cos(math.radians(g + 15 * i)), y * (c / 2 - r) + r * math.sin(math.radians(g + 15 * i))) for i in range(7)]
    for p, q in zip(P, P[1:] + P[:1]):
        L, g = math.dist(p, q), math.atan2(q[1] - p[1], q[0] - p[0]); porta = L > 1.5 and p[1] > 0 and q[1] > 0
        for t0, t1 in ([(0, L / 2 - .55), (L / 2 + .55, L)] if porta else [(0, L)]):
            t = (t0 + t1) / 2 / L; a, b = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t; m.caixa(a, b, t1 - t0, .04, .12, h - .12, 'VIDRO', g).caixa(a, b, t1 - t0 + .02, .1, .04, .12, 'PRETO', g)
        m.caixa((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, L + .02, .1, h - .12, h, 'PRETO', g)
    return m


# ---------- andares
def andar33():
    W = lambda m, n, a, b, g=0, mv=False: m.objeto(n, a, b, 33, math.radians(g), mv); eb = ab(POCO)[1]
    # hall do elevador, em laranja; a divisoria de vidro o separa da presidencia, com uma porta
    m = Malha(); moldura(m, 25.1, eb, 1.8, 2.5, .4, .18, .1, 'PRETO'); moldura(m, 25.04, eb, 1.8, 2.5, .4, .05, .04, 'LED'); W(m, 'INT_HALL_33_PORTA', 0, 0)
    m = Malha()
    for a0, a1 in ((18.1, 20.2), (21.8, 24.5), (24.5, 27), (27, 29.2)): m.caixa((a0 + a1) / 2, 4.5, a1 - a0 - .06, .05, .12, 7.5, 'VIDRO').caixa(a0 + .04, 4.5, .07, .1, .04, 7.5, 'PRETO')
    W(m.caixa(21, 4.5, 1.6, .05, 2.6, 7.5, 'VIDRO').caixa(23.65, 4.5, 11.1, .1, 7.5, 7.56, 'PRETO'), 'INT_HALL_33_DIVISORIA', 0, 0)
    W(tapete(2.5, 1.6, 'LARANJA'), 'INT_HALL_33_TAPETE', 21.2, 13); W(poltrona('LARANJA'), 'INT_HALL_33_POLTRONA_01', 20.1, 13.4, -40, True); W(poltrona('LARANJA'), 'INT_HALL_33_POLTRONA_02', 22.6, 12.9, 200, True); W(pufe('LARANJA'), 'INT_HALL_33_PUFE', 21.4, 13.9, 0, True)
    # corredor da cena 02: 36 x 3 x 3 m, 18 m laranja (foto 26) e 18 m roxo (foto 47), portas pretas com filete de luz, piso escuro
    for i in range(12):
        a0 = 15 - 3 * i; m = Malha(); tunel(m, a0, a0 + 3, eb, 3, 3, .75, 'LARANJA' if i < 6 else 'ROXO'); W(m.caixa(a0 + 1.5, eb, 3, 3, .04, .06, 'PISO_ESCURO'), f'INT_CORREDOR_33_{i + 1:02d}', 0, 0)
    for i, a in enumerate((15, 9, 3, -3, -9, -15), 1):
        for lado, s in (('O', -1), ('L', 1)):
            b = eb + s * 1.54; m = Malha().caixa(a, b, 1.1, .1, .06, 2.2, 'PRETO').caixa(a, b, 1.21, .11, 2.2, 2.25, 'LED')
            for x in (-.58, .58): m.caixa(a + x, b, .05, .11, .06, 2.2, 'LED')
            W(m, f'INT_CORREDOR_33_PORTA_{i:02d}{lado}', 0, 0)
    for n, a, l, h in (('NORTE', 18.03, 3, 3), ('MEIO', 0, 2.97, 2.985), ('SUL', -18.03, 3, 3)): m = Malha(); moldura(m, a, eb, l, h, .75, .06, .06, 'LED'); W(m, f'INT_CORREDOR_33_ARCO_{n}', 0, 0)
    # antessala da Deise: forro baixo com anel de luz, balcao curvo e poltronas de gomos (fotos 29, 30 e 31)
    W(nuvem(6.2, 4.6, 3.3), 'INT_ANTESSALA_33_FORRO', -27, 3.2); W(tapete(3.1, 2.5, 'TAPETE'), 'INT_ANTESSALA_33_TAPETE', -32, 1.5)
    W(Malha().arco(0, 0, 1.5, 2.3, -55, 55, .04, 1, 'BRANCO').arco(0, 0, 1.42, 2.36, -55, 55, 1, 1.05, 'VERDE').caixa(1.75, .3, .04, .55, 1.15, 1.5, 'TELA').caixa(1.75, .3, .1, .15, 1.05, 1.15, 'PRETO'), 'INT_ANTESSALA_33_MESA_DEISE', -28, 4.5, 0, True)
    W(cadeira(), 'INT_ANTESSALA_33_CADEIRA_DEISE', -27.6, 4.5, 0, True)
    for i, (a, b, g) in enumerate(((-30.6, .3, 140), (-30.8, 3, -135), (-33.6, 3, -45), (-33.6, .2, 45)), 1): W(fofa(), f'INT_ANTESSALA_33_POLTRONA_{i:02d}', a, b, g, True)
    W(mesinha('BRANCO'), 'INT_ANTESSALA_33_MESINHA', -32.2, 1.6, 0, True)
    for i, (a, b, g, l, h) in enumerate(((-35.8, 4.6, 70, 1.6, 2.4), (-28.5, 11.6, 24, 2.4, 2.2), (-30.8, -6.6, -36, 2.4, 2)), 1): W(planta(l, .8, h), f'INT_ANTESSALA_33_PLANTA_{i:02d}', a, b, g, True)
    # parede branca e passagem preta que aperta (foto 36): a ultima porta antes da sala dele
    W(Malha().extruda([(-16.05, .04), (-6.55, .04), (-6.55, 7.55), (-16.05, 7.55)], -.1, .1, 'BRANCO', [[(-9.5 + x, z + .05) for x, z in portal(2.4, 2.95, .3)]], muda=lambda x, z, s: (-17 + s, x, z)), 'INT_PASSAGEM_33_PAREDE', 0, 0)
    m = Malha(); P = [(-20, 2.2, 2.85), (-18, 1.9, 2.65), (-16, 1.6, 2.45), (-14, 1.35, 2.3)]
    for (a0, l0, h0), (a1, l1, h1) in zip(P, P[1:]):
        f = lambda x, z, s, a0=a0, a1=a1, l0=l0, l1=l1, h0=h0, h1=h1: (a0 + (a1 - a0) * s, -9.5 + x * (l0 + (l1 - l0) * s), .04 + z * (h0 + (h1 - h0) * s))
        for c in (((-.56, 0), (-.5, 0), (-.5, 1.03), (-.56, 1.03)), ((.5, 0), (.56, 0), (.56, 1.03), (.5, 1.03)), ((-.5, 1), (.5, 1), (.5, 1.03), (-.5, 1.03))): m.extruda(c, 0, 1, 'PRETO', muda=f)
    m.extruda([(-20, -10.6), (-14, -10.17), (-14, -8.83), (-20, -8.4)], .04, .055, 'PISO_ESCURO')
    for a, l, h in P: m.caixa(a, -9.5 - l / 2 + .02, .06, .04, .05, h, 'LED').caixa(a, -9.5 + l / 2 - .02, .06, .04, .05, h, 'LED').caixa(a, -9.5, .06, l, h - .02, h + .02, 'LED')
    W(m, 'INT_PASSAGEM_33_TUNEL', 0, 0)
    # presidencia de Magaiver: estar laranja (41), mesa, sala de vidro (30), recanto roxo com cortina (43), plantas na janela (10 e 31)
    W(tapete(3, 2.3, 'LARANJA'), 'INT_PRESIDENCIA_33_TAPETE_LARANJA', -7.5, -12.8)
    for i, (a, b, g) in enumerate(((-9.4, -11.6, -35), (-9.4, -14, 35), (-5.6, -14, 145), (-5.6, -11.6, -145)), 1): W(poltrona('LARANJA'), f'INT_PRESIDENCIA_33_POLTRONA_LARANJA_{i:02d}', a, b, g, True)
    W(mesinha('LARANJA', .5), 'INT_PRESIDENCIA_33_MESINHA_LARANJA', -7.5, -12.8, 0, True)
    for i, b in enumerate((-11.3, -14.3), 1): W(pufe('AMARELO'), f'INT_PRESIDENCIA_33_PUFE_{i:02d}', -7.5, b, 0, True)
    tampo = [(.55 * math.cos(math.radians(g)), s * 1.45 + .55 * math.sin(math.radians(g))) for s, g0 in ((1, 0), (-1, 180)) for g in range(g0, g0 + 181, 15)]
    W(Malha().extruda(tampo, .7, .77, 'BRANCO').elipse(0, -1.2, .28, .28, .04, .7, 'CINZA').elipse(0, 1.2, .28, .28, .04, .7, 'CINZA').caixa(.1, .7, .04, .6, .85, 1.22, 'TELA').caixa(.1, .7, .12, .2, .77, .85, 'PRETO'), 'INT_PRESIDENCIA_33_MESA', 1.6, -13, 0, True)
    W(Malha().elipse(0, 0, .34, .36, .4, .52, 'PRETO', 16).arco(0, 0, .32, .42, 100, 260, .4, 1.25, 'PRETO', 8).elipse(0, 0, .06, .06, .08, .4, 'CINZA', 8).elipse(0, 0, .36, .36, .04, .08, 'CINZA', 12), 'INT_PRESIDENCIA_33_POLTRONA', 3.1, -13, 180, True)
    for i, b in enumerate((-12.2, -13.8), 1): W(cadeira(), f'INT_PRESIDENCIA_33_CADEIRA_{i:02d}', .4, b, 0, True)
    W(cabine(5.4, 4.6, 3.1), 'INT_PRESIDENCIA_33_SALA_VIDRO', 10.4, -12.6); W(Malha().elipse(0, 0, 1.3, .65, .71, .75, 'BRANCO', 28).elipse(0, 0, .3, .2, .04, .71, 'CINZA', 12), 'INT_PRESIDENCIA_33_MESA_REUNIAO', 10.4, -12.6, 0, True)
    for i, (a, b, g) in enumerate(((9.8, -11.5, -90), (11, -11.5, -90), (9.8, -13.7, 90), (11, -13.7, 90)), 1): W(cadeira(), f'INT_PRESIDENCIA_33_CADEIRA_REUNIAO_{i:02d}', a, b, g, True)
    W(tapete(3, 2.5, 'ROXO_ESCURO'), 'INT_PRESIDENCIA_33_TAPETE_ROXO', 21.9, -4.2)
    for i, (a, b, g) in enumerate(((20.3, -3, -40), (23.4, -3, -140), (21.9, -6.2, 90)), 1): W(poltrona('ROXO_ESCURO'), f'INT_PRESIDENCIA_33_POLTRONA_ROXA_{i:02d}', a, b, g, True)
    W(Malha().arco(0, 0, 1.2, 1.9, 60, 300, .04, .45, 'ROXO_ESCURO', 24).arco(0, 0, 1.75, 1.95, 60, 300, .45, .85, 'ROXO_ESCURO', 24).arco(0, 0, 2.1, 2.13, 75, 285, .04, 3.1, 'CORTINA', 24).elipse(0, 0, 2.3, 2.3, 3.1, 3.3, 'ROXO_ESCURO', 32, (1.5, 1.5)).elipse(0, 0, 1.5, 1.5, 3.12, 3.18, 'LED', 32, (1.4, 1.4)), 'INT_PRESIDENCIA_33_RECANTO_ROXO', 20.6, -13, 90)
    W(mesinha('ROXO_ESCURO'), 'INT_PRESIDENCIA_33_MESINHA_ROXA_01', 20.6, -13, 0, True); W(mesinha('ROXO_ESCURO'), 'INT_PRESIDENCIA_33_MESINHA_ROXA_02', 21.9, -4.2, 0, True)
    for i, (a, b, g) in enumerate(((-11, -16.4, -20), (-1.8, -18.3, -6), (7.6, -18.9, 2)), 1): W(planta(3.4, .7, 1.5), f'INT_PRESIDENCIA_33_PLANTA_{i:02d}', a, b, g, True)
    m = Malha()
    for i in range(92): m.caixa(-11.85 + .3 * i, -6.6, .18, .1, .04, 3.2, 'MADEIRA')
    W(m, 'INT_PRESIDENCIA_33_RIPAS', 0, 0)
    for i, (a, ra, rb, z) in enumerate(((-7.5, 3.6, 2.6, 5.6), (2, 3.4, 2.6, 6.2), (10.4, 3.6, 2.8, 5.6)), 1): W(nuvem(ra, rb, z), f'INT_PRESIDENCIA_33_FORRO_{i:02d}', a, -12.8)
    # cafe do lado leste (fotos 31, 41 e 42). De a -4 a 4 fica livre: e por ali que Magaiver salta na cena 04
    W(Malha().caixa(0, 0, 4.4, .9, .04, 1.02, 'VERDE').caixa(0, 0, 4.6, 1.1, 1.02, 1.08, 'BRANCO'), 'INT_LOUNGE_33_BALCAO', -9.5, 12.9, 0, True)
    for i in range(4): W(banqueta(), f'INT_LOUNGE_33_BANQUETA_{i + 1:02d}', -11 + i, 13.9, 0, True)
    for i, a in enumerate((7, 10.6, 14.2), 1):
        W(mesa_cafe(), f'INT_LOUNGE_33_MESA_{i:02d}', a, 13.4, 0, True)
        for j, (da, g) in enumerate(((-.85, 0), (.85, 180)), 1): W(cadeira(), f'INT_LOUNGE_33_CADEIRA_{i:02d}{j}', a + da, 13.4, g, True)
    W(planta(3.2, .7, 1.4), 'INT_LOUNGE_33_PLANTA_01', -8, 17.2, 5, True); W(planta(3.2, .7, 1.4), 'INT_LOUNGE_33_PLANTA_02', 9.8, 16.6, -5, True)


def escritorios(k, cor):
    """andar de trabalho: mesas brancas em bloco, plantas e anel de luz (fotos 23 e 29); um estar de uma cor so por andar"""
    r, n = math.radians, 0; W = lambda m, x, a, b, g=0, mv=False: m.objeto(f'INT_ESCRITORIO_{k:02d}_{x}', a, b, k, r(g), mv)
    for j, (a0, b0) in enumerate(((-10, -12), (0, -12.4), (10, -12.4), (-9.4, 11.9), (9, 11.9)), 1):
        for i in range(4):
            for s in (-1, 1): n += 1; mesa_trabalho().objeto(f'FX_OBJ_{k:02d}_{n:02d}', a0 + 1.65 * (i - 1.5), b0 + s * .42, k, r(-90 * s), True, 'mesa')
        W(nuvem(3.6, 1.9, 3.3, .75), f'LUZ_{j:02d}', a0, b0)
    for a, b in ((-15, -7), (-5, -7), (5, -7), (-15, 7), (0, 7), (15, 7)): n += 1; impressora().objeto(f'FX_OBJ_{k:02d}_{n:02d}', a, b, k, r(-90 if b < 0 else 90), True, 'impressora')
    W(tapete(2.6, 2.4, cor), 'TAPETE', 22, -8.2); W(mesinha(cor), 'MESINHA', 22, -8.2, 0, True)
    for i, (a, b, g) in enumerate(((20.4, -7, -40), (23.6, -7, -140), (22, -10.2, 90)), 1): W(poltrona(cor), f'POLTRONA_{i:02d}', a, b, g, True)
    for i, (a, b, g) in enumerate(((-24, -8, -36), (-30, 8, 24), (20, -16.6, 14)), 1): W(planta(2.4, .7, 2.1), f'PLANTA_{i:02d}', a, b, g, True)


def saguao():
    """terreo: arco preto na entrada, balcao verde, sofa branco curvo e o tunel laranja na porta do elevador"""
    W = lambda m, x, a, b, g=0, mv=False: m.objeto('INT_SAGUAO_00_' + x, a, b, 0, math.radians(g), mv); eb = ab(POCO)[1]
    m = Malha(); tunel(m, 21.9, 24.9, eb, 3, 3, .75, 'LARANJA'); m.caixa(23.4, eb, 3, 3, .04, .06, 'PISO_ESCURO'); moldura(m, 21.87, eb, 3, 3, .75, .06, .06, 'LED'); W(m, 'ELEVADOR', 0, 0)
    m = Malha(); moldura(m, 0, 0, 2.4, 2.8, .5, .14, .3, 'PRETO'); moldura(m, -.17, 0, 2.4, 2.8, .5, .05, .04, 'LED'); W(m, 'ENTRADA', 27.55, -.2, 19.9)
    W(Malha().caixa(0, 0, 1.1, 4.6, .04, 1.05, 'VERDE').caixa(0, 0, 1.3, 4.8, 1.05, 1.12, 'BRANCO'), 'BALCAO', 20.3, -5, 0, True)
    W(Malha().arco(0, 0, 1.4, 2.3, 100, 260, .04, .46, 'BRANCO').arco(0, 0, 2.1, 2.35, 100, 260, .46, .9, 'BRANCO'), 'SOFA', 21.5, -13, 60, True); W(mesinha('BRANCO'), 'MESINHA', 21.5, -13, 0, True); W(nuvem(3.2, 3, 4.6), 'FORRO', 21.8, -7)
    for i, (a, b, g) in enumerate(((14, -18, -2), (5.6, -19, 0), (.8, 17, 3)), 1): W(planta(3.4, .8, 2.2), f'PLANTA_{i:02d}', a, b, g, True)


def interiores():
    global C, COL
    P = contorno(); C = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))
    for o in [o for o in bpy.data.objects if o.name.startswith(APAGA)]: bpy.data.objects.remove(o, do_unlink=True)
    for nome in ('INT_PRESIDENCIA', 'INT_TORRE'):
        c = bpy.data.collections.get(nome)
        if c and not c.objects: bpy.data.collections.remove(c)
    COL = bpy.data.collections.new('INT_TORRE'); bpy.context.scene.collection.children.link(COL); p = ab(POCO); furo = [(p[0] + x, p[1] + y) for x, y in ((-2, -2), (2, -2), (2, 2), (-2, 2))]
    for k in (0, 28, 29, 30, 31, 33): Malha().extruda([ab(q) for i, q in enumerate(P) if q != P[i - 1]], 0, .04, 'CONCRETO', [furo]).objeto(f'INT_PISO_{k:02d}', 0, 0, k)
    saguao(); andar33()
    for k, cor in ((28, 'LARANJA'), (29, 'ROXO_ESCURO'), (30, 'VERDE_ESCURO'), (31, 'AMARELO')): escritorios(k, cor)
    print('INTERIORES', len(COL.objects), 'pecas,', sum(len(o.data.polygons) for o in COL.objects), 'faces')
