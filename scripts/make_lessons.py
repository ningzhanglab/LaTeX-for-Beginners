"""Turn course/*.md into the lesson pages of the site.

mkdocs.yml runs this file after each build (on_post_build). It writes plain pages
without styles into site/; econ101.py and econ101.net put them into the template.

  econ101.catalog.json        address, title and place of every page ("source" is its text)
  course/old-addresses.json   earlier addresses that send readers to a new page
  course/formulas/            formulas inside tables, drawn by LaTeX and committed

After changing a formula in a table, run:  python3 scripts/make_lessons.py --formulas
(needs pdflatex and pdftocairo). Everything else needs only the package Markdown.
"""
import hashlib, html, json, posixpath, re, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path
import markdown
ROOT = Path(__file__).resolve().parent.parent
COURSE = ROOT / "course"
FORMULAS = COURSE / "formulas"
SCALE = 1.7  # LaTeX prints 10 pt letters; the page uses 17 px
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
            # The template has no raised signs (<msup>). Put such a formula in a table, where LaTeX draws it.
            assert not sup or under, ("raised sign outside a table", tex)
            if sub and sup: base = f"<munderover>{base}{sub}{sup}</munderover>"
            elif sub: base = f"<munder>{base}{sub}</munder>" if under else f"<msub>{base}{sub}</msub>"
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
CELLS = {}
def cell(m):
    c = m[0].strip()
    if not c.startswith("$") or "QHOLD" in c or "](" in c: return m[0]
    name = hashlib.sha256(c.encode()).hexdigest()[:12]
    CELLS[name] = c
    alt = re.sub(r"[$]", "", c).replace(chr(92), chr(92) * 2)
    for sign in "[]_*": alt = alt.replace(sign, chr(92) + sign)
    return f" ![{alt}](formulas/{name}.svg) "
def draw():
    """Draw the formulas that are new and delete the ones no page uses."""
    FORMULAS.mkdir(exist_ok=True)
    for f in FORMULAS.glob("*.svg"):
        if f.stem not in CELLS: f.unlink()
    todo = [n for n in CELLS if not (FORMULAS / f"{n}.svg").is_file()]
    if not todo: return
    with tempfile.TemporaryDirectory() as folder:
        page = lambda c: "\\setbox0\\hbox{" + re.sub(r"\*(\w+)\*", r"\\emph{\1}", c) + "}\\pdfpagewidth=\\dimexpr\\wd0+2pt\\pdfpageheight=\\dimexpr\\ht0+\\dp0+2pt\\shipout\\box0\n"
        Path(folder, "f.tex").write_text("\\documentclass{article}\\usepackage{amsmath,amssymb}\\begin{document}\\pdfhorigin=1pt\\pdfvorigin=1pt\n" + "".join(page(CELLS[n]) for n in todo) + "\\end{document}")
        p = subprocess.run(["pdflatex", "-halt-on-error", "f.tex"], cwd=folder, capture_output=True, text=True)
        assert p.returncode == 0, p.stdout[-800:]
        for i, n in enumerate(todo, 1):
            subprocess.run(["pdftocairo", "-svg", "-f", str(i), "-l", str(i), "f.pdf", "f.svg"], cwd=folder, check=True)
            svg = Path(folder, "f.svg").read_text()
            svg = re.sub(r'(<svg [^>]*?width=")([\d.]+)(?:pt)?(" height=")([\d.]+)(?:pt)?"', lambda m: f'{m[1]}{float(m[2]) * SCALE:.1f}{m[3]}{float(m[4]) * SCALE:.1f}"', svg, count=1)
            (FORMULAS / f"{n}.svg").write_text(svg)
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
    parts = re.split(r"^## (.*)$", rest, flags=re.M)
    lede, first = "", ""
    for b in [x.strip() for x in re.split(r"\n\s*\n", parts[0]) if x.strip()]:
        if re.fullmatch(r"\*[^*]+\*", b): first += f'<p class="cap">{md(b[1:-1])[3:-4]}</p>\n'; continue
        short = b.startswith("**In short:**")
        if short or not lede:
            # The template prints the opening as plain text, so a link there would be lost.
            assert "](" not in b, ("link in the opening", title); assert not lede, title
            lede = md(re.sub(r"^\*\*In short:\*\* (\w)", lambda m: m[1].upper(), b)); continue
        first += md(b) + "\n"
    seen = {}
    plain = lambda t: html.unescape(re.sub(r"<[^>]+>", "", restore(md(t))))
    def uid(t):
        s = slug(plain(t)); seen[s] = seen.get(s, -1) + 1; return s + (f"-{seen[s]}" if seen[s] else "")
    body = ""
    for n, (h, c) in enumerate(zip(parts[1::2], parts[2::2])):
        i = uid(h)
        c = re.sub(r"^### (.*)$", lambda m: f'\n\n{keep(f"<h3 id={chr(34)}{uid(m[1])}{chr(34)}>{md(m[1])[3:-4]}</h3>")}\n\n', c, flags=re.M)
        x = re.sub(r"<p>(<h3.*?</h3>)</p>", r"\1", restore((first if n == 0 else "") + md(c)))
        x = re.sub(r"<table>.*?</table>", lambda m: f'<div class="scroll">{m[0]}</div>', x, flags=re.S)
        x = re.sub(r"<li>(\s*<p>)?\[ \] ", lambda m: '<li class="task">' + (m[1] or "") + '<input type="checkbox"> ', x)
        body += f'<h2 id="{i}">{restore(md(h)[3:-4])}</h2>\n<div data-econ-kit>\n{x}\n</div>\n'
    return re.sub(r"^\d(\.\d+)? ", "", restore(md(title)[3:-4])), restore(lede), body
