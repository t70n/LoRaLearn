/* LoRaLearn — a static viewer for the LoRaWAN mind map, its sheets and the flash cards.
 *
 * Runs on GitHub Pages with no build step: it fetches the repository's Markdown files and renders them in the
 * browser (marked + KaTeX for sheets, markmap for the mind map). Routes live in the URL hash:
 *   #/                             home
 *   #/map[/<sheet.md>[#id]]        mind map, optionally with a sheet open in the side panel
 *   #/doc/<file.md>[#id]           any Markdown file of the repository as a page
 *   #/quiz[?decks=..&levels=..&mode=..]   flash cards (progress kept in this browser)
 *   #/search?q=...                 full-text search over the mind-map sheets
 */
(() => {
  "use strict";

  const CFG = window.LORALEARN;
  const MAP_DIR = CFG.map.slice(0, CFG.map.lastIndexOf("/") + 1);
  const SUBJECTS = CFG.subjects;
  const LEVEL_EMOJI = { "🟢": 1, "🟡": 2, "🟠": 3, "🔴": 4 };
  const CARD_ID = "[A-Z][A-Z0-9]*-[A-Z][A-Z0-9]*-\\d+";
  const view = document.getElementById("view");

  // ---------------------------------------------------------------------------
  // Small utilities
  // ---------------------------------------------------------------------------

  const escapeHtml = (s) =>
    String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  const store = {
    get(key, fallback) {
      try {
        const raw = localStorage.getItem(key);
        return raw ? JSON.parse(raw) : fallback;
      } catch {
        return fallback;
      }
    },
    set(key, value) {
      try {
        localStorage.setItem(key, JSON.stringify(value));
      } catch {
        /* private mode or storage full: the session still works */
      }
    },
  };

  const textCache = new Map();
  function fetchText(path) {
    if (!textCache.has(path)) {
      const p = fetch(encodeURI(path)).then((r) => {
        if (!r.ok) throw new Error(`${r.status} ${r.statusText} — ${path}`);
        return r.text();
      });
      p.catch(() => textCache.delete(path));
      textCache.set(path, p);
    }
    return textCache.get(path);
  }

  /** Resolve a relative link against the path of the file that contains it. */
  function resolve(base, href) {
    const url = new URL(href, "https://site.invalid/" + base);
    return { path: decodeURIComponent(url.pathname.slice(1)), hash: decodeURIComponent(url.hash.slice(1)) };
  }

  /** GitHub-style heading anchor (the same rule as tools/site_tools.py). */
  const slugify = (text) =>
    text.trim().toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, "").replace(/\s/g, "-");

  const subjectOfPath = (path) => SUBJECTS.find((s) => path.startsWith(`${MAP_DIR}${s.dir}/`)) || null;
  const subjectById = (id) => SUBJECTS.find((s) => s.id === id) || null;

  function errorBox(err, path) {
    const local = location.protocol === "file:";
    return `<div class="notice error"><strong>Could not load ${escapeHtml(path || "the page")}.</strong><br>${escapeHtml(err.message || err)}
      ${local ? "<br>Browsers block local files: serve the folder, e.g. <code>python3 -m http.server</code>, then open <code>http://localhost:8000</code>." : ""}</div>`;
  }

  // ---------------------------------------------------------------------------
  // Markdown → HTML (marked + KaTeX), with links turned into site routes
  // ---------------------------------------------------------------------------

  const docRoute = (path, hash = "", mode = "doc") =>
    `#/${mode === "map" ? "map" : "doc"}/${path}${hash ? "#" + hash : ""}`;

  /** Where a Markdown link should go on the site. */
  function linkTarget(path, hash, mode) {
    if (path === CFG.map) return { href: "#/map" };
    const deck = path.match(/LoRaWAN-Flash_Cards\/([A-Z]+)-SelfTest-Questions\.md$/);
    if (deck && !hash) return { href: `#/quiz?decks=${deck[1]}` };
    if (path === CFG.cardsReadme && !hash && mode === "map") return { href: "#/quiz" };
    if (path.endsWith(".md")) return { href: docRoute(path, hash, mode), newTab: mode === "newtab" };
    return { href: encodeURI(path) + (hash ? "#" + hash : ""), newTab: true };
  }

  /** The site shows no emoji: level markers and ⭐ become text tags, nav arrows plain arrows, the rest goes. */
  const LEVEL_WORD = { "🟢": "Beginner", "🟡": "Intermediate", "🟠": "Advanced", "🔴": "Expert" };
  const PICTO = /(?![©®™])\p{Extended_Pictographic}\uFE0F?(?:\u200D\p{Extended_Pictographic}\uFE0F?)*/gu;
  const stripEmoji = (s) => s.replace(PICTO, "").replace(/\uFE0F/g, "").replace(/(\S)[ \t]{2,}(?=\S)/g, "$1 ");
  function professional(md) {
    return stripEmoji(
      md
        .replace(/<!-- nav:start -->/g, '<div class="sheet-nav">')
        .replace(/<!-- nav:end -->/g, "</div>")
        .replace(/🟢|🟡|🟠|🔴/gu, (m) => `<span class="lvl-tag lvl-${LEVEL_EMOJI[m]}">${LEVEL_WORD[m]}</span>`)
        .replace(/⭐\uFE0F?/gu, '<span class="tag">Beyond the book</span>')
        .replace(/✏\uFE0F?/gu, '<span class="tag">corrected</span>')
        .replace(/➕/gu, '<span class="tag">added</span>')
        .replace(/⬅\uFE0F?/gu, "←")
        .replace(/➡\uFE0F?/gu, "→")
        .replace(/✅|✔\uFE0F?/gu, "✓")
        .replace(/❌/gu, "✗")
    );
  }

  function renderMarkdown(md, base, mode = "doc") {
    md = professional(md);
    const stash = [];
    const keep = (kind, value) => `${kind}${stash.push(value) - 1}`;
    md = md.replace(/```[\s\S]*?```|`[^`\n]+`/g, (m) => keep("C", m)); // code first: no math inside code
    md = md.replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g, (m, block, inline) =>
      keep("M", { tex: block ?? inline, display: block != null }));
    md = md.replace(/C(\d+)/g, (m, i) => stash[+i]);
    let html = marked.parse(md, { gfm: true });
    html = html.replace(/M(\d+)/g, (m, i) => {
      const { tex, display } = stash[+i];
      try {
        return katex.renderToString(tex, { displayMode: display, throwOnError: false });
      } catch {
        return escapeHtml(tex);
      }
    });
    const root = document.createElement("div");
    root.className = "md";
    root.innerHTML = html;
    enhance(root, base, mode);
    return root;
  }

  function enhance(root, base, mode) {
    const seen = {};
    root.querySelectorAll("h1, h2, h3, h4, h5, h6").forEach((h) => {
      let id = slugify(h.textContent);
      if (id in seen) id = `${id}-${++seen[id]}`;
      else seen[id] = 0;
      h.id = id;
    });
    root.querySelectorAll("a[href]").forEach((a) => {
      const href = a.getAttribute("href");
      if (href.startsWith("#/")) return;
      if (/^[a-z][a-z0-9+.-]*:/i.test(href)) {
        a.target = "_blank";
        a.rel = "noopener";
        return;
      }
      const { path, hash } = href.startsWith("#") ? { path: base, hash: href.slice(1) } : resolve(base, href);
      const target = linkTarget(path, hash, mode);
      a.setAttribute("href", target.href);
      if (target.newTab) {
        a.target = "_blank";
        a.rel = "noopener";
      }
    });
    root.querySelectorAll("table").forEach((t) => {
      const wrap = document.createElement("div");
      wrap.className = "table-wrap";
      t.replaceWith(wrap);
      wrap.append(t);
    });
  }

  function scrollToAnchor(container, anchor) {
    const target = anchor && container.querySelector(`#${CSS.escape(anchor)}`);
    if (target) {
      target.scrollIntoView({ block: "start" });
      target.classList.add("flash");
      setTimeout(() => target.classList.remove("flash"), 1600);
    }
    return Boolean(target);
  }

  // ---------------------------------------------------------------------------
  // Router
  // ---------------------------------------------------------------------------

  function parseRoute() {
    let h = location.hash.slice(1) || "/";
    try {
      h = decodeURIComponent(h);
    } catch {
      /* keep it raw */
    }
    const [pathPart, ...rest] = h.split("#");
    const [route, query = ""] = pathPart.split("?");
    const parts = route.split("/").filter(Boolean);
    return { name: parts[0] || "home", path: parts.slice(1).join("/"), anchor: rest.join("#"), params: new URLSearchParams(query) };
  }

  async function router() {
    const r = parseRoute();
    document.querySelectorAll("[data-nav]").forEach((a) => a.classList.toggle("active", a.dataset.nav === r.name));
    document.body.classList.toggle("map-active", r.name === "map");
    if (r.name !== "map") mapState = null;
    try {
      if (r.name === "map") return await showMap(r);
      window.scrollTo(0, 0);
      if (r.name === "doc") return await showDoc(r);
      if (r.name === "quiz") return await showQuiz(r);
      if (r.name === "search") return await showSearch(r);
      return await showHome();
    } catch (err) {
      console.error(err);
      view.innerHTML = errorBox(err, r.path);
    }
  }

  // ---------------------------------------------------------------------------
  // Home
  // ---------------------------------------------------------------------------

  async function showHome() {
    document.title = `${CFG.title} — LoRaWAN mind map & flash cards`;
    const tiles = SUBJECTS.map(
      (s, i) => `
      <article class="tile">
        <div class="tile-head"><span class="tile-icon" aria-hidden="true">${String(i + 1).padStart(2, "0")}</span>
          <div><div class="tile-num">${escapeHtml(s.chapters)}</div><h3>${escapeHtml(s.name)}</h3></div></div>
        <p>${escapeHtml(s.blurb)}</p>
        <div class="tile-progress" data-deck="${s.id}"><div class="bar"><span></span></div><small>flash cards loading…</small></div>
        <div class="tile-actions">
          <a class="btn" href="#/doc/${MAP_DIR}${s.dir}/${s.id}_Overview.md">Study</a>
          <a class="btn ghost" href="#/map/${MAP_DIR}${s.dir}/${s.id}_Overview.md">Map</a>
          <a class="btn ghost" href="#/quiz?decks=${s.id}">Practise</a>
        </div>
      </article>`
    ).join("");
    view.innerHTML = `
      <section class="hero">
        <h1>LoRaWAN, from the first chirp to the dashboard</h1>
        <p class="lead">Every notion of <em>${escapeHtml(CFG.bookTitle)}</em>, as an interactive <strong>mind map</strong>,
          one-idea <strong>sheets</strong> with re-computed numbers, and <strong>flash cards</strong> at four levels,
          from beginner to expert (beyond the book).</p>
        <div class="hero-actions">
          <a class="btn big" href="#/map">Open the mind map</a>
          <a class="btn big ghost" href="#/doc/${CFG.startHere}">Start here</a>
          <a class="btn big ghost" href="#/quiz">Flash cards</a>
        </div>
        <ul class="quick">
          <li><a href="#/doc/${MAP_DIR}Formula_Sheet.md">Formula sheet</a></li>
          <li><a href="#/doc/${MAP_DIR}Acronyms.md">Acronyms</a></li>
          <li><a href="#/doc/${MAP_DIR}Updates_Since_2022.md">What changed since 2022</a></li>
          <li><a href="${encodeURI(CFG.book)}" target="_blank" rel="noopener">The book (PDF)</a></li>
        </ul>
      </section>
      <section>
        <h2 class="section-title">Nine subjects, in the book's order</h2>
        <div class="tiles">${tiles}</div>
      </section>
      <section class="levels-legend">
        ${Object.entries(CFG.levels).map(([lv, l]) => `<span class="lvl"><i class="dot lvl-${lv}"></i><strong>${l.name}</strong> — ${l.tests}</span>`).join("")}
      </section>`;
    // Fill in the flash-card progress of each subject.
    const progress = store.get(PROGRESS_KEY, {});
    for (const s of SUBJECTS) {
      loadDeck(s)
        .then(({ cards }) => {
          const box = view.querySelector(`.tile-progress[data-deck="${s.id}"]`);
          if (!box) return;
          const knew = cards.filter((c) => progress[c.id]?.result === "knew").length;
          const seen = cards.filter((c) => progress[c.id]).length;
          box.querySelector(".bar span").style.width = `${(100 * knew) / cards.length}%`;
          box.querySelector("small").textContent = `${cards.length} cards · ${knew} known · ${seen - knew} to review`;
        })
        .catch(() => {
          const box = view.querySelector(`.tile-progress[data-deck="${s.id}"] small`);
          if (box) box.textContent = "flash cards unavailable";
        });
    }
  }

  // ---------------------------------------------------------------------------
  // Mind map (+ side panel)
  // ---------------------------------------------------------------------------

  const MAP_LEVEL_KEY = "loralearn.mapLevel";
  let mapState = null; // { mm, data, wrapper, drawer }

  async function showMap(r) {
    if (!mapState || !view.contains(mapState.wrapper)) await buildMap();
    if (r.path) await openDrawer(r.path, r.anchor);
    else closeDrawer();
  }

  async function buildMap() {
    document.title = `Mind map — ${CFG.title}`;
    view.innerHTML = `
      <div class="map-view">
        <div class="map-canvas">
          <svg class="mindmap" aria-label="LoRaWAN mind map"></svg>
          <div class="map-toolbar" role="toolbar" aria-label="Mind map controls">
            <span class="tb-label">Show</span>
            <button type="button" data-level="2">Subjects</button>
            <button type="button" data-level="3">Sections</button>
            <button type="button" data-level="-1">Everything</button>
            <span class="tb-sep"></span>
            <button type="button" data-act="fit" title="Fit the map to the screen">Fit</button>
            <button type="button" data-act="in" aria-label="Zoom in">+</button>
            <button type="button" data-act="out" aria-label="Zoom out">−</button>
          </div>
          <p class="map-hint">Click a node’s circle to fold or unfold · click a title to open its sheet here · drag to move · scroll or pinch to zoom</p>
        </div>
        <aside class="drawer" hidden aria-label="Sheet"></aside>
      </div>`;
    const wrapper = view.querySelector(".map-view");
    const svg = wrapper.querySelector("svg");
    let md;
    try {
      md = await fetchText(CFG.map);
    } catch (err) {
      wrapper.querySelector(".map-canvas").innerHTML = errorBox(err, CFG.map);
      return;
    }
    // Sheet links open in the side panel; deck links open the flash cards.
    md = md.replace(/\]\((\.\.?\/[^)\s]+)\)/g, (m, href) => {
      const { path, hash } = resolve(CFG.map, href);
      return `](${linkTarget(path, hash, "map").href})`;
    });
    const { Transformer, Markmap, deriveOptions } = window.markmap;
    const { root, frontmatter } = new Transformer().transform(professional(md));
    const level = store.get(MAP_LEVEL_KEY, 3);
    const options = { ...deriveOptions(frontmatter?.markmap || {}), initialExpandLevel: level, maxWidth: 380, duration: 350, spacingVertical: 6 };
    const mm = Markmap.create(svg, options, structuredClone(root));
    mapState = { mm, data: root, options, wrapper, drawer: wrapper.querySelector(".drawer") };
    markLevel(level);

    wrapper.querySelector(".map-toolbar").addEventListener("click", async (e) => {
      const btn = e.target.closest("button");
      if (!btn) return;
      if (btn.dataset.level) {
        const lvl = +btn.dataset.level;
        store.set(MAP_LEVEL_KEY, lvl);
        markLevel(lvl);
        mm.setOptions({ initialExpandLevel: lvl });
        await mm.setData(structuredClone(mapState.data));
        mm.fit();
      } else if (btn.dataset.act === "fit") mm.fit();
      else if (btn.dataset.act === "in") mm.rescale(1.25);
      else if (btn.dataset.act === "out") mm.rescale(0.8);
    });
  }

  function markLevel(level) {
    mapState?.wrapper.querySelectorAll("[data-level]").forEach((b) => b.classList.toggle("active", +b.dataset.level === level));
  }

  async function openDrawer(path, anchor) {
    const { drawer, wrapper } = mapState;
    drawer.hidden = false;
    wrapper.classList.add("with-drawer");
    drawer.innerHTML = `
      <div class="drawer-head">
        <a class="btn small ghost" href="#/doc/${escapeHtml(path)}" title="Open as a full page">Full page</a>
        <a class="btn small ghost" href="#/map" aria-label="Close the sheet">Close</a>
      </div>
      <div class="drawer-body"><p class="muted">Loading…</p></div>`;
    const body = drawer.querySelector(".drawer-body");
    try {
      const md = await fetchText(path);
      body.replaceChildren(renderMarkdown(md, path, "map"));
      if (!scrollToAnchor(body, anchor)) body.scrollTop = 0;
      const h1 = body.querySelector("h1");
      document.title = `${h1 ? h1.textContent : path} — ${CFG.title}`;
    } catch (err) {
      body.innerHTML = errorBox(err, path);
    }
  }

  function closeDrawer() {
    if (!mapState) return;
    mapState.drawer.hidden = true;
    mapState.drawer.innerHTML = "";
    mapState.wrapper.classList.remove("with-drawer");
    document.title = `Mind map — ${CFG.title}`;
  }

  // ---------------------------------------------------------------------------
  // Document page
  // ---------------------------------------------------------------------------

  async function showDoc(r) {
    const path = r.path;
    const subject = subjectOfPath(path);
    const inMap = path.startsWith(MAP_DIR) && path !== CFG.map;
    view.innerHTML = `
      <div class="doc-layout">
        <nav class="crumbs" aria-label="Breadcrumb"></nav>
        <article class="doc"><p class="muted">Loading…</p></article>
        <aside class="toc" aria-label="On this page"></aside>
      </div>`;
    const article = view.querySelector(".doc");
    const crumbs = view.querySelector(".crumbs");
    let md;
    try {
      md = await fetchText(path);
    } catch (err) {
      article.innerHTML = errorBox(err, path);
      return;
    }
    const content = renderMarkdown(md, path, "doc");
    article.replaceChildren(content);
    const h1 = content.querySelector("h1");
    const title = h1 ? h1.textContent : path.split("/").pop();
    document.title = `${title} — ${CFG.title}`;

    const trail = [`<a href="#/">Home</a>`];
    if (subject) trail.push(`<a href="#/doc/${MAP_DIR}${subject.dir}/${subject.id}_Overview.md">${escapeHtml(subject.name)}</a>`);
    else if (path.startsWith(CFG.cardsDir)) trail.push(`<a href="#/doc/${CFG.cardsReadme}">Flash cards</a>`);
    trail.push(`<span>${escapeHtml(title.split(" — ")[0])}</span>`);
    const actions = [];
    if (inMap) actions.push(`<a class="btn small ghost" href="#/map/${escapeHtml(path)}">In the mind map</a>`);
    if (subject) actions.push(`<a class="btn small ghost" href="#/quiz?decks=${subject.id}">Practise ${subject.id}</a>`);
    actions.push(`<a class="btn small ghost" href="${encodeURI(path)}" target="_blank" rel="noopener" title="Raw Markdown">.md</a>`);
    crumbs.innerHTML = `<div class="trail">${trail.join('<span class="sep">›</span>')}</div><div class="crumb-actions">${actions.join("")}</div>`;

    const heads = [...content.querySelectorAll("h2")];
    if (heads.length > 2) {
      view.querySelector(".toc").innerHTML = `<div class="toc-title">On this page</div>` +
        heads.map((h) => `<a href="#/doc/${escapeHtml(path)}#${h.id}">${escapeHtml(h.textContent)}</a>`).join("");
    }
    if (!scrollToAnchor(article, r.anchor)) window.scrollTo(0, 0);
  }

  // ---------------------------------------------------------------------------
  // Flash cards
  // ---------------------------------------------------------------------------

  const PROGRESS_KEY = "loralearn.cards.v1";
  const QUIZ_KEY = "loralearn.quiz.v1";
  const deckCache = new Map();

  function loadDeck(subject) {
    if (!deckCache.has(subject.id)) {
      const p = (async () => {
        const qPath = `${CFG.cardsDir}${subject.id}-SelfTest-Questions.md`;
        const aPath = `${CFG.cardsDir}${subject.id}-SelfTest-Answers.md`;
        const [qmd, amd] = await Promise.all([fetchText(qPath), fetchText(aPath)]);
        return parseDeck(subject, qmd, parseAnswers(amd), qPath, aPath);
      })();
      p.catch(() => deckCache.delete(subject.id));
      deckCache.set(subject.id, p);
    }
    return deckCache.get(subject.id);
  }

  /** Same rules as flashcards.py: "**ID** 🟢 question" paragraphs, "### ID" answers. */
  function parseDeck(subject, md, answers, qPath, aPath) {
    const lines = md.split("\n");
    const cards = [];
    let section = "";
    let title = subject.name;
    const head = new RegExp(`^\\*\\*(${CARD_ID})\\*\\*\\s*(.*)$`);
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      if (line.startsWith("# ")) title = line.slice(2).split(": ").slice(1).join(": ") || title;
      else if (line.startsWith("## ")) section = line.slice(3).replace(/^\d+\.\s*/, "").trim();
      const m = line.match(head);
      if (!m) continue;
      const para = [m[2]];
      while (i + 1 < lines.length && lines[i + 1].trim()) para.push(lines[++i]);
      let text = para.join("\n");
      let level = 2;
      const lm = text.match(/^\s*(🟢|🟡|🟠|🔴)\s*/u);
      if (lm) {
        level = LEVEL_EMOJI[lm[1]];
        text = text.slice(lm[0].length);
      }
      text = text.replace(/\s*\[→ A\]\([^)]*\)\s*$/, "");
      const a = answers.get(m[1]) || { answer: "*(No answer found in the answers file.)*", review: "" };
      cards.push({ id: m[1], deck: subject.id, section, level, question: text, answer: a.answer, review: a.review, qPath, aPath });
    }
    return { title, cards };
  }

  function parseAnswers(md) {
    const lines = md.split("\n");
    const linkDef = /^\s{0,3}\[([^\]]+)\]:\s*(\S+)/;
    const refs = new Map();
    for (const line of lines) {
      const m = line.match(linkDef);
      if (m) refs.set(m[1].toLowerCase(), m[2]);
    }
    const inline = (s) =>
      s.replace(/\[((?:[^\[\]]|\[[^\]]*\])*)\]\[([^\]]*)\]/g, (all, text, ref) => {
        const url = refs.get((ref || text).toLowerCase());
        return url ? `[${text}](${url})` : all;
      });
    const answers = new Map();
    const start = new RegExp(`^###\\s+(${CARD_ID})\\s*$`);
    let current = null;
    let buf = [];
    let review = "";
    const flush = () => {
      if (current) answers.set(current, { answer: inline(buf.join("\n").trim()), review: inline(review) });
    };
    for (const line of lines) {
      const m = line.match(start);
      if (m) {
        flush();
        current = m[1];
        buf = [];
      } else if (line.startsWith("#") || line.trim() === "---") {
        flush();
        current = null;
        buf = [];
        if (line.startsWith("## ")) review = "";
      } else if (linkDef.test(line) || line.trimStart().startsWith("<!--")) {
        continue;
      } else if (current === null) {
        if (line.startsWith("📖")) review = line;
      } else {
        buf.push(line);
      }
    }
    flush();
    return answers;
  }

  let quiz = null; // the quiz session (lives while the quiz page is open)

  async function showQuiz(r) {
    document.title = `Flash cards — ${CFG.title}`;
    const saved = store.get(QUIZ_KEY, {});
    const fromUrl = (name) => (r.params.get(name) || "").split(",").filter(Boolean);
    const decks = fromUrl("decks").filter((d) => subjectById(d));
    const levels = fromUrl("levels").map(Number).filter((l) => l >= 1 && l <= 4);
    quiz = {
      decks: new Set(decks.length ? decks : saved.decks?.length ? saved.decks : [SUBJECTS[0].id]),
      levels: new Set(levels.length ? levels : saved.levels?.length ? saved.levels : [1, 2, 3, 4]),
      mode: r.params.get("mode") || saved.mode || "new",
      cards: [],
      current: null,
      revealed: false,
      done: new Set(),
      skipped: new Set(),
    };
    view.innerHTML = `
      <div class="quiz-layout">
        <aside class="quiz-panel" aria-label="Flash-card settings">
          <h2>Subjects</h2>
          <div class="deck-list"></div>
          <div class="row-btns"><button type="button" class="link" data-all="decks">all</button> · <button type="button" class="link" data-none="decks">none</button></div>
          <h2>Levels</h2>
          <div class="level-list"></div>
          <h2>Show</h2>
          <div class="mode-list">
            <label><input type="radio" name="mode" value="new"> New cards</label>
            <label><input type="radio" name="mode" value="missed"> Cards I missed</label>
            <label><input type="radio" name="mode" value="all"> All cards</label>
          </div>
          <div class="panel-foot">
            <button type="button" class="btn small ghost" data-act="reset">Reset progress…</button>
            <a class="btn small ghost" href="#/doc/${CFG.cardsReadme}">How it works</a>
          </div>
          <p class="muted small">Progress is stored in this browser only.</p>
        </aside>
        <section class="quiz-main">
          <div class="quiz-stats"></div>
          <div class="card-area"><p class="muted">Loading the decks…</p></div>
        </section>
      </div>`;
    const results = await Promise.allSettled(SUBJECTS.map(loadDeck));
    results.forEach((res, i) => {
      if (res.status === "fulfilled") quiz.cards.push(...res.value.cards);
      else console.warn("deck", SUBJECTS[i].id, res.reason);
    });
    if (!quiz.cards.length) {
      view.querySelector(".card-area").innerHTML = errorBox(results.find((x) => x.reason)?.reason || "no cards", CFG.cardsDir);
      return;
    }
    wireQuizPanel();
    renderQuizPanel();
    nextCard();
  }

  const progressOf = () => store.get(PROGRESS_KEY, {});
  const selection = () => quiz.cards.filter((c) => quiz.decks.has(c.deck) && quiz.levels.has(c.level));

  function saveQuizSettings() {
    const settings = { decks: [...quiz.decks], levels: [...quiz.levels], mode: quiz.mode };
    store.set(QUIZ_KEY, settings);
    const hash = `#/quiz?decks=${settings.decks.join(",")}&levels=${settings.levels.sort().join(",")}&mode=${settings.mode}`;
    history.replaceState(null, "", hash);
  }

  function wireQuizPanel() {
    const panel = view.querySelector(".quiz-panel");
    panel.addEventListener("change", (e) => {
      const t = e.target;
      if (t.name === "deck") t.checked ? quiz.decks.add(t.value) : quiz.decks.delete(t.value);
      else if (t.name === "level") t.checked ? quiz.levels.add(+t.value) : quiz.levels.delete(+t.value);
      else if (t.name === "mode") quiz.mode = t.value;
      else return;
      quiz.done.clear();
      saveQuizSettings();
      renderQuizPanel();
      nextCard();
    });
    panel.addEventListener("click", (e) => {
      const t = e.target.closest("button");
      if (!t) return;
      if (t.dataset.all === "decks") SUBJECTS.forEach((s) => quiz.decks.add(s.id));
      else if (t.dataset.none === "decks") quiz.decks.clear();
      else if (t.dataset.act === "reset") {
        const ids = selection().map((c) => c.id);
        if (!ids.length || !confirm(`Forget your answers for the ${ids.length} cards of the current selection?`)) return;
        const progress = progressOf();
        ids.forEach((id) => delete progress[id]);
        store.set(PROGRESS_KEY, progress);
        quiz.done.clear();
      } else return;
      saveQuizSettings();
      renderQuizPanel();
      nextCard();
    });
  }

  function renderQuizPanel() {
    const progress = progressOf();
    const panel = view.querySelector(".quiz-panel");
    panel.querySelector(".deck-list").innerHTML = SUBJECTS.map((s) => {
      const cards = quiz.cards.filter((c) => c.deck === s.id && quiz.levels.has(c.level));
      const knew = cards.filter((c) => progress[c.id]?.result === "knew").length;
      return `<label class="deck"><input type="checkbox" name="deck" value="${s.id}" ${quiz.decks.has(s.id) ? "checked" : ""}>
        <span class="deck-name"><b>${s.id}</b> ${escapeHtml(s.name)}</span><span class="count">${knew}/${cards.length}</span></label>`;
    }).join("");
    panel.querySelector(".level-list").innerHTML = Object.entries(CFG.levels).map(([lv, l]) => {
      const n = quiz.cards.filter((c) => quiz.decks.has(c.deck) && c.level === +lv).length;
      return `<label class="deck"><input type="checkbox" name="level" value="${lv}" ${quiz.levels.has(+lv) ? "checked" : ""}>
        <span class="deck-name"><i class="dot lvl-${lv}"></i>${l.name} <span class="muted small">${l.tests}</span></span><span class="count">${n}</span></label>`;
    }).join("");
    panel.querySelectorAll('input[name="mode"]').forEach((i) => (i.checked = i.value === quiz.mode));

    const sel = selection();
    const knew = sel.filter((c) => progress[c.id]?.result === "knew").length;
    const missed = sel.filter((c) => progress[c.id]?.result === "missed").length;
    const fresh = sel.length - knew - missed;
    const pct = (n) => (sel.length ? (100 * n) / sel.length : 0);
    view.querySelector(".quiz-stats").innerHTML = `
      <div class="stack-bar" title="known · missed · new">
        <span class="k" style="width:${pct(knew)}%"></span><span class="m" style="width:${pct(missed)}%"></span>
      </div>
      <div class="stats-text">${sel.length} cards selected · <span class="ok">${knew} known</span> · <span class="ko">${missed} missed</span> · ${fresh} new</div>`;
  }

  function pool() {
    const progress = progressOf();
    const sel = selection();
    let cards;
    if (quiz.mode === "new") cards = sel.filter((c) => !progress[c.id]);
    else if (quiz.mode === "missed") cards = sel.filter((c) => progress[c.id]?.result === "missed");
    else cards = sel;
    cards = cards.filter((c) => !quiz.done.has(c.id));
    const fresh = cards.filter((c) => !quiz.skipped.has(c.id));
    return fresh.length ? fresh : cards;
  }

  function nextCard() {
    const cards = pool();
    const area = view.querySelector(".card-area");
    quiz.revealed = false;
    if (!cards.length) {
      quiz.current = null;
      const msg = !selection().length
        ? "No cards selected: tick at least one subject and one level."
        : quiz.mode === "new"
          ? "You have answered every card of this selection. Switch to <b>Cards I missed</b> or <b>All cards</b>, or add subjects and levels."
          : quiz.mode === "missed"
            ? "No missed cards left in this selection."
            : "You went through every card of this selection in this session.";
      area.innerHTML = `<div class="notice">${msg}</div>`;
      return;
    }
    const others = cards.length > 1 ? cards.filter((c) => c.id !== quiz.current?.id) : cards;
    quiz.current = others[Math.floor(Math.random() * others.length)];
    renderCard();
  }

  function renderCard() {
    const c = quiz.current;
    const lvl = CFG.levels[c.level];
    const subject = subjectById(c.deck);
    const seen = progressOf()[c.id];
    const area = view.querySelector(".card-area");
    area.innerHTML = `
      <article class="card level-${c.level}">
        <header class="card-head">
          <span class="badge lvl-${c.level}">${lvl.name}</span>
          <span class="card-where">${escapeHtml(subject.name)} — ${escapeHtml(c.section)}</span>
          <a class="card-id" href="#/doc/${c.aPath}#${c.id.toLowerCase()}" target="_blank" rel="noopener" title="Open in the answers file">${c.id}</a>
          ${seen ? `<span class="seen ${seen.result}">${seen.result === "knew" ? "known" : "missed"} before</span>` : ""}
        </header>
        <div class="card-q"></div>
        <label class="my-answer"><span class="sr-only">Your answer</span>
          <textarea rows="3" placeholder="Write your answer first (not saved) — Ctrl+Enter to show the model answer"></textarea></label>
        <div class="card-actions">
          <button type="button" class="btn" data-act="reveal">Show answer <kbd>Space</kbd></button>
          <button type="button" class="btn ghost" data-act="skip">Skip for now <kbd>S</kbd></button>
        </div>
        <div class="card-a" hidden></div>
        <div class="card-grade" hidden>
          <button type="button" class="btn ok" data-act="knew">I knew it <kbd>K</kbd></button>
          <button type="button" class="btn ko" data-act="missed">I missed it <kbd>M</kbd></button>
        </div>
      </article>`;
    area.querySelector(".card-q").append(renderMarkdown(c.question, c.qPath, "newtab"));
    area.querySelector(".card").addEventListener("click", (e) => {
      const act = e.target.closest("button")?.dataset.act;
      if (act) quizAction(act);
    });
  }

  function quizAction(act) {
    if (!quiz?.current) return;
    const area = view.querySelector(".card-area");
    if (act === "reveal" && !quiz.revealed) {
      quiz.revealed = true;
      const a = area.querySelector(".card-a");
      a.hidden = false;
      a.replaceChildren(renderMarkdown(quiz.current.answer, quiz.current.aPath, "newtab"));
      if (quiz.current.review) {
        const rev = renderMarkdown(quiz.current.review, quiz.current.aPath, "newtab");
        rev.classList.add("review");
        a.append(rev);
      }
      area.querySelector(".card-actions [data-act=reveal]").hidden = true;
      area.querySelector(".card-grade").hidden = false;
    } else if ((act === "knew" || act === "missed") && quiz.revealed) {
      const progress = progressOf();
      const entry = progress[quiz.current.id] || { count: 0 };
      progress[quiz.current.id] = { result: act, count: entry.count + 1, last: new Date().toISOString().slice(0, 19) };
      store.set(PROGRESS_KEY, progress);
      quiz.done.add(quiz.current.id);
      renderQuizPanel();
      nextCard();
    } else if (act === "skip") {
      quiz.skipped.add(quiz.current.id);
      nextCard();
    }
  }

  document.addEventListener("keydown", (e) => {
    if (parseRoute().name !== "quiz" || !quiz?.current) return;
    const typing = e.target.matches?.("textarea, input");
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      quizAction("reveal");
      return;
    }
    if (typing) {
      if (e.key === "Escape") e.target.blur();
      return;
    }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const key = e.key.toLowerCase();
    if ((key === " " || key === "enter") && !quiz.revealed && !e.target.closest?.("a, button")) {
      e.preventDefault();
      quizAction("reveal");
    } else if (key === "k") quizAction("knew");
    else if (key === "m") quizAction("missed");
    else if (key === "s") quizAction("skip");
  });

  // ---------------------------------------------------------------------------
  // Search
  // ---------------------------------------------------------------------------

  let searchIndex = null;

  async function buildIndex() {
    const map = await fetchText(CFG.map);
    const paths = [...new Set([...map.matchAll(/\]\((\.\/[^)\s]+\.md)\)/g)].map((m) => resolve(CFG.map, m[1]).path))];
    const docs = await Promise.all(
      paths.map(async (path) => {
        const md = await fetchText(path).catch(() => "");
        const body = stripEmoji(md).replace(/<!-- (refs|nav):start -->[\s\S]*?<!-- \1:end -->/g, "");
        const title = (body.match(/^# (.+)$/m) || [, path])[1];
        const text = body
          .replace(/```[\s\S]*?```/g, " ")
          .replace(/<[^>]+>/g, " ")
          .replace(/!?\[([^\]]*)\]\([^)]*\)/g, "$1")
          .replace(/\[([^\]]*)\]\[[^\]]*\]/g, "$1")
          .replace(/[#*_`>|]/g, " ")
          .replace(/\s+/g, " ");
        return { path, title, text, lower: text.toLowerCase(), titleLower: title.toLowerCase(), subject: subjectOfPath(path) };
      })
    );
    return docs;
  }

  async function showSearch(r) {
    const q = (r.params.get("q") || "").trim();
    document.title = `Search: ${q} — ${CFG.title}`;
    const input = document.getElementById("search-input");
    if (input && input.value !== q) input.value = q;
    view.innerHTML = `<section class="search-page"><h1>Search</h1><p class="muted">Searching…</p></section>`;
    if (!searchIndex) searchIndex = buildIndex();
    const docs = await searchIndex;
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    const page = view.querySelector(".search-page");
    if (!terms.length) {
      page.innerHTML = `<h1>Search</h1><p class="muted">Type a term in the search box (e.g. <em>link budget</em>, <em>DevNonce</em>, <em>RX2</em>).</p>`;
      return;
    }
    const hits = docs
      .map((d) => {
        let score = 0;
        for (const t of terms) {
          const inTitle = d.titleLower.includes(t);
          const count = d.lower.split(t).length - 1;
          if (!inTitle && !count) return null;
          score += (inTitle ? 20 : 0) + Math.min(count, 10);
        }
        return { d, score };
      })
      .filter(Boolean)
      .sort((a, b) => b.score - a.score)
      .slice(0, 40);
    const mark = (s) => {
      let out = escapeHtml(s);
      for (const t of terms) out = out.replace(new RegExp(`(${t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "gi"), "<mark>$1</mark>");
      return out;
    };
    const snippet = (d) => {
      const i = Math.max(0, d.lower.indexOf(terms[0]));
      const start = Math.max(0, i - 90);
      return (start ? "…" : "") + d.text.slice(start, i + 160) + "…";
    };
    page.innerHTML = `<h1>Search: “${escapeHtml(q)}”</h1>
      <p class="muted">${hits.length ? `${hits.length} sheet${hits.length > 1 ? "s" : ""}` : "No sheet contains all these words."}</p>
      <ol class="results">${hits.map(({ d }) => `
        <li><a href="#/doc/${escapeHtml(d.path)}">${mark(d.title)}</a>
          <div class="where">${d.subject ? escapeHtml(d.subject.name) : "General"}</div>
          <p>${mark(snippet(d))}</p></li>`).join("")}</ol>`;
  }

  // ---------------------------------------------------------------------------
  // Theme and start-up
  // ---------------------------------------------------------------------------

  const THEME_KEY = "loralearn.theme";
  const THEMES = ["auto", "dark", "light"];
  const THEME_ICON = { auto: "Auto", dark: "Dark", light: "Light" };
  const darkQuery = window.matchMedia("(prefers-color-scheme: dark)");

  function applyTheme(theme) {
    const root = document.documentElement;
    if (theme === "auto") root.removeAttribute("data-theme");
    else root.setAttribute("data-theme", theme);
    root.classList.toggle("markmap-dark", theme === "dark" || (theme === "auto" && darkQuery.matches));
    const btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.textContent = THEME_ICON[theme];
      btn.title = `Theme: ${theme} (click to change)`;
    }
  }

  function start() {
    // The header wraps on small screens: keep --header-h equal to its real height (map and side panel use it).
    const header = document.querySelector(".topbar");
    const syncHeader = () => document.documentElement.style.setProperty("--header-h", `${header.offsetHeight}px`);
    new ResizeObserver(syncHeader).observe(header);
    syncHeader();
    let theme = store.get(THEME_KEY, "auto");
    applyTheme(theme);
    darkQuery.addEventListener?.("change", () => applyTheme(theme));
    document.getElementById("theme-toggle").addEventListener("click", () => {
      theme = THEMES[(THEMES.indexOf(theme) + 1) % THEMES.length];
      store.set(THEME_KEY, theme);
      applyTheme(theme);
    });
    document.getElementById("search-form").addEventListener("submit", (e) => {
      e.preventDefault();
      const q = document.getElementById("search-input").value.trim();
      if (q) location.hash = `#/search?q=${encodeURIComponent(q)}`;
    });
    const libs = { marked: window.marked, katex: window.katex, markmap: window.markmap?.Markmap };
    const missing = Object.keys(libs).filter((k) => !libs[k]);
    if (missing.length) {
      view.innerHTML = `<div class="notice error">Could not load ${missing.join(", ")} from the CDN. Check your connection and reload.</div>`;
      return;
    }
    window.addEventListener("hashchange", router);
    router();
  }

  start();
})();
