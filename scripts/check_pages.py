"""Check the built site locally with Playwright and capture review images.

Run after `mkdocs build`. External requests are blocked, so everything checked
here works without the hub, a CDN or an online editor.
"""
import json
import re
import shutil
import tempfile
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import TimeoutError, sync_playwright

from check_catalog import check as check_catalog

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "previews"
OUT.mkdir(exist_ok=True)


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(folder):
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(folder)))
    Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_port}/"


# query -> address that must be the first result
SEARCHES = {
    "\\begin": "reference/commands/#begin",
    "\\includegraphics": "reference/commands/#includegraphics",
    "%": "learn/troubleshooting/#missing-text",
    "Undefined control sequence": "learn/troubleshooting/#undefined-control-sequence",
    "! Undefined control sequence.": "learn/troubleshooting/#undefined-control-sequence",
    "two figures side by side": "learn/side-by-side-figures/",
    "citation undefined": "learn/troubleshooting/#citation-undefined",
    "subcaption": "learn/side-by-side-figures/",
}

check_catalog()
pages = sorted(f.relative_to(SITE).as_posix().removesuffix("index.html")
               for f in SITE.rglob("index.html") if "files" not in f.parts)
published = json.loads((ROOT / "scripts" / "published_anchors.json").read_text())
server, base = serve(SITE)

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    context = browser.new_context()
    context.route("**/*", lambda r: r.continue_() if r.request.url.startswith("http://127.0.0.1") else r.abort())
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append((page.url, str(e))))

    # every page at every width: loads, one title, no sideways scrolling, images and links
    links = set()
    for width in (1440, 320, 390, 768, 1024, 1150):
        page.set_viewport_size({"width": width, "height": 900})
        for path in pages:
            assert page.goto(base + path).ok, path
            page.locator("article h1").first.wait_for(state="attached")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, path)
            if width == 1440:
                assert not page.locator("article img:not([alt]), article img[alt='']").count(), path
                try:
                    page.wait_for_function("[...document.images].every(i => i.complete)")
                except TimeoutError:
                    raise AssertionError((path, page.evaluate(
                        "[...document.images].filter(i => !i.complete).map(i => [i.src, i.loading])")))
                assert page.evaluate("[...document.querySelectorAll('article img')].every(i => i.naturalWidth)"), path
                links.update(page.evaluate("[...document.querySelectorAll('article a[href]')].map(a => a.href)"))
        print(width, "passed,", len(pages), "pages")

    # internal links and anchors
    ids = {}
    for url in sorted(links):
        if not url.startswith(base):
            continue
        address, _, anchor = url[len(base):].partition("#")
        target = SITE / (address + "index.html" if address == "" or address.endswith("/") else address)
        assert target.is_file(), url
        if anchor and target.suffix == ".html" and not anchor.startswith("page="):
            ids.setdefault(target, target.read_text())
            assert 'id="%s"' % anchor in ids[target], url
    print("links passed:", len(links))

    # addresses that were public before this redesign still work
    for name, anchors in published.items():
        text = (SITE / name).read_text()
        for anchor in anchors:
            assert 'id="%s"' % anchor in text, (name, anchor)
    print("published pages and anchors passed")

    page.set_viewport_size({"width": 1440, "height": 900})
    page.goto(base + "read-a-table/")
    page.wait_for_function("typeof window.courseSearch === 'function'")
    for query, target in SEARCHES.items():
        first = page.evaluate("q => courseSearch(q).then(r => r[0] && r[0].path)", query)
        assert first == target, (query, first)
    box = page.locator("econ-reader #q")
    box.fill("two figures side by side")
    page.locator("econ-reader .results a").first.wait_for()
    box.press("ArrowDown")
    page.keyboard.press("Enter")
    page.wait_for_url(base + "learn/side-by-side-figures/")
    box = page.locator("econ-reader #q")
    box.fill("zzzz")
    page.get_by_text("No result for").wait_for()
    assert page.locator("econ-reader .results a").count() == 2  # ways out
    box.press("Escape")
    assert not page.locator("econ-reader .results").is_visible() and box.input_value() == "zzzz"
    print("search passed")

    # navigation follows the course paths
    nav = page.locator("econ-reader .topnav a").all_inner_texts()
    assert nav == ["Learn", "Topics", "Reference", "Examples"], nav
    assert "Intermediate 1 of 6" in page.locator("econ-reader #opening .kicker").text_content(), "path position"
    assert "Where figures" in page.locator("econ-reader #next").inner_text()

    for name, path in [("home", ""), ("first-document", "first-document/"), ("side-by-side", "learn/side-by-side-figures/"),
                       ("errors", "learn/troubleshooting/"), ("handbook-part", "learn/part-09/")]:
        for width in (390, 1440):
            page.set_viewport_size({"width": width, "height": 900})
            page.goto(base + path)
            page.wait_for_timeout(300)
            page.screenshot(path=str(OUT / f"{name}-{width}.png"))
    page.set_viewport_size({"width": 390, "height": 840})
    page.goto(base + "first-document/")
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement !== document.body"), "keyboard focus"
    # reader drawer on a narrow screen: opens and closes with the keyboard
    page.wait_for_function("typeof window.courseSearch === 'function'")
    drawer = page.locator("econ-reader .outline")
    page.locator("econ-reader [data-open-outline]").first.click()
    page.wait_for_timeout(600)
    assert drawer.is_visible() and drawer.bounding_box()["x"] >= -1, "drawer did not open"
    page.screenshot(path=str(OUT / "drawer-390.png"))
    page.keyboard.press("Escape")
    page.wait_for_timeout(600)
    box = drawer.bounding_box()
    assert not drawer.is_visible() or box["x"] + box["width"] <= 1, "drawer did not close"
    page.set_viewport_size({"width": 1024, "height": 900})
    page.emulate_media(media="print")
    page.goto(base + "cheatsheet/")
    page.screenshot(path=str(OUT / "cheatsheet-print.png"), full_page=True)
    page.emulate_media(media="screen")

    # without scripts the lessons and error fixes are still readable
    plain = browser.new_context(java_script_enabled=False, viewport={"width": 390, "height": 840}).new_page()
    for path, words in [("", "Start learning"), ("learn/troubleshooting/", "Undefined control sequence"),
                        ("learn/part-04/", "align"), ("topics/", "Objects")]:
        plain.goto(base + path)
        assert words in plain.locator("article").inner_text(), path
    print("no-script passed")

    # if the reader file fails to load, the built-in search remains
    broken = context.new_page()
    broken.route("**/textbook.js", lambda r: r.abort())
    broken.goto(base + "topics/")
    assert broken.locator(".md-search").count() and broken.locator("article h1").is_visible()

    # the same build under a course prefix, as on the hub
    folder = Path(tempfile.mkdtemp())
    shutil.copytree(SITE, folder / "latex")
    other, root = serve(folder)
    page.goto(root + "latex/learn/side-by-side-figures/")
    page.wait_for_function("typeof window.courseSearch === 'function'")
    assert page.evaluate("courseSearch('%').then(r => r.length)")
    assert page.evaluate("[...document.images].every(i => i.complete && i.naturalWidth)")
    hrefs = page.locator("econ-reader .results a, econ-reader #library a").evaluate_all("a => a.map(x => x.href)")
    assert hrefs and all(h.startswith(root + "latex/") for h in hrefs), "prefix"
    other.shutdown()
    print("sub-path passed")

    # the home page still has the markers the hub rebuilds its cover from
    home = (SITE / "index.html").read_text()
    pair = home.index('<div class="course-pair">')
    assert pair < home.index('<div class="course-sheet">') < home.index('<h2 id="getting-started">')
    sheet = re.search(r'<div class="course-sheet">(.*?)</div>', home, re.S)[1]  # as the hub reads it
    assert "<img" in sheet and "<code>" in sheet, "the hub cover would lose part of the example"

    assert not errors, errors[:5]
    browser.close()
server.shutdown()
