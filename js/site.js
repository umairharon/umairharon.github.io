// Navigation menu (mobile) and publication rendering from data/publications.json
(function () {
  var toggle = document.querySelector(".nav-toggle");
  var links = document.querySelector(".nav-links");
  if (toggle && links) toggle.addEventListener("click", function () { links.classList.toggle("open"); });

  var full = document.getElementById("pub-list");
  var selected = document.getElementById("selected-pubs");
  if (!full && !selected) return;

  var ME = /^(Umair Haroon|U Haroon|H Umair)$/;
  var TYPE_LABEL = { "Journal": "Journal", "Conference": "Conference", "Workshop": "Workshop",
                     "Preprint": "Preprint", "Thesis": "Thesis", "Book chapter": "Chapter" };

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function authors(list) {
    return list.split(/,\s*/).map(function (a) {
      a = a.trim();
      return ME.test(a) ? "<b>" + esc(a) + "</b>" : esc(a);
    }).join(", ");
  }

  function thumb(p) {
    if (p.image) {
      return '<div class="thumb"><img loading="lazy" src="' + esc(p.image) + '" alt="Method overview of ' + esc(p.title) + '"></div>';
    }
    return '<div class="thumb placeholder"><div class="ph-type">' + esc(p.type || "Publication") +
           '</div><div class="ph-venue">' + esc(p.venue || "") + '</div><div class="ph-type" style="margin-top:4px">' +
           esc(p.year || "") + "</div></div>";
  }

  function card(p) {
    var links = p.links || {};
    var main = links.paper || links.arXiv || p.scholar;
    var l = "";
    Object.keys(links).forEach(function (k) {
      var label = k === "pdf" ? "PDF" : k === "paper" ? "Paper" : k.charAt(0).toUpperCase() + k.slice(1);
      if (k === "arXiv") label = "arXiv";
      l += '<a href="' + esc(links[k]) + '">' + esc(label) + "</a>";
    });
    l += '<a href="' + esc(p.scholar) + '">Scholar</a>';
    if (p.citations) l += '<span class="cites">Cited by ' + p.citations + "</span>";
    var badge = p.type ? '<span class="badge">' + esc(TYPE_LABEL[p.type] || p.type) + "</span>" : "";
    return '<div class="pub">' + thumb(p) + "<div>" +
      '<a class="title" href="' + esc(main) + '">' + esc(p.title) + "</a>" +
      '<div class="authors">' + authors(p.authors || "") + "</div>" +
      '<div class="venue">' + badge + esc(p.venue || "") + (p.year ? ", " + p.year : "") + "</div>" +
      (p.note ? '<div class="note">' + (/place|winner|runner/i.test(p.note) ? "🏆 " : "🎤 ") + esc(p.note) + "</div>" : "") +
      '<div class="links">' + l + "</div></div></div>";
  }

  function renderFull(pubs, filter) {
    var shown = pubs.filter(function (p) { return filter === "All" || p.type === filter || (filter === "Selected" && p.highlight); });
    var html = "", year = null;
    shown.forEach(function (p) {
      if (p.year !== year) { year = p.year; html += '<div class="year">' + esc(year || "Other") + "</div>"; }
      html += card(p);
    });
    full.innerHTML = html || "<p>No publications in this category.</p>";
  }

  // lightbox for figures
  var box = document.createElement("div");
  box.className = "lightbox";
  box.innerHTML = "<img alt=''>";
  document.body.appendChild(box);
  box.addEventListener("click", function () { box.classList.remove("open"); });
  document.addEventListener("click", function (e) {
    if (e.target.matches(".pub .thumb img")) {
      box.querySelector("img").src = e.target.src;
      box.classList.add("open");
    }
  });

  fetch("data/publications.json", { cache: "no-cache" })
    .then(function (r) { return r.json(); })
    .then(function (data) {
      var pubs = data.publications || [];
      if (selected) {
        selected.innerHTML = pubs.filter(function (p) { return p.highlight; }).map(card).join("");
      }
      if (full) {
        var s = data.stats || {};
        var st = document.getElementById("pub-stats");
        if (st && s.citations != null) {
          st.innerHTML =
            '<div class="stat"><b>' + pubs.length + "</b><span>Publications</span></div>" +
            '<div class="stat"><b>' + s.citations + "</b><span>Citations</span></div>" +
            '<div class="stat"><b>' + s.h_index + "</b><span>h-index</span></div>" +
            '<div class="stat"><b>' + s.i10_index + "</b><span>i10-index</span></div>";
        }
        var sync = document.getElementById("pub-sync");
        if (sync) sync.innerHTML = 'Synced automatically with <a href="' + esc(data.profile) + '">Google Scholar</a> · last update ' + esc(data.updated);

        var types = ["All", "Selected"];
        ["Journal", "Conference", "Workshop", "Preprint", "Book chapter", "Thesis"].forEach(function (t) {
          if (pubs.some(function (p) { return p.type === t; })) types.push(t);
        });
        var f = document.getElementById("pub-filters");
        f.innerHTML = types.map(function (t, i) {
          return '<button data-f="' + esc(t) + '"' + (i === 0 ? ' class="on"' : "") + ">" + esc(t === "Book chapter" ? "Chapters" : t) + "</button>";
        }).join("");
        f.addEventListener("click", function (e) {
          if (!e.target.dataset.f) return;
          f.querySelectorAll("button").forEach(function (b) { b.classList.toggle("on", b === e.target); });
          renderFull(pubs, e.target.dataset.f);
        });
        renderFull(pubs, "All");
      }
    })
    .catch(function () {
      var msg = '<p>Publications could not be loaded. See <a href="https://scholar.google.com/citations?user=F0oIOJQAAAAJ">Google Scholar</a>.</p>';
      if (full) full.innerHTML = msg;
      if (selected) selected.innerHTML = msg;
    });
})();
