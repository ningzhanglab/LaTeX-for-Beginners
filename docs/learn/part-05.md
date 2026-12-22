---
title: "Part 5. Small Commands and Layout Tricks You Will Use Constantly"
---

[Learn](index.md) / Handbook

# Part 5. Small Commands and Layout Tricks You Will Use Constantly

*The small commands you will use constantly: spacing, nonbreaking spaces, alignment, delimiters, custom commands.*

This page follows Part 5 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24). Source code is shown here; the PDF shows what it compiles to.

## 32. Why These “Tiny” Commands Matter {#why-these-tiny-commands-matter}

[PDF page 24](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24)

Once you know basic LaTeX, much of the day-to-day improvement in a paper comes from small commands rather than new environments. Commands such as `\qquad`, `~`, `\hfill`, `\noindent`, and `\notag` help you control spacing, alignment, line breaking, references, and mathematical typography without manually fighting the page.

A useful way to remember them is by job:

| Job | Commands worth recognizing |
|---|---|
| Small math spacing | `\,`, `\:`, `\;`, `\!`, `\quad`, `\qquad` |
| Horizontal layout | `\hspace`, `\hfill`, `\makebox`, `\phantom` |
| Vertical layout | `\smallskip`, `\medskip`, `\bigskip`, `\vspace` |
| Paragraphs and alignment | blank line, `\par`, `\noindent`, `\centering`, `\raggedright` |
| Equation alignment | `&`, `\\`, `\notag`, `\intertext`, `aligned` |
| Math typography | `\text`, `\mathrm`, `\mathbf`, `\bm`, `\mathbb`, `\operatorname` |
| Delimiter sizing | `\left`, `\right`, `\bigl`, `\Bigr` |
| References and links | `~`, `\ref`, `\eqref`, `\pageref`, `\autoref`, `\href` |
| Page control | `\newpage`, `\clearpage`, `\pagebreak`, `\FloatBarrier` |
| Reuse | `\input`, `\newcommand`, `\ensuremath` |

!!! tip "Beginner tip"
    Do not try to memorize this table. The goal is recognition: when you need a little more space, a nonbreaking reference, an unnumbered line, or a reusable abbreviation, you should know that LaTeX probably has a command for it.

## 33. Horizontal Spacing in Math: From Tiny to Large {#horizontal-spacing-in-math-from-tiny-to-large}

[PDF page 24](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24)

LaTeX already spaces mathematical operators well. Manual spacing is mainly for semantic separation: for example, before a differential, between a displayed equation and an indexing condition, or inside a compact piece of notation.

**What you type**

~~~latex
$a\!b$       % negative thin space
$a\,b$       % thin space
$a\:b$       % medium space
$a\;b$       % thick space
$a\quad b$   % 1 em
$a\qquad b$  % 2 em
~~~

**What appears in the PDF** · [page 24](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24)

$$
a\!b \qquad
 a\,b \qquad
 a\:b \qquad
 a\;b \qquad
 a\quad b \qquad
 a\qquad b
$$

The practical hierarchy is

$$
\text{negative: }\! \quad < \quad \text{small: }\, \quad < \quad \: \quad < \quad \; \quad < \quad \quad \quad < \quad \qquad.
$$

### Research-paper examples

A differential often looks cleaner with a thin space:

**What you type**

~~~latex
\int_0^1 f(x)\,\mathrm{d}x
~~~

**What appears in the PDF** · [page 24](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24)

$$
\int_0^1 f(x)\,\mathrm{d}x
$$

A condition can be separated from the main equation with `\qquad`:

**What you type**

~~~latex
y_i = \alpha + \beta x_i + \varepsilon_i,
\qquad i=1,\ldots,n.
~~~

**What appears in the PDF** · [page 24](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24)

$$
y_i = \alpha + \beta x_i + \varepsilon_i,
\qquad i=1,\ldots,n.
$$

A negative thin space is sometimes useful when two symbols look too far apart:

**What you type**

~~~latex
\int\!\!\int f(x,y)\,\mathrm{d}x\,\mathrm{d}y
~~~

**What appears in the PDF** · [page 24](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24)

$$
\int\!\!\int f(x,y)\,\mathrm{d}x\,\mathrm{d}y
$$

!!! warning "Common mistake"
    Do not insert `\quad` everywhere to make an equation “look nicer.” Good mathematical spacing should usually communicate structure, not compensate for a poorly organized expression.

## 34. Fixed and Flexible Horizontal Space in Text {#fixed-and-flexible-horizontal-space-in-text}

[PDF page 26](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26)

