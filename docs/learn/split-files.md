---
title: Split a paper into files
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Intermediate](index.md#intermediate)

# Split a long paper into files

`\input{path}` inserts another file at that point. You still compile only `main.tex`.

## The working example

```text
project/
  main.tex
  sections/intro.tex
  sections/results.tex
```

```latex
--8<-- "examples/split-files/main.tex"
```

![A page with an Introduction and a Results section, each from its own file](../assets/examples/split-files.png){ .result }

`sections/intro.tex` holds no `\documentclass` and no `\begin{document}`:

```latex
--8<-- "examples/split-files/sections/intro.tex"
```

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/split-files.zip)

## Paths and compile order

- Paths are relative to the folder of **`main.tex`**, even inside an included file. A file in `sections/` still writes `figures/graph.pdf`, not `../figures/graph.pdf`.
- Use forward slashes and names without spaces.
- If compiling an included file gives `Missing \begin{document}`, compile `main.tex` instead.
- `\include{chapter}` starts a new page and is meant for chapters. Use `\input` for sections.
- References to labels in other files work after a full build.

---

[Packages and document classes →](packages.md)

[Handbook · Part 12, projects](part-12.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
