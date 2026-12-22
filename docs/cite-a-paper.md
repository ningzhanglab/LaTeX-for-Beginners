---
title: Cite a paper
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Learn](learn/index.md) / Beginner 8 of 9

# Cite a paper

In the [Paper PDF](../03_LaTeX_Templates/LaTeX_Template_03_Paper.pdf), the Introduction shows two ways to cite the same fictional paper.

> Example (2020)
>
> (Example, 2020)

## Follow one reference

Open [the complete project](https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/paper.zip). In main.tex, find

~~~latex
Using a fictional reference, a citation can look like \citet{example2020} or \citep{example2020}.
~~~

The first command puts the author in the sentence. The second puts the entire citation in parentheses. Both use the same key, `example2020`. Find it just after `@article{` in references.bib. This is a teaching placeholder. Never use it as evidence.

## Try it yourself

Replace the sentence with `See \citet{example2020} for an illustration.` Rebuild. You should see **See Example (2020) for an illustration.** Find the matching entry in References.

For a real paper, check the authors, title, publication and year against the original. Add a new entry with its own key before changing the citation.

**Still seeing a question mark?** The log then says:

```text
LaTeX Warning: Citation `smith2099' on page 1 undefined on input line 3.
```
 Match the key exactly and check that references.bib is beside main.tex. Use a full build with BibTeX. A local option from the unzipped folder is `latexmk -pdf main.tex`. [See the manual sequence](learn/troubleshooting.md#bibliography).

Save both files with the project. For styles, DOIs and checking a source, see [Manage a bibliography](learn/bibliography.md). The PDF is a reading copy.

<fieldset class="quiz" markdown="0">
<legend>Quick check</legend>
<p>Which gives <em>(Example, 2020)</em>, all in parentheses?</p>
<label class="no"><input type="radio" name="quiz7"><span><code>\citet{example2020}</code></span><small>✗ No. That gives Example (2020), for use inside a sentence.</small></label>
<label class="ok"><input type="radio" name="quiz7"><span><code>\citep{example2020}</code></span><small>✓ Yes. The p stands for parenthetical.</small></label>
<label class="no"><input type="radio" name="quiz7"><span><code>\ref{example2020}</code></span><small>✗ No. \ref points to labels, not to bibliography entries.</small></label>
</fieldset>

---

[Review and share your work →](review-your-paper.md)

Previous · [Number and refer](learn/cross-references.md)

[Go Deeper · BibTeX and citations](go-deeper.md#citations) · [Troubleshooting](learn/troubleshooting.md)
