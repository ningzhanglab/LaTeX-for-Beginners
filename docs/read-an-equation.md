---
title: Read an equation
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Learn](learn/index.md) / Beginner 4 of 9

# Read an equation

Suppose you want to explain a simple regression in a seminar paper. In the [Minimal PDF](../03_LaTeX_Templates/LaTeX_Template_01_Minimal.pdf), find **A Simple Equation**. The displayed equation reads

> yᵢ = α + βxᵢ + εᵢ.　(1)

~~~latex
\begin{equation}
    y_i = \alpha + \beta x_i + \varepsilon_i.
\end{equation}
~~~

The first and last lines keep the equation together and supply its number. The underscore puts the observation index below the letter. The commands beginning with a backslash produce Greek letters.

Imagine one observation per country. The outcome is life expectancy. The predictor could be log GDP per person. The slope describes how the fitted value changes with that predictor. This example supplies no estimate or causal evidence.

## Try it yourself

Replace `x_i` with `z_i` in the displayed equation only. After compiling, look for **βzᵢ** in equation (1). Explain the new symbol in the surrounding paragraph.

If the editor reports *Missing $ inserted*, check for a subscript in ordinary prose. In a sentence, write `$z_i$`. Inside the equation environment the math setting is already active.

You can stop once you can match each symbol to its source. To line up several steps of a derivation, continue with [Align equations](learn/align-equations.md).

---

[Read a research table →](read-a-table.md)

Previous · [Fix your first error](learn/first-error.md)

[Go Deeper · Math and alignment](go-deeper.md#math) · [Troubleshooting](learn/troubleshooting.md)
