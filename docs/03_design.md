# Design

## Sitemap and wireframes

- Sitemap: [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd). One page (`index.html`) with eight anchored sections and a `404.html` for unknown URLs.
- Desktop wireframe (1280 px): [`diagrams/wireframe-desktop.svg`](diagrams/wireframe-desktop.svg). Header with name, section links and language keys; hero split into text (left) and portrait (right); sections below with a numbered left gutter.
- Mobile wireframe (375 px), closed and open menu: [`diagrams/wireframe-mobile.svg`](diagrams/wireframe-mobile.svg). Language keys stay visible in the header; section links move into the menu behind `data-testid="menu"`; everything stacks in one column.

## UML diagrams

Editable Mermaid sources (render with any Mermaid viewer, for example GitHub's Markdown preview or mermaid.live):

| Diagram | Kind | File |
| --- | --- | --- |
| Language switching | Sequence | [`diagrams/sequence-language-switch.mmd`](diagrams/sequence-language-switch.mmd) |
| Front-end structure | Class / component | [`diagrams/class-components.mmd`](diagrams/class-components.mmd) |
| Sitemap | Flowchart | [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd) |

## Architecture and page structure

Static site, no build step, no server code. What is in `src/` is uploaded to `htdocs/` unchanged.

```
src/
  index.html        page markup, English text baked in, data-i18n keys
  404.html          error page (kk / ru / en text side by side)
  .htaccess         HTTPS redirect, security headers, 404 mapping
  css/style.css     all styles; design tokens as CSS custom properties
  fonts/            Tiny5 pixel font (subset WOFF2) + OFL.txt
  js/content.js     data only: CONTENT = { en, ru, kk }
  js/app.js         behaviour: language choice, menu
  img/              portrait (480, 800 px), pixel avatar
  favicon.svg
```

Page structure (landmarks): `header` (brand, `nav`, language keys, menu button) → `main` with eight `section[data-section]` (`intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`) → `footer` (status line). Every section has an `h2`, the page has one `h1` (the name).

## Navigation

- Sticky header, always visible, so language keys and section links are one click away (NFR-02).
- Desktop ≥ 1121 px: section links inline in the header (one breakpoint, `max-width: 1120px` in CSS and `DESKTOP_QUERY` in app.js; seven links in Russian need about 1100 px).
- Phones, tablets and small laptops ≤ 1120 px: links collapse into a menu opened by a button (only when JavaScript runs; without it they wrap into a second header row) (`data-testid="menu"`, `aria-expanded`, `aria-controls`). Tapping a link closes the menu; `Esc` closes it too. The three language keys stay outside the menu so they are reachable in one tap.
- Plain `#anchor` links, so navigation also works without JavaScript; `scroll-margin-top` keeps headings from hiding under the sticky header.
- A "Skip to content" link is the first focusable element.

## Language switching

1. `index.html` contains the complete English text, so the page is readable even if scripts fail (NFR-08, AC-13).
2. Every translatable element carries `data-i18n="key"`; translatable attributes use `data-i18n-alt` / `data-i18n-aria`.
3. `content.js` defines one object per language with the same keys. `app.js` copies strings with `textContent` (never `innerHTML`, so content can never inject markup).
4. Language is picked in this order: `?lang=` in the URL → saved choice in `localStorage` → browser languages (`kk`, `ru`) → `en`.
5. Applying a language sets `document.documentElement.lang`, `<title>`, `meta[name=description]`, Open Graph text, `aria-pressed` on the active key, saves the choice and rewrites the URL with `history.replaceState` (no reload, scroll position kept, AC-03).
6. Development check: `app.js` logs a console warning if a key is missing in any language, so incomplete translations are caught early.

## Storage

- No database, no cookies, no server-side storage.
- The only thing stored is the language code (`kk` / `ru` / `en`) in the visitor's own `localStorage`. This is stated in the privacy section.
- Source of truth for content: `src/js/content.js` in Git. Backup = GitHub repository + local clone.

## Visual direction

The visual direction changed between iterations. Both were written with the `unslop` skill (Damir Sokolovsky, CC BY 4.0) before styling.

### Iteration 1: "Night terminal" (commits dacfa86…e821f70)

Dark ink background, one amber accent from the evening sky in the portrait, mono "line number" gutter for section numbers and years, language keys drawn as keycaps. Screenshots: `evidence/local-desktop-en.jpg`, `evidence/local-mobile-375-menu-open.jpg`.

### Iteration 2: "Pixel notebook" (commit 29e0fd8, current)

Changed at my request after I showed the agent a pixel-style reference screenshot (exchange 03). Only the style was taken from the reference (pixel type, paper background, hard shadows, stickers); its layout, name, characters and sprites were not copied.

- **Product.** Personal page of a 3rd-year Information Systems student at KBTU, for recruiters and teachers, in Kazakh, Russian and English.
- **Character.** Playful, exact, a little warm.
- **World.** A student's notebook from a pixel game: paper, ink outlines, small items from my real life (laptop, gym, skiing near Almaty, CS2).
- **Moments.** The portrait in a lime frame with two pixel stickers; the hobbies shown as an "inventory" of pixel items.
- **Signature.** Hard 4 px ink offset shadow on every card and button; buttons and keys "press" into it (shadow goes to 0, element moves 2–4 px).

Tokens: warm paper ramp (`#f4f1e8` page, `#fffdf7` cards, `#1d1b16` ink, `#4a453b` / `#6b6456` text), coral `#e0532f` as the only chrome accent (as text `#b33a1b`, 5.6:1), lime `#d4f25c` only behind the portrait and on the active language key. Type: Tiny5 (pixel, OFL) for headings, labels, buttons and numbers; system sans for paragraphs. 4 px spacing grid, one easing curve `cubic-bezier(0.22, 1, 0.36, 1)`.

Pixel art: 11 original sprites drawn as character grids in `tools/sprites.py` and inlined by the generator at the top of `<body>` in `src/index.html` (one `<symbol>` per sprite, used with `<use href="#id">`). The first version used a separate `src/img/sprites.svg`; it was inlined after defect D-07 (icons missing when the page is opened from disk). The header avatar `src/img/avatar-32.png` is my own photo reduced to 32×32 px with 12 colours and shown with `image-rendering: pixelated`.

## Design decisions and trade-offs

| ID | Decision | Alternatives considered | Why | Trade-off accepted |
| --- | --- | --- | --- | --- |
| DD-01 | Plain HTML + CSS + JS, no framework, no build | React/Vite build, Astro, PHP templates | InfinityFree serves static files directly; `src/` is exactly what is deployed; nothing to install; easy to explain line by line | Repetition in markup is handled by hand; no component reuse system |
| DD-02 | One page with anchored sections | Separate page per section | Required content is short; one URL to share; language switch and tests apply to one document; mirrors the restrained reference sites | Long scroll on mobile; per-section deep links rely on anchors |
| DD-03 | Translations in one `content.js` loaded with `<script defer>`, English also baked into HTML | `fetch()` of `kk.json` / `ru.json`; three separate HTML files per language; PHP `?lang` rendering | No network request that can fail separately, works from `file://` and through InfinityFree's browser check; switching is instant; English fallback without JS | All three languages are downloaded (~20 KB) even if one is read; search engines index the English version first |
| DD-04 | Contact through public profile links only | PHP contact form, `mailto:` | No personal data stored, nothing to spam or exploit, no input validation surface | Visitor needs a GitHub/LinkedIn/Telegram account to write |
| DD-05 | Iteration 1: system fonts only. Iteration 2: self-hosted pixel font Tiny5 for display text, system fonts for paragraphs | Pixelify Sans, Press Start 2P, Handjet; Google Fonts CDN | Pixelify Sans lacks ә ғ қ ң ө ұ ү һ (checked with fontTools); Press Start 2P is too wide for long Kazakh headings; Handjet hardly reads as pixel. Tiny5 has every Kazakh letter, is OFL, and after subsetting to Latin + Cyrillic + punctuation and pinning the axes it is 5 KB per weight. Self-hosting keeps CSP `font-src 'self'` and avoids a third-party request | Two extra requests (~10 KB); paragraphs still use the device's system font, so body text looks slightly different between OSes |
| DD-06 | Pixel art as SVG `<symbol>`s generated from text grids and inlined once at the top of `index.html` | Separate `sprites.svg` file (first version); PNG sprites; copying the SVG into every place; emoji or an icon set | Crisp at any size (`shape-rendering: crispEdges`), editable as text in `tools/sprites.py`, no third-party licence, no extra request, and works when the page is opened from disk: browsers block `<use href="file.svg#id">` on `file://` (D-07) | HTML grows by ~19 KB and the sprites are not cached separately; `index.html` must be regenerated with `python tools/sprites.py` after a sprite edit |

## Reused components

No third-party code, CSS framework or icon set is used. Reused material is listed in [`../LICENSES.md`](../LICENSES.md): the Tiny5 font (SIL OFL 1.1, licence file shipped in `src/fonts/OFL.txt`), the author's own photo, original pixel sprites, and the `unslop` design method (process only, no code copied).
