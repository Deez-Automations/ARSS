(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("data").textContent);
  var main = document.getElementById("main");
  var TITLES = {};
  D.nav.forEach(function (g) { g[1].forEach(function (i) { TITLES[i[0]] = i[1]; }); });
  var REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ================================================================ helpers */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function arr(x) { return x == null ? [] : (Array.isArray(x) ? x : [x]); }
  function slug(s) { return s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, ""); }
  var BOARD = {};
  D.board.forEach(function (b) { BOARD[b.wp] = b; });
  function shortStatus(s) { return s.replace(/\s*\(.*\)$/, ""); }
  function statusNote(s) { var m = s.match(/\((.*)\)$/); return m ? m[1] : ""; }
  function boardState(b) { return b.kind === "progress" ? "In progress" : b.kind === "done" ? "Done" : "Open"; }
  function statusHTML(kind, text) { return '<span class="status"><span class="dot ' + kind + '"></span>' + esc(text) + "</span>"; }
  function wpChip(code) {
    if (BOARD[code]) return '<button type="button" class="wp" data-pop="wp-' + code + '" title="' + esc(BOARD[code].title) + '">WP' + code + "</button>";
    if (/^M\d$/.test(code)) return '<a class="wp" href="#/roadmap/' + code.toLowerCase() + '">' + code + "</a>";
    return '<span class="wp static">' + esc(code) + "</span>";
  }
  function chev() { return '<svg class="chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>'; }
  function ext() { return '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'; }
  function head(title, lead) {
    return '<header class="page-head"><h1>' + esc(title) + "</h1>" + (lead ? '<p class="lead">' + esc(lead) + "</p>" : "") + "</header>";
  }
  function blockHead(title, aside) {
    return '<div class="block-head"><h2>' + esc(title) + "</h2>" + (aside ? '<span class="aside">' + aside + "</span>" : "") + "</div>";
  }
  function rowBtn(id, inner, extra) { return '<button type="button" class="rowbtn' + (extra || "") + '" data-pop="' + id + '">' + inner + chev() + "</button>"; }
  function seg(name, opts, cur, label) {
    return '<div class="seg" role="group" aria-label="' + esc(label) + '">' + opts.map(function (o) {
      return '<button type="button" data-' + name + '="' + o[0] + '" aria-pressed="' + (o[0] === cur) + '">' + esc(o[1]) + "</button>";
    }).join("") + "</div>";
  }
  function searchBox(id, placeholder, value) {
    return '<label class="search"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="' + id + '" type="search" placeholder="' + placeholder + '" value="' + esc(value) + '" autocomplete="off" aria-label="' + placeholder + '"></label>';
  }

  /* ================================================================ references and citations */
  var SHORT = { semperis: "Semperis (2025)", splunkfree: "Splunk documentation" };
  D.literature.papers.forEach(function (p) { SHORT[p.key] = p.short; });
  var REF_NOTE = {
    lazaro: "We have read only the publisher's preview of this paper, so there is no page image yet.",
    shah20tpds: "We have requested the full text and have not read it yet, so there is no page image.",
    sutton: "A textbook, cited for the general idea rather than a single passage.",
    firouzi: "The paper that describes the dataset; cited for the dataset itself.",
    splunkfree: "Splunk's own documentation page: Splunk Free allows 500 MB a day, does not expire, and has no alerting and no authentication."
  };
  function refLink(key, label) {
    var r = D.refs[key];
    if (!r || !r.link) return "";
    var text = label || (r.doi ? "doi.org/" + r.doi : r.link.replace(/^https?:\/\/(www\.)?/, "").split("/")[0]);
    return '<a class="doi" href="' + esc(r.link) + '" target="_blank" rel="noopener">' + esc(text) + ext() + "</a>";
  }
  var CMAP = {}, CLIST = [];
  function cite(keys) {
    keys = arr(keys).filter(Boolean);
    if (!keys.length) return "";
    return keys.map(function (k) {
      if (!CMAP[k]) { CLIST.push(k); CMAP[k] = CLIST.length; }
      return '<button type="button" class="cite" data-ck="' + esc(k) + '" aria-label="Reference ' + CMAP[k] + '">' + CMAP[k] + "</button>";
    }).join("");
  }
  function refOf(k) { return k.indexOf("ref:") === 0 ? k.slice(4) : (D.cites[k] || {}).ref; }
  function refsBlock() {
    if (!CLIST.length) return "";
    return '<section class="block refs-block"><h2 class="h-small">References on this page</h2><ol>' + CLIST.map(function (k) {
      var rk = refOf(k), r = D.refs[rk] || {}, c = D.cites[k];
      return "<li><button type=\"button\" class=\"linkbtn\" data-ck=\"" + esc(k) + "\">" + esc(SHORT[rk] || rk) + (c && c.page ? ", p. " + c.page : "") + "</button> " +
        '<span class="apa">' + esc(r.apa || "") + "</span> " + refLink(rk) + "</li>";
    }).join("") + "</ol></section>";
  }
  function citeContent(k) {
    var rk = refOf(k), r = D.refs[rk];
    if (!r) return null;
    var c = D.cites[k];
    var foot = '<div class="cite-foot"><p class="apa">' + esc(r.apa) + "</p>" + (r.link ? '<a class="btn primary small" href="' + esc(r.link) + '" target="_blank" rel="noopener">' + (r.doi ? "Open DOI " + esc(r.doi) : "Open the source page") + " " + ext() + "</a>" : "") + "</div>";
    if (!c) {
      return { kicker: "Reference", title: SHORT[rk] || rk, html: '<p class="muted2" style="margin-top:0">' + esc(REF_NOTE[rk] || "") + "</p>" + foot };
    }
    var where = c.page ? "Page " + c.page : "Web page, captured " + (c.captured || "");
    var html = '<div class="viewer-bar"><span class="muted small">' + esc(where) + ' · highlighted in yellow</span><div class="seg" role="group" aria-label="Zoom">' +
      '<button type="button" data-zoom="1" aria-pressed="true">Fit</button><button type="button" data-zoom="1.5" aria-pressed="false">150%</button><button type="button" data-zoom="2" aria-pressed="false">200%</button></div>' +
      '<a class="linkbtn small" href="cite/' + esc(c.img) + '" target="_blank" rel="noopener">Full image ' + ext() + "</a></div>" +
      '<div class="viewer" id="viewer" data-top="' + (c.top || 0) + '"><img src="cite/' + esc(c.img) + '" alt="' + esc(where + " of " + (SHORT[rk] || rk) + ", with the cited passage highlighted") + '" width="' + (c.w || "") + '" height="' + (c.h || "") + '"></div>' +
      '<div class="quoted"><h4>The highlighted text</h4>' + c.quotes.map(function (q) { return "<q>" + esc(q) + "</q>"; }).join("") + "</div>" +
      (c.note ? '<p class="note">' + esc(c.note) + "</p>" : "") + foot;
    return { kicker: "Reference · " + esc(SHORT[rk] || rk), title: (SHORT[rk] || rk) + (c.page ? ", page " + c.page : ""), html: html, wide: true };
  }
  function scrollViewer() {
    var v = document.getElementById("viewer");
    if (!v) return;
    var img = v.querySelector("img");
    var go = function () { v.scrollTop = Math.max(0, parseFloat(v.dataset.top) * img.clientHeight - 80); };
    if (img.complete) go(); else img.addEventListener("load", go, { once: true });
  }
  function zoom(f) {
    var v = document.getElementById("viewer");
    if (!v) return;
    var img = v.querySelector("img"), rel = (v.scrollTop + v.clientHeight / 2) / Math.max(1, img.clientHeight);
    img.style.width = f * 100 + "%";
    [].forEach.call(document.querySelectorAll("[data-zoom]"), function (b) { b.setAttribute("aria-pressed", String(b.dataset.zoom === String(f))); });
    v.scrollTop = rel * img.clientHeight - v.clientHeight / 2;
    v.scrollLeft = (img.clientWidth - v.clientWidth) / 2;
  }

  /* ================================================================ routing state */
  var current = null;
  function routeParts() {
    var parts = (location.hash || "#/start").replace(/^#\/?/, "").split("/");
    var page = TITLES[parts[0]] ? parts[0] : "start";
    var sub = parts.slice(1).join("/");
    try { sub = decodeURIComponent(sub); } catch (e) { /* keep raw */ }
    return { page: page, sub: sub, item: /^[a-z]+-/.test(sub) ? sub : null };
  }

  /* ================================================================ pop-out */
  var pop = document.getElementById("pop"), card = document.getElementById("pop-card"), scrim = document.getElementById("scrim");
  var popOpen = false, lastFocus = null, popTimer = null;
  function openPop(o, originEl) {
    clearTimeout(popTimer);
    if (!popOpen) lastFocus = originEl || document.activeElement;
    document.getElementById("pop-kicker").innerHTML = o.kicker || "";
    document.getElementById("pop-title").textContent = o.title;
    var body = document.getElementById("pop-body");
    body.innerHTML = o.html;
    body.scrollTop = 0;
    card.classList.toggle("wide", !!o.wide);
    pop.hidden = false; scrim.hidden = false;
    card.classList.remove("out"); scrim.classList.remove("out");
    document.documentElement.classList.add("locked");
    popOpen = true;
    if (!REDUCED) {
      var cr = card.getBoundingClientRect(), ox = cr.width / 2, oy = 0;
      if (originEl && originEl.getBoundingClientRect && document.body.contains(originEl)) {
        var r = originEl.getBoundingClientRect();
        ox = Math.max(0, Math.min(cr.width, r.left + r.width / 2 - cr.left));
        oy = Math.max(0, Math.min(cr.height, r.top + r.height / 2 - cr.top));
      }
      card.style.transformOrigin = ox + "px " + oy + "px";
      card.classList.add("from"); void card.offsetWidth; card.classList.remove("from");
    }
    scrollViewer();
    document.getElementById("pop-close").focus({ preventScroll: true });
  }
  function closePop(fromRoute) {
    if (!popOpen) return;
    popOpen = false;
    document.documentElement.classList.remove("locked");
    var finish = function () { pop.hidden = true; scrim.hidden = true; card.classList.remove("out"); scrim.classList.remove("out"); };
    if (REDUCED) finish(); else { card.classList.add("out"); scrim.classList.add("out"); popTimer = setTimeout(finish, 170); }
    if (!fromRoute && routeParts().item) history.replaceState(null, "", "#/" + current);
    if (lastFocus && document.body.contains(lastFocus)) lastFocus.focus({ preventScroll: true });
  }

  /* glossary tip, anchored to the term */
  var tip = document.getElementById("tip"), tipFor = null, GLOSS = {};
  D.glossary.forEach(function (g) { GLOSS[g[0].toLowerCase()] = g; GLOSS[slug(g[0])] = g; });
  function showTip(el) {
    var g = GLOSS[el.dataset.term];
    if (!g) return;
    if (tipFor === el) { hideTip(); return; }
    tipFor = el;
    tip.innerHTML = "<b>" + esc(g[0]) + "</b><p>" + esc(g[1]) + '.</p><a href="#/glossary">All terms</a>';
    tip.hidden = false;
    var r = el.getBoundingClientRect(), w = Math.min(320, window.innerWidth - 24);
    tip.style.width = w + "px";
    tip.style.left = Math.max(12, Math.min(window.innerWidth - w - 12, r.left + r.width / 2 - w / 2)) + window.scrollX + "px";
    tip.style.top = r.bottom + window.scrollY + 8 + "px";
    tip.classList.remove("show"); void tip.offsetWidth; tip.classList.add("show");
  }
  function hideTip() { tip.hidden = true; tipFor = null; }
  var AUTO_TERMS = ["SOC", "SIEM", "false positive", "severity rules", "backlog", "contextual bandit", "sequential RL", "reinforcement learning", "IDoS", "calibration", "ablation", "leakage", "simulator"];
  var TERM_RES = AUTO_TERMS.map(function (t) {
    return { key: t.toLowerCase(), re: new RegExp("(^|[^\\w-])(" + t.replace(/-/g, "\\-").replace(/ /g, "\\s") + "s?)(?![\\w-])", t !== t.toUpperCase() ? "i" : "") };
  });
  function glossify(root) {
    var used = {};
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentElement;
        if (!p || p.closest("button, a, h1, h2, h3, h4, code, q, label, select, .refs-block, .nogl, .lv, .tag, .wp")) return NodeFilter.FILTER_REJECT;
        var disp = getComputedStyle(p).display;
        if (disp.indexOf("flex") >= 0 || disp.indexOf("grid") >= 0) return NodeFilter.FILTER_REJECT;
        return n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP;
      }
    });
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (node) {
      for (var i = 0; i < TERM_RES.length; i++) {
        var t = TERM_RES[i];
        if (used[t.key] || !GLOSS[t.key]) continue;
        var m = t.re.exec(node.nodeValue);
        if (!m) continue;
        used[t.key] = true;
        var after = node.splitText(m.index + m[1].length);
        after.nodeValue = after.nodeValue.slice(m[2].length);
        var b = document.createElement("button");
        b.type = "button"; b.className = "term"; b.dataset.term = t.key; b.textContent = m[2];
        b.setAttribute("aria-label", m[2] + ", show meaning");
        node.parentNode.insertBefore(b, after);
        node = after; i = -1;
      }
    });
  }

  /* ================================================================ pop-out content by id */
  function factById(n) {
    var hit = null;
    D.facts.forEach(function (s) { s.subs.forEach(function (sub) { sub.entries.forEach(function (e) { if (e.n === n) hit = { e: e, sub: sub, sec: s }; }); }); });
    return hit;
  }
  function paperByKey(k) { return D.literature.papers.filter(function (p) { return p.key === k; })[0]; }
  function citesOfRef(rk) {
    return Object.keys(D.cites).filter(function (k) { return D.cites[k].ref === rk; })
      .sort(function (a, b) { return (D.cites[a].page || 0) - (D.cites[b].page || 0); })
      .filter(function (k, i, all) { return i === 0 || D.cites[k].img !== D.cites[all[i - 1]].img; });
  }
  function itemContent(id) {
    var dash = id.indexOf("-"), type = id.slice(0, dash), key = id.slice(dash + 1), x;
    if (type === "att") {
      x = D.overview.attention.filter(function (a) { return a.id === key; })[0];
      if (!x) return null;
      return { kicker: '<span class="tag">' + esc(x.kind) + "</span>", title: x.title,
        html: "<p>" + esc(x.t) + '</p><div class="fixbox"><h4>What fixes it</h4><p>' + esc(x.fix) + '.</p></div><dl class="io"><dt>Where</dt><dd>' + esc(x.where) + "</dd></dl>" };
    }
    if (type === "dec") {
      x = D.overview.decisions.filter(function (a) { return a.id === key; })[0];
      if (!x) return null;
      return { kicker: /^Proposed/.test(x.note) ? "Proposed, awaiting sign-off" : "Decision waiting", title: x.t, html: "<p>" + esc(x.note) + '.</p><p class="inline-wp">' + wpChip(x.wp) + "<span>" + esc(BOARD[x.wp] ? BOARD[x.wp].title : "Milestone " + x.wp) + "</span></p>" };
    }
    if (type === "wp") return wpContent(key);
    if (type === "stage") {
      x = D.how.stages[+key - 1];
      if (!x) return null;
      return { kicker: "Step " + x.n + " of 5 · " + statusHTML(x.built ? "done" : "todo", x.built ? "Built" : "Not built"), title: x.name,
        html: "<p>" + esc(x.does) + '</p><dl class="io"><dt>Takes in</dt><dd>' + esc(x.in) + "</dd><dt>Gives out</dt><dd>" + esc(x.out) + "</dd><dt>Status</dt><dd>" + esc(x.status) + "</dd></dl>" +
          '<h4>Still to work out</h4><ul class="qlist">' + x.open.map(function (o) { return "<li>" + wpChip(o[0]) + "<span>" + esc(o[1]) + "</span></li>"; }).join("") + "</ul>" +
          (x.why ? "<h4>Why these rules stay fixed</h4><p>" + esc(x.why) + " " + popCite(x.why_cite) + "</p>" : "") };
    }
    if (type === "paper") {
      x = paperByKey(key);
      if (!x) return null;
      var r = D.refs[key] || {}, cs = citesOfRef(key);
      return { kicker: levelChip(x.level), title: x.short,
        html: "<p>" + esc(x.role) + '.</p><h4>Used in</h4><p class="chips">' + x.wps.map(function (w) { return BOARD[w] ? wpChip(w) : '<span class="wp static">' + (w === "Rules" ? "Severity rules" : esc(w)) + "</span>"; }).join("") + "</p>" +
          (cs.length ? "<h4>Passages we cite</h4><p class=\"chips\">" + cs.map(function (k) { return '<button type="button" class="wp" data-ck="' + k + '">p. ' + (D.cites[k].page || "web") + "</button>"; }).join("") + "</p>" : "") +
          '<div class="cite-foot"><p class="apa">' + esc(r.apa || "") + "</p>" + (r.link ? '<a class="btn primary small" href="' + esc(r.link) + '" target="_blank" rel="noopener">' + (r.doi ? "Open DOI " + esc(r.doi) : "Open the source page") + " " + ext() + "</a>" : "") + "</div>" };
    }
    if (type === "fact") {
      x = factById(key);
      if (!x) return null;
      var lvl = x.e.level || x.sub.level, flag = D.factsPage.flags[x.e.n];
      return { kicker: '<span class="mono">' + esc(x.e.n) + "</span> · " + esc(x.sec.title), title: "Fact " + x.e.n,
        html: (flag ? '<div class="flagbox"><b>Needs correcting.</b> ' + esc(flag) + "</div>" : "") + '<div class="md">' + x.e.html + "</div>" +
          (lvl ? "<h4>How strongly it was checked</h4><p>" + factChip(lvl) + (x.sub.tag ? ' <span class="muted small">' + esc(x.sub.tag) + "</span>" : "") + "</p>" : "") };
    }
    if (type === "risk") {
      x = D.risks.items.filter(function (r) { return r.id === key; })[0];
      if (!x) return null;
      return { kicker: statusHTML(x.status === "Not started" ? "todo" : "progress", x.status), title: x.q,
        html: "<h4>The worry</h4><p>" + esc(x.worry) + (x.cite ? " " + popCite(x.cite) : "") + '</p><div class="fixbox"><h4>Our plan</h4><p>' + esc(x.plan) + '</p></div><h4>Who keeps an eye on it</h4><p class="chips">' + wpChip(x.wp) + "</p>" };
    }
    if (type === "th") {
      x = D.threads.filter(function (t) { return t.id === key; })[0];
      if (!x) return null;
      return { kicker: "Design discussion · " + esc(x.group), title: x.title,
        html: (x.q ? '<blockquote class="ask"><span>The team asked</span>' + esc(x.q) + "</blockquote>" : "") + '<div class="md">' + x.html + "</div>" };
    }
    if (type === "rec") {
      x = D.recent.filter(function (t) { return t.id === key; })[0];
      if (!x) return null;
      return { kicker: esc(x.date), title: x.title, html: '<div class="md">' + x.html + "</div>" };
    }
    if (type === "term") {
      x = GLOSS[key];
      if (!x) return null;
      return { kicker: "Glossary", title: x[0], html: "<p>" + esc(x[1]) + "." + (x[2] ? " " + popCite(x[2]) : "") + "</p>" };
    }
    return null;
  }
  /* citations inside pop-outs open the reference viewer in place */
  function popCite(k) {
    if (!k) return "";
    return arr(k).map(function (c) { var rk = refOf(c); return '<button type="button" class="cite word" data-ck="' + esc(c) + '">' + esc(SHORT[rk] || rk) + "</button>"; }).join(" ");
  }
  function wpContent(code) {
    var b = BOARD[code], c = D.cards[code];
    if (!b) return null;
    var body = '<div class="meta">' + statusHTML(b.kind, boardState(b)) + (statusNote(b.status) ? '<span class="muted small">' + esc(statusNote(b.status)) + "</span>" : "") +
      "<span>Taken by: <b>" + esc(b.taken || "nobody yet") + "</b></span></div>";
    if (c) {
      var f = c.fields;
      if (f.status) body += "<h4>Status</h4><p>" + f.status + "</p>";
      if (f.why) body += "<h4>Why</h4><p>" + f.why + "</p>";
      body += '<div class="md">' + c.body + "</div>";
      if (f.deliverable) body += "<h4>Deliverable</h4>" + (f.deliverable.indexOf("<") === 0 ? f.deliverable : "<p>" + f.deliverable + "</p>");
      if (f.done_when) body += "<h4>Done when</h4><p>" + f.done_when + "</p>";
      if (f.effort) body += "<h4>Effort</h4><p>" + f.effort + "</p>";
    } else {
      body += '<h4>Papers to retrieve</h4><div class="tblwrap"><table class="table"><thead><tr><th>Paper</th><th>Needed for</th></tr></thead><tbody>' +
        D.papers.map(function (p) {
          return "<tr><td>" + statusHTML(p.got ? "done" : "todo", p.got ? "In hand" : "Not yet") + '<div style="margin-top:4px">' + p.paper + '</div><div class="small muted">' + esc(p.where) + "</div></td><td>" + p["for"] + "</td></tr>";
        }).join("") + "</tbody></table></div>";
    }
    body += "<h4>Output file</h4><p>" + b.deliverable + "</p>";
    return { kicker: "Work package · " + esc(/exploratory/i.test(b.milestone) ? "exploration, outside core scope" : b.milestone), title: "WP" + code + " · " + b.title, html: body };
  }
  var LV = D.literature.levels;
  function levelChip(level) { return level ? '<span class="lv lv-' + level + '">' + esc(LV[level] || level) + "</span>" : ""; }
  var FLV = { full: "Read in full", abstract: "Abstract only", snippet: "Snippet only", partial: "Partly verified", chain: "Cited, not read" };
  function factChip(level) { return level ? '<span class="lv lv-' + (level === "full" ? "full" : level === "partial" ? "preview" : "abstract") + '">' + FLV[level] + "</span>" : ""; }

  /* ================================================================ start here (the abstract) */
  function pageStart() {
    var S = D.start;
    var h = head("Start here", S.lead);
    h += '<article class="abstract">' + S.sections.map(function (sec, i) {
      return '<section class="abs-sec"><span class="abs-n">' + (i + 1) + "</span><div><h2>" + esc(sec.h) + "</h2>" + sec.p.map(function (para) {
        var out = "";
        para.forEach(function (part) { out += D.cites[part] || part.indexOf && part.indexOf("ref:") === 0 && D.refs[part.slice(4)] ? cite(part) : esc(part); });
        return "<p>" + out + "</p>";
      }).join("") + "</div></section>";
    }).join("") + '<details class="rqbox"><summary>The research question, in full</summary><p>' + esc(S.rq) + "</p></details></article>";
    if (S.story) h += '<section class="block">' + blockHead("How we got here", "Each step leads to the next") + '<ol class="story">' + S.story.map(function (st, i) {
      return '<li><a class="story-step" href="#/' + st.go + '"><span class="story-n">' + (i + 1) + '</span><span class="story-t"><b>' + esc(st.h) + "</b><span>" + esc(st.t) + "</span></span>" + chev() + "</a></li>";
    }).join("") + "</ol></section>";
    h += '<section class="block">' + blockHead("Where would you like to go next?") + '<div class="nextgrid">' + S.next.map(function (n) {
      return '<a class="nextcard" href="#/' + n[0] + '"><span class="nt">' + esc(n[1]) + '</span><span class="nd">' + esc(n[2]) + "</span>" + chev() + "</a>";
    }).join("") + "</div></section>";
    return h;
  }

  /* ================================================================ progress dashboard */
  function pageOverview() {
    var O = D.overview, m1 = D.milestones.filter(function (m) { return m.code === "M1"; })[0];
    var cur = D.milestones.filter(function (m) { return /^current/i.test(m.status); })[0] || m1;
    var counts = { progress: 0, todo: 0, done: 0, hold: 0 };
    D.board.forEach(function (b) { counts[b.kind]++; });
    var total = D.board.length;
    var lv = { full: 0, inhand: 0, other: 0 };
    D.literature.papers.forEach(function (p) { if (p.level === "full") lv.full++; else if (p.level === "inhand") lv.inhand++; else lv.other++; });
    var np = D.literature.papers.length;
    function bar(parts) {
      return '<div class="sbar">' + parts.map(function (p) { return p[1] ? '<i class="' + p[0] + '" style="flex:' + p[1] + '" title="' + esc(p[2] + ": " + p[1]) + '"></i>' : ""; }).join("") + "</div>";
    }
    var h = head("Progress dashboard", O.lead);
    h += '<div class="tiles">' +
      '<section class="tile"><span class="tk">Current milestone</span><span class="tv">' + esc(cur.code) + ' <small>of 9</small></span><span class="ts">' + esc(cur.name) + "</span>" +
      '<div class="mini">' + D.milestones.map(function (m) { return '<i class="' + (/^current/i.test(m.status) ? "cur" : "") + '" title="' + esc(m.code + " " + m.name) + '"></i>'; }).join("") + "</div></section>" +
      '<section class="tile"><span class="tk">Work packages in M1</span><span class="tv">' + counts.progress + " <small>in progress</small></span>" +
      bar([["done", counts.done, "Done"], ["progress", counts.progress, "In progress"], ["todo", counts.todo, "Open"]]) +
      '<span class="legend"><span><i class="done"></i>' + counts.done + ' done</span><span><i class="progress"></i>' + counts.progress + ' in progress</span><span><i class="todo"></i>' + counts.todo + " open</span></span></section>" +
      '<section class="tile"><span class="tk">Papers</span><span class="tv">' + lv.full + " <small>of " + np + " read in full</small></span>" +
      bar([["done", lv.full, "Read in full"], ["progress", lv.inhand, "In hand"], ["todo", lv.other, "Other"]]) +
      '<span class="legend"><span><i class="done"></i>' + lv.full + ' read</span><span><i class="progress"></i>' + lv.inhand + ' in hand</span><span><i class="todo"></i>' + lv.other + " other</span></span></section>" +
      '<section class="tile alert"><span class="tk">Open items</span><span class="tv">' + O.attention.length + " <small>need attention</small></span>" +
      '<span class="ts">' + O.decisions.length + ' decisions are waiting</span><a class="linkbtn small" href="#/overview" data-jump="todo">See them below</a></section></div>';

    var working = D.board.filter(function (b) { return b.kind === "progress"; });
    h += '<div class="grid g-11 block"><section class="card"><h3>Working on now</h3>' + (working.length ? '<div class="rows">' + working.map(function (b) {
      return rowBtn("wp-" + b.wp, '<span class="wp static">WP' + b.wp + '</span><span class="rt"><b>' + esc(b.title) + "</b><span>" + esc(statusNote(b.status) || "In progress") + '</span></span><span class="who">' + esc(b.taken || "Nobody yet") + "</span>");
    }).join("") + "</div>" : '<p class="muted">Nothing is marked in progress.</p>') + '<p class="note"><a href="#/roadmap">Book or update a work package</a></p></section>' +
      '<section class="card"><h3>What closes M1</h3><ul class="crit compact">' + m1.exit.split(";").map(function (c) {
        c = c.trim(); var wp = O.m1_map[c], b = BOARD[wp];
        return '<li><span class="dot ' + b.kind + '"></span><span class="what">' + esc(cap(c)) + "</span>" + wpChip(wp) + "</li>";
      }).join("") + "</ul></section></div>";

    h += '<section class="block">' + blockHead("Progress so far", "Latest first") + '<div class="card"><ol class="timeline" id="timeline">' + D.progress.map(function (p, i) {
      return '<li class="' + (i >= 6 ? "more" : "") + '"><span class="td">' + esc(fmtDate(p.date)) + '</span><span class="tt">' + esc(p.text) + "</span></li>";
    }).join("") + "</ol>" + (D.progress.length > 6 ? '<button type="button" class="linkbtn small" data-more="timeline">Show older progress</button>' : "") + "</div></section>";

    h += '<div class="grid g-11 block" id="todo"><section class="card"><h3>Needs attention <span class="count">' + O.attention.length + '</span></h3><div class="rows">' +
      (O.attention.length ? O.attention.map(function (a) { return rowBtn("att-" + a.id, '<span class="tag">' + esc(a.kind) + '</span><span class="rt">' + esc(a.title) + "</span>"); }).join("") : '<p class="muted">Nothing needs attention right now.</p>') +
      '</div></section><section class="card"><h3>Decisions waiting <span class="count">' + O.decisions.length + '</span></h3><div class="rows">' +
      O.decisions.map(function (d) { return rowBtn("dec-" + d.id, '<span class="wp static">' + (BOARD[d.wp] ? "WP" + d.wp : esc(d.wp)) + '</span><span class="rt">' + esc(d.t) + "</span>"); }).join("") +
      "</div></section></div>";
    return h;
  }
  function fmtDate(iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
    if (!m) return iso || "";
    return +m[3] + " " + ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][+m[2] - 1];
  }

  /* ================================================================ problem */
  function pageProblem() {
    var P = D.problem;
    var h = head("The problem", P.lead);
    h += '<div class="statgrid">' + P.stats.map(function (s) {
      return '<section class="card bigstat"><div class="fig">' + esc(s.fig) + "</div><p>" + esc(s.t) + cite(s.cite) + '</p><p class="who">' + esc(s.who) + "</p></section>";
    }).join("") + "</div>";
    h += '<section class="block">' + blockHead("Two parts to the problem") + '<div class="grid g-11">' + P.parts.map(function (p, i) {
      return '<section class="card part"><span class="pn">' + (i + 1) + "</span><h3>" + esc(p.h) + "</h3><p>" + esc(p.t) + "</p></section>";
    }).join("") + '</div><p class="callout">' + esc(P.callout) + "</p></section>";
    var pl = P.platforms;
    h += '<section class="block">' + blockHead("What today's tools do") + '<div class="card"><div class="bigstat inline"><div class="fig">' + esc(pl.fig) + "</div><div><p>" + esc(pl.t) + '</p><p class="who">' + esc(pl.who) + "</p></div></div>" +
      '<div class="grid g-11 examples">' + pl.examples.map(function (e) {
        return '<div class="example"><h4>' + esc(e.h) + "</h4><p>" + esc(e.t) + cite(e.cite) + "</p></div>";
      }).join("") + "</div></div></section>";
    return h;
  }

  /* ================================================================ how ARSS works */
  var SHIFT = {
    calm: { label: "Calm day shift", v: { demand: 12, capacity: 18, backlog: 2, online: 3, util: 35, trend: "Steady" } },
    night: { label: "Understaffed night", v: { demand: 30, capacity: 6, backlog: 5, online: 1, util: 95, trend: "Rising" } }
  };
  var ALERT = {
    fp: { label: "False positive", est: [["Class", "False positive"], ["Risk score", "0.08"], ["Confidence", "0.90"]] },
    low: { label: "Low", est: [["Class", "Low severity"], ["Risk score", "0.30"], ["Confidence", "0.84"]] },
    med: { label: "Medium", est: [["Class", "Medium severity"], ["Risk score", "0.55"], ["Confidence", "0.81"]] },
    high: { label: "High", est: [["Class", "High severity"], ["Risk score", "0.93"], ["Confidence", "0.88"]] }
  };
  var W = null;
  function newWalk(alert, shift, state) { return { alert: alert, shift: shift, step: 1, action: null, state: state || JSON.parse(JSON.stringify(SHIFT[shift].v)), changed: {}, n: 1 }; }
  function ruled() { return W.alert !== "med"; }
  function pageHow() {
    var H = D.how;
    W = newWalk("med", "night");
    var h = head("How ARSS works", H.lead);
    h += '<section class="card infobox"><h3>What reaches ARSS</h3><p>' + esc(H.filter_note) + '</p><div class="classes">' + H.classes.map(function (c) {
      return '<div class="cls ' + c.tone + '"><span class="cn">' + esc(c.name) + '</span><span class="cw">' + esc(c.what) + '</span><span class="cd">' + esc(c.does) + "</span></div>";
    }).join("") + "</div></section>";
    h += '<section class="block">' + blockHead("Try it: send one alert through") + '<section class="card walk nogl" id="walk"></section>' +
      '<p class="illus">The numbers in this walkthrough are made up to show how it works; they are not measurements. Real values will come from the simulator.</p></section>';
    h += '<section class="block">' + blockHead("The five steps", "Select a step for its details") + '<div class="card rows stages">' +
      H.stages.map(function (s) {
        return rowBtn("stage-" + s.n, '<span class="sn">' + s.n + '</span><span class="rt"><b>' + esc(s.name) + "</b><span>" + esc(s.does) + "</span></span>" +
          statusHTML(s.built ? "done" : "todo", s.built ? "Built" : "Not built"));
      }).join("") + "</div></section>";
    h += '<section class="block">' + blockHead("What ARSS does and doesn't do") + '<div class="grid g-11"><div class="card"><h3>Does</h3><ul class="ticks">' +
      H.scope_in.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + '</ul></div><div class="card"><h3>Doesn\'t</h3><ul class="ticks no">' +
      H.scope_out.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + '</ul></div></div><p class="note">Our results will describe how ARSS behaves in a simulation, not how it performs in a live SOC.</p></section>';
    return h;
  }
  function loadLevel(s) {
    if (s.util >= 85 || s.demand > s.capacity * 2) return ["Overloaded", "alert", "More alerts are arriving than the team can handle, and the queue is growing."];
    if (s.util >= 60) return ["Busy", "warn", "The team is keeping up, but there is little spare capacity."];
    return ["Calm", "ok", "The team has plenty of spare capacity."];
  }
  function workloadPanel(s) {
    var L = loadLevel(s), max = Math.max(s.demand, s.capacity, 1);
    var people = "";
    for (var i = 0; i < 3; i++) people += '<i class="' + (i < s.online ? "on" : "") + '"></i>';
    var q = "";
    for (var j = 0; j < Math.min(s.backlog, 12); j++) q += '<i class="' + (W.changed.backlog && j === s.backlog - 1 ? "new" : "") + '"></i>';
    return '<div class="state"><div class="state-h"><span>The team right now</span><b class="lvl ' + L[1] + '">' + L[0] + '</b></div><p class="lvl-why">' + L[2] + "</p>" +
      '<div class="wrow"><span class="wl">Alerts arriving<small>Demand</small></span><span class="wb"><span class="wbar in" style="width:' + (s.demand / max * 100) + '%"></span></span><span class="wv">' + s.demand + " an hour</span></div>" +
      '<div class="wrow"><span class="wl">Team can handle<small>Capacity</small></span><span class="wb"><span class="wbar cap" style="width:' + (s.capacity / max * 100) + '%"></span></span><span class="wv">' + s.capacity + " an hour</span></div>" +
      '<div class="wrow' + (W.changed.backlog ? " changed" : "") + '"><span class="wl">Waiting in queue<small>Backlog</small></span><span class="wq">' + q + '</span><span class="wv">' + s.backlog + " alerts</span></div>" +
      '<div class="wrow"><span class="wl">Analysts on shift<small>Analysts online</small></span><span class="wp3">' + people + '</span><span class="wv">' + s.online + " of 3</span></div>" +
      '<div class="wrow' + (W.changed.util ? " changed" : "") + '"><span class="wl">How busy they are<small>Utilisation</small></span><span class="wb"><span class="wbar util ' + L[1] + '" style="width:' + Math.min(s.util, 100) + '%"></span></span><span class="wv">' + Math.min(s.util, 100) + "%</span></div>" +
      '<div class="wrow"><span class="wl">Lately<small>Recent history</small></span><span class="wt">' + esc(s.trend === "Rising" ? "Getting busier" : "Holding steady") + '</span><span class="wv"></span></div></div>';
  }
  function drawWalk() {
    var H = D.how, el = document.getElementById("walk");
    if (!el) return;
    var st = H.stages[W.step - 1];
    var skip4 = ruled();
    var nextDisabled = W.step === 4 && !skip4 && !W.action;
    var h = '<div class="walk-top"><div class="controls">' +
      '<div class="control"><span>Alert</span>' + seg("alert", [["fp", "False positive"], ["low", "Low"], ["med", "Medium"], ["high", "High"]], W.alert, "Alert class") + "</div>" +
      '<div class="control"><span>Shift</span>' + seg("shift", [["calm", SHIFT.calm.label], ["night", SHIFT.night.label]], W.shift, "Shift") + "</div></div>" +
      '<div class="controls"><button class="btn ghost" type="button" data-w="reset">Start over</button>' +
      '<button class="btn primary" type="button" data-w="next"' + (nextDisabled ? " disabled" : "") + ">" + (W.step === 5 ? "Send the next alert" : "Next step") + "</button></div></div>";
    h += '<div class="pipe"><div class="token" style="transform:translateX(' + (W.step - 1) * 100 + '%)"><span>Alert ' + W.n + "</span></div>" + H.stages.map(function (s) {
      var cls = s.n < W.step ? "done" : (s.n === W.step ? "now" : "");
      if (skip4 && s.n === 4 && W.step >= 4) cls = "skip";
      return '<div class="stage ' + cls + '"><span class="ring">' + s.n + '</span><span class="nm">' + esc(s.name) + "</span></div>";
    }).join("") + "</div>";
    h += '<div class="loop' + (W.step === 5 ? " on" : "") + '"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/></svg>The next alert is judged on the updated picture</div>';
    var body = '<p class="step-k">Step ' + st.n + ' of 5</p><h3 class="step-title">' + esc(st.name) + '</h3><p class="step-does">' + esc(st.does) + "</p>";
    if (W.step === 1) body += '<div class="outcome">A ' + esc(ALERT[W.alert].label.toLowerCase()) + (W.alert === "fp" ? "" : "-severity") + " alert arrives during a " + esc(SHIFT[W.shift].label.toLowerCase()) + ".</div>";
    if (W.step === 2) body += '<div class="outcome est">' + ALERT[W.alert].est.map(function (e) { return "<div><span>" + e[0] + "</span><b>" + e[1] + "</b></div>"; }).join("") + "</div>";
    if (W.step === 3) {
      var r3 = { high: ["hit", "High severity: it goes straight to an analyst. Step 4 is skipped."], fp: ["", "False positive: it is closed automatically. Step 4 is skipped."],
        low: ["", "Low severity: it is closed automatically and logged, so it can be reviewed later. Step 4 is skipped."], med: ["pass", "Medium severity: no fixed rule applies, so it goes on to the triage decision."] }[W.alert];
      body += '<div class="outcome ' + r3[0] + '">' + r3[1] + "</div>";
    }
    if (W.step === 4) {
      if (skip4) body += '<div class="outcome">Skipped. A severity rule already handled this alert.</div>';
      else body += '<div class="choose"><p>Your turn. In the study, this is the choice the four methods make and are compared on.</p><div class="acts">' +
        [["Escalate", "Send it to an analyst now"], ["Defer", "Keep it in the queue for later"]].map(function (a) {
          return '<button type="button" class="act' + (W.action === a[0] ? " on" : "") + '" data-act="' + a[0] + '" aria-pressed="' + (W.action === a[0]) + '"><b>' + a[0] + "</b><span>" + a[1] + "</span></button>";
        }).join("") + '</div><p class="note">Proposed: the learned part only escalates or defers. A deferred alert is decided again as the workload changes; one that waits too long is closed by a fixed rule.</p></div>';
    }
    if (W.step === 5) body += '<div class="outcome">' + esc(outcomeText()) + "</div>";
    h += '<div class="walk-body"><div class="walk-text">' + body + "</div>" + workloadPanel(W.state) + "</div>";
    el.innerHTML = h;
  }
  function outcomeText() {
    if (W.alert === "high") return "The alert reached an analyst, however busy the team was. The queue grows by one.";
    if (W.alert === "fp") return "The false alarm was closed. Nobody's time was used, and the workload is unchanged.";
    if (W.alert === "low") return "The low-severity attack was closed and written to the log. The workload is unchanged.";
    if (W.action === "Escalate") return W.shift === "night" ? "The only analyst on shift now works on this alert. Anything that arrives next has to wait." : "An analyst picks it up; there is spare capacity.";
    return "The alert waits in the queue for a quieter moment. If it is a serious attack, the wait is the risk.";
  }
  function applyUpdate() {
    var s = W.state, act = W.alert === "high" ? "Escalate" : W.alert === "med" ? W.action : "Close";
    W.changed = {};
    if (act === "Escalate") { s.backlog++; s.util = Math.min(s.util + 8, 100); W.changed.backlog = W.changed.util = true; }
    if (act === "Defer") { s.backlog++; W.changed.backlog = true; }
  }
  function walkClick(t) {
    var key;
    if (t.dataset.alert || t.dataset.shift) {
      W = newWalk(t.dataset.alert || W.alert, t.dataset.shift || W.shift);
      key = t.dataset.alert ? '[data-alert="' + t.dataset.alert + '"]' : '[data-shift="' + t.dataset.shift + '"]';
    } else if (t.dataset.w === "reset") { W = newWalk(W.alert, W.shift); key = '[data-w="next"]'; }
    else if (t.dataset.act) { W.action = t.dataset.act; key = '[data-w="next"]'; }
    else if (t.dataset.w === "next") {
      if (W.step === 5) { var n = W.n + 1; W = newWalk(W.alert, W.shift, W.state); W.n = n; }
      else { W.step++; W.changed = {}; if (W.step === 5) applyUpdate(); }
      key = '[data-w="next"]';
    } else return false;
    drawWalk();
    var again = document.querySelector("#walk " + key);
    if (again && !again.disabled) again.focus({ preventScroll: true });
    return true;
  }

  /* ================================================================ what we've measured */
  function pageMeasured() {
    var M = D.measured;
    var h = head("What we've measured", M.lead);
    h += '<div class="grid g-11 block first">' + M.items.map(function (it) {
      var doc = D.docs[it.doc] || {};
      return '<section class="card mcard"><div class="mhead"><span class="wp static">' + esc(it.tag) + "</span><h3>" + esc(it.h) + "</h3></div>" +
        '<h4>What we found</h4><ul class="ticks">' + it.found.map(function (f) { return "<li>" + esc(f) + "</li>"; }).join("") + "</ul>" +
        '<h4>What it changed</h4><p>' + esc(it.changed) + "</p>" +
        (doc.url ? '<p class="note"><a href="' + esc(doc.url) + '" target="_blank" rel="noopener">Full results and code ' + ext() + "</a></p>" : "") + "</section>";
    }).join("") + "</div>";
    return h;
  }

  /* ================================================================ the full story */
  function pageStory() {
    var T = D.story;
    var h = head("The full story", "The whole project in plain words, in the order we worked it out. Every technical term is explained where it first appears.");
    h += '<section class="card"><div class="md">' + T.lead + "</div></section>";
    h += '<section class="block">' + blockHead("Chapters") + '<ol class="toc">' + T.chapters.map(function (c) {
      return '<li><a href="#/story" data-jump="' + c.id + '"><span class="story-n">' + c.n + "</span>" + esc(c.title) + "</a></li>";
    }).join("") + "</ol></section>";
    T.chapters.forEach(function (c) {
      h += '<section class="block story-ch" id="' + c.id + '"><div class="step-h"><span class="step-n">' + c.n + "</span><h2>" + esc(c.title) + '</h2></div><div class="card">' +
        c.subs.map(function (s) { return (s.h ? "<h3>" + esc(s.h) + "</h3>" : "") + '<div class="md">' + s.html + "</div>"; }).join("") + "</div></section>";
    });
    return h;
  }

  /* ================================================================ why each choice */
  function pageDesign() {
    var G = D.design;
    var h = head("Why each choice", G.lead);
    h += '<section class="card summary"><span class="k">In one minute</span><dl class="norm">' + G.summary.map(function (x) {
      return "<dt>" + esc(x[0]) + "</dt><dd>" + esc(x[1]) + "</dd>";
    }).join("") + "</dl></section>";
    h += '<section class="block">' + blockHead("What we claim") + '<div class="grid g-3">' + G.claims.map(function (c, i) {
      return '<div class="card"><span class="pn">' + (i + 1) + "</span><h3>" + esc(c.h) + "</h3><p>" + esc(c.t) + "</p></div>";
    }).join("") + '</div><p class="note">' + esc(G.not_claimed) + "</p></section>";
    h += '<section class="block">' + blockHead("What earlier experiments showed, and what we change") + '<div class="card"><div class="tblwrap"><table class="table"><thead><tr><th>Earlier work</th><th>What it showed or left open</th><th>What ARSS does instead</th></tr></thead><tbody>' +
      G.improve.map(function (r) { return "<tr><td>" + esc(r.before) + cite(r.cite) + "</td><td>" + esc(r.showed) + "</td><td>" + esc(r.ours) + "</td></tr>"; }).join("") + "</tbody></table></div></div></section>";
    h += '<section class="block">' + blockHead("Each decision, step by step", "Question, evidence, choice, test") + '<ol class="dtrail">' + G.decisions.map(function (d, i) {
      var settled = /^Settled/.test(d.status);
      return '<li class="card dstep" id="d-' + d.id + '"><div class="dhead"><span class="story-n">' + (i + 1) + "</span><h3>" + esc(d.q) + '</h3><span class="dmeta">' + statusHTML(settled ? "done" : "progress", d.status) + wpChip(d.wp) + "</span></div>" +
        '<dl class="dl-trail"><dt>What earlier work showed</dt><dd>' + esc(d.earlier) + cite(d.cite) + "</dd>" +
        '<dt>What we chose</dt><dd class="choice">' + esc(d.choice) + "</dd><dt>Why</dt><dd>" + esc(d.why) + "</dd>" +
        "<dt>How we test it</dt><dd>" + esc(d.test) + "</dd><dt>What would change our mind</dt><dd>" + esc(d.change) + "</dd></dl></li>";
    }).join("") + "</ol></section>";
    h += '<section class="block">' + blockHead("How each part of the design earns its place") + '<div class="card"><div class="tblwrap"><table class="table"><thead><tr><th></th><th>Part removed</th><th>Experiment</th><th>Question it answers</th></tr></thead><tbody>' +
      G.ablations.map(function (a) { return '<tr><td class="mono">' + esc(a[0]) + "</td><td>" + esc(a[1]) + "</td><td>" + esc(a[2]) + "</td><td>" + esc(a[3]) + "</td></tr>"; }).join("") +
      '</tbody></table></div><p class="note">A part that makes no difference when removed is not a contribution, and we will say so.</p></div></section>';
    return h;
  }

  /* ================================================================ four methods */
  function step(n, title) { return '<div class="step-h"><span class="step-n">' + n + "</span><h2>" + esc(title) + "</h2></div>"; }
  function pageMethods() {
    var M = D.methods, sc = M.scenario;
    var h = head("Four methods", M.lead);
    h += '<section class="block first">' + step(1, "The 2 a.m. problem") + '<section class="card nogl" id="scen"><p class="setup">' + esc(sc.setup) + "</p>" +
      '<div class="controls"><div class="control"><span>What should happen to alert A?</span>' + seg("sc", [["esc", "Send A to the analyst"], ["def", "Hold A in the queue"]], "", "Choice for alert A") + "</div></div>" +
      '<div class="scen-time" aria-hidden="true"><div class="axis"><span style="left:0%">02:00</span><span style="left:50%">02:05</span><span style="left:100%">02:10</span></div>' +
      '<div class="lane-l" style="top:36px">Analyst</div><div class="lane" style="top:36px"><span class="mark"></span><span class="hint">Pick an option above</span>' +
      '<span class="bar a sc-esc" style="left:0;width:78%">A · medium · analyst busy</span><span class="bar b sc-esc" style="left:78%;width:22%">B · high</span>' +
      '<span class="bar b sc-def" style="left:50%;width:40%">B · high · handled at once</span></div>' +
      '<div class="lane-l" style="top:104px">Queue</div><div class="lane" style="top:104px"><span class="mark"></span>' +
      '<span class="bar wait sc-esc" style="left:50%;width:28%">B waits</span><span class="bar wait-a sc-def" style="left:0;width:100%">A waits in the queue</span></div></div>' +
      '<div class="scen-res"><div id="sc-r-esc"><b>If A went to the analyst</b>' + esc(sc.esc) + '</div><div id="sc-r-def"><b>If A was held back</b>' + esc(sc.def) + "</div></div>" +
      '<p class="answer"><b>So which was right?</b> ' + esc(sc.answer) + "</p></section>" +
      '<div class="policies"><section class="card"><span class="k">A method that ignores workload</span><h3>Only looks at alert A</h3><p>' + esc(sc.blind) + "</p></section>" +
      '<section class="card dark"><span class="k">A method that watches workload (ARSS)</span><h3>Also sees how busy the team is</h3><p>' + esc(sc.aware) + "</p></section></div></section>";
    h += '<section class="block">' + step(2, "Meet the methods") + '<p class="sub-lead">' + esc(M.intro) + '</p><div class="ladder">' + M.ladder.map(function (r) {
      return '<div class="rung"><span class="l">' + r.k + "</span><h3>" + esc(r.name) + cite(r.cite) + "</h3><dl><dt>How it decides</dt><dd>" + esc(r.decides) + "</dd><dt>How it learns</dt><dd>" + esc(r.learns) +
        "</dd>" + (r.sees ? "<dt>Sees the workload?</dt><dd>" + esc(r.sees) + "</dd>" : "") + (r.algo ? "<dt>What we use</dt><dd>" + esc(r.algo) + "</dd>" : "") +
        '<dt class="why">Why we test it</dt><dd class="why">' + esc(r.why) + "</dd></dl></div>";
    }).join("") + "</div></section>";
    h += '<section class="block">' + step(3, "Contextual bandit vs. sequential RL") + '<div class="card gfig"><div class="prose">' +
      M.cost.map(function (p) { return "<p>" + esc(p) + "</p>"; }).join("") + M.gamma.map(function (p, i) { return "<p>" + esc(p) + (i === 1 ? cite(M.gamma_cite) : "") + "</p>"; }).join("") +
      '<div class="controls" style="margin-top:16px">' + seg("g", [["0", "Bandit · γ = 0"], ["0.9", "Sequential RL · γ = 0.9"]], "0", "Method") + "</div></div>" +
      '<figure class="chart nogl"><div class="bars" id="bars" role="img" aria-label="How much a cost counts, by how many alerts later it arrives"></div><div class="bars-x"><span>now</span><span>+1</span><span>+2</span><span>+3</span><span>+4</span><span>+5</span></div>' +
      "<figcaption>How much a cost counts, depending on how many alerts later it arrives. 0.9 is just an example.</figcaption></figure></div>" +
      '<p class="callout">' + esc(M.simpler) + "</p></section>";
    h += '<section class="block">' + step(4, "What we propose (awaiting team sign-off)") + '<div class="card"><ul class="ticks">' + M.open.map(function (o) { return "<li>" + esc(o) + "</li>"; }).join("") +
      '</ul><p class="inline-wp" style="margin-top:16px">' + wpChip("1.5") + '<span>The reasons, and the paper behind each, are on <a href="#/design">Why each choice</a>.</span></p></div></section>';
    return h;
  }
  function drawBars(g) {
    var el = document.getElementById("bars");
    if (!el) return;
    if (!el.children.length) el.innerHTML = [0, 1, 2, 3, 4, 5].map(function () { return "<div><em></em><i></i></div>"; }).join("");
    [].forEach.call(el.children, function (d, k) {
      var v = k === 0 ? 1 : Math.pow(g, k);
      d.querySelector("i").style.transform = "scaleY(" + Math.max(v, 0.002) + ")";
      var lab = d.querySelector("em");
      lab.textContent = v === 1 ? "1" : v === 0 ? "0" : v.toFixed(2);
      lab.style.transform = "translateY(" + (-(v * 112)) + "px)";
    });
  }
  function scenario(choice) {
    var s = document.getElementById("scen");
    s.classList.toggle("show-esc", choice === "esc");
    s.classList.toggle("show-def", choice === "def");
    document.getElementById("sc-r-esc").classList.toggle("on", choice === "esc");
    document.getElementById("sc-r-def").classList.toggle("on", choice === "def");
    [].forEach.call(s.querySelectorAll("[data-sc]"), function (x) { x.setAttribute("aria-pressed", x.dataset.sc === choice); });
  }

  /* ================================================================ evaluation */
  function pageEvaluation() {
    var E = D.evaluation;
    var h = head("Evaluation plan", E.lead);
    h += '<section class="card hyp"><span class="k">Our bet, in plain words</span><p class="rq-text">' + esc(E.bet) + '</p><p class="muted2">' + esc(E.bet_note) + '</p><details class="rqbox"><summary>The formal hypothesis (H1)</summary><p>' + esc(E.h1) + "</p></details></section>";
    h += '<section class="block">' + blockHead("The experiment") + '<div class="card"><div class="tblwrap"><div class="xgrid" style="--cols:' + E.profiles.length + '">' +
      '<div class="xc corner"></div>' + E.profiles.map(function (p) { return '<div class="xc ph">' + esc(p) + "</div>"; }).join("") +
      E.methods.map(function (m, i) {
        return '<div class="xc mh"><span class="l">' + esc((E.method_keys || "ABCDE")[i]) + "</span>" + esc(m) + "</div>" + E.profiles.map(function () { return '<div class="xc cell" aria-label="many runs">× N</div>'; }).join("");
      }).join("") + '</div></div><p class="note">' + esc(E.grid_note) + "</p>" + (E.ablations_note ? '<p class="note"><b>Ablations.</b> ' + esc(E.ablations_note) + ' <a href="#/design">See which part each one tests</a>.</p>' : "") + "</div></section>";
    h += '<section class="block">' + blockHead("Ground rules") + '<div class="grid g-3">' + E.rules.map(function (p) {
      return '<div class="card"><h3>' + esc(p.h) + "</h3><p>" + esc(p.t) + "</p></div>";
    }).join("") + "</div></section>";
    h += '<section class="block">' + blockHead("What we measure") + '<div class="grid g-11"><div class="card"><h3>Did we stay safe?</h3><ul class="ticks">' +
      E.security.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + '</ul></div><div class="card"><h3>Did we save effort?</h3><ul class="ticks">' +
      E.workload.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + '</ul></div></div><p class="callout">' + esc(E.metrics_note) + "</p>" +
      (E.tradeoff_note ? '<p class="callout">' + esc(E.tradeoff_note) + cite(E.tradeoff_cite) + "</p>" : "") + "</section>";
    h += '<section class="block">' + blockHead("The statistics plan", wpChip("1.6")) + '<div class="card"><p class="sub-lead" style="margin-top:0">' + esc(E.stats_note) + '</p><ol class="plain">' +
      E.stats_tasks.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ol></div></section>";
    return h;
  }

  /* ================================================================ literature */
  var LIT_FILTER = "all";
  function pageLiterature() {
    var L = D.literature;
    var h = head("Literature", L.lead);
    h += '<section class="card gap"><div class="gap-before"><span class="k">At the title defence we said</span><p>' + esc(L.gap_before) + '</p></div><div class="gap-now"><span class="k">After reading the closest work, we say</span><p>' + esc(L.gap_now) + "</p></div></section>";
    h += '<section class="block">' + blockHead("Why we narrowed the claim") + '<div class="card"><ol class="why">' + L.narrowed.map(function (w) {
      return "<li><b>" + esc(w.h) + "</b> " + esc(w.t) + cite(w.cite) + "</li>";
    }).join("") + "</ol></div></section>";
    h += '<section class="block">' + blockHead("The closest work, side by side") + '<div class="card"><div class="tblwrap"><table class="table lit"><thead><tr><th>Work</th><th>What it decides</th><th>Does it see the team\'s live workload?</th><th>How far we read it</th></tr></thead><tbody>' +
      L.rows.map(function (r) {
        var p = paperByKey(r.key);
        return '<tr><td><button type="button" class="linkbtn" data-pop="paper-' + r.key + '">' + esc(r.work) + "</button></td><td>" + esc(r.decides) + '</td><td><span class="yn ' + (r.yes ? "y" : "n") + '">' + esc(r.sees) + "</span>" + cite(r.cite) + "</td><td>" + levelChip(p.level) + "</td></tr>";
      }).join("") + "</tbody></table></div></div></section>";
    h += '<section class="block">' + blockHead("Every paper we use", '<span id="lit-count"></span>') + '<div class="controls" style="margin-bottom:16px">' +
      seg("lit", [["all", "All"], ["full", "Read in full"], ["inhand", "In hand"], ["other", "Other"]], LIT_FILTER, "Filter papers") + '</div><div class="papers" id="papers"></div></section>';
    return h;
  }
  function drawPapers() {
    var el = document.getElementById("papers");
    if (!el) return;
    var list = D.literature.papers.filter(function (p) {
      if (LIT_FILTER === "all") return true;
      if (LIT_FILTER === "full") return p.level === "full";
      if (LIT_FILTER === "inhand") return p.level === "inhand";
      return ["full", "inhand"].indexOf(p.level) < 0;
    });
    el.innerHTML = list.map(function (p) {
      return '<button type="button" class="paper" data-pop="paper-' + p.key + '"><span class="ptop">' + levelChip(p.level) + '<span class="pw">' +
        p.wps.map(function (w) { return w === "Rules" ? "Rules" : "WP" + w; }).join(" · ") + '</span></span><span class="pt">' + esc(p.short) + '</span><span class="pr">' + esc(p.role) + "</span></button>";
    }).join("");
    document.getElementById("lit-count").textContent = list.length + " of " + D.literature.papers.length;
  }

  /* ================================================================ facts */
  var FACT_SEC = "all", FACT_Q = "";
  function pageFacts() {
    var h = head("Facts and figures", D.factsPage.lead);
    h += '<div class="factbar">' + searchBox("fq", "Filter facts", FACT_Q) +
      '<select id="fsec" aria-label="Section"><option value="all">All sections</option>' + D.facts.map(function (s) {
        return '<option value="' + s.id + '"' + (FACT_SEC === s.id ? " selected" : "") + ">" + s.id + ". " + esc(s.title) + "</option>";
      }).join("") + '</select><span class="muted small" id="fcount"></span></div><div id="factlist" class="nogl"></div>';
    return h;
  }
  function drawFacts() {
    var el = document.getElementById("factlist");
    if (!el) return;
    var q = FACT_Q.trim().toLowerCase(), shown = 0, h = "";
    D.facts.forEach(function (s) {
      if (FACT_SEC !== "all" && FACT_SEC !== s.id) return;
      var secH = "";
      s.subs.forEach(function (sub) {
        var ents = sub.entries.filter(function (e) { return !q || e.text.toLowerCase().indexOf(q) >= 0 || e.n.indexOf(q) === 0; });
        var showIntro = sub.intro && (!q || sub.intro.toLowerCase().indexOf(q) >= 0);
        if (!ents.length && !showIntro) return;
        shown += ents.length;
        secH += '<div class="fsub">' + (sub.title ? '<div class="fsub-h"><span class="mono">' + sub.id + "</span><span>" + esc(sub.title) + "</span>" + factChip(sub.level) + "</div>" : "") +
          (showIntro ? '<div class="md fintro">' + sub.intro + "</div>" : "") +
          ents.map(function (e) {
            var flag = D.factsPage.flags[e.n];
            return rowBtn("fact-" + e.n, '<span class="mono fn">' + e.n + '</span><span class="ft">' + esc(e.text) + "</span>" + (flag ? '<span class="tag">Needs correcting</span>' : factChip(e.level)), " fact");
          }).join("") + "</div>";
      });
      if (secH) h += '<section class="card fsec"><h3><span class="mono">' + s.id + ".</span> " + esc(s.title) + "</h3>" + secH + "</section>";
    });
    el.innerHTML = h || '<div class="empty">No fact matches that filter</div>';
    document.getElementById("fcount").textContent = shown + (q || FACT_SEC !== "all" ? " matching" : "") + " facts";
  }

  /* ================================================================ roadmap and work */
  function msByCode(c) { return D.milestones.filter(function (m) { return m.code === c; })[0]; }
  function pageRoadmap(sel) {
    var h = head("Roadmap and work", D.roadmap.lead);
    h += '<section class="card"><div class="track9">' + D.milestones.map(function (m) {
      return '<button type="button" class="gate' + (/^current/i.test(m.status) ? " cur" : /^on hold/i.test(m.status) ? " hold" : "") + '" data-m="' + m.code + '" aria-pressed="' + (m.code === sel) + '"><span class="sq">' + m.code + '</span><span class="nm">' + esc(m.name) + "</span></button>";
    }).join("") + '</div><p class="note center">M7, the Splunk connection, can be built alongside M4 to M6.</p><div id="mdetail" class="mdwrap"></div></section>';
    h += '<section class="block">' + blockHead("Work packages in M1") + '<div class="card"><p class="sub-lead" style="margin-top:0">To take a work package, set its status and your name, then press <b>Update</b>. The change is saved straight to the project board, and this table updates by itself as soon as it is live.</p><div class="ghbar" id="ghbar"></div>' +
      '<div class="tblwrap"><table class="table wptable"><thead><tr><th>WP</th><th>Work package</th><th>Status</th><th>Taken by</th><th><span class="sr">Update</span></th></tr></thead><tbody>' +
      D.board.map(rowHTML).join("") + "</tbody></table></div></div></section>";
    return h;
  }
  var PENDING_TEXT = "Saving… this row updates by itself when the change is live";
  function rowInner(b) {
    var pend = pendingFor(b), st = pend ? pend.status : boardState(b), who = pend ? (pend.person === "Nobody" ? "" : pend.person) : (b.taken || ""), explore = /exploratory/i.test(b.milestone);
    return '<td class="mono nowrap">WP' + b.wp + '</td><td><button type="button" class="linkbtn" data-pop="wp-' + b.wp + '">' + esc(b.title) + "</button>" +
      (explore ? ' <span class="lv">Exploration</span>' : "") + (statusNote(b.status) ? '<div class="small muted">' + esc(statusNote(b.status)) + "</div>" : "") + (pend ? '<div class="pending">' + PENDING_TEXT + "</div>" : "") + "</td>" +
      '<td><select class="stsel ' + slug(st) + '" data-field="status" aria-label="Status of WP' + b.wp + '">' + ["Open", "In progress", "Done"].map(function (o) { return "<option" + (o === st ? " selected" : "") + ">" + o + "</option>"; }).join("") + "</select></td>" +
      '<td><select data-field="person" aria-label="Who has taken WP' + b.wp + '"><option value="">Nobody</option>' + D.team.map(function (p) { return "<option" + (p === who ? " selected" : "") + ">" + p + "</option>"; }).join("") + "</select></td>" +
      '<td><button type="button" class="btn small upd" data-upd="' + b.wp + '" disabled title="Change the status or name first">' + (pend ? "Saved" : "Update") + "</button></td>";
  }
  function rowHTML(b) { return '<tr data-wprow="' + b.wp + '">' + rowInner(b) + "</tr>"; }
  function drawMilestone(code, animate) {
    var m = msByCode(code), el = document.getElementById("mdetail");
    if (!el || !m) return;
    [].forEach.call(document.querySelectorAll(".gate"), function (g) { g.setAttribute("aria-pressed", g.dataset.m === code); });
    var kind = /^current/i.test(m.status) ? "progress" : /^on hold/i.test(m.status) ? "hold" : "todo";
    var hh = '<div class="md-head"><h2>' + esc(m.code + " · " + m.name) + "</h2>" + statusHTML(kind, /^current$/i.test(m.status) ? "Current" : m.status) + '</div><dl class="mdetail"><dt>Done when</dt><dd><ul class="ticks open">' +
      m.exit.split(";").map(function (x) { return "<li>" + esc(cap(x.trim())) + "</li>"; }).join("") + "</ul></dd>";
    if (D.later[code]) hh += "<dt>Plan</dt><dd>" + D.later[code] + "</dd>";
    hh += "</dl>";
    el.innerHTML = '<div class="' + (animate && !REDUCED ? "swap" : "") + '">' + hh + "</div>";
  }
  function rowChanged(tr) {
    var b = BOARD[tr.dataset.wprow], st = tr.querySelector('[data-field="status"]').value, who = tr.querySelector('[data-field="person"]').value;
    var btn = tr.querySelector("[data-upd]");
    var changed = st !== boardState(b) || who !== (b.taken || "");
    btn.disabled = !changed;
    btn.title = changed ? "Save this change to the board" : "Change the status or name first";
    tr.querySelector('[data-field="status"]').className = "stsel " + slug(st);
  }

  /* ---- saving board changes: the dashboard starts the wp-status workflow through GitHub's API.
     GitHub only accepts this from people with write access to the repository. Each person connects once
     with a fine-grained token limited to this repository and to "Actions: read and write". The token is
     kept in this browser only (this tab, or this device if they choose) and is sent only to api.github.com. */
  var TOKEN_KEY = "arss-gh-token", PEND_KEY = "arss-pending", API = "https://api.github.com";
  function getToken() { try { return sessionStorage.getItem(TOKEN_KEY) || localStorage.getItem(TOKEN_KEY) || ""; } catch (e) { return ""; } }
  function setToken(tok, remember) {
    try { sessionStorage.removeItem(TOKEN_KEY); localStorage.removeItem(TOKEN_KEY); (remember ? localStorage : sessionStorage).setItem(TOKEN_KEY, tok); } catch (e) { /* storage blocked */ }
  }
  function clearToken() { try { sessionStorage.removeItem(TOKEN_KEY); localStorage.removeItem(TOKEN_KEY); localStorage.removeItem("arss-gh-login"); sessionStorage.removeItem("arss-gh-login"); } catch (e) { /* ignore */ } }
  function ghLogin() { try { return sessionStorage.getItem("arss-gh-login") || localStorage.getItem("arss-gh-login") || ""; } catch (e) { return ""; } }
  function gh(path, opts, tok) {
    opts = opts || {};
    return fetch(API + path, {
      method: opts.method || "GET",
      headers: { "Accept": "application/vnd.github+json", "Authorization": "Bearer " + (tok || getToken()), "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json" },
      body: opts.body ? JSON.stringify(opts.body) : undefined,
      cache: "no-store", credentials: "omit", referrerPolicy: "no-referrer"
    });
  }
  function pendingAll() { try { return JSON.parse(localStorage.getItem(PEND_KEY) || "{}"); } catch (e) { return {}; } }
  function pendingFor(b) {
    var all = pendingAll(), p = all[b.wp];
    if (!p) return null;
    var done = p.status === boardState(b) && (p.person === "Nobody" ? "" : p.person) === (b.taken || "");
    if (done || Date.now() - p.at > 30 * 60 * 1000) { delete all[b.wp]; try { localStorage.setItem(PEND_KEY, JSON.stringify(all)); } catch (e) { /* ignore */ } return null; }
    return p;
  }
  function drawGhBar() {
    var el = document.getElementById("ghbar");
    if (!el) return;
    el.innerHTML = getToken()
      ? '<span class="dot done"></span><span>Connected' + (ghLogin() ? " as <b>" + esc(ghLogin()) + "</b>" : "") + '</span><button type="button" class="linkbtn small" data-gh="disconnect">Disconnect</button>'
      : '<span class="dot todo"></span><span>To save changes, connect your GitHub account once.</span><button type="button" class="btn small" data-gh="connect">Connect GitHub</button>';
  }
  function connectPop(origin, then) {
    PENDING_SAVE = then || null;
    openPop({ kicker: "Team members only", title: "Connect your GitHub account", html:
      '<p>Saving changes needs your permission to start the board-update job on the ARSS repository. You do this once per browser.</p>' +
      '<ol class="plain steps"><li><a href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener">Create a fine-grained token ' + ext() + "</a> on GitHub.</li>" +
      "<li>Under <b>Repository access</b>, choose <b>Only select repositories</b> and pick <b>" + esc(D.repo) + "</b>.</li>" +
      "<li>Under <b>Repository permissions</b>, set <b>Actions</b> to <b>Read and write</b>. Leave everything else as it is.</li>" +
      "<li>Choose an expiry date, create the token, copy it, and paste it below.</li></ol>" +
      '<label class="field"><span>Your token</span><input id="ghtok" type="password" autocomplete="off" spellcheck="false" placeholder="github_pat_…"></label>' +
      '<label class="check"><input id="ghrem" type="checkbox"> Remember on this device (otherwise it is forgotten when you close the tab)</label>' +
      '<div class="actions-row"><button type="button" class="btn primary" data-gh="save">Connect</button><span class="muted small" id="ghmsg"></span></div>' +
      '<p class="note">The token stays in this browser and is only ever sent to GitHub. It can do nothing except start the board-update job on this one repository, and GitHub only accepts that from people with write access. You can delete it on GitHub at any time.</p>' }, origin);
    setTimeout(function () { var i = document.getElementById("ghtok"); if (i) i.focus(); }, 60);
  }
  var PENDING_SAVE = null;
  function connect() {
    var tok = (document.getElementById("ghtok").value || "").trim(), msg = document.getElementById("ghmsg");
    if (!/^(github_pat_|ghp_)[A-Za-z0-9_]{20,}$/.test(tok)) { msg.textContent = "That doesn't look like a GitHub token."; return; }
    msg.textContent = "Checking…";
    gh("/repos/" + D.repo, null, tok).then(function (r) {
      if (r.status === 401) throw new Error("GitHub didn't accept this token. Check you copied all of it.");
      if (r.status === 404) throw new Error("This token can't see " + D.repo + ". Pick the repository under Repository access.");
      if (!r.ok) throw new Error("GitHub answered " + r.status + ". Try again in a minute.");
      return r.json();
    }).then(function (repo) {
      if (repo.permissions && !repo.permissions.push) throw new Error("Your account doesn't have write access to " + D.repo + ". Ask Daniyal to add you as a collaborator.");
      setToken(tok, document.getElementById("ghrem").checked);
      return gh("/user", null, tok).then(function (u) { return u.ok ? u.json() : {}; }).then(function (u) {
        try { (document.getElementById("ghrem").checked ? localStorage : sessionStorage).setItem("arss-gh-login", u.login || ""); } catch (e) { /* ignore */ }
      });
    }).then(function () {
      closePop(); drawGhBar();
      if (PENDING_SAVE) { var f = PENDING_SAVE; PENDING_SAVE = null; f(); }
    }).catch(function (err) { msg.textContent = err.message; });
  }
  function saveUpdate(code) {
    var tr = document.querySelector('[data-wprow="' + code + '"]');
    if (!tr) return;
    if (!getToken()) { connectPop(tr.querySelector("[data-upd]"), function () { saveUpdate(code); }); return; }
    var st = tr.querySelector('[data-field="status"]').value, who = tr.querySelector('[data-field="person"]').value || "Nobody";
    var btn = tr.querySelector("[data-upd]");
    btn.disabled = true; btn.textContent = "Saving…";
    gh("/repos/" + D.repo + "/actions/workflows/wp-status.yml/dispatches", { method: "POST", body: { ref: "main", inputs: { wp: code, status: st, person: who } } }).then(function (r) {
      if (r.status === 204) {
        var all = pendingAll(); all[code] = { status: st, person: who, at: Date.now() };
        try { localStorage.setItem(PEND_KEY, JSON.stringify(all)); } catch (e) { /* ignore */ }
        btn.textContent = "Saved";
        var note = tr.querySelector(".pending") || tr.children[1].appendChild(document.createElement("div"));
        note.className = "pending"; note.textContent = PENDING_TEXT;
        toast("Saved WP" + code + " as " + st + (who !== "Nobody" ? " (" + who + ")" : "") + ". The table will update by itself when it's live.");
        scheduleLive(6000);
        return;
      }
      if (r.status === 401) { clearToken(); drawGhBar(); throw new Error("Your GitHub token has expired or was removed. Connect again."); }
      if (r.status === 403) throw new Error("Your token can't start the update. Give it Actions: Read and write.");
      if (r.status === 404) throw new Error("GitHub can't find the update job. Check the token's repository access.");
      return r.json().catch(function () { return {}; }).then(function (body) {
        throw new Error("GitHub refused the update (" + r.status + (body.message ? ": " + body.message : "") + "). Nothing was changed.");
      });
    }).catch(function (err) {
      btn.textContent = "Update"; btn.disabled = false;
      toast(err.message === "Failed to fetch" ? "Couldn't reach GitHub. Check your connection; nothing was changed." : err.message, true);
    });
  }
  /* ---- live board: every build publishes board.json (a few KB) next to the site. While a save is pending the
     page checks it every few seconds; otherwise once a minute while the tab is visible. Changed rows are
     redrawn in place; rows someone is editing right now are left alone. */
  var liveTimer = null, liveFails = 0;
  function hasPending() { return Object.keys(pendingAll()).length > 0; }
  function scheduleLive(ms) {
    clearTimeout(liveTimer);
    liveTimer = setTimeout(checkLive, ms != null ? ms : (hasPending() ? 6000 : 60000));
  }
  function checkLive() {
    if (location.protocol === "file:" || (document.visibilityState === "hidden" && !hasPending())) { scheduleLive(); return; }
    fetch("board.json?t=" + Date.now(), { cache: "no-store", credentials: "omit" }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).then(function (live) { liveFails = 0; applyLive(live.board || []); scheduleLive(); })
      .catch(function () { liveFails++; scheduleLive(Math.min(60000 * liveFails, 300000)); });
  }
  function applyLive(rows) {
    var pendBefore = pendingAll(), changed = [];
    rows.forEach(function (n) {
      var b = BOARD[n.wp];
      if (!b) return;
      if (b.status !== n.status || (b.taken || "") !== (n.taken || "")) {
        b.status = n.status; b.taken = n.taken; b.kind = n.kind;
        changed.push(b);
      }
    });
    var nowLive = [];
    Object.keys(pendBefore).forEach(function (wp) { if (BOARD[wp] && !pendingFor(BOARD[wp])) nowLive.push(wp); });
    if (!changed.length && !nowLive.length) return;
    if (current === "roadmap") {
      changed.concat(nowLive.map(function (wp) { return BOARD[wp]; })).forEach(function (b) {
        var tr = document.querySelector('[data-wprow="' + b.wp + '"]');
        if (!tr) return;
        var editing = !tr.querySelector("[data-upd]").disabled && !tr.querySelector(".pending");
        if (editing && document.activeElement && tr.contains(document.activeElement)) return;
        tr.innerHTML = rowInner(b);
        tr.classList.remove("flash"); void tr.offsetWidth; tr.classList.add("flash");
      });
    } else if (current === "overview" && !popOpen) {
      var y = window.scrollY; render("overview", ""); window.scrollTo(0, y);
    }
    nowLive.forEach(function (wp) {
      var b = BOARD[wp];
      toast("Live: WP" + wp + " is now " + boardState(b) + (b.taken ? " (" + b.taken + ")" : "") + ".");
    });
  }
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") scheduleLive(1000); });

  var toastTimer = null;
  function toast(text, bad) {
    var el = document.getElementById("toast");
    if (!el) { el = document.createElement("div"); el.id = "toast"; el.setAttribute("role", "status"); document.body.appendChild(el); }
    el.className = "toast" + (bad ? " bad" : "");
    el.textContent = text;
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.hidden = true; }, bad ? 7000 : 4500);
  }

  /* ================================================================ risks */
  function pageRisks() {
    var R = D.risks;
    var h = head("What could go wrong", R.lead);
    R.phases.forEach(function (ph) {
      var items = R.items.filter(function (r) { return r.phase === ph[0]; });
      h += '<section class="block' + (ph[0] === "now" ? " first" : "") + '">' + blockHead(ph[1], items.length + (items.length === 1 ? " risk" : " risks")) + '<div class="riskgrid">' + items.map(function (r) {
        return '<button type="button" class="risk" data-pop="risk-' + r.id + '"><span class="rtop"><span class="rwp">' + (BOARD[r.wp] ? "WP" + r.wp : esc(r.wp)) + "</span>" +
          statusHTML(r.status === "Not started" ? "todo" : "progress", r.status) + '</span><span class="rti">' + esc(r.q) + '</span><span class="rp"><b>Our plan:</b> ' + esc(r.plan) + "</span></button>";
      }).join("") + "</div></section>";
    });
    return h;
  }

  /* ================================================================ discussions */
  function pageDiscussions() {
    var X = D.discussions;
    var h = head("Decisions and discussions", X.lead);
    h += '<section class="card"><h3>Decisions we have made</h3><div class="tblwrap"><table class="table"><thead><tr><th>Date</th><th>Decision</th><th>Notes</th></tr></thead><tbody>' +
      D.decisions.map(function (d) { return '<tr><td class="mono nowrap">' + esc(d.date) + "</td><td>" + d.decision + "</td><td>" + d.notes + "</td></tr>"; }).join("") + "</tbody></table></div></section>";
    h += '<section class="block">' + blockHead("Latest discussions") + '<div class="grid g-3">' + D.recent.map(function (r) {
      return '<button type="button" class="disc" data-pop="rec-' + r.id + '"><span class="d">' + esc(r.date) + '</span><span class="dt">' + esc(r.title) + '</span><span class="dp">' + esc(r.text.slice(0, 160).replace(/\s+\S*$/, "")) + "…</span></button>";
    }).join("") + "</div></section>";
    var groups = [];
    D.threads.forEach(function (t) { var g = groups[groups.length - 1]; if (!g || g.name !== t.group) groups.push({ name: t.group, items: [t] }); else g.items.push(t); });
    h += '<section class="block">' + blockHead("How the design was reasoned out (September 2026)", D.threads.length + " threads") + '<p class="sub-lead">' + esc(X.walk_note) + "</p>" +
      groups.map(function (g) {
        return '<div class="card thgroup"><h3>' + esc(g.name) + '</h3><div class="rows">' + g.items.map(function (t) {
          return rowBtn("th-" + t.id, '<span class="rt">' + esc(t.title) + "</span>" + (t.q ? '<span class="asked">Team question</span>' : ""));
        }).join("") + "</div></div>";
      }).join("") + "</section>";
    return h;
  }

  /* ================================================================ documents, glossary, references */
  function pageDocuments() {
    var X = D.documents;
    var h = head("Documents", X.lead);
    h += '<div class="banner"><b>Team use only.</b> These are the team\'s working files. They are not sources for the claims on this dashboard; those are on the References page.</div>';
    h += '<div class="docs">' + X.items.map(function (it) {
      var d = D.docs[it.doc];
      return '<a class="doc" href="' + d.url + '" target="_blank" rel="noopener"><span class="dn">' + esc(d.label) + '</span><span class="dw">' + esc(it.what) + '</span><span class="dp mono">' + esc(d.path) + '</span><span class="open">Open on GitHub ' + ext() + "</span></a>";
    }).join("") + "</div>";
    h += '<section class="block">' + blockHead("Kept off GitHub") + '<div class="card">' + X.local.map(function (l) { return "<p><b>" + esc(l[0]) + ".</b> " + esc(l[1]) + ".</p>"; }).join("") + "</div></section>";
    return h;
  }
  var GQ = "";
  function pageGlossary() {
    var h = head("Glossary", "Plain meanings of the terms used across the dashboard.");
    h += '<div class="factbar">' + searchBox("gq", "Filter terms", GQ) + "</div>" + '<div class="card"><dl class="gloss" id="gloss"></dl></div>';
    return h;
  }
  function drawGloss() {
    var el = document.getElementById("gloss");
    if (!el) return;
    var q = GQ.trim().toLowerCase();
    var list = D.glossary.slice().sort(function (a, b) { return a[0].localeCompare(b[0]); }).filter(function (g) { return !q || (g[0] + " " + g[1]).toLowerCase().indexOf(q) >= 0; });
    el.innerHTML = list.map(function (g) { return '<div id="term-' + slug(g[0]) + '"><dt>' + esc(g[0]) + "</dt><dd>" + esc(g[1]) + "." + cite(g[2]) + "</dd></div>"; }).join("") || '<div class="empty">No term matches</div>';
  }
  function pageReferences() {
    var keys = Object.keys(D.refs).sort(function (a, b) { return D.refs[a].apa.localeCompare(D.refs[b].apa); });
    var h = head("References", D.referencesPage.lead);
    h += '<div class="card"><ol class="reflist">' + keys.map(function (k) {
      var r = D.refs[k], cs = citesOfRef(k);
      return '<li id="ref-' + k + '"><p class="apa">' + esc(r.apa) + "</p><p class=\"refmeta\">" + refLink(k) +
        (cs.length ? '<span class="hl">Highlighted ' + (cs.length > 1 ? "passages" : "passage") + ": " + cs.map(function (c) { return '<button type="button" class="wp" data-ck="' + c + '">' + (D.cites[c].page ? "p. " + D.cites[c].page : "web page") + "</button>"; }).join("") + "</span>" :
          (REF_NOTE[k] ? '<span class="muted small">' + esc(REF_NOTE[k]) + "</span>" : "")) + "</p></li>";
    }).join("") + "</ol></div>";
    return h;
  }

  /* ================================================================ search */
  var INDEX = null;
  function buildIndex() {
    INDEX = [];
    function add(text, label, page, item) { INDEX.push({ t: text, l: label, p: page, i: item, s: (label + " " + text).toLowerCase() }); }
    D.nav.forEach(function (g) { g[1].forEach(function (n) { add("", n[1], n[0], null); }); });
    D.overview.attention.forEach(function (a) { add(a.t, a.title, "overview", "att-" + a.id); });
    D.overview.decisions.forEach(function (a) { add(a.note, a.t, "overview", "dec-" + a.id); });
    D.how.stages.forEach(function (s) { add(s.does, "Step " + s.n + ": " + s.name, "how", "stage-" + s.n); });
    D.design.decisions.forEach(function (d) { add(d.choice + " " + d.why, d.q, "design", null); });
    D.measured.items.forEach(function (it) { add(it.found.join(" ") + " " + it.changed, it.tag + ": " + it.h, "measured", null); });
    D.story.chapters.forEach(function (c) { c.subs.forEach(function (s) { add(s.html.replace(/<[^>]+>/g, " "), c.title + (s.h ? ": " + s.h : ""), "story", null); }); });
    D.board.forEach(function (b) { add((D.cards[b.wp] || {}).text || "", "WP" + b.wp + " " + b.title, "roadmap", "wp-" + b.wp); });
    D.literature.papers.forEach(function (p) { add(p.role + " " + ((D.refs[p.key] || {}).apa || ""), p.short, "literature", "paper-" + p.key); });
    D.facts.forEach(function (s) { s.subs.forEach(function (sub) { sub.entries.forEach(function (e) { add(e.text, "Fact " + e.n + " · " + s.title, "facts", "fact-" + e.n); }); }); });
    D.risks.items.forEach(function (r) { add(r.worry + " " + r.plan, r.q, "risks", "risk-" + r.id); });
    D.threads.forEach(function (t) { add(t.q + " " + t.text, t.title, "discussions", "th-" + t.id); });
    D.recent.forEach(function (t) { add(t.text, t.title, "discussions", "rec-" + t.id); });
    D.glossary.forEach(function (g) { add(g[1], g[0], "glossary", "term-" + slug(g[0])); });
  }
  var qi = document.getElementById("q"), results = document.getElementById("results"), hits = [], hi = 0;
  function runSearch() {
    if (!INDEX) buildIndex();
    var q = qi.value.trim().toLowerCase();
    if (q.length < 2) { results.hidden = true; return; }
    var words = q.split(/\s+/);
    hits = INDEX.map(function (x) {
      var score = 0;
      for (var i = 0; i < words.length; i++) { var k = x.s.indexOf(words[i]); if (k < 0) return null; score += k < x.l.length ? 3 : 1; }
      return { x: x, score: score + (x.l.toLowerCase().indexOf(q) >= 0 ? 5 : 0) };
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score; }).slice(0, 8).map(function (o) { return o.x; });
    hi = 0;
    results.innerHTML = hits.length ? hits.map(function (x, i) {
      var snip = "";
      if (x.t) { var k = Math.max(0, x.t.toLowerCase().indexOf(words[0]) - 30); snip = (k ? "…" : "") + x.t.slice(k, k + 90) + "…"; }
      return '<button type="button" class="hit' + (i === 0 ? " on" : "") + '" data-hit="' + i + '"><span class="hp">' + esc(TITLES[x.p]) + '</span><span class="hl">' + esc(x.l) + "</span>" + (snip ? '<span class="hs">' + esc(snip) + "</span>" : "") + "</button>";
    }).join("") : '<div class="nohit">No matches</div>';
    results.hidden = false;
  }
  function goHit(i) {
    var x = hits[i];
    if (!x) return;
    results.hidden = true; qi.value = ""; qi.blur();
    location.hash = "#/" + x.p + (x.i ? "/" + x.i : "");
  }
  qi.addEventListener("input", runSearch);
  qi.addEventListener("focus", function () { if (qi.value.trim().length >= 2) runSearch(); });
  qi.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { results.hidden = true; qi.blur(); return; }
    if (results.hidden) return;
    var btns = results.querySelectorAll(".hit");
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      if (!btns.length) return;
      hi = (hi + (e.key === "ArrowDown" ? 1 : btns.length - 1)) % btns.length;
      [].forEach.call(btns, function (b, i) { b.classList.toggle("on", i === hi); });
    } else if (e.key === "Enter") { e.preventDefault(); goHit(hi); }
  });

  /* ================================================================ router */
  function render(page, sub) {
    CMAP = {}; CLIST = [];
    var html;
    switch (page) {
      case "overview": html = pageOverview(); break;
      case "problem": html = pageProblem(); break;
      case "how": html = pageHow(); break;
      case "story": html = pageStory(); break;
      case "measured": html = pageMeasured(); break;
      case "design": html = pageDesign(); break;
      case "methods": html = pageMethods(); break;
      case "evaluation": html = pageEvaluation(); break;
      case "literature": html = pageLiterature(); break;
      case "facts": html = pageFacts(); break;
      case "references": html = pageReferences(); break;
      case "roadmap": html = pageRoadmap(/^m\d$/.test(sub) ? sub.toUpperCase() : "M1"); break;
      case "risks": html = pageRisks(); break;
      case "discussions": html = pageDiscussions(); break;
      case "documents": html = pageDocuments(); break;
      case "glossary": html = pageGlossary(); break;
      default: html = pageStart();
    }
    var tail = page === "glossary" ? "" : null;
    main.innerHTML = '<div class="enter">' + html + '<div id="refs-tail"></div></div>';
    if (page === "how") drawWalk();
    if (page === "methods") drawBars(0);
    if (page === "literature") drawPapers();
    if (page === "facts") drawFacts();
    if (page === "glossary") drawGloss();
    if (page === "roadmap") { drawMilestone(/^m\d$/.test(sub) ? sub.toUpperCase() : "M1"); drawGhBar(); }
    if (page !== "references") document.getElementById("refs-tail").innerHTML = refsBlock();
    if (page !== "glossary" && page !== "references" && page !== "facts") glossify(main);
    return tail;
  }
  function renderNav(page) {
    document.getElementById("nav").innerHTML = D.nav.map(function (g) {
      return '<div class="nav-group"><div class="nav-label">' + esc(g[0]) + "</div>" + g[1].map(function (i) {
        return '<a class="nav-item" href="#/' + i[0] + '"' + (i[0] === page ? ' aria-current="page"' : "") + ">" + esc(i[1]) + "</a>";
      }).join("") + "</div>";
    }).join("");
  }
  function route() {
    var r = routeParts();
    hideTip();
    results.hidden = true;
    if (r.page !== current) {
      closePop(true);
      current = r.page;
      renderNav(r.page);
      render(r.page, r.sub);
      document.title = TITLES[r.page] + " · ARSS review console";
      document.getElementById("topbar-title").textContent = TITLES[r.page];
      window.scrollTo(0, 0);
      main.focus({ preventScroll: true });
    } else if (r.page === "roadmap" && /^m\d$/.test(r.sub)) {
      closePop(true);
      drawMilestone(r.sub.toUpperCase(), true);
    }
    closeMenu();
    if (r.item) {
      var c = r.item.indexOf("cite-") === 0 ? citeContent(r.item.slice(5)) : itemContent(r.item);
      if (c) openPop(c, document.querySelector('[data-pop="' + r.item + '"]'));
      else history.replaceState(null, "", "#/" + r.page);
    } else if (popOpen) closePop(true);
  }

  /* ================================================================ events */
  document.addEventListener("click", function (e) {
    var t = e.target.closest("button, a");
    if (!tip.hidden && !(t && t.classList.contains("term")) && !e.target.closest("#tip")) hideTip();
    if (!results.hidden && !e.target.closest(".searchwrap")) results.hidden = true;
    if (!t) return;
    if (t.classList.contains("term")) { showTip(t); return; }
    if (t.dataset.hit != null) { goHit(+t.dataset.hit); return; }
    if (t.dataset.zoom) { zoom(parseFloat(t.dataset.zoom)); return; }
    if (t.dataset.gh === "connect") { connectPop(t); return; }
    if (t.dataset.gh === "save") { connect(); return; }
    if (t.dataset.gh === "disconnect") { clearToken(); drawGhBar(); toast("Disconnected. Your token was removed from this browser."); return; }
    if (t.dataset.ck) {
      var cc = citeContent(t.dataset.ck);
      if (!cc) return;
      if (!t.closest("#pop")) history.replaceState(null, "", "#/" + current + "/cite-" + t.dataset.ck);
      openPop(cc, t);
      return;
    }
    if (t.dataset.pop) {
      var c = itemContent(t.dataset.pop);
      if (!c) return;
      if (!t.closest("#pop")) history.replaceState(null, "", "#/" + current + "/" + t.dataset.pop);
      openPop(c, t);
      return;
    }
    if (t.closest("#pop")) { if (t.tagName === "A" && /^#\//.test(t.getAttribute("href") || "")) closePop(true); return; }
    if (t.dataset.jump) { e.preventDefault(); var j = document.getElementById(t.dataset.jump); if (j) j.scrollIntoView({ behavior: REDUCED ? "auto" : "smooth", block: "start" }); return; }
    if (t.dataset.more) { document.getElementById(t.dataset.more).classList.add("all"); t.remove(); return; }
    if (!main.contains(t)) return;
    if (t.closest("#walk")) { walkClick(t); return; }
    if (t.dataset.sc) { scenario(t.dataset.sc); return; }
    if (t.dataset.g) { [].forEach.call(document.querySelectorAll("[data-g]"), function (x) { x.setAttribute("aria-pressed", x === t); }); drawBars(parseFloat(t.dataset.g)); return; }
    if (t.dataset.lit) { LIT_FILTER = t.dataset.lit; [].forEach.call(document.querySelectorAll("[data-lit]"), function (x) { x.setAttribute("aria-pressed", x === t); }); drawPapers(); return; }
    if (t.dataset.upd) { saveUpdate(t.dataset.upd); return; }
    if (t.dataset.m) { history.replaceState(null, "", "#/roadmap/" + t.dataset.m.toLowerCase()); drawMilestone(t.dataset.m, true); }
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Enter" && e.target.id === "ghtok") { e.preventDefault(); connect(); } });
  main.addEventListener("input", function (e) {
    if (e.target.id === "fq") { FACT_Q = e.target.value; drawFacts(); }
    if (e.target.id === "gq") { GQ = e.target.value; drawGloss(); }
  });
  main.addEventListener("change", function (e) {
    if (e.target.id === "fsec") { FACT_SEC = e.target.value; drawFacts(); }
    var tr = e.target.closest("[data-wprow]");
    if (tr) rowChanged(tr);
  });
  document.getElementById("pop-close").addEventListener("click", function () { closePop(); });
  scrim.addEventListener("click", function () { closePop(); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { if (!tip.hidden) hideTip(); else if (popOpen) closePop(); else closeMenu(); }
    if (e.key === "Tab" && popOpen) {
      var f = pop.querySelectorAll("a[href], button:not([disabled])");
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
    var tag = document.activeElement && document.activeElement.tagName;
    if (e.key === "/" && tag !== "INPUT" && tag !== "SELECT" && !popOpen) { e.preventDefault(); openMenu(); qi.focus(); }
  });
  window.addEventListener("resize", hideTip);
  var side = document.getElementById("side"), menu = document.getElementById("menu"), mscrim = document.getElementById("mscrim");
  function openMenu() { if (window.innerWidth > 860) return; side.classList.add("open"); menu.setAttribute("aria-expanded", "true"); mscrim.hidden = false; }
  function closeMenu() { side.classList.remove("open"); menu.setAttribute("aria-expanded", "false"); mscrim.hidden = true; }
  menu.addEventListener("click", function () { if (side.classList.contains("open")) closeMenu(); else openMenu(); });
  mscrim.addEventListener("click", closeMenu);

  /* colour theme: Auto follows the operating system; a choice is remembered on this device */
  var themeMQ = window.matchMedia("(prefers-color-scheme: dark)");
  function themePref() { try { return localStorage.getItem("arss-theme") || "auto"; } catch (e) { return "auto"; } }
  function applyTheme(pref) {
    var dark = pref === "dark" || (pref === "auto" && themeMQ.matches);
    document.documentElement.setAttribute("data-theme", dark ? "dark" : "light");
    [].forEach.call(document.querySelectorAll("[data-theme-pick]"), function (b) { b.setAttribute("aria-pressed", String(b.dataset.themePick === pref)); });
  }
  document.querySelector(".theme").addEventListener("click", function (e) {
    var b = e.target.closest("[data-theme-pick]");
    if (!b) return;
    try { localStorage.setItem("arss-theme", b.dataset.themePick); } catch (err) { /* private mode: still apply */ }
    applyTheme(b.dataset.themePick);
  });
  if (themeMQ.addEventListener) themeMQ.addEventListener("change", function () { if (themePref() === "auto") applyTheme("auto"); });
  applyTheme(themePref());
  document.getElementById("built").textContent = "Updated " + fmtDate(D.built) + " " + D.built.slice(0, 4) + (D.commit ? " · " + D.commit : "");
  window.addEventListener("hashchange", route);
  route();
  scheduleLive(hasPending() ? 3000 : 60000);
})();
