---
title: "Part 10. Cross-References, Footnotes, Links, and Citations"
---

[Learn](index.md) / Handbook

# Part 10. Cross-References, Footnotes, Links, and Citations

*Labels, footnotes, links, and natbib citations with a .bib file.*

This page follows Part 10 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=74). Source code is shown here; the PDF shows what it compiles to.

## 100. Labels and References {#labels-and-references}

[PDF page 74](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=74)

Give important objects a label and let LaTeX insert the current number.

| Object | Label convention | Refer with |
|---|---|---|
| Equation | `eq:baseline` | `Equation~\eqref{eq:baseline}` |
| Table | `tab:main` | `Table~\ref{tab:main}` |
| Figure | `fig:event` | `Figure~\ref{fig:event}` |
| Section | `sec:data` | `Section~\ref{sec:data}` |
| Appendix | `app:proofs` | `Appendix~\ref{app:proofs}` |

The prefixes are for humans, not LaTeX. They make labels easier to manage.

## 101. Where Should the label Go? {#where-should-the-label-go}

[PDF page 74](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=74)

For figures and tables, put `\label` **after** `\caption`.

~~~latex
\caption{Main Results}
\label{tab:main}
~~~

For equations, put the label inside the equation environment.

!!! warning "Common mistake"
    If a table reference shows the section number instead of the table number, your `\label` may be before the caption.

## 102. Footnotes {#footnotes}

[PDF page 75](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=75)

**What you type**

~~~latex
This restriction is standard.\footnote{A longer explanation can go here.}
~~~

**What appears in the PDF** · [page 75](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=75)

This restriction is standard. (Footnote: A longer explanation can go here.)

LaTeX numbers footnotes automatically.

## 103. URLs and Hyperlinks {#urls-and-hyperlinks}

[PDF page 75](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=75)

With `hyperref` loaded:

**What you type**

~~~latex
\url{https://www.nber.org/}

\href{https://www.nber.org/}{NBER website}
~~~

**What appears in the PDF** · [page 75](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=75)

<https://www.nber.org/>

[NBER website](https://www.nber.org/)

Use `\url{...}` for long URLs because it handles line breaking better than plain text.

## 104. Citations: natbib Basics {#citations-natbib-basics}

[PDF page 75](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=75)

With `natbib`, the two commands you will use constantly are:

| Command | Use | Typical output |
|---|---|---|
| `\citet{key}` | Author is part of your sentence | Author (2020) |
| `\citep{key}` | Entire citation is parenthetical | (Author, 2020) |

**What you type**

~~~latex
\citet{sample2020} develops the framework.
A related literature studies this question \citep{sample2020}.
~~~

**What appears in the PDF** · [page 75](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=75)

With a sample bibliography entry “Author (2020),” the PDF would read:

> Author (2020) develops the framework.  A related literature studies this question (Author, 2020).

The actual author names and year come from `references.bib`.

For this handbook, we will not execute those example keys, but in a real paper they refer to entries in `references.bib`.

## 105. Your references.bib File {#your-references-bib-file}

[PDF page 76](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=76)

A journal article entry might look like:

~~~latex
@article{sample2020,
  author  = {Author, Alice and Scholar, Bob},
  title   = {A Sample Economics Paper},
  journal = {Journal of Economic Examples},
  year    = {2020},
  volume  = {10},
  number  = {2},
  pages   = {100--125},
  doi     = {10.xxxx/example}
}
~~~

At the end of your main `.tex` file:

~~~latex
\bibliographystyle{plainnat}
\bibliography{references}
~~~

Do not write `references.bib` inside `\bibliography{}`; write only the base name `references`.

## 106. Citation Variants You May Need {#citation-variants-you-may-need}

[PDF page 76](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=76)

~~~latex
\citep{key1,key2}        % multiple papers
\citep[see][]{key}       % (see Author, 2020)
\citep[p.~12]{key}       % page citation
\citet*{key}             % full author list (style-dependent)
~~~

!!! warning "Common mistake"
    If citations show as question marks, check the citation key spelling, bibliography commands, and compile cycle before rewriting everything.

---

[← Part 9](part-09.md) · [All parts](index.md#handbook) · [Part 11 →](part-11.md)
