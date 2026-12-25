"""Show the drafts in the Econ101 template. Usage: python make-preview.py KIT_FOLDER   (needs Markdown, pdflatex, pdftocairo)
Reads the *.md files here, writes only into preview/. No styles, scripts or layout of its own."""
import base64, html, json, re, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path
import markdown
HERE = Path(__file__).resolve().parent; KIT = Path(sys.argv[1]); SRC = KIT / "src"; OUT = HERE / "preview"
CH = [("Overview", ["index"]), ("Quick Start", ["lesson-0"]), ("Beginner", [f"lesson-1.{i}" for i in range(1, 15)]),
      ("Intermediate", [f"lesson-2.{i}" for i in range(1, 9)]), ("Advanced", [f"lesson-3.{i}" for i in range(1, 9)]),
      ("Examples", [f"project-{i}" for i in range(7)] + ["practice-homework", "practice-read"]),
      ("Templates", ["lookup-templates"]),
      ("Reference", ["lookup-" + x for x in "i-want something what-does symbols cheat installation from-word chinese check-ai glossary".split()])]
esc = html.escape
# ---------- formulas: LaTeX to MathML, for the commands these pages use
SYM = dict(l.split() for l in """alpha α|beta β|gamma γ|delta δ|varepsilon ε|epsilon ϵ|zeta ζ|eta η|theta θ|kappa κ|lambda λ|mu μ|nu ν|xi ξ|pi π|rho ρ|sigma σ|tau τ|phi ϕ|varphi φ|chi χ|psi ψ|omega ω|Gamma Γ|Delta Δ|Theta Θ|Lambda Λ|Xi Ξ|Pi Π|Sigma Σ|Phi Φ|Psi Ψ|Omega Ω|infty ∞|partial ∂|nabla ∇|emptyset ∅|ldots …|cdots ⋯|vdots ⋮|ddots ⋱|top ⊤""".split("|"))
OPS = dict(l.split() for l in """neq ≠|leq ≤|geq ≥|ll ≪|gg ≫|approx ≈|equiv ≡|sim ∼|propto ∝|succ ≻|succsim ≿|times ×|cdot ⋅|pm ±|mid ∣|perp ⟂|in ∈|notin ∉|subset ⊂|subseteq ⊆|cup ∪|cap ∩|forall ∀|exists ∃|neg ¬|setminus ∖|to →|Rightarrow ⇒|leftarrow ←|Leftrightarrow ⇔|uparrow ↑|downarrow ↓|mapsto ↦|longrightarrow ⟶|colon :|{ {|} }|lvert ||rvert ||lVert ‖|rVert ‖|sum ∑|prod ∏|int ∫""".replace("lvert |", "lvert BAR").replace("rvert |", "rvert BAR").split("|"))
OPS = {k: v.replace("BAR", "|") for k, v in OPS.items()}
SP = {",": ".17em", ";": ".28em", "!": "-.17em", "quad": "1em", "qquad": "2em", " ": ".3em"}
FUN = "log ln exp max min lim Pr".split()
ACC = {"hat": "^", "bar": "¯", "tilde": "~", "dot": "˙", "widehat": "^", "overline": "¯"}
def style(s, kind):
    out = ""
    for c in s:
        n = {"b": "MATHEMATICAL BOLD ", "c": "MATHEMATICAL SCRIPT ", "d": "MATHEMATICAL DOUBLE-STRUCK "}[kind]
        name = unicodedata.name(c, "")
        if c == "1": out += {"b": "𝟏"}[kind]; continue
        m = re.match(r"(LATIN|GREEK) (CAPITAL|SMALL) LETTER (.+)", name)
        if not m: out += c; continue
        try: out += unicodedata.lookup(n + m[2] + " " + m[3])
        except KeyError: out += unicodedata.lookup({"c": "SCRIPT ", "d": "DOUBLE-STRUCK "}[kind] + m[2] + " " + m[3])
    return out
