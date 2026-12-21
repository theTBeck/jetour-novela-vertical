"""Faria Lima em detalhe, trecho por trecho (R04).   import avenida; avenida.RAIZ = ...; avenida.trecho('N4')

Trechos, em metros ao norte do ponto zero: N4 1350-fim, N3 900-1350, N2 450-900, N1 0-450, S -592-0 (so rua, fachadas e transito).
Tudo do trecho fica na colecao FL_<trecho>. Rodar de novo apaga e refaz so ela. O bloco real de cada predio refeito vai para GUIA, escondido.
Lado: +1 = leste (pista que sobe para o norte), -1 = oeste. A pele de cada predio e um objeto so; nos que desabam, um por andar e face.
"""
import bpy, json, math, random
import numpy as np

RAIZ = ''
TRECHOS = dict(N4=(1350, 9999), N3=(900, 1350), N2=(450, 900), N1=(0, 450), S=(-9999, 0))
DESABA = {1774, 2790, 4703, 4526}          # resposta do Mestre, decisao 29
PASSO, PISO, GUIA_ALTO, TERREO, ANDAR, MODULO = 4, .05, .15, 5.0, 3.5, 3.0
VIAS = {'motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'residential', 'unclassified', 'living_street', 'motorway_link', 'trunk_link', 'primary_link', 'secondary_link', 'tertiary_link'}
CORES = dict(RUA=(.23, .23, .25, 1), CHAO=(.42, .42, .41, 1), CANTEIRO=(.45, .5, .42, 1), VIDRO=(.36, .5, .6, 1), VITRINE=(.6, .78, .85, .22), PEDRA=(.74, .71, .64, 1), ACO=(.22, .23, .25, 1), MIOLO=(.5, .49, .47, 1), FAIXA=(.85, .85, .82, 1), CICLOVIA=(.55, .27, .22, 1), CARRO_0=(.8, .8, .8, 1), CARRO_1=(.12, .12, .13, 1), CARRO_2=(.45, .12, .1, 1), ONIBUS=(.2, .35, .5, 1), PESSOA=(.85, .55, .3, 1), MADEIRA=(.45, .3, .18, 1))
_base = {}


# ---------- medidas
def le(n):
    if n not in _base: _base[n] = json.load(open(f'{RAIZ}/dados/cidade/{n}.json', encoding='utf-8'))
    return _base[n]


def _corrente(vias):
    ini = {tuple(w['linha'][0]): w for w in vias}; fins = {tuple(w['linha'][-1]) for w in vias}; w = min((w for w in vias if tuple(w['linha'][0]) not in fins), key=lambda w: w['linha'][0][1] * w['_n']); p, larg = [], []
    while w is not None:
        for a, b in zip(w['linha'], w['linha'][1:]):
            n = max(1, round(math.dist(a, b))); p += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]; larg += [w['pista']] * n
        w = ini.pop(tuple(w['linha'][-1]), None)
    return np.array(p), np.array(larg)


