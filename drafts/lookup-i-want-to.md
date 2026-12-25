# I want to ...

*Draft for review. Not published.*

Find your task, copy the line, and change the words. Each heading links to the page that explains it.

**Jump to:** [Text](#text) · [Structure and page](#structure-and-page) · [Lists, quotations, code](#lists-quotations-code) · [Formulas](#formulas) · [Tables](#tables) · [Figures](#figures) · [Numbers and citations](#numbers-and-citations) · [Special tasks](#special-tasks)

## A good start for every paper

These lines cover almost everything below:

```latex
\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{setspace}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{enumitem}
\usepackage{listings}
\usepackage{booktabs}
\usepackage{caption}
\usepackage{graphicx}
\usepackage[round]{natbib}
\usepackage[hidelinks]{hyperref}

\title{Title}
\author{Your Name}

\begin{document}
\maketitle

\section{Introduction}
Your text.

\end{document}
```

## Text

→ [1.5 Text and symbols](lesson-1.5-text-and-symbols.md)

| I want | Write |
| --- | --- |
| A new paragraph | An empty line |
| Bold | `\textbf{word}` |
| Emphasis | `\emph{word}` |
| A percent sign, a dollar sign, "and" | `5\%`, `\$20`, `R\&D` |
| A variable name | `\texttt{log\_wage}` |
| Quotation marks | ` ``word'' ` |
| A range of years | `1952--2007` |
| A footnote | `text.\footnote{Your note.}` |
| A web address | `\url{https://example.com}` |
| A private note | `% your note` |
| A backslash, a tilde | `\textbackslash{}`, `\textasciitilde{}` |
| Words that stay on one line | `\mbox{New York}` |

## Structure and page

→ [1.6 Titles and sections](lesson-1.6-titles-and-sections.md)

| I want | Write |
| --- | --- |
| A section, a subsection | `\section{Data}`, `\subsection{Sample}` |
| A heading without a number | `\section*{Question 1}` |
| Two authors | `\author{Ann Smith \and Bo Li}` |
| No date | `\date{}` |
| An abstract | `\begin{abstract} Your text. \end{abstract}` |
| A table of contents | `\tableofcontents` |
| Line spacing of 1.5 | `\onehalfspacing` |
| A new page | `\newpage` |
| No indent | `\noindent Your text` |
| Smaller words | `{\small your words}` |
| No page number on this page | `\thispagestyle{empty}` |
| Page numbers i, ii, iii | `\pagenumbering{roman}` |
| Hide a whole part for now | `\iffalse` above it, `\fi` below it |

## Lists, quotations, code

→ [1.7 Lists, quotations and code](lesson-1.7-lists-quotes-code.md)

| I want | Write |
| --- | --- |
| Bullets | `\begin{itemize} \item One \item Two \end{itemize}` |
| Numbers | `\begin{enumerate} \item One \item Two \end{enumerate}` |
| (a), (b), (c) | `\begin{enumerate}[label=(\alph*)] \item One \end{enumerate}` |
| A long quotation | `\begin{quote} Your text. \end{quote}` |
| Code from a file | `\lstinputlisting{analysis.do}` |

## Formulas

→ [1.8 Formulas](lesson-1.8-write-a-formula.md) · [1.9 Derivations, cases, matrices](lesson-1.9-derivations-and-matrices.md)

| I want | Write |
| --- | --- |
| A symbol in a sentence | `$\beta$` |
| A formula with a number | `\begin{equation} y = x \end{equation}` |
| A formula without a number | `\[ y = x \]` |
| A regression model | `$y_{it} = \alpha + \beta x_{it} + \varepsilon_{it}$` |
| Fixed effects | `$y_{it} = \beta x_{it} + \alpha_i + \lambda_t + \varepsilon_{it}$` |
| A hat, a bar | `$\hat{\beta}$`, `$\bar{x}$` |
| A fraction, a sum | `$\frac{a}{b}$`, `$\sum_{i=1}^{n} x_i$` |
| Expected value, given *x* | `$\mathbb{E}[y \mid x]$` |
| A hypothesis | `$H_0\colon \beta = 0$` |
| A word in a formula | `$\text{wage}_i$` |
| Lines that meet at the equals sign | `\begin{align} a &= b \\ &= c \end{align}` |
| Two cases | `$D = \begin{cases} 1 & \text{if treated} \\ 0 & \text{otherwise} \end{cases}$` |
| A long formula on two lines | See [2.6](lesson-2.6-too-wide.md) |
| My own short name for something | `\newcommand{\gdp}{GDP per person}`. See [2.7](lesson-2.7-your-own-commands.md) |
| A comment under a part of a formula | `$\underbrace{a + b}_{\text{cost}}$` |
| A matrix | `$\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$` |

## Tables

→ [1.10 Tables](lesson-1.10-make-a-table.md)

```latex
\begin{table}[htbp]
  \centering
  \caption{Your title}
  \label{tab:main}
  \begin{tabular}{lcc}
    \toprule
            & (1)    & (2)    \\
    \midrule
    Log GDP & 8.41   & 9.77   \\
            & (0.36) & (0.73) \\
    \bottomrule
  \end{tabular}
\end{table}
```

| I want | Write |
| --- | --- |
| One more column | One more letter in `{lcc}`, and one more `&` in **every** row |
| A heading over two columns | `\multicolumn{2}{c}{Wages}` |
| A short line below it | `\cmidrule(lr){2-3}` |
| Stars | `8.41$^{***}$` |
| Numbers lined up at the decimal point, panels | See [2.3](lesson-2.3-regression-table.md) |
| A table straight from Stata, R or Python | `\input{main-table.tex}`. See [2.4](lesson-2.4-tables-from-software.md) |
| Text that wraps, a table over several pages or on its side | See [2.6](lesson-2.6-too-wide.md) |
| A note below the table | After `\end{tabular}`: an empty line, then `\small Note: Your note.` |

## Figures

→ [1.11 Figures](lesson-1.11-insert-a-figure.md)

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.8\linewidth]{income-life.pdf}
  \caption{Your title}
  \label{fig:main}
