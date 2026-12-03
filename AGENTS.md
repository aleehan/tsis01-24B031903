# Agent instructions

Read this before changing anything in the repository.

## Scope

- One static page (`src/index.html`) about Alikhan Murat, Information Systems student at KBTU, in Kazakh (`kk`), Russian (`ru`) and English (`en`), plus `src/404.html`.
- Hosting: InfinityFree free plan, static files only. No Node, no build step, no database, no server code.
- Do not add: login, forms, analytics, cookies, third-party scripts, CDN fonts, frameworks or npm packages.
- Never invent facts. Every statement on the page must come from the author. If something is missing, ask instead of writing it.

## Commands

| Task | Command |
| --- | --- |
| Run locally | `python -m http.server 8080 --bind 127.0.0.1 --directory src` |
| Static checks | `node tools/check.mjs` (must print "All checks passed") |
| Rebuild sprites | `python tools/sprites.py` (rewrites the block between `sprites:start` / `sprites:end` in `src/index.html`) |
| Submission PDFs | `python tools/build_pdf.py all` (after any change in `docs/` or `ai/`, so PDFs and sources say the same) |
| Diagram images | `python tools/render_mermaid.py <path to mermaid.min.js>` |
| Release | `git tag v1.0` then `git push origin v1.0` |

## Conventions

- **Text lives in `src/js/content.js`.** Add a key to all three languages at once. The English value must also be the text inside the matching `data-i18n` element in `index.html` (check S-11 enforces it).
- Mark translatable text with `data-i18n="key"`, alt text with `data-i18n-alt`, aria labels with `data-i18n-aria`. Insert text with `textContent` only, never `innerHTML`.
- Keep the checker markers: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- CSS: design tokens are custom properties in `:root` of `src/css/style.css`. Spacing on a 4 px grid, coral (`--coral`) is the only chrome accent, lime (`--lime`) only behind the portrait and on the active key, hard ink shadows (`--drop`), no gradients, glows or blur.
- Pixel font Tiny5 for headings, labels, buttons and numbers only; paragraphs stay in the system font. If new Kazakh or Cyrillic characters are added, re-check them in the subset font.
- New pixel art goes into `tools/sprites.py` as a text grid, never as an external icon set.
- Images: every `<img>` has `alt`; strip metadata before adding a photo; keep each image under 150 KB.
- Links: `https://` only; external links get `target="_blank" rel="noopener noreferrer"` and the translated "(opens in a new tab)" text.
- Commits: small, one purpose each, imperative message (for example `Fix menu closing on hash change`).
- Files are UTF-8 with LF line endings (`.gitattributes`).

## Acceptance criteria

The change is done only when:

1. `node tools/check.mjs` passes.
2. AC-01…AC-13 from `docs/01_requirements.md` still hold; record new or changed tests in `docs/tests.csv`.
3. At 375 px wide there is no horizontal scrolling, in all three languages.
4. Switching language changes all visible text, `<html lang>` and `<title>`.
5. No personal data beyond `docs/02_content_privacy.md` is published.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
