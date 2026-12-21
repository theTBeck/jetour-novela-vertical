"""Base da cidade do blockout: predios, ruas, arvores e vista de cima, em metros, com origem na Infinity Tower.

Uso (Python do Blender 5.3):
  python -I base_da_cidade.py <pasta 06 BLOCKOUT 3D> [metros reais em volta da torre, alem do circulo; padrao 600]
Le:    dados/laser-2017/*.laz · dados/overture/*.json · dados/google-open-buildings/*.json · dados/osm/ruas.json
Grava: dados/cidade/{predios,ruas,arvores,resumo}.json · dados/cidade/vista-de-cima.png
"""
import sys, json, math, struct, glob, time, zlib, collections
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = sys.argv[1]
EXTRA = float(sys.argv[2]) if len(sys.argv) > 2 else 600.0
sys.path.insert(0, RAIZ + '/ferramentas/bibliotecas')
import laspy
import numpy as np

TORRE, CENTRO, RAIO = (-23.5875247, -46.6796441), (-23.58276, -46.68506), 1030.0
CEL, BORDA, CHAO = .5, 60, 5.0
TERREO, BLOCO_MIN, ALTO_TORRE = 4.0, 40, .6
PISTA = {'trunk': 13.0, 'motorway': 12.0}
FAIXA, CALCADA = 3.3, 3.0
# Predios que quebram perto da camera: o contorno do mapa esta fora do lugar, entao sai do laser. nome: (altura minima em metros, quanto o retangulo precisa preencher; acima de 1 nunca vira retangulo)
DO_LASER = {'Infinity Tower': (85, 1.1), 'Edifício New Century': (40, .75)}

# Erros do mapa vistos na foto aerea, em cima da pista da Faria Lima. (primeiro canto do bloco, quantos cantos ficam; 0 = nao existe predio ali)
CORRIGE = [((-814.29, 1320.61), 4), ((-938.3, 1417.16), 0)]


def corrige(blocos):
    """tira ou apara os blocos de CORRIGE; os numeros dos outros nao mudam"""
    for canto, n in CORRIGE:
        b = min(blocos, key=lambda b: math.dist(b['poligono'][0], canto))
        if math.dist(b['poligono'][0], canto) > 1: continue
        if n: b['poligono'] = b['poligono'][:n]
        else: blocos.remove(b)
    return blocos


def utm(la, lo, lon0=-45):
    a = 6378137; f = 1 / 298.257223563; e = f * (2 - f); ep = e / (1 - e); k0 = .9996
    p = math.radians(la); l = math.radians(lo - lon0)
    n = a / math.sqrt(1 - e * math.sin(p) ** 2); t = math.tan(p) ** 2; c = ep * math.cos(p) ** 2; q = l * math.cos(p)
    m = a * ((1 - e / 4 - 3 * e * e / 64 - 5 * e ** 3 / 256) * p - (3 * e / 8 + 3 * e * e / 32 + 45 * e ** 3 / 1024) * math.sin(2 * p)
             + (15 * e * e / 256 + 45 * e ** 3 / 1024) * math.sin(4 * p) - (35 * e ** 3 / 3072) * math.sin(6 * p))
    return (k0 * n * (q + (1 - t + c) * q ** 3 / 6 + (5 - 18 * t + t * t + 72 * c - 58 * ep) * q ** 5 / 120) + 500000,
            k0 * (m + n * math.tan(p) * (q * q / 2 + (5 - t + 9 * c + 4 * c * c) * q ** 4 / 24
                                         + (61 - 58 * t + t * t + 600 * c - 330 * ep) * q ** 6 / 720)) + 1e7)


TX, TY = utm(*TORRE); CX, CY = (a - b for a, b in zip(utm(*CENTRO), (TX, TY)))
X0, Y0 = min(CX - RAIO, -EXTRA) - BORDA, min(CY - RAIO, -EXTRA) - BORDA
LADO = math.ceil((max(CX + RAIO - X0, CY + RAIO - Y0, EXTRA - X0, EXTRA - Y0) + BORDA) / 10) * 10
N, N5 = int(LADO / CEL), int(LADO / CHAO)


def na_area(x, y, folga=0):
    return (np.hypot(x - CX, y - CY) < RAIO + folga) | (np.hypot(x, y) < EXTRA + folga)


def local(la, lo):
    e, n = utm(la, lo); return e - TX, n - TY


