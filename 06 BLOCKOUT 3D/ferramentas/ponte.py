"""Liga a ponte MCP for Blender numa janela, na porta pedida: blender arquivo.blend --python ponte.py -- 9877
atlas-depois fica na 9877 (a do Claude) e atlas-antes na 9879. Nao salva nada no arquivo."""
import bpy, sys

def liga():
    s = bpy.context.scene; s.blendermcp_port = int(sys.argv[-1]); v = getattr(bpy.types, 'blendermcp_server', None)
    if v and v.running and v.port != s.blendermcp_port: v.stop()
    if not (v and v.running): bpy.ops.blendermcp.start_server()

bpy.app.timers.register(liga, first_interval=1.5)
