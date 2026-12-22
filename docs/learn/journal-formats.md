---
title: Prepare for a journal
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Advanced](index.md#advanced)

# Adapt a paper to a journal or course format

Requirements differ by venue and change over time. Read the current author instructions first; they override anything here.

## A common review layout

```latex
--8<-- "examples/journal-format/main.tex"
```

![A title, abstract and double-spaced introduction with wide margins](../assets/examples/journal-format.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/journal-format.zip)

## Switching to a journal class

1. Keep a copy that compiles.
2. Download the class from the journal or your TeX distribution, not from an unknown mirror.
3. Replace `\documentclass` and the title block. Remove your `geometry` and spacing settings if the class sets them.
4. Add your packages back one at a time.
5. Check what the venue requires for anonymity: author block, acknowledgements, file metadata and file names.

Accessibility and archiving rules (tagged PDF, PDF/A, embedded fonts) also depend on the venue. A caption alone does not make a figure accessible.

---

[Reproducible builds →](reproducible-builds.md)

[Handbook · Part 11, paper patterns](part-11.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
