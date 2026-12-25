# LaTeX for Academic Writing

Turn a seminar draft into a paper with a title, a table, a figure and references.

**[Open the course →](https://econ101.net/latex/)**

A self-study tutorial for economics and the social sciences, and a reference you can open at any time. Read it without an account or installation.

[![Minimal PDF showing My First LaTeX Document with Your Name beneath it](docs/assets/course/title.png)](03_LaTeX_Templates/LaTeX_Template_01_Minimal.pdf)

## Where to start

| You want | Open |
|---|---|
| To make your first page | [How do I make my first page?](course/lesson-0-get-started.md) |
| To write or change something | [I want to ...](course/lookup-i-want-to.md) |
| To repair an error | [Something went wrong](course/lookup-something-went-wrong.md) |
| To understand a line in a file | [What does this line mean?](course/lookup-what-does-this-mean.md) |
| A file to start from | [Templates](course/lookup-templates.md) |

## What the course contains

- **Basics** (14 lessons): read a file, find an error, write text, formulas, tables, figures, numbers and citations.
- **More tools** (8 lessons): regression tables, tables from Stata, R or Python, references, wide tables and your own commands.
- **Special tasks** (8 lessons): proofs, slides, appendix, journal formats, replies to reviewers, diagrams, theses and writing together.
- **[A project](course/project-0-overview.md)** in six steps: a complete paper on income and life expectancy. Two shorter exercises come with it.
- **Pages to look things up**, and the [complete handbook](01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf) with 171 short sections.

## Resources

[Setup](SETUP_GUIDE.md) · [Test PDF](00_Start_Here/LaTeX_Installation_Test.pdf) · [Two-page quick sheet](02_LaTeX_Cheat_Sheets/LaTeX_Quick_Sheet.pdf) · [12-page writing reference](02_LaTeX_Cheat_Sheets/LaTeX_Paper_Writing_Cheat_Sheet.pdf)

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

The site is built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/). You need Python.

```bash
pip install -r requirements.txt
python3 scripts/prepare_site.py   # copies PDFs, sources and ZIPs
mkdocs serve                      # http://127.0.0.1:8000
```

The lessons are Markdown files in `course/`. `econ101.catalog.json` holds the title, address and place of each page. `scripts/make_lessons.py` turns them into web pages at the end of each build. The handbook and the pages about this project are in `docs/`.

| You change | Then run | It updates |
|---|---|---|
| a formula inside a table of a lesson | `python3 scripts/make_lessons.py --formulas` | the pictures in `course/formulas/` |
| the address of a page | add the old one to `course/old-addresses.json` | a page that sends readers to the new address |
| the handbook `.tex` (and its PDF) | `python3 scripts/make_chapters.py` | `docs/learn/part-*.md` and `docs/learn/index.md` |
| anything in `examples/` | `python3 scripts/check_examples.py --write` | the example PDFs and pictures |
| a page or heading that is listed in `econ101.catalog.json` | `python3 scripts/check_catalog.py` after a build | nothing; it reports broken targets |

## License

Copyright (c) 2026 Ning Zhang. Everything in this repository is licensed under the [MIT License](LICENSE). You may use, copy, modify, and share it for any purpose, including commercially, as long as you keep the copyright notice and license text with the files. What you write using the templates belongs to you.

## Companion collection

For notes, GitHub README files, and research logs, see [Markdown for Beginners](https://github.com/ningzhanglab/Markdown-for-Beginners). Markdown is usually more convenient for lightweight documentation; LaTeX is better for typeset academic documents.

## Source and maintenance

This collection was separated from the original combined [Writing Toolkit](https://github.com/ningzhanglab/For-beginner-Latex-Markdown-and-more). Existing tutorial source files and compiled PDF previews are preserved. A PDF in this repository is a reading copy; make changes to the editable source when revising a template.

Do not put restricted data, confidential drafts, or credentials in a public repository.
