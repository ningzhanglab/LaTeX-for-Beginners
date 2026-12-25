---
title: "Part 11. Research Paper-Writing Patterns You Will Actually Reuse"
---

[Learn](index.md) / Handbook

# Part 11. Research Paper-Writing Patterns You Will Actually Reuse

*Reusable patterns for real papers: title page, abstract, notation, theorems, results sections, tables from software.*

This page follows Part 11 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=76). Source code is shown here; the PDF shows what it compiles to.

## 107. Front Matter: Title, Affiliation, Contact, and Thanks {#front-matter-title-affiliation-contact-and-thanks}

[PDF page 76](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=76)

Research papers often need more information than a simple name under the title. A common pattern is to put the affiliation directly under the author name and use `\thanks` for contact information or acknowledgments.

**What you type**

~~~latex
\title{Why Does X Affect Y?}

\author{
Alice Researcher\thanks{Department of Economics,
Example University. Email: alice@example.edu.}
}

\date{September 2026}

\begin{document}
\maketitle
\end{document}
~~~

**What appears in the PDF** · [page 76](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=76)

> *Compiled output: see [page 76 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=76).*

<sup>*</sup>Department of Economics, Example University. Email: alice@example.edu.

**What it means**

- `\thanks{...}` creates a title-page footnote.
- You can use it for affiliation, email, acknowledgments, funding, or a disclosure statement.
- For a working paper, keep the title block simple unless your department or conference has a required format.

!!! warning "Common mistake"
    Do not manually type an asterisk and then manually create a footnote. Let `\thanks` keep the marker and note connected.

## 108. Two or More Authors {#two-or-more-authors}

[PDF page 77](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=77)

For an early draft, the simplest approach is often enough:

**What you type**

~~~latex
\author{
Alice Researcher\\Example University
\and
Bob Economist\\Another University
}
~~~

**What appears in the PDF** · [page 77](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=77)

Alice Researcher   Bob Economist  Example University   Another University

The command `\and` tells the standard `article` class to separate authors. More elaborate journal title pages may require a journal template or a package, but beginners should first learn the standard mechanism.

## 109. Abstract, Keywords, and JEL Codes {#abstract-keywords-and-jel-codes}

[PDF page 78](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=78)

A compact research-paper front matter block often includes an abstract followed by keywords or field-specific classification codes. The example below uses JEL codes from economics.

**What you type**

~~~latex
\begin{abstract}
This paper studies how X affects Y using newly assembled data.
The analysis documents three main findings and discusses their
implications for Z.
\end{abstract}

\noindent\textbf{Keywords:} labor markets, firms, productivity

\noindent\textbf{JEL codes:} J24, J31, O33
~~~

**What appears in the PDF** · [page 78](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=78)

> *Compiled output: see [page 78 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=78).*

**Keywords:** labor markets, firms, productivity

**JEL codes:** J24, J31, O33

!!! tip "Beginner tip"
    The exact JEL codes belong to your research topic. The LaTeX lesson here is simply how to typeset a compact metadata block.

## 110. Writing the Introduction with LaTeX, Not Fighting LaTeX {#writing-the-introduction-with-latex-not-fighting-latex}

[PDF page 78](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=78)

Your introduction is mostly ordinary prose. Do not put ordinary words into math mode, and do not add manual line breaks after every sentence.

**What you type**

~~~latex
\section{Introduction}
\label{sec:introduction}

How does X affect Y? This question matters because ...

This paper makes three contributions. First, ... Second, ...
Third, ...

The rest of the paper is organized as follows. Section~\ref{sec:data}
describes the data, Section~\ref{sec:design} explains the research
design, and Section~\ref{sec:results} presents the main results.
~~~

**What appears in the PDF** · [page 78](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=78)

**1 Introduction**

How does X affect Y? This question matters because ...

This paper makes three contributions. First, ... Second, ... Third, ...

The rest of the paper is organized as follows. Section 3 describes the data, Section 4 explains the research design, and Section 5 presents the main results.

!!! tip "Beginner tip"
    Use cross-references even while drafting. If sections move later, LaTeX updates the numbers automatically.

## 111. Defining Variables Clearly in Prose {#defining-variables-clearly-in-prose}

[PDF page 79](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=79)

