"""Check econ101.catalog.json against the built site."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"overview", "lesson", "topic", "reference", "error", "example", "glossary"}
LEVELS = {"beginner", "intermediate", "advanced", "all"}


def check(site=ROOT / "site"):
    data = json.loads((ROOT / "econ101.catalog.json").read_text())
    assert data["schema"] == 1 and data["tool"] == "latex"
    items = {i["id"]: i for i in data["items"]}
    assert len(items) == len(data["items"]), "duplicate id"
    assert len({i["path"] for i in data["items"]}) == len(items), "duplicate path"
    for key, item in items.items():
        assert re.fullmatch(r"latex\.[a-z0-9]+(-[a-z0-9]+)*", key), key
        assert item["kind"] in KINDS and item["level"] in LEVELS and item["title"] and item["summary"], key
        for ref in item["requires"] + item["related"]:
            assert ref in items and ref != key, (key, ref)
        page, _, anchor = item["path"].partition("#")
        assert page == "index.html" or page.endswith("/"), (key, "path")
        target = site / (page if page.endswith(".html") else page + "index.html")
        assert target.is_file(), (key, "missing page", page)
        if anchor:
            assert target.read_text().count('id="%s"' % anchor) == 1, (key, "missing anchor", anchor)
    assert set(data["paths"]) == {"quick", "beginner", "intermediate", "advanced", "examples", "templates", "reference"}
    for name, ids in data["paths"].items():
        assert ids and len(ids) == len(set(ids)) and all(i in items for i in ids), name
    print("Catalog passed:", len(items), "items")


if __name__ == "__main__":
    check()
