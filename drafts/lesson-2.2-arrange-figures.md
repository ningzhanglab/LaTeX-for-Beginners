# 2.2 How do I arrange several figures?

*Draft for review. Not published.*

**In short:** put each picture in its own `subfigure`, all inside one `figure`. Two pictures that are each a little less than half as wide as the text fit side by side.

## Ready to use

Download [income-1952.pdf](files/income-1952.pdf) and [income-2007.pdf](files/income-2007.pdf) and put them next to your `.tex` file.

```latex
\documentclass{article}
\usepackage{graphicx}
\usepackage{subcaption}
\begin{document}
Figure~\ref{fig:years} compares two years.
Figure~\ref{fig:y2007} shows the later one.

\begin{figure}[htbp]
  \centering
  \begin{subfigure}{0.48\linewidth}
    \includegraphics[width=\linewidth]{income-1952.pdf}
    \caption{1952}
    \label{fig:y1952}
  \end{subfigure}
  \hfill
  \begin{subfigure}{0.48\linewidth}
    \includegraphics[width=\linewidth]{income-2007.pdf}
    \caption{2007}
    \label{fig:y2007}
  \end{subfigure}
  \caption{Income and life expectancy in 142 countries}
  \label{fig:years}

  \medskip
  \small Note: Each dot is one country. GDP per person is
  on a log scale. Source: Gapminder.
\end{figure}
\end{document}
```

**You should see:**

![Figure 1 with two scatter plots side by side: (a) 1952 and (b) 2007, one title and one note.](images/2.2.png)

| Copy as it is | Change |
| --- | --- |
| `subfigure` inside `figure`, `\hfill` between the two | The file names and the captions |
| `width=\linewidth` inside `subfigure` | `0.48`, if you want other widths. Together they must stay below 1 |

<div data-econ-kit>
<div class="play" data-slide>
<div class="hd"><p class="kind">Move one number</p><b>How wide can two pictures be?</b></div>
<div class="bd"><div class="needjs"><div class="read"><span>Each picture</span><b></b><span class="r">Together</span><b></b></div><input type="range" min="0" max="30" value="5" aria-label="Width of each picture"><div class="chart"></div><div class="tell"><span class="ghost" aria-hidden="true"></span><span></span></div><p class="goal" aria-live="polite"><b>Your goal:</b> make the pictures as large as possible, but keep them side by side.</p></div><p class="nojs">The two pictures together are twice as wide as one. From 50% each, they no longer fit side by side.</p><script type="application/json">{"x": [30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60], "top": 140, "xt": [30, 40, 50, 60], "yt": [0, 50, 100], "xlabel": "Width of each picture, in % of the text", "ylabel": "% of the text width", "alt": "The two pictures together are twice as wide as one. From 50% each, they no longer fit side by side.", "goal": {"at": 18, "near": 1, "text": "make the pictures as large as possible, but keep them side by side.", "done": "0.48 is the usual choice. It leaves a small gap between the pictures."}, "lines": [{"name": "Both pictures", "y": [60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120], "color": "#15202b", "dot": true, "at": [31, 50]}, {"name": "Text width", "y": [100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100], "color": "#17558f", "dot": false, "at": [30.5, 106]}], "a": ["0.30", "0.31", "0.32", "0.33", "0.34", "0.35", "0.36", "0.37", "0.38", "0.39", "0.40", "0.41", "0.42", "0.43", "0.44", "0.45", "0.46", "0.47", "0.48", "0.49", "0.50", "0.51", "0.52", "0.53", "0.54", "0.55", "0.56", "0.57", "0.58", "0.59", "0.60"], "b": ["60%", "62%", "64%", "66%", "68%", "70%", "72%", "74%", "76%", "78%", "80%", "82%", "84%", "86%", "88%", "90%", "92%", "94%", "96%", "98%", "100%", "102%", "104%", "106%", "108%", "110%", "112%", "114%", "116%", "118%", "120%"], "say": ["Together 60%. They fit side by side.", "Together 62%. They fit side by side.", "Together 64%. They fit side by side.", "Together 66%. They fit side by side.", "Together 68%. They fit side by side.", "Together 70%. They fit side by side.", "Together 72%. They fit side by side.", "Together 74%. They fit side by side.", "Together 76%. They fit side by side.", "Together 78%. They fit side by side.", "Together 80%. They fit side by side.", "Together 82%. They fit side by side.", "Together 84%. They fit side by side.", "Together 86%. They fit side by side.", "Together 88%. They fit side by side.", "Together 90%. They fit side by side.", "Together 92%. They fit side by side.", "Together 94%. They fit side by side.", "Together 96%. They fit side by side.", "Together 98%. They fit side by side.", "Together 100%. The gap between them has no room, so the second picture moves below.", "Together 102%. Too wide, so the second picture moves below.", "Together 104%. Too wide, so the second picture moves below.", "Together 106%. Too wide, so the second picture moves below.", "Together 108%. Too wide, so the second picture moves below.", "Together 110%. Too wide, so the second picture moves below.", "Together 112%. Too wide, so the second picture moves below.", "Together 114%. Too wide, so the second picture moves below.", "Together 116%. Too wide, so the second picture moves below.", "Together 118%. Too wide, so the second picture moves below.", "Together 120%. Too wide, so the second picture moves below."]}</script></div>
</div>
</div>

