# Math symbols

*Draft for review. Not published.*

Find the symbol and copy the code. Put it between `$ $`, or inside a formula such as `equation`. How formulas work: [1.8 How do I write a formula?](lesson-1.8-write-a-formula.md)

**Jump to:** [Greek letters](#greek-letters) · [Marks on letters](#marks-on-letters) · [Compare](#compare) · [Calculate](#calculate) · [Statistics](#statistics) · [Optimization](#optimization) · [Sets and logic](#sets-and-logic) · [Arrows](#arrows) · [Brackets, dots and spaces](#brackets-dots-and-spaces) · [Easily confused](#easily-confused)

## Before you start

These two lines in the preamble are enough for the whole page:

```latex
\usepackage{amsmath}
\usepackage{amssymb}
```

## Greek letters

| Small | Write | Small | Write | Capital | Write |
| --- | --- | --- | --- | --- | --- |
| $\alpha$ | `\alpha` | $\nu$ | `\nu` | $\Gamma$ | `\Gamma` |
| $\beta$ | `\beta` | $\xi$ | `\xi` | $\Delta$ | `\Delta` |
| $\gamma$ | `\gamma` | $\pi$ | `\pi` | $\Theta$ | `\Theta` |
| $\delta$ | `\delta` | $\rho$ | `\rho` | $\Lambda$ | `\Lambda` |
| $\varepsilon$ | `\varepsilon` | $\sigma$ | `\sigma` | $\Pi$ | `\Pi` |
| $\zeta$ | `\zeta` | $\tau$ | `\tau` | $\Sigma$ | `\Sigma` |
| $\eta$ | `\eta` | $\phi$ | `\phi` | $\Phi$ | `\Phi` |
| $\theta$ | `\theta` | $\varphi$ | `\varphi` | $\Psi$ | `\Psi` |
| $\kappa$ | `\kappa` | $\chi$ | `\chi` | $\Omega$ | `\Omega` |
| $\lambda$ | `\lambda` | $\psi$ | `\psi` | | |
| $\mu$ | `\mu` | $\omega$ | `\omega` | | |

A capital alpha looks like the ordinary letter A, so it has no command. The same goes for the other capitals that are missing here.

## Marks on letters

| You want | Write | Often means |
| --- | --- | --- |
| $\hat{\beta}$ | `\hat{\beta}` | An estimate |
| $\bar{x}$ | `\bar{x}` | A mean |
| $\tilde{y}$ | `\tilde{y}` | A changed version of *y* |
| $\dot{k}$ | `\dot{k}` | Change over time |
| $x^{*}$ | `x^{*}` | The best choice |
| $x'$ | `x'` | A derivative, or "turned on its side" |
| $X^{\top}$ | `X^{\top}` | A matrix turned on its side |
| $\widehat{wage}$ | `\widehat{wage}` | A hat over several letters |
| $\overline{xy}$ | `\overline{xy}` | A bar over several letters |
| $\mathbf{X}$ | `\mathbf{X}` | A matrix |
| $\boldsymbol{\beta}$ | `\boldsymbol{\beta}` | A vector, with a Greek letter |
| $\mathcal{L}$ | `\mathcal{L}` | A Lagrangian, a likelihood |

## Compare

| You want | Write | You want | Write |
| --- | --- | --- | --- |
| $=$ | `=` | $\neq$ | `\neq` |
| $<$ | `<` | $>$ | `>` |
| $\leq$ | `\leq` | $\geq$ | `\geq` |
| $\ll$ | `\ll` | $\gg$ | `\gg` |
| $\approx$ | `\approx` | $\equiv$ | `\equiv` |
| $\sim$ | `\sim` | $\propto$ | `\propto` |
| $\succ$ | `\succ` | $\succsim$ | `\succsim` |

$\succ$ and $\succsim$ are for preferences: *x* is better than *y*, or at least as good.

## Calculate

| You want | Write |
| --- | --- |
| $a \times b$ | `a \times b` |
| $a \cdot b$ | `a \cdot b` |
| $\pm 1.96$ | `\pm 1.96` |
| $\frac{a}{b}$ | `\frac{a}{b}` |
| $\sqrt{n}$, $\sqrt[3]{n}$ | `\sqrt{n}`, `\sqrt[3]{n}` |
| $\sum_{i=1}^{n} x_i$ | `\sum_{i=1}^{n} x_i` |
| $\prod_{i=1}^{n} p_i$ | `\prod_{i=1}^{n} p_i` |
| $\int_0^1 f(x) \, dx$ | `\int_0^1 f(x) \, dx` |
| $\ln x$, $\log x$, $\exp(x)$ | `\ln x`, `\log x`, `\exp(x)` |
| $\frac{dy}{dx}$ | `\frac{dy}{dx}` |
| $\frac{\partial u}{\partial c}$ | `\frac{\partial u}{\partial c}` |
| $\lim_{n \to \infty}$ | `\lim_{n \to \infty}` |
| $\infty$ | `\infty` |

## Statistics

| You want | Write |
| --- | --- |
| $\mathbb{E}[y \mid x]$ | `\mathbb{E}[y \mid x]` |
| $\Pr(y = 1)$ | `\Pr(y = 1)` |
| $\operatorname{Var}(x)$, $\operatorname{Cov}(x, y)$ | `\operatorname{Var}(x)`, `\operatorname{Cov}(x, y)` |
| $\operatorname{se}(\hat{\beta})$ | `\operatorname{se}(\hat{\beta})` |
| $x \sim \mathcal{N}(0, \sigma^2)$ | `x \sim \mathcal{N}(0, \sigma^2)` |
| $H_0\colon \beta = 0$ | `H_0\colon \beta = 0` |
| $R^2$ | `R^2` |
| $\chi^2$ | `\chi^2` |
| $\hat{\beta} \xrightarrow{p} \beta$ | `\hat{\beta} \xrightarrow{p} \beta` |
| $y \perp x$ | `y \perp x` |
| $y \perp\!\!\!\perp x$ (independent) | `y \perp\!\!\!\perp x` |
| $\mathbf{1}\{x > 0\}$ (1 if true, 0 if not) | `\mathbf{1}\{x > 0\}` |
| $Y_i(1) - Y_i(0)$ | `Y_i(1) - Y_i(0)` |

Do you need one of these often? Make [your own command](lesson-2.7-your-own-commands.md).

## Optimization

| You want | Write |
| --- | --- |
| $\max_{x} u(x)$ | `\max_{x} u(x)` |
| $\min_{x} c(x)$ | `\min_{x} c(x)` |
| $\operatorname*{arg\,max}_{x} u(x)$ | `\operatorname*{arg\,max}_{x} u(x)` |
| $\text{s.t.}$ | `\text{s.t.}` |
| $\nabla f$ | `\nabla f` |

In a sentence, the *x* stands beside "max". On its own line, it stands below.

## Sets and logic

| You want | Write | You want | Write |
| --- | --- | --- | --- |
| $\in$ | `\in` | $\notin$ | `\notin` |
| $\subset$ | `\subset` | $\subseteq$ | `\subseteq` |
| $\cup$ | `\cup` | $\cap$ | `\cap` |
| $\emptyset$ | `\emptyset` | $\mathbb{R}$ | `\mathbb{R}` |
| $\forall$ | `\forall` | $\exists$ | `\exists` |
| $\neg$ | `\neg` | $\setminus$ | `\setminus` |

## Arrows

| You want | Write | You want | Write |
| --- | --- | --- | --- |
| $\to$ | `\to` | $\Rightarrow$ | `\Rightarrow` |
| $\leftarrow$ | `\leftarrow` | $\Leftrightarrow$ | `\Leftrightarrow` |
| $\uparrow$ | `\uparrow` | $\downarrow$ | `\downarrow` |
| $\mapsto$ | `\mapsto` | $\longrightarrow$ | `\longrightarrow` |

## Brackets, dots and spaces

| You want | Write |
| --- | --- |
| $\{a, b\}$ | `\{a, b\}` |
| $\lvert x \rvert$ | `\lvert x \rvert` |
| $\lVert x \rVert$ | `\lVert x \rVert` |
| $\left( \frac{a}{b} \right)$: brackets that grow | `\left( \frac{a}{b} \right)` |
| $x_1, \ldots, x_n$ | `x_1, \ldots, x_n` |
| $x_1 + \cdots + x_n$ | `x_1 + \cdots + x_n` |
| $\vdots$, $\ddots$ (in a matrix) | `\vdots`, `\ddots` |
| A small space, a wide space | `a \, b`, `a \quad b` |

## Easily confused

| Not the same | Use |
| --- | --- |
| $\varepsilon$ and $\in$ | `\varepsilon` is an error term. `\in` means "is in" |
| $\varepsilon$ and $\epsilon$ | Both are epsilon. Choose one and keep it |
| $\Sigma$ and $\sum$ | `\Sigma` is a letter, such as a covariance matrix. `\sum` adds up |
| $\Pi$ and $\prod$ | `\Pi` is a letter, such as profit. `\prod` multiplies |
| $\mu$ and $u$ | `\mu` is Greek, `u` is an ordinary letter |
| $\nu$ and $v$ | `\nu` is Greek, `v` is an ordinary letter |
| $x$ and $\times$ | `\times` multiplies |
| $log x$ and $\log x$ | `\log` is a word. `log` is *l* times *o* times *g* |

## Not here?

- **Draw it:** [Detexify](https://detexify.kirelabs.org/classify.html) shows the commands for a symbol that you draw with the mouse. If it names a package, add the package.
- **Message `Undefined control sequence.`?** Add the two packages at the top of this page.
- **Did you paste the symbol itself,** such as ≤? LaTeX may stop. Write the command instead.
