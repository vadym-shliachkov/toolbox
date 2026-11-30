"""Check an HTML email for things that break when pasted into Spark or opened in Gmail/Outlook.

Usage: python lint_email.py email.html
Exit code 1 if any ERROR is found; WARNINGs are advisory.
"""
import re
import sys
from html.parser import HTMLParser

BAD_TAGS = {"script", "style", "link", "form", "input", "video", "audio", "svg", "iframe", "object", "embed"}
BAD_CSS = [
    (r"display\s*:\s*(flex|grid|inline-flex)", "flex/grid layout (use tables)"),
    (r"(^|;)\s*float\s*:", "float (use table cells)"),
    (r"(^|;)\s*position\s*:", "position (not supported)"),
    (r"background-image\s*:|background\s*:[^;]*url\(", "CSS background image"),
    (r"@import|@font-face", "web font / import"),
    (r"var\(--", "CSS variables"),
]


class Linter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.errors, self.warnings = [], []
        self.text_chars = 0

    def err(self, msg):
        self.errors.append(f"line {self.getpos()[0]}: {msg}")

    def warn(self, msg):
        self.warnings.append(f"line {self.getpos()[0]}: {msg}")

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in BAD_TAGS:
            self.err(f"<{tag}> is stripped or unsupported in email")
        if "class" in a:
            self.err(f"class attribute on <{tag}> - classes are lost on paste; inline the style")
        style = a.get("style") or ""
        for pat, why in BAD_CSS:
            if re.search(pat, style, re.I):
                self.err(f"<{tag}> uses {why}")
        if re.search(r"#[0-9a-f]{3}\b(?![0-9a-f])", style, re.I):
            self.warn(f"<{tag}> uses 3-digit hex colour; prefer 6-digit")
        if tag == "img":
            src = a.get("src") or ""
            if not src.startswith("https://"):
                self.err(f"<img src=\"{src[:60]}\"> must be a public https:// URL")
            if "placehold.co" in src or "example.com" in src:
                self.warn(f"placeholder image: {src}")
            if a.get("alt") is None:
                self.err("<img> missing alt text")
            if not a.get("width"):
                self.warn("<img> missing width attribute")
        if tag == "a":
            href = a.get("href") or ""
            if not href:
                self.err("<a> without href")
            elif "example.com" in href or "LINK-HERE" in href:
                self.warn(f"placeholder link: {href}")
            elif not re.match(r"(https?:|mailto:|tel:)", href):
                self.err(f"link href must be absolute (https:, mailto:, tel:): {href[:60]}")
        if tag == "table" and "role" not in a:
            self.warn("<table> without role=\"presentation\"")
        if tag == "table" and a.get("width", "").isdigit() and int(a["width"]) > 640:
            self.warn(f"table width {a['width']}px is wider than ~600px")

    def handle_data(self, data):
        self.text_chars += len(data.strip())


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    html = open(sys.argv[1], encoding="utf-8").read()
    lint = Linter()
    lint.feed(html)
    size_kb = len(html.encode("utf-8")) / 1024
    if size_kb > 100:
        lint.warnings.append(f"file is {size_kb:.0f} KB; Gmail clips emails over ~102 KB")
    if lint.text_chars < 20:
        lint.errors.append("email has almost no text")
    for e in lint.errors:
        print("ERROR  ", e)
    for w in lint.warnings:
        print("WARNING", w)
    print(f"{len(lint.errors)} error(s), {len(lint.warnings)} warning(s), {size_kb:.1f} KB")
    sys.exit(1 if lint.errors else 0)


if __name__ == "__main__":
    main()
