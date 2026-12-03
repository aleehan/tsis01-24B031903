"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources.

The Markdown and CSV files in docs/ and ai/ are the working sources; the PDFs are generated
from them so both always say the same thing.

Usage:
    python tools/build_pdf.py ai        -> submission/03_AI_Evidence.pdf
    python tools/build_pdf.py report    -> submission/01_Report.pdf
    python tools/build_pdf.py all

Needs: Python package `markdown` (pip install markdown) and Microsoft Edge or Google Chrome
(used headless to print HTML to PDF). Nothing here is deployed to the website.
"""
from __future__ import annotations

import csv
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "submission"

BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "msedge", "google-chrome", "chromium", "chrome",
]

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
* { box-sizing: border-box; }
body { font: 10.5pt/1.5 "Segoe UI", "Noto Sans", Arial, sans-serif; color: #1d1b16; }
h1 { font-size: 20pt; margin: 0 0 6pt; }
h2 { font-size: 14pt; margin: 18pt 0 6pt; padding-bottom: 3pt; border-bottom: 1.5pt solid #1d1b16; }
h3 { font-size: 12pt; margin: 14pt 0 4pt; }
h4 { font-size: 11pt; margin: 12pt 0 4pt; }
p, li { orphans: 3; widows: 3; }
a { color: #b33a1b; text-decoration: none; overflow-wrap: anywhere; }
code { font: 9pt/1.4 Consolas, "Cascadia Mono", monospace; background: #f1ede3; padding: 0 2pt; overflow-wrap: anywhere; }
pre { background: #f6f3ec; border: 0.75pt solid #d8d2c4; padding: 6pt 8pt; white-space: pre-wrap; overflow-wrap: anywhere; font-size: 8.5pt; }
pre code { background: none; padding: 0; font-size: 8.5pt; }
blockquote { margin: 6pt 0; padding: 4pt 10pt; border-left: 3pt solid #e8683f; background: #fbf8f1; }
blockquote p { margin: 4pt 0; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 8.8pt; page-break-inside: auto; }
th, td { border: 0.75pt solid #bdb6a6; padding: 3pt 5pt; vertical-align: top; text-align: left; overflow-wrap: break-word; word-break: normal; hyphens: manual; }
th { background: #ece7da; }
tr { page-break-inside: avoid; }
img { max-width: 100%; }
figure { margin: 8pt 0; page-break-inside: avoid; }
figcaption { font-size: 9pt; color: #4a453b; }
img.diagram { width: 100%; max-height: 225mm; object-fit: contain; }
.diagrams figure + figure { page-break-before: always; }
.cover { page-break-after: always; padding-top: 60mm; }
.cover h1 { font-size: 26pt; }
.cover p { font-size: 12pt; margin: 4pt 0; }
.doc { page-break-before: always; }
.meta td:first-child { width: 22%; font-weight: 600; }
.toc li { margin: 2pt 0; }
"""


def find_browser() -> str:
    for b in BROWSERS:
        if Path(b).exists() or shutil.which(b):
            return b
    sys.exit("No Edge or Chrome found for printing to PDF")


def md_to_html(text: str, base: Path) -> str:
    """Markdown to HTML; local image links become absolute file URLs."""
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

    def fix(m: re.Match) -> str:
        src = m.group(1)
        if src.startswith(("http:", "https:", "data:", "file:")):
            return m.group(0)
        return f'src="{(base / src).resolve().as_uri()}"'

    return re.sub(r'src="([^"]+)"', fix, body)


def front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    _, meta, rest = text.split("---", 2)
    data = {}
    for line in meta.strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip()
    return data, rest.lstrip()


