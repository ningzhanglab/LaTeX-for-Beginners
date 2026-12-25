# 2.5 How do I tidy my references?

*Draft for review. Not published.*

**In short:** get each entry from Zotero, Google Scholar or the journal's page. Correct it once in your `.bib` file. To change the look of the whole list, change one word: the style.

## Ready to use

Four kinds of sources: two journal articles, a working paper and a data set. Download [more-references.bib](files/more-references.bib), or copy the entries you need:

```bibtex
@article{acemoglu2018modeling,
  author  = {Acemoglu, Daron and Restrepo, Pascual},
  title   = {Modeling Automation},
  journal = {AEA Papers and Proceedings},
  year    = {2018},
  volume  = {108},
  pages   = {48--53}
}

@techreport{goodmanbacon2018,
  author      = {Goodman-Bacon, Andrew},
  title       = {Difference-in-Differences with Variation
                 in Treatment Timing},
  institution = {National Bureau of Economic Research},
  type        = {Working Paper},
  number      = {25018},
  year        = {2018}
}

@misc{worldbank2026,
  author = {{World Bank}},
  title  = {World Development Indicators},
  year   = {2026},
  url    = {https://databank.worldbank.org/source/world-development-indicators},
  note   = {Data set, accessed December 24, 2026}
}
```

Your paper:

```latex
\documentclass{article}
\usepackage[round]{natbib}
\usepackage[hidelinks]{hyperref}
\begin{document}
Two articles by the same authors in the same year:
\citet{acemoglu2018modeling,acemoglu2018race}.
A working paper: \citet{goodmanbacon2018}.
A data set: \citet{worldbank2026}.

\bibliographystyle{plainnat}
\bibliography{more-references}
\end{document}
```

**You should see:**

![The text cites Acemoglu and Restrepo (2018a,b), Goodman-Bacon (2018) and World Bank (2026). A list with four references follows.](images/2.5.png)

LaTeX adds the letters **a** and **b** by itself.

**A web page** works like the data set: `@misc` with `author`, `title`, `year`, `url`, and the day you opened it in `note`.

## Where do entries come from?

| From | How |
| --- | --- |
| Zotero, a few items | Select them, right-click, **Export Items**, choose **BibTeX** |
| Zotero, a whole folder | Right-click the collection, **Export Collection**, choose **BibTeX** |
| Google Scholar | Below the result: **Cite**, then **BibTeX** |
| The journal's page | Look for *Export citation* or *Cite this article* |

**The journal's page is the best source.** Whatever you use, compare the entry with the first page of the paper.

| Check | Typical mistake |
| --- | --- |
| Authors | One is missing, or an institution became a person |
| Year | The year of the working paper instead of the article |
| Type | The paper has been published, but the entry is still a working paper |
| Title | Capital letters are lost, or everything is in capitals |
| Volume and pages | Missing |

**A reference from an AI tool may not exist,** even if the authors do. Search for the exact title. If you can't find the paper itself, don't cite it.

**Now you.** The World Bank is not a person:

<div data-econ-kit>
<div class="play" data-fill data-tool="LaTeX">
<div class="hd"><p class="kind">Fill in</p><b>Make the citation say World Bank (2026)</b></div>
<div class="bd"><form autocomplete="off" class="needjs"><div class="fill"><span>author = </span><label class="slot"><small>author</small><input type="text" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false"></label><span>,</span></div><div class="chips"></div>
<div class="btns"><button class="btn main">Check</button><button type="button" class="btn quiet">Give me a hint</button><button type="button" class="btn" hidden>Next question</button></div></form><div class="fb" aria-live="polite"></div><p class="nojs">Answer: <code>author = {{World Bank}},</code></p><script type="application/json">[{"task": "Make the citation say World Bank (2026)", "hint": "BibTeX splits a name into first and last name. What keeps two words together?", "blanks": [{"what": "the author, with braces", "answer": "{{World Bank}}", "chips": ["{World Bank}", "{{World Bank}}", "{\"World Bank\"}"], "wrong": {"{World Bank}": ["You would see “Bank (2026)”.", "BibTeX reads a person called World Bank: first name World, last name Bank. There is no error."], "{\"World Bank\"}": ["Quotes do not help here.", "BibTeX still splits the name, and one of the quotes appears in your text."]}}], "yes": "The inner braces keep the two words together.", "prints": "World Bank (2026)"}]</script></div>
</div>
</div>

## Change the style

Change the word in `\bibliographystyle{ }`, then compile again:

| Style | What the list looks like |
| --- | --- |
| `plainnat` | Full first names, sorted by author. The year is at the end |
| `abbrvnat` | The same, with initials: N. G. Mankiw |
| `unsrtnat` | In the order in which you cite |
| `apalike` | Initials, with the year right after the names |

**A journal has its own style?** It gives you a file that ends in `.bst`. Put it in your folder and write its name without the ending.

## Why it works

> **Rule 7. Name it first, then use the name.**

The `.bib` file holds the facts, and the style decides how they look. So you never format a reference by hand. If one looks wrong, correct the entry, not the list.

## Common problems

### LaTeX shows an error

| Message | What happened | Fix |
| --- | --- | --- |
| `Misplaced alignment tab character &.` | `&` in a journal's name or a title | `\&` in the `.bib` file |
| `Missing $ inserted.` at a web address | `_` in the address | Put the address in `url = {...}`, and load `hyperref` |

After you correct the `.bib` file, **compile the whole paper again**. The old error may appear once more, because LaTeX first reads the old list.

### No error, but the list is wrong

| What you see | What happened | Fix |
| --- | --- | --- |
| "gdp" and "africa" in a title | The style makes titles small | `{GDP}`, `{Africa}` |
| "Bank (2020)" instead of "World Bank (2020)" | LaTeX read a first name and a last name | `author = {{World Bank}}` |
| Smith (2020b) and Smith (2020a), but it is one person | The name is written in two ways | Write it the same way in both entries |
| The same paper twice in the list | Two entries with different short names | Keep one, and use its name everywhere |
| Your correction does not appear | There are two entries with the same short name. LaTeX uses the first | Delete one. The log of BibTeX says `Repeated entry` |
| The end of a title is missing | It contains `%` | `\%` |
| "Smith" without a year | The entry has no `year` | Add it. Not published yet? `year = {forthcoming}` |

## Practice (optional)

**1. Read.** What will the title look like with `plainnat`?

```bibtex
title = {Health and Income in South Africa}
```

<details>
<summary>Solution 1</summary>

*Health and income in south africa.* Write `{South Africa}` in braces to keep the capital letters.

</details>

**2. Fix.** This entry has three mistakes. It is made up, so don't cite it.

```bibtex
@article{who2020,
  author  = {World Health Organization},
  title   = {Smoking among 15% of Adults},
  journal = {Health & Society},
  year    = {2020}
}
```

<details>
<summary>Solution 2</summary>

- `author = {{World Health Organization}}`
- `15\%`
- `Health \& Society`

</details>

**3. Write.** Make an entry for a data set that you use. Include the day you downloaded it.

<details>
<summary>What to check</summary>

Could a reader find exactly the same data with your entry?

</details>

## Related pages

- The basics: [1.13 How do I cite a paper?](lesson-1.13-cite-a-paper.md)
- Something looks wrong: [Look it up](lookup-something-went-wrong.md)
- One list for a whole thesis: [3.7 How do I organize a thesis?](lesson-3.7-organize-a-thesis.md)