def mathml(tex, display=False):
    tok = re.findall(r"\\[A-Za-z]+\*?|\\.|\d+(?:\.\d+)?|\s+|.", tex); p = [0]
    raw = lambda: "".join(iter_group())
    def ws():
        while p[0] < len(tok) and tok[p[0]].isspace(): p[0] += 1
    def iter_group():
        ws(); assert tok[p[0]] == "{", tex; p[0] += 1; d = 1; out = []
        while True:
            t = tok[p[0]]; p[0] += 1
            d += (t == "{") - (t == "}")
            if not d: return out
            out.append(t)
    def row(stop):
        out = []
        while True:
            ws()
            if p[0] >= len(tok) or tok[p[0]] in stop: return "<mrow>" + "".join(out) + "</mrow>"
            base = atom(); sub = sup = None
            while True:
                ws(); t = tok[p[0]] if p[0] < len(tok) else ""
                if t in ("_", "^") and t:
                    p[0] += 1; ws(); x = tok[p[0]]
                    if x.isdigit() and len(x) > 1: tok[p[0]:p[0] + 1] = [x[0], x[1:]]  # without braces, only one digit
                    if t == "_": sub = atom()
                    else: sup = atom()
                elif t == "'": p[0] += 1; sup = "<mo>′</mo>"
                else: break
            under = display and re.search(r"max|min|lim|∑|∏", base) and "<msub" not in base
            if sub and sup: base = f"<munderover>{base}{sub}{sup}</munderover>" if under else f"<msubsup>{base}{sub}{sup}</msubsup>"
            elif sub: base = f"<munder>{base}{sub}</munder>" if under else f"<msub>{base}{sub}</msub>"
            elif sup: base = f"<msup>{base}{sup}</msup>"
            out.append(base)
    def group():
        ws()
        if tok[p[0]] == "{":
            p[0] += 1; r = row(["}"]); p[0] += 1; return r
        return atom()
    def atom():
        ws(); t = tok[p[0]]
        if t == "{": return group()
        p[0] += 1
        if t[0] != "\\":
            if t[0].isdigit(): return f"<mn>{t}</mn>"
            if t.isalpha(): return f"<mi>{t}</mi>"
            return f'<mo{" stretchy=\"false\"" if t in "()[]|" else ""}>{esc({"-": "−", "*": "∗"}.get(t, t))}</mo>'
        c = t[1:]
        if c in SP: return f'<mspace width="{SP[c]}"/>'
        if c in FUN: return f"<mi>{c}</mi><mspace width=\".17em\"/>" if tok[p[0]:p[0]+1] and tok[p[0]].isspace() else f"<mi>{c}</mi>"
        if c in SYM: return f"<mi{' mathvariant=\"normal\"' if c[0].isupper() else ''}>{SYM[c]}</mi>"
        if c in OPS: return f'<mo stretchy="false">{OPS[c]}</mo>'
        if c == "frac": a = group(); return f"<mfrac>{a}{group()}</mfrac>"
        if c == "sqrt":
            if tok[p[0]] == "[":
                p[0] += 1; n = row(["]"]); p[0] += 1; return f"<mroot>{group()}{n}</mroot>"
            return f"<msqrt>{group()}</msqrt>"
        if c in ACC: return f'<mover accent="true">{group()}<mo stretchy="{"true" if c in ("widehat", "overline") else "false"}">{ACC[c]}</mo></mover>'
        if c in ("mathbf", "boldsymbol", "mathcal", "mathbb"):
            s = "".join(SYM.get(x[1:], x) if x[0] == "\\" else x for x in iter_group())
            return f"<mi>{style(s, {'mathbf': 'b', 'boldsymbol': 'b', 'mathcal': 'c', 'mathbb': 'd'}[c])}</mi>"
        if c == "text":
            parts = re.split(r"\$(.+?)\$", raw())
            return "<mrow>" + "".join(mathml(x).replace("<math>", "").replace("</math>", "") if i % 2 else f"<mtext>{esc(x).replace(' ', chr(160))}</mtext>" for i, x in enumerate(parts) if x) + "</mrow>"
        if c in ("operatorname", "operatorname*"): return f"<mi>{raw().replace(chr(92) + ',', chr(8201))}</mi>"
        if c == "xrightarrow": return f"<mover><mo>⟶</mo>{group()}</mover>"
        if c == "left":
            a = tok[p[0]]; p[0] += 1; r = row(["\\right"]); p[0] += 1; b = tok[p[0]]; p[0] += 1
            return f"<mrow><mo>{a}</mo>{r}<mo>{b}</mo></mrow>"
        if c == "begin":
            env = raw(); rows = [[]]
            while True:
                rows[-1].append(row(["&", "\\\\", "\\end"])); e = tok[p[0]]; p[0] += 1
                if e == "\\\\": rows.append([])
                if e == "\\end": raw(); break
            al = ' columnalign="right left"' if env == "aligned" else ' columnalign="left left"' if env == "cases" else ""
            t = f"<mtable{al}>" + "".join("<mtr>" + "".join(f"<mtd>{x}</mtd>" for x in r) + "</mtr>" for r in rows) + "</mtable>"
            l, r = {"cases": ("{", ""), "pmatrix": ("(", ")"), "aligned": ("", "")}[env]
            return "<mrow>" + (f"<mo>{l}</mo>" if l else "") + t + (f"<mo>{r}</mo>" if r else "") + "</mrow>"
        raise ValueError(f"unknown command {t} in {tex}")
    body = row([])
    return f'<math{" display=\"block\"" if display else ""}>{body}</math>'