def ler_laser():
    teto = np.full(N * N, -np.inf, 'f4'); copa = teto.copy(); topo = teto.copy(); cor = np.zeros((N * N, 3), 'u2')
    soma = np.zeros(N5 * N5); qtd = np.zeros(N5 * N5)
    for arq in sorted(glob.glob(RAIZ + '/dados/laser-2017/*.laz')):
        with laspy.open(arq) as r:
            h = r.header
            if h.mins[0] - TX > X0 + N * CEL or h.maxs[0] - TX < X0 or h.mins[1] - TY > Y0 + N * CEL or h.maxs[1] - TY < Y0:
                continue
            for p in r.chunk_iterator(3_000_000):
                x = np.asarray(p.x) - TX - X0; y = np.asarray(p.y) - TY - Y0; k = np.asarray(p.classification)
                ok = (x >= 0) & (y >= 0) & (x < N * CEL) & (y < N * CEL)
                x, y, k, z = x[ok], y[ok], k[ok], np.asarray(p.z)[ok].astype('f4')
                i = (y / CEL).astype('i8') * N + (x / CEL).astype('i8')
                np.maximum.at(teto, i[k == 6], z[k == 6]); np.maximum.at(copa, i[k == 5], z[k == 5])
                g = k == 2; j = np.minimum((y[g] / CHAO).astype('i8'), N5 - 1) * N5 + np.minimum((x[g] / CHAO).astype('i8'), N5 - 1)
                soma += np.bincount(j, z[g], N5 * N5); qtd += np.bincount(j, minlength=N5 * N5)
                o = np.argsort(z, kind='stable'); rgb = np.stack([np.asarray(p.red)[ok], np.asarray(p.green)[ok], np.asarray(p.blue)[ok]], 1)
                m = z[o] >= topo[i[o]]; topo[i[o][m]] = z[o][m]; cor[i[o][m]] = rgb[o][m]
    chao = np.where(qtd >= 2, soma / np.maximum(qtd, 1), np.nan).reshape(N5, N5)
    while np.isnan(chao).any():
        q = np.pad(chao, 1, constant_values=np.nan)
        v = np.stack([q[1 + a:N5 + 1 + a, 1 + b:N5 + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)]); bom = np.isfinite(v)
        chao = np.where(np.isnan(chao) & bom.any(0), np.where(bom, v, 0).sum(0) / np.maximum(bom.sum(0), 1), chao)
    g = np.kron(chao, np.ones((int(CHAO / CEL),) * 2))[:N, :N]
    alt = lambda a: np.where(np.isfinite(a.reshape(N, N)), a.reshape(N, N) - g, 0).astype('f4')
    return alt(teto), alt(copa), chao, cor.reshape(N, N, 3)


def anel(wkb):
    b = bytes.fromhex(wkb); e = '<' if b[0] else '>'; t = struct.unpack(e + 'I', b[1:5])[0] & 0xff; o = 5
    if t == 6:
        o = 9; e = '<' if b[o] else '>'; o += 5
    o += 4; n = struct.unpack(e + 'I', b[o:o + 4])[0]; o += 4
    v = struct.unpack(e + f'{2 * n}d', b[o:o + 16 * n]); p = [local(v[i + 1], v[i]) for i in range(0, 2 * n, 2)]
    return np.array(p[:-1] if p[0] == p[-1] else p)


def area(p): return abs(float(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))) / 2


def mascara(p):
    i0 = max(int((p[:, 0].min() - X0) / CEL), 0); i1 = min(int((p[:, 0].max() - X0) / CEL) + 1, N)
    j0 = max(int((p[:, 1].min() - Y0) / CEL), 0); j1 = min(int((p[:, 1].max() - Y0) / CEL) + 1, N)
    if i1 <= i0 or j1 <= j0: return None
    a, b = np.meshgrid(X0 + (np.arange(i0, i1) + .5) * CEL, Y0 + (np.arange(j0, j1) + .5) * CEL); d = np.zeros(a.shape, bool)
    for (ax, ay), (bx, by) in zip(p, np.roll(p, -1, 0)):
        if ay != by: d ^= ((ay > b) != (by > b)) & (a < (bx - ax) * (b - ay) / (by - ay) + ax)
    return slice(j0, j1), slice(i0, i1), d


