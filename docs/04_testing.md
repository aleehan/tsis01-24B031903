# Testing, security and quality

All test cases with results: [`tests.csv`](tests.csv). Every acceptance criterion AC-01…AC-13 has at least one test.

## Traceability

| Requirement | Story | Acceptance criterion | Test | Result |
| --- | --- | --- | --- | --- |
| FR-01, FR-02 | US-01 | AC-01 | T-01 | PASS |
| FR-02 | US-01 | AC-02 | T-02 | PASS |
| FR-01, NFR-02 | US-02 | AC-03 | T-03 | PASS (after fix D-02) |
| FR-03 | US-03 | AC-04 | T-04 | PASS |
| FR-03 | US-03 | AC-05 | T-05 | PASS |
| FR-05, FR-11 | US-04 | AC-06 | T-06 | PASS |
| NFR-01 | US-05 | AC-07 | T-07, T-14 | PASS (T-14 after fix D-01) |
| FR-11 | US-05 | AC-08 | T-08 | PASS |
| FR-08 | US-06 | AC-09 | T-09 | PASS |
| FR-10 | US-07 | AC-10 | T-10 | PASS |
| FR-10 | US-07 | AC-11 | T-11 | PASS |
| NFR-03 | US-08 | AC-12 | T-12 | PASS |
| NFR-08 | US-09 | AC-13 | T-13 | PASS |
| NFR-04…NFR-07 | — | — | T-16, T-23, T-30 (static checks), T-17, T-24, T-27 | PASS |
| Agentic review fixes | US-05, US-08, US-09 | AC-07, AC-12, AC-13 | T-26…T-30 | PASS |
| Iteration 2 regression | US-01, US-02, US-05, US-09 | AC-01, AC-03, AC-07, AC-08, AC-13 | T-18…T-22 | PASS |

Tests T-01…T-17 were run on 2026-12-02 on iteration 1 (dark design); T-18…T-24 re-ran the key checks on iteration 2 (pixel design) the same day against the local copy (`python -m http.server` on 127.0.0.1:8080) in the Chromium-based browser pane of the Claude desktop app, desktop width 800 px and mobile emulation 375×812. Checks on the deployed HTTPS site (T-31…T-38, 2026-12-03) are in [`06_deployment.md`](06_deployment.md).

## Automated checks

`node tools/check.mjs` (no dependencies) validates the markers the course checker needs and the project's own non-functional requirements. Output on 2026-12-02 after the agentic review fixes (commit 3e7bd05). Checks S-13…S-25 were rewritten or added after review finding R-08 and proved by breaking a scratch copy on purpose (T-30):

```
PASS  S-01  meta charset utf-8
PASS  S-02  viewport meta
PASS  S-03  meaningful <title>
PASS  S-04  button data-testid="lang-kk"
PASS  S-04  button data-testid="lang-ru"
PASS  S-04  button data-testid="lang-en"
PASS  S-05  menu button data-testid="menu"
PASS  S-06  all 8 data-section blocks
PASS  S-07  every <img> has alt (2 images)
PASS  S-08  kk: same keys as en, none empty (73)
PASS  S-08  ru: same keys as en, none empty (73)
PASS  S-08  en: same keys as en, none empty (73)
PASS  S-09  every key used in HTML exists in content (71 keys)
PASS  S-10  no unused content keys
PASS  S-11  English text in HTML equals content.en
PASS  S-12  kk content contains Kazakh-specific letters
PASS  S-13  no http:// in src, href, srcset, content or url()
PASS  S-14  no secrets in src/
PASS  S-15  local files referenced by index.html and style.css exist (10)
PASS  S-16  everything the page references is under 400 KB (291.7 KB)
PASS  S-17  every image under 150 KB (3 images)
PASS  S-18  no external <use href="file.svg#id">
PASS  S-19  every <use> points to an inline <symbol> (11)
PASS  S-20  target=_blank links use https and rel=noopener (6)
PASS  S-21  data-i18n elements contain no child elements
PASS  S-22  .htaccess sets CSP, nosniff, HTTPS redirect and ErrorDocument 404
PASS  S-23  404.html uses absolute paths (it is served at any URL)
PASS  S-24  CSS/JS links carry one ?v= version (20261202)
PASS  S-25  menu breakpoint matches in CSS and JS (1120 / 1121)

All checks passed
```

In-browser scripted checks (JavaScript run in the page through the browser pane) covered T-01…T-13: language switching, `html lang`, title, storage, scroll position, link attributes, no-JS rendering in a sandboxed iframe, horizontal overflow at 375 px.

