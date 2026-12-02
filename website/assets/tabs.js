/* 首頁作品分類分頁（UI／Graphic／Award）：點選或用左右鍵切換，網址記住目前分頁（#ui、#graphic、#award）；切換語言時保留目前分頁 */
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  if (!tabs.length) return;

  function select(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      if (on) syncLang(t.id.slice(4));
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) tab.focus();
  }

  // 語言切換連結帶上目前分頁，換到另一個語言時停在同一個分頁
  function syncLang(id) {
    var a = document.querySelector(".lang-switch");
    if (a) a.href = a.href.split("#")[0] + "#" + id;
  }

  function fromHash() {
    var id = location.hash.slice(1);
    return tabs.filter(function (t) { return t.id === "tab-" + id; })[0];
  }

  tabs.forEach(function (tab, i) {
    tab.addEventListener("click", function () {
      select(tab);
      history.replaceState(null, "", "#" + tab.id.slice(4));
    });
    tab.addEventListener("keydown", function (e) {
      var j = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
      if (j === undefined) return;
      e.preventDefault();
      var next = tabs[(j + tabs.length) % tabs.length];
      select(next, true);
      history.replaceState(null, "", "#" + next.id.slice(4));
    });
  });

  var start = fromHash();
  if (start) select(start);
  window.addEventListener("hashchange", function () { var t = fromHash(); if (t) select(t); });
})();
