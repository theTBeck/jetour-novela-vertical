"""Busca no YouTube (yt-dlp, só metadados) as cenas das obras do dossiê Gemini Neon.
Saída: candidatos-youtube.tsv (obra, busca, título, canal, duração, url)."""
import subprocess, json, sys

BUSCAS = {
    "O Conformista": ["The Conformist 1970 train scene", "Il conformista scena treno", "The Conformist 1970 full movie"],
    "O Leopardo": ["The Leopard 1963 Tancredi Angelica palace rooms scene", "Il Gattopardo Angelica Tancredi stanze", "Il Gattopardo film completo"],
    "A Dupla Vida de Véronique": ["Double Life of Veronique scene", "La double vie de Véronique scène", "Double Life of Veronique full movie"],
    "Betty Blue": ["Betty Blue 1986 scene", "37°2 le matin scène"],
    "Amélie": ["Amelie 2001 scene Nino", "Le fabuleux destin d'Amélie Poulain scène Nino"],
    "Amor à Flor da Pele": ["In the Mood for Love scene", "In the Mood for Love hotel room 2046 scene"],
    "Natal em Agosto": ["Christmas in August 1998 scene", "8월의 크리스마스 명장면", "Christmas in August full movie"],
    "Desejo e Perigo": ["Lust Caution scene apartment", "色戒 片段"],
    "O Cheiro do Papaia Verde": ["Scent of Green Papaya scene Mui Khuyen", "Mùi đu đủ xanh phim"],
    "The Studio — The Oner": ["The Studio The Oner Sarah Polley scene", "The Studio Apple TV oner episode clip"],
    "As Horas": ["The Hours 2002 Nicole Kidman scene", "The Hours 2002 Julianne Moore kitchen scene"],
    "Babygirl": ["Babygirl 2024 clip Nicole Kidman Harris Dickinson", "Babygirl A24 scene"],
    "Don't Worry Darling": ["Don't Worry Darling clip", "Don't Worry Darling Palm Springs house scene"],
    "Oppenheimer": ["Oppenheimer Kitty Robert house scene", "Oppenheimer Jean Tatlock scene"],
    "A Origem": ["Inception Cobb Mal limbo house scene", "Inception Mal kitchen scene"],
    "Scenes from a Marriage 2021": ["Scenes from a Marriage HBO clip Oscar Isaac Jessica Chastain"],
    "Ela (Her)": ["Her 2013 scene Theodore Samantha", "Her 2013 memories Catherine scene"],
    "Big Little Lies": ["Big Little Lies Celeste Perry house scene", "Big Little Lies Madeline house scene"],
    "Se a Rua Beale Falasse": ["If Beale Street Could Talk loft scene", "If Beale Street Could Talk Tish Fonny clip"],
    "Adoráveis Mulheres": ["Little Women 2019 Jo Laurie scene", "Little Women 2019 beach scene Beth"],
    "Animais Noturnos": ["Nocturnal Animals Susan house scene", "Nocturnal Animals opening Amy Adams house"],
    "La La Land": ["La La Land Lovely Night scene", "La La Land Griffith Park dance", "La La Land epilogue"],
    "Nasce uma Estrela": ["A Star Is Born 2018 Shallow scene", "A Star Is Born 2018 house scene Ally Jack"],
    "Somewhere": ["Somewhere 2010 Sofia Coppola scene Chateau Marmont", "Somewhere 2010 pool scene"],
    "Rivais": ["Challengers hotel room scene", "Challengers 2024 clip"],
    "Bergman / Sven Nykvist": ["Cries and Whispers scene", "Autumn Sonata scene piano", "Fanny and Alexander scene", "Scenes from a Marriage 1973 scene"],
    "Armand (2024)": ["Armand 2024 trailer Renate Reinsve", "Armand film Halfdan Ullmann Tøndel clip"],
    "Sturla Brandth Grøvlen": ["Victoria 2015 one take scene", "Another Round dance scene Mads Mikkelsen", "Shirley 2020 trailer"],
    "Chanel N°5 See You at 5": ["Chanel N°5 See You at 5 Margot Robbie Jacob Elordi film"],
    "Chanel Coco Mademoiselle 2011": ["Chanel Coco Mademoiselle 2011 Keira Knightley film Joe Wright"],
    "Chanel N°5 The One That I Want": ["Chanel N°5 The One That I Want Gisele Bundchen Baz Luhrmann"],
    "Miss Dior Natalie Portman": ["Miss Dior Natalie Portman Sofia Coppola 2013", "Miss Dior Natalie Portman Anton Corbijn 2015"],
    "Casas Lautner / Stahl House": ["Sheats-Goldstein house in movies", "Stahl House film scenes"],
}

def busca(q, n=6):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "-J", f"ytsearch{n}:{q}"], capture_output=True, text=True, encoding="utf-8")
    try:
        return json.loads(r.stdout).get("entries", [])
    except Exception:
        return []

with open("candidatos-youtube.tsv", "w", encoding="utf-8") as f:
    f.write("obra\tbusca\ttitulo\tcanal\tduracao_s\turl\n")
    for obra, qs in BUSCAS.items():
        for q in qs:
            for e in busca(q):
                f.write(f"{obra}\t{q}\t{(e.get('title') or '').replace(chr(9),' ')}\t{e.get('channel') or e.get('uploader') or ''}\t{int(e.get('duration') or 0)}\thttps://www.youtube.com/watch?v={e.get('id')}\n")
        print(obra, file=sys.stderr)
