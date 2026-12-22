---
title: Review and share your work
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Learn](learn/index.md) / Beginner 9 of 9

# Review and share your work

A collaborator wants a clearer results paragraph. Here is a teaching simulation of an AI edit. No account, upload or pull request is required.

**Original sentence in the source**

> Higher GDP per person is associated with longer life expectancy in this sample.

**Simulated AI suggestion**

> Higher income causes people to live longer.

The suggestion changes *associated with* to *causes*, drops the sample and shifts from countries to people. A cross-country graph alone cannot support those changes.

**Keep this version**

~~~latex
In this 2007 sample, countries with higher GDP per person tended to have longer life expectancy.
~~~

## Check two different things

1. **Read the source change.** In a copy of the country report, change only the results sentence. In GitHub Desktop, look at Changes before committing. For a saved commit, open History and select that version. Without Desktop, compare the three sentences above. Check the year, unit of observation and claim.
2. **Open the rebuilt PDF.** Find the same sentence and compare it with the graph and caption. Search for unresolved question marks, check references and inspect page breaks. A text comparison cannot tell you whether a figure was cropped.

[Review the proposed sentence in GitHub for Research](https://github.com/ningzhanglab/Github-for-Beginners/blob/main/lessons/07-work-with-ai.md#review-a-research-claim). This separate example uses the same chart. If you are offline, compare the three versions above.

## Try it yourself

Ask for a second edit of this public example.

> Keep 2007, the country comparison and the association. Show the sentence you changed and explain any change in meaning.

If a suggestion alters the evidence, keep the verified sentence. If you have only the PDF, ask for the editable project before attempting to change the source.

## Compare the text with the table

This draft compiles without any error. Something in it is still wrong. The data are fictional.

```latex
Overall, 52 of 80 students replied (65\%).

\begin{tabular}{lrr}
  Group & Invited & Replied \\
  A     & 40      & 26      \\
  B     & 40      & 22      \\
\end{tabular}
```

??? question "Check your reading"

    The table adds to 48 replies out of 80, which is 60%. The sentence says 52 and 65%. Find out which file is current before changing either number, then check the unit (students), the sample (all 80 invited) and the share again. LaTeX cannot find this kind of mistake.

Keep the project folder and reviewed PDF together. Record the change locally if you want a version history. Share only material you have permission to distribute. A local commit does not require uploading your files.

You can stop here. You now have a way to review both the wording and the page.

<fieldset class="quiz" markdown="0">
<legend>Quick check</legend>
<p>The file compiles with no errors or warnings. What does that tell you?</p>
<label class="no"><input type="radio" name="quiz8"><span>The numbers agree with the data</span><small>✗ No. LaTeX never checks your evidence.</small></label>
<label class="ok"><input type="radio" name="quiz8"><span>LaTeX could process the source</span><small>✓ Yes. Claims, numbers and layout still need your eyes.</small></label>
<label class="no"><input type="radio" name="quiz8"><span>The paper is ready to send</span><small>✗ Not yet. Open the PDF and read it.</small></label>
</fieldset>

---

[Write a short report →](examples/short-report.md)

Previous · [Cite a paper](cite-a-paper.md)

[Go Deeper · Final checks](go-deeper.md#checks) · [Troubleshooting](learn/troubleshooting.md)
