"""Vistas de conferencia, tiradas do arquivo salvo, sem mexer no Blender aberto.   blender --background <arquivo.blend> --python vistas.py -- <pasta de saida> <vistas.json>

vistas.json: lista de {"nome", "de": [x, y, z], "para": [x, y, z], "lente": mm, "quadro": n}; com "largura": metros, a vista sai de cima, sem perspectiva. Nada e salvo no .blend.
"""
import bpy, json, sys
from mathutils import Vector

saida, lista = sys.argv[sys.argv.index('--') + 1:]; s = bpy.context.scene; r = s.render
cam = bpy.data.objects.new('VISTA', bpy.data.cameras.new('VISTA')); s.collection.objects.link(cam); s.camera = cam; cam.data.clip_start, cam.data.clip_end = .1, 9000
r.engine = 'BLENDER_WORKBENCH'; r.resolution_x, r.resolution_y = 1280, 960; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 90
s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = .6
w = s.display.shading; w.background_type = 'VIEWPORT'; w.background_color = (.55, .6, .66); w.light, w.color_type, w.show_shadows, w.show_cavity, w.cavity_type = 'STUDIO', 'MATERIAL', True, True, 'WORLD'
for v in json.load(open(lista, encoding='utf-8')):
    d = Vector(v['para']) - Vector(v['de']); cam.location = v['de']; cam.rotation_euler = (0, 0, 0) if v.get('largura') else d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'ORTHO' if v.get('largura') else 'PERSP'; cam.data.ortho_scale = v.get('largura', 1); cam.data.lens = v.get('lente', 28); s.frame_set(v.get('quadro', 1)); r.filepath = f"{saida}/{v['nome']}.jpg"; bpy.ops.render.render(write_still=True); print('VISTA', v['nome'])
