# 1.8 How do I write a formula?

*Draft for review. Not published.*

**In short:** inside a sentence, put math between two dollar signs: `$x_{it}$`. For a formula on its own line with a number, use `equation`.

## Ready to use

```latex
\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}
\begin{document}
Our model is
\begin{equation}
  y_{it} = \alpha + \beta x_{it} + \varepsilon_{it},
\end{equation}
where $y_{it}$ is life expectancy in country $i$ and year $t$.
\end{document}
```

**You should see:**

![The words Our model is, then a centered regression equation numbered 1, then a sentence that explains y i t.](images/1.8-model.png)

| Copy as it is | Change |
| --- | --- |
| `\begin{equation}` and `\end{equation}` | The formula between them |
| The two `$` signs | What stands between them |
| The two `\usepackage` lines | Nothing. Keep them in every paper with formulas |

Now look closely at one part of the formula, `\beta x_{it}`:

<div data-econ-kit>
<div class="work" data-walk><p class="lab">Select a piece to see what it does</p>
<div class="tokens"><button class="token" data-explain="The Greek letter beta: a backslash and the name of the letter. The space after it ends the name. It does not appear on the page.">\beta </button><button class="token" data-explain="An ordinary letter. In math it is printed in italics, as a variable.">x</button><button class="token" data-explain="Lower what comes next. Use ^ to raise it instead.">_</button><button class="token" data-explain="The braces keep i and t together, so both are lowered. The braces themselves are not printed.">{it}</button></div>
<p class="explain" aria-live="polite"></p></div>
</div>

## Why it works

LaTeX has two states, **text** and **math**. In text, letters form words. In math, each letter is a variable, and `_` and `^` lower and raise what follows. A `$` switches math on, and the next `$` switches it off. `equation` switches it on and off for you, so don't put `$` inside it.

> **Rule 5. Text and math are two states.** Use `_`, `^` and Greek letters only in math.

`_` and `^` act on **one thing** only. Braces turn several letters into one thing:

| You write | You get |
| --- | --- |
| `$x_it$` | $x_it$ |
| `$x_{it}$` | $x_{it}$ |
| `$x^10$` | $x^10$ |
| `$x^{10}$` | $x^{10}$ |

**Now you.** Write the left and right side of a regression model:

<div data-econ-kit>
<div class="play" data-fill data-tool="LaTeX">
<div class="hd"><p class="kind">Fill in</p><b>y with a lowered it equals beta times x</b></div>
<div class="bd"><form autocomplete="off" class="needjs"><div class="fill"><span>$y</span><label class="slot s"><small>lower</small><input type="text" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false"></label><label class="slot"><small>what</small><input type="text" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false"></label><span> = </span><label class="slot"><small>letter</small><input type="text" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false"></label><span> x_{it}$</span></div><div class="chips"></div>
<div class="btns"><button class="btn main">Check</button><button type="button" class="btn quiet">Give me a hint</button><button type="button" class="btn" hidden>Next question</button></div></form><div class="fb" aria-live="polite"></div><p class="nojs">Answer: <code>$y_{it} = \beta x_{it}$</code></p><script type="application/json">[{"task": "y with a lowered it equals beta times x", "hint": "One sign lowers. Braces keep two letters together. Greek letters are commands.", "blanks": [{"what": "a sign", "answer": "_", "chips": ["_", "^", "-"], "wrong": {"^": ["This raises the letters.", "`^` is for powers, such as `x^2`."], "-": ["This is a minus sign.", "It prints y minus i times t. Look for the sign that sits low on the line."]}}, {"what": "the letters to lower", "answer": "{it}", "chips": ["{it}", "it", "(it)"], "wrong": {"it": ["Only the i is lowered.", "`_` acts on one thing. Without braces, the t stands on the line again. There is no error."], "(it)": ["Only the opening parenthesis is lowered.", "Parentheses are printed. Braces are not, and they keep the letters together."]}}, {"what": "a Greek letter", "answer": "\\beta", "chips": ["beta", "\\beta", "/beta"], "wrong": {"beta": ["This prints the four letters b, e, t and a.", "A Greek letter is a command, so it starts with a backslash."], "/beta": ["This is the wrong slash.", "It prints a slash and four letters. Commands start with a backslash."]}}], "yes": "Both letters are lowered, and beta is a Greek letter."}]</script></div>
</div>
</div>

## In a sentence, or on its own line?

| You want | Write |
| --- | --- |
| A symbol or short formula in a sentence | `$ ... $` |
| Its own line, with a number | `\begin{equation} ... \end{equation}` |
| Its own line, without a number | `\[ ... \]` |
| Several lines, lined up at the equals sign | See [1.9](lesson-1.9-derivations-and-matrices.md) |

Number a formula if you refer to it later.

## Look up what you need

The most common ones are here. All others: [Math symbols](lookup-symbols.md).

Put these inside `$ $`, `\[ \]` or `equation`.

### Variables and parameters

