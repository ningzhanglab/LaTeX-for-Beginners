# 1.13 How do I cite a paper?

*Draft for review. Not published.*

**In short:** keep your sources in a `.bib` file. Give each one a short name. Use that name with `\citet` or `\citep`, and LaTeX writes the reference list.

## Ready to use

You need two files in the same folder.

**File 1: `references.bib`** ([download](files/references.bib))

```bibtex
@article{mrw1992,
  author  = {Mankiw, N. Gregory and Romer, David and Weil, David N.},
  title   = {A Contribution to the Empirics of Economic Growth},
  journal = {Quarterly Journal of Economics},
  year    = {1992},
  volume  = {107},
  number  = {2},
  pages   = {407--437}
}

@book{angrist2009,
  author    = {Angrist, Joshua D. and Pischke, J{\"o}rn-Steffen},
  title     = {Mostly Harmless Econometrics},
  publisher = {Princeton University Press},
  year      = {2009}
}
```

**File 2: your paper**

```latex
\documentclass{article}
\usepackage[round]{natbib}
\begin{document}
\citet{mrw1992} study income differences between countries.
Many papers use regression to compare groups \citep{angrist2009}.

\bibliographystyle{plainnat}
\bibliography{references}
\end{document}
```

**You should see:**

![Mankiw et al. (1992) study income differences. A reference list with two entries follows.](images/1.13.png)

## Look up what you need

### In the text

| You want | Write |
| --- | --- |
| Mankiw et al. (1992) | `\citet{mrw1992}` |
| (Mankiw et al., 1992) | `\citep{mrw1992}` |
| (Mankiw et al., 1992, p. 410) | `\citep[p.~410]{mrw1992}` |
| (see Mankiw et al., 1992) | `\citep[see][]{mrw1992}` |
| Two sources at once | `\citep{mrw1992,angrist2009}` |

**T**ext: `\citet`, when the author is part of your sentence. **P**arentheses: `\citep`, when it is not.

### In the .bib file

| Source | Start with | Needs |
| --- | --- | --- |
| Journal article | `@article` | author, title, journal, year, volume, pages |
| Book | `@book` | author, title, publisher, year |
| Working paper | `@techreport` | author, title, institution, year |

- **Separate authors with `and`**, never with commas: `Smith, Ann and Li, Bo`.
- **An organization gets double braces**, so that it is not read as a person: `author = {{World Bank}}`.
- **Capital letters inside a title** may be made small. Protect them with braces: `{GDP}`, `{Africa}`.
- **You choose the short name.** Author and year work well: `mrw1992`.

Google Scholar and Zotero can write these entries for you. **Check every entry against the paper itself**: names, year, journal and pages. Be extra careful with a reference that came from an AI tool. It may not exist.

## Why it works

This is Rule 7 again: name it first, then use the name. Several programs work together:

1. **LaTeX** notes which names you cite.
2. **BibTeX** looks them up in the `.bib` file and builds the list.
3. **LaTeX** runs twice more and puts everything in place.

<div data-econ-kit>
<div class="play" data-watch>
<div class="hd"><p class="kind">Watch</p><b>Why does LaTeX run three times?</b></div>
<div class="bd"><div class="duo wide"><div class="codeb"><button type="button">LaTeX, first run</button><button type="button">BibTeX</button><button type="button">LaTeX, second run</button><button type="button">LaTeX, third run</button></div>
<ol class="stack"><li data-line="0"><p>LaTeX meets <code>\citet{mrw1992}</code> and writes the name down. It does not know the source yet.</p><div class="vars"><div class="hot"><small>citation</small><b>?</b></div><div><small>list</small><b>–</b></div></div></li>
<li data-line="1"><p>BibTeX finds <code>mrw1992</code> in the <code>.bib</code> file and writes the list into a file of its own. The PDF has not changed.</p><div class="vars"><div><small>citation</small><b>?</b></div><div class="hot"><small>list</small><b>ready</b></div></div></li>
<li data-line="2"><p>LaTeX prints the list and notes the authors and years. The text above was already finished.</p><div class="vars"><div><small>citation</small><b>?</b></div><div class="hot"><small>list</small><b>printed</b></div></div></li>
<li data-line="3"><p>Now everything is known.</p><div class="vars"><div class="hot"><small>citation</small><b>found</b></div><div><small>list</small><b>printed</b></div></div><span class="out">Mankiw et al. (1992)</span></li></ol></div>
<p class="sr" aria-live="polite"></p><div class="btns needjs"><button type="button" class="btn">Back</button><button type="button" class="btn main">Next step</button><div class="dots" aria-hidden="true"></div></div></div>
</div>
</div>

Most editors do this for you. A `?` that stays after a complete run means that the name is wrong. Only sources that you cite appear in the list.

## Common problems

Most of these give a warning, not an error. Look at the page.

| What you see | What happened | Fix |
| --- | --- | --- |
| `?` instead of the author | The name in `\citet` is not in the `.bib` file | Copy the name from the entry |
| `?` everywhere, and an empty list | LaTeX cannot find the `.bib` file, or BibTeX has not run | Check the file name in `\bibliography{ }`, then build the whole paper again |
| `?` everywhere, and no list | `\bibliographystyle` is missing or misspelled | Add `\bibliographystyle{plainnat}` |
| A source is missing from the list | You have not cited it | Cite it. If you don't cite it, it does not belong there |
| The title or journal is missing | A comma is missing in the entry | Put a comma after every line of the entry |
| Strange author names | Authors are separated by commas | Use `and` |

`Undefined control sequence.` at `\citet` means that the package `natbib` is missing.

## Practice (optional)

**1. Read.** Which command gives "as shown before (Angrist and Pischke, 2009)"?

<details>
<summary>Solution 1</summary>

`as shown before \citep{angrist2009}`. The authors are not part of the sentence, so they go in parentheses.

</details>

**2. Fix.** This entry has two mistakes.

```bibtex
@article{smith2020,
  author  = {Smith, Ann, Li, Bo},
  title   = {Schooling and Wages}
  journal = {An Example Journal},
  year    = {2020}
}
```

<details>
<summary>Solution 2</summary>

- Write `{Smith, Ann and Li, Bo}`.
- Put a comma after `{Schooling and Wages}`.

The entry is made up. Don't cite it.

</details>

**3. Write.** Add one paper from your own field. Cite it once with `\citet` and once with `\citep`.

<details>
<summary>What to check</summary>

Compare the printed reference with the first page of the paper: every author, the year, the title, the journal, the volume and the pages.

</details>

## Related pages

- Names and numbers in general: [1.12 How do I make numbers update themselves?](lesson-1.12-numbers.md)
- Other styles, data sets and web pages: [2.5 How do I tidy my references?](lesson-2.5-manage-references.md)