def csv_table(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    head = "".join(f"<th>{html.escape(c)}</th>" for c in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def print_pdf(html_text: str, out: Path) -> None:
    browser = find_browser()
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "doc.html"
        page.write_text(html_text, encoding="utf-8")
        out.parent.mkdir(exist_ok=True)
        subprocess.run(
            [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--user-data-dir={Path(tmp) / 'profile'}", "--no-first-run",
             "--allow-file-access-from-files", f"--print-to-pdf={out}", page.as_uri()],
            check=True, capture_output=True, timeout=180,
        )
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


def page(title: str, body: str) -> str:
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f"<style>{CSS}</style></head><body>{body}</body></html>")


# ---------------------------------------------------------------- AI evidence

def build_ai() -> None:
    files = sorted((ROOT / "ai").glob("exchange-*.md"))
    evaluation = (ROOT / "ai" / "evaluation.md")
    parts = [
        '<section class="cover"><h1>TSIS #01 — AI Evidence</h1>'
        "<p>Alikhan Murat · 24B031903 · Information Systems, KBTU</p>"
        "<p>Vibe-coding platform: Claude Code (Claude desktop app), model Claude Opus 5.5</p>"
        "<p>Website: https://24b031903.freedev.app/ · Repository: https://github.com/aleehan/tsis01-24B031903</p>"
        f"<p>{len(files)} exchanges with exact prompts, complete responses and my evaluation. "
        "Source files: <code>ai/exchange-NN.md</code>, <code>ai/evaluation.md</code>.</p></section>"
    ]
    if evaluation.exists():
        parts.append(md_to_html(evaluation.read_text(encoding="utf-8"), evaluation.parent))
    for f in files:
        meta, rest = front_matter(f.read_text(encoding="utf-8"))
        rows = "".join(f"<tr><td>{html.escape(k)}</td><td>{html.escape(v)}</td></tr>" for k, v in meta.items())
        parts.append(
            f'<section class="doc"><h1>Exchange {html.escape(meta.get("id", f.stem))}: {html.escape(meta.get("stage", ""))}</h1>'
            f'<table class="meta">{rows}<tr><td>source</td><td><code>ai/{f.name}</code></td></tr></table>'
            f"{md_to_html(rest, f.parent)}</section>"
        )
    print_pdf(page("TSIS #01 AI Evidence — Alikhan Murat", "".join(parts)), OUT / "03_AI_Evidence.pdf")


# ---------------------------------------------------------------- report

REPORT_DOCS = [
    ("01_requirements.md", "T1 Requirements baseline and Agile plan"),
    ("02_content_privacy.md", "T2 Content, privacy and ethics"),
    ("03_design.md", "T3 Software design and UML"),
    ("04_testing.md", "T6 Testing, security and quality"),
    ("05_ai_review.md", "T7 AI workflow and agentic review"),
    ("06_deployment.md", "T8 Deployment and launch"),
    ("08_checkpoints.md", "Supervision checkpoints"),
    ("07_reflection.md", "Reflection"),
]

DIAGRAMS = [
    ("sitemap", "Sitemap (Mermaid flowchart, source docs/diagrams/sitemap.mmd)"),
    ("sequence-language-switch", "Sequence diagram: language switching (docs/diagrams/sequence-language-switch.mmd)"),
    ("class-components", "Class / component diagram (docs/diagrams/class-components.mmd)"),
    ("wireframe-desktop", "Low-fidelity wireframe, desktop (docs/diagrams/wireframe-desktop.svg)"),
    ("wireframe-mobile", "Low-fidelity wireframes, mobile (docs/diagrams/wireframe-mobile.svg)"),
]

SCREENSHOTS = [
    ("deployed-desktop-kk.jpg", "Live site, desktop, Kazakh"),
    ("deployed-mobile-375-kk.jpg", "Live site, 375 px, Kazakh"),
    ("deployed-404.jpg", "Live 404 page"),
    ("local-desktop-en.jpg", "Iteration 1 design (night terminal), local"),
    ("pixel-mobile-activities-kk.jpg", "Iteration 2 design, activities section"),
    ("review-d08-nav-overflow-880-ru.png", "Defect D-08 found while verifying review fix R-05"),
    ("deployed-telegram-no-preview.png", "T-39: Telegram shows no link preview (host limitation)"),
]


def diagram_html(stem: str) -> str:
    rendered = DOCS / "diagrams" / "rendered" / f"{stem}.svg"
    source = DOCS / "diagrams" / f"{stem}.svg"
    for p in (rendered, source):
        if p.exists():
            return f'<img class="diagram" src="{p.resolve().as_uri()}" alt="{html.escape(stem)}">'
    mmd = DOCS / "diagrams" / f"{stem}.mmd"
    return f"<pre><code>{html.escape(mmd.read_text(encoding='utf-8'))}</code></pre>"


def build_report() -> None:
    toc = "".join(f"<li>{html.escape(t)}</li>" for _, t in REPORT_DOCS)
    parts = [
        '<section class="cover"><h1>TSIS #01 — Vibe-Coded Personal Website</h1>'
        "<p><b>Report</b></p>"
        "<p>Alikhan Murat · Student ID 24B031903 · Group Thu, 14 - 17</p>"
        "<p>Software Engineering, KBTU · December 2026</p>"
        "<p>Website: https://24b031903.freedev.app/</p>"
        "<p>Repository: https://github.com/aleehan/tsis01-24B031903 (release tag v1.0)</p>"
        "<p>Vibe-coding platform: Claude Code (Claude desktop app), model Claude Opus 5.5</p>"
        f'<h3>Contents</h3><ol class="toc">{toc}<li>Appendix A: requirements.csv</li>'
        "<li>Appendix B: tests.csv</li><li>Appendix C: diagrams and wireframes</li>"
        "<li>Appendix D: screenshots</li></ol></section>"
    ]
    for name, _ in REPORT_DOCS:
        f = DOCS / name
        parts.append(f'<section class="doc">{md_to_html(f.read_text(encoding="utf-8"), f.parent)}</section>')
    parts.append('<section class="doc"><h1>Appendix A: requirements.csv</h1>' + csv_table(DOCS / "requirements.csv") + "</section>")
    parts.append('<section class="doc"><h1>Appendix B: tests.csv</h1>' + csv_table(DOCS / "tests.csv") + "</section>")
    figs = "".join(f"<figure>{diagram_html(s)}<figcaption>{html.escape(c)}</figcaption></figure>" for s, c in DIAGRAMS)
    parts.append(f'<section class="doc diagrams"><h1>Appendix C: diagrams and wireframes</h1>{figs}</section>')
    shots = "".join(
        f'<figure><img src="{(DOCS / "evidence" / f).resolve().as_uri()}" alt="{html.escape(c)}" style="max-height:120mm">'
        f"<figcaption>{html.escape(c)} (docs/evidence/{f})</figcaption></figure>"
        for f, c in SCREENSHOTS if (DOCS / "evidence" / f).exists()
    )
    parts.append(f'<section class="doc"><h1>Appendix D: screenshots</h1>{shots}</section>')
    print_pdf(page("TSIS #01 Report — Alikhan Murat", "".join(parts)), OUT / "01_Report.pdf")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("ai", "all"):
        build_ai()
    if what in ("report", "all"):
        build_report()
