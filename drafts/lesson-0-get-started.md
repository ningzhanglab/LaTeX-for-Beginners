# 0 How do I make my first page?

*Draft for review. Not published. Overleaf and installation steps checked on December 24, 2026.*

**In short:** open Overleaf in your browser, type a few sentences, and select **Recompile**. You don't need to install anything.

## Is LaTeX right for this document?

In a word processor, you change how things look: larger, bold, a little lower. In LaTeX, you say what things **are**: this is a section, this is a table. LaTeX takes care of the look.

| LaTeX is a good choice | A word processor may be easier |
| --- | --- |
| There are many formulas, tables or references | It is a page or two of plain text |
| Results will change, and numbers must follow | Your coauthors only use Word |
| A journal, or your teacher, asks for it | You need it in ten minutes and have never used LaTeX |

You write in a **source file** that ends in `.tex`. LaTeX turns it into a **PDF**. This step is called **compiling**.

## Make your first page

1. Go to [overleaf.com](https://www.overleaf.com/) and create a free account.
2. Select **New Project**, then **Blank project**. Give it a name and select **Create**.
3. Delete what is in the editor and paste this:

```latex
\documentclass{article}
\title{My Research Question}
\author{Your Name}
\begin{document}
\maketitle

I want to know why some countries are richer than others.
I will compare 142 countries.

\end{document}
```

4. Select **Recompile**.

**You should see:**

![A page with the title My Research Question, a name, today's date and two sentences.](images/0.png)

5. Change the title, the name and the sentences to your own. Select **Recompile** again.

That is the whole routine: **write, compile, look.**

## Find your way around

| You want to | In Overleaf |
| --- | --- |
| Compile | **Recompile**, or Ctrl+Enter (Mac: ⌘+Enter) |
| Read the errors | The **Logs and output files** icon next to **Recompile**. Errors are red. Click one to jump to its line |
| Jump from the page to the source | Double-click the text in the PDF |
| Save the PDF | The **Download PDF** icon next to **Recompile** |
| Save the whole project | **File → Download → Download as source (.zip)** |

Overleaf makes a PDF even when there are errors. So a page on the screen does not mean that all is well. Look at the icon too.

## Four habits that save trouble

- **One folder, or one project, for each paper.** Put its pictures and its `.bib` file there as well.
- **Simple file names:** `income-plot.pdf`, without spaces.
- **Compile every few sentences.** Then you know where a new mistake is: in what you just wrote.
- **Keep a copy.** Download the project now and then. On the free plan, the project history shows only the last 24 hours, plus versions you have labeled.

## On your own computer (optional)

You can do this later, or never. It is useful when you work offline or when a long paper takes too long to compile online. The free plan stops after 10 seconds.

You need three things:

| Part | What it does |
| --- | --- |
| [VS Code](https://code.visualstudio.com/) | The editor |
| LaTeX Workshop | An extension that lets VS Code work with LaTeX |
| [TinyTeX](https://yihui.org/tinytex/) | LaTeX itself, in a small version |

**Step 1.** Install VS Code. Open its **Extensions** panel, search for *LaTeX Workshop* and install it.

**Step 2.** Install TinyTeX. Choose the line that fits you:

<div data-econ-kit>
<div class="tabs"><p class="lab">How do you want to install TinyTeX?</p><fieldset><legend class="sr">How do you want to install TinyTeX?</legend><label><input type="radio" name="tinytex" value="a" checked>I have R</label><label><input type="radio" name="tinytex" value="b">Mac, no R</label><label><input type="radio" name="tinytex" value="c">Windows, no R</label></fieldset>
<div class="pa"><p>Run these two lines in R:</p><div class="code"><div class="codebar"><span>R</span><button data-copy="tt-r">Copy code</button></div><pre id="tt-r">install.packages("tinytex")
tinytex::install_tinytex(bundle = "TinyTeX")</pre></div></div>
<div class="pb"><p>Open the Terminal app and paste this line. Your Mac may ask for your password.</p><div class="code"><div class="codebar"><span>Terminal</span><button data-copy="tt-mac">Copy code</button></div><pre id="tt-mac">curl -sL "https://tinytex.yihui.org/install-bin-unix.sh" | sh</pre></div></div>
<div class="pc"><p>Follow the steps for Windows on the <a href="https://yihui.org/tinytex/#installation">TinyTeX page</a>: save one file, then double-click it.</p></div></div>
</div>

**Step 3.** Close VS Code completely and open it again.

**Step 4.** Make a folder for your paper and open it with **File → Open Folder**. Make a file `main.tex`, paste the example from above and save it. LaTeX Workshop compiles it for you. To see the PDF, select the preview icon above the text.

**Check that it works.** You see `main.pdf` in the folder, and it opens.

### A package is missing

TinyTeX is small, so now and then you will see a message such as ``File `enumitem.sty' not found.`` Open a terminal and install the package:

```bash
tlmgr install enumitem
```

This line installs everything used in Part 1:

```bash
tlmgr install amsmath amsfonts booktabs caption enumitem geometry graphics hyperref listings natbib setspace
```

**You would rather not use a terminal at all?** Stay with Overleaf. Or install the full [TeX Live](https://www.tug.org/texlive/) (on a Mac: [MacTeX](https://www.tug.org/mactex/)). It takes several gigabytes, but nearly every package is already there.

## Common problems

| What you see | What happened | Fix |
| --- | --- | --- |
| The page does not change | You have not compiled, or you are editing another file | Recompile. Check the name of the open file |
| No PDF at all | A mistake stopped LaTeX | Open the logs and read the first red message. See [1.4](lesson-1.4-find-an-error.md) |
| Overleaf says that compiling took too long | The free plan allows 10 seconds | Make large pictures smaller, or compile on your own computer |
| VS Code cannot find `latexmk` or `pdflatex` | VS Code was open while you installed TinyTeX | Close it completely and open it again. Still there? Restart the computer |
| ``File `....sty' not found.`` | The name is misspelled, or the package is not installed | Check the spelling, then use `tlmgr install` |

## Related pages

- What all these lines mean: [1.1 How do I read a .tex file?](lesson-1.1-read-a-file.md)
- I want to do something: [Find it by task](lookup-i-want-to.md)
- Something went wrong: [Find it by message](lookup-something-went-wrong.md)
- LaTeX does not run on my computer: [Installation problems](lookup-installation.md)
- Something to print: [Cheat sheets](lookup-cheat-sheets.md)
- Start from a finished frame: [Templates](lookup-templates.md)
- I have a paper in Word: [Move from Word to LaTeX](lookup-from-word.md)
- 用中文写: [Write in Chinese](lookup-chinese.md)
