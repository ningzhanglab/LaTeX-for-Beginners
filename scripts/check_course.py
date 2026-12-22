"""Run after prepare_site.py. Optionally compile and inspect actual ZIP downloads."""
import argparse
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
import make_chapters
from prepare_site import DOCS, ROOT, FILES, TEMPLATES

def check_downloads(compile_projects):
    root = ROOT / "03_LaTeX_Templates"
    for key, (stem, extras) in TEMPLATES.items():
        with zipfile.ZipFile(FILES / "templates" / (key + ".zip")) as archive:
            expected = {"main.tex": root / (stem + ".tex"), "LICENSE": ROOT / "LICENSE"}
            expected.update({f: root / f for f in extras})
            assert sorted(archive.namelist()) == sorted(expected)
            for name, src in expected.items():
                assert archive.read(name) == src.read_bytes(), name
            assert (FILES / root.name / (stem + ".pdf")).read_bytes() == (root / (stem + ".pdf")).read_bytes()
            if compile_projects:
                with tempfile.TemporaryDirectory() as folder:
                    archive.extractall(folder)
                    subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
                                    "main.tex"], cwd=folder, check=True, stdout=subprocess.DEVNULL)
                    log = (Path(folder) / "main.log").read_text(errors="replace")
                    assert "undefined references" not in log and "undefined citations" not in log
                    def pdf_text(pdf):
                        text = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
                        return re.sub(r"[A-Z][a-z]+ \d{1,2}, 20\d\d", "<date>", text.replace(chr(136), "•")).split()
                    assert pdf_text(Path(folder) / "main.pdf") == pdf_text(root / (stem + ".pdf")), key
            print(key, "passed")

def check_repository_links():
    # A successful site build can mask links to ignored inputs on GitHub.
    generated = {"setup.md", "about/contributing.md"}
    for page in DOCS.rglob("*.md"):
        relative = page.relative_to(DOCS).as_posix()
        if relative in generated:
            continue
        text = page.read_text()
        for link in re.findall(r'\]\(([^)\s]+)\)|href="([^"]+)"', text):
            target = (link[0] or link[1]).split("#")[0]
            if not target or target.startswith(("https:", "http:", "mailto:")):
                continue
            path = (page.parent / target).resolve()
            assert path.is_file(), (page, target)
            if path.is_relative_to(DOCS):
                dest = path.relative_to(DOCS).as_posix()
                assert dest not in generated and not dest.startswith(("files/", "assets/thumbs/")), (page, target)
    assert not re.search(r"`+\d+(?:–\d+)?[,. ]", (DOCS / "go-deeper.md").read_text())


def check_handbook_pages():
    """Committed chapter pages match the source, and keep every code listing."""
    committed = sorted(p.relative_to(DOCS).as_posix() for p in DOCS.glob("learn/part-*.md"))
    pages = make_chapters.build()
    assert committed == sorted(n for n in pages if n != "learn/index.md")
    for name, text in pages.items():
        assert (DOCS / name).read_text() == text, (name, "run scripts/make_chapters.py")
    tex = make_chapters.BOOK.with_suffix(".tex").read_text().split("\\begin{document}", 1)[1]
    listings = re.findall(r"\\begin\{(lstlisting|verbatim)\}(?:\[[^\]]*\])?[ \t]*\n(.*?)\\end\{\1\}", tex, re.S)
    strip = lambda s: re.sub(r"(?m)^ +", "", s).strip()
    web = strip("".join(pages.values()))
    assert len(listings) > 200
    for _, code in listings:
        assert strip(code) in web, ("listing missing from the web pages", code[:80])


def check_teaching_files():
    for folder in (ROOT / "examples").glob("*/main.tex"):
        name = folder.parent.name
        with zipfile.ZipFile(FILES / "examples" / (name + ".zip")) as archive:
            assert {"main.tex", "LICENSE"} <= set(archive.namelist()), name
            for member in archive.namelist():
                source = ROOT / "LICENSE" if member == "LICENSE" else folder.parent / member
                assert archive.read(member) == source.read_bytes(), (name, member)
        if name != "biblatex":
            assert (folder.parent / "main.pdf").is_file(), name
            assert (DOCS / "assets" / "examples" / (name + ".png")).is_file(), name
    info = subprocess.check_output(
        ["pdfinfo", ROOT / "02_LaTeX_Cheat_Sheets" / "LaTeX_Quick_Sheet.pdf"], text=True)
    assert re.search(r"Pages:\s+2\b", info), "the quick sheet must stay two pages"


def check_lessons():
    check_repository_links()
    for fn in DOCS.rglob("*.md"):
        for link in re.findall(r'\]\(([^)\s]+)\)', fn.read_text()):
            if link.startswith(("#", "https:", "http:", "mailto:")):
                continue
            path = fn.parent / link.split("#")[0]
            assert path.exists(), (fn, link)
    index = (DOCS / "learn/index.md").read_text()
    assert "**15 parts**" in index and "**171 short sections**" in index
    for page, key in [("first-document", "minimal"), ("cite-a-paper", "paper"),
                      ("read-an-equation", "minimal")]:
        lines = re.search(r"~~~latex\n(.*?)\n~~~", (DOCS / (page + ".md")).read_text(), re.S)[1]
        source = (ROOT / "03_LaTeX_Templates" / (TEMPLATES[key][0] + ".tex")).read_text()
        assert lines in source, page
    print("Lesson links, handbook and source excerpts passed")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compile", action="store_true")
    check_lessons()
    check_handbook_pages()
    check_teaching_files()
    check_downloads(parser.parse_args().compile)
