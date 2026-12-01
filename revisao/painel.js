(function () {
  var KEY = "jetour-revisao-v1";
  var TOKEN_KEY = "jetour-revisao-token";
  var APPLY = "http://127.0.0.1:8767/aplicar";
  var HEALTH = "http://127.0.0.1:8767/health";
  var REPO = "theTBeck/jetour-novela-vertical";
  var REVIEW_PATH = "revisao/equipe.json";
  var RAW_REVIEW = "https://raw.githubusercontent.com/" + REPO + "/main/" + REVIEW_PATH;
  var PAGES_REVIEW = "https://thetbeck.github.io/jetour-novela-vertical/" + REVIEW_PATH;
  var API = "https://api.github.com/repos/" + REPO + "/contents/" + REVIEW_PATH;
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
  var cut = document.createElement("button");
  cut.type = "button";
  cut.textContent = "Cortar os X e publicar";
  var exp = document.createElement("button");
  exp.type = "button";
  exp.textContent = "Exportar revisão";
  var pub = document.createElement("button");
  pub.type = "button";
  pub.textContent = "Publicar revisão";
  var pull = document.createElement("button");
  pull.type = "button";
  pull.textContent = "Importar do Pages";
  var tokenInput = document.createElement("input");
  tokenInput.type = "password";
  tokenInput.className = "rev-token";
  tokenInput.autocomplete = "off";
  tokenInput.spellcheck = false;
  tokenInput.setAttribute("aria-label", "Token do GitHub com escrita no repositório");
  tokenInput.placeholder = "Token do GitHub";
  try { tokenInput.value = localStorage.getItem(TOKEN_KEY) || ""; } catch (e) { /* armazenamento fechado */ }
  var impLabel = document.createElement("label");
  impLabel.className = "rev-file";
  impLabel.textContent = "Importar revisão";
  var imp = document.createElement("input");
  imp.type = "file";
  imp.accept = "application/json";
  imp.hidden = true;
  impLabel.append(imp);
  dock.append(status, cut, exp, pub, pull, tokenInput, impLabel);
  document.body.append(dock);

  var cards = [];
  var currentId = "";
  var currentEl = null;

  function rowOf(id) {
    var row = load()[id] || { approved: false, out: false, note: "", label: "" };
    if (row.approved && row.out) row.approved = false;
    return row;
  }
  function marked() {
    var data = load();
    return Object.keys(data).filter(function (id) { return data[id] && data[id].out; });
  }
  function renderQueue() {
    var n = marked().length;
    status.textContent = n
      ? n + " not approved."
      : "Nenhum not approved. Publique a revisão para a equipe ler no mesmo documento.";
    cut.disabled = n === 0;
  }
  function paint(id) {
    var row = rowOf(id);
    cards.forEach(function (card) {
      if (card.id !== id) return;
      card.yes.checked = !!row.approved;
      card.no.checked = !!row.out;
      card.note.value = row.note || "";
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
    if (!row.approved && !row.out && !String(row.note || "").trim()) delete all[id];
    else all[id] = row;
    save(all);
    paint(id);
    renderQueue();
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
    note.addEventListener("input", function () { commit({ note: note.value.trim() }); });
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
    writeRow(currentId, labelFor(currentEl), { note: bigNote.value });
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
      label: row && row.label ? String(row.label) : ""
    };
    if (next.approved && next.out) next.approved = false;
    return next;
  }
  function touched(row) {
    return !!(row && (row.approved || row.out || String(row.note || "").trim()));
  }
  function mergeReviews(base, incoming) {
    var all = {};
    Object.keys(base || {}).forEach(function (id) {
      if (id.indexOf("img:") === 0 || id.indexOf("loc:") === 0) all[id] = reviewRow(base[id]);
    });
    Object.keys(incoming || {}).forEach(function (id) {
      if (id.indexOf("img:") !== 0 && id.indexOf("loc:") !== 0) return;
      if (!touched(incoming[id]) && all[id]) return;
      var row = reviewRow(incoming[id]);
      if (!row.label && all[id]) row.label = all[id].label;
      all[id] = row;
    });
    return all;
  }
  function encodeJson(obj) {
    return btoa(unescape(encodeURIComponent(JSON.stringify(obj, null, 2))));
  }
  function decodeGitContent(content) {
    return JSON.parse(decodeURIComponent(escape(atob(String(content).replace(/\s/g, "")))));
  }
  function readRemote() {
    return fetch(API + "?ref=main", {
      headers: { Accept: "application/vnd.github+json", "X-GitHub-Api-Version": "2026-03-10" }
    }).then(function (res) {
      if (res.status === 404) return { sha: "", data: {} };
      if (!res.ok) throw new Error("leitura " + res.status);
      return res.json().then(function (body) {
        var data = {};
        if (body && body.content) data = decodeGitContent(body.content);
        return { sha: (body && body.sha) || "", data: data };
      });
    });
  }
  function putRemote(token, data, sha) {
    var payload = {
      message: "Publica a revisão marcada no documento mestre.",
      content: encodeJson(data),
      branch: "main"
    };
    if (sha) payload.sha = sha;
    return fetch(API, {
      method: "PUT",
      headers: {
        Accept: "application/vnd.github+json",
        Authorization: "Bearer " + token,
        "Content-Type": "application/json",
        "X-GitHub-Api-Version": "2026-03-10"
      },
      body: JSON.stringify(payload)
    }).then(function (res) {
      return res.json().catch(function () { return {}; }).then(function (body) {
        return { ok: res.ok, status: res.status, body: body };
      });
    });
  }
  function rememberToken() {
    var value = tokenInput.value.trim();
    try {
      if (value) localStorage.setItem(TOKEN_KEY, value);
      else localStorage.removeItem(TOKEN_KEY);
    } catch (e) { /* armazenamento fechado */ }
    return value;
  }
  function publishReview() {
    var token = rememberToken();
    if (!token) {
      status.textContent = "Cole o token do GitHub com permissão de escrita no repositório.";
      tokenInput.focus();
      return;
    }
    pub.disabled = true;
    status.textContent = "Publicando a revisão…";
    readRemote().then(function (remote) {
      return putRemote(token, mergeReviews(remote.data, load()), remote.sha).then(function (result) {
        if (result.status !== 409) return result;
        return readRemote().then(function (again) {
          return putRemote(token, mergeReviews(again.data, load()), again.sha);
        });
      });
    }).then(function (result) {
      if (!result.ok) throw new Error((result.body && result.body.message) || "falha");
      status.textContent = "Revisão publicada. O Pages atualiza em seguida.";
    }).catch(function () {
      status.textContent = "A publicação não entrou. Confira o token com permissão Contents de escrita.";
    }).then(function () {
      pub.disabled = false;
    });
  }
  function importUrl(url) {
    return fetch(url + "?t=" + Date.now(), { cache: "no-store" }).then(function (res) {
      if (!res.ok) throw new Error(String(res.status));
      return res.json();
    });
  }
  function importPublished() {
    pull.disabled = true;
    status.textContent = "Importando a revisão publicada…";
    importUrl(RAW_REVIEW).catch(function () { return importUrl(PAGES_REVIEW); })
      .then(function (incoming) {
        save(mergeReviews(load(), incoming));
        location.reload();
      })
      .catch(function () {
        pull.disabled = false;
        status.textContent = "Ainda não há revisão publicada nesse endereço.";
      });
  }
  tokenInput.addEventListener("change", rememberToken);
  pub.addEventListener("click", publishReview);
  pull.addEventListener("click", importPublished);

  exp.addEventListener("click", function () {
    var blob = new Blob([JSON.stringify(load(), null, 2)], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "revisao-jetour.json";
    a.click();
    URL.revokeObjectURL(a.href);
  });
  imp.addEventListener("change", function () {
    var file = imp.files && imp.files[0];
    if (!file) return;
    file.text().then(function (text) {
      var incoming = JSON.parse(text);
      var all = load();
      Object.keys(incoming).forEach(function (id) {
        if (id.indexOf("img:") === 0 || id.indexOf("loc:") === 0) all[id] = incoming[id];
      });
      save(all);
      location.reload();
    }).catch(function () {
      status.textContent = "O arquivo de revisão não pôde ser lido.";
    });
  });
  cut.addEventListener("click", function () {
    var ids = marked();
    if (!ids.length) return;
    var data = load();
    var items = ids.map(function (id) { return { id: id, note: (data[id] && data[id].note) || "" }; });
    cut.disabled = true;
    status.textContent = "Cortando e publicando…";
    fetch(APPLY, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items: items })
    }).then(function (res) { return res.json().then(function (body) { return { ok: res.ok, body: body }; }); })
      .then(function (result) {
        if (!result.ok) throw new Error((result.body && result.body.error) || "falha");
        ids.forEach(function (id) { delete data[id]; });
        save(data);
        status.textContent = "Publicado: " + (result.body.commit || "") + ". Recarregue a página.";
      })
      .catch(function () {
        status.textContent = "O corte não rodou. Ele só existe nesta máquina, com o servidor de revisão ligado.";
        renderQueue();
      });
  });
  fetch(HEALTH).then(function (res) { return res.json(); }).then(function (body) {
    if (body && body.ok) status.textContent = status.textContent + " Corte ligado nesta máquina.";
  }).catch(function () {});
  renderQueue();
})();
