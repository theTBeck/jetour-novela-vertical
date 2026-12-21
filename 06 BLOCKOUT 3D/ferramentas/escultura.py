"""Versao leve da escultura 3D da Soberana para a maquete. Rodar num Blender a parte:
blender --background --factory-startup --python escultura.py -- <Soberana-3d.glb> <saida.blend> [faces]
O original, na pasta canonica, so e lido. A versao leve guarda a forma e a cor; a malha se chama DRG_ESCULTURA.
"""
import bpy, bmesh, sys


def leve(glb, saida, faces=600000):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=glb); o = next(o for o in bpy.data.objects if o.type == 'MESH'); bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-6); b.to_mesh(o.data); b.free(); n = len(o.data.polygons)
    m = o.modifiers.new('leve', 'DECIMATE'); m.ratio = min(1, faces / n); bpy.ops.object.modifier_apply(modifier='leve'); o.name = o.data.name = 'DRG_ESCULTURA'; i = bpy.data.images[0]
    if max(i.size) > 4096: i.scale(4096, round(4096 * i.size[1] / i.size[0]))
    i.name = 'DRG_ESCULTURA_COR'; i.pack(); o.data.use_fake_user = True; bpy.ops.wm.save_as_mainfile(filepath=saida, compress=True); print('ESCULTURA', n, '->', len(o.data.polygons), 'faces | tamanho', tuple(round(x, 3) for x in o.dimensions), '| imagem', tuple(i.size)); return o


if __name__ == '__main__': a = sys.argv[sys.argv.index('--') + 1:]; leve(a[0], a[1], int(a[2]) if len(a) > 2 else 600000)