def eixo():
    """Uma linha a cada PASSO metros: s, ponto do eixo, rumo unitario (norte), normal (leste) e, por lado, (afastamento do centro da pista, largura)."""
    if 'eixo' in _base: return _base['eixo']
    fl = [w for w in le('ruas') if w['nome'] == 'Avenida Brigadeiro Faria Lima' and not w['tunel']]; pistas = {}
    for lado, n in ((1, 1), (-1, -1)):
        vs = [dict(w, _n=n) for w in fl if n * (w['linha'][-1][1] - w['linha'][0][1]) > 0]; p, l = _corrente(vs); pistas[lado] = (p[::n], l[::n])
    ida, volta = pistas[1][0], pistas[-1][0]; j = np.array([np.hypot(*(volta - q).T).argmin() for q in ida]); m = (volta[j] - ida) / 2; bom = np.nonzero((j > 0) & (j < len(volta) - 1))[0]; k = 15
    m[:bom[0]], m[bom[-1] + 1:] = m[bom[0]], m[bom[-1]]; m = ida + m          # nas pontas, onde uma pista acaba antes da outra
    cheio = np.vstack([np.repeat(m[:1], k, 0), m, np.repeat(m[-1:], k, 0)]); m = np.stack([np.convolve(cheio[:, c], np.ones(2 * k + 1) / (2 * k + 1), 'valid') for c in (0, 1)], 1)[k // 2:-(k // 2)]
    c = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(m, axis=0).T))]); c -= c[np.hypot(*m.T).argmin()]; out = []; s = np.arange(math.ceil(c[0] / PASSO), math.floor(c[-1] / PASSO) + 1) * PASSO
    P = np.stack([np.interp(s, c, m[:, j]) for j in (0, 1)], 1); T = np.stack([np.interp(s + 6, c, m[:, j]) - np.interp(s - 6, c, m[:, j]) for j in (0, 1)], 1); T /= np.hypot(*T.T)[:, None]; N = np.stack([T[:, 1], -T[:, 0]], 1); ant = {1: (10, 13.0), -1: (-10, 13.0)}
    for a, p, t, n in zip(s, P, T, N):
        d = {'real': {}}
        for lado, (q, l) in pistas.items():
            along, perto = (q - p) @ t, (q - p) @ n; ok = np.abs(along) < 1.5
            if ok.any(): i = np.where(ok, np.abs(along), 9).argmin(); ant[lado] = (float(perto[i]), float(l[i]))
            d[lado] = ant[lado]; d['real'][lado] = bool(ok.any())
        out.append(dict(s=int(a), p=p, t=t, n=n, pista=d))
    _base['eixo'] = out; return out


def posicao(x, y):
    """(metros ao norte, metros a leste do eixo)"""
    E = eixo(); P = _base.setdefault('eixo_p', np.array([e['p'] for e in E])); e = E[int(np.hypot(P[:, 0] - x, P[:, 1] - y).argmin())]; d = np.array((x, y)) - e['p']; return e['s'] + float(d @ e['t']), float(d @ e['n'])


def _arestas():
    if 'arestas' not in _base:
        a, b, i = [], [], []
        for q in le('predios'):
            if q['d_avenida'] < 150: p = q['poligono']; a += p; b += p[1:] + p[:1]; i += [q['id']] * len(p)
        _base['arestas'] = np.array(a), np.array(b), np.array(i)
    return _base['arestas']


def fachada(p, n, inicio=0.0, limite=50.0):
    """metros do ponto do eixo ate o primeiro contorno da base, na direcao n; None se nao houver ate o limite"""
    a, b, _ = _arestas(); u = b - a; w = a - p; den = n[0] * u[:, 1] - n[1] * u[:, 0]; den = np.where(abs(den) < 1e-9, 1e-9, den)
    t = (w[:, 0] * u[:, 1] - w[:, 1] * u[:, 0]) / den; k = (w[:, 0] * n[1] - w[:, 1] * n[0]) / den; ok = (t > inicio) & (t < limite) & (k >= 0) & (k <= 1); return float(t[ok].min()) if ok.any() else None


def dentro(x, y, p):
    c = False
    for (ax, ay), (bx, by) in zip(p, p[1:] + p[:1]):
        if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax: c = not c
    return c


def da_fila(nome):
    """predios da primeira fila com 15 m ou mais, deste trecho"""
    a, b = TRECHOS[nome]; out = []
    for q in le('predios'):
        if q['avenida'] and q['altura'] >= 15:
            x, y = np.mean(q['poligono'], 0)
            if a <= posicao(x, y)[0] < b: out.append(q)
    return out


def _cruza(x, y, folga=.5):
    if 'travessas' not in _base:
        s = [(*a, *b, w['pista'] / 2) for w in le('ruas') if w['classe'] in VIAS and not w['tunel'] and 'Faria Lima' not in w['nome'] for a, b in zip(w['linha'], w['linha'][1:])]; _base['travessas'] = np.array(s)
    s = _base['travessas']; a, v = s[:, :2], s[:, 2:4] - s[:, :2]; q = np.array((x, y)); k = np.clip(((q - a) * v).sum(1) / np.maximum((v ** 2).sum(1), 1e-9), 0, 1); return bool((np.hypot(*(q - a - v * k[:, None]).T) < s[:, 4] + folga).any())


