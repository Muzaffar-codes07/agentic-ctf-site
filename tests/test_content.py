"""The setup guide must match what the starter repo's check script really says and needs."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def test_python_floor_is_3_11_everywhere():
    for name in ("setup.html", "faq.html", "index.html"):
        assert "3.10" not in page(name), name
    assert "Python 3.11 or newer" in page("setup.html")


def test_windows_command_works_under_default_execution_policy():
    assert r"powershell -ExecutionPolicy Bypass -File .\check.ps1 24B81A05MA K7Q2XM" in page("setup.html")


PAGES = ("index.html", "setup.html", "rules.html", "faq.html", "preread.html", "privacy.html")


def test_every_page_links_the_privacy_policy():
    # Google's consent screen needs a public privacy policy URL to publish the sign-in app.
    for name in PAGES:
        assert 'href="privacy.html"' in page(name), name


def test_privacy_policy_lists_everything_registration_collects():
    text = page("privacy.html")
    for field in ("email", "name", "roll number", "year", "branch", "API key", "30 days"):
        assert field in text, field


def test_fix_table_covers_new_failure_messages():
    setup = page("setup.html")
    for text in ("model not available", "unexpected reply", "update this folder"):
        assert text in setup, text


def test_eligibility_says_regular_entry_only():
    # Registration accepts only B81A roll numbers (no lateral entry), so the public
    # eligibility text must say so before anyone signs in.
    for name in ("index.html", "faq.html"):
        text = page(name)
        assert "B81A" in text, name
        assert "lateral entry" in text.lower(), name
