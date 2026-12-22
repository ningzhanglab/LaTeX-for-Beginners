---
title: "Part 6. Gap Check: More Small Commands Beginners Commonly Miss"
---

[Learn](index.md) / Handbook

# Part 6. Gap Check: More Small Commands Beginners Commonly Miss

*More small commands beginners miss: lists, fraction sizes, absolute values, accents, dots.*

This page follows Part 6 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46). Source code is shown here; the PDF shows what it compiles to.

The commands here are not exotic tricks. They are small pieces of LaTeX that experienced users reach for repeatedly, especially when polishing research papers, referee responses, appendices, and course notes.

## 57. A Command Name Can Eat the Space After It {#a-command-name-can-eat-the-space-after-it}

[PDF page 46](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46)

A beginner often writes a command followed by ordinary text and is surprised that the space disappears.

**What you type**

~~~latex
\LaTeX is useful.
\LaTeX{} is useful.
\LaTeX\ is useful.
~~~

**What appears in the PDF** · [page 46](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46)

LaTeX is useful.

LaTeX is useful.

LaTeXis useful.

**What it means**

A command made only of letters, such as `\LaTeX`, consumes the following source-space while TeX decides where the command name ends. The empty braces in `{}` end the command without printing anything. The control-space `\ ` explicitly inserts a normal space.

!!! tip "Beginner tip"
    For commands that produce text, `{}` is usually the cleanest way to preserve the following space: `\LaTeX{} paper`.

### Abbreviations followed by a normal space

LaTeX treats a period after a lowercase or uppercase sequence as potentially sentence-ending. When the period is part of an abbreviation, a control-space can be useful:

**What you type**

~~~latex
Prof.\ Smith
U.S.\ data
Fig.\ 2
~~~

**What appears in the PDF** · [page 46](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46)

Prof. Smith  U.S. data  Fig. 2

## 58. More Spacing Tools: enspace, hspace*, and vfill {#more-spacing-tools-enspace-hspace-and-vfill}

[PDF page 46](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46)

The earlier spacing chapter covered the commands you will use most often. Three additional ones are worth recognizing.

| Command | What it does |
|---|---|
| `\enspace` | Inserts a horizontal space roughly half an em wide. |
| `\hspace*{...}` | Like `\hspace`, but the space is preserved even at the beginning or end of a line. |
| `\vfill` | Inserts flexible vertical space that expands to fill the available height. |

**What you type**

~~~latex
$A\enspace B$

\hspace*{2em}Indented with explicit space.
~~~

**What appears in the PDF** · [page 46](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46)

\(A\enspace B\)

Indented with explicit space.

A simple use of `\vfill` is to push material toward opposite ends of a fixed-height box:

**What you type**

~~~latex
\begin{minipage}[t][1.2in][t]{0.62\textwidth}
Top line
\vfill
Bottom line
\end{minipage}
~~~

**What appears in the PDF** · [page 46](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46)

> *Compiled output: see [page 46 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=46).*

!!! warning "Common mistake"
    Do not use manual spacing to repair the overall layout of a paper. If many paragraphs require custom `\hspace` or `\vspace`, the underlying structure probably needs fixing.

## 59. Lists: itemize, enumerate, and description {#lists-itemize-enumerate-and-description}

[PDF page 47](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=47)

Lists appear in theory assumptions, data descriptions, referee responses, research plans, and appendices.

### Bullets with itemize

**What you type**

~~~latex
\begin{itemize}
  \item Administrative employment records
  \item County-level income data
  \item Firm characteristics
\end{itemize}
~~~

**What appears in the PDF** · [page 47](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=47)

- Administrative employment records
- County-level income data
- Firm characteristics

### Numbered lists with enumerate

**What you type**

~~~latex
\begin{enumerate}
  \item Construct the analysis sample.
  \item Estimate the baseline specification.
  \item Report robustness checks.
\end{enumerate}
~~~

**What appears in the PDF** · [page 47](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=47)

1. Construct the analysis sample.
2. Estimate the baseline specification.
3. Report robustness checks.

Because this handbook loads `enumitem`, you can change the label style easily:

**What you type**

~~~latex
\begin{enumerate}[label=(\roman*)]
  \item relevance
  \item exclusion
  \item monotonicity
