"""Deixa vídeos e imagens do job leves o bastante para o GitHub e o GitHub Pages.

- Original vai para C:\\TheMASTERBeck\\_originais-midia\\jetour-novela\\<mesmo caminho> antes de mexer.
- Vídeo: H.264 até 480 no lado menor, CRF 31, teto 400 kbit/s, AAC 64 kbit/s, faststart.
- Imagem: lado maior até 1600 px, JPEG qualidade 80 (PNG e WebP mantêm o formato).
- Mesmo nome e extensão: os links do documento mestre não mudam.
- Pode rodar de novo: o que já está leve é pulado.

Uso: python ferramentas/otimizar_midia.py
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
BACKUP = Path(r"C:\TheMASTERBeck\_originais-midia\jetour-novela")
PULAR = {".git", ".claude", "node_modules", "O CARRO"}
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp"}
LADO_IMG = 1600
IMG_MIN = 500 * 1024
VIDEO_KBPS_OK = 600


def ignorado(p: Path) -> bool:
    r = subprocess.run(["git", "check-ignore", "-q", str(p)], cwd=RAIZ)
    return r.returncode == 0


def arquivos():
    for p in RAIZ.rglob("*"):
        if not p.is_file() or any(parte in PULAR for parte in p.relative_to(RAIZ).parts):
            continue
        if p.suffix.lower() in VIDEO_EXT | IMG_EXT and not ignorado(p):
            yield p


def guardar(p: Path):
    destino = BACKUP / p.relative_to(RAIZ)
    if not destino.exists():
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, destino)


def sonda(p: Path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height:format=duration,bit_rate", "-of", "json", str(p)],
        capture_output=True, text=True, encoding="utf-8")
    d = json.loads(r.stdout or "{}")
    s = (d.get("streams") or [{}])[0]
    f = d.get("format", {})
    return s.get("width", 0), s.get("height", 0), float(f.get("bit_rate") or 0) / 1000


def video(p: Path):
    w, h, kbps = sonda(p)
    if min(w, h) <= 480 and kbps <= VIDEO_KBPS_OK:
        return None
    guardar(p)
    tmp = p.with_name(p.stem + ".tmp-web.mp4")
    escala = "scale='if(gt(iw,ih),-2,min(480,iw))':'if(gt(iw,ih),min(480,ih),-2)'"
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(p), "-vf", escala + ",format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-crf", "31", "-maxrate", "400k",
           "-bufsize", "800k", "-c:a", "aac", "-b:a", "64k", "-ac", "2",
           "-movflags", "+faststart", str(tmp)]
    subprocess.run(cmd, check=True)
    antes = p.stat().st_size
    tmp.replace(p)
    return antes, p.stat().st_size


def imagem(p: Path):
    antes = p.stat().st_size
    with Image.open(p) as im:
        if max(im.size) <= LADO_IMG and antes <= IMG_MIN:
            return None
        guardar(p)
        im = ImageOps.exif_transpose(im)
        im.thumbnail((LADO_IMG, LADO_IMG), Image.LANCZOS)
        ext = p.suffix.lower()
        tmp = p.with_name(p.stem + ".tmp-web" + p.suffix)
        if ext in {".jpg", ".jpeg"}:
            im.convert("RGB").save(tmp, "JPEG", quality=80, optimize=True, progressive=True)
        elif ext == ".png":
            im.save(tmp, "PNG", optimize=True)
        else:
            im.save(tmp, "WEBP", quality=80)
    if tmp.stat().st_size >= antes:
        tmp.unlink()
        return None
    tmp.replace(p)
    return antes, p.stat().st_size


def main():
    total_a = total_d = 0
    for p in sorted(arquivos()):
        try:
            r = video(p) if p.suffix.lower() in VIDEO_EXT else imagem(p)
        except Exception as e:  # segue com os outros
            print(f"ERRO {p.relative_to(RAIZ)}: {e}", flush=True)
            continue
        if r:
            total_a += r[0]
            total_d += r[1]
            print(f"{r[0]/1048576:7.1f}M -> {r[1]/1048576:6.1f}M  {p.relative_to(RAIZ)}", flush=True)
    print(f"TOTAL {total_a/1048576:.0f}M -> {total_d/1048576:.0f}M", flush=True)


if __name__ == "__main__":
    sys.exit(main())
