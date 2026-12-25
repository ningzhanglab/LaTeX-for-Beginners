# 3.1 How do I write hypotheses, propositions and proofs?

*Draft for review. Not published.*

**In short:** make each type once in the preamble with `\newtheorem`. After that, LaTeX numbers it, and you refer to it by name.

## Ready to use

```latex
\documentclass{article}
\usepackage{amsmath}
\usepackage{amsthm}

\newtheorem{proposition}{Proposition}
\newtheorem{hypothesis}{Hypothesis}
\theoremstyle{definition}
\newtheorem{assumption}{Assumption}

\begin{document}

\begin{assumption}
\label{as:utility}
Utility is $u(x, y) = a \ln x + (1 - a) \ln y$, with $0 < a < 1$.
Prices $p$ and $q$ and income $m$ are positive.
\end{assumption}

\begin{proposition}[Constant shares]
\label{prop:shares}
Under Assumption~\ref{as:utility}, the consumer spends the
share $a$ of income on $x$.
\end{proposition}

\begin{proof}
At the best choice, $a / x = \lambda p$ and
$(1 - a) / y = \lambda q$. So $p x = a / \lambda$ and
$q y = (1 - a) / \lambda$. The two add up to income, which
gives $1 / \lambda = m$. Therefore $p x = a m$.
\end{proof}

Proposition~\ref{prop:shares} gives us something to test.

\begin{hypothesis}
\label{hyp:food}
The share of income spent on food does not depend on income.
\end{hypothesis}

\end{document}
```

**You should see:**

![Assumption 1, Proposition 1 with the title Constant shares, a proof that ends with a small square, and Hypothesis 1.](images/3.1.png)

| Copy as it is | Change |
| --- | --- |
| `\usepackage{amsthm}` | The types you need |
| `\newtheorem{ }{ }` | First the name you type, then the word that is printed |
| `\begin{proof}` ... `\end{proof}` | The text inside |

The square at the end of the proof comes by itself.

## Choose how it is numbered

| You want | Write |
| --- | --- |
| Proposition 1, 2, 3 | `\newtheorem{proposition}{Proposition}` |
| Proposition 2.1 in section 2 | `\newtheorem{proposition}{Proposition}[section]` |
| Lemma 1, Proposition 2: one list for both | `\newtheorem{lemma}[proposition]{Lemma}` |
| No number | `\newtheorem*{remark}{Remark}` |
| Upright text instead of slanted | `\theoremstyle{definition}` above the `\newtheorem` line |

The text of a proposition is slanted. Definitions and assumptions are usually upright.

## Hypotheses 1a and 1b

Common in management, politics and psychology. Add to the preamble:

```latex
\newtheorem{subhypothesis}{Hypothesis}[hypothesis]
\renewcommand{\thesubhypothesis}{\thehypothesis\alph{subhypothesis}}
```

In the text, state Hypothesis 1 first. The parts then become 1a and 1b:

```latex
\begin{hypothesis}
Training raises pay.
\end{hypothesis}
\begin{subhypothesis}
\label{hyp:young}
The increase is larger for young workers.
\end{subhypothesis}
```

`Hypothesis~\ref{hyp:young}` prints "Hypothesis 1a".

## Put a proof in the appendix

Say which result it belongs to, in square brackets:

```latex
\begin{proof}[Proof of Proposition~\ref{prop:shares}]
...
\end{proof}
```

## Long formulas in a proof

- Break the formula at each step with `align*`: [1.9](lesson-1.9-derivations-and-matrices.md).
- `\allowdisplaybreaks` in the preamble lets a long derivation continue on the next page.
- If the proof ends with a formula, write `\qedhere` at the end of its last line. Otherwise, the square stands alone on a new line.

```latex
\begin{proof}
Adding up gives
\[
  p x = a m . \qedhere
\]
\end{proof}
```

## Why it works

> **Rule 7. Name it first, then use the name.** `\newtheorem` makes the name `proposition`. Then `\begin{proposition}` works.

`\label` and `\ref` work as for tables. If you add a proposition at the beginning, all later numbers move, and all references move with them.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Environment proposition undefined.` | There is no `\newtheorem` line for it | Add the line to the preamble |
| `Environment proof undefined.` | `amsthm` is missing | `\usepackage{amsthm}` |
| `Command \proposition already defined.` | The name is made twice, perhaps by the journal's own file | Delete your line |
| `Command \proof already defined.` | `amsthm` has `proof` already | Don't make your own |
| `Undefined control sequence.` at `\theoremstyle` | `amsthm` is missing, or loaded too late | Load it above this line |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| References are wrong after an edit | The numbers were typed by hand | `\label` and `\ref` |
| The title in brackets breaks off early | There is a `]` inside the title | Put braces around the whole title: `[{See [1]}]` |
| Assumptions are slanted | `\theoremstyle{definition}` comes after the `\newtheorem` line | Move it above |
| The square stands alone below a formula | The proof ends with a formula | `\qedhere` |

## Practice (optional)

**1. Read.** What numbers do these get: a proposition, a lemma, a proposition?

```latex
\newtheorem{proposition}{Proposition}
\newtheorem{lemma}[proposition]{Lemma}
```

<details>
<summary>Solution 1</summary>

Proposition 1, Lemma 2, Proposition 3. `[proposition]` in the middle means: use the same list.

</details>

**2. Fix.** There are two mistakes.

```latex
\documentclass{article}
\newtheorem{proposition}{Proposition}
\begin{document}
\begin{proposition}
\label{prop:one}
Demand falls when the price rises.
\end{proposition}
\begin{proof}
See Proposition~\ref{prop:1}.
\end{proof}
\end{document}
```

<details>
<summary>Solution 2</summary>

- `proof` needs `\usepackage{amsthm}`.
- The name is `prop:one`, not `prop:1`. Otherwise you see `??`.

(And a proof should not refer to the result that it proves!)

</details>

**3. Write.** Make a type "Definition" with upright text and numbers such as 1.1. Define *real income* as $m / p$.

<details>
<summary>Solution 3</summary>

In the preamble, with `amsthm`:

```latex
\theoremstyle{definition}
\newtheorem{definition}{Definition}[section]
```

In the text, inside a section:

```latex
\begin{definition}
\emph{Real income} is $m / p$.
\end{definition}
```

</details>

## Related pages

- [1.9 How do I write derivations, cases and matrices?](lesson-1.9-derivations-and-matrices.md)
- [2.7 How do I make my own commands?](lesson-2.7-your-own-commands.md)
- [3.3 How do I number an appendix?](lesson-3.3-number-an-appendix.md)
