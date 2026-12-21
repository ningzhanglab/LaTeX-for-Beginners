---
title: Define your own commands
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Advanced](index.md#advanced)

# Define a command once and reuse it

Use `\newcommand` for notation that appears many times. Changing the definition changes every use.

## The working example

```latex
--8<-- "examples/macros/main.tex"
```

![A sentence with N = 80 and two expectations written with blackboard E](../assets/examples/macros.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/macros.zip)

## Structure

```latex
\newcommand{\name}[number of arguments][default for #1]{replacement}
```

- `\newcommand` stops if the name already exists. That protects you. `\renewcommand` replaces an existing definition on purpose.
- `#1`, `#2` stand for the arguments. At most nine.
- A command for math works only in math mode unless wrapped in `\ensuremath{...}`.
- A command without arguments swallows the following space. Write `\LaTeX{} is` to keep it.

## When not to

Coauthors and journals must read your source. Prefer a few meaningful names (`\nsample`) over many short private ones (`\n`, `\x`).

`\nsample` keeps a number consistent across the text. It does not check that the number is right.

---

[Long equations and tables →](long-content.md)

[Handbook · Part 5, small commands](part-05.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
