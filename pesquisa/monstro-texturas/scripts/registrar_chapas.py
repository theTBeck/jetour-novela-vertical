"""Promove a chapa aprovada (a mais nova de chapas/_bruto/<ID>/) para chapas/<ID>.jpg e registra no manifesto.

O registro guarda o pedido exato enviado ao Nano Banana Pro (prompts-chapas.json), as fotos reais
de origem, o tamanho da chapa e quantas variantes foram descartadas.
Uso: python -I registrar_chapas.py [C01 C02 ...]   (sem argumentos: todas as que tiverem pasta em _bruto)
"""
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(__file__).resolve().parent.parent
TEX = BASE.parent.parent / "PERSONAGENS" / "O MONSTRO" / "texturas"
BRUTO = TEX / "chapas" / "_bruto"
MANIF = TEX / "manifesto-texturas.json"

prompts = json.loads((BASE / "prompts-chapas.json").read_text(encoding="utf-8"))
elementos = {e["id"]: e for e in json.loads((BASE / "elementos.json").read_text(encoding="utf-8"))["elementos"]}
manif = json.loads(MANIF.read_text(encoding="utf-8"))
manif.setdefault("chapas", {})
ids = sys.argv[1:] or sorted(p.name for p in BRUTO.iterdir() if p.is_dir())
for cid in ids:
    arqs = sorted((BRUTO / cid).glob("*.*"), key=lambda f: f.stat().st_mtime)
    if not arqs or cid not in prompts["chapas"]:
        print(f"{cid}: sem chapa ou sem pedido registrado, pulando")
        continue
    escolhida = arqs[-1]
    destino = TEX / "chapas" / f"{cid}.jpg"
    if escolhida.suffix.lower() in (".jpg", ".jpeg"):
        shutil.copyfile(escolhida, destino)
    else:
        Image.open(escolhida).convert("RGB").save(destino, quality=95, subsampling=0)
    with Image.open(destino) as im:
        largura, altura = im.size
    p = prompts["chapas"][cid]
    pedido = "\n\n".join([prompts["enquadramentos"][p["enquadramento"]], p["texto"], p["entradas"]])
    el = elementos[cid]
    manif["chapas"][cid] = {
        "nome": el["nome"],
        "rodada": el["rodada"],
        "tipo": el["tipo"],
        "aplica": el["aplica"],
        "arquivo": f"chapas/{cid}.jpg",
        "largura": largura,
        "altura": altura,
        "modelo": prompts["modelo"],
        "via": prompts["via"],
        "gerada_em": datetime.fromtimestamp(escolhida.stat().st_mtime).isoformat(timespec="seconds"),
        "fontes": [a.split(":", 1)[1] for a in p["arquivos"]],
        "arquivos_enviados": p["arquivos"],
        "pedido": pedido,
        "variantes_descartadas": len(arqs) - 1,
    }
    print(f"{cid}: {largura}x{altura} <- {escolhida.name} ({len(arqs) - 1} descartada(s))")
manif["sistema_chapas"] = prompts["sistema"]
MANIF.write_text(json.dumps(manif, ensure_ascii=False, indent=1), encoding="utf-8")
