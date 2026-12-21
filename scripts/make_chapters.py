"""Turn the handbook source into one web page per part.

    python3 scripts/make_chapters.py

Writes docs/learn/part-NN.md and docs/learn/index.md, which are committed.
Needs only poppler (pdfinfo) to read page numbers from the committed PDF.
The converter covers the macros this handbook uses. An unknown one stops the
run, so that no text disappears without notice.
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BOOK = ROOT / "01_LaTeX_Handbooks" / "LaTeX_Beginner_Handbook"
PDF_LINK = "../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf"

BLURBS = [
    "What LaTeX is, what compiling means, and the anatomy of a command, environment and package.",
    "Paragraphs, bold and italic, special characters, quotes and dashes, titles and abstracts, sections.",
    "Inline and display math, subscripts, Greek letters, fractions, sums, derivatives, matrices.",
    "Numbered and unnumbered equations, aligned derivations, long equations, and how to punctuate them.",
    "The small commands you will use constantly: spacing, nonbreaking spaces, alignment, delimiters, custom commands.",
    "More small commands beginners miss: lists, fraction sizes, absolute values, accents, dots.",
    "Showing code in your document, and referencing figures, tables and equations.",
    "From your first table to a paper-ready booktabs table with notes and panels.",
    "Including images, captions, subfigures, and float placement.",
    "Labels, footnotes, links, and natbib citations with a .bib file.",
    "Reusable patterns for real papers: title page, abstract, notation, theorems, results sections, tables from software.",
    "Appendices, splitting a paper into files, custom commands, draft notes, safe file names.",
    "The beginner error map and a step-by-step way to find what broke.",
    "Problem set, research paper and a multi-file skeleton requiring separate section files.",
    "Fast lookup tables, a ten-point pre-submission check, and a first-week plan.",
]
# environments whose appearance is the point: show the reader the PDF page
COMPILED = {"figure", "table", "abstract", "minipage", "assumption", "proposition",
            "proof", "lemma", "definition", "landscape", "threeparttable"}
MATH = {"equation", "equation*", "align", "align*", "gather*", "multline*"}
CHARS = {"_": "_", "&": "&", "%": "%", "#": "#", "$": "$", "{": "{", "}": "}"}


def balanced(s, i):
    """s[i] is '{'. Return (contents, index after the closing brace)."""
    depth, j = 0, i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        depth += {"{": 1, "}": -1}.get(s[j], 0)
        if depth == 0:
            return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced: " + s[i:i + 60])


def code_text(s):
    """Plain characters of the argument of \\code or \\texttt."""
    s = re.sub(r"\\textbackslash(\{\}| )?", "\x00", s)
    s = s.replace("\\^{}", "^").replace("\\~{}", "~").replace("\\textasciitilde{}", "~")
    s = s.replace("\\textasciitilde", "~").replace("\\textasciicircum{}", "^")
    s = s.replace("\\textasciicircum", "^").replace("\\LaTeX{}", "LaTeX").replace("\\LaTeX", "LaTeX")
    s = re.sub(r"\\([_&%#${}])", r"\1", s)
    s = s.replace("\\ ", " ")
    return s.replace("\x00", "\\")


def span(text):
    if not text:
        return ""
    ticks = "``" if "`" in text else "`"
    pad = " " if "`" in text else ""
    return ticks + pad + text + pad + ticks


def inline(s, where):
    """Convert running text. Code and math are set aside first."""
    saved = []

    def keep(text):
        saved.append(text)
        return "\x01%d\x02" % (len(saved) - 1)

    out, i = [], 0
    while i < len(s):
        verb = re.compile(r"\\(?:verb|lstinline)(.)(.*?)\1").match(s, i)
        if verb:
            out.append(keep(span(verb[2])))
            i = verb.end()
            continue
        macro = re.compile(r"\\(code|texttt|nolinkurl)\{").match(s, i)
        if macro:
            body, i = balanced(s, macro.end() - 1)
            out.append(keep(span(code_text(body))))
            continue
        if s.startswith("\\(", i):
            end = s.index("\\)", i)
            out.append(keep("\\(" + s[i + 2:end] + "\\)"))
            i = end + 2
            continue
        if s[i] == "$" and (i == 0 or s[i - 1] != "\\"):
            end = i + 1
            while s[end] != "$" or s[end - 1] == "\\":
                end += 1
            out.append(keep("\\(" + s[i + 1:end] + "\\)"))
            i = end + 1
            continue
        out.append(s[i])
        i += 1
    s = "".join(out)

    def wrap(name, left, right, s):
        while True:
            m = re.search(r"\\" + name + r"\{", s)
            if not m:
                return s
            body, end = balanced(s, m.end() - 1)
            s = s[:m.start()] + left + body.strip() + right + s[end:]

    # numbers and citations exist only in the compiled document
    s = re.sub(r"\\(eqref|ref|cref|Cref|pageref|citet|citep|cite)\*?(\[[^\]]*\])*\{[^}]*\}", "[see PDF]", s)
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"\\renewcommand\{[^}]*\}\{[^}]*\}", "", s)
    s = re.sub(r"\\(hspace|hphantom|phantom)\*?\{[^{}]*\}", " ", s)
    s = re.sub(r"\\(textcolor|rotatebox)\{[^}]*\}(?=\{)", "", s)
    s = re.sub(r"\\(raggedright|raggedleft|normalsize|newline|boxed)(?![a-zA-Z])\s*", " ", s)
    s = re.sub(r"\\(longrightarrow)(?![a-zA-Z])", "\u27f6", s).replace("\\;", " ")
    s = wrap("textbf", "**", "**", s)
    s = wrap("emph", "*", "*", s)
    s = wrap("textit", "*", "*", s)
    s = wrap("footnote", " (Footnote: ", ")", s)
    s = wrap("textsuperscript", "<sup>", "</sup>", s)
    s = wrap("url", "<", ">", s)
    s = re.sub(r"\\href\{([^}]*)\}\{([^}]*)\}", r"[\2](\1)", s)
    s = s.replace("``", "“").replace("''", "”").replace("---", "—").replace("--", "–")
    s = re.sub(r"(?<!\\)~", " ", s)
    s = re.sub(r"\\textbackslash(\{\}| )?", "&#92;", s)
    for name, text in [("LaTeX", "LaTeX"), ("TeX", "TeX"), ("ldots", "…"), ("S", "§"),
                       ("textasciitilde", "~"), ("textasciicircum", "^")]:
        s = re.sub(r"\\%s(?![a-zA-Z])(\{\}|\\ )?" % name, text + (" " if False else ""), s)
    s = re.sub(r"\\(noindent|par|medskip|smallskip|bigskip|clearpage|newpage|centering|small|footnotesize)(?![a-zA-Z])\s*", "", s)
    s = re.sub(r"\\vspace\*?\{[^}]*\}", "", s)
    s = re.sub(r"\\q?quad(?![a-zA-Z])\s*", "\u2003", s)
    s = s.replace("\\\\", " ").replace("\\ ", " ").replace("\\,", " ").replace("\\@", "")
    s = re.sub(r"\\([_&%#${}])", lambda m: "&#%d;" % ord(CHARS[m[1]]), s)
    left = re.search(r"\\[a-zA-Z]+|\\.", s)
    if left:
        raise ValueError("%s: unhandled %s in %r" % (where, left[0], s[:160]))
    s = s.replace("{}", "").replace("{", "").replace("}", "")
    return re.sub(r"\x01(\d+)\x02", lambda m: saved[int(m[1])], s)


def cells(row):
    """Split a table row at & outside braces, verb and math."""
    parts, depth, cur, i = [], 0, "", 0
    while i < len(row):
        verb = re.compile(r"\\verb(.)(.*?)\1").match(row, i)
        if verb:
            cur += verb[0]
            i = verb.end()
            continue
        c = row[i]
        if c == "\\":
            cur += row[i:i + 2]
            i += 2
            continue
        depth += {"{": 1, "}": -1}.get(c, 0)
        if c == "&" and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += c
        i += 1
    return parts + [cur]


def table(body, where):
    """A tabular or tabularx body as a Markdown table, or None if too complex."""
    if any(x in body for x in ("\\multicolumn", "\\multirow", "\\shortstack", "\\substack", "\\begin{")):
        return None
    i = 0
    if body.startswith("{") and "\\textwidth" in balanced(body, 0)[0]:  # tabularx width
        i = balanced(body, 0)[1]
    body = body[i:].lstrip()
    if body.startswith("["):
        body = body[body.index("]") + 1:]
    body = body[balanced(body, 0)[1]:]  # column specification
    body = re.sub(r"\\(toprule|midrule|bottomrule|hline)", "", body)
    body = re.sub(r"\\(cmidrule)(\([^)]*\))?\{[^}]*\}|\\addlinespace(\[[^\]]*\])?", "", body)
    rows = [r for r in re.split(r"\\\\(?:\[[^\]]*\])?", body) if r.strip()]
    grid = [[inline(c.strip(), where).replace("|", "\\|") for c in cells(" ".join(r.split()))] for r in rows]
    if not grid:
        return None
    width = max(map(len, grid))
    grid = [row + [""] * (width - len(row)) for row in grid]
    lines = ["| " + " | ".join(row) + " |" for row in grid]
    lines.insert(1, "|" + "---|" * width)
    return "\n".join(lines)


def environment(s, i):
    """s[i:] starts with \\begin{name}. Return (name, body, end)."""
    m = re.compile(r"\\begin\{([^}]+)\}").match(s, i)
    name, depth = m[1], 0
    for t in re.finditer(r"\\(begin|end)\{%s\}" % re.escape(name), s[i:]):
        depth += 1 if t[1] == "begin" else -1
        if depth == 0:
            return name, s[m.end():i + t.start()], i + t.end()
    raise ValueError("unclosed " + name)


def convert(s, page, where):
    """Convert a stretch of body text into Markdown blocks."""
    compiled = "> *Compiled output: see [page %d of the handbook PDF](%s#page=%d).*" % (page, PDF_LINK, page)
    blocks, prose = [], []

    def flush():
        for paragraph in re.split(r"\n\s*\n", "".join(prose)):
            text = " ".join(line.strip() for line in paragraph.split("\n")
                            if not line.lstrip().startswith("%")).strip()
            text = text and inline(text, where).strip()
            if text:
                # a leading # or + must stay text, not become Markdown structure
                blocks.append(re.sub(r"^([#+>-])(?=\s)", r"\\\1", text))
        prose.clear()

    def add(block):
        flush()
        if block and not (block == compiled and blocks and blocks[-1] == compiled):
            blocks.append(block)

    i = 0
    while i < len(s):
        verb = re.compile(r"\\(?:verb|lstinline)(.)(.*?)\1").match(s, i)
        if verb:
            prose.append(verb[0])
            i = verb.end()
            continue
        code = re.compile(r"\\begin\{(lstlisting|verbatim)\}(\[[^\]]*\])?[ \t]*\n").match(s, i)
        if code:
            end = s.index("\\end{%s}" % code[1], code.end())
            body = s[code.end():end].rstrip("\n")
            fence = "~~~~" if "~~~" in body else "~~~"
            add("%slatex\n%s\n%s" % (fence, body, fence))
            i = end + len("\\end{%s}" % code[1])
            continue
        if s.startswith("\\begin{", i):
            name, body, i = environment(s, i)
            if name in ("itemize", "enumerate", "description"):
                add(listing(body, name, page, where))
            elif name == "center" and re.search(r"\\(Large|large|LARGE|huge|bfseries|rule|includegraphics)(?![a-zA-Z])", body):
                add(compiled)  # a laid-out demonstration such as a title page
            elif name in ("center", "quote"):
                inner = convert(body.replace("\\centering", ""), page, where)
                if name == "quote":
                    inner = "\n".join("> " + line for line in inner.split("\n"))
                add(inner)
            elif name in ("tabular", "tabularx"):
                add(table(body.strip(), where) or compiled)
            elif name in MATH or name == "split":
                body = re.sub(r"\\label\{[^}]*\}", "", body).strip()
                star = name.rstrip("*") + "*"
                add("$$\n\\begin{%s}\n%s\n\\end{%s}\n$$" % (star, re.sub(r"\n\s*\n", "\n", body), star))
            elif name in COMPILED:
                add(compiled)
            else:
                raise ValueError("%s: unhandled environment %s" % (where, name))
            continue
        if re.compile(r"\{\\(Large|large|LARGE|huge|bfseries|itshape|sffamily)(?![a-zA-Z])").match(s, i):
            i = balanced(s, i)[1]
            add(compiled)
            continue
        if s.startswith("\\[", i):
            end = s.index("\\]", i)
            body = re.sub(r"\\label\{[^}]*\}", "", s[i + 2:end]).strip()
            add("$$\n%s\n$$" % re.sub(r"\n\s*\n", "\n", body))
            i = end + 2
            continue
        head = re.compile(r"\\(sourcehead|resulthead|whyhead)(?![a-zA-Z])").match(s, i)
        if head:
            add({"sourcehead": "**What you type**",
                 "whyhead": "**What it means**",
                 "resulthead": "**What appears in the PDF** · [page %d](%s#page=%d)" % (page, PDF_LINK, page)}[head[1]])
            i = head.end()
            continue
        note = re.compile(r"\\(tip|warning)\{").match(s, i)
        if note:
            body, i = balanced(s, note.end() - 1)
            title = "tip \"Beginner tip\"" if note[1] == "tip" else "warning \"Common mistake\""
            inner = convert(body, page, where)
            add("!!! %s\n%s" % (title, "\n".join("    " + line if line else "" for line in inner.split("\n"))))
            continue
        sub = re.compile(r"\\(subsection|subsubsection)\*?\{").match(s, i)
        if sub:
            body, i = balanced(s, sub.end() - 1)
            add(("### " if sub[1] == "subsection" else "#### ") + inline(body, where))
            continue
        box = re.compile(r"\\(fbox|parbox|makebox|framebox|rule|hfill|FloatBarrier|setlength|bibliography|printbibliography|tableofcontents)(?![a-zA-Z])").match(s, i)
        if box:
            # drawn demonstrations: keep a pointer to the page, drop the drawing
            j = box.end()
            while j < len(s) and s[j] in "{[":
                j = balanced(s, j)[1] if s[j] == "{" else s.index("]", j) + 1
            add(compiled)
            i = j
            continue
        if s.startswith("\\\\", i):
            prose.append("\\\\")
            i += 2
            continue
        prose.append(s[i])
        i += 1
    flush()
    return "\n\n".join(blocks)


def listing(body, kind, page, where):
    if body.lstrip().startswith("["):
        body = body[body.index("]") + 1:]
    items, depth, i, start = [], 0, 0, None
    token = re.compile(r"\\begin\{[^}]+\}|\\end\{[^}]+\}|\\item(?![a-zA-Z])")
    verbatim = [m.span() for m in re.finditer(r"\\begin\{(lstlisting|verbatim)\}.*?\\end\{\1\}", body, re.S)]
    for m in token.finditer(body):
        if any(a < m.start() < b for a, b in verbatim):
            continue
        if m[0].startswith("\\begin"):
            depth += 1
        elif m[0].startswith("\\end"):
            depth -= 1
        elif depth == 0:
            if start is not None:
                items.append(body[start:m.start()])
            start = m.end()
    if start is None:
        raise ValueError(where + ": list without items")
    items.append(body[start:])
    out = []
    for n, item in enumerate(items, 1):
        label = ""
        item = item.strip()
        if item.startswith("["):
            end = item.index("]")
            label, item = "**%s** — " % inline(item[1:end], where), item[end + 1:]
        mark = "%d. " % n if kind == "enumerate" else "- "
        text = label + convert(item, page, where)
        out.append(mark + "\n".join(("    " + line if line and k else line)
                                    for k, line in enumerate(text.split("\n"))))
    return "\n".join(out)


def pages_by_section():
    out = subprocess.check_output(["pdfinfo", "-dests", str(BOOK) + ".pdf"], text=True)
    return {int(n): int(p) for p, n in re.findall(r'^\s*(\d+) \[.*"section\.(\d+)"', out, re.M)}


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or "section"


def split_parts(tex):
    """Return [(part title, [(section title, body)], introduction)]."""
    body = tex.split("\\begin{document}", 1)[1]
    masked = re.sub(r"\\begin\{(lstlisting|verbatim)\}.*?\\end\{\1\}",
                    lambda m: "x" * len(m[0]), body, flags=re.S)
    heads = list(re.finditer(r"^\\(part|section)\*?\{", masked, re.M))
    end_of_book = masked.rindex("\\end{document}")
    parts = []
    for k, h in enumerate(heads):
        title, after = balanced(body, h.end() - 1)
        stop = heads[k + 1].start() if k + 1 < len(heads) else end_of_book
        text = body[after:stop]  # comment lines are dropped later, outside code only
        if h[1] == "part":
            parts.append((title, [], text))
        elif parts:
            parts[-1][1].append((title, text))
    return parts


def build():
    """Return {path relative to docs: Markdown}."""
    parts = split_parts(BOOK.with_suffix(".tex").read_text())
    pages = pages_by_section()
    out, number, contents = {}, 0, []
    for p, (part_title, sections, lead) in enumerate(parts, 1):
        title = inline(part_title, "part %d" % p).replace("`", "")
        blurb = BLURBS[p - 1]
        md = ["---\ntitle: \"Part %d. %s\"\n---\n" % (p, title.replace('"', "'")),
              "[Learn](index.md) / Handbook\n", "# Part %d. %s\n" % (p, title), "*%s*\n" % blurb,
              "This page follows Part %d of the [Beginner Handbook (PDF)](%s#page=%d). "
              "Source code is shown here; the PDF shows what it compiles to.\n" % (p, PDF_LINK, pages[number + 1])]
        lead = convert(lead, pages[number + 1], "part %d" % p)
        if lead:
            md.append(lead + "\n")
        links, seen = [], {}
        for section_title, text in sections:
            number += 1
            name = inline(section_title, "section %d" % number).strip()
            anchor = slug(name.replace("`", ""))
            seen[anchor] = seen.get(anchor, 0) + 1
            if seen[anchor] > 1:
                anchor += "-%d" % seen[anchor]
            page = pages[number]
            md.append("## %d. %s {#%s}\n" % (number, name, anchor))
            md.append("[PDF page %d](%s#page=%d)\n" % (page, PDF_LINK, page))
            md.append(convert(text, page, "section %d" % number) + "\n")
            links.append("    - [%d. %s](part-%02d.md#%s)" % (number, name, p, anchor))
        nav = []
        if p > 1:
            nav.append("[← Part %d](part-%02d.md)" % (p - 1, p - 1))
        nav.append("[All parts](index.md#handbook)")
        if p < len(parts):
            nav.append("[Part %d →](part-%02d.md)" % (p + 1, p + 1))
        md.append("---\n\n" + " · ".join(nav) + "\n")
        out["learn/part-%02d.md" % p] = "\n".join(md)
        contents.append('??? note "Part %d. %s"\n\n    *%s* [Read Part %d](part-%02d.md)\n\n%s\n'
                        % (p, title, blurb, p, p, "\n".join(links)))
    intro = (ROOT / "scripts" / "learn_intro.md").read_text()
    out["learn/index.md"] = (
        intro + "\n## Handbook {#handbook}\n\n"
        "The **Beginner Handbook** has **%d parts** and **%d short sections**. Read each part on the web, "
        "where the text can be searched, or as one [PDF](%s). For packages, fonts and bibliography setup see the "
        "[Preamble & Setup Guide (PDF)](../../01_LaTeX_Handbooks/LaTeX_Preamble_and_Setup_Guide.pdf).\n\n"
        % (len(parts), number, PDF_LINK) + "\n".join(contents))
    return out


if __name__ == "__main__":
    for name, text in build().items():
        (DOCS / name).write_text(text)
    print("wrote", len(build()), "files")
