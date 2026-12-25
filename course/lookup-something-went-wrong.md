# Something went wrong

Find the message, or what looks wrong on the page. Each row gives the likely cause and the fix.

**You see a message:** read the first one only, then look below under [By message](#by-message). Search this page (Ctrl+F, Mac: ⌘+F) for two or three words of it.

**There is no message, but the page looks wrong:** go to [By what you see](#by-what-you-see).

**New to error messages?** Start with [1.4 How do I find the cause of an error?](lesson-1.4-find-an-error.md)

## By message

<a id="find-your-error"></a>

### Commands and packages

| Message | Most likely cause | Fix |
| --- | --- | --- |
| <a id="undefined-control-sequence"></a>`Undefined control sequence.` | A misspelled command, or a missing package | Check the spelling, then see the list below |
| <a id="environment-undefined"></a>`Environment ... undefined.` | The same, for a word after `\begin` | Check the spelling, then the package |
| <a id="missing-package"></a>``File `....sty' not found.`` | A misspelled or missing package | Correct it, or install it: [page 0.1](lesson-0-get-started.md) |
| ``File `....cls' not found.`` | The document type is misspelled, or a journal's file is missing | Correct it, or put the `.cls` file in your folder |
| <a id="option-clash"></a>`Option clash for package ...` | The package is loaded twice, with different settings | Keep one line with all settings |
| `Can be used only in preamble.` | `\usepackage` is in the body | Move it above `\begin{document}` |
| `Missing \begin{document}.` | There is text among the settings. Or you are compiling one part of a larger paper | Move it below `\begin{document}`, or compile the main file: [2.8](lesson-2.8-take-over-a-paper.md) |
| `Command \... already defined.` | The name is taken | Choose another: [2.7](lesson-2.7-your-own-commands.md) |
| `Illegal parameter number in definition` | `#1` without `[1]` | [2.7](lesson-2.7-your-own-commands.md) |

**Which package does this command need?**

| Command | Package |
| --- | --- |
| `\text`, `\eqref`, `align`, `cases`, `pmatrix` | `amsmath` |
| `\mathbb` | `amssymb` |
| `\toprule`, `\midrule`, `\cmidrule`, `\addlinespace` | `booktabs` |
| `\includegraphics` | `graphicx` |
| `\citet`, `\citep` | `natbib` |
| `\url` | `hyperref` |
| `\onehalfspacing`, `\doublespacing` | `setspace` |
| `lstlisting`, `\lstinputlisting` | `listings` |
| `subfigure` | `subcaption` |
| `threeparttable`, `tablenotes` | `threeparttable` |
| `S` columns | `siunitx` |
| `tabularx`, `X` columns | `tabularx` |
| `longtable` | `longtable` |
| `sidewaystable` | `rotating` |
| `\FloatBarrier` | `placeins` |
| `proof`, `\theoremstyle` | `amsthm` |
| `\textcolor`, `\color` | `xcolor` |
| `tikzpicture` | `tikz` |

### Braces, \begin and \end

→ [1.3 How do \begin and \end pair up?](lesson-1.3-begin-and-end.md)

| Message | Most likely cause | Fix |
| --- | --- | --- |
| <a id="runaway-argument"></a>`Runaway argument?`, `File ended while scanning use of ...` | A `}` is missing | Search for the text shown below the message |
| `Too many }'s.` | One `}` too many. Or an `\end{table}` or `\end{figure}` without its `\begin` | Delete it, or add the `\begin` |
| <a id="environment-mismatch"></a>`\begin{...} on input line ... ended by \end{...}.` | An `\end` is missing, or the names differ | Add or correct it |
| `\begin{document} ended by \end{...}.` | An `\end` without a `\begin` | Delete it, or add the `\begin` |
| `Something's wrong--perhaps a missing \item.` | A list entry has no `\item`. Or `enumitem` is missing | Add it |
| `Lonely \item--perhaps a missing list environment.` | `\item` is outside a list | Put it between `\begin` and `\end` |

### Text and math

→ [1.5 Text](lesson-1.5-text-and-symbols.md) · [1.8 Formulas](lesson-1.8-write-a-formula.md) · [1.9 Several lines](lesson-1.9-derivations-and-matrices.md)

| Message | Most likely cause | Fix |
| --- | --- | --- |
| <a id="missing-dollar"></a>`Missing $ inserted.` | `_`, `^` or `\beta` in ordinary text | `log\_wage`, or `$\beta$` |
| The same, on an empty line | A `$` is not closed, or a formula has an empty line in it | Close it, or delete the empty line |
| `Double subscript.` | `x_i_t` | `x_{it}` |
| `Display math should end with $$.` | There is a `$` inside `equation` | Delete it |
| `Missing } inserted.` at `\end{align}` | There is a `$` inside `align` | Delete it |
| `Paragraph ended before \align was complete.` | There is an empty line inside `align` | Delete it |
| `Missing \right. inserted.` | `\left(` without `\right)` | Add it |
| `Extra }, or forgotten \right.` | A new line starts between `\left(` and `\right)` | Use `\bigl(` and `\bigr)` |
| `\... allowed only in math mode.` | A math command in ordinary text | Put it between `$` signs |
| `Unicode character ...` | A pasted symbol, such as β, or Chinese text | Write `$\beta$`. For Chinese, see [Write in Chinese](lookup-chinese.md) |
| ``You can't use `macro parameter character #' ...`` | `#` in text | `\#` |
| `There's no line here to end.` | `\\` at the start of a paragraph | Delete it |

### Tables

→ [1.10 How do I make a table?](lesson-1.10-make-a-table.md)

| Message | Most likely cause | Fix |
| --- | --- | --- |
| <a id="extra-alignment-tab"></a>`Extra alignment tab has been changed to \cr.` | No `\\` at the end of the row above, or one `&` too many | Check the row above first |
| `Misplaced alignment tab character &.` | `&` in ordinary text | `\&` |
| `Misplaced \noalign.` | No `\\` before a table line, or a `%` has hidden it | Add `\\`, or write `\%` |
| `Illegal character in array arg.` | A wrong letter in `{lcc}` | Use `l`, `c`, `r` or `p{4cm}` |
| `Use of \@array doesn't match its definition.` | `{lcc}` is missing | Add it after `\begin{tabular}` |
| `Invalid number '...'.` | A word or a parenthesis in an `S` column | Braces: `{Yes}`. See [2.3](lesson-2.3-regression-table.md) |
| `Not in outer par mode.` | One `table` inside another, often from exported code | Keep one: [2.4](lesson-2.4-tables-from-software.md) |
| `\caption outside float.` | `\caption` is outside `table` and `figure` | Move it inside |

### Figures

→ [1.11 How do I insert a figure?](lesson-1.11-insert-a-figure.md)

| Message | Most likely cause | Fix |
| --- | --- | --- |
| <a id="file-not-found"></a>``File `....pdf' not found`` | The name, folder or capital letters differ | Copy the exact name |
| `Unknown graphics extension: ...` | LaTeX cannot read this file type | Export it as PDF or PNG |
| `Illegal unit of measure (pt inserted).` | `width=8` has no unit | `width=8cm` |

### Slides, drawings, long documents

| Message | Most likely cause | Fix |
| --- | --- | --- |
| `File ended while scanning use of \beamer@collect@@body.` | An `\end{frame}` is missing | [3.2](lesson-3.2-make-slides.md) |
| `File ended while scanning use of \@xverbatim.` | Code on a slide without `[fragile]` | [3.2](lesson-3.2-make-slides.md) |
| `Giving up on this path. Did you forget a semicolon?` | A `;` is missing in a drawing, often one line above | [3.6](lesson-3.6-draw-diagrams.md) |
| ``No shape named `...' is known.`` | A misspelled name in a drawing | [3.6](lesson-3.6-draw-diagrams.md) |
| `Two \documentclass or \documentstyle commands.` | One complete paper stands inside another | [3.4](lesson-3.4-journal-format.md) |
| `Incomplete \iftrue; all text was ignored after line ...` | A `\fi` is missing | [3.4](lesson-3.4-journal-format.md) |
| `\include cannot be nested.` | `\include` inside a chapter file | [3.7](lesson-3.7-organize-a-thesis.md) |

## By what you see

### Something is missing

| What you see | Most likely cause | Fix |
| --- | --- | --- |
| No PDF at all | A missing `}`, or a missing file | Read the first message |
| <a id="missing-text"></a>The rest of a sentence | `%` without a backslash | `\%` |
| The title | No `\maketitle` | Add it below `\begin{document}` |
| The last paragraph | It is below `\end{document}` | Move it up |
| The table of contents is empty | LaTeX needs another run | Compile again |
| The reference list | No citation, a wrong file name, or no style | [1.13](lesson-1.13-cite-a-paper.md) |
| My latest change | You have not compiled, or are editing another file | Compile. Check the file name |

### Something is wrong

| What you see | Most likely cause | Fix |
| --- | --- | --- |
| <a id="reference-undefined"></a>`??` | A new or misspelled name | Compile again. Then compare the names in `\ref` and `\label` |
| <a id="citation-undefined"></a><a id="bibliography"></a>`?` instead of an author | The name is not in the `.bib` file | Copy it from the entry |
| "Table 2", but the title says Table 1 | `\label` comes before `\caption` | Swap them |
| The number belongs to another table | Two labels have the same name. The log says `multiply defined` | Rename one: [1.12](lesson-1.12-numbers.md) |
| `sectionData` | The backslash is missing | `\section{Data}` |
| `¡` or `¿` | `<` or `>` in ordinary text | `$<$`, `$>$` |
| Italics without spaces | A `$` that means dollars, or words in a formula | `\$`, or `\text{...}` |
| Only the first letter is lowered | `x_it` | `x_{it}` |
| `1.704` instead of 1,704 | An `S` column reads the comma as a decimal point | `{1,704}` |
| "Bank (2020)" | An institution was read as a person | `{{World Bank}}`. See [2.5](lesson-2.5-manage-references.md) |
| Two numbers in one table cell | A missing `&` | Count the `&` in that row |
| One formula number too many | `\\` after the last line of `align` | Delete it |

### Something is in the wrong place

| What you see | Most likely cause | Fix |
| --- | --- | --- |
| A table or figure on another page | LaTeX looks for a good place | Usually fine. Refer to it by number |
| <a id="overfull-hbox"></a>Text, a table or a picture in the margin | It is too wide | `width=\linewidth` for pictures. For tables and formulas, see [2.6](lesson-2.6-too-wide.md) |
| Two pictures below each other, not side by side | They are too wide together, or there is an empty line | [2.2](lesson-2.2-arrange-figures.md) |
| The title of a table touches its top line | LaTeX leaves almost no space there | `\usepackage{caption}` |
| Code runs off the page | Lines may not wrap | [1.7](lesson-1.7-lists-quotes-code.md) |

### Something strange is printed

| What you see | Most likely cause | Fix |
| --- | --- | --- |
| ¡¡¡¡¡¡¡ HEAD | Two versions of a file were not brought together completely | [3.8](lesson-3.8-write-together.md) |

## Still stuck?

Cut the file down to a dozen lines: [1.14 How do I find the answer myself?](lesson-1.14-find-the-answer.md)

**More pages to look things up:** [Cheat sheets to print](lookup-cheat-sheets.md) · [Math symbols](lookup-symbols.md) · [Installation problems](lookup-installation.md) · [Write in Chinese](lookup-chinese.md) · [Move from Word](lookup-from-word.md) · [Check what AI writes](lookup-check-ai.md) · [Words you will meet](lookup-glossary.md) · [Templates](lookup-templates.md)
