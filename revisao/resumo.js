/* Quadro de revisão: lê a mesma sala ao vivo do painel e lista todas as marcas e comentários,
   inclusive os de referências que já saíram do documento. Só leitura. */
(function () {
  var SALA = "https://jetour-revisao.studio-photon.workers.dev/sala";
  var alvo = document.getElementById("revisao-quadro");
  var conta = document.getElementById("revisao-conta");
  if (!alvo || !conta) return;

  function cards() {
    var mapa = {};
    /* o painel troca commandfor por data-loc ao carregar */
    document.querySelectorAll("[data-loc], button.loc-card[commandfor]").forEach(function (b) {
      mapa["loc:" + (b.dataset.loc || b.getAttribute("commandfor"))] = b;
    });
    document.querySelectorAll("main img[src]").forEach(function (img) {
      var id = "img:" + img.getAttribute("src");
      if (!mapa[id]) mapa[id] = img.closest("figure") || img;
    });
    return mapa;
  }
  function novo(tag, classe, texto) {
    var el = document.createElement(tag);
    if (classe) el.className = classe;
    if (texto) el.textContent = texto;
    return el;
  }
  function tabela(titulo, linhas, aberto) {
    var caixa = novo("details", "revq");
    caixa.open = aberto;
    caixa.append(novo("summary", "", titulo + " (" + linhas.length + ")"));
    var rolo = novo("div", "revq-rolo");
    var t = novo("table");
    var cab = novo("tr");
    ["Referência", "Approved", "Not approved", "Comentários"].forEach(function (n) {
      var th = novo("th", "", n);
      th.scope = "col";
      cab.append(th);
    });
    var thead = novo("thead");
    thead.append(cab);
    var corpo = novo("tbody");
    linhas.forEach(function (l) {
      var tr = novo("tr");
      var nome = novo("td");
      if (l.el) {
        if (!l.el.id) l.el.id = "rev-" + Math.random().toString(36).slice(2, 9);
        var a = novo("a", "", l.nome);
        a.href = "#" + l.el.id;
        nome.append(a);
      } else nome.textContent = l.nome;
      tr.append(nome, novo("td", "revq-sim", l.sim.join(", ")), novo("td", "revq-nao", l.nao.join(", ")));
      var falas = novo("td");
      l.falas.forEach(function (c) {
        var p = novo("p");
        p.append(novo("strong", "", c.name + ": "), document.createTextNode(c.text));
        falas.append(p);
      });
      tr.append(falas);
      corpo.append(tr);
    });
    t.append(thead, corpo);
    rolo.append(t);
    caixa.append(rolo);
    return caixa;
  }
  function desenhar(sala) {
    var mapa = cards(), dentro = [], fora = [], sim = 0, nao = 0, falas = 0;
    Object.keys(sala).forEach(function (id) {
      var r = sala[id] || {}, gente = r.people || {};
      var l = { nome: r.label || id.replace(/^\w+:/, ""), el: mapa[id] || null, falas: r.comments || [] };
      l.sim = Object.keys(gente).filter(function (n) { return gente[n].approved; });
      l.nao = Object.keys(gente).filter(function (n) { return gente[n].out && !gente[n].approved; });
      if (!l.sim.length && !l.nao.length && !l.falas.length) return;
      sim += l.sim.length; nao += l.nao.length; falas += l.falas.length;
      (l.el ? dentro : fora).push(l);
    });
    var ordem = function (a, b) { return b.falas.length - a.falas.length || a.nome.localeCompare(b.nome, "pt-BR"); };
    conta.textContent = sim + " approved · " + nao + " not approved · " + falas + " comentários, em " +
      (dentro.length + fora.length) + " referências.";
    alvo.replaceChildren(tabela("No documento", dentro.sort(ordem), true),
      tabela("Já saíram do documento", fora.sort(ordem), true));
  }
  function ler() {
    fetch(SALA, { cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(desenhar)
      .catch(function () { conta.textContent = "Não foi possível ler a revisão agora. Recarregue a página."; });
  }
  ler();
  document.getElementById("revisao-atualizar").addEventListener("click", ler);
})();
