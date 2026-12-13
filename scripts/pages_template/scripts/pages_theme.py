"""Render the shared Pages document and translation control for site builders."""

from html import escape
from pathlib import Path
from string import Template

THEME = Path(__file__).resolve().parents[1] / "theme"
DOCUMENT = Template((THEME / "document.html").read_text(encoding="utf-8"))


def document(lang, head, body, *, body_attributes=None):
    attributes = "".join(
        f' {name}="{escape(value, quote=True)}"'
        for name, value in (body_attributes or {}).items()
    )
    return DOCUMENT.substitute(
        lang=escape(lang, quote=True),
        head=head.strip(),
        body=body.strip(),
        body_attributes=attributes,
    )


def translation(script, *, label="Translate page", help_text="Use your browser’s Translate option",
                preferred="", protected_pattern=""):
    return (
        '<div class="gtranslate_wrapper notranslate" translate="no"'
        f' data-label="{escape(label, quote=True)}"'
        f' data-preferred="{escape(preferred, quote=True)}"'
        f' data-protected-pattern="{escape(protected_pattern, quote=True)}"></div>'
        f'<span class="translation-help">{escape(help_text)}</span>'
        f'<script defer src="{escape(script, quote=True)}"></script>'
        '<script defer src="https://cdn.gtranslate.net/widgets/latest/globe.js"></script>'
    )
