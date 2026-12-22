---
title: "Part 14. Complete Beginner Templates"
---

[Learn](index.md) / Handbook

# Part 14. Complete Beginner Templates

*Problem set, research paper and a multi-file skeleton requiring separate section files.*

This page follows Part 14 of the [Beginner Handbook (PDF)](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=102). Source code is shown here; the PDF shows what it compiles to.

## 163. Minimal Problem-Set Template {#minimal-problem-set-template}

[PDF page 102](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=102)

~~~latex
\documentclass[11pt]{article}

\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb}

\title{ECON 000: Problem Set 1}
\author{Your Name}
\date{\today}

\begin{document}
\maketitle

\section*{Question 1}

Write the explanation in prose first. Short notation can stay inline,
such as $\beta$ or $x_i$.

For an important displayed expression:
\[
y_i = \alpha + \beta x_i + \varepsilon_i.
\]

For multiple steps:
\begin{align*}
A &= B+C,\\
  &= D+E.
\end{align*}

\section*{Question 2}

Continue here.

\end{document}
~~~

## 164. Minimal Research Paper Template {#minimal-research-paper-template}

[PDF page 103](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=103)

Add the two bibliography lines at the end only when your project has a citation and a matching `references.bib` file.

~~~latex
\documentclass[11pt]{article}

\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{subcaption}
\usepackage{pdflscape}
\usepackage{booktabs,threeparttable}
\usepackage[round,authoryear]{natbib}
\usepackage[hidelinks]{hyperref}

\title{Paper Title}
\author{Your Name\\Department of Economics, Your University}
\date{\today}

\begin{document}
\maketitle

\begin{abstract}
One paragraph: question, approach, main finding, contribution.
\end{abstract}

\section{Introduction}
\label{sec:intro}

State the question, why it matters, what you do, what you find,
and how the paper contributes.

\section{Background}

\section{Data}
\label{sec:data}

\section{Research Design}

\begin{equation}
y_i = \alpha + \beta x_i + \varepsilon_i.
\label{eq:baseline}
\end{equation}

Define every object in Equation~\eqref{eq:baseline} in the text.

\section{Results}

Table~\ref{tab:main} reports the main result.

\begin{table}[htbp]
\centering
\caption{Main Results}
\label{tab:main}
\begin{threeparttable}
\begin{tabular}{lcc}
\toprule
& (1) & (2) \\
\midrule
Variable of interest & 0.125 & 0.110 \\
                     & (0.041) & (0.045) \\
\midrule
Observations & 1,000 & 1,000 \\
\bottomrule
\end{tabular}
\begin{tablenotes}
\footnotesize
\item \textit{Notes:} Explain the sample, standard errors,
and any notation needed to understand the table.
\end{tablenotes}
\end{threeparttable}
\end{table}

\section{Conclusion}

\clearpage
\appendix
\section{Additional Results}

% \bibliographystyle{plainnat}
% \bibliography{references}

\end{document}
~~~

## 165. Multi-File Paper Template {#multi-file-paper-template}

[PDF page 105](../../01_LaTeX_Handbooks/LaTeX_Beginner_Handbook.pdf#page=105)

This is a project outline. Create a `sections` folder and a separate `.tex` file for each input below. Only the introduction is shown here. Supply `references.bib` with your cited entries, or omit both bibliography lines until you have a citation. For a working one-file paper with supporting files, use the Research Paper ZIP.

**main.tex**

~~~latex
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{graphicx,booktabs}
\usepackage[round,authoryear]{natbib}
\usepackage[hidelinks]{hyperref}

\title{Paper Title}
\author{Your Name}
\date{}

\begin{document}
\maketitle

\input{sections/abstract}
\input{sections/introduction}
\input{sections/data}
\input{sections/design}
\input{sections/results}
\input{sections/conclusion}

\clearpage
\bibliographystyle{plainnat}
\bibliography{references}
\end{document}
~~~

**sections/introduction.tex**

~~~latex
\section{Introduction}
\label{sec:intro}

Write the introduction here.
~~~

---

[← Part 13](part-13.md) · [All parts](index.md#handbook) · [Part 15 →](part-15.md)
