# 3.5 How do I answer the reviewers?

*Draft for review. Not published.*

**In short:** copy every comment into a letter and answer directly below it. Say what you changed and where. Mark the changes in the paper.

## Ready to use

This is the letter. It is a file of its own.

```latex
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{xcolor}

\newcounter{point}
\newenvironment{comment}
  {\refstepcounter{point}\par\bigskip\noindent
   \textbf{Comment \thepoint.}\itshape\ }
  {\par}
\newcommand{\reply}{\par\medskip\noindent\textbf{Reply.}\ }

\begin{document}

\noindent Dear Editor,

\medskip
\noindent Thank you for the chance to revise our paper.
We answer each comment below.

\section*{Reviewer 1}

\begin{comment}
\label{r1:cause}
The paper sounds as if income causes a longer life.
\end{comment}

\reply We agree. We now write ``goes together with'' in the whole
paper. The new text in the conclusion (page 5) reads:

\begin{quote}
  \color{blue}
  Our results have three limits. First, they describe an
  association.
\end{quote}

\begin{comment}
Do the results depend on African countries?
\end{comment}

\reply In part. The new Panel~B of Table~2 leaves them out. The
estimate in column~(3) falls from 1.45 to 0.67. We say so on
page~4.

\section*{Reviewer 2}

\begin{comment}
Please do not claim an effect.
\end{comment}

\reply We have changed this. Please see our reply to
Comment~\ref{r1:cause}.

\end{document}
```

**You should see:**

![A letter with numbered comments in slanted text, replies below them, and a quotation from the paper in blue.](images/3.5.png)

| Copy as it is | Change |
| --- | --- |
| Everything from `\newcounter` to `\reply` | Nothing |
| `\begin{comment}` ... `\end{comment}` | The reviewer's words, **complete and unchanged** |
| `\reply` | Your answer |

## A good reply

| Part | Example |
| --- | --- |
| **What you did** | We added Panel B. |
| **What came out** | The estimate falls from 1.45 to 0.67. |
| **Where it is** | Table 2, page 4. |
| **The new text** | A short quotation |

**Compare two replies** to the same comment, "Do the results depend on African countries?"

<div data-econ-kit>
<div class="wide two"><div><p class="lab">Reply 1</p><pre>Thank you for this very
helpful comment. We have
revised the paper accordingly.</pre></div><div><p class="lab">Reply 2</p><pre>In part. The new Panel B of
Table 2 leaves them out. The
estimate in column (3) falls
from 1.45 to 0.67. We say so
on page 4.</pre></div></div>
<details class="reveal"><summary>What does the reviewer still have to do after reply 1?</summary><p>Search the whole paper for the change and guess the answer. Reply 2 gives the answer, the numbers and the page.</p></details>
</div>

You don't have to agree with everything. If you disagree, say why, politely and with evidence. **Never leave a comment out.**

## Mark the changes in the paper

**A few changes:** add a command to the preamble of the paper.

```latex
\usepackage{xcolor}
\newcommand{\new}[1]{\textcolor{blue}{#1}}
```

```latex
The results describe \new{an association, not an effect}.
```

For the final version, change one line, and all the blue is gone:

```latex
\newcommand{\new}[1]{#1}
```

For more than one paragraph, use `{\color{blue} ... }` instead.

**Many changes:** the program [latexdiff](https://ctan.org/pkg/latexdiff) compares the old and the new file. It marks everything that was added or deleted. It comes with the full TeX Live and MacTeX. In the terminal:

```bash
latexdiff old.tex new.tex > changes.tex
```

Then compile `changes.tex`. For this you need **a copy of the version that you sent in**. Keep it from the first day.

## Let the numbers follow

You write "Table 2, page 4". Then you move a table, and the letter is wrong. To avoid this, let the letter read the numbers from the paper. If the paper is `paper.tex` in the same folder:

```latex
\usepackage{xr}
\externaldocument{paper}
```

```latex
See Table~\ref{tab:main} on page~\pageref{tab:main}.
```

Compile the paper first, then the letter. More on this, also for Overleaf: [3.3](lesson-3.3-number-an-appendix.md#an-online-appendix-in-its-own-file).

Typing the numbers by hand is fine, too. Then check them **last**, when the paper no longer changes.

## Why it works

> **Rule 7. Name it first, then use the name.** Each comment gets its number by itself. With a `\label`, you can refer to it from another reply.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Paragraph ended before \@textcolor was complete.` | There is an empty line inside `\new{...}` | One `\new` for each paragraph, or `{\color{blue} ... }` |
| `Undefined control sequence.` at `\textcolor` | `xcolor` is missing | `\usepackage{xcolor}` |
| `Misplaced alignment tab character &.` | The reviewer's text contains `&` | Write `\&`. The same goes for `%`, `_`, `#` and `$` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Half of a comment is missing | It contains `%` | Write `\%` |
| `??` in the letter | The paper has not been compiled, or the name is wrong | Compile the paper, then the letter |
| Page numbers don't match | The marked and the clean version have different pages | Say in the letter which version you mean |

## Before you send it

- [ ] Every comment has a reply.
- [ ] Every page, table and section number is right.
- [ ] Each quotation is the same as in the paper.
- [ ] If the review is anonymous, your name is not in the letter: [3.4](lesson-3.4-journal-format.md#is-it-really-anonymous).

## Practice (optional)

**1. Read.** You define `\newcommand{\new}[1]{#1}`. What does `\new{important}` print?

<details>
<summary>Solution 1</summary>

"important", in black. The text stays, and the color is gone.

</details>

**2. Fix.** Part of the comment disappears, and there is an error.

```latex
\documentclass{article}
\begin{document}
\textit{Only 5% of the sample is rural. Look at R&D, too.}
\end{document}
```

<details>
<summary>Solution 2</summary>

`5\%` and `R\&D`. The `%` also hides the closing brace. That is where the error comes from.

</details>

**3. Write.** A reviewer writes: "The sample is too small." You have added 2002 and 2007, and now have 1,704 observations. Write the reply.

<details>
<summary>Solution 3</summary>

One possible answer:

```latex
\begin{comment}
The sample is too small.
\end{comment}

\reply We have added the years 2002 and 2007. The sample now has
1,704 observations (Table~1, page~2). All results use the larger
sample.
```

</details>

## Related pages

- [1.5 How do I write text and special symbols?](lesson-1.5-text-and-symbols.md)
- [2.7 How do I make my own commands?](lesson-2.7-your-own-commands.md)
- [3.8 How do we write together?](lesson-3.8-write-together.md)
