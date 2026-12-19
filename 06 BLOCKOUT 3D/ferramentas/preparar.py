"""Arquivo do blockout: cena nova e versoes numeradas.

prepara(raiz)        cena nova, vazia: metros, 24 quadros por segundo, 1080 x 1920, quadros 1 a 24.000, EEVEE. Para se houver mudanca nao salva.
salva_versao(raiz)   salva blend/cidade_v<nnn>.blend com o numero seguinte. Nunca grava por cima.
"""
import bpy, os, re


def salva_versao(raiz):
    p = os.path.join(raiz, 'blend'); os.makedirs(p, exist_ok=True)
    n = max([int(m[1]) for f in os.listdir(p) if (m := re.fullmatch(r'cidade_v(\d{3})\.blend', f))], default=0) + 1
    f = os.path.join(p, f'cidade_v{n:03d}.blend'); bpy.ops.wm.save_as_mainfile(filepath=f, check_existing=False, compress=True); return f


def prepara(raiz):
    if bpy.data.is_dirty: raise RuntimeError('ha mudanca nao salva no arquivo aberto: nada foi feito')
    bpy.ops.wm.read_homefile(use_empty=True, load_ui=False); s = bpy.context.scene; s.name = 'EP01'; r = s.render
    if hasattr(s, 'blendermcp_port'): s.blendermcp_port = 9877
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = 'METRIC', 1, 'METERS'
    r.fps, r.fps_base, r.resolution_x, r.resolution_y, r.resolution_percentage, r.engine = 24, 1, 1080, 1920, 100, 'BLENDER_EEVEE'
    s.frame_start, s.frame_end = 1, 24000; s.frame_set(1); return salva_versao(raiz)
