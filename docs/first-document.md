---
title: See your first PDF
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Learn](learn/index.md) / Quick start · Beginner 1 of 9

# Find the sentence in the source. See it on the page. {#find-your-name-in-the-source-see-it-on-the-page}

You will change one number in a short file, compile it and check the PDF. You can read the whole example without signing in.

## Read a complete example

<div class="pair" markdown="block">
<div markdown="block">

**What you type** · `main.tex`

```latex
--8<-- "examples/first-document/main.tex"
```

</div>
<div markdown="block">

**The page it makes**

![A heading numbered 1 Sample, then: We invited 80 students. Of these, 52 replied (65%).](assets/examples/first-document.png){ .result }

</div>
</div>

The file you edit ends in `.tex`. The page you read is a PDF. Turning one into the other is called **compiling**.

| Look for | What happens in the PDF |
|---|---|
| `\documentclass{article}` | Sets the document style. You can leave this line alone. |
| `\begin{document}` and `\end{document}` | These mark the start and end of the body. Keep the pair together. |
| `\section{Sample}` | Creates a numbered heading. LaTeX chooses the number. |
| `65\%` | Prints 65%. A `%` without the backslash starts a comment. |

A word starting with a backslash, such as `\section`, is a **command**. The text in braces is what it acts on. Everything from `\begin{...}` to `\end{...}` is an **environment**. The lines before `\begin{document}` are the **preamble**.

## Change one line at a time

Only 48 students replied. Change `52` to `48`. Did you also change `65\%`? LaTeX does not check your arithmetic. 48 out of 80 is 60%.

![The edited page: 48 replied (60%).](assets/examples/first-document-edited.png){ .result }

## Try it yourself

Save [main.tex](../examples/first-document/main.tex) into an empty folder, or download it with its PDF as a [ZIP](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/first-document.zip). Keep it separate from your own work.

=== "In a browser"

    1. Sign in to [Overleaf](https://www.overleaf.com/) and create a blank project.
    2. Replace the contents of `main.tex` with the file above.
    3. Choose **Recompile**. Read the page on the right.
    4. Download the PDF, and the source if you want to keep editing elsewhere.

=== "On your computer"

    With [LaTeX installed](../SETUP_GUIDE.md), open a terminal in the folder that holds `main.tex` and run:

    ```bash
    latexmk -pdf main.tex
    ```

    `main.pdf` appears in the same folder. Open it.

Change the two numbers, compile again and find the new sentence. Close the PDF and reopen it to confirm you are reading the new version.

## Still seeing the original name?

If the page did not change, check that you edited the file being compiled and that compiling finished. Then read the **first** error. For a missing closing brace, LaTeX reports:

```text
Runaway argument?
! File ended while scanning use of \author .
```

That example comes from `\author{Mia` with no `}`. Restore the brace:

```latex
\author{Mia}
```

To put your name on a seminar paper, use the [Minimal template](templates.md#minimal), which has these lines before the start of the document:

~~~latex
\title{My First \LaTeX{} Document}
\author{Your Name}
~~~

![My Seminar Paper with Mia below the title](assets/course/mia.png){ .result }

Keep your project for editing and your PDF for reading. You can stop here.

---

[Write a paragraph →](write-a-paragraph.md)

Previous · [Learn](learn/index.md)

[Go Deeper · Document structure](go-deeper.md#structure) · [Troubleshooting](learn/troubleshooting.md)
