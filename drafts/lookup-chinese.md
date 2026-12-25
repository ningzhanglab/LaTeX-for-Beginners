# Write in Chinese

*Draft for review. Not published. Tested with TeX Live 2026.*

**In short:** use the class `ctexart` and compile with **XeLaTeX**, not pdfLaTeX. Everything else stays the same.

## A paper in Chinese

```latex
\documentclass[12pt, a4paper]{ctexart}
\usepackage[margin=2.5cm]{geometry}
\usepackage{amsmath}
\usepackage{booktabs}
\usepackage{caption}

\title{收入更高的国家，人是否更长寿？}
\author{你的名字}
\date{2026年12月}

\begin{document}
\maketitle

\begin{abstract}
本文使用142个国家的数据，比较收入与预期寿命。
\end{abstract}

\section{引言}
收入更高的国家，预期寿命往往更长。
表~\ref{tab:main}列出了主要结果。

\begin{table}[htbp]
  \centering
  \caption{收入与预期寿命}
  \label{tab:main}
  \begin{tabular}{lc}
    \toprule
     & 预期寿命（年） \\
    \midrule
    人均收入的对数 & 8.41 \\
    \bottomrule
  \end{tabular}
\end{table}

回归方程为
\[
  y_{it} = \beta x_{it} + \mu_i + \lambda_t + \varepsilon_{it}.
\]

\end{document}
```

**You should see:**

![A page in Chinese with a title, an abstract, a section, a table and a formula. The words for abstract and table are in Chinese.](images/chinese.png)

`ctexart` changes "Abstract" to 摘要, "Table" to 表 and "References" to 参考文献. It also sets the indent of two characters. For slides, use `ctexbeamer`, for a thesis `ctexbook`.

## Switch to XeLaTeX

| Where | How |
| --- | --- |
| Overleaf | Open the project's **Settings**, find **Compiler** and choose **XeLaTeX** |
| VS Code | Put this in the first line of the file: `% !TEX program = xelatex` |
| VS Code, with a reference list | Select the **TeX** icon at the side, then the recipe **latexmk (xelatex)** |
| Terminal | `latexmk -xelatex main.tex` |

On your own computer, `ctex` may be missing. Install it with `tlmgr install ctex xecjk fandol`.

## A few Chinese words in an English paper

**A name, an interview question, a source.** Keep your class, compile with XeLaTeX and add one line:

```latex
\documentclass{article}
\usepackage[scheme=plain]{ctex}

\begin{document}
We asked: \emph{你对生活满意吗？} (Are you satisfied with your life?)
\end{document}
```

`scheme=plain` keeps the English look: "Table 1" stays "Table 1".

**You must use pdfLaTeX,** because the journal wants it? For a few characters, this works:

```latex
\documentclass{article}
\usepackage{CJKutf8}

\begin{document}
Li Ming (\begin{CJK}{UTF8}{gbsn}李明\end{CJK}) reads the paper.
\end{document}
```

## Chinese punctuation breaks code

In the text, use Chinese punctuation as usual. **In the code, switch your keyboard to English.** The two look almost the same:

| In the code | Right | Wrong | What happens |
| --- | --- | --- | --- |
| Braces | `{ }` | `｛ ｝` | The command takes only one character. The rest is printed as it is |
| Dollar signs | `$x$` | `＄x＄` | No formula. The signs are printed |
| Comma in square brackets | `[a, b]` | `[a，b]` | An error such as `Missing \begin{document}.` |
| Comma in a formula | `$x, y$` | `$x，y$` | The comma disappears. There is no error |
| Percent sign for notes | `%` | `％` | Your note is printed |

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Unicode character 我 (U+6211) not set up for use with LaTeX.` | You compile with pdfLaTeX, and there is no Chinese package | `ctexart` and XeLaTeX |
| ``CTeX fontset `mac' is unavailable in current mode.`` | You have `ctexart`, but compile with pdfLaTeX | Switch to XeLaTeX |
| `The xeCJK package requires XeTeX to function.` | The same | Switch to XeLaTeX |
| ``File `ctexart.cls' not found.`` | The package is missing | `tlmgr install ctex` |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| All Chinese characters are missing or boxes | XeLaTeX runs, but no Chinese font is loaded | `ctexart`, or `\usepackage[scheme=plain]{ctex}` |
| One rare character is missing, often in a name | The font does not have it. The log says `Missing character` | Choose another font, see below |
| It looks different on another computer | Each system has its own fonts | Choose the font yourself, see below |
| "李明 and 王芳" in the reference list | The English style writes "and" | Use a style for Chinese references. Ask your university or journal which one |

## Choose the font

By default, `ctex` takes the fonts of your computer. For the same look everywhere, use the free Fandol fonts:

```latex
\documentclass[fontset=fandol]{ctexart}
```

But Fandol has fewer characters: 喆 and 镕 are missing, for example. For such a name, name a font that is on your computer:

```latex
\setCJKmainfont{Songti SC}
```

This is a font on the Mac. On Windows, the name may be `SimSun`.

## Related pages

- [2.1 What are all those lines at the top?](lesson-2.1-read-a-preamble.md)
- [Installation problems](lookup-installation.md)
- More: [the ctex package](https://ctan.org/pkg/ctex) · [Overleaf's page on Chinese](https://www.overleaf.com/learn/latex/Chinese)
