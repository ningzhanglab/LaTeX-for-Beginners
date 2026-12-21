---
title: Read a research table
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Learn](learn/index.md) / Beginner 5 of 9

# Read a research table

A coauthor asks you to clarify a regression table. Here is a fictional example. It has no connection to the country data.

| | Model 1 | Model 2 |
|---|---:|---:|
| Treatment | 0.118 | 0.104 |
| | (0.031) | (0.034) |
| Controls | No | Yes |

The second model reports a coefficient of 0.104 with a standard error of 0.034. The last row tells us that the model includes controls. It does not say which controls.

## Read across one row

~~~latex
\begin{tabular}{lcc}
\toprule
 & Model 1 & Model 2 \\
\midrule
Treatment & 0.118 & 0.104 \\
          & (0.031) & (0.034) \\
Controls  & No & Yes \\
\bottomrule
\end{tabular}
~~~

The three letters set one left-aligned column and two centered columns. An ampersand moves to the next column. Two backslashes end a row. Leaving the first cell empty keeps each standard error beneath its coefficient.

## Try it yourself

In a copy of [Homework](templates.md#homework), replace only the tabular block in Question 3. This template already loads booktabs for the horizontal rules. Change **Controls** to **Additional controls**. Compile and check that all four numbers stayed in place.

Too many ampersands can trigger *Extra alignment tab*. Count two per ordinary row here. Too few may leave a blank cell without an error. Compare every column with the original output.

To use a real table, check the units, sample, controls and standard error method before writing the notes. Save the source alongside your output. When the numbers come from statistical software, see [Tables from a data file](learn/tables-from-software.md).

---

[Put a figure in your paper →](insert-a-figure.md)

Previous · [Read an equation](read-an-equation.md)

[Go Deeper · Tables and notes](go-deeper.md#tables) · [Troubleshooting](learn/troubleshooting.md)
