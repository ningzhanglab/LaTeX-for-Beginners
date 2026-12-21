---
title: "Part 3. Math from Zero: Syntax You Will Reuse"
---

[Learn](index.md) / Handbook

# Part 3. Math from Zero: Syntax You Will Reuse

*Inline and display math, subscripts, Greek letters, fractions, sums, derivatives, matrices.*

This page follows Part 3 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=16). Source code is shown here; the PDF shows what it compiles to.

## 14. Math Mode: The Most Important Distinction {#math-mode-the-most-important-distinction}

[PDF page 16](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=16)

LaTeX treats text and mathematics differently.

### Inline math

**What you type**

~~~latex
The coefficient of interest is $\beta$.
~~~

**What appears in the PDF** · [page 16](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=16)

The coefficient of interest is \(\beta\).

Use inline math for short expressions inside a sentence.

### Displayed math

**What you type**

~~~latex
\[
y_i = \alpha + \beta x_i + \varepsilon_i.
\]
~~~

**What appears in the PDF** · [page 16](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=16)

$$
y_i = \alpha + \beta x_i + \varepsilon_i.
$$

!!! warning "Common mistake"
    Do not write math commands such as `\beta` in ordinary text mode. Write `$\beta$`.

## 15. Subscripts and Superscripts {#subscripts-and-superscripts}

[PDF page 17](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=17)

**What you type**

~~~latex
$x_i$
$x_{it}$
$x^2$
$x^{10}$
$x_{it}^2$
~~~

**What appears in the PDF** · [page 17](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=17)

\(x_i\),  \(x_{it}\),  \(x^2\),  \(x^{10}\),  \(x_{it}^2\).

Use braces whenever the subscript or superscript contains more than one token.

!!! warning "Common mistake"
    `x_it` does not mean \(x_{it}\). Write `x_{it}`.

## 16. Greek Letters {#greek-letters}

[PDF page 17](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=17)

| Source | Result | Source | Result |
|---|---|---|---|
| `\alpha` | \(\alpha\) | `\beta` | \(\beta\) |
| `\gamma` | \(\gamma\) | `\delta` | \(\delta\) |
| `\epsilon` | \(\epsilon\) | `\varepsilon` | \(\varepsilon\) |
| `\theta` | \(\theta\) | `\lambda` | \(\lambda\) |
| `\mu` | \(\mu\) | `\pi` | \(\pi\) |
| `\rho` | \(\rho\) | `\sigma` | \(\sigma\) |
| `\phi` | \(\phi\) | `\omega` | \(\omega\) |
| `\Delta` | \(\Delta\) | `\Sigma` | \(\Sigma\) |

## 17. Fractions, Roots, Parentheses, and Brackets {#fractions-roots-parentheses-and-brackets}

[PDF page 17](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=17)

**What you type**

~~~latex
$\frac{a}{b}$
$\sqrt{x}$
$\sqrt[3]{x}$
~~~

**What appears in the PDF** · [page 17](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=17)

\(\frac{a}{b}\),  \(\sqrt{x}\),  \(\sqrt[3]{x}\).

For tall expressions, use automatically sized delimiters:

**What you type**

~~~latex
\[
\left( \frac{a+b}{c} \right)
\qquad
\left[ \frac{a+b}{c} \right]
\]
~~~

**What appears in the PDF** · [page 17](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=17)

$$
\left( \frac{a+b}{c} \right)
\qquad
\left[ \frac{a+b}{c} \right].
$$

Literal curly braces inside math need backslashes:

**What you type**

~~~latex
\[
\left\{x \in \mathbb{R}: x>0\right\}
\]
~~~

**What appears in the PDF** · [page 17](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=17)

$$
\left\{x \in \mathbb{R}: x>0\right\}.
$$

## 18. Common Mathematical Symbols {#common-mathematical-symbols}

[PDF page 18](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=18)

| Source | Result | Meaning | Source | Result | Meaning |
|---|---|---|---|---|---|
| `\le` | \(\le\) | less/equal | `\ge` | \(\ge\) | greater/equal |
| `\neq` | \(\neq\) | not equal | `\approx` | \(\approx\) | approximately |
| `\in` | \(\in\) | belongs to | `\notin` | \(\notin\) | not in |
| `\infty` | \(\infty\) | infinity | `\pm` | \(\pm\) | plus/minus |
| `\to` | \(\to\) | tends/goes to | `\implies` | \(\implies\) | implies |
| `\times` | \(\times\) | multiplication | `\cdot` | \(\cdot\) | centered dot |

## 19. Sums, Products, Integrals, and Limits {#sums-products-integrals-and-limits}

[PDF page 18](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=18)

**What you type**

~~~latex
\[
\sum_{i=1}^{n} x_i
\qquad
\prod_{i=1}^{n} x_i
\]

\[
\int_a^b f(x)\,\mathrm{d}x
\qquad
\lim_{n\to\infty} a_n
\]
~~~

