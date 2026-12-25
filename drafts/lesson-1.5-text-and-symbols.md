# 1.5 How do I write text and special symbols?

*Draft for review. Not published.*

**In short:** type as usual, and leave an empty line between paragraphs. Put a backslash before `%`, `$`, `&`, `_` and `#`.

## Ready to use

```latex
\documentclass{article}
\usepackage[hidelinks]{hyperref}
\begin{document}
Between 1952 and 2007, income grew by 75\%, or \$500 per person.
The variable is called \texttt{log\_wage}. Spending on R\&D is
\emph{not} included.

José said ``I stopped looking for work.''\footnote{Interview 12.}
The data are at \url{https://example.com/my_data}.
\end{document}
```

**You should see** (the people and numbers are made up):

![Two paragraphs with a percent sign, a dollar sign, the variable name log_wage, R&D, an accented name, curly quotation marks, a footnote and a web address.](images/1.5.png)

## Look up what you need

| You want | Write |
| --- | --- |
| A new paragraph | An empty line |
| **Bold** | `\textbf{bold}` |
| *Emphasis* | `\emph{emphasis}` |
| 75%, $500, R&D, #1 | `75\%`, `\$500`, `R\&D`, `\#1` |
| A variable name: log_wage | `\texttt{log\_wage}` |
| "Quotation marks" | ` ``quoted'' `: two backticks, then two apostrophes |
| A range: 1952–2007 | `1952--2007` |
| A footnote | `text.\footnote{The note.}` |
| A web address | `\url{https://...}`, with `\usepackage[hidelinks]{hyperref}` |
| José, Müller, Çelik | Type them as they are |
| A name that must not be split from its title: Mr. Li | `Mr.~Li` |
| A note only you can see | `% check this number` |

## Why it works

Some keys have a job in LaTeX. `%` starts a private note, `&` separates cells, `_` lowers a letter, `$` switches math on. A backslash in front says: just print it.

> **Rule 4. A few symbols have a special job.** To print them, put a backslash in front.

**Guess first.** You type `Income grew by 75% in most countries.` What is on the page?

<div data-econ-kit>
<fieldset class="quiz"><legend>What is on the page?</legend>
<div><label><input type="radio" name="percent"> Income grew by 75% in most countries.</label><p><b>Not quite.</b> That needs <code>75\%</code>.</p></div>
<div><label><input type="radio" name="percent"> Income grew by 75</label><p class="ok"><b>Yes.</b> After <code>%</code>, LaTeX skips the rest of the line. It thinks this is your private note.</p></div>
<div><label><input type="radio" name="percent"> An error message</label><p><b>Not quite.</b> Private notes are allowed, so LaTeX sees nothing wrong. That makes this mistake easy to miss.</p></div></fieldset>
</div>

**Now you.** Type the answer, or choose one:

<div data-econ-kit>
<div class="play" data-fill data-tool="LaTeX">
<div class="hd"><p class="kind">Fill in</p><b>Print: Sales rose by 5% after more R&D.</b></div>
<div class="bd"><form autocomplete="off" class="needjs"><div class="fill"><span>Sales rose by 5</span><label class="slot s"><small>sign</small><input type="text" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false"></label><span> after more R</span><label class="slot s"><small>sign</small><input type="text" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false"></label><span>D.</span></div><div class="chips"></div>
<div class="btns"><button class="btn main">Check</button><button type="button" class="btn quiet">Give me a hint</button><button type="button" class="btn" hidden>Next question</button></div></form><div class="fb" aria-live="polite"></div><p class="nojs">Answer: <code>Sales rose by 5\% after more R\&amp;D.</code></p><script type="application/json">[{"task": "Print: Sales rose by 5% after more R&D.", "hint": "Both signs have a special job in LaTeX. What goes in front of them?", "blanks": [{"what": "a sign", "answer": "\\%", "chips": ["%", "\\%", "/%"], "wrong": {"%": ["The rest of the line disappears.", "`%` alone starts a private note. You see only “Sales rose by 5”, and there is no error."], "/%": ["This is the wrong slash.", "Commands start with a backslash. Here, the page shows “5/”, and the rest is a private note."]}}, {"what": "a sign", "answer": "\\&", "chips": ["&", "\\&", "and"], "wrong": {"&": ["LaTeX expects a table here.", "`&` alone moves to the next cell.", "! Misplaced alignment tab character &."], "and": ["That prints “RandD”.", "You want the sign itself."]}}], "yes": "The backslash says: just print it.", "prints": "Sales rose by 5% after more R&D."}]</script></div>
</div>
</div>

## Spaces and line breaks

LaTeX decides where lines end. What you type only separates words and paragraphs:

| You type | LaTeX sees |
| --- | --- |
| Five spaces | One space |
| One line break | One space |
| One empty line | A new paragraph |
| Three empty lines | A new paragraph, with no extra space |

So don't use `\\` to start a paragraph. It breaks the line, but the next line does not start as a real paragraph.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Missing $ inserted.` | `_` in ordinary text, often in a variable name or a web address | `log\_wage`, or `\url{...}` |
| `Misplaced alignment tab character &.` | `R&D` | `R\&D` |
| ``You can't use `macro parameter character #' in horizontal mode.`` | `#1` | `\#1` |
| `There's no line here to end.` | `\\` stands at the start of a paragraph | Delete it |
| `Unicode character 收 (U+6536)` | Chinese text needs other settings | [Write in Chinese](lookup-chinese.md) |

### No error, but the page is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| Half of a sentence is missing | `%` without a backslash | `\%` |
| Words run together in italics | Two `$` signs switched math on | `\$` |
| Both quotation marks look like closing marks | You typed `"` | ` ``...'' ` |
| `¡` or `¿` instead of `<` or `>` | These signs belong in math | `$<$`, `$>$` |

## Practice (optional)

**1. Read.** How many paragraphs does this make?

```text
We study wages.
We use survey data.

The survey covers 480 people.   % ask about weights
```

<details>
<summary>Solution 1</summary>

Two. The first two lines form one paragraph, because one line break is only a space. The note after `%` is not printed.

</details>

**2. Fix.** Correct this file so that the whole text appears.

```latex
\documentclass{article}
\begin{document}
About 60% of firms report R&D.
The variable is firm_size.
\end{document}
```

<details>
<summary>Solution 2</summary>

```latex
\documentclass{article}
\begin{document}
About 60\% of firms report R\&D.
The variable is \texttt{firm\_size}.
\end{document}
```

Notice that LaTeX never complained about `60%`. It also hid the mistake in `R&D`, because that came after the `%`.

</details>

**3. Write.** Write this sentence: *Wages rose by 3%–5%, or about $40 a week.*

<details>
<summary>Solution 3</summary>

```latex
Wages rose by 3\%--5\%, or about \$40 a week.
```

</details>

## Related pages

- Titles, sections and spacing: [1.6 How do I write titles, sections and a table of contents?](lesson-1.6-titles-and-sections.md)
- `<`, `>` and other math signs: [1.8 How do I write a formula?](lesson-1.8-write-a-formula.md)
