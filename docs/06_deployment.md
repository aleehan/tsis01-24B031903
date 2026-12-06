# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Use | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan, free subdomain, hosting account `if0_43594722`) | Website hosting | Yes: `https://24b031903.freedev.app/` serves the site with a valid certificate |
| GitHub | Public source repository `https://github.com/aleehan/tsis01-24B031903` | Yes |

Nothing was bought: free InfinityFree plan and free `freedev.app` subdomain, as the brief requires.

## Upload steps (as done on 2026-12-03)

1. The author created the InfinityFree account, the hosting account and the free subdomain `24b031903.freedev.app` (student ID as in the brief's example) and signed in in Chrome.
2. Claude Code built the upload archive from the committed source, not from the working folder: `git archive --format=zip -o site.zip HEAD:src` at commit `949ca7c` (16 entries, including `.htaccess`).
3. In Chrome (Claude in Chrome extension, the author's session): InfinityFree dashboard → account `if0_43594722` → File Manager → `htdocs/` → "Upload & Unzip" → `site.zip` → "Upload & Extract". Screenshot: `evidence/deployed-filemanager-upload.jpg`.
4. File sizes on the server matched the archive (`index.html` 35.37 KB = 36 220 B, `.htaccess` 1.86 KB = 1 908 B).
5. InfinityFree's own placeholder files (`index2.html`, "files for your website should be uploaded here!") were left in place; `index.html` takes priority, confirmed by the live site.

To redeploy: bump `?v=` in `src/index.html` (check S-24), commit, then repeat steps 2–3; the extract overwrites existing files.

## Public URL

https://24b031903.freedev.app/

## Release tag

`v1.0` tags the final commit of the repository. Its full 40-character SHA (`git rev-parse v1.0`) is entered in the submission form; a commit cannot contain its own hash, so it is not written here. The site files were deployed from commit `949ca7c`; later commits changed only documentation, submission files and build scripts, not `src/` (checked with `git diff 949ca7c v1.0 -- src`).

## Launch date

2026-12-03

## Screenshots

| File | What it shows |
| --- | --- |
| `evidence/deployed-desktop-kk.jpg` | Live site, Chrome, 1150 px wide, Kazakh, all 7 nav links in one row |
| `evidence/deployed-mobile-375-kk.jpg` | Live site, 375 × 812 mobile emulation (browser pane), Kazakh |
| `evidence/deployed-404.jpg` | Live 404 page at `/no/such/page`, styled, three languages |
| `evidence/deployed-filemanager-upload.jpg` | File Manager "Upload & Extract" dialog with `site.zip` |

## Checks on hosted site

All on 2026-12-03 in Chrome (desktop) and the Claude desktop app's browser pane (375 px mobile emulation).

| Check | Result |
| --- | --- |
| Opens over HTTPS with a valid certificate | PASS: `https:` protocol, page title loads, no certificate warning |
| `http://` ends on `https://` | PASS, final page `https://24b031903.freedev.app/`. Not separated whether the `.htaccess` 301 or Chrome's own HTTPS upgrade did it; `curl` cannot reach the site because InfinityFree blocks non-browser clients |
| KK / RU / EN switch, `html lang`, title | PASS: `kk` "Алихан Мұрат · ҚБТУ, «Ақпараттық жүйелер» студенті", `ru` "Алихан Мурат · студент «Информационных систем» в КБТУ", `en` via `?lang=en` |
| Kazakh letters ә ғ қ ң ө ұ ү һ і display correctly | PASS: pixel font Tiny5 400/700 loaded; headings like "Білім", "Құпиялылық" render with the right glyphs (screenshot) |
| All navigation anchors | PASS: mobile menu shows 7 links, tapping "Байланыс" goes to `#contact` and closes the menu |
| Photo, avatar, fonts, CSS, JS load (no 404) | PASS: network log, 8 requests to the subdomain, all 200 over HTTPS (page, `style.css?v=20261202`, `content.js`, `app.js`, both fonts, `alikhan-480.jpg`, `avatar-32.png`); 18 of 18 sprites rendered |
| 375 px mobile layout, menu | PASS: `scrollWidth` 375 = viewport 375, menu button shown, no horizontal scroll |
| External links | PASS for GitHub profile, Promptly repo, this repo, Telegram (HTTP 200). LinkedIn answers 999 to any automated request (its bot block); to open by hand |
| Unknown URL shows 404 page | PASS: `/no/such/page` shows our styled 404 in kk / ru / en (`ErrorDocument` works) |
| Security headers / CSP applied | PASS: on the live page an injected inline script did not run (`script-src-elem` violation) and an image from another origin was blocked (`img-src` violation); a `fetch()` from the page was refused (`connect-src 'none'`). Other headers could not be read because the CSP itself blocks `fetch` and `curl` is blocked by the host |
| No CSP / Permissions-Policy errors in the console | PASS: no console messages recorded on the live page |
| `og:image` absolute + `og:url` (review R-10) | Tags set in commit `949ca7c`. Telegram preview: FAIL (T-39), no card is shown because Telegram's bot cannot pass InfinityFree's JavaScript browser check; the link itself opens normally. Screenshot `evidence/deployed-telegram-no-preview.png` |
| `?v=` on CSS/JS | `20261202`, first deploy, nothing cached before |

## Hosting limitations

- InfinityFree serves a JavaScript browser check before the first page view (visible as `&i=1` added to the URL). Real browsers pass it automatically; `curl` and other non-browser clients only get the check page. Confirmed on 2026-12-03: a link sent in Telegram shows no preview card (T-39), because Telegram's bot does not run JavaScript.
- The free plan has daily hit limits and no shell access; configuration is limited to `.htaccess`.
- The free SSL certificate must stay renewed; this is why HSTS was not enabled (review R-07).
- Response headers other than CSP could not be inspected from the outside because of the browser check.
