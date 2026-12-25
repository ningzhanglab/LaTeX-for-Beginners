# 1.2 How do I read one command?

*Draft for review. Not published.*

**In short:** a command starts with a backslash. Braces `{ }` hold what it works on. Square brackets `[ ]` hold optional settings.

## Try it once

```latex
\documentclass[12pt]{article}
\begin{document}
\section{Results}
Income \textbf{matters} in most countries.
\end{document}
```

**You should see:**

![A numbered heading, 1 Results, and the sentence Income matters in most countries, with the word matters in bold.](images/1.2.png)

| You write | Read it as |
| --- | --- |
| `\section{Results}` | Make a section heading out of "Results" |
| `\textbf{matters}` | Print "matters" in bold |

The first line of the file has all three parts:

<div data-econ-kit>
<div class="work" data-walk><p class="lab">Select a piece to see what it does</p>
<div class="tokens"><button class="token" data-explain="The command: choose the type of document. LaTeX fixed this name, so copy it exactly.">\documentclass</button><button class="token" data-explain="An optional setting: use 12-point letters. Leave it out and LaTeX uses 10-point letters.">[12pt]</button><button class="token" data-explain="What the command works on: the type. You choose from a list. Most papers and homework use article.">{article}</button></div>
<p class="explain" aria-live="polite"></p></div>
</div>

## Why it works

LaTeX prints ordinary words. The backslash tells it: this is not a word to print, it is something to do.

> **Rule 2. A backslash starts a command.** `{ }` holds what it works on, and `[ ]` holds optional settings.

## What do I copy, and what do I fill in?

| Kind of word | Examples | What you do |
| --- | --- | --- |
| **Fixed by LaTeX** | `\section`, `\textbf`, `width` | Copy exactly. Capital letters matter |
| **Chosen from a list** | `article`, `12pt`, `booktabs` | Use one that exists |
| **Yours: content** | `Results`, `my-chart.pdf` | Write your own |
| **Yours: names** | `tab:main` | Choose any name, then use the same one everywhere |

## Where do commands come from?

LaTeX knows several hundred commands. A **package** adds more. Load it in the preamble, above `\begin{document}`:

```latex
\usepackage{graphicx}
```

These five cover most papers:

| Package | Gives you |
| --- | --- |
| `amsmath` | More kinds of formulas, `\text` |
| `graphicx` | `\includegraphics` |
| `booktabs` | Clean table lines: `\toprule`, `\midrule`, `\bottomrule` |
| `geometry` | Page margins |
| `natbib` | Citations such as *Smith (2020)* |

## Two small surprises

- **A space after a command disappears.** `\LaTeX is` prints *LaTeXis*. Write `\LaTeX{} is`.
- **Without braces, a command takes only the next letter.** `\textbf Income` makes only the *I* bold. Write `\textbf{Income}`.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Undefined control sequence.` | The command is misspelled, or its package is missing | Check the spelling first, then look for the package |
| `Undefined control sequence.` at `\Section` | Capital letters matter | `\section` |
| ``File `artcle.cls' not found.`` | The document type is misspelled | `article` |
| ``File `bookstabs.sty' not found.`` | The package name is misspelled, or the package is not installed | `booktabs`; if the spelling is right, install it |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| `sectionResults` | The backslash is missing | `\section{Results}` |
| The letters stay the same size | `13pt` is not on the list for `article`, so LaTeX ignores it | Use `10pt`, `11pt` or `12pt` |

## Practice (optional)

**1. Read.** What does this line do? Which parts could you change?

```latex
\usepackage[margin=1in]{geometry}
```

<details>
<summary>Solution 1</summary>

It loads the package `geometry` with one setting: margins of one inch. You could change `1in`, for example to `2.5cm`. The words `\usepackage`, `margin` and `geometry` are fixed.

</details>

**2. Fix.** This file gives one error and one silent mistake. Find both.

```latex
\documentclass{article}
\begin{document}
\Section{Data}
We study emph{all} countries.
\end{document}
```

<details>
<summary>Solution 2</summary>

`\Section` gives the error: write `\section`. The silent one is `emph{all}`, which prints *emphall*. Write `\emph{all}`.

</details>

**3. Write.** Write a line that prints: Income **does not** explain everything.

<details>
<summary>Solution 3</summary>

```latex
Income \textbf{does not} explain everything.
```

</details>

## Related pages

- Braces and `\end` that don't match: [1.3 How do \begin and \end pair up?](lesson-1.3-begin-and-end.md)
- Bold, percent signs and quotes: [1.5 How do I write text and special symbols?](lesson-1.5-text-and-symbols.md)
