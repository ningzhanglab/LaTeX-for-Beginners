# 3.6 How do I draw causal graphs, timelines and game trees?

*Draft for review. Not published.*

**In short:** use the package `tikz`. First place the points and give each a name. Then draw arrows between the names.

## Ready to use: a causal graph

```latex
\documentclass{article}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning}

\begin{document}
\begin{figure}[htbp]
  \centering
  \begin{tikzpicture}[->, >=Stealth, thick]
    \node (school) {Schooling};
    \node (pay)    [right=3cm of school] {Pay};
    \node (family) [above right=1.5cm and 0.8cm of school]
                   {Family background};

    \draw (school) -- (pay);
    \draw (family) -- (school);
    \draw (family) -- (pay);
  \end{tikzpicture}
  \caption{Family background affects both schooling and pay}
  \label{fig:dag}
\end{figure}
\end{document}
```

**You should see:**

![Three words connected by arrows: from schooling to pay, and from family background to both.](images/3.6-graph.png)

| Copy as it is | Change |
| --- | --- |
| The two lines with `tikz` in the preamble | Nothing |
| `\node (name) {Text};` | The name is for you. The text is printed |
| `[right=3cm of school]` | The distance, and the point it starts from |
| `\draw (a) -- (b);` | The two names |

**One line, piece by piece:**

<div data-econ-kit>
<div class="work" data-walk><p class="lab">Select a piece to see what it does</p>
<div class="tokens"><button class="token" data-explain="Put something at one point. It has no box unless you ask for one with [draw].">\node </button><button class="token" data-explain="A name for you. It is not printed. The arrows use it.">(pay) </button><button class="token" data-explain="Where it stands: 3 cm to the right of the point named school. That point must come first.">[right=3cm of school] </button><button class="token" data-explain="The text that is printed.">{Pay}</button><button class="token" data-explain="The end of the instruction. Without it, LaTeX reads on into the next line.">;</button></div>
<p class="explain" aria-live="polite"></p></div>
</div>

**Every line ends with a semicolon.** Forgetting it is the most common mistake.

## A timeline

```latex
\documentclass{article}
\usepackage{tikz}
\usetikzlibrary{arrows.meta}

\begin{document}
\begin{figure}[htbp]
  \centering
  \begin{tikzpicture}[thick]
    \draw[-{Stealth}] (0,0) -- (10,0);
    \foreach \x/\year/\event in {
      1/2015/First survey,
      4.2/2017/Training starts,
      5.8/2018/Second survey,
      9/2020/Third survey}
    {
      \draw (\x,0.15) -- (\x,-0.15);
      \node[above] at (\x,0.2) {\year};
      \node[below, align=center, text width=1.5cm]
        at (\x,-0.2) {\event};
    }
  \end{tikzpicture}
  \caption{Timeline of the study}
\end{figure}
\end{document}
```

**You should see:**

![A horizontal arrow with four marks: 2015 First survey, 2017 Training starts, 2018 Second survey, 2020 Third survey.](images/3.6-timeline.png)

Here you place things with numbers: `(9,0)` is 9 cm to the right and 0 cm up. Each line in the list has three parts: **place / year / event**. The part below repeats for every line.

**Keep the distances honest.** Here, each year is 1.6 cm long. Two years are twice as long as one.

## A game tree

```latex
\documentclass{article}
\usepackage{tikz}

\begin{document}
\begin{figure}[htbp]
  \centering
  \begin{tikzpicture}[thick,
      level 1/.style={sibling distance=5cm, level distance=1.8cm},
      level 2/.style={sibling distance=2.8cm},
      dot/.style={circle, fill, inner sep=1.5pt}]
    \node[dot, label=above:{New firm}] {}
      child { node[label=below:{$(0,\ 4)$}] {}
        edge from parent node[above left] {Stay out} }
      child { node[dot, label=right:{Old firm}] {}
        child { node {$(-1,\ 0)$}
          edge from parent node[above left] {Fight} }
        child { node {$(2,\ 2)$}
          edge from parent node[above right] {Share} }
        edge from parent node[above right] {Enter} };
  \end{tikzpicture}
  \caption{A new firm decides whether to enter a market}
\end{figure}
\end{document}
```

