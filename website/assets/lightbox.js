/* 作品頁圖片放大檢視：點圖開啟，可縮放、拖曳、左右切換 */
(function () {
  var imgs = Array.prototype.slice.call(document.querySelectorAll("img[data-zoom]"));
  if (!imgs.length) return;

  var MIN = 1, MAX = 5;
  var en = document.documentElement.lang === "en";
  var T = en ? { close: "Close", prev: "Previous", next: "Next", out: "Zoom out", in: "Zoom in" }
             : { close: "關閉", prev: "上一張", next: "下一張", out: "縮小", in: "放大" };
  var box = document.createElement("div");
  box.className = "lb";
  box.setAttribute("role", "dialog");
  box.setAttribute("aria-modal", "true");
  box.innerHTML =
    '<div class="lb-stage"><img class="lb-img" alt=""></div>' +
    '<button class="lb-btn lb-close" aria-label="' + T["close"] + '">&times;</button>' +
    '<button class="lb-btn lb-prev" aria-label="' + T["prev"] + '">&#8249;</button>' +
    '<button class="lb-btn lb-next" aria-label="' + T["next"] + '">&#8250;</button>' +
    '<div class="lb-bar">' +
    '<button class="lb-btn" data-act="out" aria-label="' + T["out"] + '">&minus;</button>' +
    '<span class="lb-zoom">100%</span>' +
    '<button class="lb-btn" data-act="in" aria-label="' + T["in"] + '">+</button>' +
    '<span class="lb-count"></span>' +
    "</div>";
  document.body.appendChild(box);

  var stage = box.querySelector(".lb-stage");
  var big = box.querySelector(".lb-img");
  var zoomLabel = box.querySelector(".lb-zoom");
  var countLabel = box.querySelector(".lb-count");
  var index = 0, scale = 1, x = 0, y = 0;

  function apply(animate) {
    big.style.transition = animate ? "transform .2s ease" : "none";
    big.style.transform = "translate(" + x + "px," + y + "px) scale(" + scale + ")";
    zoomLabel.textContent = Math.round(scale * 100) + "%";
    box.classList.toggle("zoomed", scale > 1);
  }

  // 拖曳時不讓圖片完全移出畫面
  function clamp() {
    var w = big.offsetWidth * scale, h = big.offsetHeight * scale;
    var mx = Math.max(0, (w - stage.clientWidth) / 2);
    var my = Math.max(0, (h - stage.clientHeight) / 2);
    x = Math.min(mx, Math.max(-mx, x));
    y = Math.min(my, Math.max(-my, y));
  }

  // 以畫面上某一點為中心縮放
  function zoomTo(next, cx, cy, animate) {
    next = Math.min(MAX, Math.max(MIN, next));
    var r = stage.getBoundingClientRect();
    if (cx === undefined) { cx = r.left + r.width / 2; cy = r.top + r.height / 2; }
    var px = cx - (r.left + r.width / 2), py = cy - (r.top + r.height / 2);
    x = px - (px - x) * (next / scale);
    y = py - (py - y) * (next / scale);
    scale = next;
    if (scale === 1) { x = 0; y = 0; }
    clamp();
    apply(animate);
  }

  function show(i) {
    index = (i + imgs.length) % imgs.length;
    scale = 1; x = 0; y = 0;
    big.src = imgs[index].currentSrc || imgs[index].src;
    big.alt = imgs[index].alt;
    countLabel.textContent = imgs.length > 1 ? (index + 1) + " / " + imgs.length : "";
    apply(false);
  }

  function open(i) {
    show(i);
    box.classList.add("open");
    document.documentElement.style.overflow = "hidden";
  }

  function close() {
    box.classList.remove("open");
    document.documentElement.style.overflow = "";
  }

  // 只在目前看得到的圖之間切換（電腦版／手機版各自隱藏的圖不算）
  var all = imgs;
  all.forEach(function (img) {
    img.addEventListener("click", function () {
      imgs = all.filter(function (el) { return el.offsetParent !== null; });
      open(imgs.indexOf(img));
    });
  });

  box.querySelector(".lb-close").addEventListener("click", close);
  box.querySelector(".lb-prev").addEventListener("click", function () { show(index - 1); });
  box.querySelector(".lb-next").addEventListener("click", function () { show(index + 1); });
  box.querySelector('[data-act="in"]').addEventListener("click", function () { zoomTo(scale * 1.5, undefined, undefined, true); });
  box.querySelector('[data-act="out"]').addEventListener("click", function () { zoomTo(scale / 1.5, undefined, undefined, true); });

  document.addEventListener("keydown", function (e) {
    if (!box.classList.contains("open")) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") show(index - 1);
    else if (e.key === "ArrowRight") show(index + 1);
    else if (e.key === "+" || e.key === "=") zoomTo(scale * 1.5, undefined, undefined, true);
    else if (e.key === "-") zoomTo(scale / 1.5, undefined, undefined, true);
  });

  // 滑鼠滾輪縮放
  stage.addEventListener("wheel", function (e) {
    e.preventDefault();
    zoomTo(scale * (e.deltaY < 0 ? 1.15 : 1 / 1.15), e.clientX, e.clientY, false);
  }, { passive: false });

  // 拖曳、雙指縮放、滑動切換、點兩下放大
  var pts = {}, start = null, lastTap = 0, moved = false;

  function list() { return Object.keys(pts).map(function (k) { return pts[k]; }); }
  function dist(a, b) { return Math.hypot(a.x - b.x, a.y - b.y); }

  stage.addEventListener("pointerdown", function (e) {
    stage.setPointerCapture(e.pointerId);
    pts[e.pointerId] = { x: e.clientX, y: e.clientY };
    var p = list();
    moved = false;
    if (p.length === 1) start = { px: e.clientX, py: e.clientY, x: x, y: y, scale: scale };
    if (p.length === 2) start = { d: dist(p[0], p[1]), scale: scale, cx: (p[0].x + p[1].x) / 2, cy: (p[0].y + p[1].y) / 2 };
  });

  stage.addEventListener("pointermove", function (e) {
    if (!pts[e.pointerId] || !start) return;
    pts[e.pointerId] = { x: e.clientX, y: e.clientY };
    var p = list();
    if (p.length === 2 && start.d) {
      moved = true;
      zoomTo(start.scale * dist(p[0], p[1]) / start.d, start.cx, start.cy, false);
    } else if (p.length === 1 && start.px !== undefined) {
      var dx = e.clientX - start.px, dy = e.clientY - start.py;
      if (Math.abs(dx) + Math.abs(dy) > 6) moved = true;
      if (scale > 1) { x = start.x + dx; y = start.y + dy; clamp(); apply(false); }
    }
  });

  function end(e) {
    if (!pts[e.pointerId]) return;
    var wasSingle = list().length === 1;
    delete pts[e.pointerId];
    if (wasSingle && start && start.px !== undefined) {
      var dx = e.clientX - start.px, dy = e.clientY - start.py;
      if (scale === 1 && Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy)) {
        show(index + (dx < 0 ? 1 : -1));
      } else if (!moved) {
        var now = Date.now();
        if (now - lastTap < 300) {
          zoomTo(scale > 1 ? 1 : 2.5, e.clientX, e.clientY, true);
          lastTap = 0;
        } else {
          lastTap = now;
          // 未放大時點圖片以外的地方關閉
          if (scale === 1 && e.target === stage) setTimeout(function () { if (lastTap === now) close(); }, 300);
        }
      }
    }
    var p = list();
    start = p.length === 1 ? { px: p[0].x, py: p[0].y, x: x, y: y, scale: scale } : null;
  }
  stage.addEventListener("pointerup", end);
  stage.addEventListener("pointercancel", end);
})();
