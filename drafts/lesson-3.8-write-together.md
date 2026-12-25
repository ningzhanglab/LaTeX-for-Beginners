# 3.8 How do we write together?

*Draft for review. Not published.*

**In short:** split the paper into files, let one person at a time work on each, leave notes that everybody can see, and keep old versions.

## Ready to use: notes in the paper

```latex
\documentclass{article}
\usepackage{xcolor}

\newcommand{\anna}[1]{\textcolor{blue}{[Anna: #1]}}
\newcommand{\ben}[1]{\textcolor{red}{[Ben: #1]}}
% To hide all notes, remove the % from the next two lines:
% \renewcommand{\anna}[1]{}
% \renewcommand{\ben}[1]{}

\begin{document}
We use data on 142 countries. \anna{Add the source.}
Life expectancy rose in most of them.
\ben{How many? Please check.}
\end{document}
```

**You should see:**

![Two sentences with a blue note from Anna and a red note from Ben.](images/3.8.png)

| Copy as it is | Change |
| --- | --- |
| `\newcommand{ }[1]{ }` | One line for each author, with name and color |
| `\renewcommand{ }[1]{ }` | One line for each author, to hide the notes |

**Notes after `%` are easy to miss.** They are not in the PDF. But they are still in the file when you send it to a journal.

## Choose how you share

| | Overleaf | A shared folder (Dropbox, OneDrive) | GitHub |
| --- | --- | --- | --- |
| Write at the same time | Yes | No: you get two copies | Yes, then bring the versions together |
| See who changed what | Yes | Hardly | Yes |
| Go back to an old version | Free: 24 hours, plus versions with a label | Depends on your plan | Always |
| Your coauthor must learn | Almost nothing | Nothing | Some basics |
| Good for | Most papers | One person writes, others read | Papers with a lot of code |

On Overleaf's free plan, you can invite **one** person to edit each project. Suggested changes (*Track changes*) and the full history need a paid plan. The plan of the project's **owner** counts, so ask whether a coauthor or your university has one. (Checked in December 2026. [Current plans](https://www.overleaf.com/user/subscription/plans).)

## Agree on five things at the start

1. **Files.** One file for each section: [2.8](lesson-2.8-take-over-a-paper.md). Then two people rarely touch the same lines.
2. **Who has which file now.** A short message is enough: "I have the introduction until Friday."
3. **Names.** `tab:` for tables, `fig:` for figures, `eq:` for equations.
4. **One `.bib` file,** and one way to name the entries: `preston1975`.
5. **Tables come from code.** Nobody corrects a number by hand: [2.4](lesson-2.4-tables-from-software.md).

**Start each sentence on a new line.** The PDF looks the same, and a changed sentence is easy to find:

```latex
We use data on 142 countries.
The data come from Gapminder.
Each country appears 12 times.
```

## Keep versions

Save a version at every important point: before you send the paper to a coauthor, to a conference, to a journal.

- **Overleaf:** open the history and add a **label**, such as "Sent to journal". Download the project from time to time, too.
- **A folder:** copy the whole folder, with the date in its name: `2026-12-24-sent-to-journal`.
- **GitHub:** save a version with a message. Our [GitHub course](https://econ101.net/) shows how.

Always keep the PDF **and** the files.

## If two people have changed the same line

GitHub cannot decide and writes both versions into the file:

```text
<<<<<<< HEAD
We use data on 142 countries.
=======
We use data on 140 countries.
>>>>>>> main
```

Between `<<<<<<<` and `=======` is your version. Between `=======` and `>>>>>>>` is the other one. Decide which is right, and **delete the three marker lines**.

**LaTeX may not complain about these markers.** It prints them. Search all files for `<<<<` before you send a paper.

## Works for me, not for you

| Difference | How to avoid it |
| --- | --- |
| A picture is missing | Put it in the project folder. Never use a path like `C:\Users\...` |
| `Figure1.pdf` and `figure1.pdf` | Small letters only. Some computers see a difference, others don't |
| A package is missing | Install it: [page 0](lesson-0-get-started.md) |
| Another program (pdfLaTeX, XeLaTeX) | Agree on one, and write it in a `README` file |
| Different versions of LaTeX | Update both. In Overleaf, choose the version in the project's settings |

## Why it works

> **Rule 4. A few symbols have a special job.** `%` hides a note completely. A command like `\anna` shows it until you decide to hide it.

A `.tex` file is plain text. That is why programs can compare two versions line by line. They can't do this with a PDF.

## Common problems

| What you see | What happened | Fix |
| --- | --- | --- |
| ¡¡¡¡¡¡¡ HEAD in the PDF | The markers are still in the file | Choose one version and delete the markers |
| `Missing \begin{document}.` after bringing versions together | There is a marker in the preamble | Search for `<<<<` |
| `paper (conflicted copy).tex` or a similar name | Two people had the same file open in a shared folder | Compare the two, keep one. Next time, say who has the file |
| `Paragraph ended before \@textcolor was complete.` | A note contains an empty line | Write it as one paragraph |
| A paragraph has disappeared | Somebody has overwritten it | Look in the history or in the last copy |
| Two entries for the same paper | Each author has added it under another name | Keep one, and search for the other name in all files |

## Practice (optional)

**1. Read.** What is in the PDF after you add `\renewcommand{\ben}[1]{}`?

```latex
Life expectancy rose. \ben{Where?}
```

<details>
<summary>Solution 1</summary>

Only "Life expectancy rose." The note is still in the file.

</details>

**2. Fix.** The table in your code shows 1,704 observations. Correct this file.

```text
<<<<<<< HEAD
We have 1,704 observations.
=======
We have 1,690 observations.
>>>>>>> main
```

<details>
<summary>Solution 2</summary>

One line stays: `We have 1,704 observations.` Then ask where the other number came from.

</details>

**3. Write.** Make a command `\todo` that prints "TO DO:" and a text in orange.

<details>
<summary>Solution 3</summary>

With `xcolor`:

```latex
\newcommand{\todo}[1]{\textcolor{orange}{TO DO: #1}}
```

</details>

## Related pages

- [2.7 How do I make my own commands?](lesson-2.7-your-own-commands.md)
- [2.8 How do I take over someone else's paper?](lesson-2.8-take-over-a-paper.md)
- [3.5 How do I answer the reviewers?](lesson-3.5-answer-reviewers.md)