**What appears in the PDF** · [page 18](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=18)

$$
\sum_{i=1}^{n}x_i
\qquad
\prod_{i=1}^{n}x_i
$$

$$
\int_a^b f(x)\,\mathrm{d}x
\qquad
\lim_{n\to\infty}a_n.
$$

The pattern is reusable: `_{lower}` puts something below, and `^{upper}` puts something above.

## 20. Derivatives and Partial Derivatives {#derivatives-and-partial-derivatives}

[PDF page 19](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=19)

**What you type**

~~~latex
\[
\frac{\mathrm{d}y}{\mathrm{d}x}
\qquad
\frac{\partial f}{\partial x}
\qquad
\frac{\partial^2 f}{\partial x^2}
\]
~~~

**What appears in the PDF** · [page 19](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=19)

$$
\frac{\mathrm{d}y}{\mathrm{d}x}
\qquad
\frac{\partial f}{\partial x}
\qquad
\frac{\partial^2 f}{\partial x^2}.
$$

## 21. Math Operators: Use Commands Instead of Italic Letters {#math-operators-use-commands-instead-of-italic-letters}

[PDF page 19](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=19)

Commands such as `\log`, `\ln`, `\exp`, `\max`, and `\min` give proper operator spacing.

**What you type**

~~~latex
\[
\log x,\quad \ln x,\quad \exp(x),\quad
\max_x f(x)
\]
~~~

**What appears in the PDF** · [page 19](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=19)

$$
\log x,\quad \ln x,\quad \exp(x),\quad \max_x f(x).
$$

!!! warning "Common mistake"
    Writing `max` directly in math produces italic letters \(max\), not the mathematical operator \(\max\).

## 22. Expectations, Probability, Variance, and Covariance {#expectations-probability-variance-and-covariance}

[PDF page 19](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=19)

**What you type**

~~~latex
\[
\mathbb{E}[Y\mid X]
\qquad
\mathbb{P}(A)
\qquad
\operatorname{Var}(X)
\qquad
\operatorname{Cov}(X,Y)
\]
~~~

**What appears in the PDF** · [page 19](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=19)

$$
\mathbb{E}[Y\mid X]
\qquad
\mathbb{P}(A)
\qquad
\operatorname{Var}(X)
\qquad
\operatorname{Cov}(X,Y).
$$

If you use these constantly, define shortcuts in the preamble:

~~~latex
\newcommand{\E}{\mathbb{E}}
\newcommand{\Prob}{\mathbb{P}}
\newcommand{\Var}{\operatorname{Var}}
\newcommand{\Cov}{\operatorname{Cov}}
~~~

Then `\E[Y\mid X]` produces \(\E[Y\mid X]\).

## 23. Hats, Bars, Tildes, Stars, and Bold Symbols {#hats-bars-tildes-stars-and-bold-symbols}

[PDF page 20](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=20)

| Source | Result | Typical reading | Comment |
|---|---|---|---|
| `\hat{\beta}` | \(\hat\beta\) | beta hat | estimate or fitted quantity |
| `\bar{x}` | \(\bar x\) | x bar | average / transformed notation |
| `\tilde{x}` | \(\tilde x\) | x tilde | transformed/alternative variable |
| `x\^*` | \(x^*\) | x star | optimum/equilibrium/etc. |
| `\mathbf{x}` | \(\mathbf{x}\) | bold x | vector/matrix notation |
| `\bm{\beta}` | \(\bm{\beta}\) | bold beta | bold Greek symbol |

## 24. Matrices and Vectors {#matrices-and-vectors}

[PDF page 20](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=20)

**What you type**

~~~latex
\[
\mathbf{x}=
\begin{pmatrix}
x_1\\
x_2\\
x_3
\end{pmatrix}
\qquad
A=
\begin{pmatrix}
a_{11} & a_{12}\\
a_{21} & a_{22}
\end{pmatrix}
\]
~~~

**What appears in the PDF** · [page 20](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=20)

$$
\mathbf{x}=
\begin{pmatrix}
x_1\\x_2\\x_3
\end{pmatrix}
\qquad
A=
\begin{pmatrix}
a_{11} & a_{12}\\a_{21} & a_{22}
\end{pmatrix}.
$$

Inside matrices, `&` separates columns and `\\` ends a row.

## 25. Cases and Text Inside Math {#cases-and-text-inside-math}

[PDF page 21](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=21)

**What you type**

~~~latex
\[
D_i=
\begin{cases}
1, & \text{if unit $i$ is treated},\\
0, & \text{otherwise}.
\end{cases}
\]
~~~

**What appears in the PDF** · [page 21](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=21)

$$
D_i=
\begin{cases}
1, & \text{if unit $i$ is treated},\\
0, & \text{otherwise}.
\end{cases}
$$

Use `\text{...}` for ordinary words inside math mode.

---

[← Part 2](part-02.md) · [All parts](index.md#handbook) · [Part 4 →](part-04.md)
