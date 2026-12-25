# 1.10 How do I make a table?

*Draft for review. Not published.*

**In short:** `&` moves to the next cell, `\\` ends the row, and `{lcc}` says how many columns there are.

## Ready to use

A table of descriptive statistics:

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{caption}
\begin{document}
\begin{table}[htbp]
  \centering
  \caption{Descriptive statistics}
  \label{tab:stats}
  \begin{tabular}{lcccc}
    \toprule
                    & Mean  & SD    & Min  & Max     \\
    \midrule
    Life expectancy & 59.5  & 12.9  & 23.6 & 82.6    \\
    GDP per person  & 7,215 & 9,857 & 241  & 113,523 \\
    \bottomrule
  \end{tabular}

  \medskip
  \small Note: 1,704 observations, 142 countries, 1952 to 2007.
  Source: Gapminder.
\end{table}
\end{document}
```

**You should see:**

![Table 1, Descriptive statistics, with mean, standard deviation, minimum and maximum for two variables and a note below.](images/1.10.png)

| Copy as it is | Change |
| --- | --- |
| `\begin{table}` ... `\end{table}`, `\centering` | The text in `\caption{ }` |
| The three lines `\toprule`, `\midrule`, `\bottomrule` | One letter in `{lcccc}` for each column |
| `&` between cells, `\\` after each row | The words and numbers |

## Why it works

`{lcccc}` promises five columns: one lined up on the left (`l`), and four in the center (`c`). Use `r` for the right. Each row then needs **one `&` fewer than there are columns**. Here that is four.

> **Rule 6. `&` separates columns, `\\` ends a row.**

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>Where does each number land?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">\begin{tabular}{lcc}</button><button type="button">        &amp; (1)    &amp; (2)    \\</button><button type="button">Log GDP &amp; 8.41   &amp; 9.77   \\</button><button type="button">        &amp; (0.36) &amp; (0.73) \\</button><button type="button">(0.36)  &amp; (0.73) \\</button></div>
<ol class="stack"><li data-line="0"><p>Three columns are promised, so each row needs two <code>&amp;</code>.</p><table><tbody><tr><td>l</td><td>c</td><td>c</td></tr></tbody></table></li>
<li data-line="1"><p>The row starts with <code>&amp;</code>. The first cell stays empty.</p><table><tbody><tr class="hot"><td></td><td>(1)</td><td>(2)</td></tr></tbody></table></li>
<li data-line="2"><p>Each <code>&amp;</code> moves one cell to the right. <code>\\</code> ends the row.</p><table><tbody><tr><td></td><td>(1)</td><td>(2)</td></tr><tr class="hot"><td>Log GDP</td><td>8.41</td><td>9.77</td></tr></tbody></table></li>
<li data-line="3"><p>An empty first cell again. The standard errors stand below their estimates.</p><table><tbody><tr><td></td><td>(1)</td><td>(2)</td></tr><tr><td>Log GDP</td><td>8.41</td><td>9.77</td></tr><tr class="hot"><td></td><td>(0.36)</td><td>(0.73)</td></tr></tbody></table></li>
<li data-line="4"><p>The same row, but without the first <code>&amp;</code>. There is no error, and every number is in the wrong column.</p><table><tbody><tr><td></td><td>(1)</td><td>(2)</td></tr><tr><td>Log GDP</td><td>8.41</td><td>9.77</td></tr><tr class="hot"><td>(0.36)</td><td>(0.73)</td><td></td></tr></tbody></table></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Read the next line</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

An empty cell still needs its `&`. That is why the first row starts with one. The spaces are only there to help you read the file.

## A regression table

Two things are new: a heading over two columns, and standard errors in a row of their own.

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{caption}
\begin{document}
\begin{table}[htbp]
  \centering
  \caption{Income and life expectancy}
  \label{tab:main}
  \begin{tabular}{lcc}
    \toprule
                    & \multicolumn{2}{c}{Life expectancy} \\
    \cmidrule(lr){2-3}
                    & (1)    & (2)    \\
    \midrule
    Log GDP         & 8.41   & 9.77   \\
                    & (0.36) & (0.73) \\
    \addlinespace
    Country effects & No     & Yes    \\
    Observations    & 1,704  & 1,704  \\
    \bottomrule
  \end{tabular}

  \medskip
  \small Note: Standard errors in parentheses, clustered by country.
\end{table}
\end{document}
```

![Table 1 with the heading Life expectancy over columns 1 and 2, coefficients, standard errors in parentheses, and rows for country effects and observations.](images/1.10-regression.png)

| You want | Write |
| --- | --- |
| One heading over two columns | `\multicolumn{2}{c}{Life expectancy}` |
| A short line under columns 2 and 3 | `\cmidrule(lr){2-3}` |
| A little space between rows | `\addlinespace` |
| Stars | `8.41$^{***}$`, and explain them in the note |
| A column of text that wraps | `p{4cm}` instead of `l` |

## Build one yourself

Select the lines in the right order:

