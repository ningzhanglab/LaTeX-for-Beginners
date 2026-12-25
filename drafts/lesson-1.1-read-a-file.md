# 1.1 How do I read a .tex file?

*Draft for review. Not published.*

**In short:** find `\begin{document}`. Everything above it is settings. Everything below it is the page. Then read only the `\section` lines, and you have the outline.

## Try it on this file

This short paper is complete. Copy it into your editor and compile it, or just read along. You don't need to understand every line.

```latex
\documentclass[11pt]{article}
\usepackage{amsmath}
\usepackage{booktabs}
\title{Do people in richer countries live longer?}
\author{Your Name}

\begin{document}
\maketitle

\section{Data and method}
We study 142 countries from 1952 to 2007. % check the years
Our model is
\begin{equation}
  y_{it} = \alpha + \beta x_{it} + \varepsilon_{it},
  \label{eq:model}
\end{equation}
where $y_{it}$ is life expectancy in country $i$ and year $t$.

\section{Results}
Table~\ref{tab:main} reports $\beta$ from equation~\eqref{eq:model}.
\begin{table}[htbp]
  \centering
  \caption{Income and life expectancy}
  \label{tab:main}
  \begin{tabular}{lcc}
    \toprule
                   & (1)    & (2)    \\
    \midrule
    Log GDP        & 8.41   & 9.77   \\
                   & (0.36) & (0.73) \\
    Country effects & No    & Yes    \\
    \bottomrule
  \end{tabular}
\end{table}
\end{document}
```

**You should see:**

![The finished page: a title and author, a section called Data and method with one numbered equation, and a section called Results with a small table.](images/1.1-paper.png)

*The numbers come from the public Gapminder data on 142 countries.*

## Read any file in four steps

**1. Cut it in two.** Find `\begin{document}`.

| Part | What it does |
| --- | --- |
| Above: the **preamble** | Settings: type of document, extra tools, title, author |
| Below: the **body** | What readers see |

**2. Read only the `\section` lines.** Here they give you the outline: *Data and method*, then *Results*.

**3. Find each `\begin` and its `\end`.** The word in braces tells you what is inside.

| You see | Inside is |
| --- | --- |
| `equation` | A formula on its own line |
| `table` | A table with its title and number |
| `tabular` | The cells of that table |
| `figure` | A picture with its title and number |
| `itemize`, `enumerate` | A list |

**4. Now read the details**, and only in the part you need.

After these steps, the whole file looks like this:

```text
Settings: document type, tools, title, author
Body
├── Data and method: text, equation, text
└── Results: text, table
```

## Why it works

LaTeX reads from top to bottom. It needs the settings before it can build the first page, so they come first. `\begin{document}` says "the settings are done, start the page".

> **Rule 1. A file has two halves:** settings first, then the page.

**See it happen.** LaTeX reads a file line by line:

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>When does something reach the page?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">\title{Income}</button><button type="button">\begin{document}</button><button type="button">\maketitle</button><button type="button">\section{Data}</button><button type="button">We study 142 countries. % check</button></div>
<ol class="stack"><li data-line="0"><p>LaTeX keeps the title for later. It does not print it.</p><span class="out">nothing printed</span></li>
<li data-line="1"><p>The settings are done. The page starts, and it is still empty.</p><span class="out">an empty page</span></li>
<li data-line="2"><p>Now LaTeX prints the title. Without this line, it never appears.</p><span class="out">Income</span></li>
<li data-line="3"><p>LaTeX counts the section and prints the number with the heading.</p><span class="out">1 Data</span></li>
<li data-line="4"><p>The sentence is printed. LaTeX skips everything after <code>%</code>.</p><span class="out">We study 142 countries.</span></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Read the next line</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

## What can I change?

| Part of the file | Can I change it? |
| --- | --- |
| Ordinary sentences, titles, numbers in a table | Yes |
| Names such as `tab:main` | Yes, but change them everywhere they appear |
| `11pt`, `article` | Only to another value that exists, such as `12pt` or `report` |
| `\usepackage` lines | Leave them until you know what uses them |
| `\begin`, `\end`, `&` and `\\` | Leave them in place while you edit the words around them |

Text after a `%` is a note for the author. It never reaches the page.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Can be used only in preamble.` | A settings line, such as `\usepackage`, is in the body | Move it above `\begin{document}` |
| `Missing \begin{document}.` | Ordinary text is in the preamble | Move the text below `\begin{document}` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| No title on the page | `\title` only stores the title | Add `\maketitle` just below `\begin{document}` |
| Your last paragraph is missing | It comes after `\end{document}`, where LaTeX stops reading | Move it above that line |

## Practice (optional)

**1. Read.** A coauthor sends you this file. What are its sections, and where is the table? (The numbers are made up.)

```latex
\documentclass{article}
\usepackage{booktabs}
\begin{document}
\section{Survey}
We interviewed 480 workers.
\section{Wages}
\begin{table}[htbp]
  \centering
  \caption{Mean hourly wage}
  \begin{tabular}{lc}
    \toprule
    Secondary & 15.56 \\
    College   & 20.10 \\
    \bottomrule
  \end{tabular}
\end{table}
\section{Next steps}
We will add a second wave.
\end{document}
```

<details>
<summary>Solution 1</summary>

The sections are *Survey*, *Wages* and *Next steps*. The table is written in *Wages*. LaTeX may print it a little higher or lower on the page, because it looks for a good place.

</details>

**2. Fix.** This file gives the error `Missing \begin{document}.` Which line is in the wrong half?

```latex
\documentclass{article}
\title{Schooling and wages}
\author{A. Student}

We use survey data.

\begin{document}
\maketitle

\section{Data}
The survey covers 480 people.
\end{document}
```

<details>
<summary>Solution 2</summary>

`We use survey data.` is text for the page, but it sits in the settings. Move it into the body, for example below `\section{Data}`.

</details>

**3. Write.** Add a section called *Conclusion* with one sentence to the paper at the top of this page. What number does it get?

<details>
<summary>Solution 3</summary>

Put these lines after `\end{table}` and before `\end{document}`:

```latex
\section{Conclusion}
People in richer countries live longer on average.
```

It becomes section 3. LaTeX counts for you.

</details>

## Related pages

- What one sign or line means: [What does this line mean?](lookup-what-does-this-mean.md)
- How a command is built: [1.2 How do I read one command?](lesson-1.2-read-a-command.md)
- An `\end` seems to be missing: [1.3 How do \begin and \end pair up?](lesson-1.3-begin-and-end.md)
- The file does not compile: [1.4 How do I find the cause of an error?](lesson-1.4-find-an-error.md)
