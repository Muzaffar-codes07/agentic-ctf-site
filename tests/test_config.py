"""config.js holds every outside link. A live platformUrl turns on the Register buttons."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIVE_URL = "https://ctf-web-744436426679.asia-south1.run.app"


def setting(name):
    text = (ROOT / "config.js").read_text(encoding="utf-8")
    match = re.search(rf'^\s*{name}:\s*"([^"]*)",', text, re.M)
    assert match, f"{name} not found in config.js"
    return match.group(1)


def test_platform_url_is_the_live_platform():
    assert setting("platformUrl") == LIVE_URL


def test_help_group_is_empty_or_a_whatsapp_invite():
    url = setting("helpGroupUrl")
    assert url == "" or url.startswith("https://chat.whatsapp.com/"), url


def test_register_buttons_use_the_platform_link():
    for name in ("index.html", "setup.html"):
        assert 'data-link="platform"' in (ROOT / name).read_text(encoding="utf-8"), name
