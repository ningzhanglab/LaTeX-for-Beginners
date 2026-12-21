---
title: "Part 12. Appendices, Project Organization, and Reuse"
---

[Learn](index.md) / Handbook

# Part 12. Appendices, Project Organization, and Reuse

*Appendices, splitting a paper into files, custom commands, draft notes, safe file names.*

This page follows Part 12 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=97). Source code is shown here; the PDF shows what it compiles to.

## 144. Appendices {#appendices}

[PDF page 97](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=97)

**What you type**

~~~latex
\clearpage
\appendix

\section{Additional Results}
\label{app:results}

\section{Additional Figures}
~~~

**What appears in the PDF** · [page 97](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=97)

After the page break, appendix mode changes the section labels to letters. The visible headings are conceptually:

> > *Compiled output: see [page 97 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=97).*

After `\appendix`, standard article sections are normally labeled with letters.

## 145. Page Breaks: newpage vs. clearpage {#page-breaks-newpage-vs-clearpage}

[PDF page 97](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=97)

- `\newpage`: starts a new page.
- `\clearpage`: places pending figures/tables first, then starts a new page.

For starting an appendix or references section after many floats, `\clearpage` is often useful.

## 146. Splitting a Large Paper into Files {#splitting-a-large-paper-into-files}

[PDF page 97](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=97)

A dissertation chapter or long paper becomes easier to manage if sections are separated.

~~~latex
project/
  main.tex
  sections/
    introduction.tex
    data.tex
    methods.tex
    results.tex
  figures/
  tables/
  references.bib
~~~

In `main.tex`:

~~~latex
\begin{document}
\maketitle

\input{sections/introduction}
\input{sections/data}
\input{sections/methods}
\input{sections/results}

\end{document}
~~~

The section files usually contain only content, not another `\documentclass` or `\begin{document}`.

## 147. Custom Commands: Avoid Re-Typing Long Notation {#custom-commands-avoid-re-typing-long-notation}

[PDF page 98](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=98)

Suppose you repeatedly write expectations and probabilities. Put in the preamble:

~~~latex
\newcommand{\E}{\mathbb{E}}
\newcommand{\Prob}{\mathbb{P}}
~~~

Then:

**What you type**

~~~latex
$\E[Y\mid X]$ and $\Prob(A)$
~~~

**What appears in the PDF** · [page 98](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=98)

\(\E[Y\mid X]\) and \(\Prob(A)\).

!!! tip "Beginner tip"
    Custom commands are valuable when notation appears many times. Do not create a macro for every one-off symbol.

## 148. Draft Comments and Temporary Notes {#draft-comments-and-temporary-notes}

[PDF page 98](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=98)

The simplest private note is a source comment:

~~~latex
% TODO: explain identification more clearly.
~~~

You can also define a visible draft command:

~~~latex
\newcommand{\todo}[1]{\textbf{[TODO: #1]}}
~~~

Then `\todo{rewrite this paragraph}` prints a visible reminder. Remove or disable such notes before submission.

## 149. Safe File Names {#safe-file-names}

[PDF page 99](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=99)

Prefer:

~~~latex
main.tex
references.bib
fig_event_study.pdf
tab_summary.tex
~~~

Avoid complicated punctuation and ambiguous file names. Spaces may work in modern systems, but simple names reduce cross-platform problems.

---

[← Part 11](part-11.md) · [All parts](index.md#handbook) · [Part 13 →](part-13.md)
