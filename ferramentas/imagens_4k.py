"""Deixa toda imagem do documento mestre em 4K, 300 dpi (lado maior = 3840 px).

- Mesmo caminho e mesmo nome: os comentários da equipe (presos ao src) continuam.
- Fonte: o original guardado em C:\\TheMASTERBeck\\_originais-midia\\jetour-novela, se existir;
  senão o arquivo atual, que é guardado lá antes de mudar.
- Miniatura do YouTube: baixa a maior que o YouTube oferece (maxresdefault, 1280x720).
- Lado maior 3840 px (4K), 300 dpi. Menor que isso, amplia com Lanczos e nitidez leve.
- JPEG qualidade 85; PNG otimizado; WebP qualidade 85.

Uso: python ferramentas/imagens_full_hd.py
"""
import io
import re
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageFilter, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
BACKUP = Path(r"C:\TheMASTERBeck\_originais-midia\jetour-novela")
MIN, MAX = 3840, 3840
DPI = (300, 300)
QUALIDADE = 85
TEXTURAS_FULL_HD = "PERSONAGENS/O MONSTRO/atualização-informacoes-141226/texturas/"  # banco de texturas fica em Full HD (decisão do Mestre, 8 dez 2026)

YT = {
    "pesquisa/referencias-visuais/yt-c03-furious7.jpg": "JVg5X7dUlLM",
    "pesquisa/referencias-visuais/yt-c03-tf3-tower.jpg": "KllvvjcRR0A",
    "pesquisa/referencias-visuais/yt-c04-godzilla-chinatown.jpg": "JiPjsRT3Kb4",
    "pesquisa/referencias-visuais/yt-c04-godzilla-fight.jpg": "NocoxyMuXg8",
    "pesquisa/referencias-visuais/yt-c04-tf-bonecrusher.jpg": "fjtljjvTb_0",
    "pesquisa/referencias-visuais/yt-c04-tf-mission-city.jpg": "2Gwjeg_Xd24",
    "pesquisa/referencias-visuais/yt-g700-yangtze-short.jpg": "teAmX7IVI8I",
}


def ids_do_carro():
    t = (RAIZ / "PERSONAGENS/O CARRO/INDICE_REFERENCIAS.md").read_text(encoding="utf-8")
    out = {}
    for arq, url in re.findall(r"`(\d\d_[^`]+)\.mp4` \|[^|]*\| (https://\S+)", t):
        vid = re.search(r"(?:v=|shorts/)([\w-]{11})", url).group(1)
        for pasta in ("01_Super_Maquina_KITT", "02_Cavaleiro_Solitario_Tonto_Cavalo"):
            out[f"PERSONAGENS/O CARRO/{pasta}/{arq}.jpg"] = vid
    return out


def miniatura_yt(vid):
    for nome in ("maxresdefault", "sddefault", "hqdefault"):
        try:
            dados = urllib.request.urlopen(f"https://i.ytimg.com/vi/{vid}/{nome}.jpg", timeout=20).read()
            im = Image.open(io.BytesIO(dados))
            if max(im.size) > 120:
                return im
        except Exception:
            continue
    return None


def imagens_do_dmc():
    s = (RAIZ / "documento-mestre.html").read_text(encoding="utf-8")
    achados = re.findall(r'(?:src|href)="([^"#?]+\.(?:jpe?g|png|webp))(?:\?[^"]*)?"', s, re.I)
    return sorted({urllib.parse.unquote(a) for a in achados if not a.startswith("http")})


def salvar(im, destino: Path):
    ext = destino.suffix.lower()
    tmp = destino.with_name(destino.stem + ".tmp-hd" + destino.suffix)
    if ext in (".jpg", ".jpeg"):
        im.convert("RGB").save(tmp, "JPEG", quality=QUALIDADE, optimize=True, progressive=True, dpi=DPI)
    elif ext == ".png":
        im.save(tmp, "PNG", optimize=True, dpi=DPI)
    else:
        im.save(tmp, "WEBP", quality=QUALIDADE, method=4)
    tmp.replace(destino)


def main():
    yt = {**YT, **ids_do_carro()}
    feitos = 0
    for rel in imagens_do_dmc():
        p = RAIZ / rel
        if not p.exists():
            print("FALTA", rel, flush=True)
            continue
        alvo_min = 1920 if rel.startswith(TEXTURAS_FULL_HD) else MIN
        with Image.open(p) as atual:
            if max(atual.size) >= alvo_min:
                continue
        orig = BACKUP / rel
        if not orig.exists():
            orig.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, orig)
        im = None
        if rel in yt:
            im = miniatura_yt(yt[rel])
        if im is None:
            im = Image.open(orig)
        im = ImageOps.exif_transpose(im)
        if im.mode not in ("RGB", "RGBA", "L"):
            im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
        lado = max(im.size)
        alvo = alvo_min if rel.startswith(TEXTURAS_FULL_HD) else min(max(lado, MIN), MAX)
        if lado != alvo:
            f = alvo / lado
            im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
            if f > 1:
                im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
        salvar(im, p)
        feitos += 1
        print(f"{max(im.size):5}px  {p.stat().st_size/1048576:5.2f}M  {rel}", flush=True)
    print("FEITOS", feitos, flush=True)


if __name__ == "__main__":
    sys.exit(main())