**You should see:**

![A tree. The new firm stays out or enters. If it enters, the old firm fights or shares. The payoffs stand at the ends.](images/3.6-tree.png)

A `child` inside a `child` is the next move. The first number in each pair is the payoff of the new firm.

## Change the look

| You want | Write |
| --- | --- |
| A dashed line | `\draw[dashed]` |
| A curved line | `\draw (a) to[bend left] (b);` |
| Arrows at both ends | `\draw[<->]` |
| Words on an arrow | `\draw (a) -- node[above] {effect} (b);` |
| A box around the text | `\node[draw] (a) {Text};` |
| Everything smaller | `\begin{tikzpicture}[scale=0.8]`. Letters keep their size |

## When not to use it

TikZ is good for small, exact drawings that match the letters of your paper. For the rest:

| You need | Better |
| --- | --- |
| A plot of data | Stata, R or Python: [1.11](lesson-1.11-insert-a-figure.md) |
| A causal graph, drawn with the mouse | [DAGitty](https://www.dagitty.net/) |
| A chart with twenty boxes | Any drawing program. Save it as PDF and insert it |

If you have spent an hour moving an arrow, draw it by hand somewhere else. Readers will not notice.

## Why it works

> **Rule 7. Name it first, then use the name.** `(school)` is a name. The arrow finds the word, wherever it stands. Move the word, and the arrow follows.

Inside `tikzpicture`, other rules apply: each instruction ends with `;`, and there are no paragraphs.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Giving up on this path. Did you forget a semicolon?` | A `;` is missing, usually one line **above** | Add it |
| ``No shape named `c' is known.`` | No point has this name, or it comes later | Check the name. Put all `\node` lines before the `\draw` lines |
| ``Unknown function `of' (in 'of a').`` | The library `positioning` is missing | `\usetikzlibrary{positioning}` |
| ``Unknown arrow tip kind 'Stealth'.`` | The library `arrows.meta` is missing | `\usetikzlibrary{arrows.meta}` |
| `A node must have a (possibly empty) label text.` | The braces are missing | `\node (a) {A};` |
| `I do not know the key '/tikz/dased'` | A word in square brackets is misspelled | `dashed` |
| `Environment tikzpicture undefined.` | The package is missing | `\usepackage{tikz}` |

### No error, but the picture is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Words lie on top of each other | `right of=a` measures from middle to middle | `right=of a`, with the library `positioning` |
| An arrow runs through a word | The straight way is blocked | `to[bend left]`, or move the word |
| It is too wide for the page | The distances are too long | Use shorter distances, or `scale` |

## Practice (optional)

**1. Read.** Which way does the arrow point, and what stands on it?

```latex
\draw[->] (tax) -- node[above] {lowers} (demand);
```

<details>
<summary>Solution 1</summary>

From *tax* to *demand*. The word "lowers" stands above the arrow.

</details>

**2. Fix.** There are two mistakes.

```latex
\documentclass{article}
\usepackage{tikz}
\begin{document}
\begin{tikzpicture}
  \node (a) at (0,0) {Income}
  \node (b) at (4,0) {Health};
  \draw[->] (a) -- (c);
\end{tikzpicture}
\end{document}
```

<details>
<summary>Solution 2</summary>

- A semicolon is missing after `{Income}`.
- There is no point `c`. The arrow should go to `(b)`.

</details>

**3. Write.** Add the instrument *Distance to college* to the causal graph, on the left. It affects only schooling.

<details>
<summary>Solution 3</summary>

```latex
\node (distance) [left=1.5cm of school] {Distance to college};
\draw (distance) -- (school);
```

</details>

## Related pages

- [1.11 How do I insert a figure?](lesson-1.11-insert-a-figure.md)
- [2.2 How do I arrange several figures?](lesson-2.2-arrange-figures.md)
- More examples: [TikZ.net](https://tikz.net/) · [Overleaf's introduction](https://www.overleaf.com/learn/latex/TikZ_package)
