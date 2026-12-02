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
  js/content.js     data only: CONTENT = { en, ru, kk }
  js/app.js         behaviour: language choice, menu
  img/              portrait in two sizes (480, 800 px), metadata stripped
  favicon.svg
```

Page structure (landmarks): `header` (brand, `nav`, language keys, menu button) → `main` with eight `section[data-section]` (`intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`) → `footer` (status line). Every section has an `h2`, the page has one `h1` (the name).

## Navigation

- Sticky header, always visible, so language keys and section links are one click away (NFR-02).
- Desktop ≥ 761 px: section links inline in the header.
- Mobile ≤ 760 px: links collapse into a menu opened by a button (`data-testid="menu"`, `aria-expanded`, `aria-controls`). Tapping a link closes the menu; `Esc` closes it too. The three language keys stay outside the menu so they are reachable in one tap.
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

Written with the `unslop` skill (Damir Sokolovsky, CC BY 4.0) before styling:

- **Product.** Personal page of a 3rd-year Information Systems student at KBTU, for recruiters and teachers, in Kazakh, Russian and English.
- **Character.** Collected, technical, a little warm.
- **World.** A late session at a desk in Almaty: dark terminal, the evening sky over the stone building in the portrait.
- **Moments.** The portrait, framed like a window, the only image and the only warm light on the page; the language keys drawn as real keycaps.
- **Signature.** A mono "line number" gutter: section numbers `01`–`08` and timeline years share one left column, like an editor.

Tokens: ink neutral ramp (`#0b0d14` page, `#11141c` raised, `#eef0f5` / `#a3a9b8` / `#7a8296` text), one amber accent `#e3b663` taken from the clouds in the photo, system UI font plus system mono, 4 px spacing grid, one easing curve `cubic-bezier(0.22, 1, 0.36, 1)`.

## Design decisions and trade-offs

| ID | Decision | Alternatives considered | Why | Trade-off accepted |
| --- | --- | --- | --- | --- |
| DD-01 | Plain HTML + CSS + JS, no framework, no build | React/Vite build, Astro, PHP templates | InfinityFree serves static files directly; `src/` is exactly what is deployed; nothing to install; easy to explain line by line | Repetition in markup is handled by hand; no component reuse system |
| DD-02 | One page with anchored sections | Separate page per section | Required content is short; one URL to share; language switch and tests apply to one document; mirrors the restrained reference sites | Long scroll on mobile; per-section deep links rely on anchors |
| DD-03 | Translations in one `content.js` loaded with `<script defer>`, English also baked into HTML | `fetch()` of `kk.json` / `ru.json`; three separate HTML files per language; PHP `?lang` rendering | No network request that can fail separately, works from `file://` and through InfinityFree's browser check; switching is instant; English fallback without JS | All three languages are downloaded (~20 KB) even if one is read; search engines index the English version first |
| DD-04 | Contact through public profile links only | PHP contact form, `mailto:` | No personal data stored, nothing to spam or exploit, no input validation surface | Visitor needs a GitHub/LinkedIn/Telegram account to write |
| DD-05 | System fonts, no web fonts | Self-hosted Inter / IBM Plex | Correct Kazakh glyphs (ә, ғ, қ, ң, ө, ұ, ү, һ, і) on every OS, zero extra bytes, no licence to track | Typeface differs slightly between Windows, macOS and Android |

## Reused components

No third-party code, CSS framework or icon set is used. The only reused material is listed in [`../LICENSES.md`](../LICENSES.md): the author's own photo, original inline SVG arrow icons, and the `unslop` design method (process only, no code copied).
