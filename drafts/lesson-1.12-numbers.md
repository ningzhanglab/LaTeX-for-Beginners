# 1.12 How do I make numbers update themselves?

*Draft for review. Not published.*

**In short:** give the thing a name with `\label`. Use that name with `\ref`. Then compile twice.

## Ready to use

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
\section{Model}
\label{sec:model}
We estimate
\begin{equation}
  y_{it} = \alpha + \beta x_{it} + \varepsilon_{it}.
  \label{eq:model}
\end{equation}

\section{Results}
Table~\ref{tab:main} reports $\beta$ from
equation~\eqref{eq:model} in Section~\ref{sec:model}.

\begin{table}[htbp]
  \centering
  \caption{Main result}
  \label{tab:main}
  \begin{tabular}{lc}
    Log GDP & 8.41 \\
  \end{tabular}
\end{table}
\end{document}
```

**You should see:**

![Section 2 says: Table 1 reports beta from equation (1) in Section 1.](images/1.12.png)

Now add a new table above this one. The old table becomes Table 2, and the sentence changes with it. You never type a number.

## Look up what you need

| You want | Put `\label` | Refer to it with |
| --- | --- | --- |
| Table 1 | **After** `\caption` | `Table~\ref{tab:main}` |
| Figure 1 | **After** `\caption` | `Figure~\ref{fig:income}` |
| Equation (1) | Inside `equation` | `equation~\eqref{eq:model}`, with `amsmath` |
| Section 1 | Right after `\section{...}` | `Section~\ref{sec:model}` |
| The page number | Anywhere | `page~\pageref{sec:model}` |

- `~` is a space that never breaks, so *Table* and *1* stay on the same line.
- `tab:`, `fig:`, `eq:` and `sec:` are only a habit. They help you remember what a name belongs to.
- The name never appears on the page.

## Why compile twice?

LaTeX reads from top to bottom. When it meets `\ref{tab:main}`, it has not reached the table yet. So it writes down the numbers on the first run and fills them in on the second.

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>When does LaTeX know the number?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">Table~\ref{tab:main} shows ...</button><button type="button">\caption{Main result}</button><button type="button">\label{tab:main}</button></div>
<ol class="stack"><li data-line="0"><p>First run. LaTeX looks for <code>tab:main</code> in its notes and finds nothing.</p><div class="vars"><div class="hot"><small>on the page</small><b>Table ??</b></div><div><small>tab:main</small><b>–</b></div></div></li>
<li data-line="1"><p><code>\caption</code> gives the table its number: 1.</p><div class="vars"><div><small>on the page</small><b>Table ??</b></div><div><small>tab:main</small><b>–</b></div></div></li>
<li data-line="2"><p><code>\label</code> writes the name and the number into the notes.</p><div class="vars"><div><small>on the page</small><b>Table ??</b></div><div class="hot"><small>tab:main</small><b>1</b></div></div></li>
<li data-line="0"><p>Second run. Now the notes have an answer.</p><div class="vars"><div class="hot"><small>on the page</small><b>Table 1</b></div><div><small>tab:main</small><b>1</b></div></div></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Next step</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

Many editors run LaTeX as often as needed. If yours does not, compile again.

> **Rule 7. Name it first, then use the name.** Citations work the same way.

## Common problems

These problems never stop LaTeX. At most you get a warning, so check the page.

| What you see | What happened | Fix |
| --- | --- | --- |
| `Table ??` | LaTeX needs another run | Compile again |
| `Table ??` stays | The two names differ. `sec:a` and `sec:A` are different names | Copy the name from `\label` |
| **The sentence says Table 2, but the table is Table 1** | `\label` comes before `\caption`, so it picks up the number of the section | Put `\label` after `\caption` |
| The number belongs to another table | Two labels have the same name. LaTeX warns: `multiply defined` | Rename one |

One case does give an error: `Undefined control sequence.` at `\eqref` means that `amsmath` is missing.

**Before you hand in your work,** search the PDF for `??`.

## Practice (optional)

**1. Read.** Two sections come before this table. What does the sentence say, and what is the title of the table?

```latex
\documentclass{article}
\begin{document}
See Table~\ref{tab:a}.
\section{Data}
\section{Results}
\begin{table}[htbp]
  \label{tab:a}
  \caption{Wages}
\end{table}
\end{document}
```

<details>
<summary>Solution 1</summary>

The sentence says *Table 2*, but the title says *Table 1: Wages*. `\label` stands before `\caption`, so it takes the last number it knows: Section 2.

</details>

**2. Fix.** Correct the file above.

<details>
<summary>Solution 2</summary>

Swap the two lines: first `\caption{Wages}`, then `\label{tab:a}`.

</details>

**3. Write.** Replace the typed numbers with names: *Section 2 explains the data. Figure 1 shows them.*

<details>
<summary>Solution 3</summary>

```latex
Section~\ref{sec:data} explains the data.
Figure~\ref{fig:data} shows them.
```

Then add `\label{sec:data}` after the section heading and `\label{fig:data}` after the caption of the figure.

</details>

## Related pages

- [1.10 How do I make a table?](lesson-1.10-make-a-table.md)
- [1.11 How do I insert a figure?](lesson-1.11-insert-a-figure.md)
- The same idea for literature: [1.13 How do I cite a paper?](lesson-1.13-cite-a-paper.md)
