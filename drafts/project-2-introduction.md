# Step 2. Write the introduction

*Draft for review. Not published.* · [Project overview](project-0-overview.md)

**In short:** say what you ask, why it matters, what others have found, and what you do. Each source needs an entry in `references.bib`.

**Start with:** [step-2-start.zip](files/project/step-2-start.zip), or your own files from step 1.

## Do it

**1. Print the reference list.** In `main.tex`, add two lines after the last `\input` line:

```latex
\bibliographystyle{plainnat}
\bibliography{references}
```

**2. Look at the sources.** Open `references.bib`. It has four entries. Here is one:

```bibtex
@article{preston1975,
  author  = {Preston, Samuel H.},
  title   = {The Changing Relation between Mortality and Level of
             Economic Development},
  journal = {Population Studies},
  year    = {1975},
  volume  = {29},
  number  = {2},
  pages   = {231--248}
}
```

**3. Write the text** in `sections/introduction.tex`, below the heading. A plan that works for many papers:

| Paragraph | What it does |
| --- | --- |
| 1 | Starts with a fact and asks the question |
| 2 | Says why it matters |
| 3 | Says what others have found |
| 4 | Says what this paper does, **and what it does not do** |
| 5 | Shows the way through the paper |

The third paragraph of the example:

```latex
Economists have studied this link for a long time.
\citet{preston1975} compares countries in different decades. He
shows that the same income goes together with a longer life in later
years. \citet{pritchett1996} find that higher income reduces the
deaths of young children in developing countries. Others are more
careful. \citet{cutler2006} review the evidence and stress the role
of science and technology. \citet{acemoglu2007} look at the opposite
direction. They find no evidence that a longer life made countries
grow faster.
```

The last paragraph uses names instead of numbers:

```latex
Section~\ref{sec:data} describes the data.
Section~\ref{sec:method} explains the method.
Section~\ref{sec:results} shows the results, and
Section~\ref{sec:conclusion} concludes.
```

Write your own version, or copy the rest from [the finished files](files/project/project-finished.zip).

## You should see

![Page 1 with the introduction and four citations, and page 2 with the empty sections and a list of four references.](images/project-2.png)

## Check

- [ ] There is no `?` and no `??` in the PDF.
- [ ] The list has four references.
- [ ] **You have opened every paper you cite,** at least its abstract, and it says what you say it says.
- [ ] Names, year, volume and pages match the paper.

In your own paper, the third point is the important one. A sentence about a paper that you have not read is a guess. A reference from an AI tool may not even exist.

## If something goes wrong

| What you see | Fix |
| --- | --- |
| `?` instead of an author | Compare the name in `\citet` with the one in `references.bib`. Compile the whole paper again |
| No reference list | Both lines from part 1 must be in `main.tex` |
| `??` instead of a section number | The `\label` in that section is missing or has another name |

**Next:** [Step 3. Describe the data](project-3-data.md)