def simplifica(p, tol):
    def dp(a):
        if len(a) < 3: return a
        v = a[-1] - a[0]; l = np.hypot(*v); w = a - a[0]
        d = np.abs(v[0] * w[:, 1] - v[1] * w[:, 0]) / l if l else np.hypot(w[:, 0], w[:, 1]); k = int(d.argmax())
        return np.vstack([dp(a[:k + 1])[:-1], dp(a[k:])]) if d[k] > tol else np.array([a[0], a[-1]])
    k = int(np.hypot(*(p - p[0]).T).argmax()); return np.vstack([dp(p[:k + 1])[:-1], dp(np.vstack([p[k:], p[:1]]))[:-1]])


def contorno(cels, lado, tol=1.5, cabe=.75):
    """Celulas (linha, coluna) de lado `lado` -> retangulo, se ele couber bem; senao, contorno simplificado."""
    q = np.array([(X0 + (c + .5) * lado, Y0 + (l + .5) * lado) for l, c in cels]); melhor = None
    for g in range(0, 90, 2):
        s, c = math.sin(math.radians(g)), math.cos(math.radians(g)); u = q[:, 0] * c + q[:, 1] * s; v = -q[:, 0] * s + q[:, 1] * c
        r = (u.min() - lado / 2, u.max() + lado / 2, v.min() - lado / 2, v.max() + lado / 2); a = (r[1] - r[0]) * (r[3] - r[2])
        if melhor is None or a < melhor[0]: melhor = (a, r, s, c)
    a, r, s, c = melhor
    if len(q) * lado * lado / a >= cabe:
        return np.array([(u * c - v * s, u * s + v * c) for u, v in ((r[0], r[2]), (r[1], r[2]), (r[1], r[3]), (r[0], r[3]))])
    z = set(map(tuple, cels)); prox = collections.defaultdict(list)
    for l, c in z:
        for viz, ini, fim in (((l - 1, c), (c, l), (c + 1, l)), ((l, c + 1), (c + 1, l), (c + 1, l + 1)),
                              ((l + 1, c), (c + 1, l + 1), (c, l + 1)), ((l, c - 1), (c, l + 1), (c, l))):
            if viz not in z: prox[ini].append(fim)
    lacos = []
    while prox:
        ini = next(iter(prox)); p = [ini]; at = prox[ini].pop()
        if not prox[ini]: del prox[ini]
        while at != ini:
            p.append(at); n = prox[at].pop()
            if not prox[at]: del prox[at]
            at = n
        lacos.append(np.array(p, float))
    p = max(lacos, key=area) * lado + (X0, Y0); p = simplifica(p, tol)
    return p if len(p) >= 3 else None


def encaixa(p, teto, minimo=3.0):
    """Desloca o contorno ate 12 m para casar com o telhado do laser (mapa tracado em foto inclinada sai do lugar)."""
    r = mascara(p)
    if r is None: return p, 0.0
    j, k, d = r; v = teto[j, k][d]; v = v[v > 2]
    alvo = max(minimo, .5 * float(np.percentile(v, 90))) if v.size > 20 else minimo
    l, c = np.nonzero(d); l = l[::2] + j.start; c = c[::2] + k.start
    lim = int((12 if alvo > 7 else 4) / CEL); melhor = (0, 0, 0); zero = 0
    for a in range(-lim, lim + 1, 2):
        for b in range(-lim, lim + 1, 2):
            y, x = l + a, c + b; ok = (y >= 0) & (y < N) & (x >= 0) & (x < N); s = np.count_nonzero(teto[y[ok], x[ok]] > alvo) / len(l)
            if a == b == 0: zero = s
            s -= .0015 * math.hypot(a, b)
            if s > melhor[0]: melhor = (s, b, a)
    s, b, a = melhor; move = math.hypot(a, b) * CEL
    return (p + (b * CEL, a * CEL), move) if s - zero > .06 and s > .6 else (p, 0.0)