\end{enumerate}
~~~

**What appears in the PDF** · [page 47](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=47)

1. relevance
2. exclusion
3. monotonicity

### Term–definition lists with description

**What you type**

~~~latex
\begin{description}
  \item[Outcome.] Annual earnings.
  \item[Treatment.] Program eligibility.
  \item[Sample.] Workers aged 25--54.
\end{description}
~~~

**What appears in the PDF** · [page 47](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=47)

- **Outcome.** — Annual earnings.
- **Treatment.** — Program eligibility.
- **Sample.** — Workers aged 25–54.

## 60. Fraction Size: frac, dfrac, tfrac, and displaystyle {#fraction-size-frac-dfrac-tfrac-and-displaystyle}

[PDF page 49](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=49)

The ordinary command `\frac` adapts to its context. Sometimes you want explicit control.

| Command | Use |
|---|---|
| `\frac{a}{b}` | Normal context-sensitive fraction. |
| `\dfrac{a}{b}` | Force display-style fraction. |
| `\tfrac{a}{b}` | Force compact text-style fraction. |
| `\displaystyle` | Force display-style math for the following expression. |

**What you type**

~~~latex
Inline: $\frac{1}{n}\sum_i x_i$

Larger inline: $\dfrac{1}{n}\sum_i x_i$

Compact: $\tfrac{1}{2}\sigma^2$

$\displaystyle \sum_{i=1}^{n} x_i$
~~~

**What appears in the PDF** · [page 49](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=49)

Inline: \(\frac{1}{n}\sum_i x_i\)

Larger inline: \(\dfrac{1}{n}\sum_i x_i\)

Compact: \(\tfrac{1}{2}\sigma^2\)

\(\displaystyle \sum_{i=1}^{n} x_i\)

!!! warning "Common mistake"
    Large display-style fractions can make a line of prose look uneven. Use `\dfrac` only when the larger fraction genuinely improves readability.

## 61. Absolute Values, Norms, Angles, and Conditional Bars {#absolute-values-norms-angles-and-conditional-bars}

[PDF page 49](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=49)

For mathematical delimiters, use semantic delimiter commands rather than typing keyboard characters blindly.

**What you type**

~~~latex
\lvert x \rvert
\lVert \beta \rVert
\langle x,y \rangle
\left\lvert \frac{x}{y} \right\rvert
\left\{x \middle| x>0\right\}
~~~

**What appears in the PDF** · [page 49](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=49)

$$
\lvert x \rvert
\qquad
\lVert \beta \rVert
\qquad
\langle x,y \rangle
\qquad
\left\lvert \frac{x}{y} \right\rvert
\qquad
\left\{x \middle| x>0\right\}.
$$

**What it means**

- `\lvert...\rvert`: absolute values.
- `\lVert...\rVert`: norms.
- `\langle...\rangle`: angle brackets or inner products.
- `\middle|`: a conditional bar whose height matches surrounding `\left` and `\right` delimiters.

## 62. Binomial Coefficients, Boxes, and Wider Accents {#binomial-coefficients-boxes-and-wider-accents}

[PDF page 50](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=50)

A few compact commands are useful in theory notes, proofs, and appendices.

**What you type**

~~~latex
\binom{n}{k}
\boxed{\beta>0}
\widehat{\beta_1+\beta_2}
\widetilde{Y}_{it}
\overline{X}_g
\vec{x}
\dot{x}_t
\ddot{x}_t
~~~

**What appears in the PDF** · [page 50](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=50)

$$
\binom{n}{k}
\qquad
\boxed{\beta>0}
\qquad
\widehat{\beta_1+\beta_2}
\qquad
\widetilde{Y}_{it}
\qquad
\overline{X}_g
\qquad
\vec{x}
\qquad
\dot{x}_t
\qquad
\ddot{x}_t.
$$

!!! tip "Beginner tip"
    `\widehat` and `\widetilde` are preferable to `\hat` and `\tilde` when the accent must span several symbols.

## 63. Two More Equation Environments: gather and multline {#two-more-equation-environments-gather-and-multline}

[PDF page 50](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=50)

You already learned `equation`, `align`, `split`, and `aligned`. Two other `amsmath` environments solve different layout problems.