# ---------- malha
class Malha:
    def __init__(self): self.v, self.f, self.m, self.mats = [], [], [], []

    def _mat(self, nome):
        if nome not in self.mats: self.mats.append(nome)
        return self.mats.index(nome)

    def prisma(self, p, z0, z1, mat):
        p = [tuple(map(float, q)) for q in p]; n, k = len(p), len(self.v)
        if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0: p.reverse()
        self.v += [(x, y, z0) for x, y in p] + [(x, y, z1) for x, y in p]; f = [tuple(range(k + n, k + 2 * n)), tuple(range(k + n - 1, k - 1, -1))] + [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)]
        self.f += f; self.m += [self._mat(mat)] * len(f)

    def caixa(self, o, u, n, u0, u1, n0, n1, z0, z1, mat):
        """o = ponto no chao; u = ao longo; n = para fora"""
        self.prisma([(o[0] + u[0] * a + n[0] * b, o[1] + u[1] * a + n[1] * b) for a, b in ((u0, n0), (u1, n0), (u1, n1), (u0, n1))], z0, z1, mat)

    def objeto(self, nome, col, centro=False):
        c = np.mean([np.min(self.v, 0), np.max(self.v, 0)], 0) if centro else np.zeros(3); me = bpy.data.meshes.new(nome); me.from_pydata([tuple(q) for q in np.array(self.v) - c], [], self.f)
        for n in self.mats: me.materials.append(material(n))
        me.polygons.foreach_set('material_index', self.m); me.update(); o = bpy.data.objects.new(nome, me); o.location = c; col.objects.link(o); return o


def material(nome):
    m = bpy.data.materials.get('PROVA_' + nome)
    if m: return m
    m = bpy.data.materials.new('PROVA_' + nome); c = CORES[nome]; m.diffuse_color = c; no = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m.node_tree else None
    if no: no.inputs['Base Color'].default_value = c; no.inputs['Alpha'].default_value = c[3]; no.inputs['Roughness'].default_value = .15 if nome in ('VIDRO', 'VITRINE') else .8
    return m


def copia(nome, malha, col, x, y, z, rumo):
    """rumo: vetor para onde a frente (+Y) aponta"""
    o = bpy.data.objects.new(nome, malha); o.location = (x, y, z); o.rotation_euler = (0, 0, math.atan2(-rumo[0], rumo[1])); col.objects.link(o); return o


def _modelo(nome, partes):
    me = bpy.data.meshes.get(nome)
    if me: return me
    m = Malha()
    for p in partes: m.caixa((0, 0), (1, 0), (0, 1), *p)
    t = bpy.data.collections.new('_modelo'); o = m.objeto(nome, t); me = o.data; me.name = nome; bpy.data.objects.remove(o); bpy.data.collections.remove(t); me.use_fake_user = True; return me


