import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_site import check  # noqa: E402

GOOD = ('<!doctype html><html><head><title>T</title>'
        '<meta name="viewport" content="width=device-width"></head>'
        '<body><a href="b.html">b</a><a href="https://x.org">x</a><a href="#top">t</a>'
        '<script src="config.js"></script></body></html>')


def site(tmp_path, pages):
    for name, html in pages.items():
        (tmp_path / name).write_text(html, encoding="utf-8")
    return tmp_path


def test_clean_site_has_no_problems(tmp_path):
    root = site(tmp_path, {"a.html": GOOD, "b.html": GOOD.replace("b.html", "a.html"),
                           "config.js": ""})
    assert check(root) == []


def test_broken_internal_link_reported(tmp_path):
    root = site(tmp_path, {"a.html": GOOD.replace("b.html", "missing.html"), "config.js": ""})
    assert any("missing.html" in p for p in check(root))


def test_missing_title_and_viewport_reported(tmp_path):
    root = site(tmp_path, {"a.html": "<html><body>hi</body></html>"})
    problems = check(root)
    assert any("<title>" in p for p in problems) and any("viewport" in p for p in problems)


def test_todo_reported(tmp_path):
    root = site(tmp_path, {"a.html": GOOD.replace("<body>", "<body>TODO "), "b.html": GOOD,
                           "config.js": ""})
    assert any("TODO" in p for p in check(root))
