---
title: "Part 9. Figures and Graphics"
---

[Learn](index.md) / Handbook

# Part 9. Figures and Graphics

*Including images, captions, subfigures, and float placement.*

This page follows Part 9 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=72). Source code is shown here; the PDF shows what it compiles to.

## 95. Your First Figure {#your-first-figure}

[PDF page 72](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=72)

Load `graphicx` in the preamble. Then:

**What you type**

~~~latex
\begin{figure}[htbp]
\centering
\includegraphics[width=0.8\textwidth]{figures/main_result.pdf}
\caption{Main Result}
\label{fig:main}
\end{figure}
~~~

Because this handbook must compile without external files, the compiled example below uses a placeholder:

**What appears in the PDF** · [page 72](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=72)

> *Compiled output: see [page 72 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=72).*

## 96. Choosing Figure File Types {#choosing-figure-file-types}

[PDF page 73](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=73)

- **PDF**: excellent for vector plots exported from statistical software.
- **PNG**: good for screenshots and raster graphics.
- **JPG**: best for photographs, not usually statistical plots.

For line graphs and coefficient plots, vector PDF usually stays sharp when zoomed.

## 97. Sizing and Cropping Figures {#sizing-and-cropping-figures}

[PDF page 73](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=73)

**What you type**

~~~latex
\includegraphics[width=0.75\textwidth]{figure.pdf}
~~~

**What appears in the PDF** · [page 73](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=73)

> *Compiled output: see [page 73 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=73).*

Common alternatives:

~~~latex
\includegraphics[width=\textwidth]{figure.pdf}
\includegraphics[height=7cm]{figure.pdf}
\includegraphics[trim=10 10 10 10,clip,width=0.8\textwidth]{figure.pdf}
~~~

The four trim numbers mean left, bottom, right, top (in TeX points unless units are supplied).

## 98. Figure File Not Found {#figure-file-not-found}

[PDF page 73](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=73)

If LaTeX says it cannot find the image, check:

1. exact filename;
2. exact extension;
3. whether the file is in the expected folder;
4. capitalization (important on some systems);
5. whether the filename contains awkward characters.

A safe project layout is:

~~~latex
project/
  main.tex
  figures/
    fig1.pdf
    fig2.pdf
  tables/
  references.bib
~~~

## 99. Keeping Floats from Crossing a Section {#keeping-floats-from-crossing-a-section}

[PDF page 74](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=74)

If you want pending floats placed before the next section, load `placeins` and use:

~~~latex
\FloatBarrier
~~~

Use it selectively rather than after every paragraph.

---

[← Part 8](part-08.md) · [All parts](index.md#handbook) · [Part 10 →](part-10.md)