# ---------- partes do trecho
def rua(nome, E, col):
    pista, calc, cant = Malha(), Malha(), Malha(); z1 = PISO + GUIA_ALTO; abertos = {1: [], -1: []}
    for i, (a, b) in enumerate(zip(E, E[1:])):
        q = lambda e, d: e['p'] + e['n'] * d; quad = lambda d0, d1, e0=None, e1=None: [q(a, d0), q(a, d1), q(b, e1 if e1 is not None else d1), q(b, e0 if e0 is not None else d0)]; dentro_ = {}
        for lado in (1, -1):
            (ca, la), (cb, lb) = a['pista'][lado], b['pista'][lado]; nf = round(min(la, lb) / 3.25)
            for k in range(nf): pista.prisma(quad(ca - la / 2 + la * k / nf, ca - la / 2 + la * (k + 1) / nf, cb - lb / 2 + lb * k / nf, cb - lb / 2 + lb * (k + 1) / nf), 0, PISO, 'RUA')
            if i % 3 == 0:
                for k in range(1, nf): pista.prisma(quad(ca - la / 2 + la * k / nf - .07, ca - la / 2 + la * k / nf + .07, cb - lb / 2 + lb * k / nf - .07, cb - lb / 2 + lb * k / nf + .07), PISO, PISO + .012, 'FAIXA')
            fora = lado * (ca + lado * la / 2), lado * (cb + lado * lb / 2); dentro_[lado] = (ca - lado * la / 2, cb - lado * lb / 2); meio = (a['p'] + b['p']) / 2; n = a['n'] * lado; f = fachada(meio, n, max(fora)); f = max(f or 31.0, max(fora) + 1.5)
            x, y = meio + n * (max(fora) + 2.5); corta = _cruza(x, y); abertos[lado].append((a['s'], corta)); r = quad(lado * fora[0], lado * f, lado * fora[1], lado * f)
            if corta: pista.prisma(r, 0, PISO, 'RUA')
            else: calc.prisma(r, 0, z1, 'CHAO')
        oa, ob = dentro_[-1], dentro_[1]; x, y = (a['p'] + b['p']) / 2 + a['n'] * (oa[0] + ob[0]) / 2; r = quad(oa[0], ob[0], oa[1], ob[1])
        if _cruza(x, y): pista.prisma(r, 0, PISO, 'RUA')
        elif ob[0] - oa[0] > 1:
            cant.prisma(r, 0, z1, 'CANTEIRO'); ca, cb = (oa[0] + ob[0]) / 2, (oa[1] + ob[1]) / 2; cant.prisma(quad(ca - 1.5, ca + 1.5, cb - 1.5, cb + 1.5), z1, z1 + .02, 'CICLOVIA')
    pista.objeto('RUA_FL_' + nome, col); calc.objeto('RUA_CALCADA_' + nome, col)
    if cant.v: cant.objeto('RUA_CANTEIRO_' + nome, col)
    return abertos


def _modulo(m, des, o, u, n, u0, u1, z0, z1, j, terreo):
    """um modulo da pele, com a face de fora no contorno"""
    if terreo: m.caixa(o, u, n, u0 + .12, u1 - .12, -.12, -.04, z0, z1 - .9, 'VIDRO'); m.caixa(o, u, n, u0, u1, -.3, 0, z1 - .9, z1, 'PEDRA' if des in (1, 2) else 'ACO'); m.caixa(o, u, n, u0 - .12, u0 + .12, -.3, 0, z0, z1 - .9, 'PEDRA' if des in (1, 2) else 'ACO'); return
    if des == 0: m.caixa(o, u, n, u0 + .04, u1 - .04, -.1, 0, z0 + .04, z1 - .04, 'VIDRO'); m.caixa(o, u, n, u0 - .05, u0 + .05, -.1, .08, z0, z1, 'ACO')
    elif des == 1: m.caixa(o, u, n, u0, u1, -.3, 0, z0, z0 + 1, 'PEDRA'); m.caixa(o, u, n, u0 + .04, u1 - .04, -.2, -.12, z0 + 1, z1, 'VIDRO')
    elif des == 2: m.caixa(o, u, n, u0 + .01, u1 - .01, -.3, 0, z0 + .01, z1 - .01, 'PEDRA'); m.caixa(o, u, n, u0 + .65, u1 - .65, -.1, .04, z0 + 1, z1 - .6, 'VIDRO')
    else:
        m.caixa(o, u, n, u0 + .04, u1 - .04, -.2, -.1, z0 + .04, z1 - .04, 'VIDRO'); m.caixa(o, u, n, u0, u1, -.1, .1, z0 - .12, z0 + .12, 'ACO')
        if j % 2 == 0: m.caixa(o, u, n, u0 - .18, u0 + .18, -.1, .3, z0, z1, 'ACO')


def lados(p):
    p = [tuple(q) for q in p]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0: p.reverse()
    for a, b in zip(p, p[1:] + p[:1]):
        l = math.dist(a, b)
        if l > .3: u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); yield a, u, (u[1], -u[0]), l