### gather: centered equations with no alignment point

Use `gather` when several displayed equations belong together but do not need their equals signs aligned.

**What you type**

~~~latex
\begin{gather*}
E[u_i]=0,\\
\operatorname{Var}(u_i)=\sigma^2,\\
E[u_i x_i]=0.
\end{gather*}
~~~

**What appears in the PDF** · [page 50](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=50)

$$
\begin{gather*}
E[u_i]=0,\\
\operatorname{Var}(u_i)=\sigma^2,\\
E[u_i x_i]=0.
\end{gather*}
$$

### multline: one long equation over several lines

Use `multline` for one long equation that does not have a natural alignment point.

**What you type**

~~~latex
\begin{multline*}
Q(\theta)
= \sum_{i=1}^{n} q_i(\theta)
  + \lambda_1 P_1(\theta) \\
  + \lambda_2 P_2(\theta)
  + \lambda_3 P_3(\theta).
\end{multline*}
~~~

**What appears in the PDF** · [page 50](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=50)

$$
\begin{multline*}
Q(\theta)
= \sum_{i=1}^{n} q_i(\theta)
  + \lambda_1 P_1(\theta) \\
  + \lambda_2 P_2(\theta)
  + \lambda_3 P_3(\theta).
\end{multline*}
$$

### tag: give an equation a custom visible tag

**What you type**

~~~latex
\begin{equation*}
Y_i = \alpha + \beta X_i + u_i.
\tag{A1}
\end{equation*}
~~~

**What appears in the PDF** · [page 50](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=50)

$$
\begin{equation*}
Y_i = \alpha + \beta X_i + u_i.
\tag{A1}
\end{equation*}
$$

!!! warning "Common mistake"
    Do not manually tag ordinary equations just to obtain the number you want. Use automatic numbering and `\label`/`\ref`. Manual tags are mainly useful when reproducing an external numbering convention.

## 64. Allowing a Break in a Long Mathematical Expression {#allowing-a-break-in-a-long-mathematical-expression}

[PDF page 51](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=51)

A long inline expression may create an overfull line because TeX has too few legal break points. `\allowbreak` adds a possible break without forcing one.

**What you type**

~~~latex
$X_{it}=(age_{it},\allowbreak education_{it},
\allowbreak experience_{it},\allowbreak income_{it})$
~~~

**What appears in the PDF** · [page 51](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=51)

If the line fits, the PDF simply shows

$$
X_{it}=(age_{it}, education_{it}, experience_{it}, income_{it}).
$$

If space is tight, LaTeX is allowed to break the line at an `\allowbreak` location.

**What it means**

If the line fits, nothing visible happens. If the line is too long, LaTeX may break at an `\allowbreak`. This is useful for long lists of variables or parameters.

!!! warning "Common mistake"
    First ask whether the expression should be displayed on its own line. Do not sprinkle `\allowbreak` everywhere to hide poor equation design.

## 65. textwidth, linewidth, and columnwidth: Which Width Should You Use? {#textwidth-linewidth-and-columnwidth-which-width-should-you-use}

[PDF page 52](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=52)

These length commands look similar but refer to different available widths.

| Length | Meaning |
|---|---|
| `\textwidth` | Width of the main text block on the page. |
| `\linewidth` | Width currently available in the local environment. Inside a `minipage` or `subfigure`, this is usually the safest choice. |
| `\columnwidth` | Width of one column. In a one-column article it is usually the same as `\textwidth`; in a two-column document it is smaller. |

Load `graphicx` and `subcaption`. Supply both image files or replace their names.

**What you type**

~~~latex
\begin{figure}
  \centering
  \includegraphics[width=0.8\textwidth]{overview.pdf}\par
  \begin{subfigure}{0.48\textwidth}
    \includegraphics[width=\linewidth]{panel_a.pdf}
  \end{subfigure}
\end{figure}
~~~

**What appears in the PDF** · [page 52](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=52)

> *Compiled output: see [page 52 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=52).*

!!! tip "Beginner tip"
    Inside a `subfigure`, `minipage`, table cell, or other nested box, `\linewidth` often means what you actually want.

## 66. graphicspath: Stop Repeating the Figures Folder {#graphicspath-stop-repeating-the-figures-folder}

