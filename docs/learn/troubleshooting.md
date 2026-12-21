# Troubleshooting

Find the message from your log, then follow its check and fix. Keep a copy of your file before large changes.

## Find your error

| Message or symptom | Go to |
|---|---|
| `Undefined control sequence` | [Fix](#undefined-control-sequence) |
| `Missing $ inserted` | [Fix](#missing-dollar) |
| `Extra alignment tab has been changed to \cr` | [Fix](#extra-alignment-tab) |
| `Runaway argument?` or `Missing } inserted` | [Fix](#runaway-argument) |
| `Environment ... undefined` | [Fix](#environment-undefined) |
| `\begin{...} ended by \end{...}` | [Fix](#environment-mismatch) |
| `Option clash` | [Fix](#option-clash) |
| Reference shows `??` | [Fix](#reference-undefined) |
| Citation shows `?` · citation undefined | [Fix](#citation-undefined) |
| `File ... not found` | [Fix](#file-not-found) |
| `.sty` not found | [Fix](#missing-package) |
| Text disappeared | [Fix](#missing-text) |
| `Overfull \hbox` | [Fix](#overfull-hbox) |
| Figure or table moved | [Where floats go](float-placement.md) |

## Errors and fixes

The messages below come from compiling small broken files with pdfLaTeX. Line numbers and wording can differ slightly between versions.

### Undefined control sequence {#undefined-control-sequence}

```text
! Undefined control sequence.
l.3 We invited 80 students. Of these, \textbff
                                              {48} replied (60\%).
```

**Meaning.** LaTeX met a command it does not know. The line breaks right after it.

**Likely causes.** A spelling mistake, or a package that defines the command is not loaded.

**Check first.** Read the command at the end of the first `l.` line.

**Fix.** Correct the spelling, or add the `\usepackage` line.

**Then verify.** Compile and find the text on the page.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/undefined-control-sequence/main.tex"
    ```

### Runaway argument / File ended while scanning {#runaway-argument}

```text
Runaway argument?
! File ended while scanning use of \author .
```

**Meaning.** LaTeX kept reading to find a closing brace and reached the end of the file.

**Likely causes.** A missing `}` or a missing `\end{...}`.

**Check first.** Look at the command named in the message and count its braces.

**Fix.** Add the brace where the argument should end.

**Then verify.** Compile; the text after that point must be on the page again.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/missing-brace/main.tex"
    ```

### Missing $ inserted {#missing-dollar}

```text
! Missing $ inserted.
l.3 The observation index is x_
                               i.
```

**Meaning.** A command or symbol that only works in math appeared in ordinary text.

**Likely causes.** `_`, `^` or a Greek letter outside math, or an unmatched `$`.

**Check first.** Look at the character where the line breaks.

**Fix.** Write `$x_i$`. For a literal underscore, write `\_`.

**Then verify.** The symbol appears as intended, not only without an error.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/missing-dollar/main.tex"
    ```

### File not found {#file-not-found}

```text
! Package pdftex.def Error: File `figures/missing.pdf' not found: using draft setting.
```

**Meaning.** The path inside `\includegraphics` or `\input` does not point to a file.

**Likely causes.** Wrong folder, name, capitalization or extension, for example `.pdf.pdf`.

**Check first.** Compare the path with the real file, starting from the folder of `main.tex`.

**Fix.** Move the file or correct the path. Do not delete the figure to silence the error.

**Then verify.** The image you expect is on the page.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/file-not-found/main.tex"
    ```

### A .sty file is not found {#missing-package}

```text
! LaTeX Error: File `nosuchpackage.sty' not found.
```

**Meaning.** Your TeX installation lacks a package, or its name is misspelled.

**Likely causes.** A small installation such as TinyTeX, or a typo.

**Check first.** Check the spelling in `\usepackage`.

**Fix.** Install the package (see [A package is missing](#a-package-is-missing)).

**Then verify.** Compile again; another package may be missing too.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/missing-package/main.tex"
    ```

### Extra alignment tab {#extra-alignment-tab}

```text
! Extra alignment tab has been changed to \cr.
```

**Meaning.** A row has more cells than the table or alignment allows.

**Likely causes.** One `&` too many, or a column letter missing in `\begin{tabular}{...}`.

**Check first.** Count `&` in the named row. A row with three columns has two.

**Fix.** Remove the extra `&` or add a column letter.

**Then verify.** Compare every column with the data.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/extra-alignment-tab/main.tex"
    ```

### Environment undefined {#environment-undefined}

```text
! LaTeX Error: Environment algin undefined.
```

**Meaning.** LaTeX does not know the name in `\begin{...}`.

**Likely causes.** A spelling mistake or a missing package.

**Check first.** Read the name in the message.

**Fix.** Correct it, for example `align`, and load `amsmath`.

**Then verify.** Compile; correct the matching `\end` too.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/environment-undefined/main.tex"
    ```

### \begin ended by \end {#environment-mismatch}

```text
! LaTeX Error: \begin{itemize} on input line 3 ended by \end{enumerate}.
```

**Meaning.** An environment was closed with the wrong name.

**Likely causes.** A copied `\end` line, or a missing inner `\end`.

**Check first.** Go to the input line in the message and pair each `\begin` with an `\end`.

**Fix.** Make the names match, innermost first.

**Then verify.** The list or equation ends where you intend.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/mismatched-environment/main.tex"
    ```

### Option clash {#option-clash}

```text
! LaTeX Error: Option clash for package geometry.
```

**Meaning.** A package was requested twice with different options.

**Likely causes.** Two `\usepackage` lines, or a class that already loads the package.

**Check first.** Search the preamble and class for the package name.

**Fix.** Keep one line, or use `\PassOptionsToPackage` before the class ([details](packages.md#option-clash)).

**Then verify.** Page layout or colors are what you set.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/option-clash/main.tex"
    ```

### Citation undefined {#citation-undefined}

```text
LaTeX Warning: Citation `smith2099' on page 1 undefined on input line 3.
```

**Meaning.** The PDF shows `?` because no entry with that key was found. The build does not stop.

**Likely causes.** A misspelled key, a `.bib` file in another folder, or BibTeX did not run.

**Check first.** Search `references.bib` for the exact key.

**Fix.** Correct the key or add the checked entry, then run the full build ([sequence](#bibliography)).

**Then verify.** No `?` in the text and the entry is in the reference list.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/undefined-citation/main.tex"
    ```

### Reference undefined (??) {#reference-undefined}

```text
LaTeX Warning: Reference `fig:missing' on page 1 undefined on input line 3.
```

**Meaning.** The PDF shows `??`. The build does not stop.

**Likely causes.** Only one pass so far, or `\label` and `\ref` differ.

**Check first.** Compile again, then compare the two spellings.

**Fix.** Correct the key; put `\label` after `\caption`.

**Then verify.** The number matches the object.

??? example "A small file that produces this"

    ```latex
    --8<-- "examples/errors/undefined-reference/main.tex"
    ```

### Part of a sentence disappeared {#missing-text}

No error appears. An unescaped `%` started a comment, so the rest of that line was ignored. Write `\%`. Then read the sentence in the PDF, not only in the source.

### Overfull \hbox {#overfull-hbox}

```text
Overfull \hbox (12.3pt too wide) in paragraph at lines 10--12
```

Something sticks into the margin: a long URL, word, equation or table. Look at those lines on the page. Use `\url{...}` for links, break equations ([long content](long-content.md)) or reduce the table. The number in this message depends on your document.

## How to debug, step by step

1. Read the **first** error, not the twenty that follow it.
2. Look at the reported line **and several lines above it**.
3. Check braces, dollar signs, `\begin`/`\end` pairs, and special characters.
4. Ask what you changed most recently.
5. Comment out the suspicious block with `%` and compile again.
6. Restore pieces gradually until the error comes back.

This "reduce the problem" method is much faster than changing commands at random.

## Common mistakes and their fixes

=== "Missing brace"

    **Wrong**

    ```latex
    \frac{a}{b
    ```

    **Correct**

    ```latex
    \frac{a}{b}
    ```

    A missing brace can confuse LaTeX far from the typo, so check the lines before the reported one.

=== "Math outside math mode"

    **Wrong**

    ```latex
    The coefficient is \beta.
    ```

    **Correct**

    ```latex
    The coefficient is $\beta$.
    ```

=== "Special characters"

    **Wrong**

    ```latex
    The response rate is 80%.
    R&D spending increases.
    data_clean.csv
    ```

    **Correct**

    ```latex
    The response rate is 80\%.
    R\&D spending increases.
    data\_clean.csv
    ```

    A bare `%` turns the rest of the line into a comment.

=== "Mismatched environments"

    **Wrong**

    ```latex
    \begin{align}
    a &= b+c
    \end{equation}
    ```

    **Correct**

    ```latex
    \begin{align}
    a &= b+c
    \end{align}
    ```

=== "Typed numbers"

    **Avoid**

    ```latex
    As shown in Table 3 ...
    Equation (5) implies ...
    ```

    **Prefer labels**

    ```latex
    As shown in Table~\ref{tab:main} ...
    Equation~\eqref{eq:model} implies ...
    ```

    If you later add a table earlier in the paper, the numbers update by themselves.

=== "Caption and label"

    ```latex
    \caption{Main Results}
    \label{tab:main}
    ```

    Put `\label` **after** `\caption`, or the reference may point to the wrong number.

=== "Old display math"

    You may see `$$ y = a + bx $$` in old files. In modern LaTeX, prefer:

    ```latex
    \[
      y = a + bx
    \]
    ```

    or a numbered `equation` environment.

## Habits that prevent problems

- **Do not use `\\` for paragraph spacing.** Leave a blank line in the source instead. Use `\\` only where a break is structurally required, such as table rows or aligned equations.
- **Start float placement with `[htbp]`.** Forcing every float with `[H]` can leave large blank areas.
- **Wrap long URLs in `\url{...}`** so they can break across lines.
- **Overfull `\hbox`** means a line is too wide. **Underfull `\hbox`** means LaTeX struggled to space a line nicely; it is often cosmetic, but look at the page.

## Setup problems

### A package is missing

The error looks like this:

```text
LaTeX Error: File `booktabs.sty' not found.
```

Your document is fine; your TeX installation just lacks the package. With TinyTeX or TeX Live:

```bash
tlmgr install booktabs
```

If you do not know which package holds a file:

```bash
tlmgr search --global --file "/booktabs.sty"
```

In R, use `tinytex::tlmgr_install("booktabs")`. Do not delete useful LaTeX code just to silence a missing-package error.

### VS Code cannot find LaTeX

Symptoms: `spawn latexmk ENOENT` or `latexmk: command not found`. Try these in order:

1. Restart VS Code.
2. Open a **new** terminal.
3. Restart your computer.
4. Check `pdflatex --version` and `latexmk --version`.
5. Confirm TinyTeX is installed (in R, `tinytex::tinytex_root()`).

More detail is in the [Setup Guide](../../SETUP_GUIDE.md).

### Still stuck?

Compile the [installation test](../../00_Start_Here/LaTeX_Installation_Test.tex). If that works, the problem is in your document. If it fails, the problem is in your setup. Overleaf is a good fallback while you sort out a local install.

## Bibliography {#bibliography}

If you see a question mark where a citation belongs, look for the exact key in references.bib. Use [the complete Paper ZIP](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/paper.zip). In the folder with main.tex, a full manual build runs these commands in sequence.

~~~bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
~~~

BibTeX reads the requested keys and prepares the bibliography. The last passes insert it and resolve references. Check the first error in the log if a command fails. [Return to the citation](../cite-a-paper.md).

## A picture is missing

Compare the exact folder, filename, capitalization and extension with the path inside `\includegraphics`. The Paper ZIP expects `figures/example_figure.pdf`. Restore the whole project in a fresh folder if necessary. [Follow the figure example](../insert-a-figure.md).

## The old title is still visible

Check that you edited the file being built. Then look for a missing brace above the first error. [Compare the two author lines](../first-document.md).
