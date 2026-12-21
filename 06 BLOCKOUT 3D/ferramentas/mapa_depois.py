"""Mapa da destruicao: a cidade DEPOIS da passagem da Soberana, em volumes simples e coloridos.

classes()     {id do predio: classe}, medidas pelo caminho e pela area que o Mestre marcou no Google Earth
mapa()        apaga e refaz so a colecao DEPOIS (nomes DEP_*) e as camadas de vista ANTES e DEPOIS. Nada da cidade de antes e alterado.
mostra(nome)  troca a camada da janela: 'ANTES' ou 'DEPOIS'

Classes: CHAO (os quatro decididos), DESTRUIDO e PISOTEADO (altos e baixos que o Mestre marcou em vermelho na v017: dados/marcacoes), ATRAVESSADO (15 m ou mais, debaixo do caminho: de pe, com cerca de metade do volume; resposta do Mestre, 20/12/2026), ESMAGADO (baixo, debaixo do corpo), RASGADO (15 m ou mais, ao alcance do corpo),
SEM_VIDRO (15 m ou mais, no resto da area), DANIFICADO (baixo, no resto da area), INTACTO, TORRE (Infinity Tower, a empresa Atlas) e VIZINHO (New Century).
"""
import bpy, json, math, random
import numpy as np
from mathutils import Matrix, Vector
from mathutils.geometry import delaunay_2d_cdt
import avenida

RAIZ = ''
AREA = [(-1059, 1417), (-331, -153), (64, -15), (-824, 1537)]
CAMINHO = [(-898.5, 1377.3), (-877, 1358), (-302, 326), (-288, 55), (-31, 60)]
DECIDIDOS, TORRE, VIZINHO = {1774, 2790, 4703, 4526}, 444, 206
DEBAIXO, CORPO, ALCANCE, ALTO = 5, 23, 30, 15
ASA = 132          # meia envergadura das asas abertas (tabela de escala: 265 m de ponta a ponta)
PIVO, RUMO, TOPO = Vector((-4.6, 1.9, 48.5)), 230, 160
MEIO, INCLINA = 8, 66          # segunda quebra: 8 andares acima da primeira; inclinacao da parte do meio. A da ponta sai da conta, ate pousar no New Century
CORES = dict(CHAO=(.62, .07, .05), ATRAVESSADO=(.9, .22, .04), ESMAGADO=(.95, .48, .08), RASGADO=(.8, .12, .3), DESTRUIDO=(.45, .1, .62), PISOTEADO=(.66, .42, .8), SEM_VIDRO=(.95, .78, .15), DANIFICADO=(.86, .8, .55), INTACTO=(.5, .51, .53), TORRE=(.12, .42, .75), TORRE_LAJE=(.8, .85, .9), VIZINHO=(.2, .62, .38), ENTULHO=(.33, .28, .25), PISADA=(.1, .09, .09), CARRO=(.95, .95, .95), CARRO_ESMAGADO=(.85, .1, .05), VERDE=(.25, .33, .16))
for _k, _c in CORES.items(): avenida.CORES['DEP_' + _k] = (*_c, 1)


class Malha(avenida.Malha):
    def prisma(self, p, z0, z1, mat):
        """contorno recortado pode encostar nele mesmo; ai o tampo e o fundo saem em triangulos, para nenhum virar do avesso"""
        p = [tuple(map(float, q)) for q in p]; p = [q for i, q in enumerate(p) if math.dist(q, p[i - 1]) > 1e-4]
        if len(p) < 3: return
        if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0: p.reverse()
        n = len(p); giro = [(b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) for a, b, c in zip(p, p[1:] + p[:1], p[2:] + p[:2])]
        if min(giro) > -1e-6: return super().prisma(p, z0, z1, mat)
        v, _, f, *_ = delaunay_2d_cdt([Vector(q) for q in p], [], [list(range(n))], 1, 1e-4); k = len(self.v); w = k + 2 * n; q = len(v)
        self.v += [(x, y, z0) for x, y in p] + [(x, y, z1) for x, y in p] + [(a.x, a.y, z0) for a in v] + [(a.x, a.y, z1) for a in v]; faces = [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)]
        for t in f: faces += [tuple(w + q + i for i in t), tuple(w + i for i in reversed(t))]
        self.f += faces; self.m += [self._mat(mat)] * len(faces)


def _seg(p, a, b):
    L = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2; t = max(0, min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / L)); q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])); return math.dist(p, q), q


