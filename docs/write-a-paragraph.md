---
title: Write a paragraph
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Learn](learn/index.md) / Beginner 2 of 9

# Write a paragraph

Your reader needs to know what the paper asks. Here is how the first paragraph might look.

> **1 Introduction**
>
> Do countries with higher GDP per person tend to have longer life expectancy?
>
> We compare countries in 2007.

## Find the words on the page

In the [Minimal template](templates.md#minimal), replace the introduction up to the next section with these lines.

~~~latex
\section{Introduction}
Do countries with higher GDP per person tend to have longer life expectancy?

We compare countries in 2007.
~~~

The word in braces becomes the heading. LaTeX supplies the number. The blank line starts a new paragraph. A single line break in the editor normally just adds a space.

**Try it yourself.** Change Introduction to Research question and compile. Look for **1 Research question** above the same two paragraphs. Keep the section number out of the source.

## Part of a sentence disappeared?

A percent sign starts a comment. Type the response sentence without the backslash and add a second sentence:

```latex
--8<-- "examples/percent-trap/main.tex"
```

The file compiles without an error. **Before you open the box, predict what the page says.**

??? question "Show the compiled page"

    ![The page reads: We invited 80 students. Of these, 48 replied (60Two follow-up emails were sent.](assets/examples/percent-trap.png){ .result }

Everything after `%` on that line was ignored. Write `60\%`. **Compiling successfully does not mean the page says what you meant.**

Other characters need the same care:

| To print | Type |
|---|---|
| `%` | `\%` |
| `&` | `\&` |
| `_` | `\_` |
| `#` | `\#` |
| `$` | `\$` |

Save your edited copy. You have a question and a sample description without claiming a result.

<fieldset class="quiz" markdown="0">
<legend>Quick check</legend>
<p>Which source starts a new paragraph?</p>
<label class="no"><input type="radio" name="quiz1"><span>A single line break</span><small>✗ No. LaTeX treats it as a space.</small></label>
<label class="ok"><input type="radio" name="quiz1"><span>An empty line</span><small>✓ Yes. A blank line ends the paragraph.</small></label>
<label class="no"><input type="radio" name="quiz1"><span>Several spaces</span><small>✗ No. Extra spaces collapse into one.</small></label>
</fieldset>

---

[Fix your first error →](learn/first-error.md)

Previous · [See your first PDF](first-document.md)

[Go Deeper · Text and lists](go-deeper.md#structure) · [Troubleshooting](learn/troubleshooting.md)
