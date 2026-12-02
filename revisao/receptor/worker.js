var CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, PUT, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Access-Control-Allow-Private-Network": "true",
  "Cache-Control": "no-store"
};

var ID = /^(img|loc|vid):[^\s"]{1,240}$/;

function json(data, status) {
  return new Response(JSON.stringify(data), {
    status: status || 200,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Access-Control-Allow-Origin": CORS["Access-Control-Allow-Origin"],
      "Access-Control-Allow-Methods": CORS["Access-Control-Allow-Methods"],
      "Access-Control-Allow-Headers": CORS["Access-Control-Allow-Headers"],
      "Access-Control-Allow-Private-Network": CORS["Access-Control-Allow-Private-Network"],
      "Cache-Control": CORS["Cache-Control"]
    }
  });
}

function cleanRow(row) {
  if (!row || typeof row !== "object" || Array.isArray(row)) return null;
  var note = String(row.note || "").slice(0, 2000);
  var label = String(row.label || "").slice(0, 240);
  var at = Number(row.at);
  if (!isFinite(at) || at < 0) at = 0;
  var approved = !!row.approved;
  var out = approved ? false : !!row.out;
  return { approved: approved, out: out, note: note, label: label, at: at };
}

export class ReviewRoom {
  constructor(state) {
    this.state = state;
  }

  async fetch(request) {
    var url = new URL(request.url);
    if (url.pathname !== "/revisao") return json({ error: "caminho" }, 404);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (request.method === "GET") {
      var stored = await this.state.storage.get("review");
      return json(stored || {});
    }
    if (request.method !== "PUT") return json({ error: "método" }, 405);
    var incoming;
    try {
      incoming = await request.json();
    } catch (err) {
      return json({ error: "json" }, 400);
    }
    if (!incoming || typeof incoming !== "object" || Array.isArray(incoming)) {
      return json({ error: "json" }, 400);
    }
    var keys = Object.keys(incoming);
    if (keys.length > 500) return json({ error: "tamanho" }, 413);
    var current = (await this.state.storage.get("review")) || {};
    for (var i = 0; i < keys.length; i++) {
      var id = keys[i];
      if (!ID.test(id)) continue;
      var raw = incoming[id];
      var row = cleanRow(raw);
      if (!row) continue;
      var prev = current[id];
      if (prev && (prev.at || 0) > row.at) continue;
      var clearNote = !!(raw && raw.clearNote);
      if (prev && !row.note.trim() && String(prev.note || "").trim() && !clearNote) row.note = prev.note;
      if (!row.approved && !row.out && !row.note.trim()) delete current[id];
      else current[id] = row;
    }
    await this.state.storage.put("review", current);
    return json(current);
  }
}

export default {
  async fetch(request, env) {
    var id = env.REVIEW.idFromName("equipe");
    return env.REVIEW.get(id).fetch(request);
  }
};