Quantitative papers repeatedly introduce outcomes, predictors, treatments, controls, indices, and sample indicators. The cleanest habit is to define notation in a sentence immediately after it first appears.

**What you type**

~~~latex
Let $Y_{it}$ denote the outcome for unit $i$ in period $t$.
The variable $X_{it}$ is the main explanatory variable, and
$\mathbf{W}_{it}$ is a vector of observed controls.
The sample contains $N=12{,}480$ unit-period observations.
~~~

**What appears in the PDF** · [page 79](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=79)

Let \(Y_{it}\) denote the outcome for unit \(i\) in period \(t\). The variable \(X_{it}\) is the main explanatory variable, and \(\mathbf{W}_{it}\) is a vector of observed controls. The sample contains \(N=12{,}480\) unit-period observations.

**What it means**

- Use math mode only for symbols: `$Y_{it}$`, not for the surrounding sentence.
- `\mathbf{W}` makes a bold mathematical symbol for a vector.
- In math mode a bare comma is punctuation and gets a small space after it. `12{,}480` makes it an ordinary symbol, so the number has no gap.

## 112. A Small Notation Style Guide {#a-small-notation-style-guide}

[PDF page 79](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=79)

Consistency matters more than any single notation choice. A common pattern is:

| Meaning | Source | Output | Typical use |
|---|---|---|---|
| Scalar | `$x$` | \(x\) | one variable or parameter |
| Subscripted observation | `$x_i$` | \(x_i\) | observation \(i\) |
| Population parameter | `$\beta$` | \(\beta\) | unknown parameter |
| Estimate | `$\hat{\beta}$` | \(\hat{\beta}\) | estimated parameter |
| Vector | `$\mathbf{x}$` | \(\mathbf{x}\) | vector of variables |
| Expectation | `$\E[Y]$` | \(\E[Y]\) | expected value |
| Indicator | `$\mathbf{1}\{A\}$` | \(\mathbf{1}\{A\}\) | indicator for event \(A\) |

!!! tip "Beginner tip"
    Pick one convention for vectors and estimates and use it everywhere. Inconsistent notation is much harder for a reader than simple notation.

## 113. Displaying a Baseline Specification Without Building a Formula Handbook {#displaying-a-baseline-specification-without-building-a-formula-handbook}

[PDF page 80](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=80)

You will often need one or two displayed equations even in an empirical paper. The important LaTeX skill is the presentation: number the equation, label it, and define its objects in prose.

**What you type**

~~~latex
\begin{equation}
Y_{it} = \alpha + \beta X_{it} + \mathbf{W}_{it}'\gamma + u_{it}.
\label{eq:baseline}
\end{equation}

In Equation~\eqref{eq:baseline}, $Y_{it}$ is the outcome,
$X_{it}$ is the variable of interest, and $\mathbf{W}_{it}$
contains the controls. The coefficient $\beta$ is the parameter
of interest.
~~~

**What appears in the PDF** · [page 80](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=80)

$$
\begin{equation*}
Y_{it} = \alpha + \beta X_{it} + \mathbf{W}_{it}'\gamma + u_{it}.
\end{equation*}
$$

In Equation [see PDF], \(Y_{it}\) is the outcome, \(X_{it}\) is the variable of interest, and \(\mathbf{W}_{it}\) contains the controls. The coefficient \(\beta\) is the parameter of interest.

!!! tip "Beginner tip"
    The purpose here is not to memorize a specific econometric model. It is to learn the paper-writing pattern: equation, label, reference, then definition.

## 114. Long Variable Names: Use Text or a Command {#long-variable-names-use-text-or-a-command}

[PDF page 80](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=80)

Do not force long English phrases into math italics.

**What you type**

~~~latex
% Hard to read
$average_income_{county,t}$

% Better for a named variable
$\text{Income}_{ct}$

% Or define a reusable command in the preamble
\newcommand{\Income}{\mathrm{Income}}
...
$\Income_{ct}$
~~~

**What appears in the PDF** · [page 80](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=80)

Better typesetting: \(\text{Income}_{ct}\) or \(\mathrm{Income}_{ct}\).

**What it means**

`\text{Income}` uses normal text inside math. `\mathrm{Income}` uses upright Roman letters and is useful for short variable names that behave like symbols.