# ---------- all pages
CHAPTERS = [("quick", "Quick Start"), ("beginner", "Beginner"), ("intermediate", "Intermediate"), ("advanced", "Advanced"),
            ("examples", "Examples"), ("templates", "Templates"), ("reference", "Reference")]
def catalog(): return json.loads((ROOT / "econ101.catalog.json").read_text(encoding="utf-8"))
def numbers(data):
    """The template numbers the lessons: Quick Start 0, Beginner 1, and so on. Later chapters have none."""
    return {ident: f"{place}.{n}" for place, (key, _) in enumerate(CHAPTERS[:4]) for n, ident in enumerate(data["paths"][key], 1)}
def file_of(address): return address + "index.html" if address.endswith("/") else address
def build(site):
    data = catalog(); items = {i["id"]: i for i in data["items"]}
    lessons = [i for i in data["items"] if "source" in i]
    unlisted = {p.relative_to(ROOT).as_posix() for p in COURSE.glob("*.md")} - {i["source"] for i in lessons}
    assert not unlisted, ("not in the catalog", unlisted)
    number = numbers(data); named = {Path(i["source"]).name: number.get(i["id"], "") for i in lessons}
    where = {Path(i["source"]).name: i["path"] for i in lessons}
    for i in lessons:
        text = (ROOT / i["source"]).read_text(encoding="utf-8")
        for said, file in re.findall(r"\[(?:page )?(\d\.\d+)[^\]]*\]\(([\w.-]+\.md)", text) + re.findall(r"\A# (\d\.\d+) .*()", text):
            right = named[file] if file else number.get(i["id"])
            assert said == right, ("wrong lesson number", i["source"], said, right)
        title, lede, body = convert(text)
        name = html.unescape(re.sub(r"<[^>]+>", "", title))
        assert name == i["title"], ("the catalog has another title", i["id"], name)
        here = posixpath.dirname(file_of(i["path"]))
        to = lambda target: posixpath.relpath(target, here or ".")
        def page(target):
            if target == "index.html": return (to(".") + "/")
            return to(target) + ("/" if target.endswith("/") else "")
        def link(m):
            attr, target, anchor = m[1], m[2], m[3] or ""
            if re.match(r"[a-z]+:", target) or not target: return m[0]
            if target in where: new = page(where[target])
            elif target.startswith("../"): new = to("files/" + target[3:])
            elif target.startswith("files/"): new = to("files/course/" + target[6:])
            elif target.startswith(("images/", "formulas/")): new = to("assets/course-" + target)
            else: raise ValueError((i["source"], target))
            save = " download" if attr == "href" and re.search(r"\.(tex|zip|bib)$", target) else ""
            return f'{attr}="{new}{anchor}"{save}'
        # Only tags of the page: in listings, quotation marks and brackets are escaped.
        body = re.sub(r'\b(href|src)="([^"#]*)(#[^"]*)?"(?=[^<>]*>)', link, body)
        if "<!-- contents -->" in body:
            out = ""
            for key, label in CHAPTERS:
                rows = [items[x] for x in data["paths"][key]]
                out += f"<h3>{label}</h3><ul>" + "".join(f'<li><a href="{page(r["path"])}">{(number.get(r["id"], "") + " ").lstrip()}{esc(r["title"])}</a></li>' for r in rows if "source" in r) + "</ul>"
            body = body.replace("<!-- contents -->", out)
        assert "QHOLD" not in title + lede + body, i["id"]
        out = Path(site, file_of(i["path"])); out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{esc(name)}</title></head><body><main><article class="md-content__inner">
<h1>{title}</h1>
{lede.replace("<p>", "<p data-lede>", 1)}
{body}</article></main></body></html>
""", encoding="utf-8")
    for old, ident in json.loads((COURSE / "old-addresses.json").read_text()).items():
        target = items[ident]["path"]; here = old.rstrip("/")
        new = posixpath.relpath("." if target == "index.html" else target, here) + "/"
        out = Path(site, file_of(old)); assert not out.exists(), old
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{esc(items[ident]["title"])}</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={new}"></head>
<body><main><h1>This page has moved</h1><p><a href="{new}">{esc(items[ident]["title"])}</a></p></main></body></html>
""", encoding="utf-8")
    for src, dest in (("files", "files/course"), ("images", "assets/course-images"), ("formulas", "assets/course-formulas")):
        shutil.copytree(COURSE / src, Path(site, dest), dirs_exist_ok=True, ignore=shutil.ignore_patterns(".*"))
    lost = [n for n in CELLS if not (FORMULAS / f"{n}.svg").is_file()]
    assert not lost, "run: python3 scripts/make_lessons.py --formulas"
    print(len(lessons), "lesson pages written")
def on_post_build(config, **kwargs): build(config["site_dir"])
if __name__ == "__main__":
    if sys.argv[1:] != ["--formulas"]: sys.exit(__doc__)
    for i in catalog()["items"]:
        if "source" in i: convert((ROOT / i["source"]).read_text(encoding="utf-8"))
    draw(); print(len(CELLS), "formulas")
