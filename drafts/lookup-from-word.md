# Move from Word to LaTeX

*Draft for review. Not published. The commands with pandoc are from its manual and have not been tested here.*

**In short:** a short paper is quickest by hand. Copy the text, then rebuild headings, formulas, tables and references one after the other.

**Should you move at all?** If the paper is nearly finished, or your coauthors only use Word, stay with Word. Start the next paper in LaTeX.

**Jump to:** [What becomes what](#what-becomes-what) · [By hand](#by-hand-step-by-step) · [With a program](#with-a-program) · [Pasted text makes trouble](#pasted-text-makes-trouble) · [Back to Word](#back-to-word)

## What becomes what

| In Word | In LaTeX | More |
| --- | --- | --- |
| Heading 1, Heading 2 | `\section{...}`, `\subsection{...}` | [1.6](lesson-1.6-titles-and-sections.md) |
| Bold, italic | `\textbf{...}`, `\emph{...}` | [1.5](lesson-1.5-text-and-symbols.md) |
| Enter for a new paragraph | An empty line | [1.1](lesson-1.1-read-a-file.md) |
| Bullets, numbers | `itemize`, `enumerate` | [1.7](lesson-1.7-lists-quotes-code.md) |
| Insert footnote | `\footnote{...}` | [1.5](lesson-1.5-text-and-symbols.md) |
| Equation editor | `$...$`, `equation` | [1.8](lesson-1.8-write-a-formula.md) |
| Insert table | `tabular` | [1.10](lesson-1.10-make-a-table.md) |
| Insert picture | `\includegraphics{...}` | [1.11](lesson-1.11-insert-a-figure.md) |
| Insert caption, cross-reference | `\caption`, `\label`, `\ref` | [1.12](lesson-1.12-numbers.md) |
| References from Zotero or EndNote | A `.bib` file and `\citet` | [1.13](lesson-1.13-cite-a-paper.md) |
| Table of contents | `\tableofcontents` | [1.6](lesson-1.6-titles-and-sections.md) |
| Comments | `% ...`, or a colored note | [3.8](lesson-3.8-write-together.md) |
| Track changes | latexdiff, or the version history | [3.5](lesson-3.5-answer-reviewers.md) |
| Page break | `\newpage` | [1.6](lesson-1.6-titles-and-sections.md) |

## By hand, step by step

Compile after each step.

**1. Prepare the frame.** Take the paper from the [templates](lookup-templates.md).

**2. Copy the text,** one section at a time. All formatting is lost, and that is good. Put `\section{...}` around the headings and an empty line between paragraphs.

**3. Repair the special symbols.** Search for `%`, `&`, `$`, `#` and `_` in the text. Each needs a backslash: `5\%`, `R\&D`.

**4. Formulas.** Word can write many formulas as LaTeX code:

1. Click the formula. The **Equation** tab opens.
2. Select **LaTeX**.
3. Select **Convert**, then **Linear**.
4. Copy the code and put it between `$ $` or in an `equation`.

If your Word doesn't have this, type the formula with the help of the [symbol page](lookup-symbols.md). Compare every formula with the original, either way.

**5. Tables.** The best way is to make them again from Stata, R or Python: [2.4](lesson-2.4-tables-from-software.md). For a small one, copy it to Excel. If it has three columns, type this in the first free cell and pull it down:

```text
=A1&" & "&B1&" & "&C1&" \\"
```

You get the rows for `tabular`. Excel gives all digits, so round the numbers first, or use `TEXT(B1,"0.00")` instead of `B1`.

**6. Pictures.** Don't copy them from Word. Save them again as PDF from the program that made them. Is there only the Word file? Right-click the picture and save it as a picture.

**7. References.** Export them from Zotero or EndNote as **BibTeX**. In the text, replace "(Preston, 1975)" with `\citep{preston1975}`. Search for "19" and "20" to find them all.

**8. Numbers.** Replace "Table 2" and "Section 3" with `\ref`. Search for "Table", "Figure", "Section" and "equation".

**9. Compare.** Put the Word file and the PDF side by side. Check each number, each formula, each footnote.

## With a program

For a long text, [pandoc](https://pandoc.org/) can do the first part. It is free. After [installing it](https://pandoc.org/installing.html), type in the terminal, in the folder of your paper:

```bash
pandoc paper.docx -s -o paper.tex --extract-media=media
```

This writes `paper.tex` and saves the pictures in the folder `media`.

| Usually fine | Check, and often redo |
| --- | --- |
| Text, headings, lists, footnotes | Tables, positions of pictures |
| Simple formulas | References and numbers: they become ordinary text |

Copy the parts you need into a clean template. The file from pandoc has a long preamble that you don't need.

**Don't upload an unpublished paper to an unknown website that converts files.** You don't know who keeps a copy.

## Pasted text makes trouble

Word uses characters that look right and may still stop LaTeX:

| You pasted | What happens | Write |
| --- | --- | --- |
| “curly” quotation marks | Works | – |
| – and — | Works | Or `--` and `---` |
| é, ü, ñ | Works | – |
| −1.45, with a real minus sign | Error: `Unicode character − (U+2212)` | `$-1.45$` |
| ≤, ≥, ≠ | Error: `Unicode character ≤ (U+2264)` | `$\leq$`, `$\geq$`, `$\neq$` |
| α, β, ε | Error: `Unicode character β (U+03B2)` | `$\alpha$`, `$\beta$`, `$\varepsilon$` |
| Nothing that you can see | Error with `(U+200B)`: an invisible character | Delete the space around it and type it again |

All of them give the same message: `not set up for use with LaTeX`. The sign itself is in the message, so you can search for it.

## Back to Word

Some journals and coauthors want a Word file. Pandoc also works the other way:

```bash
pandoc main.tex -o main.docx --citeproc --bibliography=references.bib
```

Expect to repair tables, figures and numbers by hand. So do this **once, at the end**. If a coauthor only wants to comment, send the PDF.

## Related pages

- [0 How do I make my first page?](lesson-0-get-started.md)
- [I want to ...](lookup-i-want-to.md)
- [2.5 How do I tidy my references?](lesson-2.5-manage-references.md)
