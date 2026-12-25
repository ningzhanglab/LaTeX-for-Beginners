# Step 6. Finish

*Draft for review. Not published.* · [Project overview](project-0-overview.md)

**In short:** write the conclusion, add the appendix, and write the abstract last. Then check the whole paper as if somebody else had written it.

**Start with:** [step-6-start.zip](files/project/step-6-start.zip), or your own files from step 5.

## Do it

**1. Write the conclusion** in `sections/conclusion.tex`. Three paragraphs are enough: the answer, the limits, the next question. The limits are the most useful part:

```latex
Our results have three limits. First, they describe an association.
Income may improve health, health may raise income, and other things,
such as schooling, may change both. Second, country averages say
nothing about differences between people within a country. Third, GDP
is hard to measure, especially in poor countries, and this can make
the link look weaker than it is.
```

**2. Make the appendix.** Create `sections/appendix.tex`. The first three lines start a new page, switch to letters, and number the tables A.1, A.2 and so on:

```latex
\clearpage
\appendix
\counterwithin{table}{section}

\section{Results for each year}
\label{sec:appendix}

Table~\ref{tab:years} shows one regression for each year. It uses no
country or year effects, because there is only one observation per
country.
```

Add the table as before, with the file `tables/by-year` and the name `tab:years`.

**3. Read it in.** In `main.tex`, add this after `\bibliography{references}`:

```latex
\input{sections/appendix}
```

**4. Mention it in the text.** At the end of `sections/results.tex`:

```latex
The weak link in column~(3) does not mean that income is
unimportant for differences \emph{between} countries.
Table~\ref{tab:years} in the appendix shows a strong link in every
single year.
```

**5. Write the abstract,** now that you know what the paper says. One sentence each: the question, the data, the main result, the surprise, the limit. In `main.tex`:

```latex
People in richer countries tend to live longer. We ask how much of
this pattern remains when we follow the same countries over time.
We use data on 142 countries from 1952 to 2007. When we compare all
countries and years, twice the income goes together with
\doublePooled{} more years of life. Within countries, the number is
similar. But life expectancy also rose in countries that did not
become richer. Once we take these common changes into account, twice
the income goes together with only \doubleBoth{} more years. The
results describe an association, not an effect of income.
```

## You should see

![Page 1 with the finished abstract, and page 6 with appendix A and Table A.1, one regression for each year.](images/project-6.png)

## Check the whole paper

**The page**

- [ ] There is no `??`, no `?` and no "not written yet".
- [ ] No table, formula or picture runs into the margin.
- [ ] Every table and figure is mentioned in the text.

**The content**

- [ ] Abstract, results and conclusion say the same thing.
- [ ] Every number in the text matches its table.
- [ ] No sentence claims more than the method can show.

**The files**

- [ ] The log shows no errors.
- [ ] No private notes are left. Search for `%`.
- [ ] **It compiles in a new place.** Copy the folder, or upload it to a new Overleaf project. This finds missing files.

Read the PDF once on paper, or at least on another screen. You will find mistakes that you have not seen in the editor.

## If something goes wrong

| What you see | Fix |
| --- | --- |
| The appendix table is called Table 3 | `\counterwithin{table}{section}` is missing |
| The appendix comes before the references | Move its `\input` line below `\bibliography` |
| `Undefined control sequence.` at `\counterwithin` | Your LaTeX is older than 2018. Update it, or add `\usepackage{chngcntr}` |

## What next?

Compare your paper with [the finished one](files/project/project-finished.pdf). Yours may look different, and that is fine.

Then make it your own: [replace one part at a time](project-0-overview.md#make-it-your-own).
