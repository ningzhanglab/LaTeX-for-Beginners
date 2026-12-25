# 1.9 How do I write derivations, cases and matrices?

*Draft for review. Not published.*

**In short:** use `align` for several lines. Put `&` where the lines should meet, and `\\` where a new line starts.

## Ready to use

```latex
\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}
\begin{document}
The mean wage is
\begin{align}
  \bar{w} &= \frac{18 + 30 + 24}{3} \notag \\
          &= 24.
\end{align}
\end{document}
```

**You should see:**

![Two lines lined up at the equals sign: w bar equals the fraction, then equals 24, numbered 1.](images/1.9.png)

| Sign | What it does |
| --- | --- |
| `&` | Marks the place where all lines meet. Put it just before `=` |
| `\\` | Starts a new line. Don't put one after the last line |
| `\notag` | No number for this line |

For no numbers at all, use `align*`. Like `equation`, `align` switches math on for you, so use no `$` inside.

## Why it works

Think of `align` as a small table. `&` separates the left side from the right side, and `\\` ends a row. A real table works in exactly the same way.

> **Rule 6. `&` separates columns, `\\` ends a row.** This holds for tables, aligned formulas, cases and matrices.

**Try it.** The matrix should have two rows and two columns:

<div data-econ-kit>
<fieldset class="quiz"><legend>Which line is right?</legend>
<div><label><input type="radio" name="matrix"> <code>1 2 \\ 3 4</code></label><p><b>Not quite.</b> There is no error, but you get 12 above 34. LaTeX ignores spaces in formulas, so only <code>&amp;</code> separates the columns.</p></div>
<div><label><input type="radio" name="matrix"> <code>1 &amp; 2 \\ 3 &amp; 4</code></label><p class="ok"><b>Yes.</b> <code>&amp;</code> separates the two columns, and <code>\\</code> starts the second row.</p></div>
<div><label><input type="radio" name="matrix"> <code>1 &amp; 2 &amp; 3 &amp; 4</code></label><p><b>Not quite.</b> There is no error, but all four numbers stand in one row. <code>\\</code> is missing after the 2.</p></div></fieldset>
</div>

## Look up what you need

Everything here goes inside `\[ \]`, `equation` or `align`, and needs `amsmath`.

### A maximization problem

```latex
\[
  \max_{c_1, c_2} \; u(c_1) + \beta u(c_2)
  \quad \text{subject to} \quad
  c_1 + \frac{c_2}{1 + r} = y
\]
```

![Maximize u of c1 plus beta u of c2 by choosing c1 and c2, subject to c1 plus c2 over 1 plus r equals y.](images/1.9-maximize.png)

`\;` adds a small space, and `\quad` a large one.

### Different cases

```latex
\[
  D_i =
  \begin{cases}
    1 & \text{if country $i$ is treated} \\
    0 & \text{otherwise}
  \end{cases}
\]
```

![D i equals 1 if country i is treated, and 0 otherwise, with one tall brace.](images/1.9-cases.png)

### Vectors and matrices

```latex
\[
  \hat{\boldsymbol{\beta}}
  = (\mathbf{X}'\mathbf{X})^{-1} \mathbf{X}'\mathbf{y},
  \qquad
  \begin{pmatrix}
    1 & 2 \\
    3 & 4
  \end{pmatrix}
\]
```

![Beta hat equals X prime X inverse times X prime y, and a two by two matrix with 1, 2, 3 and 4.](images/1.9-matrix.png)

Use `\mathbf` for bold letters and `\boldsymbol` for bold Greek letters.

### Calculus and brackets

| You want | Write |
| --- | --- |
| $\frac{\partial U}{\partial c}$ | `\frac{\partial U}{\partial c}` |
| $u'(c)$ | `u'(c)` |
| $\int_0^1 f(x)\,dx$ | `\int_0^1 f(x)\,dx` |
| $\lim_{n \to \infty}$ | `\lim_{n \to \infty}` |
| $\left( \frac{a}{b} \right)$ | `\left( \frac{a}{b} \right)` |

`\left` and `\right` make brackets as tall as what is inside. They always come as a pair.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Environment align undefined.` | `amsmath` is missing | Add `\usepackage{amsmath}` |
| `Missing } inserted.` at `\end{align}` | There is a `$` inside `align` | Delete the `$` signs |
| `Paragraph ended before \align was complete.` | There is an empty line inside `align` | Delete the empty line |
| `Missing \right. inserted.` | `\left(` has no `\right)` | Add it on the same line |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| One number too many at the end | There is a `\\` after the last line | Delete it |
| The equals signs don't line up | A line has no `&` | Put `&` before each `=` |
| Two formulas run together on one line | You used `\\` inside `equation` | Use `align` |
| Words in italics without spaces | Words in a formula without `\text` | `\text{if treated}` |

## Practice (optional)

**1. Read.** How many numbered lines does this give?

```latex
\begin{align}
  y &= a + b \notag \\
    &= c + d \\
    &= 10
\end{align}
```

<details>
<summary>Solution 1</summary>

Two. The first line has `\notag`.

</details>

**2. Fix.** This gives no error, but there are three numbers instead of two. Why?

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
\begin{align}
  s &= y - c \\
    &= 20 \\
\end{align}
\end{document}
```

<details>
<summary>Solution 2</summary>

The `\\` after `20` starts a third, empty line. Delete it.

</details>

**3. Write.** Write these two steps, lined up at the equals sign:

![Two lines lined up at the equals sign: u prime of c1 equals beta times 1 plus r times u prime of c2, which equals u prime of c2 if beta times 1 plus r equals 1.](images/1.9-solution.png)

<details>
<summary>Solution 3</summary>

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
\begin{align*}
  u'(c_1) &= \beta (1 + r)\, u'(c_2) \\
          &= u'(c_2) \quad \text{if } \beta (1 + r) = 1
\end{align*}
\end{document}
```

</details>

## Related pages

- Single formulas and symbols: [1.8 How do I write a formula?](lesson-1.8-write-a-formula.md)
- The same `&` and `\\` in tables: [1.10 How do I make a table?](lesson-1.10-make-a-table.md)
- A formula is too long for the page: [2.6 What if it does not fit?](lesson-2.6-too-wide.md)
- Propositions and proofs: [3.1 How do I write hypotheses, propositions and proofs?](lesson-3.1-propositions-and-proofs.md)
