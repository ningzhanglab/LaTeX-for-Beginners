---
title: Number and refer
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / Beginner 7 of 9

# Refer to a table or equation without typing its number

If you type “Table 1” by hand and later add a table above it, the sentence is wrong. Give the object a **label** and let LaTeX write the number.

## Read a complete example

```latex
--8<-- "examples/cross-references/main.tex"
```

![A page with equation 1 and Table 1, and sentences that refer to each by number](../assets/examples/cross-references.png){ .result }

| You write | You get |
|---|---|
| `\label{tab:replies}` after `\caption` | A name for this table. Nothing is printed. |
| `Table~\ref{tab:replies}` | Table 1 |
| `\eqref{eq:rate}` | (1), with parentheses. Needs `amsmath`. |
| `\ref{sec:data}` | The section number. |

The `~` keeps the word and the number on the same line.

## Change one thing

Copy the table, give the copy a new caption and label `tab:second`, and place it **above** the first one. Compile. The sentence now says Table 2, and you did not edit it.

## You see ?? instead of a number

```text
LaTeX Warning: Reference `fig:missing' on page 1 undefined on input line 3.
```

LaTeX needs one pass to collect labels and another to insert them, so compile again (`latexmk` does this for you). If `??` remains, compare the spelling inside `\label` and `\ref`. See [Undefined reference](troubleshooting.md#reference-undefined).

If the number is a section number when you expected a table number, the `\label` is before the `\caption`.

<fieldset class="quiz" markdown="0">
<legend>Quick check</legend>
<p>Where does <code>\label</code> go in a table?</p>
<label class="no"><input type="radio" name="quiz6"><span>Before <code>\caption</code></span><small>✗ No. It would pick up the section number.</small></label>
<label class="ok"><input type="radio" name="quiz6"><span>After <code>\caption</code></span><small>✓ Yes. The caption creates the table number.</small></label>
<label class="no"><input type="radio" name="quiz6"><span>Anywhere in the file</span><small>✗ No. It names whatever was numbered last.</small></label>
</fieldset>

---

[Cite a paper →](../cite-a-paper.md)

Previous · [Put a figure in your paper](../insert-a-figure.md)

[Go Deeper · References](../go-deeper.md#references) · [Troubleshooting](troubleshooting.md)
