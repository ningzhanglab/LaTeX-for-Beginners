---
title: Two figures side by side
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / [Intermediate](index.md#intermediate)

# Put two figures side by side

For readers who can already [insert one figure](../insert-a-figure.md). You need the `subcaption` package and two image files.

## The working example

Keep this layout:

```text
project/
  main.tex
  figures/panel-a.pdf
  figures/panel-b.pdf
```

```latex
--8<-- "examples/side-by-side/main.tex"
```

![Two bar charts in one row labelled (a) Group A and (b) Group B, with one Figure 1 caption below](../assets/examples/side-by-side.png){ .result }

[Download this example (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/side-by-side.zip) · Compile with `latexmk -pdf main.tex`.

You should see two panels in one row, labelled **(a) Group A** and **(b) Group B**, with **Figure 1** below them. The last line reads “See panel b of Figure 1.”

## Try it: change the panel width

Predict first: at which width does the second panel drop to a new row?

<div class="try" data-slider="../../assets/examples/side-by-side-" markdown="0">
<div class="try-controls" hidden>
<label>Width of each panel <output>0.48\textwidth</output>
<input type="range" min="0" max="6" step="1" value="3" data-steps="30,40,45,48,49,50,55"></label>
<label class="try-toggle"><input type="checkbox"> Add an empty line before <code>\hfill</code></label>
</div>
<p class="try-verdict" aria-live="polite">At 0.48 the two panels share one row.</p>
<img class="result" src="../../assets/examples/side-by-side-w48.png" alt="Compiled result: two panels in one row">
</div>

Each picture is the example above, compiled with that one change. `0.49` still fits; `0.50` plus `0.50` leaves no room for the space in the source.

## Stacked instead of side by side?

1. Look for an **empty line** before or after `\hfill`. An empty line starts a new paragraph, so the second panel moves down.
2. Check that the two widths add to less than `\textwidth`. `0.48 + 0.48` leaves room for space between them; `0.5 + 0.5` plus the space in your source may not fit.

## What the widths mean

`0.48\textwidth` is a share of the page's text width. Inside each panel, `\linewidth` means the width of **that panel**, so the image fills its panel.

`\subref{fig:b}` prints the panel letter. `\ref{fig:b}` prints the figure number and the letter together.

## Variations

- **Three in a row:** use `0.32\textwidth` for each, with `\hfill` between them.
- **A 2 × 2 grid:** end the first row with an empty line, then start the second row.
- **One shared caption, no panel captions:** two `\includegraphics` lines with `\hfill` between them inside one `figure` are enough; `subcaption` is not needed.

Do not load the older `subfigure` or `subfig` packages together with `subcaption`.

---

[Control where floats go →](float-placement.md)

[Handbook · Part 9, figures](part-09.md) · [Topics](../topics/index.md) · [Troubleshooting](troubleshooting.md)