def _encolhe(p, k):
    c = np.mean([np.min(p, 0), np.max(p, 0)], 0)
    if not dentro(*c, p): c = np.mean(p, 0)
    while k > .3:
        q = [tuple(c + (np.array(a) - c) * k) for a in p]
        if all(dentro(*((np.array(a) * j + np.array(b) * (4 - j)) / 4), p) for a, b in zip(q, q[1:] + q[:1]) for j in range(4)): return q
        k -= .1
    return None


def predio(b, col, loja=None):
    """pele, lajes e miolo no contorno e na altura da base. loja = (ponto, ao longo, para fora): abertura de 10 m no terreo"""
    p, h, i = b['poligono'], b['altura'], b['id']; des = random.Random(i).randrange(4); solto = i in DESABA; n = max(1, round((h - TERREO) / ANDAR)); alt = (h - TERREO) / n; niveis = [(0, TERREO)] + [(TERREO + alt * k, TERREO + alt * (k + 1)) for k in range(n)]
    base = next((q['altura'] for q in le('predios') if b['tipo'] == 'torre' and q['ref'] == b['ref'] and q['tipo'] == 'base'), 0); pele = {}; miolo = {}; nuc = _encolhe(p, .8); laje = _encolhe(p, .97) or p; L = list(lados(p)); u0 = max(L, key=lambda q: q[3])[1]; marq = Malha()
    for k, (z0, z1) in enumerate(niveis):
        m = miolo.setdefault(k if solto else 0, Malha()); m.prisma(laje, max(z0 - .3, 0) if k else 0, z0 if k else .1, 'MIOLO')
        if nuc and not (loja and k == 0): m.prisma(nuc, z0, z1 - .3, 'MIOLO')
        if k == len(niveis) - 1: m.prisma(laje, z1 - .35, z1 - .05, 'MIOLO')
        if z1 <= base: continue
        for a, u, fora, l in L:
            c, s = u[0] * u0[0] + u[1] * u0[1], u0[0] * u[1] - u0[1] * u[0]; face = round(math.atan2(s, c) / (math.pi / 2)) % 4; m = pele.setdefault((k, face) if solto else 0, Malha()); nm = max(1, round(l / MODULO)); w = l / nm
            for j in range(nm):
                if loja and k == 0:
                    x, y = a[0] + u[0] * w * (j + .5), a[1] + u[1] * w * (j + .5); d = np.array((x, y)) - loja[0]
                    if abs(d @ loja[1]) < 5 + w / 2 and abs(d @ loja[2]) < 1: continue
                _modulo(m, des, a, u, fora, w * j, w * (j + 1), z0, z1, j, k == 0)
            if k == 0 and not base and l > 4:
                x, y = a[0] + u[0] * l / 2, a[1] + u[1] * l / 2; d = posicao(x, y)[1]; e = posicao(x + fora[0], y + fora[1])[1]
                if abs(e) < abs(d) - .6 and abs(d) < 50: (pele.setdefault((0, face), Malha()) if solto else marq).caixa(a, u, fora, .3, l - .3, 0, 1.5, 4.15, 4.45, 'ACO')
    nome = f'CID_{i:04d}'
    if solto:
        for k, m in miolo.items(): m.objeto(f'{nome}_A{k + 1:02d}', col, True)
        for (k, face), m in pele.items(): m.objeto(f'{nome}_F{k + 1:02d}_{face}', col, True)
    else: miolo[0].objeto(nome + '_MIOLO', col); o = pele[0].objeto(nome + '_FACH', col); o['desenho'] = des
    if marq.v: marq.objeto(nome + '_MARQUISE', col)
    real = bpy.data.objects.get(nome)
    if real:
        for c in list(real.users_collection): c.objects.unlink(real)
        bpy.data.collections['GUIA'].objects.link(real); real.hide_render = real.hide_viewport = True


