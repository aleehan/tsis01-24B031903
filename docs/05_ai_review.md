# AI workflow and agentic review

## Context given to the agent

On 2026-12-02 a separate review agent (Claude Code sub-agent, general-purpose, model Claude Opus 5.5) was started from the main Claude Code session at commit `e667e88`. It could read files and run `node tools/check.mjs` but was told not to edit anything. Its prompt (full text in [`../ai/exchange-06.md`](../ai/exchange-06.md)) gave it:

- **Repository map:** what each file in `src/` and `tools/` does, where requirements, design and conventions live.
- **Constraints:** InfinityFree static hosting, no frameworks / CDNs / third-party scripts / login / forms, the course checker markers (`data-testid`, `data-section`, `html lang`, alt, 375 px, HTTPS), and "content must stay truthful".
- **Review targets:** requirements and acceptance criteria (`docs/01_requirements.md`), security, accessibility (WCAG 2.2 AA), maintainability (including `tools/check.mjs`).
- **Output format:** 8–15 findings with ID, area, severity, file:line, problem with evidence, concrete suggestion.

The agent returned 12 findings (F-01…F-12). Every finding was checked by hand against the code before a decision (contrast recomputed in Node, breakpoints grepped, behaviour reproduced in the browser).

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 (F-01) | Collapse the mobile nav only when JS runs; without JS show the links instead of a dead menu button | accepted | Verified: CSS hid `.nav` and showed `.menu-btn` regardless of JS, so with a failed script phones had a button that did nothing (breaks NFR-08 / FR-11) | 3e7bd05, `src/css/style.css` (`.js .menu-btn`, `html:not(.js) .nav`); T-26 |
| R-02 (F-02) | Raise ink-on-coral contrast to ≥ 4.5:1 and fix stale contrast comments | accepted | Recomputed: `#1d1b16` on `#e0532f` = 4.46:1 (fails AA for the 18 px button and 14 px tag). New coral `#e8683f` = 5.31:1, hover `#ee7e59` lighter still; comments corrected (coral-ink 5.3:1 on paper) | 3e7bd05, `src/css/style.css` `:root`; T-27 |
| R-03 (F-03) | Fix focus order of the mobile menu (button is after the nav in the DOM) | accepted | Reproduced: after opening the menu with Enter, Tab went into `<main>` and skipped the links. Now keyboard activation moves focus to the first link, Esc returns it to the button, focus leaving the header closes the menu | 3e7bd05, `src/js/app.js` `setMenu`, `focusout`; T-28 |
| R-04 (F-04) | Use one menu breakpoint in CSS, JS and docs | accepted | Verified: CSS 860 px, JS 761 px, docs 760/761 px. Unified, and new check S-25 fails if CSS and JS ever differ again. The value became 1120 px, see R-05 | 3e7bd05, `src/js/app.js` `DESKTOP_QUERY`, `docs/03_design.md`; S-25 |
| R-05 (F-05) | Add a Privacy link to the navigation (FR-11 "any section") | corrected | The idea was right, but the 7th link in Russian ("Конфиденциальность", same term as the section title for consistent terminology) made the header 1026 px wide at 880 px, with horizontal scrolling and the name overlapped (defect D-08, found in my verification, not by the agent). Kept the link and raised the menu breakpoint to 1120 px | 3e7bd05, `src/index.html`, `src/js/content.js` `nav.privacy`; `docs/evidence/review-d08-nav-overflow-880-ru.png`; T-29 |
| R-06 (F-06) | Version CSS/JS URLs and add cache rules for PNG and WOFF2 | accepted | Verified: CSS/JS cached 7 days with fixed names, so a redeploy could serve new HTML with old `content.js`. Added `?v=20261202`, `AddType font/woff2`, `ExpiresByType image/png` and `font/woff2`; check S-24 requires one shared version | 3e7bd05, `src/index.html`, `src/.htaccess`; S-24 |
| R-07 (F-07) | Add `Strict-Transport-Security: max-age=31536000` | rejected | The HTTPS redirect already exists. On the free InfinityFree plan the SSL certificate has to be renewed; if it ever lapses while a one-year HSTS policy is cached, browsers refuse to open the site at all and visitors cannot click through, which is worse than the risk HSTS removes for a static page with no logins or forms. `upgrade-insecure-requests` and the 301 redirect stay | No code change; reasoning recorded here and in `docs/04_testing.md` (HTTPS row) |
| R-08 (F-08) | Make `tools/check.mjs` catch more (srcset, CSS url, symbols, child elements, .htaccess, 404 paths, size from real references, relax alt to allow `alt=""`) | corrected | Accepted (a)(b)(c)(e)(f)(g) and the ID order. Rejected only (d): the course guide says "Every image has alt text", so S-07 stays strict and decorative images get real alt text. Proved the new checks work by breaking a scratch copy on purpose: S-11, S-15, S-19, S-21, S-22, S-24 all failed as expected | 3e7bd05, `tools/check.mjs` S-13…S-25; T-30 |
| R-09 (F-09) | Tighten CSP to `default-src 'none'` and drop `interest-cohort` | accepted | `connect-src`/`manifest-src` are not needed; `interest-cohort` is no longer a recognised Permissions-Policy feature. Page needs only same-origin scripts, styles, images and fonts | 3e7bd05, `src/.htaccess`; to re-check in the browser console on the deployed site (06_deployment) |
| R-10 (F-10) | Make `og:image` absolute, add `og:url`, remove runtime `og:` updates | corrected | Removed the dead JS that rewrote `og:title`/`og:description` (crawlers do not run JS). The absolute `og:image` and `og:url` need the final HTTPS subdomain, which does not exist yet, so they are added at deployment (item in `docs/06_deployment.md`) | 3e7bd05, `src/js/app.js` `applyLanguage` |
| R-11 (F-11) | One fixed translated menu label; better accessible name for the brand link | corrected | Menu label is now a fixed "Menu / Меню / Мәзір" and state is announced only through `aria-expanded`. For the brand link the agent suggested `alt=""` on the avatar; kept a non-empty alt because of the course rule above and gave the link its own translated `aria-label` ("Alikhan Murat, back to the top") instead | 3e7bd05, `src/index.html`, `src/js/content.js` `menu.label`, `brand.home`; T-28 |
| R-12 (F-12) | Rename `keys` to `langButtons`, null-guard the header, run the i18n self-check only locally | accepted | Name was ambiguous next to data-i18n "keys"; `readingAnchor()` was the only unguarded lookup; the console check duplicated S-08 on every production load | 3e7bd05, `src/js/app.js` |

Totals: **7 accepted** (R-01, R-02, R-03, R-04, R-06, R-09, R-12), **4 corrected** (R-05, R-08, R-10, R-11), **1 rejected** (R-07).

## What I learned from the review

- The agent found real problems that my own tests missed, because my tests always ran with JavaScript on and at only two widths.
- It was also wrong or incomplete in places: R-05 would have introduced horizontal scrolling, R-08(d) and R-11 conflicted with the course rule on alt text, and R-07 ignored how free hosting certificates behave. Each suggestion had to be checked against the code, the brief and the hosting before it was applied.
