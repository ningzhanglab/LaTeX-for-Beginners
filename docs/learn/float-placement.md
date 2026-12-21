---
title: Where figures and tables go
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Intermediate](index.md#intermediate)

# Why did my figure move to another page?

A `figure` or `table` is a **float**. LaTeX chooses a position that avoids half-empty pages. Refer to it by number, not by “the figure below”.

## The working example

```latex
--8<-- "examples/float-placement/main.tex"
```

![A Results section with a numbered figure and a Discussion section after it](../assets/examples/float-placement.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/float-placement.zip)

## The placement letters

| Letter | Allows |
|---|---|
| `h` | near this point in the source |
| `t` | top of a page |
| `b` | bottom of a page |
| `p` | a page that holds only floats |

`[htbp]` allows all four. `[h]` alone often cannot be satisfied, so the float drifts to the end. `[H]` from the `float` package forces the position and can leave large gaps.

## Keep a float inside its section

`\FloatBarrier` from the `placeins` package places all waiting floats before continuing. Use it before a heading that results must not cross. `\clearpage` also does this but starts a new page.

## When one float blocks all the others

Floats of one kind stay in order. A figure too tall to fit anywhere holds back every later figure. Reduce its height, for example `height=0.7\textheight,keepaspectratio`.

---

[Align equations →](align-equations.md)

[Handbook · Part 9, figures](part-09.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
