"""Check the built site. Standard library only. Run: python3 tools/check.py [--publish]"""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

OUT = Path(__file__).resolve().parent.parent / "public"
ROOT_PATH = json.loads((OUT.parent / "site.json").read_text(encoding="utf-8"))["path"]
errors = []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path, self.ids, self.links, self.h1 = path, set(), [], 0
        self.html = path.read_text(encoding="utf-8")
        self.feed(self.html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                self.error(f"duplicate id {attrs['id']}")
            self.ids.add(attrs["id"])
        self.h1 += tag == "h1"
        if tag == "img" and "alt" not in attrs:
            self.error(f"image without alt: {attrs.get('src')}")
        if tag == "script" and "src" not in attrs and attrs.get("type") != "application/ld+json" or "style" in attrs:
            self.error(f"inline script or style, blocked by the security policy: <{tag}>")
        if tag in ("iframe", "form"):
            self.error(f"<{tag}> is not allowed")
        for name in ("href", "src"):
            if name in attrs and attrs.get("rel") != "canonical":
                self.links.append(attrs[name])
                if urlsplit(attrs[name]).scheme and tag != "a":
                    self.error(f"external resource: {attrs[name]}")

    def error(self, message):
        errors.append(f"{self.path.relative_to(OUT)}: {message}")


pages = {path: Page(path) for path in sorted(OUT.rglob("*.html"))}
if not pages:
    sys.exit("No page found: run tools/build.py first")
for path, page in pages.items():
    if page.h1 != 1:
        page.error(f"{page.h1} h1 headings instead of 1")
    if "\u2014" in page.html:
        page.error("em dash")
    if "--publish" in sys.argv and "[à compléter" in page.html:
        page.error("field left to fill")
    for link in page.links:
        parts = urlsplit(link)
        if parts.scheme:
            continue
        base, link_path = path.parent, unquote(parts.path)
        if link_path.startswith(ROOT_PATH):
            base, link_path = OUT, link_path.removeprefix(ROOT_PATH)
        target = (base / link_path).resolve() if parts.path else path
        if not target.is_file():
            page.error(f"broken link: {link}")
        elif parts.fragment and target in pages and parts.fragment not in pages[target].ids:
            page.error(f"missing anchor: {link}")
print("\n".join(errors) or f"{len(pages)} pages checked, no error")
sys.exit(bool(errors))
