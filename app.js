(function () {
  "use strict";
  var KEY = "stellas-mockups-ratings-v1";
  var LIST = window.MOCKUPS || [];
  var VERDICT = { yes: "Беру", maybe: "Может быть", no: "Не подходит" };

  function load() {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }
  function save(all) {
    try { localStorage.setItem(KEY, JSON.stringify(all)); } catch (e) { /* приватный режим */ }
  }
  function isRated(r) { return r && (r.stars || r.verdict || (r.note && r.note.trim())); }
  function starsText(n) { return "★★★★★".slice(0, n) + "☆☆☆☆☆".slice(0, 5 - n); }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function prefix() { return document.body.dataset.page === "mockup" ? "../" : ""; }
  function firstUnrated(all, fromSlug) {
    var start = 0;
    if (fromSlug) {
      for (var k = 0; k < LIST.length; k++) if (LIST[k].slug === fromSlug) start = k + 1;
    }
    for (var i = 0; i < LIST.length; i++) {
      var m = LIST[(start + i) % LIST.length];
      if (m.slug !== fromSlug && !isRated(all[m.slug])) return m;
    }
    return null;
  }

  function paintMeta(root, r) {
    var s = $("[data-stars]", root), v = $("[data-verdict]", root);
    if (s) {
      if (r && r.stars) { s.textContent = starsText(r.stars); s.className = "stars-mini"; s.setAttribute("aria-label", r.stars + " из 5"); }
      else { s.textContent = "Без оценки"; s.className = "stars-mini is-empty"; s.removeAttribute("aria-label"); }
    }
    if (v) {
      v.textContent = r && r.verdict ? VERDICT[r.verdict] : "";
      v.className = "verdict-badge" + (r && r.verdict ? " " + r.verdict : "");
    }
  }

  /* Главная */
  function initIndex() {
    var all = load();
    var rated = LIST.filter(function (m) { return isRated(all[m.slug]); }).length;
    $("[data-rated]").textContent = rated;
    $("[data-bar]").style.width = (LIST.length ? rated / LIST.length * 100 : 0) + "%";
    var next = firstUnrated(all);
    var startBtn = $("[data-next-unrated]");
    if (next) {
      startBtn.href = "m/" + next.slug + ".html";
      if (rated) $("span", startBtn).textContent = "Продолжить оценку";
    } else {
      startBtn.href = "results.html";
      $("span", startBtn).textContent = "Смотреть итоги";
    }
    $$(".card").forEach(function (c) { paintMeta(c, all[c.dataset.slug]); });

    var chips = $$("[data-filter]");
    function apply(f) {
      var shown = 0;
      $$(".card").forEach(function (c) {
        var ok = f === "all" || c.dataset.device === f || (f === "unrated" && !isRated(all[c.dataset.slug]));
        c.hidden = !ok;
        if (ok) shown++;
      });
      $("[data-empty]").hidden = shown > 0;
      chips.forEach(function (b) {
        var on = b.dataset.filter === f;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", String(on));
      });
      try { sessionStorage.setItem(KEY + "-filter", f); } catch (e) {}
    }
    chips.forEach(function (b) { b.addEventListener("click", function () { apply(b.dataset.filter); }); });
    var saved = null;
    try { saved = sessionStorage.getItem(KEY + "-filter"); } catch (e) {}
    if (saved && chips.some(function (b) { return b.dataset.filter === saved; })) apply(saved);
  }

  /* Страница мокапа */
  function initMockup() {
    var slug = document.body.dataset.slug;
    var all = load();
    var r = all[slug] || {};
    var stars = $$(".star"), starBox = $(".stars");
    var hint = $("[data-rate-hint]"), note = $("[data-note]"), saved = $("[data-saved]");
    var vbtns = $$("[data-verdict-btn]");
    var timer;

    function flash(msg) {
      saved.textContent = msg;
      clearTimeout(timer);
      timer = setTimeout(function () { saved.textContent = ""; }, 1800);
    }
    function paint() {
      stars.forEach(function (b) {
        var on = r.stars >= +b.dataset.star;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", String(r.stars === +b.dataset.star));
      });
      hint.innerHTML = r.stars ? "Оценка: <b>" + r.stars + " из 5</b>" : "Поставь оценку";
      vbtns.forEach(function (b) {
        var on = r.verdict === b.dataset.verdictBtn;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", String(on));
      });
    }
    function commit(msg) {
      all = load();
      r.updated = new Date().toISOString();
      if (isRated(r)) all[slug] = r; else delete all[slug];
      save(all);
      paint();
      flash(msg || "Сохранено");
    }
    function setStars(n) { r.stars = r.stars === n ? 0 : n; commit(); }

    stars.forEach(function (b) {
      b.addEventListener("click", function () { setStars(+b.dataset.star); });
      b.addEventListener("mouseenter", function () {
        starBox.classList.add("is-hover");
        stars.forEach(function (s) { s.classList.toggle("is-hover", +s.dataset.star <= +b.dataset.star); });
      });
    });
    starBox.addEventListener("mouseleave", function () {
      starBox.classList.remove("is-hover");
      stars.forEach(function (s) { s.classList.remove("is-hover"); });
    });
    vbtns.forEach(function (b) {
      b.addEventListener("click", function () {
        var v = b.dataset.verdictBtn;
        r.verdict = r.verdict === v ? "" : v;
        commit();
      });
    });
    note.value = r.note || "";
    var noteTimer;
    note.addEventListener("input", function () {
      clearTimeout(noteTimer);
      noteTimer = setTimeout(function () { r.note = note.value; commit("Комментарий сохранён"); }, 400);
    });

    // «Следующий» ведёт к следующему мокапу без оценки, если такой есть
    document.addEventListener("keydown", function (e) {
      if (e.target === note || e.metaKey || e.ctrlKey || e.altKey) return;
      if (e.key === "ArrowRight") { location.href = $("[data-next]").href; }
      else if (e.key === "ArrowLeft") { location.href = $("[data-prev]").href; }
      else if (/^[1-5]$/.test(e.key)) { setStars(+e.key); }
    });
    paint();
  }

  /* Итоги */
  function initResults() {
    var p = prefix();
    function render() {
      var all = load();
      var rows = LIST.map(function (m, i) { return { m: m, r: all[m.slug] || {}, i: i }; });
      var order = { yes: 0, maybe: 1, "": 2, no: 3 };
      rows.sort(function (a, b) {
        var va = order[a.r.verdict || ""], vb = order[b.r.verdict || ""];
        if (va !== vb) return va - vb;
        if ((b.r.stars || 0) !== (a.r.stars || 0)) return (b.r.stars || 0) - (a.r.stars || 0);
        return a.i - b.i;
      });
      var cnt = { rated: 0, yes: 0, maybe: 0, no: 0 };
      rows.forEach(function (x) { if (isRated(x.r)) cnt.rated++; if (x.r.verdict) cnt[x.r.verdict]++; });
      $("[data-summary]").innerHTML =
        '<div class="sum"><b>' + cnt.rated + " / " + LIST.length + "</b><span>оценено</span></div>" +
        '<div class="sum yes"><b>' + cnt.yes + "</b><span>беру</span></div>" +
        '<div class="sum maybe"><b>' + cnt.maybe + "</b><span>может быть</span></div>" +
        '<div class="sum no"><b>' + cnt.no + "</b><span>не подходит</span></div>";

      var groups = [["yes", "Беру на лендинг"], ["maybe", "Может быть"], ["", "Без решения"], ["no", "Не подходит"]];
      var html = "";
      groups.forEach(function (g) {
        var part = rows.filter(function (x) { return (x.r.verdict || "") === g[0]; });
        if (!part.length) return;
        html += '<h2 class="res-group">' + g[1] + " · " + part.length + "</h2>";
        part.forEach(function (x) {
          var noteHtml = x.r.note ? '<p class="res-note"></p>' : "";
          html += '<a class="res" href="' + p + "m/" + x.m.slug + '.html" data-slug="' + x.m.slug + '">' +
            '<img src="' + p + "img/" + x.m.slug + '_stellas.webp" alt="" loading="lazy">' +
            '<span><span class="res-title"></span><span class="res-meta"><span class="stars-mini" data-stars></span>' +
            '<span class="verdict-badge" data-verdict></span></span>' + noteHtml + "</span></a>";
        });
      });
      var box = $("[data-results]");
      box.innerHTML = html;
      $$(".res", box).forEach(function (el) {
        var m = LIST.filter(function (q) { return q.slug === el.dataset.slug; })[0];
        var r = all[m.slug] || {};
        $(".res-title", el).textContent = m.title;
        var n = $(".res-note", el);
        if (n) n.textContent = r.note;
        paintMeta(el, r);
      });
    }
    function text() {
      var all = load();
      var lines = ["Оценка мокапов Stellas", ""];
      LIST.forEach(function (m) {
        var r = all[m.slug];
        if (!isRated(r)) return;
        lines.push(m.title + " — " + (r.stars ? r.stars + "/5" : "без звёзд") +
          (r.verdict ? ", " + VERDICT[r.verdict] : "") + (r.note ? ". " + r.note.trim() : ""));
      });
      if (lines.length === 2) lines.push("Пока ничего не оценено.");
      return lines.join("\n");
    }
    var saved = $("[data-saved]");
    function flash(msg) { saved.textContent = msg; setTimeout(function () { saved.textContent = ""; }, 2200); }
    $("[data-copy]").addEventListener("click", function () {
      var t = text();
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { flash("Итоги скопированы"); }, function () { flash("Не удалось скопировать"); });
      else flash("Браузер не даёт скопировать");
    });
    $("[data-download]").addEventListener("click", function () {
      var all = load(), out = [];
      LIST.forEach(function (m) { if (isRated(all[m.slug])) out.push(Object.assign({ slug: m.slug, title: m.title }, all[m.slug])); });
      var blob = new Blob([JSON.stringify(out, null, 2)], { type: "application/json" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "stellas-mockups-ratings.json";
      document.body.appendChild(a); a.click(); a.remove();
      flash("Файл скачан");
    });
    $("[data-reset]").addEventListener("click", function () {
      if (!confirm("Удалить все оценки и комментарии? Это нельзя отменить.")) return;
      save({});
      render();
      flash("Оценки сброшены");
    });
    render();
  }

  var page = document.body.dataset.page;
  if (page === "index") initIndex();
  else if (page === "mockup") initMockup();
  else if (page === "results") initResults();
})();
