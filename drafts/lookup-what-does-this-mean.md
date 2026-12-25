# What does this line mean?

*Draft for review. Not published.*

You are looking at someone else's file. Search this page (Ctrl+F, Mac: ⌘+F) for the part you don't know.

**The last column says what happens if you leave it out.** Try it on a copy first.

**Jump to:** [Single signs](#single-signs) · [At the top of the file](#at-the-top-of-the-file) · [Spaces and position](#spaces-and-position) · [Text](#text) · [Tables](#tables) · [Figures](#figures) · [Formulas](#formulas) · [Numbers and citations](#numbers-and-citations) · [Special files](#special-files)

## Single signs

| You see | It means | Without it |
| --- | --- | --- |
| `%` | A private note. LaTeX skips the rest of the line | The note is printed |
| `%` at the end of a line | Don't add a space here | Perhaps a small gap |
| `~` | A space that never breaks, as in `Table~1` | "Table" and "1" may be on two lines |
| `\\` | Start a new row or line | Rows run together |
| `\\[6pt]` | The same, plus a little extra space | Less space |
| `&` | Next cell, or the place where lines meet | Cells or lines don't line up |
| `$ ... $` | Math inside a sentence | An error, if there is `_` or a Greek letter |
| `\[ ... \]` | A formula on its own line, without a number | An error |
| `{ }` | Keep this together | The command takes only the next letter |
| `\LaTeX{}` | The empty braces keep the space after the command | The space disappears |
| `*`, as in `\section*` | The version without a number | A number appears |

## At the top of the file

| You see | It means | Without it |
| --- | --- | --- |
| `\documentclass[12pt]{article}` | An article with 12-point letters | Nothing works. Every file needs this line |
| `\usepackage{...}` | Load extra commands | An error, if the file uses them |
| `\usepackage[T1]{fontenc}` | Better handling of accented letters | Often no visible change |
| `\usepackage[utf8]{inputenc}` | The file may contain letters such as é | No change today. LaTeX now does this by itself |
| `\usepackage{microtype}` | Finer spacing between letters | Line breaks may change a little |
| `\usepackage[hidelinks]{hyperref}` | Clickable links without colored boxes | Links don't work |
| `\newcommand{\gdp}{GDP per person}` | The author's own command: `\gdp` prints "GDP per person" | An error wherever it is used |
| `\newtheorem{prop}{Proposition}` | A numbered box for propositions | An error wherever it is used |
| `\setlength{\parindent}{0pt}` | No indent at the start of paragraphs | The indent comes back |
| `\graphicspath{{figures/}}` | Look for pictures in the folder `figures` | Pictures are not found |

## Spaces and position

| You see | It means | Without it |
| --- | --- | --- |
| `\noindent` | No indent for this paragraph | The indent comes back |
| `\vspace{1cm}`, `\hspace{1cm}` | Extra space, down or across | Less space |
| `\medskip`, `\bigskip` | A little space down | Less space |
| `\newpage` | Start a new page | Text goes on |
| `\clearpage` | Print all waiting tables and figures, then start a new page | They may appear later |
| `\centering` | Center what follows, inside this box | It moves to the left |

## Text

| You see | It means | Without it |
| --- | --- | --- |
| `\small`, `\footnotesize` | Smaller letters from here to the end of the box | Normal size |
| `{\bfseries ...}` | Bold, like `\textbf{...}` | Normal letters |
| `--` | A longer dash, for ranges | A short hyphen |
| `\input{results.tex}` | Put the content of that file here | The content is missing |

## Tables

| You see | It means | Without it |
| --- | --- | --- |
| `\begin{table}[htbp]` | A numbered table. LaTeX may put it here, at the top, at the bottom, or on its own page | Without `[htbp]`: LaTeX uses its usual places |
| `[H]` | Exactly here. Needs the package `float` | It may move |
| `{lcc}` | Three columns: left, center, center | An error |
| `p{4cm}` | A column 4 cm wide, in which text wraps | With `l` instead, long text runs off the page |
| `@{}` | No extra space at this edge of the table | A little space at the edge |
| `\hline` | A line across the table | The line disappears |
| `\toprule`, `\midrule`, `\bottomrule` | The three lines of a clean table | The lines disappear |
| `\multicolumn{2}{c}{Wages}` | One cell across two columns | The heading stands over one column |
| `S` in `{lSS}` | A column for numbers, lined up at the decimal point | Numbers are not lined up |
| `X` in `{lX}` | A column that fills the space that is left | With `l` instead, long text runs off the page |
| `\resizebox{\textwidth}{!}{...}` | Shrink the table to the width of the text. The letters shrink too | It may be too wide |

A `|` between the letters, as in `{l|c}`, draws a line between two columns.

## Figures

| You see | It means | Without it |
| --- | --- | --- |
| `\linewidth`, `\textwidth` | The width of the text here, or on the whole page | You can write a size such as `8cm` instead |
| `width=0.8\linewidth` | 80% of that width | The picture has its original size |
| `\begin{subfigure}{0.48\linewidth}` | One of two pictures side by side | No separate (a) and (b) |

## Formulas

| You see | It means | Without it |
| --- | --- | --- |
| `\left( ... \right)` | Brackets as tall as what is inside | Small brackets. Remove both or neither |
| `\,` `\;` `\quad` | A small, medium or large space | Symbols stand closer |
| `\text{...}` | Words inside a formula | Italics without spaces |
| `\notag`, `\nonumber` | No number for this line | A number appears |
| `\mathbf{X}` | A bold letter, often a matrix | A normal letter |
| `\ldots` | Three dots | No dots |

## Numbers and citations

| You see | It means | Without it |
| --- | --- | --- |
| `\label{tab:main}` | A name for this table. It is not printed | `??` wherever the name is used |
| `\ref{tab:main}` | The number of that table | The number is missing |
| `\eqref{eq:model}` | The number of an equation, in parentheses | The number is missing |
| `\citet{...}`, `\citep{...}` | A citation, in the sentence or in parentheses | The citation is missing |
| `\bibliographystyle{plainnat}` | The look of the reference list | Citations turn into `?` |
| `\bibliography{references}` | Print the list here, from `references.bib` | No list, and citations turn into `?` |

## Special files

| You see | It means | More |
| --- | --- | --- |
| `\begin{proof}` | A proof, with a small square at the end | [3.1](lesson-3.1-propositions-and-proofs.md) |
| `\begin{frame}` | One slide | [3.2](lesson-3.2-make-slides.md) |
| `\pause` | Wait for a click | [3.2](lesson-3.2-make-slides.md) |
| `\appendix` | From here on, sections are A, B, C | [3.3](lesson-3.3-number-an-appendix.md) |
| `\externaldocument{paper}` | Use the numbers from another file | [3.3](lesson-3.3-number-an-appendix.md) |
| `\ifanonymous ... \else ... \fi` | A switch between two versions of the text | [3.4](lesson-3.4-journal-format.md) |
| `\begin{tikzpicture}` | A drawing made in LaTeX | [3.6](lesson-3.6-draw-diagrams.md) |
| `\include{chapters/data}` | Read in a chapter, on a new page | [3.7](lesson-3.7-organize-a-thesis.md) |

## Not here?

- How to take a command apart: [1.2 How do I read one command?](lesson-1.2-read-a-command.md)
- How to look it up: [1.14 How do I find the answer myself?](lesson-1.14-find-the-answer.md)

**More pages to look things up:** [Cheat sheets to print](lookup-cheat-sheets.md) · [Math symbols](lookup-symbols.md) · [Installation problems](lookup-installation.md) · [Write in Chinese](lookup-chinese.md) · [Move from Word](lookup-from-word.md) · [Check what AI writes](lookup-check-ai.md) · [Words you will meet](lookup-glossary.md) · [Templates](lookup-templates.md)
