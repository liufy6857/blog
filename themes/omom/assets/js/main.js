(function () {
  "use strict";
  var CONFIG = window.__OMOM__ || { index: "/index.json" };
  var store = { /* no-op */ };

  /* A7s 埋点助手:脚本被拦截或缺失时不影响站点功能 */
  function track(name, props) {
    try { if (window.a7s) window.a7s(name, props); } catch (e) {}
  }

  function tryGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function trySet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  /* ---------- 主题 / 字号 ---------- */
  function applyTheme(mode) {
    var dark;
    if (mode === "auto") {
      dark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    } else {
      dark = mode === "dark";
    }
    document.documentElement.dataset.theme = dark ? "dark" : "light";
    document.documentElement.dataset.themeMode = mode;
    var themeColor = document.querySelector('meta[name="theme-color"]');
    if (themeColor) themeColor.setAttribute("content", dark ? "#000000" : "#f5f5f7");
  }
  var schemeMedia = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function onSchemeChange() {
    if ((document.documentElement.dataset.themeMode || "auto") === "auto") applyTheme("auto");
  }
  if (schemeMedia) {
    if (schemeMedia.addEventListener) schemeMedia.addEventListener("change", onSchemeChange);
    else if (schemeMedia.addListener) schemeMedia.addListener(onSchemeChange);
  }
  function applyFont(size) {
    var scale = { small: "0.9", normal: "1", large: "1.18" }[size] || "1";
    document.documentElement.style.setProperty("--font-scale", scale);
    document.documentElement.dataset.font = size;
  }

  var settingsPanel = document.querySelector("[data-settings-panel]");
  var settingsTrigger = document.querySelector("[data-settings-trigger]");

  function syncSettingsUI() {
    if (!settingsPanel) return;
    var t = document.documentElement.dataset.themeMode || "auto";
    var f = document.documentElement.dataset.font || "normal";
    settingsPanel.querySelectorAll("[data-setting]").forEach(function (btn) {
      var val = btn.getAttribute("data-value");
      var set = btn.getAttribute("data-setting");
      var active = set === "theme" ? (val === t) : (val === f);
      btn.classList.toggle("is-active", active);
    });
  }

  document.addEventListener("click", function (e) {
    if (settingsTrigger && settingsTrigger.contains(e.target)) {
      var open = settingsPanel.getAttribute("aria-hidden") === "true";
      closeSearch();
      settingsPanel.setAttribute("aria-hidden", String(!open));
      syncSettingsUI();
      return;
    }
    if (settingsPanel && !settingsPanel.contains(e.target)) {
      settingsPanel.setAttribute("aria-hidden", "true");
    }
  });

  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-setting]");
    if (!btn) return;
    var set = btn.getAttribute("data-setting");
    var val = btn.getAttribute("data-value");
    if (set === "theme") { trySet("omom-theme", val); applyTheme(val); }
    else if (set === "font") { trySet("omom-font", val); applyFont(val); }
    syncSettingsUI();
  });

  /* ---------- 站内搜索 ---------- */
  var searchPanel = document.querySelector("[data-search-panel]");
  var searchTrigger = document.querySelector("[data-search-trigger]");
  var searchInput = document.querySelector("[data-search-input]");
  var searchClear = document.querySelector("[data-search-clear]");
  var searchResults = document.querySelector("[data-search-results]");
  var searchClose = document.querySelector("[data-search-close]");
  var INDEX = null;
  var ACTIVE = -1;

  function loadIndex() {
    if (INDEX) return Promise.resolve(INDEX);
    return fetch(CONFIG.index).then(function (r) { return r.json(); }).then(function (data) {
      INDEX = data || [];
      return INDEX;
    }).catch(function () { INDEX = []; return INDEX; });
  }

  function openSearch() {
    if (!searchPanel) return;
    searchPanel.hidden = false;
    document.body.style.overflow = "hidden";
    searchInput.value = "";
    renderSearch("");
    setTimeout(function () { searchInput.focus(); }, 30);
  }
  function closeSearch() {
    if (searchPanel) { searchPanel.hidden = true; document.body.style.overflow = ""; }
  }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function highlight(text, q) {
    var escText = esc(text);
    if (!q) return escText;
    try {
      var re = new RegExp("(" + esc(q).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
      return escText.replace(re, "<mark>$1</mark>");
    } catch (e) { return escText; }
  }
  function normalize(s) { return String(s == null ? "" : s).toLowerCase(); }
  function searchScore(p, kw) {
    var t = normalize(p.title);
    var s = 0;
    if (t === kw) s += 100;
    else if (t.indexOf(kw) >= 0) s += 60;
    var book = normalize(p.book);
    var cat = normalize(p.cat);
    if (book === kw || cat === kw) s += 40;
    else if (book.indexOf(kw) >= 0 || cat.indexOf(kw) >= 0) s += 25;
    if (normalize((p.tags || []).join(" ")).indexOf(kw) >= 0) s += 20;
    return s + 1;
  }

  var lastSearchQ = "";
  function renderSearch(q) {
    if (!searchResults) return;
    ACTIVE = -1;
    if (!q) {
      searchResults.innerHTML = '<div class="empty-state">输入关键词开始搜索</div>';
      return;
    }
    if (q !== lastSearchQ) { lastSearchQ = q; track("search", { query: q.slice(0, 100) }); }
    if (!INDEX) searchResults.innerHTML = '<div class="empty-state">正在加载搜索索引…</div>';
    loadIndex().then(function (posts) {
      var kw = normalize(q);
      var hits = posts.map(function (p, idx) {
        var hay = normalize([p.title, p.book, p.cat, (p.tags || []).join(" "), (p.content || "")].join(" "));
        return { p: p, idx: idx, hit: hay.indexOf(kw) >= 0, score: searchScore(p, kw) };
      }).filter(function (x) { return x.hit; }).sort(function (a, b) {
        return b.score - a.score || a.idx - b.idx;
      }).slice(0, 30).map(function (x) { return x.p; });
      if (!hits.length) {
        searchResults.innerHTML = '<div class="empty-state">没有找到与「' + esc(q) + '」相关的文章或知识库文档</div>';
        return;
      }
      var html = hits.map(function (p, i) {
        var isWiki = p.kind === "wiki";
        var meta = "";
        if (isWiki) {
          meta += '<span class="search-result-kicker search-result-kicker--wiki">知识库</span>';
          if (p.book) meta += '<span class="search-result-book">' + esc(p.book) + '</span>';
          if (p.date) meta += '<span>更新于 ' + esc(p.date) + '</span>';
        } else {
          if (p.cat) meta += '<span class="search-result-cat">' + esc(p.cat) + '</span>';
          if (p.date) meta += '<span>' + esc(p.date) + '</span>';
        }
        return '<a class="search-result" data-search-result data-idx="' + i + '" href="' + esc(p.url) + '">' +
          '<div class="search-result-title">' + highlight(p.title, q) + '</div>' +
          '<div class="search-result-meta">' + meta + '</div></a>';
      }).join("");
      searchResults.innerHTML = html || '<div class="empty-state">没有找到相关文章或知识库文档</div>';
    });
  }

  if (searchInput) {
    var debounce = null;
    searchInput.addEventListener("input", function () {
      clearTimeout(debounce);
      var v = searchInput.value.trim();
      searchClear.hidden = !v;
      debounce = setTimeout(function () { renderSearch(v); }, 120);
    });
    searchInput.addEventListener("keydown", function (e) {
      var items = searchResults.querySelectorAll("[data-search-result]");
      if (!items.length) return;
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        ACTIVE += e.key === "ArrowDown" ? 1 : -1;
        if (ACTIVE < 0) ACTIVE = items.length - 1;
        if (ACTIVE >= items.length) ACTIVE = 0;
        items.forEach(function (el, i) { el.classList.toggle("is-active", i === ACTIVE); });
        items[ACTIVE].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter" && ACTIVE >= 0) {
        e.preventDefault();
        window.location.href = items[ACTIVE].getAttribute("href");
      }
    });
  }
  if (searchClear) searchClear.addEventListener("click", function () { searchInput.value = ""; searchClear.hidden = true; renderSearch(""); searchInput.focus(); });
  if (searchClose) searchClose.addEventListener("click", closeSearch);
  if (searchPanel) searchPanel.addEventListener("click", function (e) { if (e.target === searchPanel) closeSearch(); });
  if (searchTrigger) searchTrigger.addEventListener("click", openSearch);

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { closeSearch(); if (settingsPanel) settingsPanel.setAttribute("aria-hidden", "true"); }
    if (e.key === "/" && !isTyping(e)) { e.preventDefault(); openSearch(); }
  });
  function isTyping(e) {
    var tag = e.target && e.target.tagName;
    return tag === "INPUT" || tag === "TEXTAREA" || (e.target && e.target.isContentEditable);
  }

  /* ---------- 灵感漫游 ---------- */
  var discoveryLink = document.querySelector("[data-discovery-link]");
  var discoveryRefresh = document.querySelector("[data-discovery-refresh]");
  function randomPost() {
    if (!discoveryLink) return;
    loadIndex().then(function (posts) {
      var articles = posts.filter(function (p) { return p.kind === "post"; });
      if (!articles.length) return;
      var p = articles[Math.floor(Math.random() * articles.length)];
      discoveryLink.textContent = p.title || "去看看";
      discoveryLink.href = p.url || "#";
    });
  }
  if (discoveryRefresh) discoveryRefresh.addEventListener("click", randomPost);

  /* ---------- 头条轮播 ---------- */
  var carousel = document.querySelector("[data-carousel]");
  if (carousel) {
    var carouselTrack = carousel.querySelector("[data-track]");
    var prev = carousel.querySelector("[data-carousel-prev]");
    var next = carousel.querySelector("[data-carousel-next]");
    var dotsWrap = carousel.querySelector("[data-dots]");
    var dots = carousel.querySelectorAll("[data-carousel-dot]");
    var slides = carousel.querySelectorAll(".hero-slide");

    function currentIndex() {
      var w = carouselTrack.clientWidth || 1;
      return Math.round(carouselTrack.scrollLeft / w);
    }
    function updateDots() {
      var idx = currentIndex();
      dots.forEach(function (d, i) { d.classList.toggle("is-active", i === idx); });
    }
    function loadSlide(slide) {
      if (!slide) return;
      var pic = slide.querySelector(".hero-picture");
      if (pic) {
        if (pic.getAttribute("data-loaded")) return;
        pic.setAttribute("data-loaded", "1");
        var source = pic.querySelector("source");
        if (source && source.getAttribute("data-srcset")) {
          source.setAttribute("srcset", source.getAttribute("data-srcset"));
          source.removeAttribute("data-srcset");
        }
        var img = pic.querySelector("img");
        if (img && img.getAttribute("data-src")) {
          img.setAttribute("src", img.getAttribute("data-src"));
          img.removeAttribute("data-src");
        }
      }
    }
    function slideBy(dir) {
      var w = carouselTrack.clientWidth;
      var idx = currentIndex();
      var target = (idx + dir + slides.length) % slides.length;
      loadSlide(slides[target]);
      carouselTrack.scrollTo({ left: target * w, behavior: "smooth" });
    }
    if (prev) prev.addEventListener("click", function () { slideBy(-1); });
    if (next) next.addEventListener("click", function () { slideBy(1); });
    dots.forEach(function (dot, i) {
      dot.addEventListener("click", function () {
        var w = carouselTrack.clientWidth || 1;
        loadSlide(slides[i]);
        carouselTrack.scrollTo({ left: i * w, behavior: "smooth" });
      });
    });
    carouselTrack.addEventListener("scroll", function () {
      if (dotsWrap) updateDots();
      loadSlide(slides[currentIndex()]);
    }, { passive: true });
    window.addEventListener("resize", updateDots);
    loadSlide(slides[currentIndex()]);
    window.addEventListener("load", function () {
      var preloadNext = function () { loadSlide(slides[(currentIndex() + 1) % slides.length]); };
      if ("requestIdleCallback" in window) window.requestIdleCallback(preloadNext, { timeout: 3000 });
      else setTimeout(preloadNext, 1500);
    });
    updateDots();
  }

  /* ---------- 回到顶部 ---------- */
  var toTop = document.querySelector("[data-top]");
  if (toTop) {
    window.addEventListener("scroll", function () {
      var show = window.scrollY > 600;
      toTop.hidden = !show;
    }, { passive: true });
    toTop.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
  }

  /* ---------- 阅读进度条 ---------- */
  var progress = document.querySelector("[data-reading-progress]");
  if (progress) {
    function updateProgress() {
      var doc = document.documentElement;
      var max = doc.scrollHeight - doc.clientHeight;
      var pct = max > 0 ? (window.scrollY / max) * 100 : 0;
      progress.style.width = pct + "%";
    }
    window.addEventListener("scroll", updateProgress, { passive: true });
    window.addEventListener("resize", updateProgress);
    updateProgress();
  }

  /* ---------- 文章双语切换 ---------- */
  (function () {
    var sw = document.querySelector("[data-lang-switch]");
    if (!sw) return;
    var buttons = Array.prototype.slice.call(sw.querySelectorAll("[data-set-lang]"));
    var LANGS = buttons.map(function (b) { return b.getAttribute("data-set-lang"); });
    var blocks = Array.prototype.slice.call(document.querySelectorAll("[data-lang-block]"));
    var texts = Array.prototype.slice.call(document.querySelectorAll("[data-lang-text]"));
    var docTitles = {};
    LANGS.forEach(function (code) {
      var t = sw.getAttribute("data-doc-title-" + code);
      if (t) docTitles[code] = t;
    });
    function applyLang(lang, persist) {
      if (LANGS.indexOf(lang) === -1) lang = "zh";
      blocks.forEach(function (el) {
        el.hidden = el.getAttribute("data-lang-block") !== lang;
      });
      texts.forEach(function (el) {
        el.hidden = el.getAttribute("data-lang-text") !== lang;
      });
      buttons.forEach(function (btn) {
        var on = btn.getAttribute("data-set-lang") === lang;
        btn.classList.toggle("is-active", on);
        btn.setAttribute("aria-pressed", on ? "true" : "false");
      });
      document.documentElement.lang = lang === "zh" ? "zh-CN" : lang;
      if (docTitles[lang]) document.title = docTitles[lang];
      if (persist) trySet("omom-article-lang", lang);
      try {
        var url = new URL(location.href);
        if (lang === "zh") url.searchParams.delete("lang");
        else url.searchParams.set("lang", lang);
        history.replaceState(null, "", url.pathname + url.search + url.hash);
      } catch (e) {}
      window.dispatchEvent(new CustomEvent("omom:langchange", { detail: { lang: lang } }));
    }
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var lang = btn.getAttribute("data-set-lang");
        applyLang(lang, true);
        track("post_lang", { lang: lang });
      });
    });
    var initial = "zh";
    try {
      var params = new URLSearchParams(location.search);
      var q = (params.get("lang") || "").toLowerCase();
      var saved = (tryGet("omom-article-lang") || "").toLowerCase();
      if (q && LANGS.indexOf(q) !== -1) initial = q;
      else if (saved && LANGS.indexOf(saved) !== -1) initial = saved;
    } catch (e) {}
    applyLang(initial, false);
    window.addEventListener("popstate", function () {
      try {
        var p = (new URLSearchParams(location.search).get("lang") || "").toLowerCase();
        applyLang(p && LANGS.indexOf(p) !== -1 ? p : "zh", false);
      } catch (e) {}
    });
  })();

  /* ---------- 文章目录高亮 ---------- */
  var tocBox = document.querySelector("[data-toc]");
  if (tocBox) {
    var tocLinks = [];
    var tocTargets = [];
    var tocActive = -1;
    function syncTocScope() {
      var scopes = Array.prototype.slice.call(tocBox.querySelectorAll("[data-toc-lang]"));
      var active = scopes.filter(function (el) { return !el.hidden; })[0] || tocBox;
      tocLinks = Array.prototype.slice.call(active.querySelectorAll("a[href^='#']"));
      tocTargets = tocLinks.map(function (a) {
        return document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1)));
      });
      tocActive = -1;
    }
    function highlightToc() {
      var pos = window.scrollY + 120;
      var current = -1;
      for (var i = 0; i < tocTargets.length; i++) {
        var target = tocTargets[i];
        if (target && target.offsetTop <= pos) current = i;
      }
      if (current !== tocActive) {
        tocActive = current;
        tocLinks.forEach(function (a, i) { a.classList.toggle("is-active", i === current); });
      }
    }
    syncTocScope();
    window.addEventListener("scroll", highlightToc, { passive: true });
    window.addEventListener("omom:langchange", function () {
      syncTocScope();
      highlightToc();
    });
    highlightToc();
  }

  /* ---------- 代码块：语言头栏 + 一键复制 ---------- */
  function legacyCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "-1000px";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta);
  }
  function copyCode(block, btn) {
    var code = block.querySelector("code[data-lang]") ||
      block.querySelector(".lntd:last-child code") ||
      block.querySelector("code");
    var text = code ? code.textContent.replace(/\n$/, "") : "";
    function ok() {
      btn.classList.add("is-copied");
      btn.textContent = "已复制";
      track("post_copy");
      setTimeout(function () { btn.classList.remove("is-copied"); btn.textContent = "复制"; }, 1800);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(ok, function () { legacyCopy(text); ok(); });
    } else {
      legacyCopy(text); ok();
    }
  }
  function decorateCodeBlock(block) {
    if (block.querySelector(".code-head")) return;
    var code = block.querySelector("code[data-lang]") || block.querySelector("code");
    var lang = code ? code.getAttribute("data-lang") : "";
    var head = document.createElement("div");
    head.className = "code-head";
    var langEl = document.createElement("span");
    langEl.className = "code-lang";
    langEl.textContent = lang ? String(lang).toUpperCase() : "";
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "code-copy";
    btn.textContent = "复制";
    head.appendChild(langEl);
    head.appendChild(btn);
    block.insertBefore(head, block.firstChild);
    btn.addEventListener("click", function () { copyCode(block, btn); });
  }
  document.querySelectorAll(".article-content .highlight").forEach(decorateCodeBlock);
  document.querySelectorAll(".article-content pre").forEach(function (pre) {
    if (pre.closest(".highlight")) return;
    var wrap = document.createElement("div");
    wrap.className = "highlight";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);
    decorateCodeBlock(wrap);
  });

  /* ---------- 图片灯箱 ---------- */
  var lightbox = null;
  function lbVisibleItems() {
    return Array.prototype.slice.call(document.querySelectorAll(".article-content img"))
      .filter(function (img) { return !img.closest("a") && !img.closest("[hidden]"); });
  }
  var lbItems = lbVisibleItems();
  var lbIndex = -1;
  var lbZoom = 1, lbPanX = 0, lbPanY = 0;
  var lbDrag = null, lbMoved = false, lbWheelTimer = null;

  function lbStage() { return lightbox.querySelector(".lightbox__img"); }
  function lbApply(smooth) {
    var img = lbStage();
    if (lbZoom <= 1.01) {
      img.style.transform = "";
    } else {
      img.classList.toggle("no-transition", !smooth);
      img.style.transform = "translate(" + lbPanX + "px," + lbPanY + "px) scale(" + lbZoom + ")";
    }
    img.classList.toggle("is-zoomed", lbZoom > 1.01);
  }
  function lbFitDims() {
    var img = lbStage();
    var nw = img.naturalWidth || 1, nh = img.naturalHeight || 1;
    var maxW = window.innerWidth * 0.92, maxH = window.innerHeight * 0.84;
    var s = Math.min(maxW / nw, maxH / nh, 1);
    return { w: nw * s, h: nh * s };
  }
  function lbClamp() {
    var fit = lbFitDims();
    var maxX = Math.max(0, (fit.w * lbZoom - window.innerWidth) / 2);
    var maxY = Math.max(0, (fit.h * lbZoom - window.innerHeight) / 2);
    lbPanX = Math.max(-maxX, Math.min(maxX, lbPanX));
    lbPanY = Math.max(-maxY, Math.min(maxY, lbPanY));
  }
  function lbReset() { lbZoom = 1; lbPanX = 0; lbPanY = 0; }
  function lbBuild() {
    if (lightbox) return;
    lightbox = document.createElement("div");
    lightbox.className = "lightbox";
    lightbox.setAttribute("aria-hidden", "true");
    lightbox.setAttribute("role", "dialog");
    lightbox.setAttribute("aria-modal", "true");
    lightbox.innerHTML =
      '<div class="lightbox__backdrop" data-lb-close></div>' +
      '<div class="lightbox__stage"><img class="lightbox__img" alt=""></div>' +
      '<div class="lightbox__caption"></div>' +
      '<div class="lightbox__count"></div>' +
      '<div class="lightbox__hint">点击缩放 · 滚轮缩放 · 拖拽平移 · &larr;/&rarr; 切换 · Esc 关闭</div>' +
      '<button type="button" class="lightbox__close" data-lb-close aria-label="关闭">&times;</button>' +
      '<button type="button" class="lightbox__nav lightbox__nav--prev" data-lb-prev aria-label="上一张">&lsaquo;</button>' +
      '<button type="button" class="lightbox__nav lightbox__nav--next" data-lb-next aria-label="下一张">&rsaquo;</button>';
    document.body.appendChild(lightbox);

    var img = lbStage();
    lightbox.addEventListener("wheel", function (e) {
      if (!lightbox.classList.contains("is-open")) return;
      e.preventDefault();
      var delta = e.deltaY < 0 ? 1.1 : (1 / 1.1);
      var newZoom = Math.min(4, Math.max(1, lbZoom * delta));
      var rect = lightbox.getBoundingClientRect();
      var cx = e.clientX - rect.left - rect.width / 2;
      var cy = e.clientY - rect.top - rect.height / 2;
      var ratio = newZoom / lbZoom;
      lbPanX = cx - (cx - lbPanX) * ratio;
      lbPanY = cy - (cy - lbPanY) * ratio;
      lbZoom = newZoom;
      if (lbZoom <= 1.01) lbReset();
      lbClamp();
      lbApply(false);
      clearTimeout(lbWheelTimer);
      lbWheelTimer = setTimeout(function () { img.classList.remove("no-transition"); }, 120);
    }, { passive: false });

    img.addEventListener("pointerdown", function (e) {
      if (lbZoom <= 1.01) return;
      lbDrag = { id: e.pointerId, x: e.clientX - lbPanX, y: e.clientY - lbPanY };
      lbMoved = false;
      img.classList.add("is-dragging");
      if (e.cancelable) e.preventDefault();
    });
    window.addEventListener("pointermove", function (e) {
      if (!lbDrag || e.pointerId !== lbDrag.id) return;
      if (Math.abs(e.clientX - lbDrag.x - lbPanX) > 2 || Math.abs(e.clientY - lbDrag.y - lbPanY) > 2) lbMoved = true;
      lbPanX = e.clientX - lbDrag.x;
      lbPanY = e.clientY - lbDrag.y;
      lbClamp();
      lbApply(false);
    });
    function endDrag(e) {
      if (lbDrag && e.pointerId === lbDrag.id) {
        lbDrag = null;
        img.classList.remove("is-dragging");
      }
    }
    window.addEventListener("pointerup", endDrag);
    window.addEventListener("pointercancel", endDrag);
  }
  function lbRender() {
    var src = lbItems[lbIndex];
    var img = lbStage();
    img.src = src.currentSrc || src.src;
    img.alt = src.alt || "";
    lightbox.querySelector(".lightbox__caption").textContent = src.alt || src.getAttribute("title") || "";
    var multi = lbItems.length > 1;
    lightbox.querySelector(".lightbox__count").textContent = multi ? ((lbIndex + 1) + " / " + lbItems.length) : "";
    lightbox.querySelectorAll(".lightbox__nav").forEach(function (n) { n.classList.toggle("is-hidden", !multi); });
    lbReset();
    lbApply(true);
  }
  function lbOpen(i) {
    lbBuild();
    lbIndex = ((i % lbItems.length) + lbItems.length) % lbItems.length;
    lightbox.classList.add("is-open");
    lightbox.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    lbRender();
  }
  function lbShow(i) {
    lbIndex = ((i % lbItems.length) + lbItems.length) % lbItems.length;
    lbRender();
  }
  function lbClose() {
    if (!lightbox) return;
    lbReset();
    var img = lbStage();
    img.style.transform = "";
    img.classList.remove("is-zoomed", "is-dragging", "no-transition");
    lightbox.classList.remove("is-open");
    lightbox.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }
  function lbToggleZoom() {
    if (lbZoom > 1.01) lbReset();
    else lbZoom = 2.5;
    lbClamp();
    lbApply(true);
  }

  if (document.querySelector(".article-content img")) {
    document.addEventListener("click", function (e) {
      var t = e.target;
      if (!t || !t.closest) return;
      var el = t.closest(".article-content img");
      if (el && !el.closest("a")) {
        lbItems = lbVisibleItems();
        var idx = lbItems.indexOf(el);
        if (idx >= 0) { lbOpen(idx); return; }
      }
      if (!lightbox || !lightbox.classList.contains("is-open")) return;
      if (t.closest("[data-lb-close]")) { lbClose(); return; }
      if (t.closest("[data-lb-prev]")) { lbShow(lbIndex - 1); return; }
      if (t.closest("[data-lb-next]")) { lbShow(lbIndex + 1); return; }
      if (t.closest(".lightbox__img") && !lbMoved) { lbToggleZoom(); }
    });
    document.addEventListener("keydown", function (e) {
      if (!lightbox || !lightbox.classList.contains("is-open")) return;
      if (e.key === "Escape") lbClose();
      else if (e.key === "ArrowLeft") lbShow(lbIndex - 1);
      else if (e.key === "ArrowRight") lbShow(lbIndex + 1);
    });
    window.addEventListener("resize", function () {
      if (lightbox && lightbox.classList.contains("is-open")) { lbClamp(); lbApply(false); }
    });
  }

  /* ---------- 聚光灯 Spotlight：文章卡片跟随指针的柔和光晕 ---------- */
  (function () {
    var cards = document.querySelectorAll(".post-card");
    if (!cards.length) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    if (window.matchMedia && !window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    var active = null, px = 0, py = 0, raf = 0;
    function apply() {
      raf = 0;
      if (!active) return;
      var rect = active.getBoundingClientRect();
      active.style.setProperty("--spot-x", (px - rect.left) + "px");
      active.style.setProperty("--spot-y", (py - rect.top) + "px");
    }
    document.addEventListener("pointermove", function (e) {
      var card = e.target && e.target.closest ? e.target.closest(".post-card") : null;
      if (!card) {
        if (active) {
          active.style.removeProperty("--spot-x");
          active.style.removeProperty("--spot-y");
          active = null;
        }
        return;
      }
      active = card; px = e.clientX; py = e.clientY;
      if (!raf) raf = requestAnimationFrame(apply);
    }, { passive: true });
  })();

  /* ---------- 数字递增 Count Up：统计数字进入视口时滚动到目标值 ---------- */
  (function () {
    var els = document.querySelectorAll(".stat__num, .toolbox-stat strong");
    if (!els.length) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    if (!("IntersectionObserver" in window)) return;
    var items = new WeakMap();
    function format(n, comma) { return comma ? n.toLocaleString("en-US") : String(n); }
    function run(it) {
      var start = null, duration = 1100;
      function tick(ts) {
        if (start === null) start = ts;
        var p = Math.min(1, (ts - start) / duration);
        var eased = 1 - Math.pow(1 - p, 3);
        it.el.textContent = format(Math.round(it.target * eased), it.comma);
        if (p < 1) requestAnimationFrame(tick);
        else it.el.textContent = format(it.target, it.comma);
      }
      requestAnimationFrame(tick);
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var it = items.get(en.target);
        if (!it) return;
        io.unobserve(en.target);
        run(it);
      });
    }, { threshold: 0.35 });
    Array.prototype.forEach.call(els, function (el) {
      var raw = (el.textContent || "").trim();
      if (!/^[\d,\s]+$/.test(raw)) return;
      var target = parseInt(raw.replace(/[,\s]/g, ""), 10);
      if (!isFinite(target) || target <= 0) return;
      if (raw.indexOf(",") === -1 && target >= 1900 && target <= 2100) return;
      var comma = raw.indexOf(",") !== -1;
      el.style.fontVariantNumeric = "tabular-nums";
      el.textContent = format(0, comma);
      items.set(el, { el: el, target: target, comma: comma });
      io.observe(el);
    });
  })();

  /* ---------- 动效 #149 Hide-on-scroll header ----------
     Motion Prompt #149 · MIT License (c) 2026 Shohei Ohtaki · https://showheyohtaki.github.io/motion-prompt/#149 */
  (function () {
    var header = document.querySelector(".site-header");
    if (!header) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var lastY = window.pageYOffset || document.documentElement.scrollTop || 0;
    var hidden = false, ticking = false;
    function apply() {
      ticking = false;
      var y = window.pageYOffset || document.documentElement.scrollTop || 0;
      // 滚动时头部下方 12px 阴影: 前 30px 内透明度 0 → 0.14
      header.style.setProperty("--header-shadow", String(Math.min(1, Math.max(0, y / 30))));
      var panelOpen = (searchPanel && !searchPanel.hidden) || (settingsPanel && settingsPanel.getAttribute("aria-hidden") === "false");
      if (y < 34 || panelOpen) {
        lastY = y;
        if (hidden) { hidden = false; header.classList.remove("is-hidden"); }
        return;
      }
      var dy = y - lastY;
      if (Math.abs(dy) > 1) {
        var shouldHide = dy > 0; // 向下滚隐藏, 向上滚立刻出现
        if (shouldHide !== hidden) {
          hidden = shouldHide;
          header.classList.toggle("is-hidden", hidden);
        }
        lastY = y;
      }
    }
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(apply); }
    }, { passive: true });
  })();

  /* ---------- 动效 #074 Fade-in on scroll ----------
     Motion Prompt #074 · MIT License (c) 2026 Shohei Ohtaki · https://showheyohtaki.github.io/motion-prompt/#074 */
  (function () {
    var cards = document.querySelectorAll(".post-card");
    if (!cards.length) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    if (!("IntersectionObserver" in window)) return;
    var EASE = "cubic-bezier(0.215, 0.61, 0.355, 1)";
    Array.prototype.forEach.call(cards, function (el) { el.classList.add("reveal-ready"); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var el = en.target;
        if (en.isIntersecting) {
          if (el.dataset.revealed === "1") return;
          el.dataset.revealed = "1";
          el.classList.remove("reveal-ready");
          if (el.animate) {
            el.animate(
              [{ opacity: 0, transform: "translateY(28px)" }, { opacity: 1, transform: "translateY(0)" }],
              { duration: 700, easing: EASE }
            );
          }
        } else if (en.boundingClientRect.top >= window.innerHeight) {
          // 向上滚出视口底部时复位, 下次滚回来重播
          el.dataset.revealed = "0";
          el.classList.add("reveal-ready");
        }
      });
    }, { rootMargin: "0px 0px -15% 0px" });
    Array.prototype.forEach.call(cards, function (el) { io.observe(el); });
  })();

  /* ---------- 徽章与技能页 (Credly) ---------- */
  (function () {
    var root = document.querySelector("[data-badges-page]");
    if (!root) return;
    var dataEl = document.getElementById("credly-data");
    if (!dataEl) return;
    var DATA;
    try { DATA = JSON.parse(dataEl.textContent || "{}"); } catch (e) { return; }
    var badges = DATA.badges || [];
    var skills = DATA.skills || [];
    var badgeById = {}, skillByName = {};
    badges.forEach(function (b) { badgeById[b.id] = b; });
    skills.forEach(function (s) { skillByName[s.name] = s; });
    var imgBase = root.getAttribute("data-img-base") || "/images/badges/";

    function each(list, fn) { Array.prototype.forEach.call(list, fn); }
    function make(tag, cls, text) {
      var n = document.createElement(tag);
      if (cls) n.className = cls;
      if (text != null) n.textContent = text;
      return n;
    }
    function badgeImg(b) {
      var p = b.image || "";
      return imgBase + p.split("/").pop();
    }
    function tokens(q) {
      return String(q || "").toLowerCase().trim().split(/\s+/).filter(Boolean);
    }
    function matches(toks, hay) {
      hay = hay || "";
      for (var i = 0; i < toks.length; i++) {
        if (hay.indexOf(toks[i]) === -1) return false;
      }
      return true;
    }

    /* ---------- 顶层 Tab：徽章 / 技能 ---------- */
    var tabs = root.querySelectorAll("[data-cred-tab]");
    var panels = root.querySelectorAll("[data-cred-panel]");

    function activateTab(name, syncHash) {
      each(tabs, function (t) {
        var on = t.getAttribute("data-cred-tab") === name;
        t.classList.toggle("is-active", on);
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
      });
      each(panels, function (p) {
        p.hidden = p.getAttribute("data-cred-panel") !== name;
      });
      if (syncHash) {
        try { history.replaceState(null, "", location.pathname + location.search + "#" + name); } catch (e) {}
      }
      if (name === "badges") applyBadgeFilter();
      else applySkillFilter();
    }
    each(tabs, function (t, i) {
      t.addEventListener("click", function () {
        activateTab(t.getAttribute("data-cred-tab"), true);
        track("cred_tab", { tab: t.getAttribute("data-cred-tab") });
      });
      t.addEventListener("keydown", function (e) {
        if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
        e.preventDefault();
        var next = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
        if (next) { next.focus(); next.click(); }
      });
    });

    /* ---------- 徽章维度切换 ---------- */
    var dimBtns = root.querySelectorAll("[data-cred-dim]");
    var dimPanels = root.querySelectorAll("[data-dim-panel]");

    function activateDim(name) {
      each(dimBtns, function (b) {
        var on = b.getAttribute("data-cred-dim") === name;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
      each(dimPanels, function (p) {
        p.hidden = p.getAttribute("data-dim-panel") !== name;
      });
      applyBadgeFilter();
    }
    each(dimBtns, function (b, i) {
      b.addEventListener("click", function () {
        activateDim(b.getAttribute("data-cred-dim"));
        track("cred_dim", { dim: b.getAttribute("data-cred-dim") });
      });
      b.addEventListener("keydown", function (e) {
        if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
        e.preventDefault();
        var next = dimBtns[(i + (e.key === "ArrowRight" ? 1 : dimBtns.length - 1)) % dimBtns.length];
        if (next) { next.focus(); next.click(); }
      });
    });

    /* ---------- 搜索过滤 ---------- */
    var badgeInput = root.querySelector("[data-badge-search]");
    var badgeClear = root.querySelector("[data-badge-search-clear]");
    var skillInput = root.querySelector("[data-skill-search]");
    var skillClear = root.querySelector("[data-skill-search-clear]");

    function applyBadgeFilter() {
      var q = badgeInput ? badgeInput.value : "";
      var toks = tokens(q);
      var panel = root.querySelector('[data-cred-panel="badges"] [data-dim-panel]:not([hidden])');
      if (!panel) return;
      var visible = 0;
      each(panel.querySelectorAll(".cred-card"), function (card) {
        var show = !toks.length || matches(toks, card.getAttribute("data-search"));
        card.hidden = !show;
        if (show) visible++;
      });
      each(panel.querySelectorAll("[data-cred-group]"), function (g) {
        g.hidden = !g.querySelector(".cred-card:not([hidden])");
      });
      var empty = panel.querySelector("[data-badge-empty]");
      if (empty) empty.hidden = visible !== 0;
      if (badgeClear) badgeClear.hidden = !q;
    }

    function applySkillFilter() {
      var q = skillInput ? skillInput.value : "";
      var toks = tokens(q);
      var panel = root.querySelector('[data-cred-panel="skills"]');
      if (!panel) return;
      var visible = 0;
      each(panel.querySelectorAll(".cred-skill"), function (card) {
        var show = !toks.length || matches(toks, card.getAttribute("data-search"));
        card.hidden = !show;
        if (show) visible++;
      });
      each(panel.querySelectorAll("[data-cred-group]"), function (g) {
        g.hidden = !g.querySelector(".cred-skill:not([hidden])");
      });
      var top = panel.querySelector("[data-cred-top]");
      if (top) top.hidden = toks.length > 0;
      var empty = panel.querySelector("[data-skill-empty]");
      if (empty) empty.hidden = visible !== 0;
      if (skillClear) skillClear.hidden = !q;
    }

    if (badgeInput) badgeInput.addEventListener("input", applyBadgeFilter);
    if (skillInput) skillInput.addEventListener("input", applySkillFilter);
    if (badgeClear) badgeClear.addEventListener("click", function () {
      if (badgeInput) { badgeInput.value = ""; badgeInput.focus(); }
      applyBadgeFilter();
    });
    if (skillClear) skillClear.addEventListener("click", function () {
      if (skillInput) { skillInput.value = ""; skillInput.focus(); }
      applySkillFilter();
    });

    /* ---------- 详情弹窗 ---------- */
    var modal = root.querySelector("[data-cred-modal]");
    var modalBody = root.querySelector("[data-cred-modal-body]");
    var modalClose = root.querySelector("[data-cred-modal-close]");

    function openModal() {
      if (!modal) return;
      if (typeof modal.showModal === "function") {
        if (!modal.open) modal.showModal();
      } else {
        modal.setAttribute("open", "");
      }
    }
    function closeModal() {
      if (!modal) return;
      if (typeof modal.close === "function" && modal.open) modal.close();
      else modal.removeAttribute("open");
    }
    if (modalClose) modalClose.addEventListener("click", closeModal);
    if (modal) modal.addEventListener("click", function (e) {
      if (e.target === modal) closeModal();
    });

    function levelPill(b) {
      return make("span", "cred-pill cred-pill--" + (b.level_key || "none"), b.level_label || "未分级");
    }

    function renderBadge(b) {
      if (!modalBody || !b) return;
      modalBody.textContent = "";
      var top = make("div", "cred-modal__top");
      var img = document.createElement("img");
      img.className = "cred-modal__img";
      img.src = badgeImg(b);
      img.alt = b.name + " 徽章";
      img.width = 128;
      img.height = 128;
      var info = make("div", "cred-modal__info");
      info.appendChild(make("p", "cred-modal__issuer", b.issuer_label || b.issuer || ""));
      var title = make("h2", "cred-modal__title", b.name);
      title.id = "cred-modal-title";
      info.appendChild(title);
      var meta = make("div", "cred-modal__meta");
      meta.appendChild(levelPill(b));
      meta.appendChild(make("span", "cred-meta-tag", b.date || ""));
      if (b.type_label) meta.appendChild(make("span", "cred-meta-tag", b.type_label));
      if (b.domain_name) meta.appendChild(make("span", "cred-meta-tag", b.domain_name));
      info.appendChild(meta);
      if (b.description) info.appendChild(make("p", "cred-modal__desc", b.description));
      top.appendChild(img);
      top.appendChild(info);
      modalBody.appendChild(top);

      if (b.skills && b.skills.length) {
        var sec = make("div", "cred-modal__section");
        sec.appendChild(make("p", "cred-modal__label", "关联技能 · " + b.skills.length));
        var chips = make("div", "cred-chips");
        b.skills.forEach(function (name) {
          var btn = make("button", "cred-chip cred-chip--btn", name);
          btn.type = "button";
          btn.setAttribute("data-modal-skill", name);
          chips.appendChild(btn);
        });
        sec.appendChild(chips);
        modalBody.appendChild(sec);
      }

      var link = make("a", "cred-verify", "在 Credly 查看并验证");
      link.href = b.url;
      link.target = "_blank";
      link.rel = "noopener";
      var arrow = make("span", "", "↗");
      arrow.setAttribute("aria-hidden", "true");
      link.appendChild(arrow);
      modalBody.appendChild(link);

      if (modal) modal.setAttribute("aria-labelledby", "cred-modal-title");
      modalBody.scrollTop = 0;
    }

    function renderSkill(name) {
      var s = skillByName[name];
      if (!modalBody || !s) return;
      modalBody.textContent = "";
      modalBody.appendChild(make("p", "cred-modal__issuer", "SKILL"));
      var title = make("h2", "cred-modal__title", s.name);
      title.id = "cred-modal-title";
      modalBody.appendChild(title);
      var dirs = (s.domains || []).map(function (k) {
        return (DATA.domains && DATA.domains[k] && DATA.domains[k].name) || k;
      });
      var scDesc = "该技能出现在 " + s.count + " 枚徽章中";
      if (dirs.length) scDesc += "，涉及方向：" + dirs.join("、");
      scDesc += "。点击下方徽章可查看详情。";
      modalBody.appendChild(make("p", "cred-modal__desc", scDesc));
      var sec = make("div", "cred-modal__section");
      sec.appendChild(make("p", "cred-modal__label", "关联徽章 · " + (s.badges ? s.badges.length : 0)));
      var list = make("div", "cred-modal__related");
      (s.badges || []).forEach(function (id) {
        var b = badgeById[id];
        if (!b) return;
        var tile = make("button", "cred-related");
        tile.type = "button";
        tile.setAttribute("data-modal-badge", id);
        var timg = document.createElement("img");
        timg.className = "cred-related__img";
        timg.src = badgeImg(b);
        timg.alt = "";
        timg.width = 38;
        timg.height = 38;
        timg.loading = "lazy";
        var tinfo = make("span", "cred-related__info");
        tinfo.appendChild(make("span", "cred-related__name", b.name));
        tinfo.appendChild(make("span", "cred-related__meta", (b.issuer_label || "") + " · " + (b.date || "")));
        tile.appendChild(timg);
        tile.appendChild(tinfo);
        list.appendChild(tile);
      });
      sec.appendChild(list);
      modalBody.appendChild(sec);
      modalBody.appendChild(make("p", "cred-modal__hint", "点击关联徽章可查看徽章详情。"));
      if (modal) modal.setAttribute("aria-labelledby", "cred-modal-title");
      modalBody.scrollTop = 0;
    }

    root.addEventListener("click", function (e) {
      var t = e.target;
      if (!t || !t.closest) return;
      var card = t.closest("[data-badge]");
      if (card) {
        var b = badgeById[card.getAttribute("data-badge")];
        if (b) {
          renderBadge(b);
          openModal();
          track("cred_badge_open", { name: b.name });
        }
        return;
      }
      var sk = t.closest("[data-skill]");
      if (sk) {
        var sn = sk.getAttribute("data-skill");
        if (skillByName[sn]) {
          renderSkill(sn);
          openModal();
          track("cred_skill_open", { skill: sn });
        }
        return;
      }
      var mb = t.closest("[data-modal-badge]");
      if (mb) {
        renderBadge(badgeById[mb.getAttribute("data-modal-badge")]);
        return;
      }
      var ms = t.closest("[data-modal-skill]");
      if (ms) {
        renderSkill(ms.getAttribute("data-modal-skill"));
      }
    });

    /* 初始状态：#skills 直接打开技能页 */
    activateTab(location.hash === "#skills" ? "skills" : "badges", false);
  })();
})();