// popups.js — gwern.net-style popups for footnotes, same-site references,
// Wikipedia links, and translations.
// Hovering a footnote marker shows the note in a popup with a mini title bar
// (close / collapse / pin); clicking the marker still jumps to the note at the
// bottom of the page. Popups can be pinned (stay open) and dragged by their
// title bar. Links inside a popup get popups of their own, stacked on top of
// it, so a reader can follow a chain of references without leaving the page.
// Frame design follows gwern.net's popups (CC0/MIT); this code is our own.
// No JS: markers and links are plain links, and translations show inline.
(function () {
  "use strict";

  var isTouch = window.matchMedia("(hover: none)").matches;
  var SHOW_DELAY = 150;
  var HIDE_DELAY = 250;

  // Unpinned popups, outermost first. A popup opened from a link inside
  // another popup records that popup as its _parentBox.
  var chain = [];
  var showTimer = null;
  var hideTimer = null;
  var zTop = 50;
  var pageCache = Object.create(null);
  var wikiCache = Object.create(null);

  var ICONS = {
    close:
      '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="1.5" y="1.5" width="13" height="13" fill="none" stroke="currentColor"/>' +
      '<path d="M5 5l6 6M11 5l-6 6" stroke="currentColor" stroke-width="1.4"/></svg>',
    collapse:
      '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="1.5" y="1.5" width="13" height="13" fill="none" stroke="currentColor"/>' +
      '<path d="M4.5 11h7" stroke="currentColor" stroke-width="1.6"/></svg>',
    pin:
      '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 1.5h6M6.2 1.5v5.2L3.5 9.6h9L9.8 6.7V1.5M8 9.6V15" ' +
      'fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>',
  };

  function clearShow() {
    if (showTimer) { clearTimeout(showTimer); showTimer = null; }
  }

  function setHighlight(box, on) {
    (box._highlights || []).forEach(function (el) {
      el.classList.toggle("highlighted", on);
    });
  }

  function ancestors(box) {
    var list = [];
    for (; box; box = box._parentBox) list.push(box);
    return list;
  }

  function removePopup(box) {
    if (!box || box._removed) return;
    box._removed = true;
    chain.slice().forEach(function (b) {
      if (b._parentBox === box) removePopup(b);
    });
    var i = chain.indexOf(box);
    if (i >= 0) chain.splice(i, 1);
    if (box._target && box._target._popup === box) box._target._popup = null;
    setHighlight(box, false);
    box.classList.remove("popup-visible");
    setTimeout(function () { box.remove(); }, 120);
  }

  // Close every unpinned popup except `keep` and the popups it sits on.
  function trimChain(keep) {
    var stay = ancestors(keep);
    chain.slice().forEach(function (b) {
      if (stay.indexOf(b) < 0) removePopup(b);
    });
  }

  // After a short delay, keep the popups up to the innermost one the mouse is
  // over (or over the link that opened it), and close the rest.
  function scheduleHide() {
    if (hideTimer) clearTimeout(hideTimer);
    hideTimer = setTimeout(function () {
      hideTimer = null;
      var keep = null;
      for (var i = chain.length - 1; i >= 0 && !keep; i--) {
        var b = chain[i];
        if (b.matches(":hover") || (b._target && b._target.matches(":hover"))) keep = b;
      }
      if (!keep) keep = document.querySelector(".popup.pinned:hover");
      trimChain(keep);
    }, HIDE_DELAY);
  }

  function bringToFront(box) {
    box.style.zIndex = ++zTop;
  }

  function togglePin(box) {
    var i = chain.indexOf(box);
    if (box.classList.contains("pinned")) {
      box.classList.remove("pinned");
      if (i < 0) chain.push(box);
    } else {
      box.classList.add("pinned");
      if (i >= 0) chain.splice(i, 1);
    }
  }

  function startDrag(event, box) {
    if (event.button !== 0 || event.target.closest("button, a")) return;
    event.preventDefault();
    if (!box.classList.contains("pinned")) togglePin(box); // dragging pins it
    bringToFront(box);
    var startX = event.pageX;
    var startY = event.pageY;
    var originLeft = parseFloat(box.style.left) || 0;
    var originTop = parseFloat(box.style.top) || 0;
    box.classList.add("dragging");
    function move(e) {
      box.style.left = originLeft + e.pageX - startX + "px";
      box.style.top = originTop + e.pageY - startY + "px";
    }
    function up() {
      box.classList.remove("dragging");
      document.removeEventListener("mousemove", move);
      document.removeEventListener("mouseup", up);
    }
    document.addEventListener("mousemove", move);
    document.addEventListener("mouseup", up);
  }

  // title == null gives the mini title bar (buttons only), as gwern.net
  // uses for footnotes.
  function makePopup(title) {
    var box = document.createElement("div");
    box.className = "popup " + (title == null ? "mini-title-bar" : "has-title-bar");

    var bar = document.createElement("div");
    bar.className = "popframe-title-bar";
    [["close", "Close"], ["collapse", "Collapse"], ["pin", "Pin (keep open)"]].forEach(function (b) {
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "popframe-title-bar-button " + b[0] + "-button";
      btn.title = b[1];
      btn.setAttribute("aria-label", b[1]);
      btn.innerHTML = ICONS[b[0]];
      bar.appendChild(btn);
    });
    var titleEl = null;
    if (title != null) {
      var titleWrap = document.createElement("div");
      titleWrap.className = "popframe-title";
      titleEl = document.createElement("span");
      titleEl.textContent = title;
      titleWrap.appendChild(titleEl);
      bar.appendChild(titleWrap);
    }

    var scroll = document.createElement("div");
    scroll.className = "popframe-scroll-view";
    var content = document.createElement("div");
    content.className = "popframe-content-view";
    scroll.appendChild(content);
    box.appendChild(bar);
    box.appendChild(scroll);

    bar.querySelector(".close-button").addEventListener("click", function () { removePopup(box); });
    bar.querySelector(".collapse-button").addEventListener("click", function () {
      box.classList.toggle("collapsed");
    });
    bar.querySelector(".pin-button").addEventListener("click", function () { togglePin(box); });
    bar.addEventListener("mousedown", function (e) { startDrag(e, box); });
    box.addEventListener("mousedown", function () { bringToFront(box); });
    box.addEventListener("mouseleave", scheduleHide);

    return { box: box, content: content, titleEl: titleEl };
  }

  function position(box, anchorEl) {
    box.style.maxHeight = "";
    var r = anchorEl.getBoundingClientRect();
    var bw = box.offsetWidth;
    var bh = box.offsetHeight;
    var vw = document.documentElement.clientWidth;
    var vh = document.documentElement.clientHeight;
    var below = vh - r.bottom - 26;
    var above = r.top - 26;

    // Below the anchor; flip above if there isn't room below but is above.
    // A tall popup (a whole Wikipedia article) that fits neither way goes on
    // the roomier side and is shortened to fit; its content scrolls.
    if (bh > below && bh > above) {
      bh = Math.max(below, above);
      box.style.maxHeight = bh + "px";
    }
    var top;
    if (bh > below && above >= bh) {
      top = window.scrollY + r.top - bh - 10;
      box.classList.add("popup-above");
    } else {
      top = window.scrollY + r.bottom + 10;
      box.classList.remove("popup-above");
    }
    var left = window.scrollX + r.left - 24;
    if (left + bw > window.scrollX + vw - 16) left = window.scrollX + vw - bw - 16;
    if (left < window.scrollX + 8) left = window.scrollX + 8;
    box.style.top = top + "px";
    box.style.left = left + "px";
  }

  function show(target, build, highlights) {
    clearShow();
    if (target._popup && !target._popup._removed) {
      bringToFront(target._popup);
      return null;
    }
    var parentBox = target.closest(".popup");
    trimChain(parentBox);
    var p = build();
    p.box._target = target;
    p.box._parentBox = parentBox;
    p.box._highlights = highlights || [target];
    target._popup = p.box;
    setHighlight(p.box, true);
    document.body.appendChild(p.box);
    bringToFront(p.box);
    position(p.box, target);
    requestAnimationFrame(function () { p.box.classList.add("popup-visible"); });
    chain.push(p.box);
    return p;
  }

  // Shared hover wiring: show after a delay, schedule hiding on leave.
  function onHover(el, delay, open) {
    el.addEventListener("mouseenter", function () {
      clearShow();
      showTimer = setTimeout(open, delay);
    });
    el.addEventListener("mouseleave", function () {
      clearShow();
      scheduleHide();
    });
  }

  function fillContent(p, html, foreign) {
    p.content.innerHTML = html;
    bindAll(p.content, foreign);
  }

  // --- footnotes: content is already on the page, in section.footnotes ---
  function bindFootnoteRef(ref) {
    var note = document.getElementById((ref.getAttribute("href") || "").slice(1));
    if (!note) return;
    onHover(ref, SHOW_DELAY, function () {
      // the note is already visible in the margin (sidenotes.js)
      if (document.documentElement.classList.contains("sidenotes-on")) return;
      var p = show(ref, function () { return makePopup(null); }, [ref, note]);
      if (!p) return;
      var clone = note.cloneNode(true);
      clone.querySelectorAll(".footnote-back").forEach(function (el) { el.remove(); });
      p.box.classList.add("footnote-popup");
      fillContent(p, clone.innerHTML, false);
      position(p.box, ref);
    });
    ref.addEventListener("click", function () {
      clearShow();
      trimChain(ref.closest(".popup"));
    });
  }

  // --- same-site references: fetch the page, show its #fragment or abstract ---
  function fetchFragment(url, fragmentId) {
    var p = pageCache[url];
    if (!p) {
      p = fetch(url)
        .then(function (res) {
          if (!res.ok) throw new Error("fetch failed: " + res.status);
          return res.text();
        })
        .then(function (html) {
          var doc = new DOMParser().parseFromString(html, "text/html");
          // Make the fetched page's relative links absolute, so they still
          // point to the right place once shown inside this page.
          var base = new URL(url, window.location.href);
          doc.querySelectorAll("a[href]").forEach(function (a) {
            a.setAttribute("href", new URL(a.getAttribute("href"), base).href);
          });
          doc.querySelectorAll("img[src]").forEach(function (img) {
            img.setAttribute("src", new URL(img.getAttribute("src"), base).href);
          });
          return doc;
        });
      pageCache[url] = p;
    }
    return p.then(function (doc) {
      var el = null;
      if (fragmentId) el = doc.getElementById(fragmentId);
      if (!el) el = doc.querySelector(".abstract");
      if (!el) el = doc.querySelector("main.article .content p");
      var titleEl = doc.querySelector(".page-meta h1") || doc.querySelector("title");
      return {
        title: titleEl ? titleEl.textContent.replace(/\s+/g, " ").trim() : url,
        html: el ? el.innerHTML : "<p><em>No preview available.</em></p>",
      };
    });
  }

  function bindPopupRef(link) {
    var href = link.getAttribute("href");
    if (!href) return;
    var url = new URL(href, window.location.href);
    if (url.origin !== window.location.origin) return;
    var fragmentId = url.hash ? url.hash.slice(1) : null;
    var pagePath = url.pathname + url.search;

    onHover(link, 180, function () {
      var p = show(link, function () {
        var q = makePopup("Loading…");
        q.content.innerHTML = '<p class="popup-loading">Fetching reference…</p>';
        return q;
      });
      if (!p) return;
      fetchFragment(pagePath, fragmentId).then(
        function (data) {
          if (p.box._removed) return;
          p.titleEl.textContent = data.title;
          fillContent(p, data.html, true);
          var more = document.createElement("p");
          more.className = "popup-more";
          var a = document.createElement("a");
          a.href = url.href;
          a.textContent = "Read in full →";
          more.appendChild(a);
          p.content.appendChild(more);
          if (!p.box.classList.contains("pinned")) position(p.box, link);
        },
        function () {
          if (!p.box._removed) p.content.innerHTML = '<p class="popup-loading">Couldn’t load preview.</p>';
        }
      );
    });
  }

  // --- Wikipedia: the whole article, as on gwern.net ---
  // The lead (page-summary API: small, fast) shows first; the full article
  // (action=parse, which allows cross-site requests with origin=*) replaces it
  // when it arrives, cleaned of edit links, navboxes, maintenance notices and
  // the reference apparatus. Links inside it get popups of their own.
  var wikiFullCache = Object.create(null);
  var WIKI_RE = /^https?:\/\/([a-z-]+)\.(?:m\.)?(wikipedia|wiktionary)\.org\/wiki\/([^#?]+)(?:#(.*))?/;
  // Wikipedia and Wiktionary links both get popups; w.lang is the host stem ("en.wikipedia").
  function wikiSite(u) { return /wiktionary\.org/.test(u) ? "Wiktionary" : "Wikipedia"; }
  var WIKI_NS_RE = /^(File|Image|Special|Help|Wikipedia|WP|Template|Category|Portal|Talk|User|Module|MOS|Draft)(_talk)?:/i;
  var WIKI_DROP_SECTIONS = /^(references|notes|footnotes|citations|sources|bibliography|works cited|cited works|further reading|external links|notes and references|references and notes|references and further reading|general and cited sources|cited sources|general references|explanatory notes|literature|primary sources|secondary sources|notes et références|références|bibliographie|liens externes|sources et bibliographie|note|bibliografia|collegamenti esterni|einzelnachweise|literatur|weblinks|anmerkungen)$/i;
  var WIKI_STRIP = [
    "style", "link", "script", "meta", ".mw-editsection", ".navbox", ".navbox-styles", ".vertical-navbox",
    ".sidebar", ".metadata", ".ambox", ".ombox", ".tmbox", ".cmbox", ".fmbox", ".imbox", ".sistersitebox",
    ".side-box", ".noprint", ".mw-empty-elt", ".shortdescription", ".hatnote", "#coordinates",
    ".mw-references-wrap", "ol.references", ".reflist", "sup.reference", ".mw-cite-backlink", ".portalbox",
    ".authority-control", ".catlinks", ".succession-box", ".mwe-math-mathml-inline", ".mwe-math-mathml-a11y",
    "[style*='display:none']", "[style*='display: none']"
  ].join(", ");

  function wikiParts(link) {
    var m = WIKI_RE.exec(link.href);
    if (!m) return null;
    var title = decodeURIComponent(m[3]);
    if (WIKI_NS_RE.test(title)) return null;
    return { lang: m[1] + "." + m[2], title: title, hash: m[4] ? decodeURIComponent(m[4]) : "" };
  }

  function fetchWiki(lang, title) {
    var key = lang + ":" + title;
    if (!wikiCache[key]) {
      wikiCache[key] = fetch("https://" + lang + ".org/api/rest_v1/page/summary/" +
                             encodeURIComponent(title))
        .then(function (res) {
          if (!res.ok) throw new Error("fetch failed: " + res.status);
          return res.json();
        });
    }
    return wikiCache[key];
  }

  function isWikiH2(el) {
    return el.tagName === "H2" || (el.classList.contains("mw-heading2"));
  }

  function cleanWikiArticle(lang, parse, articleUrl) {
    var doc = new DOMParser().parseFromString(parse.text, "text/html");
    var root = doc.querySelector(".mw-parser-output") || doc.body;
    root.querySelectorAll(WIKI_STRIP).forEach(function (el) { el.remove(); });
    // Drop the reference and link-list sections (heading up to the next h2).
    root.querySelectorAll("h2").forEach(function (h) {
      if (!WIKI_DROP_SECTIONS.test(h.textContent.trim())) return;
      var start = h.parentElement && h.parentElement.classList.contains("mw-heading") ? h.parentElement : h;
      var el = start.nextElementSibling;
      start.remove();
      while (el && !isWikiH2(el)) { var next = el.nextElementSibling; el.remove(); el = next; }
    });
    var base = "https://" + lang + ".org";
    root.querySelectorAll("a[href]").forEach(function (a) {
      var h = a.getAttribute("href");
      if (a.classList.contains("new") || /[?&]redlink=1/.test(h)) {  // red links: plain text
        a.replaceWith.apply(a, Array.prototype.slice.call(a.childNodes));
        return;
      }
      if (h.charAt(0) === "#") {
        a.setAttribute("href", articleUrl + h);
        a.setAttribute("data-wiki-anchor", "wp-" + decodeURIComponent(h.slice(1)));
        return;
      }
      if (h.indexOf("//") === 0) h = "https:" + h;
      else if (h.charAt(0) === "/") h = base + h;
      a.setAttribute("href", h);
    });
    root.querySelectorAll("[id]").forEach(function (el) { el.id = "wp-" + el.id; });
    root.querySelectorAll("img").forEach(function (img) {
      ["src", "srcset"].forEach(function (attr) {
        var v = img.getAttribute(attr);
        if (v) img.setAttribute(attr, v.replace(/(^|[\s,])\/\//g, "$1https://"));
      });
      img.setAttribute("loading", "lazy");
    });
    root.querySelectorAll("[style]").forEach(function (el) { el.removeAttribute("style"); });
    root.querySelectorAll("[width]:not(img)").forEach(function (el) { el.removeAttribute("width"); });

    // A one-line table of contents after the lead, as gwern.net's popups have.
    var heads = root.querySelectorAll("h2");
    if (heads.length >= 3) {
      var nav = doc.createElement("nav");
      nav.className = "wiki-toc";
      var label = doc.createElement("span");
      label.className = "wiki-toc-label";
      label.textContent = "Contents";
      nav.appendChild(label);
      heads.forEach(function (h) {
        var a = doc.createElement("a");
        a.href = articleUrl + "#" + h.id.replace(/^wp-/, "");
        a.setAttribute("data-wiki-anchor", h.id);
        a.textContent = h.textContent.trim();
        nav.appendChild(a);
      });
      var first = heads[0].parentElement && heads[0].parentElement.classList.contains("mw-heading") ? heads[0].parentElement : heads[0];
      first.parentNode.insertBefore(nav, first);
    }
    return { title: (parse.title || "").replace(/_/g, " "), html: root.innerHTML };
  }

  function fetchWikiFull(lang, title) {
    var key = lang + ":" + title;
    if (!wikiFullCache[key]) {
      var url = "https://" + lang + ".org/w/api.php?action=parse&format=json&formatversion=2" +
        "&prop=text%7Cdisplaytitle&redirects=1&disableeditsection=1&disabletoc=1&origin=*&page=" +
        encodeURIComponent(title);
      // One retry after a pause if Wikipedia says "too many requests" (429).
      var get = function (tries) {
        return fetch(url).then(function (res) {
          if (res.status === 429 && tries > 0) {
            return new Promise(function (ok) { setTimeout(ok, 1500); }).then(function () { return get(tries - 1); });
          }
          if (!res.ok) throw new Error("fetch failed: " + res.status);
          return res.json();
        });
      };
      wikiFullCache[key] = get(1)
        .then(function (d) {
          if (!d.parse || !d.parse.text) throw new Error("no article");
          var articleUrl = "https://" + lang + ".org/wiki/" + encodeURIComponent(d.parse.title.replace(/ /g, "_"));
          var art = cleanWikiArticle(lang, d.parse, articleUrl);
          art.url = articleUrl;
          return art;
        });
      wikiFullCache[key].catch(function () { delete wikiFullCache[key]; });
    }
    return wikiFullCache[key];
  }

  function wikiSummaryHtml(data) {
    var html = "";
    if (data.thumbnail && data.thumbnail.source) {
      html += '<img class="wiki-thumb" alt="" src="' + data.thumbnail.source + '">';
    }
    html += data.extract_html || "<p>" + (data.extract || "") + "</p>";
    return html;
  }

  function wikiArticleHtml(art) {
    return '<div class="wiki-article">' + art.html +
      '<p class="popup-more"><a href="' + art.url + '">Read on ' + wikiSite(art.url) + ' →</a></p></div>';
  }

  // In-article links (contents, "see below") scroll the popup, not the page.
  function wireWikiAnchors(content, scroller, hash) {
    function jump(id) {
      var target = content.querySelector('[id="' + id.replace(/"/g, '\\"') + '"]');
      if (!target) return false;
      var heading = target.closest(".mw-heading") || target;
      scroller.scrollTop += heading.getBoundingClientRect().top - scroller.getBoundingClientRect().top - 6;
      return true;
    }
    content.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[data-wiki-anchor]");
      if (!a || !content.contains(a)) return;
      if (jump(a.getAttribute("data-wiki-anchor"))) e.preventDefault();
    });
    if (hash) jump("wp-" + hash.replace(/ /g, "_"));
  }

  function setWikiTitle(titleEl, text, href) {
    titleEl.textContent = "";
    var a = document.createElement("a");
    a.href = href;
    a.textContent = text + " (" + wikiSite(href) + ")";
    titleEl.appendChild(a);
  }

  function bindWikiLink(link) {
    if (link.closest(".popup-more, .popframe-title")) return;
    var w = wikiParts(link);
    if (!w) return;

    onHover(link, 180, function () {
      var p = show(link, function () {
        var q = makePopup(wikiSite(link.href));
        q.content.innerHTML = '<p class="popup-loading">Fetching ' + wikiSite(link.href) + ' article…</p>';
        q.box.classList.add("wiki-popup");
        return q;
      });
      if (!p) return;
      var scroller = p.content.parentNode;
      var full = false;
      fetchWiki(w.lang, w.title).then(function (data) {
        if (p.box._removed || full) return;
        setWikiTitle(p.titleEl, data.title || w.title.replace(/_/g, " "), link.href);
        fillContent(p, wikiSummaryHtml(data) + '<p class="popup-loading">Loading the whole article…</p>', true);
        if (!p.box.classList.contains("pinned")) position(p.box, link);
      }, function () {});
      fetchWikiFull(w.lang, w.title).then(function (art) {
        if (p.box._removed) return;
        full = true;
        setWikiTitle(p.titleEl, art.title || w.title.replace(/_/g, " "), art.url);
        fillContent(p, wikiArticleHtml(art), true);
        scroller.scrollTop = 0;
        wireWikiAnchors(p.content, scroller, w.hash);
        if (!p.box.classList.contains("pinned")) position(p.box, link);
      }, function () {
        if (p.box._removed) return;
        var loading = p.content.querySelector(".popup-loading");
        if (loading && p.content.children.length > 1) {
          loading.outerHTML = '<p class="popup-more"><a href="' + link.href + '">Read on ' + wikiSite(link.href) + ' →</a></p>';
        } else {
          p.content.innerHTML = '<p class="popup-loading">Couldn’t reach ' + wikiSite(link.href) + '. <a href="' + link.href + '">Open the article →</a></p>';
        }
      });
    });
  }

  // --- translations: span.translation follows the foreign text it renders.
  // A toggle button shows it inline; hovering the button previews it. ---
  function addTranslationToggle(tr) {
    var prev = tr.previousElementSibling;
    if (prev && prev.classList.contains("translate-toggle")) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "translate-toggle";
    btn.textContent = "English";
    btn.title = "Show a translation (this edition’s, not Lecky’s)";
    btn.setAttribute("aria-expanded", tr.classList.contains("shown") ? "true" : "false");
    tr.parentNode.insertBefore(btn, tr);
  }

  function bindTranslationPreview(btn) {
    var tr = btn.nextElementSibling;
    if (!tr || !tr.classList.contains("translation")) return;
    onHover(btn, SHOW_DELAY, function () {
      if (tr.classList.contains("shown")) return;
      var p = show(btn, function () { return makePopup("Translation (this edition)"); });
      if (!p) return;
      p.box.classList.add("translation-popup");
      fillContent(p, "<p>" + tr.innerHTML.replace(/^\s*\[|\]\s*$/g, "") + "</p>", false);
      position(p.box, btn);
    });
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest && e.target.closest(".translate-toggle");
    if (!btn) return;
    var tr = btn.nextElementSibling;
    if (!tr) return;
    var shown = tr.classList.toggle("shown");
    btn.setAttribute("aria-expanded", shown ? "true" : "false");
    clearShow();
    if (btn._popup) removePopup(btn._popup);
  });

  // --- touch screens: gwern.net-style footnote "popins" ---
  // Tapping a marker dims the page and opens the note in a box below the
  // line; its title bar links to the note in the notes section, × closes it.
  var popin = null;
  function closePopin() {
    if (!popin) return;
    popin.box.remove();
    popin.backdrop.remove();
    popin.ref.classList.remove("popin-source");
    document.removeEventListener("keydown", popin.onKey);
    popin = null;
  }
  // A gwern-style popin (touch screens): page dimmed, a box under the tapped
  // link with a title bar (linked) and ×. `html` fills the box.
  function openPopinBox(ref, titleText, titleHref, html, onTitle) {
    closePopin();
    var backdrop = document.createElement("div");
    backdrop.className = "popin-backdrop";
    backdrop.addEventListener("click", closePopin);
    var box = document.createElement("div");
    box.className = "popin";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-label", titleText);
    var bar = document.createElement("div");
    bar.className = "popin-titlebar";
    var title = document.createElement("a");
    title.className = "popin-title";
    title.href = titleHref;
    title.textContent = titleText;
    if (onTitle) title.addEventListener("click", onTitle);
    var close = document.createElement("button");
    close.className = "popin-close";
    close.type = "button";
    close.setAttribute("aria-label", "Close");
    close.textContent = "×";
    close.addEventListener("click", closePopin);
    bar.appendChild(title);
    bar.appendChild(close);
    var body = document.createElement("div");
    body.className = "popin-content";
    body.innerHTML = html;
    body.querySelectorAll(".translation").forEach(addTranslationToggle);
    body.querySelectorAll('a[href*="wikipedia.org/wiki/"], a[href*="wiktionary.org/wiki/"]').forEach(function (a) {
      if (!a.closest(".popup-more")) bindWikiPopin(a);
    });
    box.appendChild(bar);
    box.appendChild(body);
    var r = ref.getBoundingClientRect();
    box.style.top = (r.bottom + window.scrollY + 12) + "px";
    document.body.appendChild(backdrop);
    document.body.appendChild(box);
    ref.classList.add("popin-source");
    var onKey = function (e) { if (e.key === "Escape") closePopin(); };
    document.addEventListener("keydown", onKey);
    popin = { box: box, backdrop: backdrop, ref: ref, onKey: onKey, body: body, title: title };
    keepPopinOnScreen();
    return popin;
  }
  function keepPopinOnScreen() {
    if (!popin) return;
    var b = popin.box.getBoundingClientRect();
    if (b.bottom > window.innerHeight) {
      window.scrollBy({ top: Math.min(b.bottom - window.innerHeight + 16, b.top - 70), behavior: "smooth" });
    }
  }
  function openPopin(ref, note) {
    var num = ref.textContent.trim();
    var clone = note.cloneNode(true);
    clone.querySelectorAll(".footnote-back, .translate-toggle").forEach(function (el) { el.remove(); });
    openPopinBox(ref, "Footnote #" + num, "#" + note.id, clone.innerHTML, closePopin);
  }
  // Touch screens: tapping a Wikipedia link opens the article in a popin
  // (lead first, then the whole article, scrollable); a second tap on the
  // link, or the title bar, goes to Wikipedia.
  function bindWikiPopinLinks(root) {
    root.querySelectorAll('a[href*="wikipedia.org/wiki/"], a[href*="wiktionary.org/wiki/"]').forEach(function (a) {
      if (!a.closest(".popup-more")) bindWikiPopin(a);
    });
  }
  function bindWikiPopin(link) {
    var w = wikiParts(link);
    if (!w) return;
    link.addEventListener("click", function (e) {
      if (popin && popin.ref === link) return; // second tap: follow the link
      e.preventDefault();
      var pi = openPopinBox(link, w.title.replace(/_/g, " ") + " (" + wikiSite(link.href) + ")", link.href,
        '<p class="popup-loading">Fetching ' + wikiSite(link.href) + ' article…</p>');
      pi.box.classList.add("wiki-popin");
      var full = false;
      fetchWiki(w.lang, w.title).then(function (data) {
        if (popin !== pi || full) return;
        pi.body.innerHTML = wikiSummaryHtml(data) + '<p class="popup-loading">Loading the whole article…</p>';
        pi.title.textContent = (data.title || w.title.replace(/_/g, " ")) + " (" + wikiSite(link.href) + ")";
        bindWikiPopinLinks(pi.body);
        keepPopinOnScreen();
      }, function () {});
      fetchWikiFull(w.lang, w.title).then(function (art) {
        if (popin !== pi) return;
        full = true;
        pi.body.innerHTML = wikiArticleHtml(art);
        pi.title.textContent = (art.title || w.title.replace(/_/g, " ")) + " (" + wikiSite(link.href) + ")";
        pi.title.href = art.url;
        bindWikiPopinLinks(pi.body);
        pi.body.scrollTop = 0;
        wireWikiAnchors(pi.body, pi.body, w.hash);
        keepPopinOnScreen();
      }, function () {
        if (popin !== pi) return;
        var loading = pi.body.querySelector(".popup-loading");
        if (loading && pi.body.children.length > 1) {
          loading.outerHTML = '<p class="popup-more"><a href="' + link.href + '">Read on ' + wikiSite(link.href) + ' →</a></p>';
        } else {
          pi.body.innerHTML = '<p class="popup-loading">Couldn’t reach ' + wikiSite(link.href) + '. <a href="' + link.href + '">Open the article →</a></p>';
        }
      });
    });
  }
  function bindFootnotePopin(ref) {
    var note = document.getElementById((ref.getAttribute("href") || "").slice(1));
    if (!note) return;
    ref.addEventListener("click", function (e) {
      e.preventDefault();
      if (popin && popin.ref === ref) { closePopin(); return; }
      openPopin(ref, note);
    });
  }

  // Wire up everything inside `root` (the page, or a popup's content).
  // `foreign`: the content came from another page or site, so its footnote
  // markers point at notes that aren't on this page.
  function bindAll(root, foreign) {
    root.querySelectorAll(".translation").forEach(addTranslationToggle);
    if (isTouch) {
      if (!foreign) root.querySelectorAll("a.footnote-ref").forEach(bindFootnotePopin);
      root.querySelectorAll('a[href*="wikipedia.org/wiki/"], a[href*="wiktionary.org/wiki/"]').forEach(bindWikiPopin);
      return;
    }
    if (!foreign) root.querySelectorAll("a.footnote-ref").forEach(bindFootnoteRef);
    root.querySelectorAll("a.popup-ref").forEach(bindPopupRef);
    root.querySelectorAll('a[href*="wikipedia.org/wiki/"], a[href*="wiktionary.org/wiki/"]').forEach(bindWikiLink);
    root.querySelectorAll(".translate-toggle").forEach(bindTranslationPreview);
  }

  function init() {
    // Touch screens get the translation toggles but no hover popups:
    // tapping a footnote marker jumps to the note, and its ↑ jumps back.
    bindAll(document, false);
    if (isTouch) return;
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      clearShow();
      document.querySelectorAll(".popup").forEach(removePopup);
    });
    document.addEventListener("scroll", function () {
      clearShow();
      trimChain(null);
    }, { passive: true });
  }

  // Let other scripts wire up content they add later (e.g. the home page's
  // random curiosities).
  window.leckyBindPopups = function (root) { bindAll(root, false); };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();

// --- margin table of contents: built from <h2> headings, when there are
// enough of them to be worth a ToC. No-op on pages with fewer than 2. ---
(function () {
  "use strict";

  function slugify(text) {
    return text
      .toLowerCase()
      .trim()
      .replace(/[^a-z0-9\s-]/g, "")
      .replace(/\s+/g, "-");
  }

  function buildToc() {
    var content = document.querySelector("main.article .content");
    if (!content) return;
    var headings = Array.prototype.slice.call(content.querySelectorAll("h2"));
    if (headings.length < 2) return;

    var usedIds = {};
    var items = headings.map(function (h) {
      if (!h.id) {
        var base = slugify(h.textContent) || "section";
        var id = base;
        var n = 2;
        while (usedIds[id] || document.getElementById(id)) {
          id = base + "-" + n++;
        }
        h.id = id;
      }
      usedIds[h.id] = true;
      return h;
    });

    var toc = document.createElement("nav");
    toc.className = "margin-toc";
    toc.setAttribute("aria-label", "Table of contents");
    var label = document.createElement("p");
    label.className = "margin-toc-label";
    label.textContent = "Contents";
    toc.appendChild(label);
    var ol = document.createElement("ol");
    items.forEach(function (h) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = "#" + h.id;
      a.textContent = h.textContent;
      li.appendChild(a);
      ol.appendChild(li);
    });
    toc.appendChild(ol);

    // Long pages also get a collapsible copy in the text column, for screens
    // too narrow to show the margin one (CSS hides whichever doesn't apply).
    if (headings.length >= 5) {
      var details = document.createElement("details");
      details.className = "inline-toc";
      var summary = document.createElement("summary");
      summary.textContent = "Contents";
      details.appendChild(summary);
      details.appendChild(ol.cloneNode(true));
      content.insertBefore(details, content.firstChild);
    }

    content.insertBefore(toc, content.firstChild);
  }

  // Long pages now get a gwern-style nav#TOC from build.py; this margin TOC is
  // only for shorter pages without one.
  if (document.getElementById("TOC")) return;
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", buildToc);
  } else {
    buildToc();
  }
})();

// --- theme toggle (persisted) ---
(function () {
  "use strict";
  var KEY = "lecky-theme";
  function apply(theme) {
    if (theme === "dark" || theme === "light") {
      document.documentElement.setAttribute("data-theme", theme);
    } else {
      document.documentElement.removeAttribute("data-theme");
    }
  }
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  apply(saved);

  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("theme-toggle");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var current = document.documentElement.getAttribute("data-theme");
      var prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
      var effectiveCurrent = current || (prefersDark ? "dark" : "light");
      var next = effectiveCurrent === "dark" ? "light" : "dark";
      apply(next);
      try { localStorage.setItem(KEY, next); } catch (e) {}
    });
  });
})();
