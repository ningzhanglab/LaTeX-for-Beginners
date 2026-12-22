---
title: Slides with Beamer
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Advanced](index.md#advanced)

# Turn a result into slides

`beamer` is a document class. Each `frame` is a slide; `<2->` shows an item from the second step on.

## The working example

```latex
--8<-- "examples/beamer/main.tex"
```

![A slide titled Replies with the first of two bullet points visible](../assets/examples/beamer.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/beamer.zip) · [Open the PDF](../../examples/beamer/main.pdf): one frame makes two PDF pages, one per step.

## Common points

- A frame with `verbatim` or `lstlisting` needs `\begin{frame}[fragile]`.
- Long content runs off the slide without an error. Read every slide.
- `\appendix` separates backup slides.
- For handouts, add the class option: `\documentclass[handout]{beamer}`.

Start a full talk from the [Beamer template](../templates.md#slides).

---

[Journal formats →](journal-formats.md)

[Handbook · Part 14, templates](part-14.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
