(function () {
  var KEY = "jetour-revisao-v1";
  var SHARE = "https://jetour-revisao.studio-photon.workers.dev/revisao";
  var tombs = {};
  var shareTimer = 0;
  var sending = false;
  var motion = window.matchMedia("(prefers-reduced-motion: reduce)");

  function load() {
    try { return JSON.parse(localStorage.getItem(KEY) || "{}"); }
    catch (e) { return {}; }
  }
  function save(data) { localStorage.setItem(KEY, JSON.stringify(data)); }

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
    return cap ? cap.textContent.replace(/\s+/g, " ").trim() : idFor(el);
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
    if (video) return { kind: "video", id: video, caption: caption };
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
  var commentLabel = document.createElement("label");
  commentLabel.className = "rev-comment-label";
  commentLabel.append(document.createTextNode("Comentário"));
  var bigNote = document.createElement("textarea");
  bigNote.className = "rev-note-lg";
  commentLabel.append(bigNote);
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
  sheet.append(commentLabel, choices);
  page.append(bar, stage, sheet);
  document.body.append(page);

  var dock = document.createElement("div");
  dock.className = "rev-dock";
  dock.setAttribute("role", "region");
  dock.setAttribute("aria-label", "Revisão do documento");
  var status = document.createElement("p");
  status.className = "rev-status";
  status.setAttribute("aria-live", "polite");
  status.textContent = "Lendo a revisão da equipe…";
  dock.append(status);
  document.body.append(dock);

  var cards = [];
  var currentId = "";
  var currentEl = null;

  function rowOf(id) {
    var row = load()[id] || { approved: false, out: false, note: "", label: "" };
    if (row.approved && row.out) row.approved = false;
    return row;
  }
  function knownIds() {
    var ids = {};
    cards.forEach(function (card) { ids[card.id] = true; });
    return ids;
  }
  function marked() {
    var data = load();
    var ids = knownIds();
    return Object.keys(data).filter(function (id) { return ids[id] && data[id] && data[id].out; });
  }
  function renderQueue() {
    var n = marked().length;
    status.textContent = n
      ? n + " not approved. A equipe vê a mesma revisão."
      : "A equipe vê a mesma revisão.";
  }
  function paint(id) {
    var row = rowOf(id);
    cards.forEach(function (card) {
      if (card.id !== id) return;
      card.yes.checked = !!row.approved;
      card.no.checked = !!row.out;
      if (document.activeElement !== card.note) card.note.value = row.note || "";
      card.host.classList.toggle("rev-in", !!row.approved);
      card.host.classList.toggle("rev-out", !!row.out);
    });
    if (currentId === id) {
      yes.input.checked = !!row.approved;
      no.input.checked = !!row.out;
      if (document.activeElement !== bigNote) bigNote.value = row.note || "";
    }
  }
  function writeRow(id, label, patch) {
    var all = load();
    var row = all[id] || { approved: false, out: false, note: "", label: label };
    Object.keys(patch).forEach(function (key) { row[key] = patch[key]; });
    if (row.approved && row.out) {
      if (patch.approved) row.out = false;
      else row.approved = false;
    }
    row.label = label;
    row.at = Date.now();
    if (patch.clearNote) row.clearNote = true;
    else delete row.clearNote;
    if (!row.approved && !row.out && !String(row.note || "").trim()) {
      tombs[id] = { approved: false, out: false, note: "", label: label, at: row.at };
      delete all[id];
    } else {
      delete tombs[id];
      all[id] = row;
    }
    save(all);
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
      frame.src = "https://www.youtube-nocookie.com/embed/" + media.id + "?rel=0";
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
      if (node !== page) node.inert = inert;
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
    bigNote.value = rowOf(id).note || "";
    yes.input.checked = !!rowOf(id).approved;
    no.input.checked = !!rowOf(id).out;
    page.hidden = false;
    document.body.classList.add("rev-lock");
    if (motion.matches) page.classList.add("is-open");
    else requestAnimationFrame(function () {
      requestAnimationFrame(function () { page.classList.add("is-open"); });
    });
    setBehind(true);
    back.focus();
    if (push && !(history.state && history.state.rev === "jetour-ficha" && history.state.id === id)) {
      history.pushState({ rev: "jetour-ficha", id: id }, "", location.href);
    }
  }

  document.querySelectorAll("figure.ref-card, button.loc-card").forEach(function (el) {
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
    var box = document.createElement("div");
    box.className = "rev-box";
    var cardYes = choice("rev-yes", "approved");
    var cardNo = choice("rev-no", "not approved");
    var note = document.createElement("input");
    note.type = "text";
    note.className = "rev-note";
    note.placeholder = "Comentário";
    note.setAttribute("aria-label", "Comentário: " + labelFor(el));
    box.append(cardYes.label, cardNo.label, note);
    host.append(box);
    var card = { id: id, el: el, host: host, yes: cardYes.input, no: cardNo.input, note: note };
    cards.push(card);
    paint(id);
    function commit(patch) { writeRow(id, labelFor(el), patch); }
    cardYes.input.addEventListener("change", function () {
      commit({ approved: cardYes.input.checked, out: cardYes.input.checked ? false : cardNo.input.checked });
    });
    cardNo.input.addEventListener("change", function () {
      commit({ out: cardNo.input.checked, approved: cardNo.input.checked ? false : cardYes.input.checked });
    });
    note.addEventListener("input", function () {
      var text = note.value.trim();
      commit({ note: text, clearNote: !text });
    });
    el.addEventListener("click", function (event) {
      if (event.target.closest(".rev-box")) return;
      var escaleta = el.querySelector("a[href='escaleta-gustavo-morais.html']");
      if (escaleta && escaleta.contains(event.target)) return;
      event.preventDefault();
      event.stopImmediatePropagation();
      openFrom(el, true);
    }, true);
  });

  yes.input.addEventListener("change", function () {
    if (!currentId || !currentEl) return;
    writeRow(currentId, labelFor(currentEl), {
      approved: yes.input.checked,
      out: yes.input.checked ? false : no.input.checked
    });
  });
  no.input.addEventListener("change", function () {
    if (!currentId || !currentEl) return;
    writeRow(currentId, labelFor(currentEl), {
      out: no.input.checked,
      approved: no.input.checked ? false : yes.input.checked
    });
  });
  bigNote.addEventListener("input", function () {
    if (!currentId || !currentEl) return;
    var text = bigNote.value.trim();
    writeRow(currentId, labelFor(currentEl), { note: text, clearNote: !text });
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

  function reviewRow(row) {
    var next = {
      approved: !!(row && row.approved),
      out: !!(row && row.out),
      note: row && row.note ? String(row.note) : "",
      label: row && row.label ? String(row.label) : "",
      at: Number(row && row.at) || 0
    };
    if (row && row.clearNote) next.clearNote = true;
    if (next.approved && next.out) next.approved = false;
    return next;
  }
  function forgetMissing() {
    var all = load();
    var ids = knownIds();
    var changed = false;
    Object.keys(all).forEach(function (id) {
      if (ids[id]) return;
      delete all[id];
      changed = true;
    });
    if (changed) save(all);
  }
  function payload() {
    var all = load();
    var ids = knownIds();
    var out = {};
    Object.keys(all).forEach(function (id) {
      if (!ids[id]) return;
      out[id] = reviewRow(all[id]);
    });
    Object.keys(tombs).forEach(function (id) {
      if (ids[id]) out[id] = tombs[id];
    });
    return out;
  }
  function applyRemote(data) {
    if (!data || typeof data !== "object") return;
    var ids = knownIds();
    var all = load();
    var changed = false;
    Object.keys(data).forEach(function (id) {
      if (!ids[id]) return;
      var remote = reviewRow(data[id]);
      var local = all[id];
      if (local && (local.at || 0) > remote.at) {
        if (!String(local.note || "").trim() && remote.note.trim()) {
          local.note = remote.note;
          all[id] = local;
          changed = true;
        }
        return;
      }
      if (tombs[id] && tombs[id].at > remote.at) return;
      if (!remote.approved && !remote.out && !remote.note.trim()) {
        if (all[id]) {
          delete all[id];
          changed = true;
        }
        return;
      }
      all[id] = remote;
      changed = true;
    });
    if (!changed) return;
    save(all);
    cards.forEach(function (card) { paint(card.id); });
    renderQueue();
  }
  function heldLocal(remote) {
    var all = load();
    var ids = knownIds();
    var held = false;
    Object.keys(all).forEach(function (id) {
      if (held || !ids[id]) return;
      var local = all[id];
      var other = remote && remote[id];
      if (!other) {
        held = true;
        return;
      }
      if ((local.at || 0) <= (Number(other.at) || 0)) return;
      var localNote = String(local.note || "").trim();
      var remoteNote = String(other.note || "").trim();
      if (!localNote && remoteNote && !!local.approved === !!other.approved && !!local.out === !!other.out) return;
      if (localNote !== remoteNote || !!local.approved !== !!other.approved || !!local.out !== !!other.out) held = true;
    });
    return held;
  }
  function shareNow() {
    if (!SHARE) {
      status.textContent = "A revisão fica nesta tela até o receptor da equipe estar no ar.";
      return;
    }
    sending = true;
    var sentTombs = tombs;
    fetch(SHARE, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload()),
      signal: AbortSignal.timeout(8000)
    }).then(function (res) {
      if (!res.ok) throw new Error("HTTP " + res.status);
      return res.json();
    }).then(function (data) {
      Object.keys(sentTombs).forEach(function (id) {
        if (tombs[id] === sentTombs[id]) delete tombs[id];
      });
      applyRemote(data);
      renderQueue();
    }).catch(function () {
      status.textContent = "A revisão ficou nesta tela. O compartilhamento não respondeu.";
    }).then(function () {
      sending = false;
    });
  }
  function pull() {
    if (!SHARE || sending) return;
    fetch(SHARE, { signal: AbortSignal.timeout(8000) })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (data) {
        applyRemote(data);
        if (heldLocal(data)) shareNow();
        else renderQueue();
      })
      .catch(function () {
        status.textContent = "A revisão desta tela está aberta. A equipe ainda não entrou.";
        if (heldLocal(null)) shareNow();
      });
  }
  forgetMissing();
  renderQueue();
  pull();
  window.setInterval(pull, 4000);
})();