Not run: Lighthouse / PageSpeed Insights (the host's JavaScript browser check blocks external testing services). A second browser engine was covered by the manual test on an iPhone 13 (T-40).

## Manual user testing

Done on 2026-12-03 on the deployed site https://24b031903.freedev.app/ (test T-40).

| Item | What happened |
| --- | --- |
| Tester | A friend of the author (not named, by the author's choice) |
| Device and browser | iPhone 13, iOS browser (WebKit) — a second browser engine besides the Chromium-based browsers used for T-01…T-39 |
| How it was run | Free exploration, not a fixed script: the tester opened the public link and pressed every button and link and looked through every section |
| Result | No problems found. The tester said everything was clear and intuitive and had no questions |
| Defects | None reported, so no corrections were needed |

Author's own review on the same day: the author (native Kazakh speaker, fluent in Russian) read the Kazakh and Russian texts on the site and confirmed them, including the spelling of the name "Алихан Мұрат" (closes risk RK-01).

Limitation of this test: one tester and free exploration only; there was no timed task list, so the result shows that nothing was confusing, not how fast each task can be done.

## Defects and corrections

| ID | Found by | Defect | Correction | Commit | Retest |
| --- | --- | --- | --- | --- | --- |
| D-01 | Visual check, 375 px, Kazakh | Hero button label "GitHub профилі" wrapped to two lines inside a 44 px button | `white-space: nowrap`, buttons grow with `flex: 1 1 auto` | f3c92b9 | T-14 PASS |
| D-02 | Scripted test T-03 | Switching language while reading the contact section moved the page by 48 px, because text above changed length | `app.js` remembers the section at the top of the screen and restores its position after the switch | b99c9f5 | T-03 PASS |
| D-03 | Exploratory test on 375 px | Mobile menu stayed open when the URL hash changed without a click (back button) | Close menu on `hashchange`, and when the screen grows past the breakpoint | f3c92b9 | T-15 PASS |
| D-04 | Content review | Project text repeated the stack line and the first AI draft said Promptly is "for working with prompts", which the author never stated | Removed the duplicate and the unverified phrase in all three languages | f3c92b9 | S-11 PASS |
| D-05 | Static check S-07 (iteration 2) | New pixel avatar in the header had an empty `alt`; on screens under 400 px the name next to it is hidden, so the link had no text | Translated alt text `brand.avatar` in kk / ru / en | 29e0fd8 | T-23 PASS |
| D-06 | Visual check (iteration 2) | CS2 crosshair sprite drawn with thin lime lines was almost invisible on the paper background | Redrew the sprite with 3 px outlined arms | 29e0fd8 | Before: `evidence/pixel-desktop-activities-kk-before-crosshair-fix.jpg`, after: `evidence/pixel-mobile-activities-kk.jpg` |
| D-07 | Author, opening `src/index.html` by double-click (iteration 2) | All pixel icons were missing: `<use href="img/sprites.svg#id">` is blocked by browsers for pages opened from disk (`file://`), although it worked over HTTP | Sprites are now inlined as `<symbol>`s at the top of `<body>` by `tools/sprites.py`; `sprites.svg` removed; new check S-20 forbids external `<use>` references | see git log "Inline pixel sprites" | T-25 PASS |
| D-08 | My verification of review fix R-05 | After adding the 7th nav link, the Russian header at 880 px was 1026 px wide: horizontal scrolling and the links over the name | Menu breakpoint raised from 860 to 1120 px in CSS and JS; check S-25 keeps the two equal | 3e7bd05 | T-29 PASS |

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Area | Status |
| --- | --- |
| HTTPS | All external links are `https://`; no `http://` assets (S-13). `.htaccess` redirects HTTP to HTTPS (checks `X-Forwarded-Proto` because InfinityFree terminates TLS in front of Apache) and sends `upgrade-insecure-requests`. To verify on the deployed site. HSTS was considered and rejected (review R-07): if the free certificate ever lapses, a cached HSTS policy would lock visitors out completely. |
| Security headers | `.htaccess` sets CSP (`default-src 'none'`, only same-origin scripts, styles, images and fonts, no inline code), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options: DENY`, `Permissions-Policy`; directory listing off; dot-files blocked. Checked statically by S-22; to verify with browser dev tools after upload, since free hosting may ignore some headers. |
| Input validation | The site has no forms and no server code. The only input is the `?lang=` parameter: it is lower-cased and accepted only if it is one of `kk`, `ru`, `en`; anything else is ignored. Text is inserted with `textContent`, never `innerHTML`. |
| Secrets | None exist: no API keys, no backend. S-14 scans `src/` for secret-like strings. Hosting password is kept only in the author's password manager and never committed. |
| Authentication | Not used (`has_auth: false`), so no login page and no private area. |
| Graceful failure | No JavaScript → full English page (T-13). `content.js` missing → English stays, KK/RU keys are disabled. `localStorage` blocked (private mode) → wrapped in `try/catch`, language still switches. Unknown URL → `404.html` in three languages (T-17). |
| Backup | Full source in Git, pushed to the public GitHub repository; release tag `v1.0`; `src/` can be re-uploaded to `htdocs` at any time. |