# ---------- formulas in tables: real LaTeX output, so that every mark looks right
CELLS = []
def cell(m):
    c = m[0].strip()
    if not c.startswith("$") or "QHOLD" in c or "](" in c: return m[0]
    if c not in CELLS: CELLS.append(c)
    return f" ![{re.sub(r'[$]', '', c).replace(chr(92), chr(92) * 2).replace('[', chr(92) + '[').replace(']', chr(92) + ']').replace('_', chr(92) + '_').replace('*', chr(92) + '*')}](formulas/{CELLS.index(c) + 1}.svg) "
def draw(folder):
    folder.mkdir(); T = Path(tempfile.mkdtemp())
    page = lambda c: "\\setbox0\\hbox{" + re.sub(r"\*(\w+)\*", r"\\emph{\1}", c) + "}\\pdfpagewidth=\\dimexpr\\wd0+2pt\\pdfpageheight=\\dimexpr\\ht0+\\dp0+2pt\\shipout\\box0\n"
    (T / "f.tex").write_text("\\documentclass{article}\\usepackage{amsmath,amssymb}\\begin{document}\\pdfhorigin=1pt\\pdfvorigin=1pt\n" + "".join(map(page, CELLS)) + "\\end{document}")
    p = subprocess.run(["pdflatex", "-halt-on-error", "f.tex"], cwd=T, capture_output=True, text=True); assert p.returncode == 0, p.stdout[-800:]
    size = {}
    for i in range(1, len(CELLS) + 1):
        subprocess.run(["pdftocairo", "-svg", "-f", str(i), "-l", str(i), "f.pdf", str(folder / f"{i}.svg")], cwd=T, check=True)
        size[i] = float(re.search(r'width="([\d.]+)', (folder / f"{i}.svg").read_text())[1])
    return size
