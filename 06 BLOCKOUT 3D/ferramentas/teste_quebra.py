"""Teste do quebra.py, sem janela e sem tocar na cidade:  blender --background --python teste_quebra.py
A ultima linha boa e "QUEBRA OK". Qualquer numero fora do esperado para o teste com o nome do que falhou.
"""
import bpy, math, os, sys, time
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quebra import quebra, apoia, solta, desaba, tomba, desprende, grava, troca

s = bpy.context.scene; s.render.fps = 24; Q = 12001; t0 = time.time()
for o in list(bpy.data.objects): bpy.data.objects.remove(o)


def caixa(nome, centro, lado):
    v = [tuple(c + k * d / 2 for c, d, k in zip(centro, lado, e)) for e in ((a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1))]; m = sum((Vector(p) for p in v), Vector()) / 8
    me = bpy.data.meshes.new(nome); me.from_pydata([Vector(p) - m for p in v], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); o = bpy.data.objects.new(nome, me); o.location = m; s.collection.objects.link(o); return o


def em(objs, quadro): s.frame_set(quadro); return [o.matrix_world.to_translation() for o in objs]


def confere(nome, valor, minimo, maximo):
    print(f'  {nome}: {valor:.2f} (esperado de {minimo} a {maximo})')
    if not minimo <= valor <= maximo: raise SystemExit('FALHOU: ' + nome)


chao = caixa('CHAO', (0, 0, -.5), (900, 900, 1)); fx = bpy.data.collections.new('FX'); s.collection.children.link(fx); s.frame_set(Q)

# 1. Vidro: dez pedacos, sempre iguais, que saem com a velocidade pedida e chegam ao chao
vidro, gemeo = caixa('PRD_VID', (0, 0, 22), (4, .1, 4)), caixa('PRD_VID2', (60, 0, 22), (4, .1, 4)); pecas = quebra(vidro, 10, 7, 'FX_VIDRO', fx); iguais = quebra(gemeo, 10, 7)
confere('pedacos do vidro', len(pecas), 10, 10); bpy.context.view_layer.update()
confere('diferenca de tamanho entre duas quebras com a mesma semente, em mm', 1000 * max((a.dimensions - b.dimensions).length for a, b in zip(pecas, iguais)), 0, .05)
confere('diferenca de posicao entre as duas, em mm', 1000 * max((a.location - b.location + Vector((60, 0, 0))).length for a, b in zip(pecas, iguais)), 0, .05)
# 2. Carro: sobe girando e cai
carro = caixa('VEI_CARRO', (30, 0, .8), (4.5, 1.8, 1.5))
apoia([chao]); solta(pecas, Q + 24, (0, -6, 0)); solta([carro], Q + 24, (2, 0, 9), giro=(180, 0, 0)); grava(pecas + [carro], Q, Q + 160); troca(vidro, pecas, Q + 24)
p0, p1, p2 = em(pecas, Q + 24), em(pecas, Q + 48), em(pecas, Q + 160)
confere('metros do vidro em 1 segundo', sum((b - a).to_2d().length for a, b in zip(p0, p1)) / 10, 5, 7); confere('altura final do vidro', max(p.z for p in p2), 0, .6)
confere('altura maxima do carro', max(em([carro], Q + k)[0].z for k in range(24, 80, 2)), 3.5, 6.5); confere('altura final do carro', em([carro], Q + 160)[0].z, .5, 1.6)
confere('pecas que ainda dependem da fisica', sum(o.rigid_body is not None for o in bpy.data.objects), 0, 0)
s.frame_set(Q + 23); a = (vidro.hide_render, pecas[0].hide_render); s.frame_set(Q + 24); confere('troca do inteiro pelos pedacos no quadro certo', a == (False, True) and (vidro.hide_render, pecas[0].hide_render) == (True, False), 1, 1)
# 2b. O mesmo carro chega andando, e atingido duas vezes, e nada do que ja estava gravado se perde
movel = caixa('VEI_MOVEL', (0, 60, .8), (4.5, 1.8, 1.5)); movel.rotation_mode = 'QUATERNION'
for k, x in ((0, -40), (100, 0)): movel.location = (x, 60, .8); movel.keyframe_insert('location', frame=Q + k); movel.keyframe_insert('rotation_quaternion', frame=Q + k)
movel.hide_render = False; movel.keyframe_insert('hide_render', frame=Q)
apoia([chao]); solta([movel], Q + 100, (0, 0, 7), giro=(0, 90, 0)); grava([movel], Q + 100, Q + 220); alto1 = max(em([movel], Q + k)[0].z for k in range(100, 160)); fim1 = em([movel], Q + 220)[0]
apoia([chao]); solta([movel], Q + 400, (0, 0, 5)); grava([movel], Q + 400, Q + 500); alto2 = max(em([movel], Q + k)[0].z for k in range(400, 450))
confere('o carro ainda chega andando', em([movel], Q + 50)[0].x, -21, -19); confere('primeiro golpe continua gravado, em mm', 1000 * (em([movel], Q + 220)[0] - fim1).length, 0, 1); confere('altura no primeiro golpe', alto1, 2.4, 4.2)
confere('altura no segundo golpe', alto2 - em([movel], Q + 400)[0].z, .8, 2); confere('parado entre os dois golpes, em mm', 1000 * (em([movel], Q + 390)[0] - fim1).length, 0, 1); confere('a visibilidade nao se perde', any(c.data_path == 'hide_render' for l in movel.animation_data.action.layers for p in l.strips for b in p.channelbags for c in b.fcurves), 1, 1)
# 3. Predio de 12 andares (42 m), atingido no quinto: desce inteiro, e a fachada cai em volta
s.frame_set(Q); lajes = [[caixa(f'CID_A{k:02d}', (150, 0, 3.5 * k + 1.75), (20, 20, 3.3))] for k in range(12)]
fach = [[caixa(f'FAC_{k:02d}_{i}', (150 + 10.4 * x, 10.4 * y, 3.5 * k + 1.75), (.3 if x else 9, .3 if y else 9, 3.2)) for i, (x, y) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1)))] for k in range(12)]
ini, fim = desaba(lajes, Q + 24, 4, 3); tudo = [o for a in fach for o in a]; piso = [o for a in lajes for o in a]; apoia([chao]); apoia(piso, animado=True)
for k, a in enumerate(fach):
    for o in a: d = Vector((o.location.x - 150, o.location.y, 0)).normalized(); solta([o], ini[k], d * 4)