\end{figure}
```

**Cut off the edges of a picture:** `\includegraphics[trim={1cm 0cm 1cm 0cm}, clip, width=0.8\linewidth]{income-life.pdf}`. The order is left, bottom, right, top.

**Two or four pictures in one figure:** see [2.2](lesson-2.2-arrange-figures.md).

## Numbers and citations

→ [1.12 Numbers](lesson-1.12-numbers.md) · [1.13 Citations](lesson-1.13-cite-a-paper.md)

| I want | Write |
| --- | --- |
| "Table 1", "Figure 1" | `Table~\ref{tab:main}`, `Figure~\ref{fig:main}` |
| "equation (1)" | `equation~\eqref{eq:model}` |
| "Section 2" | `Section~\ref{sec:data}` |
| A name for one of these | `\label{tab:main}`, after `\caption` |
| Mankiw et al. (1992) | `\citet{mrw1992}` |
| (Mankiw et al., 1992) | `\citep{mrw1992}` |
| A page number in a citation | `\citep[p.~410]{mrw1992}` |
| Only the name, only the year | `\citeauthor{mrw1992}`, `\citeyear{mrw1992}` |
| The reference list | `\bibliographystyle{plainnat}` and `\bibliography{references}` |
| A data set, a working paper or a web page in the list | See [2.5](lesson-2.5-manage-references.md) |

## Special tasks

| I want | See |
| --- | --- |
| A hypothesis or a proposition with a number, a proof | [3.1](lesson-3.1-propositions-and-proofs.md) |
| Slides | [3.2](lesson-3.2-make-slides.md) |
| Table A.1 in an appendix | [3.3](lesson-3.3-number-an-appendix.md) |
| A journal's format, a version without names | [3.4](lesson-3.4-journal-format.md) |
| A letter to the reviewers, changes in blue | [3.5](lesson-3.5-answer-reviewers.md) |
| A causal graph, a timeline, a game tree | [3.6](lesson-3.6-draw-diagrams.md) |
| A thesis with chapters | [3.7](lesson-3.7-organize-a-thesis.md) |
| Notes from coauthors | [3.8](lesson-3.8-write-together.md) |

## A complete example

See all of this in one paper: [Project: write a complete paper](project-0-overview.md).

## Not here?

[1.14 How do I find the answer myself?](lesson-1.14-find-the-answer.md)

**More pages to look things up:** [Cheat sheets to print](lookup-cheat-sheets.md) · [Math symbols](lookup-symbols.md) · [Installation problems](lookup-installation.md) · [Write in Chinese](lookup-chinese.md) · [Move from Word](lookup-from-word.md) · [Check what AI writes](lookup-check-ai.md) · [Words you will meet](lookup-glossary.md) · [Templates](lookup-templates.md)
