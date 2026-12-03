var CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, PUT, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Access-Control-Allow-Private-Network": "true",
  "Cache-Control": "no-store"
};

var ID = /^(img|loc|vid):[^\s"]{1,240}$/;
var COMMENT_ID = /^c[a-z0-9]{8,48}$/;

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

function cleanName(value) {
  var name = String(value || "").replace(/\s+/g, " ").trim().slice(0, 80);
  if (!name || /[\u0000-\u001f\u007f]/.test(name)) return "";
  return name;
}

function cleanComment(item) {
  if (!item || typeof item !== "object") return null;
  var id = String(item.id || "");
  if (id !== "legado-equipe" && !COMMENT_ID.test(id)) return null;
  var name = cleanName(item.name);
  var text = String(item.text || "").trim().slice(0, 2000);
  if (!name || !text) return null;
  return { id: id, name: name, text: text };
}

function fromLegacy(row) {
  var people = {};
  var comments = [];
  var approved = !!row.approved;
  var out = !!row.out;
  if (approved || out) people.Equipe = { approved: approved, out: out && !approved };
  var note = String(row.note || "").trim().slice(0, 2000);
  if (note) comments.push({ id: "legado-equipe", name: "Equipe", text: note });
  return { label: String(row.label || "").slice(0, 240), people: people, comments: comments };
}

function asStored(row) {
  if (!row || typeof row !== "object" || Array.isArray(row)) {
    return { label: "", people: {}, comments: [] };
  }
  if (row.people || Array.isArray(row.comments)) {
    var people = {};
    var source = row.people && typeof row.people === "object" ? row.people : {};
    Object.keys(source).slice(0, 40).forEach(function (name) {
      var clean = cleanName(name);
      var flags = source[name];
      if (!clean || !flags || typeof flags !== "object") return;
      if (!flags.approved && !flags.out) return;
      people[clean] = { approved: !!flags.approved, out: !!flags.out };
    });
    var comments = [];
    var list = Array.isArray(row.comments) ? row.comments : [];
    list.slice(0, 80).forEach(function (item) {
      var comment = cleanComment(item);
      if (!comment) return;
      if (comments.some(function (have) { return have.id === comment.id; })) return;
      comments.push(comment);
    });
    return { label: String(row.label || "").slice(0, 240), people: people, comments: comments };
  }
  return fromLegacy(row);
}

function present(row) {
  var stored = asStored(row);
  var names = Object.keys(stored.people);
  var anyApproved = names.some(function (name) { return stored.people[name].approved; });
  var anyOut = names.some(function (name) { return stored.people[name].out; });
  var note = stored.comments.map(function (item) {
    return item.name + ": " + item.text;
  }).join("\n").slice(0, 2000);
  return {
    label: stored.label,
    people: stored.people,
    comments: stored.comments,
    approved: anyApproved,
    out: anyOut && !anyApproved,
    note: note
  };
}

function isEmpty(row) {
  return !Object.keys(row.people).length && !row.comments.length;
}

function merge(current, incoming) {
  var base = asStored(current);
  if (!incoming || typeof incoming !== "object" || Array.isArray(incoming)) return base;
  if (incoming.person || Array.isArray(incoming.comments)) {
    if (incoming.label) base.label = String(incoming.label).slice(0, 240);
    if (incoming.person && typeof incoming.person === "object") {
      var name = cleanName(incoming.person.name);
      if (name) {
        var approved = !!incoming.person.approved;
        var out = !!incoming.person.out;
        if (!approved && !out) delete base.people[name];
        else base.people[name] = { approved: approved, out: out };
      }
    }
    if (Array.isArray(incoming.comments)) {
      incoming.comments.forEach(function (item) {
        var comment = cleanComment(item);
        if (!comment || base.comments.some(function (have) { return have.id === comment.id; })) return;
        if (base.comments.length < 80) base.comments.push(comment);
      });
    }
    return base;
  }
  if (
    Object.prototype.hasOwnProperty.call(incoming, "approved") ||
    Object.prototype.hasOwnProperty.call(incoming, "out") ||
    Object.prototype.hasOwnProperty.call(incoming, "note")
  ) {
    var legacy = fromLegacy(incoming);
    if (incoming.label) base.label = String(incoming.label).slice(0, 240);
    if (legacy.people.Equipe) base.people.Equipe = legacy.people.Equipe;
    else delete base.people.Equipe;
    if (legacy.comments.length) {
      var note = legacy.comments[0];
      var at = -1;
      base.comments.forEach(function (item, index) {
        if (item.id === "legado-equipe") at = index;
      });
      if (at >= 0) base.comments[at] = note;
      else if (base.comments.length < 80) base.comments.push(note);
    }
    return base;
  }
  return base;
}

function roomView(stored) {
  var view = {};
  Object.keys(stored || {}).forEach(function (id) {
    if (!ID.test(id)) return;
    var row = present(stored[id]);
    if (!isEmpty(asStored(row))) view[id] = row;
  });
  return view;
}

export class ReviewRoom {}

export class ReviewRoomV2 {}

export class ReviewRoomV3 {
  constructor(state) {
    this.state = state;
  }

  async fetch(request) {
    var url = new URL(request.url);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (url.pathname === "/revisao") {
      if (request.method === "GET") return json({});
      return json({ error: "sala nova" }, 410);
    }
    if (url.pathname !== "/sala") return json({ error: "caminho" }, 404);
    if (request.method === "GET") {
      var stored = await this.state.storage.get("sala");
      return json(roomView(stored || {}));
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
    var current = (await this.state.storage.get("sala")) || {};
    for (var i = 0; i < keys.length; i++) {
      var id = keys[i];
      if (!ID.test(id)) continue;
      var merged = merge(current[id], incoming[id]);
      if (isEmpty(merged)) delete current[id];
      else current[id] = merged;
    }
    if (Object.keys(current).length > 500) return json({ error: "tamanho" }, 413);
    await this.state.storage.put("sala", current);
    return json(roomView(current));
  }
}

export default {
  async fetch(request, env) {
    var id = env.REVIEW.idFromName("equipe");
    return env.REVIEW.get(id).fetch(request);
  }
};
