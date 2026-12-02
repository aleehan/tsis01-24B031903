# Deployment and launch

Status: **not deployed yet.** This file is filled in after the upload.

## Hosting platforms (all must use HTTPS)

| Platform | Use | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Website hosting | to verify |
| GitHub | Public source repository | yes |

## Upload steps

1. Create a free InfinityFree account and a hosting account with a free subdomain (for example `alikhan-murat.freedev.app`, or the student ID).
2. Wait until the subdomain resolves, then enable the free SSL certificate (InfinityFree → SSL Certificates) if HTTPS does not work yet.
3. Open File Manager → `htdocs/`, delete the default `index2.html` placeholder, upload the **contents** of `src/` (keep folders `css/`, `js/`, `img/` and the hidden `.htaccess`).
4. Open `https://<subdomain>/` and run the checks below.

## Public URL

https://_

## Release tag

`v1.0` → full commit SHA: _ (`git rev-parse v1.0`)

## Launch date

_

## Screenshots

_(desktop and mobile, each language, saved in `docs/evidence/deployed-*.png`)_

## Checks on hosted site

| Check | Result |
| --- | --- |
| `http://` redirects to `https://`, padlock without warnings | _ |
| KK / RU / EN switch, `html lang`, title | _ |
| Kazakh letters ә ғ қ ң ө ұ ү һ і display correctly | _ |
| All navigation anchors | _ |
| Photo, favicon, CSS, JS load (no 404 in dev tools) | _ |
| 375 px mobile layout, menu | _ |
| External links (GitHub, LinkedIn, Telegram, Promptly, repository) | _ |
| Unknown URL shows 404 page | _ |
| Security headers present (dev tools → Network → response headers) | _ |
| No CSP or Permissions-Policy errors in the browser console (page and 404) | _ |
| `og:image` changed to the absolute `https://<subdomain>/img/alikhan-800.jpg` and `og:url` added (review R-10); Telegram link preview shows the photo | _ |
| `?v=` on CSS/JS bumped if files changed since the last upload (S-24) | _ |

## Hosting limitations

- InfinityFree shows a browser check page on the first visit; automated clients without JavaScript may see that page instead of the site.
- Free plan: limited daily hits, no custom server configuration beyond `.htaccess`, some headers may be stripped.