def lugar_da_loja(nome, lado, fila):
    """melhor frente de 10 m virada para a avenida, com 8 m de fundo livres dentro do predio"""
    melhor = None; a0, b0 = TRECHOS[nome]
    for b in fila:
        if b['id'] in DESABA or b['tipo'] == 'torre' or b['altura'] < 8: continue
        for a, u, fora, l in lados(b['poligono']):
            if l < 11: continue
            o = np.array(a) + np.array(u) * l / 2; u_, f = np.array(u), np.array(fora); s, d = posicao(*o)
            if d * lado < 0 or abs(d) > 48 or not a0 + 12 < s < b0 - 12: continue
            e = eixo()[min(range(len(eixo())), key=lambda k: abs(eixo()[k]['s'] - s))]; virada = -lado * float(f @ e['n'])
            if virada < .8 or (fachada(e['p'], e['n'] * lado) or 99) < abs(d) - 3 or _cruza(*(o + f * 3)): continue
            if not all(dentro(*(o + u_ * x - f * y), b['poligono']) for x in (-5.2, 0, 5.2) for y in (.3, 4, 8.3)): continue
            nota = virada * 10 - abs(d) * .2
            if melhor is None or nota > melhor[0]: melhor = (nota, b['id'], (o, u_, f))
    return melhor


def loja(nome, tipo, lugar, col, r):
    o, u, f = lugar; m, v = Malha(), Malha(); z = PISO + GUIA_ALTO; H = z + 4
    m.caixa(o, u, f, -5, 5, -8, 0, 0, z, 'MADEIRA'); m.caixa(o, u, f, -5, 5, -8.2, 0, H, H + .2, 'PEDRA'); m.caixa(o, u, f, -5.2, 5.2, -8.2, -8, 0, H, 'PEDRA')
    for x in (-5.2, 5): m.caixa(o, u, f, x, x + .2, -8, 0, 0, H, 'PEDRA')
    for k in range(3): v.caixa(o, u, f, -4.95 + 3 * k, -2.05 + 3 * k, -.1, -.04, z + .3, H, 'VITRINE'); m.caixa(o, u, f, -5 + 3 * k, -2 + 3 * k, -.2, 0, z, z + .3, 'ACO'); m.caixa(o, u, f, -2.05 + 3 * k, -1.95 + 3 * k, -.15, 0, z, H, 'ACO')
    v.caixa(o, u, f, 4.05, 4.95, -.1, -.04, z + 2.4, H, 'VITRINE'); v.caixa(o, u, f, 4.9, 4.96, -1.05, -.15, z, z + 2.35, 'VITRINE')
    m.caixa(o, u, f, -4.6, 2.4, -6.6, -6, z, z + 1.1, 'MADEIRA'); mesas = [(x, y) for y in (-1.9, -4.1) for x in (-3.6, -.9, 1.8)]
    for x, y in mesas: m.caixa(o, u, f, x - .4, x + .4, y - .4, y + .4, z + .7, z + .75, 'MADEIRA'); m.caixa(o, u, f, x - .06, x + .06, y - .06, y + .06, z, z + .7, 'ACO')
    if tipo == 'BAR': m.caixa(o, u, f, -4.6, 2.4, -7.95, -7.65, z + 1.2, z + 2.6, 'MADEIRA')
    s = m.objeto(f'INT_{tipo}_{nome}', col); v.objeto(f'INT_{tipo}_{nome}_VITRINE', col); s['frente'] = [*o, *f]
    gente = [(x + dx, y) for (x, y), dx in zip(mesas, (.8, -.8, .8, -.8, .8, -.8))] + [(-3.3, -5.4), (-.4, -5.4), (3.6, -3), (-1.5, -7.2)]
    return [(o + u * x + f * y, f if k != 9 and r.random() < .7 else -f) for k, (x, y) in enumerate(gente)]


def repoe_lojas(nome):
    """refaz so a cafeteria e o bar do trecho, no mesmo lugar, se tiverem sumido"""
    col = bpy.data.collections['FL_' + nome]; av = [b for b in le('predios') if b['avenida']]; feitas = []
    for lado, tipo in ((-1, 'CAFE'), (1, 'BAR')):
        if f'INT_{tipo}_{nome}' not in bpy.data.objects: loja(nome, tipo, lugar_da_loja(nome, lado, av)[2], col, random.Random(0)); feitas.append(tipo)
    return feitas