# ---------- one page
def md(t): return markdown.markdown(t, extensions=["tables", "sane_lists", "smarty"], extension_configs={"smarty": {"smart_dashes": False, "smart_ellipses": False}})
def slug(t): return re.sub(r"[^\w\- ]", "", t.lower()).strip().replace(" ", "-")
def convert(text):
    hold = []
    def keep(h, block=False):
        hold.append(h); k = f"QHOLD{len(hold) - 1}Q"; return f"\n\n{k}\n\n" if block else k
    n = [0]
    def fence(m):
        ind, lang, code = m[1], m[2], re.sub("^" + m[1], "", m[3], flags=re.M).rstrip("\n"); n[0] += 1
        label = {"latex": "LaTeX", "bibtex": "BibTeX", "bash": "Terminal", "text": "Text", "": "Text", "r": "R", "python": "Python", "stata": "Stata"}[lang.lower()]
        k = keep(f'<div class="code"><div class="codebar"><span>{label}</span><button data-copy="code{n[0]}">Copy code</button></div><pre id="code{n[0]}">{esc(code)}</pre></div>')
        return f"\n{ind}{k}\n"
    text = re.sub(r"^([ ]*)```(\w*)\n(.*?)^\1```$", fence, text, flags=re.S | re.M)
    text = re.sub(r"^<div data-econ-kit>.*?(?=\n\n|\Z)", lambda m: keep(m[0], True), text, flags=re.S | re.M)
    def codespan(m):
        c = m[2].strip() if m[2].startswith("`") or m[1] != "`" else m[2]
        return keep(f"<code>{esc(c.replace(chr(92) + '|', '|'))}</code>")
    text = re.sub(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", codespan, text)
    text = re.sub(r"^\|.*\|$", lambda m: re.sub(r"(?<=\|)[^|]+(?=\|)", cell, m[0]), text, flags=re.M)
    text = re.sub(r"^\$\$(.+?)\$\$$", lambda m: keep(f'<div class="eqn">{mathml(m[1], True)}</div>', True), text, flags=re.S | re.M)
    text = re.sub(r"(?<!\\)\$((?:\\text\{[^}]*\}|[^$\n])+)\$", lambda m: keep(mathml(m[1])), text)
    def restore(h):
        while "QHOLD" in h:
            h = re.sub(r"<p>\s*QHOLD(\d+)Q\s*</p>", lambda m: hold[int(m[1])] if hold[int(m[1])].startswith(("<div", "<details", "<blockquote")) else f"<p>{hold[int(m[1])]}</p>", h)
            h = re.sub(r"QHOLD(\d+)Q", lambda m: hold[int(m[1])], h)
        return h
    text = re.sub(r"<details>\s*<summary>(.*?)</summary>(.*?)</details>", lambda m: keep(f"<details><summary>{md(m[1])[3:-4]}</summary>{md(m[2])}</details>", True), text, flags=re.S)
    def rule(m):
        return keep(f'<blockquote><p><strong>Rule {m[1]}. {md(m[2])[3:-4]}{"" if m[2][-1] in ":?" else "."}</strong> {md(m[3])[3:-4]}</p></blockquote>', True)
    text = re.sub(r"^> \*\*Rule (\d)\. (.+?)\.?\*\*[ ]*(.*)$", rule, text, flags=re.M)
    title, rest = re.match(r"# ([^\n]*)\n(.*)", text, re.S).groups()
    note = re.match(r"\*Draft for review\. Not published\.\s*([^*]*)\*(?: · ([^\n]*))?\n(.*)", rest.lstrip("\n"), re.S)
    rest = note[3]
    parts = re.split(r"^## (.*)$", rest, flags=re.M)
    head = ""
    for b in [x.strip() for x in re.split(r"\n\s*\n", parts[0]) if x.strip()]:
        links = re.fullmatch(r"(?:\*\*Jump to:\*\* )?((?:\[[^\]]+\]\([^)]+\)(?: · )?)+)", b)
        if links: head += '<p class="need">' + md(links[1].replace(" · ", " "))[3:-4] + "</p>"
        else:
            b = re.sub(r"^\*\*In short:\*\* (\w)", lambda m: m[1].upper(), b)
            x = md(b); assert x.startswith("<p>") and x.count("<p>") == 1, x
            head += '<p class="lede">' + x[3:]
    if note[1]: head += f'<p class="cap">{md(note[1])[3:-4]}</p>'
    if note[2]: head += '<p class="need">' + md(note[2])[3:-4] + "</p>"
    seen = {}
    plain = lambda t: html.unescape(re.sub(r"<[^>]+>", "", restore(md(t))))
    def uid(t):
        s = slug(plain(t)); seen[s] = seen.get(s, -1) + 1; return s + (f"-{seen[s]}" if seen[s] else "")
    body, links = "", []
    for h, c in zip(parts[1::2], parts[2::2]):
        i = uid(h); t = md(h)[3:-4]
        c = re.sub(r"^### (.*)$", lambda m: f'\n\n{keep(f"<h3 id={chr(34)}{uid(m[1])}{chr(34)}>{md(m[1])[3:-4]}</h3>".replace("<h3", "<h3"))}\n\n', c, flags=re.M)
        body += f'<section id="{i}">\n<h2>{t}</h2>\n{md(c)}\n</section>\n'; links.append((i, plain(h)))
    out = [restore(x) for x in (md(title)[3:-4], head, body)]
    out = [re.sub(r"<p>(<h3.*?</h3>)</p>", r"\1", x) for x in out]
    return (*out, links)
files = {}
for c, names in CH:
    for x in names:
        hit = [f for f in HERE.glob("*.md") if f.stem == x or f.stem.startswith(x + "-")]; assert len(hit) == 1, (x, hit)
        files[hit[0].stem] = c
missing = {f.stem for f in HERE.glob("*.md")} - set(files); assert not missing, missing
order = list(files); info = {}
for f in order: info[f] = convert((HERE / f"{f}.md").read_text())
def number(t):
    m = re.match(r"(\d(?:\.\d+)?) (.*)", t, re.S); return (m[1], m[2]) if m else ("", t)
def label(f):
    no, t = number(info[f][0]); return (f'<span class="no">{no}</span>' if no else "", t if f != "index" else "Overview")
read = lambda n: (SRC / n).read_text(encoding="utf-8")
def fonts():
    css = ""
    for p in sorted((KIT / "fonts").glob("*.woff2")):
        fam = {"source": "Source Serif 4", "jetbrains": "JetBrains Mono", "inter": "Inter"}[p.name.split("-")[0]]
        css += f'@font-face{{font-family:"{fam}";font-style:{"italic" if "italic" in p.name else "normal"};font-weight:200 800;font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()}) format("woff2")}}\n'
    return css
OUT.mkdir(exist_ok=True)
for p in OUT.iterdir(): shutil.rmtree(p) if p.is_dir() else p.unlink()
shutil.copytree(HERE / "images", OUT / "images"); shutil.copytree(HERE / "files", OUT / "files", ignore=shutil.ignore_patterns(".*"))
(OUT / "files/cheatsheets").mkdir()
for p in (HERE.parent / "02_LaTeX_Cheat_Sheets").glob("LaTeX_*"):
    if p.suffix in (".pdf", ".tex"): shutil.copy(p, OUT / "files/cheatsheets")
(OUT / "kit").mkdir()
(OUT / "kit/kit.css").write_text(fonts() + read("tokens.css") + read("base.css") + read("components.css"), encoding="utf-8")
(OUT / "kit/kit.js").write_text(read("reader.js") + "\n" + read("components.js"), encoding="utf-8")
logo = (KIT / "logo/econ101-logo.svg").read_text().strip().replace('role="img" aria-label="Econ101"', 'aria-hidden="true"')
icon = "data:image/svg+xml;base64," + base64.b64encode((KIT / "logo/favicon.svg").read_bytes()).decode()
SIZE = draw(OUT / "formulas")
def fixlinks(h):
    h = re.sub(r'src="formulas/(\d+)\.svg"', lambda m: f'src="formulas/{m[1]}.svg" width="{SIZE[int(m[1])] * 1.7:.0f}"', h)
    h = re.sub(r'href="([\w.\-]+)\.md(#[^"]*)?"', lambda m: f'href="{m[1]}.html{m[2] or ""}"', h)
    h = h.replace('href="../02_LaTeX_Cheat_Sheets/', 'href="files/cheatsheets/')
    return re.sub(r'<a (href="files/[^"]+\.(?:tex|zip|bib)")', r"<a \1 download", h)
for n, f in enumerate(order):
    title, head, body, links = info[f]; chap = files[f]; no, t = label(f)
    if f == "index":
        lists = "".join(f"<h3>{c}</h3><ul>" + "".join(f'<li><a href="{x}.html">{number(info[x][0])[0]} {number(info[x][0])[1]}</a></li>' for x in order if files[x] == c) + "</ul>" for c, _ in CH[1:])
        assert "<!-- contents -->" in body; body = body.replace("<!-- contents -->", lists)
    contents = "".join(f'<a href="#{i}">{esc(x)}</a>' for i, x in links)
    rail = '<p class="tool">LaTeX</p><p class="toolq">How do I write a paper in LaTeX?</p>\n<ol class="chapters plain">\n'
    for c, _ in CH:
        mine = [x for x in order if files[x] == c]
        if c != chap: rail += f'<li><a class="go" href="{mine[0]}.html">{c}</a></li>\n'; continue
        if len(mine) == 1: rail += f'<li class="now"><b>{c}</b><div id="links">{contents}</div></li>\n'; continue
        rail += f'<li class="now"><b>{c}</b><ol class="lessons">' + "".join(
            f'<li class="now">{label(x)[0]}<b>{label(x)[1]}</b><div id="links">{contents}</div></li>' if x == f else f'<li>{label(x)[0]}<a class="go" href="{x}.html">{label(x)[1]}</a></li>' for x in mine) + "</ol></li>\n"
    rail += "</ol>\n"
    step = lambda w, i: f'<span><small>{w}</small><a href="{order[i]}.html">{re.sub("<[^>]+>", "", label(order[i])[0])} {label(order[i])[1]}</a></span>' if 0 <= i < len(order) else "<span></span>"
    h1 = (no + " " if no else "") + number(title)[1]
    main = f'<header class="intro">\n<p class="crumbs"><a href="index.html">LaTeX</a> / {chap}</p>\n<h1>{h1}</h1>\n{head}\n</header>\n{body}<nav class="pager" aria-label="Lessons">{step("Previous", n - 1)}{step("Next", n + 1)}</nav>\n'
    page = read("starter.html").replace("<style>{{css}}</style>", '<link rel="stylesheet" href="kit/kit.css">').replace("<script>{{js}}</script>", '<script src="kit/kit.js"></script>')
    page = re.sub(r'<p class="tool">.*?(?=</nav></aside>)', lambda m: rail, page, flags=re.S)
    page = re.sub(r'(<main id="lesson">\n).*?(?=</main>)', lambda m: m[1] + main, page, flags=re.S)
    page = page.replace("[Page title]", esc(html.unescape(re.sub("<[^>]+>", "", title)))).replace("Try −99 or mean", "Try table or caption")
    for k, v in {**json.loads(read("icons.json")), "logo": logo, "favicon": icon}.items(): page = page.replace("{{" + k + "}}", v)
    page = fixlinks(page)
    left = re.findall(r"\{\{(?:css|js|contents|list|search|focus|print|logo|favicon)\}\}|QHOLD|\[Tool\]", page); assert not left, (f, left)
    (OUT / f"{f}.html").write_text(page, encoding="utf-8")
print(len(order), "pages")
