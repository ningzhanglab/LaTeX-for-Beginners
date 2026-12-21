/* Local helpers for the standalone course. No data leaves the browser.
 *
 * 1. The shared reader's search box matches page titles only. Here it also
 *    matches commands, error messages and page text from local files.
 *    The hub build marks its own reader with data-textbook; then this file
 *    leaves search alone.
 * 2. Math on handbook pages is typeset if MathJax can be loaded. If not, the
 *    LaTeX source stays readable.
 */
(() => {
  const script = document.currentScript;
  const root = new URL("..", script.src);

  // Lower-case only letters that are not part of a command name.
  const fold = (s) => s.replace(/\s+/g, " ").trim().toLowerCase();

  function rank(item, query) {
    const q = fold(query);
    const literal = (item.literals || []).map(fold);
    const names = [item.title, ...(item.aliases || [])].map(fold);
    const about = [item.summary, ...(item.topics || [])].map(fold);
    const command = q.replace(/^\\/, "");
    if (literal.includes(q)) return item.kind === "reference" || item.kind === "error" ? 100 : 98;
    if (literal.some((l) => l.replace(/^\\/, "") === command)) return 90;
    if (names.includes(q)) return 85;
    // A pasted log line contains the message, not the other way round.
    if (item.kind === "error" && literal.some((l) => l.length > 8 && q.includes(l))) return 80;
    if (q.length > 1 && literal.some((l) => l.includes(q))) return 70;
    if (q.length > 1 && names.some((n) => n.includes(q))) return 60;
    if (q.length > 1 && about.some((n) => n.includes(q))) return 40;
    const words = q.split(" ").filter((w) => w.length > 2);
    const all = names.concat(about).join(" ");
    if (words.length > 1 && words.every((w) => all.includes(w))) return 30;
    return 0;
  }

  let data;
  function load() {
    const json = (path) =>
      fetch(new URL(path, root)).then((r) => (r.ok ? r.json() : Promise.reject(r.status)));
    data ||= Promise.all([
      json("econ101.catalog.json").then((c) => c.items),
      json("search/search_index.json").then((s) => s.docs).catch(() => []),
    ]).catch((error) => {
      data = undefined;
      throw error;
    });
    return data;
  }

  const plain = (html) => {
    const doc = new DOMParser().parseFromString(html, "text/html");
    return doc.body.textContent || "";
  };

  async function search(query) {
    const [items, docs] = await load();
    const found = items
      .map((item) => ({ score: rank(item, query), path: item.path, title: item.title, kind: item.kind }))
      .filter((r) => r.score)
      .sort((a, b) => b.score - a.score);
    const seen = new Set(found.map((r) => r.path));
    const q = fold(query);
    if (q.length > 1 && found.length < 9) {
      for (const d of docs) {
        const title = plain(d.title);
        const text = fold(title + " " + plain(d.text));
        if (!text.includes(q) || seen.has(d.location)) continue;
        seen.add(d.location);
        found.push({ path: d.location, title, kind: "text" });
        if (found.length >= 9) break;
      }
    }
    return found.slice(0, 9);
  }

  const address = (path) => new URL(path.replace(/^index\.html/, "./"), root).href;

  function enhance() {
    if (document.querySelector("script[data-textbook]")) return;
    const shadow = document.querySelector("econ-reader")?.shadowRoot;
    const old = shadow?.querySelector("#q");
    if (!old) return;
    // A clone drops the title-only listeners, so only one search runs.
    const input = old.cloneNode();
    old.replaceWith(input);
    shadow.querySelector(".results")?.remove();
    input.placeholder = "Search commands and errors";
    input.setAttribute("aria-label", "Search this course: a topic, command or error message");
    input.autocomplete = "off";
    input.spellcheck = false;
    const box = document.createElement("div");
    box.className = "results";
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", "Search results");
    box.hidden = true;
    input.after(box);

    const line = (text, href, detail) => {
      const a = document.createElement("a");
      a.href = href;
      a.textContent = text;
      if (detail) {
        const small = document.createElement("small");
        small.textContent = " · " + detail;
        a.append(small);
      }
      return a;
    };
    const note = (text) => {
      const p = document.createElement("p");
      p.textContent = text;
      return p;
    };

    let turn = 0;
    async function show() {
      const query = input.value.trim();
      const mine = ++turn;
      if (!query) {
        box.hidden = true;
        return;
      }
      let nodes;
      try {
        const results = await search(query);
        nodes = results.map((r) => line(r.title, address(r.path), r.kind));
        if (!nodes.length)
          nodes = [note("No result for “" + query + "”. Try fewer words, or browse:"),
                   line("Topics", address("topics/")), line("Common errors", address("learn/troubleshooting/"))];
      } catch {
        nodes = [note("Search could not load. Browse instead:"),
                 line("Topics", address("topics/")), line("Commands A–Z", address("reference/commands/"))];
      }
      if (mine !== turn) return;
      box.replaceChildren(...nodes);
      box.hidden = false;
    }

    input.addEventListener("input", show);
    input.addEventListener("focus", show);
    const links = () => Array.from(box.querySelectorAll("a"));
    const move = (event) => {
      const list = links();
      const at = list.indexOf(shadow.activeElement);
      if (event.key === "Escape") {
        event.preventDefault(); // keep what was typed
        input.focus();
        turn++; // cancel a search started by that focus
        box.hidden = true;
      } else if (event.key === "ArrowDown" && list.length) {
        event.preventDefault();
        list[Math.min(at + 1, list.length - 1)].focus();
      } else if (event.key === "ArrowUp" && list.length) {
        event.preventDefault();
        at > 0 ? list[at - 1].focus() : input.focus();
      } else if (event.key === "Enter" && event.target === input) {
        list[0]?.click();
      }
    };
    input.addEventListener("keydown", move);
    box.addEventListener("keydown", move);
    box.addEventListener("click", () => (box.hidden = true));
    document.addEventListener("click", (e) => {
      if (e.target !== shadow.host) box.hidden = true;
    });

    const style = document.createElement("style");
    style.textContent =
      ".results{max-height:70vh;overflow:auto;min-width:min(340px,90vw)}" +
      ".results a{overflow-wrap:anywhere}.results small{opacity:.75}.results p{margin:8px 12px}";
    shadow.append(style);
  }

  // The reader groups pages by address. Here the course catalog decides the
  // groups, the order and the previous/next links, as the hub build will.
  async function arrange() {
    if (document.querySelector("script[data-textbook]")) return;
    const shadow = document.querySelector("econ-reader")?.shadowRoot;
    const library = shadow?.querySelector("#library");
    if (!library) return;
    const catalog = await fetch(new URL("econ101.catalog.json", root)).then((r) => r.json());
    const byId = new Map(catalog.items.map((i) => [i.id, i]));
    const items = (ids) => ids.map((id) => byId.get(id)).filter(Boolean);
    const pick = (test) => catalog.items.filter((i) => !i.path.includes("#") && test(i));
    const link = (path, text) => ({ path, title: text });
    const handbook = pick((i) => i.topics.includes("handbook"));
    const paths = [
      ["Beginner", items(catalog.paths.beginner)],
      ["Intermediate", items(catalog.paths.intermediate)],
      ["Advanced", items(catalog.paths.advanced)],
      ["Handbook", handbook],
    ];
    const groups = [
      ["Start", [link("index.html", "Overview"), link("learn/", "Choose a path"), link("go-deeper/", "Go Deeper")]],
      ...paths.slice(0, 3),
      ["Topics and reference", [
        link("topics/", "Topics A–Z"), link("cheatsheet/", "Cheat sheet"), link("reference/commands/", "Commands A–Z"),
        link("learn/troubleshooting/", "Common errors"), link("reference/glossary/", "Glossary"),
        link("setup/", "Setup"), link("downloads/", "Downloads"), link("resources/", "Find a resource"),
      ]],
      ["Examples", [link("examples/", "All examples"), link("examples/short-report/", "Short report"), link("templates/", "Templates")]],
      paths[3],
      ["About", [
        link("learn/path/", "One-week plan"), link("about/faq/", "FAQ"), link("about/license/", "License"),
        link("about/contributing/", "Contributing"), link("about/changelog/", "Changelog"),
      ]],
    ];

    let here = decodeURI(location.pathname.slice(root.pathname.length)).replace(/index\.html$/, "");
    const same = (path) => path.replace(/^index\.html$/, "") === here;
    const href = (path) => new URL(path.replace(/^index\.html/, "./"), root).href;
    const anchor = (path, text) => {
      const a = document.createElement("a");
      a.href = href(path);
      a.textContent = text;
      return a;
    };
    const el = (tag, name, text) => {
      const node = document.createElement(tag);
      if (name) node.className = name;
      if (text) node.textContent = text;
      return node;
    };

    const onpage = library.querySelector(".onpage");
    const units = groups.map(([label, entries], n) => {
      const unit = el("details", "unit");
      unit.open = entries.some((e) => same(e.path));
      const summary = el("summary");
      summary.append(el("span", "n", String(n + 1).padStart(2, "0")), label);
      const list = el("ul", "lessons");
      for (const entry of entries) {
        const li = el("li");
        const a = anchor(entry.path, entry.title.replace(/^Handbook /, ""));
        li.append(a);
        if (same(entry.path)) {
          a.setAttribute("aria-current", "page");
          if (onpage) li.append(onpage);
        }
        list.append(li);
      }
      unit.append(summary, list);
      return unit;
    });
    library.querySelectorAll("details.unit").forEach((d) => d.remove());
    const progress = library.querySelector(".prog");
    if (progress) progress.firstChild.textContent = "LaTeX course";
    library.append(...units);

    const route = paths.find(([, list]) => list.some((e) => same(e.path)));
    const at = route ? route[1].findIndex((e) => same(e.path)) : -1;
    const neighbours = () =>
      [[at - 1, "Previous ←"], [at + 1, "Continue →"]]
        .filter(([i]) => at >= 0 && route[1][i])
        .map(([i, label]) => {
          const a = anchor(route[1][i].path, "");
          a.append(el("small", "", label), el("b", "", route[1][i].title));
          return a;
        });
    for (const box of shadow.querySelectorAll(".m-connect")) {
      box.querySelectorAll("a").forEach((a) => a.remove());
      box.append(...neighbours());
      box.hidden = at < 0;
    }
    shadow.querySelector("#next")?.replaceChildren(...neighbours());

    const group = groups.find(([, list]) => list.some((e) => same(e.path)))?.[0] || "LaTeX";
    const kicker = shadow.querySelector("#opening .kicker");
    if (kicker)
      kicker.textContent = "LaTeX · " + (route ? route[0] + " " + (at + 1) + " of " + route[1].length : group);
    const label = shadow.querySelector("#opening .facts span:last-child");
    if (label) label.textContent = group;

    const nav = shadow.querySelector(".topnav");
    nav?.replaceChildren(
      ...[["learn/", "Learn"], ["topics/", "Topics"], ["resources/", "Reference"], ["examples/", "Examples"]].map(
        ([path, text]) => anchor(path, text)));

    // generic cards that do not describe this page
    shadow.querySelector(".m-views")?.remove();
    if (here === "") {
      const lede = shadow.querySelector("#opening .lede");
      if (lede) lede.textContent = "Which line of the source produced this part of the page?";
      const goals = shadow.querySelectorAll("#opening .box ol li");
      ["Change a sentence in a source file and find it in the PDF.",
       "Compile a short report and fix your first error."].forEach((text, i) => {
        if (goals[i]) goals[i].textContent = text;
      });
    }
  }

  function math() {
    if (!document.querySelector(".arithmatex") || window.MathJax) return;
    window.MathJax = {
      tex: {
        inlineMath: [["\\(", "\\)"]],
        displayMath: [["\\[", "\\]"]],
        macros: {
          E: "\\mathbb{E}", R: "\\mathbb{R}", Prob: "\\mathbb{P}",
          Var: "\\operatorname{Var}", Cov: "\\operatorname{Cov}", dd: "\\,\\mathrm{d}",
          plim: "\\operatorname{plim}", argmax: "\\operatorname*{arg\\,max}",
        },
      },
      options: { ignoreHtmlClass: ".*", processHtmlClass: "arithmatex" },
    };
    const tag = document.createElement("script");
    tag.src = "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js";
    tag.async = true;
    document.head.append(tag);
  }

  window.courseSearch = search; // used by scripts/check_pages.py
  const start = () => {
    enhance();
    arrange().catch(() => {}); // without the catalog the reader's own lists remain
    math();
  };
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", start, { once: true });
  else start();
})();
