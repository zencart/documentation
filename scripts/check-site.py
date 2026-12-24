#!/usr/bin/env python3
"""Check the deployed site's important HTML, Markdown and discovery outputs."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree

site = Path(sys.argv[1] if len(sys.argv) > 1 else "public")


def read(path):
    file = site / path
    if not file.is_file():
        raise AssertionError(f"Missing output: {file}")
    return file.read_text(encoding="utf-8")


def contains(path, *expected):
    text = read(path)
    for value in expected:
        if value not in text:
            raise AssertionError(f"{path} does not contain {value!r}")
    return text


def check_robots(page, directive, path):
    robots = re.findall(r'<meta\s+name="robots"\s+content="([^"]+)"\s*/?>', page, re.IGNORECASE)
    assert robots == [directive], f"Unexpected robots directives in {path}: {robots}"


class HeadLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.in_head = False

    def handle_starttag(self, tag, attrs):
        if tag == "head":
            self.in_head = True
        elif self.in_head and tag == "link":
            self.links.append(dict(attrs))

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False


def check_font_loading(path):
    parser = HeadLinks()
    parser.feed(read(path))
    links = parser.links
    font_url = "https://fonts.googleapis.com/css?family=Open+Sans:300,300i,400,400i,700,700i&display=swap"
    font_stylesheets = [link for link in links if link.get("href", "").startswith("https://fonts.googleapis.com/css?")]
    assert len(font_stylesheets) == 1 and font_stylesheets[0].get("href") == font_url, f"Unexpected font stylesheet in {path}"
    assert font_stylesheets[0].get("rel") == "stylesheet" and "crossorigin" not in font_stylesheets[0], f"Unexpected font stylesheet mode in {path}"
    for origin, cors in (("https://fonts.googleapis.com", False), ("https://fonts.gstatic.com", True), ("https://cdn.jsdelivr.net", False)):
        hints = [link for link in links if link.get("rel") == "preconnect" and link.get("href") == origin]
        assert len(hints) == 1 and ("crossorigin" in hints[0]) == cors, f"Unexpected preconnect for {origin} in {path}"
    main = [link for link in links if link.get("rel") == "stylesheet" and re.search(r"/scss/main(?:\.min\.[^.]+)?\.css$", urlparse(link.get("href", "")).path)]
    assert len(main) == 1, f"Unexpected main stylesheet in {path}"
    css = read(unquote(urlparse(main[0]["href"]).path).lstrip("/"))
    assert "fonts.googleapis.com" not in css, "Main stylesheet still imports Google Fonts"
    assert re.search(r'--bs-font-sans-serif:\s*["\']Open Sans["\']', css), "Open Sans is absent from the font stack"


index = contains("llms.txt", "/user/index.md", "/dev/index.md", "/release/index.md")
links = re.findall(r"\]\((https://docs\.zen-cart\.com/[^)]*)\)", index)
assert len(links) > 20, "The agent index has too few section links"
for link in links:
    path = unquote(urlparse(link).path).lstrip("/")
    if not path or path.endswith("/"):
        path += "index.html"
    assert (site / path).is_file(), f"Broken agent index link: {link}"

html = contains("dev/testing/index.html", 'type="text/markdown"', 'rel="describedby"', "v3.x (master)", "v2.x")
assert 'class="td-view-markdown"' not in html, "Markdown link should not displace the page title"
assert "docsearch" in html.lower(), "Algolia search is absent"
for path in ("index.html", "user/index.html", "dev/testing/index.html"):
    check_font_loading(path)
testing = contains("dev/testing/index.md", "v3.x (master)", "v2.x", "```bash", "composer install", "End of v3.x (master) content.")
assert "&lt;p&gt;" not in testing, "Tab content was escaped as HTML"
contains("dev/plugins/help/index.md", "Technical")
contains("user/admin_pages/configuration/all/index.md", "STORE_NAME", "STORE_OWNER")
contains("dev/release/version_stamping/index.md", "/dev/release/release_log/")
for path in ("index.html", "user/index.html", "dev/index.html", "release/index.html", "dev/index.md", "user/index.md", "release/index.md", "robots.txt"):
    read(path)
for path in ("index.xml", "dev/index.xml", "user/index.xml", "sitemap.xml"):
    ElementTree.parse(site / path)
for source in Path("content/release").glob("*.html"):
    page = read("release/" + source.name)
    assert 'class="release-legacy"' in page and "td-navbar" in page, f"Missing release layout: {source.name}"
    assert page.lower().count("<!doctype") == 1, f"Nested HTML document: {source.name}"
    check_robots(page, "noindex, nofollow", source.name)
for source in Path("content/release").glob("archive_*/*.html"):
    page = read(f"release/{source.parent.name}/{source.stem}/index.html")
    assert 'class="release-legacy"' in page and page.lower().count("<!doctype") == 1, f"Invalid archive layout: {source.name}"
    check_robots(page, "noindex, nofollow", source.name)
check_robots(read("release/whatsnew_2.3.0/index.html"), "index, follow", "Markdown release page")
print(f"Site checks passed: {len(links)} agent index links, discovery, Markdown, HTML, XML and release layouts")