def carros(nome, E, col, r):
    tipos = {'ONIBUS': (12, _modelo('VEI_ONIBUS', [(-1.3, 1.3, -6, 6, .35, 3.2, 'ONIBUS'), (-1.31, 1.31, -5.6, 5.6, 1.5, 2.5, 'VIDRO')] + [(x, x + .3, y - .5, y + .5, 0, 1, 'ACO') for x in (-1.25, .95) for y in (-3.8, 3.6)]))}
    for c in range(3): tipos[c] = (4.5, _modelo(f'VEI_CARRO_{c}', [(-.9, .9, -2.25, 2.25, .3, .9, f'CARRO_{c}'), (-.8, .8, -1.5, .9, .9, 1.5, 'VIDRO')] + [(x, x + .22, y - .32, y + .32, 0, .64, 'ACO') for x in (-.88, .66) for y in (-1.4, 1.4)]))
    s0, s1 = E[0]['s'] + 8, E[-1]['s'] - 8; postos = []; n = {'CARRO': 0, 'ONIBUS': 0}; livre = lambda e, lado: e['pista']['real'][lado] and not _cruza(*(e['p'] + e['n'] * e['pista'][lado][0]), folga=2)
    for k in ['ONIBUS'] * 4 + [0, 1, 2, 0] * 10:
        comp, me = tipos[k]
        for _ in range(4000):
            lado = r.choice((1, -1)); s = r.uniform(s0, s1); i = min(range(len(E)), key=lambda j: abs(E[j]['s'] - s)); e = E[i]; c, l = e['pista'][lado]; nf = round(l / 3.25); faixa = nf - 1 if comp > 5 else r.randrange(nf)
            if livre(e, lado) and all(q[0] != lado or q[1] != faixa or abs(q[2] - s) > (q[3] + comp) / 2 + 2.5 for q in postos): break
        else: raise RuntimeError('nao coube o transito em ' + nome)
        postos.append((lado, faixa, s, comp)); d = c + lado * (-l / 2 + l * (faixa + .5) / nf); a, b = E[max(i - 1, 0)], E[min(i + 1, len(E) - 1)]
        t = (b['p'] + b['n'] * b['pista'][lado][0]) - (a['p'] + a['n'] * a['pista'][lado][0]); t = t / np.hypot(*t) * lado; x, y = e['p'] + e['n'] * d + e['t'] * (s - e['s']); q = 'ONIBUS' if k == 'ONIBUS' else 'CARRO'; copia(f'VEI_{q}_{nome}_{n[q]:02d}', me, col, x, y, PISO, t); n[q] += 1


