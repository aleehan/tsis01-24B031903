---
id: 6
date: 2026-12-02
tool: Claude Code sub-agent (general-purpose), started from the main Claude Code session in the Claude desktop app
model: Claude Opus 5.5 (claude-opus-5-5)
stage: review
---
## Prompt summary

I asked the main agent to run an agentic code review. It started a separate read-only review agent and gave it full context (repository map, constraints, requirements, checker rules, review areas and an output format), as the assignment asks for context engineering instead of a vague prompt. The reviewer returned 12 findings. My decisions on each are in `docs/05_ai_review.md`.

## Exact prompt

My prompt to the main agent:

```
Давай тогда эти 2 сделай пока по порядку
```

(replying to its plan: "1. AI-обмен 04 (debugging) … 2. Агентное ревью (T7). Отдельный агент проверяет код на соответствие требованиям, безопасность, доступность и поддерживаемость …")

The prompt the main agent sent to the review agent (verbatim):

```
You are reviewing a small static personal website for a university Software Engineering assignment. Review only; do NOT edit, create or delete any files, and do not run git commands that change anything.

## Repository
Root: C:\Users\lesh\Desktop\Study\KBTU\software\TSIS\tsis01-24B031903

Repository map (read the files you need):
- src/index.html — the one page. English text is baked in; every translatable element has data-i18n="key" (also data-i18n-alt, data-i18n-aria). Pixel sprites are inlined as <symbol>s between <!-- sprites:start --> and <!-- sprites:end --> at the top of <body> and used with <use href="#id">.
- src/404.html — error page, kk/ru/en side by side, absolute paths (/css/style.css) on purpose because it is served for any URL on the host.
- src/.htaccess — Apache config for InfinityFree free hosting: HTTPS redirect, CSP and other security headers, ErrorDocument 404.
- src/css/style.css — all styles, tokens in :root.
- src/js/content.js — data only: window.CONTENT = { en, ru, kk } with identical keys.
- src/js/app.js — language choice (?lang= → localStorage → navigator.languages → en), applies strings with textContent, updates html lang/title/meta, mobile menu, keeps the visible section in place on language switch.
- src/fonts/ — Tiny5 pixel font subset (WOFF2) + OFL.txt.
- src/img/ — portrait jpgs, 32px pixel avatar png.
- tools/check.mjs — static checks (run: node tools/check.mjs). tools/sprites.py — sprite generator.
- docs/01_requirements.md — requirements FR-01…FR-11, NFR-01…NFR-08, user stories US-01…US-09, acceptance criteria AC-01…AC-13. docs/03_design.md — architecture and decisions. AGENTS.md — conventions.

## Constraints (do not suggest violating these)
- Static hosting on InfinityFree free plan: plain files + Apache .htaccess; no Node, no build step, no server code, no database.
- No frameworks, no npm packages, no CDNs, no third-party scripts, no analytics or cookies, no login, no contact form (by design).
- Must keep checker markers: data-testid="lang-kk|lang-ru|lang-en", data-testid="menu", data-section="intro|education|subjects|activities|projects|plans|contact|privacy"; switching language must set <html lang> to kk/ru/en; every image needs alt; no horizontal scroll at 375px; HTTPS-only assets.
- Content must stay truthful; do not suggest adding claims, skills or data about the author.

## What to review
Review the code against:
1. the requirements and acceptance criteria in docs/01_requirements.md,
2. security (CSP, headers, HTTPS redirect, input handling of ?lang, DOM injection, link safety, secrets),
3. accessibility (WCAG 2.2 AA: landmarks, headings, focus, keyboard, contrast, alt, aria, reduced motion, language attributes),
4. maintainability (structure, duplication, naming, comments, dead code, correctness of tools/check.mjs).

Run `node tools/check.mjs` if useful. Read the actual code; do not guess.

## Output format
Return a numbered list of findings, most important first, 8–15 findings. For each finding give exactly:
- ID: F-NN
- Area: requirements | security | accessibility | maintainability
- Severity: high | medium | low
- Location: file:line (or file + selector)
- Problem: what is wrong, concretely, with evidence from the code
- Suggestion: the specific change you recommend (short code snippet if helpful)
Do not pad the list with trivial style nits; if something is fine, do not list it. Finish with one line saying which checks you ran.
```