[PDF page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

If nearly all graphics live in the same folder, tell `graphicx` where to look.

**What you type**

~~~latex
\graphicspath{{figures/}{figures/appendix/}}

% Later:
\includegraphics[width=.8\textwidth]{main_result.pdf}
~~~

**What appears in the PDF** · [page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

The `\graphicspath` declaration prints nothing. Later, the `\includegraphics` command searches the listed folders and places `main_result.pdf` at 80&#37; of the text width.

**What it means**

LaTeX first looks in the current directory, then in the listed graphics directories. The double braces are intentional: each path is wrapped in its own pair of braces.

!!! tip "Beginner tip"
    Many research projects still prefer explicit paths such as `figures/main_result.pdf` because they make the source easier to audit. Either convention is fine if the project is consistent.

## 67. Four Table Controls That Save a Lot of Frustration {#four-table-controls-that-save-a-lot-of-frustration}

[PDF page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

### tabcolsep: horizontal padding between columns

**What you type**

~~~latex
{\setlength{\tabcolsep}{4pt}
\begin{tabular}{lcc}
...
\end{tabular}}
~~~

**What appears in the PDF** · [page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

> *Compiled output: see [page 53 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53).*

| Variable | A | B |
|---|---|---|
| Treatment | 0.12 | 0.03 |

The columns use 4 pt of horizontal padding.

The braces keep the change local to that table.

### arraystretch: vertical row spacing

**What you type**

~~~latex
{\renewcommand{\arraystretch}{1.15}
\begin{tabular}{lcc}
...
\end{tabular}}
~~~

**What appears in the PDF** · [page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

| Variable | A | B |
|---|---|---|
| Treatment | 0.12 | 0.03 |
| Control | 0.08 | 0.01 |

The rows are slightly taller than the default.

A value larger than 1 makes rows taller.

### p&#123;width&#125;: a column that wraps long text

**What you type**

~~~latex
\begin{tabular}{p{0.25\textwidth}p{0.65\textwidth}}
Variable & Definition \\
...
\end{tabular}
~~~

**What appears in the PDF** · [page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

| prule Variable | Definition |
|---|---|
| Outcome | This longer definition wraps automatically inside the fixed-width paragraph column. |

Unlike `l`, `c`, and `r`, a `p{...}` column wraps paragraphs automatically.

### @&#123;&#125;: remove or customize edge padding

**What you type**

~~~latex
\begin{tabular}{@{}lcc@{}}
...
\end{tabular}
~~~

**What appears in the PDF** · [page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

| Variable | A | B |
|---|---|---|
| Treatment | 0.12 | 0.03 |

The empty `@{}` entries remove the normal outer padding.

The empty `@{}` at both ends removes the normal outer column padding. This is one reason professional tables often align more cleanly with surrounding text.

### shortstack: a quick two-line column heading

**What you type**

~~~latex
\begin{tabular}{lcc}
\toprule
 & \shortstack{Annual\\earnings}
 & \shortstack{Employment\\rate} \\
\midrule
Treatment & 0.12 & 0.03 \\
\bottomrule
\end{tabular}
~~~

**What appears in the PDF** · [page 53](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53)

> *Compiled output: see [page 53 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=53).*

!!! warning "Common mistake"
    If headings are becoming very complicated, rethink the table structure before stacking three or four lines into every cell.

## 68. minipage and parbox: Small Independent Text Blocks {#minipage-and-parbox-small-independent-text-blocks}

[PDF page 55](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=55)

Both commands create a box with its own line width.

### minipage: best for multi-line blocks

**What you type**

~~~latex
\begin{minipage}[t]{0.46\textwidth}
\textbf{Sample A}

Workers aged 25--40.
\end{minipage}
\hfill
\begin{minipage}[t]{0.46\textwidth}
\textbf{Sample B}

Workers aged 41--54.
\end{minipage}
~~~

**What appears in the PDF** · [page 55](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=55)

> *Compiled output: see [page 55 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=55).*

### parbox: convenient for a smaller inline text box

**What you type**

~~~latex
\parbox{0.65\textwidth}{
This note wraps within a fixed-width box.
}
~~~

**What appears in the PDF** · [page 55](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=55)

> *Compiled output: see [page 55 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=55).*

## 69. More natbib Citation Commands Worth Knowing {#more-natbib-citation-commands-worth-knowing}

[PDF page 56](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=56)

Part 10 explains `\citet` and `\citep`. These additional commands are useful when you need the pieces of a citation separately.

| Command | Meaning | Typical output |
|---|---|---|
| `\citeauthor{key}` | Author name only | Author |
| `\citeyear{key}` | Year only | 2020 |
| `\citealp{key}` | Author-year without outer parentheses | Author, 2020 |
| `\citealt{key}` | Textual-style citation without parentheses around year | Author 2020 |
| `\nocite{key}` | Put an item in the bibliography without citing it in the text | no visible text here |
| `\nocite{*}` | Include every entry from the bibliography database | no visible text here |

**What you type**

~~~latex
\citeauthor{acemoglu2024}
\citeyear{acemoglu2024}
\citealp{acemoglu2024}
\nocite{workingpaper2025}
~~~

**What appears in the PDF** · [page 56](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=56)

With a bibliography entry whose author is Acemoglu and year is 2024, the visible pieces are conceptually:

> Acemoglu  2024  Acemoglu, 2024

The `\nocite` line prints no citation at that location; it only adds the entry to the bibliography.

!!! warning "Common mistake"
    Do not manually type author names and years merely to imitate a citation. If the statement is a citation, let the bibliography system generate it.

## 70. Page Numbering and Page Style Commands {#page-numbering-and-page-style-commands}

[PDF page 56](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=56)

Journal templates usually control these settings for you, but they are useful for working papers, appendices, referee responses, and course documents.

| Command | Purpose |
|---|---|
| `\pagestyle{plain}` | Use a simple page style, usually page numbers. |
| `\pagestyle{empty}` | Suppress headers and footers on all following pages. |
| `\thispagestyle{empty}` | Suppress header/footer on this page only. |
| `\pagenumbering{roman}` | Use i, ii, iii, ... and reset the page counter. |
| `\pagenumbering{arabic}` | Use 1, 2, 3, ... and reset the page counter. |
| `\setcounter{page}{1}` | Set the current page counter manually. |

**What you type**

~~~latex
\thispagestyle{empty}

\pagenumbering{roman}
% front matter

\clearpage
\pagenumbering{arabic}
% main paper
~~~

**What appears in the PDF** · [page 56](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=56)

These commands mainly affect page furniture rather than body text: the first page has no header/footer, front matter uses roman page numbers (*i*, *ii*, …), and after the clear page the main text restarts with arabic numbers (1, 2, …).

!!! warning "Common mistake"
    Do not override page styles in a journal or conference template unless the instructions explicitly allow it.

## 71. Unnumbered Sections That Still Appear in the Contents {#unnumbered-sections-that-still-appear-in-the-contents}

[PDF page 57](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=57)

The starred form removes automatic numbering:

**What you type**

~~~latex
\section*{Acknowledgments}
~~~

**What appears in the PDF** · [page 57](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=57)

> > *Compiled output: see [page 57 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=57).*

The heading is unnumbered.

If you also want the unnumbered section in a table of contents:

**What you type**

~~~latex
\section*{Acknowledgments}
\addcontentsline{toc}{section}{Acknowledgments}
~~~

**What appears in the PDF** · [page 57](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=57)

> > *Compiled output: see [page 57 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=57).*

The heading remains unnumbered, and “Acknowledgments” is also added to the table of contents.

**What it means**

The three arguments of `\addcontentsline` mean: write to the table of contents (`toc`), use section-level formatting (`section`), and print the text `Acknowledgments`.

!!! tip "Beginner tip"
    Most journal articles do not need a table of contents. This command is more relevant for dissertations, long reports, notes, and handbooks like this one.

## 72. Line Breaking and Hyphenation: Small Rescue Tools {#line-breaking-and-hyphenation-small-rescue-tools}

[PDF page 58](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=58)

### newline versus a new paragraph

**What you type**

~~~latex
First line.\newline
Second line.

New paragraph after a blank source line.
~~~

**What appears in the PDF** · [page 58](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=58)

First line. Second line.

New paragraph after a blank source line.

**What it means**

`\newline` starts a new line but does not start a new paragraph. In ordinary prose, a blank line is usually the correct way to begin a new paragraph.

### A discretionary hyphen with &#92;-

If LaTeX refuses to break a rare or technical word well, you can mark an allowed hyphenation point:

**What you type**

~~~latex
hetero\-geneity
counter\-factual
~~~

**What appears in the PDF** · [page 58](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=58)

Normally the words appear as *heterogeneity* and *counterfactual*. A hyphen is printed only if LaTeX actually breaks a line at the discretionary point.

The hyphen appears only if LaTeX actually breaks the word at that point.

### Declare hyphenation for a whole document

**What you type**

~~~latex
\hyphenation{hetero-geneity counter-factual}
~~~

**What appears in the PDF** · [page 58](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=58)

Nothing is printed by this preamble command. It tells LaTeX that *heterogeneity* may break as hetero-geneity and *counterfactual* as counter-factual when line breaking requires it.

Put `\hyphenation` in the preamble.

### emergencystretch: a last-resort paragraph safety valve

**What you type**

~~~latex
\setlength{\emergencystretch}{2em}
~~~

**What appears in the PDF** · [page 58](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=58)

Nothing is printed directly. LaTeX gains up to 2 em of extra stretch when it is trying to repair difficult paragraph line breaks.

This gives TeX a little extra flexibility when it is struggling to avoid overfull lines.

!!! warning "Common mistake"
    Do not use `\emergencystretch` as a substitute for fixing a genuinely unbreakable URL, a too-wide equation, or a bad table. It is a global typography adjustment.

## 73. One More Useful Distinction: center vs. centering {#one-more-useful-distinction-center-vs-centering}

[PDF page 59](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=59)

Both can center material, but they behave differently.

**What you type**

~~~latex
\begin{center}
Centered paragraph.
\end{center}

\begin{figure}
  \centering
  \includegraphics{figure.pdf}
\end{figure}
~~~

**What appears in the PDF** · [page 59](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=59)

Centered paragraph.

> *Compiled output: see [page 59 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=59).*

Both are centered; the `center` environment also adds vertical space around itself, whereas `\centering` is a declaration used inside the figure.

**What it means**

The `center` environment adds vertical space before and after itself. The declaration `\centering` changes alignment without adding that extra environment spacing. Inside `figure` and `table`, `\centering` is normally preferred.

## 74. A Second Fast Lookup: Commands Added After the Gap Check {#a-second-fast-lookup-commands-added-after-the-gap-check}

[PDF page 60](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=60)

| I need to... | Try this |
|---|---|
| keep a space after a text-producing command | `{}` or `\ ` |
| insert a medium fixed horizontal space | `\enspace` |
| preserve horizontal space at a line edge | `\hspace*` |
| push material vertically apart | `\vfill` |
| make bullets | `itemize` |
| make numbered conditions | `enumerate` |
| make term–definition entries | `description` |
| force a large fraction | `\dfrac` |
| force a compact fraction | `\tfrac` |
| write an absolute value | `\lvert...\rvert` |
| write a norm | `\lVert...\rVert` |
| write an inner product | `\langle...\rangle` |
| write a binomial coefficient | `\binom` |
| span an accent over several symbols | `\widehat`, `\widetilde` |
| center several unrelated equations | `gather` |
| break one long displayed equation | `multline` |
| offer a legal break inside long inline math | `\allowbreak` |
| size a graphic to its local container | `\linewidth` |
| declare default figure folders | `\graphicspath` |
| tighten table columns | `\tabcolsep` |
| increase table row height | `\arraystretch` |
| wrap long text in a table column | `p{...}` |
| make a two-line table header quickly | `\shortstack` |
| put two text blocks side by side | `minipage` |
| print only a citation author | `\citeauthor` |
| print only a citation year | `\citeyear` |
| suppress the page style on one page | `\thispagestyle{empty}` |
| add an unnumbered section to the TOC | `\addcontentsline` |
| allow a manual word-break point | `\-` |

!!! tip "Beginner tip"
    The goal is not to memorize this table. It gives you search vocabulary. When you know the name of the tool, you can quickly look up the exact syntax later.

---

[← Part 5](part-05.md) · [All parts](index.md#handbook) · [Part 7 →](part-07.md)
