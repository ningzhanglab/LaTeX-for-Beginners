# FAQ

## Should I use Overleaf or install LaTeX on my computer?

Use **Overleaf** if you are new, use a managed computer, or collaborate online. Install locally (VS Code + LaTeX Workshop + TinyTeX) if you want files on your own machine and a version-controlled workflow. You can switch later; the `.tex` files are the same.

## Can I just look at the result?

Yes. [Read the first example](https://ningzhanglab.github.io/LaTeX-for-Beginners/first-document/) and compare the file with the page. To edit later, keep the entire project folder.

## Do I need Git or GitHub?

No. Download the files as a ZIP, or take one from [Templates](https://ningzhanglab.github.io/LaTeX-for-Beginners/templates/). Learn Git later if your research workflow benefits from it.

## Which engine should I use: pdfLaTeX, XeLaTeX, or LuaLaTeX?

All templates here use **pdfLaTeX**. Choose XeLaTeX or LuaLaTeX only when you need system fonts or full Unicode in the source. The *Preamble and Setup Guide* explains when.

## Why does my reference or citation show `??` or `?`?

LaTeX needs more than one pass to resolve references. Compile again. For citations check the key and run the [BibTeX build](https://ningzhanglab.github.io/LaTeX-for-Beginners/learn/troubleshooting/#bibliography). See [Troubleshooting](https://ningzhanglab.github.io/LaTeX-for-Beginners/learn/troubleshooting/).

## BibTeX or biblatex?

The research-paper template uses **natbib + BibTeX**, which is common in economics and works everywhere. `biblatex` + Biber is more flexible but a different workflow. Pick one; do not mix them in the same document.

## Why did my figure or table move?

Floats are placed by LaTeX using your placement request (`[htbp]`), not at the exact spot in the source. That is normal. Refer to floats with `\ref`/`\cref`, and avoid forcing every float with `[H]`.

## Can I use these templates for my own paper or class?

Yes. Everything here is MIT-licensed, so you may copy, edit, and share it, including the templates, as long as you keep the copyright notice. What you write is yours. See [License](license.md).

## Where do I report a mistake?

Open an issue on [GitHub](https://github.com/ningzhanglab/LaTeX-for-Beginners/issues/new/choose). Include the file and page number.
