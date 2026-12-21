---
title: "Part 15. Quick Reference for Daily Use"
---

[Learn](index.md) / Handbook

# Part 15. Quick Reference for Daily Use

*Fast lookup tables, a ten-point pre-submission check, and a first-week plan.*

This page follows Part 15 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=106). Source code is shown here; the PDF shows what it compiles to.

## 166. The Commands to Learn First {#the-commands-to-learn-first}

[PDF page 106](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=106)

| Command | What it does | Example result |
|---|---|---|
| `\section{...}` | section heading | numbered heading |
| `\textbf{...}` | bold text | **bold** |
| `$...$` | inline math | \(x_i\) |
| `\[...\]` | display math | centered equation |
| `_` | subscript | \(x_i\) |
| `\^` | superscript | \(x^2\) |
| `\frac{a}{b}` | fraction | \(\frac{a}{b}\) |
| `\sum` | summation | \(\sum_i x_i\) |
| `\begin{align*}` | aligned derivation | aligned lines |
| `\text{...}` | words inside math | \(x=1\ \text{if treated}\) |
| `\begin{table}` | table float | numbered table |
| `\begin{tabular}` | rows/columns | table body |
| `\includegraphics` | image import | figure |
| `\caption` | table/figure title | caption |
| `\label` | target for reference | internal label |
| `\ref` | table/figure/section reference | number |
| `\eqref` | equation reference | (number) |
| `\footnote` | footnote | footnote marker |
| `\citet` | textual citation | Author (year) |
| `\citep` | parenthetical citation | (Author, year) |
| `\multicolumn` | grouped table heading | spans columns |
| `\input` | import another .tex file | inserts file contents |
| `\appendix` | begin appendix | lettered appendix sections |
| `\newcommand` | reusable notation/text | custom command |

## 167. Spacing, Alignment, and Tiny Commands - Fast Lookup {#spacing-alignment-and-tiny-commands-fast-lookup}

[PDF page 106](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=106)

These are the small commands you will use constantly while writing. For most of them, you do not need to memorize the exact spacing size; remember the rough order and copy the command when needed.

### Math spacing ladder

| Command | What it does | Compiled example |
|---|---|---|
| `\,` | tiny positive math space | \(a\,b\) |
| `\:` | small/medium math space | \(a\:b\) |
| `\;` | medium-large math space | \(a\;b\) |
| `\!` | small *negative* math space | \(a\!b\) |
| `\quad` | large fixed space (about 1 em) | \(a\quad b\) |
| `\qquad` | extra-large fixed space (about 2 em) | \(a\qquad b\) |

A useful visual order is

$$
a\!b
\quad < \quad
a\,b
\quad < \quad
a\:b
\quad < \quad
a\;b
\quad < \quad
a\quad b
\quad < \quad
a\qquad b.
$$

A common quantitative-paper pattern is to separate an equation from an index or condition:

~~~latex
Y_i = \alpha + \beta X_i + \varepsilon_i,
\qquad i=1,\ldots,n.
~~~

which compiles as

$$
Y_i = \alpha + \beta X_i + \varepsilon_i,
\qquad i=1,\ldots,n.
$$

!!! tip "Beginner tip"
    Use `\quad` or `\qquad` for visual separation, not to fake equation alignment. If several equations should line up at their equals signs, use `align` with `&`.

### Alignment and layout shortcuts

| Command | Use | Typical pattern |
|---|---|---|
| `&` | alignment point in `align` or column separator in tables | `Y_i &= a+bX_i` |
| `\\` | end a row/line in `align`, `tabular`, etc. | `... \\` |
| `\notag` | suppress one equation number in `align` | `... \notag` |
| `~` | nonbreaking space | `Table\string~\ref{tab:main}` |
| `\hfill` | flexible horizontal space; pushes material apart | `Left \hfill Right` |
| `\hspace{...}` | exact horizontal space | `\hspace{1em}` |
| `\smallskip` | small vertical gap | between nearby blocks |
| `\medskip` | medium vertical gap | between nearby blocks |
| `\bigskip` | larger vertical gap | between nearby blocks |
| `\vspace{...}` | exact vertical space | `\vspace{0.5em}` |
| `\noindent` | suppress paragraph indentation once | `\noindent Text...` |
| `\centering` | center material inside a figure/table/group | before `\includegraphics` |
| `\phantom{...}` | reserve invisible width/height | manual alignment trick |