def trecho(nome):
    """constroi um trecho da avenida; devolve um resumo"""
    col = bpy.data.collections.get('FL_' + nome) or bpy.data.collections.new('FL_' + nome); r = random.Random('FL_' + nome)
    if col.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(col)
    for o in list(col.objects): me = o.data; bpy.data.objects.remove(o); me.users == 0 and bpy.data.meshes.remove(me)
    for m in ('VEI_CARRO_0', 'VEI_CARRO_1', 'VEI_CARRO_2', 'VEI_ONIBUS', 'HUM_PESSOA', 'MOB_POSTE', 'MOB_SEMAFORO'):
        if m in bpy.data.meshes and not any(o.data and o.data.name == m for o in bpy.data.objects): bpy.data.meshes.remove(bpy.data.meshes[m])
    velha = bpy.data.objects.get('RUA_Avenida Brigadeiro Faria Lima')
    if velha: velha.hide_render = velha.hide_viewport = True
    a, b = TRECHOS[nome]; E = [e for e in eixo() if a <= e['s'] <= b + PASSO - 1]; abertos = rua(nome, E, col); fila = da_fila(nome); lojas = {}; gente = []
    if nome != 'S':
        for lado, tipo in ((-1, 'CAFE'), (1, 'BAR')):
            q = lugar_da_loja(nome, lado, [b for b in le('predios') if b['avenida']])
            if not q: raise RuntimeError(f'sem frente de 10 m para {tipo} em {nome}')
            lojas[q[1]] = q[2]; gente += loja(nome, tipo, q[2], col, r)
    for q in fila + [b for b in le('predios') if b['id'] in lojas and b not in fila]: predio(q, col, lojas.get(q['id']))
    for o in bpy.data.objects:          # arvore do laser que caiu dentro de uma loja
        if o.name.startswith('MOB_ARVORE'):
            for c, u, f in lojas.values():
                d = np.array(o.location[:2]) - c
                if abs(d @ u) < 7 and -10 < d @ f < 2: o.hide_render = o.hide_viewport = True
    carros(nome, E, col, r); z = PISO + GUIA_ALTO; ocup = []
    poste = _modelo('MOB_POSTE', [(-.09, .09, -.09, .09, 0, 10, 'ACO'), (-.06, .06, 0, 3, 9.8, 9.95, 'ACO'), (-.2, .2, 2.2, 3.2, 9.7, 9.8, 'FAIXA')]); sem = _modelo('MOB_SEMAFORO', [(-.08, .08, -.08, .08, 0, 5.6, 'ACO'), (-.06, .06, 0, 5, 5.45, 5.6, 'ACO'), (-.2, .2, 4.4, 4.8, 4.6, 5.5, 'ACO')]); np_, ns = 0, 0
    for lado in (1, -1):
        aberto = dict(abertos[lado]); ult = -1e9; ant = False
        for e in E[:-1]:
            c, l = e['pista'][lado]; q = e['p'] + e['n'] * (c + lado * (l / 2 + .6))
            if aberto[e['s']] != ant and (ant == (lado < 0)):      # boca do cruzamento, do lado de quem chega
                pe = q - e['t'] * lado * 2.5
                if not _cruza(*pe, folga=0): copia(f'MOB_SEMAFORO_{nome}_{ns:02d}', sem, col, *pe, z, -lado * e['n']); ns += 1; ocup.append(pe)
            ant = aberto[e['s']]
            if not ant and e['s'] - ult >= 35: copia(f'MOB_POSTE_{nome}_{np_:02d}', poste, col, *q, z, -lado * e['n']); np_ += 1; ult = e['s']; ocup.append(q)
    if nome != 'S':
        pessoa = _modelo('HUM_PESSOA', [(-.18, -.03, -.1, .1, 0, .82, 'ACO'), (.03, .18, -.1, .1, 0, .82, 'ACO'), (-.21, .21, -.12, .12, .82, 1.42, 'PESSOA'), (-.29, -.21, -.07, .07, .8, 1.4, 'PESSOA'), (.21, .29, -.07, .07, .8, 1.4, 'PESSOA'), (-.09, .09, -.1, .1, 1.46, 1.7, 'PESSOA'), (-.05, .05, -.05, .05, 1.42, 1.46, 'PESSOA')])
        arv = [np.array(t[:2]) for t in le('arvores') if t[3] < 45]; rua_ = []
        while len(rua_) < 40:
            lado = r.choice((1, -1)); e = r.choice(E[2:-2]); c, l = e['pista'][lado]; ini = abs(c) + l / 2; f = fachada(e['p'], e['n'] * lado, ini) or 31; f = min(f, ini + 12)
            if f < ini + 2.5: continue
            x = e['p'] + e['n'] * lado * r.uniform(ini + 1, f - 1) + e['t'] * r.uniform(-1.5, 1.5)
            if _cruza(*x, folga=1.5) or any(math.dist(x, q) < 1 for q in ocup + arv + [g[0] for g in rua_]) or any(dentro(*x, q['poligono']) for q in le('predios') if q['d_avenida'] < 60): continue
            rua_.append((x, e['t'] * r.choice((1, -1))))
        for k, (x, d) in enumerate(rua_ + gente): copia(f'HUM_RUA_{nome}_{k:02d}', pessoa, col, *x, z, d)
    return f'FL_{nome}: {len(fila)} fachadas | {len(col.objects)} objetos | {sum(len(o.data.polygons) for o in col.objects) // 1000} mil faces | {np_} postes | {ns} semaforos | lojas em {list(lojas)}'
