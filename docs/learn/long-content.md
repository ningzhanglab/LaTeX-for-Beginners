---
title: Long equations and long tables
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Advanced](index.md#advanced)

# Fit an equation or table that is too long

Break it where a reader would pause. Shrinking to fit makes text unreadable.

## The working example

```latex
--8<-- "examples/long-content/main.tex"
```

![A long equation broken over two lines and a table that begins on this page and continues](../assets/examples/long-content.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/long-content.zip) · [Open the three-page PDF](../../examples/long-content/main.pdf)

- `multline` breaks one equation. To align the continuation under the right-hand side, use `split` inside `equation`.
- `longtable` continues across pages and repeats the header after `\endhead`. It is not a float, so it appears where you write it. It may need two builds for stable column widths.

## A table that is too wide

In order: remove columns the text does not use, shorten headings, use `tabularx` with wrapping columns, split into panels, then rotate the page with `lscape`. Use `\resizebox` last, because it changes the font size.

`Overfull \hbox` in the log tells you something sticks into the margin. Look at that page.

---

[Use biblatex →](biblatex.md)

[Handbook · Part 4, equations](part-04.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