For aligned equations, remember this pattern:

~~~latex
\begin{align}
Y_i &= \alpha + \beta X_i + \varepsilon_i, \\
E[\varepsilon_i\mid X_i] &= 0. \notag
\end{align}
~~~

The `&` marks the alignment point; placing it immediately before `=` lines up the equals signs.

### Tiny math-writing helpers worth remembering

> *Compiled output: see [page 106 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=106).*

### Show a command literally in your PDF

If you want the PDF to display a command rather than execute it, use inline verbatim:

~~~latex
Use \verb|\qquad| for a large horizontal space.
~~~

This prints the command `\qquad` literally. With the `listings` package, `\lstinline|...|` is another convenient option.

### Fast “I need to...” lookup

| I need to... | Try this first |
|---|---|
| add a tiny math space | `\,` |
| add a medium math space | `\;` |
| add a large math space | `\quad` |
| add an even larger math space | `\qquad` |
| slightly tighten math spacing | `\!` |
| keep “Table 3” on one line | `Table\string~\ref{...}` |
| push one item to the far right | `\hfill` |
| line up several equals signs | `align` + `&=` |
| remove one equation number | `\notag` |
| put ordinary words in math | `\text{...}` |
| make parentheses scale to a fraction | `\left( ... \right)` |
| add a small vertical gap | `\smallskip` |
| remove one paragraph indent | `\noindent` |
| show `\qquad` literally | `\verb\|\qquad\|` |

## 168. Reserved Characters - Fast Lookup {#reserved-characters-fast-lookup}

[PDF page 108](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=108)

| Want | &#37; | &#36; | &#38; | &#95; | &#35; | &#123; | &#125; | ~ | &#92; |
|---|---|---|---|---|---|---|---|---|---|
| Type | `\%` | `\$` | `\&` | `\_` | `\#` | `\{` | `\}` | `\textasciitilde` | `\textbackslash` |

## 169. Before You Submit: Ten Checks {#before-you-submit-ten-checks}

[PDF page 108](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=108)

1. Compile from a clean state and check for real errors.
2. Search the PDF for **??** and unresolved citations.
3. Check that every figure/table is mentioned in the text.
4. Check that every figure/table has a useful caption.
5. Check table notes for sample, standard errors, units, and abbreviations where relevant.
6. Make sure equation symbols are defined near first use.
7. Inspect wide equations and tables for margin overflow.
8. Remove TODO notes and draft comments that should not be public.
9. Verify the bibliography style and all cited references.
10. Open the final PDF separately and visually inspect several pages, especially tables and figures.

## 170. A First-Week Learning Plan {#a-first-week-learning-plan}

[PDF page 108](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=108)

1. **Day 1:** compile the minimal document; learn text, sections, and paragraphs.
2. **Day 2:** learn inline/display math, subscripts, superscripts, fractions, and Greek letters.
3. **Day 3:** learn `equation`, `align`, labels, and references.
4. **Day 4:** create one clean table and insert one figure.
5. **Day 5:** create a `references.bib` file and practice `\citet`/`\citep`.
6. **Day 6:** split a small paper into files with `\input`.
7. **Day 7:** intentionally create and fix several errors from the debugging section.

## 171. Final Advice {#final-advice}

[PDF page 109](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=109)

For an academic writer, the goal is not to become a LaTeX programmer. The useful skill is to become fast at turning research content into a clean, reproducible document.

A reliable workflow is:

1. start from a working template;
2. make one change at a time;
3. compile frequently;
4. reuse labels, tables, figures, and commands consistently;
5. let LaTeX handle numbering and layout whenever possible;
6. debug systematically instead of randomly changing syntax;
7. keep a short cheat sheet open while writing.

Most day-to-day academic writing uses a surprisingly small subset of LaTeX. For research writing, the recurring tasks are especially predictable: clean prose, notation, cross-references, results tables, figures, citations, appendices, and imported outputs from statistical software. Once the commands in this handbook become familiar, you can learn specialized packages only when a real research need appears.

---

[← Part 14](part-14.md) · [All parts](index.md#handbook)
