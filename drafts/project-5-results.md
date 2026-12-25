# Step 5. Show the results

*Draft for review. Not published.* · [Project overview](project-0-overview.md)

**In short:** let the code write the table and the numbers. You write what they mean, and no more than they show.

**Start with:** [step-5-start.zip](files/project/step-5-start.zip), or your own files from step 4.

## Do it

**1. Read the numbers.** Open `numbers.tex`. The code has written it:

```latex
\newcommand{\betaPooled}{8.41}
\newcommand{\doublePooled}{5.8}
\newcommand{\betaCountry}{9.77}
\newcommand{\doubleCountry}{6.8}
\newcommand{\betaBoth}{1.45}
\newcommand{\doubleBoth}{1.0}
```

In `main.tex`, add this above `\title`:

```latex
% Numbers from the code
\input{numbers}
```

Now `\betaPooled{}` prints 8.41. The other steps happen in `sections/results.tex`.

**2. Describe the first two columns.**

```latex
Table~\ref{tab:main} shows the results. We begin with Panel~A.
Column~(1) compares all countries and years. The coefficient is
\betaPooled{}. By equation~\eqref{eq:double}, twice the income goes
together with \doublePooled{} more years of life.

Column~(2) adds country effects, so it compares each country with
itself over time. The coefficient is \betaCountry{}, or
\doubleCountry{} years for twice the income. Differences between
countries that never change do not explain the pattern.
```

**3. Add the table.** As in step 3, the rows are in a file:

```latex
\begin{table}[htbp]
  \centering
  \begin{threeparttable}
    \caption{Income and life expectancy}
    \label{tab:main}
    \input{tables/main-results}
    \begin{tablenotes}
      \small
      \item Notes: Each column in each panel is one regression of
      life expectancy on the natural logarithm of GDP per person.
      Standard errors in parentheses, clustered by country.
      * $p<0.10$, ** $p<0.05$, *** $p<0.01$.
      Source: Gapminder, every five years, 1952 to 2007.
    \end{tablenotes}
  \end{threeparttable}
\end{table}
```

**4. Explain the surprise.** Readers will ask why column (3) is so different. Answer before they ask:

```latex
Column~(3) also adds year effects. The coefficient falls to
\betaBoth{}, or \doubleBoth{} years for twice the income.
Figure~\ref{fig:coefficients} makes the change visible. Why is it so
large? Between 1952 and 2007, both income and life expectancy rose in
most countries. Without year effects, the regression links the two.
With year effects, it asks something else: did life expectancy rise
\emph{more} where income rose \emph{more}? It did, but only a little.
```

**5. Add the plot.** It shows the same three numbers with their intervals:

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics{figures/coefficients.pdf}
  \caption{The link becomes weaker with year effects}
  \label{fig:coefficients}

  \medskip
  \small Notes: Dots are the estimates from Panel~A of
  Table~\ref{tab:main}. Lines are 95\% confidence intervals, based
  on standard errors clustered by country.
\end{figure}
```

**6. Report what does not fit, too.** Panel B is less clear than Panel A, and the paper says so:

```latex
Panel~B leaves out the 52 African countries. The first two columns
look much the same. In column~(3), the coefficient is smaller than
its standard error. So the weak link in Panel~A depends on which
countries we include.

This fits the finding of \citet{preston1975} that people live longer
in later years at the same income.
```

## Say what you found, not more

| Don't write | Write | Why |
| --- | --- | --- |
| Income increases life expectancy by 5.8 years | Twice the income goes together with 5.8 more years | The data show a link, not a cause |
| Rich people live longer | People in richer countries live longer | The data are about countries |
| Without Africa, there is no link | Without Africa, column (3) shows no clear link | A large standard error means "we can't tell" |

## You should see

![The results section with Table 2, two panels and three columns, and Figure 2, the coefficient plot.](images/project-5.png)

## Check

- [ ] Every number in the text comes from the table or from `numbers.tex`.
- [ ] The notes explain the stars, the standard errors and the sample.
- [ ] The text also mentions the result that does not fit.
- [ ] No sentence says that income *causes* a longer life.

**Try this (needs Python or Stata).** One dot in Figure 1 lies far to the right in 1952: Kuwait. What happens without it? Add one line after the data are read, run the code and compile.

| Python | Stata |
| --- | --- |
| `data = data[data["country"] != "Kuwait"]` | `drop if country == "Kuwait"` |

Which numbers change by themselves? Which sentences do you have to correct by hand? *142 countries* is one of them.

## If something goes wrong

| What you see | Fix |
| --- | --- |
| `Undefined control sequence.` at `\betaPooled` | `\input{numbers}` is missing in `main.tex` |
| `Illegal character in array arg.` | `siunitx` is missing. The table has `S` columns |
| `Invalid number '(0.36)'.` | `\sisetup{input-symbols = ()}` is missing |
| "8.41years" | Write `\betaPooled{}` with the braces |

**Next:** [Step 6. Finish](project-6-finish.md)
