# Installation problems

*Draft for review. Not published. Package names tested with TeX Live 2026.*

**You need to write now?** Open your project in [Overleaf](https://www.overleaf.com/) and repair your computer later. Nothing is lost: your `.tex` files are the same everywhere.

Not installed yet? See [page 0](lesson-0-get-started.md).

**Jump to:** [Find out what is broken](#find-out-what-is-broken) · [A package is missing](#a-package-is-missing) · [tlmgr shows a message](#tlmgr-shows-a-message) · [VS Code](#vs-code) · [The PDF is wrong or old](#the-pdf-is-wrong-or-old) · [Start again](#start-again)

## Find out what is broken

Open a terminal (Mac: **Terminal**, Windows: **PowerShell**) and type:

```bash
pdflatex --version
```

| You see | It means | Go to |
| --- | --- | --- |
| A line with `pdfTeX` and `TeX Live` | LaTeX works. The problem is the editor or your file | [VS Code](#vs-code), or [1.4](lesson-1.4-find-an-error.md) |
| `command not found` or `not recognized` | LaTeX is not installed, or the terminal does not know where it is | Below |

**The terminal can't find LaTeX:**

1. Close the terminal and open it again. After an installation, it still has the old settings.
2. Restart the computer.
3. Still nothing? Install LaTeX again: [page 0](lesson-0-get-started.md).

## A package is missing

The message is ``File `multirow.sty' not found.`` Install the package:

```bash
tlmgr install multirow
```

**The name of the file and the name of the package can differ.** Some that you will meet:

| Missing file | Install |
| --- | --- |
| `amsmath.sty` | `amsmath` |
| `amsthm.sty` | `amscls` |
| `amssymb.sty` | `amsfonts` |
| `graphicx.sty` | `graphics` |
| `subcaption.sty` | `caption` |
| `bm.sty`, `tabularx.sty`, `longtable.sty` | `tools` |
| `tikz.sty` | `pgf` |
| `ctexart.cls` | `ctex` |

For all others, ask which package has the file:

```bash
tlmgr search --global --file /multirow.sty
```

The answer has the name of the package in the first line, before the colon.

**First check the spelling.** `\usepackage{bookstabs}` also gives "not found", and no installation will help.

## tlmgr shows a message

| Message | What happened | Fix |
| --- | --- | --- |
| `Local TeX Live (2025) is older than remote repository (2026).` | A new version comes out every spring. The old one gets no more packages | Install LaTeX again: [page 0](lesson-0-get-started.md) |
| `You don't have permission to change the installation in any way` | LaTeX belongs to the administrator of the computer | Mac: put `sudo` in front and type your password. Windows: open PowerShell as administrator. At work, ask your IT department |
| `package ... not present in repository.` | There is no package with this name | Search for the file, as above |
| `tlmgr: command not found` | See [Find out what is broken](#find-out-what-is-broken) | |
| It asks you to update `tlmgr` first | The installer itself is too old | `tlmgr update --self` |

**Do you use MiKTeX on Windows?** Then there is no `tlmgr`. Open the **MiKTeX Console** and install packages there.

## VS Code

| What you see | What happened | Fix |
| --- | --- | --- |
| `spawn latexmk ENOENT` | VS Code can't find LaTeX | Close VS Code **completely** and open it again. Then restart the computer |
| The same, although the terminal finds LaTeX | VS Code has other settings than the terminal | Go to your folder in the terminal and open VS Code from there with `code .` |
| `Recipe terminated with error.` | LaTeX works. There is a mistake in your file | Read the first error: [1.4](lesson-1.4-find-an-error.md) |
| Saving does nothing | You have opened a single file, or the extension is missing | **File → Open Folder**. Check that LaTeX Workshop is installed |
| It compiles the wrong file | There are several papers in one folder | One folder for each paper |

## The PDF is wrong or old

| What you see | What happened | Fix |
| --- | --- | --- |
| ``I can't write on file `main.pdf'.`` | The PDF is open in another program, often Adobe Reader on Windows | Close it there. Look at it in VS Code |
| The PDF does not change | There is an error, and you see the last good version | Read the first error |
| An error stays after you have corrected it | LaTeX reads an old helper file | Delete the helper files, see below |
| Files come and go, or are locked | The folder is in iCloud, OneDrive or Dropbox | Move it to a folder that is not shared, at least while you write |

**Delete the helper files.** In the terminal, in the folder of your paper:

```bash
latexmk -c
```

This removes files such as `main.aux` and `main.log`. Your `.tex`, `.bib` and pictures stay, and so does the PDF. LaTeX makes the others again next time.

## Start again

If nothing helps, a new installation is often faster than an hour of searching. It doesn't touch your papers.

1. Copy the folder with your papers to a second place, to be safe.
2. Install LaTeX as on [page 0](lesson-0-get-started.md).
3. Restart the computer.
4. Compile the small example from page 0. If it works, open your own paper.

## Not here?

Search for the exact message, together with the name of your system: [1.14 How do I find the answer myself?](lesson-1.14-find-the-answer.md)
