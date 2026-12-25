# 3.3 How do I number an appendix?

*Draft for review. Not published.*

**In short:** write `\appendix`, then ordinary sections. They become A, B, C. One more line numbers the tables A.1, A.2.

## Ready to use

```latex
\documentclass{article}
\usepackage{booktabs}
\usepackage{caption}

\begin{document}

\section{Results}
Table~\ref{tab:main} shows the main result.
Appendix~\ref{app:years} shows each year.

\begin{table}[htbp]
  \centering
  \caption{Main result}
  \label{tab:main}
  \begin{tabular}{lc}
    \toprule
    Log GDP per person & 8.41 \\
    \bottomrule
  \end{tabular}
\end{table}

\clearpage
\appendix
\counterwithin{table}{section}
\counterwithin{figure}{section}
\counterwithin{equation}{section}

\section{Results for each year}
\label{app:years}
Table~\ref{tab:years} shows two single years.

\begin{table}[htbp]
  \centering
  \caption{Results for each year}
  \label{tab:years}
  \begin{tabular}{lc}
    \toprule
    1952 & 8.83 \\
    2007 & 7.20 \\
    \bottomrule
  \end{tabular}
\end{table}

\end{document}
```

**You should see:**

![Section 1 with Table 1, and appendix A with Table A.1.](images/3.3.png)

| Copy as it is | Change |
| --- | --- |
| `\appendix` | Nothing. Write it **once**, not before every appendix |
| `\counterwithin{ }{section}` | One line for tables, one for figures, one for equations |

Put the three `\counterwithin` lines **below** `\appendix`. Above it, the tables of the paper would change, too.

## Choose the numbers

| You want | Write below `\appendix` |
| --- | --- |
| Table A.1, B.1 | `\counterwithin{table}{section}` |
| Table A1, B1, without the dot | The same line, then `\renewcommand{\thetable}{\thesection\arabic{table}}` |
| Heading "Appendix A" instead of "A" | `\renewcommand{\thesection}{Appendix \Alph{section}}`, but see below |

The last one also changes every number that contains the section: the table becomes "Table Appendix A.1". Most papers simply keep "A".

## Before or after the references?

Both are common. The journal decides. For *after*, put `\appendix` below the `\bibliography` line.

## An online appendix in its own file

Many journals want a separate PDF. Then nothing comes before it, and you set the letters yourself. In the preamble of the online appendix:

```latex
\renewcommand{\thesection}{OA\arabic{section}}
\renewcommand{\thetable}{OA\arabic{table}}
\renewcommand{\thefigure}{OA\arabic{figure}}
\renewcommand{\thepage}{OA-\arabic{page}}
```

Now you get Table OA1 on page OA-1.

**Refer from one file to the other.** Say the paper is `paper.tex`. Put this in the preamble of the online appendix:

```latex
\usepackage{xr}
\externaldocument{paper}
```

`\ref{tab:main}` now finds the table in the paper. Three conditions:

1. Both files are in the same folder.
2. You have compiled the paper first. LaTeX reads the numbers from `paper.aux`.
3. No name exists in both files. If one does, write `\externaldocument[P-]{paper}` and `\ref{P-tab:main}`.

Overleaf needs one extra file for this: see [its guide](https://www.overleaf.com/learn/how-to/Cross_referencing_with_the_xr_package_in_Overleaf).

## Why it works

> **Rule 2. A backslash starts a command.** `\appendix` prints nothing. It is a switch: from here on, sections get letters.

Nothing else changes by itself. That is why the tables need a line of their own.

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>How does Table 1 become Table A.1?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">\section{Results}</button><button type="button">\caption{Main result}</button><button type="button">\appendix</button><button type="button">\counterwithin{table}{section}</button><button type="button">\section{Results for each year}</button><button type="button">\caption{Results for each year}</button></div>
<ol class="stack"><li data-line="0"><p>An ordinary section.</p><div class="vars"><div class="hot"><small>section</small><b>1</b></div><div><small>table</small><b>0</b></div></div><span class="out">1 Results</span></li>
<li data-line="1"><p>An ordinary table.</p><div class="vars"><div><small>section</small><b>1</b></div><div class="hot"><small>table</small><b>1</b></div></div><span class="out">Table 1</span></li>
<li data-line="2"><p>The switch. Sections start again and get letters. Tables do not change.</p><div class="vars"><div class="hot"><small>section</small><b>0, next: A</b></div><div><small>table</small><b>1</b></div></div><span class="out">nothing printed</span></li>
<li data-line="3"><p>From now on, the table number contains the section and starts again with each new section.</p><div class="vars"><div><small>section</small><b>0, next: A</b></div><div class="hot"><small>table</small><b>1</b></div></div><span class="out">nothing printed</span></li>
<li data-line="4"><p>The first section of the appendix. The tables start again, too.</p><div class="vars"><div class="hot"><small>section</small><b>A</b></div><div><small>table</small><b>0</b></div></div><span class="out">A Results for each year</span></li>
<li data-line="5"><p>Without line 4, this would be Table 2.</p><div class="vars"><div><small>section</small><b>A</b></div><div class="hot"><small>table</small><b>1</b></div></div><span class="out">Table A.1</span></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Read the next line</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

## Common problems

### LaTeX shows an error or a warning

| Message | What happened | Fix |
| --- | --- | --- |
| `No counter 'chapter' defined.` | The line is from a thesis. An article has no chapters | `\counterwithin{table}{section}` |
| `destination with the same identifier (name{table.1}) has been already used` | You set the table number back to 0 by hand. Links jump to the wrong table | Use `\counterwithin` instead |
| `No file paper.aux` | The paper has not been compiled, or is in another folder | Compile the paper first |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| The appendix table is Table 7 | `\counterwithin` is missing | Add it below `\appendix` |
| "Table .1" | The appendix has no `\section` before the table | Add one |
| Every appendix is called A | There is an `\appendix` before each one | Keep only the first |
| An appendix table stands before the heading | LaTeX moves tables to the top of the page | `\clearpage` before `\appendix`, or `[!ht]` for this table |

## Practice (optional)

**1. Read.** What is the number of a table in the second appendix, if it is the third table there?

<details>
<summary>Solution 1</summary>

With `\counterwithin{table}{section}`: Table B.3.

</details>

**2. Fix.** The table should be Table A.1.

```latex
\documentclass{article}
\begin{document}
\section{Results}
See Table~\ref{tab:extra}.
\appendix
\counterwithin{table}{section}
\begin{table}[htbp]
  \caption{Extra results}
  \label{tab:extra}
\end{table}
\end{document}
```

<details>
<summary>Solution 2</summary>

Add a section below the `\counterwithin` line, for example `\section{Extra results}`. Without it, you get "Table .1".

</details>

**3. Write.** Add a second appendix, "Data sources", to the example at the top. Refer to it from section 1.

<details>
<summary>Solution 3</summary>

At the end, without another `\appendix`:

```latex
\section{Data sources}
\label{app:data}
The data come from Gapminder.
```

In section 1: `Appendix~\ref{app:data} lists the data sources.`

</details>

## Related pages

- [1.6 How do I write titles, sections and a table of contents?](lesson-1.6-titles-and-sections.md)
- [2.8 How do I take over someone else's paper?](lesson-2.8-take-over-a-paper.md)
- See it in a complete paper: [Project, step 6](project-6-finish.md)