### hspace: insert a specific amount of space

**What you type**

~~~latex
Left\hspace{2em}Right
~~~

**What appears in the PDF** · [page 26](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26)

Left Right

Common units include `em` (roughly the width of the current letter M), `ex` (related to the current x-height), `pt`, `cm`, and fractions of text width such as `0.2\textwidth`.

!!! tip "Beginner tip"
    Inside prose, manual `\hspace` is rarely the right way to align material. Tables, minipages, or `\hfill` are usually more robust.

### hfill: stretch space as much as possible

**What you type**

~~~latex
Draft version \hfill September 2026
~~~

**What appears in the PDF** · [page 26](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26)

Draft version

> *Compiled output: see [page 26 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26).*

September 2026

This is useful when you want material on opposite sides of the same line.

**What you type**

~~~latex
John Maynard Keynes \hfill King's College
~~~

**What appears in the PDF** · [page 26](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26)

John Maynard Keynes

> *Compiled output: see [page 26 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26).*

King's College

### makebox: reserve a box of a chosen width

**What you type**

~~~latex
\makebox[3cm][l]{Coefficient:} 0.125
\makebox[3cm][l]{Std. error:}  0.041
~~~

**What appears in the PDF** · [page 26](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26)

> *Compiled output: see [page 26 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26).*

0.125

> *Compiled output: see [page 26 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=26).*

0.041

The second optional argument controls alignment: `l`, `c`, or `r`.

!!! warning "Common mistake"
    For a real results table, use `tabular` or an imported table rather than manually aligning rows with `\makebox`. This command is mainly useful for small layout tasks.

## 35. Nonbreaking Spaces: The Tiny Tilde You Will Use Everywhere {#nonbreaking-spaces-the-tiny-tilde-you-will-use-everywhere}

[PDF page 27](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=27)

In ordinary text, a space permits a line break. The character `~` creates a space but forbids a line break at that location.

**What you type**

~~~latex
Table~\ref{tab:main}
Figure~\ref{fig:event}
Section~\ref{sec:data}
Appendix~\ref{app:proofs}
Equation~\eqref{eq:baseline}
~~~

**What appears in the PDF** · [page 27](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=27)

For illustrative numbering, the PDF reads:

$$
\text{Table 1}\quad
\text{Figure 2}\quad
\text{Section 3}\quad
\text{Appendix A}\quad
\text{Equation (1)}.
$$

The tilde keeps each name and number together on one line; the actual numbers come from the labels.

This prevents awkward breaks such as

> Table  3

and keeps “Table 3” together.

### Other useful nonbreaking combinations

**What you type**

~~~latex
pp.~12--15
Figure~A1
$10~\mathrm{km}$
\$5~million
~~~

**What appears in the PDF** · [page 27](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=27)

pp. 12–15  Figure A1  \(10~\mathrm{km}\)  &#36;5 million

!!! tip "Beginner tip"
    A simple habit: whenever a word and the number that follows it should stay together, consider `~`. This is especially useful for Table, Figure, Section, Appendix, Equation, Proposition, and page references.

## 36. Vertical Spacing: smallskip, medskip, bigskip, and vspace {#vertical-spacing-smallskip-medskip-bigskip-and-vspace}

[PDF page 28](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=28)

For small manual adjustments, LaTeX provides named vertical skips:

**What you type**

~~~latex
First paragraph.

\smallskip
A little extra space.

\medskip
A medium amount of extra space.

\bigskip
A larger amount of extra space.
~~~

**What appears in the PDF** · [page 28](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=28)

First paragraph.

A little extra space.

A medium amount of extra space.

A larger amount of extra space.

For an exact amount, use `\vspace`:

**What you type**

~~~latex
\vspace{0.5em}
\vspace{6pt}
\vspace{0.25in}
~~~

**What appears in the PDF** · [page 28](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=28)

Used between visible material, these commands create increasingly explicit vertical gaps. For example:

Line above.

Line after `0.5em`.

Line after `6pt`.

Line after `0.25in`.

The starred form `\vspace*{...}` also works at the top of a page, where ordinary `\vspace` may disappear.

!!! warning "Common mistake"
    If you find yourself using many `\vspace` commands throughout a paper, the real problem is probably the document style, float placement, or a table/figure design. Manual vertical spacing should be occasional.

## 37. Paragraphs, Indentation, and Local Alignment {#paragraphs-indentation-and-local-alignment}

[PDF page 29](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29)

### Start a new paragraph with a blank line

**What you type**

~~~latex
This is the first paragraph.

This is the second paragraph.
~~~

