# TSIS #01 personal website

One-page personal website in Kazakh, Russian and English, built through a documented AI-assisted ("vibe-coding") workflow for the Software Engineering course at KBTU.

## Student

Alikhan Murat, Information Systems, KBTU, student ID 24B031903.

## Links

- Website: https://24b031903.freedev.app/
- Repository: https://github.com/aleehan/tsis01-24B031903
- AI tool used: Claude Code (desktop app), model Claude Opus 5.5

## Scope

The site presents education (KBTU, Information Systems; School No. 156, Almaty), completed subjects, activities and achievements, projects, future plans, contact links and a privacy statement, with a language switch on the page. Out of scope: login, contact form, blog, analytics, cookies. Full requirements: [`docs/01_requirements.md`](docs/01_requirements.md).

## How to run

No build step and no dependencies.

```powershell
python -m http.server 8080 --bind 127.0.0.1 --directory src
```

Then open http://127.0.0.1:8080/ and stop the server with Ctrl+C. A plain double-click on `src/index.html` also works (English, Russian and Kazakh switch; sprites are inlined so they show on `file://` too).

Checks:

```powershell
node tools/check.mjs
```

Submission PDFs (need `pip install markdown` and Microsoft Edge or Chrome):

```powershell
python tools/build_pdf.py all
```

Deploy: upload the **contents** of `src/` (including the hidden `.htaccess`) into `htdocs/` on InfinityFree with the File Manager or FTP. See [`docs/06_deployment.md`](docs/06_deployment.md).

## Repository map

```
README.md              this file
AGENTS.md              instructions for AI coding agents
LICENSES.md            sources and licences of every reused item
submission.json        submission data (committed in the root before tag v1.0, not attached to the form)
src/                   website, uploaded to htdocs as is
  index.html           page with English fallback text
  404.html             error page
  .htaccess            HTTPS redirect, security headers
  css/style.css        styles
  fonts/               Tiny5 pixel font (WOFF2 subset) + OFL licence
  js/content.js        all text in kk / ru / en
  js/app.js            language switch, mobile menu
  img/                 portrait, pixel avatar
tools/check.mjs        static checks (Node, no packages)
tools/sprites.py       pixel sprites as text grids -> inlined into src/index.html
tools/build_pdf.py     builds submission/01_Report.pdf and 03_AI_Evidence.pdf from docs/ and ai/
tools/render_mermaid.py  renders docs/diagrams/*.mmd to docs/diagrams/rendered/*.svg
docs/                  T1-T8 documents, requirements.csv, tests.csv
  diagrams/            Mermaid sources, sitemap, wireframes (SVG)
  evidence/            initial prompt, first output, screenshots
ai/                    AI exchanges (prompt + response + evaluation)
submission/            PDF report, AI evidence, demo, presentation
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