grava(tudo, Q, Q + 200); q = em(piso, fim)
confere('segundos ate o predio descer', (fim - Q - 24) / 24, 1.5, 4.5); confere('altura que sobra do predio', max(p.z for p in q), 2, 12); f = em(tudo, Q + 200); confere('altura final da fachada', max(p.z for p in f), 0, 14); confere('peca de fachada mais longe', max(math.hypot(p.x - 150, p.y) for p in f), 10, 45)
# 4. Parte de cima da torre: gira pela borda de sudoeste, para em 30 graus, segue ate 58 e assenta em 60
s.frame_set(Q); u = math.radians(230); d = Vector((math.sin(u), math.cos(u), 0)); eixo = Vector((-200, 0, 48.5)); cima = caixa('PRD_INF_CIMA', eixo - d * 18 + Vector((0, 0, 111.5 / 2)), (20, 20, 111.5)); topo = caixa('TOPO', eixo + Vector((0, 0, 111.5)), (1, 1, .01))
mesa, presa = caixa('FX_OBJ_MESA', eixo + Vector((0, 0, 80)), (1.6, .8, .8)), caixa('FX_OBJ_PRESA', eixo + Vector((0, 0, 80)), (1.6, .8, .8))
fim = tomba([cima, topo, mesa, presa], eixo, 230, [(Q + 24, 8, 30, True), (Q + 300, 6, 58), (Q + 444, 1, 60)]); inc = lambda q: math.degrees(math.acos((em([topo], q)[0] - eixo).normalized().z))
confere('inclinacao na parada do meio', inc(Q + 260), 29.9, 30.1); confere('a parada do meio e macia, em graus no ultimo meio segundo', inc(Q + 216) - inc(Q + 204), 0, .3); confere('a batida no vizinho e seca, em graus no ultimo meio segundo', inc(Q + 444) - inc(Q + 432), 4, 7)
confere('inclinacao quando encosta', inc(Q + 444), 57.9, 58.1); confere('inclinacao final', inc(fim), 59.9, 60.1); p = em([topo], fim)[0]
confere('altura da ponta da torre tombada', p.z, 104, 104.5); confere('metros para o lado', math.hypot(p.x + 200, p.y), 96.3, 96.8); confere('rumo da queda', math.degrees(math.atan2(p.x + 200, p.y)) % 360, 229.5, 230.5); confere('ultimo quadro', fim, Q + 468, Q + 468)
# 4b. Movel que gira com a torre, solta-se dela na parada e so depois cai pela fisica
try: grava([mesa], Q + 300, Q + 310); errou = 0
except ValueError: errou = 1
confere('recusa gravar peca presa ao eixo', errou, 1, 1); desprende([mesa], Q + 24, Q + 216)
confere('o movel solto fez o mesmo caminho, em mm', 1000 * max((em([mesa], Q + k)[0] - em([presa], Q + k)[0]).length for k in (24, 80, 120, 160, 216)), 0, 1)
apoia([chao]); solta([mesa], Q + 300, (0, 0, 0)); grava([mesa], Q + 300, Q + 340); a, b, c = (em([mesa], Q + k)[0] for k in (216, 300, 340))
confere('parado ate a fisica comecar, em mm', 1000 * (a - b).length, 0, 1); confere('metros que o movel cai', b.z - c.z, 8, 13)
try: tomba([cima], eixo, 230, [(Q, 8, 30), (Q + 10, 1, 40)]); errou = 0
except ValueError: errou = 1
confere('recusa etapas sobrepostas', errou, 1, 1)
print(f'QUEBRA OK | {time.time() - t0:.1f} s')
