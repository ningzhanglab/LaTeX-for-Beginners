---
title: Put a figure in your paper
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Learn](learn/index.md) / Beginner 6 of 9

# Put a figure in your paper

You will change the caption of a figure that already compiles, then learn how to add your own image. [See how a source file becomes a PDF](first-document.md) if compiling is new to you.

## Start with a working figure

[Open the paper PDF](../03_LaTeX_Templates/LaTeX_Template_03_Paper.pdf) and find **Figure 1**. The horizontal axis says Period. The vertical axis says Estimate.

![Example plot of estimates rising across periods. This is the original template figure.](assets/course/estimate.png)

To follow along, unpack the [complete Paper ZIP](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/paper.zip) into a new folder. Keep main.tex, references.bib and the figures folder together. Compile main.tex unchanged first.

Find `figures/example_figure.pdf` in Results. Change only `\caption{Main Result}` to `\caption{Estimates by period}`. Compile again and look for the same graph with a new caption.

## Add your own image

Put the image file in the `figures` folder of your project, load `graphicx` in the preamble, then write:

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.75\linewidth]{figures/your-graph.pdf}
  \caption{What the graph shows, for which sample and year}
  \label{fig:your-graph}
\end{figure}
```

PDF suits charts exported from statistical software. PNG and JPG also work with pdfLaTeX. The path starts at the folder that holds `main.tex`. Refer to the figure with `Figure~\ref{fig:your-graph}`. To place two images in one row, see [Two figures side by side](learn/side-by-side-figures.md).

You can stop here. The rest of this page is an optional example that reuses a chart made in the Python course.

## When you have the country graph and its notes

[Read the Python export lesson](https://ningzhanglab.github.io/Python-for-Beginners/lessons/03-viz/04-saving-figures.html) or save the [chart PDF](https://ningzhanglab.github.io/Python-for-Beginners/downloads/outputs/income-life-2007.pdf) and [matching notes](https://ningzhanglab.github.io/Python-for-Beginners/downloads/outputs/income-life-2007-notes.txt) together. For redistribution, check the figure permissions separately from the underlying data.

Open `income-life-2007.pdf` and `income-life-2007-notes.txt`. Check that they describe the same 2007 sample of 142 countries. If only the graph arrived, retrieve its matching notes from the Python export. Leave the source and units unverified until you have them.

1. Add the PDF to the **figures** folder in your project copy. Keep the old graph.
2. In Results, find the existing figure environment. Replace the image and caption lines and retain one label after the caption. The three lines should look like this.

~~~latex
\includegraphics[width=0.75\linewidth]{figures/income-life-2007.pdf}
\caption{GDP per person and life expectancy in 142 countries, 2007}
\label{fig:main}
~~~

The first line gives the width and the path from the project folder. The second supplies the printed caption. The label lets LaTeX keep track of the figure number. Put `\cref{fig:main}` in a sentence outside the figure to refer to it.

## Check the notes separately

Replace the placeholder below the caption with the verified source from the notes and a description of the axes. The text file is for you to read. It does not change the PDF automatically.

> Each point represents one country, weighted equally. The horizontal axis shows GDP per person in inflation-adjusted dollars on a logarithmic scale. The vertical axis shows life expectancy at birth in years.

Check the alternative description separately against the graph. For the country example, describe the upward association, the axes and the sample in words. Include that explanation in the surrounding text if readers cannot see the image. A caption alone does not provide tagged PDF accessibility.

**Expected result.** Reopen the paper. Confirm the country graph, 2007 caption, source, units and main text agree. The template’s fictional table and bibliography do not document this study. Remove or replace unrelated placeholders in a real paper.

**File not found?** Compare the folder, capitalization and extension, including a possible doubled .pdf. A figure moving to the next page is normal. If the year is wrong or you cannot verify the file, restore the original image, caption and notes together from the ZIP.

Keep the project and PDF. [Check the conclusion before sharing](review-your-paper.md).

<fieldset class="quiz" markdown="0">
<legend>Quick check</legend>
<p>Your file is in <code>figures/plot.pdf</code> beside <code>main.tex</code>. Which path is right?</p>
<label class="no"><input type="radio" name="quiz5"><span><code>plot.pdf</code></span><small>✗ No. LaTeX would look beside main.tex.</small></label>
<label class="ok"><input type="radio" name="quiz5"><span><code>figures/plot.pdf</code></span><small>✓ Yes. The path starts at the folder that holds main.tex.</small></label>
<label class="no"><input type="radio" name="quiz5"><span>The full path on your computer</span><small>✗ It works only on your machine and breaks when you share the project.</small></label>
</fieldset>

---

[Number and refer →](learn/cross-references.md)

Previous · [Read a research table](read-a-table.md)

[Go Deeper · Figures and references](go-deeper.md#tables) · [Troubleshooting](learn/troubleshooting.md)
