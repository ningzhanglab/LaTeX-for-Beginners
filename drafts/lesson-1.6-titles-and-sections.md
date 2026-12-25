# 1.6 How do I write titles, sections and a table of contents?

*Draft for review. Not published.*

**In short:** name each part with `\title`, `\section` or `\subsection`. LaTeX takes care of the size, the numbers and the spacing.

## Ready to use

```latex
\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{setspace}

\title{Do people in richer countries live longer?}
\author{First Author\thanks{We thank our classmates for comments.}
  \and Second Author}
\date{May 2026}

\begin{document}
\maketitle

\begin{abstract}
We compare income and life expectancy in 142 countries.
\end{abstract}

\onehalfspacing

\section{Introduction}
People in richer countries live longer on average.

\section{Data}
\subsection{Sources}
We use the Gapminder data.

\subsection{Sample}
The sample covers 1952 to 2007.

\section*{Acknowledgments}
A star gives a heading without a number.
\end{document}
```

**You should see:**

![A title, two authors, a date, an abstract, numbered sections 1 and 2, subsections 2.1 and 2.2, and a heading without a number.](images/1.6.png)

**For homework**, keep the title lines, delete the abstract, and use `\section*{Question 1}`.

## Look up what you need

### Title

| You want | Write |
| --- | --- |
| Two authors | `\author{Ann Smith \and Bo Li}` |
| Thanks or an address below the page | `\thanks{...}` right after the name |
| No date | `\date{}` |
| Today's date | Leave out `\date` |

### Sections

| You want | Write |
| --- | --- |
| A numbered heading | `\section{Data}`, `\subsection{Sources}` |
| A heading without a number | `\section*{Data}` |
| A table of contents | `\tableofcontents` where you want it. Compile twice |
| An appendix | `\appendix`, then `\section{...}` as usual. The numbers become A, B, C |

### Page

| You want | Write | Where |
| --- | --- | --- |
| Larger letters | `\documentclass[12pt]{article}` | First line |
| One-inch margins | `\usepackage[margin=1in]{geometry}` | Preamble |
| Line spacing of 1.5, or double | `\usepackage{setspace}` | Preamble |
| | `\onehalfspacing` or `\doublespacing` | Body, where it should start |
| A new page | `\newpage` | Body |
| No indent for one paragraph | `\noindent` | Start of the paragraph |
| A few smaller words | `{\small smaller words}` | Body |

## Why it works

In a word processor you make a heading by choosing a size and bold. In LaTeX you say *this is a section*. LaTeX then gives every section the same look, counts them, and collects them for the table of contents.

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>How does LaTeX count?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">\section{Data}</button><button type="button">\subsection{Sources}</button><button type="button">\subsection{Sample}</button><button type="button">\section*{Note}</button><button type="button">\section{Results}</button><button type="button">\subsection{Main result}</button></div>
<ol class="stack"><li data-line="0"><p>The first section gets number 1.</p><div class="vars"><div class="hot"><small>section</small><b>1</b></div><div><small>subsection</small><b>–</b></div></div><span class="out">1 Data</span></li>
<li data-line="1"><p>The first subsection inside section 1.</p><div class="vars"><div><small>section</small><b>1</b></div><div class="hot"><small>subsection</small><b>1</b></div></div><span class="out">1.1 Sources</span></li>
<li data-line="2"><p>The second one. Only the last number moves.</p><div class="vars"><div><small>section</small><b>1</b></div><div class="hot"><small>subsection</small><b>2</b></div></div><span class="out">1.2 Sample</span></li>
<li data-line="3"><p>The star means: no number. LaTeX does not count this heading.</p><div class="vars"><div><small>section</small><b>1</b></div><div><small>subsection</small><b>2</b></div></div><span class="out">Note</span></li>
<li data-line="4"><p>A new section. The subsections start again from zero.</p><div class="vars"><div class="hot"><small>section</small><b>2</b></div><div><small>subsection</small><b>0</b></div></div><span class="out">2 Results</span></li>
<li data-line="5"><p>So this is 2.1. Put a new section above, and it becomes 3.1 by itself.</p><div class="vars"><div><small>section</small><b>2</b></div><div class="hot"><small>subsection</small><b>1</b></div></div><span class="out">2.1 Main result</span></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Read the next line</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

This is why it pays to **write first and adjust the look last**. Avoid pushing text around with empty lines or `\\`. One new sentence earlier in the paper will undo your work.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `No \title given.` | `\maketitle` is there, but `\title` is not | Add `\title{...}` in the preamble |
| `Undefined control sequence.` at `\doublespacing` | The package `setspace` is missing | Add `\usepackage{setspace}` |
| `Misplaced alignment tab character &.` in a heading | `&` in the heading | `\&` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| No title | `\maketitle` is missing | Add it below `\begin{document}` |
| `1  1. Data` | You typed the number yourself | `\section{Data}` |
| The table of contents is empty or out of date | LaTeX collects the headings on one run and prints them on the next | Compile again |

## Practice (optional)

**1. Read.** What numbers do these headings get?

```latex
\section{Data}
\subsection{Survey}
\section*{Note}
\section{Results}
```

<details>
<summary>Solution 1</summary>

*Data* is 1, *Survey* is 1.1, *Note* has no number, and *Results* is 2.

</details>

**2. Fix.** This file compiles, but the page has no title. Why?

```latex
\documentclass{article}
\title{Problem Set 1}
\author{A. Student}
\begin{document}
\section*{Question 1}
The answer is 24.
\end{document}
```

<details>
<summary>Solution 2</summary>

`\title` and `\author` only store the text. Add `\maketitle` below `\begin{document}`.

</details>

**3. Write.** Set up a homework file with a title, your name, no date and three questions.

<details>
<summary>Solution 3</summary>

```latex
\documentclass[12pt]{article}
\title{Problem Set 1}
\author{Your Name}
\date{}
\begin{document}
\maketitle
\section*{Question 1}
\section*{Question 2}
\section*{Question 3}
\end{document}
```

</details>

## Related pages

- Parts (a), (b), (c) of a question: [1.7 How do I write lists, quotations and code?](lesson-1.7-lists-quotes-code.md)
- Write "see Section 2" and keep the number right: [1.12 How do I make numbers update themselves?](lesson-1.12-numbers.md)
- More about appendices: [3.3 How do I number an appendix?](lesson-3.3-number-an-appendix.md)
- Chapters and a thesis: [3.7 How do I organize a thesis?](lesson-3.7-organize-a-thesis.md)