def perto(poly):
    """(distancia ao caminho, ponto do caminho mais perto)"""
    pts = [((a[0] * (6 - k) + b[0] * k) / 6, (a[1] * (6 - k) + b[1] * k) / 6) for a, b in zip(poly, poly[1:] + poly[:1]) for k in range(6)]
    return min(_seg(p, a, b) for p in pts for a, b in zip(CAMINHO, CAMINHO[1:]))


def centro(p): return sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)


def classes():
    out = {}; marca = {int(i) for i in json.load(open(f'{RAIZ}/dados/marcacoes/predios-marcados-v017.json'))}
    for b in avenida.le('predios'):
        i, p, alto = b['id'], b['poligono'], b['altura'] >= ALTO; d = perto(p)[0]
        if i in (TORRE, VIZINHO): c = 'TORRE' if i == TORRE else 'VIZINHO'
        elif i in DECIDIDOS: c = 'CHAO'
        elif alto and d < DEBAIXO: c = 'ATRAVESSADO'
        elif not alto and d < CORPO: c = 'ESMAGADO'
        elif i in marca: c = 'DESTRUIDO' if alto else 'PISOTEADO'
        elif not avenida.dentro(*centro(p), AREA): c = 'INTACTO'
        else: c = ('RASGADO' if d < ALCANCE else 'SEM_VIDRO') if alto else 'DANIFICADO'
        out[i] = c
    return out


def corta(p, n, k):
    """fica com a parte do poligono em que p.n >= k"""
    out = []
    for a, b in zip(p, p[1:] + p[:1]):
        da, db = a[0] * n[0] + a[1] * n[1] - k, b[0] * n[0] + b[1] * n[1] - k
        if da >= 0: out.append(tuple(a))
        if da * db < 0: t = da / (da - db); out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def monte(m, p, alto, n, r, mat='DEP_ENTULHO', cor=None, folga=6):
    """entulho: blocos tortos dentro do contorno, mais altos no meio"""
    c = centro(p); x0, x1, y0, y1 = min(q[0] for q in p) - folga, max(q[0] for q in p) + folga, min(q[1] for q in p) - folga, max(q[1] for q in p) + folga; raio = max(math.dist(c, q) for q in p) + folga; feitos = 0
    for _ in range(n * 30):
        if feitos == n: break
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); f = 1 - math.dist((x, y), c) / raio
        if f <= 0 or not avenida.dentro(c[0] + (x - c[0]) * .88, c[1] + (y - c[1]) * .88, p): continue
        bloco(m, (x, y, 0), (r.uniform(3, 9), r.uniform(2.5, 7), max(1.2, alto * f * r.uniform(.7, 1.3))), r, cor if cor and feitos % 3 == 0 else mat); feitos += 1


def bloco(m, c, lado, r, mat, tomba=14):
    M = Matrix.Translation(Vector((c[0], c[1], c[2] + lado[2] * .42))) @ Matrix.Rotation(r.uniform(0, math.tau), 4, 'Z') @ Matrix.Rotation(math.radians(r.uniform(-tomba, tomba)), 4, 'X') @ Matrix.Rotation(math.radians(r.uniform(-tomba, tomba)), 4, 'Y'); k = len(m.v)
    m.v += [tuple(M @ Vector((a * lado[0] / 2, b * lado[1] / 2, e * lado[2] / 2))) for a, b, e in ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))]
    m.f += [tuple(k + i for i in f) for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]; m.m += [m._mat(mat)] * 6


def rasga(m, p, h, alvo, mat, r, fundo=(2, 8), z0=0):
    """predio de pe, com a face virada para o alvo comida em profundidades diferentes; as lajes ficam para fora"""
    c = centro(p); d = math.dist(c, alvo) or 1; n = ((c[0] - alvo[0]) / d, (c[1] - alvo[1]) / d); beira = min(q[0] * n[0] + q[1] * n[1] for q in p); larg = max(q[0] * n[0] + q[1] * n[1] for q in p) - beira; z = z0; teto = min(fundo[1], larg * .45); piso = min(fundo[0], teto)
    while z < h - .5:
        t = min(z + 3.5, h); k = r.uniform(piso, teto) * (.5 + .7 * z / h); q = corta(p, n, beira + k)
        if len(q) > 2: m.prisma(q, z + .4, t, mat)
        q = corta(p, n, beira + k * r.uniform(.2, .7))
        if len(q) > 2: m.prisma(q, z, z + .4, 'DEP_ENTULHO')
        z = t


