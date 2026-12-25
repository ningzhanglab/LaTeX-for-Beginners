# Project: write a complete paper

*Draft for review. Not published.*

**In short:** build a six-page paper in six steps. You get the data, the tables, the pictures and the sources. You write the LaTeX.

**The question:** do people in richer countries live longer?

[See the finished paper (PDF)](files/project/project-finished.pdf) · [Download all its files](files/project/project-finished.zip)

## Two ways to use it

- **Follow the steps.** Start with step 1 and end with a complete paper. Expect to take several sittings.
- **Look something up.** Open the finished files and copy what you need. Every step also has its own starting files, so **you can begin anywhere**.

## The six steps

| Step | You write | Start with | Look up |
| --- | --- | --- | --- |
| [1. Set up the paper](project-1-set-up.md) | Title, sections, folders | [files](files/project/step-1-start.zip) | [1.6](lesson-1.6-titles-and-sections.md), [2.1](lesson-2.1-read-a-preamble.md), [2.8](lesson-2.8-take-over-a-paper.md) |
| [2. Write the introduction](project-2-introduction.md) | The question, four sources | [files](files/project/step-2-start.zip) | [1.13](lesson-1.13-cite-a-paper.md), [2.5](lesson-2.5-manage-references.md) |
| [3. Describe the data](project-3-data.md) | One table, two pictures | [files](files/project/step-3-start.zip) | [1.10](lesson-1.10-make-a-table.md), [2.2](lesson-2.2-arrange-figures.md) |
| [4. Explain the method](project-4-method.md) | Two equations | [files](files/project/step-4-start.zip) | [1.8](lesson-1.8-write-a-formula.md), [1.12](lesson-1.12-numbers.md) |
| [5. Show the results](project-5-results.md) | Regression table, plot, text | [files](files/project/step-5-start.zip) | [2.3](lesson-2.3-regression-table.md), [2.4](lesson-2.4-tables-from-software.md) |
| [6. Finish](project-6-finish.md) | Conclusion, appendix, abstract | [files](files/project/step-6-start.zip) | [2.8](lesson-2.8-take-over-a-paper.md) |

The starting files of each step contain everything from the steps before. Stuck? Open the starting files of the **next** step and compare.

## Open the files

**In Overleaf:** select **New project → Existing project (.zip)** and choose the file.

**On your computer:** unpack the file and open the folder in your editor. Compile `main.tex`.

## What is in the folder

```text
main.tex             the main file: compile this one
references.bib       the sources
numbers.tex          numbers for the sentences, written by code
sections/            the text (from step 2 on)
tables/              tables, written by code
figures/             pictures, made by code
code/                the code, in Python and Stata
data/                the data
```

**You don't need to run the code.** All tables, numbers and pictures are ready. Want to see how they were made? The Python file makes everything. The Stata file makes the same tables and numbers.

## About the data and the results

The data come from [Gapminder](https://www.gapminder.org/), in a [small version for teaching](https://jennybc.github.io/gapminder/). They cover 142 countries, every five years from 1952 to 2007.

The numbers are real, but this is **an exercise, not research**. The paper describes an association. It does not show that income makes people live longer.

## Make it your own

After the last step, replace one part at a time and compile after each change:

1. your question and title;
2. your sources;
3. your data section;
4. your tables and pictures;
5. your results and conclusion.

**No regressions in your work?** The frame stays the same. Only the middle changes:

| In this paper | In a paper with interviews |
| --- | --- |
| Table of descriptive statistics | Table of the people you interviewed |
| Equation | How you chose people and coded the answers |
| Regression table | Table of themes, with the number of interviews |
| Coefficient plot | Quotations, with [`quote`](lesson-1.7-lists-quotes-code.md) |
| Year-by-year results in the appendix | Interview questions in the appendix |
