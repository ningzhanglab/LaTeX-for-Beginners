# 3.7 How do I organize a thesis?

*Draft for review. Not published.*

**In short:** use one main file and one file for each chapter. While you write, compile only the chapter you are working on.

**First ask your university for its template.** If there is one, use it. This page then helps you to understand it.

## Ready to use

[Download the example](files/thesis-example.zip). It has these files:

```text
main.tex
references.bib
chapters/introduction.tex
chapters/income.tex
chapters/conclusion.tex
chapters/appendix.tex
```

This is `main.tex`:

```latex
\documentclass[12pt, oneside]{book}
\usepackage[margin=1in]{geometry}
\usepackage{setspace}
\usepackage{booktabs}
\usepackage{caption}
\usepackage[round]{natbib}
\usepackage[hidelinks]{hyperref}

% While writing, remove the % to compile one chapter only:
% \includeonly{chapters/income}

\title{Income and Life Expectancy}
\author{Your Name}
\date{2026}

\begin{document}

\frontmatter
\maketitle
\chapter{Abstract}
This thesis studies income and life expectancy.
\tableofcontents
\listoftables

\mainmatter
\onehalfspacing
\include{chapters/introduction}
\include{chapters/income}
\include{chapters/conclusion}

\appendix
\include{chapters/appendix}

\backmatter
\cleardoublepage
\phantomsection
\addcontentsline{toc}{chapter}{Bibliography}
\bibliographystyle{plainnat}
\bibliography{references}

\end{document}
```

And this is the beginning of `chapters/income.tex`:

```latex
\chapter{Income and Life Expectancy}
\label{ch:income}

This chapter follows \citet{preston1975}.
```

**You should see:**

![The contents page with the abstract, three numbered chapters, appendix A and the bibliography, and the first page of chapter 2.](images/3.7.png)

| Copy as it is | Change |
| --- | --- |
| `\frontmatter`, `\mainmatter`, `\backmatter` | Nothing |
| `\include{ }` | The name of each chapter file, **without** `.tex` |

## What the switches do

| Command | Pages | Chapters |
| --- | --- | --- |
| `\frontmatter` | i, ii, iii | No number, but listed in the contents |
| `\mainmatter` | 1, 2, 3 | 1, 2, 3 |
| `\appendix` | Go on | A, B, C |
| `\backmatter` | Go on | No number |

These need the class `book`. The class `report` knows only `\appendix`. The option `oneside` removes the empty pages that a printed book has on the left.

## Compile only one chapter

A long thesis takes long to compile. Two things help:

**1. Name the chapter you are working on,** in the preamble:

```latex
\includeonly{chapters/income}
```

Compile the whole thesis once before you do this. The other chapters are then left out, but their numbers stay right. For the whole thesis, put a `%` in front of the line.

**2. Leave the pictures out for now:** `\documentclass[draft]{book}` shows empty boxes instead. Remove `draft` before you hand it in.

`\include` or `\input`?

| | `\include` | `\input` |
| --- | --- | --- |
| New page | Always | No |
| Works with `\includeonly` | Yes | No |
| Use it for | Chapters | Sections, tables |

## Three papers in one thesis

Each paper becomes a chapter. For each one:

1. Copy only the text between `\begin{document}` and `\end{document}`.
2. Delete `\maketitle`. Write `\chapter{Title}` instead.
3. Move the packages to `main.tex`, each only once.
4. Make the names different: `ch1:tab:main` and `ch2:tab:main`. Otherwise LaTeX says ``Label `tab:main' multiply defined.``
5. Put all sources in one `.bib` file, and delete the ones that appear twice.
6. An appendix that belongs to one paper can be an ordinary section at the end of its chapter.

## Why it works

> **Rule 1. A file has two halves.** A thesis has only **one** preamble, in `main.tex`. The chapter files have none: no `\documentclass`, no `\begin{document}`.

LaTeX collects the headings while it reads. It writes them to a small file and prints them next time. That is why the contents are sometimes **one step behind**. Compile again.

## Common problems

### LaTeX shows an error or a warning

| Message | What happened | Fix |
| --- | --- | --- |
| `Undefined control sequence.` at `\chapter` | An `article` has no chapters | `\documentclass{book}` |
| `Undefined control sequence.` at `\frontmatter` | A `report` doesn't know it | Use `book`, or delete the line |
| `\include cannot be nested.` | A chapter file contains an `\include` | `\input` inside chapters |
| `Two \documentclass or \documentstyle commands.` | A chapter still has its own preamble | Delete everything up to `\begin{document}`, and the `\end{document}` |
| ``Label `tab:main' multiply defined.`` | Two chapters use the same name | Rename one |

### No error, but something is missing

| What you see | What happened | Fix |
| --- | --- | --- |
| A chapter is missing | The file name is wrong. The log only says `No file chapters/....tex.` | Correct it |
| All chapters but one are missing | `\includeonly` is still there | Put a `%` in front |
| The bibliography is not in the contents | LaTeX doesn't list it by itself | The three lines below `\backmatter` in the example |
| The contents are old | LaTeX prints them from the last time | Compile again |
| There are empty pages | A book starts chapters on the right-hand side | `oneside`, or `openany` for both sides |

## Practice (optional)

**1. Read.** Which chapters are in the PDF?

```latex
\includeonly{chapters/data, chapters/results}
```

<details>
<summary>Solution 1</summary>

Only *data* and *results*. The title and the contents are also there, because they are in `main.tex`.

</details>

**2. Fix.** This is the file `chapters/data.tex`. What must go?

```latex
\documentclass{article}
\usepackage{booktabs}
\begin{document}
\chapter{Data}
We use data on 142 countries.
\end{document}
```

<details>
<summary>Solution 2</summary>

Only the two lines in the middle stay. `\usepackage{booktabs}` belongs in `main.tex`.

</details>

**3. Write.** Add a chapter "Data" between the introduction and chapter 2 of the example.

<details>
<summary>Solution 3</summary>

Make the file `chapters/data.tex`:

```latex
\chapter{Data}
\label{ch:data}

We use data on 142 countries.
```

In `main.tex`, below the introduction: `\include{chapters/data}`. The later chapters get new numbers by themselves.

</details>

## Before you hand it in

- [ ] `\includeonly` and `draft` are gone.
- [ ] There is no `??`.
- [ ] The contents match the pages.
- [ ] Margins, spacing and title page follow the rules of your university.
- [ ] You have a copy in a second place.

## Related pages

- [2.8 How do I take over someone else's paper?](lesson-2.8-take-over-a-paper.md)
- [3.3 How do I number an appendix?](lesson-3.3-number-an-appendix.md)
- [3.8 How do we write together?](lesson-3.8-write-together.md)
