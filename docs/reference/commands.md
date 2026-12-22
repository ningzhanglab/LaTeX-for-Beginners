---
title: Commands A–Z
---

# Commands A–Z

Syntax, what each command needs and the usual mistake. `[...]` is optional, `{...}` is required. The [cheat sheet](../cheatsheet.md) is the printable short list.

## `align` {#align}

```latex
\begin{align} a &= b \\ &= c \end{align}
```

**Needs:** amsmath.

**Example**

```latex
\begin{align*}
  r &= 52/80 \\
    &= 0.65
\end{align*}
```

**Watch out.** Adding $ inside; forgetting \\ between rows. [Learn why](../learn/align-equations.md)

## `\appendix` {#appendix}

```latex
\appendix
```

**Needs:** none.

**Example**

```latex
\appendix
\section{Extra results}
```

**Watch out.** Giving it an argument. [Learn why](../learn/part-12.md)

## `\begin` and `\end` {#begin}

```latex
\begin{name} ... \end{name}
```

**Needs:** none; some environments need a package.

**Example**

```latex
\begin{itemize}
  \item One point.
\end{itemize}
```

**Watch out.** The two names must match, and environments close in reverse order. [Learn why](../first-document.md#read-a-complete-example)

## `\bibliography` {#bibliography}

```latex
\bibliographystyle{style} \bibliography{file}
```

**Needs:** BibTeX run.

**Example**

```latex
\bibliography{references}
```

**Watch out.** Writing .bib inside the braces. [Learn why](../learn/bibliography.md)

## `\caption` {#caption}

```latex
\caption[short]{text}
```

**Needs:** inside figure or table.

**Example**

```latex
\caption{Replies by group}
```

**Watch out.** Putting \label before it. [Learn why](../learn/cross-references.md)

## `\citet and \citep` {#cite}

```latex
\citet{key}   \citep[see][p. 3]{key}
```

**Needs:** natbib.

**Example**

```latex
\citet{example2020}
```

**Watch out.** A key that differs from the .bib file. [Learn why](../cite-a-paper.md)

## `\cref` {#cref}

```latex
\cref{key}
```

**Needs:** cleveref, loaded after hyperref.

**Example**

```latex
See \cref{fig:main}.
```

**Watch out.** Loading cleveref before hyperref. [Learn why](../learn/packages.md)

## `\documentclass` {#documentclass}

```latex
\documentclass[options]{class}
```

**Needs:** none.

**Example**

```latex
\documentclass[11pt]{article}
```

**Watch out.** Text before this line, other than comments and a few setup commands, causes an error. [Learn why](../learn/packages.md)

## `equation` {#equation}

```latex
\begin{equation} ... \end{equation}
```

**Needs:** none; amsmath for \eqref.

**Example**

```latex
\begin{equation}
  y = a + bx
\end{equation}
```

**Watch out.** An empty line inside. [Learn why](../read-an-equation.md)

## `\footnote` {#footnote}

```latex
\footnote{text}
```

**Needs:** none.

**Example**

```latex
Replies were voluntary.\footnote{No incentive.}
```

**Watch out.** A space before the command moves the mark away from the word. [Learn why](../learn/part-10.md)

## `\frac` {#frac}

```latex
\frac{top}{bottom}
```

**Needs:** math mode.

**Example**

```latex
$\frac{52}{80}$
```

**Watch out.** Using it in ordinary text. [Learn why](../read-an-equation.md)

## `\includegraphics` {#includegraphics}

```latex
\includegraphics[width=..., height=...]{path}
```

**Needs:** graphicx.

**Example**

```latex
\includegraphics[width=0.75\linewidth]{figures/graph.pdf}
```

**Watch out.** A path that does not start from the folder of main.tex. [Learn why](../insert-a-figure.md)

## `\input` {#input}

```latex
\input{path}
```

**Needs:** none.

**Example**

```latex
\input{sections/intro}
```

**Watch out.** A second \begin{document} in the included file. [Learn why](../learn/split-files.md)

## `\label` {#label}

```latex
\label{key}
```

**Needs:** after \caption or inside an equation.

**Example**

```latex
\label{tab:replies}
```

**Watch out.** The same key twice. [Learn why](../learn/cross-references.md)

## `\newcommand` {#newcommand}

```latex
\newcommand{\name}[n]{replacement}
```

**Needs:** preamble.

**Example**

```latex
\newcommand{\E}{\mathbb{E}}
```

**Watch out.** Reusing an existing name. \mathbb needs amssymb. [Learn why](../learn/macros.md)

## `\ref and \eqref` {#ref}

```latex
\ref{key}   \eqref{key}
```

**Needs:** amsmath for \eqref.

**Example**

```latex
Table~\ref{tab:replies}
```

**Watch out.** Typing the number by hand. [Learn why](../learn/cross-references.md)

## `\section` {#section}

```latex
\section[short title]{title}
```

**Needs:** none.

**Example**

```latex
\section{Data}
```

**Watch out.** Typing the number yourself. [Learn why](../write-a-paragraph.md)

## `tabular` {#tabular}

```latex
\begin{tabular}{columns} a & b \\ \end{tabular}
```

**Needs:** booktabs for \toprule.

**Example**

```latex
\begin{tabular}{lr}
  A & 26 \\
\end{tabular}
```

**Watch out.** One & too many: extra alignment tab. [Learn why](../read-a-table.md)

## `\textbf and \emph` {#textbf}

```latex
\textbf{text}   \emph{text}
```

**Needs:** none.

**Example**

```latex
\textbf{48} of \emph{all} students
```

**Watch out.** A missing closing brace. [Learn why](../write-a-paragraph.md)

## `\url and \href` {#url}

```latex
\url{address}   \href{address}{text}
```

**Needs:** hyperref (or url for \url).

**Example**

```latex
\url{https://www.latex-project.org/}
```

**Watch out.** Typing a long address as plain text. [Learn why](../learn/part-10.md)

## `\usepackage` {#usepackage}

```latex
\usepackage[options]{name}
```

**Needs:** preamble only.

**Example**

```latex
\usepackage[margin=1in]{geometry}
```

**Watch out.** Loading one package twice with different options: option clash. [Learn why](../learn/packages.md)
