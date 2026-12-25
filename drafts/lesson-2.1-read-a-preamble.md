# 2.1 What are all those lines at the top?

*Draft for review. Not published.*

**In short:** the lines before `\begin{document}` are settings. Each one belongs to one of four groups: page, math, tables and figures, references and links. You don't have to know them all.

## Ready to use

You can start a paper with these settings. The notes after `%` name the groups.

```latex
\documentclass[12pt]{article}

% Page
\usepackage[margin=1in]{geometry}
\usepackage{setspace}
\onehalfspacing

% Math
\usepackage{amsmath}
\usepackage{amssymb}

% Tables and figures
\usepackage{booktabs}
\usepackage{graphicx}
\usepackage{subcaption}

% References and links
\usepackage[round]{natbib}
\usepackage[hidelinks]{hyperref}

\title{Income and Life Expectancy}
\author{Your Name}

\begin{document}
\maketitle
Your text starts here.
\end{document}
```

This part of the file is called the **preamble**.

## Look up what each line does

| Group | Line | What it gives you |
| --- | --- | --- |
| Page | `geometry` | Margins |
| Page | `setspace`, `\onehalfspacing` | Line spacing |
| Math | `amsmath`, `amssymb` | `align`, `cases`, `\eqref`, and more symbols |
| Tables | `booktabs` | `\toprule`, `\midrule`, `\bottomrule` |
| Tables | `caption` | A little space between the title and the table |
| Tables | `siunitx`, `threeparttable` | Numbers lined up at the decimal point, notes below a table |
| Figures | `graphicx`, `subcaption` | `\includegraphics`, several pictures in one figure |
| References | `natbib` | `\citet`, `\citep` |
| Links | `hyperref` | Clickable links |

Templates often contain three more kinds of lines:

| You see | It means |
| --- | --- |
| `\newcommand{...}{...}` | A shortcut made by the author. See [2.7](lesson-2.7-your-own-commands.md) |
| `\setlength{...}{...}` | A distance, such as the indent |
| `\hypersetup{...}`, `\captionsetup{...}`, `\sisetup{...}` | Settings for one package |

## You don't know a package. What now?

1. **Look at the group.** What stands around it?
2. **Look it up.** Open `ctan.org/pkg/` followed by the name, for example [ctan.org/pkg/booktabs](https://ctan.org/pkg/booktabs). The first sentence says what it is for.
3. **Test it.** Put `%` in front of the line and compile.

| After you switch the line off | It means |
| --- | --- |
| `Undefined control sequence.` or `Environment ... undefined.` | The paper needs it. Remove the `%` |
| No error, but the page looks different | It changes the look. Decide whether you want that |
| No error, and the page is the same | You don't need it now. You can delete it |

Test **one line at a time**, and look at the whole PDF, not only the first page.

**Try it.** A paper has text and one table with `\toprule`. It has no formulas.

<div data-econ-kit>
<fieldset class="quiz"><legend>Which line can go without any change on the page?</legend>
<div><label><input type="radio" name="package"> <code>\usepackage[margin=1in]{geometry}</code></label><p><b>Not quite.</b> There is no error, but the margins become wider. Look at the page, not only at the messages.</p></div>
<div><label><input type="radio" name="package"> <code>\usepackage{booktabs}</code></label><p><b>Not quite.</b> You get <code>Undefined control sequence.</code> because <code>\toprule</code> comes from this package.</p></div>
<div><label><input type="radio" name="package"> <code>\usepackage{amsmath}</code></label><p class="ok"><b>Yes.</b> Nothing on this page uses it. It can stay, too: it does no harm, and you may write a formula tomorrow.</p></div></fieldset>
</div>

## Why it works

> **Rule 1. A file has two halves.** Settings come first, the page comes second.

LaTeX reads the settings from top to bottom. The order rarely matters, with two useful habits: put `\documentclass` first, and `hyperref` near the end, because it changes commands from other packages.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Option clash for package geometry.` | The package is loaded twice, with different settings | Keep one line, with all settings in it |
| ``File `....sty' not found.`` | The name is misspelled, or the package is not installed | Check the name. Then see [page 0](lesson-0-get-started.md) |
| `Command \... already defined.` | Two lines give the same name to a command | Delete one, or choose another name |
| `Can be used only in preamble.` | A `\usepackage` line is below `\begin{document}` | Move it up |

### No error, but something is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| The margins or the spacing are not what you set | A later line, or the journal's own file, sets them again | Search the preamble for `margin` and `spacing` |
| Colored boxes around links | `hyperref` marks links this way | `\usepackage[hidelinks]{hyperref}` |
| Forty lines, and nobody knows why | They were copied from paper to paper | Start with the short version above. Add a line when you need it |

**A journal gives you a template?** Leave its settings alone, and add only what your paper needs.

## Practice (optional)

**1. Read.** Which group does each line belong to: `\usepackage{natbib}`, `\doublespacing`, `\usepackage{graphicx}`, `\usepackage{amssymb}`?

<details>
<summary>Solution 1</summary>

References, page, figures, math.

</details>

**2. Fix.** This file gives `Option clash for package geometry.`

```latex
\documentclass{article}
\usepackage{geometry}
\usepackage{booktabs}
\usepackage[margin=1in]{geometry}
\begin{document}
Your text.
\end{document}
```

<details>
<summary>Solution 2</summary>

Delete the first `geometry` line. The other one already says everything.

</details>

**3. Write.** Take a template you use. Switch off one line that you don't understand, and compile. What do you find?

<details>
<summary>What to check</summary>

Read the first error, if there is one. If there is none, compare every page. Then put the line back, or delete it.

</details>

## Related pages

- The two halves of a file: [1.1 How do I read a .tex file?](lesson-1.1-read-a-file.md)
- One line in detail: [1.2 How do I read one command?](lesson-1.2-read-a-command.md)
- What does this sign mean? [Look it up](lookup-what-does-this-mean.md)
- A journal's own file: [3.4 How do I change to a journal's format?](lesson-3.4-journal-format.md)
