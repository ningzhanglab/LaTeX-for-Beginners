---
title: See your first PDF
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](index.md) / [Getting Started](index.md#getting-started) / 1 of 7

# Find your name in the source. See it on the page.

Mia is getting a seminar paper ready. Here is the top of her finished page. You can read the whole example without signing in.

<div class="course-pair" markdown="block">
<div markdown="block">

**Original source** · Minimal template

~~~latex
\title{My First \LaTeX{} Document}
\author{Your Name}
~~~

The source is the text you edit in a `.tex` file. Find these lines above the start of the document.

</div>
<div class="course-sheet" markdown="block">

**After editing** · PDF excerpt

![My Seminar Paper with Mia below the title](assets/course/mia.png)

Look just below the title. “Your Name” has become “Mia”.

</div>
</div>

[Compare the original one-page PDF](files/03_LaTeX_Templates/LaTeX_Template_01_Minimal.pdf)

## Change one line at a time

1. Find the author line. Replace only **Your Name** with **Mia**. Keep the backslash, the command name and both braces.
2. In the title line, replace everything inside the outer braces, including the small pair after `\LaTeX`. The two lines now read

~~~latex
\title{My Seminar Paper}
\author{Mia}
~~~

Keep `\maketitle` further down. It puts the title and author on the page. These two lines alone are a fragment of the template.

## Try it yourself

Save a copy of the [Minimal ZIP](files/templates/minimal.zip). Keep it separate from your own work.

- **Browser.** Editing on [Overleaf](https://www.overleaf.com/) may require signing in. Use the [Minimal project](templates.md#minimal). If direct import fails, upload the ZIP as a new project.
- **Local editor.** With [LaTeX installed](setup.md), unzip the project and open main.tex.

Edit the two lines in main.tex. Choose **Recompile** in Overleaf or build the file in your editor. Compiling turns the source into a PDF. Check the two lines at the top against Mia’s page. The date may differ.

## Still seeing the original name?

Check which main document is open, then read the first error. If you see `\author{Mia`, restore the missing closing brace.

~~~latex
\author{Mia}
~~~

If the copy button fails, select the line by hand. You can also ask an AI assistant about this public example.

> Fix only the missing brace. Show the exact line you changed and keep my citations unchanged.

Keep your project for editing and your PDF for reading. You can stop here.

---

[Write a paragraph →](write-a-paragraph.md)

Previous · [Home](index.md)

[Go Deeper · Document structure](go-deeper.md#structure) · [Troubleshooting](learn/troubleshooting.md)
