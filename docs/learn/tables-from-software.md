---
title: Tables from a data file
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Intermediate](index.md#intermediate)

# Get numbers into a table without retyping them

Retyping is where numbers go wrong. Either let LaTeX read a data file, or have your software write a `.tex` table that you `\input`.

## Option A · Read a CSV file

`results.csv`, beside `main.tex`:

```text
--8<-- "examples/external-table/results.csv"
```

```latex
--8<-- "examples/external-table/main.tex"
```

![Table 1 built from the CSV file: group A 40 invited 26 replied, group B 40 invited 22 replied](../assets/examples/external-table.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/external-table.zip) · Requires the `pgfplotstable` and `booktabs` packages.

Change `26` to `28` in the CSV file only, compile, and check the table. The sentence in your text does **not** update: check it yourself.

## Option B · Export a `.tex` table

Most statistical software can write a table fragment, for example `esttab` in Stata or `modelsummary` in R. Then:

```latex
\begin{table}[htbp]
  \centering
  \caption{Main results}
  \label{tab:main}
  \input{tables/main.tex}
\end{table}
```

Do not edit the exported file by hand. Change the script and export again. Check which packages the exported code needs; a missing one appears as an `Undefined control sequence` or `Environment ... undefined` error.

## Which one?

Use A for small descriptive tables. Use B for regression output, where the software controls stars, standard errors and rounding. In both, check units, sample and the number of observations against the analysis.

---

[Manage a bibliography →](bibliography.md)

[Handbook · Part 8, tables](part-08.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
