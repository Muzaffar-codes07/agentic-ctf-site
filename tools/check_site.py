"""Site check: internal links resolve, every page has <title> and a viewport meta,
no page says TODO.  Usage: python tools/check_site.py  (exit 1 on any problem)"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = re.compile(r'(?:href|src)="([^"]+)"')


def check(root: Path) -> list[str]:
    problems = []
    for page in sorted(root.glob("*.html")):
        html = page.read_text(encoding="utf-8")
        if "<title>" not in html:
            problems.append(f"{page.name}: missing <title>")
        if 'name="viewport"' not in html:
            problems.append(f"{page.name}: missing viewport meta")
        if "TODO" in html:
            problems.append(f"{page.name}: contains TODO")
        for ref in REF.findall(html):
            if re.match(r"^(https?:|mailto:|#|data:)", ref):
                continue
            target = ref.split("#")[0].split("?")[0]
            if target and not (root / target).exists():
                problems.append(f"{page.name}: broken link {ref}")
    return problems


def main() -> int:
    problems = check(ROOT)
    for p in problems:
        print(p)
    pages = len(list(ROOT.glob("*.html")))
    print(f"{'OK' if not problems else 'FAILED'}: {pages} pages, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