## Complete response

The review agent's report (verbatim):

> ## Review findings: tsis01-24B031903 (src/, tools/check.mjs)
>
> 1. **ID: F-01**
>    - **Area:** requirements
>    - **Severity:** high
>    - **Location:** src/css/style.css:523-553 (`@media (max-width: 860px)` `.menu-btn`, `.nav`); src/js/app.js:129-148
>    - **Problem:** The mobile nav is hidden for everyone (`visibility: hidden; opacity: 0`), and `.menu-btn { display: grid; }` shows the button. Neither rule is gated on the `.js` class that app.js adds. If JS or content.js fails (NFR-08, RK-06, AC-13), a phone or tablet user sees a menu button that does nothing, and section navigation (FR-11) cannot be reached. The content still reads, but the visible control is dead.
>    - **Suggestion:** Collapse the nav only when JS is running, and show the full list otherwise:
>      ```css
>      @media (max-width: 860px) {
>        .menu-btn { display: none; }
>        .js .menu-btn { display: grid; }
>        .js .nav { position: absolute; visibility: hidden; opacity: 0; /* ...existing rules */ }
>        .js .nav.is-open { visibility: visible; opacity: 1; transform: none; }
>      }
>      ```
>      Without JS, let `.nav` wrap under the bar as a static list.
>
> 2. **ID: F-02**
>    - **Area:** accessibility
>    - **Severity:** medium
>    - **Location:** src/css/style.css:279 (`.btn--primary`), src/css/style.css:421-429 (`.tile > .tag`)
>    - **Problem:** Ink `#1d1b16` on coral `#e0532f` measures 4.46:1, below the 4.5:1 that NFR-03 / WCAG 1.4.3 require. Neither use counts as large text: the primary "GitHub profile" button is 18px bold (large needs ≥18.66px bold), and the "in progress" tag is 14px regular.
>    - **Suggestion:** Darken the coral fill slightly, for example `--coral: #e4603d` or similar, and re-measure to ≥4.5. Or keep coral as a border/shadow and put `--card` behind the text. Fix the stale `/* 5.6:1 on card */`-style contrast comments at the same time: `--coral-ink` on `--paper` is 5.26, not 5.6.
>
> 3. **ID: F-03**
>    - **Area:** accessibility
>    - **Severity:** medium
>    - **Location:** src/index.html:46-65 (nav comes before `.langs` and `[data-testid="menu"]` in the DOM)
>    - **Problem:** The menu button sits after the nav in the DOM. When a keyboard user opens the menu, the next Tab goes into `<main>`, not into the links that just appeared; they must Shift+Tab back past the three language keys to reach them. This breaks WCAG 2.4.3 Focus Order. Focus also can leave the open overlay, which stays open over the content.
>    - **Suggestion:** Either move the `<button data-testid="menu">` before `<nav id="site-nav">` in the DOM (keep the visual order with CSS `order`), or in `setMenu(true)` call `nav.querySelector('a').focus()`. Also close the menu on `focusout` when focus leaves `.top`.
>
> 4. **ID: F-04**
>    - **Area:** maintainability
>    - **Severity:** medium
>    - **Location:** src/css/style.css:523 (`max-width: 860px`), src/js/app.js:145 (`matchMedia('(min-width: 761px)')`), docs/03_design.md:41-42 ("Desktop ≥ 761 px … Mobile ≤ 760 px")
>    - **Problem:** The menu breakpoint exists three times with two values. The CSS collapses the nav at 860px, but the JS and the design doc say 760/761. Between 761 and 860px the hamburger is shown, yet growing the window across 761px force-closes it as if the layout were desktop. The doc no longer describes the code.
>    - **Suggestion:** Choose one value, for example 860. Use it in app.js (`matchMedia('(min-width: 861px)')`, or a single `var DESKTOP_MQ` with a comment pointing at style.css) and update 03_design.md.
>
> 5. **ID: F-05**
>    - **Area:** requirements
>    - **Severity:** medium
>    - **Location:** src/index.html:47-54 (`.nav__list`)
>    - **Problem:** FR-11 says navigation lets the visitor "jump to any section". The nav has 6 links. `privacy`, a required checker section that also backs AC-11, has no entry. `intro` is reachable only through the brand link, and at ≤400px that link's text is hidden.
>    - **Suggestion:** Add `<li><a href="#privacy" data-i18n="nav.privacy">Privacy</a></li>` with kk/ru/en strings in content.js. The privacy title keys can be reused if their wording fits.
>
> 6. **ID: F-06**
>    - **Area:** maintainability
>    - **Severity:** medium
>    - **Location:** src/.htaccess:32-40 (`mod_expires`); src/index.html:17-19
>    - **Problem:** CSS and JS are cached for 7 days with no version in the filename, while HTML revalidates. After a redeploy, returning visitors get new HTML with old content.js and app.js. New `data-i18n` keys then stay in English (app.js only writes string values), and NFR-08's English-equals-content guarantee breaks. `image/png` (the avatar), `font/woff2` and `image/svg+xml` for the favicon have no or inconsistent rules, and no `AddType font/woff2 .woff2` is declared.
>    - **Suggestion:** Add version query strings and bump them on every deploy: `css/style.css?v=2026-12-02`, `js/content.js?v=…`, `js/app.js?v=…`. Optionally add a check.mjs test that the three `?v=` values match. Add `ExpiresByType image/png`, `ExpiresByType font/woff2 "access plus 30 days"` and `AddType font/woff2 .woff2`.
>
> 7. **ID: F-07**
>    - **Area:** security
>    - **Severity:** medium
>    - **Location:** src/.htaccess:23-29
>    - **Problem:** The site forces HTTPS with a 301, but there is no `Strict-Transport-Security` header. The first plain-HTTP request of each visit, for example someone typing the subdomain or a Telegram link without a scheme, can be intercepted or downgraded before the redirect.
>    - **Suggestion:** Send the header only on HTTPS responses:
>      ```apache
>      Header always set Strict-Transport-Security "max-age=31536000" "expr=%{HTTPS} == 'on' || %{HTTP:X-Forwarded-Proto} == 'https'"
>      ```
>      Leave out `includeSubDomains`/`preload`, because the parent domain belongs to InfinityFree.
>
> 8. **ID: F-08**
>    - **Area:** maintainability
>    - **Severity:** medium
>    - **Location:** tools/check.mjs:38, 57-60, 74, 79-87, 93-94
>    - **Problem:** Several checks pass while missing real problems:
>      - (a) S-13's regex `(src|href|url\()` does not cover `srcset`, `imagesrcset` or `content="http://…"`.
>      - (b) S-17 only reads `src`/`href`, so `img/alikhan-480.jpg` in `srcset` is never checked to exist.
>      - (c) S-15 uses a hard-coded file list that leaves out `alikhan-480.jpg`, which is the image phones actually load.
>      - (d) S-07 requires `alt="[^"]+"`, so it would reject a correct decorative `alt=""`.
>      - (e) S-19 accepts any `id="x"` anywhere in the page, not only a `<symbol id="x">`.
>      - (f) S-11 compares only the text before the first child tag. It also never checks that an element with `data-i18n` has no child elements, which `textContent` would silently delete.
>      - (g) 404.html and .htaccess are not checked at all: CSP present, absolute paths in 404.
>      - Minor: IDs print out of order (S-20 before S-19, S-18 last).
>    - **Suggestion:**
>      - Extend the URL regex to `(?:src|href|srcset|imagesrcset|content)=` and split `srcset` on commas for S-17.
>      - Compute S-15 from the files the page actually references.
>      - Change S-07 to `/\balt="/`.
>      - Use ``html.includes(`<symbol id="${id}"`)`` for S-19.
>      - Add a check that `data-i18n` elements contain no `<`: `/data-i18n="[^"]+"[^>]*>[^<]*<(?!\/)/`.
>      - Add a check that `.htaccess` contains `Content-Security-Policy` and `ErrorDocument 404 /404.html`.
>
> 9. **ID: F-09**
>    - **Area:** security
>    - **Severity:** low
>    - **Location:** src/.htaccess:27-28
>    - **Problem:** The CSP is good but could be tighter. `connect-src 'self'` is not needed (no fetch/XHR), `manifest-src`/`worker-src` fall back to `default-src 'self'`, and `default-src 'self'` is broader than the page needs. Permissions-Policy includes `interest-cohort=()`, which current browsers no longer recognise and report as a console error.
>    - **Suggestion:**
>      ```
>      default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; object-src 'none'; upgrade-insecure-requests
>      ```
>      Drop `interest-cohort=()`. Check the page and 404 in the browser console afterwards, including the favicon.
>
> 10. **ID: F-10**
>     - **Area:** requirements
>     - **Severity:** low
>     - **Location:** src/index.html:13 (`og:image`); src/js/app.js:79-80
>     - **Problem:** `og:image` is a relative URL (`img/alikhan-800.jpg`), but the Open Graph spec and Telegram's previewer need an absolute URL. Telegram is the main channel the audience uses, so link previews will lack the photo. app.js also rewrites `og:title`/`og:description` at runtime, which is dead code because crawlers do not run JS.
>     - **Suggestion:** Use `content="https://<your-subdomain>/img/alikhan-800.jpg"` and add `og:url`. Remove the two `setMeta('meta[property="og:…"]'…)` lines, or comment that only the HTML values matter.
>
> 11. **ID: F-11**
>     - **Area:** accessibility
>     - **Severity:** low
>     - **Location:** src/js/app.js:116-120, src/index.html:63 (menu button); src/css/style.css:586-587 (`.brand span { display:none }`)
>     - **Problem:** The menu button changes both its `aria-label` ("Open menu" / "Close menu") and `aria-expanded`, so screen readers announce the state twice ("Close menu, expanded"). At ≤400px the brand link's accessible name becomes the avatar alt "Pixel portrait of Alikhan Murat", which describes a picture rather than the link's purpose (back to top/intro).
>     - **Suggestion:** Keep one fixed, translated label ("Menu" / "Мәзір" / "Меню") and let `aria-expanded` carry the state. Visually hide the brand text with `.sr-only` instead of `display:none`, or give the avatar `alt=""` while the name text stays available to assistive tech.
>
> 12. **ID: F-12**
>     - **Area:** maintainability
>     - **Severity:** low
>     - **Location:** src/js/app.js:17, 96-105, 160
>     - **Problem:**
>       - `var keys = document.querySelectorAll('[data-lang]')` holds the language buttons, but the name reads like dictionary keys, which `applyLanguage` also handles through `data-i18n`. This is confusing.
>       - `checkCompleteness()` runs on every production page load and repeats check.mjs S-08.
>       - `readingAnchor()` calls `document.querySelector('.top').getBoundingClientRect()` without a null check, while every other lookup in the file is guarded.
>     - **Suggestion:**
>       - Rename to `langButtons`.
>       - Remove `checkCompleteness()`, since S-08 already covers it, or run it only on `localhost`/`file:`.
>       - Reuse a `header` variable cached once, with the same null guard as `menuBtn`.
>
> Checks run: `node tools/check.mjs` (all 24 checks PASS, exit 0), plus manual WCAG contrast calculations in Node for the colour tokens (ink/coral 4.46, coral-ink/paper 5.26, text-3/paper 5.19, coral focus ring/paper 3.41). No files were modified.

## Output used

All 12 findings were checked; 7 applied as suggested, 4 applied with changes, 1 rejected. Table with reasons and evidence: `docs/05_ai_review.md` (R-01…R-12). Code changes: commit 3e7bd05.

## Problems found

- F-05 as suggested would have caused horizontal scrolling in Russian between 861 and ~1100 px (defect D-08); the agent did not check layout width.
- F-07 (HSTS) ignored that free-hosting certificates must be renewed; a lapse would lock visitors out.
- F-08(d) and F-11 suggested `alt=""`, which conflicts with the course rule "Every image has alt text".
- F-10's absolute `og:image` cannot be written until the subdomain exists.
- Everything else was accurate: each number and line reference matched the code when I checked it.

## Changes made

See `docs/05_ai_review.md` and `ai/exchange-05.md` (testing of the fixes).

## Verification sources

- Contrast recomputed with a Node script (WCAG relative luminance).
- `grep` for breakpoints, `interest-cohort`, `og:`, `keys`, `checkCompleteness`, header lookup.
- Browser pane: no-JS iframe at 375 px, real key presses for the menu, iframes at 880 / 1130 / 1300 px.
- `node tools/check.mjs` before and after; negative test on a scratch copy.
