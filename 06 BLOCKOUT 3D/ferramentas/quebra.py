"""Destruicao do blockout no Blender 5.3: quebra, apoia, solta, desaba, tomba, desprende, grava e troca. Precisa da extensao Cell Fracture ligada.

quebra(objeto, pedacos, semente, nome, colecao)      corta o objeto; a mesma semente da sempre os mesmos pedacos
apoia(objetos, animado)                              onde os pedacos batem e param (rua, laje, predio); animado=True se ele proprio se mexe
solta(objetos, quadro, velocidade, giro, atrito)     parados ate o quadro; depois voam (m/s, graus/s) e caem pela fisica
desaba(andares, quadro, atingido, semente)           o predio desce andar por andar, por quadros-chave; devolve (quadro em que cada andar cai, ultimo quadro)
tomba(objetos, ponto, rumo, etapas)                  gira o grupo em volta do ponto de quebra; cada etapa e (quadro, segundos, inclinacao final), e um True no fim faz parar devagar; devolve o ultimo quadro
desprende(objetos, inicio, fim)                      tira a peca do eixo de tomba ou desaba: ela guarda o caminho desse intervalo e para onde esta
grava(objetos, inicio, fim)                          simula so esse intervalo, grava tudo em quadros-chave e tira a fisica, apoios inclusive; o que ja estava gravado fora dele fica
troca(inteiro, pedacos, quadro)                      o objeto inteiro aparece antes do quadro; os pedacos, a partir dele

Ordem de um evento: quebra -> apoia -> solta -> grava -> troca. Um evento por vez: depois de gravado, nada mais depende da fisica.
"""
import bpy, math, random
from mathutils import Quaternion, Vector

G = 9.81


def _marca(objs):
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]


def _corpo(objs, tipo):
    if not bpy.context.scene.rigidbody_world: bpy.ops.rigidbody.world_add()
    novos = [o for o in objs if not o.rigid_body]
    if novos: _marca(novos); bpy.ops.rigidbody.objects_add(type=tipo)
    for o in novos:
        if o.rigid_body: o.rigid_body.friction, o.rigid_body.linear_damping, o.rigid_body.angular_damping = .8, .1, .2
    falta = [o.name for o in objs if not o.rigid_body]
    if falta: raise RuntimeError('sem corpo rigido (objeto escondido?): ' + ', '.join(falta[:5]))


def _curvas(o):
    return [c for l in o.animation_data.action.layers for t in l.strips for b in t.channelbags for c in b.fcurves]


def _pivo(nome, ponto, objs):
    e = bpy.data.objects.new(nome, None); objs[0].users_collection[0].objects.link(e); e.location = ponto; e.rotation_mode = 'QUATERNION'; bpy.context.view_layer.update()
    for o in objs: m = o.matrix_world.copy(); o.parent = e; o.matrix_parent_inverse = e.matrix_world.inverted(); o.matrix_world = m
    return e


def _chave(o, quadro, local, giro):
    o.location, o.rotation_quaternion = local, giro
    o.keyframe_insert('location', frame=quadro); o.keyframe_insert('rotation_quaternion', frame=quadro)


def _linear(o):
    for c in _curvas(o):
        for k in c.keyframe_points: k.interpolation = 'CONSTANT' if 'kinematic' in c.data_path else 'LINEAR'


def quebra(objeto, pedacos, semente, nome=None, colecao=None):
    r = random.Random(semente); c = list(zip(*objeto.bound_box)); ponto = bpy.data.meshes.new('sementes')
    ponto.from_pydata([[r.uniform(min(e), max(e)) for e in c] for _ in range(pedacos)], [], [])
    p = bpy.data.objects.new('sementes', ponto); objeto.users_collection[0].objects.link(p); p.parent = objeto; bpy.context.view_layer.update()
    # A extensao soma um ruido de 0,5 mm sorteado sem semente (fracture_cell_setup.py, linha 212); sem fixar, o centro de cada pedaco muda de uma vez para outra.
    antes = set(bpy.data.objects); _marca([objeto]); estado = random.getstate(); random.seed(semente)
    bpy.ops.object.add_fracture_cell_objects(source={'VERT_CHILD'}, source_limit=pedacos, margin=.001); random.setstate(estado)
    novos = sorted((o for o in bpy.data.objects if o not in antes), key=lambda o: o.name); bpy.data.objects.remove(p); bpy.data.meshes.remove(ponto)
    for i, o in enumerate(novos):
        o.name = f'{nome or objeto.name}_{i:02d}'; o.color = objeto.color
        if colecao:
            for k in list(o.users_collection): k.objects.unlink(o)
            colecao.objects.link(o)
    return novos


def apoia(objetos, animado=False, atrito=.8):
    _corpo(objetos, 'PASSIVE')
    for o in objetos: o.rigid_body.kinematic, o.rigid_body.friction = animado, atrito


