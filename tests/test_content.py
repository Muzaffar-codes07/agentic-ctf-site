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


def test_eligibility_is_2nd_and_3rd_years_regular_entry_only():
    # Decided Dec 9: 2nd and 3rd years, any branch. Registration accepts only B81A
    # roll numbers (no lateral entry), so the public text must say so before sign-in.
    for name in ("index.html", "faq.html"):
        text = page(name)
        assert "2nd and 3rd year" in text, name
        assert "any branch" in text, name
        assert "B81A" in text, name
        assert "lateral entry" in text.lower(), name
        assert "4th year" not in text and "allied branches" not in text, name


def test_event_dates_are_jan_5_to_7_2027_on_every_page():
    # Postponed from Dec 22-23: Jan 5 and 6 are teaching days, Jan 7 is the arena and awards.
    for name in PAGES:
        text = page(name)
        assert "Jan 5–7, 2027" in text, name
        assert "three-day" in text, name
        for stale in ("Dec 22", "22 and", "two-day"):
            assert stale not in text, (name, stale)
    assert "Tuesday 5 to Thursday 7 January 2027" in page("index.html")


def test_setup_deadline_is_saturday_2_january():
    # Registration opens Dec 21, so the setup-verified deadline follows it.
    for name in ("index.html", "setup.html", "faq.html"):
        text = page(name)
        assert "Saturday 2 January" in text, name
        assert "20 December" not in text, name


def test_arena_is_day_3():
    index = page("index.html")
    assert "Day 3: the arena and awards" in index
    assert "Day 2: build your team's agent" in index
    assert "Day 2: the arena" not in index
    assert "only on Day 2" not in page("faq.html")