def viga(m, a, b, e, mat='ACO'):
    """barra de secao quadrada, de lado e, entre dois pontos"""
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); u = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized() * e / 2; w = d.cross(u); k = len(m.v)
    m.v += [tuple(p + u * x + w * y) for p in (a, b) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; m.f += [tuple(k + i for i in f) for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]; m.m += [m._mat(mat)] * 6


def _area(p): return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2 if len(p) > 2 else 0


def destroi(m, p, h, alvo, d, r, forca=(), mat='DEP_DESTRUIDO'):
    """predio marcado pelo Mestre: de pe, com golpes fundos do lado dela. Devolve (golpes, parte do volume que sobra).
    GARRA: quatro sulcos em diagonal; ASA: corte inclinado que leva o alto; PATA: a frente desaba em rampa; TALHO: a ponta da asa abre valas no telhado dos muito largos"""
    c = centro(p); L = math.dist(c, alvo) or 1; n = ((c[0] - alvo[0]) / L, (c[1] - alvo[1]) / L); g = math.radians(r.uniform(-28, 28)); na = (n[0] * math.cos(g) - n[1] * math.sin(g), n[0] * math.sin(g) + n[1] * math.cos(g)); u = (-n[1], n[0]); e = lambda v, q=p: [a[0] * v[0] + a[1] * v[1] for a in q]; b0, u0, u1, ba = min(e(n)), min(e(u)), max(e(u)), min(e(na)); larg, larga = min(max(e(n)) - b0, 55), min(max(e(na)) - ba, 55); golpes = []
    if h < 30: golpes.append('PATA' if d < 60 else 'ASA')
    else: golpes += ['GARRA'] * (d < 50 or r.random() < .35) + ['ASA'] * (d >= 50 or r.random() < .55)
    golpes += [g_ for g_ in forca if g_ not in golpes and g_ != 'FUNDO']; talhos = []
    if max(e(n)) - b0 > 70: golpes.append('TALHO'); v = (na[1], -na[0]); v = (v[0] * .8 + na[0] * .6, v[1] * .8 + na[1] * .6); a0, a1 = min(e(v)), max(e(v)); talhos = [(v, a0 + (a1 - a0) * f, r.uniform(6, 10)) for f in (.28, .52, .76)]
    zc = h * (r.uniform(.15, .35) if 'FUNDO' in forca else r.uniform(.4, .62)); sobe = larga * r.uniform(.6, .9) / (h - zc); fundo = min(larg * .45, r.uniform(7, 11) * (1.5 if 'FUNDO' in forca else 1)); esp = min(8.5, (u1 - u0) / 4.2); mao = r.uniform(u0 + esp * .6, max(u0 + esp * .6, u1 - esp * 3.6)); cai = r.choice((-1, 1)) * min(.28, (u1 - u0) * .3 / h); z = 0; vol = 0
    while z < h - .5:
        t = min(z + 3.5, h); q = p; corte = None
        if 'ASA' in golpes and t > zc: k = ba + (t - zc) * sobe + r.uniform(-.9, .9); q = corta(q, na, k); corte = (na, k)
        if 'PATA' in golpes: k = b0 + larg * (.12 + .5 * t / h) + r.uniform(-1.2, 1.2); q = corta(q, n, k); corte = (n, k)
        if len(q) < 3 or _area(q) < 6: z = t; continue
        partes = [q]
        if 'GARRA' in golpes and z > h * .1 and t < h * .97:
            f = b0 + fundo * r.uniform(.75, 1.15); frente = corta(q, (-n[0], -n[1]), -f); partes = [corta(q, n, f)]; ant = u0 - 1
            for i in range(4):
                x = mao + i * esp + cai * (z - h / 2); w = esp * .32 * r.uniform(.85, 1.2); s = corta(corta(frente, u, ant), (-u[0], -u[1]), -(x - w)) if x - w > ant and len(frente) > 2 else []; partes.append(s); ant = max(ant, x + w)
                o = (u[0] * x + n[0] * f, u[1] * x + n[1] * f)
                if r.random() < .3 and len(partes[0]) > 2 and avenida.dentro(o[0] + n[0] * .3, o[1] + n[1] * .3, partes[0]): viga(m, (*o, t - .5), (o[0] - n[0] * r.uniform(5, 9) + u[0] * r.uniform(-2, 2), o[1] - n[1] * r.uniform(5, 9) + u[1] * r.uniform(-2, 2), t - r.uniform(1, 5)), .45)
            partes.append(corta(frente, u, ant) if len(frente) > 2 else [])
        if talhos and t > h * .3:
            for v, k, w in talhos: w *= .45 + .7 * t / h; partes = [s for q_ in partes if len(q_) > 2 for s in (corta(q_, v, k + w + r.uniform(-1, 1)), corta(q_, (-v[0], -v[1]), -(k - w + r.uniform(-1, 1))))]
        for s in partes:
            if len(s) > 2 and _area(s) > .5: m.prisma(s, z + .4, t, mat); vol += _area(s) * (t - z)
        laje = corta(p, corte[0], corte[1] - r.uniform(.8, 3.5)) if corte else corta(p, n, b0 + fundo * r.uniform(.2, .6)) if 'GARRA' in golpes and z > h * .1 else p
        if talhos and t > h * .3: laje = []
        if len(laje) > 2: m.prisma(laje, z, z + .4, 'DEP_ENTULHO')
        if corte and len(q) > 2:
            v, k = corte; w = (-v[1], v[0]); borda = [a for a in q if abs(a[0] * v[0] + a[1] * v[1] - k) < .05]
            if len(borda) > 1:
                for _ in range(2): f = r.random(); o = [borda[0][i] + (borda[-1][i] - borda[0][i]) * f for i in (0, 1)]; l = r.uniform(3, 8); any(len(s) > 2 and avenida.dentro(o[0] + v[0] * .3, o[1] + v[1] * .3, s) for s in partes) and viga(m, (*o, t - .4), (o[0] - v[0] * l, o[1] - v[1] * l, t - .4 - r.uniform(0, 4)), .4)
        z = t
    for _ in range(int(min(34, 8 + (u1 - u0) / 3))):          # o que caiu fica ao pe da face dela
        x, y = r.uniform(u0, u1), b0 - r.uniform(-3, 7); lado = r.uniform(2, 5.5); bloco(m, (u[0] * x + n[0] * y, u[1] * x + n[1] * y, 0), (lado, lado * r.uniform(.5, 1), lado * r.uniform(.3, .7)), r, mat if r.random() < .4 else 'DEP_ENTULHO', 24)
    return golpes, vol / (_area(p) * h)


def pisoteia(m, p, h, r):
    """casa ou predio baixo marcado: parte em pe, parte afundada"""
    g = r.uniform(0, math.tau); n = (math.cos(g), math.sin(g)); v = [a[0] * n[0] + a[1] * n[1] for a in p]; a, b = min(v), max(v); k = a + (b - a) * r.uniform(.35, .6); k2 = a + (b - a) * r.uniform(.65, .85); q = corta(p, n, k)
    if len(q) > 2: m.prisma(q, 0, h * .55, 'DEP_PISOTEADO')
    q = corta(p, n, k2)
    if len(q) > 2: m.prisma(q, h * .55, h, 'DEP_PISOTEADO')
    for _ in range(int(max(3, min(40, _area(p) / 22)))):
        x, y = centro(p); s = r.uniform(a, k) - (x * n[0] + y * n[1]); w = r.uniform(-1, 1) * max(abs((c[0] - x) * -n[1] + (c[1] - y) * n[0]) for c in p) * .85; x, y = x + n[0] * s - n[1] * w, y + n[1] * s + n[0] * w
        if avenida.dentro(x, y, p): bloco(m, (x, y, 0), (r.uniform(2, 5), r.uniform(1.5, 4), r.uniform(.6, min(2.6, h * .5))), r, 'DEP_PISOTEADO' if r.random() < .3 else 'DEP_ENTULHO', 18)


def _gira(graus, ponto, novo=None):
    """rotacao da queda (rumo RUMO) em volta de um ponto, que pode ir para outro lugar"""
    u = math.radians(RUMO); return Matrix.Translation(novo or ponto) @ Matrix.Rotation(math.radians(graus), 4, Vector((-math.cos(u), math.sin(u), 0))) @ Matrix.Translation(-ponto)


def partes_da_torre():
    """contorno, andares, altura da segunda quebra e as matrizes do meio e da ponta. A ponta dobra pela borda de cima e desce ate afundar 3 m no New Century"""
    P = [tuple(q) for q in next(b['poligono'] for b in avenida.le('predios') if b['id'] == TORRE)]; V = next(b for b in avenida.le('predios') if b['id'] == VIZINHO); u = math.radians(RUMO); rumo = (math.sin(u), math.cos(u)); base = [0] + [8 + 4.5 * k for k in range(33)] + [TOPO]
    corte = next(z for z in base if z > PIVO.z - .01) + 4.5 * MEIO; G1 = _gira(INCLINA, PIVO); lado = min(p[0] * rumo[0] + p[1] * rumo[1] for p in P); c = centro(P); s = lado - (c[0] * rumo[0] + c[1] * rumo[1]); H = Vector((c[0] + rumo[0] * s, c[1] + rumo[1] * s, corte)); borda = [(a[0] + (b[0] - a[0]) * k / 4, a[1] + (b[1] - a[1]) * k / 4) for a, b in zip(P, P[1:] + P[:1]) for k in range(4)]
    def afunda(g):
        G = _gira(g, H, G1 @ H); q = [G @ Vector((x, y, z)) for x, y in borda for z in np.arange(corte, TOPO, 1.5)]; return max([V['altura'] - v.z for v in q if avenida.dentro(v.x, v.y, V['poligono'])] or [-99])
    g = 35.0
    while afunda(g) < 3 and g < 75: g += .25
    return P, base, rumo, corte, G1, _gira(g, H, G1 @ H), g


def torre_depois(col):
    """tres partes: o TOCO de pe (andares 1 a 9), o MEIO tombado e a PONTA, que dobra no meio do caminho e pousa no New Century. Em cada quebra, o aco da estrutura continua preso dos dois lados"""
    P, base, rumo, corte, G1, G2, g = partes_da_torre(); r = random.Random(TORRE); toco, meio, ponta, resto = (Malha() for _ in range(4)); dentro_ = avenida._encolhe(P, .985) or P
    for a, b in zip(base, base[1:]):
        if b <= PIVO.z + .01:
            if a > 38: rasga(toco, P, b, (PIVO.x + rumo[0] * 60, PIVO.y + rumo[1] * 60), 'DEP_TORRE', r, (3, 9), a)
            else: toco.prisma(P, a, a + .5, 'DEP_TORRE_LAJE'); toco.prisma(dentro_, a + .5, b, 'DEP_TORRE')
            continue
        m = meio if a < corte - .01 else ponta; q, l = dentro_, P; perto_ = min(abs(a - PIVO.z), abs(b - corte), abs(a - corte))
        if perto_ < 5:          # andar vizinho de uma quebra: roido em volta
            for _ in range(3): w = r.uniform(0, math.tau); n = (math.cos(w), math.sin(w)); v = [x * n[0] + y * n[1] for x, y in q]; q = corta(q, n, min(v) + (max(v) - min(v)) * r.uniform(.04, .16))
            l = q
        m.prisma(l, a, a + .5, 'DEP_TORRE_LAJE'); m.prisma(q, a + .5, b, 'DEP_TORRE')
    ponta.prisma(P, TOPO - .4, TOPO, 'DEP_TORRE_LAJE'); I = Matrix.Identity(4); largura = (-rumo[1], rumo[0]); c = centro(P); pos = [(p[0] - c[0]) * rumo[0] + (p[1] - c[1]) * rumo[1] for p in P]; lat = [(p[0] - c[0]) * largura[0] + (p[1] - c[1]) * largura[1] for p in P]
    for nome, z, A, B in (('ACO_1', PIVO.z, I, G1), ('ACO_2', corte, G1, G2)):
        aco = Malha(); n = 0; grade = {}
        for i in range(9):
            for j in range(9):
                f, k = min(pos) * .92 + (max(pos) - min(pos)) * .92 * i / 8, min(lat) * .92 + (max(lat) - min(lat)) * .92 * j / 8; x, y = c[0] + rumo[0] * f + largura[0] * k, c[1] + rumo[1] * f + largura[1] * k
                if not avenida.dentro(x, y, P): continue
                a, b = A @ Vector((x, y, z - 7)), B @ Vector((x, y, z + 7)); ea, eb = (A.to_3x3() @ Vector((0, 0, 1))), (B.to_3x3() @ Vector((0, 0, 1))); vao = (B @ Vector((x, y, z)) - A @ Vector((x, y, z))).length; t = 7 + vao * .4; c1, c2 = a + ea * t * 1.2, b - eb * t * 1.2; curva = [a * (1 - s) ** 3 + c1 * 3 * s * (1 - s) ** 2 + c2 * 3 * s * s * (1 - s) + b * s ** 3 for s in [w / 8 for w in range(9)]]
                if vao < 24 and not (vao > 14 and r.random() < .35): grade[i, j] = curva; n += 1; [viga(aco, p, q, .75) for p, q in zip(curva, curva[1:])]
                else:          # arrebentou: duas pontas soltas
                    for p, e_ in ((a, ea), (b, -eb)): f_ = p + e_ * r.uniform(9, 13); viga(aco, p, f_, .6); viga(aco, f_, f_ + e_ * 2 + Vector((r.uniform(-3, 3), r.uniform(-3, 3), -r.uniform(1, 4))), .6)
        for (i, j), q in grade.items():          # travessas: amarram as colunas vizinhas
            for v in ((i + 1, j), (i, j + 1)):
                if v in grade:
                    for s in (2, 4, 6): viga(aco, q[s], grade[v][s], .4)
                    viga(aco, q[2], grade[v][4], .3); viga(aco, q[6], grade[v][4], .3)
        o = aco.objeto('DEP_TORRE_' + nome, col); o['colunas_inteiras'] = n
    meio.v = [tuple(G1 @ Vector(v)) for v in meio.v]; ponta.v = [tuple(G2 @ Vector(v)) for v in ponta.v]
    for k, (d, s) in enumerate(((22, -14), (30, 9), (38, -4), (16, 20), (46, 15))): bloco(resto, (PIVO.x + rumo[0] * d - rumo[1] * s, PIVO.y + rumo[1] * d + rumo[0] * s, 0), (12, 9, 7), r, 'DEP_TORRE' if k % 2 else 'DEP_ENTULHO')
    toco.objeto('DEP_TORRE_TOCO', col); meio.objeto('DEP_TORRE_MEIO', col)['graus'] = INCLINA; ponta.objeto('DEP_TORRE_PONTA', col)['graus'] = g; resto.objeto('DEP_TORRE_BLOCOS', col)


def vizinho_depois(col):
    """de pe; so o alto, do lado da torre, afunda debaixo dela"""
    b = next(b for b in avenida.le('predios') if b['id'] == VIZINHO); p = [tuple(q) for q in b['poligono']]; m = Malha(); h = b['altura']; m.prisma(p, 0, h - 10.8, 'DEP_VIZINHO'); rasga(m, p, h, (PIVO.x, PIVO.y), 'DEP_VIZINHO', random.Random(VIZINHO), (2, 9), h - 10.8); m.objeto('DEP_VIZINHO', col)


def pisadas(col):
    m = Malha(); lado, falta = 1, 0.0
    for a, b in zip(CAMINHO, CAMINHO[1:]):
        L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); d = falta
        while d < L:
            x, y = a[0] + u[0] * d - u[1] * 15.5 * lado, a[1] + u[1] * d + u[0] * 15.5 * lado; m.prisma([(x + 8 * math.cos(g * math.tau / 10), y + 8 * math.sin(g * math.tau / 10)) for g in range(10)], .1, .4, 'DEP_PISADA'); lado = -lado; d += 28
        falta = d - L
    m.objeto('DEP_PISADAS', col)


