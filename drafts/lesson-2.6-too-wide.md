# 2.6 What if it does not fit?

*Draft for review. Not published.*

**In short:** first shorten it, then let it wrap or continue on the next page, then turn it sideways. Make the letters smaller only at the end.

## Which way fits?

| Your problem | Try, in this order |
| --- | --- |
| A formula is too long | Break it into lines: `split` |
| A table is a little too wide | Shorter headings and fewer decimals → less space between columns → `\small` |
| A table has long text in it | Let the text wrap: `tabularx` |
| A table has too many rows | Let it continue on the next page: `longtable` |
| A table has too many columns | Split it in two → turn the page: `sidewaystable` |

**Ask first:** does the reader need every column? Often, half of the table belongs in the appendix.

## Ready to use: a long formula

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
\begin{equation}
  \begin{split}
    y_{it} = {} & \alpha + \beta_1 \text{income}_{it}
                + \beta_2 \text{schooling}_{it}
                + \beta_3 \text{population}_{it} \\
                & + \gamma_i + \delta_t + \varepsilon_{it}
  \end{split}
  \label{eq:long}
\end{equation}
\end{document}
```

![One equation on two lines. The second line starts with a plus sign, lined up under alpha. One number, (1), stands at the right.](images/2.6-formula.png)

- **Break before a `+` or `=`**, not in the middle of a term.
- `&` marks where the lines meet, and `\\` starts the new line.
- The formula keeps one number, because it is still one formula.

## Ready to use: a table with long text

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{caption}
\usepackage{tabularx}
\begin{document}
\begin{table}[htbp]
  \caption{Variables}
  \label{tab:variables}
  \begin{tabularx}{\linewidth}{lX}
    \toprule
    Variable        & Definition \\
    \midrule
    Life expectancy & Number of years a newborn child would live if
                      the risks of dying in that year stayed the same \\
    \addlinespace
    GDP per person  & Income of the country divided by its
                      population, adjusted for differences in prices \\
    \bottomrule
  \end{tabularx}
\end{table}
\end{document}
```

![A table with two columns. The long definitions wrap inside the second column.](images/2.6-wrap.png)

`X` is a column that takes the space that is left, and its text wraps. `\linewidth` is the width of the whole table.

## Ready to use: a table over several pages

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{longtable}
\begin{document}
\begin{longtable}{lcc}
  \caption{Countries in the sample} \label{tab:long} \\
  \toprule
  Country & Life expectancy & GDP per person \\
  \midrule
  \endfirsthead
  \toprule
  Country & Life expectancy & GDP per person \\
  \midrule
  \endhead
  \bottomrule
  \endfoot
  Japan  & 82.6 & 31,656 \\
  Norway & 80.2 & 49,357 \\
\end{longtable}
\end{document}
```

| Part | It is printed |
| --- | --- |
| Everything above `\endfirsthead` | At the top of the first page |
| From there to `\endhead` | At the top of every other page |
| From there to `\endfoot` | At the bottom of every page |

**Don't put `longtable` inside `table`.** A `table` never continues on the next page. Note also the `\\` after the title.

## Ready to use: a table on its side

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{caption}
\usepackage{rotating}
\begin{document}
\begin{sidewaystable}
  \centering
  \caption{A wide table}
  \label{tab:wide}
  \begin{tabular}{lcccc}
    \toprule
                    & Mean  & SD    & Min  & Max     \\
    \midrule
    Life expectancy & 59.5  & 12.9  & 23.6 & 82.6    \\
    GDP per person  & 7,215 & 9,857 & 241  & 113,523 \\
    \bottomrule
  \end{tabular}
\end{sidewaystable}
\end{document}
```

Only one word is different: `sidewaystable` instead of `table`. For a picture, use `sidewaysfigure`. The table gets a page of its own.

## Make it a little smaller

Put these lines right after `\centering`:

| You want | Write |
| --- | --- |
| Less space between the columns | `\setlength{\tabcolsep}{4pt}` (6pt is normal) |
| Slightly smaller letters | `\small`, then `\footnotesize` |

You will often see `\resizebox{\linewidth}{!}{...}`. It squeezes the whole table until it fits. The letters may become too small to read, and each table gets a different size. Use it last, and check the printed page.

## Why it works

> **Rule 6. `&` separates columns, `\\` ends a row.** It is true for formulas and for tables.

LaTeX never breaks a table by itself, and it does not break a numbered formula. It prints it into the margin and writes a note in the log:

```text
Overfull \hbox (34.5pt too wide)
```

That means 34.5 points too wide. 72 points are one inch, so this is about half an inch. You can ignore 1 or 2 points.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Extra }, or forgotten \right.` | A line breaks between `\left(` and `\right)` | Use `\bigl(` and `\bigr)` for this pair |
| `Extra alignment tab has been changed to \cr.` in a `longtable` | No `\\` after `\caption` | Add it |
| `Missing number, treated as zero.` at `\begin{tabularx}` | The width is missing | `\begin{tabularx}{\linewidth}{lX}` |
| `Extra alignment tab has been changed to \cr.` with an `X` column | You wrote `tabular` instead of `tabularx` | Use `tabularx`, with a width |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| The table runs off the bottom of the page | `longtable` is inside `table` | Remove `table` and `\centering` |
| The second page has no headings | `\endhead` is missing | Repeat the headings above it |
| The text in the table does not wrap | The column is `l` | Use `X`, or `p{4cm}` |
| Nobody can read the table | `\resizebox` has made it tiny | Remove columns or turn the page |

## Practice (optional)

**1. Read.** What does `\begin{tabularx}{\linewidth}{lXX}` mean?

<details>
<summary>Solution 1</summary>

The table is as wide as the text and has three columns. The first is as wide as its longest entry. The other two share the rest, and their text wraps.

</details>

**2. Fix.** This formula gives `Extra }, or forgotten \right.`

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
\begin{equation}
  \begin{split}
    y & = \left( a + b \\
      & \quad + c \right)
  \end{split}
\end{equation}
\end{document}
```

<details>
<summary>Solution 2</summary>

Write `\bigl(` instead of `\left(`, and `\bigr)` instead of `\right)`. `\left` and `\right` must be on the same line.

</details>

**3. Write.** Take your widest table. Make it fit without smaller letters.

<details>
<summary>What to check</summary>

Which columns could go? Are the headings short? Does the log still show `Overfull`?

</details>

## Related pages

- [1.9 How do I write derivations, cases and matrices?](lesson-1.9-derivations-and-matrices.md)
- [1.10 How do I make a table?](lesson-1.10-make-a-table.md)
- [2.3 How do I make a good regression table?](lesson-2.3-regression-table.md)