**What appears in the PDF** · [page 29](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29)

This is the first paragraph.

This is the second paragraph.

A blank line is equivalent to `\par`:

**What you type**

~~~latex
This is the first paragraph.\par
This is the second paragraph.
~~~

**What appears in the PDF** · [page 29](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29)

This is the first paragraph.This is the second paragraph.

### noindent and indent

**What you type**

~~~latex
\noindent This paragraph does not begin with an indent.

\indent This paragraph explicitly begins with an indent.
~~~

**What appears in the PDF** · [page 29](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29)

> *Compiled output: see [page 29 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29).*

Because this handbook uses the `parskip` package, its paragraphs are separated by vertical space and normally have no indentation. Many journal styles instead use indentation and little or no paragraph spacing.

### centering, raggedright, and raggedleft

Inside an environment such as a figure, `\centering` is usually preferable to opening another `center` environment.

**What you type**

~~~latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=.7\textwidth]{figures/main.pdf}
  \caption{Main result}
\end{figure}
~~~

**What appears in the PDF** · [page 29](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29)

> *Compiled output: see [page 29 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29).*

For local text alignment, group the declaration in braces:

**What you type**

~~~latex
{\raggedright Left-aligned text without full justification.\par}
{\centering Centered text.\par}
{\raggedleft Right-aligned text.\par}
~~~

**What appears in the PDF** · [page 29](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=29)

Left-aligned text without full justification. Centered text.  Right-aligned text.

!!! tip "Beginner tip"
    Commands such as `\centering` are declarations: they remain active until the current group or environment ends. Braces are a convenient way to limit their scope.

## 38. Alignment Inside Equations: Ampersands, Line Breaks, notag, and intertext {#alignment-inside-equations-ampersands-line-breaks-notag-and-intertext}

[PDF page 30](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=30)

In `align`, the ampersand `&` marks the alignment point. Many technical papers align at the equality sign.

**What you type**

~~~latex
\begin{align}
y_i &= \alpha + \beta x_i + \varepsilon_i, \\
\E[\varepsilon_i\mid x_i] &= 0.
\end{align}
~~~

**What appears in the PDF** · [page 30](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=30)

$$
\begin{align*}
y_i &= \alpha + \beta x_i + \varepsilon_i, \\
\E[\varepsilon_i\mid x_i] &= 0.
\end{align*}
$$

Use `\notag` when one line should not receive an equation number:

**What you type**

~~~latex
\begin{align}
A &= B + C \notag\\
  &= D + E.
\end{align}
~~~

**What appears in the PDF** · [page 30](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=30)

$$
\begin{align*}
A &= B + C \notag\\
  &= D + E.
\end{align*}
$$

Use `\intertext{...}` when a sentence belongs between aligned lines:

**What you type**

~~~latex
\begin{align}
A &= B + C,\\
\intertext{Substituting the definition of $C$ gives}
A &= B + D + E.
\end{align}
~~~

**What appears in the PDF** · [page 30](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=30)

$$
\begin{align*}
A &= B + C,\\
\intertext{Substituting the definition of $C$ gives}
A &= B + D + E.
\end{align*}
$$

### aligned: alignment inside another display

**What you type**

~~~latex
\[
\begin{aligned}
A &= B+C,\\
  &= D+E.
\end{aligned}
\]
~~~

**What appears in the PDF** · [page 30](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=30)

$$
\begin{aligned}
A &= B+C,\\
  &= D+E.
\end{aligned}
$$

!!! tip "Beginner tip"
    Use `align` for a normal multi-line numbered display. Use `aligned` when the aligned block must live inside another math environment, such as inside brackets or one larger equation.

## 39. Invisible Space: phantom, hphantom, and vphantom {#invisible-space-phantom-hphantom-and-vphantom}

[PDF page 32](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=32)

A phantom occupies the same space as its argument but prints nothing.

**What you type**

~~~latex
A = 1.25

\hphantom{A = }0.75
~~~

**What appears in the PDF** · [page 32](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=32)

A = 1.25   0.75

`\hphantom` reserves only horizontal space; `\vphantom` reserves only vertical space; `\phantom` reserves both.

A useful mathematical example is forcing delimiters to have matching height:

**What you type**

~~~latex
\left( x_i \vphantom{\frac{A}{B}} \right)
\qquad
\left( \frac{A}{B} \right)
~~~

**What appears in the PDF** · [page 32](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=32)

$$
\left( x_i \vphantom{\frac{A}{B}} \right)
\qquad
\left( \frac{A}{B} \right)
$$

