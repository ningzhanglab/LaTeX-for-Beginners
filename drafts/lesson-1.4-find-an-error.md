# 1.4 How do I find the cause of an error?

*Draft for review. Not published.*

**In short:** read only the **first** error. Look at the line it names and the few lines above it. Fix one thing, then compile again.

## Try it once

This file has one mistake:

```latex
\documentclass{article}
\begin{document}
\section{Data}
We study \textbff{142} countries.
\end{document}
```

LaTeX answers:

```text
! Undefined control sequence.
l.4 We study \textbff
                     {142} countries.
```

Read it in three parts:

| Part | Meaning |
| --- | --- |
| `! Undefined control sequence.` | **What:** LaTeX does not know this command |
| `l.4` | **Where:** line 4 of your file |
| The place where the line breaks | **Exactly where:** LaTeX stopped right after `\textbff` |

The command is `\textbf`, with one `f`. Correct it, compile again, and the error is gone.

*Where is the message? In Overleaf, select the **Logs and output files** icon next to **Recompile**. Errors are red. In another editor, open the log and look for the first line that starts with `!`.*

## Five steps for any error

1. **Read the first error only.** One mistake can cause many messages. A single blank line inside an equation gives six.
2. **Go to the line it names, then look up.** The cause is on that line or just above it.
3. **Ask which rule is broken.** Use the table below.
4. **Change one thing and compile again.** If you change three things, you won't know which one helped.
5. **Still stuck? Cut the file.** Move `\end{document}` up to just after an earlier section. LaTeX ignores everything below it. If the error disappears, the cause is in the part you cut off. Move it down again bit by bit.

## Why the line number can be wrong

LaTeX does not know what you meant. It keeps reading until something no longer makes sense, and reports **that** place.

**Guess first.** These are lines 28 to 31 of a paper. LaTeX says `Extra alignment tab has been changed to \cr.` and names line 30. Where is the mistake?

```text
28      \midrule
29      Log GDP        & 8.41   & 9.77
30                     & (0.36) & (0.73) \\
31      Country effects & No    & Yes    \\
```

<div data-econ-kit>
<fieldset class="quiz"><legend>Where is the mistake?</legend>
<div><label><input type="radio" name="line"> Line 29</label><p class="ok"><b>Yes.</b> Line 29 has no <code>\\</code> at the end, so LaTeX thinks the row goes on. On line 30 it meets one <code>&amp;</code> too many.</p></div>
<div><label><input type="radio" name="line"> Line 30</label><p><b>Not quite.</b> Line 30 is correct. It is only where LaTeX noticed that something was wrong.</p></div>
<div><label><input type="radio" name="line"> Line 31</label><p><b>Not quite.</b> LaTeX never reports a problem before it reaches it, so look at line 30 or above.</p></div></fieldset>
</div>

**Sometimes there is no line number at all.** Forget the `}` in `\section{Data` and you get no PDF, only this:

```text
Runaway argument?
{Data We study 142 countries. \par \section {Results} Income matters.\ETC.
! File ended while scanning use of \@xdblarg.
```

LaTeX looked for the `}` until the file ended. The useful part is the second line. It shows the text that follows the open brace: here, `Data`. Search for that word in your file.

## Which rule is broken?

| Message | Rule | Look for |
| --- | --- | --- |
| `Can be used only in preamble.` | 1. Two halves | A `\usepackage` line in the body |
| `Missing \begin{document}.` | 1. Two halves | Ordinary text among the settings |
| `Undefined control sequence.` | 2. Commands | A spelling mistake, or a missing package |
| ``File `bookstabs.sty' not found.`` | 2. Commands | A misspelled package name, or a package that is not installed |
| `Runaway argument?` | 3. Open and close | A missing `}` |
| `\begin{itemize} on input line 3 ended by \end{document}.` | 3. Open and close | The missing `\end{itemize}` |
| `Misplaced alignment tab character &.` | 4. Special symbols | `&` in text. Write `\&` |
| `Missing $ inserted.` | 5. Text and math | `_`, `^` or `\beta` outside `$ $`, or a `$` that is never closed |
| `Extra alignment tab has been changed to \cr.` | 6. Rows and columns | A missing `\\` in the row above, or one `&` too many |

## Common problems

### There is a PDF, so is everything fine?

Not always. After many errors LaTeX still makes a PDF, but with something missing or changed. Correct every error before you trust the page.

### It is a warning, not an error

A **warning** does not stop LaTeX. These two still need attention before you hand in your work:

| Warning | On the page | What to do |
| --- | --- | --- |
| ``Reference `tab:mian' on page 1 undefined`` | `??` instead of a number | Compile once more. If `??` stays, check the spelling of the name |
| `Overfull \hbox` | Something may stick out into the margin | Look at that place on the page |

### No message at all, but the page is wrong

LaTeX only checks whether it can read your file, not whether it says what you mean. These four never give an error:

| You wrote | On the page | Write |
| --- | --- | --- |
| `grew by 75% in some` | The rest of the line disappears | `75\%` |
| `section{Data}` | The word "section" is printed | `\section{Data}` |
| `$x_it$` | Only the *i* is lowered | `$x_{it}$` |
| `wage < 20` in text | `wage ¡ 20` | `wage $<$ 20` |

So after the last error is gone, read the page once.

## Practice (optional)

**1. Read.** LaTeX names line 5, which is empty. What is wrong?

```latex
\documentclass{article}
\begin{document}
\section{Data}
Let $x be income. We study it in 142 countries.

The next paragraph is fine.
\end{document}
```

```text
! Missing $ inserted.
<inserted text> 
                $
l.5 
```

<details>
<summary>Solution 1</summary>

Line 4 opens math with `$` and never closes it. LaTeX noticed at the end of the paragraph, on line 5. Write `$x$`.

</details>

**2. Fix.** This file has three mistakes. Correct them one at a time, and compile after each one.

```latex
\documentclass{article}
\begin{document}
\section{Data & method}
We study \textbff{142} countries.

The effect is \beta.
\end{document}
```

<details>
<summary>Solution 2</summary>

1. `Misplaced alignment tab character &.` Write `Data \& method`.
2. `Undefined control sequence.` Write `\textbf`.
3. `Missing $ inserted.` Write `$\beta$`.

LaTeX first showed four errors for these three mistakes. That is why you compile again after each correction.

</details>

**3. Break it on purpose.** Write a file with a list of two items. Delete `\end{itemize}`. Before you compile, guess: which command will the message name?

<details>
<summary>Solution 3</summary>

```latex
\documentclass{article}
\begin{document}
\begin{itemize}
  \item Income
  \item Health
\end{document}
```

```text
! LaTeX Error: \begin{itemize} on input line 3 ended by \end{document}.
```

It names both ends: the `\begin` that is still open, and the `\end` that came too early.

</details>

## Related pages

- What each half of the file does: [1.1 How do I read a .tex file?](lesson-1.1-read-a-file.md)
- Missing braces and `\end`: [1.3 How do \begin and \end pair up?](lesson-1.3-begin-and-end.md)
- Errors in formulas: [1.8 How do I write a formula?](lesson-1.8-write-a-formula.md)
- Your message is not here: [Something went wrong](lookup-something-went-wrong.md)
