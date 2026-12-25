# 3.2 How do I make slides?

*Draft for review. Not published.*

**In short:** use the class `beamer`. Every slide is one pair of `\begin{frame}` and `\end{frame}`. Formulas, tables and pictures work as in a paper.

## Ready to use

The picture is [income-2007.pdf](files/income-2007.pdf). Put it in the same folder.

```latex
\documentclass[aspectratio=169]{beamer}
\usepackage{booktabs}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{footline}[frame number]

\title{Do People in Richer Countries Live Longer?}
\author{Your Name}
\institute{Your University}
\date{December 2026}

\begin{document}

\begin{frame}
  \titlepage
\end{frame}

\begin{frame}{The question}
  \begin{itemize}
    \item In 2007, life expectancy in Japan was 82.6 years.
    \item In nine countries, it was below 45.
    \pause
    \item How much of this goes together with income?
  \end{itemize}
\end{frame}

\begin{frame}{People live longer in richer countries}
  \centering
  \includegraphics[height=0.75\textheight]{income-2007.pdf}
\end{frame}

\begin{frame}{Common changes explain most of the link}
  \centering
  \begin{tabular}{lcc}
    \toprule
     & Simple comparison & With both effects \\
    \midrule
    Twice the income & 5.8 years & 1.0 years \\
    \bottomrule
  \end{tabular}

  \bigskip
  \small Both effects: country effects and year effects.
\end{frame}

\end{document}
```

**You should see:**

![Five pages: the title, the question in two versions, a scatter plot and a small table.](images/3.2.png)

There are four slides but five pages. `\pause` splits the second slide into two pages: the last point appears when you click.

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>What does the audience see?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">\begin{frame}{The question}</button><button type="button">  \item Japan: 82.6 years.</button><button type="button">  \pause</button><button type="button">  \item Is it income?</button><button type="button">\end{frame}</button></div>
<ol class="stack"><li data-line="0"><p>A new slide with its title.</p><div class="list"><span class="now">The question</span></div><div class="vars"><div class="hot"><small>pages so far</small><b>0</b></div></div></li>
<li data-line="1"><p>The first point.</p><div class="list"><span>The question</span><span class="now">Japan</span></div><div class="vars"><div class="hot"><small>pages so far</small><b>0</b></div></div></li>
<li data-line="2"><p>LaTeX finishes a page with everything so far. You talk about it, then you click.</p><div class="list"><span>The question</span><span class="now">Japan</span></div><div class="vars"><div class="hot"><small>pages so far</small><b>1</b></div></div></li>
<li data-line="3"><p>The next page starts with the same content and adds the second point.</p><div class="list"><span>The question</span><span>Japan</span><span class="now">Is it income?</span></div><div class="vars"><div class="hot"><small>pages so far</small><b>1</b></div></div></li>
<li data-line="4"><p>The slide is complete: one slide, two pages.</p><div class="list"><span>The question</span><span>Japan</span><span class="now">Is it income?</span></div><div class="vars"><div class="hot"><small>pages so far</small><b>2</b></div></div></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Read the next line</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

| Copy as it is | Change |
| --- | --- |
| `\documentclass[aspectratio=169]{beamer}` | `169` is for wide screens, `43` for old projectors |
| `\begin{frame}{ }` ... `\end{frame}` | The title, and what is on the slide |

## I want to ...

| I want to ... | Write |
| --- | --- |
| Show points one by one | `\pause` between them |
| Show something from the second click on | `\only<2->{...}`. With `\uncover<2->{...}`, it keeps its place |
| Show two things side by side | `columns`, see below |
| Show code | `\begin{frame}[fragile]{Title}`, then `verbatim` |
| Change the look | `\usetheme{Madrid}`, or another theme, in the preamble |
| Print slides without the clicks | `\documentclass[handout]{beamer}` |

```latex
\begin{frame}{Two columns}
  \begin{columns}
    \begin{column}{0.45\textwidth}
      Text on the left.
    \end{column}
    \begin{column}{0.5\textwidth}
      \includegraphics[width=\linewidth]{income-2007.pdf}
    \end{column}
  \end{columns}
\end{frame}
```

## Slides are not a short paper

- **One message for each slide.** Write it as the title: "Common changes explain most of the link", not "Results".
- **Don't paste the full regression table.** Nobody can read eight columns from the back of the room. Show the one or two numbers you talk about.
- **Keep the full table as a backup slide** for questions.

## Backup slides

Put them after `\appendix`. They don't count in the page number if you load one package:

```latex
\usepackage{appendixnumberbeamer}
```

```latex
\appendix

\begin{frame}{Backup: all three columns}
  ...
\end{frame}
```

To jump there and back, name the slide and add a button:

```latex
\begin{frame}[label=main]{Main result}
  \hyperlink{backup}{\beamergotobutton{All columns}}
\end{frame}
```

```latex
\begin{frame}[label=backup]{All columns}
  \hyperlink{main}{\beamerreturnbutton{Back}}
\end{frame}
```

## Why it works

> **Rule 3. What you open, you close.** Each slide is one box. If one `\end{frame}` is missing, LaTeX reads to the end of the file and finds no slide at all.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `File ended while scanning use of \beamer@collect@@body.` | An `\end{frame}` is missing. There is no line number | Look at the slide that you edited last |
| `File ended while scanning use of \@xverbatim.` | There is code on a normal slide | `\begin{frame}[fragile]{Title}` |

### No error, but the slide is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| The last lines are missing | There is too much on the slide. The log only says `Overfull \vbox` | Make two slides. Smaller letters don't help the audience |
| A table runs off the right side | It is too wide. The log says `Overfull \hbox` | Show fewer columns |
| Text on an empty slide without a title | It stands between two frames | Move it into a frame |
| The title slide is empty | `\title` and `\author` are missing | Add them to the preamble |

**Page through the whole PDF before your talk.** LaTeX does not stop when a slide is too full.

## Practice (optional)

**1. Read.** How many pages does this slide make?

```latex
\begin{frame}{Plan}
  Question \pause
  Data \pause
  Results
\end{frame}
```

<details>
<summary>Solution 1</summary>

Three. Each `\pause` adds one page.

</details>

**2. Fix.** This does not compile.

```latex
\documentclass{beamer}
\begin{document}
\begin{frame}{Code}
  \begin{verbatim}
regress life_exp log_gdp
  \end{verbatim}
\end{frame}
\end{document}
```

<details>
<summary>Solution 2</summary>

Code needs `[fragile]`: `\begin{frame}[fragile]{Code}`.

</details>

**3. Write.** Make one slide with the title "Income rose, and so did life expectancy" and two points. The second appears after a click.

<details>
<summary>Solution 3</summary>

```latex
\begin{frame}{Income rose, and so did life expectancy}
  \begin{itemize}
    \item Life expectancy: from 49.1 to 67.0 years
    \pause
    \item GDP per person: more than three times as high
  \end{itemize}
\end{frame}
```

</details>

## Related pages

- [1.11 How do I insert a figure?](lesson-1.11-insert-a-figure.md)
- [2.6 What if it does not fit?](lesson-2.6-too-wide.md)
- All options: [the beamer manual](https://ctan.org/pkg/beamer)