!!! tip "Beginner tip"
    Phantoms are a fine finishing tool, but if you are using many of them to align a table, switch to a proper table-column specification instead.

## 40. Text Inside Math: text, mathrm, operatorname, and Friends {#text-inside-math-text-mathrm-operatorname-and-friends}

[PDF page 33](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=33)

Mathematical letters are italic by default because LaTeX assumes they are variables. Words and named operators need different commands.

### text: ordinary words inside an equation

**What you type**

~~~latex
y_i =
\begin{cases}
1, & \text{if employed},\\
0, & \text{otherwise}.
\end{cases}
~~~

**What appears in the PDF** · [page 33](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=33)

$$
y_i =
\begin{cases}
1, & \text{if employed},\\
0, & \text{otherwise}.
\end{cases}
$$

### mathrm: upright mathematical labels

**What you type**

~~~latex
GDP_{it}^{\mathrm{real}}
SE(\hat\beta)
~~~

**What appears in the PDF** · [page 33](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=33)

$$
GDP_{it}^{\mathrm{real}}
\qquad
SE(\hat\beta)
$$

### operatorname: named mathematical operators

**What you type**

~~~latex
\operatorname{Cov}(X,Y)
\qquad
\operatorname{arg\,max}_{\theta} Q(\theta)
~~~

**What appears in the PDF** · [page 33](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=33)

$$
\operatorname{Cov}(X,Y)
\qquad
\operatorname*{arg\,max}_{\theta} Q(\theta)
$$

For an operator you use repeatedly, define it once in the preamble:

**What you type**

~~~latex
\DeclareMathOperator{\plim}{plim}
\DeclareMathOperator*{\argmax}{arg\,max}
~~~

**What appears in the PDF** · [page 33](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=33)

These preamble declarations do not print anything by themselves. After they are defined, expressions can be written with operator-style spacing, for example

$$
\operatorname*{plim}_{n\to\infty}\hat\theta_n=\theta_0
\qquad
\operatorname*{arg\,max}_{\theta} Q(\theta).
$$

Then write `\plim` or `\argmax` throughout the paper.

## 41. Math Alphabets: bold, blackboard, calligraphic, and Bold Greek {#math-alphabets-bold-blackboard-calligraphic-and-bold-greek}

[PDF page 34](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=34)

These commands encode different mathematical roles:

| Source | Result | Typical use |
|---|---|---|
| `\mathbf{x}` | \(\mathbf{x}\) | Latin vector/matrix |
| `\bm{\beta}` | \(\bm{\beta}\) | bold Greek/vector |
| `\mathbb{R}` | \(\mathbb{R}\) | number sets |
| `\mathcal{F}` | \(\mathcal{F}\) | sets, sigma-fields, objective classes |
| `\mathrm{GDP}` | \(\mathrm{GDP}\) | upright abbreviation in math |

**What you type**

~~~latex
\mathbf{x}_i'\bm{\beta}
\qquad
\theta\in\mathbb{R}^K
\qquad
X\in\mathcal{F}
~~~

**What appears in the PDF** · [page 34](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=34)

$$
\mathbf{x}_i'\bm{\beta}
\qquad
\theta\in\mathbb{R}^K
\qquad
X\in\mathcal{F}
$$

!!! warning "Common mistake"
    Do not use bold merely for emphasis inside equations. A notation style should be consistent: for example, bold lowercase for vectors and bold uppercase for matrices.

## 42. Delimiter Size: left/right and Manual Alternatives {#delimiter-size-left-right-and-manual-alternatives}

[PDF page 34](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=34)

Ordinary parentheses do not grow automatically around tall material.

**What you type**

~~~latex
( \frac{A}{B} )
\qquad
\left( \frac{A}{B} \right)
~~~

**What appears in the PDF** · [page 34](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=34)

$$
( \frac{A}{B} )
\qquad
\left( \frac{A}{B} \right)
$$

The same works with brackets, braces, absolute values, and norms:

**What you type**

~~~latex
\left[ \frac{A}{B} \right]
\left\{ \frac{A}{B} \right\}
\left| x_i \right|
\left\| \mathbf{x} \right\|
~~~

**What appears in the PDF** · [page 34](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=34)

$$
\left[ \frac{A}{B} \right]
\qquad
\left\{ \frac{A}{B} \right\}
\qquad
\left| x_i \right|
\qquad
\left\| \mathbf{x} \right\|.
$$

Sometimes automatic sizing is too large. Manual sizes give finer control:

**What you type**

~~~latex
\bigl( x \bigr)
\Bigl( x \Bigr)
\biggl( x \biggr)
\Biggl( x \Biggr)
~~~