def rua_depois(col):
    """carros, postes e arvores: debaixo do corpo, esmagados ou caidos; os outros carros da avenida, empurrados. Devolve as contagens"""
    m, r, n = Malha(), random.Random('rua'), dict(carros_esmagados=0, carros_empurrados=0, postes_no_chao=0, arvores_no_chao=0)
    for o in sorted((o for o in bpy.data.objects if o.name.startswith(('VEI_CARRO_', 'VEI_ONIBUS_', 'MOB_POSTE_', 'MOB_SEMAFORO_', 'MOB_ARVORE')) and not o.hide_render), key=lambda o: o.name):
        x, y, _ = o.location; perto_ = min(_seg((x, y), a, b)[0] for a, b in zip(CAMINHO, CAMINHO[1:])) < CORPO
        if o.name.startswith('VEI_'):
            comp = 12 if 'ONIBUS' in o.name else 4.5; n['carros_esmagados' if perto_ else 'carros_empurrados'] += 1; bloco(m, (x, y, .1), (1.9 if comp < 5 else 2.6, comp, .6 if perto_ else 1.5), r, 'DEP_CARRO_ESMAGADO' if perto_ else 'DEP_CARRO', 6)
        elif perto_: arv = 'ARVORE' in o.name; n['arvores_no_chao' if arv else 'postes_no_chao'] += 1; bloco(m, (x, y, .2), (2.5 if arv else .3, 9, 1.5 if arv else .3), r, 'DEP_VERDE' if arv else 'DEP_ENTULHO', 4)
    o = m.objeto('DEP_RUA', col)
    for k, v in n.items(): o[k] = v
    return n


