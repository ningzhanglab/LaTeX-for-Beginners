# Check what AI writes

*Draft for review. Not published.*

**In short:** AI tools write LaTeX quickly, and most of it compiles. That proves little. Check the **numbers**, the **references** and the **words** yourself.

## Ask well

Copy this and fill it in:

```text
I am writing a paper in LaTeX. My document class is article.
I already use these packages: booktabs, threeparttable, graphicx.

Please make a table from the results below.
- Use \toprule, \midrule and \bottomrule.
- Do not add a new package. If you need one, ask me first.
- Do not change, round or add any number.
- Give me only the table, not a whole document.
- Tell me about anything that is unclear.

Results:
[paste your output]
```

**With an error,** give three things: the first message, the lines around it, and what you expected to see.

**Don't paste** names or answers of people you interviewed, confidential data, somebody else's unpublished paper, or a paper that you are reviewing. Your university or journal may have its own rules. Read them first.

## Five checks

- [ ] **Numbers.** Compare each one with your output: signs, decimals, stars, number of observations.
- [ ] **References.** Search for the exact title. No paper found? Then don't cite it.
- [ ] **Words.** "Effect" and "causes" may have replaced "goes together with". Look at titles and notes, too.
- [ ] **Commands.** You can say what each line does. If not, [look it up](lookup-what-does-this-mean.md), or leave it out.
- [ ] **Changes.** Did it change only what you asked for? Compare the old and the new version.

For small tables, compare number by number. For large ones, let [your software write the table](lesson-2.4-tables-from-software.md), and use AI only for the layout.

## Try it: find the mistakes

You have these results:

```text
                  (1)       (2)
Log GDP           8.41      9.77
                 (0.36)    (0.73)
Observations      1,704     1,704
```

You ask for a table. The AI writes:

```latex
\documentclass{article}
\begin{document}
\begin{table}[H]
  \centering
  \caption{The effect of income on life expectancy}
  \begin{tabular}{lcc}
    \hline
     & (1) & (2) \\
    \hline
    Log GDP & 8.41*** & 9.77*** \\
     & (0.36) & (0.37) \\
    Observations & 1,704 & 1,740 \\
    \hline
  \end{tabular}
\end{table}
\end{document}
```

How many problems can you find? Only one of them gives an error.

<details>
<summary>Solution</summary>

1. `[H]` needs the package `float`: ``Unknown float option `H'.`` Use `[htbp]`.
2. The second standard error is 0.73, **not 0.37**.
3. The second number of observations is 1,704, **not 1,740**.
4. The title says "effect". The data show only a link.
5. The stars were not in your output, and no note explains them.
6. There is no `\label`, so you can't refer to the table.

The worst mistakes, 2 and 3, are the ones that LaTeX will never tell you about.

</details>

## Typical traces

| What you see | What happened | Fix |
| --- | --- | --- |
| `**important**` in the PDF | That is Markdown, not LaTeX | `\textbf{important}` |
| ``You can't use `macro parameter character #' in vertical mode.`` | A Markdown heading: `## Results` | `\section{Results}` |
| Strange quotation marks and the word "latex" in the PDF | The line ` ```latex ` was copied, too | Delete the lines with ` ``` ` |
| `Two \documentclass or \documentstyle commands.` | You pasted a whole document into yours | Copy only the part you need |
| ``File `....sty' not found.`` | You don't have the package, **or it does not exist** | Search for it on [CTAN](https://ctan.org/). Not there? It was made up |
| `Undefined control sequence.` | A package is missing, or the command was made up | Ask which package it is from, then check |
| `% ... rest of the table here ...` | The AI left something out. **There is no error** | Ask for the complete code. Compare the number of rows |
| `\hline`, `eqnarray`, `$$ ... $$` | Old ways. They work, but look worse | `\midrule`, `align`, `\[ ... \]` |
| `\parencite`, `\textcite` | These belong to `biblatex`, not to `natbib` | `\citep`, `\citet` |

## It goes round in circles

The third answer is as wrong as the first? Stop asking.

1. Go back to your last version that worked.
2. Cut the file down to the smallest one that still has the problem: [1.14](lesson-1.14-find-the-answer.md).
3. Often you see the mistake now. If not, start a new conversation with this small file only.

## What AI is good for

| Good | Risky |
| --- | --- |
| Explaining an error or a line of code | Finding references |
| Turning a sketch into a formula or a drawing | Copying many numbers |
| Changing the layout of a table | "Improving" your results section |
| Finding a missing brace | Rewriting a whole file at once |

## Related pages

- [1.4 How do I find the cause of an error?](lesson-1.4-find-an-error.md)
- [1.14 How do I find the answer myself?](lesson-1.14-find-the-answer.md)
- [2.5 How do I tidy my references?](lesson-2.5-manage-references.md)
