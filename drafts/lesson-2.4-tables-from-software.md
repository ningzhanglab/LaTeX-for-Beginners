# 2.4 Can my tables update themselves?

*Draft for review. Not published. Tested with StataNow 19.5, R with knitr 1.51, and Python with pandas 3.1.*

**In short:** let Stata, R or Python write the table into a small file. Your paper reads that file with `\input`. When the results change, run the code again and compile.

## Ready to use

**Step 1. Your software writes the file `main-table.tex`.** Each example runs as it is:

<div data-econ-kit>
<div class="tabs"><p class="lab">Which software do you use?</p><fieldset><legend class="sr">Which software do you use?</legend><label><input type="radio" name="software" value="a" checked>Stata</label><label><input type="radio" name="software" value="b">R</label><label><input type="radio" name="software" value="c">Python</label></fieldset>
<div class="pa"><div class="code"><div class="codebar"><span>Stata 17 or later</span><button data-copy="ex-stata">Copy code</button></div><pre id="ex-stata">sysuse auto, clear
regress price mpg
estimates store m1
regress price mpg weight
estimates store m2
etable, estimates(m1 m2) keep(mpg weight)
collect style tex, nobegintable
collect export main-table.tex, tableonly replace</pre></div></div>
<div class="pb"><div class="code"><div class="codebar"><span>R</span><button data-copy="ex-r">Copy code</button></div><pre id="ex-r">results &lt;- data.frame(
  name = c("Log GDP", ""),
  m1   = c("8.41", "(0.36)"),
  m2   = c("9.77", "(0.73)")
)
table &lt;- knitr::kable(results, format = "latex",
  booktabs = TRUE, align = "lcc", linesep = "",
  col.names = c("", "(1)", "(2)"))
writeLines(table, "main-table.tex")</pre></div></div>
<div class="pc"><div class="code"><div class="codebar"><span>Python</span><button data-copy="ex-python">Copy code</button></div><pre id="ex-python">import pandas as pd

results = pd.DataFrame({
    "":    ["Log GDP", ""],
    "(1)": ["8.41", "(0.36)"],
    "(2)": ["9.77", "(0.73)"],
})
results.to_latex("main-table.tex", index=False,
                 column_format="lcc", escape=True)</pre></div></div></div>
</div>

In R and Python, `results` stands for your own table of results. Here it is typed in, so that you can try the example without any data. pandas needs the package `jinja2` for this.

**Step 2. Your paper reads the file.** It must be in the same folder:

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{caption}
\begin{document}
\begin{table}[htbp]
  \centering
  \caption{Main results}
  \label{tab:main}
  \input{main-table.tex}

  \medskip
  \small Note: Standard errors in parentheses.
\end{table}
\end{document}
```

**You should see** (with the file from R or Python):

![Table 1, Main results, with two columns. The numbers come from the other file.](images/2.4.png)

**Step 3. Change something in your code, run it and compile.** The new numbers appear. You have not touched the paper.

*In Overleaf, upload the new `main-table.tex` each time. It replaces the old one.*

## Who does what?

| The file from your software | Your paper |
| --- | --- |
| `\begin{tabular}` ... `\end{tabular}` | `\begin{table}` ... `\end{table}` |
| Rows, columns and numbers | Title, name (`\label`) and note |
| **Never edit it by hand** | Edit it as you like |

The software overwrites its file each time, so changes you make there are lost.

`\input` does something simple: LaTeX continues as if the text of that file stood here.

## Numbers in your sentences

The table is now up to date, but "8.41 years" in your text is still typed by hand. You can let the software write that number too.

**Your software writes `numbers.tex`:**

| Software | Code |
| --- | --- |
| Stata | See below |
| R | `cat(sprintf("\\newcommand{\\mainbeta}{%.2f}", slope), file = "numbers.tex")` |
| Python | `open("numbers.tex", "w").write(rf"\newcommand{{\mainbeta}}{{{slope:.2f}}}")` |

In R and Python, `slope` is your estimate. In Stata, run this after `regress price mpg`:

```stata
file open f using numbers.tex, write replace
file write f "\newcommand{\mainbeta}{" %4.2f (_b[mpg]) "}"
file close f
```

**The file contains one line,** a name and a number:

```latex
\newcommand{\mainbeta}{9.77}
```

**Your paper** reads it in the preamble and then uses the name:

```latex
\documentclass{article}
\input{numbers.tex}
\begin{document}
Life expectancy is \mainbeta{} years higher.
\end{document}
```

Is this too much for a short paper? Then type the numbers, and compare every one with the table before you hand it in.

## Other tools

For large tables, many researchers use packages that add stars, notes and fixed effects for them:

- **Stata:** [estout](https://repec.sowi.unibe.ch/stata/estout/), with the command `esttab`
- **R:** [modelsummary](https://modelsummary.com/) or [fixest](https://lrberge.github.io/fixest/)
- **Python:** [pyfixest](https://pyfixest.org/)

The idea stays the same: one file with the table, one `\input`. Open the file once and look: does it begin with `\begin{tabular}` or with `\begin{table}`? It may also need extra packages.

## Why it works

> **Rule 3. What you open, you close.** Exactly one `table` around exactly one `tabular`.

Most problems with exported tables come from here: both files open a `table`, or neither opens a `tabular`.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Not in outer par mode.` | The exported file has its own `\begin{table}` | Export only the `tabular`, or delete `table` in your paper |
| ``File `main-table.tex' not found.`` | The file is in another folder | Move it, or write the path: `\input{tables/main-table.tex}` |
| `Can be used only in preamble.` at `\documentclass` | You exported a complete document | Export only the table |
| `Undefined control sequence.` at `\toprule` | `booktabs` is missing in your paper | `\usepackage{booktabs}` |
| `Missing $ inserted.` at a name such as `log_gdp` | `_` was not protected | pandas: `escape=True`. Or use a readable name: *Log GDP* |
| `Misplaced \noalign.` | The file has only rows, and `\input` stands inside `tabular` | Put the whole `tabular` in the file |

### No error, but something is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Old numbers | The code has not run, or it wrote to another folder | Check the time of the file |
| Old numbers in Overleaf only | You have not uploaded the new file | Upload it again |
| The text and the table disagree | A number in the text is typed by hand | Correct it, or use `numbers.tex` |
| "9.77years" | The space after `\mainbeta` is gone | `\mainbeta{}` |

## Practice (optional)

**1. Read.** The exported file starts like this. What will LaTeX say if you use it in the paper above?

```text
\begin{table}
\begin{tabular}{lcc}
```

<details>
<summary>Solution 1</summary>

`Not in outer par mode.` One `table` would stand inside another.

</details>

**2. Fix.** Your paper has the folder `tables`, and the file is in it. LaTeX does not find `\input{main-table.tex}`.

<details>
<summary>Solution 2</summary>

`\input{tables/main-table.tex}`

</details>

**3. Write.** Export one table from your own work and read it with `\input`. Change one variable name in your code, run it, and compile.

<details>
<summary>What to check</summary>

Has the name changed in the PDF? Did you leave the exported file alone?

</details>

## Related pages

- [2.3 How do I make a good regression table?](lesson-2.3-regression-table.md)
- More on names for numbers: [2.7 How do I make my own commands?](lesson-2.7-your-own-commands.md)
- Papers with many files: [2.8 How do I take over someone else's paper?](lesson-2.8-take-over-a-paper.md)
