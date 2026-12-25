# Step 1. Set up the paper

*Draft for review. Not published.* · [Project overview](project-0-overview.md)

**In short:** build the empty frame first: settings, title, five sections. It must compile before you write a sentence.

**Start with:** [step-1-start.zip](files/project/step-1-start.zip). It contains the material and an almost empty `main.tex`.

## Do it

**1. Replace the content of `main.tex` with the settings.**

```latex
\documentclass[12pt]{article}

% Page
\usepackage[margin=1in]{geometry}
\usepackage{setspace}
\onehalfspacing

% Math
\usepackage{amsmath}

% Tables and figures
\usepackage{booktabs}
\usepackage{caption}
\usepackage{graphicx}
\usepackage{siunitx}
\usepackage{subcaption}
\usepackage{threeparttable}
\sisetup{input-symbols = ()}

% References and links
\usepackage[round]{natbib}
\usepackage[hidelinks]{hyperref}
```

You don't use all of them yet. You will by step 5.

**2. Add the title below them.** `\thanks` makes the small note at the bottom of the page.

```latex
\title{Do People in Richer Countries Live Longer?}
\author{Your Name\thanks{This is a teaching example. The data
  come from Gapminder.}}
\date{December 2026}
```

**3. Add the page itself.** Each `\input` line reads one section.

```latex
\begin{document}
\maketitle

\begin{abstract}
\noindent
Write this part last.
\end{abstract}

\noindent\textbf{Keywords:} income, life expectancy, panel data

\noindent\textbf{JEL codes:} I15, O11, O47

\input{sections/introduction}
\input{sections/data}
\input{sections/method}
\input{sections/results}
\input{sections/conclusion}

\end{document}
```

JEL codes tell readers the field of an economics paper. You find them on the [website of the American Economic Association](https://www.aeaweb.org/econlit/jelCodes.php). In other fields, leave the line out.

**4. Make a folder `sections` with five files.** Each has a heading, a name and one sentence. This is `sections/introduction.tex`:

```latex
\section{Introduction}
\label{sec:introduction}

This section is not written yet.
```

Do the same for `data`, `method`, `results` and `conclusion`.

## You should see

![One page with the title, a place for the abstract, keywords, JEL codes and five numbered sections, each with one sentence.](images/project-1.png)

## Check

- [ ] It compiles without errors.
- [ ] There are five sections with numbers.
- [ ] The files in `sections` have no `\documentclass`.

## If something goes wrong

| What you see | Fix |
| --- | --- |
| ``File `sections/data.tex' not found.`` | Check the name of the folder and of the file |
| ``File `siunitx.sty' not found.`` | Install the package: [page 0](lesson-0-get-started.md) |
| `Missing \begin{document}.` | You are compiling a section. Compile `main.tex` |
| `Can be used only in preamble.` | You have pasted the settings below the old `\begin{document}`. Delete the old lines |

**Next:** [Step 2. Write the introduction](project-2-introduction.md)
