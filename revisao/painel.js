(function () {
  var SHARE = "https://jetour-revisao.studio-photon.workers.dev/sala";
  var room = {};
  var dirty = {};
  var shareTimer = 0;
  var motion = window.matchMedia("(prefers-reduced-motion: reduce)");
  try { localStorage.removeItem("jetour-revisao-v1"); } catch (e) { /* a sala não fica no computador */ }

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
    var row = room[id] || { approved: false, out: false, note: "", label: "" };
    if (row.approved && row.out) row.approved = false;
    return row;
  }
  function knownIds() {
    var ids = {};
    cards.forEach(function (card) { ids[card.id] = true; });
    return ids;
  }
  function marked() {
    var ids = knownIds();
    return Object.keys(room).filter(function (id) { return ids[id] && room[id] && room[id].out; });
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
    var row = room[id] || { approved: false, out: false, note: "", label: label };
    Object.keys(patch).forEach(function (key) {
      if (key === "clearNote") return;
      row[key] = patch[key];
    });
    if (row.approved && row.out) {
      if (patch.approved) row.out = false;
      else row.approved = false;
    }
    row.label = label;
    if (!row.approved && !row.out && !String(row.note || "").trim()) delete room[id];
    else room[id] = row;
    dirty[id] = (dirty[id] || 0) + 1;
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

  function cardBody(id) {
    var row = room[id];
    if (!row) return { approved: false, out: false, note: "", label: "" };
    var body = {
      approved: !!row.approved,
      out: !!row.out,
      note: String(row.note || ""),
      label: String(row.label || "")
    };
    if (body.approved && body.out) body.approved = false;
    return body;
  }
  function applyRoom(data) {
    if (!data || typeof data !== "object") return;
    var ids = knownIds();
    var next = {};
    Object.keys(data).forEach(function (id) {
      if (!ids[id] || dirty[id]) return;
      next[id] = data[id];
    });
    Object.keys(dirty).forEach(function (id) {
      if (room[id]) next[id] = room[id];
    });
    room = next;
    cards.forEach(function (card) { paint(card.id); });
    renderQueue();
  }
  function shareNow() {
    var ids = Object.keys(dirty);
    if (!SHARE || !ids.length) return;
    var batch = {};
    var stamp = {};
    ids.forEach(function (id) {
      stamp[id] = dirty[id];
      batch[id] = cardBody(id);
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
        if (dirty[id] === stamp[id]) delete dirty[id];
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
  renderQueue();
  pull();
  window.setInterval(pull, 4000);
})();
