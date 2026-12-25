# 2.3 How do I make a good regression table?

*Draft for review. Not published.*

**In short:** start from a simple table. Then add three things: numbers lined up at the decimal point (`siunitx`), notes that stay with the table (`threeparttable`), and panels if you compare samples.

## Ready to use

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{siunitx}
\usepackage{threeparttable}
\sisetup{input-symbols = ()}
\begin{document}
\begin{table}[htbp]
  \centering
  \begin{threeparttable}
    \caption{Income and life expectancy}
    \label{tab:main}
    \begin{tabular}{l*{3}{S[table-format=2.2{***}]}}
      \toprule
      & \multicolumn{3}{c}{Life expectancy (years)} \\
      \cmidrule(lr){2-4}
                      & {(1)}   & {(2)}    & {(3)}   \\
      \midrule
      \multicolumn{4}{l}{\textit{Panel A. All countries}} \\
      Log GDP         & 8.41*** & 9.77***  & 1.45**  \\
                      & (0.36)  & (0.73)   & (0.71)  \\
      Observations    & {1,704} & {1,704}  & {1,704} \\
      \addlinespace
      \multicolumn{4}{l}{\textit{Panel B. Without Africa}} \\
      Log GDP         & 7.36*** & 10.30*** & 0.67    \\
                      & (0.54)  & (0.75)   & (0.90)  \\
      Observations    & {1,080} & {1,080}  & {1,080} \\
      \midrule
      Country effects & {No}    & {Yes}    & {Yes}   \\
      Year effects    & {No}    & {No}     & {Yes}   \\
      \bottomrule
    \end{tabular}
    \begin{tablenotes}
      \small
      \item Notes: Each column in each panel is one
      regression. Standard errors in parentheses, clustered
      by country. * $p<0.10$, ** $p<0.05$, *** $p<0.01$.
      Source: Gapminder, every five years, 1952 to 2007.
    \end{tablenotes}
  \end{threeparttable}
\end{table}
\end{document}
```

**You should see:**

![Table 1 with Panel A for all countries and Panel B without Africa. Three columns, numbers lined up at the decimal point, rows for country and year effects, and notes as wide as the table.](images/2.3.png)

| Copy as it is | Change |
| --- | --- |
| `\sisetup{...}`, `threeparttable`, `tablenotes` | The title and the notes |
| `S[table-format=2.2{***}]` | `2.2`: the most digits before and after the point. `{***}` keeps room for three stars |
| `{ }` around everything that is not a decimal number | The words and numbers |

**The longest piece** is the list of columns:

<div data-econ-kit>
<div class="work" data-walk><p class="lab">Select a piece to see what it does</p>
<div class="tokens"><button class="token" data-explain="One column of words, lined up on the left.">l</button><button class="token" data-explain="Repeat what follows three times. Four regressions? Write 4.">*{3}{</button><button class="token" data-explain="A column for numbers, lined up at the decimal point.">S</button><button class="token" data-explain="Keep room for two digits before the point and two after it, as in 10.30.">[table-format=2.2</button><button class="token" data-explain="Keep room for three stars after the number.">{***}]</button><button class="token" data-explain="The end of the part that is repeated.">}</button></div>
<p class="explain" aria-live="polite"></p></div>
</div>

## Three rules for the S column

`S` is a column for numbers. It finds the decimal point and lines the numbers up.

1. **Put words in braces:** `{(1)}`, `{Yes}`.
2. **Put numbers with a comma in braces:** `{1,704}`. **Without them you get 1.704, and no warning.**
3. **Stars and parentheses may stay.** `\sisetup{input-symbols = ()}` lets `S` accept parentheses, and `{***}` in the column keeps room for the stars.

## What a reader looks for

| Question | Where it belongs |
| --- | --- |
| What is explained, and in which unit? | Heading over the columns |
| What is different between the columns? | Rows such as *Country effects* |
| How many observations? | A row of its own |
| Which standard errors? | Notes |
| What do the stars mean? | Notes |
| Which sample, and which source? | Panel name and notes |

Leave out what nobody needs: the constant, twenty controls, five decimal places. Write "Controls: Yes" and name the controls in the notes.

## Read a table that comes from software

Stata, R and Python write the same parts, only less tidy. This piece comes from Stata:

```latex
\multicolumn{1}{l}{log\_gdp} &
  \multicolumn{1}{r}{8.405} &
  \multicolumn{1}{r}{9.769} \\
```

Read it with what you know: `&` moves to the next cell and `\\` ends the row. `\multicolumn{1}{r}{8.405}` is one cell, lined up on the right. So this is a single row: *log_gdp, 8.405, 9.769*.

## Why it works

> **Rule 6. `&` separates columns, `\\` ends a row.**

A panel is not a new table. It is a row with one wide cell: `\multicolumn{4}{l}{...}`. `*{3}{S[...]}` is short for the same column three times.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Invalid number '(0.36)'.` | `S` does not expect parentheses | Add `\sisetup{input-symbols = ()}` |
| `Invalid number '...'.` with some letters | A word stands in an `S` column | Put it in braces: `{Yes}` |
| `Illegal character in array arg.` | `siunitx` is missing | `\usepackage{siunitx}` |
| `Environment threeparttable undefined.` | The package is missing | `\usepackage{threeparttable}` |
| `Extra alignment tab has been changed to \cr.` | One `&` too many, or no `\\` in the row above | Count the `&` signs |

### No error, but the table is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| `1.704` instead of 1,704 | `S` reads the comma as a decimal point | `{1,704}` |
| A standard error under the wrong column | An `&` is missing | Compare every row with the output of your software |
| Stars run into the next number | The column keeps no room for them | `S[table-format=2.2{***}]` |
| The notes are much wider than the table | They are outside `threeparttable` | Use `tablenotes` inside it |
| Stars that nobody explains | The notes don't mention them | Add the levels. Software packages use different ones |

**Check the stars yourself.** Many papers use 10%, 5% and 1%. Some software uses 5%, 1% and 0.1%. The same result can then get a different number of stars.

## Practice (optional)

**1. Read.** What does column (3) of the table above say about Panel B?

<details>
<summary>Solution 1</summary>

Without Africa, and with country and year effects, the estimate is 0.67 with a standard error of 0.90. It has no stars: the data don't show a clear link.

</details>

**2. Fix.** One line gives an error, and one gives a wrong number.

```latex
\documentclass{article}
\usepackage{siunitx}
\begin{document}
\begin{tabular}{lS[table-format=2.2]}
  Log GDP         & 8.41  \\
  Country effects & Yes   \\
  Observations    & 1,704 \\
\end{tabular}
\end{document}
```

<details>
<summary>Solution 2</summary>

Write `{Yes}` and `{1,704}`.

</details>

**3. Write.** Add a row *Countries* to both panels: 142 in Panel A, 90 in Panel B.

<details>
<summary>Solution 3</summary>

Below *Observations* in Panel A: `Countries & {142} & {142} & {142} \\`. In Panel B, write `{90}` three times.

</details>

## Related pages

- The basics: [1.10 How do I make a table?](lesson-1.10-make-a-table.md)
- Don't type the numbers: [2.4 Can my tables update themselves?](lesson-2.4-tables-from-software.md)
- The table is too wide: [2.6 What if it does not fit?](lesson-2.6-too-wide.md)