`\linewidth` means "the width available here". Inside a `subfigure`, that is the small width.

## Four pictures, two by two

Use the same boxes. An **empty line** after the second one starts a new row:

```latex
\documentclass{article}
\usepackage{graphicx}
\usepackage{subcaption}
\begin{document}
\begin{figure}[htbp]
  \centering
  \begin{subfigure}{0.48\linewidth}
    \includegraphics[width=\linewidth]{income-1952.pdf}
    \caption{1952}
  \end{subfigure}
  \hfill
  \begin{subfigure}{0.48\linewidth}
    \includegraphics[width=\linewidth]{income-1972.pdf}
    \caption{1972}
  \end{subfigure}

  \medskip
  \begin{subfigure}{0.48\linewidth}
    \includegraphics[width=\linewidth]{income-1992.pdf}
    \caption{1992}
  \end{subfigure}
  \hfill
  \begin{subfigure}{0.48\linewidth}
    \includegraphics[width=\linewidth]{income-2007.pdf}
    \caption{2007}
  \end{subfigure}
  \caption{Income and life expectancy, 1952 to 2007}
  \label{fig:four}
\end{figure}
\end{document}
```

You also need [income-1972.pdf](files/income-1972.pdf) and [income-1992.pdf](files/income-1992.pdf).

**Make the pictures comparable.** Use the same axes, the same size and the same letters in all of them. You set this in Stata, R or Python, not in LaTeX.

## Two figures you will often need

Draw both in your statistics software, save them as PDF, and insert them like any other picture.

### A coefficient plot

![A coefficient plot. The estimates are 8.4 without fixed effects, 9.8 with country effects and 1.4 with country and year effects. Each has a horizontal line for the confidence interval, and there is a vertical line at zero.](images/2.2-coefficients.png)

The dots are estimates and the lines are 95% confidence intervals. The vertical line marks zero.

### An event study

![An event study with made-up numbers. The effects are near zero before the reform and rise to about two points after it.](images/2.2-event-study.png)

These numbers are **made up**. The dashed line marks the reform. Year −1 is the comparison year, so it is exactly zero and has no interval.

**What the note must say:**

- what the dots and the lines are, for example 95% confidence intervals;
- which year or group is the comparison;
- which standard errors you use;
- the sample and the source.

## Where do the figures go?

| You want | Write |
| --- | --- |
| Let LaTeX decide (best while you write) | `\begin{figure}[htbp]` |
| Print all waiting figures before the next section | `\FloatBarrier`, with `\usepackage{placeins}` |
| Print them all and start a new page | `\clearpage` |
| Exactly here, even if that leaves a gap | `\begin{figure}[H]`, with `\usepackage{float}` |

Think about places at the very end. Every new sentence can move a figure.

## Why it works

> **Rule 3. What you open, you close.** Boxes go inside boxes: two `subfigure` in one `figure`.

LaTeX treats each `subfigure` like one very large letter. Two letters stay on one line if they fit. An empty line starts a new paragraph, so the next picture goes below.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Environment subfigure undefined.` | The package is missing | `\usepackage{subcaption}` |
| `Missing number, treated as zero.` at `\begin{subfigure}` | The width is missing | `\begin{subfigure}{0.48\linewidth}` |
| ``File `....pdf' not found`` | Name, folder or capital letters differ | Copy the exact name |
| `Undefined control sequence.` at `\FloatBarrier` | The package is missing | `\usepackage{placeins}` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| The pictures stand below each other | There is an empty line between them, or together they are too wide | Delete the empty line. Use `0.48` for each |
| The letters have different sizes | The pictures were saved in different sizes and then scaled | Save them all in the same size, close to the printed one |
| All figures come at the end | One large figure cannot find a place, and the others wait behind it | Make it smaller, or add `\FloatBarrier` or `\clearpage` |
| "Figure 1" instead of "Figure 1a" | You used the name of the whole figure | Use the name inside the `subfigure` |

## Practice (optional)

**1. Read.** What will you see?

```latex
\documentclass{article}
\usepackage{graphicx}
\usepackage{subcaption}
\begin{document}
\begin{figure}[htbp]
  \begin{subfigure}{0.6\linewidth}
    \includegraphics[width=\linewidth]{income-1952.pdf}
    \caption{1952}
  \end{subfigure}
  \begin{subfigure}{0.6\linewidth}
    \includegraphics[width=\linewidth]{income-2007.pdf}
    \caption{2007}
  \end{subfigure}
\end{figure}
\end{document}
```

<details>
<summary>Solution 1</summary>

The two pictures stand below each other. Together they need 120% of the width. There is no error.

</details>

**2. Fix.** Put them side by side.

<details>
<summary>Solution 2</summary>

Write `0.48` instead of `0.6`, twice. Add `\hfill` between them.

</details>

**3. Write.** Put two charts of your own side by side, with one note for both.

<details>
<summary>What to check</summary>

Can you read the smallest letters on paper? Are the axes the same? Does the note explain every line and dot?

</details>

## Related pages

- One picture: [1.11 How do I insert a figure?](lesson-1.11-insert-a-figure.md)
- Figure numbers in the text: [1.12 How do I make numbers update themselves?](lesson-1.12-numbers.md)
