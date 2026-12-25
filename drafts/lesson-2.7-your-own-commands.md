# 2.7 How do I make my own commands?

*Draft for review. Not published.*

**In short:** write `\newcommand{\name}{what it prints}` in the preamble. After that, `\name` works like any other command.

## Ready to use

```latex
\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\newcommand{\gdp}{GDP per person}
\newcommand{\E}{\mathbb{E}}
\newcommand{\bhat}{\hat{\beta}}
\newcommand{\pd}[2]{\frac{\partial #1}{\partial #2}}
\DeclareMathOperator{\Var}{Var}

\begin{document}
We use \gdp{} in 142 countries.
The estimate is $\bhat$, with $\E[\bhat] = \beta$
and variance $\Var(\bhat)$. At the best choice,
\[
  \pd{u}{c} = \lambda p .
\]
\end{document}
```

**You should see:**

![A sentence with GDP per person in 142 countries, the estimate beta-hat, its expected value and variance, and a formula with a partial derivative.](images/2.7.png)

| Copy as it is | Change |
| --- | --- |
| `\newcommand{ }{ }` | The name in the first pair of braces |
| `\DeclareMathOperator{ }{ }` | What it prints, in the second pair |

## When is it worth it?

| Good reasons | Example |
| --- | --- |
| You write it often | `\E` instead of `\mathbb{E}` |
| It may change | `\gdp`: rename the variable everywhere at once |
| It must look the same everywhere | `\Var` |

**Don't make a command for everything.** Your coauthors have to learn each one. Five are helpful, fifty are not.

## Commands with an input

```latex
\newcommand{\pd}[2]{\frac{\partial #1}{\partial #2}}
```

| Part | Meaning |
| --- | --- |
| `\pd` | The name |
| `[2]` | It takes two inputs |
| `#1`, `#2` | The first input goes here, the second goes there |

So `\pd{u}{c}` puts `u` above and `c` below.

**See it happen.** LaTeX only replaces text:

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>What becomes of \pd{u}{c}?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">\newcommand{\pd}[2]{\frac{\partial #1}{\partial #2}}</button><button type="button">\pd{u}{c}</button></div>
<ol class="stack"><li data-line="0"><p>LaTeX learns the name and prints nothing.</p><div class="vars"><div><small>#1</small><b>–</b></div><div><small>#2</small><b>–</b></div></div><span class="out">nothing yet</span></li>
<li data-line="1"><p>It finds the name. The first pair of braces is <code>#1</code>.</p><div class="vars"><div class="hot"><small>#1</small><b>u</b></div><div><small>#2</small><b>–</b></div></div><span class="out">\frac{\partial u}{\partial #2}</span></li>
<li data-line="1"><p>The second pair is <code>#2</code>.</p><div class="vars"><div><small>#1</small><b>u</b></div><div class="hot"><small>#2</small><b>c</b></div></div><span class="out">\frac{\partial u}{\partial c}</span></li>
<li data-line="1"><p>Now LaTeX reads the result as if you had typed it: ∂u above ∂c.</p><div class="vars"><div><small>#1</small><b>u</b></div><div><small>#2</small><b>c</b></div></div><span class="out">\frac{\partial u}{\partial c}</span></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Next step</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

## Read somebody else's commands

You find `\ols` in a paper, and you can't find it anywhere on the web. It is probably the author's own.

1. Search the file for `{\ols}`.
2. Not there? Look in the files that the preamble reads with `\input`, and in files that end in `.sty`.
3. Replace each `#1` in your head by what stands in the braces.

| You see | It means |
| --- | --- |
| `\newcommand` | A new command. An error, if the name exists |
| `\renewcommand` | Replaces a command that exists |
| `\providecommand` | A new command, but only if the name is still free |
| `\def\name{...}` | An older way. It replaces an existing command **without any warning** |
| `\newenvironment` | The same idea for `\begin` and `\end` |

## Why it works

> **Rule 2. A backslash starts a command.** You can add commands of your own.

LaTeX replaces the name by its content and then reads on. So all the other rules still apply to the content. `\bhat` contains math, so you must write `$\bhat$`.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Command \beta already defined.` | The name is taken | Choose another name. Don't use `\renewcommand` to get around it |
| `Undefined control sequence.` | You use the command before the line that makes it | Put all `\newcommand` lines in the preamble |
| `\hat allowed only in math mode.` | The content is math, but you are in ordinary text | `$\bhat$` |
| `Missing \begin{document}.` at `\newcommand` | The name contains a number, or has no backslash | Letters only: `\modelone`, not `\model1` |
| `Illegal parameter number in definition` | There is a `#1`, but no `[1]` | `\newcommand{\pd}[2]{...}` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| "GDP per personin 142 countries" | LaTeX uses the space to find the end of the name | `\gdp{}` |
| A symbol has changed everywhere | A `\renewcommand` or `\def` has replaced a command | Search the preamble for it, and use another name |

## Practice (optional)

**1. Read.** What does `$\ci{0.1}{0.5}$` print?

```latex
\newcommand{\ci}[2]{[#1,\, #2]}
```

<details>
<summary>Solution 1</summary>

[0.1, 0.5]. The first input goes to `#1` and the second to `#2`.

</details>

**2. Fix.** There are two mistakes.

```latex
\documentclass{article}
\newcommand{\beta1}{\beta_1}
\begin{document}
The effect is \beta1.
\end{document}
```

<details>
<summary>Solution 2</summary>

- A name has only letters, and `\beta` is taken. Use `\newcommand{\betaone}{\beta_1}`.
- The content is math: `$\betaone$`.

</details>

**3. Write.** Make a command `\Cov` that prints "Cov" in upright letters. Use it for the covariance of $x$ and $y$.

<details>
<summary>Solution 3</summary>

In the preamble, with `amsmath`: `\DeclareMathOperator{\Cov}{Cov}`. In the text: `$\Cov(x, y)$`.

</details>

## Related pages

- [1.2 How do I read one command?](lesson-1.2-read-a-command.md)
- [2.1 What are all those lines at the top?](lesson-2.1-read-a-preamble.md)
- Numbers that update themselves: [2.4 Can my tables update themselves?](lesson-2.4-tables-from-software.md)
