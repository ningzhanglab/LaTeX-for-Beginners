# Templates

Pick a template, open it in Overleaf or download it, then change one thing and recompile. Each ZIP includes the project files. Read the PDF without signing in. Use the ZIP to edit locally with LaTeX installed. The .tex link shows the main source only. Online editing may require an Overleaf account.

<div class="gallery">
<div class="card">
<img src="https://ningzhanglab.github.io/LaTeX-for-Beginners/assets/thumbs/minimal.png" alt="First page of the Minimal template" loading="lazy">
<div class="body">
<h3 id="minimal">Minimal</h3>
<p><strong>First edit.</strong> Replace Your Name in the author line. Look below the title.</p>
<p>The smallest useful document: title, section, equation, list. Start here.</p>
<div class="btns">
<a class="primary" href="https://www.overleaf.com/docs?snip_uri=https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/minimal.zip">Open in Overleaf</a>
<a href="https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/minimal.zip">Download ZIP</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_01_Minimal.tex">.tex</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_01_Minimal.pdf">PDF</a>
</div>
</div>
</div>
<div class="card">
<img src="https://ningzhanglab.github.io/LaTeX-for-Beginners/assets/thumbs/homework.png" alt="First page of the Homework / problem set template" loading="lazy">
<div class="body">
<h3 id="homework">Homework / problem set</h3>
<p><strong>First edit.</strong> Change the studentname definition. Check the name above Question 1.</p>
<p>Problem-set header, aligned derivations, lettered parts, and a small table.</p>
<div class="btns">
<a class="primary" href="https://www.overleaf.com/docs?snip_uri=https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/homework.zip">Open in Overleaf</a>
<a href="https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/homework.zip">Download ZIP</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_02_Homework.tex">.tex</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_02_Homework.pdf">PDF</a>
</div>
</div>
</div>
<div class="card">
<img src="https://ningzhanglab.github.io/LaTeX-for-Beginners/assets/thumbs/paper.png" alt="First page of the Research paper template" loading="lazy">
<div class="body">
<h3 id="paper">Research paper</h3>
<p><strong>First edit.</strong> Use the complete ZIP. Change Main Result to Estimates by period and find Figure 1.</p>
<p>Abstract, sections, tables, figure, BibTeX citations, theorem environments, and appendix. Includes an example figure and references.bib.</p>
<div class="btns">
<a class="primary" href="https://www.overleaf.com/docs?snip_uri=https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/paper.zip">Open in Overleaf</a>
<a href="https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/paper.zip">Download ZIP</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_03_Paper.tex">.tex</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_03_Paper.pdf">PDF</a>
</div>
</div>
</div>
<div class="card">
<img src="https://ningzhanglab.github.io/LaTeX-for-Beginners/assets/thumbs/slides.png" alt="First page of the Beamer slides template" loading="lazy">
<div class="body">
<h3 id="slides">Beamer slides</h3>
<p><strong>First edit.</strong> Change the short title in square brackets. Look at the footer on slide 2.</p>
<p>A 19-slide talk skeleton: motivation, design, results, robustness, appendix.</p>
<div class="btns">
<a class="primary" href="https://www.overleaf.com/docs?snip_uri=https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/slides.zip">Open in Overleaf</a>
<a href="https://ningzhanglab.github.io/LaTeX-for-Beginners/files/templates/slides.zip">Download ZIP</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_04_Slide.tex">.tex</a>
<a href="../03_LaTeX_Templates/LaTeX_Template_04_Slide.pdf">PDF</a>
</div>
</div>
</div>
</div>

## Before you start

| Template | Entry file | Also needed | If something is missing |
|---|---|---|---|
| Minimal | `main.tex` | nothing | — |
| Homework | `main.tex` | nothing | — |
| Paper | `main.tex` | `references.bib`, `figures/example_figure.pdf` | Unzip the whole project again into a new folder. A [figure that is not found](learn/troubleshooting.md#file-not-found) means the path or folder changed. |
| Slides | `main.tex` | nothing | — |

The `.tex` links show the same file under its repository name, such as `LaTeX_Template_01_Minimal.tex`; inside each ZIP it is `main.tex`. A missing `.sty` file is a [missing package](learn/troubleshooting.md#a-package-is-missing).

## Which engine?

All four templates compile with **pdfLaTeX**, the default on Overleaf and in VS Code with LaTeX Workshop. The paper template uses BibTeX, which both handle automatically.

!!! info "Overleaf buttons"
    Direct import uses the published ZIP, which can differ from a branch preview. If it fails, download the ZIP and upload it as a new project.
