---
title: Manage a bibliography
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Intermediate](index.md#intermediate)

# Keep your references in one file

Entries live in a `.bib` file. You cite them by key. BibTeX builds the reference list from the keys you used.

## The working example

`references.bib`, beside `main.tex`:

```bibtex
--8<-- "examples/bibliography/references.bib"
```

```latex
--8<-- "examples/bibliography/main.tex"
```

![A textual and a parenthetical citation followed by a References list with one fictional entry](../assets/examples/bibliography.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/bibliography.zip)

This entry is a **placeholder**. Never cite it in your own work.

## Add a real source

1. Export the BibTeX record from the publisher, or type it from the publication itself.
2. Check authors, title, venue, year, volume and pages against the source. Check that a DOI resolves to the same work.
3. Give it a key you can remember, then cite it.

An assistant can produce references that look complete and do not exist. Open each source before you cite it.

Protect capitals that must stay, for example `title = {Evidence from {India}}`.

## The build sequence

```bash
latexmk -pdf main.tex
```

runs `pdflatex`, `bibtex` and `pdflatex` again as often as needed. Without `latexmk`, see [the manual sequence](troubleshooting.md#bibliography).

For `biblatex` and Biber, see [Use biblatex](biblatex.md). Do not load `natbib` and `biblatex` in one document.

---

[Split a paper into files →](split-files.md)

[Handbook · Part 10, citations](part-10.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