def corta(linha, folga):
    """Pedacos da linha que ficam dentro da area construida."""
    out, at = [], []
    for a, b in zip(linha[:-1], linha[1:]):
        a, b = np.array(a, float), np.array(b, float); n = max(int(np.hypot(*(b - a)) // 10), 1)
        for q in (a + (b - a) * np.arange(n + 1)[:, None] / n):
            if na_area(q[0], q[1], folga):
                if not at or np.hypot(*(q - at[-1])) > .05: at.append(q)
            elif len(at) > 1: out.append(at); at = []
            else: at = []
    if len(at) > 1: out.append(at)
    return [[[round(float(v), 2) for v in q] for q in simplifica_aberta(np.array(l), .05)] for l in out]


def simplifica_aberta(a, tol):
    if len(a) < 3: return a
    v = a[-1] - a[0]; l = np.hypot(*v); w = a - a[0]; d = np.abs(v[0] * w[:, 1] - v[1] * w[:, 0]) / l if l else np.hypot(w[:, 0], w[:, 1]); k = int(d.argmax())
    return np.vstack([simplifica_aberta(a[:k + 1], tol)[:-1], simplifica_aberta(a[k:], tol)]) if d[k] > tol else np.array([a[0], a[-1]])


def regioes(m, h, salto, minimo):
    """Agrupa celulas vizinhas cuja altura difere menos que `salto` metros."""
    vis = ~m; out = []
    for l, c in zip(*np.nonzero(m)):
        if vis[l, c]: continue
        vis[l, c] = True; pilha = [(l, c)]; cels = []
        while pilha:
            a, b = pilha.pop(); cels.append((a, b))
            for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= x < m.shape[0] and 0 <= y < m.shape[1] and not vis[x, y] and abs(h[x, y] - h[a, b]) < salto:
                    vis[x, y] = True; pilha.append((x, y))
        if len(cels) >= minimo: out.append(cels)
    return out


def abre(m):
    v = lambda a, f: f.reduce([a[1 + i:a.shape[0] - 1 + i, 1 + j:a.shape[1] - 1 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)])
    return np.pad(v(np.pad(v(m, np.logical_and), 1), np.logical_or), 1)


def eixo_avenida(vias):
    seg = []
    for w in vias:
        if 'Brigadeiro Faria Lima' not in w['nome']: continue
        for a, b in zip(w['linha'][:-1], w['linha'][1:]):
            a, b = np.array(a), np.array(b); l = np.hypot(*(b - a)); n = max(int(l // 5), 1)
            seg += [(*(a + (b - a) * (k + .5) / n), *((b - a) / max(l, 1e-6))) for k in range(n)]
    s = np.array(seg); lado = s[:, 2:] @ s[0, 2:]; ida, volta = s[lado > 0], s[lado < 0]; e = []
    for q in ida:
        d = np.hypot(volta[:, 0] - q[0], volta[:, 1] - q[1]); k = d.argmin()
        if d[k] < 45: e.append(((q[0] + volta[k, 0]) / 2, (q[1] + volta[k, 1]) / 2))
    e = np.array(e); return e[na_area(e[:, 0], e[:, 1])]


def tira_da_pista(arv, vias):
    """O laser da o topo da copa, e nao o tronco: arvore perto da avenida ou da torre que caiu na pista vai para 1 m alem do meio-fio."""
    s = np.array([(*a, *b, w['pista'] / 2) for w in vias if not w['tunel'] for a, b in zip(w['linha'][:-1], w['linha'][1:])]); a, v, meia = s[:, :2], s[:, 2:4] - s[:, :2], s[:, 4]
    l2 = np.maximum((v ** 2).sum(1), 1e-9); out = []; movidas = fora = 0
    for x, y, h, da in arv:
        if da >= 45 and math.hypot(x, y) >= 260: out.append([x, y, h, da]); continue
        q = np.array([x, y])
        for volta in range(4):
            k = np.clip(((q - a) * v).sum(1) / l2, 0, 1); d = q - (a + v * k[:, None]); dist = np.hypot(d[:, 0], d[:, 1]); i = int((dist - meia).argmin())
            if dist[i] >= meia[i] + .7: break
            e = d[i] / dist[i] if dist[i] > .05 else np.array([-v[i, 1], v[i, 0]]) / math.sqrt(l2[i]); q = q + e * (meia[i] + 1 - dist[i]); movidas += volta == 0
        else: fora += 1; continue
        out.append([round(float(q[0]), 1), round(float(q[1]), 1), h, da])
    return out, movidas, fora


def main():
    t0 = time.time(); H, COPA, chao, cor = ler_laser()
    yy, xx = np.mgrid[0:N, 0:N]; circ = na_area(X0 + (xx + .5) * CEL, Y0 + (yy + .5) * CEL); del yy, xx
    vias = []
    for w in json.load(open(RAIZ + '/dados/osm/ruas.json', encoding='utf-8'))['elements']:
        t = w.get('tags', {}); k = t.get('highway')
        if w.get('type') != 'way' or not k: continue
        fx = int(str(t.get('lanes') or (4 if k in PISTA else 2)).split(';')[0])
        for linha in corta([local(g['lat'], g['lon']) for g in w['geometry']], 40):
            vias.append(dict(id=w['id'], nome=t.get('name', ''), classe=k, faixas=fx, mao_unica=t.get('oneway') == 'yes',
                             ponte=t.get('bridge') == 'yes', tunel=t.get('tunnel') == 'yes', pista=PISTA.get(k, round(max(fx, 2) * FAIXA, 1)),
                             calcada=CALCADA, linha=linha))
    eixo = eixo_avenida(vias); blocos = []; dentro = np.zeros((N, N), bool); H1 = H[:N // 2 * 2, :N // 2 * 2].reshape(N // 2, 2, N // 2, 2).max((1, 3))
    sat = {(round(p['x'], 2), round(p['y'], 2)): p.get('g') for p in json.load(open(glob.glob(RAIZ + '/dados/google-open-buildings/*.json')[0], encoding='utf-8'))}

    def por(p, alt, fonte, origem, tipo='corpo', nome=None, ref=None):
        m = p.mean(0); da = min(np.hypot(eixo[:, 0] - q[0], eixo[:, 1] - q[1]).min() for q in p)
        blocos.append(dict(id=len(blocos) + 1, nome=nome, tipo=tipo, fonte=fonte, altura=round(float(alt), 1), origem_altura=origem, ref=ref,
                           avenida=bool(da < 40), d_torre=round(float(np.hypot(*m))), d_avenida=round(float(da)), poligono=[[round(float(v), 2) for v in q] for q in p]))

    movidos, do_laser = [], {}
    for i, p in enumerate(json.load(open(glob.glob(RAIZ + '/dados/overture/*.json')[0], encoding='utf-8'))):
        a = anel(p['wkb'])
        if area(a) < 12: continue
        if p['nome'] in DO_LASER:
            minimo, cabe = DO_LASER[p['nome']]; x, y = a.mean(0); j, k = (slice(int((c - 50 - o) / CEL), int((c + 50 - o) / CEL)) for c, o in ((y, Y0), (x, X0)))
            m = np.zeros((N, N), bool); m[j, k] = H[j, k] > minimo; t = max(regioes(m, H, 1e9, 400), key=len); a = contorno(t, CEL, .7, cabe); do_laser[p['nome']] = round(len(t) * CEL * CEL)
        else:
            a, mv = encaixa(a, H); movidos += [mv] if mv else []
        r = mascara(a)
        if r is None: continue
        j, k, d = r; dentro[j, k] |= d; v = H[j, k][d]; v = v[v > 2]; cob = v.size / max(d.sum(), 1); g = sat.get((round(p['x'], 2), round(p['y'], 2))) or 0
        fonte = 'openstreetmap' if 'OpenStreetMap' in p['f'] else 'google' if 'Google' in p['f'] else 'microsoft'
        if cob >= .3 and v.size >= 8:
            alto, meio = float(np.percentile(v, 90)), float(np.percentile(v, 50))
            if p['h'] and p['h'] - alto > 10: por(a, p['h'], fonte, 'mapa (obra depois de 2017)', nome=p['nome'], ref=i)
            elif alto >= 25 and meio < ALTO_TORRE * alto:
                m1 = np.zeros((N // 2, N // 2), bool); l, c = np.nonzero(d & (H[j, k] >= ALTO_TORRE * alto)); m1[(l + j.start) // 2, (c + k.start) // 2] = True
                partes = [t for t in regioes(m1, H1, 1e9, BLOCO_MIN)]; baixa = v[v < ALTO_TORRE * alto]
                por(a, np.median(baixa), fonte, 'laser 2017', 'base' if partes else 'corpo', p['nome'], i)
                for t in partes:
                    q = contorno(t, 1.0)
                    if q is not None: por(q, np.percentile([H1[x] for x in t], 75), fonte, 'laser 2017', 'torre', p['nome'], i)
            else: por(a, alto, fonte, 'laser 2017', nome=p['nome'], ref=i)
        elif p['h']: por(a, p['h'], fonte, 'mapa', nome=p['nome'], ref=i)
        elif p['n']: por(a, p['n'] * 3.2, fonte, 'andares do mapa x 3,2 m', nome=p['nome'], ref=i)
        else: por(a, max(g - 15 if g > 40 else g, TERREO), fonte, 'satelite 2023' if g > TERREO else 'padrao de 4 m', nome=p['nome'], ref=i)
    n_mapa = len(blocos)
    d1 = dentro[:N // 2 * 2, :N // 2 * 2].reshape(N // 2, 2, N // 2, 2).any((1, 3)); c1 = circ[:N // 2 * 2, :N // 2 * 2].reshape(N // 2, 2, N // 2, 2).all((1, 3))
    for t in regioes(abre((H1 > 3) & ~d1 & c1), H1, 2.5, BLOCO_MIN):
        q = contorno(t, 1.0)
        if q is not None: por(q, np.percentile([H1[x] for x in t], 75), 'laser 2017', 'laser 2017')

    R = np.zeros((N, N), 'f4')
    for b in blocos:
        r = mascara(np.array(b['poligono']))
        if r: j, k, d = r; R[j, k] = np.where(d, np.maximum(R[j, k], b['altura']), R[j, k])
    alto = (H > 8) & circ; ok = alto & (R > 5); erro = np.abs(R - H)[ok]
    cel = int(7 / CEL); n7 = N // cel; arv = []
    C7 = COPA[:n7 * cel, :n7 * cel].reshape(n7, cel, n7, cel).transpose(0, 2, 1, 3).reshape(n7, n7, -1)
    for l, c in zip(*np.nonzero(C7.max(2) >= 5)):
        k = int(C7[l, c].argmax()); x, y = X0 + (c * cel + k % cel + .5) * CEL, Y0 + (l * cel + k // cel + .5) * CEL
        if na_area(x, y):
            arv.append([round(x, 1), round(y, 1), round(float(min(C7[l, c, k], 25)), 1), round(float(np.hypot(eixo[:, 0] - x, eixo[:, 1] - y).min()))])
    arv, movidas, fora = tira_da_pista(arv, vias)
    antes = len(blocos); corrige(blocos); n_mapa -= antes - len(blocos); F = [b for b in blocos if b['avenida']]; conta = lambda k: dict(collections.Counter(b[k] for b in blocos).most_common())
    resumo = dict(origem='Infinity Tower, -23.5875247, -46.6796441 (UTM 23S, SIRGAS 2000)', centro_do_circulo=[round(CX, 1), round(CY, 1)], raio=RAIO, raio_em_volta_da_torre=EXTRA,
                  blocos=len(blocos), blocos_do_mapa=n_mapa, blocos_so_do_laser=len(blocos) - n_mapa, por_fonte=conta('fonte'), por_origem_da_altura=conta('origem_altura'),
                  area_acima_de_8m_coberta=round(100 * ok.sum() / alto.sum(), 1), erro_mediano_de_altura=round(float(np.median(erro)), 1), erro_90=round(float(np.percentile(erro, 90)), 1),
                  contornos_encaixados=len(movidos), deslocamento_mediano=round(float(np.median(movidos)), 1) if movidos else 0, area_medida_no_laser=do_laser,
                  blocos_na_avenida=len(F), altura_na_avenida=[round(float(v)) for v in np.percentile([b['altura'] for b in F], [50, 75, 90, 100])],
                  relevo_5_95=[round(float(v), 1) for v in np.percentile(chao, [5, 95])], vias=len(vias), arvores=len(arv), arvores_na_avenida=sum(a[3] < 45 for a in arv), arvores_tiradas_da_pista=movidas, arvores_descartadas=fora,
                  vista_de_cima=dict(arquivo='vista-de-cima.png', lado_m=N * CEL, centro=[round(X0 + N * CEL / 2, 1), round(Y0 + N * CEL / 2, 1)], metros_por_pixel=CEL))
    sai = RAIZ + '/dados/cidade/'
    for n, d in (('predios', blocos), ('ruas', vias), ('arvores', arv), ('resumo', resumo)): json.dump(d, open(sai + n + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1 if n == 'resumo' else None)
    im = (cor[::-1] / (257 if cor.max() > 255 else 1)).astype('u1'); ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    with open(sai + 'vista-de-cima.png', 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', N, N, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(b''.join(b'\0' + l.tobytes() for l in im), 6)) + ch(b'IEND', b''))
    print(json.dumps(resumo, ensure_ascii=False, indent=1)); print('%.0f s' % (time.time() - t0))


main()