| You want | Write |
| --- | --- |
| $x_i^2$ | `x_i^2` |
| $\beta_1$ | `\beta_1` |
| $\hat{\beta}$ | `\hat{\beta}` |
| $\bar{x}$ | `\bar{x}` |
| $\Delta y$ | `\Delta y` |
| $\alpha, \beta, \gamma, \delta, \varepsilon, \theta, \lambda, \mu, \rho, \sigma$ | `\alpha, \beta, \gamma, \delta, \varepsilon, \theta, \lambda, \mu, \rho, \sigma` |

### Calculations

| You want | Write |
| --- | --- |
| $\frac{a}{b}$ | `\frac{a}{b}` |
| $\sqrt{n}$ | `\sqrt{n}` |
| $\sum_{i=1}^{n} x_i$ | `\sum_{i=1}^{n} x_i` |
| $\log y$ | `\log y` |
| $a \times b$ | `a \times b` |

### Statistics

| You want | Write |
| --- | --- |
| $\mathbb{E}[y \mid x]$ | `\mathbb{E}[y \mid x]` |
| $\operatorname{Var}(x)$ | `\operatorname{Var}(x)` |
| $H_0\colon \beta = 0$ | `H_0\colon \beta = 0` |
| $p < 0.05$ | `p < 0.05` |
| $\leq, \geq, \neq, \approx$ | `\leq, \geq, \neq, \approx` |

### Words inside a formula

In math, `wage` means *w* times *a* times *g* times *e*. Tell LaTeX that it is a word:

| You write | You get |
| --- | --- |
| `$wage_{it}$` | $wage_{it}$ |
| `$\text{wage}_{it}$` | $\text{wage}_{it}$ |

## A formula is part of the sentence

- **Punctuate it.** Put the comma or full stop inside `equation`, at the end of the formula.
- **Explain each new symbol** right after it: *where $y_{it}$ is life expectancy in country $i$ and year $t$.*
- **Don't leave a blank line after `\end{equation}`** if the sentence goes on. A blank line starts a new paragraph.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Missing $ inserted.` | `x_{it}` or `\beta` in ordinary text | Write `$x_{it}$` or `$\beta$` |
| `Missing $ inserted.`, and the line it names is empty | A `$` is not closed, or there is a blank line inside `equation` | Close the `$`, or delete the blank line |
| `Display math should end with $$.` | There is a `$` inside `equation` | Delete the `$` signs inside |
| `Undefined control sequence.` at `\text` | `amsmath` is missing | Add `\usepackage{amsmath}` |
| `Undefined control sequence.` at `\mathbb` | `amssymb` is missing | Add `\usepackage{amssymb}` |
| `Undefined control sequence.` at `\betax` | The space after `\beta` is missing | Write `\beta x` |
| `Double subscript.` | `x_i_t` lowers twice | Write `x_{it}` |
| `Unicode character β (U+03B2)` | A Greek letter was pasted in | Write `$\beta$` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Only the first letter is lowered | `x_it` has no braces | `x_{it}` |
| `p ¡ 0.05` | `<` is in ordinary text | `$p < 0.05$` |
| Words run together in italics | Two prices, `$5 to $6`, switched math on | `\$5 to \$6` |
| A short dash instead of a minus sign | `-1.45` is in ordinary text | `$-1.45$` |

## Practice (optional)

**1. Read.** Say this in words: `$\mathbb{E}[y \mid x] = \alpha + \beta x$`.

<details>
<summary>Solution 1</summary>

The expected value of *y*, given *x*, equals alpha plus beta times *x*.

</details>

**2. Fix.** One mistake below gives an error. Two others don't. Find all three.

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
The model is $wage_i = \alpha + \beta s_i + \varepsilon_i$,
where β is the effect of one more year of school $s_i$.
We reject $\beta = 0$, as p < 0.05.
\end{document}
```

<details>
<summary>Solution 2</summary>

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
The model is $\text{wage}_i = \alpha + \beta s_i + \varepsilon_i$,
where $\beta$ is the effect of one more year of school $s_i$.
We reject $\beta = 0$, as $p < 0.05$.
\end{document}
```

- The pasted `β` gives an error.
- `wage` without `\text` gives no error, but it looks like four variables.
- `p < 0.05` in text gives no error, but prints `p ¡ 0.05`.

</details>

**3. Write.** Write this formula with a number, and explain $w_i$ in the sentence after it:

$$\log(w_i) = \beta_0 + \beta_1 s_i + \beta_2 x_i^2 + u_i$$

<details>
<summary>Solution 3</summary>

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
\begin{equation}
  \log(w_i) = \beta_0 + \beta_1 s_i + \beta_2 x_i^2 + u_i,
\end{equation}
where $w_i$ is the hourly wage of person $i$.
\end{document}
```

</details>

## Related pages

- Several lines, cases or matrices: [1.9 How do I write derivations, cases and matrices?](lesson-1.9-derivations-and-matrices.md)
- Refer to a formula by its number: [1.12 How do I make numbers update themselves?](lesson-1.12-numbers.md)
- Any other error: [1.4 How do I find the cause of an error?](lesson-1.4-find-an-error.md)