def solta(objetos, quadro, velocidade, giro=(0, 0, 0), antes=3, atrito=.8):
    bpy.context.scene.frame_set(quadro); fps = bpy.context.scene.render.fps; _corpo(objetos, 'ACTIVE'); g = Vector(math.radians(a) for a in giro) * antes / fps
    for o in objetos:
        p, q = o.matrix_world.to_translation(), o.matrix_world.to_quaternion(); o.rotation_mode = 'QUATERNION'; o.rigid_body.friction = atrito
        o.rigid_body.kinematic = True; o.keyframe_insert('rigid_body.kinematic', frame=quadro); _chave(o, quadro, p, q)
        fim = (Quaternion(g.normalized(), g.length) if g.length else Quaternion()) @ q; _chave(o, quadro + antes, p + Vector(velocidade) * antes / fps, fim)
        o.rigid_body.kinematic = False; o.keyframe_insert('rigid_body.kinematic', frame=quadro + antes); _linear(o)


def desaba(andares, quadro, atingido, semente, resto=.15, folga=1.5, giro=6):
    fps = bpy.context.scene.render.fps; r = random.Random(semente); bpy.context.view_layer.update(); inicio = []; ultimo = quadro
    base = [min((o.matrix_world @ Vector(c)).z for o in a for c in o.bound_box) for a in andares]
    for k, a in enumerate(andares):
        ini = quadro + k - atingido if k >= atingido else quadro + fps * math.sqrt(2 * (base[atingido] - base[k + 1]) / G); inicio.append(round(ini)); cai = base[k] * (1 - resto)
        if cai <= 0: continue
        meio = sum((o.matrix_world.to_translation() for o in a), Vector()) / len(a); e = _pivo(f'{a[0].name}_PIVO', (meio.x, meio.y, base[k]), a); p = e.location.copy()
        lado = Vector((r.uniform(-folga, folga), r.uniform(-folga, folga), 0)); eixo = Vector((r.uniform(-1, 1), r.uniform(-1, 1), 0)).normalized(); ang = math.radians(r.uniform(giro / 2, giro)); dura = math.sqrt(2 * cai / G); n = max(2, math.ceil(dura * fps / 2))
        for i in range(n + 1): t = dura * i / n; f = (t / dura) ** 2; _chave(e, ini + t * fps, p + lado * f - Vector((0, 0, cai * f)), Quaternion(eixo, ang * f))
        _linear(e); ultimo = max(ultimo, math.ceil(ini + dura * fps))
    return inicio, ultimo


def tomba(objetos, ponto, rumo, etapas):
    fps = bpy.context.scene.render.fps; e = _pivo('FX_PIVO_QUEBRA', ponto, objetos); p = e.location.copy(); u = math.radians(rumo); eixo = Vector((-math.cos(u), math.sin(u), 0)); de = fim = 0
    for quadro, segundos, ate, *macio in etapas:
        curva = (lambda f: f ** 3 * (f * (6 * f - 15) + 10)) if macio and macio[0] else (lambda f: f ** 2.2)
        if quadro < fim: raise ValueError(f'a etapa do quadro {quadro} comeca antes do fim da anterior ({fim})')
        n = max(2, round(segundos * fps / 2))
        for i in range(n + 1): f = i / n; _chave(e, quadro + segundos * fps * f, p, Quaternion(eixo, math.radians(de + (ate - de) * curva(f))))
        de = ate; fim = math.ceil(quadro + segundos * fps)
    _linear(e); return fim


def _limpa(o, inicio, fim):
    for l in o.animation_data.action.layers:
        for t in l.strips:
            for b in t.channelbags:
                for c in list(b.fcurves):
                    if 'kinematic' in c.data_path: b.fcurves.remove(c)
                    elif c.data_path in ('location', 'rotation_quaternion'):
                        for k in reversed([k for k in c.keyframe_points if inicio <= k.co.x <= fim]): c.keyframe_points.remove(k, fast=True)


def _caminho(objetos, inicio, fim):
    s = bpy.context.scene; pos = {o: [] for o in objetos}
    for f in range(inicio, fim + 1):
        s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for o in objetos: pos[o].append(o.evaluated_get(dg).matrix_world.decompose()[:2])
    return pos


def _escreve(pos, inicio, fim):
    for o, caminho in pos.items():
        if o.animation_data and o.animation_data.action: _limpa(o, inicio, fim)
        o.rotation_mode = 'QUATERNION'; ant = None
        for f, (l, q) in zip(range(inicio, fim + 1), caminho):
            if ant and ant.dot(q) < 0: q.negate()
            _chave(o, f, l, q); ant = q
        _linear(o)


def desprende(objetos, inicio, fim):
    pos = _caminho(objetos, inicio, fim)
    for o in objetos: o.parent = None
    _escreve(pos, inicio, fim)


def grava(objetos, inicio, fim):
    com_pai = [o.name for o in objetos if o.parent]
    if com_pai: raise ValueError('use desprende() antes de gravar: ' + ', '.join(com_pai[:5]))
    w = bpy.context.scene.rigidbody_world; w.point_cache.frame_start, w.point_cache.frame_end = inicio, fim
    pos = _caminho(objetos, inicio, fim); _marca(list(w.collection.objects)); bpy.ops.rigidbody.objects_remove(); _escreve(pos, inicio, fim)


def troca(inteiro, pedacos, quadro):
    for o, antes in [(inteiro, False)] + [(p, True) for p in pedacos]:
        for f, v in ((quadro - 1, antes), (quadro, not antes)): o.hide_render = o.hide_viewport = v; o.keyframe_insert('hide_render', frame=f); o.keyframe_insert('hide_viewport', frame=f)
