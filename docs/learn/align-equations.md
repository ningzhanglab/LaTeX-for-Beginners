---
title: Align equations
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Intermediate](index.md#intermediate)

# Line up the steps of a derivation

`align` comes from the `amsmath` package. `&` marks the point that lines up and `\\` ends a row.

## The working example

```latex
--8<-- "examples/align-equations/main.tex"
```

![Two numbered lines aligned at the equals signs, followed by a definition with two cases](../assets/examples/align-equations.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/align-equations.zip)

## Choose an environment

| You want | Use |
|---|---|
| One numbered equation | `equation` |
| One unnumbered equation | `\[ ... \]` |
| Several aligned steps | `align` (or `align*` for no numbers) |
| One number for an aligned block | `aligned` inside `equation` |
| Cases | `cases` |
| One long equation broken over lines | `multline` ([long content](long-content.md)) |

Add `\notag` before `\\` to remove the number from one row. Put `\label` before the `\\` of the row it names.

## Common mistakes

- An **empty line** inside `align` or `equation` stops the build.
- `$` inside `align` is not needed. The environment is already in math mode.
- Too many `&` in one row gives `Extra alignment tab has been changed to \cr`.
- Words inside math need `\text{...}`.

---

[Tables from a data file →](tables-from-software.md)

[Handbook · Part 4, equations](part-04.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
