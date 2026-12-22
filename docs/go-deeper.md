[LaTeX for Academic Writing](index.md) / Go Deeper

# Learn to write a paper independently

Start with a copy of [Minimal](templates.md#minimal). Read in order or choose the task you need. The [full handbook](../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf) and [all 171 sections](https://ningzhanglab.github.io/LaTeX-for-Beginners/learn/) remain available. Section numbers are more reliable than PDF page numbers.

## Structure {#structure}

**Parts 1–2 · No prerequisites.** The preamble sets up the document. The body between `\begin{document}` and `\end{document}` holds the text. Read Section 11, change the title and add a section and a list. Check the heading number and the spacing between paragraphs.

[Title example](first-document.md) · [Part 1](learn/part-01.md) · [Part 2](learn/part-02.md) · [Paragraph example](write-a-paragraph.md) · [Continue to math](#math)

## Mathematical writing {#math}

**Parts 3–4 · Start with a working document.** Use inline math for a symbol inside a sentence and a display for a derivation. In [Homework](templates.md#homework), find the two conditional expectations in Question 1. Align their equals signs with `&=`. Check the second line starts under the first equals sign.

[Read the equation](read-an-equation.md) · [Align](learn/align-equations.md) · [Part 3](learn/part-03.md) · [Part 4](learn/part-04.md) · [Continue to layout](#layout)

## Layout and notation {#layout}

**Parts 5–6 · After basic math.** Compare `$a b$` and `$a\,b$`. The thin space is intentional. Try a numbered list with two subparts in Homework. Use the [preamble guide](../01_LaTeX_Handbooks/LaTeX_Preamble_and_Setup_Guide.pdf) to look up package options.

[Return to text](write-a-paragraph.md) · [Part 5](learn/part-05.md) · [Part 6](learn/part-06.md) · [Continue to references](#references)

## Code and references {#references}

**Part 7 · After sections and lists.** A label gives an object a stable name. Work through the listing options in Section 78 and match the key in the reference. Insert a listing above it and rebuild. The number should update automatically.

[Number and refer](learn/cross-references.md) · [Part 7](learn/part-07.md) · [See a figure label](insert-a-figure.md) · [Continue to tables](#tables)

## Tables and figures {#tables}

**Parts 8–9 · After labels.** A tabular block aligns cells. A table or figure environment lets LaTeX place a numbered object on a suitable page. Work through Sections 95–99. In the [Paper project](templates.md#paper), give the summary table a more informative caption. Keep the label below it. Check both the reference in Results and the object itself.

[Read a table](read-a-table.md) · [Part 8](learn/part-08.md) · [Part 9](learn/part-09.md) · [Insert a figure](insert-a-figure.md) · [Continue to citations](#citations)

## Citations {#citations}

**Part 10 · Bring the full Paper project.** Read Sections 104–106. Use the same key in `\citet` and `\citep`. Compare the two sentences and check that the bibliography contains one entry. See the [build sequence](learn/troubleshooting.md#bibliography).

[Follow a citation](cite-a-paper.md) · [Part 10](learn/part-10.md) · [Continue to projects](#projects)

## Academic projects {#projects}

**Parts 11–12 and 14 · After references.** Choose one outcome.

- **Paper.** Split the Introduction into a separate file. Replace its text with `\input{intro}` in the main file. Compile the main file. The output should stay the same. The multi-file skeleton in Section 165 needs its own section files.
- **Theory.** Find the definition of `\E` and the assumption environment in Paper. Use each in a short example. Check the numbering after adding an assumption.
- **Problem set.** Replace the name and course in Homework. Add one derivation and a table.
- **Seminar.** In [Beamer](templates.md#slides), change both the short and long titles. Compare the footer with the cover. Put extra derivations after the appendix command.

[Split files](learn/split-files.md) · [Part 11](learn/part-11.md) · [Part 12](learn/part-12.md) · [Part 14](learn/part-14.md) · [Return to the figure](insert-a-figure.md) · [Continue to final checks](#checks)

## Debugging and submission {#checks}

**Parts 13 and 15 · Any project.** Save a working copy, remove one closing brace from the author line and rebuild. Locate the first error and restore the brace. Rebuild from a clean folder and use the [submission checklist](learn/path.md#before-you-submit-ten-checks).

[Part 13](learn/part-13.md) · [Part 15](learn/part-15.md) · [Review the result](review-your-paper.md) · [One-week practice plan](learn/path.md) · [Resources](resources.md)
