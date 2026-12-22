---
title: Write a short report
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Examples](index.md) / Short report

# A short report with a table, a figure and a citation

One finished PDF that uses everything in the Beginner path. All data are fictional and the single reference is a teaching placeholder.

## The finished page

![A one-page report: title, question, method with an equation, a table of replies by group and a bar figure](../assets/examples/short-report.png){ .result }

[Open the PDF](../../examples/short-report/main.pdf) · [Download every file (ZIP)](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/examples/short-report.zip)

The ZIP holds `main.tex`, `references.bib`, `figures/panel-a.pdf` and the compiled PDF. Keep their folder layout. Compile with `latexmk -pdf main.tex`, or upload the ZIP to Overleaf as a new project.

??? note "The complete source"

    ```latex
    --8<-- "examples/short-report/main.tex"
    ```

## Make it yours with new numbers

A second class answered the same survey. Update a copy of the report.

| Group | Invited | Replied |
|---|---:|---:|
| A | 30 | 21 |
| B | 50 | 24 |

1. Replace your name, then the table, the sentence above it and the number of students in Data and method. The groups are no longer equal in size.
2. The figure still shows the first class. Replace it with your own image or remove it, together with the sentence that refers to it.
3. Compile, then check the PDF: no `??`, no `?` citations, and every number in the text agrees with the table.

??? question "Check your numbers"

    Group A: 21 of 30 is 70%. Group B: 24 of 50 is 48%. Overall: 45 of 80 is 56% (56.25%). The overall rate is not the average of 70% and 48%, because group B is larger.

If it stops compiling, undo your last change, compile, then redo it in smaller steps. [Common errors](../learn/troubleshooting.md).

## Before you share it

Follow [Review and share your work](../review-your-paper.md). Remove the placeholder citation or replace it with a source you have checked.
