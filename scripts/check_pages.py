"""Check the built site locally with Playwright and capture review images."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

out = Path("previews")
out.mkdir(exist_ok=True)
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory="site"))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    page = browser.new_page()
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    for width in (390, 1440, 320, 768):
        page.set_viewport_size({"width": width, "height": 940})
        for path in ("", "first-document", "insert-a-figure", "go-deeper", "templates",
                     "write-a-paragraph", "read-an-equation", "read-a-table", "cite-a-paper",
                     "review-your-paper", "resources", "learn", "learn/troubleshooting"):
            assert page.goto(base + (path + "/" if path else "")).ok
            page.locator("article h1").first.wait_for()
            page.evaluate("document.fonts.ready")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, path)
            assert not page.locator("article img:not([alt]), article img[alt='']").count()
            if not path:
                assert page.locator("article .md-button--primary").inner_text().startswith("See your first PDF")
            if path == "first-document":
                assert page.locator("article pre").count() >= 3
            if width in (390, 1440) and path in ("", "first-document", "insert-a-figure", "go-deeper"):
                page.screenshot(path=out / f"{path or 'home'}-{width}.png", full_page=True)
        print(width, "passed")
    page.emulate_media(color_scheme="dark")
    page.goto(base + "first-document/")
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement !== document.body")
    page.screenshot(path=out / "keyboard-dark.png")
    browser.close()
server.shutdown()
