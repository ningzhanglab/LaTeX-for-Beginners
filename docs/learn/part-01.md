---
title: "Part 1. Start Here: How LaTeX Works"
---

[Learn](index.md) / Handbook

# Part 1. Start Here: How LaTeX Works

*What LaTeX is, what compiling means, and the anatomy of a command, environment and package.*

This page follows Part 1 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=9). Source code is shown here; the PDF shows what it compiles to.

## 1. The One-Minute Mental Model {#the-one-minute-mental-model}

[PDF page 9](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=9)

LaTeX is a writing system in which you type plain text plus instructions. You save those instructions in a file ending in `.tex`. A LaTeX engine reads the file and creates a PDF.

**What you type**

~~~latex
The parameter of interest is $\beta$.
~~~

**What appears in the PDF** · [page 9](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=9)

The parameter of interest is \(\beta\).

The command-like parts are not supposed to appear literally in the PDF. They tell LaTeX what to typeset.

A useful mental model is:

`main.tex` \(\longrightarrow\) **compile** \(\longrightarrow\) `main.pdf`

!!! tip "Beginner tip"
    Your source file is not the final product. The PDF is the final typeset result.

## 2. Your First File: The Smallest Working Document {#your-first-file-the-smallest-working-document}

[PDF page 9](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=9)

**What you type**

~~~latex
\documentclass[11pt]{article}

\begin{document}

Hello, LaTeX.

\end{document}
~~~

**What appears in the PDF** · [page 9](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=9)

Hello, LaTeX.

**What it means**

- `\documentclass[11pt]{article}` chooses a general article layout and an 11-point base font.
- `\begin{document}` marks the start of material that will appear in the PDF.
- `\end{document}` marks the end.

Everything before `\begin{document}` is called the **preamble**. Packages, custom commands, title information, and document settings normally go there.

## 3. What Does “Compile” Mean? {#what-does-compile-mean}

[PDF page 10](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=10)

Compiling means asking LaTeX to turn the `.tex` source into a PDF. In Overleaf you press **Recompile**. In a local editor such as VS Code, TeXstudio, or RStudio, you run a LaTeX build command.

A simple project might contain:

~~~latex
main.tex          your paper source
main.pdf          compiled paper
main.aux          temporary cross-reference information
main.log          compiler log
main.out          hyperlink information
references.bib    bibliography database (if used)
~~~

You normally edit `main.tex`. The auxiliary files are generated automatically.

### Why do I sometimes need to compile twice?

LaTeX may need one pass to discover numbers and a second pass to insert them. This is common for:

- section, equation, figure, and table references;
- table of contents entries;
- citations and bibliographies.

If a reference appears as **??**, compile again before assuming something is wrong.

## 4. Commands, Arguments, Options, and Environments {#commands-arguments-options-and-environments}

[PDF page 10](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=10)

Most LaTeX syntax falls into four patterns.

### A command

**What you type**

~~~latex
\LaTeX
~~~

**What appears in the PDF** · [page 10](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=10)

LaTeX

A command begins with a backslash.

### A command with a required argument

**What you type**

~~~latex
\textbf{Important result}
~~~

**What appears in the PDF** · [page 10](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=10)

**Important result**

The braces `{...}` contain the material the command acts on.

### A command with an optional argument

**What you type**

~~~latex
\documentclass[11pt]{article}
~~~

**What appears in the PDF** · [page 10](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=10)

This line does not print body text by itself. It selects the `article` class and an 11-point base font; the visible document uses those settings.

Square brackets usually contain optional settings; braces usually contain required information.

### An environment

**What you type**

~~~latex
\begin{itemize}
  \item First point
  \item Second point
\end{itemize}
~~~

**What appears in the PDF** · [page 10](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=10)

- First point
- Second point

Every `\begin{name}` must eventually have a matching `\end{name}`.

## 5. Packages: Adding Features {#packages-adding-features}

[PDF page 11](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=11)

Packages add functionality. A practical beginner preamble for academic paper writing is:

~~~latex
\documentclass[11pt]{article}

\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{subcaption}
\usepackage{pdflscape}
\usepackage{booktabs}
\usepackage{threeparttable}
\usepackage[round,authoryear]{natbib}
\usepackage[hidelinks]{hyperref}
~~~

| Package | Why you may want it |
|---|---|
| `geometry` | Set margins simply. |
| `amsmath` | Better equations and environments such as `align`. |
| `amssymb` | Extra mathematical symbols. |
| `graphicx` | Insert PDF/PNG/JPG figures. |
| `booktabs` | Professional horizontal rules for tables. |
| `threeparttable` | Clean notes below tables. |
| `natbib` | Author-year citations such as “Author (2020)” and “(Author, 2020).” |
| `hyperref` | Clickable cross-references and links. |

!!! tip "Beginner tip"
    Start with a small preamble. Add packages when you actually need them. A huge preamble makes debugging harder.

---

[All parts](index.md#handbook) · [Part 2 →](part-02.md)
