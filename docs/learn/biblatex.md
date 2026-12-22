---
title: Use biblatex and Biber
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Advanced](index.md#advanced)

# Use biblatex when a style needs it

`biblatex` with Biber is a second bibliography system. Use it if your venue asks for it or you need its styles. Otherwise the [BibTeX route](bibliography.md) is enough.

## The example

```latex
--8<-- "examples/biblatex/main.tex"
```

It uses the same `references.bib` as the BibTeX example. It needs the `biblatex` package and the `biber` program; a small TeX installation may not include them.

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/biblatex.zip)

## What differs

| Task | natbib + BibTeX | biblatex + Biber |
|---|---|---|
| Load the file | `\bibliography{references}` | `\addbibresource{references.bib}` in the preamble |
| Print the list | the same line | `\printbibliography` |
| In the sentence | `\citet{key}` | `\textcite{key}` |
| In parentheses | `\citep{key}` | `\parencite{key}` |
| Middle build step | `bibtex main` | `biber main` |

After switching systems, delete the generated `.aux`, `.bbl` and `.bcf` files before building. `latexmk -C` does this; it also removes `main.pdf`.

---

[Make slides with Beamer →](beamer.md)

[Handbook · Part 10, citations](part-10.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
