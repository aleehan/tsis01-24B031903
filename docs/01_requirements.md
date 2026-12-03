# Requirements baseline

Project: personal website of Alikhan Murat, Information Systems student at KBTU.
Written before any website code was generated. Machine-readable list: [`requirements.csv`](requirements.csv).

## Target audience

| Audience | What they need from the site |
| --- | --- |
| Course teacher / grader | Check that every required section exists in Kazakh, Russian and English, on desktop and mobile, and that it is traceable to these requirements. |
| Internship recruiters and team leads (Kazakhstan) | In under a minute: who I am, what I study, what I have built, how to reach me. |
| Classmates, hackathon teammates | Find my GitHub and Telegram, see shared projects. |

Visitors read Kazakh, Russian or English, and a large share of them open links from Telegram on a phone.

## User goals

1. Understand who the author is (name, university, major, year) from the first screen.
2. Read everything in their own language: Kazakh, Russian or English.
3. See evidence of skills: completed subjects, projects with links, hackathon result, work experience.
4. Contact the author without the author exposing a phone number or home address.

## Scope

In scope:

- One public page with sections `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`.
- Full Kazakh, Russian and English versions of content, navigation, buttons, page title and meta description.
- Responsive layout from 320 px to wide desktop; keyboard and screen-reader friendly.
- Static hosting on InfinityFree with a free subdomain over HTTPS.

## Constraints

- Hosting: InfinityFree free plan (Apache + PHP, no Node.js, no build step on the server). Nothing may be bought.
- Deadline: 6 December 2026, 23:59 (UTC+5).
- Repository is public: no secrets, credentials, phone number, address, grades, documents.
- The automated checker requires `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"` for a mobile menu button, `data-section` markers, `<html lang>` that follows the selected language, UTF-8, viewport meta, alt text, no horizontal scroll at 375 px, HTTPS-only assets.
- Work is individual; the site must not look like other students' sites.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Kazakh translation is inaccurate or machine-sounding | Medium | High (counts as incomplete requirement) | Author is a native Kazakh speaker and reviews every Kazakh string. Done 2026-12-03 (T-41). |
| RK-02 | Oversharing personal data (photo metadata, workplace, plans) | Medium | High | Content classification in `02_content_privacy.md`; EXIF/GPS stripped from the photo; plans kept general by author's choice. |
| RK-03 | InfinityFree outage or slow DNS for a new subdomain | Medium | Medium | Deploy early (2+ days before deadline); keep full source in GitHub as backup. |
| RK-04 | AI-generated text adds claims that are not true | Medium | High | Every factual sentence checked against the author's own answers; no invented achievements. |
| RK-05 | Generic "AI-looking" design, similar to other students | High | Medium | Hand-written CSS, own visual direction, design reviewed with the `unslop` skill. |
| RK-06 | Language switch breaks when JavaScript fails | Low | Medium | English content is baked into the HTML, so the page stays readable without JS. |

## Exclusions

- No login, no private area (`has_auth: false`), so no private photos are published.
- No contact form, no database, no server-side code.
- No blog, no analytics, no cookies, no third-party scripts or fonts from CDNs.
- No grades, transcripts, certificates as files, phone number, home address, student ID on the page.

## Functional requirements

| ID | Requirement | Priority | Iteration |
| --- | --- | --- | --- |
| FR-01 | Visitor can switch between Kazakh, Russian and English from every main page with clearly labelled buttons. | high | 1 |
| FR-02 | Switching language updates all visible text, `<html lang>`, page `<title>` and meta description without reloading. | high | 1 |
| FR-03 | The chosen language is remembered for the next visit and can be shared through a `?lang=` link. | medium | 2 |
| FR-04 | Intro section shows name, photo, current role (IS student at KBTU, 3rd year) and a short introduction. | high | 1 |
| FR-05 | Education section shows KBTU, the Information Systems major (2024–2028) and School No. 156, Almaty. | high | 1 |
| FR-06 | Subjects section lists completed subjects with a short, accurate description of each. | high | 1 |
| FR-07 | Activities section shows hobbies, achievements, extracurricular activities, work experience and spoken languages. | high | 1 |
| FR-08 | Projects section lists projects with links only where the link is safe and public. | high | 1 |
| FR-09 | Plans section states future study plans at the level of detail the author is comfortable with. | medium | 1 |
| FR-10 | Contact section offers professional links (GitHub, LinkedIn, Telegram) and a short privacy statement. | high | 1 |
| FR-11 | Navigation lets the visitor jump to any section; on small screens it is behind a menu button. | high | 2 |

## Non-functional requirements

