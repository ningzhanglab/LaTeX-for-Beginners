"""Compile every teaching example and compare it with the committed PDF.

    python3 scripts/check_examples.py            check (used by CI)
    python3 scripts/check_examples.py --write    also refresh the committed PDFs

Needs latexmk. The website build does not: it uses the committed PDFs.
"""
import argparse
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"

# folder -> text that the log of a deliberately broken file must contain
ERRORS = {
    "undefined-control-sequence": "! Undefined control sequence.",
    "missing-brace": "File ended while scanning use of \\author",
    "missing-dollar": "! Missing $ inserted.",
    "file-not-found": "File `figures/missing.pdf' not found",
    "missing-package": "File `nosuchpackage.sty' not found.",
    "extra-alignment-tab": "Extra alignment tab has been changed to \\cr.",
    "environment-undefined": "Environment algin undefined.",
    "mismatched-environment": "\\begin{itemize} on input line 3 ended by \\end{enumerate}.",
    "undefined-citation": "Citation `smith2099'",
    "undefined-reference": "Reference `fig:missing'",
    "option-clash": "Option clash for package geometry.",
}
# these two only warn; the rest must stop the build
WARNINGS = {"undefined-citation", "undefined-reference"}
# figures drawn once and copied beside the examples that include them
FIGURES = ["side-by-side", "float-placement", "short-report"]
# compiled but shipped without a PDF: needs packages beyond a basic installation
NEEDS = {"biblatex": "biblatex.sty"}


def latexmk(folder):
    return subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
        cwd=folder, capture_output=True, text=True, errors="replace")


def text_of(pdf):
    out = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
    return re.sub(r"[A-Z][a-z]+ \d{1,2}, 20\d\d", "<date>", out).split()


def installed(filename):
    return subprocess.run(["kpsewhich", filename], capture_output=True).returncode == 0


def build(source, scratch):
    """Copy one example to a clean folder, so no stale aux file can help it."""
    folder = scratch / source.relative_to(EXAMPLES)
    shutil.copytree(source, folder, ignore=shutil.ignore_patterns("main.pdf"))
    result = latexmk(folder)
    log = folder / "main.log"
    # TeX wraps log lines at 79 characters.
    return folder, result, log.read_text(errors="replace").replace("\n", "")


def draw_figures(scratch, write):
    drawn = {}
    for tex in sorted((EXAMPLES / "figure-sources").glob("*.tex")):
        folder = scratch / "figures" / tex.stem
        folder.mkdir(parents=True)
        shutil.copy(tex, folder / "main.tex")
        assert latexmk(folder).returncode == 0, tex
        drawn[tex.stem + ".pdf"] = folder / "main.pdf"
    for name in FIGURES:
        for filename, pdf in drawn.items():
            dest = EXAMPLES / name / "figures" / filename
            if write:
                dest.parent.mkdir(exist_ok=True)
                shutil.copy(pdf, dest)
            assert dest.is_file(), dest


def picture(pdf, target):
    """PNG of page 1, cropped to its contents."""
    boxes = subprocess.check_output(["pdftotext", "-f", "1", "-l", "1", "-bbox", str(pdf), "-"], text=True)
    width, height = map(float, re.search(r'<page width="([\d.]+)" height="([\d.]+)"', boxes).groups())
    words = [tuple(map(float, m[:4])) + (m[4],) for m in re.findall(
        r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', boxes)]
    # leave out the page number at the foot
    words = [w for w in words if not (w[1] > height * 0.8 and w[4].isdigit())] or words
    dpi = 130
    left, top = min(w[0] for w in words) - 18, min(w[1] for w in words) - 16
    right, bottom = max(w[2] for w in words) + 18, max(w[3] for w in words) + 16
    if width > 300:  # keep the measure of a paper page, so short lines do not look huge
        left, right = min(left, width * 0.2), max(right, width * 0.8)
    scale = dpi / 72
    target.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", "1", "-l", "1", "-singlefile",
                    "-x", str(int(max(left, 0) * scale)), "-y", str(int(max(top, 0) * scale)),
                    "-W", str(int((min(right, width) - max(left, 0)) * scale)),
                    "-H", str(int((min(bottom, height) - max(top, 0)) * scale)),
                    str(pdf), str(target.with_suffix(""))], check=True)


# panel widths offered by the slider on the side-by-side page, plus one with an empty line
WIDTHS = ["30", "40", "45", "48", "49", "50", "55"]


def variants(scratch, write):
    source = (EXAMPLES / "side-by-side" / "main.tex").read_text()
    cases = [("w" + w, source.replace("{0.48\\textwidth}", "{0." + w + "\\textwidth}"), int(w) < 50)
             for w in WIDTHS]
    cases.append(("blank", source.replace("  \\hfill", "\n  \\hfill"), False))
    for label, text, one_row in cases:
        folder = scratch / "variants" / label
        shutil.copytree(EXAMPLES / "side-by-side", folder, ignore=shutil.ignore_patterns("main.pdf"))
        (folder / "main.tex").write_text(text)
        assert latexmk(folder).returncode == 0, label
        page = subprocess.check_output(["pdftotext", "-layout", str(folder / "main.pdf"), "-"], text=True)
        assert bool(re.search(r"\(a\) Group A.*\(b\) Group B", page)) == one_row, (label, "layout changed")
        if write:
            picture(folder / "main.pdf", ROOT / "docs" / "assets" / "examples" / f"side-by-side-{label}.png")
    print("ok    side-by-side variants")


def main(write):
    with tempfile.TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        draw_figures(scratch, write)
        variants(scratch, write)
        for source in sorted(p.parent for p in EXAMPLES.glob("*/main.tex")):
            name = source.name
            if name in NEEDS and not installed(NEEDS[name]):
                assert not os.environ.get("CI"), (name, "package missing in CI")
                print("SKIPPED (not installed):", name, NEEDS[name])
                continue
            folder, result, log = build(source, scratch)
            assert result.returncode == 0, (name, result.stdout[-2000:])
            assert "undefined references" not in log and "undefined citations" not in log, name
            assert "Overfull" not in log, (name, "overfull box")
            if name in NEEDS:
                print("ok    (compile only)", name)
                continue
            if write:
                shutil.copy(folder / "main.pdf", source / "main.pdf")
                picture(source / "main.pdf", ROOT / "docs" / "assets" / "examples" / (name + ".png"))
            assert text_of(folder / "main.pdf") == text_of(source / "main.pdf"), (name, "PDF is stale")
            print("ok   ", name)
        found = sorted(p.parent.name for p in EXAMPLES.glob("errors/*/main.tex"))
        assert found == sorted(ERRORS), found
        for name, message in ERRORS.items():
            folder, result, log = build(EXAMPLES / "errors" / name, scratch)
            assert message in log, (name, message)
            if name not in WARNINGS:
                assert result.returncode != 0, (name, "should stop the build")
            print("fails as described:", name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    main(parser.parse_args().write)
