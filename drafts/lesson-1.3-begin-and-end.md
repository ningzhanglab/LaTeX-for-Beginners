# 1.3 How do \begin and \end pair up?

*Draft for review. Not published.*

**In short:** everything you open, you must close. What you open last, you close first.

## Try it once

```latex
\documentclass{article}
\begin{document}
\begin{table}[htbp]
  \centering
  \caption{Life expectancy in 2007}
  \begin{tabular}{lc}
    Japan  & 82.6 \\
    Norway & 80.2 \\
  \end{tabular}
\end{table}
\end{document}
```

**You should see:**

![Table 1, Life expectancy in 2007, with Japan 82.6 and Norway 80.2.](images/1.3.png)

Three things are open at the same time here: `document`, inside it `table`, and inside that `tabular`. Step through the file and watch what is still open:

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>What is still open?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">\begin{document}</button><button type="button">\begin{table}</button><button type="button">  \begin{tabular}{lc}</button><button type="button">  \end{tabular}</button><button type="button">\end{table}</button><button type="button">\end{document}</button></div>
<ol class="stack"><li data-line="0"><p>The page starts. One thing is open.</p><div class="list"><span class="now">document</span></div></li>
<li data-line="1"><p><code>table</code> opens inside <code>document</code>. It holds the title and the number.</p><div class="list"><span>document</span><span class="now">table</span></div></li>
<li data-line="2"><p><code>tabular</code> opens inside <code>table</code>. It holds the cells.</p><div class="list"><span>document</span><span>table</span><span class="now">tabular</span></div></li>
<li data-line="3"><p><code>tabular</code> was opened last, so it closes first.</p><div class="list"><span>document</span><span class="now">table</span></div></li>
<li data-line="4"><p>Now <code>table</code> can close.</p><div class="list"><span class="now">document</span></div></li>
<li data-line="5"><p>The page ends. Nothing is open.</p></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Read the next line</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

## Why it works

Think of boxes. You can put a small box into a large one. You must close the small one before you can close the large one. LaTeX calls each box an **environment**. Its name is the word in braces after `\begin`.

> **Rule 3. What you open, you close.** The last one opened closes first. This holds for `\begin` and `\end`, and for `{` and `}`.

The spaces at the start of a line do not change the page. They are there for you: they show which box a line is in.

## Why does a table have two boxes?

| Box | What it looks after |
| --- | --- |
| `table` (outer) | The title, the number and the place on the page |
| `tabular` (inner) | The cells |

A figure works the same way: `figure` is the outer box, and the picture sits inside.

## Two habits that prevent most mistakes

1. **Write `\begin` and `\end` together**, then fill in the middle. The same goes for `{` and `}`.
2. **Indent what is inside** by two spaces. A missing `\end` is then easy to see.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `\begin{itemize} on input line 3 ended by \end{document}.` | `\end{itemize}` is missing | Add it where the list ends |
| `\begin{center} on input line 3 ended by \end{centre}.` | The two names differ | Write the same name twice |
| `\begin{document} ended by \end{center}.` | There is an `\end` without a `\begin` | Delete it, or add the `\begin` |
| `Environment itemise undefined.` | The name is misspelled | `itemize` |
| `Environment align undefined.` | A package is missing | Add `\usepackage{amsmath}` |
| `Too many }'s.` | There is one `}` too many | Delete it |
| `Runaway argument?` and no PDF | A `}` is missing | Search for the text shown just below the message |
| Ten or more errors near a table | `\end{table}` comes before `\end{tabular}`, or one is missing | Close `tabular` first |

One missing `\end` can cause a dozen messages. Fix that one, compile again, and the rest usually disappear.

## Practice (optional)

**1. Read.** Nothing is indented here. Which boxes are open at the line `Income`?

```latex
\documentclass{article}
\begin{document}
\begin{enumerate}
\item Outcomes
\begin{itemize}
\item Income
\item Health
\end{itemize}
\item Controls
\end{enumerate}
\end{document}
```

<details>
<summary>Solution 1</summary>

Three: `document`, `enumerate` and `itemize`. It is a list inside a numbered list.

</details>

**2. Fix.** This small file gives a dozen errors. One change repairs it.

```latex
\documentclass{article}
\begin{document}
\begin{center}
\begin{tabular}{lc}
  Japan & 82.6 \\
\end{center}
\end{tabular}
\end{document}
```

<details>
<summary>Solution 2</summary>

Swap the two `\end` lines. `tabular` was opened last, so `\end{tabular}` comes first.

</details>

**3. Write.** Write a numbered list of two steps, *Collect the data* and *Clean the data*.

<details>
<summary>Solution 3</summary>

```latex
\begin{enumerate}
  \item Collect the data
  \item Clean the data
\end{enumerate}
```

</details>

## Related pages

- Any other error: [1.4 How do I find the cause of an error?](lesson-1.4-find-an-error.md)
- More about lists: [1.7 How do I write lists, quotations and code?](lesson-1.7-lists-quotes-code.md)
- More about tables: [1.10 How do I make a table?](lesson-1.10-make-a-table.md)
