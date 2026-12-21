---
title: "Part 7. Showing Code and Referencing Things in Your Paper"
---

[Learn](index.md) / Handbook

# Part 7. Showing Code and Referencing Things in Your Paper

*Showing code in your document, and referencing figures, tables and equations.*

This page follows Part 7 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=60). Source code is shown here; the PDF shows what it compiles to.

## 75. Three Different Jobs: Inline Code, Code Blocks, and References {#three-different-jobs-inline-code-code-blocks-and-references}

[PDF page 60](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=60)

These three ideas look similar to a beginner, but they do different jobs:

| **What you want** | **Typical LaTeX tool** |
|---|---|
| Show a command literally inside a sentence | `\verb`, `\lstinline`, or `\texttt` |
| Show several lines of source code | `verbatim` or `lstlisting` |
| Refer to a figure, table, equation, or section | `\label` + `\ref`, `\autoref`, or `\cref` |

!!! tip "Beginner tip"
    When you want the PDF to literally show a command such as `\qquad`, you are *typesetting code*. When you write `Figure\string~\ref{fig:main}`, you are creating a *cross-reference*.

## 76. Inline Code: Showing a LaTeX Command Literally {#inline-code-showing-a-latex-command-literally}

[PDF page 61](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=61)

Suppose you want your PDF to say: “Use `\qquad` for a large math-space.” If you simply type `\qquad`, LaTeX tries to execute the command. To show the command itself, use a verbatim-style command.

### The simplest tool: verb

**What you type**

~~~latex
Use \verb|\qquad| for a large horizontal space.
Use \verb|\textwidth| for the page text width.
~~~

**What appears in the PDF** · [page 61](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=61)

Use `\qquad` for a large horizontal space. Use `\textwidth` for the page text width.

**What it means**

The character immediately after `\verb` is a delimiter. Here the delimiter is `|`. LaTeX prints everything between the two delimiters literally.

You can choose another delimiter when the text itself contains `|`:

~~~latex
\verb+\qquad+
\verb!data_file.dta!
~~~

!!! warning "Common mistake"
    Do not write braces after `\verb`. It is `\verb|text|`, not `\verb{text}`. Also avoid `\verb` inside section titles and captions.

### lstinline: inline code that matches your listings style

Because this handbook already uses the `listings` package, you can also write:

**What you type**

~~~latex
The command \lstinline|\qquad| inserts a large space.
The file \lstinline|analysis.R| contains the main estimation code.
~~~

**What appears in the PDF** · [page 61](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=61)

The command `\qquad` inserts a large space. The file `analysis.R` contains the main estimation code.

!!! tip "Beginner tip"
    For a conventional research paper, you usually do not need inline code often. It is most useful in notes, teaching material, appendices, replication documentation, and a LaTeX handbook like this one.

### texttt: typewriter font, but not truly verbatim

**What you type**

~~~latex
\texttt{analysis.R}
\texttt{data\_clean.dta}
~~~

**What appears in the PDF** · [page 61](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=61)

`analysis.R` `data_clean.dta`

`\texttt` changes the font, but LaTeX still interprets reserved characters. That is why the underscore must be escaped in `data_clean.dta`. For arbitrary source code, `\verb` or `\lstinline` is easier.

## 77. Code Blocks: verbatim vs. lstlisting {#code-blocks-verbatim-vs-lstlisting}

[PDF page 62](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=62)

### verbatim: the basic built-in code block

