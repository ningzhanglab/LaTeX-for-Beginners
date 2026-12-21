---
title: "Part 2. Text, Punctuation, and Document Structure"
---

[Learn](index.md) / Handbook

# Part 2. Text, Punctuation, and Document Structure

*Paragraphs, bold and italic, special characters, quotes and dashes, titles and abstracts, sections.*

This page follows Part 2 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=12). Source code is shown here; the PDF shows what it compiles to.

## 6. Plain Text, Paragraphs, and Line Breaks {#plain-text-paragraphs-and-line-breaks}

[PDF page 12](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=12)

You type ordinary prose normally.

**What you type**

~~~latex
This paper studies how households respond to a change in prices.
~~~

**What appears in the PDF** · [page 12](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=12)

This paper studies how households respond to a change in prices.

To create a new paragraph, leave a blank line in the source.

**What you type**

~~~latex
This is the first paragraph.

This is the second paragraph.
~~~

**What appears in the PDF** · [page 12](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=12)

This is the first paragraph.

This is the second paragraph.

!!! warning "Common mistake"
    Do not use repeated `\\` commands to create ordinary paragraph spacing. A blank source line is the normal paragraph break.

## 7. Bold, Italic, Emphasis, and Typewriter Text {#bold-italic-emphasis-and-typewriter-text}

[PDF page 13](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=13)

| Purpose | Source | Compiled result |
|---|---|---|
| Bold | `\textbf{important}` | **important** |
| Italic | `\textit{term}` | *term* |
| Emphasis | `\emph{key idea}` | *key idea* |
| Code/file name | `\texttt{main.tex}` | `main.tex` |

!!! tip "Beginner tip"
    In academic papers, use bold and italics sparingly. Section structure should do most of the organizational work.

## 8. Reserved Characters: Characters LaTeX Treats Specially {#reserved-characters-characters-latex-treats-specially}

[PDF page 13](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=13)

Some keyboard characters are instructions to LaTeX. If you want the literal character in prose, you must escape or replace it.

| Character | Type this to print it | Why it is special |
|---|---|---|
| &#37; | `\%` | Starts a comment. |
| &#36; | `\$` | Starts/ends inline math mode. |
| &#38; | `\&` | Separates columns/alignment points. |
| &#95; | `\_` | Creates a subscript in math mode. |
| &#35; | `\#` | Used for macro parameters. |
| &#123; | `\{` | Starts a grouped argument. |
| &#125; | `\}` | Ends a grouped argument. |
| ~ | `\textasciitilde` | `\~` is an accent command; bare `~` is a nonbreaking space. |
| ^ | `\textasciicircum` | Superscript operator in math mode. |
| &#92; | `\textbackslash` | Starts most LaTeX commands. |

**What you type**

~~~latex
R\&D spending increased by 5\%.
The replication file is data\_clean.csv.
The fee is \$25.
See Figure \#2.
~~~

**What appears in the PDF** · [page 13](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=13)

R&#38;D spending increased by 5&#37;.  The replication file is data&#95;clean.csv. The fee is &#36;25. See Figure &#35;2.

!!! warning "Common mistake"
    Typing `5%` without the backslash makes LaTeX treat the rest of that source line as a comment.

## 9. Comments: Notes That Do Not Print {#comments-notes-that-do-not-print}

[PDF page 13](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=13)

Anything after an unescaped percent sign is ignored until the end of that source line.

**What you type**

~~~latex
% TODO: rewrite this paragraph.
This sentence appears in the PDF. % private note to myself
~~~

**What appears in the PDF** · [page 13](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=13)

This sentence appears in the PDF.

Comments are useful for TODOs, temporarily disabling text, and organizing long source files.

## 10. Quotation Marks, Dashes, and Small Typography Habits {#quotation-marks-dashes-and-small-typography-habits}

[PDF page 14](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=14)

Traditional LaTeX quotation marks are typed with two backticks and two apostrophes.

**What you type**

~~~latex
``Identification requires a stronger assumption.''
~~~

**What appears in the PDF** · [page 14](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=14)

“Identification requires a stronger assumption.”

Use different numbers of hyphens for different dashes:

| Source | Result | Typical use |
|---|---|---|
| `1-5` | 1-5 | hyphen / simple connection |
| `1990--2000` | 1990–2000 | numerical range (en dash) |
| `word---word` | word—word | parenthetical break (em dash) |

For references, a tilde creates a nonbreaking space:

**What you type**

~~~latex
Table~\ref{tab:main}
Figure~\ref{fig:main}
Section~\ref{sec:data}
~~~

**What appears in the PDF** · [page 14](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=14)

For example, if the referenced objects are numbered 1, 2, and 3:

$$
\text{Table 1}\qquad \text{Figure 2}\qquad \text{Section 3}.
$$

The actual numbers are supplied automatically from the corresponding labels.

This keeps “Table” and its number on the same line.

## 11. Titles, Authors, Dates, and Abstracts {#titles-authors-dates-and-abstracts}

[PDF page 14](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=14)

**What you type**

~~~latex
\title{The Effect of X on Y}
\author{Your Name\\Your University}
\date{September 2026}

\begin{document}
\maketitle

\begin{abstract}
This paper studies ...
\end{abstract}
~~~

**What appears in the PDF** · [page 14](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=14)

> *Compiled output: see [page 14 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=14).*

If you do not want a date, use `\date{}`.

## 12. Sections and Subsections {#sections-and-subsections}

[PDF page 15](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=15)

**What you type**

~~~latex
\section{Introduction}
\subsection{Data Sources}
\subsubsection{Sample Construction}
~~~

**What appears in the PDF** · [page 15](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=15)

> > *Compiled output: see [page 15 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=15).*

The exact numbers depend on where these headings occur in the document.

LaTeX handles the numbering automatically. Do not type “1. Introduction” yourself.

For an unnumbered heading:

~~~latex
\section*{Acknowledgments}
~~~

## 13. A Beginner-Friendly Research Paper Structure {#a-beginner-friendly-research-paper-structure}

[PDF page 15](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=15)

A common empirical-paper skeleton is:

~~~latex
\section{Introduction}
\section{Background or Institutional Setting}
\section{Data}
\section{Research Design or Empirical Strategy}
\section{Results}
\section{Robustness and Extensions}
\section{Conclusion}
~~~

The exact headings depend on the paper. LaTeX does not determine your research structure; it only typesets it consistently.

---

[← Part 1](part-01.md) · [All parts](index.md#handbook) · [Part 3 →](part-03.md)
