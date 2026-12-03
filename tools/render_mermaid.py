"""Render docs/diagrams/*.mmd to docs/diagrams/rendered/*.svg with mermaid.js in headless Edge.

Usage: python tools/render_mermaid.py <path to mermaid.min.js>
(get it with `npm install mermaid@11` in any scratch folder; it is not part of this repository).
The rendered SVGs are used by tools/build_pdf.py for Appendix C of the report.
"""
import html, json, re, subprocess, sys, tempfile
from pathlib import Path

repo = Path(__file__).resolve().parent.parent
here = Path(tempfile.mkdtemp())
lib = Path(sys.argv[1]).resolve().as_uri()
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
out_dir = repo / "docs/diagrams/rendered"
out_dir.mkdir(exist_ok=True)

for mmd in sorted((repo / "docs/diagrams").glob("*.mmd")):
    src = mmd.read_text(encoding="utf-8")
    page = here / f"{mmd.stem}.html"
    page.write_text(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><script src="{lib}"></script></head><body>
<pre id="out"></pre>
<script>
mermaid.initialize({{ startOnLoad: false, theme: "neutral", securityLevel: "strict", htmlLabels: false, flowchart: {{ htmlLabels: false }}, fontFamily: "Segoe UI, Arial, sans-serif" }});
mermaid.render("d", {json.dumps(src)}).then(r => {{ document.getElementById("out").textContent = r.svg; }})
  .catch(e => {{ document.getElementById("out").textContent = "ERROR " + e; }});
</script></body></html>""", encoding="utf-8")
    res = subprocess.run([edge, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", f"--user-data-dir={here / 'profile'}", "--no-first-run",
                          "--virtual-time-budget=8000", "--dump-dom", page.as_uri()],
                         capture_output=True, text=True, encoding="utf-8", timeout=120)
    m = re.search(r'<pre id="out">(.*?)</pre>', res.stdout, re.S)
    svg = html.unescape(m.group(1)) if m else ""
    if not svg.startswith("<svg"):
        print("FAILED", mmd.name, svg[:200] or res.stderr[:300]); continue
    (out_dir / f"{mmd.stem}.svg").write_text(svg, encoding="utf-8")
    print("rendered", mmd.name, len(svg), "bytes")
