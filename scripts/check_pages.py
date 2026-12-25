"""Check the built site: catalog, links and earlier addresses. Run after `mkdocs build`.

check_reader.py opens the finished pages in a browser.
"""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from check_catalog import check as check_catalog

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
FORWARD = re.compile(r'http-equiv="refresh" content="0; url=([^"]+)"')


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.main = [], [], False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.main = self.main or tag == "main"
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "img" and self.main:
            assert a.get("alt"), ("picture without a description", a.get("src"))
        for key in ("href", "src"):
            if self.main and a.get(key):
                self.links.append(a[key])

    def handle_endtag(self, tag):
        self.main = self.main and tag != "main"


def target(address, link):
    """The file and anchor that a link on one page leads to."""
    url = urlsplit(urljoin("http://site/" + address, link))
    if url.netloc != "site":
        return None, ""
    file = SITE / unquote(url.path).lstrip("/")
    return (file / "index.html" if url.path.endswith("/") else file), unquote(url.fragment)


check_catalog()
texts = {f: f.read_text() for f in SITE.rglob("index.html") if "files" not in f.parts}
pages = {f: Page(t) for f, t in texts.items()}
count = 0
for file, page in pages.items():
    address = file.relative_to(SITE).as_posix()
    forward = FORWARD.search(texts[file])
    if forward:
        goal, _ = target(address, forward[1])
        assert goal in pages and not FORWARD.search(texts[goal]), (address, "leads to", forward[1])
    for link in page.links:
        goal, anchor = target(address, link)
        if goal is None:
            continue
        assert goal.is_file(), (address, "missing", link)
        if goal in pages and anchor:
            assert anchor in pages[goal].ids, (address, "missing anchor", link)
            assert not FORWARD.search(texts[goal]), (address, "links to an earlier address", link)
        count += 1
print("links passed:", count, "on", len(pages), "pages")

# Addresses that were public before still open, with the places that other pages link to.
for name, anchors in json.loads((ROOT / "scripts" / "published_anchors.json").read_text()).items():
    assert SITE / name in pages, name
    for anchor in anchors:
        assert anchor in pages[SITE / name].ids, (name, anchor)
print("earlier addresses passed")
