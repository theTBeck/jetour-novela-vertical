(function () {
  var SHARE = "https://jetour-revisao.studio-photon.workers.dev/sala";
  var LIVE = SHARE.replace(/^http/, "ws");
  var NAME_KEY = "jetour-pessoa-v1";
  var TEAM = ["Giovanna Postiglione", "Gustavo Morais", "Thiago Beck"];
  var room = {};
  var dirty = {};
  var deltas = {};
  var shareTimer = 0;
  var motion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var personName = "";
  try { localStorage.removeItem("jetour-revisao-v1"); } catch (e) { /* a sala não fica no computador */ }
  try { personName = localStorage.getItem(NAME_KEY) || ""; } catch (e2) { /* o nome fica só nesta tela */ }
  if (TEAM.indexOf(personName) < 0) personName = "";
  try { localStorage.removeItem("jetour-chave-v1"); } catch (e3) { /* a chave saiu do documento */ }

  function idFor(el) {
    if (el.dataset && el.dataset.loc) return "loc:" + el.dataset.loc;
    if (el.matches("button.loc-card")) return "loc:" + (el.getAttribute("commandfor") || "");
    var img = el.querySelector("img");
    if (img) return "img:" + (img.getAttribute("src") || "");
    var clip = el.querySelector("video");
    if (clip && clip.getAttribute("src")) return "vid:" + clip.getAttribute("src");
    var link = el.querySelector("a[href]");
    return link ? "vid:" + (link.getAttribute("href") || "") : "";
  }
  function labelFor(el) {
    var cap = el.querySelector("figcaption, span");
    if (!cap) return idFor(el);
    var strong = cap.querySelector("strong");
    if (strong && el.matches("button.loc-card")) {
      var rest = cap.textContent.replace(strong.textContent, "").replace(/\s+/g, " ").trim();
      return strong.textContent.trim() + (rest ? " · " + rest : "");
    }
    return cap.textContent.replace(/\s+/g, " ").trim();
  }
  function youtubeId(href) {
    try {
      var url = new URL(href);
      if (url.hostname === "youtu.be") return url.pathname.replace(/^\//, "").split("/")[0];
      var watch = url.searchParams.get("v");
      if (watch) return watch;
      var parts = url.pathname.split("/");
      var at = parts.indexOf("embed");
      if (at >= 0 && parts[at + 1]) return parts[at + 1];
    } catch (e) { /* endereço fora do padrão */ }
    return "";
  }
  function mediaFor(el) {
    var caption = labelFor(el);
    var link = el.querySelector("a[href]");
    var video = link ? youtubeId(link.href) : "";
    if (video) return { kind: "video", id: video, caption: caption, start: el.dataset.start || "", end: el.dataset.end || "" };
    var clip = el.querySelector("video");
    var fileSrc = clip ? (clip.getAttribute("src") || "") : "";
    if (!fileSrc && link && /\.mp4($|\?)/i.test(link.getAttribute("href") || "")) fileSrc = link.getAttribute("href");
    if (fileSrc) return { kind: "file", src: fileSrc, caption: caption };
    var srcs = [];
    var card = el.querySelector("img");
    if (card && card.getAttribute("src")) srcs.push(card.getAttribute("src"));
    if (el.dataset && el.dataset.loc) {
      var dlg = document.getElementById(el.dataset.loc);
      if (dlg) {
        dlg.querySelectorAll("img").forEach(function (pic) {
          var src = pic.getAttribute("src");
          if (src && srcs.indexOf(src) < 0) srcs.push(src);
        });
      }
    }
    return { kind: "image", srcs: srcs, caption: caption };
  }
  function ensureThumb(el) {
    var img = el.querySelector("img, video");
    if (!img || img.closest(".rev-thumb")) return;
    var parent = img.parentElement;
    if (parent && parent.matches("a")) {
      parent.classList.add("rev-thumb");
      return;
    }
    var frame = document.createElement("div");
    frame.className = "rev-thumb";
    if (!el.matches("button.loc-card")) {
      var w = img.getAttribute("width");
      var h = img.getAttribute("height");
      if (w && h) frame.style.aspectRatio = w + " / " + h;
    }
    img.replaceWith(frame);
    frame.append(img);
    if (el.matches("figure.ref-card") && !frame.closest("a, button")) {
      var opener = document.createElement("button");
      opener.type = "button";
      opener.className = "rev-open";
      opener.setAttribute("aria-label", labelFor(el));
      frame.replaceWith(opener);
      opener.append(frame);
    }
  }
  function personNameNow() {
    return personName.replace(/\s+/g, " ").trim().slice(0, 80);
  }
  function commentId() {
    return "c" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  }

  var page = document.createElement("section");
  page.className = "rev-page";
  page.hidden = true;
  page.setAttribute("aria-labelledby", "rev-page-title");
  var bar = document.createElement("div");
  bar.className = "rev-page-bar";
  var back = document.createElement("button");
  back.type = "button";
  back.className = "rev-back";
  back.textContent = "Voltar";
  var title = document.createElement("h2");
  title.className = "rev-page-title";
  title.id = "rev-page-title";
  bar.append(back, title);
  var stage = document.createElement("div");
  stage.className = "rev-stage";
  var sheet = document.createElement("div");
  sheet.className = "rev-sheet";
  var pageMarks = document.createElement("ul");
  pageMarks.className = "rev-marks";
  var pageComments = document.createElement("ul");
  pageComments.className = "rev-comments";
  var commentLabel = document.createElement("label");
  commentLabel.className = "rev-comment-label";
  commentLabel.htmlFor = "rev-comentario-pagina";
  commentLabel.append(document.createTextNode("Comentário"));
  var bigNote = document.createElement("textarea");
  bigNote.className = "rev-note-lg";
  bigNote.id = "rev-comentario-pagina";
  commentLabel.append(bigNote);
  var publish = document.createElement("button");
  publish.type = "button";
  publish.className = "rev-publish";
  publish.textContent = "Publicar comentário";
  var choices = document.createElement("div");
  choices.className = "rev-choices";
  function choice(className, text) {
    var label = document.createElement("label");
    var input = document.createElement("input");
    input.type = "checkbox";
    input.className = className;
    var span = document.createElement("span");
    span.textContent = text;
    label.append(input, span);
    return { label: label, input: input };
  }
  var yes = choice("rev-yes", "approved");
  var no = choice("rev-no", "not approved");
  choices.append(yes.label, no.label);
  sheet.append(pageMarks, pageComments, commentLabel, publish, choices);
  page.append(bar, stage, sheet);
  document.body.append(page);

  var dock = document.createElement("div");
  dock.className = "rev-dock";
  dock.setAttribute("role", "region");
  dock.setAttribute("aria-label", "Revisão do documento");
  var personLabel = document.createElement("label");
  personLabel.className = "rev-pessoa";
  personLabel.htmlFor = "rev-pessoa";
  personLabel.append(document.createTextNode("Quem está revisando"));
  var personHint = document.createElement("span");
  personHint.id = "rev-pessoa-hint";
  personHint.textContent = "A marca e o comentário saem com este nome.";
  var nameInput = document.createElement("select");
  nameInput.id = "rev-pessoa";
  nameInput.required = true;
  nameInput.setAttribute("aria-describedby", "rev-pessoa-hint");
  var blank = document.createElement("option");
  blank.value = "";
  blank.textContent = "Escolha seu nome";
  nameInput.append(blank);
  TEAM.forEach(function (name) {
    var opt = document.createElement("option");
    opt.value = name;
    opt.textContent = name;
    nameInput.append(opt);
  });
  nameInput.value = personName;
  personLabel.append(personHint, nameInput);
  var live = document.createElement("span");
  live.className = "rev-live";
  live.textContent = "Conectando…";
  var status = document.createElement("p");
  status.className = "rev-status";
  status.setAttribute("aria-live", "polite");
  status.textContent = "Lendo a revisão da equipe…";
  var VIEW_KEY = "jetour-ver-v1";
  var viewLabel = document.createElement("label");
  viewLabel.className = "rev-pessoa";
  viewLabel.htmlFor = "rev-ver";
  viewLabel.append(document.createTextNode("Ver revisão de"));
  var viewSelect = document.createElement("select");
  viewSelect.id = "rev-ver";
  [["*", "Todos"]].concat(TEAM.map(function (n) { return [n, n]; })).forEach(function (pair) {
    var opt = document.createElement("option");
    opt.value = pair[0];
    opt.textContent = pair[1];
    viewSelect.append(opt);
  });
  try { viewSelect.value = localStorage.getItem(VIEW_KEY) || "*"; } catch (e) { viewSelect.value = "*"; }
  if (!viewSelect.value) viewSelect.value = "*";
  viewLabel.append(viewSelect);
  dock.append(personLabel, viewLabel, live, status);
  function viewing() { return viewSelect.value || "*"; }
  viewSelect.addEventListener("change", function () {
    try { localStorage.setItem(VIEW_KEY, viewing()); } catch (e) { /* a escolha fica só nesta tela */ }
    cards.forEach(function (card) { paint(card.id); });
    renderQueue();
  });
  document.body.append(dock);
  function syncDockHeight() {
    document.documentElement.style.setProperty("--rev-dock-h", dock.offsetHeight + "px");
  }
  syncDockHeight();
  if ("ResizeObserver" in window) new ResizeObserver(syncDockHeight).observe(dock);
  nameInput.addEventListener("change", function () {
    personName = nameInput.value;
    try { localStorage.setItem(NAME_KEY, personName); } catch (e) { /* o nome fica só nesta tela */ }
    cards.forEach(function (card) { paint(card.id); });
  });

  var cards = [];
  var currentId = "";
  var currentEl = null;

  function emptyRow(label) {
    return { label: label || "", people: {}, comments: [] };
  }
  function normalizeRow(row, label) {
    if (!row || typeof row !== "object") return emptyRow(label);
    if (!row.people && !row.comments && (row.approved !== undefined || row.note !== undefined || row.out !== undefined)) {
      var legacy = emptyRow(row.label || label);
      if (row.approved || row.out) legacy.people.Equipe = { approved: !!row.approved, out: !!row.out && !row.approved };
      if (String(row.note || "").trim()) legacy.comments.push({ id: "legado-equipe", name: "Equipe", text: String(row.note).trim() });
      return legacy;
    }
    var people = {};
    var source = row.people || {};
    Object.keys(source).forEach(function (name) {
      var flags = source[name] || {};
      people[name] = { approved: !!flags.approved, out: !!flags.out };
    });
    var comments = [];
    (row.comments || []).forEach(function (item) {
      if (!item || !item.id || !item.name || !item.text) return;
      comments.push({ id: String(item.id), name: String(item.name), text: String(item.text) });
    });
    return { label: String(row.label || label || ""), people: people, comments: comments };
  }
  function rowOf(id) {
    return normalizeRow(room[id], "");
  }
  function knownIds() {
    var ids = {};
    cards.forEach(function (card) { ids[card.id] = true; });
    return ids;
  }
  function requireName() {
    var name = personNameNow();
    if (TEAM.indexOf(name) >= 0) return name;
    status.textContent = "Escolha seu nome no rodapé para a equipe ver a sua marca.";
    nameInput.focus();
    return "";
  }
  function fillMarks(list, row, all) {
    list.replaceChildren();
    var who = all ? "*" : viewing();
    Object.keys(row.people).sort().forEach(function (name) {
      if (who !== "*" && name !== who) return;
      var flags = row.people[name];
      if (!flags.approved && !flags.out) return;
      var item = document.createElement("li");
      item.className = flags.approved ? "is-yes" : "is-no";
      item.textContent = (flags.approved ? "✓ " : "✕ ") + name + " · " + (flags.approved ? "approved" : "not approved");
      list.append(item);
    });
  }
  function fillComments(list, row, id, all) {
    list.replaceChildren();
    var me = personNameNow();
    var view = all ? "*" : viewing();
    row.comments.forEach(function (item) {
      if (view !== "*" && item.name !== view) return;
      var line = document.createElement("li");
      var who = document.createElement("strong");
      who.textContent = item.name;
      var said = document.createElement("p");
      said.textContent = item.text;
      line.append(who, said);
      if (me && item.name === me) {
        var drop = document.createElement("button");
        drop.type = "button";
        drop.className = "rev-drop";
        drop.textContent = "Apagar";
        drop.setAttribute("aria-label", "Apagar o seu comentário: " + item.text.slice(0, 60));
        drop.addEventListener("click", function (event) {
          event.preventDefault();
          event.stopPropagation();
          removeComment(id, item.id);
        });
        who.append(document.createTextNode(" "), drop);
      }
      list.append(line);
    });
  }
  function renderQueue() {
    var n = 0;
    var ids = knownIds();
    Object.keys(room).forEach(function (id) {
      if (!ids[id] || !room[id] || !room[id].people) return;
      Object.keys(room[id].people).forEach(function (name) {
        if (room[id].people[name].out) n += 1;
      });
    });
    var who = viewing();
    if (who !== "*") {
      var yesN = 0, noN = 0, saidN = 0, seen = {};
      cards.forEach(function (card) {
        if (seen[card.id] || !room[card.id]) return;
        seen[card.id] = true;
        var row = normalizeRow(room[card.id], "");
        var f = row.people[who];
        if (f && f.approved) yesN += 1;
        if (f && f.out) noN += 1;
        row.comments.forEach(function (c) { if (c.name === who) saidN += 1; });
      });
      status.textContent = who + ": " + yesN + " approved, " + noN + " not approved, " + saidN + " comentários. O que não passou por " + who.split(" ")[0] + " fica apagado.";
      return;
    }
    status.textContent = n
      ? n + " not approved. A equipe vê a mesma revisão."
      : "A equipe vê a mesma revisão.";
  }
  function paint(id) {
    var row = rowOf(id);
    var mine = row.people[personNameNow()] || { approved: false, out: false };
    var who = viewing();
    var touched = who === "*" || !!(row.people[who] && (row.people[who].approved || row.people[who].out)) ||
      row.comments.some(function (c) { return c.name === who; });
    cards.forEach(function (card) {
      if (card.id !== id) return;
      fillMarks(card.marks, row);
      var said = row.comments.filter(function (c) { return who === "*" || c.name === who; }).length;
      card.count.textContent = said ? said + (said === 1 ? " comentário" : " comentários") : "";
      card.host.classList.toggle("rev-in", !!mine.approved);
      card.host.classList.toggle("rev-out", !!mine.out);
      card.host.classList.toggle("rev-dim", !touched);
    });
    if (currentId === id) {
      yes.input.checked = !!mine.approved;
      no.input.checked = !!mine.out;
      fillMarks(pageMarks, row, true);
      fillComments(pageComments, row, id, true);
    }
  }
  function queueDelta(id, label, piece) {
    var delta = deltas[id] || { label: label, comments: [] };
    delta.label = label;
    if (piece.person) delta.person = piece.person;
    if (piece.comment) delta.comments.push(piece.comment);
    if (piece.remove) {
      var still = delta.comments.filter(function (item) { return item.id !== piece.remove; });
      if (still.length === delta.comments.length) {
        delta.remove = (delta.remove || []).concat(piece.remove);
        delta.by = piece.by;
      }
      delta.comments = still;
    }
    deltas[id] = delta;
    dirty[id] = (dirty[id] || 0) + 1;
  }
  function remember(id, row) {
    if (!Object.keys(row.people).length && !row.comments.length) delete room[id];
    else room[id] = row;
  }
  function setPerson(id, label, approved, out) {
    var name = requireName();
    if (!name) {
      paint(id);
      return;
    }
    var row = normalizeRow(room[id], label);
    if (!approved && !out) delete row.people[name];
    else row.people[name] = { approved: !!approved, out: !!out };
    row.label = label;
    remember(id, row);
    queueDelta(id, label, { person: { name: name, approved: !!approved, out: !!out } });
    paint(id);
    renderQueue();
    scheduleShare();
  }
  function addComment(id, label, text) {
    var name = requireName();
    var clean = String(text || "").trim().slice(0, 2000);
    if (!name || !clean) return false;
    var row = normalizeRow(room[id], label);
    var comment = { id: commentId(), name: name, text: clean };
    row.comments.push(comment);
    row.label = label;
    room[id] = row;
    queueDelta(id, label, { comment: comment });
    paint(id);
    renderQueue();
    scheduleShare();
    return true;
  }
  function removeComment(id, commentKey) {
    var name = requireName();
    if (!name) return;
    var row = normalizeRow(room[id], "");
    var target = row.comments.filter(function (item) { return item.id === commentKey; })[0];
    if (!target || target.name !== name) return;
    row.comments = row.comments.filter(function (item) { return item.id !== commentKey; });
    remember(id, row);
    queueDelta(id, row.label, { remove: commentKey, by: name });
    paint(id);
    renderQueue();
    scheduleShare();
  }
  function scheduleShare() {
    window.clearTimeout(shareTimer);
    shareTimer = window.setTimeout(shareNow, 700);
  }

  function fillStage(media) {
    stage.replaceChildren();
    if (media.kind === "video") {
      var frame = document.createElement("iframe");
      frame.className = "rev-player";
      var cut = "";
      if (/^\d+$/.test(media.start || "")) cut += "&start=" + media.start;
      if (/^\d+$/.test(media.end || "")) cut += "&end=" + media.end;
      frame.src = "https://www.youtube-nocookie.com/embed/" + media.id + "?rel=0" + cut;
      frame.title = media.caption;
      frame.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
      frame.allowFullscreen = true;
      stage.append(frame);
      return;
    }
    if (media.kind === "file") {
      var player = document.createElement("video");
      player.className = "rev-player";
      player.controls = true;
      player.playsInline = true;
      player.preload = "metadata";
      player.src = media.src;
      player.width = 1280;
      player.height = 720;
      stage.append(player);
      return;
    }
    if (media.srcs.length > 1) {
      var scroller = document.createElement("div");
      scroller.className = "rev-snap";
      scroller.tabIndex = 0;
      scroller.setAttribute("role", "region");
      scroller.setAttribute("aria-label", media.caption);
      media.srcs.forEach(function (src) {
        var pic = document.createElement("img");
        pic.src = src;
        pic.alt = media.caption;
        scroller.append(pic);
      });
      stage.append(scroller);
      return;
    }
    var pic = document.createElement("img");
    pic.src = media.srcs[0];
    pic.alt = media.caption;
    stage.append(pic);
  }
  function setBehind(inert) {
    Array.prototype.forEach.call(document.body.children, function (node) {
      if (node === page || node === dock) return;
      node.inert = inert;
    });
  }
  function hidePage() {
    if (page.hidden) return;
    page.classList.remove("is-open");
    var done = function () {
      page.hidden = true;
      stage.replaceChildren();
      document.body.classList.remove("rev-lock");
      setBehind(false);
      if (currentEl) {
        var focus = currentEl.matches("button, a") ? currentEl : currentEl.querySelector("a");
        if (focus) focus.focus();
      }
      currentId = "";
      currentEl = null;
    };
    if (motion.matches) done();
    else page.addEventListener("transitionend", done, { once: true });
  }
  function openFrom(el, push) {
    var id = idFor(el);
    var media = mediaFor(el);
    if (media.kind === "video" && !media.id) return;
    if (media.kind === "file" && !media.src) return;
    if (media.kind === "image" && !media.srcs.length) return;
    currentId = id;
    currentEl = el;
    title.textContent = media.caption;
    fillStage(media);
    bigNote.value = "";
    page.hidden = false;
    document.body.classList.add("rev-lock");
    if (motion.matches) page.classList.add("is-open");
    else requestAnimationFrame(function () {
      requestAnimationFrame(function () { page.classList.add("is-open"); });
    });
    setBehind(true);
    back.focus();
    paint(id);
    if (push && !(history.state && history.state.rev === "jetour-ficha" && history.state.id === id)) {
      history.pushState({ rev: "jetour-ficha", id: id }, "", location.href);
    }
  }

  function buildBox(id, el, host, getLabel) {
    var box = document.createElement("button");
    box.type = "button";
    box.className = "rev-box";
    box.setAttribute("aria-label", "Revisar: " + getLabel());
    var marks = document.createElement("ul");
    marks.className = "rev-marks";
    var count = document.createElement("span");
    count.className = "rev-count";
    var cue = document.createElement("span");
    cue.className = "rev-cue";
    cue.textContent = "Revisar";
    box.append(marks, count, cue);
    box.addEventListener("click", function (event) {
      event.preventDefault();
      event.stopPropagation();
      openFrom(el, true);
    });
    var card = { id: id, el: el, host: host, marks: marks, count: count };
    cards.push(card);
    return box;
  }

  document.querySelectorAll("figure.ref-card, button.loc-card").forEach(function (el, index) {
    if (el.matches("button.loc-card")) {
      el.dataset.loc = el.getAttribute("commandfor") || "";
      el.removeAttribute("command");
      el.removeAttribute("commandfor");
    }
    var id = idFor(el);
    if (!id || id.endsWith(":") || el.querySelector(".rev-box")) return;
    ensureThumb(el);
    var host = el;
    if (el.matches("button.loc-card")) {
      host = document.createElement("div");
      host.className = "rev-wrap";
      el.replaceWith(host);
      host.append(el);
    }
    var box = buildBox(id, el, host, function () { return labelFor(el); });
    host.append(box);
    paint(id);
    el.addEventListener("click", function (event) {
      var escaleta = el.querySelector("a[href='escaleta-gustavo-morais.html']");
      if (escaleta && escaleta.contains(event.target)) return;
      event.preventDefault();
      event.stopImmediatePropagation();
      openFrom(el, true);
    }, true);
  });

  yes.input.addEventListener("change", function () {
    if (!currentId || !currentEl) return;
    setPerson(currentId, labelFor(currentEl), yes.input.checked, no.input.checked);
  });
  no.input.addEventListener("change", function () {
    if (!currentId || !currentEl) return;
    setPerson(currentId, labelFor(currentEl), yes.input.checked, no.input.checked);
  });
  publish.addEventListener("click", function () {
    if (!currentId || !currentEl) return;
    if (addComment(currentId, labelFor(currentEl), bigNote.value)) bigNote.value = "";
  });
  back.addEventListener("click", function () {
    if (history.state && history.state.rev === "jetour-ficha") history.back();
    else hidePage();
  });
  window.addEventListener("popstate", function () {
    var state = history.state;
    if (state && state.rev === "jetour-ficha") {
      var found = null;
      cards.forEach(function (card) { if (card.id === state.id) found = card; });
      if (found) openFrom(found.el, false);
      return;
    }
    if (!page.hidden) hidePage();
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && !page.hidden) {
      event.preventDefault();
      if (history.state && history.state.rev === "jetour-ficha") history.back();
      else hidePage();
    }
  });

  function applyRoom(data) {
    if (!data || typeof data !== "object") return;
    var ids = knownIds();
    var next = {};
    Object.keys(data).forEach(function (id) {
      if (!ids[id] || dirty[id]) return;
      next[id] = normalizeRow(data[id], data[id].label);
    });
    Object.keys(dirty).forEach(function (id) {
      if (room[id]) next[id] = room[id];
    });
    room = next;
    cards.forEach(function (card) { paint(card.id); });
    renderQueue();
  }
  function shareNow() {
    var ids = Object.keys(deltas);
    if (!SHARE || !ids.length) return;
    var batch = {};
    var stamp = {};
    ids.forEach(function (id) {
      stamp[id] = dirty[id];
      batch[id] = {
        label: deltas[id].label,
        person: deltas[id].person,
        comments: deltas[id].comments.slice()
      };
      if (deltas[id].remove) {
        batch[id].remove = deltas[id].remove.slice();
        batch[id].by = deltas[id].by;
      }
    });
    fetch(SHARE, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(batch),
      signal: AbortSignal.timeout(8000)
    }).then(function (res) {
      if (!res.ok) throw new Error("HTTP " + res.status);
      return res.json();
    }).then(function (data) {
      ids.forEach(function (id) {
        if (dirty[id] !== stamp[id]) return;
        delete dirty[id];
        delete deltas[id];
      });
      applyRoom(data);
    }).catch(function () {
      status.textContent = "A revisão ficou nesta tela. O compartilhamento não respondeu.";
    });
  }
  function pull() {
    if (!SHARE) return;
    fetch(SHARE, { signal: AbortSignal.timeout(8000) })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (data) {
        applyRoom(data);
      })
      .catch(function () {
        status.textContent = "A revisão desta tela está aberta. A equipe ainda não entrou.";
      });
  }
  var socket = null;
  var socketOpen = false;
  var retry = 1000;
  var pingTimer = 0;
  function showLive() {
    live.textContent = socketOpen ? "● Ao vivo" : "○ Reconectando…";
    live.classList.toggle("is-live", socketOpen);
  }
  function connect() {
    if (!("WebSocket" in window)) return;
    if (socket && (socket.readyState === 0 || socket.readyState === 1)) return;
    try { socket = new WebSocket(LIVE); } catch (e) { return; }
    socket.addEventListener("open", function () {
      socketOpen = true;
      retry = 1000;
      showLive();
      window.clearInterval(pingTimer);
      pingTimer = window.setInterval(function () {
        if (socket && socket.readyState === 1) socket.send("ping");
      }, 25000);
    });
    socket.addEventListener("message", function (event) {
      if (event.data === "pong") return;
      try { applyRoom(JSON.parse(event.data)); } catch (e) { /* mensagem fora do formato */ }
    });
    socket.addEventListener("close", function () {
      socketOpen = false;
      window.clearInterval(pingTimer);
      showLive();
      window.setTimeout(connect, retry);
      retry = Math.min(retry * 2, 15000);
    });
  }
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "visible") {
      connect();
      pull();
    }
  });
  renderQueue();
  pull();
  connect();
  showLive();
  // Sem a conexão ao vivo, a tela ainda busca a sala a cada 4 segundos.
  window.setInterval(function () { if (!socketOpen) pull(); }, 4000);
})();
