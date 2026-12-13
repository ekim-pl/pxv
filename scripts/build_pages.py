"""Build the PXV landing page and prepare the CLI-generated guides for GitHub Pages."""

import argparse
import re
import shutil
from pathlib import Path

from pages_template.scripts.pages_theme import THEME, document, translation

ROOT = Path(__file__).resolve().parents[1]


def build(folder, repository):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError("Invalid repository name")
    shutil.copyfile(ROOT / "site/style.css", folder / "style.css")
    shutil.copyfile(ROOT / "assets/logo.svg", folder / "logo.svg")
    shutil.copyfile(THEME / "assets/translate.js", folder / "translate.js")
    shared_styles = (THEME / "assets/translate.css").read_text(encoding="utf-8")
    project_styles = (ROOT / "site/header.css").read_text(encoding="utf-8")
    (folder / "translate.css").write_text(shared_styles + project_styles, encoding="utf-8")

    source = (ROOT / "site/index.html").read_text(encoding="utf-8")
    source = source.replace("__REPO__", f"https://github.com/{repository}")
    head = source.split("<head>", 1)[1].split("</head>", 1)[0]
    body = source.split("<body>", 1)[1].split("</body>", 1)[0]
    body = body.replace("<!-- pages-translation -->", translation("translate.js"), 1)
    (folder / "index.html").write_text(document("en", head, body), encoding="utf-8")

    guides = folder / "guides"
    for edition in (*guides.glob("*-pl.html"), *guides.glob("source/markdown/*-pl.md")):
        edition.unlink()
    shutil.rmtree(guides / "qa")

    tag = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-V8T41D6M27"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-V8T41D6M27');</script>"""
    widget_assets = '<link rel="stylesheet" href="../translate.css">'
    widget = (
        '<header class="translation-control guide-translation">'
        + translation("../translate.js")
        + '</header>'
    )
    for page in sorted(folder.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        assert '<html lang="en">' in html and "</head>" in html, page
        head = tag
        if page.parent == guides:
            head = widget_assets + head
            guide_type = " guide-index" if page.name == "index.html" else ""
            html, count = re.subn(
                r"<body\b[^>]*>",
                lambda match: match[0] + f'<div class="pages-guide{guide_type}">' + widget,
                html,
                count=1,
            )
            assert count == 1, page
            html = html.replace("</body>", "</div></body>", 1)
        if page == guides / "index.html":
            html = re.sub(r'<li>[^<]+\(PL\): .*?</li>', '', html)
            html = html.replace(" in English and Polish", "")
            assert not re.search(r'href="[^"]+-pl\.(html|md)"', html), page
        if 'http-equiv="Content-Security-Policy"' in html:
            html = html.replace(
                "default-src 'none'; style-src 'unsafe-inline'; img-src file: data:; font-src file: data:",
                "default-src 'none'; "
                "script-src 'self' 'sha256-0w4V75Yea9sqiKictsyQXv+YjXV9ZgkKcztN4EQJImg=' https://www.googletagmanager.com https://cdn.gtranslate.net; "
                "connect-src https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com https://translate-pa.googleapis.com; "
                "style-src 'self' 'unsafe-inline'; img-src 'self' data: https://cdn.gtranslate.net; font-src 'self' data:",
                1,
            )
        page.write_text(html.replace("</head>", head + "</head>", 1), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="directory containing the generated guides")
    parser.add_argument("repository", help="GitHub repository in owner/name form")
    args = parser.parse_args()
    build(args.output, args.repository)
