"""Aplica os X do Documento Mestre: corta o card e publica no GitHub.

Só escuta em 127.0.0.1. Não aceita pedido de outra máquina.
"""
from __future__ import annotations

import json
import re
import subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "documento-mestre.html"
HOST = "127.0.0.1"
PORT = 8767
ORIGIN = "http://127.0.0.1:8766"


def remove_figure(html: str, src: str) -> str:
    token = f'src="{src}"'
    pos = html.find(token)
    if pos < 0:
        raise ValueError(f"imagem ausente: {src}")
    start = html.rfind("<figure", 0, pos)
    end = html.find("</figure>", pos)
    if start < 0 or end < 0:
        raise ValueError(f"figure inválida: {src}")
    return html[:start] + html[end + len("</figure>") :]


def remove_button(html: str, loc_id: str) -> str:
    token = f'commandfor="{loc_id}"'
    pos = html.find(token)
    if pos < 0:
        raise ValueError(f"card ausente: {loc_id}")
    start = html.rfind("<button", 0, pos)
    end = html.find("</button>", pos)
    if start < 0 or end < 0:
        raise ValueError(f"botão inválido: {loc_id}")
    return html[:start] + html[end + len("</button>") :]


def remove_dialog(html: str, loc_id: str) -> str:
    match = re.search(rf'<dialog id="{re.escape(loc_id)}"[^>]*>', html)
    if not match:
        return html
    start = match.start()
    depth = 1
    index = match.end()
    while index < len(html):
        next_open = html.find("<dialog", index)
        next_close = html.find("</dialog>", index)
        if next_close < 0:
            raise ValueError(f"dialog sem fecho: {loc_id}")
        if next_open != -1 and next_open < next_close:
            depth += 1
            index = next_open + len("<dialog")
            continue
        depth -= 1
        index = next_close + len("</dialog>")
        if depth == 0:
            return html[:start] + html[index:]
    raise ValueError(f"dialog inválido: {loc_id}")


def valid_item(item: dict) -> str:
    item_id = item.get("id")
    if not isinstance(item_id, str):
        raise ValueError("id ausente")
    if item_id.startswith("img:"):
        src = item_id[4:]
        if not src.startswith("pesquisa/") or ".." in src or '"' in src:
            raise ValueError("imagem recusada")
        return item_id
    if item_id.startswith("loc:"):
        loc_id = item_id[4:]
        if not re.fullmatch(r"loc-[a-z0-9-]+", loc_id):
            raise ValueError("locação recusada")
        return item_id
    raise ValueError("id recusado")


def apply_items(items: list[dict]) -> list[str]:
    html = HTML.read_text(encoding="utf-8")
    cut: list[str] = []
    for item in items:
        item_id = valid_item(item)
        if item_id.startswith("img:"):
            html = remove_figure(html, item_id[4:])
        else:
            loc_id = item_id[4:]
            html = remove_button(html, loc_id)
            html = remove_dialog(html, loc_id)
        note = item.get("note") if isinstance(item.get("note"), str) else ""
        cut.append(item_id + (f" — {note}" if note else ""))
    if not cut:
        raise ValueError("nada para cortar")
    HTML.write_text(html, encoding="utf-8")
    return cut


def git_publish(cut: list[str]) -> str:
    message = "Corta referências marcadas com X no Documento Mestre.\n\n" + "\n".join(f"- {line}" for line in cut)
    subprocess.run(["git", "add", "--", "documento-mestre.html"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", message], cwd=ROOT, check=True)
    head = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    subprocess.run(["git", "push", "origin", "HEAD"], cwd=ROOT, check=True)
    return head.stdout.strip()


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", ORIGIN)
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self) -> None:
        self._send(204, {})

    def do_GET(self) -> None:
        if self.path != "/health":
            self._send(404, {"ok": False})
            return
        self._send(200, {"ok": True})

    def do_POST(self) -> None:
        if self.path != "/aplicar":
            self._send(404, {"ok": False, "error": "rota ausente"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > 200_000:
            self._send(400, {"ok": False, "error": "corpo inválido"})
            return
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            items = payload.get("items")
            if not isinstance(items, list) or not items:
                raise ValueError("lista vazia")
            cut = apply_items(items)
            commit = git_publish(cut)
        except Exception as exc:
            self._send(400, {"ok": False, "error": str(exc)})
            return
        self._send(200, {"ok": True, "commit": commit, "cut": cut})

    def log_message(self, fmt: str, *args) -> None:
        return


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"revisao em http://{HOST}:{PORT}")
    server.serve_forever()
