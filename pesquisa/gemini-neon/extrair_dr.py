"""Tira de deep-research.md as linhas de tabela com vídeo e separa as que ainda não foram assistidas."""
import re, json
vistos = set()
for l in open("assistidos.jsonl", encoding="utf-8"):
    d = json.loads(l)
    if "erro" not in d: vistos.add(d["url"][-11:])
obra = ""; linhas = []
for l in open("deep-research.md", encoding="utf-8"):
    if l.startswith("### "): obra = l[4:].strip()
    if l.startswith("|") and "http" in l:
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        m = re.search(r"https?://\S+", l)
        if not m: continue
        url = m.group(0).rstrip("|").strip()
        linhas.append((obra, c[0], url, c[2] if len(c) > 2 else "", c[3] if len(c) > 3 else "", c[4] if len(c) > 4 else ""))
novos = []
for o, cena, url, canal, ts, nota in linhas:
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{11})", url)
    vid = m.group(1) if m else None
    status = "ja" if vid in vistos else "novo"
    print(status, "|", o[:35], "|", cena[:45], "|", url[:60], "|", canal[:20], "|", nota[:60])

# lista-3.tsv: vídeos novos do YouTube, sem os que são só áudio
SO_AUDIO = {"zMY-LPoXJh4", "G46454eWZ_g", "zuZP1wjWlds", "GzlWh7YUWCs"}
feitos = set()
with open("lista-3.tsv", "w", encoding="utf-8") as f:
    for o, cena, url, canal, ts, nota in linhas:
        m = re.search(r"(?:v=|youtu\.be/|shorts/|live/)([A-Za-z0-9_-]{11})", url)
        if not m or "youtube" not in url: continue
        vid = m.group(1)
        if vid in vistos or vid in SO_AUDIO or vid in feitos: continue
        feitos.add(vid)
        f.write(f"{o}\thttps://www.youtube.com/watch?v={vid}\t{cena}. {nota}\n")
print(len(feitos), "na lista-3")
