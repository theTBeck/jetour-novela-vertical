"""Pranchas do mapa de aplicação das chapas 2K no Soberana (para o carrossel do DMC).

Saída em texturas/chapas-2k/pranchas/: 00-metodo.jpg e NN-<região>.jpg, 2560x1440.
O mapa e o método vêm de dmc_catalogo.py (MAPA, METODO).
"""
import pathlib, re, sys, textwrap, unicodedata
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from dmc_catalogo import MAPA, METODO, man  # noqa: E402

B = pathlib.Path(__file__).resolve().parents[1]
OUT = B / "pranchas"
OUT.mkdir(exist_ok=True)
W, H = 2560, 1440
BG, FG, MU, AC = (17, 17, 17), (233, 228, 218), (154, 147, 135), (179, 38, 30)
F = "C:/Windows/Fonts/"
titulo = ImageFont.truetype(F + "georgiab.ttf", 76)
sub = ImageFont.truetype(F + "segoeui.ttf", 30)
leg_b = ImageFont.truetype(F + "segoeuib.ttf", 30)
leg = ImageFont.truetype(F + "segoeui.ttf", 26)
txt = ImageFont.truetype(F + "segoeui.ttf", 34)
txt_b = ImageFont.truetype(F + "segoeuib.ttf", 40)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def cabe(d, s, fonte, largura):
    if d.textlength(s, font=fonte) <= largura:
        return s
    palavras = s.split()
    while palavras and d.textlength(" ".join(palavras) + "…", font=fonte) > largura:
        palavras.pop()
    return " ".join(palavras) + "…"


def cabecalho(d, t, s):
    d.text((90, 70), t, font=titulo, fill=FG)
    d.rectangle((90, 172, 250, 178), fill=AC)
    d.text((90, 196), s, font=sub, fill=MU)
    d.text((W - 90, H - 60), "STUDIO PHOTON · JETOUR · Dragão Soberana · chapas 2K", font=leg, fill=MU, anchor="rs")


def regiao(n, nome, itens):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    cabecalho(d, nome, f"{len(itens)} chapas · em cada uma, onde entra no Soberana e qual é a textura")
    k = len(itens)
    cols = k if k <= 7 else -(-k // 2)
    linhas = -(-k // cols)
    area_w, area_h = W - 180, H - 300 - 90
    lado = min((area_w - (cols - 1) * 30) // cols, (area_h - linhas * 110) // linhas)
    x0 = (W - (cols * lado + (cols - 1) * 30)) // 2
    for i, (cid, onde) in enumerate(itens):
        r, c = divmod(i, cols)
        x, y = x0 + c * (lado + 30), 280 + r * (lado + 110)
        p = Image.open(B / "web" / f"{cid}.jpg").resize((lado, lado), Image.LANCZOS)
        im.paste(p, (x, y))
        d.text((x, y + lado + 14), cabe(d, f"{cid} · {onde}", leg_b, lado), font=leg_b, fill=FG)
        d.text((x, y + lado + 54), cabe(d, man['chapas'][cid]['nome'], leg, lado), font=leg, fill=MU)
    im.save(OUT / f"{n:02d}-{slug(nome)}.jpg", quality=90, optimize=True, progressive=True)


def metodo():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    cabecalho(d, "Como aplicar as chapas no Soberana", "Ordem e regras para vestir a escultura aprovada")
    col_w = (W - 180 - 2 * 80) // 3
    for i, (t, s) in enumerate(METODO):
        r, c = divmod(i, 3)
        x, y = 90 + c * (col_w + 80), 310 + r * 520
        d.rectangle((x, y, x + 8, y + 420), fill=AC)
        d.text((x + 36, y), t, font=txt_b, fill=FG)
        yy = y + 70
        for linha in textwrap.wrap(s, width=int(col_w / 18)):
            d.text((x + 36, yy), linha, font=txt, fill=MU)
            yy += 48
    im.save(OUT / "00-metodo.jpg", quality=90, optimize=True, progressive=True)


if __name__ == "__main__":
    for f in OUT.glob("*.jpg"):
        f.unlink()
    metodo()
    for n, (nome, itens) in enumerate(MAPA, 1):
        regiao(n, nome, itens)
    print(sorted(p.name for p in OUT.glob("*.jpg")))
