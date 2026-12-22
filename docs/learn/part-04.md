---
title: "Part 4. Equations in an Academic Paper"
---

[Learn](index.md) / Handbook

# Part 4. Equations in an Academic Paper

*Numbered and unnumbered equations, aligned derivations, long equations, and how to punctuate them.*

This page follows Part 4 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=21). Source code is shown here; the PDF shows what it compiles to.

## 26. Unnumbered vs. Numbered Equations {#unnumbered-vs-numbered-equations}

[PDF page 21](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=21)

Use `\[ ... \]` when you do not need to refer to the equation later. Use the `equation` environment when the equation deserves a number.

**What you type**

~~~latex
\begin{equation}
y_i = \alpha + \beta x_i + \varepsilon_i.
\label{eq:baseline}
\end{equation}
~~~

**What appears in the PDF** · [page 21](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=21)

$$
\begin{equation*}
y_i = \alpha + \beta x_i + \varepsilon_i.
\end{equation*}
$$

Then write:

**What you type**

~~~latex
Equation~\eqref{eq:baseline} defines the baseline specification.
~~~

**What appears in the PDF** · [page 21](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=21)

Equation [see PDF] defines the baseline specification.

## 27. Multi-Line Equations with align {#multi-line-equations-with-align}

[PDF page 22](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=22)

The `align` environment is one of the most useful tools in technical academic writing.

**What you type**

~~~latex
\begin{align}
A
&= B+C,\\
&= D+E,\\
&= F.
\end{align}
~~~

**What appears in the PDF** · [page 22](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=22)

$$
\begin{align*}
A
&= B+C,\\
&= D+E,\\
&= F.
\end{align*}
$$

The `&` marks the alignment point. Usually you place it before the equals sign.

For no equation numbers, use `align*`.

!!! warning "Common mistake"
    Inside `align`, a literal ampersand is not “and.” It controls alignment.

## 28. Long Equations: split and aligned {#long-equations-split-and-aligned}

[PDF page 22](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=22)

If one numbered equation is too wide, split it over multiple lines while keeping one equation number.

**What you type**

~~~latex
\begin{equation}
\begin{split}
y_i
&= \alpha + \beta_1 x_{1i} + \beta_2 x_{2i} \\
&\quad + \beta_3 x_{3i} + \varepsilon_i.
\end{split}
\label{eq:long}
\end{equation}
~~~

**What appears in the PDF** · [page 22](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=22)

$$
\begin{equation*}
\begin{split}
y_i
&= \alpha + \beta_1 x_{1i} + \beta_2 x_{2i} \\
&\quad + \beta_3 x_{3i} + \varepsilon_i.
\end{split}
\end{equation*}
$$

## 29. Equation Punctuation: Equations Are Part of Sentences {#equation-punctuation-equations-are-part-of-sentences}

[PDF page 23](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=23)

A displayed equation usually belongs grammatically to the sentence around it. Punctuate it accordingly.

**What you type**

~~~latex
We define the transformed outcome as
\[
\tilde y_i = y_i-\bar y,
\]
where $\bar y$ denotes the sample mean.
~~~

**What appears in the PDF** · [page 23](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=23)

We define the transformed outcome as

$$
\tilde y_i = y_i-\bar y,
$$

where \(\bar y\) denotes the sample mean.

Notice the comma after the equation because the sentence continues.

## 30. Explain Notation After an Equation {#explain-notation-after-an-equation}

[PDF page 23](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=23)

Do not display a complicated equation and leave the reader to infer every symbol.

**What you type**

~~~latex
We write the estimating equation as
\begin{equation}
y_{it}=\alpha+\beta d_{it}+\mathbf{x}_{it}'\gamma+\varepsilon_{it}.
\label{eq:model}
\end{equation}
Here, $y_{it}$ is the outcome, $d_{it}$ is the variable of interest,
$\mathbf{x}_{it}$ is a vector of controls, and $\varepsilon_{it}$ is an error term.
~~~

**What appears in the PDF** · [page 23](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=23)

We write the estimating equation as

$$
y_{it}=\alpha+\beta d_{it}+\mathbf{x}_{it}'\gamma+\varepsilon_{it}.
$$

Here, \(y_{it}\) is the outcome, \(d_{it}\) is the variable of interest, \(\mathbf{x}_{it}\) is a vector of controls, and \(\varepsilon_{it}\) is an error term.

!!! tip "Beginner tip"
    This is a writing habit, not just a LaTeX habit: define notation when the reader first needs it.

## 31. Useful Spacing Commands in Math {#useful-spacing-commands-in-math}

[PDF page 24](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=24)

Most spacing should be automatic, but a few commands are useful:

| Command | Size | Example |
|---|---|---|
| `\,` | small space | \(f(x)\,\mathrm{d}x\) |
| `\quad` | larger space | \(A\quad B\) |
| `\qquad` | even larger | \(A\qquad B\) |
| `\!` | small negative space | occasionally tightens notation |

Do not manually space every operator. Let LaTeX do most of the work.

---

[← Part 3](part-03.md) · [All parts](index.md#handbook) · [Part 5 →](part-05.md)