The `verbatim` environment prints characters exactly as typed. Reserved characters such as `%`, `_`, `&`, and `\` do not need escaping inside it.

**What you type**

~~~latex
\begin{verbatim}
reg y x1 x2, robust
save results_main.dta, replace
\end{verbatim}
~~~

**What appears in the PDF** · [page 62](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=62)

~~~latex
reg y x1 x2, robust
save results_main.dta, replace
~~~

**What it means**

`verbatim` is simple and dependable. It is good when you only need to show literal text and do not care about captions, labels, frames, syntax highlighting, or line numbers.

### lstlisting: better for polished code blocks

The `listings` package gives you much more control.

**What you type**

~~~latex
\begin{lstlisting}[language=R]
df <- read.csv("data/analysis.csv")
model <- lm(y ~ x1 + x2, data = df)
summary(model)
\end{lstlisting}
~~~

**What appears in the PDF** · [page 62](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=62)

~~~latex
df <- read.csv("data/analysis.csv")
model <- lm(y ~ x1 + x2, data = df)
summary(model)
~~~

!!! tip "Beginner tip"
    For Stata code, you can leave `language=` unspecified unless you define a custom Stata language. The code block will still print correctly.

## 78. Useful listings Options {#useful-listings-options}

[PDF page 63](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=63)

A code block can have a caption, line numbers, a label, and a language.

**What you type**

~~~latex
\begin{lstlisting}[
  language=R,
  numbers=left,
  caption={Minimal data-cleaning example},
  label={lst:cleaning-demo}
]
df <- subset(df, age >= 18)
df$log_income <- log(df$income)
\end{lstlisting}
~~~

**What appears in the PDF** · [page 63](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=63)

~~~latex
df <- subset(df, age >= 18)
df$log_income <- log(df$income)
~~~

Now you can refer to the listing just like a figure or table:

**What you type**

~~~latex
Listing~\ref{lst:cleaning-demo} shows the cleaning step.
~~~

**What appears in the PDF** · [page 63](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=63)

Listing [see PDF] shows the cleaning step.

## 79. Include Code from an External File {#include-code-from-an-external-file}

[PDF page 63](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=63)

In a research project, it is often better not to copy code into the paper manually. The `listings` package can read a source file directly.

**What you type**

~~~latex
\lstinputlisting[language=R]{code/main_analysis.R}
~~~

**What appears in the PDF** · [page 63](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=63)

The contents of `code/main_analysis.R` are inserted as a code listing. For example, if that file begins with two R commands, the PDF could show:

~~~latex
df <- read.csv("data.csv")
summary(df)
~~~

You can also include only part of a file:

~~~latex
\lstinputlisting[
  language=Python,
  firstline=20,
  lastline=45
]{code/figure1.py}
~~~

!!! tip "Beginner tip"
    This is useful for appendices, replication notes, teaching notes, or presentations. Most journal articles do not print large blocks of analysis code in the main paper itself.

## 80. The Basic Figure Reference Workflow {#the-basic-figure-reference-workflow}

[PDF page 64](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=64)

A figure has four jobs: create a float, insert the image, provide a caption, and attach a label.

**What you type**

~~~latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.75\linewidth]{figures/main_result.pdf}
  \caption{Main result}
  \label{fig:main-result}
\end{figure}
~~~

**What appears in the PDF** · [page 64](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=64)

Because this handbook does not ship the external image, an equivalent visible placeholder is:

> *Compiled output: see [page 64 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=64).*

The most important ordering rule is:

**caption first, label second**

Then refer to it in your prose:

**What you type**

~~~latex
Figure~\ref{fig:main-result} reports the main result.
~~~

If the figure is numbered 2, the PDF automatically says:

**What appears in the PDF** · [page 64](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=64)

**Figure 2 reports the main result.**

!!! warning "Common mistake"
    Do not manually type “Figure 2” throughout your source. If the figure order changes, the number becomes wrong. Use `\ref`.

## 81. ref, eqref, autoref, cref, and Cref {#ref-eqref-autoref-cref-and-cref}

[PDF page 65](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=65)

There are several levels of convenience.

| **Command** | **Typical source** | **What it does** |
|---|---|---|
| `\ref` | `Figure\string~\ref{fig:main}` | Prints only the number; you type “Figure” yourself. |
| `\eqref` | `\eqref{eq:main}` | Prints the equation number with parentheses. |
| `\autoref` | `\autoref{fig:main}` | `hyperref` automatically adds the object name. |
| `\cref` | `\cref{fig:main}` | `cleveref` automatically chooses “figure”, “table”, “section”, etc. |
| `\Cref` | `\Cref{fig:main}` | Same as `\cref`, but capitalized for the start of a sentence. |

For example, suppose a figure has `\label{fig:demo-ref}` and is numbered 3.

**What you type**

~~~latex
Figure~\ref{fig:demo-ref}
\autoref{fig:demo-ref}
\cref{fig:demo-ref}
\Cref{fig:demo-ref}
~~~

**What appears in the PDF** · [page 65](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=65)

If the referenced figure is number 3, these produce:

> Figure 3  Figure 3  figure 3  Figure 3

!!! tip "Beginner tip"
    For beginners, `Figure\string~\ref{...}` is completely fine. Once your paper has many references, `cleveref` can reduce typing and prevent mistakes such as writing “Table” before a figure reference.

## 82. Referencing Several Objects at Once with cleveref {#referencing-several-objects-at-once-with-cleveref}

[PDF page 66](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=66)

One advantage of `cleveref` is that it can format several references together.

**What you type**

~~~latex
\cref{fig:main,fig:robustness}
\cref{tab:summary,tab:main,tab:robust}
~~~

**What appears in the PDF** · [page 66](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=66)

Depending on the numbering, LaTeX can produce:

> figures 2 and 3  tables 1–3

You do not have to manually decide whether to write “Figure” or “Figures.”

## 83. Panel References in Multi-Panel Figures {#panel-references-in-multi-panel-figures}

[PDF page 66](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=66)

With the `subcaption` package, each panel can have its own label.

**What you type**

~~~latex
\begin{figure}[htbp]
  \centering
  \begin{subfigure}{0.47\textwidth}
    \includegraphics[width=\linewidth]{figures/panel_a.pdf}
    \caption{Full sample}
    \label{fig:panel-a-ref}
  \end{subfigure}
  \hfill
  \begin{subfigure}{0.47\textwidth}
    \includegraphics[width=\linewidth]{figures/panel_b.pdf}
    \caption{Restricted sample}
    \label{fig:panel-b-ref}
  \end{subfigure}
  \caption{Main results by sample}
  \label{fig:two-panel-ref}
\end{figure}
~~~

**What appears in the PDF** · [page 66](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=66)

> *Compiled output: see [page 66 of the handbook PDF](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=66).*

Then you can write:

~~~latex
Figure~\ref{fig:two-panel-ref}\subref{fig:panel-a-ref}
Figure~\ref{fig:two-panel-ref}\subref{fig:panel-b-ref}
~~~

which gives forms such as **Figure 4(a)** and **Figure 4(b)**.

## 84. The Same Reference System Works for Tables, Equations, and Sections {#the-same-reference-system-works-for-tables-equations-and-sections}

[PDF page 67](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=67)

**What you type**

~~~latex
\section{Data}
\label{sec:data-ref}

\begin{equation}
  y_i = \alpha + \beta x_i + \varepsilon_i.
  \label{eq:demo-ref}
\end{equation}

\begin{table}[htbp]
  \centering
  \caption{Summary statistics}
  \label{tab:summary-ref}
  ...
\end{table}
~~~

**What appears in the PDF** · [page 67](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=67)

The section heading, numbered equation, and table are created and labeled. Later references can therefore print forms such as:

> Section 2  Equation (4)  Table 3

The exact numbers depend on their positions in the document.

Then write:

~~~latex
Section~\ref{sec:data-ref}
Equation~\eqref{eq:demo-ref}
Table~\ref{tab:summary-ref}
~~~

The pattern is always the same:

`create object`  ⟶  `label it`  ⟶  `reference the label`

## 85. A Label-Naming Habit That Scales to a Dissertation {#a-label-naming-habit-that-scales-to-a-dissertation}

[PDF page 67](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=67)

Use a short prefix that tells you what kind of object the label belongs to:

| **Prefix** | **Example** |
|---|---|
| Section | `sec:data` |
| Equation | `eq:baseline` |
| Figure | `fig:event-study` |
| Table | `tab:main-results` |
| Appendix | `app:proofs` |
| Proposition | `prop:existence` |
| Assumption | `assump:sampling` |
| Code listing | `lst:cleaning` |

This becomes especially valuable when your editor offers autocomplete after you type `\ref{`.

## 86. Common Reference Mistakes {#common-reference-mistakes}

[PDF page 68](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=68)

| **Problem** | **What to check** |
|---|---|
| Reference prints **??** | Compile again; then check that the label exists and is spelled identically. |
| Figure reference gives the wrong number | Put `\label` after `\caption`. |
| Two objects have the same reference number unexpectedly | Check for duplicated label names. Every label should be unique. |
| You typed Figure 3 manually and it became wrong | Replace hard-coded numbers with `\ref`. |
| `\ref` gives only “3”, not “Figure 3” | That is normal. Type `Figure\string~\ref{...}` or use `\autoref`/`\cref`. |
| Citation or cross-reference is stale | Usually two clean recompilations are enough. |

## 87. Fast Lookup: Code and References {#fast-lookup-code-and-references}

[PDF page 68](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=68)

| **I need to...** | **Use** |
|---|---|
| Show `\qquad` literally in a sentence | `\verb\|\qquad\|` or `\lstinline\|\qquad\|` |
| Show a filename in typewriter font | `\texttt{analysis.R}` |
| Show several lines exactly as typed | `verbatim` |
| Show a polished code block | `lstlisting` |
| Number and reference a code block | `caption=` + `label=` in `lstlisting` |
| Read code directly from a file | `\lstinputlisting{...}` |
| Insert an image | `\includegraphics` |
| Give a figure a reference name | `\label{fig:...}` after `\caption` |
| Refer to the figure number | `Figure\string~\ref{fig:...}` |
| Automatically print the object type | `\autoref` or `\cref` |
| Refer to a displayed equation | `\eqref{eq:...}` |
| Refer to a figure panel | `\subref{fig:panel-a}` |
| Reference several objects together | `\cref{fig:a,fig:b}` |

---

[← Part 6](part-06.md) · [All parts](index.md#handbook) · [Part 8 →](part-08.md)
