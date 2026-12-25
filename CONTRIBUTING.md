# Contributing

Thank you for helping make this collection clearer for beginners. The most useful contributions are small:

- **A typo, broken example, or unclear sentence** — open an issue with the file name and page (or line) number.
- **A command beginners keep missing** — open an issue describing what you were trying to do.
- **A fix** — edit the `.tex` source, recompile the PDF, and open a pull request.

## Editing rules

1. Edit the `.tex` file, never only the PDF. A PDF in this repository is a reading copy.
2. Recompile with `latexmk -pdf <file>.tex` from inside that file's folder and commit the new PDF with its source.
3. Keep examples runnable with standard packages. If a new package is needed, say why in the pull request.
4. For a lesson, edit its Markdown file in `course/`. Compile every example you change, and quote messages as LaTeX prints them.
5. Do not commit restricted data, confidential drafts, credentials, or personal information.

## Checking your work

Every push runs a GitHub Action that compiles all `.tex` files and builds the website. To check the site locally:

```bash
pip install -r requirements.txt
python3 scripts/prepare_site.py
mkdocs build --strict
```

## Course checks

Run `python3 scripts/check_course.py --compile` after preparing the site to compile all four ZIPs in fresh directories and compare their extracted text to the reading copies. This comparison ignores dates and normalizes a legacy bullet encoding. Inspect the PDF layout separately.

`python3 scripts/check_examples.py` compiles every file in `examples/`, including the ones that must fail with a stated message. Pull requests run it with a full TeX Live.

After the strict build, `python3 scripts/check_pages.py` checks the catalog, every link and every earlier address. `python3 econ101.py --latest` then puts the pages into the template, and `python3 check_reader.py` opens them in a browser.
