# 1.11 How do I insert a figure?

*Draft for review. Not published.*

**In short:** put the picture next to your `.tex` file, load `graphicx`, and use `\includegraphics`.

## Ready to use

To try this example, download [income-life.pdf](files/income-life.pdf) and put it in the same folder as your `.tex` file.

```latex
\documentclass{article}
\usepackage{graphicx}
\begin{document}
Figure~\ref{fig:income} compares countries in 2007.

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.8\linewidth]{income-life.pdf}
  \caption{Income and life expectancy in 142 countries, 2007}
  \label{fig:income}

  \medskip
  \small Note: Each dot is one country. Source: Gapminder.
\end{figure}
\end{document}
```

**You should see:**

![Figure 1: a scatter plot. Countries with a higher GDP per person tend to have a higher life expectancy.](images/1.11.png)

| Copy as it is | Change |
| --- | --- |
| `\begin{figure}` ... `\end{figure}`, `\centering` | The file name |
| `width=` | How wide: `0.8\linewidth` is 80% of the text width |
| `\caption{ }`, `\label{ }` | The title, and a name of your own |

## Look up what you need

| You want | Write |
| --- | --- |
| Full width | `width=\linewidth` |
| A fixed width | `width=8cm` |
| A picture in a subfolder | `{figures/income-life.pdf}` |

**Which file type?** Use **PDF** for charts: it stays sharp at any size. Use **PNG** or **JPG** for photos and screenshots. `pdflatex` cannot read SVG or TIFF files, so export the chart again as PDF.

**What belongs in the note?** Who is in the data, which years, which units, and the source. A reader should understand the figure without the text.

## Why does the figure move?

**Guess first.** You add a paragraph, and your figure moves to the next page.

<div data-econ-kit>
<fieldset class="quiz"><legend>What do you do?</legend>
<div><label><input type="radio" name="move"> Force it to stay with <code>[H]</code></label><p><b>Not quite.</b> It stays, but it may leave half a page empty. The next paragraph you write changes everything again.</p></div>
<div><label><input type="radio" name="move"> Write "Figure 1 shows" and go on</label><p class="ok"><b>Yes.</b> The number is right wherever the figure stands. Look at the places at the very end.</p></div>
<div><label><input type="radio" name="move"> Add empty lines until it fits</label><p><b>Not quite.</b> LaTeX treats many empty lines like one, so nothing changes.</p></div></fieldset>
</div>

A figure cannot be split across two pages. If it does not fit, LaTeX fills the space with text and puts the figure at the next good place. `[htbp]` lists the places it may try: here, top of a page, bottom of a page, or a page of its own.

This is normal in printed papers. So write "Figure 1 shows", not "the figure below shows". Wait until the text is finished before you worry about the place, because every new sentence can move it.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| ``File `income-life.pdf' not found`` | The name, the folder or the capital letters differ | Copy the exact file name. Check the folder |
| `Undefined control sequence.` at `\includegraphics` | `graphicx` is missing | Add `\usepackage{graphicx}` |
| `Unknown graphics extension: .svg.` | LaTeX cannot read this file type | Export the picture as PDF |
| `Illegal unit of measure (pt inserted).` | `width=8` has no unit | `width=8cm` |
| `8cm undefined.` | `width=` is missing | `[width=8cm]` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| The figure runs into the margin | It is wider than the text | `width=\linewidth` or less |
| The figure is on the next page | It did not fit | Usually nothing to fix. Refer to it by number |
| The letters in the figure are tiny | A large picture was made small | Export the chart at about its final size |
| It works for you, but not for your coauthor | The path starts with `/Users/` or `C:\`, which exists only on your computer | Keep the pictures in the project folder |

## Practice (optional)

**1. Read.** How wide is this picture, and in which folder is the file?

```latex
\includegraphics[width=0.5\linewidth]{figures/wages.png}
```

<details>
<summary>Solution 1</summary>

Half as wide as the text. The file is in the folder `figures`, next to the `.tex` file.

</details>

**2. Fix.** There are two mistakes. Each gives an error.

```latex
\documentclass{article}
\begin{document}
\includegraphics[width=8]{income-life.pdf}
\end{document}
```

<details>
<summary>Solution 2</summary>

`\usepackage{graphicx}` is missing in the preamble, and `8` needs a unit: `width=8cm`. You see the second error only after you fix the first.

</details>

**3. Write.** Insert a chart of your own. Add a title and a note with the sample, the years, the units and the source.

<details>
<summary>What to check</summary>

Give the page to someone who has not read your text. Can they say what each axis shows and who is in the data?

</details>

## Related pages

- "Figure 1" shows `??`: [1.12 How do I make numbers update themselves?](lesson-1.12-numbers.md)
- Two or four pictures side by side: [2.2 How do I arrange several figures?](lesson-2.2-arrange-figures.md)
- Draw arrows and boxes in LaTeX: [3.6 How do I draw causal graphs, timelines and game trees?](lesson-3.6-draw-diagrams.md)
