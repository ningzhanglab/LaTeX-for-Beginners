# LaTeX for Academic Writing

Turn a seminar draft into a paper with a title, a table, a figure and references.

**[See your first PDF →](docs/first-document.md)**

Read the example here without an account or installation. If you want to edit, work in a copy.

[![Minimal PDF showing My First LaTeX Document with Your Name beneath it](docs/assets/course/title.png)](03_LaTeX_Templates/LaTeX_Template_01_Minimal.pdf)

Change `Your Name` in the author line and rebuild. The name changes directly below the title.

## Getting Started

[Title](docs/first-document.md) · [Text](docs/write-a-paragraph.md) · [Equation](docs/read-an-equation.md) · [Table](docs/read-a-table.md) · [Figure from Python](docs/insert-a-figure.md) · [Citation](docs/cite-a-paper.md) · [Review](docs/review-your-paper.md)

## Go Deeper

[Study by topic](docs/go-deeper.md) or read the [complete handbook](01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf). The [one-week path](docs/learn/path.md) is optional.

## Resources

[Website](https://ningzhanglab.github.io/LaTeX-for-Beginners/) · [Fix an error](docs/learn/troubleshooting.md) · [Setup](SETUP_GUIDE.md) · [Test PDF](00_Start_Here/LaTeX_Installation_Test.pdf) · [Cheat sheet](02_LaTeX_Cheat_Sheets/LaTeX_Paper_Writing_Cheat_Sheet.pdf)

On GitHub, use **Code → Download ZIP** and unzip once. For Paper, copy the entire `03_LaTeX_Templates` folder including `references.bib` and `figures/example_figure.pdf`. The single .tex file is insufficient.

| Section | Files | Best use |
|---|---|---|
| [Start Here](00_Start_Here/) | Installation test in `.tex` and `.pdf` | Confirm your editor/compiler works |
| [Handbooks](01_LaTeX_Handbooks/) | Beginner handbook; preamble and setup guide | Learn LaTeX concepts and configure documents |
| [Cheat Sheets](02_LaTeX_Cheat_Sheets/) | Paper-writing quick reference | Look up frequently used commands |
| [Templates](03_LaTeX_Templates/) | Minimal; homework; research paper; Beamer slides | Begin from an editable example |

### Ready-to-use templates

| Template | Editable source | Compiled preview |
|---|---|---|
| Minimal | [`.tex`](03_LaTeX_Templates/LaTeX_Template_01_Minimal.tex) | [PDF](03_LaTeX_Templates/LaTeX_Template_01_Minimal.pdf) |
| Homework / problem set | [`.tex`](03_LaTeX_Templates/LaTeX_Template_02_Homework.tex) | [PDF](03_LaTeX_Templates/LaTeX_Template_02_Homework.pdf) |
| Research paper | [`.tex`](03_LaTeX_Templates/LaTeX_Template_03_Paper.tex) | [PDF](03_LaTeX_Templates/LaTeX_Template_03_Paper.pdf) |
| Presentation / slides | [`.tex`](03_LaTeX_Templates/LaTeX_Template_04_Slide.tex) | [PDF](03_LaTeX_Templates/LaTeX_Template_04_Slide.pdf) |

## Which file should I use?

- **`.pdf`** — read the finished material.
- **`.tex`** — edit the LaTeX source, then compile to PDF.
- **`.bib`** — bibliography data; the research-paper template ships with `references.bib`.

You do not need to install Git. Use **Code → Download ZIP** on GitHub if you only want the teaching materials.

## Setup options

| Route | Best for |
|---|---|
| [Overleaf](https://www.overleaf.com/) | Fastest start; no local LaTeX installation |
| VS Code + LaTeX Workshop + TinyTeX | Local writing and version-controlled research |
| LyX + a TeX distribution | Visual editing and structured documents |
| RStudio / Quarto + TinyTeX | Reproducible reports with code and equations |

Read [SETUP_GUIDE.md](SETUP_GUIDE.md) for installation, compiler tests, missing packages, and troubleshooting.

## Run the website locally

The site is built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/). You need Python and `pdftoppm` (from poppler).

```bash
pip install -r requirements.txt
python3 scripts/prepare_site.py   # copies PDFs/.tex, builds thumbnails and the Learn page
mkdocs serve                      # http://127.0.0.1:8000
```

Hand-written pages live in `docs/`. Edit the `.tex` sources, recompile the PDFs, and re-run `prepare_site.py`.

## License

Copyright (c) 2026 Ning Zhang. Everything in this repository is licensed under the [MIT License](LICENSE). You may use, copy, modify, and share it for any purpose, including commercially, as long as you keep the copyright notice and license text with the files. What you write using the templates belongs to you.

## Companion collection

For notes, GitHub README files, and research logs, see [Markdown for Beginners](https://github.com/ningzhanglab/Markdown-for-Beginners). Markdown is usually more convenient for lightweight documentation; LaTeX is better for typeset academic documents.

## Source and maintenance

This collection was separated from the original combined [Writing Toolkit](https://github.com/ningzhanglab/For-beginner-Latex-Markdown-and-more). Existing tutorial source files and compiled PDF previews are preserved. A PDF in this repository is a reading copy; make changes to the editable source when revising a template.

Do not put restricted data, confidential drafts, or credentials in a public repository.