**What appears in the PDF** · [page 34](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=34)

$$
\bigl( x \bigr)
\qquad
\Bigl( x \Bigr)
\qquad
\biggl( x \biggr)
\qquad
\Biggl( x \Biggr)
$$

### One-sided delimiters with a dot

**What you type**

~~~latex
\left. \frac{\partial f(x,\theta)}{\partial \theta}
\right|_{\theta=\theta_0}
~~~

**What appears in the PDF** · [page 34](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=34)

$$
\left. \frac{\partial f(x,\theta)}{\partial \theta}
\right|_{\theta=\theta_0}
$$

The dot after `\left` means “no visible left delimiter.”

## 43. Useful Annotation Commands: underbrace, overbrace, overset, and underset {#useful-annotation-commands-underbrace-overbrace-overset-and-underset}

[PDF page 35](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=35)

These commands can make a derivation easier to read when used sparingly.

**What you type**

~~~latex
\underbrace{\alpha + \beta x_i}_{\text{systematic component}}
+ \varepsilon_i
~~~

**What appears in the PDF** · [page 35](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=35)

$$
\underbrace{\alpha + \beta x_i}_{\text{systematic component}}
+ \varepsilon_i
$$

**What you type**

~~~latex
\overbrace{x_1+\cdots+x_n}^{n\text{ observations}}
~~~

**What appears in the PDF** · [page 35](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=35)

$$
\overbrace{x_1+\cdots+x_n}^{n\text{ observations}}
$$

Use `\overset` and `\underset` when you need a symbol directly above or below another relation:

**What you type**

~~~latex
\hat\theta_n \overset{p}{\longrightarrow} \theta_0
\qquad
x \underset{H_0}{\sim} F_0
~~~

**What appears in the PDF** · [page 35](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=35)

$$
\hat\theta_n \overset{p}{\longrightarrow} \theta_0
\qquad
x \underset{H_0}{\sim} F_0
$$

## 44. substack: Put Multiple Conditions Under a Sum, Max, or Limit {#substack-put-multiple-conditions-under-a-sum-max-or-limit}

[PDF page 36](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=36)

A long subscript can be broken into multiple centered lines with `\substack`.

**What you type**

~~~latex
\sum_{\substack{i=1,\ldots,n\\ t=1,\ldots,T}} y_{it}
~~~

**What appears in the PDF** · [page 36](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=36)

$$
\sum_{\substack{i=1,\ldots,n\\ t=1,\ldots,T}} y_{it}
$$

Another common pattern is

**What you type**

~~~latex
\max_{\substack{c_1,c_2\\ c_1+c_2\le y}} u(c_1,c_2)
~~~

**What appears in the PDF** · [page 36](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=36)

$$
\max_{\substack{c_1,c_2\\ c_1+c_2\le y}} u(c_1,c_2)
$$

## 45. Dots: ldots, cdots, vdots, and ddots {#dots-ldots-cdots-vdots-and-ddots}

[PDF page 37](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=37)

Different kinds of dots are conventional in different contexts.

| Command | Result | Typical use |
|---|---|---|
| `\ldots` | \(\ldots\) | comma-separated lists: \(1,\ldots,n\) |
| `\cdots` | \(\cdots\) | centered operations: \(x_1+\cdots+x_n\) |
| `\vdots` | \(\vdots\) | vertical continuation in a matrix |
| `\ddots` | \(\ddots\) | diagonal continuation in a matrix |

**What you type**

~~~latex
1,\ldots,n
\qquad
x_1+\cdots+x_n
~~~

**What appears in the PDF** · [page 37](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=37)

$$
1,\ldots,n
\qquad
x_1+\cdots+x_n
$$

## 46. Relations and Definitions You Will See Often {#relations-and-definitions-you-will-see-often}

[PDF page 37](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=37)

You do not need to memorize all mathematical symbols, but several recur in quantitative papers:

| Source | Result | Source | Result |
|---|---|---|---|
| `\approx` | \(\approx\) | `\sim` | \(\sim\) |
| `\propto` | \(\propto\) | `\equiv` | \(\equiv\) |
| `\neq` | \(\neq\) | `\leq` | \(\leq\) |
| `\geq` | \(\geq\) | `\in` | \(\in\) |
| `\subseteq` | \(\subseteq\) | `\perp` | \(\perp\) |
| `\coloneqq` | \(\coloneqq\) | `\implies` | \(\implies\) |

**What you type**

~~~latex
\theta \in \Theta \subseteq \mathbb{R}^K,
\qquad
m(\theta) \coloneqq \E[g(W_i,\theta)].
~~~

