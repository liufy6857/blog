(function () {
  "use strict";
  var wrap = document.querySelector("[data-tag-graph]");
  if (!wrap || !window.__TAG_GRAPH__) return;
  var canvas = wrap.querySelector("canvas");
  var tooltip = wrap.querySelector("[data-tag-tooltip]");
  if (!canvas) return;
  var ctx = canvas.getContext("2d");

  var raw = window.__TAG_GRAPH__ || {};
  var nodes = (raw.nodes || []).map(function (n) {
    return { id: n.id, name: String(n.name == null ? n.id : n.name), count: n.count || 1, url: n.url || "#",
      x: 0, y: 0, vx: 0, vy: 0, r: 0 };
  });
  if (!nodes.length) return;

  var byId = {};
  nodes.forEach(function (n) { byId[n.id] = n; });

  var links = (raw.links || []).map(function (l) {
    var s = byId[l.source], t = byId[l.target];
    if (!s || !t) return null;
    return { source: s, target: t, weight: l.weight || 1 };
  }).filter(Boolean);

  // 半径按文章数开方缩放
  var maxC = 1;
  nodes.forEach(function (n) { if (n.count > maxC) maxC = n.count; });
  var MINR = 5, MAXR = 25;
  nodes.forEach(function (n) {
    n.r = MINR + Math.sqrt(n.count / maxC) * (MAXR - MINR);
  });

  // 邻居关系(用于高亮)
  var neighbors = {};
  nodes.forEach(function (n) { neighbors[n.id] = {}; });
  links.forEach(function (l) {
    neighbors[l.source.id][l.target.id] = true;
    neighbors[l.target.id][l.source.id] = true;
  });

  var dpr = window.devicePixelRatio || 1;
  var W = 0, H = 0, zoom = 1;

  function resize() {
    var rect = wrap.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    var nw = rect.width, nh = rect.height;
    // 平移已有节点,适配新画布中心
    if (W && H && (nw !== W || nh !== H)) {
      var dx = (nw - W) / 2, dy = (nh - H) / 2;
      nodes.forEach(function (n) { n.x += dx; n.y += dy; });
    }
    W = nw; H = nh;
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    canvas.style.width = W + "px";
    canvas.style.height = H + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function hexAlpha(hex, a) {
    var h = (hex || "#2563eb").replace("#", "");
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    var r = parseInt(h.slice(0, 2), 16), g = parseInt(h.slice(2, 4), 16), b = parseInt(h.slice(4, 6), 16);
    return "rgba(" + r + "," + g + "," + b + "," + a + ")";
  }

  function colors() {
    var cs = getComputedStyle(document.documentElement);
    var get = function (k) { return (cs.getPropertyValue(k) || "").trim(); };
    return {
      accent: get("--accent") || "#2563eb",
      textStrong: get("--text-strong") || "#111827",
      muted: get("--text-muted") || "#6b7280",
      faint: get("--text-faint") || "#9ca3af"
    };
  }

  /* ---------- 布局初始化 ---------- */
  function initLayout() {
    var cx = W / 2, cy = H / 2;
    var base = Math.max(W, H);
    nodes.forEach(function (n, i) {
      var a = (i / nodes.length) * Math.PI * 2;
      var rad = base * (0.06 + 0.26 * (i / nodes.length));
      n.x = cx + Math.cos(a) * rad + (Math.random() - 0.5) * 30;
      n.y = cy + Math.sin(a) * rad + (Math.random() - 0.5) * 30;
      n.vx = 0; n.vy = 0;
    });
    alpha = 1;
  }

  /* ---------- 力导向模拟 ---------- */
  var alpha = 1, alphaTarget = 0, alphaMin = 0.003, alphaDecay = 0.028;
  var REP = 4200, SPRING = 0.06, GRAV = 0.045, REST = 105;

  function tick() {
    alpha += (alphaTarget - alpha) * alphaDecay;
    var i, j;
    // 排斥(O(n²))
    for (i = 0; i < nodes.length; i++) {
      for (j = i + 1; j < nodes.length; j++) {
        var a = nodes[i], b = nodes[j];
        if ((a.fixed && b.fixed)) continue;
        var dx = b.x - a.x, dy = b.y - a.y;
        var d2 = dx * dx + dy * dy;
        if (d2 < 0.01) { dx = Math.random() - 0.5; dy = Math.random() - 0.5; d2 = dx * dx + dy * dy; }
        var f = REP / d2;
        if (f > 2) f = 2;
        var d = Math.sqrt(d2);
        var fx = (dx / d) * f, fy = (dy / d) * f;
        if (!a.fixed) { a.vx -= fx; a.vy -= fy; }
        if (!b.fixed) { b.vx += fx; b.vy += fy; }
      }
    }
    // 弹簧(边)
    for (i = 0; i < links.length; i++) {
      var l = links[i], s = l.source, t = l.target;
      var dx = t.x - s.x, dy = t.y - s.y;
      var d = Math.sqrt(dx * dx + dy * dy) || 1;
      var rest = REST;
      var f = (d - rest) * SPRING;
      var fx = (dx / d) * f, fy = (dy / d) * f;
      if (!s.fixed) { s.vx += fx; s.vy += fy; }
      if (!t.fixed) { t.vx -= fx; t.vy -= fy; }
    }
    // 向心力 + 整合
    var cx = W / 2, cy = H / 2;
    for (i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      n.vx += (cx - n.x) * GRAV * 0.1 * alpha;
      n.vy += (cy - n.y) * GRAV * 0.1 * alpha;
      if (!n.fixed) {
        n.vx *= 0.72; n.vy *= 0.72;
        n.x += n.vx; n.y += n.vy;
      }
      if (n.x < -40) n.x = -40; if (n.x > W + 40) n.x = W + 40;
      if (n.y < -40) n.y = -40; if (n.y > H + 40) n.y = H + 40;
    }
  }

  /* ---------- 渲染 ---------- */
  var hovered = null;

  function showLabel(n) {
    return n.count >= 8 || n === hovered || (hovered && neighbors[hovered.id][n.id]);
  }

  function draw() {
    var c = colors();
    ctx.clearRect(0, 0, W, H);
    var cx = W / 2, cy = H / 2;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(zoom, zoom);
    ctx.translate(-cx, -cy);

    // 边
    for (var i = 0; i < links.length; i++) {
      var l = links[i];
      var on = hovered && (l.source === hovered || l.target === hovered);
      var dim = hovered && !on;
      ctx.globalAlpha = dim ? 0.05 : (on ? 0.85 : 0.22);
      ctx.strokeStyle = c.accent;
      ctx.lineWidth = on ? Math.min(3, 0.8 + l.weight * 0.28) : 0.6;
      ctx.beginPath();
      ctx.moveTo(l.source.x, l.source.y);
      ctx.lineTo(l.target.x, l.target.y);
      ctx.stroke();
    }

    // 节点
    for (var k = 0; k < nodes.length; k++) {
      var n = nodes[k];
      var isH = n === hovered;
      var isNb = hovered && neighbors[hovered.id][n.id];
      var dim = hovered && !isH && !isNb;
      ctx.globalAlpha = dim ? 0.22 : 1;
      var r = n.r * (isH ? 1.22 : (isNb ? 1.08 : 1));
      ctx.beginPath();
      ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
      ctx.fillStyle = hexAlpha(c.accent, isH ? 0.9 : (isNb ? 0.5 : 0.28));
      ctx.fill();
      ctx.lineWidth = isH ? 2 : 1;
      ctx.strokeStyle = hexAlpha(c.accent, isH ? 1 : 0.55);
      ctx.stroke();

      if (showLabel(n)) {
        var fs = Math.max(10, Math.min(15, r * 0.85));
        if (isH) fs += 1;
        ctx.globalAlpha = dim ? 0.2 : 1;
        ctx.font = (isH ? "600 " : "500 ") + fs + "px " + "PingFang SC, Microsoft YaHei, sans-serif";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillStyle = c.textStrong;
        ctx.fillText(n.name, n.x, n.y + r + fs * 0.9 + 2);
      }
    }
    ctx.restore();
    ctx.globalAlpha = 1;
  }

  /* ---------- 动画循环 ---------- */
  var running = false;
  function frame() {
    var active = alpha > alphaMin;
    if (active) {
      for (var i = 0; i < 3; i++) tick();
      draw();
      requestAnimationFrame(frame);
    } else {
      running = false;
      draw();
    }
  }
  function heat() {
    alphaTarget = 0.4;
    if (alpha < 0.2) alpha = 0.2;
    if (!running) { running = true; requestAnimationFrame(frame); }
  }
  function cool() {
    alphaTarget = 0;
  }

  /* ---------- 交互 ---------- */
  function toWorld(mx, my) {
    var cx = W / 2, cy = H / 2;
    return { x: cx + (mx - cx) / zoom, y: cy + (my - cy) / zoom };
  }
  function hitNode(mx, my) {
    var p = toWorld(mx, my);
    var found = null, best = Infinity;
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      var dx = p.x - n.x, dy = p.y - n.y;
      var d = Math.sqrt(dx * dx + dy * dy);
      var tol = n.r + 6;
      if (d <= tol && d < best) { best = d; found = n; }
    }
    return found;
  }

  function getPos(e) {
    var rect = canvas.getBoundingClientRect();
    return { x: e.clientX - rect.left, y: e.clientY - rect.top };
  }

  function showTip(n, e) {
    if (!tooltip) return;
    tooltip.hidden = false;
    tooltip.innerHTML = '<span>' + escapeHtml(n.name) + '</span><span class="tag-graph__tooltip-count">' + n.count + ' 篇</span>';
    var rect = canvas.getBoundingClientRect();
    tooltip.style.left = (e.clientX - rect.left) + "px";
    tooltip.style.top = (e.clientY - rect.top) + "px";
  }
  function hideTip() { if (tooltip) tooltip.hidden = true; }
  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (m) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m];
    });
  }

  var dragNode = null, dragMoved = false, dragging = false;
  canvas.addEventListener("mousedown", function (e) {
    var p = getPos(e);
    var n = hitNode(p.x, p.y);
    if (n) {
      dragNode = n; dragMoved = false; dragging = true;
      n.fixed = true;
      canvas.classList.add("is-dragging");
    }
  });
  window.addEventListener("mousemove", function (e) {
    var p = getPos(e);
    if (dragging && dragNode) {
      var w = toWorld(p.x, p.y);
      var dx = w.x - dragNode.x, dy = w.y - dragNode.y;
      dragNode.x = w.x; dragNode.y = w.y;
      if (Math.abs(dx) + Math.abs(dy) > 1) dragMoved = true;
      heat();
      return;
    }
    var n = hitNode(p.x, p.y);
    canvas.style.cursor = n ? "pointer" : "grab";
    if (n !== hovered) {
      hovered = n;
      if (n) showTip(n, e); else hideTip();
      if (!running) { running = true; requestAnimationFrame(frame); }
      else draw();
    } else if (n) {
      showTip(n, e);
    }
  });
  window.addEventListener("mouseup", function () {
    if (dragging && dragNode) {
      dragNode.fixed = false;
      if (!dragMoved && dragNode) {
        var u = dragNode.url;
        if (u && u !== "#") window.location.href = u;
      }
      dragNode = null; dragging = false;
      canvas.classList.remove("is-dragging");
      cool();
    }
  });
  canvas.addEventListener("wheel", function (e) {
    e.preventDefault();
    zoom *= e.deltaY < 0 ? 1.1 : 0.9;
    zoom = Math.max(0.5, Math.min(2.6, zoom));
    draw();
  }, { passive: false });

  /* ---------- 主题切换跟随重绘 ---------- */
  if (window.MutationObserver) {
    new MutationObserver(function () { if (!running) draw(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  }

  /* ---------- 尺寸自适应 ---------- */
  var ro = window.ResizeObserver && new ResizeObserver(function () {
    resize();
    if (!running) draw();
  });
  if (ro) ro.observe(wrap);
  window.addEventListener("resize", function () { resize(); if (!running) draw(); });

  resize();
  initLayout();
  running = true;
  requestAnimationFrame(frame);
})();