---
title: Classes, packages and conflicts
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Advanced](index.md#advanced)

# Load packages and resolve conflicts

The **class** sets the kind of document. A **package** adds or changes commands. Load each once, with all its options, in the preamble.

## A small, stable preamble

```latex
--8<-- "examples/packages/main.tex"
```

![A sentence with a plain URL inside page margins set by geometry](../assets/examples/packages.png){ .result }

| Package or setting | Purpose |
|---|---|
| `fontenc` with `T1` | Accented words hyphenate and copy correctly |
| `geometry` | Page margins |
| `hyperref` | Clickable links. Load it near the end; `cleveref` goes after it |

## Option clash

```text
! LaTeX Error: Option clash for package geometry.
```

This happens when a package is loaded twice with different options:

```latex
--8<-- "examples/errors/option-clash/main.tex"
```

Keep one `\usepackage` line with the options you want. If a class or another package already loads it, pass options **before** `\documentclass` with `\PassOptionsToPackage{table}{xcolor}`.

## Before adding a package

Add one at a time and compile. If something breaks, you know which one. Package documentation is available with `texdoc packagename` on a local installation.

A missing `.sty` file means your installation lacks the package, not that your document is wrong. See [A package is missing](troubleshooting.md#a-package-is-missing).

---

[Define your own commands →](macros.md)

[Handbook · Preamble and Setup Guide (PDF)](../../01_LaTeX_Handbooks/LaTeX_Preamble_and_Setup_Guide.pdf) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
