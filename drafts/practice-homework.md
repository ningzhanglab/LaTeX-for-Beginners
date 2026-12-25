# Practice: write a homework answer

*Draft for review. Not published. The numbers are made up.*

**Optional.** Use it to check whether you can write a page from an empty file. Look up anything you like. Try it without AI first.

## The task

Write a file that gives this page:

![A homework page. Question 1 has parts a and b. Question 2 solves for the price in three aligned lines. Question 3 has a table with price, demand and supply.](images/practice-homework.png)

**Need a hint?**

| Part | Look at |
| --- | --- |
| Title and headings | [1.6](lesson-1.6-titles-and-sections.md) |
| (a) and (b) | [1.7](lesson-1.7-lists-quotes-code.md) |
| Formulas in a sentence | [1.8](lesson-1.8-write-a-formula.md) |
| Lines that meet at the equals sign | [1.9](lesson-1.9-derivations-and-matrices.md) |
| The table | [1.10](lesson-1.10-make-a-table.md) |

<details>
<summary>One way to write it</summary>

```latex
\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath}
\usepackage{enumitem}
\usepackage{booktabs}

\title{Problem Set 1}
\author{Your Name}
\date{}

\begin{document}
\maketitle

\section*{Question 1}
\begin{enumerate}[label=(\alph*)]
  \item Demand falls by 2 units when the price rises by \$1.
  \item At a price of \$20, buyers want twice as much as
    sellers offer.
\end{enumerate}

\section*{Question 2}
Demand is $Q = 100 - 2P$ and supply is $Q = 10 + P$.
In equilibrium, both are equal:
\begin{align*}
  100 - 2P &= 10 + P \\
        3P &= 90     \\
         P &= 30.
\end{align*}
The quantity is $Q = 10 + 30 = 40$.

\section*{Question 3}
\begin{center}
  \begin{tabular}{ccc}
    \toprule
    Price & Demand & Supply \\
    \midrule
    20    & 60     & 30     \\
    30    & 40     & 40     \\
    40    & 20     & 50     \\
    \bottomrule
  \end{tabular}
\end{center}
\end{document}
```

Your file may look different. What counts is the page.

</details>

## Now repair one

This answer has three mistakes. Two give an error, and one does not.

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
Sales fell by 10% after the tax. We compare two cities.

The effect is \beta = -0.1.
\begin{align*}
  P &= 30 \\
  Q &= 40
\end{align}
\end{document}
```

<details>
<summary>Solution</summary>

1. **No error:** `10%` hides the rest of the line. Write `10\%`.
2. `Missing $ inserted.` Write `$\beta = -0.1$`.
3. `\begin{align*} on input line 7 ended by \end{align}.` The names must match. Write `\end{align*}`.

</details>
