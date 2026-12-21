#!/usr/bin/env python3
"""Prepare generated inputs for the MkDocs site.

Run from the repository root:  python3 scripts/prepare_site.py
Creates (all git-ignored):
  docs/econ101.catalog.json   copy of the course catalog
  docs/about/contributing.md  copy of CONTRIBUTING.md
  docs/files/...          copies of every .tex / .pdf / .bib / figure
  docs/files/templates/   one .zip per template (for Overleaf and download)
  docs/files/examples/    one .zip per teaching example
  docs/assets/thumbs/     first-page PNG thumbnails of the template PDFs
  docs/setup.md           SETUP_GUIDE.md rewritten for the site
"""
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
FILES = DOCS / "files"
THUMBS = DOCS / "assets" / "thumbs"
SOURCE_DIRS = [
    "00_Start_Here",
    "01_LaTeX_Handbooks",
    "02_LaTeX_Cheat_Sheets",
    "03_LaTeX_Templates",
    "examples",
]

# template name -> (main tex, extra files that must travel with it)
TEMPLATES = {
    "minimal": ("LaTeX_Template_01_Minimal", []),
    "homework": ("LaTeX_Template_02_Homework", []),
    "paper": ("LaTeX_Template_03_Paper", ["references.bib", "figures/example_figure.pdf"]),
    "slides": ("LaTeX_Template_04_Slide", []),
}


def copy_sources():
    if FILES.exists():
        shutil.rmtree(FILES)
    for d in SOURCE_DIRS:
        src = ROOT / d
        for f in src.rglob("*"):
            if f.is_file() and f.suffix in {".tex", ".pdf", ".bib", ".csv"}:
                dest = FILES / d / f.relative_to(src)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dest)


def make_zips():
    out = FILES / "templates"
    out.mkdir(parents=True, exist_ok=True)
    tdir = ROOT / "03_LaTeX_Templates"
    for key, (stem, extras) in TEMPLATES.items():
        with zipfile.ZipFile(out / f"{key}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(tdir / f"{stem}.tex", "main.tex")
            z.write(ROOT / "LICENSE", "LICENSE")
            for e in extras:
                z.write(tdir / e, e)


def example_files(folder):
    """What a reader needs to rebuild one example, plus its PDF when we ship one."""
    return sorted(f for f in folder.rglob("*") if f.is_file() and f.suffix in {".tex", ".pdf", ".bib", ".csv"})


def make_example_zips():
    out = FILES / "examples"
    out.mkdir(parents=True, exist_ok=True)
    for folder in sorted(p.parent for p in (ROOT / "examples").glob("*/main.tex")):
        with zipfile.ZipFile(out / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in example_files(folder):
                z.write(f, f.relative_to(folder).as_posix())
            z.write(ROOT / "LICENSE", "LICENSE")


def make_thumbs():
    THUMBS.mkdir(parents=True, exist_ok=True)
    tdir = ROOT / "03_LaTeX_Templates"
    for key, (stem, _) in TEMPLATES.items():
        subprocess.run(
            ["pdftoppm", "-png", "-r", "70", "-f", "1", "-l", "1", "-singlefile",
             str(tdir / f"{stem}.pdf"), str(THUMBS / key)],
            check=True,
        )


CHOOSER = """
!!! abstract "Which route should I take?"
    | If you... | Choose |
    |---|---|
    | are brand new, use a managed computer, or collaborate online | **[Overleaf](https://www.overleaf.com/)** (Route A): no installation |
    | prefer menus over typing LaTeX commands | **LyX** (Route B) |
    | want to learn the real `.tex` source and keep files on your computer | **VS Code + LaTeX Workshop + TinyTeX** (Route C) |
    | already use R, RStudio, or Quarto | **TinyTeX from R** (Route 1 under TinyTeX) |

    Not sure? Start with Overleaf. You can switch later, because the `.tex` files are identical.

When your setup works, compile the [installation test](files/00_Start_Here/LaTeX_Installation_Test.tex) and then open a [template](templates.md).

---
"""


def make_setup():
    text = (ROOT / "SETUP_GUIDE.md").read_text()
    # The site gives the page its own title; drop the first H1 and the Markdown-for-Beginners aside is kept.
    text = re.sub(r"\A# .*\n", "", text, count=1)
    text = text.replace("[course website](https://ningzhanglab.github.io/LaTeX-for-Beginners/templates/)",
                        "[Templates](templates.md) page (each one has an *Open in Overleaf* button)")
    (DOCS / "setup.md").write_text("# Setup Guide\n" + CHOOSER + text)


def make_contributing():
    (DOCS / "about").mkdir(exist_ok=True)
    text = (ROOT / "CONTRIBUTING.md").read_text()
    (DOCS / "about" / "contributing.md").write_text(text)


if __name__ == "__main__":
    copy_sources()
    make_zips()
    make_thumbs()
    make_setup()
    make_example_zips()
    shutil.copy2(ROOT / "econ101.catalog.json", DOCS / "econ101.catalog.json")
    make_contributing()
    print("site inputs ready")
