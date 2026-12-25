# 1.14 How do I find the answer myself?

*Draft for review. Not published.*

**In short:** look here first, then search, then read the package guide. Still stuck? Cut the problem down to a dozen lines and ask someone.

## Five steps

### 1. Look here first

- You want to do something: [I want to ...](lookup-i-want-to.md)
- LaTeX complains, or the page looks wrong: [Something went wrong](lookup-something-went-wrong.md)
- You see a line you don't know: [What does this line mean?](lookup-what-does-this-mean.md)

### 2. Search with the right words

| You want | Search for |
| --- | --- |
| To do something | `latex` and the task: `latex table note below table` |
| To understand an error | The message in quotes: `"Misplaced \noalign" latex` |
| To use a package | `latex` and its name: `latex booktabs` |

Leave out your own file names and words. Nobody else has them.

### 3. Read the package guide, but only a little

Every package has a guide. You can find it at `https://ctan.org/pkg/` followed by the name, such as [ctan.org/pkg/booktabs](https://ctan.org/pkg/booktabs). Some guides have over a hundred pages. Read only:

1. the first example;
2. the part about the command you need.

### 4. Make a small example

Start a new file and add only what is needed to show the problem. A dozen lines are often enough:

```latex
\documentclass{article}
\usepackage{booktabs}
\begin{document}
\begin{tabular}{lc}
  \toprule
  Japan & 82.6
  \bottomrule
\end{tabular}
\end{document}
```

You will often find the mistake while you do this. Here you can see it: the row has no `\\`.

**How to cut a long file down:** make a copy. Delete half of the text and compile. If the problem is still there, delete half again. If it is gone, put that half back and delete the other one.

### 5. Ask someone

A good question has four parts:

1. **What I want:** "a line under the last row".
2. **My small example:** as text, not as a picture, so that others can run it.
3. **The full message:** ``! Misplaced \noalign.`` and the line it names.
4. **What I tried.**

Ask a classmate first. Online, [TeX Stack Exchange](https://tex.stackexchange.com/) is a large site for LaTeX questions. **Never post unpublished results, private data or a coauthor's text.** A made-up example shows the problem just as well.

## Can I trust this answer?

Check four things before you copy code into your paper:

- **Does it need a package?** Answers often leave out the `\usepackage` line.
- **Is it old?** For the same question, prefer a newer answer.
- **Does it work alone?** Try it in a small file first.
- **Do I understand each line?** Take only the lines you need. Don't copy a whole preamble.

The same goes for code from an AI tool. Ask it to explain each line, try the code in a small file, and compare the result with what you wanted.

## Common problems

| What you see | What happened | Fix |
| --- | --- | --- |
| `Undefined control sequence.` after you paste code | The package for this command is missing | Look for the `\usepackage` line in the answer |
| `Option clash for package geometry.` | The package is loaded twice, with different settings | Keep one line and put all settings there |
| Your paper looks different after you paste code | The code changed settings for the whole paper | Take it out, then add it back line by line |

## Practice (optional)

**1. Read.** You search for an error. What would you leave out of this message?

```text
! LaTeX Error: File `my-thesis-figures/plot7.pdf' not found.
```

<details>
<summary>Solution 1</summary>

The file name. Search for `"LaTeX Error: File" "not found" includegraphics`.

</details>

**2. Fix.** Someone online suggests `\begin{landscape}` for a wide table. You paste it, and LaTeX says `Environment landscape undefined.` What is missing?

<details>
<summary>Solution 2</summary>

A package. Search for `latex landscape environment package`. One that provides it is `lscape`: add `\usepackage{lscape}`.

</details>

**3. Write.** Cut this file down to the smallest one that still gives the error.

```latex
\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{booktabs}
\title{Wages}
\author{A. Student}
\begin{document}
\maketitle
\section{Data}
The survey covers 480 people.
\section{Results}
Wages rise with firm_size.
\section{Conclusion}
More work is needed.
\end{document}
```

<details>
<summary>Solution 3</summary>

```latex
\documentclass{article}
\begin{document}
Wages rise with firm_size.
\end{document}
```

Now the cause is easy to see: `_` in ordinary text. Write `firm\_size`.

</details>

## Related pages

- What a message means: [1.4 How do I find the cause of an error?](lesson-1.4-find-an-error.md)
- Code from an AI tool: [Check what AI writes](lookup-check-ai.md)