| ID | Category | Requirement | Iteration |
| --- | --- | --- | --- |
| NFR-01 | Responsiveness | Layout works from 320 px to 1920 px; at 375 px there is no horizontal scrolling. | 1 |
| NFR-02 | Usability | Language buttons and navigation stay reachable in one tap/click from any scroll position (sticky header). | 2 |
| NFR-03 | Accessibility | Semantic landmarks, skip link, visible keyboard focus, alt text on every image, text contrast ≥ 4.5:1, animations respect `prefers-reduced-motion`. | 2 |
| NFR-04 | Privacy | No phone, address, grades, documents, e-mail or student ID on the page; photo stripped of EXIF/GPS metadata. | 1 |
| NFR-05 | Security | HTTPS only, no `http://` assets, no third-party scripts, no secrets in the repo; security headers (CSP, nosniff, referrer policy) via `.htaccess`. | 2 |
| NFR-06 | Performance | Whole page under 400 KB transferred, photo under 150 KB, no frameworks; first content visible in under 2 s on 4G. | 1 |
| NFR-07 | Maintainability | Translations live in one data file separate from HTML/CSS/JS logic; no build step; CSS uses custom properties for colours and spacing. | 1 |
| NFR-08 | Dependability | If JavaScript or the content file fails to load, the page still shows complete English content. | 2 |

## User stories and acceptance criteria

| Story | As a … I want … so that … | Acceptance criteria (Given / When / Then) |
| --- | --- | --- |
| US-01 (FR-01, FR-02) | As a Kazakh-speaking visitor I want to read the site in Kazakh so that I understand everything in my native language. | **AC-01** Given the page is open in English, When I press the KK button, Then all visible text is in Kazakh and `<html lang>` is `kk`. <br>**AC-02** Given the page is in Kazakh, When I look at the browser tab, Then the page title is in Kazakh. |
| US-02 (FR-01) | As a Russian-speaking visitor I want to switch to Russian from any scroll position so that I do not have to look for the switch. | **AC-03** Given I have scrolled to the contact section, When I press RU in the header, Then the text changes to Russian and I stay at the same section. |
| US-03 (FR-03) | As a returning visitor I want the site to remember my language so that I do not switch it every time. | **AC-04** Given I chose RU earlier, When I reload the page, Then it opens in Russian. <br>**AC-05** Given I open a link ending in `?lang=kk`, When the page loads, Then it is shown in Kazakh. |
| US-04 (FR-05, FR-06, FR-11) | As a recruiter I want to jump straight to education and subjects so that I can judge the background quickly. | **AC-06** Given the page is open on desktop, When I click "Education" in the navigation, Then the page scrolls to the education section showing KBTU, Information Systems and School No. 156. |
| US-05 (FR-11, NFR-01) | As a phone user I want a compact menu so that the page fits my screen. | **AC-07** Given a 375 px wide screen, When the page loads, Then there is no horizontal scrolling. <br>**AC-08** Given a 375 px wide screen, When I tap the menu button, Then the section links and the three language buttons are visible and usable. |
| US-06 (FR-08) | As a recruiter I want links to real projects so that I can see code. | **AC-09** Given the projects section, When I click the Promptly link, Then the GitHub repository opens over HTTPS in a new tab. |
| US-07 (FR-10) | As a classmate I want to contact Alikhan without a phone number so that I can reach him safely. | **AC-10** Given the contact section, When I click Telegram, GitHub or LinkedIn, Then the correct HTTPS profile opens. <br>**AC-11** Given the privacy section, When I read it in any language, Then it explains what is and is not published. |
| US-08 (NFR-03) | As a keyboard user I want to reach every control with Tab so that I can use the site without a mouse. | **AC-12** Given the page has just loaded, When I press Tab, Then a "skip to content" link appears first and every following link/button shows a visible focus outline. |
| US-09 (NFR-08) | As a visitor with a blocked script I want to still read the page so that a failure does not leave me with nothing. | **AC-13** Given JavaScript is disabled, When I open the page, Then the full English content is readable. |

## Backlog and iterations

Prioritised backlog (MoSCoW). Iteration 1 = working three-language page with all required content. Iteration 2 = quality, accessibility, security and polish.

| Rank | Item | Linked IDs | Priority | Iteration |
| --- | --- | --- | --- | --- |
| 1 | Page skeleton with all eight `data-section` blocks and English content in HTML | FR-04…FR-10, NFR-08 | Must | 1 |
| 2 | Content data file with kk / ru / en strings | FR-01, FR-02, NFR-07 | Must | 1 |
| 3 | Language switcher (buttons, `html lang`, title, meta) | FR-01, FR-02 | Must | 1 |
| 4 | Responsive layout, no overflow at 375 px | NFR-01 | Must | 1 |
| 5 | Photo resized and metadata stripped | NFR-04, NFR-06 | Must | 1 |
| 6 | Sticky header + mobile menu | FR-11, NFR-02 | Must | 2 |
| 7 | Remember language, `?lang=` links | FR-03 | Should | 2 |
| 8 | Skip link, focus styles, reduced motion | NFR-03 | Should | 2 |
| 9 | `.htaccess` security headers, HTTPS redirect, custom 404 | NFR-05 | Should | 2 |
| 10 | Light entrance animations | — | Could | 2 |
| — | Contact form, login area, blog | — | Won't (this release) | — |

What changed after each teacher checkpoint is recorded in [`08_checkpoints.md`](08_checkpoints.md).