## 115. Assumptions, Definitions, Propositions, and Proofs {#assumptions-definitions-propositions-and-proofs}

[PDF page 81](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=81)

Theory papers use these constantly, but empirical papers may also need formal assumptions or definitions. The `amsthm` package handles numbering and typography.

In the preamble:

~~~latex
\usepackage{amsthm}

\newtheorem{assumption}{Assumption}
\newtheorem{proposition}{Proposition}
\theoremstyle{definition}
\newtheorem{definition}{Definition}
~~~

Then in the paper:

**What you type**

~~~latex
\begin{assumption}[Sampling]\label{as:sampling}
Each observation has the same finite mean $\mu$.
\end{assumption}

\begin{proposition}
Under Assumption~\ref{as:sampling}, the sample mean is unbiased for $\mu$.
\end{proposition}

\begin{proof}
By linearity, the expected sample mean is $(\mu+\cdots+\mu)/n=\mu$.
\end{proof}
~~~

**What appears in the PDF** · [page 81](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=81)

> *Compiled output: see [page 81 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=81).*

!!! warning "Common mistake"
    Do not manually type “Assumption 1” or “Proposition 2.” Automatic numbering prevents errors when you add or delete results.

## 116. Numbered Conditions: (i), (ii), (iii) {#numbered-conditions-i-ii-iii}

[PDF page 81](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=81)

Academic writing often lists assumptions, mechanisms, sample restrictions, or contributions using Roman numerals.

**What you type**

~~~latex
The analysis imposes three sample restrictions:
\begin{enumerate}[label=(\roman*)]
  \item observations must have nonmissing outcomes;
  \item the main covariate must be observed; and
  \item the unit must appear for at least two periods.
\end{enumerate}
~~~

**What appears in the PDF** · [page 81](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=81)

The analysis imposes three sample restrictions:

1. observations must have nonmissing outcomes;
2. the main covariate must be observed; and
3. the unit must appear for at least two periods.

The `enumitem` package makes labels such as `(i)`, `(a)`, or `1.` easy to control.

## 117. Professional Summary-Statistics Tables {#professional-summary-statistics-tables}

[PDF page 82](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=82)

A useful summary-statistics table usually needs readable variable names, units when necessary, descriptive moments, and the number of observations.

**What you type**

~~~latex
\begin{table}[htbp]
\centering
\caption{Summary Statistics}
\label{tab:summary-econ}
\begin{threeparttable}
\begin{tabular}{lrrrrr}
\toprule
& Mean & SD & P25 & Median & N \\
\midrule
Outcome index       & 0.42 & 0.18 & 0.29 & 0.41 & 12,480 \\
Annual income (USD) & 54,210 & 18,430 & 41,500 & 51,900 & 12,480 \\
Age (years)         & 39.6 & 11.2 & 31 & 39 & 12,480 \\
\bottomrule
\end{tabular}
\begin{tablenotes}
\footnotesize
\item \textit{Notes:} The table reports descriptive statistics for
      the estimation sample. Monetary values are in 2026 dollars.
\end{tablenotes}
\end{threeparttable}
\end{table}
~~~

**What appears in the PDF** · [page 82](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=82)

> *Compiled output: see [page 82 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=82).*

!!! tip "Beginner tip"
    The note should tell the reader what sample the table uses and clarify non-obvious units or transformations.

## 118. A Regression-Style Results Table {#a-regression-style-results-table}

[PDF page 83](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=83)

Even if Stata or R eventually generates your tables, it helps to understand the underlying LaTeX structure. Regression-style results tables commonly place estimates on one row and standard errors on the next, followed by specification information.

**What you type**

~~~latex
\begin{table}[htbp]
\centering
\caption{Main Results}
\label{tab:main-econ}
\begin{threeparttable}
\begin{tabular}{lccc}
\toprule
& (1) & (2) & (3) \\
& Outcome A & Outcome A & Outcome B \\
\midrule
Variable of interest & 0.118*** & 0.104*** & 0.072** \\
                     & (0.031)  & (0.034)  & (0.029) \\
