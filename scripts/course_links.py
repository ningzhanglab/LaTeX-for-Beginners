"""Point repository-readable Markdown at its local copies during MkDocs builds."""
import posixpath
import re

BASE = "https://ningzhanglab.github.io/LaTeX-for-Beginners/"


def on_page_markdown(markdown, page, **kwargs):
    directory = posixpath.dirname(page.file.src_uri)

    def local(match):
        target = match.group(1)
        path = posixpath.normpath(posixpath.join(directory, target))
        if target.startswith(BASE):
            asset = target[len(BASE):]
            if asset == "learn/":
                asset = "learn/index.md"
            elif not asset.startswith("files/templates/"):
                return match[0]
        elif path == "../SETUP_GUIDE.md":
            asset = "setup.md"
        elif path == "../CONTRIBUTING.md":
            asset = "about/contributing.md"
        elif re.match(r"^\.\./(0[0-3]_|examples/)", path):
            asset = "files/" + path[3:]
        else:
            return match[0]
        return "](" + posixpath.relpath(asset, directory) + ")"

    markdown = re.sub(r"\]\(([^)\s]+)\)", local, markdown)
    # HTML inside the gallery uses browser paths relative to /templates/.
    if page.file.src_uri == "templates.md":
        markdown = markdown.replace('href="../03_', 'href="../files/03_')
        markdown = markdown.replace('href="' + BASE + 'files/', 'href="../files/')
        markdown = markdown.replace('src="' + BASE + 'assets/', 'src="../assets/')
    return markdown
