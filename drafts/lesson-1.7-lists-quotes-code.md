# 1.7 How do I write lists, quotations and code?

*Draft for review. Not published.*

**In short:** use `itemize` for bullets, `enumerate` for numbers, `quote` for a long quotation, and `lstlisting` for code.

## Ready to use

```latex
\documentclass{article}
\usepackage{enumitem}
\usepackage{listings}
\lstset{basicstyle=\ttfamily\small, breaklines=true,
  columns=fullflexible}
\begin{document}

\begin{enumerate}[label=(\alph*)]
  \item State the model.
  \item Estimate it.
\end{enumerate}

One worker told us:
\begin{quote}
``I stopped looking after six months.'' (Interview 12)
\end{quote}

\begin{lstlisting}
reg log_wage educ if year > 2000 & wage < 90 // 5% sample
\end{lstlisting}

\end{document}
```

**You should see** (the interview is made up):

![Parts a and b of a question, an indented quotation, and one line of Stata code printed exactly as typed.](images/1.7.png)

## Look up what you need

### Lists

| You want | Write |
| --- | --- |
| Bullets | `\begin{itemize}` ... `\end{itemize}` |
| 1. 2. 3. | `\begin{enumerate}` ... `\end{enumerate}` |
| (a) (b) (c) | `\begin{enumerate}[label=(\alph*)]`, with the package `enumitem` |
| (i) (ii) (iii) | The same, with `label=(\roman*)` |
| A list inside a list | Put a whole list after an `\item` |

Every entry starts with `\item`.

### Quotations

| You want | Write |
| --- | --- |
| A few words | ` ``quoted words'' ` in your sentence |
| Several lines, set apart | `\begin{quote}` ... `\end{quote}` |

`quote` does not add quotation marks or a source. Write them yourself.

### Code

| You want | Write |
| --- | --- |
| One name in a sentence | `\texttt{log\_wage}` |
| Several lines | `\begin{lstlisting}` ... `\end{lstlisting}`, with the package `listings` |
| A whole file | `\lstinputlisting{analysis.do}` |

The two `\lstset` lines above choose a typewriter font and let long lines wrap. Copy them once into the preamble. They work for Stata, R and Python code.

## Why it works

Lists and quotations are boxes: `\begin` opens them and `\end` closes them (Rule 3). Code is special. Inside `lstlisting`, LaTeX stops looking for commands and prints what it finds. So `%`, `_`, `&` and `$` need no backslash there.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Something's wrong--perhaps a missing \item.` | An entry has no `\item`, or the list is empty | Start each entry with `\item` |
| The same message, or `Missing number, treated as zero.`, near `[label=...]` | The package `enumitem` is missing | Add `\usepackage{enumitem}` |
| `Lonely \item--perhaps a missing list environment.` | There is an `\item` outside a list | Put it between `\begin` and `\end` |
| ``File `analysis(.do)' not found.`` | The code file is not where LaTeX looks | Put it next to your `.tex` file |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Code runs off the page | Lines are not allowed to wrap. The older `verbatim` box never wraps | `lstlisting` with `breaklines=true` |
| Code with wide gaps between the letters | The `columns` setting is missing | Add `columns=fullflexible` |

## Practice (optional)

**1. Read.** What does this print?

```latex
\begin{itemize}
  \item Outcomes
    \begin{itemize}
      \item Income
    \end{itemize}
  \item Controls
\end{itemize}
```

<details>
<summary>Solution 1</summary>

Two bullets, *Outcomes* and *Controls*. *Income* is a smaller bullet below *Outcomes*.

</details>

**2. Fix.** What is missing?

```latex
\documentclass{article}
\begin{document}
\begin{itemize}
  Income
  Health
\end{itemize}
\end{document}
```

<details>
<summary>Solution 2</summary>

Each entry needs `\item` in front: `\item Income` and `\item Health`.

</details>

**3. Write.** Write a question with parts (a) and (b), using your own text.

<details>
<summary>Solution 3</summary>

```latex
\documentclass{article}
\usepackage{enumitem}
\begin{document}
\section*{Question 1}
\begin{enumerate}[label=(\alph*)]
  \item Define the unemployment rate.
  \item Explain who is not counted.
\end{enumerate}
\end{document}
```

</details>

## Related pages

- A box is not closed: [1.3 How do \begin and \end pair up?](lesson-1.3-begin-and-end.md)
- Formulas in an answer: [1.8 How do I write a formula?](lesson-1.8-write-a-formula.md)
