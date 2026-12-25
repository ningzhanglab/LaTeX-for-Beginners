"""Point repository-readable Markdown at its local copies during MkDocs builds."""
import posixpath
import re


def on_page_markdown(markdown, page, **kwargs):
    directory = posixpath.dirname(page.file.src_uri)

    def local(match):
        target = match.group(1)
        path = posixpath.normpath(posixpath.join(directory, target))
        if path == "../CONTRIBUTING.md":
            asset = "about/contributing.md"
        elif re.match(r"^\.\./(0[0-3]_|examples/)", path):
            asset = "files/" + path[3:]
        else:
            return match[0]
        return "](" + posixpath.relpath(asset, directory) + ")"

    markdown = re.sub(r"\]\(([^)\s]+)\)", local, markdown)
    return markdown