**What appears in the PDF** · [page 37](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=37)

$$
\theta \in \Theta \subseteq \mathbb{R}^K,
\qquad
m(\theta) \coloneqq \E[g(W_i,\theta)].
$$

!!! tip "Beginner tip"
    `\coloneqq` is especially useful when you mean “is defined as,” while `=` should usually mean equality. The command is supplied here by `mathtools`.

## 47. Reference Shortcuts Beyond ref and eqref {#reference-shortcuts-beyond-ref-and-eqref}

[PDF page 38](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=38)

You already know `\ref` and `\eqref`. A few related commands are worth recognizing.

| Command | What it does |
|---|---|
| `\ref{tab:main}` | Prints only the number, such as 3. |
| `\eqref{eq:model}` | Prints the equation number with parentheses, such as (2). |
| `\pageref{tab:main}` | Prints the page on which the label appears. |
| `\autoref{fig:main}` | With `hyperref`, prints the object type and number, such as “Figure 2.” |
| `\nameref{sec:data}` | Prints the title of the labeled section, such as “Data.” |

**What you type**

~~~latex
See Table~\ref{tab:main} on page~\pageref{tab:main}.
The construction is described in \nameref{sec:data}.
~~~

**What appears in the PDF** · [page 38](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=38)

For example, if `tab:main` is Table 2 on page 12 and `sec:data` is the section titled “Data,” the PDF reads:

> See Table 2 on page 12.  The construction is described in Data.

The actual number, page, and section title come from the labels.

!!! tip "Beginner tip"
    For academic papers, explicit prose such as `Table~\ref{...}` is often clearer than relying on `\autoref` everywhere. But it is useful to know that automatic object names exist.

## 48. Links, Email Addresses, URLs, and Literal Paths {#links-email-addresses-urls-and-literal-paths}

[PDF page 38](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=38)

Because this handbook loads `hyperref`, several commands are available.

### href: custom clickable text

**What you type**

