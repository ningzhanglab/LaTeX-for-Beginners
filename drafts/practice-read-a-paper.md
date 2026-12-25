# Practice: work with a paper you have never seen

*Draft for review. Not published.*

**Optional.** Someone sends you a paper, and it does not work. Can you read it, repair it and change it? Look up anything you like. Try it without AI first.

## Get the files

Put these three files in one folder, or upload them to a new Overleaf project:

- [practice-paper.tex](files/practice-paper.tex)
- [income-life.pdf](files/income-life.pdf)
- [references.bib](files/references.bib)

## 1. Read

Don't compile yet. Find:

1. the sections;
2. what stands in each `\begin` ... `\end` box;
3. what each `\usepackage` line is for.

<details>
<summary>Solution 1</summary>

- **Sections:** Introduction, Data, Results. The references follow at the end.
- **Boxes:** one figure, one equation, and one table with a `tabular` inside.
- **Packages:** `geometry` sets the margins, `amsmath` helps with formulas, `booktabs` gives the table lines, and `natbib` the citations.

</details>

## 2. Repair

There are **five** mistakes. Three give an error. Two don't, so you have to look at the page.

Fix the first error, compile again, and go on. Then read the page and compare it with the source.

<details>
<summary>Hints</summary>

- One package is missing. Which command needs it?
- One variable name has a special symbol.
- One table row does not end.
- One sentence is cut off.
- One number in the text does not match the table.

</details>

<details>
<summary>Solution 2</summary>

| Where | What you see | Fix |
| --- | --- | --- |
| Introduction | `Missing $ inserted.` | `\texttt{life\_exp}` |
| Data | `Undefined control sequence.` at `\includegraphics` | Add `\usepackage{graphicx}` at the top |
| Table, row *Log GDP* | `Extra alignment tab has been changed to \cr.` on the row below | Add `\\` at the end |
| Introduction | **No error.** The rest of the sentence after "50" is gone | `50\%` |
| Table | **No error.** The text says Table 3, but the title says Table 1 | Put `\label` after `\caption` |

The corrected file: [practice-paper-solution.tex](files/practice-paper-solution.tex)

</details>

## 3. Change

1. Add a control variable $z_{it}$ with the coefficient $\gamma$ to the model, and explain it in the sentence below.
2. Add a third column to the table: 1.45, standard error 0.71, with country effects. Add a row *Year effects*: No, No, Yes.
3. Cite `angrist2009` in the Results section.

<details>
<summary>Solution 3</summary>

**The model**

```latex
\begin{equation}
  y_{it} = \alpha + \beta x_{it} + \gamma z_{it} + \varepsilon_{it},
  \label{eq:model}
\end{equation}
```

After it, add: `and $z_{it}$ is a control variable`.

**The table**

```latex
\begin{tabular}{lccc}
  \toprule
                  & (1)    & (2)    & (3)    \\
  \midrule
  Log GDP         & 8.41   & 9.77   & 1.45   \\
                  & (0.36) & (0.73) & (0.71) \\
  Country effects & No     & Yes    & Yes    \\
  Year effects    & No     & No     & Yes    \\
  \bottomrule
\end{tabular}
```

**The citation:** for example `We follow \citet{angrist2009}.`

</details>

## 4. Write

Start from an empty file. Write one page on a question of your own with a section, a formula, a table, a reference to the table by number, and one citation.

**Before you stop, check:**

- [ ] There is no `??` and no `?` on the page.
- [ ] Every sentence is complete.
- [ ] The numbers in the text match the table.
- [ ] Every symbol is explained.
- [ ] The log shows no errors.
