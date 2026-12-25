# Step 3. Describe the data

*Draft for review. Not published.* · [Project overview](project-0-overview.md)

**In short:** tell readers what one row of the data is, how many there are and where they come from. Then show one table and one figure.

**Start with:** [step-3-start.zip](files/project/step-3-start.zip), or your own files from step 2.

Everything in this step goes into `sections/data.tex`, below the heading.

## Do it

**1. Describe the sample and the variables.**

```latex
We use data from Gapminder on 142 countries. There is one
observation every five years from 1952 to 2007, so each country
appears 12 times. This gives 1,704 observations. No values are
missing.

\emph{Life expectancy} is the number of years a newborn child would
live if the risks of dying in that year stayed the same.
\emph{GDP per person} is measured in dollars, adjusted for
inflation.
```

**2. Add the table.** The rows are in `tables/descriptive.tex`. You write the title and the notes:

```latex
\begin{table}[htbp]
  \centering
  \begin{threeparttable}
    \caption{Descriptive statistics}
    \label{tab:descriptive}
    \input{tables/descriptive}
    \begin{tablenotes}
      \small
      \item Notes: 142 countries. All years: 1,704 observations,
      every five years from 1952 to 2007. Life expectancy in
      years, GDP per person in dollars. Source: Gapminder.
    \end{tablenotes}
  \end{threeparttable}
\end{table}
```

**3. Say what the table shows.** Don't repeat it. Pick what the reader should remember:

```latex
Table~\ref{tab:descriptive} shows large differences between
countries. It also shows a large change over time. Average life
expectancy rose from 49.1 years in 1952 to 67.0 years in 2007, and
average GDP per person more than tripled.
```

**4. Add two pictures side by side.** This is the first one. The second is the same, with 2007 instead of 1952:

```latex
  \begin{subfigure}{0.48\linewidth}
    \includegraphics[width=\linewidth]{figures/income-1952.pdf}
    \caption{1952}
    \label{fig:y1952}
  \end{subfigure}
```

Put both inside one `figure`, with the title *Income and life expectancy in 142 countries*, the name `fig:income`, and a note. The full pattern is in [2.2](lesson-2.2-arrange-figures.md).

**5. Say what the figure shows.**

```latex
Figure~\ref{fig:income} compares the first and the last year. In
both years, people live longer in richer countries. But the dots in
Figure~\ref{fig:y2007} lie higher than those in
Figure~\ref{fig:y1952}. People live longer in 2007, also at the same
income.
```

## You should see

![The data section with Table 1, Descriptive statistics, and Figure 1 with two scatter plots for 1952 and 2007.](images/project-3.png)

## Check

- [ ] A reader can say what one row of the data is.
- [ ] The numbers in the text are in the table: 49.1 and 67.0.
- [ ] Every table and figure has a source, a unit and a sentence in the text.
- [ ] The two pictures have the same axes.

## If something goes wrong

| What you see | Fix |
| --- | --- |
| ``File `figures/income-1952.pdf' not found`` | The path starts at `main.tex`, not at `sections` |
| `Not in outer par mode.` | There are two `table` boxes. `tables/descriptive.tex` contains only a `tabular` |
| The pictures stand below each other | Use `0.48` for both, with `\hfill` and no empty line between them |
| The figure is on the next page | That is fine. You refer to it by number |

**Next:** [Step 4. Explain the method](project-4-method.md)
