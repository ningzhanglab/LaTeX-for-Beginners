# 3.4 How do I change to a journal's format?

*Draft for review. Not published.*

**In short:** start from the journal's own example file and move your text into it, one part at a time. For anonymous review, use one switch that hides every name.

## Ready to use: a named and an anonymous version

```latex
\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{setspace}
\usepackage{hyperref}

\newif\ifanonymous
\anonymoustrue      % for the authors' version: \anonymousfalse

\title{Do People in Richer Countries Live Longer?}
\ifanonymous
  \author{}
\else
  \author{Your Name\thanks{We thank our colleagues for comments.}}
\fi
\date{December 2026}

\begin{document}
\maketitle
\doublespacing

This paper compares 142 countries.
\ifanonymous
  The survey was approved by the authors' university.
\else
  The survey was approved by Your University.
\fi

\end{document}
```

**You should see:** on the left with `\anonymoustrue`, on the right with `\anonymousfalse`.

![Two versions of the same page: one without an author, one with the name and a thank-you note.](images/3.4.png)

| Copy as it is | Change |
| --- | --- |
| `\newif\ifanonymous` | Nothing |
| `\anonymoustrue` | `\anonymousfalse` for the version with names |
| `\ifanonymous` ... `\else` ... `\fi` | First the anonymous text, then the text with names |

## Is it really anonymous?

The switch hides only what you put into it. Check the rest:

- [ ] **Your own papers:** "Li (2020) shows", not "In our earlier paper (Li 2020), we show".
- [ ] **Thanks, grants, ethics approval** and the name of your university.
- [ ] **Links** to your website, or to data and code with your name.
- [ ] **The PDF itself.** Open its properties in your PDF reader. The author field must be empty. Search the preamble for `pdfauthor`.
- [ ] **The source files,** if you upload them. The names are still there, and so are your notes after `%`. If reviewers can see these files, delete the names instead of hiding them.

Finally, search the PDF for the family name of each author.

## Move into a journal's template

1. **Get the template** from the journal's website. Many are also in the [Overleaf gallery](https://www.overleaf.com/latex/templates).
2. **Compile its example unchanged.** If this fails, the problem is not in your text.
3. **Copy your title and abstract.** Use the template's own commands. They often differ from yours.
4. **Copy the sections,** one at a time. Compile after each.
5. **Add only the packages you need,** one at a time.
6. **Use the reference style of the journal.** Keep your `.bib` file.

Don't do it the other way round. Changing `\documentclass` in your own paper brings all conflicts at once.

If your sections are in [their own files](lesson-2.8-take-over-a-paper.md), step 4 is only a few `\input` lines.

## What journals often ask for

| They want | Write |
| --- | --- |
| Double spacing | `\usepackage{setspace}` and `\doublespacing` |
| Letters of 12 points | `\documentclass[12pt]{article}` |
| Margins of one inch | `\usepackage[margin=1in]{geometry}` |
| Line numbers | `\usepackage{lineno}` and `\linenumbers` ([manual](https://ctan.org/pkg/lineno)) |
| Tables at the end | Move them behind the references, each after a `\clearpage` |
| No page number on the title page | `\thispagestyle{empty}` after `\maketitle` |

Many journals accept any clear format for the first submission. **Read their rules before you start.** You may not need the template yet.

## Why it works

> **Rule 1. A file has two halves.** The journal's file changes the first half: the preamble. Your text is the second half, and most of it can stay as it is.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| ``File `journalx.cls' not found.`` | The journal's file is not in your folder | Copy all files of the template, not only the `.tex` |
| `Two \documentclass or \documentstyle commands.` | You have copied your whole paper into the template | Copy only what stands between `\begin{document}` and `\end{document}` |
| `Option clash for package geometry.` | The package is loaded twice, with different options | Delete **your** line |
| `Command \proposition already defined.` | The template has it already | Delete your line |
| `Incomplete \iftrue; all text was ignored after line 5.` | A `\fi` is missing | Each `\if...` needs its own `\fi` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| `[?]` or "?" for every source | The new style needs another command, or you have not compiled again | Look at how the example cites. Compile again |
| Your margins are back | Your own `geometry` line overrides the journal | Delete it |

## Practice (optional)

**1. Read.** What does this print after `\anonymousfalse`?

```latex
We thank \ifanonymous our funder\else the Example Fund\fi.
```

<details>
<summary>Solution 1</summary>

"We thank the Example Fund." The second part is for the version with names.

</details>

**2. Fix.** This does not compile.

```latex
\documentclass{article}
\usepackage[margin=1in]{geometry}
\usepackage[margin=2cm]{geometry}
\newif\ifanonymous
\anonymoustrue
\begin{document}
\ifanonymous Author hidden\else Your Name
\end{document}
```

<details>
<summary>Solution 2</summary>

- `geometry` is loaded twice, with different margins. Keep the one that the journal wants.
- `\fi` is missing after "Your Name".

</details>

**3. Write.** In the anonymous version, a link to the data should read "link removed for review".

<details>
<summary>Solution 3</summary>

```latex
\ifanonymous
  link removed for review%
\else
  \url{https://example.com/data}%
\fi
```

</details>

## Related pages

- [2.1 What are all those lines at the top?](lesson-2.1-read-a-preamble.md)
- [2.5 How do I tidy my references?](lesson-2.5-manage-references.md)
- [3.5 How do I answer the reviewers?](lesson-3.5-answer-reviewers.md)
- [Templates](lookup-templates.md) for papers, slides and more