<div data-econ-kit>
<div class="play" data-build data-tool="LaTeX">
<div class="hd"><p class="kind">Build</p><b>Make a table with a title and one row</b><p>Six lines, in the right order. One line below is a trap.</p></div>
<div class="bd"><ol class="slots needjs"></ol><p class="poolh needjs"></p><ul class="pool needjs"></ul><div class="btns needjs"><button type="button" class="btn main">Check</button><button type="button" class="btn quiet">Show the plan</button><button type="button" class="btn quiet">Start again</button></div><div class="fb" aria-live="polite"></div><pre class="nojs">\begin{table}[htbp]
  \caption{Hourly wages}
  \begin{tabular}{lc}
    Women &amp; 18 \\
  \end{tabular}
\end{table}</pre><script type="application/json">{"start": ["D", "F", "B", "T", "A", "E", "C"], "plan": ["Open the outer box", "Give it a title", "Open the cells: two columns", "Write one row", "Close the cells", "Close the outer box"], "first": "Which box goes around everything, also around the title?", "done": "Right. You get:", "prints": "Table 1: Hourly wages\nWomen   18", "yes": "What you open last, you close first.", "lines": {"A": {"code": "\\begin{table}[htbp]", "makes": "table"}, "B": {"code": "  \\caption{Hourly wages}", "needs": "table", "makes": "title", "early": ["A title with a number needs a `table` around it.", "! LaTeX Error: \\caption outside float."]}, "C": {"code": "  \\begin{tabular}{lc}", "needs": ["table", "title"], "makes": "tabular", "early": ["Start with the outer box, then the title. It should stand above the cells.", ""]}, "D": {"code": "    Women & 18 \\\\", "needs": "tabular", "makes": "row", "early": ["`&` works only inside `tabular`.", "! Misplaced alignment tab character &."]}, "T": {"code": "    Women 18 \\\\", "needs": "tabular", "makes": "row", "flaw": "There is no error, but “Women 18” stands in one cell. Without `&`, the second column stays empty."}, "E": {"code": "  \\end{tabular}", "needs": ["tabular", "row"], "closes": "tabular", "makes": "cells", "early": ["There are no cells to close yet. First open `tabular` and write a row.", ""]}, "F": {"code": "\\end{table}", "needs": ["cells", "table"], "closes": "table", "early": ["The outer box closes last. `tabular` must be finished first.", ""]}}}</script></div>
</div>
</div>

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Extra alignment tab has been changed to \cr.` | One `&` too many, or no `\\` at the end of **the row above** | Count the `&` signs, then check the row above |
| `Undefined control sequence.` at `\toprule` | `booktabs` is missing | Add `\usepackage{booktabs}` |
| `Misplaced \noalign.` at `\bottomrule` | The last row has no `\\`, or a `%` has hidden it | Add `\\`. Write `5\%` |
| `Missing $ inserted.` at the stars | `^` works only in math | `8.41$^{***}$` |
| `\caption outside float.` | `\caption` is not inside `table`, or is inside `tabular` | Put it between `\begin{table}` and `\begin{tabular}` |
| `Illegal character in array arg.` | `{lcc}` is missing or has an unknown letter | Use `l`, `c`, `r` or `p{4cm}` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Two numbers in one cell | One `&` is missing | Count the `&` signs in that row |
| A number under the wrong heading | An empty cell has no `&` | Give every empty cell its `&` |
| The title touches the top line | LaTeX leaves almost no space there | `\usepackage{caption}` |
| The table runs off the page | It is too wide | Drop columns and shorten the headings first. More in [2.6](lesson-2.6-too-wide.md) |
| The table is not where you typed it | LaTeX looks for a good place | Write "Table 1", not "the table below". See [1.12](lesson-1.12-numbers.md) |

## Practice (optional)

**1. Read.** This compiles, but something is wrong. Which row, and what will you see?

```latex
\documentclass{article}
\begin{document}
\begin{tabular}{lcc}
  Log GDP & 8.41   & 9.77 \\
          & (0.36)  (0.73) \\
\end{tabular}
\end{document}
```

<details>
<summary>Solution 1</summary>

The second row has one `&` instead of two. Both standard errors land in column (1), and column (2) stays empty. LaTeX does not warn you.

</details>

**2. Fix.** LaTeX reports `Extra alignment tab` on the row of Norway. What is wrong?

```latex
\documentclass{article}
\begin{document}
\begin{tabular}{lcc}
  Japan  & 82.6 & 31,656
  Norway & 80.2 & 49,357 \\
\end{tabular}
\end{document}
```

<details>
<summary>Solution 2</summary>

The row of Japan has no `\\` at the end, so LaTeX thinks Norway belongs to the same row.

</details>

**3. Write.** Add a third column to the regression table, with the estimate 1.45, the standard error 0.71 and country effects. What has to change?

<details>
<summary>Solution 3</summary>

- `{lcc}` becomes `{lccc}`.
- `\multicolumn{2}` becomes `\multicolumn{3}`, and `{2-3}` becomes `{2-4}`.
- Each row gets one more `&` and one more entry.

</details>

## Related pages

- Refer to a table by its number: [1.12 How do I make numbers update themselves?](lesson-1.12-numbers.md)
- Several panels, or numbers lined up at the decimal point: [2.3 How do I make a good regression table?](lesson-2.3-regression-table.md)
- Tables that come straight from Stata, R or Python: [2.4 Can my tables update themselves?](lesson-2.4-tables-from-software.md)
