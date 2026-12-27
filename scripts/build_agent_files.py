#!/usr/bin/env python3
"""Regenerate the Markdown copies of the resume and projects pages.

AI agents read these instead of the HTML. Run this after editing
resume/index.html or projects/index.html, and commit the result:

    python3 scripts/build_agent_files.py

Uses only the standard library.
"""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

SITE = "https://sajadabvi.github.io"
ROOT = Path(__file__).resolve().parent.parent
PAGES = ["resume", "projects"]

HEADINGS = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### "}
BLOCKS = {"p", "div", "ul", "ol", "figure", "section"}
SKIP = {"script", "style", "svg", "button", "form"}
MARKS = {"strong": "**", "b": "**", "em": "*", "i": "*", "code": "`"}


class MarkdownExtractor(HTMLParser):
    """Convert the contents of <main> to Markdown."""

    def __init__(self, page_url):
        super().__init__(convert_charrefs=True)
        self.page_url = page_url
        self.blocks = []
        self.text = ""
        self.prefix = ""
        self.in_main = False
        self.skip_depth = 0
        self.hrefs = []

    def flush(self):
        text = re.sub(r"[ \t\r\n\xa0]+", " ", self.text).strip()
        if text:
            self.blocks.append(self.prefix + text)
        self.text = ""
        self.prefix = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "main":
            self.in_main = True
        if not self.in_main:
            return
        if tag in SKIP or "project-toggle" in (attrs.get("class") or ""):
            self.skip_depth += 1
        elif self.skip_depth:
            if tag == "span":
                self.skip_depth += 1
        elif tag in HEADINGS:
            self.flush()
            self.prefix = HEADINGS[tag]
        elif tag == "li":
            self.flush()
            self.prefix = "- "
        elif tag in BLOCKS:
            if self.text.strip():
                self.flush()
        elif tag == "br":
            self.text += " "
        elif tag in MARKS:
            self.open_mark(MARKS[tag])
        elif tag == "sup":
            self.text += "^"
        elif tag == "sub":
            self.text += "_"
        elif tag == "a":
            self.hrefs.append(urljoin(self.page_url, attrs.get("href") or ""))
            self.text += "["

    def open_mark(self, mark):
        self.text += mark

    def close_mark(self, mark):
        # "**Label: **text" is not valid emphasis, so move the space outside.
        stripped = self.text.rstrip()
        self.text = stripped + mark + (" " if stripped != self.text else "")

    def handle_endtag(self, tag):
        if tag == "main":
            self.flush()
            self.in_main = False
        if not self.in_main:
            return
        if self.skip_depth:
            if tag in SKIP or tag == "span":
                self.skip_depth -= 1
        elif tag in HEADINGS or tag == "li" or tag in BLOCKS:
            self.flush()
        elif tag in MARKS:
            self.close_mark(MARKS[tag])
        elif tag == "a":
            self.text += f"]({self.hrefs.pop()}) "

    def handle_data(self, data):
        if self.in_main and not self.skip_depth:
            if self.text.endswith(") ") and data[:1] in ".,;:)":
                self.text = self.text[:-1]
            self.text += data

    def markdown(self):
        out = ""
        previous = ""
        for block in self.blocks:
            both_items = block.startswith("- ") and previous.startswith("- ")
            out += ("\n" if both_items else "\n\n") + block
            previous = block
        return out.strip()


def main():
    for page in PAGES:
        url = f"{SITE}/{page}/"
        parser = MarkdownExtractor(url)
        parser.feed((ROOT / page / "index.html").read_text(encoding="utf-8"))
        body = parser.markdown()
        title, _, rest = body.partition("\n\n")
        text = (
            f"# Sajad Abavisani: {title.lstrip('# ')}\n\n"
            f"Markdown copy of {url}. Overview for AI agents: {SITE}/llms.txt\n\n"
            f"{rest}\n"
        )
        target = ROOT / page / "index.md"
        target.write_text(text, encoding="utf-8")
        print(f"wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