\addlinespace
Controls             & No  & Yes & Yes \\
Unit fixed effects   & No  & Yes & Yes \\
Time fixed effects   & No  & Yes & Yes \\
Observations         & 12,480 & 12,480 & 12,480 \\
$R^2$                & 0.18 & 0.31 & 0.27 \\
\bottomrule
\end{tabular}
\begin{tablenotes}
\footnotesize
\item \textit{Notes:} Standard errors are in parentheses.
      * $p<0.10$, ** $p<0.05$, *** $p<0.01$.
\end{tablenotes}
\end{threeparttable}
\end{table}
~~~

**What appears in the PDF** · [page 83](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=83)

> *Compiled output: see [page 83 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=83).*

**What it means**

The first column is left aligned because it contains text. Result columns are centered here for simplicity. In a production table, packages such as `siunitx` can align numbers on decimal points.

## 119. Significance Stars Without Retyping Them {#significance-stars-without-retyping-them}

[PDF page 84](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=84)

If you manually build a small table, a helper command can keep star formatting consistent.

In the preamble:

~~~latex
\newcommand{\sym}[1]{\ifmmode^{#1}\else\(^{#1}\)\fi}
~~~

Then:

**What you type**

~~~latex
0.118\sym{***}
~~~

**What appears in the PDF** · [page 84](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=84)

\(0.118^{***}\)

!!! tip "Beginner tip"
    If a statistical package generates the table automatically, let that package handle stars rather than adding them manually afterward.

## 120. Aligning Numbers on the Decimal Point {#aligning-numbers-on-the-decimal-point}

[PDF page 84](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=84)

For tables with many numerical columns, `siunitx` can improve alignment.

In the preamble:

~~~latex
\usepackage{siunitx}
~~~

**What you type**

~~~latex
\begin{tabular}{l S[table-format=1.3] S[table-format=2.2]}
\toprule
Variable & {Estimate} & {Mean} \\
\midrule
A & 0.125 & 4.20 \\
B & -0.043 & 12.75 \\
\bottomrule
\end{tabular}
~~~

**What appears in the PDF** · [page 84](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=84)

| Variable | Estimate | Mean |
|---|---|---|
| A | 0.125 | 4.20 |
| B | -0.043 | 12.75 |

The `S` column type understands numbers and aligns them at the decimal point.

## 121. Column Groups with multicolumn and cmidrule {#column-groups-with-multicolumn-and-cmidrule}

[PDF page 85](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=85)

Research tables often compare outcomes, samples, or specifications in grouped columns.

**What you type**

~~~latex
\begin{tabular}{lcccc}
\toprule
& \multicolumn{2}{c}{Full Sample}
& \multicolumn{2}{c}{Subsample} \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
& (1) & (2) & (3) & (4) \\
\midrule
Variable & 0.10 & 0.12 & 0.08 & 0.09 \\
\bottomrule
\end{tabular}
~~~

**What appears in the PDF** · [page 85](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=85)

> *Compiled output: see [page 85 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=85).*

**What it means**

`\multicolumn{2}{c}{Full Sample}` makes one heading span two columns. `\cmidrule(lr){2-3}` draws a short rule under those two columns.

## 122. Importing a Table Generated by Stata or R {#importing-a-table-generated-by-stata-or-r}

[PDF page 85](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=85)

A productive research workflow often separates estimation from document formatting. Your statistical software writes a small `.tex` table body, and the paper imports it.

A project can look like:

~~~latex
paper/
  main.tex
  references.bib
  tables/
    main_results.tex
    summary_stats.tex
  figures/
    event_plot.pdf
~~~

Then your paper can use:

**What you type**

~~~latex
\begin{table}[htbp]
\centering
\caption{Main Results}
\label{tab:main-imported}
\input{tables/main_results.tex}
\end{table}
~~~

**What appears in the PDF** · [page 85](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=85)

The compiled PDF shows the contents of `tables/main_results.tex` exactly where `\input` appears, while `main.tex` stays short and readable.

!!! tip "Beginner tip"
    Decide whether your exported file contains only the `tabular` material or an entire `table` environment. Do not accidentally wrap a complete `table` inside another `table`.

## 123. A Figure with a Professional Note {#a-figure-with-a-professional-note}

[PDF page 86](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=86)

Figures in research papers often need a note explaining the sample, construction, units, uncertainty, or confidence intervals.

**What you type**

~~~latex
\begin{figure}[htbp]
\centering
\includegraphics[width=0.78\textwidth]{figures/main_figure.pdf}
\caption{Outcome by Group}
\label{fig:main-econ}

\begin{minipage}{0.88\textwidth}
\footnotesize
\textit{Notes:} The figure plots group means by year.
Vertical bars denote 95\% confidence intervals.
\end{minipage}
\end{figure}
~~~

**What appears in the PDF** · [page 86](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=86)

> *Compiled output: see [page 86 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=86).*

!!! tip "Beginner tip"
    A caption says what the figure is. A note tells the reader what is necessary to interpret it correctly.

## 124. Two-Panel Figures with subcaption {#two-panel-figures-with-subcaption}

[PDF page 87](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=87)

Multi-panel figures are common for heterogeneity, mechanisms, robustness, or different outcomes.

In the preamble:

~~~latex
\usepackage{subcaption}
~~~

**What you type**

~~~latex
\begin{figure}[htbp]
\centering
\begin{subfigure}[t]{0.47\textwidth}
  \centering
  \includegraphics[width=\linewidth]{figures/panel_a.pdf}
  \caption{Outcome A}
  \label{fig:panel-a}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.47\textwidth}
  \centering
  \includegraphics[width=\linewidth]{figures/panel_b.pdf}
  \caption{Outcome B}
  \label{fig:panel-b}
\end{subfigure}
\caption{Effects Across Outcomes}
\label{fig:two-panel}
\end{figure}
~~~

**What appears in the PDF** · [page 87](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=87)

> *Compiled output: see [page 87 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=87).*

**What it means**

Each panel is a `subfigure`. The entire object is still one numbered figure with one overall caption.

## 125. Referencing Panels, Tables, and Appendices in Sentences {#referencing-panels-tables-and-appendices-in-sentences}

[PDF page 88](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=88)

Use the tilde `~` before a reference so the label and number do not split across lines.

**What you type**

~~~latex
Table~\ref{tab:main} reports the baseline estimates.
Figure~\ref{fig:main} shows the corresponding pattern visually.
Appendix~\ref{app:robustness} reports additional robustness checks.
Equation~\eqref{eq:baseline} defines the main specification.
~~~

**What appears in the PDF** · [page 88](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=88)

Table 2 reports the baseline estimates. Figure 3 shows the corresponding pattern visually. Appendix A reports additional robustness checks. Equation (1) defines the main specification.

!!! tip "Beginner tip"
    Never type “Table 2” manually in the source if the number can change.

## 126. A Variable-Definition or Data-Construction Table {#a-variable-definition-or-data-construction-table}

[PDF page 88](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=88)

For complicated data work, a compact variable table can be more readable than a long paragraph.

**What you type**

~~~latex
\begin{table}[htbp]
\centering
\caption{Key Variable Definitions}
\begin{tabularx}{0.95\textwidth}{@{}lXl@{}}
\toprule
Variable & Definition & Unit \\
\midrule
Outcome & Primary outcome constructed from administrative records. & Index \\
Income  & Annual pre-tax labor income. & 2026 USD \\
Age     & Age at the end of the calendar year. & Years \\
\bottomrule
\end{tabularx}
\end{table}
~~~

**What appears in the PDF** · [page 88](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=88)

| Variable | Definition | Unit |
|---|---|---|
| Outcome | Primary outcome constructed from administrative records. | Index |
| Income | Annual pre-tax labor income. | 2026 USD |
| Age | Age at the end of the calendar year. | Years |

## 127. Showing Sample Construction as a Small Table {#showing-sample-construction-as-a-small-table}

[PDF page 89](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=89)

Sample construction is often clearer when the reader can see how many observations remain after each restriction.

**What you type**

~~~latex
\begin{tabular}{lr}
\toprule
Step & Observations \\
\midrule
Raw administrative records & 18,420 \\
Drop missing outcome        & 16,905 \\
Apply age restriction       & 14,212 \\
Require complete covariates & 12,480 \\
\bottomrule
\end{tabular}
~~~

**What appears in the PDF** · [page 89](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=89)

| Step | Observations |
|---|---|
| Raw administrative records | 18,420 |
| Drop missing outcome | 16,905 |
| Apply age restriction | 14,212 |
| Require complete covariates | 12,480 |

This is a good example of using LaTeX to improve exposition rather than adding more mathematics.

## 128. Robustness and Heterogeneity: Organize the Presentation {#robustness-and-heterogeneity-organize-the-presentation}

[PDF page 89](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=89)

A robustness section often becomes hard to read because it contains many specifications. LaTeX helps if you organize the prose and references consistently.

**What you type**

~~~latex
\section{Robustness and Heterogeneity}
\label{sec:robustness}

\subsection{Alternative Samples}
Table~\ref{tab:robust-samples} repeats the analysis using ...

\subsection{Alternative Variable Definitions}
Table~\ref{tab:robust-definitions} shows that ...

\subsection{Heterogeneity}
Figure~\ref{fig:heterogeneity} reports estimates by ...
~~~

**What appears in the PDF** · [page 89](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=89)

**6 Robustness and Heterogeneity**

**6.1 Alternative Samples** Table 6 repeats the analysis using ...

**6.2 Alternative Variable Definitions** Table 7 shows that ...

**6.3 Heterogeneity** Figure 4 reports estimates by ...

!!! tip "Beginner tip"
    The LaTeX skill is simple sectioning and cross-referencing. The research judgment is deciding what belongs in the main text versus the appendix.

## 129. Appendix Table and Figure Numbering: A1, A2, ... {#appendix-table-and-figure-numbering-a1-a2}

[PDF page 90](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=90)

In the standard `article` class, `\appendix` changes section numbers to letters, but table and figure counters may continue from the main text. Many research papers instead use labels such as Table A1 and Figure A1.

**What you type**

~~~latex
\clearpage
\appendix

\counterwithin{table}{section}
\renewcommand{\thetable}{\thesection\arabic{table}}
\counterwithin{figure}{section}
\renewcommand{\thefigure}{\thesection\arabic{figure}}

\section{Additional Results}

\begin{table}[htbp]
\centering
\caption{Additional Results}
\label{tab:appendix-main}
...
\end{table}
~~~

**What appears in the PDF** · [page 90](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=90)

The first appendix table is numbered **Table A1**; the next is **Table A2**. The first appendix figure is **Figure A1**. In a second appendix, numbering starts again with **Table B1**.

!!! warning "Common mistake"
    If your journal class already controls appendix numbering, follow the journal template instead of overriding it manually.

## 130. Appendix Numbering by Section: A.1, A.2, B.1, ... {#appendix-numbering-by-section-a-1-a-2-b-1}

[PDF page 90](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=90)

For a long appendix, you may want table numbers to include the appendix section letter.

~~~latex
\appendix
\numberwithin{table}{section}
\numberwithin{figure}{section}
~~~

With appendix sections A and B, this can produce numbers such as Table A.1 and Table B.1.

!!! tip "Beginner tip"
    Choose one appendix numbering convention and keep it consistent across tables, figures, and references.

## 131. Wide Tables: First Fix the Content, Then the Layout {#wide-tables-first-fix-the-content-then-the-layout}

[PDF page 91](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=91)

A wide table is common in empirical work. Do not immediately shrink it to unreadable text.

Try, in this order:

1. shorten column headings;
2. move details into the table note;
3. remove redundant columns;
4. use `\small` locally;
5. use a landscape page only if the table genuinely needs the width.

For a landscape page, add:

~~~latex
\usepackage{pdflscape}
~~~

Then:

~~~latex
\begin{landscape}
\begin{table}[p]
\centering
\caption{Wide Robustness Table}
...
\end{table}
\end{landscape}
~~~

The `pdflscape` package rotates the page for PDF viewing as well as printing.

## 132. Do Not Use resizebox as the First Solution {#do-not-use-resizebox-as-the-first-solution}

[PDF page 91](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=91)

This compiles:

~~~latex
\resizebox{\textwidth}{!}{%
  \begin{tabular}{lcccccccc}
  ...
  \end{tabular}
}
~~~

But a table can become too small to read. Use `\resizebox` only after improving the table design itself.

## 133. Common Quantitative-Paper Typesetting Details {#common-quantitative-paper-typesetting-details}

[PDF page 92](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=92)

Small details appear constantly in drafts.

| You want | Source | Output |
|---|---|---|
| five percent | `5\%` | 5&#37; |
| range of years | `2000--2010` | 2000–2010 |
| negative number | `$-0.25$` | \(-0.25\) |
| p-value | `$p<0.05$` | \(p<0.05\) |
| R-squared | `$R\^2$` | \(R^2\) |
| sample size | `$N=1{,}250$` | \(N=1{,}250\) |
| dollars | `\$500` | &#36;500 |
| 95 percent CI | `95\% CI` | 95&#37; CI |
| Table reference | `Table~\ref{tab:main}` | Table 2 |

!!! warning "Common mistake"
    A literal `$` starts or ends math mode. To print the currency symbol, type `\$`.

## 134. Percentage Points vs. Percent Signs {#percentage-points-vs-percent-signs}

[PDF page 92](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=92)

This is mostly a writing issue, but LaTeX makes the typography easy:

**What you type**

~~~latex
The outcome rises by 5\%.
The treatment increases the participation rate by 5 percentage points.
~~~

**What appears in the PDF** · [page 92](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=92)

The outcome rises by 5&#37;. The treatment increases the participation rate by 5 percentage points.

Do not use the percent symbol when you mean percentage points simply because it is shorter to type.

## 135. Citing Papers in Different Sentence Positions {#citing-papers-in-different-sentence-positions}

[PDF page 92](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=92)

Citation commands should fit the grammar of the sentence.

**What you type**

~~~latex
\citet{author2020} studies a related mechanism.

A large literature studies this question \citep{author2020,author2022}.

The measurement follows \citet[p.~18]{author2020}.
~~~

**What appears in the PDF** · [page 92](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=92)

Author (2020) studies a related mechanism.

A large literature studies this question (Author, 2020; Author, 2022).

The measurement follows Author (2020, p. 18).

!!! tip "Beginner tip"
    Use `\citet` when the author is grammatically part of your sentence; use `\citep` when the citation itself is parenthetical.

## 136. Avoid Hard-Coding Names of Sections, Tables, and Equations {#avoid-hard-coding-names-of-sections-tables-and-equations}

[PDF page 93](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=93)

Bad drafting habit:

~~~latex
As shown in Table 4, ...
See Section 6 for robustness.
~~~

Better:

~~~latex
As shown in Table~\ref{tab:main}, ...
See Section~\ref{sec:robustness} for robustness.
~~~

If Table 4 becomes Table 5 later, your sentence remains correct automatically.

## 137. Useful Cross-Reference Naming Conventions {#useful-cross-reference-naming-conventions}

[PDF page 93](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=93)

A predictable label system saves time in a long project.

| Object | Example label | Meaning |
|---|---|---|
| Section | `sec:data` | data section |
| Equation | `eq:baseline` | baseline equation |
| Table | `tab:main` | main results table |
| Figure | `fig:heterogeneity` | heterogeneity figure |
| Appendix | `app:data` | data appendix |
| Proposition | `prop:main` | main proposition |
| Assumption | `assump:sampling` | sampling assumption |

The prefix is only for you; LaTeX does not require it.

## 138. Reusable Commands for Long Names {#reusable-commands-for-long-names}

[PDF page 93](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=93)

If a phrase or notation appears repeatedly, define it once.

**What you type**

~~~latex
% Preamble
\newcommand{\mainoutcome}{employment rate}
\newcommand{\Y}{Y_{it}}

% Body
The main outcome is the \mainoutcome.
We denote it by $\Y$.
~~~

**What appears in the PDF** · [page 93](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=93)

The main outcome is the employment rate. We denote it by \(Y_{it}\).

!!! tip "Beginner tip"
    Custom commands are most valuable when a notation or term may change later. One edit in the preamble can then update the entire paper.

## 139. Draft Notes That Cannot Accidentally Look Final {#draft-notes-that-cannot-accidentally-look-final}

[PDF page 94](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=94)

During a long paper project, visible draft markers are useful.

In the preamble:

~~~latex
\newcommand{\todo}[1]{\textcolor{red}{[TODO: #1]}}
~~~

Then:

**What you type**

~~~latex
The estimate remains stable across specifications.
\todo{Add appendix-table reference here.}
~~~

**What appears in the PDF** · [page 94](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=94)

The estimate remains stable across specifications. [TODO: Add appendix-table reference here.]

!!! warning "Common mistake"
    Search the source and final PDF for `TODO` before circulating or submitting the paper.

## 140. Anonymous and Named Drafts from One File {#anonymous-and-named-drafts-from-one-file}

[PDF page 94](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=94)

For conferences or journals that require anonymous submission, a simple switch can avoid maintaining two separate papers.

~~~latex
% In the preamble
\newif\ifanonymous
\anonymoustrue      % switch to \anonymousfalse for named draft

\ifanonymous
  \author{Anonymous}
\else
  \author{Alice Researcher\\Example University}
\fi
~~~

This is more advanced than ordinary beginner syntax, but the idea is useful: keep one source of truth and switch only the information that must differ.

## 141. Double Spacing and Line Numbers for Submission {#double-spacing-and-line-numbers-for-submission}

[PDF page 94](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=94)

Some journals, workshops, or advisors request a referee-friendly draft.

In the preamble:

~~~latex
\usepackage{setspace}
\usepackage{lineno}
~~~

In the document:

~~~latex
\doublespacing
\linenumbers
~~~

For your normal working draft, you may prefer single spacing and no line numbers. Follow the actual submission instructions rather than assuming one format is universal.

## 142. A Reproducible Folder Structure for a Research Project {#a-reproducible-folder-structure-for-a-research-project}

[PDF page 95](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=95)

A clean project structure makes LaTeX easier to maintain and makes replication easier later.

~~~latex
project/
  paper/
    main.tex
    references.bib
    sections/
      introduction.tex
      data.tex
      design.tex
      results.tex
    tables/
      summary_stats.tex
      main_results.tex
    figures/
      main_figure.pdf
  code/
    01_clean_data.do
    02_analysis.do
  data/
    raw/
    derived/
~~~

Then `main.tex` can contain:

~~~latex
\input{sections/introduction}
\input{sections/data}
\input{sections/design}
\input{sections/results}
~~~

!!! tip "Beginner tip"
    LaTeX does not make a project reproducible by itself, but a predictable folder structure makes it much easier to connect code, tables, figures, and the written paper.

## 143. A More Realistic Research-Paper Skeleton {#a-more-realistic-research-paper-skeleton}

[PDF page 95](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=95)

The following is not a rule for every paper. It is a useful beginner scaffold showing how the pieces in this handbook fit together.

~~~latex
\documentclass[11pt]{article}

\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{graphicx}
\usepackage{booktabs,threeparttable,tabularx}
\usepackage{subcaption}
\usepackage[round,authoryear]{natbib}
\usepackage[hidelinks]{hyperref}

\title{Paper Title}
\author{Your Name\\Department of Economics, Your University}
\date{\today}

\begin{document}
\maketitle

\begin{abstract}
Question, data or approach, main finding, and contribution.
\end{abstract}

\noindent\textbf{Keywords:} keyword 1, keyword 2, keyword 3

\noindent\textbf{JEL codes:} A00, B00

\section{Introduction}
\label{sec:introduction}

\section{Background or Institutional Setting}
\label{sec:background}

\section{Data}
\label{sec:data}

\section{Research Design}
\label{sec:design}

\begin{equation}
Y_{it}=\alpha+\beta X_{it}+\mathbf{W}_{it}'\gamma+u_{it}.
\label{eq:baseline-paper}
\end{equation}

Define every symbol in Equation~\eqref{eq:baseline-paper}.

\section{Results}
\label{sec:results}

Table~\ref{tab:main-paper} reports the main results.
Figure~\ref{fig:main-paper} provides a graphical summary.

\section{Robustness and Extensions}
\label{sec:robustness-paper}

\section{Conclusion}

\clearpage
\bibliographystyle{plainnat}
\bibliography{references}

\clearpage
\appendix
\section{Additional Results}
\label{app:additional}

\end{document}
~~~

**What it means**

This skeleton intentionally contains only one generic equation. The emphasis is on the writing system around the research: sections, labels, references, tables, figures, bibliography, and appendix.

---

[← Part 10](part-10.md) · [All parts](index.md#handbook) · [Part 12 →](part-12.md)
