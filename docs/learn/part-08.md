---
title: "Part 8. Tables: From First Table to Paper-Ready Table"
---

[Learn](index.md) / Handbook

# Part 8. Tables: From First Table to Paper-Ready Table

*From your first table to a paper-ready booktabs table with notes and panels.*

This page follows Part 8 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=69). Source code is shown here; the PDF shows what it compiles to.

## 88. The Difference Between table and tabular {#the-difference-between-table-and-tabular}

[PDF page 69](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=69)

This distinction confuses many beginners.

- `tabular` creates the rows and columns.
- `table` is a floating container that gives you a caption, label, and flexible placement.

## 89. Your First Table {#your-first-table}

[PDF page 69](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=69)

**What you type**

~~~latex
\begin{tabular}{lcc}
Variable & Mean & SD \\
Income   & 50.2 & 12.4 \\
Age      & 39.7 & 11.3 \\
\end{tabular}
~~~

**What appears in the PDF** · [page 69](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=69)

| Variable | Mean | SD |
|---|---|---|
| Income | 50.2 | 12.4 |
| Age | 39.7 | 11.3 |

The column declaration `{lcc}` means:

- first column left aligned (`l`);
- second centered (`c`);
- third centered (`c`).

Every `&` moves to the next column. Every `\\` ends the row.

## 90. A Paper-Ready Table with booktabs {#a-paper-ready-table-with-booktabs}

[PDF page 69](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=69)

**What you type**

~~~latex
\begin{table}[htbp]
\centering
\caption{Summary Statistics}
\label{tab:summary}
\begin{tabular}{lccc}
\toprule
Variable & Mean & SD & N \\
\midrule
Outcome  & 4.82 & 1.31 & 1,000 \\
Control  & 2.14 & 0.87 & 1,000 \\
\bottomrule
\end{tabular}
\end{table}
~~~

**What appears in the PDF** · [page 69](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=69)

> *Compiled output: see [page 69 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=69).*

Use `\toprule`, `\midrule`, and `\bottomrule`; avoid a grid of vertical lines unless a journal/template specifically requires it.

## 91. Table Notes with threeparttable {#table-notes-with-threeparttable}

[PDF page 70](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=70)

**What you type**

~~~latex
\begin{table}[htbp]
\centering
\caption{Main Results}
\begin{threeparttable}
\begin{tabular}{lcc}
\toprule
& (1) & (2) \\
\midrule
Variable of interest & 0.125 & 0.110 \\
                     & (0.041) & (0.045) \\
\bottomrule
\end{tabular}
\begin{tablenotes}
\footnotesize
\item \textit{Notes:} Standard errors are in parentheses.
\end{tablenotes}
\end{threeparttable}
\end{table}
~~~

**What appears in the PDF** · [page 70](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=70)

> *Compiled output: see [page 70 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=70).*

## 92. Panels and cmidrule {#panels-and-cmidrule}

[PDF page 70](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=70)

**What you type**

~~~latex
\begin{tabular}{lcc}
\toprule
& (1) & (2) \\
\cmidrule(lr){2-3}
& Outcome A & Outcome B \\
\midrule
\multicolumn{3}{l}{\textit{Panel A: Full sample}} \\
Variable & 0.10 & 0.20 \\
\addlinespace
\multicolumn{3}{l}{\textit{Panel B: Subsample}} \\
Variable & 0.08 & 0.16 \\
\bottomrule
\end{tabular}
~~~

**What appears in the PDF** · [page 70](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=70)

> *Compiled output: see [page 70 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=70).*

## 93. What Does [htbp] Mean? {#what-does-htbp-mean}

[PDF page 71](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=71)

For `\begin{table}[htbp]` or `figure`, the letters suggest acceptable float positions:

- `h`: approximately here;
- `t`: top of a page;
- `b`: bottom of a page;
- `p`: dedicated float page.

LaTeX is allowed to move tables and figures to improve page layout.

!!! warning "Common mistake"
    Do not use `[H]` on every table and figure just because a float moved. Use it selectively. Too many forced floats can create ugly white space.

## 94. Common Table Errors {#common-table-errors}

[PDF page 71](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=71)

### Wrong number of ampersands

If the table declares three columns, each row should normally contain two `&` separators.

~~~latex
\begin{tabular}{lcc}
Variable & Mean & SD \\       % correct: 3 columns
Income & 50.2 \\              % SD cell left empty
Age & 39.7 & 11.3 & 500 \\    % too many entries
\end{tabular}
~~~

The Income row can compile with a blank cell. The extra `&` in the Age row can trigger **Extra alignment tab**. Remove the count or add a fourth column and heading.

### Forgetting row endings

~~~latex
Income & 50.2 & 12.4 \\
Age    & 39.7 & 11.3 \\
~~~

Each completed row normally ends with `\\`.

### A table is too wide

First, reduce unnecessary columns or shorten headings. If needed, use a smaller font locally:

~~~latex
\begin{table}[htbp]
\centering
\small
...
\end{table}
~~~

Avoid shrinking important tables until the text becomes unreadable.

---

[← Part 7](part-07.md) · [All parts](index.md#handbook) · [Part 9 →](part-09.md)
