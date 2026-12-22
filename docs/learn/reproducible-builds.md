---
title: Reproducible builds
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Advanced](index.md#advanced)

# Rebuild the same paper on another computer

A project is reproducible when a clean copy produces the same content without files that exist only on your machine.

## The check

1. Copy only the source files to a new folder: `.tex`, `.bib`, figures, local `.sty` and data the document reads. Leave `.aux`, `.log` and the old PDF behind.
2. Run `latexmk -pdf main.tex`.
3. Search the log for `undefined`, then read the pages.

## Fix the usual differences

- Record the engine (pdfLaTeX, XeLaTeX or LuaLaTeX) in a short README.
- Use relative paths. `/Users/name/...` breaks for everyone else.
- `\today` changes the date on every build; type the date for a released version.
- Keep scripts that produce tables and figures, and note the order: data → script → `tables/`, `figures/` → `latexmk`.
- TeX Live and Overleaf versions differ. Note which one you used.

A `.latexmkrc` file can fix the settings for everyone:

```perl
$pdf_mode = 1;
```

The examples on this site are checked this way: each is compiled from an empty folder and its text compared with the published PDF.

---

[Handbook · Part 12, projects](part-12.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
