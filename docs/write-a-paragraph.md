---
title: Write a paragraph
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Getting Started](index.md#getting-started) / 2 of 7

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

A percent sign starts a comment. To print “5% of respondents” in a different example, write `5\% of respondents`. Compile again and check the words after the number.

Save your edited copy. You have a question and a sample description without claiming a result.

---

[Read an equation →](read-an-equation.md)

Previous · [See your first PDF](first-document.md)

[Go Deeper · Text and lists](go-deeper.md#structure) · [Troubleshooting](learn/troubleshooting.md)