def mapa():
    avenida.RAIZ = RAIZ; s = bpy.context.scene; col = bpy.data.collections.get('DEPOIS') or bpy.data.collections.new('DEPOIS')
    if col.name not in s.collection.children: s.collection.children.link(col)
    for o in [o for o in bpy.data.objects if o.name.startswith('DEP_')]:
        me = o.data; bpy.data.objects.remove(o)
        if not me.users: bpy.data.meshes.remove(me)
    C = classes(); junto = {k: Malha() for k in ('ESMAGADO', 'PISOTEADO', 'SEM_VIDRO', 'DANIFICADO', 'INTACTO')}
    for b in avenida.le('predios'):
        c, p, h, r = C[b['id']], [tuple(q) for q in b['poligono']], b['altura'], random.Random(b['id'])
        if c == 'CHAO': m = Malha(); area = abs(sum(a[0] * q[1] - q[0] * a[1] for a, q in zip(p, p[1:] + p[:1]))) / 2; monte(m, p, h * .15 + 3, int(max(14, min(160, area / 12))), r, cor='DEP_' + c); m.objeto(f'DEP_{c}_{b["id"]:04d}', col)
        elif c == 'RASGADO': m = Malha(); rasga(m, p, h, perto(p)[1], 'DEP_RASGADO', r); m.objeto(f'DEP_{c}_{b["id"]:04d}', col)
        elif c in ('DESTRUIDO', 'ATRAVESSADO'):
            d, alvo = perto(p); meio = c == 'ATRAVESSADO'; forca = ('ASA', 'GARRA', 'FUNDO') if meio else (); teto = .65 if meio else .9
            for k in range(60):          # nem arranhao (sobra mais que o teto), nem migalha (menos de 35%)
                m = Malha(); g, v = destroi(m, p, h, alvo, d, random.Random(b['id'] * 100 + k), forca, 'DEP_' + c)
                if .35 <= v <= teto: break
                if v > .9 and not meio: forca = ('ASA', 'GARRA')
            o = m.objeto(f'DEP_{c}_{b["id"]:04d}', col); o['golpes'] = '+'.join(g); o['sobra'] = v; o['distancia'] = d
        elif c == 'PISOTEADO': pisoteia(junto[c], p, h, r)
        elif c == 'ESMAGADO': monte(junto[c], p, 2.2, 7, r, cor='DEP_ESMAGADO', folga=2)
        elif c in junto: junto[c].prisma(p, 0, h, 'DEP_' + c)
    for k, m in junto.items(): m.objeto('DEP_' + k, col)
    torre_depois(col); vizinho_depois(col); pisadas(col); rua_depois(col)
    for n in [o.name for o in bpy.data.objects if o.name.startswith(('RUA_FL_', 'RUA_CALCADA_', 'RUA_CANTEIRO_'))] + ['MARCA_CAMINHO_LINHA']:
        if n not in col.objects: col.objects.link(bpy.data.objects[n])
    camadas(); return C


def camadas():
    """ANTES mostra a cidade inteira; DEPOIS, so o mapa, as ruas e o horizonte"""
    s = bpy.context.scene; a = s.view_layers.get('ANTES')
    if not a: a = s.view_layers[0]; a.name = 'ANTES'
    d = s.view_layers.get('DEPOIS') or s.view_layers.new('DEPOIS')
    def anda(lc, f):
        for x in lc.children: f(x); anda(x, f)
    anda(a.layer_collection, lambda x: setattr(x, 'exclude', True) if x.name in ('DEPOIS', 'DRG_POSICOES') else None); ficam = {'DEPOIS', 'RUA', 'CID_HORIZONTE', 'DRG', 'DRG_POSICOES'}
    anda(d.layer_collection, lambda x: setattr(x, 'exclude', x.name not in ficam and not any(y.name in ficam for y in x.children)))


def mostra(nome): bpy.context.window.view_layer = bpy.context.scene.view_layers[nome]