~~~latex
\href{https://www.nber.org/}{NBER website}
~~~

**What appears in the PDF** · [page 38](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=38)

[NBER website](https://www.nber.org/)

### url: print a URL safely

**What you type**

~~~latex
\url{https://www.example.com/data?id=10&year=2026}
~~~

**What appears in the PDF** · [page 38](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=38)

<https://www.example.com/data?id=10&year=2026>

### mailto: clickable email

**What you type**

~~~latex
\href{mailto:name@university.edu}{name@university.edu}
~~~

**What appears in the PDF** · [page 38](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=38)

[name@university.edu](mailto:name@university.edu)

### nolinkurl: print URL-like text without a link

**What you type**

~~~latex
\nolinkurl{data/raw/county_panel_2026.csv}
~~~

**What appears in the PDF** · [page 38](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=38)

`data/raw/county_panel_2026.csv`

!!! tip "Beginner tip"
    `\url` and `\nolinkurl` are safer than manually escaping every underscore in a long URL or path.

## 49. Font Size Commands and Local Scope {#font-size-commands-and-local-scope}

[PDF page 39](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=39)

LaTeX offers relative font-size declarations:

| `\tiny` | `\scriptsize` | `\footnotesize` | `\small` | `\normalsize` | `\large` | `\Large` | `\LARGE` |
|---|---|---|---|---|---|---|---|

Use braces to limit the effect:

**What you type**

~~~latex
Normal text.

{\small This paragraph is smaller, but only inside these braces.}

Normal text again.
~~~

**What appears in the PDF** · [page 39](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=39)

Normal text.

This paragraph is smaller, but only inside these braces.

Normal text again.

A common table pattern is

**What you type**

~~~latex
\begin{table}[htbp]
\centering
\small
\begin{tabular}{lcc}
...
\end{tabular}
\end{table}
~~~

**What appears in the PDF** · [page 39](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=39)

| Variable | Mean | SD |
|---|---|---|
| Income | 50.2 | 12.4 |

The `\small` declaration affects the table locally.

!!! warning "Common mistake"
    Do not shrink a table to unreadable size merely to force it onto one page. First shorten headings, remove unnecessary columns, split panels, or use landscape orientation.

## 50. Line and Page Control: Know the Difference {#line-and-page-control-know-the-difference}

[PDF page 40](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=40)

| Command | Meaning |
|---|---|
| `\\` | End a line inside environments that expect line breaks; do not use it as a general paragraph command. |
| `\newline` | Force a line break in ordinary text. Rarely needed in papers. |
| `\linebreak` | Encourage/force a line break; optional strength `[0]`–`[4]`. |
| `\newpage` | Start a new page immediately, but queued floats may remain pending. |
| `\clearpage` | Print pending floats, then start a new page. |
| `\pagebreak` | Encourage/force a page break; optional strength `[0]`–`[4]`. |
| `\nopagebreak` | Discourage a page break at this point. |
| `\FloatBarrier` | From `placeins`; stop earlier floats from moving beyond this point. |

For an appendix that should begin after all main-text figures and tables have appeared, a common pattern is

**What you type**

~~~latex
\clearpage
\appendix
\section{Additional Results}
~~~

**What appears in the PDF** · [page 40](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=40)

This code starts a new page after pending floats are placed, switches subsequent section labels to appendix letters, and then produces an appendix heading such as:

> > *Compiled output: see [page 40 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=40).*

## 51. Footnote Tricks: footnotemark and footnotetext {#footnote-tricks-footnotemark-and-footnotetext}

[PDF page 41](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=41)

Usually you should write

**What you type**

~~~latex
The data come from the administrative records.\footnote{Access requires approval.}
~~~

**What appears in the PDF** · [page 41](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=41)

The data come from the administrative records. (Footnote: Access requires approval.)

Sometimes the marker and the footnote text cannot be placed together, especially inside certain tables or captions. Then you may separate them:

**What you type**

~~~latex
Some text\footnotemark

...later...

\footnotetext{This is the corresponding footnote text.}
~~~

**What appears in the PDF** · [page 41](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=41)

Some text<sup>1</sup>

<sup>1</sup>This is the corresponding footnote text.

!!! warning "Common mistake"
    Footnotes inside tables and floats can be tricky. For regression-style or results tables, a table-note environment such as `threeparttable` is usually cleaner than ordinary footnotes.

## 52. Input, Include, and Includeonly {#input-include-and-includeonly}

[PDF page 41](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=41)

For a real research paper, `\input` is one of the most useful small commands.

**What you type**

~~~latex
\input{sections/introduction}
\input{sections/data}
\input{sections/results}
\input{tables/main_results}
~~~

**What appears in the PDF** · [page 41](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=41)

No filenames are printed. Instead, LaTeX inserts the contents of the four referenced `.tex` files at those four positions, in order.

LaTeX inserts each file exactly where the command appears. The inserted file usually does *not* contain its own `\documentclass` or `document` environment.

`\include` is heavier: it starts the included material on a new page and creates separate auxiliary files. It is more common for books or dissertations than ordinary journal articles.

**What you type**

~~~latex
\include{chapter1}
\include{chapter2}
~~~

**What appears in the PDF** · [page 41](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=41)

No `\include` command is printed literally. The contents of `chapter1.tex` and `chapter2.tex` are inserted, with each included file beginning on a new page.

During a very large project, `\includeonly` can compile only selected included files:

**What you type**

~~~latex
\includeonly{chapter2}
~~~

**What appears in the PDF** · [page 41](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=41)

Nothing is printed by `\includeonly` itself. During compilation, only `chapter2.tex` is processed among the files named by `\include`.

!!! tip "Beginner tip"
    For a research paper, default to `\input`. It works naturally for sections, generated tables, appendix material, and reusable snippets.

## 53. newcommand and ensuremath: Make Your Own Shortcuts {#newcommand-and-ensuremath-make-your-own-shortcuts}

[PDF page 42](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=42)

If a long term or notation appears repeatedly, define it once.

**What you type**

~~~latex
% in the preamble
\newcommand{\outcome}{labor-force participation}

% in the paper
Our main outcome is \outcome.
~~~

**What appears in the PDF** · [page 42](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=42)

Our main outcome is labor-force participation.

For a notation command that should work both inside and outside math mode, `\ensuremath` is useful:

**What you type**

~~~latex
\newcommand{\ATE}{\ensuremath{\mathrm{ATE}}}

The parameter \ATE\ is reported in Table~\ref{tab:main}.
~~~

**What appears in the PDF** · [page 42](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=42)

The parameter \(\mathrm{ATE}\) is reported in Table 1.

The exact table number is supplied by the referenced label.

For commands that take arguments:

**What you type**

~~~latex
\newcommand{\Econd}[2]{\E\!\left[#1\mid #2\right]}

\Econd{Y_i}{X_i}
~~~

**What appears in the PDF** · [page 42](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=42)

$$
\E\!\left[Y_i\mid X_i\right]
$$

!!! warning "Common mistake"
    Custom commands should improve consistency, not make your source unreadable. A collaborator should be able to infer what `\ATE` means; an opaque command such as `\zzzA` is not helpful.

## 54. A Few Useful Source-Code Controls {#a-few-useful-source-code-controls}

[PDF page 43](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=43)

### Percent: comment out the rest of a source line

**What you type**

~~~latex
This prints. % This does not print.
~~~

**What appears in the PDF** · [page 43](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=43)

This prints.

A percent sign can also suppress an unwanted source-code newline after a command definition or line break. Beginners do not need this trick often, but you may see it in templates:

**What you type**

~~~latex
\newcommand{\myname}{%
  John Maynard Keynes%
}
~~~

**What appears in the PDF** · [page 43](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=43)

The definition itself prints nothing. If you later type `\myname`, the visible result is:

> John Maynard Keynes

The percent signs suppress unwanted source-line spaces in the command definition.

### Temporarily hide a larger block

A simple package-free method is

**What you type**

~~~latex
\iffalse
This entire block is ignored by LaTeX.
It may contain several paragraphs.
\fi
~~~

**What appears in the PDF** · [page 43](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=43)

Nothing from the material between `\iffalse` and `\fi` appears in the PDF.

!!! warning "Common mistake"
    Do not leave large amounts of obsolete material hidden in a final project forever. Version control (for example, Git) is a better long-run archive than hundreds of commented-out lines.

## 55. Small Commands Worth Recognizing but Not Overusing {#small-commands-worth-recognizing-but-not-overusing}

[PDF page 44](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=44)

These are useful when you encounter them in coauthors' files or journal templates.

| Command | Purpose |
|---|---|
| `\raisebox{1pt}{text}` | Move a small object vertically. Mostly a fine-tuning tool. |
| `\resizebox{\textwidth}{!}{...}` | Scale an object to a width. Useful, but often abused on tables. |
| `\scalebox{0.9}{...}` | Uniformly scale an object. |
| `\rotatebox{90}{...}` | Rotate text or a small object. |
| `\mbox{...}` | Put material in an unbreakable horizontal box. |
| `\fbox{...}` | Draw a visible frame around material; useful for debugging or draft callouts. |
| `\rule{width}{height}` | Draw a rule or create a precisely sized invisible/visible block. |
| `\strut` | Insert an invisible standard-height object; sometimes helps equalize row heights. |

**What you type**

~~~latex
\rotatebox{90}{Outcome}
\qquad
\fbox{Draft result}
~~~

**What appears in the PDF** · [page 44](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=44)

Outcome

> *Compiled output: see [page 44 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=44).*

## 56. Fast Lookup: “I Need to...” {#fast-lookup-i-need-to}

[PDF page 45](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=45)

| I need to... | Try this first |
|---|---|
| add a small math space | `\,`, `\:`, or `\;` |
| add a larger math space | `\quad` or `\qquad` |
| tighten two math symbols slightly | `\!` |
| push text to the right edge | `\hfill` |
| add a precise horizontal gap | `\hspace{...}` |
| add a little vertical separation | `\smallskip`, `\medskip`, `\bigskip` |
| keep “Table 3” on one line | `Table~\ref{...}` |
| remove paragraph indentation | `\noindent` |
| center material in a figure/table | `\centering` |
| align equations at the equals sign | put `&` before `=` inside `align` |
| remove one equation number | `\notag` |
| insert prose between aligned equations | `\intertext{...}` |
| put ordinary words in math | `\text{...}` |
| write an upright label in math | `\mathrm{...}` |
| make Greek bold | `\bm{\beta}` |
| auto-size parentheses | `\left(...\right)` |
| label a component of an equation | `\underbrace{...}_{...}` |
| put two lines under a sum/max | `\substack{...\\...}` |
| write a sequence of values | `1,\ldots,n` |
| write a sum with centered dots | `x_1+\cdots+x_n` |
| refer to a page | `\pageref{...}` |
| print the name of a section | `\nameref{...}` |
| insert a clickable link | `\href{URL}{text}` |
| print a file path safely | `\nolinkurl{...}` |
| start appendix after all floats | `\clearpage` then `\appendix` |
| insert another .tex file | `\input{...}` |
| define a repeated abbreviation | `\newcommand` |
| keep a command usable in/out of math | `\ensuremath` |
| make a local font-size change | `{\small ...}` |
| stop floats crossing a boundary | `\FloatBarrier` |

!!! tip "Beginner tip"
    You do not need to memorize these commands. Come back to this section when you need one.

---

[← Part 4](part-04.md) · [All parts](index.md#handbook) · [Part 6 →](part-06.md)
