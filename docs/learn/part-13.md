---
title: "Part 13. Common Mistakes and Debugging"
---

[Learn](index.md) / Handbook

# Part 13. Common Mistakes and Debugging

*The beginner error map and a step-by-step way to find what broke.*

This page follows Part 13 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=99). Source code is shown here; the PDF shows what it compiles to.

## 150. The Beginner Error Map {#the-beginner-error-map}

[PDF page 99](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=99)

| Message or symptom | First thing to check |
|---|---|
| `Undefined control sequence` | Typo in a command, or missing package. |
| `Missing $ inserted` | Math syntax used outside math mode; unmatched dollar sign. |
| `Extra alignment tab &` | Too many ampersands in a table/alignment row. |
| `Missing } inserted` | Missing closing brace nearby. |
| `Runaway argument?` | Often a missing closing brace or environment end. |
| `Environment ... undefined` | Missing package or misspelled environment. |
| `... ended by \end{...}` | Begin/end environment names do not match. |
| Reference displays `??` | Compile again; verify the label exists and spelling matches. |
| Citation displays `?` | Verify citation key and bibliography workflow. |
| `File ... not found` | Wrong path, filename, extension, or capitalization. |
| `Overfull \hbox` | Something is too wide for the line/page. |
| Figure/table moved | Normal float behavior; placement is a request, not an absolute command. |

## 151. Mistake: Missing or Extra Braces {#mistake-missing-or-extra-braces}

[PDF page 99](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=99)

Wrong:

~~~latex
\frac{a}{b
~~~

Correct:

~~~latex
\frac{a}{b}
~~~

When the error message looks strange, inspect the previous few lines. A missing brace can confuse LaTeX far beyond the original typo.

## 152. Mistake: Math Command Outside Math Mode {#mistake-math-command-outside-math-mode}

[PDF page 100](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=100)

Wrong:

~~~latex
The coefficient is \beta.
~~~

Correct:

~~~latex
The coefficient is $\beta$.
~~~

## 153. Mistake: Unescaped Percent, Ampersand, or Underscore {#mistake-unescaped-percent-ampersand-or-underscore}

[PDF page 100](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=100)

Wrong prose:

~~~latex
The response rate is 80%.
R&D spending increases.
data_clean.csv
~~~

Correct prose:

~~~latex
The response rate is 80\%.
R\&D spending increases.
data\_clean.csv
~~~

## 154. Mistake: Mismatched Environments {#mistake-mismatched-environments}

[PDF page 100](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=100)

Wrong:

~~~latex
\begin{align}
a &= b+c
\end{equation}
~~~

Correct:

~~~latex
\begin{align}
a &= b+c
\end{align}
~~~

## 155. Mistake: Using Double Dollars for Display Math {#mistake-using-double-dollars-for-display-math}

[PDF page 101](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=101)

You may see old source files that use:

~~~latex
$$ y = a + bx $$
~~~

For modern LaTeX documents, prefer:

~~~latex
\[
y = a + bx
\]
~~~

or a numbered `equation` environment.

## 156. Mistake: Using Line-Break Commands for Paragraph Spacing {#mistake-using-line-break-commands-for-paragraph-spacing}

[PDF page 101](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=101)

Wrong habit:

~~~latex
First paragraph.\\
\\
Second paragraph.
~~~

Better:

~~~latex
First paragraph.

Second paragraph.
~~~

Use `\\` mainly where a line break is structurally required, such as rows in tables or aligned equations.

## 157. Mistake: Manually Typing Numbers {#mistake-manually-typing-numbers}

[PDF page 101](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=101)

Avoid:

~~~latex
As shown in Table 3 ...
Equation (5) implies ...
~~~

Prefer labels:

~~~latex
As shown in Table~\ref{tab:main} ...
Equation~\eqref{eq:model} implies ...
~~~

If you later insert a table earlier in the paper, the numbers update automatically.

## 158. Mistake: caption and label in the Wrong Order {#mistake-caption-and-label-in-the-wrong-order}

[PDF page 101](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=101)

Better:

~~~latex
\caption{Main Results}
\label{tab:main}
~~~

For tables and figures, `\label` normally comes after `\caption`.

## 159. Mistake: Forcing Every Float with [H] {#mistake-forcing-every-float-with-h}

[PDF page 102](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=102)

`[H]` can be useful, but it says “put this float exactly here.” If you force every table and figure, LaTeX may leave large blank areas.

Start with `[htbp]`. Use `[H]` only when you have a specific reason.

## 160. Mistake: Very Long URLs or Unbreakable Text {#mistake-very-long-urls-or-unbreakable-text}

[PDF page 102](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=102)

Use:

~~~latex
\url{https://example.com/a/very/long/path}
~~~

instead of pasting a long raw URL into prose. For code/file paths, `\path{...}` from `url/hyperref` can also help.

## 161. Overfull and Underfull Boxes {#overfull-and-underfull-boxes}

[PDF page 102](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=102)

An **Overfull &#92;hbox** warning means some line extends beyond its intended width. Common causes:

- a long URL;
- a wide equation;
- a table that is too wide;
- a long unbreakable filename or code string.

An **Underfull &#92;hbox** warning means LaTeX had difficulty spacing a line attractively. It is often cosmetic, but you should visually inspect the page.

## 162. A Systematic Debugging Method {#a-systematic-debugging-method}

[PDF page 102](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=102)

When something breaks:

1. Read the **first** meaningful error, not the 20 errors that follow it.
2. Inspect the reported line and several lines above it.
3. Check braces, dollar signs, `\begin`/`\end`, and special characters.
4. Ask what you changed most recently.
5. Comment out the suspicious block with `%` and compile again.
6. Restore pieces gradually until the error returns.

This “reduce the problem” strategy is much faster than randomly changing commands.

---

[← Part 12](part-12.md) · [All parts](index.md#handbook) · [Part 14 →](part-14.md)
