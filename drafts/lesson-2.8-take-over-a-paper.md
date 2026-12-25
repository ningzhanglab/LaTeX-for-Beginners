# 2.8 How do I take over someone else's paper?

*Draft for review. Not published.*

**In short:** find the main file, the one with `\documentclass`. Compile it **before** you change anything. Then follow the `\input` lines to find each part.

## Ready to use

A coauthor sends you a folder. Work through these steps:

1. **Keep a copy** of the folder as you got it.
2. **Find the main file.** It contains `\documentclass` and `\begin{document}`. Often it is called `main.tex` or `paper.tex`.
3. **Compile it without any change.** Does it work? If not, solve this first.
4. **Read the main file from top to bottom.** Each `\input` line leads to another file.
5. **Change one small thing** and compile. Now you know that you are in the right file.

Want to try? Download the [example project](files/example-project.zip) and unpack it. In Overleaf, choose **New project → Existing project (.zip)** and select the zip file.

## Find your way around

This is what the example looks like:

```text
example-project/
├── main.tex                 the main file: compile this one
├── references.bib           the sources
├── sections/
│   ├── introduction.tex
│   ├── data.tex
│   └── results.tex
├── tables/
│   └── main-table.tex       written by Stata, R or Python
└── figures/
    └── income-2007.pdf
```

The main file is short:

```latex
\begin{document}
\maketitle

\input{sections/introduction}
\input{sections/data}
\input{sections/results}

\bibliographystyle{plainnat}
\bibliography{references}
\end{document}
```

| You want to change | Go to |
| --- | --- |
| A sentence | The file of that section |
| Margins, packages, shortcuts | The top of `main.tex` |
| The title or the note of a table | The section that contains `\begin{table}` |
| A number in a table | **Not the file in `tables`.** Change the code that writes it |
| A picture | The code that draws it |
| A reference | `references.bib` |

**Can't find a sentence?** Double-click it in the PDF in Overleaf, or search all files for three or four words of it.

## What does \input do?

LaTeX continues as if the text of the other file stood here. That explains two things:

- **The parts have no `\documentclass`.** They can't be compiled alone.
- **Paths start at the main file.** Inside `sections/data.tex`, you still write `figures/income-2007.pdf`.

You may also see `\include{...}`. It does the same, but always starts a new page. Theses use it for chapters.

## Does the text match the table?

An old paper often has new tables and old sentences. LaTeX can't notice that. Look for the difference:

<div data-econ-kit>
<div class="wide two"><div><p class="lab">In the text</p><pre>With country effects,
life expectancy is
<mark class="was">8.41 years higher</mark>when log GDP rises by one.</pre></div><div><p class="lab">In the table</p><pre>                  (1)     (2)
Log GDP           8.41    9.77
                 (0.36)  (0.73)
Country effects   No      Yes</pre></div></div>
<details class="reveal"><summary>What is wrong?</summary><p>With country effects, the estimate is 9.77, in column (2). The sentence uses column (1).</p></details>
</div>

## Before you hand it in

- [ ] The PDF has no `??` and no `?`.
- [ ] The log shows no errors.
- [ ] Every number in the text matches a table or a figure.
- [ ] Every table and figure is mentioned in the text.
- [ ] Notes explain the sample, the source, the standard errors and the stars.
- [ ] No comments or drafts are left. Search for `%`, `TODO` and `XXX`.
- [ ] No names, if the review is anonymous. Look at the notes in the source and at the acknowledgments too.
- [ ] The folder compiles **in another place**: copy it, or upload it to a new Overleaf project.

The last point finds missing files. On your own computer, LaTeX may still find a file that you forgot to send.

## Why it works

> **Rule 1. A file has two halves.** However many files there are, only one has a preamble.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Undefined control sequence.` at `\section`, then `Missing \begin{document}.` | You are compiling a part, not the main file | Compile `main.tex`. In Overleaf: the menu next to the file, **Set as main document** |
| ``File `tables/main-table.tex' not found.`` | The file is missing, or it has another name | Ask for it, or compare the names, also capital letters |
| ``File `....sty' not found.`` | You don't have this package | See [page 0](lesson-0-get-started.md) |
| `Can be used only in preamble.` | A part has its own `\documentclass` | Delete its preamble. Keep only the text |

### No error, but something is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Your change does not appear | You changed a file that is not used | Look for its name in the `\input` lines |
| `paper_final2.tex`, `paper_new.tex`, `paper_FINAL.tex` | Nobody has deleted old versions | Ask which one counts. Move the others to a folder `old` |
| It works for you, but not for your coauthor | A path starts with `/Users/` or `C:\` | Use paths inside the project |
| Your change in a table has disappeared | The code has written the file again | Change the code |

## Practice (optional)

Use the [example project](files/example-project.zip).

**1. Read.** In which file is the title of Table 1? In which file is the number 9.77?

<details>
<summary>Solution 1</summary>

The title is in `sections/results.tex`, and the number is in `tables/main-table.tex`.

</details>

**2. Fix.** Somebody moved the picture to a folder `figures/2007`. What has to change, and where?

<details>
<summary>Solution 2</summary>

In `sections/data.tex`: `{figures/2007/income-2007.pdf}`. The path starts at the main file, not at `sections`.

</details>

**3. Write.** Add a section *Conclusion* in a file of its own.

<details>
<summary>Solution 3</summary>

Make `sections/conclusion.tex`. It starts with `\section{Conclusion}` and has no preamble. In `main.tex`, add `\input{sections/conclusion}` after the results.

</details>

## Related pages

- [1.1 How do I read a .tex file?](lesson-1.1-read-a-file.md)
- [2.4 Can my tables update themselves?](lesson-2.4-tables-from-software.md)
- Write a complete paper in six steps: [Project](project-0-overview.md)
- Practice with a broken paper: [Work with a paper you have never seen](practice-read-a-paper.md)
- Work with coauthors: [3.8 How do we write together?](lesson-3.8-write-together.md)
